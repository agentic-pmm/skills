#!/usr/bin/env python3
"""Checks that a canvas draft has none of the words in references/banned-words.md outside double quotes, no long dashes or semicolons outside double quotes, no time span without its figure, such as "in weeks", outside double quotes, no gap in square brackets that says only what is missing without what would fill it, at most 900 words from its "# Positioning canvas" heading (or its first top-level heading) to its notes, at most 200 words of notes, a line of choices in the notes where each numbered choice says what would settle it, and at most 3 unique attributes.

Run: python3 scripts/check_canvas.py <draft file>
Prints: one line per failure, with what failed and where, or "No failures."; a "TO CHECK:" line, which is no failure, when the canvas has under 300 words; when the list it reads holds no entries, "NOT CHECKED: references/banned-words.md is empty", never "No failures."
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
BANNED = HERE / "references" / "banned-words.md"
WORD = r"\b\w[\w'-]*\b"


def banned_words():
    words, inside = [], False
    for line in BANNED.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            inside = line.strip() == "## Words"
            continue
        if inside and line.strip():
            words.append(line.strip().lower())
    return words


def outside_quotes(line):
    line = re.sub(r'"[^"]*"', '""', line)
    return re.sub(r"“[^”]*”", '""', line)


def main():
    if len(sys.argv) != 2:
        print("Run: python3 scripts/check_canvas.py <draft file>")
        sys.exit(2)
    text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    start = re.search(r"^# Positioning canvas", text, flags=re.M) or re.search(r"^# ", text, flags=re.M)
    body = text[start.start():] if start else text
    parts = re.split(r"^#{2,3} Notes\b.*$", body, maxsplit=1, flags=re.M | re.I)
    canvas = parts[0]
    notes = parts[1] if len(parts) > 1 else None
    failures, to_check = [], []

    words = banned_words()
    if not words:
        print("NOT CHECKED: references/banned-words.md is empty")
    for n, line in enumerate(text.splitlines(), 1):
        low = outside_quotes(line).lower()
        for w in words:
            if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low):
                failures.append(f"line {n}: banned word '{w}'")
        if "—" in low or "–" in low:
            failures.append(f"line {n}: long dash")
        if ";" in low:
            failures.append(f"line {n}: semicolon")
        span = re.search(r"\b(?:in|within) (?:a few |just )?(?:minutes|hours|days|weeks|months|years)\b", low)
        if span:
            failures.append(f"line {n}: time span without its figure ('{span.group(0)}'): write it as the material gives it, with who said it")
        for gap in re.findall(r"\[([^\]]*)\]", low):
            if re.search(r"\bnot (?:in|shown in|asked in|enough in|given in)\b|\bno figure\b", gap) and not re.search(r"\bwould\b|\bask|^not shown in the material: \S", gap):
                failures.append(f"line {n}: gap without what would fill it ('[{gap}]'): add it inside the brackets, such as '...: <what> would fill it' or who to ask")

    count = len(re.findall(WORD, canvas))
    if count > 900:
        failures.append(f"canvas length: {count} words, at most 900")
    elif count < 300:
        to_check.append(f"TO CHECK: canvas length: {count} words, under 300. Allowed only when the material is thin and the notes say so.")

    if notes is None:
        failures.append("no 'Notes' heading found")
    else:
        notes_count = len(re.findall(WORD, notes))
        if notes_count > 200:
            failures.append(f"notes length: {notes_count} words, at most 200")
        m_ch = re.search(r"choices[^\n]*", notes, flags=re.I)
        if m_ch:
            for item in re.split(r"\(\d+\)", m_ch.group(0))[1:]:
                if not re.search(r"settle", item, flags=re.I):
                    failures.append(f"choice without what would settle it: '{item.strip()[:60]}'")
        else:
            failures.append("no line of choices in the notes")

    m = re.search(r"^#{2,3} Unique attributes.*?$(.*?)(?=^#{2,3} |\Z)", canvas, flags=re.M | re.S | re.I)
    if m:
        items = re.findall(r"^\d+\.\s", m.group(1), flags=re.M)
        if len(items) > 3:
            failures.append(f"unique attributes: {len(items)}, at most 3")
    else:
        failures.append("no 'Unique attributes' heading found")

    lines = failures + to_check
    if not failures and words:
        lines = ["No failures."] + to_check
    print("\n".join(lines))
    sys.exit(1 if failures or not words else 0)


if __name__ == "__main__":
    main()
