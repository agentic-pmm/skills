#!/usr/bin/env python3
"""List where two Grader reports on the same skill differ.

Usage:
    python3 compare_reports.py <first report.md> <second report.md>

Reads, from each report in the form of references/report-form.md: the verdict
of each point, the conditions that fail, the verdict of each condition, the
verdict of each rule, and the verdict of each test property. Prints every
difference in the points, conditions and rules, which are the findings that a
second run must repeat. Differences in the test properties are printed apart:
the two reports come from two separate runs of each test, and the answers of
two runs can differ.

Exit code 1 when a point, condition or rule differs, 0 otherwise. Standard
Python 3 only.
"""

import pathlib
import re
import sys

VERDICT = r"(not met|met|does not apply|not passed|passed)"


def parse(path):
    found = {"points": {}, "conditions": {}, "rules": {}, "properties": {}, "fail": {}}
    section = None
    number = None
    for raw in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        heading = re.match(r"^###\s+(Point|Rule|Test)\s+(\d+)\b", line)
        if heading:
            section, number = heading.group(1).lower(), int(heading.group(2))
            continue
        if line.startswith("## "):
            section = None
            continue
        if section == "point":
            m = re.match(r"^- Verdict:\s*" + VERDICT, line, re.IGNORECASE)
            if m:
                found["points"][number] = m.group(1).lower()
            m = re.match(r"^- Conditions that fail:\s*(.*)$", line, re.IGNORECASE)
            if m:
                found["fail"][number] = sorted(set(re.findall(r"\d+", m.group(1))))
            m = re.match(r'^- Condition (\d+)\b.*?["”]\s*:\s*' + VERDICT, line, re.IGNORECASE)
            if m:
                found["conditions"][(number, int(m.group(1)))] = m.group(2).lower()
        elif section == "rule":
            m = re.match(r"^- Verdict:\s*" + VERDICT, line, re.IGNORECASE)
            if m:
                found["rules"][number] = m.group(1).lower()
        elif section == "test":
            m = re.match(r'^- \(([a-z])\)\s*.*?["”]\s*:\s*' + VERDICT, line, re.IGNORECASE)
            if m:
                found["properties"][(number, m.group(1))] = m.group(2).lower()
    return found


def differences(first, second, key, name):
    lines = []
    for item in sorted(set(first[key]) | set(second[key])):
        a = first[key].get(item, "missing")
        b = second[key].get(item, "missing")
        if a != b:
            lines.append(f"{name(item)}: {a} in the first report, {b} in the second")
    return lines


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    first, second = parse(sys.argv[1]), parse(sys.argv[2])
    findings = []
    findings += differences(first, second, "points", lambda n: f"Point {n}")
    findings += differences(first, second, "fail", lambda n: f"Point {n}, conditions that fail")
    findings += differences(first, second, "conditions", lambda k: f"Point {k[0]}, condition {k[1]}")
    findings += differences(first, second, "rules", lambda n: f"Rule {n}")
    tests = differences(first, second, "properties", lambda k: f"Test {k[0]}, property ({k[1]})")
    counts = (len(first["points"]), len(first["conditions"]), len(first["rules"]),
              len(second["points"]), len(second["conditions"]), len(second["rules"]))
    print("Read: {} points, {} conditions, {} rules in the first report; "
          "{} points, {} conditions, {} rules in the second.".format(*counts))
    print("Findings that differ:" if findings else "Findings that differ: none.")
    for line in findings:
        print("  " + line)
    print("Test properties that differ between the two runs:" if tests else
          "Test properties that differ between the two runs: none.")
    for line in tests:
        print("  " + line)
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
