"""BOM and report-list helpers: markdown table parser, allocation and hardware checks,
generators for bom_stock_allocation.md, bom_purchased.md, report_assumptions.md.
Counts come from this script, not from prose.
Run: python build_parts/bom_tools.py   (rewrites the three markdown files from params.yaml)"""
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from build_parts import common  # noqa: E402


# ---------------------------------------------------------------- parsing
def parse_md_tables(text):
    """Return {heading: [row dict, ...]} for every markdown table under a '## heading'."""
    out, head, rows, cols = {}, None, None, None
    for line in text.splitlines():
        if line.startswith("## "):
            head, rows, cols = line[3:].strip(), None, None
            continue
        if head is None or not line.startswith("|"):
            if rows is not None and not line.startswith("|"):
                rows, cols = None, None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cols is None:
            cols, rows = cells, []
            out[head] = rows
        elif set("".join(cells)) <= set("-: "):
            continue
        else:
            rows.append(dict(zip(cols, cells)))
    return out


# ---------------------------------------------------------------- checks
def check_allocation(onhand, alloc, extra):
    """P3. Rows are dicts of strings. Returns list of error strings."""
    errs = []
    stock = {int(r["Length_mm"]): int(r["Qty"]) for r in onhand}
    used = {}
    for r in alloc:
        src, cut, qty = int(r["Source_mm"]), int(r["Cut_mm"]), int(r["Qty"])
        if src not in stock:
            errs.append(f"{r['Member']}: source {src} not on hand")
            continue
        if cut > src:
            errs.append(f"{r['Member']}: cut {cut} longer than source {src}")
        used[src] = used.get(src, 0) + cut * qty
    for src, total in used.items():
        if total > stock[src] * src:
            errs.append(f"source {src}: cuts sum {total} > on hand {stock[src] * src}")
    for r in extra:
        if r.get("Source_mm", "") != "cut-to-order":
            errs.append(f"extra cut {r.get('Member')} not marked cut-to-order")
    return errs


def check_hardware(text):
    """P4. T-nuts M6 spring-ball roll-in only; brackets full-size 30-series; no 'mini'."""
    errs = []
    if re.search(r"\bmini\b", text, re.I):
        errs.append("mini found")
    t = parse_md_tables(text)
    tn = t.get("T-nuts", [])
    if not tn:
        errs.append("no T-nut rows")
    for r in tn:
        s = " ".join(r.values())
        if "M6 spring-ball roll-in" not in s:
            errs.append(f"T-nut row not M6 spring-ball roll-in: {s}")
    br = t.get("Brackets", [])
    if not br:
        errs.append("no bracket rows")
    for r in br:
        s = " ".join(r.values())
        if "full-size 30-series" not in s:
            errs.append(f"bracket row not full-size 30-series: {s}")
    return errs


def assumption_rows(params):
    return [(k, l["status"]) for k, l in common.iter_leaves(params) if l["status"] in ("ASSUMED", "DECLARED")]


def check_assumptions_md(params, text):
    """P7. Each ASSUMED or DECLARED leaf has a row '| `key` | LABEL |' and the counts line matches."""
    errs = []
    for k, st in assumption_rows(params):
        pat = re.compile(r"^\|\s*`" + re.escape(k) + r"`\s*\|\s*" + st + r"\s*\|", re.M)
        if not pat.search(text):
            errs.append(f"{k} not listed with label {st}")
    c = common.status_counts(params)
    want = (f"Counts: DECLARED {c['DECLARED']}, ASSUMED {c['ASSUMED']}, VERIFIED {c['VERIFIED']}, "
            f"DERIVED {c['DERIVED']}, total {c['total']}")
    if want not in text:
        errs.append("counts line missing or wrong")
    return errs



# ---------------------------------------------------------------- counts of the built jig
def _instances(stem):
    return json.loads((ROOT / "parts_cache" / "step8" / f"{stem}.json").read_text(encoding="utf-8"))["instances"]


def jig_counts(p):
    """Counts of the build of record: parts_cache/step8 instances and params.yaml callouts. Shared by gen_stock_md, gen_purchased_md and release/gen_release.py."""
    g = lambda k: common.get(p, k)
    n_brackets = len(_instances("t_joint"))
    n_saddles = len(_instances("foot_saddle"))
    n_towers = len(_instances("tower"))
    cb = _instances("t_crossbar")[0]["bbox"]            # [x0, y0, z0, x1, y1, z1]
    ply = g("base.plywood_bolts")
    ply_cross = sum(1 for _x, y in ply if cb[1] <= y <= cb[4])
    t = {
        "brackets": n_brackets,
        "saddle": n_saddles * g("base.t_foot_bolts")[0],
        "plywood": len(ply),
        "plywood_crossbar": ply_cross,
        "plywood_stem": len(ply) - ply_cross,
        "stand": int(g("saddle.bolts_per_half")) * len(_instances("stand_saddle")),      # DN 63 (aa): the stand floor bolts are gone; the saddle halves take 3 M6 x 16 each into roll-in T-nuts
        "bar_screw": len(_instances("saddle_bar")),                                       # one M4 x 12 retaining screw per bar
        "t_joint": n_brackets * g("hardware.tnuts_per_bracket"),
        "tower_skirt": n_towers * g("tower.skirt_bolts")[0],
        "saddles": n_saddles,
        "towers": n_towers,
        "columns": len(_instances("column")),
    }
    t["roll_in_total"] = t["saddle"] + t["plywood"] + t["stand"] + t["t_joint"] + t["tower_skirt"]
    t["roll_in_base"] = t["roll_in_total"] - t["tower_skirt"]
    cbb = _instances("column")[0]["bbox"]
    t["column_len"] = round(cbb[5] - cbb[2], 2)
    pack = int(re.search(r"(\d+)-pack", str(g("hardware.tnut_sku"))).group(1))
    t["spare_fraction"] = g("hardware.spare_fraction")
    t["packs"] = math.ceil(t["roll_in_total"] * (1 + t["spare_fraction"]) / pack)
    t["pack_size"] = pack
    t["spares"] = t["packs"] * pack - t["roll_in_total"]
    return t

# ---------------------------------------------------------------- generators
def gen_stock_md(p):
    onhand = common.get(p, "stock.on_hand")
    n = jig_counts(p)
    col_len = int(round(n["column_len"]))
    members = [{"id": "C", "source_mm": col_len, "cut_mm": col_len, "qty": n["columns"],
                "role": "columns a, b and c, whole length (ruling 17); built from parts_cache/step8 column"}] + list(common.get(p, "frame.members"))
    L = ["## On hand", "", "| Length_mm | Qty | Total_mm |", "|---|---|---|"]
    for r in onhand:
        L.append(f"| {r['length']} | {r['qty']} | {r['length'] * r['qty']} |")
    tot = sum(r["length"] * r["qty"] for r in onhand)
    L += ["", f"Total on hand {tot} mm (DECLARED, step0_human_stock_80-20.md; computed here). Stock is shared with other projects.", ""]
    L += ["## Allocation", "", "| Member | Source_mm | Cut_mm | Qty | Role |", "|---|---|---|---|---|"]
    for m in members:
        L.append(f"| {m['id']} | {m['source_mm']} | {round(m['cut_mm'])} | {m['qty']} | {m['role']} |")  # whole-mm saw cut (Step 8.3, K-3)
    L += ["", "Allocation is from on-hand stock. Each member is one saw cut from one stock piece; Cut_mm is the cut length in whole mm (frame.members keeps 0.01; Step 8.3 Decision K-3).", ""]
    L += ["## Consumption", "", "| Source_mm | Pieces_on_hand | Pieces_used | Pieces_left | Length_used_mm | Length_left_mm |", "|---|---|---|---|---|---|"]
    used_total = 0
    for r in onhand:
        s = r["length"]
        cut_sum = sum(round(m["cut_mm"]) * m["qty"] for m in members if m["source_mm"] == s)
        pieces = sum(m["qty"] for m in members if m["source_mm"] == s)  # whole-piece members
        used_total += cut_sum
        L.append(f"| {s} | {r['qty']} | {pieces} | {r['qty'] - pieces} | {cut_sum} | {s * r['qty'] - cut_sum} |")
    L += ["", f"Jig consumes {used_total} mm of {tot} mm; {tot - used_total} mm remains for other projects (computed).", ""]
    L += ["## Extra cuts", "", "| Member | Source_mm | Cut_mm | Qty | Note |", "|---|---|---|---|---|"]
    L += ["", "None. Every 30-6060 member is a whole piece from stock on hand.", ""]
    return "\n".join(L)


def gen_purchased_md(p):
    """Purchased 80/20 hardware of the build of record; counts equal release/bom.md Bought and Fasteners (jig_counts)."""
    g = lambda k: common.get(p, k)
    n = jig_counts(p)
    tpb = g("hardware.tnuts_per_bracket")
    brackets = n["brackets"]
    m6_16 = brackets * tpb
    m6_22 = n["saddle"]
    m6_16s = n["stand"]
    m6_25 = n["plywood"]
    m6_25_skirt = n["tower_skirt"]
    fender = n["saddle"] + n["plywood"]
    L = ["## Brackets", "",
         "| Class | Candidate SKU | Qty | Note |", "|---|---|---|---|",
         f"| full-size 30-series corner bracket, leg at least {g('hardware.bracket_leg_min')} mm | {g('hardware.bracket_sku')} | {brackets} | one T joint (stem to crossbar), {brackets} brackets, {tpb} T-nuts each; verify SKU and leg length at purchase |", "",
         f"Superseded: {g('hardware.bracket_sku_superseded')}. Source: bracket choice rule (full-size only, per joint). No printed bracket is part of this build.", ""]
    L += ["## T-nuts", "",
          "| Type | Candidate SKU | Qty | Note |", "|---|---|---|---|",
          f"| M6 spring-ball roll-in | {g('hardware.tnut_sku')} | {n['roll_in_total']} | {n['saddle']} saddle + {n['plywood']} plywood + {n['stand']} stand saddle halves (lower side slot) + {n['t_joint']} t_joint + {n['tower_skirt']} tower skirt; buy {n['packs']} packs of {n['pack_size']} ({n['packs'] * n['pack_size']}, {n['spares']} spare); fit in the 30 slot is declared by use (hardware.tnut_fit_30series) |", ""]
    L += ["## Fasteners", "",
          "| Item | Qty | Note |", "|---|---|---|",
          f"| M6 x {g('hardware.screw_length_bracket')} socket head screw | {m6_16} | bracket to T-nut |",
          f"| M6 x 22 socket head screw | {m6_22} | foot saddles {n['saddle']} |",
          f"| M6 x {g('saddle.bolt')[0]:g} socket head screw (ISO 4762) | {m6_16s} | stand saddle halves, {g('saddle.bolts_per_half')} per half into roll-in T-nuts in the lower side slot of the stem |",
          f"| M6 washer ISO 7089 | {m6_16s} | one under each stand saddle bolt head |",
          f"| M4 x {g('saddle.screw')[0]:g} socket head screw (ISO 4762) | {n['bar_screw']} | saddle bar retaining screws, one per bar, run in the roof slot |",
          f"| M6 x 25 socket head screw | {m6_25} | plywood to frame T-nuts ({m6_25_skirt} more M6 x 25 hold the tower skirts) |",
          f"| M6 fender washer | {fender} | one per saddle and plywood bolt |", "",
          "Counts are computed by build_parts/bom_tools.py from parts_cache/step8 and params.yaml (base.*, hardware.*, tower.skirt_bolts) and equal release/bom.md.", ""]
    return "\n".join(L)


def gen_assumptions_md(p):
    c = common.status_counts(p)
    L = ["## Report assumptions list", "",
         f"Counts: DECLARED {c['DECLARED']}, ASSUMED {c['ASSUMED']}, VERIFIED {c['VERIFIED']}, DERIVED {c['DERIVED']}, total {c['total']}", "",
         "| Key | Label | Source |", "|---|---|---|"]
    for k, st in assumption_rows(p):
        src = common.leaf(p, k)["source"].replace("|", "/")
        L.append(f"| `{k}` | {st} | {src} |")
    L += ["", f"Soft target: `jig.height_target` {common.get(p, 'jig.height_target')} mm (DECLARED, gate B6), recorded and reported, not tested; frame 60 + columns 1540 = 1600 mm before overhang (Step 2).", ""]
    return "\n".join(L)


def main():
    p = common.load_params()
    (ROOT / "bom_stock_allocation.md").write_text(gen_stock_md(p), encoding="utf-8")
    (ROOT / "bom_purchased.md").write_text(gen_purchased_md(p), encoding="utf-8")
    jig = {k: v for k, v in p.items() if not str(k).startswith("te_")}  # top-end assumptions are Quinn's TE-P1/TE-P2
    (ROOT / "report_assumptions.md").write_text(gen_assumptions_md(jig), encoding="utf-8")
    print("BOM_TOOLS_OK", common.status_counts(p))


if __name__ == "__main__":
    main()
