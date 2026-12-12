"""Step 8.75.15f: row checks for the shop release (plan rows K, T and O). Pure functions over a Ctx(rel, root, parts); each returns a list of
"FAIL <row>: <reason>" lines (empty = pass). tests/test_release_rows.py drives them against the live release, the baseline snapshot and edited copies.

Directories: CUTJIG_RELEASE_DIR (default repo release/) holds the seven tables; CUTJIG_ROOT_DIR (default the repo root) holds bom_purchased.md and
bom_stock_allocation.md. Build-of-record inputs (params.yaml, parts_cache/step8, results/) come from the repo.
Accepted release forms (what the checks read):
  K-12  a Bought row carries DECLARED, ASSUMED, DERIVED or "user's" in any cell (or a Status column holding one of them).
  K-13  an ASSUMED table row carries a pointer "OI-n" (also "open item n"); a table under "## Open items" has one row per n with a
        column whose header contains "clos" (what closes it) and one containing "where", both non-empty.
  K-17  Bought rows named by Item: supply (24 V, 3 x 2.0 A), isolator (2-pole, hasp), lockout tag, drivers (0.75 V; Owned "on hand", no "buy").
  O-04  a step that inserts T-nuts reads "T-nuts into" with its member in Parts; covering steps are read from Parts (t_joint, foot_saddle,
        stand_receiver, tower, rail) and from a plywood bolt step.
  O-10  a step names fasteners as "N M6 x 22" (N digits or a word, optional "x") = N placed in the step; "N M6 x 22 each" or "per <unit>"
        within three words after the size multiplies by the step's Qty in basement_hours.md Operations (assembly row); "N M6 x 22 each = T"
        states the total (T must equal N x Qty); "= T M6 x 22" states the step total and replaces that size's other tokens in the step."""
import math
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "release"))
import release_check as RC  # noqa: E402

ROOT_FILES = ("bom_purchased.md", "bom_stock_allocation.md")
TABLES = ["bom.md", "cut_list.md", "print_list.md", "drilling_templates.md", "weld_list.md", "assembly_order.md", "basement_hours.md"]


# ------------------------------------------------------------------ directories and context
class Ctx:
    def __init__(self, rel, root, parts):
        self.rel, self.root, self.parts = pathlib.Path(rel), pathlib.Path(root), pathlib.Path(parts)


def live_ctx():
    return Ctx(os.environ.get("CUTJIG_RELEASE_DIR") or ROOT / "release", os.environ.get("CUTJIG_ROOT_DIR") or ROOT, ROOT / "parts_cache" / "step8")


def copy_ctx(tmp, base=None, edits=None, parts_edits=None):
    """Copy the release tables and the two root BOM files of base (default live) into tmp; apply edits {file name: [fn(text) -> text]}."""
    base = base or live_ctx()
    rel, root = pathlib.Path(tmp) / "rel", pathlib.Path(tmp) / "root"
    rel.mkdir(parents=True)
    root.mkdir()
    for t in TABLES:
        if (base.rel / t).is_file():
            shutil.copy(base.rel / t, rel / t)
    for t in ROOT_FILES:
        if (base.root / t).is_file():
            shutil.copy(base.root / t, root / t)
    for name, fns in (edits or {}).items():
        p = (root if name in ROOT_FILES else rel) / name
        s = p.read_text(encoding="utf-8")
        for fn in fns:
            s = fn(s)
        p.write_text(s, encoding="utf-8")
    parts = base.parts
    if parts_edits:
        parts = pathlib.Path(tmp) / "parts"
        parts.mkdir()
        for f in base.parts.glob("*.json"):
            shutil.copy(f, parts / f.name)
        for name, fns in parts_edits.items():
            s = (parts / name).read_text(encoding="utf-8")
            for fn in fns:
                s = fn(s)
            (parts / name).write_text(s, encoding="utf-8")
    return Ctx(rel, root, parts)


# ------------------------------------------------------------------ table reading and editing
num = RC.num


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def mk(cs):
    return "| " + " | ".join(cs) + " |"


def tables(path):
    t = RC.read_tables(path)
    return t if t is not None else {}


def tab(path, prefix):
    """Rows (dicts, lower-case keys) of the first table whose heading starts with prefix; None when absent."""
    for k, v in tables(path).items():
        if k.startswith(prefix.lower()):
            return v
    return None


def _span(lines, heading):
    h = None
    for i, ln in enumerate(lines):
        if ln.startswith("## "):
            h = ln[3:].strip().lower()
        elif h is not None and h.startswith(heading.lower()) and ln.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            return i, j
    raise KeyError(f"table '{heading}' absent")


def _rows(lines, heading):
    a, b = _span(lines, heading)
    cols = [c.lower() for c in cells(lines[a])]
    return a, b, cols


def _fn(heading, rowfn):
    """Wrap rowfn(lines, a, b, cols) -> lines as a text transform."""
    def f(s):
        lines = s.split("\n")
        a, b, cols = _rows(lines, heading)
        return "\n".join(rowfn(lines, a, b, cols))
    return f


def row_dict(cols, ln):
    return dict(zip(cols, cells(ln)))


def set_cell(heading, match, col, val):
    """Set column col (header contains col) of the first data row where match(row dict) holds. val is a string or fn(old) -> new."""
    def rowfn(lines, a, b, cols):
        ci = next(i for i, c in enumerate(cols) if col.lower() in c)
        for i in range(a + 2, b):
            if match(row_dict(cols, lines[i])):
                cs = cells(lines[i])
                cs += [""] * (len(cols) - len(cs))
                cs[ci] = val(cs[ci]) if callable(val) else val
                lines[i] = mk(cs)
                return lines
        raise AssertionError(f"no row matched in '{heading}'")
    return _fn(heading, rowfn)


def add_row(heading, d):
    """Append a row built from {column substring: value} to the table."""
    def rowfn(lines, a, b, cols):
        cs = [""] * len(cols)
        for k, v in d.items():
            ci = next((i for i, c in enumerate(cols) if k.lower() in c), None)
            if ci is not None:
                cs[ci] = str(v)
        lines.insert(b, mk(cs))
        return lines
    return _fn(heading, rowfn)


def del_row(heading, match):
    def rowfn(lines, a, b, cols):
        for i in range(a + 2, b):
            if match(row_dict(cols, lines[i])):
                del lines[i]
                return lines
        raise AssertionError(f"no row matched in '{heading}'")
    return _fn(heading, rowfn)


def swap_rows(heading, m1, m2):
    def rowfn(lines, a, b, cols):
        i1 = next(i for i in range(a + 2, b) if m1(row_dict(cols, lines[i])))
        i2 = next(i for i in range(a + 2, b) if m2(row_dict(cols, lines[i])))
        lines[i1], lines[i2] = lines[i2], lines[i1]
        return lines
    return rowfn_to_text(heading, rowfn)


def rowfn_to_text(heading, rowfn):
    return _fn(heading, rowfn)


def sub(pattern, repl, count=0, must=True):
    def f(s):
        out, n = re.subn(pattern, repl, s, count=count, flags=re.I)
        assert n or not must, f"control pattern '{pattern}' absent"
        return out
    return f


def rep(old, new):
    def f(s):
        assert old in s, f"control text '{old}' absent"
        return s.replace(old, new, 1)
    return f


def row_has(text):
    return lambda r: text.lower() in " | ".join(r.values()).lower()


def item_is(text):
    return lambda r: text.lower() in (r.get("item") or r.get("part") or r.get("stock") or r.get("member") or "").lower()


# ------------------------------------------------------------------ build-of-record data
_cache = {}


def params():
    if "p" not in _cache:
        _cache["p"] = RC.params()
    return _cache["p"]


def probe():
    if "probe" not in _cache:
        _cache["probe"] = RC.probe_instances()
    return _cache["probe"]


def print_time():
    return RC.load_json("results/step8_print_time.json")


def instances(stem):
    return RC.built_parts()[stem].get("instances", [])


def ids_of(stem):
    return [i["id"] if isinstance(i, dict) else i for i in instances(stem)]


def probe_count(pattern):
    return sum(1 for k in probe() if re.search(pattern, k))


def col(r, *names):
    for n in names:
        for k, v in r.items():
            if n in k:
                return v
    return ""


def fail(row, msg):
    return f"FAIL {row}: {msg}"


# ------------------------------------------------------------------ K rows
MITRE = re.compile(r"\bmitre|\bmiter|\bangle|\bdeg(rees?)?\b|°|\bcut to\b|\bbevel", re.I)


def check_K03(c):
    f = []
    cuts = [r for r in (tab(c.rel / "cut_list.md", "cuts") or []) if "30-6060" in r.get("stock", "")]
    if not cuts:
        return [fail("K-03", "cut_list.md has no 30-6060 rows")]
    for r in cuts:
        s, k = num(r.get("source mm")), num(r.get("cut mm"))
        if s != k:
            f.append(fail("K-03", f"30-6060 cut {k:g} differs from source {s:g} ({r.get('part')})"))
    cut_set = {num(r.get("cut mm")) for r in cuts}
    for name in ("cut_list.md", "bom.md"):
        for ln in (c.rel / name).read_text(encoding="utf-8").splitlines():
            if ln.startswith("|") and "30-6060" in ln:
                if MITRE.search(ln):
                    f.append(fail("K-03", f"{name} 30-6060 row names a mitre, angle or cut-to: {ln[:90]}"))
                for m in re.finditer(r"(\d+(?:\.\d+)?) whole", ln):
                    if float(m.group(1)) not in cut_set:
                        f.append(fail("K-03", f"{name} 30-6060 row reads {m.group(1)} whole, not a cut_list length {sorted(cut_set)}"))
    return f


EXTRUSION = re.compile(r"\b30-\d{4}\b|\bextrusion\b|\bt-slot (bar|profile)\b", re.I)
ANCHOR = re.compile(r"floor anchors?|anchors? (bolts? )?(to|into) the floor|steel plate|plate under the core", re.I)


def check_K06(c):
    f = []
    for name, heads in (("bom.md", ("stock to buy", "bought")),):
        for h in heads:
            rows = tab(c.rel / name, h)
            if rows is None:
                f.append(fail("K-06", f"{name} table '{h}' absent"))
                continue
            for r in rows:
                txt = " | ".join(r.values())
                if EXTRUSION.search(txt) and "8020-14089" not in txt:
                    f.append(fail("K-06", f"extrusion in '{h}': {txt[:80]}"))
    for name in ("bom.md", "cut_list.md"):
        for ln in (c.rel / name).read_text(encoding="utf-8").splitlines():
            if ln.startswith("|") and ANCHOR.search(ln) and not re.search(r"\bno (floor anchors?|steel plate)", ln, re.I):
                f.append(fail("K-06", f"{name} row names a floor anchor or a steel plate under the core: {ln[:80]}"))
    built = tab(c.rel / "bom.md", "built parts") or []
    tj = [r for r in built if r.get("part") == "t_joint"]
    if not tj:
        f.append(fail("K-06", "bom.md Built parts has no t_joint row"))
    elif tj[0].get("class") != "bought":
        f.append(fail("K-06", f"t_joint class is '{tj[0].get('class')}', bought joining hardware expected"))
    for h in ("printed parts", "print order"):
        for r in tab(c.rel / "print_list.md", h) or []:
            if "t_joint" in " ".join(r.values()):
                f.append(fail("K-06", f"t_joint is on the print plan ({h})"))
    return f


def _cut_30(c):
    return [r for r in (tab(c.rel / "cut_list.md", "cuts") or []) if "30-6060" in r.get("stock", "")]


def check_K07(c):
    f = []
    path = c.root / "bom_stock_allocation.md"
    cuts = _cut_30(c)
    want = {}
    for r in cuts:
        k = (num(r["source mm"]), num(r["cut mm"]))
        want[k] = want.get(k, 0) + num(r["qty"])
    alloc = tab(path, "allocation") or []
    got = {}
    for r in alloc:
        k = (num(r.get("source_mm")), num(r.get("cut_mm")))
        got[k] = got.get(k, 0) + (num(r.get("qty")) or 0)
    for k, q in sorted(want.items()):
        if got.get(k) != q:
            f.append(fail("K-07", f"Allocation lists {got.get(k, 0):g} x {k[1]:g} (source {k[0]:g}), cut_list.md has {q:g}"))
    by_src, used_len = {}, 0.0
    for (s, k), q in want.items():
        by_src[s] = by_src.get(s, 0) + q
        used_len += k * q
    cons = {num(r.get("source_mm")): r for r in (tab(path, "consumption") or [])}
    for s, q in sorted(by_src.items()):
        r = cons.get(s)
        if r is None or num(r.get("pieces_used")) != q:
            f.append(fail("K-07", f"Consumption shows {r.get('pieces_used') if r else 'no row for'} used of source {s:g}, cut_list.md uses {q:g}"))
    cl = sum(num(r.get("length_used_mm")) or 0 for r in cons.values())
    if abs(cl - used_len) > 0.5:
        f.append(fail("K-07", f"Consumption length used {cl:g} mm, cut_list.md totals {used_len:g} mm"))
    m = re.search(r"Jig consumes\s+([\d.]+)\s*mm", path.read_text(encoding="utf-8")) if path.is_file() else None
    if not m or abs(float(m.group(1)) - used_len) > 0.5:
        f.append(fail("K-07", f"'Jig consumes' reads {m.group(1) if m else 'absent'} mm, cut_list.md totals {used_len:g} mm"))
    return f


def _bom_row(c, heading, item_re, where_re=None):
    for r in tab(c.rel / "bom.md", heading) or []:
        if re.search(item_re, r.get("item", ""), re.I) and (where_re is None or re.search(where_re, " ".join(r.values()), re.I)):
            return r
    return None


def check_K08(c):
    f = []
    bk = _bom_row(c, "bought", r"corner bracket")
    tn = _bom_row(c, "bought", r"roll-in t-nut")
    sc = _bom_row(c, "fasteners", r"^M6 x 16\b", r"t_joint|bracket")
    path = c.root / "bom_purchased.md"
    if not (bk and tn and sc):
        return [fail("K-08", "bom.md lacks the corner bracket, T-nut or bracket-screw row")]
    pairs = (("brackets", None, num(bk["qty"]), "brackets"), ("t-nuts", None, num(tn["qty"]), "T-nuts"), ("fasteners", r"^M6 x 16\b", num(sc["qty"]), "M6 x 16"))
    for h, item_re, q, label in pairs:
        rows = tab(path, h) or []
        rows = [r for r in rows if item_re is None or re.search(item_re, r.get("item", ""))]
        got = num(rows[0].get("qty")) if rows else None
        if got != q:
            f.append(fail("K-08", f"bom_purchased.md {label} qty {got}, bom.md has {q:g}"))
    txt = path.read_text(encoding="utf-8") if path.is_file() else ""
    if re.search(r"(?<!no )\bprinted brackets?\b", txt, re.I):
        f.append(fail("K-08", "bom_purchased.md carries a printed-brackets paragraph; the build has none"))
    return f


def _fast(c):
    return tab(c.rel / "bom.md", "fasteners") or []


def check_K10(c):
    f = []
    fr = _fast(c)
    need = {
        "cleat": (probe_count(r"^head_cleat_[abc]_\d+$"), r"cleat block to column"),
        "seat": (probe_count(r"^head_seat_[abc]_\d+$"), r"seat clamp"),
        "pad": (probe_count(r"^head_pad_[abc]_\d+$"), r"pad to arm post"),
        "post": (probe_count(r"^head_post_[abc]_\d+$"), r"arm post to arm plate"),
        "plywood": (len(RC.leaf(params(), "base.plywood_bolts")), r"plywood to bottom-slot"),
        "bottom bracket": (probe_count(r"^head_stabbracket_[abc]_\d+$"), r"bottom bracket arm"),
        "top bracket": (probe_count(r"^head_topbracket_[abc]_\d+$"), r"top bracket feet"),
        "shoulder": (probe_count(r"^head_(?:nutscrew|carrier)_[abc]_\d+$"), r"shoulder screw|nut flange"),
        "standoff M3 x 36": (4 * len(ids_of("liftmotor")), r"standoff"),
    }
    for k, (q, rx) in need.items():
        item_rx = r"standoff" if k.startswith("standoff") else r"screw"
        rows = [r for r in fr if re.search(rx, " ".join(r.values()), re.I) and re.search(item_rx, r.get("item", ""), re.I) and "washer" not in r.get("item", "").lower()]
        got = sum(num(r.get("qty")) or 0 for r in rows)
        if not rows:
            f.append(fail("K-10", f"bom.md Fasteners has no row for {k}"))
        elif got != q:
            f.append(fail("K-10", f"{k}: {q} counted from the model, bom.md row qty {got:g}"))
    lk = _bom_row(c, "bought", r"locknut")
    n = len(ids_of("jackscrew"))
    if not lk:
        f.append(fail("K-10", "bom.md has no jackscrew locknut row"))
    else:
        if num(lk["qty"]) != n:
            f.append(fail("K-10", f"jackscrew locknut: {n} jackscrews, bom.md row qty {lk['qty']}"))
        if "m10 x 0.75" not in " ".join(lk.values()).lower():
            f.append(fail("K-10", "jackscrew locknut row does not name M10 x 0.75"))
    return f


def tnut_expected(p=None):
    p = p or params()
    leaf = RC.leaf
    n_saddle, n_tower, n_tj = len(ids_of("foot_saddle")), len(ids_of("tower")), len(ids_of("t_joint"))
    return (leaf(p, "base.t_foot_bolts")[0] * n_saddle + len(leaf(p, "base.plywood_bolts")) + stand_bolt_count(p)
            + leaf(p, "hardware.tnuts_per_bracket") * n_tj + leaf(p, "tower.skirt_bolts")[0] * n_tower)


def check_K11(c, p=None):
    f = []
    p = p or params()
    want = tnut_expected(p)
    tn = _bom_row(c, "bought", r"roll-in t-nut")
    fr = [r for r in _fast(c) if re.search(r"roll-in t-nut", r.get("item", ""), re.I)]
    if not tn:
        return [fail("K-11", "bom.md Bought has no roll-in T-nut row")]
    if num(tn["qty"]) != want:
        f.append(fail("K-11", f"Bought T-nut qty {tn['qty']}, the params sum is {want}"))
    if not fr:
        f.append(fail("K-11", "bom.md Fasteners has no roll-in T-nut row"))
    elif num(fr[0]["qty"]) != want:
        f.append(fail("K-11", f"Fasteners T-nut qty {fr[0]['qty']}, the params sum is {want}"))
    pack = int(re.search(r"(\d+)-pack", str(RC.leaf(p, "hardware.tnut_sku"))).group(1))
    m = re.search(r"(\d+)\s*packs?", " | ".join(tn.values()))
    packs = int(m.group(1)) if m else None
    spares = num(tn.get("spares")) or 0
    if packs is None:
        f.append(fail("K-11", "Bought T-nut Owned cell does not state the packs bought"))
    elif packs * pack < num(tn["qty"]) + spares:
        f.append(fail("K-11", f"{packs} packs x {pack} = {packs * pack} < qty {tn['qty']} + spares {spares:g}"))
    for k in ("tnut_type", "tnut_thread", "tnut_sku", "tnut_fit_30series"):
        st = p["hardware"][k].get("status") if isinstance(p["hardware"][k], dict) else None
        if st != "DECLARED":
            f.append(fail("K-11", f"hardware.{k} status is {st}, DECLARED expected"))
    return f


TAG = re.compile(r"\b(DECLARED|ASSUMED|DERIVED)\b|\buser's\b", re.I)


def check_K12(c):
    f = []
    rows = tab(c.rel / "bom.md", "bought")
    if rows is None:
        return [fail("K-12", "bom.md Bought table absent")]
    for r in rows:
        if not TAG.search(" | ".join(r.values())):
            f.append(fail("K-12", f"Bought row '{r.get('item')}' carries no status (DECLARED, ASSUMED, DERIVED or user's)"))
    return f


def check_K14(c):
    f = []
    for r in _fast(c):
        if not r.get("standard", "").strip():
            f.append(fail("K-12", f"Fasteners row '{r.get('item')}' has an empty Standard cell"))
    if not _fast(c):
        f.append(fail("K-12", "bom.md Fasteners table absent"))
    return f


LABEL_PTR = re.compile(r"see open items,?\s*([^;)|]+)", re.I)
OI = re.compile(r"(?:\bOI|open item)\s*[-#]?\s*(\d+)", re.I)


def check_K13(c):
    f = []
    lines = (c.rel / "bom.md").read_text(encoding="utf-8").splitlines()
    oi = None
    for k, v in tables(c.rel / "bom.md").items():
        if "open item" in k:
            oi = v
    ids = {}
    if oi is None:
        f.append(fail("K-13", "bom.md has no 'Open items' table"))
    else:
        for r in oi:
            first = next(iter(r.values()), "")
            m = OI.search(first) or re.match(r"\s*(\d+)\s*$", first)
            if not m:
                f.append(fail("K-13", f"Open items row '{first[:30]}' has no OI-n id"))
                continue
            ids[int(m.group(1))] = r
            cl = next((v for k, v in r.items() if "clos" in k), None)
            wh = next((v for k, v in r.items() if "where" in k), None)
            if cl is None or wh is None:
                f.append(fail("K-13", "Open items table has no 'closes' or 'where' column"))
            elif not cl.strip():
                f.append(fail("K-13", f"open item {m.group(1)} names nothing that closes it"))
            elif not wh.strip():
                f.append(fail("K-13", f"open item {m.group(1)} names no place that closes it"))
    oi_text = " ".join(" ".join(r.values()) for r in (oi or [])).lower()
    head = None
    for ln in lines:
        if ln.startswith("## "):
            head = ln[3:].strip().lower()
        elif ln.startswith("|") and head and "open item" not in head and re.search(r"\bASSUMED\b", ln) and not set(ln) <= set("|-: "):
            ptr = OI.findall(ln)
            lab = LABEL_PTR.findall(ln)
            if not ptr and not lab:
                f.append(fail("K-13", f"ASSUMED row has no open-item pointer: {cells(ln)[0][:40]}"))
            for p_ in ptr:
                if int(p_) not in ids:
                    f.append(fail("K-13", f"ASSUMED row points to OI-{p_}, which is not in the Open items table"))
            for lb in lab:
                if lb.strip().lower() not in oi_text:
                    f.append(fail("K-13", f"ASSUMED row points to open item '{lb.strip()}', which is not in the Open items table"))
    return f


def electrics(c):
    rows = tab(c.rel / "bom.md", "bought") or []
    pat = {"supply": r"supply", "isolator": r"isolator", "lockout tag": r"lock-?out tag", "drivers": r"driver"}
    return {k: next((r for r in rows if re.search(p_, r.get("item", ""), re.I)), None) for k, p_ in pat.items()}


def buy_qty(r):
    """Quantity to buy: a 'buy' column when the table has one, plus 'buy N' (or a bare 'buy') in the Owned cell."""
    b = num(r.get("buy")) if "buy" in r else None
    own = r.get("owned", "")
    m = re.search(r"\bbuy\b\s*(\d+)?", own, re.I)
    if m:
        b = max(b or 0, float(m.group(1)) if m.group(1) else 1.0)
    return b or 0.0


def check_K17(c):
    f = []
    el = electrics(c)
    for k, r in el.items():
        if r is None:
            f.append(fail("K-17", f"bom.md Bought has no {k} row"))
            continue
        txt = " | ".join(r.values())
        if not (num(r.get("qty")) or 0) > 0:
            f.append(fail("K-17", f"{k} row has no qty"))
        if not col(r, "sku", "standard").strip():
            f.append(fail("K-17", f"{k} row has a blank SKU or standard cell"))
        own = (r.get("owned", "") + " " + r.get("status", "")).lower()
        buy = buy_qty(r)
        if not r.get("owned", "").strip():
            f.append(fail("K-17", f"{k} row has no owned or buy cell"))
        elif k == "drivers":
            if not re.search(r"on hand|owned", own) or buy:
                f.append(fail("K-17", f"drivers row reads owned {r.get('owned')!r}, buy {buy:g}; owned 'on hand' and buy 0 expected"))
        elif not buy:
            f.append(fail("K-17", f"{k} row has buy {buy:g}; a bought part expected"))
        if not TAG.search(txt):
            f.append(fail("K-17", f"{k} row carries no status"))
        spec = {"supply": (r"24\s*v", "24 V"), "isolator": (r"2[- ]pole", "2-pole"), "drivers": (r"0\.75", "Vref 0.75 V")}.get(k)
        if spec and not re.search(spec[0], txt, re.I):
            f.append(fail("K-17", f"{k} row does not name {spec[1]}"))
        if k == "supply" and not re.search(r"2\.0\s*a\b", txt, re.I):
            f.append(fail("K-17", "supply row does not name the 3 x 2.0 A sizing"))
        if k == "isolator" and not re.search(r"hasp|lock-?out", txt, re.I):
            f.append(fail("K-17", "isolator row does not name the lockout hasp"))
    return f


def check_K15(c):
    f = []
    d = print_time()
    cm3 = sum(g["extruded_cm3"] + g["support_cm3"] + g["brim_cm3"] for g in d["groups"].values())
    need_kg = cm3 * RC.leaf(RC.params(), "printed_pla.density") / 1e6      # filament mass at the PLA density (DN 63 (ab))
    r = _bom_row(c, "bought", r"filament")
    if not r:
        return [fail("K-15", "bom.md Bought has no filament row")]
    g = re.search(r"(\d+)\s*g\s*spool", " ".join(r.values()))
    spool = int(g.group(1)) / 1000.0 if g else None
    if spool is None:
        return [fail("K-15", "filament row does not state the spool mass")]
    have = num(r["qty"]) * spool
    if have + 1e-9 < need_kg:
        f.append(fail("K-15", f"{r['qty']} spools hold {have:.2f} kg < {need_kg:.3f} kg needed"))
    if (num(r.get("spares")) or 0) < 1:
        f.append(fail("K-15", "filament row has no spare spool"))
    return f


# ------------------------------------------------------------------ T rows
def check_T04(c):
    f = []
    holes = tab(c.rel / "drilling_templates.md", "holes")
    if holes is None:
        return [fail("T-04", "drilling_templates.md Holes table absent")]
    parts = RC.built_parts()
    by = {}
    for h in holes:
        d_ = num(h.get("diameter mm"))
        if d_:
            by.setdefault(h.get("member"), set()).add(round(d_, 2))
    checked = 0
    for mem, dias in sorted(by.items()):
        if mem not in parts:
            continue
        step = {round(x["d"], 2) for i in ids_of(mem) for x in (probe().get(i) or {}).get("holes", [])}
        if not step:
            continue
        checked += 1
        for d in sorted(dias - step):
            f.append(fail("T-04", f"hole table D{d:g} of {mem} is not in its STEP holes {sorted(step)}"))
    if not checked:
        f.append(fail("T-04", "no member has STEP holes to compare"))
    return f


def check_T08(c, p=None):
    f = []
    path = c.rel / "weld_list.md"
    rows = tab(path, "welds")
    if rows is None:
        return [fail("T-08", "weld_list.md Welds table absent")]
    txt = path.read_text(encoding="utf-8").lower()
    if not rows and "no weld" not in txt and "empty" not in txt:
        f.append(fail("T-08", "weld list is empty and does not say so"))
    for r in rows:
        if not r.get("reason", "").strip():
            f.append(fail("T-08", f"weld '{r.get('weld')}' has no reason"))
    neg = re.compile(r"\b(no|without|none:?)( \w+)? welds?\b|\bno weld", re.I)
    for name in TABLES:
        if name == "weld_list.md" or not (c.rel / name).is_file():
            continue
        for ln in (c.rel / name).read_text(encoding="utf-8").splitlines():
            if re.search(r"\bweld", neg.sub("", ln), re.I):
                f.append(fail("T-08", f"{name} names a weld: {ln[:70]}"))
    for jf in sorted(c.parts.glob("*.json")):
        s = jf.read_text(encoding="utf-8")
        if re.search(r"\bweld", neg.sub("", s), re.I):
            f.append(fail("T-08", f"{jf.name} names a weld"))
    ws = str(RC.leaf(p or params(), "frame_upper.weld_sequence")).lower()
    if not ws.startswith("none"):
        f.append(fail("T-08", f"frame_upper.weld_sequence reads {ws[:40]!r}"))
    return f


def _hours(c):
    return tab(c.rel / "basement_hours.md", "day plan") or []


def _ops_total_h(c):
    t = 0.0
    for r in tab(c.rel / "basement_hours.md", "operations") or []:
        t += (num(r.get("min each")) or 0) * (num(r.get("qty")) or 0) / 60.0
    return t


def _work(r):
    """The day plan's work cell: the column whose header starts "Sean's work" (the header may read "(phase, hours)" or "(stage, hours)")."""
    k = next((k for k in r if k.startswith("sean's work")), None)
    return r.get(k, "") if k else ""


def _work_items(r):
    """[(stage name, hours)] of a day plan row; a trailing short code (A0 to A8) is dropped so a code-bearing and a code-free plan read alike."""
    return [(re.sub(r"\s+[A-Z]\d$", "", a.strip()), float(h)) for a, h in re.findall(r"([A-Za-z][\w \-]*?) ([\d.]+) h", _work(r))]


def check_T11(c):
    f = []
    rows = _hours(c)
    if not rows:
        return [fail("T-11", "day plan table absent")]
    alloc, last = 0.0, 0
    for r in rows:
        hrs = _work_items(r)
        day, av = int(num(r["day"])), num(r["hours available"])
        a_work = sum(h for a, h in hrs if "print set-up" not in a)
        alloc += sum(h for a, h in hrs)
        if a_work > av + 1e-6:
            f.append(fail("T-11", f"day {day} allocates {a_work:g} h of {av:g} available"))
        if hrs:
            last = max(last, day)
    if last > 30:
        f.append(fail("T-11", f"last hand day {last} exceeds 30"))
    grand = _ops_total_h(c)
    if abs(alloc - grand) > 0.2:
        f.append(fail("T-11", f"day plan allocates {alloc:.1f} h, the Operations table totals {grand:.1f} h (tolerance 0.2)"))
    return f


def printer_rate(c):
    m = re.search(r"printer\s+(\d+(?:\.\d+)?)\s*h per day", (c.rel / "basement_hours.md").read_text(encoding="utf-8"), re.I)
    return float(m.group(1)) if m else None


def check_T12(c):
    f = []
    rate = printer_rate(c)
    if not rate:
        return [fail("T-12", "basement_hours.md states no printer hours per day")]
    total = print_time()["total_machine_h"]
    days = math.ceil(total / rate - 1e-9)
    if days > 30:
        f.append(fail("T-12", f"printer days {days} exceed 30 ({total:g} h at {rate:g} h per day)"))
    rows = _hours(c)
    last_p = max((int(num(r["day"])) for r in rows if re.search(r"x\d", r.get("printer", ""))), default=0)
    if last_p != days:
        f.append(fail("T-12", f"last printer day {last_p} differs from ceil({total:g} / {rate:g}) = {days}"))
    first_stage = {}
    for r in rows:
        for st, _ in _work_items(r):
            first_stage.setdefault(st, int(num(r["day"])))
    done = {}
    for r in rows:
        for part in re.findall(r"([a-z_]+) x\d+", r.get("printer", "")):
            done[part] = int(num(r["day"]))
    printed = {r["part"] for r in (tab(c.rel / "bom.md", "built parts") or []) if r.get("class") == "printed"}
    unknown = set()
    for s in tab(c.rel / "assembly_order.md", "steps") or []:
        st = s.get("stage", "").strip()
        if st not in first_stage and st not in unknown:
            unknown.add(st)
            f.append(fail("T-12", f"step {s.get('no', '?')} stage '{st}' has no entry in the day plan"))
        for part in [x.strip() for x in s.get("parts", "").split(",")]:
            if part in printed and part in done and st in first_stage and done[part] > first_stage[st]:
                f.append(fail("T-12", f"{part} finishes on printer day {done[part]}, after stage '{st}' starts on day {first_stage[st]}"))
    m = re.search(r"days waiting on prints:\s*(\d+)", (c.rel / "basement_hours.md").read_text(encoding="utf-8"), re.I)
    if not m or int(m.group(1)) != 0:
        f.append(fail("T-12", f"days waiting on prints reads {m.group(1) if m else 'absent'}, 0 expected"))
    return f


def check_T13(c):
    f = []
    cl = (c.rel / "cut_list.md").read_text(encoding="utf-8")
    km = re.search(r"Kerf\s+(\d+(?:\.\d+)?)\s*mm", cl)
    if not km:
        return [fail("T-13", "cut_list.md states no kerf")]
    kerf = float(km.group(1))
    stock = tab(c.rel / "bom.md", "stock to buy") or []
    cuts = tab(c.rel / "cut_list.md", "cuts") or []
    have = {}
    for r in stock:
        sz = r.get("size", "")
        m = re.match(r"^(?:(\d+)\s*x\s*)?(\d+(?:\.\d+)?)\s*mm$", sz)
        if m:
            have[r["stock"]] = (int(m.group(1) or 1) * float(m.group(2))) * (num(r.get("qty")) or 1) / (int(m.group(1) or 1) if m.group(1) else 1)
    need = {}
    for r in cuts:
        if re.match(r"^(bar|rod)\b", r.get("stock size", "")):
            q = num(r["qty"])
            need[r["stock"]] = need.get(r["stock"], 0.0) + q * num(r["cut mm"]) + q * kerf
    for s, n in sorted(need.items()):
        if s not in have:
            f.append(fail("T-13", f"cut_list.md cuts {s} and Stock to buy has no such line"))
        elif n > have[s] + 1e-6:
            f.append(fail("T-13", f"{s}: cuts and kerf need {n:g} mm, Stock to buy gives {have[s]:g} mm"))
    if not need:
        f.append(fail("T-13", "no bar or rod cut rows"))
    return f


PROCESSES = {"saw", "drill", "tap", "mill", "lathe", "jigsaw", "deburr", "layout", "insert", "assembly", "print"}
SERVICE = re.compile(r"\blaser\b|\bwater ?jet\b|\bplasma\b|\bif offered\b|\bvendor\b|\bmachine shop\b|\boutside (service|shop|machin)|\bmachined ends\b|"
                     r"\bsend (it|them|out)\b|\bhave (it|them) (cut|machined)\b|\bprofile cutting\b|\bcut-to-order\b", re.I)
NEG_SERVICE = re.compile(r"\bno (outside services?|outside machining|laser|waterjet|vendor machining|profile cutting)\b", re.I)


def check_T14(c):
    f = []
    for r in tab(c.rel / "basement_hours.md", "operations") or []:
        if r.get("process") not in PROCESSES:
            f.append(fail("T-14", f"process '{r.get('process')}' ({r.get('part')}) is not a shop process"))
    files = [c.rel / n for n in TABLES] + [c.root / n for n in ROOT_FILES]
    for p in files:
        if not p.is_file():
            continue
        for ln in p.read_text(encoding="utf-8").splitlines():
            m = SERVICE.search(NEG_SERVICE.sub("", ln))
            if m:
                f.append(fail("T-14", f"{p.name} asks for an outside service ('{m.group(0)}'): {ln[:80]}"))
    return f


# ------------------------------------------------------------------ O rows
def steps(c):
    return tab(c.rel / "assembly_order.md", "steps") or []


def lsteps(c):
    return tab(c.rel / "assembly_order.md", "load and unload") or []


def sn(r):
    return num(r.get("no"))


def check_O04(c):
    f = []
    st = steps(c)
    nut = {}
    for r in st:
        for m in ("t_crossbar", "t_stem", "column"):
            if m in [x.strip() for x in r.get("parts", "").split(",")] and re.search(r"t-nuts? into", r.get("operation", ""), re.I):
                nut.setdefault(m, sn(r))
    for m in ("t_crossbar", "t_stem", "column"):
        if m not in nut:
            f.append(fail("O-04", f"no step inserts T-nuts into {m}"))
    cover_map = {"t_joint": ("t_crossbar", "t_stem"), "foot_saddle": ("t_crossbar", "t_stem"), "stand_receiver": ("t_stem",), "tower": ("column",), "rail": ("column",)}
    for r in st:
        parts = [x.strip() for x in r.get("parts", "").split(",")]
        covers = set()
        for p_ in parts:
            covers.update(cover_map.get(p_, ()))
        if re.search(r"plywood", r.get("operation", ""), re.I) and re.search(r"\bbolt", r.get("operation", ""), re.I):
            covers.update(("t_crossbar", "t_stem"))
        for m in sorted(covers):
            if m in nut and not sn(r) > nut[m] and not (sn(r) == nut[m] and re.search(r"t-nuts? into", r.get("operation", ""), re.I)):
                f.append(fail("O-04", f"step {sn(r):g} covers {m} slots before step {nut[m]:g} inserts the T-nuts"))
    return f


def _range(c):
    st = steps(c)
    a = next((r for r in st if re.search(r"onto the rails|go on the rails", r.get("operation", ""), re.I)), None)
    if a is None:
        return None, None, []
    b = next((r for r in st if sn(r) > sn(a) and re.search(r"jackscrew|lead screw", r.get("operation", ""), re.I)), None)
    if b is None:
        return a, None, []
    return a, b, [r for r in st if sn(a) <= sn(r) < sn(b)]


LIFTOFF = re.compile(r"(lift|raise|jack)\w*\s+(the\s+)?(ring group|ring|group)\s+(off|from|clear of)\s+(the\s+)?(wood\w*\s+)?blocks|remove\s+(the\s+)?(wood\w*\s+)?blocks|take\s+(out|away)\s+(the\s+)?(wood\w*\s+)?blocks", re.I)


BLOCK_AZ = (210, 250, 330)      # deg, azimuths of the three wood blocks under the stabilizer ring annulus (DN 63 (v) 1); they are not one per column


def check_O08(c):
    f = []
    a, b, rng = _range(c)
    if a is None or b is None:
        return [fail("O-08", "the steps that put the blocks on the rails and engage the lead screws are not found")]
    txt = " ".join(r.get("operation", "") for r in rng).lower()
    az = all(re.search(r"(?<![\d.])%d(?![\d.])" % a_, txt) for a_ in BLOCK_AZ) and re.search(r"\bazimuths?\b", txt) and re.search(r"\bdeg\b", txt)
    ok = "wood block" in txt and re.search(r"\bthree\b|\b3\b", txt) and az and re.search(r"\brest", txt)
    if not ok:
        f.append(fail("O-08", f"steps {sn(a):g} to {sn(b) - 1:g} state no rest of the ring group on three wood blocks at azimuths 210, 250 and 330 deg"))
    if LIFTOFF.search(txt):
        f.append(fail("O-08", "a step lifts the ring group off the wood blocks before the lead screws engage"))
    return f


COUNT_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twelve": 12}
TOKEN = re.compile(r"\b(\d+|" + "|".join(COUNT_WORDS) + r")\s*(?:x\s*)?(M\d+(?:\.\d+)?)\s*x\s*(\d+(?:\.\d+)?)\b", re.I)
FASTENER_STEP = re.compile(r"\bbolt|\bscrew|\bM\d+(?:\.\d+)? x \d+", re.I)
MULT = re.compile(r"\beach\b|\bper [a-z]+\b", re.I)


def _size(m, n):
    return f"M{m.lstrip('Mm')} x {n}".lower()


TOK = re.compile(r"\b(\d+|" + "|".join(COUNT_WORDS) + r")\s*(?:x\s*)?(M\d+(?:\.\d+)?)\s*x\s*(\d+(?:\.\d+)?)\b", re.I)
EACH_TOTAL = re.compile(r"\s*(?:[A-Za-z\-]+\s+){0,2}?each\s*=\s*(\d+)", re.I)
EACH = re.compile(r"\s*(?:[A-Za-z\-]+\s+){0,2}?(?:each|per [A-Za-z]+)\b", re.I)


def step_fasteners(op, q):
    """({size: count placed by the step}, [problems]). 'N size' is a total; 'N size each' or 'per <unit>' multiplies by the step Qty q;
    'N size each = T' states the total (T must equal N x q); '= T size' states the step total and replaces the per-unit tokens of that size."""
    plain, total, probs = {}, {}, []
    for m in TOK.finditer(op):
        n = COUNT_WORDS.get(m.group(1).lower()) or int(m.group(1))
        k = _size(m.group(2), m.group(3))
        after = op[m.end():m.end() + 40]
        if op[:m.start()].rstrip().endswith("="):
            total[k] = total.get(k, 0) + n
            continue
        e = EACH_TOTAL.match(after)
        if e:
            if n * q != int(e.group(1)):
                probs.append(f"{n} M{k[1:]} each x {q:g} = {n * q:g}, the step states {e.group(1)}")
            plain[k] = plain.get(k, 0) + int(e.group(1))
        elif EACH.match(after):
            plain[k] = plain.get(k, 0) + n * q
        else:
            plain[k] = plain.get(k, 0) + n
    plain.update(total)
    return plain, probs


# wood screws (#6 x 1/2, the electrics board) are counted by K-18 and carry no M size; the imperative "Screw the ..." is the verb. Neither is a fastener placed without a count x size.
WOOD_SCREWS = re.compile(r"\b(?:\d+|" + "|".join(COUNT_WORDS) + r")\s+wood screws?(?:\s+#\d+\s*x\s*\d+(?:/\d+)?)?", re.I)
SCREW_VERB = re.compile(r"(?:^|[.;:]\s*)screw\s+(?=the\b|each\b|every\b|a\b)", re.I)


def check_O10(c):
    f = []
    qty = {}
    for r in tab(c.rel / "basement_hours.md", "operations") or []:
        if r.get("process") == "assembly":
            qty[str(r.get("step"))] = num(r.get("qty")) or 1
    got = {}
    for r in steps(c):
        op = r.get("operation", "")
        if FASTENER_STEP.search(SCREW_VERB.sub(" ", WOOD_SCREWS.sub(" ", op))) and not TOK.search(op):
            f.append(fail("O-10", f"step {r.get('no')} places fasteners and states no count x size"))
        pl, probs = step_fasteners(op, qty.get(str(r.get("no")), 1))
        for p_ in probs:
            f.append(fail("O-10", f"step {r.get('no')}: {p_}"))
        for k, n in pl.items():
            got[k] = got.get(k, 0) + n
    want = {}
    for r in _fast(c):
        m = re.match(r"(M\d+(?:\.\d+)?) x (\d+(?:\.\d+)?)\b", r.get("item", ""))
        if m:
            k = _size(*m.groups())
            want[k] = want.get(k, 0) + (num(r.get("qty")) or 0)
    for k in sorted(set(want) | set(got)):
        if want.get(k, 0) != got.get(k, 0):
            f.append(fail("O-10", f"M{k[1:]}: steps place {got.get(k, 0):g}, bom.md Fasteners Qty {want.get(k, 0):g}"))
    return f


def l_names(c):
    txt = " ".join(r.get("operation", "") for r in steps(c)) + " " + " ".join(r.get("action", "") for r in lsteps(c))
    pats = {"isolator": r"\bisolator", "lockout tag": r"\btag\b", "drivers": r"\bdrivers?\b", "supply": r"\bsupply\b"}
    return [k for k, p_ in pats.items() if re.search(p_, txt, re.I)]


def check_O13(c):
    f = []
    el = electrics(c)
    names = l_names(c)
    if not names:
        return [fail("O-13", "no step names an isolator, tag, driver or supply")]
    for k in names:
        r = el.get(k)
        if r is None:
            f.append(fail("O-13", f"steps name the {k} and bom.md Bought has no such row"))
        elif k == "drivers" and ("on hand" not in r.get("owned", "").lower() or re.search(r"\bbuy\b", r.get("owned", ""), re.I)):
            f.append(fail("O-13", "the drivers are named by a step and bom.md does not list them owned, on hand"))
    return f


# ------------------------------------------------------------------ DN 63 (v) rows (Step 8.75.18t): K-18 electrics board, K-19 stand bolts, O-29 wood blocks
BOARD_FREE = (220.0, 220.0)     # mm, the block reserved beside the load-cell box: x 227 to 447, y -390 to -170 (DN 63 (x))
BLOCK_REST_Z = 489.0            # mm, stabilizer ring underside above the floor with the ring group on the wood blocks (DN 63 (v) 1)
BLOCK_TOL = 0.5


def _bom_rows(c):
    """[(table heading, row dict)] of every table in bom.md."""
    return [(h, r) for h, rows in tables(c.rel / "bom.md").items() for r in rows]


def _first_cell(r):
    return next(iter(r.values()), "")


def check_K18(c):
    """K-18: the electrics board (DN 63 (v) 2): a bom.md row, one piece, a stated size that fits the free plywood area, wood screws for it, and a step that screws the
    isolator, supply and drivers to it."""
    f = []
    rows = [r for _, r in _bom_rows(c) if re.search(r"electrics board|shop board", _first_cell(r), re.I)]
    if not rows:
        return [fail("K-18", "bom.md has no electrics board row")]
    r = rows[0]
    txt = " ".join(r.values())
    qty = num(r.get("qty"))
    if qty != 1:
        f.append(fail("K-18", f"electrics board qty {r.get('qty')!r}, 1 expected"))
    m = re.search(r"(\d+(?:\.\d+)?)\s*x\s*(\d+(?:\.\d+)?)", txt)
    if not m:
        f.append(fail("K-18", "the electrics board row states no size (a x b mm)"))
    else:
        a_, b_ = sorted((float(m.group(1)), float(m.group(2))), reverse=True)
        fa, fb = sorted(BOARD_FREE, reverse=True)
        if a_ > fa or b_ > fb:
            f.append(fail("K-18", f"electrics board {a_:g} x {b_:g} does not fit the free area {fa:g} x {fb:g} beside the load-cell box"))
    if not any(re.search(r"screw", " ".join(x.values()), re.I) and re.search(r"electrics board|shop board", " ".join(x.values()), re.I) for h, x in _bom_rows(c) if h.startswith("fasteners")):
        f.append(fail("K-18", "bom.md Fasteners has no wood-screw row for the electrics board"))
    if not any(re.search(r"\bboard\b", x.get("operation", ""), re.I) and all(re.search(w, x.get("operation", ""), re.I) for w in ("isolator", "supply", "driver")) for x in steps(c)):
        f.append(fail("K-18", "no step screws the isolator, supply and drivers to the electrics board"))
    return f


def stand_bolt_count(p=None):
    """DN 63 (aa): the stand floor bolts are gone; the stand saddle halves take `saddle.bolts_per_half` M6 x 16 each, two halves."""
    p = p or params()
    return int(RC.leaf(p, "saddle.bolts_per_half")) * 2


def check_K19(c, p=None):
    """K-19: after DN 63 (aa) the stand takes len = 2 x saddle.bolts_per_half (6) M6 x 16 bolts into roll-in T-nuts of the stem lower side slot: the bom.md rows that name the stand saddle count
    that number (M6 x 16 and the ISO 7089 washer), the M6 x 22 qty is 3 saddles x 12 (36), the M6 fender washer qty is 36 + 42 (78), the retired stand flange bolts appear in no row, and no step
    bolts the stand receiver with M6 x 22."""
    f = []
    p = p or params()
    n = stand_bolt_count(p)
    n_sad = len(ids_of("foot_saddle"))
    per = RC.leaf(p, "base.t_foot_bolts")[0]
    ply = len(RC.leaf(p, "base.plywood_bolts"))
    for h, r in _bom_rows(c):
        t = " ".join(r.values())
        if h.startswith(("fasteners", "bought")) and re.search(r"stand (?:flange|receiver)\s*\(?\d", t, re.I):
            f.append(fail("K-19", f"{_first_cell(r)[:40]!r}: names stand flange bolts, retired at DN 63 (aa)"))
    rows = [r for h, r in _bom_rows(c) if h.startswith("fasteners")]
    sad16 = [r for r in rows if re.match(r"^M6 x 16\b", _first_cell(r)) and "stand saddle" in r.get("where", "")]
    if len(sad16) != 1 or num(sad16[0]["qty"]) != n:
        f.append(fail("K-19", f"M6 x 16 for the stand saddle halves: {[r['qty'] for r in sad16]}, {n} expected"))
    wsh = _bom_row(c, "fasteners", r"^M6 washer 12 OD")
    if not wsh or num(wsh["qty"]) != n:
        f.append(fail("K-19", f"ISO 7089 M6 washer row qty {wsh['qty'] if wsh else None}, {n} expected"))
    m6 = _bom_row(c, "fasteners", r"^M6 x 22\b")
    if m6 and num(m6["qty"]) != per * n_sad:
        f.append(fail("K-19", f"M6 x 22 qty {m6['qty']}, {n_sad} saddles x {per} = {per * n_sad}"))
    wa = _bom_row(c, "fasteners", r"fender washer 18")
    if wa and num(wa["qty"]) != per * n_sad + ply:
        f.append(fail("K-19", f"M6 fender washer qty {wa['qty']}, {per * n_sad} + {ply} = {per * n_sad + ply}"))
    for s_ in steps(c):
        if "stand_receiver" in s_.get("parts", "") and re.search(r"\bbolt|\bscrew", s_.get("operation", ""), re.I):
            if re.search(r"M6 x 22", s_["operation"]):
                f.append(fail("K-19", f"step {s_.get('no')} bolts the stand receiver with M6 x 22 (no floor bolts after DN 63 (aa))"))
    return f


def plywood_top():
    return RC.leaf(params(), "base.plywood")[2]


def capture_end_underside():
    """Stabilizer ring underside at the capture-end pose: the start-pose underside (probe) less core.length_capture (482.39 at 982.39 - 500)."""
    return probe()["stabilizer_ring"]["bbox"][2] - RC.leaf(params(), "core.length_capture")


def check_O29(c, p_top=None, floor=None):
    """O-29: the wood blocks (DN 63 (v) 1): a bom.md row of 3, a stated length (470), the ring group at rest on them with the stabilizer ring underside at 489 above the
    floor (plywood + length), at or above the capture-end underside (482.4), and the hold steps name the length."""
    f = []
    rows = [r for _, r in _bom_rows(c) if re.search(r"wood block", " ".join(r.values()), re.I)]
    if not rows:
        return [fail("O-29", "bom.md has no wood block row")]
    r = rows[0]
    txt = " ".join(v for k, v in r.items() if k not in ("qty", "spares"))
    if num(r.get("qty")) != 3 and not re.search(r"\b(3|three)\b", txt):
        f.append(fail("O-29", f"wood block qty {r.get('qty')!r}, 3 expected (at 210, 250 and 330 deg)"))
    dims = re.search(r"\d+(?:\.\d+)? x \d+(?:\.\d+)? x (\d+(?:\.\d+)?)", txt)
    nums = [float(x) for x in re.findall(r"(?<![\d.])(\d+(?:\.\d+)?)(?![\d.])", txt)]
    longest = float(dims.group(1)) if dims else max((x for x in nums if x >= 100), default=None)
    if longest is None:
        f.append(fail("O-29", "the wood block row states no length of 100 mm or more"))
    else:
        top = (p_top if p_top is not None else plywood_top())
        rest = top + longest
        fl = floor if floor is not None else capture_end_underside()
        if abs(rest - BLOCK_REST_Z) > BLOCK_TOL:
            f.append(fail("O-29", f"plywood {top:g} + block {longest:g} = {rest:g}, the ring group rests at {BLOCK_REST_Z:g} (DN 63 (v) 1)"))
        if rest < fl - 1e-6:
            f.append(fail("O-29", f"rest height {rest:g} is under the capture-end underside {fl:.2f}"))
        a, b, rng = _range(c)
        txt = " ".join(x.get("operation", "") for x in rng)
        if a is None or not re.search(r"(?<![\d.])%g(?![\d.])" % longest, txt):
            f.append(fail("O-29", f"the hold steps do not name the {longest:g} mm block length"))
    return f


PHRASES = ("locked out", "enable lamp", "coplanar", "box beside foot c", "before the stem", "bottom end")


def check_O14(c):
    low = (c.rel / "assembly_order.md").read_text(encoding="utf-8").lower()
    return [fail("O-14", f"required text '{p_}' is absent") for p_ in PHRASES if p_ not in low]


def check_O15(c):
    f = []
    ls = lsteps(c)
    if not ls:
        return [fail("O-15", "Load and unload table absent")]
    locked, clear = False, False
    ev = {
        "lock": r"lock(?:s|ed)? out",
        "lampoff": r"lamp (?:is )?off",
        "hand": r"slid(?:e|es)?\b[^.;]{0,20}\bin\b|hand[- ]tighten|lift the core out|back the wingnut off|remove or swap|reach(?:es)? under|put (?:a|the) hand|fe(?:ed|d)\b[^.;]{0,25}\bup\b",
        "clear": r"clear hands|hands clear",
        "power": r"restore power|power (?:returns|restored)",
        "lift": r"command the lift",
    }
    first = ls[0]
    ft = first.get("action", "").lower()
    if not (re.search(ev["lock"], ft) and re.search(ev["lampoff"], ft)):
        f.append(fail("O-15", f"{first.get('step')} does not lock out and confirm the lamp off first"))
    for r in ls:
        txt = r.get("action", "")
        hits = sorted((m.start(), k) for k, p_ in ev.items() for m in re.finditer(p_, txt, re.I))
        if re.search(ev["clear"], txt, re.I):
            clear_here = True
        else:
            clear_here = False
        for pos, k in hits:
            if k == "lock":
                locked, clear = True, False
            elif k == "clear":
                clear = True
            elif k == "hand" and not locked and r.get("step") != first.get("step", ""):
                f.append(fail("O-15", f"{r.get('step')} reaches under the ring in the powered state"))
            elif k == "hand" and not locked:
                f.append(fail("O-15", f"{r.get('step')} reaches under the ring in the powered state"))
            elif k == "power":
                if not (clear or clear_here):
                    f.append(fail("O-15", f"{r.get('step')} restores power before 'clear hands'"))
                locked = False
            elif k == "lift" and locked:
                f.append(fail("O-15", f"{r.get('step')} commands the lift while locked out, before power is restored"))
    kinds = [r.get("kind") for r in ls]
    if "UNLOAD" in kinds:
        u = [r for r in ls if r.get("kind") == "UNLOAD"]
        if not re.search(ev["lock"], u[0].get("action", ""), re.I):
            f.append(fail("O-15", f"{u[0].get('step')} does not lock out before the unload reach"))
    return f


PARK = re.compile(r"park (pin|block|flag|switch)|gear guards?|floor anchors?|steel plate|plate under the core", re.I)


def check_O16(c):
    f = []
    chunks = [("bom.md", ln) for ln in (c.rel / "bom.md").read_text(encoding="utf-8").splitlines() if ln.startswith("|")]
    for r in steps(c):
        chunks.append(("assembly_order.md step", r.get("operation", "")))
    for r in lsteps(c):
        chunks.append(("assembly_order.md " + r.get("step", ""), r.get("action", "")))
    for name, ln in chunks:
        for sent in re.split(r"(?<=[.;])\s+", ln):
            if re.search(r"\bno\b|\bnot\b|replaces", sent, re.I):
                continue
            m = PARK.search(sent)
            if m:
                f.append(fail("O-16", f"{name} fits or names '{m.group(0)}': {sent[:70]}"))
    txt = (c.rel / "assembly_order.md").read_text(encoding="utf-8")
    if not re.search(r"locked.out rule replaces the gear guards?", txt, re.I):
        f.append(fail("O-16", "the text does not say the drivers-locked-out rule replaces the gear guards"))
    return f


def check_O17(c):
    f = []
    st = steps(c)
    dry = next((r for r in st if re.search(r"dry run", r.get("operation", ""), re.I)), None)
    lamp = [r for r in st if re.search(r"lamp", r.get("operation", ""), re.I) and re.search(r"\b(mount|fit|install|screw)", r.get("operation", ""), re.I)
            and re.search(r"\b(wire|wired|wiring|connect)", r.get("operation", ""), re.I)]
    if dry is None:
        f.append(fail("O-17", "no dry-run step"))
    if not lamp:
        f.append(fail("O-17", "no step mounts and wires the enable lamp"))
    elif dry is not None and not any(sn(r) < sn(dry) for r in lamp):
        f.append(fail("O-17", f"the lamp is wired in step {sn(lamp[0]):g}, not before the dry run (step {sn(dry):g})"))
    return f


def check_O21(c):
    f = []
    st = steps(c)
    dry = next((r for r in st if re.search(r"dry run", r.get("operation", ""), re.I)), None)
    if dry is None:
        return [fail("O-21", "no dry-run step")]
    for label, rx in (("lift stack", r"lift stack"), ("cable route", r"cable route"), ("lamp wiring", r"lamp.*\b(wire|wired|wiring)|\b(wire|wired|wiring).*lamp")):
        pre = [r for r in st if re.search(rx, r.get("operation", ""), re.I) and r is not dry][:1] if label != "lamp wiring" else             [r for r in st if re.search(rx, r.get("operation", ""), re.I) and r is not dry]
        if label != "lamp wiring" and not pre:
            f.append(fail("O-21", f"no {label} step"))
        for r in pre:
            if not sn(dry) > sn(r):
                f.append(fail("O-21", f"dry-run step {sn(dry):g} does not follow the {label} step {sn(r):g}"))
    d = dry.get("operation", "").lower()
    if not (re.search(r"lamp", d) and re.search(r"dark|\boff\b", d) and re.search(r"drivers", d)):
        f.append(fail("O-21", "the dry-run step does not check the lamp dark with the drivers off"))
    return f
