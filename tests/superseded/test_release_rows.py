"""Step 8.75.15f: pass tests and zero / known-bad controls for plan rows K-03, K-06, K-07, K-08, K-10, K-11, K-12, K-13, K-15, K-17, T-04, T-08,
T-11, T-12, T-13, T-14, O-04, O-08, O-10, O-13, O-14, O-15, O-16, O-17, O-21.

Release directory: CUTJIG_RELEASE_DIR (default repo release/); root BOM files: CUTJIG_ROOT_DIR (default repo root).
Pass tests read the release; test_zero_green and test_bad_red build edited copies in tmp (rows that are red on the live release get a zero control
by a fix applied to the copy, then the known-bad edit on top of that zero)."""
import copy
import re

import pytest

import release_rows_lib as L
from release_rows_lib import (add_row, check_K03, copy_ctx, del_row, live_ctx, num, rep, set_cell, sub, row_has)

BASE = live_ctx()


@pytest.fixture(scope="module")
def ctx():
    return live_ctx()


def _pass(chk, c):
    f = chk(c)
    assert not f, "\n" + "\n".join(f[:12]) + (f"\n... {len(f)} failures" if len(f) > 12 else "")


# ------------------------------------------------------------------ pass tests, one per row
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K03(ctx): _pass(L.check_K03, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K06(ctx): _pass(L.check_K06, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K07(ctx): _pass(L.check_K07, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K08(ctx): _pass(L.check_K08, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K10(ctx): _pass(L.check_K10, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K11(ctx): _pass(L.check_K11, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K12(ctx): _pass(L.check_K12, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K14(ctx): _pass(L.check_K14, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K13(ctx): _pass(L.check_K13, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K15(ctx): _pass(L.check_K15, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K17(ctx): _pass(L.check_K17, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_T04(ctx): _pass(L.check_T04, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_T08(ctx): _pass(L.check_T08, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_T11(ctx): _pass(L.check_T11, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_T12(ctx): _pass(L.check_T12, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_T13(ctx): _pass(L.check_T13, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_T14(ctx): _pass(L.check_T14, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O04(ctx): _pass(L.check_O04, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O08(ctx): _pass(L.check_O08, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O10(ctx): _pass(L.check_O10, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O13(ctx): _pass(L.check_O13, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O14(ctx): _pass(L.check_O14, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O15(ctx): _pass(L.check_O15, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O16(ctx): _pass(L.check_O16, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O17(ctx): _pass(L.check_O17, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O21(ctx): _pass(L.check_O21, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K18(ctx): _pass(L.check_K18, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_K19(ctx): _pass(L.check_K19, ctx)
@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_O29(ctx): _pass(L.check_O29, ctx)


# ------------------------------------------------------------------ zero fixes (applied to a copy of the release under test)
def merge(*ds):
    out = {}
    for d in ds:
        for k, v in (d or {}).items():
            out.setdefault(k, []).extend(v)
    return out


def _sect_lines(lines, heading):
    return L._span(lines, heading)


def fix_alloc():
    cuts = L._cut_30(BASE)
    by_src, used = {}, {}
    for r in cuts:
        s, k, q = num(r["source mm"]), num(r["cut mm"]), num(r["qty"])
        by_src[s] = by_src.get(s, 0) + q
        used[s] = used.get(s, 0) + k * q
    total = sum(used.values())
    names = {}

    def f(text):
        lines = text.split("\n")
        a, b = L._span(lines, "allocation")
        rows = [L.mk([f"M{i + 1}", f"{num(r['source mm']):g}", f"{num(r['cut mm']):g}", f"{num(r['qty']):g}", r.get("part", "")]) for i, r in enumerate(cuts)]
        lines[a + 2:b] = rows
        a, b = L._span(lines, "consumption")
        cols = [c.lower() for c in L.cells(lines[a])]
        for i in range(a + 2, b):
            d = dict(zip(cols, L.cells(lines[i])))
            s, have = num(d["source_mm"]), num(d["pieces_on_hand"])
            u = by_src.get(s, 0)
            lines[i] = L.mk([f"{s:g}", f"{have:g}", f"{u:g}", f"{have - u:g}", f"{used.get(s, 0):g}", f"{have * s - used.get(s, 0):g}"])
        s2 = "\n".join(lines)
        return re.sub(r"Jig consumes [\d.]+ mm", f"Jig consumes {total:g} mm", s2)
    return {"bom_stock_allocation.md": [f]}


def fix_K08():
    bk, tn = L._bom_row(BASE, "bought", r"corner bracket"), L._bom_row(BASE, "bought", r"roll-in t-nut")
    sc = L._bom_row(BASE, "fasteners", r"^M6 x 16\b", r"t_joint|bracket")
    return {"bom_purchased.md": [
        set_cell("brackets", lambda r: True, "qty", bk["qty"]),
        set_cell("t-nuts", lambda r: True, "qty", tn["qty"]),
        set_cell("fasteners", lambda r: r.get("item", "").startswith("M6 x 16"), "qty", sc["qty"]),
        sub(r"4 printed brackets.*?3dp\.stl\.", "", must=False)]}


def _tag_rows(heading, rowfn):
    return L._fn(heading, rowfn)


def fix_status():
    def rowfn(lines, a, b, cols):
        for i in range(a + 2, b):
            if not L.TAG.search(lines[i]):
                cs = L.cells(lines[i])
                cs[-1] = (cs[-1] + " DECLARED").strip()
                lines[i] = L.mk(cs)
        return lines
    return {"bom.md": [_tag_rows("bought", rowfn)]}


def strip_tags(heading, match):
    def rowfn(lines, a, b, cols):
        for i in range(a + 2, b):
            if match(L.row_dict(cols, lines[i])):
                lines[i] = L.mk([L.TAG.sub("", c).strip() for c in L.cells(lines[i])])
                return lines
        raise AssertionError("no row")
    return L._fn(heading, rowfn)


def fix_open():
    def f(text):
        if re.search(r"^## open items", text, re.I | re.M):
            return text
        out, n, head = [], 0, None
        for ln in text.split("\n"):
            if ln.startswith("## "):
                head = ln
            if ln.startswith("|") and re.search(r"\bASSUMED\b", ln) and not L.OI.search(ln) and not set(ln) <= set("|-: "):
                n += 1
                cs = L.cells(ln)
                cs[-1] = f"{cs[-1]} [OI-{n}]"
                ln = L.mk(cs)
            out.append(ln)
        out += ["", "## Open items", "", "| Ref | What closes it | Where |", "|---|---|---|"]
        out += [f"| OI-{i} | set at the bench or confirmed at purchase | bench fit-up |" for i in range(1, n + 1)]
        return "\n".join(out) + "\n"
    return {"bom.md": [f]}


def edit_first_pointer(mode):
    """In the first ASSUMED table row outside Open items that carries a pointer (OI-n or 'see Open items, label'): remove it (None) or aim it at nothing."""
    def f(text):
        out, done, head = [], False, None
        for ln in text.split("\n"):
            if ln.startswith("## "):
                head = ln[3:].strip().lower()
            if not done and ln.startswith("|") and head and "open item" not in head and re.search(r"\bASSUMED\b", ln) and (L.OI.search(ln) or L.LABEL_PTR.search(ln)):
                if mode is None:
                    ln = re.sub(r"\s*[\[(]?(?:see open items,?\s*[^;)|\]]+|(?:OI|open item)\s*[-#]?\s*\d+)[\])]?", "", ln, count=1, flags=re.I)
                else:
                    ln = L.OI.sub("OI-99", ln, count=1) if L.OI.search(ln) else L.LABEL_PTR.sub("see Open items, zzz-none", ln, count=1)
                done = True
            out.append(ln)
        assert done, "no pointer row"
        return "\n".join(out)
    return f


def fix_electrics():
    rows = [
        {"item": "Motor supply", "sku": "24 V DC supply, 3 x 2.0 A", "qty": 1, "spares": 0, "owned": "buy", "note": "DN 63 (p) DECLARED"},
        {"item": "Isolator", "sku": "2-pole DC isolator with lockout hasp", "qty": 1, "spares": 0, "owned": "buy", "note": "DN 63 (p) DECLARED"},
        {"item": "Lockout tag", "sku": "lockout tag, 1 each", "qty": 1, "spares": 0, "owned": "buy", "note": "DN 63 (p) DECLARED"},
        {"item": "Step-stick motor driver", "sku": "Sean's own, Vref 0.75 V", "qty": 3, "spares": 0, "owned": "on hand", "note": "DN 63 (p) DECLARED"},
    ]

    def f(text):
        lines = text.split("\n")
        a, b = L._span(lines, "bought")
        if any(re.search(r"isolator", ln, re.I) for ln in lines[a + 2:b]):
            return text
        for r in rows:
            text = add_row("bought", r)(text)
        return text
    return {"bom.md": [f]}


def fix_T14():
    return {"bom.md": [sub(r";? ?buy with machined ends if offered", "", must=False)],
            "bom_stock_allocation.md": [sub(r"Cut-to-order lengths[^\n]*", "", must=False)]}


def fix_O08():
    return {"assembly_order.md": [L._fn("steps", lambda lines, a, b, cols: [
        L.mk([c + (" The ring group rests on three wood blocks at azimuths 210, 250 and 330 deg until the lead screws engage." if "onto the rails" in c else "")
              for c in L.cells(ln)]) if i > a + 1 and "onto the rails" in ln else ln for i, ln in enumerate(lines)])]}


def fix_O17():
    return {"assembly_order.md": [add_row("steps", {"no": "22.5", "operation": "Mount the enable lamp in the cell box D16 hole and wire it to the driver enable line.", "parts": "loadcell_box", "stage": "Lift stack"})]}


def _drop_col(heading, col):
    def rowfn(lines, a, b, cols):
        if col not in cols:
            return lines
        ci = cols.index(col)
        for i in range(a, b):
            cs = L.cells(lines[i])
            del cs[ci]
            lines[i] = "|" + "|".join(["---"] * len(cs)) + "|" if i == a + 1 else L.mk(cs)
        return lines
    return L._fn(heading, rowfn)


def codefree():
    """The release with the A0 to A8 phase codes removed: no Phase column in the steps table, no code in the day plan, header 'stage, hours'."""
    return {"assembly_order.md": [_drop_col("steps", "phase")],
            "basement_hours.md": [sub(r" A\d(?= [\d.]+ h)", "", must=False), sub(r"Sean's work \(phase, hours\)", "Sean's work (stage, hours)", must=False)]}


def scale_min(k):
    def rowfn(lines, a, b, cols):
        ci = cols.index("min each")
        for i in range(a + 2, b):
            cs = L.cells(lines[i])
            cs[ci] = f"{float(cs[ci]) * k:g}"
            lines[i] = L.mk(cs)
        return lines
    return L._fn("operations", rowfn)


def swap_step_numbers(op_a, op_b, na, nb):
    return [set_cell("steps", lambda r: r["operation"].startswith(op_a), "no", na), set_cell("steps", lambda r: r["operation"].startswith(op_b), "no", nb)]


def _p_with(path, val):
    p = copy.deepcopy(L.params())
    a, b = path.split(".")
    if isinstance(p[a][b], dict):
        p[a][b]["status" if path.endswith("status") else "value"] = val
    return p


def p_status(key, val):
    p = copy.deepcopy(L.params())
    p["hardware"][key]["status"] = val
    return p


def p_weld():
    p = copy.deepcopy(L.params())
    p["frame_upper"]["weld_sequence"]["value"] = "welded column feet"
    return p


O10_BOM = """## Fasteners and inserts

| Item | Standard | Qty | Spares | Where | Basis |
|---|---|---|---|---|---|
| M6 x 25 socket head cap screw | ISO 4762 | 42 | 5 | plywood | x |
| M6 x 22 socket head cap screw | ISO 4762 | 40 | 5 | saddles, stand | x |
"""
O10_ASM = """## Steps

| No | Stage | Operation | Parts |
|---|---|---|---|
| 1 | Base | Bolt the base to the plywood with 42 M6 x 25, snug. |  |
| 2 | Base | Bolt the three saddles, 12 M6 x 22 each = 36, fender washers. | foot_saddle |
| 3 | Base | Bolt stand_receiver with 4 M6 x 22. | stand_receiver |
| 4 | Electrics | Screw the board to the plywood with 4 wood screws. Screw the isolator, supply and drivers to the board (12 wood screws #6 x 1/2). | electrics |
"""
O10_HRS = """## Operations

| Step | Process | Part | Operation | Qty | Min each | Total min | Stage or shop work |
|---|---|---|---|---|---|---|---|
| 1 | assembly | all | a | 1 | 10 | 10 | Base |
| 2 | assembly | foot_saddle | b | 3 | 10 | 30 | Base |
| 3 | assembly | stand_receiver | c | 1 | 10 | 10 | Base |
| 4 | assembly | all | d | 1 | 10 | 10 | Base |
"""


def mini_O10(tmp, edits=None):
    import pathlib
    rel, root = pathlib.Path(tmp) / "rel", pathlib.Path(tmp) / "root"
    rel.mkdir(parents=True)
    root.mkdir()
    files = {"bom.md": O10_BOM, "assembly_order.md": O10_ASM, "basement_hours.md": O10_HRS}
    for k, v in files.items():
        for fn in (edits or {}).get(k, []):
            v = fn(v)
        (rel / k).write_text(v, encoding="utf-8")
    return L.Ctx(rel, root, BASE.parts)


def _row(heading, text):
    return lambda r: text.lower() in " ".join(r.values()).lower()


def _first(heading_item):
    return lambda r: heading_item.lower() in r.get("item", "").lower()


# (id, row, check, zero edits, bad edits, reason substring, planted count, extra kwargs)
CONTROLS = []


def C(cid, chk, zero, bad, reason, count, parts=None, check=None):
    CONTROLS.append(dict(id=cid, chk=chk, bchk=check or chk, zero=zero, bad=bad, reason=reason, count=count, parts=parts))


Z0 = {}
C("K03-mitre-note", L.check_K03, Z0, {"cut_list.md": [set_cell("cuts", lambda r: "30-6060" in r["stock"], "note", "mitre 30 deg")]}, "names a mitre", 1)
C("K03-cut-differs", L.check_K03, Z0, {"cut_list.md": [set_cell("cuts", lambda r: "30-6060" in r["stock"] and r["source mm"] == "1540", "cut mm", "1500")]}, "differs from source", 1)
C("K03-bom-length", L.check_K03, Z0, {"bom.md": [sub(r"1540 whole", "1500 whole", count=1)]}, "reads 1500 whole", 1)
C("K06-extrusion-to-buy", L.check_K06, Z0, {"bom.md": [add_row("stock to buy", {"stock": "30-6060", "size": "1000 mm", "qty": 1})]}, "extrusion in 'stock to buy'", 1)
C("K06-extrusion-bought", L.check_K06, Z0, {"bom.md": [add_row("bought", {"item": "30-6060 profile", "qty": 1})]}, "extrusion in 'bought'", 1)
C("K06-floor-anchor", L.check_K06, Z0, {"bom.md": [add_row("bought", {"item": "Floor anchor", "qty": 3})]}, "floor anchor", 1)
C("K06-steel-plate", L.check_K06, Z0, {"bom.md": [add_row("bought", {"item": "Steel plate under the core", "qty": 1})]}, "steel plate", 1)
C("K06-tjoint-printed-class", L.check_K06, Z0, {"bom.md": [set_cell("built parts", lambda r: r["part"] == "t_joint", "class", "printed")]}, "t_joint class is 'printed'", 1)
C("K06-tjoint-print-plan", L.check_K06, Z0, {"print_list.md": [add_row("printed parts", {"part": "t_joint", "qty": 2})]}, "t_joint is on the print plan", 1)
C("K07-column-row-dropped", L.check_K07, fix_alloc(), {"bom_stock_allocation.md": [del_row("allocation", lambda r: r["source_mm"] == "1540")]}, "Allocation lists 0 x 1540", 1)
C("K07-consumption-zero", L.check_K07, fix_alloc(), {"bom_stock_allocation.md": [set_cell("consumption", lambda r: r["source_mm"] == "1540", "pieces_used", "0")]}, "Consumption shows 0 used of source 1540", 1)
C("K07-jig-consumes", L.check_K07, fix_alloc(), {"bom_stock_allocation.md": [sub(r"Jig consumes [\d.]+ mm", "Jig consumes 1596 mm")]}, "'Jig consumes' reads 1596", 1)
C("K08-brackets-8", L.check_K08, fix_K08(), {"bom_purchased.md": [set_cell("brackets", lambda r: True, "qty", "8")]}, "brackets qty 8", 1)
C("K08-tnuts-115", L.check_K08, fix_K08(), {"bom_purchased.md": [set_cell("t-nuts", lambda r: True, "qty", "115")]}, "T-nuts qty 115", 1)
C("K08-m6x16-106", L.check_K08, fix_K08(), {"bom_purchased.md": [set_cell("fasteners", lambda r: r["item"].startswith("M6 x 16"), "qty", "106")]}, "M6 x 16 qty 106", 1)
C("K08-printed-paragraph", L.check_K08, fix_K08(), {"bom_purchased.md": [lambda s: s + "\n4 printed brackets (not purchased) take the plate-support ends.\n"]}, "printed-brackets paragraph", 1)
C("K10-cleat-11", L.check_K10, Z0, {"bom.md": [set_cell("fasteners", lambda r: r["item"].startswith("M8 x 110"), "qty", "11")]}, "cleat: ", 1)
C("K10-standoff-11", L.check_K10, Z0, {"bom.md": [set_cell("fasteners", _first("standoff"), "qty", "11")]}, "standoff M3 x 36: ", 1)
C("K10-pad-5", L.check_K10, Z0, {"bom.md": [set_cell("fasteners", lambda r: "pad to arm post" in " ".join(r.values()), "qty", "5")]}, "pad: ", 1)
C("K10-locknut-2", L.check_K10, Z0, {"bom.md": [set_cell("bought", _first("locknut"), "qty", "2")]}, "jackscrew locknut: ", 1)
C("K10-locknut-row-dropped", L.check_K10, Z0, {"bom.md": [del_row("bought", _first("locknut"))]}, "no jackscrew locknut row", 1)
C("K10-standoff-row-dropped", L.check_K10, Z0, {"bom.md": [del_row("fasteners", _first("standoff"))]}, "no row for standoff M3 x 36", 1)
C("K11-qty-107", L.check_K11, Z0, {"bom.md": [set_cell("bought", _first("roll-in t-nut"), "qty", "107")]}, "Bought T-nut qty 107", 1)
C("K11-fasteners-qty-107", L.check_K11, Z0, {"bom.md": [set_cell("fasteners", _first("roll-in t-nut"), "qty", "107")]}, "Fasteners T-nut qty 107", 1)
C("K11-9-packs", L.check_K11, Z0, {"bom.md": [set_cell("bought", _first("roll-in t-nut"), "owned", "buy 9 packs")]}, "9 packs x 12", 1)
C("K11-sku-assumed", L.check_K11, Z0, {}, "hardware.tnut_sku status is ASSUMED", 1, check=lambda c: L.check_K11(c, p=p_status("tnut_sku", "ASSUMED")))
C("K12-locknut-untagged", L.check_K12, fix_status(), {"bom.md": [strip_tags("bought", _first("locknut"))]}, "'Jackscrew locknut' carries no status", 1)
C("K12-standard-blank", L.check_K14, Z0, {"bom.md": [set_cell("fasteners", lambda r: True, "standard", "")]}, "empty Standard cell", 1)
C("K13-no-pointer", L.check_K13, fix_open(), {"bom.md": [edit_first_pointer(None)]}, "ASSUMED row has no open-item pointer", 1)
C("K13-pointer-dangling", L.check_K13, fix_open(), {"bom.md": [edit_first_pointer("dangle")]}, "which is not in the Open items table", 1)
C("K13-closes-blank", L.check_K13, fix_open(), {"bom.md": [set_cell("open items", lambda r: True, "clos", "")]}, "names nothing that closes it", 1)
C("K15-7-spools", L.check_K15, Z0, {"bom.md": [set_cell("bought", _first("filament"), "qty", "7")]}, "7 spools hold", 1)   # 7 x 1.0 kg < 7.37 kg (DN 63 (ab), was 9 x 0.8 kg)
C("K15-no-spare", L.check_K15, Z0, {"bom.md": [set_cell("bought", _first("filament"), "spares", "0")]}, "no spare spool", 1)
ZE = fix_electrics()
C("K17-driver-buy-3", L.check_K17, ZE, {"bom.md": [set_cell("bought", _first("driver"), "owned", "buy 3")]}, "drivers row reads owned", 1)
C("K17-supply-sku-blank", L.check_K17, ZE, {"bom.md": [set_cell("bought", _first("supply"), "sku", "")]}, "supply row has a blank SKU", 1)
C("K17-isolator-missing", L.check_K17, ZE, {"bom.md": [del_row("bought", _first("isolator"))]}, "has no isolator row", 1)
C("K17-tag-missing", L.check_K17, ZE, {"bom.md": [del_row("bought", _first("lockout tag"))]}, "has no lockout tag row", 1)
C("K17-supply-missing", L.check_K17, ZE, {"bom.md": [del_row("bought", _first("supply"))]}, "has no supply row", 1)
C("K17-drivers-missing", L.check_K17, ZE, {"bom.md": [del_row("bought", _first("driver"))]}, "has no drivers row", 1)
C("K17-isolator-not-2-pole", L.check_K17, ZE, {"bom.md": [set_cell("bought", _first("isolator"), "sku", "DC isolator with lockout hasp")]}, "does not name 2-pole", 1)
C("T04-d12-row", L.check_T04, Z0, {"drilling_templates.md": [add_row("holes", {"member": "anchor_block", "hole": "X1", "diameter": "12", "kind": "x"})]}, "hole table D12 of anchor_block", 1)
C("T08-weld-no-reason", L.check_T08, Z0, {"weld_list.md": [add_row("welds", {"weld": "W1", "parts": "a to b", "reason": ""})]}, "weld 'W1' has no reason", 1)
C("T08-weld-with-reason-clean", L.check_T08, {"weld_list.md": [add_row("welds", {"weld": "W1", "parts": "a to b", "reason": "no bolt fits here"})]}, None, None, 0)
C("T08-parts-cache-welded", L.check_T08, Z0, {}, "column.json names a weld", 1, parts={"column.json": [rep("no weld (rulings", "welded (rulings")]})
C("T08-table-names-weld", L.check_T08, Z0, {"bom.md": [add_row("bought", {"item": "Weld nuts", "qty": 4})]}, "bom.md names a weld", 1)
C("T08-params-weld-sequence", L.check_T08, Z0, {}, "frame_upper.weld_sequence reads", 1, check=lambda c: L.check_T08(c, p=p_weld()))
C("T11-minutes-x1.3", L.check_T11, Z0, {"basement_hours.md": [scale_min(1.3)]}, "Operations table totals", 1)
C("T11-day-31", L.check_T11, Z0, {"basement_hours.md": [add_row("day plan", {"day": "31", "hours available": "4.0", "work": "Cables and dry run 1.0 h", "printer": "-"})]}, "last hand day 31 exceeds 30", 1)
C("T11-day-5-overfull", L.check_T11, Z0, {"basement_hours.md": [set_cell("day plan", lambda r: r["day"] == "5", "work", "Rings 5.0 h")]}, "day 5 allocates", 1)
C("T12-5h-per-day", L.check_T12, Z0, {"basement_hours.md": [sub(r"printer 20 h per day", "printer 5 h per day", count=1)]}, "printer days 60 exceed 30", 1)
C("T12-tower-late", L.check_T12, Z0, {"basement_hours.md": [set_cell("day plan", lambda r: r["day"] == "20", "printer", "tower x3")]}, "tower finishes on printer day 20", 1)
ZC = codefree()
C("T12-codefree-zero", L.check_T12, ZC, None, None, 0)
C("T11-codefree-zero", L.check_T11, ZC, None, None, 0)
C("T12-stage-renamed", L.check_T12, ZC, {"assembly_order.md": [set_cell("steps", lambda r: r["no"] == "9", "stage", "Pillars")]}, "stage 'Pillars' has no entry in the day plan", 1)
C("T12-stage-renamed-with-codes", L.check_T12, Z0, {"assembly_order.md": [set_cell("steps", lambda r: r["no"] == "9", "stage", "Pillars")]}, "stage 'Pillars' has no entry in the day plan", 1)
C("T12-codefree-tower-late", L.check_T12, ZC, {"basement_hours.md": [set_cell("day plan", lambda r: r["day"] == "20", "printer", "tower x3")]}, "tower finishes on printer day 20", 1)
C("T12-codefree-days-waiting-3", L.check_T12, ZC, {"basement_hours.md": [sub(r"Days waiting on prints: 0", "Days waiting on prints: 3")]}, "days waiting on prints reads 3", 1)
C("T11-codefree-day-5-overfull", L.check_T11, ZC, {"basement_hours.md": [set_cell("day plan", lambda r: r["day"] == "5", "work", "Rings 5.0 h")]}, "day 5 allocates", 1)
C("T12-days-waiting-3", L.check_T12, Z0, {"basement_hours.md": [sub(r"Days waiting on prints: 0", "Days waiting on prints: 3")]}, "days waiting on prints reads 3", 1)
C("T13-bar-100", L.check_T13, Z0, {"bom.md": [set_cell("stock to buy", lambda r: r["stock"] == "6061 flat 50 x 25", "size", "100 mm")]}, "6061 flat 50 x 25: cuts and kerf need", 1)
C("T13-line-dropped", L.check_T13, Z0, {"bom.md": [del_row("stock to buy", lambda r: r["stock"] == "6061 flat 50 x 25")]}, "Stock to buy has no such line", 1)
C("T14-laser-process", L.check_T14, fix_T14(), {"basement_hours.md": [set_cell("operations", lambda r: True, "process", "laser")]}, "process 'laser'", 1)
C("T14-waterjet-vendor", L.check_T14, fix_T14(), {"bom.md": [set_cell("bought", _first("rail"), "note", "waterjet cut by a vendor")]}, "asks for an outside service", 1)
C("T14-outside-machining-negated", L.check_T14, fix_T14(), {"weld_list.md": [lambda s: s + "\nThere is no welding and no outside machining.\n"]}, "asks for an outside service", 0)
C("T14-outside-machining-positive", L.check_T14, fix_T14(), {"weld_list.md": [lambda s: s + "\nThe rail ends go to an outside machining shop.\n"]}, "asks for an outside service", 1)
C("T14-outside-machining-negation-on-another-line", L.check_T14, fix_T14(), {"weld_list.md": [lambda s: s + "\nNo outside machining for the rails.\nSend the rail ends to outside machining.\n"]}, "asks for an outside service", 1)
C("T14-if-offered", L.check_T14, fix_T14(), {"bom.md": [set_cell("bought", _first("rail"), "note", "buy with machined ends if offered")]}, "'machined ends'", 1)
C("T14-cut-to-order", L.check_T14, fix_T14(), {"bom_stock_allocation.md": [lambda s: s + "\nCut-to-order lengths of 30-6060 are allowed.\n"]}, "'Cut-to-order'", 1)
C("O04-nuts-after-joint", L.check_O04, Z0, {"assembly_order.md": swap_step_numbers("T-nuts into the crossbar", "Set the stem against", "4", "2")}, "step 2 covers", 2)
C("O04-column-nuts-late", L.check_O04, Z0, {"assembly_order.md": [set_cell("steps", lambda r: r["operation"].startswith("Column prep"), "no", "13")]}, "covers column slots", 2)
C("O08-no-wood-block", L.check_O08, fix_O08(), {"assembly_order.md": [sub(r"wood\w*\s+blocks?", "blocks")]}, "state no rest of the ring group on three wood blocks", 1)
C("O08-one-per-column", L.check_O08, fix_O08(), {"assembly_order.md": [sub(r"at azimuths 210, 250 and 330 deg", "one per column", must=False)]}, "state no rest of the ring group on three wood blocks", 1)
C("O08-wrong-azimuth", L.check_O08, fix_O08(), {"assembly_order.md": [sub(r"azimuths 210, 250 and 330 deg", "azimuths 210, 270 and 330 deg", must=False)]}, "state no rest of the ring group on three wood blocks", 1)
C("O08-lift-off", L.check_O08, fix_O08(), {"assembly_order.md": [set_cell("steps", lambda r: r["operation"].startswith("Arm post on the bench"), "operation", lambda s: s + " Lift the ring group off the wood blocks.")]}, "lifts the ring group off the wood blocks", 1)
C("O13-isolator-missing", L.check_O13, ZE, {"bom.md": [del_row("bought", _first("isolator"))]}, "steps name the isolator", 1)
C("O13-tag-missing", L.check_O13, ZE, {"bom.md": [del_row("bought", _first("lockout tag"))]}, "steps name the lockout tag", 1)
C("O13-supply-missing", L.check_O13, ZE, {"bom.md": [del_row("bought", _first("supply"))]}, "steps name the supply", 1)
C("O13-drivers-bought", L.check_O13, ZE, {"bom.md": [set_cell("bought", _first("driver"), "owned", "buy")]}, "the drivers are named by a step", 1)
for ph, to in (("locked out", "x"), ("enable lamp", "x"), ("coplanar", "flush"), ("box beside foot c", "x"), ("before the stem", "x"), ("bottom end", "x")):
    C(f"O14-{ph.replace(' ', '-')}", L.check_O14, Z0, {"assembly_order.md": [sub(re.escape(ph), to)]}, f"required text '{ph}' is absent", 1)
C("O15-L1-deleted", L.check_O15, Z0, {"assembly_order.md": [del_row("load and unload", lambda r: r["step"] == "L1")]}, "reaches under the ring in the powered state", 3)
C("O15-L1-not-first-lockout", L.check_O15, Z0, {"assembly_order.md": [del_row("load and unload", lambda r: r["step"] == "L1")]}, "does not lock out and confirm the lamp off first", 1)
C("O15-power-before-clear", L.check_O15, Z0, {"assembly_order.md": [L.swap_rows("load and unload", lambda r: r["step"] == "L3", lambda r: r["step"] == "L4")]}, "restores power before 'clear hands'", 1)
C("O15-U1-deleted", L.check_O15, Z0, {"assembly_order.md": [del_row("load and unload", lambda r: r["step"] == "U1")]}, "does not lock out before the unload reach", 1)
ZW = {"bom.md": [add_row("bought", {"item": "Wood blocks", "qty": 3, "note": "cut wood blocks under the ring group; cleat_block; linear blocks"})]}
C("O16-park-pin", L.check_O16, ZW, {"bom.md": [add_row("bought", {"item": "Park pin kit", "qty": 3})]}, "'Park pin'", 1)
C("O16-park-block", L.check_O16, ZW, {"bom.md": [add_row("bought", {"item": "Park block", "qty": 3})]}, "'Park block'", 1)
C("O16-floor-anchor", L.check_O16, ZW, {"bom.md": [add_row("bought", {"item": "Floor anchor", "qty": 3})]}, "'Floor anchor'", 1)
C("O16-guard-sentence-deleted", L.check_O16, ZW, {"assembly_order.md": [sub(r"The drivers-locked-out rule replaces the gear guards[^\n]*", "")]}, "does not say the drivers-locked-out rule replaces the gear guards", 1)
C("O17-lamp-step-deleted", L.check_O17, fix_O17(), {"assembly_order.md": [sub(r"\blamp\b", "lantern")]}, "no step mounts and wires the enable lamp", 1)
C("O17-lamp-after-dry-run", L.check_O17, fix_O17(), {"assembly_order.md": [set_cell("steps", lambda r: "dry run" in r["operation"].lower(), "no", "5.5")]}, "not before the dry run", 1)
C("O21-dry-run-before-lift-stack", L.check_O21, Z0, {"assembly_order.md": [set_cell("steps", lambda r: "dry run" in r["operation"].lower(), "no", "18.5")]}, "does not follow the lift stack", 1)
C("O21-dry-run-before-cable", L.check_O21, Z0, {"assembly_order.md": [set_cell("steps", lambda r: "dry run" in r["operation"].lower(), "no", "18.5")]}, "does not follow the cable route", 1)
C("O21-lamp-check-removed", L.check_O21, Z0, {"assembly_order.md": [sub(r"enable lamp checked dark when the drivers are off", "done")]}, "does not check the lamp dark", 1)


# ------------------------------------------------------------------ DN 63 (v) rows (Step 8.75.18t): K-18 electrics board, K-19 stand bolts, O-29 wood blocks
def drop_rows(pattern):
    """Delete every table row of the file whose text matches pattern."""
    return lambda t: "\n".join(ln for ln in t.split("\n") if not (ln.startswith("|") and re.search(pattern, ln, re.I)))


def fix_K18():
    return {"bom.md": [
        add_row("bought", {"item": "Electrics board", "qty": 1, "sku": "plywood board 200 x 70 x 12 mm", "owned": "buy", "note": "DN 63 (v) DECLARED"}),
        add_row("fasteners", {"item": "wood screw #6 x 1/2", "standard": "ASME B18.6.1", "qty": 16, "spares": 0, "where": "electrics board to the plywood (4) and isolator, supply, drivers to the board (12)"})]}


def fix_K19():
    """The live release already carries the DN 63 (aa) counts (6 stand saddle bolts, M6 x 22 qty 36, fender washers 78): the zero is the release as it stands."""
    return {}


def fix_O29():
    return {"bom.md": [add_row("bought", {"item": "Wood block", "qty": 3, "sku": "cut from 60 x 60 lumber, 60 x 60 x 470 mm", "owned": "buy", "note": "DN 63 (v) DECLARED"})]}


ZK18, ZK19, ZO29 = fix_K18(), fix_K19(), fix_O29()
C("K18-board-missing", L.check_K18, ZK18, {"bom.md": [drop_rows("electrics board")]}, "has no electrics board row", 1)
C("K18-qty-2", L.check_K18, ZK18, {"bom.md": [set_cell("bought", _first("electrics board"), "qty", "2")]}, "qty '2'", 1)
C("K18-too-big", L.check_K18, ZK18, {"bom.md": [set_cell("bought", _first("electrics board"), "sku", "plywood board 300 x 200 x 12 mm")]}, "does not fit the free area", 1)
C("K18-no-size", L.check_K18, ZK18, {"bom.md": [set_cell("bought", _first("electrics board"), "sku", "plywood board")]}, "states no size", 1)
C("K18-no-screw-row", L.check_K18, ZK18, {"bom.md": [drop_rows(r"wood screw[^|]*\|.*electrics board")]}, "no wood-screw row", 1)
C("K18-step-lacks-isolator", L.check_K18, ZK18, {"assembly_order.md": [sub(r"isolator", "switch")]}, "no step screws the isolator, supply and drivers", 1)
C("K19-washer-text-stand-flange", L.check_K19, ZK19, {"bom.md": [set_cell("fasteners", lambda r: "fender washer 18" in r["item"], "where", "under saddle (36) and plywood (42) and stand flange 4 heads")]}, "names stand flange bolts", 1)
C("K19-m6x22-qty-40", L.check_K19, ZK19, {"bom.md": [set_cell("fasteners", lambda r: r["item"].startswith("M6 x 22"), "qty", "40")]}, "M6 x 22 qty 40", 1)
C("K19-washer-qty-82", L.check_K19, ZK19, {"bom.md": [set_cell("fasteners", lambda r: "fender washer 18" in r["item"], "qty", "82")]}, "M6 fender washer qty 82", 1)
C("K19-saddle-bolt-qty-4", L.check_K19, ZK19, {"bom.md": [set_cell("fasteners", lambda r: r["item"].startswith("M6 x 16") and "stand saddle" in r["where"], "qty", "4")]}, "M6 x 16 for the stand saddle halves", 1)
C("K19-iso7089-washer-dropped", L.check_K19, ZK19, {"bom.md": [del_row("fasteners", _first("m6 washer 12 od"))]}, "ISO 7089 M6 washer row qty None", 1)
C("K19-step-8-bolts", L.check_K19, ZK19, {"assembly_order.md": [set_cell("steps", lambda r: "stand_receiver" in r.get("parts", ""), "operation", lambda s: s + " Then bolt the receiver down with 4 M6 x 22 through the flange.")]}, "bolts the stand receiver with M6 x 22", 1)
C("O29-block-missing", L.check_O29, ZO29, {"bom.md": [drop_rows("wood block")]}, "has no wood block row", 1)
C("O29-qty-2", L.check_O29, ZO29, {"bom.md": [set_cell("bought", _first("wood block"), "qty", "2"), set_cell("bought", _first("wood block"), "sku", "cut from lumber 60 x 60 x 470 mm")]}, "wood block qty '2'", 1)
C("O29-length-450", L.check_O29, ZO29, {"bom.md": [set_cell("bought", _first("wood block"), "sku", "cut from 60 x 60 lumber, 60 x 60 x 450 mm")]}, "the ring group rests at 489", 1)
C("O29-under-capture-end", L.check_O29, ZO29, {}, "under the capture-end underside", 1, check=lambda c: L.check_O29(c, floor=495.0))
C("O29-steps-name-other-length", L.check_O29, ZO29, {"assembly_order.md": [sub(r"60 x 60 x 470", "60 x 60 x 450")]}, "do not name the 470 mm block length", 1)


def _ids():
    return [c["id"] for c in CONTROLS]


@pytest.mark.parametrize("c", CONTROLS, ids=_ids())
@pytest.mark.invariant
@pytest.mark.green_at_4
def test_zero_green(c, tmp_path):
    ctx = copy_ctx(tmp_path, base=BASE, edits=merge(c["zero"]))
    assert not c["chk"](ctx), "\n".join(c["chk"](ctx))


@pytest.mark.parametrize("c", [c for c in CONTROLS if c["bad"] is not None], ids=[c["id"] for c in CONTROLS if c["bad"] is not None])
@pytest.mark.invariant
@pytest.mark.green_at_4
def test_bad_red(c, tmp_path):
    ctx = copy_ctx(tmp_path, base=BASE, edits=merge(c["zero"], c["bad"]), parts_edits=c["parts"])
    hits = [m for m in c["bchk"](ctx) if c["reason"] in m]
    assert len(hits) == c["count"], f"expected {c['count']} x '{c['reason']}', got {len(hits)}: {c['bchk'](ctx)[:6]}"


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_zero_with_reason_weld_clean(tmp_path):
    z = [c for c in CONTROLS if c["id"] == "T08-weld-with-reason-clean"][0]
    assert not z["chk"](copy_ctx(tmp_path, base=BASE, edits=z["zero"]))


# O-10 on a self-contained mini release (a compliant steps table, BOM and hours table)
@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O10_zero_mini(tmp_path):
    assert not L.check_O10(mini_O10(tmp_path))


@pytest.mark.parametrize("name,edits,reason", [
    ("qty-43-against-42", {"assembly_order.md": [rep("42 M6 x 25", "43 M6 x 25")]}, "M6 x 25: steps place 43"),
    ("count-removed", {"assembly_order.md": [rep("with 4 M6 x 22.", "with M6 x 22 screws.")]}, "places fasteners and states no count x size"),
    ("multiplier-dropped", {"assembly_order.md": [rep("12 M6 x 22 each = 36", "12 M6 x 22")]}, "M6 x 22: steps place 16"),
    ("wood-screw-count-removed", {"assembly_order.md": [rep("with 4 wood screws", "with wood screws")]}, "places fasteners and states no count x size"),
    ("bolts-without-count-beside-wood-screws", {"assembly_order.md": [rep("(12 wood screws #6 x 1/2).", "(12 wood screws #6 x 1/2) and bolts.")]}, "places fasteners and states no count x size"),
    ("stated-total-wrong", {"assembly_order.md": [rep("each = 36", "each = 35")]}, "12 M6 x 22 each x 3 = 36, the step states 35"),
    ("bom-qty-41", {"bom.md": [set_cell("fasteners", lambda r: r["item"].startswith("M6 x 25"), "qty", "41")]}, "M6 x 25: steps place 42"),
])
@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O10_bad_red(tmp_path, name, edits, reason):
    hits = [m for m in L.check_O10(mini_O10(tmp_path, edits)) if reason in m]
    assert len(hits) == 1, L.check_O10(mini_O10(tmp_path / "x", edits)) if False else hits


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_O10_per_unit_applied_green(tmp_path):
    """'12 M6 x 22 per saddle' multiplies by the step Qty (3): 36 + 4 = 40 equals the BOM."""
    assert not L.check_O10(mini_O10(tmp_path, {"assembly_order.md": [rep("12 M6 x 22 each = 36", "12 M6 x 22 per saddle")]}))
