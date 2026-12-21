"""Step 15.1: rebuild report_outline.md from Quinn's DOCX, word for word.

Reads report_outline_review.docx (python-docx) and `git show HEAD:report_outline.md`.
Writes report_outline.md: title, header comment, headings in the HEAD form, and every
DOCX body paragraph (byline, thesis, id paragraphs, captions, References entries) alone
in its own LOCKED span. Under each id paragraph: the HEAD id comment (id, covers, facts
unchanged; notes replaced). Under each caption: the HEAD caption comment, with a
"Body claim" naming a cut id removed. Quinn's "(Claude: ..." direction paragraph is not
written.

Verify pass: re-reads the DOCX and compares each locked span (asterisks removed) with
its cleaned paragraph. Prints span count, mismatch count, cut ids with HEAD covers, and
ids whose text differs from HEAD (both texts).

Also writes research/quinn/cr_scratch/step15_r2/docx_text.md with --docx-text.

Usage:
    python -X utf8 research/quinn/cr_scratch/step15_r2/rebuild_outline_from_docx.py [--docx-text]
Exit 0 when the verify pass reads 0 mismatches, 1 otherwise.
"""
import re
import subprocess
import sys
from pathlib import Path

import docx

ROOT = Path(__file__).resolve().parents[4]
DOCX = ROOT / "report_outline_review.docx"
OUT = ROOT / "report_outline.md"
DOCX_TEXT = ROOT / "research/quinn/cr_scratch/step15_r2/docx_text.md"
NOTES = "DOCX final with grammar fix 2026-12-21, locked"
HEADER = ("<!-- Step 15 rebuild from Quinn's final DOCX (grammar fix P3.3, P6.3, 2026-12-21), word for word; every body "
          "paragraph locked; contract: the report test plan. -->")

ID_PREFIX = re.compile(r"^(P[0-9A-Z]+\.\d+)\. ")
H_NUM = re.compile(r"^(\d+)\. (.+)$")
H_APP = re.compile(r"^Appendix ([A-Z])\. (.+)$")
CAPTION = re.compile(r"^(Figure|Table) ([0-9A-Z]+)\. ")
ID_COMMENT = re.compile(r"^<!-- id: (\S+) \| covers: (.*?) \| facts: (.*?)( \| .*)? -->$")
CAP_COMMENT = re.compile(r"^<!-- (Figure|Table) ([0-9A-Z]+) .*-->$")
BODY_CLAIM = re.compile(r" ?Body claims? (.+?)\.(?= -->$)")
ID_TOKEN = re.compile(r"P[0-9A-Z]+\.\d+")


def markup(par):
    """Paragraph text with italic runs as *...* (adjacent italic runs merged)."""
    parts, buf = [], []
    for r in par.runs:
        if r.italic:
            buf.append(r.text)
        else:
            if buf:
                parts.append("*" + "".join(buf) + "*")
                buf = []
            parts.append(r.text)
    if buf:
        parts.append("*" + "".join(buf) + "*")
    return "".join(parts)


def clean(text):
    """Leading tab, id prefix and trailing spaces removed; returns (id or None, text)."""
    if text.startswith("\t"):
        text = text[1:]
    m = ID_PREFIX.match(text)
    pid = None
    if m:
        pid = m.group(1)
        text = text[m.end():]
    return pid, text.rstrip(" ")


def heading(text):
    m = H_NUM.match(text)
    if m:
        return f"## {m.group(1)} {m.group(2)}"
    m = H_APP.match(text)
    if m:
        return f"## Appendix {m.group(1)} {m.group(2)}"
    if text == "References":
        return "## References"
    return None


def read_docx():
    """Items: ('title', text) ('heading', md) ('body', kind, id, markup, plain)."""
    d = docx.Document(str(DOCX))
    items = []
    section = None
    for i, p in enumerate(d.paragraphs):
        raw = p.text
        if not raw.strip():
            continue
        if i == 0:
            items.append(("title", raw.strip()))
            continue
        if not raw.startswith("\t"):
            h = heading(raw.strip())
            if h:
                section = h
                items.append(("heading", h))
                continue
        if raw.lstrip("\t").startswith("(Claude:"):
            continue  # Quinn's direction paragraph, not text
        _, plain = clean(raw)
        pid, md = clean(markup(p))
        if section is None:
            kind, pid = "byline", "P0.1"
        elif CAPTION.match(plain):
            kind = "caption"
            m = CAPTION.match(plain)
            pid = f"{m.group(1)} {m.group(2)}"
        elif section == "## References":
            kind = "reference"
        elif pid is None and section == "## 1 Thesis Statement":
            kind, pid = "thesis", "P1.1"
        else:
            kind = "id"
        items.append(("body", kind, pid, md, plain))
    return items


def read_head():
    text = subprocess.run(["git", "show", "HEAD:report_outline.md"], cwd=ROOT,
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout
    lines = text.splitlines()
    ids, caps = {}, {}
    for n, line in enumerate(lines):
        m = ID_COMMENT.match(line)
        if m:
            ids[m.group(1)] = {"covers": m.group(2), "facts": m.group(3),
                               "text": lines[n - 1].replace("*", ""), "order": len(ids)}
            continue
        m = CAP_COMMENT.match(line)
        if m:
            caps[f"{m.group(1)} {m.group(2)}"] = line
    return ids, caps


def expand(claim):
    """Ids named in a Body claim phrase ('P1.1', 'PA.1 to PA.9', 'PB.8, PB.10')."""
    return ID_TOKEN.findall(claim)


def build(items, head_ids, head_caps):
    docx_ids = {it[2] for it in items if it[0] == "body" and it[1] in ("id", "byline", "thesis")}
    cut = [k for k in head_ids if k not in docx_ids]
    out = []
    k = 0
    for it in items:
        if it[0] == "title":
            out += [f"# {it[1]}", "", HEADER, ""]
            continue
        if it[0] == "heading":
            out += [it[1], ""]
            continue
        _, kind, pid, md, _ = it
        k += 1
        out += [f"<!-- LOCKED L{k} -->", md, f"<!-- /LOCKED L{k} -->"]
        if kind in ("id", "byline", "thesis"):
            h = head_ids.get(pid)
            if h is None:
                out.append(f"<!-- id: {pid} | covers: none | facts: none | {NOTES} -->")
            else:
                out.append(f"<!-- id: {pid} | covers: {h['covers']} | facts: {h['facts']} | {NOTES} -->")
        elif kind == "caption" and pid in head_caps:
            c = head_caps[pid]
            m = BODY_CLAIM.search(c)
            if m and any(x in cut for x in expand(m.group(1))):
                c = c[:m.start()] + c[m.end():]
            out.append(c)
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n", cut


def verify(head_ids, cut):
    """Re-read the DOCX and the written outline; compare span by span."""
    items = [it for it in read_docx() if it[0] == "body"]
    lines = OUT.read_text(encoding="utf-8").splitlines()
    spans, cur = [], None
    for line in lines:
        m = re.match(r"^<!-- LOCKED (L\d+) -->$", line)
        if m:
            cur = []
            continue
        if re.match(r"^<!-- /LOCKED (L\d+) -->$", line):
            spans.append("\n".join(cur))
            cur = None
            continue
        if cur is not None:
            cur.append(line)
    mism = []
    for n, (it, sp) in enumerate(zip(items, spans), 1):
        if sp.replace("*", "") != it[4]:
            mism.append((n, it[2], sp, it[4]))
    if len(items) != len(spans):
        mism.append(("count", f"docx {len(items)}", f"spans {len(spans)}", ""))
    print(f"spans: {len(spans)}")
    print(f"mismatches: {len(mism)}")
    for m in mism:
        print("  MISMATCH", m)
    kinds = {}
    for it in items:
        kinds[it[1]] = kinds.get(it[1], 0) + 1
    print("span kinds:", kinds)
    print(f"cut ids ({len(cut)}):")
    for c in cut:
        print(f"  {c} | covers: {head_ids[c]['covers']}")
    changed = []
    for it in items:
        if it[1] in ("id", "byline", "thesis") and it[2] in head_ids:
            if head_ids[it[2]]["text"] != it[4]:
                changed.append((it[2], head_ids[it[2]]["text"], it[4]))
    print(f"changed-text ids ({len(changed)}):")
    for pid, before, after in changed:
        print(f"  {pid}\n    HEAD: {before}\n    DOCX: {after}")
    print("Claude direction paragraph in outline:", "(Claude:" in OUT.read_text(encoding="utf-8"))
    return len(mism)


def docx_text(items):
    out = []
    for it in items:
        if it[0] == "title":
            out += [f"# {it[1]}", ""]
        elif it[0] == "heading":
            out += [it[1], ""]
        else:
            out += [it[3], ""]
    DOCX_TEXT.write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
    print(f"wrote {DOCX_TEXT.relative_to(ROOT)}")


def main():
    items = read_docx()
    head_ids, head_caps = read_head()
    text, cut = build(items, head_ids, head_caps)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)}")
    if "--docx-text" in sys.argv:
        docx_text(items)
    return 0 if verify(head_ids, cut) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
