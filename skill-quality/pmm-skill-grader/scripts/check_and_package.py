#!/usr/bin/env python3
"""Check a skill's folder against the form the quality standard sets, and package it as a .skill file.

Usage:
    python3 check_and_package.py --skill <skill folder> [--package <file.skill>]
        [--standard <quality-standard.md>]

It checks the conditions of point 12 of the quality standard that code can
check, and counts what point 13 needs:
- one SKILL.md in the folder, at its top;
- a header between two lines of three hyphens, with a name and a description
  and no field other than name, description, license, allowed-tools, metadata
  and compatibility. A value written over several lines, such as a folded
  description ("description: >"), is read in full;
- the name: lowercase letters, numbers and single hyphens, at most 64
  characters, no hyphen at either end, the same as the folder's name, and
  holding neither "anthropic" nor "claude";
- the description: not empty, no angle brackets, fewer than 200 characters
  (the standard's figure; Anthropic's guide allows 1,024);
- the skill file: fewer than 500 lines and at most 3,750 words, Anthropic's
  limit of about 5,000 tokens at about three quarters of a word per token.
  Above 2,000 words, the standard's target, it asks for the reason in the brief;
- every other file in the folder is named in the skill file, by its path, its
  file name or a folder that holds it, so that references are one level deep.
  A file that only a reference file names is reported as nested;
- every reference file over 100 lines starts with a table of contents: a line
  "## Contents" or "Contents:" within its first 30 lines.

It reports which of the four rules of the quality standard the skill file
holds word for word, and names a rule whose title is in the skill file while
its words are not. Without --standard it reads the standard from
references/quality-standard.md beside this script's folder.

With --package, and only when nothing failed, it writes the packaged skill: a
ZIP archive with the extension .skill, with the skill's folder itself at the
top, as the Claude app requires. A path ending in .zip is written as .skill
instead, and the script says so.

Lines it prints: plain lines are counts; "TO CHECK:" lines are for a reader to
judge; "FAILS:" lines are conditions that are not met.
Exit code 1 when a check fails, 0 otherwise. Standard Python 3 only.
"""
import argparse
import pathlib
import re
import sys
import zipfile

NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED_FIELDS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
MAX_NAME = 64
MAX_DESCRIPTION = 200          # the standard's figure; Anthropic's guide allows 1,024
MAX_LINES = 500                # Anthropic: the skill file under 500 lines
MAX_WORDS = 3750               # about 5,000 tokens, at three quarters of a word per token
TARGET_WORDS = 2000            # the standard's target for an ordinary skill
TOC_ABOVE_LINES = 100          # Anthropic: a table of contents above 100 lines
TOC_WITHIN_LINES = 30
SKIP = {".DS_Store"}


def plain(text):
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = text.replace("**", "").replace("__", "")
    text = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"\bRule \d\.\s*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def four_rules(standard):
    text = pathlib.Path(standard).read_text(encoding="utf-8")
    part = text.split("## Four rules", 1)[1].split("\n## ", 1)[0]
    rules = []
    for line in part.splitlines():
        m = re.match(r"^(\d)\. \*\*(.+?)\*\* (.+)$", line.strip())
        if m:
            rules.append((int(m.group(1)), m.group(2).rstrip("."), plain(f"{m.group(2)} {m.group(3)}")))
    return rules


def frontmatter(text):
    """Return the top-level fields of the header, each value read in full, or None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    lines = text[4:end].splitlines()
    fields = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        i += 1
        if not m:
            continue
        key, value = m.group(1), m.group(2).strip()
        block = []
        while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
            block.append(lines[i].strip())
            i += 1
        while block and not block[-1]:
            block.pop()
        if value[:1] in (">", "|"):
            joiner = "\n" if value[0] == "|" else " "
            value = joiner.join(block).strip()
        elif value[:1] in ('"', "'") and not (len(value) > 1 and value.endswith(value[0])):
            value = " ".join([value] + block).strip()
        elif block and value:
            value = " ".join([value] + block)
        elif block:
            value = "\n".join(block)
        if len(value) > 1 and value[0] in "\"'" and value.endswith(value[0]):
            value = value[1:-1]
        fields[key] = re.sub(r"[ \t]+", " ", value).strip()
    return fields


def count_lines(text):
    return text.count("\n") + (0 if text.endswith("\n") else 1)


def has_contents(text):
    head = text.splitlines()[:TOC_WITHIN_LINES]
    return any(re.match(r"^\s*(#+\s*Contents\b|\**Contents\**:)", line, re.IGNORECASE) for line in head)


def named_in(text, rel, folder_names):
    """True when the text names the file by its path or file name, or names a folder that holds it."""
    if str(rel) in text or rel.name in text:
        return True
    return any(f in text for f in folder_names)


def check_skill(folder, failed, notes, reading):
    skill_file = folder / "SKILL.md"
    if not skill_file.exists():
        sys.exit(f"No SKILL.md at the top of {folder}")
    text = skill_file.read_text(encoding="utf-8")

    others = sorted(p for p in folder.rglob("SKILL.md") if p != skill_file)
    for p in others:
        failed.append(f"A second SKILL.md is in the folder: {p.relative_to(folder)}. The Claude app and the API accept exactly one.")

    fields = frontmatter(text)
    if fields is None:
        failed.append("The skill file does not start with a header between two lines of ---.")
        fields = {}
    for key in sorted(set(fields) - ALLOWED_FIELDS):
        failed.append(f"The header has the field \"{key}\"; only {', '.join(sorted(ALLOWED_FIELDS))} are allowed.")

    name = fields.get("name", "")
    description = fields.get("description", "")
    if not NAME.match(name) or len(name) > MAX_NAME:
        failed.append(f"The name \"{name}\" must use lowercase letters, numbers and single hyphens, at most {MAX_NAME} characters, with no hyphen at either end.")
    for word in ("anthropic", "claude"):
        if word in name:
            failed.append(f"The name \"{name}\" must not hold the word \"{word}\".")
    if name != folder.name:
        failed.append(f"The name \"{name}\" must match the folder's name \"{folder.name}\".")
    if not description:
        failed.append("The description is missing.")
    if "<" in description or ">" in description:
        failed.append("The description must not contain angle brackets.")
    if len(description) >= MAX_DESCRIPTION:
        failed.append(f"The description has {len(description)} characters; the standard asks for fewer than {MAX_DESCRIPTION}.")

    lines, words = count_lines(text), len(text.split())
    if lines >= MAX_LINES:
        failed.append(f"The skill file has {lines} lines; it must have fewer than {MAX_LINES}. Move what is not needed on every run into reference files.")
    if words > MAX_WORDS:
        failed.append(f"The skill file has {words} words; the limit is {MAX_WORDS}, about 5,000 tokens.")
    elif words > TARGET_WORDS:
        reading.append(f"The skill file has {words} words, above the target of {TARGET_WORDS}: the brief must give the reason.")
    notes.append(f"Name: {name}. Description: {len(description)} characters.")
    notes.append(f"Skill file: {lines} lines, {words} words (fewer than {MAX_LINES} lines and at most {MAX_WORDS} words; target {TARGET_WORDS} words).")

    files = sorted(p for p in folder.rglob("*")
                   if p.is_file() and p != skill_file and p.name not in SKIP and "__pycache__" not in p.parts)
    top = {"references", "scripts", "assets"}
    texts = {q: q.read_text(encoding="utf-8", errors="replace") for q in files
             if q.suffix.lower() in {".md", ".txt"}}
    for p in files:
        rel = p.relative_to(folder)
        holders = []
        for parent in list(rel.parents)[:-1]:
            if str(parent) not in top:
                holders += [f"{parent}/", f"{parent.name}/"]
        if named_in(text, rel, holders):
            continue
        via = [q.relative_to(folder) for q, body in texts.items() if q != p and named_in(body, rel, holders)]
        if via:
            failed.append(f"{rel} is named only in {via[0]}, not in the skill file: references must be one level deep.")
        else:
            failed.append(f"{rel} is not named in the skill file.")

    long_files = 0
    for p in files:
        if p.suffix.lower() != ".md":
            continue
        body = p.read_text(encoding="utf-8", errors="replace")
        if count_lines(body) > TOC_ABOVE_LINES:
            long_files += 1
            if not has_contents(body):
                failed.append(f"{p.relative_to(folder)} has {count_lines(body)} lines and no table of contents at its top.")
    notes.append(f"Other files: {len(files)}; reference files over {TOC_ABOVE_LINES} lines: {long_files}.")
    reading.append("Read by a person or the Grader, not by this script: that each file named in the skill file says when to read it.")
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill", required=True)
    ap.add_argument("--standard")
    ap.add_argument("--package", "--zip", dest="package")
    args = ap.parse_args()

    standard = pathlib.Path(args.standard) if args.standard else (
        pathlib.Path(__file__).resolve().parent.parent / "references" / "quality-standard.md")
    if not standard.is_file():
        sys.exit(f"The quality standard was not found at {standard}. Give its path with --standard.")

    failed, notes, reading = [], [], []
    text = check_skill(pathlib.Path(args.skill), failed, notes, reading)

    body = plain(text)
    in_full, title_only = [], []
    for number, title, rule in four_rules(standard):
        if rule in body:
            in_full.append(number)
        elif title.lower() in body.lower():
            title_only.append(number)
    as_list = lambda numbers: ", ".join(str(n) for n in numbers) if numbers else "none"
    notes.append(f"Rules of the quality standard word for word in the skill file: {as_list(in_full)}.")
    for number in title_only:
        reading.append(f"Rule {number} is named in the skill file, but its words differ from the standard's.")

    for line in notes:
        print(line)
    for line in reading:
        print("TO CHECK: " + line)
    for line in failed:
        print("FAILS: " + line)

    if args.package and not failed:
        folder = pathlib.Path(args.skill)
        target = pathlib.Path(args.package)
        if target.suffix != ".skill":
            print(f"NOTE: a packaged skill is a .skill file; writing {target.with_suffix('.skill')} instead of {target}")
            target = target.with_suffix(".skill")
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(folder.rglob("*")):
                if path.is_file() and path.name not in SKIP and "__pycache__" not in path.parts:
                    archive.write(path, pathlib.Path(folder.name) / path.relative_to(folder))
        print(f"Packaged skill written: {target}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
