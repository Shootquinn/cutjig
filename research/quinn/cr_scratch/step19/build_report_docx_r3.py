"""Build CoreCutterTestJig_Report.docx from research/quinn/cr_scratch/step19/build_source_r2.md (Step 19.8d layout rebuild).

Step 19.8d: copy of build_report_docx_r2.py; only change is the Figure 1 width (FIG1_W, the largest width that keeps
Figure 1 and its caption on page 1) and the text output docx_text_r3.md.

Step 19.8c changes against build_report_docx.py (19.4): source build_source_r2.md, text docx_text_r2.md; 19.8a figures
(Figure 1 cropped at 5.5 in; Figure A1 as two images (a) 5.55 in and (b) 6.5 in wide, each on its own portrait page by a
page break before it, under the one caption "Figure A1." after image (b); Figure B1 with the Kerf label); Table B1 header
widths; w:doNotAutoCompressPictures in word/settings.xml.

Copied from step14.9/build_review_docx.py and changed for the final report. House style (claude-docx-bundle/docx_style.md):
Letter, 1 in margins; Times New Roman 12 pt; body spacing before 0, after 4 pt, line 259/240; body paragraphs open with a
literal tab; title 14 pt bold centred; byline centred; level 1 headings "N. Title" 12 pt bold, underline, small caps;
captions italic, no tab; figures placed directly above their captions; tables below their captions as Word tables
(clear shading, header row bold, column widths equal cell widths); references APA 7, hanging indent 0.5 in, double spaced.
No paragraph ids (the build source has no comments).

Usage (repo root):
    python -X utf8 research/quinn/cr_scratch/step19/build_report_docx_r3.py [FIG1_W in]
Writes CoreCutterTestJig_Report.docx and step19/docx_text_r3.md (text extracted from the built DOCX).
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, Twips

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "build_source_r2.md"
DOCX = ROOT / "CoreCutterTestJig_Report.docx"
TEXT = HERE / "docx_text_r3.md"
FIG1_W = float(sys.argv[1]) if len(sys.argv) > 1 else 5.35
FIGS = {  # caption key: [(png, width in, page break before)], images in order directly above the caption
    "Figure 1.": [(HERE / "figures" / "figure1_jig.png", FIG1_W, False)],
    "Figure A1.": [(HERE / "figures" / "figureA1a_report_r2.png", 5.55, True),
                   (HERE / "figures" / "figureA1b_report_r2.png", 6.5, True)],
    "Figure B1.": [(HERE / "figures" / "figureB1_iris_section.png", 5.5, False)],
}
TITLE = "Core Cutter Test Jig Design Report"
TEXT_W = 9360  # twips, 6.5 in between 1 in margins
COLW = {  # relative column widths per header
    ("Class", "Part", "Count", "Material"): (2.2, 2.6, 0.9, 3.3),
    ("Part", "Count", "Function"): (2.6, 0.9, 5.0),
    ("Row", "Core holder reaction torque", "36 V trunk power"): (1.3, 3.6, 3.6),
}


def parse(text):
    """Blocks: (kind, payload). kinds: title, byline, heading, para, caption, table, ref."""
    lines = text.split("\n")
    blocks, in_refs, i = [], False, 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            blocks.append(("title", line[2:]))
            nxt = lines[i + 2].strip()
            blocks.append(("byline", nxt))
            i += 3
            continue
        if line.startswith("## "):
            h = line[3:]
            in_refs = h == "References"
            m = re.match(r"(\d+|Appendix [AB]) (.+)", h)
            blocks.append(("heading", f"{m.group(1)}. {m.group(2)}" if m else h))
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
            continue
        if re.match(r"^\*(Figure|Table) [A-Z]?\d+\..*\*$", line):
            blocks.append(("caption", line[1:-1]))
            i += 1
            continue
        blocks.append(("ref" if in_refs else "para", line))
        i += 1
    return blocks


def spacing(p, before=0, after=4, line=259 / 240):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line


def add_runs(p, text):
    """Markdown *italic* spans to italic runs."""
    for k, part in enumerate(re.split(r"\*([^*]+)\*", text)):
        if part:
            r = p.add_run(part)
            if k % 2:
                r.italic = True


def shade_clear(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "auto")
    tcPr.append(shd)


def add_table(doc, rows):
    head = tuple(rows[0])
    rel = COLW.get(head, tuple(1.0 for _ in head))
    widths = [int(TEXT_W * r / sum(rel)) for r in rel]
    t = doc.add_table(rows=len(rows), cols=len(head))
    t.style = doc.styles["Table Grid"]
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(w))
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            c = t.cell(ri, ci)
            c.width = Twips(widths[ci])
            shade_clear(c)
            p = c.paragraphs[0]
            spacing(p, 0, 0, 1.0)
            r = p.add_run(val)
            r.font.size = Pt(10)
            if ri == 0:
                r.bold = True
                trPr = t.rows[0]._tr.get_or_add_trPr()
                if trPr.find(qn("w:tblHeader")) is None:
                    th = OxmlElement("w:tblHeader")
                    th.set(qn("w:val"), "true")
                    trPr.append(th)
    after = doc.add_paragraph()
    spacing(after, 0, 4)
    return t


def build(blocks):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Twips(12240), Twips(15840)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Twips(1440))
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    st.element.rPr.rFonts.set(qn("w:cs"), "Times New Roman")
    for kind, val in blocks:
        if kind == "table":
            add_table(doc, val)
            continue
        if kind == "caption":
            key = val.split(" ", 2)
            key = f"{key[0]} {key[1]}"
            for path, w, brk in FIGS.get(key, []):
                fp = doc.add_paragraph()
                spacing(fp, 6, 2, 1.0)
                fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                fp.paragraph_format.keep_with_next = True
                fp.paragraph_format.page_break_before = brk
                fp.add_run().add_picture(str(path), width=Inches(w))
            p = doc.add_paragraph()
            spacing(p, 0, 6)
            if key.startswith("Table"):
                p.paragraph_format.keep_with_next = True
            p.add_run(val).italic = True
            continue
        p = doc.add_paragraph()
        if kind == "title":
            spacing(p)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.bold, r.font.size = True, Pt(14)
        elif kind == "byline":
            spacing(p, after=12)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run(val)
        elif kind == "heading":
            spacing(p, before=12)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(val)
            r.bold, r.font.small_caps, r.underline = True, True, True
        elif kind == "para":
            spacing(p)
            p.add_run("\t")
            add_runs(p, val)
        elif kind == "ref":
            spacing(p, 0, 0, 2.0)
            p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.first_line_indent = Inches(-0.5)
            add_runs(p, val)
    cp = doc.core_properties
    cp.title = TITLE
    cp.author = blocks[1][1].split(",")[0].strip()
    cp.last_modified_by = cp.author
    cp.comments = ""
    cp.subject = ""
    cp.keywords = ""
    cp.category = ""
    import datetime
    cp.created = cp.modified = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0, tzinfo=None)
    cp.revision = 1
    st_el = doc.settings.element
    if st_el.find(qn("w:doNotAutoCompressPictures")) is None:  # CT_Settings order: before these successors
        nxt = [c for c in st_el if c.tag.split("}")[1] in ("forceUpgrade", "captions", "readModeInkLockDown",
               "smartTagType", "schemaLibrary", "shapeDefaults", "doNotEmbedSmartTags", "decimalSymbol",
               "listSeparator")]
        el = OxmlElement("w:doNotAutoCompressPictures")
        nxt[0].addprevious(el) if nxt else st_el.append(el)
    doc.save(DOCX)


def extract():
    """Built DOCX to markdown, in document order: title #, headings ##, captions *..*, tables |..|."""
    d = Document(DOCX)
    body = d.element.body
    out = []
    tables = iter(d.tables)
    paras = {p._p: p for p in d.paragraphs}
    for el in body.iterchildren():
        if el.tag == qn("w:tbl"):
            t = next(tables)
            for k, row in enumerate(t.rows):
                out.append("| " + " | ".join(c.text for c in row.cells) + " |")
                if k == 0:
                    out.append("|" + "---|" * len(row.cells))
            out.append("")
            continue
        p = paras.get(el)
        if p is None:
            continue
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
            out.append(txt.lstrip("\t"))
        out.append("")
    TEXT.write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")


def main():
    blocks = parse(SOURCE.read_text(encoding="utf-8"))
    for key, imgs in FIGS.items():
        for path, _, _ in imgs:
            if not path.exists():
                raise SystemExit(f"missing figure {key} {path}")
    build(blocks)
    extract()
    n = {k: sum(1 for b in blocks if b[0] == k) for k in ("heading", "para", "caption", "table", "ref")}
    print(f"BUILD_OK {DOCX.name}: headings {n['heading']}, paragraphs {n['para']}, captions {n['caption']}, "
          f"tables {n['table']}, references {n['ref']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
