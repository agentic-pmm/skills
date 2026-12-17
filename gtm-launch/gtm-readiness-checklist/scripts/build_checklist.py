#!/usr/bin/env python3
"""Builds the GTM readiness checklist for one release as an Excel file, from the master list.

Run:
  python3 scripts/build_checklist.py --category sales --price no --terms yes --data no \
      --release-name "Guest access" --tech-date "3 March" --out checklist.xlsx
  [--existing-data no] [--master references/master-list.csv] [--replace]

--category:      marketing | sales | product-led
--price:         yes | no | not-sure (question 5)
--terms:         yes | no | not-sure (question 6)
--data:          yes | no | not-sure (question 7)
--existing-data: yes | no | not-sure (question 8). Needed when --price is yes or not-sure and
                 --data is yes or not-sure. Without a price it follows --data.
--master:        another master list, such as an edited copy.
--replace:       write over a file that is already at --out. Without it, the script stops.

How items are picked, so the same can be done by reading where code cannot run:
- The category's column in the master list says Always, Sometimes, Unlikely or nothing.
  Nothing: the item is left out. Always: "Applies". Sometimes: "Check if it applies".
  Unlikely: "Rarely applies".
- "Only when" lists conditions. An item with conditions shows only when at least one is on:
  "Has a price" is on when --price is yes or not-sure; "Existing terms change" is on when
  --terms is yes or not-sure, with or without a price; "Data handling change" is on when
  --data is yes or not-sure; "Existing data handling change" is on when --existing-data is
  yes or not-sure.
- "Applies" becomes "Check if it applies" when the item says "If applicable", or when every
  condition that is on comes from a "not sure" answer.

Prints the number of items per label, or what is wrong with the arguments or the master list.
"""
import argparse
import csv
import os
import sys

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    sys.exit("openpyxl is missing: run pip install openpyxl")

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MASTER = os.path.join(HERE, "..", "references", "master-list.csv")

CATEGORY_COLUMNS = {
    "marketing": "Marketing moment",
    "sales": "Sales moment",
    "product-led": "Product-led release",
}
CATEGORY_NAMES = {
    "marketing": "Marketing moment",
    "sales": "Sales moment",
    "product-led": "Product-led release",
}
LABELS = {"always": "Applies", "sometimes": "Check if it applies", "unlikely": "Rarely applies"}
CHECK = "Check if it applies"

# Look of the file: Arial, a dark header, one distinct pastel per section, items under section bands.
FONT = "Arial"
INK = "2B2B33"
MUTED = "8E8E99"
HEADER_FILL = "3A3A4A"
LINE = "E3E3EA"
SECTION_FILLS = {
    "Release foundations": "E4DBF6",
    "Sales enablement": "D2F0DC",
    "Sales process": "FFDCC4",
    "Customer launch": "D3E7FA",
    "Market launch": "FFF1C2",
    "Partner enablement": "CDEFEC",
    "Customer support": "F9D7E3",
    "Success measurement": "E8F3C8",
}
LABEL_FILLS = {"Applies": "DDF2E3", CHECK: "FFF0CC", "Rarely applies": "EEEEF2"}
STATUS_FILLS = {"Done": "DDF2E3", "In progress": "FFF0CC", "Not needed": "EEEEF2"}


def conditions_on(tokens, price, terms, data, existing_data):
    """Returns the conditions that are on, each with whether it comes from a 'not sure'."""
    answers = {
        "Has a price": price,
        "Data handling change": data,
        "Existing terms change": terms,
        "Existing data handling change": existing_data,
    }
    return [(t, answers[t] == "not-sure") for t in tokens if answers.get(t) in ("yes", "not-sure")]


def pick(rows, category, price, terms, data, existing_data):
    col = CATEGORY_COLUMNS[category]
    picked = []
    for r in rows:
        mark = (r.get(col) or "").strip().lower()
        if not mark:
            continue
        if mark not in LABELS:
            sys.exit(f"Master list: '{r.get(col)}' for '{r.get('Item')}' is not Always, Sometimes or Unlikely")
        label = LABELS[mark]
        tokens = [t.strip() for t in (r.get("Only when") or "").split(",") if t.strip()]
        conds = [t for t in tokens if t != "If applicable"]
        on = conditions_on(conds, price, terms, data, existing_data)
        if conds and not on:
            continue
        if label == "Applies" and ("If applicable" in tokens or (on and all(u for _, u in on))):
            label = CHECK
        picked.append((r, label))
    return picked


def _font(bold=False, color=INK, size=10):
    return Font(name=FONT, bold=bold, color=color, size=size)


def _fill(hex_colour):
    return PatternFill("solid", fgColor=hex_colour)


def _lines(text, width):
    """Estimates how many lines a text wraps to in a column of the given width."""
    usable = max(width - 4, 8) * 1.1
    return max(1, sum(max(1, -(-len(part) // int(usable))) for part in text.split("\n")))


def write_xlsx(picked, out, release_name, category, tech_date):
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Border, Side

    edge = Side(style="thin", color=LINE)
    line = Border(left=edge, right=edge, top=edge, bottom=edge)
    top = Alignment(wrap_text=True, vertical="center", indent=1)
    mid = Alignment(vertical="center", indent=1)
    wb = Workbook()

    # Release sheet: what this checklist is for, and how to read it.
    rel = wb.active
    rel.title = "Release"
    rel.sheet_view.showGridLines = False
    rel.column_dimensions["A"].width = 2
    rel.column_dimensions["B"].width = 24
    rel.column_dimensions["C"].width = 34
    rel.column_dimensions["D"].width = 70
    rel["B2"] = "GTM readiness checklist"
    rel["B2"].font = _font(True, INK, 16)
    rel["B3"] = "What needs to be in place so customers can hear about it, understand it, buy it, and get help."
    rel["B3"].font = _font(color=MUTED)
    rel.merge_cells("B3:D3")
    rel["B3"].alignment = top
    rel.row_dimensions[3].height = 30
    fields = [
        ("Release name", release_name or "[release name]", "The release, or the bundle of releases, this checklist is for."),
        ("Release category", CATEGORY_NAMES[category], "Sets which items are on the checklist and how long it is."),
        ("Tech readiness date", tech_date or "[tech readiness date]", "When the release is technically ready for customers."),
        ("GTM readiness date", "[yours to set]", "When sellers are ready to sell it. It's yours to set, and this checklist helps you to do so."),
    ]
    row = 5
    for name, value, note in fields:
        rel.cell(row=row, column=2, value=name).font = _font(True)
        c = rel.cell(row=row, column=3, value=value)
        c.font = _font()
        c.fill = _fill("F4F4F8")
        rel.cell(row=row, column=4, value=note).font = _font(color=MUTED)
        for col in (2, 3, 4):
            rel.cell(row=row, column=col).alignment = top
            rel.cell(row=row, column=col).border = line
        rel.row_dimensions[row].height = 13 * max(_lines(note, 70), 1) + 12
        row += 1
    row += 1
    rel.cell(row=row, column=2, value="How to read the Applies column").font = _font(True, INK, 11)
    row += 1
    for label, note in (("Applies", "This item applies to a release like this one."),
                        (CHECK, "It may apply: check before you drop it."),
                        ("Rarely applies", "It is unlikely to apply, but it may.")):
        c = rel.cell(row=row, column=2, value=label)
        c.font = _font(True)
        c.fill = _fill(LABEL_FILLS[label])
        rel.cell(row=row, column=3, value=note).font = _font(color=MUTED)
        row += 1
    row += 1
    rel.cell(row=row, column=2, value="Make it yours").font = _font(True, INK, 11)
    row += 1
    c = rel.cell(row=row, column=2, value="This checklist does not know your company or your channels. Remove the items you do not need and add your own.")
    c.font = _font(color=MUTED)
    rel.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    row += 2
    rel.cell(row=row, column=2, value="How to read the Status column").font = _font(True, INK, 11)
    row += 1
    c = rel.cell(row=row, column=2, value="Every item starts at \"Not started\". The checklist lists what has to be in place: you mark what is already done.")
    c.font = _font(color=MUTED)
    rel.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)

    # Checklist sheet: a header row, then each section as a band with its items under it.
    ws = wb.create_sheet("Checklist")
    ws.sheet_view.showGridLines = False
    headers = ["Item", "Description", "Owner", "Applies", "Status", "Link", "Notes"]
    widths = [34, 62, 20, 18, 14, 26, 34]
    ws.append(headers)
    for i, cell in enumerate(ws[1]):
        cell.font = _font(True, "FFFFFF")
        cell.fill = _fill(HEADER_FILL)
        cell.alignment = mid
        cell.border = line
        ws.column_dimensions[cell.column_letter].width = widths[i]
    ws.row_dimensions[1].height = 26
    ws.freeze_panes = "A2"

    status = DataValidation(type="list", formula1='"Not started,In progress,Done,Not needed"', allow_blank=True)
    ws.add_data_validation(status)
    section = None
    n = 1
    for r, label in picked:
        if r["Section"] != section:
            section = r["Section"]
            if n > 1:
                n += 1
                ws.row_dimensions[n].height = 8
            n += 1
            ws.cell(row=n, column=1, value=section).font = _font(True, INK, 11)
            ws.cell(row=n, column=1).alignment = mid
            for col in range(1, 8):
                ws.cell(row=n, column=col).fill = _fill(SECTION_FILLS.get(section, "EEEEF2"))
                ws.cell(row=n, column=col).border = line
            ws.row_dimensions[n].height = 26
        n += 1
        colour = INK if label == "Applies" else MUTED
        values = [r["Item"], r.get("Description", ""), r.get("Owner", ""), label, "Not started", None, None]
        for col, value in enumerate(values, start=1):
            c = ws.cell(row=n, column=col, value=value)
            c.font = _font(col == 1, colour)
            c.alignment = top
            c.border = line
        ws.cell(row=n, column=4).fill = _fill(LABEL_FILLS[label])
        lines = max(_lines(str(v or ""), widths[i]) for i, v in enumerate(values))
        ws.row_dimensions[n].height = 13 * lines + 10
        status.add(f"E{n}")
    last = n
    for text, hex_colour in STATUS_FILLS.items():
        ws.conditional_formatting.add(
            f"E2:E{last}", FormulaRule(formula=[f'$E2="{text}"'], fill=_fill(hex_colour)))
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.active = 1
    wb.save(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--master", default=DEFAULT_MASTER)
    p.add_argument("--category", required=True, choices=list(CATEGORY_COLUMNS))
    p.add_argument("--price", required=True, choices=["yes", "no", "not-sure"])
    p.add_argument("--terms", default="no", choices=["yes", "no", "not-sure"])
    p.add_argument("--data", default="no", choices=["yes", "no", "not-sure"])
    p.add_argument("--existing-data", default=None, choices=["yes", "no", "not-sure"])
    p.add_argument("--replace", action="store_true")
    p.add_argument("--release-name", default="")
    p.add_argument("--tech-date", default="")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    if a.existing_data is None:
        if a.price != "no" and a.data != "no":
            sys.exit("NOT BUILT: --existing-data is needed when the release has a price, or the price is "
                     "not sure, and data handling changes: ask question 8")
        a.existing_data = a.data
    if a.existing_data != "no" and a.data == "no":
        sys.exit("NOT BUILT: --existing-data is on while --data is no: check the answers to questions 7 and 8")
    if os.path.exists(a.out) and not a.replace:
        sys.exit(f"NOT BUILT: {a.out} is already there. Ask the user whether to replace it (--replace) "
                 "or to use another name (--out)")
    with open(a.master, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit(f"NOT BUILT: {a.master} holds no items")
    missing = [c for c in ["Section", "Item", "Description", "Owner", "Only when", *CATEGORY_COLUMNS.values()] if c not in rows[0]]
    if missing:
        sys.exit(f"Master list is missing the columns: {', '.join(missing)}")
    picked = pick(rows, a.category, a.price, a.terms, a.data, a.existing_data)
    write_xlsx(picked, a.out, a.release_name, a.category, a.tech_date)
    counts = {}
    for _, label in picked:
        counts[label] = counts.get(label, 0) + 1
    print(f"Wrote {a.out}: {len(picked)} items. " + ", ".join(f"{k}: {v}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
