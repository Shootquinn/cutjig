"""Fact-Checker copy of a report markdown file.

Usage:
    python -X utf8 make_factcheck_input.py IN --out OUT [--keep L48,L49,...]

Removes every locked span (marker lines and the text between them) except the
spans named by --keep (their marker lines go, their text stays). Removes every
HTML comment, single-line and multi-line. Keeps headings, captions and support
text. Each kept non-blank line gets the prefix `[Lnnn] `, its line number in IN.
Runs of blank lines become one blank line.

Self-check: no sentence of 6 or more words from a removed span appears in OUT
(whitespace-normalised substring match); each --keep span is present in OUT.
Exit 0 PASS; exit 1 on a hit or a missing kept span (listed on stdout);
exit 2 on a malformed marker or an unknown --keep id.
"""
import argparse
import re
import sys

OPEN_RE = re.compile(r"^\s*<!--\s*LOCKED\s+(\S+)\s*-->\s*$")
CLOSE_RE = re.compile(r"^\s*<!--\s*/LOCKED\s+(\S+)\s*-->\s*$")
SENT_RE = re.compile(r"(?<=[.!?])\s+")


def norm(s):
    return re.sub(r"\s+", " ", s.replace("*", "")).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("--out", required=True)
    ap.add_argument("--keep", default="")
    a = ap.parse_args()
    keep = [k for k in a.keep.split(",") if k]

    with open(a.inp, encoding="utf-8", newline="") as f:
        lines = f.read().replace("\r\n", "\n").split("\n")

    # 1. spans
    spans = {}  # id -> list of line indexes (text)
    drop = set()
    cur = None
    for i, ln in enumerate(lines):
        mo, mc = OPEN_RE.match(ln), CLOSE_RE.match(ln)
        if mo:
            if cur:
                print(f"MALFORMED: open {mo.group(1)} inside {cur} at line {i+1}")
                return 2
            cur = mo.group(1)
            spans[cur] = []
            drop.add(i)
        elif mc:
            if cur != mc.group(1):
                print(f"MALFORMED: close {mc.group(1)} at line {i+1}, open {cur}")
                return 2
            cur = None
            drop.add(i)
        elif cur:
            spans[cur].append(i)
    if cur:
        print(f"MALFORMED: span {cur} not closed")
        return 2
    for k in keep:
        if k not in spans:
            print(f"UNKNOWN KEEP: {k}")
            return 2
    removed = [s for s in spans if s not in keep]
    for s in removed:
        drop.update(spans[s])

    # 2. comments (single and multi-line), on the kept lines
    kept = []  # (lineno, text)
    in_comment = False
    for i, ln in enumerate(lines):
        if i in drop:
            continue
        out, pos = "", 0
        had_comment = in_comment
        while pos < len(ln):
            if in_comment:
                e = ln.find("-->", pos)
                if e < 0:
                    pos = len(ln)
                else:
                    in_comment = False
                    pos = e + 3
            else:
                b = ln.find("<!--", pos)
                if b < 0:
                    out += ln[pos:]
                    pos = len(ln)
                else:
                    out += ln[pos:b]
                    in_comment = True
                    had_comment = True
                    pos = b + 4
        if had_comment and not out.strip():
            continue  # comment-only line: drop, leave no blank
        kept.append((i + 1, out.rstrip() if had_comment else ln))

    # 3. write with prefixes, one blank between blocks
    out_lines = []
    for n, t in kept:
        if t.strip() == "":
            if out_lines and out_lines[-1] != "":
                out_lines.append("")
        else:
            out_lines.append(f"[L{n:03d}] {t}")
    while out_lines and out_lines[-1] == "":
        out_lines.pop()
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out_lines) + "\n")

    # 4. self-check
    body = norm(" ".join(re.sub(r"^\[L\d+\] ", "", x) for x in out_lines))
    hits = []
    for s in removed:
        text = " ".join(lines[i] for i in spans[s])
        for sent in SENT_RE.split(text):
            sn = norm(sent)
            if len(sn.split()) >= 6 and sn in body:
                hits.append((s, sn))
    missing = [k for k in keep if norm(" ".join(lines[i] for i in spans[k])) not in body]
    nonblank = sum(1 for x in out_lines if x)
    print(f"spans removed {len(removed)}; spans kept {len(keep)}; lines out {nonblank}; "
          f"hits {len(hits)}; kept spans missing {len(missing)}")
    for s, sn in hits:
        print(f"HIT {s}: {sn}")
    for k in missing:
        print(f"MISSING KEEP {k}")
    return 1 if hits or missing else 0


if __name__ == "__main__":
    sys.exit(main())
