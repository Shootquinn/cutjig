"""Step 12.5 checker: buildability review and shopping list.

Usage:
  python step12.5_check.py [--build PATH] [--shop PATH] [--release DIR] [--groups S,C,...]
  python step12.5_check.py --red        stubs in a temp dir, all tests run, counts printed
  python step12.5_check.py --selftest   synthetic passing fixture, then the 7 planted controls

Stdlib only. One line per test. Exit 1 on any failure (selftest: on a fixture failure or a silent control).
Test ids and rules: research/quinn/cr_scratch/step12.5_test_plan.md.
"""
import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEF_BUILD = ROOT / "research/quinn/cr_scratch/step12.5_buildability.md"
DEF_SHOP = ROOT / "research/quinn/shopping_list_2026-12-10.md"
DEF_REL = ROOT / "release"

GROUPS = ["Steel and plate", "8020", "PVC", "Fasteners", "Bearings and couplings", "Motors and electrical"]
BUILD_H2 = ["Find list", "Tool and operation map", "Motor acceptance", "Gap list", "Assembly-order walk", "Findings"]
OPS = {"saw", "jigsaw", "drill", "tap", "mill", "lathe", "insert", "print", "weld"}
FLAG_OPS = {"mill", "lathe", "weld"}
STATUS = ("on hand", "find", "buy unless found", "buy")
SETS = ["Drill", "Iris", "Lift"]
FIELDS = {  # field: keywords (any)
    "frame": ["frame"],
    "holding torque": ["holding torque"],
    "rated current": ["current"],
    "resistance or inductance": ["resistance", "inductance"],
    "body length": ["body length"],
    "shaft diameter": ["shaft diameter"],
    "flat or key": ["flat", "key"],
}
NUMERIC_FIELDS = ["holding torque", "rated current", "resistance or inductance", "body length", "shaft diameter"]
ITEM5 = ("Anchor and guide bearings", "Shaft coupling", "Jackscrew locknut")
GAP_PARTS = ["nema 23 mount", "pinion", "bevel ring", "race", "iris drive", "back cap"]
COLS = {
    "find": ["item", "qty", "size", "substitute", "feeds", "source", "status"],
    "tool": ["operation", "part", "qty", "tool needed", "tool on hand", "flag"],
    "register": ["motor", "set", "basis", "gearbox"],
    "field": ["field", "basis value", "accept", "reject", "source"],
    "ruling": ["set", "ruling", "deciding number"],
    "gap": ["part", "released by sean", "released by quinn", "buy line", "owner", "release path"],
    "walk": ["step", "parts in hand", "found or bought", "tool access", "two-person", "problem"],
    "findings": ["finding", "owner"],
}


# ---------- markdown parsing ----------

def norm(s):
    return re.sub(r"[\s`*]+", "", s.lower())


def section(text, title, level):
    """Body under the first heading of `level` whose title contains `title` (case-insensitive)."""
    if text is None:
        return None
    lines = text.splitlines()
    pat = re.compile(r"^(#{1,6})\s+(.*)$")
    start = None
    for i, ln in enumerate(lines):
        m = pat.match(ln)
        if not m:
            continue
        lv = len(m.group(1))
        if start is None:
            if lv == level and title.lower() in m.group(2).lower():
                start = i + 1
        elif lv <= level:
            return "\n".join(lines[start:i])
    return None if start is None else "\n".join(lines[start:])


def headings(text, level):
    if text is None:
        return []
    return [m.group(1).strip() for m in re.finditer(r"^#{%d}\s+(.*)$" % level, text, re.M)]


def tables(text):
    """List of (header, rows); rows are lists of cells."""
    out = []
    if not text:
        return out
    cur = None
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("|") and s.endswith("|") and len(s) > 1:
            cells = [c.strip() for c in s[1:-1].split("|")]
            if cur is None:
                cur = [cells, []]
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            else:
                cur[1].append(cells)
        else:
            if cur:
                out.append(tuple(cur))
            cur = None
    if cur:
        out.append(tuple(cur))
    return out


def col(header, key):
    for i, h in enumerate(header):
        if key in h.lower():
            return i
    return None


def cell(row, i):
    return row[i].strip() if i is not None and i < len(row) else ""


def table_with(text, kind):
    """First table in text whose header carries every required column of `kind`."""
    for h, rows in tables(text):
        if all(col(h, k) is not None for k in COLS[kind]):
            return h, rows
    return None


def first_num(s):
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group(0)) if m else None


def empty(s):
    return norm(s) in ("", "-", "--", "n/a", "na", "tbd", "?")


# ---------- release ----------

def load_release(rel):
    R = {}
    bom = (rel / "bom.md").read_text(encoding="utf-8")

    def rows_of(title, namekey):
        h, rows = tables(section(bom, title, 2))[0]
        ni, qi = col(h, namekey), col(h, "qty")
        out = []
        for r in rows:
            out.append({"name": cell(r, ni), "qty": int(first_num(cell(r, qi))), "assumed": "ASSUMED" in "|".join(r),
                        "cls": cell(r, col(h, "class"))})
        return out

    R["built"] = rows_of("Built parts", "part")
    R["bought"] = rows_of("Bought", "item")
    R["stock"] = rows_of("Stock to buy", "stock")
    R["fast"] = rows_of("Fasteners and inserts", "item")
    cut = (rel / "cut_list.md").read_text(encoding="utf-8")
    h, rows = tables(section(cut, "Cuts", 2))[0]
    R["cut"] = sorted({cell(r, col(h, "stock")) for r in rows})
    pl = (rel / "print_list.md").read_text(encoding="utf-8")
    h, rows = tables(section(pl, "Printed parts", 2))[0]
    R["print"] = [{"name": cell(r, col(h, "part")), "qty": int(first_num(cell(r, col(h, "qty")))),
                   "hours": first_num(cell(r, col(h, "hours total")))} for r in rows]
    R["print_hours"] = round(sum(p["hours"] for p in R["print"]), 1)
    wl = (rel / "weld_list.md").read_text(encoding="utf-8")
    wt = tables(section(wl, "Welds", 2))
    R["weld"] = [cell(r, 1) for r in wt[0][1]] if wt else []
    bh = (rel / "basement_hours.md").read_text(encoding="utf-8")
    h, rows = tables(section(bh, "Operations", 2))[0]
    ops = set()
    for r in rows:
        p, part = cell(r, col(h, "process")).lower(), cell(r, col(h, "part"))
        if p in OPS and p != "print":
            ops.add((p, part))
    for p in R["print"]:
        ops.add(("print", p["name"]))
    for w in R["weld"]:
        ops.add(("weld", w))
    R["ops"] = sorted(ops)
    ao = (rel / "assembly_order.md").read_text(encoding="utf-8")
    h, rows = tables(section(ao, "Steps", 2))[0]
    R["steps"] = [cell(r, col(h, "no")) for r in rows]
    return R


# ---------- deliverable views ----------

class Doc:
    def __init__(self, build, shop):
        self.b, self.s = build, shop
        fl = section(build, "Find list", 2)
        self.find = []  # dicts
        self.find_ok = False
        for g in GROUPS:
            gs = section(fl, g, 3) if fl is not None else None
            t = table_with(gs, "find")
            if t:
                self.find_ok = True
                h, rows = t
                for r in rows:
                    self.find.append({k: cell(r, col(h, k)) for k in COLS["find"]} | {"group": g})
        tm = section(build, "Tool and operation map", 2)
        self.tm_text = tm
        t = table_with(tm, "tool")
        self.tool = [{k: cell(r, col(t[0], k)) for k in COLS["tool"]} for r in t[1]] if t else None
        ma = section(build, "Motor acceptance", 2)
        self.ma = ma
        t = table_with(section(ma, "Motor register", 3), "register")
        self.reg = [{k: cell(r, col(t[0], k)) for k in COLS["register"]} for r in t[1]] if t else None
        self.fields = {}
        for st in SETS:
            t = table_with(section(ma, st, 3) if ma else None, "field")
            self.fields[st] = [{k: cell(r, col(t[0], k)) for k in COLS["field"]} for r in t[1]] if t else None
        t = table_with(section(ma, "Gearbox ruling", 3), "ruling")
        self.ruling = [{k: cell(r, col(t[0], k)) for k in COLS["ruling"]} for r in t[1]] if t else None
        t = table_with(section(build, "Gap list", 2), "gap")
        self.gap = [{k: cell(r, col(t[0], k)) for k in COLS["gap"]} for r in t[1]] if t else None
        t = table_with(section(build, "Assembly-order walk", 2), "walk")
        self.walk = [{k: cell(r, col(t[0], k)) for k in COLS["walk"]} for r in t[1]] if t else None
        t = table_with(section(build, "Findings", 2), "findings")
        self.findings = [{k: cell(r, col(t[0], k)) for k in COLS["findings"]} for r in t[1]] if t else None
        # shopping list
        self.loc = {g: section(shop, g, 2) for g in GROUPS}
        self.legend_text = section(shop, "Legend", 2)
        self.items, self.checks, self.listlines = [], [], []
        for g in GROUPS:
            body = self.loc[g]
            if body is None:
                continue
            h3 = ""
            for ln in body.splitlines():
                m = re.match(r"^###\s+(.*)", ln)
                if m:
                    h3 = m.group(1).lower()
                    continue
                if re.match(r"^\s*([-*+]|\d+[.)])\s", ln):
                    self.listlines.append((g, h3, ln))
                    if re.match(r"^\s*[-*+]\s\[[ xX]\]\s", ln):
                        (self.checks if "checklist" in h3 else self.items).append((g, h3, ln))

    def find_named(self, name):
        n = re.escape(norm(name))
        return [f for f in self.find if re.search(n + r"(?!\d)", norm(f["item"]))]


def legend(doc):
    """(exact codes, family regexes, entries with empty definitions)."""
    exact, fam, bad = set(), [], []
    t = doc.legend_text or ""
    pairs = []
    for ln in t.splitlines():
        m = re.match(r"^\s*[-*]\s+`?([^:`]+?)`?\s*[:=]\s*(.*)$", ln)
        if m:
            pairs.append((m.group(1).strip(), m.group(2).strip()))
    for h, rows in tables(t):
        for r in rows:
            if len(r) >= 2:
                pairs.append((r[0].strip("` "), r[1].strip()))
    for k, d in pairs:
        if not d:
            bad.append(k)
        if "<n>" in k:
            fam.append(re.compile(re.escape(k).replace(re.escape("<n>"), r"\d+(?:\.\d+)?")))
        else:
            exact.add(k)
    return exact, fam, bad, pairs


CODE_RE = re.compile(r"[A-Za-z0-9]+(?:[-.][A-Za-z0-9]+)*")


def codes_in(text):
    out = set()
    for tok in CODE_RE.findall(text):
        if (re.search(r"[A-Z]", tok) and re.search(r"\d", tok)) or re.search(r"[A-Z]{2,}", tok):
            out.add(tok.rstrip("."))
    return out


# ---------- tests ----------

TESTS = []


def test(tid, desc):
    def deco(fn):
        TESTS.append((tid, desc, fn))
        return fn
    return deco


def need(x, what):
    if x is None:
        raise Missing(what)
    return x


class Missing(Exception):
    pass


def bad(lst):
    return (not lst), lst


# S: structure
@test("S1", "buildability: six H2 sections present")
def _(R, D):
    return bad([h for h in BUILD_H2 if section(D.b, h, 2) is None])


@test("S2", "find list: exactly the six location groups as H3, in order, each with a table")
def _(R, D):
    fl = need(section(D.b, "Find list", 2), "## Find list")
    hs = headings(fl, 3)
    probs = [] if [h.lower() for h in hs] == [g.lower() for g in GROUPS] else ["H3 order/set: %s" % hs]
    probs += [g for g in GROUPS if not table_with(section(fl, g, 3), "find")]
    return bad(probs)


@test("S3", "required columns present in every required table")
def _(R, D):
    probs = []
    for name, v in [("tool map", D.tool), ("motor register", D.reg), ("gearbox ruling", D.ruling),
                    ("gap list", D.gap), ("assembly walk", D.walk), ("findings", D.findings)]:
        if v is None:
            probs.append(name)
    probs += ["%s field table" % s for s in SETS if D.fields[s] is None]
    if not D.find_ok:
        probs.append("find list")
    return bad(probs)


@test("S4", "shopping list: six location H2 in order, then Legend")
def _(R, D):
    hs = [h.lower() for h in headings(D.s, 2)]
    want = [g.lower() for g in GROUPS] + ["legend"]
    got = [h for h in hs if any(w in h for w in want)]
    ok = len(got) == 7 and all(w in g for w, g in zip(want, got))
    return ok, [] if ok else ["H2: %s" % hs]


# C: coverage
def built(R, printed):
    return [b for b in R["built"] if (b["cls"] == "printed") == printed]


def feeds_all(D):
    return " ; ".join(f["feeds"] for f in D.find)


@test("C1", "bom Built (non-printed): part id named in a find-list Feeds cell")
def _(R, D):
    need(D.find or None, "find rows")
    fa = feeds_all(D)
    return bad([b["name"] for b in built(R, False) if not re.search(r"(?<![A-Za-z_])%s(?![A-Za-z_])" % re.escape(b["name"]), fa)])


@test("C2", "bom Built (non-printed): Feeds gives 'part_id xN' with N = release qty")
def _(R, D):
    need(D.find or None, "find rows")
    fa = feeds_all(D)
    out = []
    for b in built(R, False):
        ns = [int(n) for n in re.findall(r"(?<![A-Za-z_])%s\s*x\s*(\d+)" % re.escape(b["name"]), fa)]
        if b["qty"] not in ns:
            out.append("%s want x%d got %s" % (b["name"], b["qty"], ns))
    return bad(out)


def print_rows(D):
    return [t for t in need(D.tool, "tool map") if norm(t["operation"]).startswith("print")]


@test("C3", "printed parts (bom printed + print_list): tool-map print row present")
def _(R, D):
    pr = print_rows(D)
    names = {b["name"] for b in built(R, True)} | {p["name"] for p in R["print"]}
    return bad(sorted(n for n in names if not any(norm(n) in norm(t["part"]) for t in pr)))


@test("C4", "printed parts: tool-map print row Qty = release qty")
def _(R, D):
    pr = print_rows(D)
    want = {b["name"]: b["qty"] for b in built(R, True)} | {p["name"]: p["qty"] for p in R["print"]}
    out = []
    for n, q in sorted(want.items()):
        got = [first_num(t["qty"]) for t in pr if norm(n) in norm(t["part"])]
        if got and q not in got:
            out.append("%s want %d got %s" % (n, q, got))
    return bad(out)


def presence(R, D, key):
    need(D.find or None, "find rows")
    out = []
    names = {}
    for r in R[key]:
        names[r["name"]] = names.get(r["name"], 0) + 1
    for n, k in names.items():
        if len(D.find_named(n)) < k:
            out.append("%s (need %d rows)" % (n, k))
    return bad(out)


def qty(R, D, key):
    need(D.find or None, "find rows")
    out = []
    by = {}
    for r in R[key]:
        by.setdefault(r["name"], []).append(r["qty"])
    for n, qs in by.items():
        got = [first_num(f["qty"]) for f in D.find_named(n)]
        pool = list(got)
        for q in qs:
            if q in pool:
                pool.remove(q)
            elif got:
                out.append("%s want %d got %s" % (n, q, got))
    return bad(out)


@test("C5", "bom Bought: every row named in a find-list Item")
def _(R, D):
    return presence(R, D, "bought")


@test("C6", "bom Bought: find-list Qty = release Qty")
def _(R, D):
    return qty(R, D, "bought")


@test("C7", "bom Stock to buy: every row named in a find-list Item")
def _(R, D):
    return presence(R, D, "stock")


@test("C8", "bom Stock to buy: find-list Qty = release Qty")
def _(R, D):
    return qty(R, D, "stock")


@test("C9", "bom Fasteners and inserts: every row named in a find-list Item (one row per release row)")
def _(R, D):
    return presence(R, D, "fast")


@test("C10", "bom Fasteners and inserts: find-list Qty = release Qty")
def _(R, D):
    return qty(R, D, "fast")


@test("C11", "cut_list: every stock named in a find-list Item")
def _(R, D):
    need(D.find or None, "find rows")
    return bad([s for s in R["cut"] if not D.find_named(s.split(" (")[0])
                and not any(norm(s) in norm(f["item"] + f["size"]) for f in D.find)])


@test("C12", "weld_list: tool-map weld rows = release welds")
def _(R, D):
    wr = [t for t in need(D.tool, "tool map") if norm(t["operation"]).startswith("weld")]
    return (len(wr) == len(R["weld"])), ["weld rows %d, release %d" % (len(wr), len(R["weld"]))]


# F: find-list row fields
def frows(D):
    return need(D.find or None, "find rows")


@test("F1", "find rows: Qty starts with a number")
def _(R, D):
    return bad([f["item"] for f in frows(D) if not re.match(r"^\s*\d", f["qty"])])


@test("F2", "find rows: Size filled")
def _(R, D):
    return bad([f["item"] for f in frows(D) if empty(f["size"])])


@test("F3", "find rows: substitute given, or 'none acceptable' with a reason")
def _(R, D):
    out = []
    for f in frows(D):
        s = f["substitute"]
        if empty(s):
            out.append(f["item"])
        elif "none acceptable" in s.lower() and len(re.sub(r"(?i)none acceptable[\s:;,.-]*", "", s)) < 5:
            out.append(f["item"] + " (no reason)")
    return bad(out)


@test("F4", "find rows: Feeds filled")
def _(R, D):
    return bad([f["item"] for f in frows(D) if empty(f["feeds"])])


@test("F5", "find rows: Status is on hand / find / buy / buy unless found")
def _(R, D):
    return bad([f["item"] for f in frows(D) if not f["status"].lower().strip().startswith(STATUS)])


@test("F6", "find rows: Source cites a file (.md or .yaml)")
def _(R, D):
    return bad([f["item"] for f in frows(D) if not re.search(r"\.(md|yaml)\b", f["source"])])


# M: motors
def reg(D):
    return need(D.reg, "motor register")


@test("M1", "motor register: 9 rows D1-D3, I1-I3, L1-L3")
def _(R, D):
    ids = sorted(norm(r["motor"]).upper() for r in reg(D))
    want = sorted(["D1", "D2", "D3", "I1", "I2", "I3", "L1", "L2", "L3"])
    return ids == want, ["got %s" % ids]


@test("M2", "motor register: every row has a basis")
def _(R, D):
    return bad([r["motor"] for r in reg(D) if empty(r["basis"])])


@test("M3", "motor register: basis per set (D 23HS30-3004S, L 17HS19-2004S1, I NEMA 17)")
def _(R, D):
    want = {"D": "23hs30-3004s", "L": "17hs19-2004s1", "I": "nema17"}
    return bad([r["motor"] for r in reg(D) if want.get(norm(r["motor"])[:1].upper(), "#") not in norm(r["basis"])])


def ftab(D, st):
    return need(D.fields[st], "%s field table" % st)


def field_rows(D, st, key):
    return [r for r in ftab(D, st) if any(k in r["field"].lower() for k in FIELDS[key])]


@test("M4", "each set: checklist rows frame, holding torque, rated current, resistance/inductance, body length, shaft diameter, flat/key")
def _(R, D):
    return bad(["%s: %s" % (st, k) for st in SETS for k in FIELDS if not field_rows(D, st, k)])


@test("M5", "each set: every field row has an accept threshold")
def _(R, D):
    return bad(["%s: %s" % (st, r["field"]) for st in SETS for r in ftab(D, st) if empty(r["accept"])])


@test("M6", "each set: every field row has a reject condition")
def _(R, D):
    return bad(["%s: %s" % (st, r["field"]) for st in SETS for r in ftab(D, st) if empty(r["reject"])])


@test("M7", "each set: numeric fields carry a number in the accept threshold")
def _(R, D):
    return bad(["%s: %s" % (st, k) for st in SETS for k in NUMERIC_FIELDS
                for r in field_rows(D, st, k) if not re.search(r"\d", r["accept"])])


@test("M8", "gearbox ruling per set: required / permitted / rejected, with a number")
def _(R, D):
    rl = need(D.ruling, "gearbox ruling")
    out = []
    for st in SETS:
        rows = [r for r in rl if st.lower() in r["set"].lower()]
        if not rows:
            out.append(st + " missing")
            continue
        r = rows[0]
        if not re.search(r"(?i)\b(required|permitted|rejected)\b", r["ruling"]):
            out.append(st + " ruling word")
        if not re.search(r"\d", r["deciding number"]):
            out.append(st + " no number")
    return bad(out)


@test("M9", "basis values on the record: drill holding 1.9, lift holding 0.59, lift body length threshold cites 95")
def _(R, D):
    out = []
    if not any("1.9" in r["basis value"] for r in field_rows(D, "Drill", "holding torque")):
        out.append("drill holding 1.9")
    if not any("0.59" in r["basis value"] for r in field_rows(D, "Lift", "holding torque")):
        out.append("lift holding 0.59")
    if not any("95" in r["accept"] + r["reject"] for r in field_rows(D, "Lift", "body length")):
        out.append("lift body length 95")
    return bad(out)


@test("M10", "shopping list: Motors section has a checklist block per set with checkboxes")
def _(R, D):
    need(D.loc["Motors and electrical"], "## Motors and electrical")
    return bad([st for st in SETS if not any(st.lower() in h3 for g, h3, ln in D.checks if g == "Motors and electrical")])


# O: operations
def tool(D):
    return need(D.tool, "tool map")


@test("O1", "every release operation (basement_hours saw..insert, print_list, weld_list) has a tool-map row")
def _(R, D):
    out = []
    for p, part in R["ops"]:
        if not any(norm(t["operation"]).startswith(p) and norm(part) in norm(t["part"]) for t in tool(D)):
            out.append("%s %s" % (p, part))
    return bad(out)


@test("O2", "tool-map rows: tool needed named, or FLAG")
def _(R, D):
    return bad(["%s %s" % (t["operation"], t["part"]) for t in tool(D) if empty(t["tool needed"]) and empty(t["flag"])])


@test("O3", "tool-map mill, lathe and weld rows carry FLAG")
def _(R, D):
    return bad(["%s %s" % (t["operation"], t["part"]) for t in tool(D)
                if norm(t["operation"]).startswith(tuple(FLAG_OPS)) and "flag" not in t["flag"].lower()])


@test("O4", "tool-map rows: Tool on hand filled (value or UNKNOWN)")
def _(R, D):
    return bad(["%s %s" % (t["operation"], t["part"]) for t in tool(D) if empty(t["tool on hand"])])


@test("O5", "print hours line: 'Print hours total: <h> h of 300 h', <h> = print_list sum")
def _(R, D):
    m = re.search(r"(?i)print hours total\D*?(\d+(?:\.\d+)?)\s*h\b[^\n]*?\b300\s*h", need(D.tm_text, "tool map") or "")
    ok = bool(m) and abs(float(m.group(1)) - R["print_hours"]) < 0.05
    return ok, ["want %.1f, line %s" % (R["print_hours"], m.group(0) if m else None)]


# A: ASSUMED
def buy_or_confirmed(f):
    return "buy" in f["status"].lower() or "confirmed" in f["source"].lower()


@test("A1", "every ASSUMED Bought / Stock / Fastener row: find row status buy, or Source 'confirmed'")
def _(R, D):
    need(D.find or None, "find rows")
    out = []
    for key in ("bought", "stock", "fast"):
        for r in R[key]:
            if not r["assumed"]:
                continue
            m = [f for f in D.find_named(r["name"]) if first_num(f["qty"]) == r["qty"]] or D.find_named(r["name"])
            if not m or not any(buy_or_confirmed(f) for f in m):
                out.append(r["name"])
    return bad(out)


@test("A2", "Detail 12.5 item 5: bearings, coupling, M10x0.75 locknut bought or confirmed")
def _(R, D):
    need(D.find or None, "find rows")
    return bad([n for n in ITEM5
                if not any(buy_or_confirmed(f) for f in D.find_named(n))])


# G: gaps
def gap(D):
    return need(D.gap, "gap list")


@test("G1", "gap list: NEMA 23 mount, pinion, bevel ring, race, iris drive, back cap each a row")
def _(R, D):
    return bad([p for p in GAP_PARTS if not any(p in r["part"].lower() for r in gap(D))])


@test("G2", "gap list: owner Sean, Quinn or NONE")
def _(R, D):
    return bad([r["part"] for r in gap(D) if not re.match(r"^(Sean|Quinn|NONE)\b", r["owner"])])


@test("G3", "gap list: release path filled")
def _(R, D):
    return bad([r["part"] for r in gap(D) if empty(r["release path"])])


@test("G4", "gap list: released-by-Sean, released-by-Quinn and buy-line cells filled (NO / Y / N count)")
def _(R, D):
    return bad([r["part"] for r in gap(D) if empty(r["released by sean"]) or empty(r["released by quinn"])
                or not re.match(r"^[YN]\b", r["buy line"])])


# W: assembly walk
def walk(D):
    return need(D.walk, "assembly walk")


@test("W1", "walk: every assembly_order.md step present")
def _(R, D):
    got = {re.sub(r"\D", "", r["step"]) for r in walk(D)}
    return bad([s for s in R["steps"] if s not in got])


@test("W2", "walk: parts in hand filled (or 'none')")
def _(R, D):
    return bad([r["step"] for r in walk(D) if empty(r["parts in hand"])])


@test("W3", "walk: found or bought is Y or N")
def _(R, D):
    return bad([r["step"] for r in walk(D) if not re.match(r"^[YN]\b", r["found or bought"])])


@test("W4", "walk: tool access filled")
def _(R, D):
    return bad([r["step"] for r in walk(D) if empty(r["tool access"])])


@test("W5", "walk: two-person lift Y or N")
def _(R, D):
    return bad([r["step"] for r in walk(D) if not re.match(r"^[YN]\b", r["two-person"])])


@test("W6", "walk: every N row states the problem")
def _(R, D):
    return bad([r["step"] for r in walk(D) if r["found or bought"].startswith("N") and empty(r["problem"])])


# N: findings
@test("N1", "findings: owner Sean, Quinn or human")
def _(R, D):
    return bad([r["finding"][:40] for r in need(D.findings, "findings") if not re.match(r"^(Sean|Quinn|human)\b", r["owner"], re.I)])


@test("N2", "findings: finding text filled")
def _(R, D):
    return bad([r["owner"] for r in need(D.findings, "findings") if empty(r["finding"])])


# P: shopping list
@test("P1", "shopping: every list line in a location section is a checkbox '- [ ]'")
def _(R, D):
    need(D.listlines or None, "list lines")
    return bad([ln.strip()[:60] for g, h3, ln in D.listlines if not re.match(r"^\s*[-*+]\s\[[ xX]\]\s", ln)])


@test("P2", "shopping: each location section has at least one checkbox")
def _(R, D):
    need(D.s, "shopping list")
    have = {g for g, h3, ln in D.items + D.checks}
    return bad([g for g in GROUPS if g not in have])


@test("P3", "shopping: every item line carries substitutes inline ('sub:')")
def _(R, D):
    need(D.items or None, "item lines")
    return bad([ln.strip()[:60] for g, h3, ln in D.items if "sub:" not in ln.lower()])


@test("P4", "shopping: every code on the page defined in the Legend")
def _(R, D):
    need(D.s, "shopping list")
    need(D.legend_text, "## Legend")
    exact, fam, _bad, pairs = legend(D)
    need(pairs or None, "legend entries")
    body = D.s.replace(D.legend_text, "")
    und = sorted(c for c in codes_in(body) if c not in exact and not any(f.match(c) for f in fam))
    return bad(und)


@test("P5", "shopping: legend entries have definitions")
def _(R, D):
    need(D.legend_text, "## Legend")
    exact, fam, badk, pairs = legend(D)
    need(pairs or None, "legend entries")
    return bad(badk)


@test("P6", "shopping: every find-list row with status find or buy is an item line")
def _(R, D):
    need(D.items or None, "item lines")
    txt = norm(" ".join(ln for g, h3, ln in D.items))
    return bad([f["item"] for f in frows(D) if f["status"].lower().startswith(("find", "buy")) and norm(f["item"]) not in txt])


@test("P7", "shopping: every item line starts with a quantity after the checkbox")
def _(R, D):
    need(D.items or None, "item lines")
    return bad([ln.strip()[:60] for g, h3, ln in D.items if not re.match(r"^\s*[-*+]\s\[[ xX]\]\s+\d", ln)])


# X
@test("X1", "both files exist; no TBD / TODO / XXX placeholder")
def _(R, D):
    out = [n for n, t in (("build", D.b), ("shop", D.s)) if t is None]
    out += [n for n, t in (("build", D.b), ("shop", D.s)) if t and re.search(r"\b(TBD|TODO|XXX)\b", t)]
    return bad(out)


# ---------- runner ----------

def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8") if p.exists() else None


def run(R, build, shop, groups=None, quiet=False):
    D = Doc(build, shop)
    res = {}
    for tid, desc, fn in TESTS:
        if groups and tid.rstrip("0123456789") not in groups:
            continue
        try:
            ok, info = fn(R, D)
        except Missing as e:
            ok, info = False, ["MISSING %s" % e]
        except Exception as e:  # noqa: BLE001
            ok, info = False, ["ERROR %r" % e]
        res[tid] = ok
        if not quiet:
            extra = "" if ok else " :: " + "; ".join(str(i) for i in info[:8]) + (" (+%d)" % (len(info) - 8) if len(info) > 8 else "")
            print("%s %s %s%s" % ("PASS" if ok else "FAIL", tid, desc, extra))
    return res


# ---------- fixture and controls ----------

def fixture(R):
    groups_of = {"stock": "Steel and plate", "bought": "Bearings and couplings", "fast": "Fasteners"}
    rows = {g: [] for g in GROUPS}
    for key in ("bought", "stock", "fast"):
        for i, r in enumerate(R[key]):
            st = "buy unless found" if (r["assumed"] or r["name"] in ITEM5) else "find"
            rows[groups_of[key]].append([r["name"], str(r["qty"]), "per release", "none acceptable: fixture reason",
                                         "release row", "release/bom.md", st])
    for b in built(R, False):
        rows["8020"].append(["stock for " + b["name"], "1", "per release", "fixture substitute",
                             "%s x%d fixture" % (b["name"], b["qty"]), "release/bom.md", "on hand"])
    for c in R["cut"]:
        rows["8020"].append([c, "1", "per cut list", "fixture substitute", "cut stock", "release/cut_list.md", "on hand"])
    rows["PVC"].append(["pvc fixture", "1", "x", "fixture substitute", "link_pipe", "release/bom.md", "on hand"])
    rows["Motors and electrical"].append(["motor fixture", "1", "x", "fixture substitute", "liftmotor", "release/bom.md", "on hand"])
    hdr = "| Item | Qty | Size | Acceptable substitutes | Feeds | Source | Status |\n|---|---|---|---|---|---|---|\n"
    b = ["# fixture", "## Find list"]
    for g in GROUPS:
        b += ["### " + g, hdr + "\n".join("| " + " | ".join(r) + " |" for r in rows[g]), ""]
    b += ["## Tool and operation map", "| Operation | Part | Qty | Tool needed | Tool on hand | FLAG |", "|---|---|---|---|---|---|"]
    pq = {p["name"]: p["qty"] for p in R["print"]}
    for p, part in R["ops"]:
        b.append("| %s | %s | %s | hand tool | UNKNOWN | %s |" % (p, part, pq.get(part, 1), "FLAG %s" % p if p in FLAG_OPS else ""))
    b += ["", "Print hours total: %.1f h of 300 h." % R["print_hours"], "", "## Motor acceptance", "### Motor register",
          "| Motor | Set | Basis | Gearbox |", "|---|---|---|---|"]
    bases = {"D": "23HS30-3004S", "I": "NEMA 17 generic", "L": "17HS19-2004S1"}
    for s in "DIL":
        for i in (1, 2, 3):
            b.append("| %s%d | x | %s | none |" % (s, i, bases[s]))
    for st in SETS:
        b += ["### " + st, "| Field | Basis value | Accept threshold | Reject condition | Source |", "|---|---|---|---|---|"]
        for k in FIELDS:
            bv = {"Drill": "1.9", "Lift": "0.59"}.get(st, "0.4") if k == "holding torque" else "1"
            acc = "<= 95" if (st == "Lift" and k == "body length") else ">= 1"
            b.append("| %s | %s | %s | < 1 | fixture.md |" % (k, bv, acc))
    b += ["### Gearbox ruling", "| Set | Ruling | Deciding number |", "|---|---|---|"]
    b += ["| %s | rejected | ratio 1 |" % st for st in SETS]
    b += ["", "## Gap list", "| Part | Released by Sean | Released by Quinn | Buy line needed | Owner | Release path |", "|---|---|---|---|---|---|"]
    b += ["| %s | NO | NO | N | NONE | fixture path |" % p for p in GAP_PARTS]
    b += ["", "## Assembly-order walk", "| Step | Parts in hand | Found or bought | Tool access | Two-person lift | Problem |", "|---|---|---|---|---|---|"]
    b += ["| %s | none | Y | ok | N |  |" % s for s in R["steps"]]
    b += ["", "## Findings", "| No | Finding | Owner |", "|---|---|---|", "| 1 | fixture finding | Quinn |", ""]
    s = ["# fixture shopping list"]
    for g in GROUPS:
        s.append("## " + g)
        for r in rows[g]:
            if r[6].startswith(("find", "buy")):
                s.append("- [ ] %s x %s (sub: %s)" % (r[1], r[0], r[3]))
        if g == "Motors and electrical":
            for st in SETS:
                s += ["### %s motor checklist" % st, "- [ ] nameplate read"]
        elif not any(r[6].startswith(("find", "buy")) for r in rows[g]):
            s.append("- [ ] 1 x fixture item (sub: fixture)")
        s.append("")
    body = "\n".join(s)
    s += ["## Legend"] + ["- %s: fixture definition" % c for c in sorted(codes_in(body))]
    return "\n".join(b) + "\n", "\n".join(s) + "\n"


def controls(R, build, shop):
    """(name, expected test id, mutated build, mutated shop)."""
    out = []
    # K1: a bom Fasteners row deleted from the find list
    tgt = R["fast"][0]["name"]
    lines = build.splitlines()
    i = next(i for i, ln in enumerate(lines) if ln.startswith("| " + tgt + " |"))
    out.append(("K1 bom row deleted from find list", "C9", "\n".join(lines[:i] + lines[i + 1:]), shop))
    # K2: motor register row with no basis
    out.append(("K2 motor row with no basis", "M2", build.replace("| L2 | x | 17HS19-2004S1 | none |", "| L2 | x |  | none |"), shop))
    # K3: operation with no tool and no FLAG
    out.append(("K3 operation with no tool and no FLAG", "O2", re.sub(r"\| drill \| column \| (\d+) \| hand tool \|", r"| drill | column | \1 |  |", build, count=1), shop))
    # K4: quantity off by one
    r = R["fast"][0]
    out.append(("K4 quantity off by one", "C10", build.replace("| %s | %d |" % (r["name"], r["qty"]), "| %s | %d |" % (r["name"], r["qty"] + 1), 1), shop))
    # K5: shopping line with no checkbox
    out.append(("K5 shopping line with no checkbox", "P1", build, shop.replace("- [ ] ", "- ", 1)))
    # K6: undefined code on the shopping list
    out.append(("K6 undefined code on shopping list", "P4", build, shop.replace("(sub: ", "(sub: ZQ-99 ", 1)))
    # K7: ASSUMED row neither bought nor confirmed
    a = next(r for r in R["bought"] if r["assumed"])
    out.append(("K7 ASSUMED row neither bought nor confirmed", "A1",
                build.replace("| %s | %d | per release | none acceptable: fixture reason | release row | release/bom.md | buy unless found |" % (a["name"], a["qty"]),
                              "| %s | %d | per release | none acceptable: fixture reason | release row | release/bom.md | find |" % (a["name"], a["qty"])), shop))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", default=str(DEF_BUILD))
    ap.add_argument("--shop", default=str(DEF_SHOP))
    ap.add_argument("--release", default=str(DEF_REL))
    ap.add_argument("--groups", default="")
    ap.add_argument("--red", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    R = load_release(Path(a.release))
    groups = set(g.strip() for g in a.groups.split(",") if g.strip()) or None
    if a.red:
        with tempfile.TemporaryDirectory() as td:
            bp, sp = Path(td, "step12.5_buildability.md"), Path(td, "shopping_list_2026-12-10.md")
            bp.write_text("# Step 12.5 buildability review\n", encoding="utf-8")
            sp.write_text("# Shopping list 2026-12-10\n", encoding="utf-8")
            res = run(R, read(bp), read(sp), groups)
        f = sum(not v for v in res.values())
        print("RED: %d failed, %d passed, %d tests" % (f, len(res) - f, len(res)))
        return 0
    if a.selftest:
        build, shop = fixture(R)
        print("-- fixture")
        res = run(R, build, shop)
        f = sum(not v for v in res.values())
        print("FIXTURE: %d failed, %d passed, %d tests" % (f, len(res) - f, len(res)))
        silent = 0
        for name, tid, mb, ms in controls(R, build, shop):
            if mb == build and ms == shop:
                print("CONTROL %s -> NOT PLANTED" % name)
                silent += 1
                continue
            r = run(R, mb, ms, quiet=True)
            fired = [k for k, v in r.items() if not v]
            hit = tid in fired
            silent += not hit
            print("CONTROL %s -> %s %s (failed: %s)" % (name, "FIRES" if hit else "SILENT", tid, ",".join(fired)))
        return 1 if (f or silent) else 0
    res = run(R, read(a.build), read(a.shop), groups)
    f = sum(not v for v in res.values())
    print("TOTAL: %d failed, %d passed, %d tests" % (f, len(res) - f, len(res)))
    return 1 if f else 0


if __name__ == "__main__":
    sys.exit(main())
