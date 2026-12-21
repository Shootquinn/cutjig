"""Step 15 number check for the reporting copy.

Usage:
    python -X utf8 check_copy_numbers.py COPY OUTLINE APPROVED_LIST [--out PATH]

Lists every number token in COPY outside LOCKED spans, HTML comments and heading
lines that is in neither Quinn's locked text (the LOCKED spans of OUTLINE) nor
APPROVED_LIST (step15_engineer_support_sentences.md: its numbered sentences and
the source bracket beside each). Heading lines are skipped: build_copy.py copies
them from the outline unchanged.

Number token: a run of digits with internal ".", "," or "/" groups (2.667, 1,600,
1/8). Digits inside a part code (M6, Tr10x8, 0x40) give their digit runs.

Output: one row per copy token, with the tier that passes it (LOCKED, APPROVED,
SOURCE) or FAIL. Exit 0 when FAIL rows = 0, 1 otherwise, 2 on a bad marker.

Pass: FAIL 0. Controls: the attempt-1 copy (git show 7555912:report_reporting_copy.md)
fires; the outline checked as its own copy reads 0.
"""
import argparse
import re
import sys
from pathlib import Path

NUM_RE = re.compile(r"\d+(?:[.,/]\d+)*")
OPEN_RE = re.compile(r"^<!-- LOCKED (\S+) -->$")
CLOSE_RE = re.compile(r"^<!-- /LOCKED (\S+) -->$")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def split_locked(text):
    """Return (locked_text, free_lines) where free_lines is [(line_no, line)] outside spans."""
    locked, free, inside = [], [], None
    for n, line in enumerate(text.split("\n"), start=1):
        mo, mc = OPEN_RE.match(line.strip()), CLOSE_RE.match(line.strip())
        if mo:
            if inside:
                sys.exit(2)
            inside = mo.group(1)
            continue
        if mc:
            if inside != mc.group(1):
                sys.exit(2)
            inside = None
            continue
        (locked if inside else free).append(line if inside else (n, line))
    if inside:
        sys.exit(2)
    return "\n".join(locked), free


def tokens(s):
    return [t.rstrip(".,") for t in NUM_RE.findall(s)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("copy")
    ap.add_argument("outline")
    ap.add_argument("approved")
    ap.add_argument("--out")
    a = ap.parse_args()
    copy = Path(a.copy).read_text(encoding="utf-8").replace("\r\n", "\n")
    outline = Path(a.outline).read_text(encoding="utf-8").replace("\r\n", "\n")
    approved = Path(a.approved).read_text(encoding="utf-8").replace("\r\n", "\n")

    locked_text, _ = split_locked(outline)
    locked_set = set(tokens(locked_text))
    sent_set, src_set = set(), set()
    for line in approved.split("\n"):
        m = re.match(r"^\d+\. (.*)$", line)
        if not m:
            continue
        body = m.group(1)
        b = re.search(r"\[([^\]]*)\]\s*$", body)
        if b:
            src_set |= set(tokens(b.group(1)))
            body = body[: b.start()]
        sent_set |= set(tokens(body))

    _, free = split_locked(copy)
    free_text = "\n".join(f"{n}\x00{l}" for n, l in free)
    free_text = COMMENT_RE.sub("", free_text)
    rows, fails = [], 0
    for rec in free_text.split("\n"):
        if "\x00" not in rec:
            continue
        n, line = rec.split("\x00", 1)
        if line.lstrip().startswith("#"):
            continue
        for t in tokens(line):
            if t in locked_set:
                tier = "LOCKED"
            elif t in sent_set:
                tier = "APPROVED"
            elif t in src_set:
                tier = "SOURCE"
            else:
                tier = "FAIL"
                fails += 1
            rows.append((n, t, tier))

    out = [f"# check_copy_numbers.py: {a.copy}", "",
           f"Outline: {a.outline}. Approved list: {a.approved}.", "",
           f"Number tokens outside LOCKED spans, comments and headings: {len(rows)}. FAIL: {fails}.", ""]
    for tier in ("LOCKED", "APPROVED", "SOURCE", "FAIL"):
        out.append(f"- {tier}: {sum(1 for r in rows if r[2] == tier)}")
    out += ["", "| Line | Token | Tier |", "|---|---|---|"]
    out += [f"| {n} | {t} | {tier} |" for n, t, tier in rows]
    report = "\n".join(out) + "\n"
    if a.out:
        Path(a.out).write_text(report, encoding="utf-8")
    print(f"tokens {len(rows)}; FAIL {fails}")
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
