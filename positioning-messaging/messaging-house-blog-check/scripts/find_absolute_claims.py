#!/usr/bin/env python3
"""Lists each sentence of a blog draft that holds a word of references/absolute-words.md, so that no claim that promises without limit is left off the list of claims.

Run: python3 scripts/find_absolute_claims.py <draft file, as text or Markdown>
Prints: one line per sentence found, with the word, the nearest heading above it and the sentence, or "No sentences found."; when the list it reads holds no entries, "NOT CHECKED: references/absolute-words.md is empty", never "No sentences found."
"""
import re
import sys
from pathlib import Path


def read_words(path):
    words, started = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.lower() == "## the words":
            started = True
            continue
        if not started or not line or line.startswith("#"):
            continue
        words.append(line.lower())
    return words


def main():
    if len(sys.argv) != 2:
        print("Run: python3 scripts/find_absolute_claims.py <draft file>")
        return 2
    draft = Path(sys.argv[1])
    if not draft.is_file():
        print(f"NOT CHECKED: {draft} is not a file")
        return 2
    words_file = Path(__file__).resolve().parent.parent / "references" / "absolute-words.md"
    words = read_words(words_file) if words_file.is_file() else []
    if not words:
        print("NOT CHECKED: references/absolute-words.md is empty")
        return 2
    patterns = [(w, re.compile(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", re.IGNORECASE)) for w in words]
    heading, found = "(before the first heading)", 0
    for raw in draft.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
        text = re.sub(r"[*_`>|]", " ", line)
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            sentence = " ".join(sentence.split())
            hits = [w for w, p in patterns if p.search(sentence)]
            if hits:
                found += 1
                print(f"[{', '.join(hits)}] ({heading}) {sentence}")
    if not found:
        print("No sentences found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
