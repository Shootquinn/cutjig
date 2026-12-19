"""Tally the tests in report_test_plan.md by scope, group, mode, severity and baseline.

The tally this script writes is the authority for test counts (gameplan Detail 13).

Usage:
    python -X utf8 scripts/tally_report_tests.py [PLAN] [--write]
        Prints the tally. --write replaces the block between
        <!-- TALLY START --> and <!-- TALLY END --> in PLAN.
        Exit 0 when every suite check passes, 1 otherwise.

Suite checks:
    unique IDs; every row has 11 cells; no Status cell reads UNVERIFIED;
    every FACT row names a source holding a file:line or a QMOD object;
    no criterion sets a word or page limit (SR-11).
"""

import argparse
import collections
import re
import sys
from pathlib import Path

ROW = re.compile(r"^\| (WD-[A-Z]\d|[A-Z]{1,4}-\d{2}) \|")
LENGTH_LIMIT = re.compile(
    r"(at most|no more than|fewer than|under|within|maximum|max\.?|up to|limit of|<=)\s*\d+\s*(words|pages)\b"
    r"|\b\d+\s*(words|pages) or (fewer|less)\b|\bword (count|limit)\b|\bpage limit\b", re.I)


def parse(text):
    rows = []
    for line in text.splitlines():
        if ROW.match(line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?", default="report_test_plan.md")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    path = Path(a.plan)
    text = path.read_text(encoding="utf-8")
    rows = parse(text)
    problems = []
    ids = [r[0] for r in rows]
    for i, n in collections.Counter(ids).items():
        if n > 1:
            problems.append(f"duplicate ID {i}")
    good = []
    for r in rows:
        if len(r) != 11:
            problems.append(f"{r[0]}: {len(r)} cells, expected 11")
            continue
        good.append(r)
        rid, scope, group, what, crit, ev, mode, sev, src, status, base = r
        if "UNVERIFIED" in status:
            problems.append(f"{rid}: open UNVERIFIED status")
        if group == "FACT" and not (re.search(r"\S+:\d", src) or "QMOD" in src):
            problems.append(f"{rid}: FACT row with no file:line or QMOD source")
        if LENGTH_LIMIT.search(crit) and rid != "SR-11":
            problems.append(f"{rid}: criterion sets a length limit")
    scope_k = lambda s: "WD" if s == "WD" else "SEC"
    out = [f"Total tests: {len(good)}", ""]
    for title, key in [("Scope", lambda r: scope_k(r[1])), ("Section", lambda r: r[1]),
                       ("Group", lambda r: r[2]), ("Mode", lambda r: r[6]),
                       ("Severity", lambda r: r[7]), ("Baseline", lambda r: r[10])]:
        c = collections.Counter(key(r) for r in good)
        out.append(f"| {title} | Count |")
        out.append("|---|---|")
        for k in sorted(c):
            out.append(f"| {k} | {c[k]} |")
        out.append("")
    out.append(f"Suite checks: {'PASS' if not problems else 'FAIL'} ({len(problems)} problems)")
    out += [f"- {p}" for p in problems]
    block = "\n".join(out)
    print(block)
    if a.write:
        new, n = re.subn(r"<!-- TALLY START -->.*?<!-- TALLY END -->",
                         lambda m: "<!-- TALLY START -->\n" + block + "\n<!-- TALLY END -->", text, flags=re.S)
        if n != 1:
            print("tally markers not found", file=sys.stderr)
            return 2
        path.write_text(new, encoding="utf-8")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
