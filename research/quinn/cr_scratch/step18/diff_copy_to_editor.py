"""Line diff of two report markdown files, each row tagged with its paragraph id.

Usage:
    python -X utf8 diff_copy_to_editor.py OLD NEW --out OUT.md

difflib.SequenceMatcher on lines. Each changed, added or cut line is one row.
A replace block pairs old and new lines in order; extra lines are cut (old) or
added (new). The id is the paragraph id from the nearest `<!-- id: Pn.m` comment
at or below the line, in the file the line comes from (NEW for changed and
added, OLD for cut). A line inside a locked span is tagged LOCKED (span id).
Lines that are HTML comments only go to a separate table.

Writes OUT with a counts block and the two tables. Prints the counts.
Exit 0 on a written report.
"""
import argparse
import difflib
import re
import sys

ID_RE = re.compile(r"<!--\s*id:\s*([^\s|]+)")
OPEN_RE = re.compile(r"^\s*<!--\s*LOCKED\s+(\S+)\s*-->\s*$")
CLOSE_RE = re.compile(r"^\s*<!--\s*/LOCKED\s+(\S+)\s*-->\s*$")
COMMENT_ONLY_RE = re.compile(r"^\s*(<!--.*?-->\s*)+$")


def read_lines(path):
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read().replace("\r\n", "\n")
    return text.split("\n")


def tag_lines(lines):
    """Return per-line (para_id, locked_span) lists."""
    n = len(lines)
    ids = [""] * n
    nxt = ""
    for i in range(n - 1, -1, -1):
        m = ID_RE.search(lines[i])
        if m:
            nxt = m.group(1)
        ids[i] = nxt or "none"
    locked = [""] * n
    cur = None
    for i, ln in enumerate(lines):
        if OPEN_RE.match(ln):
            cur = OPEN_RE.match(ln).group(1)
            continue
        if CLOSE_RE.match(ln):
            cur = None
            continue
        if cur:
            locked[i] = cur
    return ids, locked


def cell(s):
    return s.replace("|", "\\|").strip() if s else ""


def bq(s):
    return f"`{cell(s)}`" if s.strip() else ""


def is_comment(s):
    return bool(COMMENT_ONLY_RE.match(s))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    old = read_lines(a.old)
    new = read_lines(a.new)
    oid, olock = tag_lines(old)
    nid, nlock = tag_lines(new)

    rows = []  # (kind, oi, ni)
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        if op == "replace":
            k = min(i2 - i1, j2 - j1)
            for t in range(k):
                rows.append(("changed", i1 + t, j1 + t))
            for t in range(i1 + k, i2):
                rows.append(("cut", t, None))
            for t in range(j1 + k, j2):
                rows.append(("added", None, t))
        elif op == "delete":
            for t in range(i1, i2):
                rows.append(("cut", t, None))
        elif op == "insert":
            for t in range(j1, j2):
                rows.append(("added", None, t))

    text_rows, comment_rows = [], []
    for kind, oi, ni in rows:
        before = old[oi] if oi is not None else ""
        after = new[ni] if ni is not None else ""
        if ni is not None:
            pid, lk = nid[ni], nlock[ni]
        else:
            pid, lk = oid[oi], olock[oi]
        if oi is not None and olock[oi]:
            lk = lk or olock[oi]
        idtag = pid + (f" LOCKED ({lk})" if lk else "")
        r = {
            "kind": kind,
            "cl": "" if oi is None else str(oi + 1),
            "el": "" if ni is None else str(ni + 1),
            "id": idtag,
            "locked": bool(lk),
            "before": before,
            "after": after,
        }
        comment = all(is_comment(s) or s.strip() == "" for s in (before, after)) and (
            is_comment(before) or is_comment(after)
        )
        (comment_rows if comment else text_rows).append(r)

    cnt = {k: sum(1 for r in text_rows if r["kind"] == k) for k in ("changed", "added", "cut")}
    nlocked = sum(1 for r in text_rows + comment_rows if r["locked"])

    out = []
    out.append(f"Counts (MEASURED): text rows {len(text_rows)}; changed {cnt['changed']}; "
               f"added {cnt['added']}; cut {cnt['cut']}; locked rows {nlocked}; "
               f"comment-only rows {len(comment_rows)}")
    out.append("")
    out.append("| # | copy line | editor line | id | kind | before | after |")
    out.append("|---|---|---|---|---|---|---|")
    for i, r in enumerate(text_rows, 1):
        out.append(f"| {i} | {r['cl']} | {r['el']} | {r['id']} | {r['kind']} | "
                   f"{cell(r['before'])} | {cell(r['after'])} |")
    out.append("")
    out.append("HTML comment-only changes:")
    out.append("")
    out.append("| # | copy line | editor line | id | kind | before | after |")
    out.append("|---|---|---|---|---|---|---|")
    for i, r in enumerate(comment_rows, 1):
        out.append(f"| C{i} | {r['cl']} | {r['el']} | {r['id']} | {r['kind']} | "
                   f"{bq(r['before'])} | {bq(r['after'])} |")
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print(out[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
