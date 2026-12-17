#!/usr/bin/env python3
"""Check that every quote in a Grader report appears word for word in the material.

Usage:
    python3 check_quotes.py <report.md> <material file or folder> [more files or folders]

A quote is text of at least four words between double quotation marks,
straight or curly. The material is every text file given, every text file in
every folder given, and the report's own appendix with the answers of the
test runs. Both sides are compared after joining lines, removing Markdown
emphasis, list markers and quote markers, making quotation marks, apostrophes
and dashes plain, and ignoring case. A quote with an ellipsis ("..." or the
single character) is split there, and each piece must be found, in order.

Quotes can hold quotes of their own, so for each opening quotation mark the
script also tries the next few closing marks before it reports a quote as
not found.

Prints each quote that is not found, with its line number in the report.
Exit code 1 when any quote is not found, 0 otherwise. Standard Python 3 only.
"""

import pathlib
import re
import sys

TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".html", ""}
MIN_WORDS = 4
MAX_SPAN = 6
APPENDIX = re.compile(r"^## Appendix", re.MULTILINE)


def plain(text):
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("‘", "'").replace("’", "'")
    text = text.replace("–", "-").replace("—", "-").replace("…", "...")
    text = re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", text, flags=re.MULTILINE)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def read_material(paths):
    parts = []
    for name in paths:
        path = pathlib.Path(name)
        files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
        for f in files:
            if f.suffix.lower() in TEXT_SUFFIXES:
                try:
                    parts.append(f.read_text(encoding="utf-8"))
                except UnicodeDecodeError:
                    pass
    return parts


def found(quote, haystack):
    pieces = [p.strip(" .,;:") for p in re.split(r"\.\.\.", quote)]
    pieces = [p for p in pieces if p]
    position = 0
    for piece in pieces:
        index = haystack.find(piece, position)
        if index < 0:
            return False
        position = index + len(piece)
    return True


def quotes_in(body):
    """Yield (line number, candidate texts) for each opening quotation mark."""
    marks = [m.start() for m in re.finditer(r'["“”]', body)]
    for i, start in enumerate(marks):
        before = body[start - 1] if start > 0 else " "
        after = body[start + 1] if start + 1 < len(body) else " "
        if not (before.isspace() or before in "([") or after.isspace() or after in ",.;:)]!?":
            continue
        candidates = [body[start + 1:end] for end in marks[i + 1:i + 1 + MAX_SPAN]]
        if candidates:
            yield body.count("\n", 0, start) + 1, candidates


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    report = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    split = APPENDIX.search(report)
    body = report[:split.start()] if split else report
    appendix = report[split.start():] if split else ""
    haystack = plain(" \n ".join(read_material(sys.argv[2:]) + [appendix]))
    missing = []
    checked = 0
    for line, candidates in quotes_in(body):
        first = candidates[0]
        if len(plain(first).split()) < MIN_WORDS:
            continue
        checked += 1
        if not any(found(plain(c), haystack) for c in candidates):
            missing.append((line, first.strip()))
    for line, quote in missing:
        print(f"line {line}: not found: \"{quote}\"")
    print(f"{checked} quotes checked, {len(missing)} not found")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
