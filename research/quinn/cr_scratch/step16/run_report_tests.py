"""Step 16.2 report test runner: the markdown rows of report_test_plan.md on a build source.

Usage:
    python -X utf8 run_report_tests.py BUILD_SOURCE --plan report_test_plan.md --report PATH
        [--outline report_outline.md]
        Runs the controls first, then every row listed in ROWS on BUILD_SOURCE, and writes
        the markdown report to PATH. Exit 1 on any A-mode FAIL or any control FAIL, 0 otherwise,
        2 on a usage error or a malformed LOCKED marker.
    python -X utf8 run_report_tests.py --controls [--plan report_test_plan.md] [--outline report_outline.md]
        Prints one line per control. Exit 0 if every control behaves, 1 otherwise.

Patterns come from the plan's Detector patterns block (the single source). Block rules:
case-insensitive except P-ABBR and P-CITE; locked spans, headings, HTML comments and the
reference list excluded unless the row says otherwise; APA citations (P-CITE) removed from a
sentence before the other patterns run. A-mode hit = FAIL; X-mode hit = CANDIDATE.

Disposition comment (X rows): <!-- KEEP PQ-02: reason --> on the line after a sentence, or at
the end of its line, marks that line's hits for that row KEEP. A KEEP reason is the reader's
disposition; the runner records it and does not judge it.

Fixtures and the CS-01 value table (echo_values.json): research/quinn/cr_scratch/step13_controls/.
Parsing reused: scripts/lockspans.py, scripts/check_plain_order.py (sentences),
scripts/check_outline_openers.py (PQ-12, PQ-15), step15/validate_outline.py (term list, P-ABBR
allowed list, coverage matrix), step14.9/citation_watch.py (CW-01), step15/tally_report_tests.py (SR-11).
"""
import argparse
import datetime
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
SCRIPTS = REPO / "scripts"
CR = REPO / "research" / "quinn" / "cr_scratch"
FIX = CR / "step13_controls"
VALIDATOR = CR / "step15" / "validate_outline.py"
TALLY = CR / "step15" / "tally_report_tests.py"
CWATCH = CR / "step14.9" / "citation_watch.py"

sys.path.insert(0, str(SCRIPTS))
import lockspans  # noqa: E402
from check_plain_order import split_sentences  # noqa: E402
import check_outline_openers as openers_mod  # noqa: E402

CASE_SENSITIVE = {"P-ABBR", "P-CITE"}
ID_COMMENT = re.compile(r"<!--\s*id:\s*(\S+)\s*\|\s*covers:([^|]*)\|\s*facts:([^|]*?)\s*(\|.*)?-->")
KEEP_RE = re.compile(r"<!--\s*KEEP\s+((?:[A-Z]{1,4}-\d{2}|WD-[A-Z]\d)(?:\s*,\s*(?:[A-Z]{1,4}-\d{2}|WD-[A-Z]\d))*)\s*:\s*(.*?)\s*-->", re.S)
HEADING_RE = re.compile(r"^#{1,6}\s")
CAPTION_RE = re.compile(r"^\*?(Figure|Table) ([A-Z]?\d+)\.")
# A markdown table delimiter row: only |, -, : and spaces (P-DASH skips it, 19.3c).
TABLE_DELIM_RE = re.compile(r"^(?=.*\|)(?=.*-)[|:\- ]+$")
CALLOUT_RE = re.compile(r"\b(Figure|Table) ([A-Z]?\d+)\b")
NUMWORD = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
           "nine": 9, "ten": 10, "eighteen": 18}

# Rows the runner checks on a markdown build source, in report order.
ROWS = ["WD-A1", "WD-A3", "WD-A4", "CA-01",
        "CS-01", "CS-02", "CS-05", "CS-08", "CS-09", "CS-10",
        "PQ-01", "PQ-02", "PQ-03", "PQ-05", "PQ-06", "PQ-07", "PQ-08", "PQ-10", "PQ-11", "PQ-12", "PQ-13", "PQ-15",
        "SR-01", "SR-02", "SR-03", "SR-04", "SR-05", "SR-06", "SR-07", "SR-08", "SR-09", "SR-10", "SR-11",
        "FB-11", "FB-12", "CW-01",
        "FB-01", "FB-02", "FB-03", "FB-04", "FB-05", "FB-06", "FB-07", "FB-08", "FB-09", "FB-10", "FB-13", "FB-14",
        "PQ-14"]
NOT_RUN = {"FB-01", "FB-02", "FB-03", "FB-04", "FB-05", "FB-06", "FB-07", "FB-08", "FB-09", "FB-10", "FB-13",
           "FB-14", "PQ-14"}
# Pattern rows on the default reader text (locked, headings, comments, references excluded).
PATTERN_ROWS = {"PQ-01": "P-BANNED", "PQ-02": "P-NEGPAR", "PQ-03": "P-PROC", "PQ-05": "P-PUFF",
                "PQ-06": "P-ING", "PQ-07": "P-COPULA", "PQ-08": "P-DASH", "PQ-10": "P-HISTORY",
                "CS-02": "P-STALE", "SR-01": "P-HEDGE", "SR-02": "P-SOFT", "SR-03": "P-CORE",
                "SR-04": "P-GEARBOX", "SR-05": "P-TORQUE", "SR-06": "P-TEST", "SR-09": "P-PROCESS",
                "SR-10": "P-KEY"}
# Rows whose criterion names more text than the default.
WHOLE_FILE = {"SR-07": "P-EMAIL", "SR-08": "P-PRIVATE"}       # build source: every line, comments and references included
READER_ALL = {"CS-09": "P-OLDNAME", "CS-10": "P-INTCITE"}    # reader text incl. locked spans, headings, captions, comments
SCOPE_NOTE = {
    "SR-07": "build source only (every line); DOCX core/app properties, PDF text and metadata at Step 19",
    "SR-08": "build source only (every line); DOCX and PDF targets at Step 19",
    "CS-09": "reader text incl. locked spans, headings, captions and comments; DOCX and PDF at Step 19",
    "CS-10": "reader text incl. locked spans, headings, captions and comments; DOCX and PDF at Step 19",
    "PQ-08": "build source; DOCX text at Step 19",
    "SR-01": "P-HEDGE on reader text plus a heading and bold-block-title check on every heading",
}
HEDGE_HEADING = re.compile(r"limitation|assumption|not verified|open item|exclusion|future work|\bscope\b", re.I)


def read(path):
    return Path(path).read_bytes().decode("utf-8").replace("\r\n", "\n")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_validator():
    src = VALIDATOR.read_text(encoding="utf-8")
    src = re.sub(r"^main\(\)\s*$", "", src, flags=re.M)  # the validator calls main() at import
    ns = {"__name__": "validate_outline_step15"}
    exec(compile(src, str(VALIDATOR), "exec"), ns)
    return ns


def load_cwatch():
    spec = importlib.util.spec_from_file_location("citation_watch", CWATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


V = load_validator()
CW = load_cwatch()


# ---------------------------------------------------------------- plan

def split_top(p):
    """Split a regex at top-level '|'."""
    out, depth, cls, buf, i = [], 0, False, "", 0
    while i < len(p):
        ch = p[i]
        if ch == "\\":
            buf += p[i:i + 2]
            i += 2
            continue
        if cls:
            if ch == "]":
                cls = False
        elif ch == "[":
            cls = True
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == "|" and depth == 0:
            out.append(buf)
            buf = ""
            i += 1
            continue
        buf += ch
        i += 1
    out.append(buf)
    return out


def alternatives(p):
    """Top-level alternatives; a single alternative with one capturing group of alternatives is expanded."""
    alts = split_top(p)
    if len(alts) > 1:
        return alts
    i = 0
    while i < len(p):
        if p[i] == "\\":
            i += 2
            continue
        if p[i] == "(" and not p.startswith("(?", i):
            depth, j = 0, i
            while j < len(p):
                if p[j] == "\\":
                    j += 2
                    continue
                depth += {"(": 1, ")": -1}.get(p[j], 0)
                if depth == 0:
                    break
                j += 1
            inner = split_top(p[i + 1:j])
            if len(inner) > 1:
                return [p[:i] + "(?:" + x + ")" + p[j + 1:] for x in inner]
            return alts
        i += 1
    return alts


class Plan:
    def __init__(self, path):
        self.path = Path(path)
        t = read(path)
        m = re.search(r"^## Detector patterns\s*$.*?^```\s*$\n(.*?)^```\s*$", t, re.S | re.M)
        if not m:
            raise SystemExit("plan: Detector patterns block not found")
        self.pats = dict(re.findall(r"^(P-[A-Z]+) {2,}(\S.*?)\s*$", m.group(1), re.M))
        self.rows = {}
        for line in t.split("\n"):
            if re.match(r"^\| (WD-[A-Z]\d|[A-Z]{1,4}-\d{2}) \|", line):
                c = [x.strip() for x in line.strip().strip("|").split("|")]
                if len(c) == 11:
                    self.rows[c[0]] = {"id": c[0], "scope": c[1], "group": c[2], "what": c[3], "crit": c[4],
                                       "mode": c[6], "sev": c[7], "src": c[8]}
        self.tests, _, self.terms, self.allowed = V["plan"](str(path))
        self.rx = {k: re.compile(v, 0 if k in CASE_SENSITIVE else re.I) for k, v in self.pats.items()}
        self.alts = {k: [(a, re.compile(a, 0 if k in CASE_SENSITIVE else re.I)) for a in alternatives(v)]
                     for k, v in self.pats.items()}
        thesis = re.search(r"^## Thesis statement\s*\n\n(.*?)\n\n", t, re.S | re.M)
        self.thesis = thesis.group(1).strip() if thesis else ""

    def strip_cites(self, s):
        return self.rx["P-CITE"].sub("", s)

    def label(self, name, s, start):
        for a, arx in self.alts[name]:
            if arx.match(s, start):
                return a
        return self.pats[name]


# ---------------------------------------------------------------- document

class Unit:
    __slots__ = ("line", "text", "kind", "locked")

    def __init__(self, line, text, kind, locked):
        self.line, self.text, self.kind, self.locked = line, text, kind, locked


class Doc:
    def __init__(self, text, name="doc"):
        self.name = name
        self.text = text.replace("\r\n", "\n")
        self.lines = self.text.split("\n")
        self.spans = lockspans.parse(self.text)
        self.locked, self.marker = {}, set()
        for s in self.spans:
            self.marker |= {s.open_line, s.close_line}
            for n in range(s.open_line + 1, s.close_line):
                self.locked[n] = s.id
        self.comments = [(self.text.count("\n", 0, m.start()) + 1, m.group(0))
                         for m in re.finditer(r"<!--.*?-->", self.text, re.S)]
        cleaned = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), self.text, flags=re.S)
        self.clines = cleaned.split("\n")
        self.ref_line = next((i for i, l in enumerate(self.lines, 1) if re.match(r"^#{1,6}\s*References\b", l.strip())),
                             len(self.lines) + 1)
        self.section, sec = {}, ""
        for i, l in enumerate(self.lines, 1):
            if HEADING_RE.match(l.strip()):
                sec = l.strip().lstrip("#").strip()
            self.section[i] = sec
        self.keep = {}
        for line, c in self.comments:
            m = KEEP_RE.search(c)
            if not m:
                continue
            target = line if self.clines[line - 1].strip() else self.prev_text_line(line)
            for tid in re.split(r"\s*,\s*", m.group(1)):
                self.keep[(target, tid)] = m.group(2)

    def prev_text_line(self, line):
        j = line - 1
        while j >= 1 and (j in self.marker or not self.clines[j - 1].strip()):
            j -= 1
        return j

    def is_heading(self, i):
        return bool(HEADING_RE.match(self.clines[i - 1].strip()))

    def units(self, locked=False, refs=False, headings=False, comments=False, whole=False):
        out = []
        for i, l in enumerate(self.lines if whole else self.clines, 1):
            if not whole:
                if i in self.marker or (not refs and i >= self.ref_line):
                    continue
            s = l.strip()
            if not s:
                continue
            if not whole and self.is_heading(i):
                if headings:
                    out.append(Unit(i, s, "heading", False))
                continue
            lk = i in self.locked
            if lk and not locked and not whole:
                continue
            kind = "caption" if CAPTION_RE.match(s) else "prose"
            for _, sent in split_sentences(s):
                if sent.strip():
                    out.append(Unit(i, sent.strip(), kind, lk))
        if comments and not whole:
            out += [Unit(line, c, "comment", False) for line, c in self.comments if refs or line < self.ref_line]
        return out

    def ref_entries(self):
        out = []
        for i in range(self.ref_line + 1, len(self.lines) + 1):
            if i in self.marker:
                continue
            s = self.clines[i - 1].strip()
            if s and not self.is_heading(i):
                out.append((i, s))
        return out

    def paragraphs(self):
        """(id, covers, facts, first_line, text) per id comment: the lines above it back to a blank line."""
        out = []
        for line, c in self.comments:
            m = ID_COMMENT.match(c.strip())
            if not m:
                continue
            cov = [x.strip() for x in m.group(2).split(",") if x.strip() and x.strip() != "none"]
            facts = [x.strip() for x in m.group(3).split(",") if x.strip() and x.strip() != "none"]
            j, body = line - 1, []
            while j >= 1:
                raw = self.lines[j - 1].strip()
                if j in self.marker:
                    j -= 1
                    continue
                if not raw or HEADING_RE.match(raw):
                    break
                cl = self.clines[j - 1].strip()
                if cl:
                    body.insert(0, cl)
                elif raw.startswith("<!--") and not KEEP_RE.search(raw):
                    break
                j -= 1
            out.append((m.group(1), cov, facts, j + 1, " ".join(body)))
        return out


# ---------------------------------------------------------------- results

class Result:
    def __init__(self, tid, plan):
        r = plan.rows.get(tid, {})
        self.id, self.group, self.mode, self.sev = tid, r.get("group", "?"), r.get("mode", "?"), r.get("sev", "?")
        self.status, self.hits, self.notes, self.kept = "PASS", [], [], []

    def hit(self, line, text, alt, match=""):
        self.hits.append((line, text, alt, match))

    def finish(self):
        if self.status in ("NOT RUN",):
            return self
        if self.hits:
            self.status = "FAIL" if self.mode == "A" else "CANDIDATES"
        return self


def pattern_hits(plan, name, units, doc=None, tid=None, res=None):
    rx = plan.rx[name]
    out = []
    for u in units:
        if name == "P-DASH" and TABLE_DELIM_RE.match(u.text):
            continue
        s = u.text if name == "P-CITE" else plan.strip_cites(u.text)
        for m in rx.finditer(s):
            h = (u.line, u.text, plan.label(name, s, m.start()), m.group(0))
            if doc is not None and tid and (u.line, tid) in doc.keep:
                if res is not None:
                    res.kept.append(h + (doc.keep[(u.line, tid)],))
                continue
            out.append(h)
    return out


def run_pattern_row(tid, plan, doc, name, units):
    res = Result(tid, plan)
    for h in pattern_hits(plan, name, units, doc, tid, res):
        res.hit(*h)
    return res


def row_sr01(plan, doc):
    res = run_pattern_row("SR-01", plan, doc, "P-HEDGE", doc.units())
    for i, l in enumerate(doc.clines, 1):
        s = l.strip()
        title = None
        if HEADING_RE.match(s):
            title = s.lstrip("#").strip()
        elif re.match(r"^\*\*[^*]+\*\*", s):
            title = re.match(r"^\*\*([^*]+)\*\*", s).group(1)
        if title and HEDGE_HEADING.search(title):
            res.hit(i, s, "heading or block title: " + HEDGE_HEADING.pattern, HEDGE_HEADING.search(title).group(0))
    return res


def row_wd_a1(plan, doc):
    res = Result("WD-A1", plan)
    rx = plan.rx["P-ABBR"]
    defined = {}
    for u in doc.units(locked=True):
        # figure and table labels (Figure A1, Table B1) are call-outs, not abbreviations
        s = CALLOUT_RE.sub(lambda m: m.group(1), plan.strip_cites(u.text))
        d = defined.setdefault(doc.section[u.line], set())
        for m in rx.finditer(s):
            tok = m.group(0)
            if tok in plan.allowed or tok[0].isdigit() or tok in d:
                continue
            e = re.escape(tok)
            if re.search(r"\(" + e + r"\)", s) or re.search(e + r"\s*\([A-Za-z][^)]*\)", s):
                d.add(tok)
                continue
            if u.locked:
                res.notes.append(f"L{u.line} locked first use of {tok} without expansion (Quinn's text, not a hit)")
                continue
            res.hit(u.line, u.text, "P-ABBR, not in the allowed list, not expanded at first use in section "
                    f"'{doc.section[u.line]}'", tok)
            d.add(tok)
    return res


def row_wd_a3(plan, doc):
    res = Result("WD-A3", plan)
    defined, called = {}, {}
    for u in doc.units(locked=True):
        if u.kind == "caption":
            m = CAPTION_RE.match(u.text)
            if m:
                defined[f"{m.group(1)} {m.group(2)}"] = u.line
            continue
        for m in CALLOUT_RE.finditer(u.text):
            called.setdefault(m.group(0), []).append((u.line, u.text))
    for k, locs in called.items():
        if k not in defined:
            for line, text in locs:
                res.hit(line, text, "call-out to a figure or table that does not exist", k)
        if k == "Table 1":
            for line, text in locs:
                res.hit(line, text, "Table 1 called out (Quinn's note: no Table 1 call-out)", k)
    for k, line in defined.items():
        if k != "Table 1" and k not in called:
            res.hit(line, doc.clines[line - 1].strip(), "figure or table never called out in the text", k)
    res.notes.append("captions: " + ", ".join(sorted(defined)) + "; call-outs: " + (", ".join(sorted(called)) or "none"))
    return res


def row_wd_a4(plan, doc):
    res = Result("WD-A4", plan)
    counts = {}
    for u in doc.units():
        s = plan.strip_cites(u.text)
        for term, syns in plan.terms:
            for sy in syns:
                for m in re.finditer(r"\b" + re.escape(sy) + r"s?\b", s, re.I):
                    res.hit(u.line, u.text, f"synonym '{sy}' (term: {term})", m.group(0))
                    counts[sy] = counts.get(sy, 0) + 1
    res.notes.append("synonym counts: " + (", ".join(f"{k} {v}" for k, v in sorted(counts.items())) or "all zero"))
    return res


def coverage_of(plan, text):
    paras = V["outline"](text)
    caps = V["captions"](text)
    return V["coverage"](plan.tests, paras, caps), paras, caps


def row_ca01(plan, doc):
    res = Result("CA-01", plan)
    (cov, ot, op, unk), paras, caps = coverage_of(plan, doc.text)
    res.notes.append(f"Step 15 validator coverage functions on the build source: {len(paras)} id paragraphs, "
                     f"{len(caps)} caption comments, {len(cov)} tests covered")
    res.notes.append("The full validator (validate_outline.py) is not run on a draft: its paragraph text is the "
                     "line above each id comment, which on a draft is the support sentence, not Quinn's span; its "
                     "citation and EB-08 checks then misread. Its coverage matrix reads id comments only and is valid "
                     "on a draft.")
    for t in ot:
        res.hit(0, "", "orphan test (no paragraph covers it)", t)
    for p in op:
        res.hit(0, "", "orphan paragraph (covers no test)", p)
    for u in unk:
        res.hit(0, "", "unknown id in a comment", u)
    return res


def norm_num(x):
    try:
        f = float(x)
        return str(int(f)) if f == int(f) else ("%g" % f)
    except ValueError:
        return x


def echo_table(path=None):
    return json.loads(Path(path or FIX / "echo_values.json").read_text(encoding="utf-8"))["values"]


def echo_audit(doc, table, plan):
    rows = []
    units = [u for u in doc.units(locked=True)]
    for v in table:
        ctx = re.compile(v["context"], re.I)
        ex = re.compile(v["extract"], re.I)
        for u in units:
            s = plan.strip_cites(u.text)
            if not ctx.search(s):
                continue
            for m in ex.finditer(s):
                g = [x for x in m.groups() if x is not None]
                if "scale" in v:
                    key = norm_num(float(g[0]) * v["scale"][g[1].lower()])
                    ok = key in v["allowed"]
                elif "noun_map" in v:
                    key = f"{g[0]} {g[1].lower()}"
                    ok = g[0] in v["noun_map"].get(g[1].lower(), [])
                else:
                    key = "-".join(norm_num(x) for x in g)
                    ok = key in v["allowed"]
                rows.append((v["name"], v["design"], u.line, m.group(0), key, ok, u.text, u.locked))
    return rows


def row_cs01(plan, doc, table=None):
    res = Result("CS-01", plan)
    rows = echo_audit(doc, table or echo_table(), plan)
    for name, design, line, match, key, ok, text, lk in rows:
        if not ok:
            res.hit(line, text, f"echo value '{name}' differs from the design value ({design})", match)
    res.table = rows
    names = {}
    for r in rows:
        names[r[0]] = names.get(r[0], 0) + 1
    res.notes.append("locations per value: " + ", ".join(f"{k} {v}" for k, v in names.items()))
    return res


def nema_counts(units):
    out = []
    for u in units:
        s = u.text
        words = re.findall(r"[\w-]+", s)
        for m in re.finditer(r"NEMA (17|23)\b", s):
            before = re.findall(r"[\w-]+", s[:m.start()])[-4:]
            n = None
            for w in reversed(before):
                if w.lower() in NUMWORD:
                    n = NUMWORD[w.lower()]
                    break
                if w.isdigit():
                    n = int(w)
                    break
            if n is not None:
                out.append((u, f"NEMA {m.group(1)}", n, "each" in [w.lower() for w in words]))
        for m in re.finditer(r"\b(\w+) (?:[\w-]+ )?stepper motors\b", s, re.I):
            w = m.group(1).lower()
            if w in NUMWORD or w.isdigit():
                out.append((u, "stepper motors", NUMWORD.get(w) or int(w), False))
        for m in re.finditer(r"\b(\w+) DM556 drivers\b", s, re.I):
            w = m.group(1).lower()
            if w in NUMWORD or w.isdigit():
                out.append((u, "DM556 drivers", NUMWORD.get(w) or int(w), False))
    return out


def row_cs05(plan, doc):
    res = Result("CS-05", plan)
    want = {"NEMA 17": 3, "NEMA 23": 3, "stepper motors": 9, "DM556 drivers": 6}
    n = 0
    for u, what, cnt, each in nema_counts(doc.units(locked=True)):
        n += 1
        ok = cnt == want[what] or (each and cnt == 1 and what.startswith("NEMA"))
        if not ok:
            res.hit(u.line, u.text, f"count of {what} is {cnt}; design {want[what]} (one per support box when 'each')",
                    f"{cnt} {what}")
    res.notes.append(f"{n} counted mentions (NEMA 17, NEMA 23, stepper motors, DM556 drivers)")
    return res


THESIS_RULES = [
    ("extrusion", r"(\d+-\d+) aluminum extrusion", lambda v: re.escape(v[0])),
    ("collet range", r"from (\d+) to (\d+) mm", lambda v: rf"\b{v[0]} to {v[1]} mm"),
    ("lift motors", r"geared NEMA (\d+)", lambda v: rf"geared NEMA {v[0]}\b"),
    ("leadscrew length", r"(\d+)-meter-long leadscrews",
     lambda v: rf"\b{v[0]} m leadscrew|\b{v[0]}-meter|\b{int(v[0]) * 1000} mm leadscrew"),
    ("drill motors", r"NEMA (\d+) motors turn the drill", lambda v: rf"NEMA {v[0]}\b[^.]*\bdrill"),
    ("bevel teeth", r"(\d+)-tooth bevel ring", lambda v: rf"\b{v[0]}-tooth"),
    ("iris motors", r"smaller NEMA (\d+) motors close the iris", lambda v: rf"NEMA {v[0]}\b[^.]*\biris"),
]
THESIS_IGNORE = [r"\b3D\b", r"\bFigure \d+\b"]


def thesis_and_body(doc):
    sec1 = next((i for i, l in enumerate(doc.lines, 1) if re.match(r"^##\s+1\b", l.strip())), None)
    if sec1 is None:
        return None, []
    nxt = next((i for i, l in enumerate(doc.lines, 1) if i > sec1 and re.match(r"^##\s", l.strip())), doc.ref_line)
    span = next((s for s in doc.spans if sec1 < s.open_line < nxt), None)
    thesis = span.text.strip() if span else next((doc.clines[i - 1].strip() for i in range(sec1 + 1, nxt)
                                                  if doc.clines[i - 1].strip()), "")
    body = [u for u in doc.units(locked=True) if nxt <= u.line < doc.ref_line]
    return thesis, body


def row_cs08(plan, doc):
    res = Result("CS-08", plan)
    thesis, body = thesis_and_body(doc)
    if not thesis:
        res.hit(0, "", "no section 1 thesis found", "")
        return res
    body_text = " ".join(u.text for u in body)
    used = []
    for name, trx, brx in THESIS_RULES:
        for m in re.finditer(trx, thesis):
            used.append(m.span())
            b = brx(m.groups())
            if not re.search(b, body_text, re.I):
                res.hit(0, m.group(0), f"thesis number '{name}' has no body statement matching /{b}/", m.group(0))
            else:
                res.notes.append(f"{name}: thesis '{m.group(0)}' found in body /{b}/")
    for ig in THESIS_IGNORE:
        used += [m.span() for m in re.finditer(ig, thesis)]
    for m in re.finditer(r"\d+", thesis):
        if not any(a <= m.start() < b for a, b in used):
            res.hit(0, thesis[max(0, m.start() - 30):m.end() + 30], "thesis number with no CS-08 rule", m.group(0))
    return res


def citations(plan, units):
    """(unit, key, text, well_formed) for parenthetical and narrative citations."""
    out = []
    pc = plan.rx["P-CITE"]
    for u in units:
        s = u.text
        good = [m.span() for m in pc.finditer(s)]
        for m in pc.finditer(s):
            for part in m.group(0)[1:-1].split(";"):
                a = part.split(",")[0].strip()
                out.append((u, a.split(" et al.")[0].split(" & ")[0].strip(), m.group(0), True))
        for m in CW.NARR.finditer(s):
            out.append((u, CW.key(m.group(1)), m.group(0), True))
        for m in re.finditer(r"\(([^()]*)\)", s):
            if any(a <= m.start() < b for a, b in good):
                continue
            inner = m.group(1)
            if re.fullmatch(r"\d{4}[a-z]?|n\.d\.", inner.strip()):
                continue  # narrative year, counted above
            if re.search(r"\b\d{4}[a-z]?\b|n\.d\.", inner) and re.search(r"\b[A-Z][a-z]", inner):
                out.append((u, None, m.group(0), False))
    return out


def row_fb11(plan, doc):
    res = Result("FB-11", plan)
    units = doc.units(locked=True)
    refs = []
    for _, s in doc.ref_entries():
        refs += V["ref_authors"]("\n" + s)
    cites = citations(plan, units)
    cited = set()
    per_sent = {}
    for u, k, txt, ok in cites:
        if not ok:
            res.hit(u.line, u.text, "malformed citation (P-CITE no match)", txt)
            continue
        cited.add(k)
        per_sent.setdefault((u.line, u.text), []).append(k)
        if k not in refs:
            res.hit(u.line, u.text, "citation with no References entry", txt)
    for (line, text), ks in per_sent.items():
        for k in set(ks):
            if ks.count(k) > 1:
                res.hit(line, text, "one source cited more than once in one sentence (APA density rule)", k)
    for a in refs:
        if a not in cited:
            res.hit(doc.ref_line, a, "References entry never cited", a)
    ext = {t: re.match(r"References: ([A-Z][A-Za-z-]+(?: [A-Z][A-Za-z-]+)*)", r["src"]).group(1)
           for t, r in plan.rows.items() if r["group"] == "FACT" and r["src"].startswith("References:")}
    for pid, cov, facts, first, text in doc.paragraphs():
        keys = [k for u, k, _, ok in citations(plan, [Unit(first, s, "prose", False) for _, s in split_sentences(text)]) if ok]
        for f in facts:
            if f in ext and ext[f] not in keys:
                res.hit(first, text[:160], f"external FACT row {f} without its APA citation ({ext[f]}) in paragraph {pid}",
                        f)
        for k in set(keys):
            if k not in [ext[f] for f in facts if f in ext]:
                res.notes.append(f"{pid} (line {first}): citation {k} with no external FACT row in the paragraph's "
                                 f"facts list (not an FB-11 criterion; listed for the Orchestrator)")
    res.notes.append(f"references {len(refs)} ({', '.join(refs)}); citations {sum(1 for c in cites if c[3])}")
    return res


def row_fb12(plan, doc):
    res = Result("FB-12", plan)
    ents = []
    for i, s in doc.ref_entries():
        a = V["ref_authors"]("\n" + s)
        ents.append((i, s, a[0] if a else s))
    for (i1, s1, a1), (i2, s2, a2) in zip(ents, ents[1:]):
        if a1.lower() > a2.lower():
            res.hit(i2, s2, f"entry out of alphabetical order ('{a2}' after '{a1}')", a2)
    res.notes.append("entries: " + "; ".join(a for _, _, a in ents) +
                     ". APA 7 entry form is a reader check; hanging indent and double spacing are DOCX checks (Step 19)")
    return res


def strip_copy(text):
    return lockspans.strip(text)


def openers_rows(outline_text, doc_text):
    """Run check_outline_openers --identical on lockspans --strip copies; return rows and ref line of the outline copy."""
    with tempfile.TemporaryDirectory() as td:
        o, d = Path(td) / "outline_stripped.md", Path(td) / "doc_stripped.md"
        so, sd = strip_copy(outline_text), strip_copy(doc_text)
        o.write_text(so, encoding="utf-8")
        d.write_text(sd, encoding="utf-8")
        rows, matched, n_out, n_doc = openers_mod.check(o, so, d, 0.6, True)
    lines = so.split("\n")
    ref = next((i for i, l in enumerate(lines, 1) if re.match(r"^#{1,6}\s*References\b", l.strip())), len(lines) + 1)
    return rows, matched, n_out, n_doc, ref


def row_pq12(plan, doc, outline_text):
    res = Result("PQ-12", plan)
    rows, matched, n_out, n_doc, ref = openers_rows(outline_text, doc.text)
    for side, line, flag, score, o, d in rows:
        where = f"{'outline' if side == 'outline' else 'doc'} copy line {line}"
        if flag == "PUNCT" and side == "outline" and line > ref:
            res.kept.append((line, o, "PUNCT", "", "References entry: Quinn's locked entry copied verbatim (standing "
                             "ruling); PQ-12 amended at Step 16.2"))
            continue
        res.hit(line, (o or d), f"{flag} ({where}, score {score:.2f})", flag)
    res.notes.append(f"{matched} matched of {n_out} outline / {n_doc} paragraphs; flags "
                     + (", ".join(f"{k} {v}" for k, v in sorted(openers_mod.counts(rows).items())) or "0"))
    res._rows, res._ref = rows, ref
    return res


def row_pq15(plan, doc, outline_text, pq12=None):
    res = Result("PQ-15", plan)
    rows, ref = (pq12._rows, pq12._ref) if pq12 else openers_rows(outline_text, doc.text)[0::4]
    for side, line, flag, score, o, d in rows:
        if flag != "PUNCT":
            continue
        if line > ref:
            res.notes.append(f"outline copy line {line}: PUNCT on a References entry (not a topic sentence)")
            continue
        res.hit(line, o, "topic sentence with a colon or semicolon outside an APA citation (openers PUNCT)", "PUNCT")
    res.notes.append("one-claim check is a reader mark (X)")
    return res


def row_pq13(plan, doc, outline_text):
    res = Result("PQ-13", plan)
    if not doc.spans:
        res.notes.append("no spans")
        return res
    src = {s.id: s.text for s in lockspans.parse(outline_text)}
    for s in doc.spans:
        if s.id not in src:
            res.hit(s.open_line, s.id, "span id not in the outline", s.id)
        elif s.text.encode("utf-8") != src[s.id].encode("utf-8"):
            res.hit(s.open_line, s.text[:120], "span text differs from the outline span", s.id)
    for k in src:
        if k not in {s.id for s in doc.spans}:
            res.hit(0, k, "outline span missing from the build source", k)
    res.notes.append(f"lockspans parse PASS; {len(doc.spans)} spans; byte-identical "
                     f"{sum(1 for s in doc.spans if src.get(s.id) == s.text)} of {len(src)}")
    return res


def run_cmd(args):
    p = subprocess.run([sys.executable, "-X", "utf8"] + [str(a) for a in args], capture_output=True, text=True,
                       encoding="utf-8", cwd=str(REPO))
    return p.returncode, p.stdout + p.stderr


def row_pq11(plan, doc, build_path):
    res = Result("PQ-11", plan)
    rc, _ = run_cmd([SCRIPTS / "check_plain_order.py", "--controls"])
    res.notes.append(f"check_plain_order.py --controls exit {rc}")
    name = Path(build_path).name
    found = []
    for p in sorted(CR.rglob("*.md")):
        try:
            first = p.read_text(encoding="utf-8").split("\n", 1)[0]
        except (OSError, UnicodeDecodeError):
            continue
        m = re.match(r"^# check_plain_order\.py: (.+)$", first)
        if m and Path(m.group(1).strip()).name == name:
            body = p.read_text(encoding="utf-8")
            fl = re.search(r"FLAG total: (\d+)\. Locked-span flags: (\d+)", body)
            found.append((p, fl.group(1) if fl else "?", fl.group(2) if fl else "?"))
    if rc != 0:
        res.status = "FAIL"
    if not found:
        res.status = "FAIL"
        res.notes.append(f"no check_plain_order.py report for {name} under research/quinn/cr_scratch/")
    for p, f, lk in found:
        res.notes.append(f"report {p.relative_to(REPO).as_posix()}: FLAG {f} outside locked text, {lk} locked; "
                         "disposition of each FLAG row is checked in the writer and editor logs")
    if found and rc == 0:
        latest = max(found, key=lambda f: f[0].stat().st_mtime)
        if latest[1] not in ("0", "?"):
            res.status = "CANDIDATES"
            res.hits.append((0, str(latest[0].name), "FLAG rows to disposition", latest[1]))
    return res


def row_sr11(plan):
    res = Result("SR-11", plan)
    rc, out = run_cmd([TALLY, plan.path])
    m = re.search(r"Suite checks: (PASS|FAIL) \((\d+) problems\)", out)
    res.notes.append(f"tally_report_tests.py exit {rc}: " + (m.group(0) if m else "no suite line"))
    for line in out.split("\n"):
        if "length limit" in line:
            res.hit(0, line.strip(), "criterion sets a length limit", line.strip())
    if rc != 0 and not res.hits:
        res.hit(0, out.strip()[-200:], "tally suite checks fail", "tally")
    return res


def row_cw01(plan, doc):
    res = Result("CW-01", plan)
    rc, out = run_cmd([CWATCH, "--controls"])
    res.notes.append(f"citation_watch.py --controls exit {rc}")
    if rc != 0:
        res.hit(0, out.strip()[-200:], "citation watch controls fail", "controls")
    total, rows, flags = CW.watch(doc.text)
    res.notes.append(f"CW-02 record: citations {total}; paragraphs with citations {len(rows)}; flags {len(flags)}"
                     + ("".join(f"; FLAG {f}" for f in flags)))
    return res


def run_rows(plan, doc, outline_text, build_path):
    out = []
    pq12 = None
    for tid in ROWS:
        if tid in NOT_RUN:
            r = Result(tid, plan)
            r.status = "NOT RUN"
            r.notes.append("needs the DOCX or PDF (Step 19 build)")
            out.append(r)
            continue
        if tid == "SR-01":
            r = row_sr01(plan, doc)
        elif tid in PATTERN_ROWS:
            r = run_pattern_row(tid, plan, doc, PATTERN_ROWS[tid], doc.units())
        elif tid in WHOLE_FILE:
            r = run_pattern_row(tid, plan, doc, WHOLE_FILE[tid], doc.units(whole=True))
        elif tid in READER_ALL:
            r = run_pattern_row(tid, plan, doc, READER_ALL[tid], doc.units(locked=True, headings=True, comments=True))
        elif tid == "WD-A1":
            r = row_wd_a1(plan, doc)
        elif tid == "WD-A3":
            r = row_wd_a3(plan, doc)
        elif tid == "WD-A4":
            r = row_wd_a4(plan, doc)
        elif tid == "CA-01":
            r = row_ca01(plan, doc)
        elif tid == "CS-01":
            r = row_cs01(plan, doc)
        elif tid == "CS-05":
            r = row_cs05(plan, doc)
        elif tid == "CS-08":
            r = row_cs08(plan, doc)
        elif tid == "PQ-11":
            r = row_pq11(plan, doc, build_path)
        elif tid == "PQ-12":
            r = pq12 = row_pq12(plan, doc, outline_text)
        elif tid == "PQ-13":
            r = row_pq13(plan, doc, outline_text)
        elif tid == "PQ-15":
            r = row_pq15(plan, doc, outline_text, pq12)
        elif tid == "SR-11":
            r = row_sr11(plan)
        elif tid == "FB-11":
            r = row_fb11(plan, doc)
        elif tid == "FB-12":
            r = row_fb12(plan, doc)
        elif tid == "CW-01":
            r = row_cw01(plan, doc)
        else:
            raise SystemExit(f"no runner for {tid}")
        if tid in SCOPE_NOTE:
            r.notes.insert(0, "scope: " + SCOPE_NOTE[tid])
        if tid == "SR-05":
            for h in r.hits:
                if re.search(r"wing ?nut", h[1], re.I) and re.search(r"\d", h[1]):
                    r.notes.append(f"L{h[0]}: P-TORQUE hit with a number on the wing nut (criterion failure)")
        out.append(r.finish())
    return out


# ---------------------------------------------------------------- controls

def fdoc(name):
    return Doc(read(FIX / name), name)


def controls(plan, outline_text):
    rows = []

    def c(det, kind, desc, ok, obs=""):
        rows.append((det, kind, desc, "PASS" if ok else "FAIL", obs))

    zero = fdoc("zero.md")
    zu = zero.units()

    def n_hits(name, d, units=None):
        return pattern_hits(plan, name, d.units() if units is None else units, d)

    # Tells: zero and one planted hit per alternative
    bad = fdoc("bad_tells.md")
    for name, tid in [("P-BANNED", "PQ-01"), ("P-PUFF", "PQ-05"), ("P-ING", "PQ-06"), ("P-COPULA", "PQ-07"),
                      ("P-DASH", "PQ-08")]:
        z = n_hits(name, zero)
        c(f"{name} ({tid})", "zero", "zero.md reads 0", not z, f"{len(z)} hits")
        fired = {h[2] for h in n_hits(name, bad)}
        alts = [a for a, _ in plan.alts[name]]
        miss = [a for a in alts if a not in fired]
        c(f"{name} ({tid})", "known-bad", f"bad_tells.md fires every alternative ({len(alts)})", not miss,
          f"{len(alts) - len(miss)} of {len(alts)} fired" + (f"; missing {miss}" if miss else ""))
    # P-DASH table delimiter rows (19.3c)
    dz = fdoc("dash_table_zero.md")
    z = n_hits("P-DASH", dz)
    c("P-DASH (PQ-08)", "zero", "dash_table_zero.md: three tables, delimiter rows only, read 0 (19.3c)", not z,
      f"{len(z)} hits" + (f" on lines {sorted({h[0] for h in z})}" if z else ""))
    db = n_hits("P-DASH", fdoc("dash_table_bad.md"))
    got = sorted((h[0], h[3]) for h in db)
    c("P-DASH (PQ-08)", "known-bad", "dash_table_bad.md: em dash in a table cell and prose -- fire, delimiter row reads 0 "
      "(19.3c)", got == [(7, "—"), (10, "--"), (10, "--")], f"{len(got)} hits: {got}")
    # P-NEGPAR
    z = n_hits("P-NEGPAR", zero)
    c("P-NEGPAR (PQ-02)", "zero", "zero.md reads 0", not z, f"{len(z)} hits")
    b = run_pattern_row("PQ-02", plan, fdoc("bad_negpar.md"), "P-NEGPAR", fdoc("bad_negpar.md").units())
    c("P-NEGPAR (PQ-02)", "known-bad", "bad_negpar.md: both sentences fire", len({h[0] for h in b.hits}) == 2,
      f"{len(b.hits)} hits on {len({h[0] for h in b.hits})} lines: " + ", ".join(h[3] for h in b.hits))
    pdoc = fdoc("para_negpar.md")
    p = run_pattern_row("PQ-02", plan, pdoc, "P-NEGPAR", pdoc.units()).finish()
    c("P-NEGPAR (PQ-02)", "paraphrase", "para_negpar.md: live-Y contrast dispositioned KEEP, 0 candidates",
      not p.hits and len(p.kept) == 1, f"candidates {len(p.hits)}, kept {len(p.kept)}")
    # P-PROC
    z = n_hits("P-PROC", zero)
    c("P-PROC (PQ-03)", "zero", "zero.md reads 0", not z, f"{len(z)} hits")
    b = n_hits("P-PROC", fdoc("bad_proc.md"))
    c("P-PROC (PQ-03)", "known-bad", "bad_proc.md: both sentences fire", len({h[0] for h in b}) == 2,
      ", ".join(h[3] for h in b))
    # PQ-04 manual: fixture integrity only
    for fn, want, kind in [("trick_zero.md", 8, "zero"), ("trick_bad.md", 8, "known-bad"), ("trick_para.md", 1, "paraphrase")]:
        d = fdoc(fn)
        n = len([1 for i, l in enumerate(d.clines, 1) if l.strip() and i > 1])
        c("Trick sentences (PQ-04, manual)", kind, f"{fn}: {want} items for the reader (reader marks: "
          f"{'8' if kind == 'known-bad' else '0'})", n == want, f"{n} items")
    # P-HEDGE, P-SOFT
    z1, z2 = row_sr01(plan, zero).finish(), n_hits("P-SOFT", zero)
    c("P-HEDGE, P-SOFT (SR-01, SR-02)", "zero", "zero.md: SR-01 PASS, P-SOFT 0", z1.status == "PASS" and not z2,
      f"SR-01 {z1.status}, P-SOFT {len(z2)}")
    bd = fdoc("bad_hedge.md")
    b1, b2 = row_sr01(plan, bd).finish(), n_hits("P-SOFT", bd)
    heads = [h for h in b1.hits if h[2].startswith("heading")]
    c("P-HEDGE, P-SOFT (SR-01, SR-02)", "known-bad", "bad_hedge.md: Limitations heading, 'Core retention was not tested.', 'may' fire",
      bool(heads) and any("Core retention was not tested." in h[1] and not h[2].startswith("heading") for h in b1.hits)
      and any(h[3].lower() == "may" for h in b2),
      f"SR-01 {len(b1.hits)} hits ({', '.join(h[3] for h in b1.hits)}), P-SOFT {', '.join(h[3] for h in b2)}")
    pd = fdoc("para_hedge.md")
    p1, p2 = row_sr01(plan, pd).finish(), n_hits("P-SOFT", pd)
    c("P-HEDGE, P-SOFT (SR-01, SR-02)", "paraphrase", "para_hedge.md: top triangle sentence passes",
      p1.status == "PASS" and not p2, f"SR-01 {p1.status}, P-SOFT {len(p2)}")
    # Single-pattern detectors with zero / bad / paraphrase fixtures
    for name, tid, badf, parf, zero_note in [
            ("P-CORE", "SR-03", "bad_core.md", "para_core.md", "zero.md (holds the seven-collet sentence) reads 0"),
            ("P-GEARBOX", "SR-04", "bad_gearbox.md", "para_gearbox.md", "zero.md reads 0"),
            ("P-TORQUE", "SR-05", "bad_torque.md", "para_torque.md", "zero.md reads 0"),
            ("P-TEST", "SR-06", "bad_test.md", None, "zero.md reads 0"),
            ("P-STALE", "CS-02", "bad_stale.md", None, "zero.md reads 0")]:
        z = n_hits(name, zero)
        c(f"{name} ({tid})", "zero", zero_note, not z, f"{len(z)} hits")
        b = n_hits(name, fdoc(badf))
        c(f"{name} ({tid})", "known-bad", f"{badf} fires", bool(b), ", ".join(h[3] for h in b) or "0 hits")
        if parf:
            p = n_hits(name, fdoc(parf))
            c(f"{name} ({tid})", "paraphrase", f"{parf} passes", not p, f"{len(p)} hits")
    if "seven collets hold cores from 90 to 105 mm" not in zero.text:
        c("P-CORE (SR-03)", "zero", "zero.md holds the seven-collet sentence", False, "sentence missing")
    # P-EMAIL, P-PRIVATE (whole file)
    be = fdoc("bad_email.md")
    for name, tid in [("P-EMAIL", "SR-07"), ("P-PRIVATE", "SR-08")]:
        z = n_hits(name, zero, zero.units(whole=True))
        c(f"{name} ({tid})", "zero", "zero.md (every line) reads 0", not z, f"{len(z)} hits")
        b = n_hits(name, be, be.units(whole=True))
        c(f"{name} ({tid})", "known-bad", "bad_email.md fires", bool(b), ", ".join(h[3] for h in b) or "0 hits")
    rows.append(("P-EMAIL, P-PRIVATE (SR-07, SR-08)", "DOCX", "DOCX built from zero.md / DOCX with an address in "
                 "core properties", "NOT RUN", "Step 19 build"))
    # P-PROCESS, P-KEY
    bp, pk = fdoc("bad_process.md"), fdoc("para_key.md")
    for name, tid in [("P-PROCESS", "SR-09"), ("P-KEY", "SR-10")]:
        z = n_hits(name, zero)
        c(f"{name} ({tid})", "zero", "zero.md reads 0", not z, f"{len(z)} hits")
        b = n_hits(name, bp)
        c(f"{name} ({tid})", "known-bad", "bad_process.md fires", bool(b), ", ".join(h[3] for h in b) or "0 hits")
        p = n_hits(name, pk)
        c(f"{name} ({tid})", "paraphrase", "para_key.md ('The input spider') passes", not p, f"{len(p)} hits")
    # P-OLDNAME, P-INTCITE (reader text incl. comments)
    for name, tid, zf, bf, pf, nbad in [("P-OLDNAME", "CS-09", "oldname_zero.md", "oldname_bad.md", "oldname_para.md", 5),
                                         ("P-INTCITE", "CS-10", "intcite_zero.md", "intcite_bad.md", None, 2)]:
        def ra(d):
            return n_hits(name, d, d.units(locked=True, headings=True, comments=True))
        z = ra(fdoc(zf))
        c(f"{name} ({tid})", "zero", f"{zf} reads 0", not z, f"{len(z)} hits")
        b = ra(fdoc(bf))
        c(f"{name} ({tid})", "known-bad", f"{bf}: each of {nbad} planted lines fires", len({h[0] for h in b}) == nbad,
          f"{len({h[0] for h in b})} lines: " + ", ".join(h[3] for h in b))
        if pf:
            p = ra(fdoc(pf))
            c(f"{name} ({tid})", "paraphrase", f"{pf} (verb 'stand') reads 0", not p, f"{len(p)} hits")
    # External citation check and P-CITE (FB-11)
    zc = row_fb11(plan, fdoc("zero_cite.md")).finish()
    c("P-CITE and external citation check (FB-11)", "zero", "zero_cite.md: three APA citations (one group author, "
      "one n.d.) with entries, each external row cited: 0 problems", zc.status == "PASS", f"{len(zc.hits)} problems")
    be2 = row_fb11(plan, fdoc("bad_cite_ext.md")).finish()
    c("External citation check (FB-11)", "known-bad", "bad_cite_ext.md: F-54 sentence with its citation removed fires",
      any("without its APA citation" in h[2] for h in be2.hits), "; ".join(h[2] for h in be2.hits))
    bc = row_fb11(plan, fdoc("bad_cite.md")).finish()
    c("P-CITE (FB-11)", "known-bad", "bad_cite.md: citation with no entry and '(Morley 2026)' both fire",
      any("no References entry" in h[2] for h in bc.hits) and any("malformed" in h[2] for h in bc.hits),
      "; ".join(f"{h[2]}: {h[3]}" for h in bc.hits))
    # P-ABBR (WD-A1)
    za = row_wd_a1(plan, fdoc("zero_abbr.md")).finish()
    c("P-ABBR (WD-A1)", "zero", "zero_abbr.md: defined ICD, Prusa XL, V-wheel, V-ridge read 0", za.status == "PASS",
      f"{len(za.hits)} hits")
    ba = row_wd_a1(plan, fdoc("bad_abbr.md")).finish()
    c("P-ABBR (WD-A1)", "known-bad", "bad_abbr.md: undefined ICD fires", [h[3] for h in ba.hits] == ["ICD"],
      ", ".join(h[3] for h in ba.hits) or "0 hits")
    fl = row_wd_a1(plan, Doc("## Appendix A Electronics\n\nFigure A1 shows the wiring, and Table B1 lists the routes.\n",
                             "a1_label")).finish()
    c("P-ABBR (WD-A1)", "paraphrase", "figure and table labels (Figure A1, Table B1) read 0", fl.status == "PASS",
      ", ".join(h[3] for h in fl.hits) or "0 hits")
    dz = row_wd_a1(plan, fdoc("designation_abbr.md")).finish()
    c("P-ABBR (WD-A1)", "zero", "designation_abbr.md: designations M3, M4, T6, E0, E1, PSU2, HIWIN read 0 (17.4b)",
      dz.status == "PASS", ", ".join(h[3] for h in dz.hits) or "0 hits")
    db = row_wd_a1(plan, fdoc("designation_abbr_bad.md")).finish()
    c("P-ABBR (WD-A1)", "known-bad", "designation_abbr_bad.md: E0, E1, PSU2 read 0, undefined USB fires (17.4b)",
      [h[3] for h in db.hits] == ["USB"], ", ".join(h[3] for h in db.hits) or "0 hits")
    # Echo-site audit (CS-01)
    ze = row_cs01(plan, zero).finish()
    c("Echo-site audit (CS-01)", "zero", "zero.md with echo_values.json: 0 mismatches, values located",
      ze.status == "PASS" and len(ze.table) >= 2, f"{len(ze.hits)} mismatches, {len(ze.table)} locations")
    bdoc = fdoc("bad_echo.md")
    bec = row_cs01(plan, bdoc).finish()
    c("Echo-site audit (CS-01)", "known-bad", "bad_echo.md: 85 to 105 against 90 to 105 fires",
      len(bec.hits) == 1 and "85" in bec.hits[0][3], ", ".join(h[3] for h in bec.hits) or "0 mismatches")
    # Script controls
    for script, tid in [("check_plain_order.py", "PQ-11"), ("check_outline_openers.py", "PQ-12"),
                        ("lockspans.py", "PQ-13")]:
        rc, _ = run_cmd([SCRIPTS / script, "--controls"])
        c(f"{script} ({tid})", "zero, known-bad, paraphrase", f"{script} --controls exit 0", rc == 0, f"exit {rc}")
    rc, _ = run_cmd([CWATCH, "--controls"])
    c("citation_watch.py (CW-01)", "zero, known-bad", "citation_watch.py --controls exit 0", rc == 0, f"exit {rc}")
    rc, _ = run_cmd([TALLY, "--controls"])
    c("tally_report_tests.py (SR-11)", "zero, known-bad", "tally_report_tests.py --controls exit 0", rc == 0, f"exit {rc}")
    # PQ-12 amendment
    for fn, want, kind, desc in [("pq12_ref.md", "PASS", "zero", "pq12_ref.md: PUNCT on a References entry only: PASS"),
                                 ("pq12_body.md", "FAIL", "known-bad", "pq12_body.md: PUNCT on a body paragraph: FAIL")]:
        t = read(FIX / fn)
        r = row_pq12(plan, Doc(t, fn), t).finish()
        c("PQ-12 amendment (check_outline_openers.py)", kind, desc, r.status == want,
          f"{r.status}, hits {len(r.hits)}, kept {len(r.kept)}")
    # PQ-13 byte identity
    lz = read(SCRIPTS / "controls" / "lockspans_zero.md")
    r0 = row_pq13(plan, Doc(lz, "lockspans_zero.md"), lz).finish()
    c("PQ-13 span identity", "zero", "lockspans_zero.md against itself: 0 differ", r0.status == "PASS", r0.status)
    lb = lz.replace("Dummy locked text stays", "Dummy locked text remains")
    r1 = row_pq13(plan, Doc(lb, "changed"), lz).finish()
    c("PQ-13 span identity", "known-bad", "one word changed inside L1: DIFFERS fires", r1.status == "FAIL", r1.status)
    # Coverage matrix (CA-01), on the outline
    (cov, ot, op, unk), paras, caps = coverage_of(plan, outline_text)
    c("Coverage matrix (CA-01)", "zero", "report_outline.md: full matrix, no orphans", not ot and not op and not unk,
      f"orphan tests {ot}, orphan paragraphs {op}, unknown {unk}")
    _, ot2, _, _ = V["coverage"](plan.tests, [p for p in paras if p["id"] != "P5.18"], caps)
    c("Coverage matrix (CA-01)", "known-bad", "delete P5.18: F-42 orphaned", "F-42" in ot2, f"orphans {ot2}")
    _, ot3, _, _ = V["coverage"](plan.tests, paras, [x for x in caps if x["id"] != "Table 1"])
    c("Coverage matrix (CA-01)", "known-bad", "delete the Table 1 caption comment: FAB-01 orphaned", "FAB-01" in ot3,
      f"orphans {ot3}")
    _, _, op4, _ = V["coverage"](plan.tests, paras + [{"id": "PX", "sent": "Plant.", "covers": [], "facts": []}], caps)
    c("Coverage matrix (CA-01)", "known-bad", "planted paragraph with no test: orphaned", op4 == ["PX"], f"{op4}")
    # Rows outside the Controls table (Principle 9 applies to every gate the runner runs)
    d0 = Doc("See Figure 1.\n\n*Figure 1. Jig.*\n\n*Table 1. Parts.*\n", "a3_zero")
    d1 = Doc("See Figure 2 and Table 1.\n\n*Figure 1. Jig.*\n\n*Table 1. Parts.*\n", "a3_bad")
    r0, r1 = row_wd_a3(plan, d0).finish(), row_wd_a3(plan, d1).finish()
    c("Call-outs (WD-A3)", "zero", "Figure 1 called, Table 1 not called: PASS", r0.status == "PASS", r0.status)
    c("Call-outs (WD-A3)", "known-bad", "Figure 2 missing, Figure 1 uncalled, Table 1 called: 3 hits", len(r1.hits) == 3,
      ", ".join(h[2].split(" (")[0] for h in r1.hits))
    r0 = row_wd_a4(plan, Doc("The wing nut drives the clamp sleeve, and the leadscrews lift the sled.\n", "a4z")).finish()
    r1 = row_wd_a4(plan, Doc("The wingnut drives the holder, and the jackscrews lift the carriage.\n", "a4b")).finish()
    c("Term list (WD-A4)", "zero", "terms only: 0", r0.status == "PASS", f"{len(r0.hits)} hits")
    c("Term list (WD-A4)", "known-bad", "wingnut, the holder, jackscrews, carriage: 4 hits", len(r1.hits) == 4,
      ", ".join(h[3] for h in r1.hits))
    r0 = row_cs05(plan, Doc("Three NEMA 23 motors turn the drill. Three smaller NEMA 17 motors close the iris. "
                            "One NEMA 23 drill motor attaches to each support box. Nine stepper motors run from one "
                            "board. Six DM556 drivers run the drill and iris motors.\n", "c5z")).finish()
    r1 = row_cs05(plan, Doc("Four NEMA 23 motors turn the drill. Eight stepper motors run from one board.\n", "c5b")).finish()
    c("Motor counts (CS-05)", "zero", "design counts: 0", r0.status == "PASS", f"{len(r0.hits)} hits")
    c("Motor counts (CS-05)", "known-bad", "four NEMA 23, eight stepper motors: 2 hits", len(r1.hits) == 2,
      ", ".join(h[3] for h in r1.hits))
    th = plan.thesis
    body_ok = ("## 2 Body\n\nThe 30-6060 extrusion. Cores from 90 to 105 mm. Three 100-to-1 geared NEMA 17 lift "
               "motors turn 1 m leadscrews. Three NEMA 23 motors turn the drill. The 96-tooth ring. Three NEMA 17 "
               "iris motors.\n")
    r0 = row_cs08(plan, Doc(f"## 1 Thesis\n\n<!-- LOCKED L2 -->\n{th}\n<!-- /LOCKED L2 -->\n\n{body_ok}", "c8z")).finish()
    r1 = row_cs08(plan, Doc(f"## 1 Thesis\n\n<!-- LOCKED L2 -->\n{th}\n<!-- /LOCKED L2 -->\n\n"
                            + body_ok.replace("96-tooth", "90-tooth").replace("90 to 105", "85 to 105"), "c8b")).finish()
    c("Thesis to body (CS-08)", "zero", "plan thesis, body with every value: 0", r0.status == "PASS",
      f"{len(r0.hits)} hits")
    c("Thesis to body (CS-08)", "known-bad", "body with 85 to 105 and 90-tooth: 2 hits", len(r1.hits) == 2,
      ", ".join(h[3] for h in r1.hits))
    refs_ok = "## References\n\nAvia Semiconductor. (n.d.). A.\n\nLeadshine. (2009). B.\n"
    r0 = row_fb12(plan, Doc(refs_ok, "f12z")).finish()
    r1 = row_fb12(plan, Doc("## References\n\nLeadshine. (2009). B.\n\nAvia Semiconductor. (n.d.). A.\n", "f12b")).finish()
    c("Reference order (FB-12)", "zero", "alphabetical entries: 0", r0.status == "PASS", f"{len(r0.hits)} hits")
    c("Reference order (FB-12)", "known-bad", "swapped entries: 1 hit", len(r1.hits) == 1, f"{len(r1.hits)} hits")
    return rows


def render_controls(rows):
    out = ["| Detector | Control | Case | Result | Observed |", "|---|---|---|---|---|"]
    out += [f"| {d} | {k} | {desc} | {r} | {o.replace('|', '/')} |" for d, k, desc, r, o in rows]
    return "\n".join(out)


def controls_ok(rows):
    return all(r[3] in ("PASS", "NOT RUN") for r in rows)


# ---------------------------------------------------------------- report

def esc(s):
    return str(s).replace("|", "/").replace("\n", " ")


def render(build, plan, outline_path, results, crow):
    out = [f"# run_report_tests.py: {Path(build).as_posix()}", "",
           f"Date {datetime.date.today().isoformat()}. Plan `{plan.path.name}` sha256 {sha(plan.path)[:16]}; build source "
           f"sha256 {sha(build)[:16]}; outline `{Path(outline_path).name}` sha256 {sha(outline_path)[:16]}.", "",
           f"Controls: {sum(1 for r in crow if r[3] == 'PASS')} PASS, {sum(1 for r in crow if r[3] == 'FAIL')} FAIL, "
           f"{sum(1 for r in crow if r[3] == 'NOT RUN')} NOT RUN (DOCX). "
           + ("Output counts." if controls_ok(crow) else "A control failed: output does not count."), "",
           "## Summary", "", "| ID | Group | Mode | Sev | Result | Hits | Kept |", "|---|---|---|---|---|---|---|"]
    for r in results:
        out.append(f"| {r.id} | {r.group} | {r.mode} | {r.sev} | {r.status} | {len(r.hits)} | {len(r.kept)} |")
    a_fail = [r.id for r in results if r.mode == "A" and r.status == "FAIL"]
    out += ["", f"A-mode FAIL: {', '.join(a_fail) or 'none'}. "
            f"X-mode CANDIDATES: {', '.join(r.id for r in results if r.status == 'CANDIDATES') or 'none'}. "
            f"NOT RUN: {', '.join(r.id for r in results if r.status == 'NOT RUN')}.", "", "## Rows", ""]
    for r in results:
        out.append(f"### {r.id} ({r.group}, {r.mode}, {r.sev}): {r.status}")
        out.append("")
        for n in r.notes:
            out.append(f"- {esc(n)}")
        if r.hits:
            out += ["", "| Line | Pattern alternative or check | Match | Sentence |", "|---|---|---|---|"]
            out += [f"| {h[0]} | `{esc(h[2])}` | {esc(h[3])} | {esc(h[1])} |" for h in r.hits]
        if r.kept:
            out += ["", "Kept (disposition):", "", "| Line | Pattern | Match | Sentence | Reason |", "|---|---|---|---|---|"]
            out += [f"| {k[0]} | `{esc(k[2])}` | {esc(k[3])} | {esc(k[1])} | {esc(k[4])} |" for k in r.kept]
        if r.id == "CS-01" and getattr(r, "table", None):
            out += ["", "| Value | Design | Line | Text | Key | Match | Locked |", "|---|---|---|---|---|---|---|"]
            out += [f"| {t[0]} | {esc(t[1])} | {t[2]} | {esc(t[3])} | {esc(t[4])} | {'yes' if t[5] else 'NO'} | "
                    f"{'yes' if t[7] else ''} |" for t in r.table]
        out.append("")
    out += ["## Controls", "", render_controls(crow), ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("build", nargs="?")
    ap.add_argument("--plan", default=str(REPO / "report_test_plan.md"))
    ap.add_argument("--outline", default=str(REPO / "report_outline.md"))
    ap.add_argument("--report")
    ap.add_argument("--controls", action="store_true")
    a = ap.parse_args(argv)
    plan = Plan(a.plan)
    outline_text = read(a.outline)
    crow = controls(plan, outline_text)
    if a.controls:
        print(render_controls(crow))
        ok = controls_ok(crow)
        print(f"\ncontrols: {sum(1 for r in crow if r[3] == 'PASS')} PASS, {sum(1 for r in crow if r[3] == 'FAIL')} FAIL, "
              f"{sum(1 for r in crow if r[3] == 'NOT RUN')} NOT RUN; exit {0 if ok else 1}")
        return 0 if ok else 1
    if not a.build or not a.report:
        print("usage: run_report_tests.py BUILD_SOURCE --plan PLAN --report PATH | --controls", file=sys.stderr)
        return 2
    try:
        doc = Doc(read(a.build), a.build)
    except lockspans.LockError as e:
        print(f"error (malformed marker): {e}", file=sys.stderr)
        return 2
    results = run_rows(plan, doc, outline_text, a.build)
    Path(a.report).write_text(render(a.build, plan, a.outline, results, crow), encoding="utf-8")
    for r in results:
        print(f"{r.id}\t{r.group}\t{r.mode}\t{r.sev}\t{r.status}\t{len(r.hits)}")
    a_fail = [r.id for r in results if r.mode == "A" and r.status == "FAIL"]
    ok = controls_ok(crow) and not a_fail
    print(f"A-mode FAIL: {', '.join(a_fail) or 'none'}; controls {'PASS' if controls_ok(crow) else 'FAIL'}; "
          f"report {a.report}; exit {0 if ok else 1}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
