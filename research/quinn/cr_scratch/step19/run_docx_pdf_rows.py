"""Step 19.5: DOCX and PDF rows of report_test_plan.md, each detector gated by its zero and known-bad control.

Rows: FB-01 to FB-14 (FB-11 runs on the build source in run_report_tests.py), PQ-08, PQ-14, SR-07, SR-08,
CS-09 and CS-10 on DOCX and PDF text, WD-A2 (script part), WD-A3 (DOCX and PDF text). CA-02 is a reader row.
Step 20 D1: consecutive pictures directly above one figure caption form one figure (Figure A1 (a), (b), 19.8 ruling);
a picture with no figure caption below it fails WD-A3; WD-A2 compares each picture to its file in FIG_FILES.

Controls are built in a temp folder: zero_md.docx (zero.md, author "Quinn Morley"), zero.docx (zero.md plus a figure,
two tables and a reference, house style), bad.docx (one planted defect per detector, address in the core properties),
and their PDFs from LibreOffice. A detector's result counts only when its zero control reads 0 and its known-bad control
fires on the planted defect.

Usage (repo root):
    python -X utf8 research/quinn/cr_scratch/step19/run_docx_pdf_rows.py --report PATH
Exit 0: controls PASS and no A-mode FAIL. Exit 1 otherwise.
"""
import argparse
import hashlib
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, Twips
from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
CR = REPO / "research" / "quinn" / "cr_scratch"
DOCX = REPO / "CoreCutterTestJig_Report.docx"
PDF = REPO / "CoreCutterTestJig_Report.pdf"
PLAN = REPO / "report_test_plan.md"
ZERO_MD = CR / "step13_controls" / "zero.md"
SOFFICE = r"C:\Program Files\LibreOffice\program\soffice.com"
PDFFONTS = shutil.which("pdffonts")
A1_PARTS = (HERE / "figures" / "figureA1a_report_r2.png", HERE / "figures" / "figureA1b_report_r2.png")
FIG_FILES = {  # caption key: (picture files top to bottom above the caption, macro or build script)
    "Figure 1": ((HERE / "figures" / "figure1_jig.png",), HERE / "figures" / "figure1_jig.FCMacro"),
    "Figure A1": (A1_PARTS, HERE / "figures" / "build_figureA1_report_r2.py"),     # 19.8 ruling: (a), (b), one caption
    "Figure B1": ((HERE / "figures" / "figureB1_iris_section.png",), HERE / "figures" / "figureB1_iris_section.FCMacro"),
}
A1B_OLD = HERE / "figures" / "figureA1b_report.png"     # 19.8a image (b), superseded by r2: known-bad file
BYLINE = "Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary"
HEAD_RE = re.compile(r"^(?:\d+(?:\.\d+)*\.?|Appendix [A-Z]\.?)\s+[A-Z][^.]*$")
NUM_HEAD_OK = re.compile(r"^(?:\d+(?:\.\d+)*\.|Appendix [A-Z]\.)\s")
CAPTION_RE = re.compile(r"^(Figure|Table) ([A-Z]?\d+)\.\s")
CALLOUT_RE = re.compile(r"\b(Figure|Table) ([A-Z]?\d+)\b")
PQ14 = ["**", "##", "[cite", "TBD", "xx-xx", "[Describe", "<!--", "-->"]
PTAG = re.compile(r"</?p\b[^>]*>", re.I)


def load_runner():
    spec = importlib.util.spec_from_file_location("rrt", CR / "step16" / "run_report_tests.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RT = load_runner()
P = RT.Plan(str(PLAN))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- DOCX model

class Para:
    def __init__(self, p, role):
        self.p, self.role, self.text = p, role, p.text
        self.pic = bool(p._p.findall(".//" + qn("w:drawing")))


def model(path):
    d = Document(str(path))
    paras, roles, nonempty, in_refs = [], [], 0, False
    for p in d.paragraphs:
        t = p.text
        pic = bool(p._p.findall(".//" + qn("w:drawing")))
        if not t.strip() and not pic:
            role = "empty"
        elif pic:
            role = "picture"
        else:
            nonempty += 1
            s = t.strip()
            if nonempty == 1:
                role = "title"
            elif nonempty == 2:
                role = "byline"
            elif s == "References":
                role, in_refs = "heading", True
            elif HEAD_RE.match(s) and len(s) < 80:
                role, in_refs = "heading", False
            elif CAPTION_RE.match(s):
                role = "caption"
            elif in_refs:
                role = "ref"
            else:
                role = "body"
        paras.append(Para(p, role))
    cells = []
    for ti, t in enumerate(d.tables):
        for ri, row in enumerate(t.rows):
            for c in row.cells:
                for cp in c.paragraphs:
                    cells.append((ti, ri, cp))
    normal = d.styles["Normal"].font
    return {"doc": d, "paras": paras, "cells": cells, "nfont": normal.name, "nsize": normal.size, "path": Path(path)}


def docx_text(m):
    return [p.text for p in m["paras"] if p.text.strip()] + [cp.text for _, _, cp in m["cells"] if cp.text.strip()]


def eff_font(r, m):
    return r.font.name or m["nfont"], r.font.size or m["nsize"]


def text_runs(p):
    return [r for r in p.runs if r.text.strip()]


def spacing_attrs(p):
    sp = p._p.pPr.find(qn("w:spacing")) if p._p.pPr is not None else None
    if sp is None:
        return {}
    return {k.split("}")[1]: v for k, v in sp.attrib.items()}


def ind_attrs(p):
    ind = p._p.pPr.find(qn("w:ind")) if p._p.pPr is not None else None
    return {} if ind is None else {k.split("}")[1]: v for k, v in ind.attrib.items()}


# ---------------------------------------------------------------- detectors (return list of hits)

def fb01(docx, pdf):
    h = []
    for f in (docx, pdf):
        if not Path(f).exists():
            h.append(f"missing {Path(f).name}")
    if h:
        return h
    meta = PdfReader(str(pdf)).metadata or {}
    if meta.get("/Creator") != "Writer" or "LibreOffice" not in str(meta.get("/Producer", "")):
        h.append(f"PDF not exported by LibreOffice Writer: Creator {meta.get('/Creator')}, Producer {meta.get('/Producer')}")
    title = Document(str(docx)).core_properties.title
    if str(meta.get("/Title", "")) != title:
        h.append(f"PDF title {meta.get('/Title')!r} differs from DOCX title {title!r}")
    if Path(pdf).stat().st_mtime < Path(docx).stat().st_mtime:
        h.append("PDF older than DOCX")
    return h


def fb02(m):
    h = []
    for s in m["doc"].sections:
        vals = (s.page_width.twips, s.page_height.twips, s.left_margin.twips, s.right_margin.twips,
                s.top_margin.twips, s.bottom_margin.twips)
        if vals != (12240, 15840, 1440, 1440, 1440, 1440):
            h.append(f"section setup {vals}")
    return h


def fb03(m):
    h = []
    for p in m["paras"]:
        if p.role != "body":
            continue
        sp = spacing_attrs(p.p)
        if (sp.get("before"), sp.get("after"), sp.get("line"), sp.get("lineRule")) != ("0", "80", "259", "auto"):
            h.append(f"spacing {sp} | {p.text[:50]}")
        for r in text_runs(p.p):
            f, s = eff_font(r, m)
            if f != "Times New Roman" or s != Pt(12):
                h.append(f"font {f} {s.pt if s else None} | {r.text[:40]}")
    return h


def fb04(m):
    h = []
    for p in m["paras"]:
        if p.role == "body" and not p.text.startswith("\t"):
            h.append(f"body without tab | {p.text[:50]}")
        if p.role in ("title", "byline", "heading", "caption", "ref") and p.text.startswith("\t"):
            h.append(f"{p.role} with tab | {p.text[:50]}")
    for _, _, cp in m["cells"]:
        if cp.text.startswith("\t"):
            h.append(f"table cell with tab | {cp.text[:50]}")
    with zipfile.ZipFile(m["path"]) as z:
        for n in ("word/document.xml", "word/styles.xml"):
            k = z.read(n).decode("utf-8").count("w:firstLine=")
            if k:
                h.append(f"{n}: {k} firstLine indent")
    return h


def fb05(m):
    h = []
    titles = [p for p in m["paras"] if p.role != "empty" and any(
        r.bold and eff_font(r, m)[1] == Pt(14) for r in text_runs(p.p))]
    if len(titles) != 1:
        h.append(f"14 pt bold paragraphs: {len(titles)}")
    t = [p for p in m["paras"] if p.role == "title"][0]
    for r in text_runs(t.p):
        f, s = eff_font(r, m)
        if not (r.bold and s == Pt(14) and f == "Times New Roman"):
            h.append(f"title run {f} {s.pt if s else None} bold {r.bold}")
    return h


def is_u_single(r):
    u = r._r.rPr.find(qn("w:u")) if r._r.rPr is not None else None
    return u is not None and u.get(qn("w:val")) == "single"


def fb06(m):
    h = []
    for p in m["paras"]:
        if p.role != "heading":
            continue
        for r in text_runs(p.p):
            f, s = eff_font(r, m)
            if not (r.bold and r.font.small_caps and is_u_single(r) and s == Pt(12) and f == "Times New Roman"):
                h.append(f"heading run bold {r.bold} smallcaps {r.font.small_caps} underline {is_u_single(r)} "
                         f"{f} {s.pt if s else None} | {p.text}")
    return h


def fb07(m):
    h, levels = [], []
    for p in m["paras"]:
        if p.role != "heading" or p.text.strip() == "References":
            continue
        s = p.text.strip()
        if not NUM_HEAD_OK.match(s):
            h.append(f"numbered heading without a period after its number | {s}")
        num = re.match(r"^(\d+(?:\.\d+)*)", s)
        lvl = len(num.group(1).split(".")) if num else 1
        levels.append(lvl)
        if lvl > 4:
            h.append(f"heading below level 4 | {s}")
    return h, levels


def fb08(m):
    h = []
    for p in m["paras"]:
        if p.role in ("body", "byline", "caption", "ref"):
            for r in text_runs(p.p):
                if r.bold:
                    h.append(f"bold in {p.role} | {r.text[:40]}")
    for ti, ri, cp in m["cells"]:
        if ri > 0:
            for r in text_runs(cp):
                if r.bold:
                    h.append(f"bold in table {ti + 1} row {ri} | {r.text[:40]}")
    return h


def fb09(m):
    out = []
    for p in m["paras"]:
        for r in text_runs(p.p):
            if r.italic:
                reason = {"caption": "KEEP: caption label (the italic rule governs emphasis in running text)",
                          "ref": "KEEP: title of a work (APA 7 reference entry)"}.get(p.role, "CANDIDATE")
                out.append((p.role, r.text, reason))
    for ti, ri, cp in m["cells"]:
        for r in text_runs(cp):
            if r.italic:
                out.append((f"table {ti + 1}", r.text, "CANDIDATE"))
    return out


def fb10(m):
    h = []
    for ti, t in enumerate(m["doc"].tables):
        grid = [int(g.get(qn("w:w"))) for g in t._tbl.tblGrid.findall(qn("w:gridCol"))]
        for ri, row in enumerate(t.rows):
            for ci, tc in enumerate(row._tr.findall(qn("w:tc"))):
                pr = tc.tcPr
                shd = pr.find(qn("w:shd")) if pr is not None else None
                if shd is None or shd.get(qn("w:val")) != "clear":
                    h.append(f"table {ti + 1} r{ri} c{ci} shading {None if shd is None else shd.get(qn('w:val'))}")
                w = pr.find(qn("w:tcW")) if pr is not None else None
                if w is None or ci >= len(grid) or int(w.get(qn("w:w"))) != grid[ci]:
                    h.append(f"table {ti + 1} r{ri} c{ci} width {None if w is None else w.get(qn('w:w'))} grid "
                             f"{grid[ci] if ci < len(grid) else None}")
        for c in t.rows[0].cells:
            for r in text_runs(c.paragraphs[0]):
                if not r.bold:
                    h.append(f"table {ti + 1} header not bold | {r.text}")
    return h


def fb12(m):
    h = []
    refs = [p for p in m["paras"] if p.role == "ref"]
    for p in refs:
        ind, sp = ind_attrs(p.p), spacing_attrs(p.p)
        if ind.get("left") != "720" or ind.get("hanging") != "720":
            h.append(f"indent {ind} | {p.text[:40]}")
        if (sp.get("line"), sp.get("lineRule")) != ("480", "auto"):
            h.append(f"spacing {sp} | {p.text[:40]}")
    keys = [p.text.strip().casefold() for p in refs]
    if keys != sorted(keys):
        h.append("entries not alphabetical: " + "; ".join(k[:20] for k in keys))
    return h, [p.text for p in refs]


def fb13(m, expect=BYLINE):
    b = [p for p in m["paras"] if p.role == "byline"][0].text
    h = []
    if b != expect:
        h.append(f"byline {b!r}")
    for k in ("P-EMAIL", "P-PRIVATE"):
        h += [f"{k} {x.group(0)}" for x in P.rx[k].finditer(b)]
    return h


def pdf_text(pdf):
    return "\n".join((pg.extract_text() or "") for pg in PdfReader(str(pdf)).pages)


def pdf_fonts(pdf):
    out = subprocess.run([PDFFONTS, str(pdf)], capture_output=True, text=True).stdout.splitlines()
    rows = []
    for line in out[2:]:
        tk = line.split()
        if len(tk) >= 6:
            rows.append((tk[0], tk[-5]))
    return rows


def word_pages(docx):
    ps = ("$w=New-Object -ComObject Word.Application;$w.Visible=$false;"
          f"$d=$w.Documents.Open('{Path(docx)}',$false,$true);$n=$d.ComputeStatistics(2);"
          "$d.Close(0);$w.Quit();Write-Output $n")
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, timeout=120)
    try:
        return int(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return None


def fb14(pdf, wpages):
    h = []
    txt = pdf_text(pdf)
    if len(txt.strip()) < 20:
        h.append("PDF text does not extract")
    fonts = pdf_fonts(pdf)
    if not any("TimesNewRoman" in n for n, _ in fonts):
        h.append("no Times New Roman font")
    for n, emb in fonts:
        if emb != "yes":
            h.append(f"font not embedded {n}")
        if "TimesNewRoman" not in n:
            h.append(f"non-Times font {n}")
    n = len(PdfReader(str(pdf)).pages)
    if wpages != n:
        h.append(f"PDF pages {n}, Word pages {wpages}")
    return h, fonts, n


def scan(name, texts, skip_delim=False):
    hits = []
    for t in texts:
        for line in t.split("\n"):
            if skip_delim and RT.TABLE_DELIM_RE.match(line):
                continue
            for x in P.rx[name].finditer(line):
                hits.append((x.group(0), line.strip()[:90]))
    return hits


def pq14(texts):
    hits = []
    for t in texts:
        for line in t.split("\n"):
            for s in PQ14:
                if s in line:
                    hits.append((s, line.strip()[:90]))
            for x in PTAG.finditer(line):
                hits.append((x.group(0), line.strip()[:90]))
    return hits


def docx_props_text(path):
    with zipfile.ZipFile(path) as z:
        props = {n: z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.startswith("docProps/") and n.endswith(".xml")}
        other = {n: z.read(n).decode("utf-8", "replace") for n in z.namelist()
                 if n.endswith(".xml") or n.endswith(".rels") and not n.startswith("docProps/")}
    return props, other


def pdf_meta_text(pdf):
    r = PdfReader(str(pdf))
    meta = r.metadata or {}
    parts = [f"{k} {v}" for k, v in meta.items()]
    try:
        x = r.xmp_metadata
        if x is not None:
            parts.append(x.stream.get_data().decode("utf-8", "replace"))
    except Exception:
        pass
    return "\n".join(parts)


def privacy_hits(docx, pdf):
    """SR-07 and SR-08 on the four DOCX/PDF targets: DOCX text, DOCX properties, PDF text, PDF metadata."""
    m = model(docx)
    props, other = docx_props_text(docx)
    targets = {"DOCX text": docx_text(m), "DOCX core and app properties": list(props.values()),
               "DOCX other XML parts": list(other.values())}
    if pdf is not None:
        targets["PDF text"] = [pdf_text(pdf)]
        targets["PDF metadata"] = [pdf_meta_text(pdf)]
    return {k: {"P-EMAIL": scan("P-EMAIL", v), "P-PRIVATE": scan("P-PRIVATE", v)} for k, v in targets.items()}


def callouts(texts):
    caps, calls = set(), set()
    for t in texts:
        for line in t.split("\n"):
            s = line.strip()
            c = CAPTION_RE.match(s)
            if c:
                caps.add(f"{c.group(1)} {c.group(2)}")
                s = s[c.end():]
            for x in CALLOUT_RE.finditer(s):
                calls.add(f"{x.group(1)} {x.group(2)}")
    return caps, calls


def wd_a3(m=None, pdftxt=None):
    texts = docx_text(m) if m is not None else [pdftxt]
    caps, calls = callouts(texts)
    h = [f"call-out to missing {c}" for c in sorted(calls - caps)]
    h += [f"never called out: {c}" for c in sorted(caps - calls) if c != "Table 1"]
    if "Table 1" in calls:
        h.append("Table 1 called out")
    if m is not None:
        figs = sum(1 for c in caps if c.startswith("Figure"))
        groups, orphans = picture_groups(m)
        pics = sum(len(g) for g, _ in groups)
        tabs = sum(1 for c in caps if c.startswith("Table"))
        h += [f"picture with no caption: {len(g)} picture(s) above '{nxt}'" for g, nxt in orphans]
        if figs != len(groups):
            h.append(f"figure captions {figs}, captioned picture groups {len(groups)} ({pics} pictures)")
        if tabs != len(m["doc"].tables):
            h.append(f"table captions {tabs}, Word tables {len(m['doc'].tables)}")
    return h, sorted(caps), sorted(calls)


def picture_groups(m):
    """Consecutive picture paragraphs (empty paragraphs skipped) directly above a figure caption form one figure.
    Returns ([(pictures, caption text)], [(pictures, next text)] for groups with no figure caption below)."""
    paras = [p for p in m["paras"] if p.role != "empty"]
    groups, orphans, cur = [], [], []
    for p in paras + [None]:
        if p is not None and p.role == "picture":
            cur.append(p)
            continue
        if cur:
            c = CAPTION_RE.match(p.text.strip()) if p is not None else None
            if c and c.group(1) == "Figure":
                groups.append((cur, p.text.strip()))
            else:
                orphans.append((cur, p.text.strip()[:40] if p is not None else "end of document"))
            cur = []
    return groups, orphans


def pic_sha(m, p):
    """sha256 of each image embedded in a picture paragraph, in document order."""
    out = []
    for b in p.p._p.findall(".//" + qn("a:blip")):
        out.append(hashlib.sha256(m["doc"].part.related_parts[b.get(qn("r:embed"))].blob).hexdigest())
    return out


def wd_a2(m, check_files=True):
    """Script part: each figure caption has its picture or pictures directly above it (consecutive pictures form one
    figure); the number of pictures equals the files on record; each embedded image equals its file, top to bottom;
    the figure's macro or build script exists."""
    h, rows = [], []
    paras = [p for p in m["paras"] if p.role != "empty"]
    for i, p in enumerate(paras):
        c = CAPTION_RE.match(p.text.strip())
        if not c or c.group(1) != "Figure":
            continue
        key = f"Figure {c.group(2)}"
        j = i
        while j > 0 and paras[j - 1].role == "picture":
            j -= 1
        group = paras[j:i]
        if not group:
            h.append(f"{key}: no picture directly above its caption")
        if check_files:
            pngs, macro = FIG_FILES.get(key, (None, None))
            if pngs is None:
                h.append(f"{key}: no figure file on record")
                continue
            if group and len(group) != len(pngs):
                h.append(f"{key}: {len(group)} pictures above its caption, {len(pngs)} files on record")
            if not macro.exists():
                h.append(f"{key}: macro {macro.name} missing")
            for k, png in enumerate(pngs):
                got = pic_sha(m, group[k]) if k < len(group) else []
                equal = sha(png) in got
                if not equal:
                    h.append(f"{key}: picture {k + 1} of {len(pngs)} differs from {png.name}")
                rows.append((f"{key} ({chr(97 + k)})" if len(pngs) > 1 else key, png.relative_to(REPO).as_posix(),
                             sha(png)[:12], equal, macro.relative_to(REPO).as_posix(), macro.exists(), p.text.strip()))
    return h, rows


# ---------------------------------------------------------------- control fixtures

def zero_paras():
    t = ZERO_MD.read_text(encoding="utf-8").strip().split("\n\n")
    return t[0].lstrip("# ").strip(), [x.strip() for x in t[1:]]


def house_doc(blocks, path, author="Quinn Morley"):
    spec = importlib.util.spec_from_file_location("brd", HERE / "build_report_docx.py")
    bm = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bm)
    bm.DOCX = Path(path)                      # never the repo report
    bm.FIGS = {"Figure 1.": (FIG_FILES["Figure 1"][0][0], 2.0)}
    bm.build(blocks)
    d = Document(str(path))
    d.core_properties.author = author
    d.core_properties.last_modified_by = author
    d.core_properties.title = blocks[0][1]
    d.save(str(path))


def make_fixtures(tmp):
    title, paras = zero_paras()
    house_doc([("title", title), ("byline", "Quinn Morley"), ("heading", "1. Frame")]
              + [("para", p) for p in paras], tmp / "zero_md.docx")
    zb = [("title", title), ("byline", BYLINE), ("heading", "1. Frame")] + [("para", p) for p in paras] + [
        ("para", "Figure 1 shows the frame, and Table A1 lists the parts."),
        ("caption", "Figure 1. Schematic of the frame."),
        ("caption", "Table 1. Parts by class."),
        ("table", [["Class", "Part", "Count", "Material"], ["Whole extrusion", "Column", "3", "30-6060"]]),
        ("caption", "Table A1. Electrical parts."),
        ("table", [["Part", "Count", "Function"], ["Driver, DM556", "6", "Operates 1 motor."]]),
        ("heading", "References"),
        ("ref", "Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0)."),
        ("ref", "Texas Instruments. (2022). *INA228 power monitor* [Data sheet]."),
    ]
    house_doc(zb, tmp / "zero.docx")
    # known-bad: one planted defect per detector
    bb = [("title", title), ("byline", "Quinn Morley, jig.builder@example.com"), ("heading", "1. Frame")] + \
         [("para", p) for p in paras] + [
        ("para", "The PSRU turns the sun \u2014 see params.yaml:21 and TBD **bold** <!-- note --> <p>."),
        ("para", "The file sits in C:\\Users\\qm\\OneDrive. Figure 1, Figure 2 and Table 1 show it."),
        ("caption", "Figure 1. Schematic of the frame."),
        ("caption", "Figure 3. Caption with no picture."),
        ("caption", "Table 1. Parts by class."),
        ("table", [["Class", "Part", "Count", "Material"], ["Whole extrusion", "Column", "3", "30-6060"]]),
        ("caption", "Table A1. Electrical parts."),
        ("table", [["Part", "Count", "Function"], ["Driver, DM556", "6", "Operates 1 motor."]]),
        ("heading", "2 Frame Joints"),
        ("heading", "References"),
        ("ref", "Texas Instruments. (2022). *INA228 power monitor* [Data sheet]."),
        ("ref", "Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0)."),
    ]
    bad = tmp / "bad.docx"
    house_doc(bb, bad, author="jig.builder@example.com")
    d = Document(str(bad))
    s = d.sections[0]
    s.page_width, s.page_height = Twips(11906), Twips(16838)          # FB-02: A4
    body = [p for p in d.paragraphs if p.text.startswith("\t")]
    b0 = body[0]
    b0.runs[0].text = ""                                                # FB-04: body without tab
    b0.paragraph_format.space_after = Pt(6)                              # FB-03: after 120
    r = b0.add_run(" Bold words.")
    r.bold = True                                                       # FB-08
    r.font.name = "Arial"                                               # FB-03, FB-14
    r2 = body[1].add_run(" very")
    r2.italic = True                                                    # FB-09 candidate
    body[2].paragraph_format.first_line_indent = Twips(360)             # FB-04 firstLine
    cap = [p for p in d.paragraphs if p.text.startswith("Table A1.")][0]
    cap.runs[0].text = "\t" + cap.runs[0].text                           # FB-04 caption with tab
    t2 = body[3].insert_paragraph_before("Second Title")               # FB-05: title used twice
    rr = t2.runs[0]
    rr.bold, rr.font.size = True, Pt(14)
    for p in d.paragraphs:
        if p.text == "2 Frame Joints":
            p.runs[0].bold = False                                      # FB-06; FB-07 no period
    t = d.tables[0]
    shd = t.rows[1].cells[0]._tc.tcPr.find(qn("w:shd"))
    shd.set(qn("w:val"), "solid")                                       # FB-10 shading
    t.rows[1].cells[1]._tc.tcPr.find(qn("w:tcW")).set(qn("w:w"), "1000")  # FB-10 width
    t.rows[0].cells[0].paragraphs[0].runs[0].bold = False              # FB-10 header
    refs = [p for p in d.paragraphs if p.text.startswith(("Texas", "Leadshine"))]
    ind = refs[0]._p.pPr.find(qn("w:ind"))
    ind.getparent().remove(ind)                                         # FB-12 no hanging
    d.core_properties.comments = "C:\\Users\\qm\\OneDrive\\cutjig"        # SR-08 properties
    lk = [p for p in d.paragraphs if p.text.startswith("\tThe PSRU")][0]
    lk.add_run(" **bold** ## [cite")                                   # PQ-14: markdown leakage, after add_runs
    d.save(str(bad))
    r = subprocess.run([SOFFICE, "--headless", "--convert-to", "pdf", "--outdir", str(tmp),
                        str(tmp / "zero_md.docx"), str(tmp / "zero.docx"), str(bad)],
                       capture_output=True, text=True, timeout=180)
    w = PdfWriter()
    w.add_blank_page(612, 792)
    w.add_metadata({"/Title": title, "/Producer": "pypdf"})
    with open(tmp / "notexported.pdf", "wb") as f:
        w.write(f)
    make_fig2_fixtures(tmp)
    return r.returncode


def add_pic_before(par, png):
    q = par.insert_paragraph_before()
    q.add_run().add_picture(str(png), width=Inches(2.0))
    return q


def make_fig2_fixtures(tmp):
    """Step 20 D1: Figure A1 as two pictures (a), (b) under one caption. DOCX only (no PDF side change)."""
    title, paras = zero_paras()
    blocks = [("title", title), ("byline", BYLINE), ("heading", "1. Frame")] + [("para", p) for p in paras] + [
        ("para", "Figure 1 shows the frame, and Figure A1 shows the motor wiring."),
        ("caption", "Figure 1. Schematic of the frame."),
        ("caption", "Figure A1. Motor wiring schematic."),
    ]
    variants = {  # name: (image a, image b, uncaptioned picture in the body, stray picture above Figure 1)
        "fig2_zero": (A1_PARTS[0], A1_PARTS[1], False, False),
        "fig2_badfile": (A1_PARTS[0], A1B_OLD, False, False),
        "fig2_uncaptioned": (A1_PARTS[0], A1_PARTS[1], True, False),
        "fig2_stray": (A1_PARTS[0], A1_PARTS[1], False, True),
    }
    for name, (a, b, unc, stray) in variants.items():
        path = tmp / f"{name}.docx"
        house_doc(blocks, path)
        d = Document(str(path))
        cap = [x for x in d.paragraphs if x.text.startswith("Figure A1.")][0]
        add_pic_before(cap, a)
        add_pic_before(cap, b)
        if unc:
            add_pic_before([x for x in d.paragraphs if x.text.startswith("\tFigure 1 shows")][0], A1_PARTS[0])
        if stray:
            pics = [x for x in d.paragraphs if x._p.findall(".//" + qn("w:drawing"))]
            add_pic_before(pics[0], A1_PARTS[1])
        d.save(str(path))


# ---------------------------------------------------------------- controls

def controls(tmp):
    rows = []

    def c(row, det, kind, desc, ok, obs):
        rows.append((row, det, kind, desc, "PASS" if ok else "FAIL", obs))

    zm, z, b = model(tmp / "zero_md.docx"), model(tmp / "zero.docx"), model(tmp / "bad.docx")
    zp, bp, zmp = tmp / "zero.pdf", tmp / "bad.pdf", tmp / "zero_md.pdf"

    h = fb01(tmp / "zero.docx", zp); c("FB-01", "outputs and export", "zero", "zero.docx and its LibreOffice PDF", not h, h or "0 hits")
    h = fb01(tmp / "zero.docx", tmp / "notexported.pdf") + fb01(tmp / "missing.docx", zp)
    c("FB-01", "outputs and export", "known-bad", "pypdf-written PDF; missing DOCX", any("not exported" in x for x in h) and any("missing" in x for x in h), h)
    h = fb02(z); c("FB-02", "page setup", "zero", "Letter, 1440 margins", not h, h or "0 hits")
    h = fb02(b); c("FB-02", "page setup", "known-bad", "A4 page fires", bool(h), h)
    h = fb03(z); c("FB-03", "body text", "zero", "TNR 12, 0/80/259", not h, h or "0 hits")
    h = fb03(b); c("FB-03", "body text", "known-bad", "after 120 and an Arial run fire", any("spacing" in x for x in h) and any("Arial" in x for x in h), h)
    h = fb04(z); c("FB-04", "tab indent", "zero", "tabs on body only, no firstLine", not h, h or "0 hits")
    h = fb04(b); c("FB-04", "tab indent", "known-bad", "body without tab, caption with tab, firstLine fire",
                   all(any(k in x for x in h) for k in ("body without tab", "caption with tab", "firstLine")), h)
    h = fb05(z); c("FB-05", "title", "zero", "one 14 pt bold title", not h, h or "0 hits")
    h = fb05(b); c("FB-05", "title", "known-bad", "second 14 pt bold title fires", bool(h), h)
    h = fb06(z); c("FB-06", "level 1 headings", "zero", "bold, underline, small caps", not h, h or "0 hits")
    h = fb06(b); c("FB-06", "level 1 headings", "known-bad", "heading without bold fires", any("2 Frame Joints" in x for x in h), h)
    h, _ = fb07(z); c("FB-07", "heading levels", "zero", "'1. Frame' passes", not h, h or "0 hits")
    h, _ = fb07(b); c("FB-07", "heading levels", "known-bad", "'2 Frame Joints' (no period) fires", any("2 Frame Joints" in x for x in h), h)
    h = fb08(z); c("FB-08", "bold only in headings", "zero", "header row bold only", not h, h or "0 hits")
    h = fb08(b); c("FB-08", "bold only in headings", "known-bad", "bold run in a body paragraph fires", any("Bold words" in x for x in h), h)
    h = [x for x in fb09(z) if x[2] == "CANDIDATE"]; c("FB-09", "italic list", "zero", "captions and reference titles only: 0 candidates", not h, h or "0 candidates")
    h = [x for x in fb09(b) if x[2] == "CANDIDATE"]; c("FB-09", "italic list", "known-bad", "italic 'very' in body is a candidate", any("very" in x[1] for x in h), h)
    h = fb10(z); c("FB-10", "tables", "zero", "clear shading, widths equal, header bold", not h, h or "0 hits")
    h = fb10(b); c("FB-10", "tables", "known-bad", "solid shading, width 1000, header not bold fire",
                   all(any(k in x for x in h) for k in ("solid", "width 1000", "header not bold")), h)
    h, _ = fb12(z); c("FB-12", "reference list", "zero", "hanging 720, line 480, alphabetical", not h, h or "0 hits")
    h, _ = fb12(b); c("FB-12", "reference list", "known-bad", "no hanging and reversed order fire",
                      any("indent" in x for x in h) and any("alphabetical" in x for x in h), h)
    h = fb13(z); c("FB-13", "byline", "zero", "exact byline", not h, h or "0 hits")
    h = fb13(b); c("FB-13", "byline", "known-bad", "byline with an address fires", any("P-EMAIL" in x for x in h), h)
    zw = word_pages(tmp / "zero.docx")
    h, f, n = fb14(zp, zw); c("FB-14", "PDF integrity", "zero", f"zero.pdf: text, TNR embedded, pages = Word ({zw})", not h, h or f"0 hits; fonts {f}")
    h, f, n = fb14(bp, len(PdfReader(str(bp)).pages) + 1); c("FB-14", "PDF integrity", "known-bad", "bad.pdf: Arial font; page count off by one",
                                 any("non-Times" in x for x in h) and any("Word pages" in x for x in h), h)
    for tid, det in (("PQ-08", "P-DASH"), ("CS-09", "P-OLDNAME"), ("CS-10", "P-INTCITE")):
        for src, zt, bt in (("DOCX", docx_text(z), docx_text(b)), ("PDF", [pdf_text(zp)], [pdf_text(bp)])):
            h = scan(det, zt, det == "P-DASH"); c(tid, f"{det} on {src} text", "zero", f"zero {src}", not h, h or "0 hits")
            h = scan(det, bt, det == "P-DASH"); c(tid, f"{det} on {src} text", "known-bad", f"bad {src} fires", bool(h), h)
    for src, zt, bt in (("DOCX", docx_text(z), docx_text(b)), ("PDF", [pdf_text(zp)], [pdf_text(bp)])):
        h = pq14(zt); c("PQ-14", f"leakage on {src} text", "zero", f"zero {src}", not h, h or "0 hits")
        h = pq14(bt); c("PQ-14", f"leakage on {src} text", "known-bad", f"bad {src}: **, TBD, <!--, <p> fire",
                        {"**", "TBD", "<!--"} <= {x[0] for x in h}, h)
    zh = privacy_hits(tmp / "zero_md.docx", zmp)
    bh = privacy_hits(tmp / "bad.docx", bp)
    for tid, det in (("SR-07", "P-EMAIL"), ("SR-08", "P-PRIVATE")):
        hz = {k: v[det] for k, v in zh.items() if v[det]}
        c(tid, f"{det} DOCX and PDF", "zero", "DOCX built from zero.md, author 'Quinn Morley', and its PDF: all targets 0", not hz, hz or "0 hits")
        hb = bh["DOCX core and app properties"][det]
        c(tid, f"{det} DOCX properties", "known-bad", "DOCX whose core properties carry an address fires", bool(hb), hb)
        hb = bh["PDF metadata"][det] if det == "P-EMAIL" else bh["PDF text"][det]
        c(tid, f"{det} PDF", "known-bad", "bad.pdf: author address in metadata (SR-07), C:\\Users in text (SR-08) fire", bool(hb), hb)
    h, _, _ = wd_a3(z); c("WD-A3", "call-outs DOCX", "zero", "Figure 1 and Table A1 called, Table 1 not", not h, h or "0 hits")
    h, _, _ = wd_a3(b); c("WD-A3", "call-outs DOCX", "known-bad", "Figure 2 missing, Table 1 called, Figure 3 uncalled fire",
                          all(any(k in x for x in h) for k in ("missing Figure 2", "Table 1 called", "Figure 3")), h)
    h, _, _ = wd_a3(pdftxt=pdf_text(zp)); c("WD-A3", "call-outs PDF", "zero", "zero.pdf", not h, h or "0 hits")
    h, _, _ = wd_a3(pdftxt=pdf_text(bp)); c("WD-A3", "call-outs PDF", "known-bad", "bad.pdf fires", any("Figure 2" in x for x in h), h)
    h, _ = wd_a2(z); c("WD-A2", "figure placement and file", "zero", "Figure 1 picture above caption, file and macro match", not h, h or "0 hits")
    h, _ = wd_a2(b); c("WD-A2", "figure placement and file", "known-bad", "Figure 3 caption with no picture fires", any("Figure 3: no picture" in x for x in h), h)
    # Step 20 D1: two pictures under one caption (Figure A1 (a), (b))
    f2 = {k: model(tmp / f"{k}.docx") for k in ("fig2_zero", "fig2_badfile", "fig2_uncaptioned", "fig2_stray")}
    h, _, _ = wd_a3(f2["fig2_zero"]); c("WD-A3", "pictures per caption DOCX", "zero",
                                         "Figure A1 as two pictures under one caption; Figure 1 one picture", not h, h or "0 hits")
    h, _, _ = wd_a3(f2["fig2_uncaptioned"]); c("WD-A3", "pictures per caption DOCX", "known-bad",
                                                "one picture in the body with no caption anywhere fires", bool(h), h)
    h, _ = wd_a2(f2["fig2_zero"]); c("WD-A2", "figure placement and file", "zero",
                                     "Figure A1 pictures (a), (b) equal the r2 files; build script present", not h, h or "0 hits")
    h, _ = wd_a2(f2["fig2_badfile"]); c("WD-A2", "figure placement and file", "known-bad",
                                        "Figure A1 picture (b) is the superseded figureA1b_report.png: fires",
                                        any("Figure A1" in x and "figureA1b_report_r2.png" in x for x in h), h)
    h, _ = wd_a2(f2["fig2_stray"]); c("WD-A2", "figure placement and file", "known-bad",
                                      "uncaptioned picture directly above Figure 1's picture fires",
                                      any(x.startswith("Figure 1:") for x in h), h)
    fact_controls(c)
    return rows


# ---------------------------------------------------------------- A-mode FACT, AN and EB rows on the report text

IN = r"(?:”|\"| ?in\b)"
FACT = {  # id: (required patterns, forbidden patterns); case-insensitive, on the report text (DOCX order, PDF-confirmed)
    "F-01": ([r"\b90 to 105 mm\b", r"\b2\.5 mm\b", r"\bseven\b"], [r"\b(?!90\b)\d+ to 105 mm", r"\b90 to (?!105\b)\d+ mm"]),
    "F-12": ([r"\bthree 1\.5 m columns\b"], [r"(?<![\d.])(?!1\.5\b)\d+(?:\.\d+)? m columns\b"]),
    "F-13": ([r"\bthree 1 m top bars\b"], []),
    "F-17": ([r"\blinear rail attaches to each of the three vertical columns\b"], []),
    "F-19": ([r"\b1 m leadscrew\b", r"\b1-meter-long leadscrews\b", r"\beach column\b"], [r"\b(?!1\b)\d+(\.\d+)? m leadscrew"]),
    "F-20": ([r"\bthree (?:100-to-1 )?geared NEMA 17\b"], []),
    "F-23": ([r"\b500 mm\b[^.]*\bstroke\b|\bstroke\b[^.]*\b500 mm\b"], [r"\b(?!500\b)\d+ mm (?:capture )?stroke"]),
    "F-27": ([r"\bsix lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring\b"], []),
    "F-28": ([r"\b96-tooth\b", r"\b16-tooth\b", r"\b6[- ]to[- ]1\b", r"teeth facing down|teeth down", r"integral flange|part of the drill flange"],
             [r"\b(?!96\b|100\b|60\b|40\b|20\b|16\b)\d+-tooth\b"]),
    "F-30": ([r"\bthree NEMA 23 motors\b", r"\bthree smaller NEMA 17 motors close the iris\b"], []),
    "F-31": ([r"\bsecond 96-tooth ring gear that faces up\b", r"\bintegral ball bearing connecting the drill bevel gear and iris bevel gear\b",
              r"vertical reaction forces"], []),
    "F-32": ([r"\b12 mm pinion shafts carry most of the drill weight\b", r"stabilizer collar carries some"], []),
    "F-36": ([r"\b16 \(in\) to 1 \(out\)|\b16 to 1\b"], [r"reduction ratio of (?!16\b)\d+"]),
    "F-39": ([r"\bCF-PC for gears and shaft supports\b", r"\bPTFE sheet for washers\b"], []),
    "F-42": ([r"\b6\.0" + IN, r"\b5\.5" + IN, r"\b1/8" + IN, r"\bPTFE sleeve\b"], [r"\b(?!6\.0|5\.5)\d+\.\d" + IN + r" (?:and|OD)"]),
    "F-45": ([r"\b360 mm build cube of the Prusa XL printer \(Prusa Research, n\.d\.\)", r"^Prusa Research\. \(n\.d\.\)\."], []),
    "F-46": ([r"\bnine stepper motors run from one RAMPS 1\.4 board on an Arduino Mega\b"], []),
    "F-47": ([r"\bsix DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors\b",
              r"\bthree drivers in each of the drill and iris groups share one step, direction and enable line\b"], []),
    "F-48": ([r"\bone ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode\b"], []),
    "F-49": ([r"\b9\.0 mA from \+12 V through its own 680 ohm series resistor \(Leadshine, 2009\)"], []),
    "F-50": ([r"\bMean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver\b"], []),
    "F-51": ([r"\b12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers\b"], []),
    "F-52": ([r"\bhomes each 100-to-1 geared lift motor to its own column endstop\b"], []),
    "F-53": ([r"\bbeam load cell on a 50 mm arm under the core holder\b", r"\bdead weights on the 50 mm arm calibrate the load cell\b"], []),
    "F-54": ([r"\bHX711 amplifier reads the load cell at 80 samples/s[^.]*\(Avia Semiconductor, n\.d\.\)"], []),
    "F-55": ([r"\bINA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses[^.]*\(Texas Instruments, 2022\)"], []),
    "F-57": ([r"\bkerf is the 29,500 mm3 of spherical shell that the leaves sweep through\b"], []),
    "F-59": ([r"\bspecific energy is the load-cell cut energy divided by the kerf volume\b"], []),
    "EB-08": ([r"The logger stops all motors when the core holder torque reaches 9\.0 N m\."], []),
}
CASE = {"EB-08"}
STRESS = re.compile(r"\bMPa\b|safety factor|\bSF\b|\bstress|deflection", re.I)
PRINTED = re.compile(r"\bprint|\bPLA\b|CF-PC|PETG", re.I)


def fact_hits(text, ids=None):
    out = {}
    for fid, (req, forb) in FACT.items():
        if ids and fid not in ids:
            continue
        fl = re.M if fid in CASE else re.I | re.M
        h = [f"missing /{r}/" for r in req if not re.search(r, text, fl)]
        h += [f"wrong value '{m.group(0)}'" for r in forb for m in re.finditer(r, text, fl)]
        out[fid] = h
    return out


def an03(text):
    h = []
    st = re.findall(r"stage has an? (\d+)-tooth sun, (\w+) (\d+)-tooth planets and a (\d+)-tooth ring", text)
    if len(st) != 2:
        return [f"stage tooth counts found {len(st)}"]
    exp = [("60", "five", "20", "100"), ("20", "three", "40", "100")]
    if st != exp:
        h.append(f"stage tooth counts {st}, design {exp}")
    r = 1.0
    for sun, _, _, ring in st:
        r *= 1 + int(ring) / int(sun)
    if abs(r - 16) > 1e-9:
        h.append(f"(1 + ring/sun) product {r:.4f}, stated 16")
    if not re.search(r"16 \(in\) to 1 \(out\)", text):
        h.append("16 (in) to 1 (out) not stated")
    if 96 / 16 != 6 or not re.search(r"6-to-1 gearing from the ring and pinion", text):
        h.append("6-to-1 ring-and-pinion gearing not stated")
    return h, r


def an04(text):
    hits, seen = [], []
    for ln in text.split("\n"):
        for snt in sentences(ln):
            if STRESS.search(snt):
                seen.append(snt)
                if PRINTED.search(snt):
                    hits.append(snt)
    return hits, seen


ZERO_FACT = ("The seven collets hold cores from 90 to 105 mm in 2.5 mm increments. The sled carries the drill through a "
             "500 mm capture stroke. The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth "
             "facing down, and three 16-tooth pinions give the 6-to-1 reduction ratio. The compound planetary gearbox gives "
             "a gear reduction ratio of 16 (in) to 1 (out). The barrels are 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve.")
BAD_FACT = ZERO_FACT.replace("90 to 105", "85 to 105").replace("96-tooth", "90-tooth")
PARA_FACT = ("Seven collets in 2.5 mm steps span 90 to 105 mm. The stroke of the sled is 500 mm. A 96-tooth drill bevel, "
             "teeth down and part of the drill flange, meshes with three 16-tooth pinions at 6 to 1. The iris gearbox reduces "
             "16 to 1. Outer barrel 6.0 in, inner barrel 5.5 in, 1/8 in walls, PTFE sleeve between them.")
FIVE = ["F-01", "F-23", "F-28", "F-36", "F-42"]


def fact_controls(c):
    z = fact_hits(ZERO_FACT, FIVE)
    c("FACT", "fact check", "zero", "zero_fact (in memory): F-01, F-23, F-28, F-36, F-42 values: 0 mismatches",
      not any(z.values()), {k: v for k, v in z.items() if v} or "0 mismatches")
    b = fact_hits(BAD_FACT, FIVE)
    fired = sorted(k for k, v in b.items() if any("wrong value" in x for x in v))
    c("FACT", "fact check", "known-bad", "bad_fact (in memory): 85 to 105 mm and 90-tooth: 2 mismatches",
      fired == ["F-01", "F-28"], {k: v for k, v in b.items() if v})
    pz = fact_hits(PARA_FACT, FIVE)
    c("FACT", "fact check", "paraphrase", "same values worded differently: 0 mismatches", not any(pz.values()),
      {k: v for k, v in pz.items() if v} or "0 mismatches")
    good = ("The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. The output stage has a 20-tooth "
            "sun, three 40-tooth planets and a 100-tooth ring. The gearbox gives a gear reduction ratio of 16 (in) to 1 (out), "
            "in addition to the 6-to-1 gearing from the ring and pinion.")
    h, _ = an03(good)
    c("AN-03", "derivation", "zero", "design tooth counts: product 16", not h, h or "0 hits")
    h, _ = an03(good.replace("60-tooth sun", "50-tooth sun"))
    c("AN-03", "derivation", "known-bad", "50-tooth input sun: product 18 fires", any("product" in x for x in h), h)
    h, _ = an04("Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa.")
    c("AN-04", "stress on prints", "paraphrase", "MPa unit conversion with no printed part reads 0", not h, h or "0 hits")
    h, _ = an04("The printed PLA bracket sees 12 MPa of stress, a safety factor of 3.")
    c("AN-04", "stress on prints", "known-bad", "stress number on a printed bracket fires", bool(h), h)
    h, _ = an04("The frame consists of a free-standing base and three columns.")
    c("AN-04", "stress on prints", "zero", "plain frame sentence reads 0", not h, h or "0 hits")
    h = fact_hits("The logger stops all motors when the core holder torque reaches 9.0 N m.", ["EB-08"])["EB-08"]
    c("EB-08", "PB.7 verbatim", "zero", "exact sentence passes", not h, h or "0 hits")
    h = fact_hits("The logger stops all motors when the core holder torque reaches 9 N m.", ["EB-08"])["EB-08"]
    c("EB-08", "PB.7 verbatim", "known-bad", "'9 N m' fires", bool(h), h)


# ---------------------------------------------------------------- report

def esc(x):
    return str(x).replace("|", "/").replace("\n", " ")


def run(report):
    before = (sha(DOCX), sha(PDF))
    tmp = Path(tempfile.mkdtemp(prefix="s19_docxpdf_"))
    rc = make_fixtures(tmp)
    crow = controls(tmp)
    cok = all(r[4] == "PASS" for r in crow)
    m = model(DOCX)
    ptxt = pdf_text(PDF)
    dtxt = docx_text(m)
    res = []

    def row(tid, mode, hits, ev):
        status = "PASS" if not hits else ("FAIL" if mode == "A" else "CANDIDATES")
        res.append((tid, mode, status, hits, ev))

    row("FB-01", "A", fb01(DOCX, PDF), "both at the repo root; PDF Creator Writer, Producer LibreOffice; titles equal; PDF newer")
    row("FB-02", "A", fb02(m), f"{len(m['doc'].sections)} section(s)")
    body = [p for p in m["paras"] if p.role == "body"]
    row("FB-03", "A", fb03(m), f"{len(body)} body paragraphs")
    row("FB-04", "A", fb04(m), f"{len(body)} body paragraphs open with a tab; roles {sorted({p.role for p in m['paras']})}")
    row("FB-05", "A", fb05(m), "title: " + [p.text for p in m["paras"] if p.role == "title"][0])
    row("FB-06", "A", fb06(m), "headings: " + "; ".join(p.text for p in m["paras"] if p.role == "heading"))
    h7, lv = fb07(m)
    row("FB-07", "A", h7, f"numbered heading levels {sorted(set(lv))}; levels 2 to 4: {sum(1 for x in lv if x > 1)} headings")
    row("FB-08", "A", fb08(m), "body, byline, captions, references, table rows 1+")
    it = fb09(m)
    row("FB-09", "X", [x for x in it if x[2] == "CANDIDATE"], f"{len(it)} italic runs")
    row("FB-10", "A", fb10(m), f"{len(m['doc'].tables)} tables")
    h12, refs = fb12(m)
    row("FB-12", "X", h12, f"{len(refs)} entries; entry form is a reader check")
    row("FB-13", "A", fb13(m), [p.text for p in m["paras"] if p.role == "byline"][0])
    wp = word_pages(DOCX)
    h14, fonts, n = fb14(PDF, wp)
    row("FB-14", "A", h14, f"PDF pages {n}, Word pages {wp}; fonts {fonts}; text chars {len(ptxt)}")
    for tid, det in (("PQ-08", "P-DASH"), ("CS-09", "P-OLDNAME"), ("CS-10", "P-INTCITE")):
        hits = [("DOCX",) + x for x in scan(det, dtxt, det == "P-DASH")] + [("PDF",) + x for x in scan(det, [ptxt], det == "P-DASH")]
        row(tid, "A", hits, f"{det} on DOCX text ({len(dtxt)} paragraphs and cells) and PDF text")
    row("PQ-14", "A", [("DOCX",) + x for x in pq14(dtxt)] + [("PDF",) + x for x in pq14([ptxt])], "DOCX and PDF text")
    ph = privacy_hits(DOCX, PDF)
    for tid, det in (("SR-07", "P-EMAIL"), ("SR-08", "P-PRIVATE")):
        hits = [(k,) + x for k, v in ph.items() for x in v[det]]
        row(tid, "A", hits, "targets: " + ", ".join(ph) + " (build source: run_report_tests.py)")
    h3d, caps, calls = wd_a3(m)
    h3p, pcaps, pcalls = wd_a3(pdftxt=ptxt)
    row("WD-A3", "A", [("DOCX", x) for x in h3d] + [("PDF", x) for x in h3p],
        f"DOCX captions {caps}; call-outs {calls}; PDF captions {pcaps}; call-outs {pcalls}")
    h2, figrows = wd_a2(m)
    row("WD-A2", "X", h2, "script part; reader part in the step record")
    rl, miss, _ = report_lines()
    rtext = "\n".join(rl)
    for fid, h in fact_hits(rtext).items():
        row(fid, "A", h + [f"line not in PDF text: {x}" for x in miss], f"report text, {len(rl)} lines, each found in the PDF text")
    h, ratio = an03(rtext)
    row("AN-03", "A", h, f"stages parsed; (1 + 100/60)(1 + 100/20) = {ratio:.4f}; 96/16 = 6")
    h, seen = an04(rtext)
    row("AN-04", "A", h, f"stress-term sentences {len(seen)}, none on a printed part: {seen}")
    after = (sha(DOCX), sha(PDF))

    out = ["# Step 19.5 DOCX and PDF rows: run report", "",
           f"DOCX `{DOCX.name}` sha256 {before[0]}; PDF `{PDF.name}` sha256 {before[1]}; unchanged after the run: {before == after}.",
           f"Control fixtures in a temp folder (soffice exit {rc}). Controls: {sum(r[4] == 'PASS' for r in crow)} PASS, "
           f"{sum(r[4] == 'FAIL' for r in crow)} FAIL.", "", "## Controls", "",
           "| Row | Detector | Control | Case | Result | Observed |", "|---|---|---|---|---|---|"]
    out += [f"| {r[0]} | {esc(r[1])} | {r[2]} | {esc(r[3])} | {r[4]} | {esc(r[5])[:300]} |" for r in crow]
    out += ["", "## Results", "", "| Row | Mode | Result | Hits | Evidence |", "|---|---|---|---|---|"]
    out += [f"| {r[0]} | {r[1]} | {r[2] if cok else 'NOT COUNTED'} | {len(r[3])} | {esc(r[4])[:600]} |" for r in res]
    out += ["", "## Hits", ""]
    for r in res:
        if r[3]:
            out.append(f"### {r[0]}")
            out += [f"- {esc(x)}" for x in r[3]]
            out.append("")
    out += ["## FB-09 italic runs", "", "| Role | Text | Disposition |", "|---|---|---|"]
    out += [f"| {a} | {esc(b)} | {c} |" for a, b, c in it]
    out += ["", "## FB-12 entries", ""] + [f"- {esc(x)}" for x in refs]
    out += ["", "## WD-A2 figure table (script part)", "", "| Figure | File | sha256 (12) | Embedded equal | Macro | Macro exists | Caption |",
            "|---|---|---|---|---|---|---|"]
    out += ["| " + " | ".join(esc(x) for x in fr) + " |" for fr in figrows]
    Path(report).write_text("\n".join(out) + "\n", encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    for r in res:
        print(f"{r[0]}\t{r[1]}\t{r[2]}\t{len(r[3])}")
    a_fail = [r[0] for r in res if r[1] == "A" and r[2] == "FAIL"]
    print(f"controls {'PASS' if cok else 'FAIL'} ({sum(r[4] == 'PASS' for r in crow)} of {len(crow)}); "
          f"A-mode FAIL: {', '.join(a_fail) or 'none'}; files unchanged {before == after}")
    return 0 if cok and not a_fail and before == after else 1


# ---------------------------------------------------------------- cold-read inputs (WD-C1, Step 19.7)

KB_TERMS = re.compile(r"\bcore holders?\b|\bcollet holders?\b|\bcollets?\b|\bwing nuts?\b|\bclamp sleeves?\b", re.I)


def squash(t):
    return re.sub(r"\s+", "", t)


def report_lines():
    """The report as the PDF text: DOCX block order (paragraphs, captions, headings, one line per table row), each
    line confirmed in the PDF text with whitespace removed. The DOCX has no page header or footer text."""
    d = Document(str(DOCX))
    hf = [p.text for s in d.sections for part in (s.header, s.footer) for p in part.paragraphs if p.text.strip()]
    ptxt = squash(pdf_text(PDF))
    paras = {p._p: p for p in d.paragraphs}
    tables = iter(d.tables)
    lines, missing = [], []
    for el in d.element.body.iterchildren():
        if el.tag == qn("w:tbl"):
            for row in next(tables).rows:
                lines.append("; ".join(c.text.strip() for c in row.cells))
                if squash("".join(c.text for c in row.cells)) not in ptxt:
                    missing.append(lines[-1])
            continue
        p = paras.get(el)
        if p is None or not p.text.strip():
            continue
        t = p.text.strip()
        if (t == "References" or HEAD_RE.match(t)) and len(t) < 80:
            t = t.upper()                   # level 1 headings print in small caps: the PDF text is upper case
        lines.append(t)
        if squash(t) not in ptxt:
            missing.append(t)
    return lines, missing, hf


def sentences(line):
    return [x for x in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(])", line) if x.strip()]


def known_bad(lines):
    out, deleted, deleted_lines = [], 0, 0
    for ln in lines:
        heading = ln == "REFERENCES" or bool(re.match(r"^(\d+|APPENDIX [A-Z])\. [A-Z ]+$", ln))
        row = ";" in ln and not CAPTION_RE.match(ln)
        unit = [ln] if heading or row or CAPTION_RE.match(ln) else sentences(ln)   # heading, row, caption: one unit
        keep = [u for u in unit if not KB_TERMS.search(u)]
        deleted += len(unit) - len(keep)
        if keep:
            out.append(" ".join(keep))
        else:
            deleted_lines += 1
    return out, deleted, deleted_lines


def zero_lines():
    t = (REPO / "method" / "tdd_method.md").read_text(encoding="utf-8")
    out, cur = [], ""
    for raw in t.split("\n"):
        ln = raw.strip()
        if ln.startswith("```") or re.fullmatch(r"-{3,}", ln) or re.fullmatch(r"\|?[\s|:-]+\|?", ln) and "-" in ln:
            if cur:
                out.append(cur)
                cur = ""
            continue
        ln = re.sub(r"^#+\s*", "", ln).replace("**", "").replace("`", "")
        if not ln:
            if cur:
                out.append(cur)
                cur = ""
            continue
        if re.match(r"^([-*]|\d+\.)\s", ln) or ln.startswith("|") or raw.lstrip().startswith("#"):
            if cur:
                out.append(cur)
            cur = "; ".join(c.strip() for c in ln.strip("|").split("|")) if ln.startswith("|") else ln
            if raw.lstrip().startswith("#"):
                out.append(cur)
                cur = ""
            continue
        cur = f"{cur} {ln}".strip()
    if cur:
        out.append(cur)
    return out


def cold_read(mapping):
    lines, missing, hf = report_lines()
    bad, n_del, n_lines = known_bad(lines)
    texts = {"report": lines, "zero": zero_lines(), "bad": bad}
    for slot, kind in mapping.items():
        (HERE / f"cold_read_input_19_{slot}.txt").write_text("\n".join(texts[kind]) + "\n", encoding="utf-8")
    left = [x for x in bad if KB_TERMS.search(x)]
    print(f"report lines {len(lines)}; not found in PDF text {len(missing)} {missing}; header/footer text {hf}")
    print(f"known-bad: deleted sentences or units {n_del}; whole lines removed {n_lines}; lines {len(bad)}; "
          f"terms left {len(left)}; '105' left {sum('105' in x for x in bad)}")
    print(f"zero lines {len(texts['zero'])}")
    for slot, kind in mapping.items():
        print(f"{slot}\t{kind}\t{sha(HERE / f'cold_read_input_19_{slot}.txt')}")
    return 0 if not missing and not left else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--report")
    ap.add_argument("--cold-read", help="slot map, e.g. a=report,b=zero,c=bad")
    a = ap.parse_args()
    if a.cold_read:
        sys.exit(cold_read(dict(x.split("=") for x in a.cold_read.split(","))))
    if not a.report:
        ap.error("--report or --cold-read")
    sys.exit(run(a.report))
