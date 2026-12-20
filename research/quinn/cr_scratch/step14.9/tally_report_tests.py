"""Tally the tests in report_test_plan.md by scope, group, mode, severity and baseline.

Step 14.9 copy of scripts/tally_report_tests.py (the shared script is unchanged).
Changes (Quinn ruling 2026-12-20, no internal citations):
  - a FACT row needs a source only when its claim rests on an external document;
    such a row names its References entry ("References: ...") and carries a status;
  - an internal-file source (file:line, params.yaml, release/, gameplan, QMOD, step
    files, .md/.py/.step/.json paths) on any FACT row is a problem;
  - an own-design FACT row (empty source) carries no status tag.
  --controls runs planted rows for each change and for the length-limit check.

The tally this script writes is the authority for test counts (gameplan Detail 13).

Usage:
    python -X utf8 scripts/tally_report_tests.py [PLAN] [--write]
        Prints the tally. --write replaces the block between
        <!-- TALLY START --> and <!-- TALLY END --> in PLAN.
        Exit 0 when every suite check passes, 1 otherwise.

Suite checks:
    unique IDs; every row has 11 cells; no Status cell reads UNVERIFIED;
    FACT rows: external rows name a References entry and a status; no internal-file
    source on any FACT row; own-design rows carry no status tag;
    no criterion sets a word or page limit (SR-11).
"""

import argparse
import collections
import re
import sys
from pathlib import Path

ROW = re.compile(r"^\| (WD-[A-Z]\d|[A-Z]{1,4}-\d{2}) \|")
INTERNAL = re.compile(
    r"params\.yaml|release/|gameplan|\bQMOD\b|cr_scratch|research/|output/|scripts/"
    r"|\b[\w' .-]+\.(md|py|step|stl|json|yaml|FCStd|pdf|png)\b|\S+:\d")
EXT_STATUS = re.compile(r"^(VERIFIED|READ)\b")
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


def fact_problems(rid, src, status):
    p = []
    if INTERNAL.search(src):
        p.append(f"{rid}: FACT row with an internal-file source")
    if src.startswith("References:"):
        if not EXT_STATUS.match(status):
            p.append(f"{rid}: external FACT row with no VERIFIED or READ status")
    elif src:
        p.append(f"{rid}: FACT source is neither empty (own design) nor a References entry")
    elif status:
        p.append(f"{rid}: own-design FACT row carries a status tag '{status}'")
    return p


def controls():
    cases = [
        ("zero: own-design row, empty source and status", ("F-90", "", ""), 0),
        ("zero: external row with References source and VERIFIED", ("F-91", "References: Leadshine (2009), p. 4", "VERIFIED (Step 21.4 Fact-Checker)"), 0),
        ("known-bad: internal file:line source fires", ("F-92", "params.yaml:21", "VERIFIED"), 1),
        ("known-bad: QMOD object source fires", ("F-93", "QMOD collet_090p0", ""), 1),
        ("known-bad: external row with no status fires", ("F-94", "References: Avia Semiconductor (n.d.)", ""), 1),
        ("known-bad: own-design row tagged DECLARED fires", ("F-95", "", "DECLARED"), 1),
    ]
    ok = True
    for name, (rid, src, st), want in cases:
        got = fact_problems(rid, src, st)
        r = (len(got) > 0) == (want > 0)
        ok &= r
        print(f"control {'PASS' if r else 'FAIL'}: {name} -> {got}")
    bad = "at most 12 pages"
    r = bool(LENGTH_LIMIT.search(bad))
    ok &= r
    print(f"control {'PASS' if r else 'FAIL'}: known-bad: length limit '{bad}' fires")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?", default="report_test_plan.md")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--controls", action="store_true")
    a = ap.parse_args()
    if a.controls:
        return controls()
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
        if group == "FACT":
            problems += fact_problems(rid, src, status)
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
