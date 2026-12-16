#!/usr/bin/env python3
"""Checks that the writer's report of a blog check has at most 3,500 words without its table, that no instruction passes 30 words and no why 20, that every fix, gap and opportunity holds its fields, and that none of the words of references/banned-words.md stands outside a quote.

Run: python3 scripts/check_report.py <the writer's report>
Prints: the word count, then one line per failure, or "No failures."; when the list it reads holds no entries, "NOT CHECKED: references/banned-words.md is empty", never "No failures."
"""
import re
import sys
from pathlib import Path

MAX_WORDS, LIMITS = 3500, {"Instruction": 30, "Why": 20}
POINT = re.compile(r"^(FIX|A|O) ?(\d+) ·")


def read_words(path):
    if not path.is_file():
        return []
    body = path.read_text(encoding="utf-8").split("## The words", 1)
    return [w.strip().lower() for w in body[1].splitlines() if w.strip()] if len(body) == 2 else []


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        print("NOT CHECKED: give the path of the writer's report")
        return 2
    lines = [re.sub(r"[*_`]", "", l).strip() for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()]
    failures = []
    count = sum(len(l.split()) for l in lines if not l.startswith("|"))
    print(f"Words without the table: {count}")
    if count > MAX_WORDS:
        failures.append(f"over the maximum of {MAX_WORDS} words by {count - MAX_WORDS}")

    points, current = {}, None
    for line in lines:
        hit = POINT.match(line)
        if hit:
            current = f"{hit[1]} {hit[2]}"
            points[current] = set()
            if not re.search("Must fix|Should fix|Nice to have", line):
                failures.append(f"{current}: no priority")
        elif re.match(r"^(#|\d+\. |Small print)", line):
            current = None
        elif current:
            field = re.match(r"^(Instruction|Why|Contributes to):\s*(.*)", line)
            if field:
                points[current].add(field[1])
                size = len(field[2].split())
                if size > LIMITS.get(field[1], size):
                    failures.append(f"{current}: {field[1]} has {size} words, at most {LIMITS[field[1]]}")
    if not points:
        failures.append("no fix, gap or opportunity found in the full form: right only for a report without any")
    for name, fields in points.items():
        for field in ("Instruction", "Why", "Contributes to"):
            if field not in fields:
                failures.append(f"{name}: no line \"{field}:\"")

    words = read_words(Path(__file__).resolve().parent.parent / "references" / "banned-words.md")
    for number, line in enumerate(lines, 1):
        own = re.sub(r"[\"\u201c][^\"\u201d]*[\"\u201d]", " ", line)
        for word in words:
            if re.search(r"(?<!\w)" + re.escape(word) + r"(?!\w)", own, re.IGNORECASE):
                failures.append(f"line {number}: banned word \"{word}\"")

    for failure in failures:
        print("FAILS: " + failure)
    if not words:
        print("NOT CHECKED: references/banned-words.md is empty")
        return 2
    if not failures:
        print("No failures.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
