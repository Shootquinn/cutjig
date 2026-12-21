"""Step 15.5 number check.

Usage: python -X utf8 check_copy_numbers.py COPY OUTLINE APPROVED_LIST

Lists every number token in COPY outside LOCKED spans and HTML comments that
is in neither Quinn's text in OUTLINE (LOCKED spans and headings, HTML
comments removed) nor the approved sentences of
APPROVED_LIST (lines starting '- Add: "' in a paragraph Quinn approved; the
list file records approvals as 'APPROVED' in the 'Quinn ruling' section; every
Add line counts when that section approves all items).
Prints one line per hit and a final 'HITS n'. Exit 0 when n is 0, 1 otherwise.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "scripts"))
import lockspans  # noqa: E402

NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def outside_text(text):
    """Text outside LOCKED spans, HTML comments removed, with line numbers."""
    spans = lockspans.parse(text)
    inside = set()
    for s in spans:
        inside.update(range(s.open_line, s.close_line + 1))
    lines = text.split("\n")
    kept = [(i + 1, ln) for i, ln in enumerate(lines) if (i + 1) not in inside]
    out = []
    for n, ln in kept:
        out.append((n, COMMENT_RE.sub("", ln)))
    return out, spans


def main():
    copy, outline, approved = sys.argv[1:4]
    ctext = lockspans.read_text(copy)
    otext = lockspans.read_text(outline)
    orows, ospans = outside_text(otext)
    allowed = set()
    for s in ospans:
        allowed.update(NUM_RE.findall(s.text))
    for _, ln in orows:  # headings: Quinn's section numbers
        if ln.lstrip().startswith("#"):
            allowed.update(NUM_RE.findall(ln))
    atext = Path(approved).read_text(encoding="utf-8")
    for m in re.finditer(r'^- Add: "(.*)"\s*$', atext, re.M):
        allowed.update(NUM_RE.findall(m.group(1)))
    rows, _ = outside_text(ctext)
    hits = 0
    for n, ln in rows:
        for tok in NUM_RE.findall(ln):
            if tok not in allowed:
                hits += 1
                print(f"line {n}: {tok} | {ln.strip()[:120]}")
    print(f"HITS {hits}")
    return 0 if hits == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
