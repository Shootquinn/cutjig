"""Build report_outline_review.docx from report_outline.md (Step 14.9.4, r2).

Layout from Quinn's 16:51 master of 2026-12-20 (step14.9/report_outline_review_quinn_2026-12-20_1651.docx):
Letter, 1 in margins, Times New Roman 12 pt, spacing after 4 pt, line 259/240.
Title bold 14 pt centred; byline centred, 12 pt after; headings "N. Title" bold, small caps,
underlined, keep with next, 12 pt before; thesis paragraph tab-indented with no id; body
paragraphs tab-indented "ID. sentence"; caption lines italic, no tab. References in APA 7
with a 0.5 in hanging indent. Reader text only: HTML comments dropped. No Word comments and no
disposition table (r2 rule 4; the disposition is in step14.9_r2_comment_disposition.md).

Usage (repo root):
    python -X utf8 research/quinn/cr_scratch/step14.9/build_review_docx.py
Writes report_outline_review.docx and step14.9/review_docx_text.md (text extracted from the
built DOCX; each paragraph id is written as an HTML comment so the opener check compares the
sentence alone). Prints retired-name and internal-citation hit counts over the extracted text.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
OUTLINE = ROOT / "report_outline.md"
PLAN = ROOT / "report_test_plan.md"
DOCX = ROOT / "report_outline_review.docx"
TEXT = HERE / "review_docx_text.md"



def parse(text):
    """Return blocks: (kind, id, text). kinds: title, byline, heading, thesis, para, caption, ref."""
    lines = text.split("\n")
    blocks, in_refs = [], False
    for i, raw in enumerate(lines):
        line = raw.strip()
        if not line or line.startswith("<!--"):
            continue
        if line.startswith("# "):
            blocks.append(("title", None, line[2:]))
            continue
        if line.startswith("## "):
            h = line[3:]
            m = re.match(r"(\d+|Appendix [AB]) (.+)", h)
            in_refs = h == "References"
            blocks.append(("heading", None, f"{m.group(1)}. {m.group(2)}" if m else h))
            continue
        if in_refs:
            blocks.append(("ref", None, line))
            continue
        if re.match(r"^\*(Figure|Table) [A-Z]?\d+\..*\*$", line):
            blocks.append(("caption", None, line[1:-1]))
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        m = re.match(r"<!-- id: (P\d+\.\d+|PA\.\d+|PB\.\d+) ", nxt)
        if not m:
            raise SystemExit(f"report_outline.md:{i + 1}: paragraph with no id comment")
        pid = m.group(1)
        kind = {"P0.1": "byline", "P1.1": "thesis"}.get(pid, "para")
        blocks.append((kind, pid, line))
    return blocks


def spacing(p, before=0, after=4):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 259 / 240


def add_runs(p, text):
    """Markdown *italic* spans to italic runs."""
    for k, part in enumerate(re.split(r"\*([^*]+)\*", text)):
        if part:
            p.add_run(part).italic = True if k % 2 else None


def build(blocks):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(1))
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    for kind, pid, text in blocks:
        p = doc.add_paragraph()
        if kind == "title":
            spacing(p)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(text)
            r.bold, r.font.size = True, Pt(14)
        elif kind == "byline":
            spacing(p, after=12)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(text)
        elif kind == "heading":
            spacing(p, before=12)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(text)
            r.bold, r.font.small_caps, r.underline = True, True, True
        elif kind == "thesis":
            spacing(p)
            p.add_run("\t" + text)
        elif kind == "para":
            spacing(p)
            p.add_run(f"\t{pid}. ")
            add_runs(p, text)
        elif kind == "caption":
            spacing(p)
            p.add_run(text).italic = True
        elif kind == "ref":
            spacing(p)
            p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.first_line_indent = Inches(-0.5)
            add_runs(p, text)
    doc.save(DOCX)


def extract():
    """Built DOCX to markdown: headings ##, title #, ids as comments, italic as *..*, table rows |..|."""
    d = Document(DOCX)
    out, heads = [], 0
    for p in d.paragraphs:
        txt = "".join(f"*{r.text}*" if r.italic and r.text.strip() else r.text for r in p.runs)
        txt = txt.replace("**", "")
        if not txt.strip():
            continue
        first = p.runs[0]
        if first.bold and first.font.size == Pt(14):
            out.append("# " + txt.strip())
        elif first.bold and first.font.small_caps:
            out.append("## " + txt.strip())
        else:
            s = txt.lstrip("\t")
            m = re.match(r"(P\d+\.\d+|PA\.\d+|PB\.\d+)\. ", s)
            if m:
                s = f"<!-- {m.group(1)} --> " + s[m.end():]
            out.append(s)
        out.append("")
    for t in d.tables:
        for k, row in enumerate(t.rows):
            out.append("| " + " | ".join(c.text for c in row.cells) + " |")
            if k == 0:
                out.append("|" + "---|" * len(row.cells))
    TEXT.write_text("\n".join(out) + "\n", encoding="utf-8")
    return "\n".join(out)


def hits(text):
    plan = PLAN.read_text(encoding="utf-8")
    pats = dict(re.findall(r"^(P-[A-Z]+) {2,}(\S.+)$", plan, re.M))
    reader = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    res = {}
    for name in ("P-OLDNAME", "P-INTCITE"):
        res[name] = [l for l in reader.split("\n") if re.search(pats[name], l, re.I if name == "P-OLDNAME" else 0)]
    return res


def main():
    blocks = parse(OUTLINE.read_text(encoding="utf-8"))
    build(blocks)
    text = extract()
    n = {k: sum(1 for b in blocks if b[0] == k) for k in ("heading", "para", "caption", "ref")}
    print(f"BUILD_OK {DOCX.name}: headings {n['heading']}, id paragraphs {n['para']}, captions {n['caption']}, references {n['ref']}")
    bad = 0
    for name, rows in hits(text).items():
        print(f"{name} hits {len(rows)}")
        for r in rows:
            print("  " + r)
        bad += len(rows)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
