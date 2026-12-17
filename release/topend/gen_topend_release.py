"""Step 12.6.7 top-end release generator. Writes the shop tables for Quinn's drill top end in Sean's release format (release/gen_release.py).

    python release/topend/gen_topend_release.py              real run (wave E3): every PARTS record in parts_cache/topend required; writes release/topend/*.md
                                                             and results/topend/print_time.json; exit 1 on a missing record
    python release/topend/gen_topend_release.py --dry-run    parts not yet in parts_cache/topend come from the Detail 12.6 part list (Basis "plan");
                                                             writes release/topend/_dryrun/*.md and release/topend/_dryrun/print_time.json

Inputs (read only): parts_cache/topend/<part>.json (make, material, qty, instances with volume_mm3 and bbox, mass_kg, print_round, print_orientation when given);
results/probes/topend.json (hole_d per instance, for the hand-drilled rows); params.yaml (te_ block, ring.support_box_holes, ring.support_box_hole_d);
results/step8_print_time.json (Sean's machine hours and extruded/solid ratio, read at run time); release/bom.md (Sean's bought and on-hand rows); bom_stock_allocation.md (8020 on hand
and allocated); output/topend/renders/*.png and output/topend/renders/12.6.6a/*.png; parts_cache/step8 top_ring_* records (Quinn's top
tie ring, build_parts/pd_top_ring.py, ruling 22; second print_list table, counted in TOTAL, orchestrator ruling D1 12.6.7). Helpers imported from Sean's release/release_check.py (read_tables, num), release/gen_release.py (table, RATES, spares)
and build_parts/print_plan.py (LINE_W, RATE). Sean's files are not edited.
Every table carries Id (TB bom, TC cut, TP print, TD drilling, TO operations, TA assembly) and Cache part (tests/test_topend.py TE-L1 to TE-L7).
Tags: MEASURED (record, probe), DERIVED (arithmetic on those), DECLARED (params, ruling), ASSUMED (working value)."""
import argparse
import importlib
import json
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "release"))
sys.path.insert(0, str(ROOT / "build_parts"))
import common  # noqa: E402
import release_check as RC  # noqa: E402

# Quinn's top tie ring records (build_parts/pd_top_ring.py, ruling 22) sit in parts_cache/step8 as printed parts; Sean's generator has no print-time
# group or orientation for them and stops on import (KeyError 'top_ring_bridge', since 50ae326). In this process only, his build-of-record read
# skips them; his files are not edited.
_sean_built = RC.built_parts
RC.built_parts = lambda: {k: m for k, m in _sean_built().items() if m.get("module") != "build_parts/pd_top_ring.py"}
import gen_release as G  # noqa: E402  (Sean's generator; import runs its build-of-record reads, writes nothing)

PP = importlib.import_module("print_plan")      # Sean's print plan constants; under the name print_plan it only tries FreeCAD and returns
CACHE = ROOT / "parts_cache" / "topend"
STEP8 = ROOT / "parts_cache" / "step8"
TOP_RING_MODULE = "build_parts/pd_top_ring.py"
TPROBE = ROOT / "results" / "probes" / "topend.json"
SEAN_PT = ROOT / "results" / "step8_print_time.json"
RENDERS = ROOT / "output" / "topend" / "renders"
P = common.load_params()


def g(k):
    return common.get(P, k)


# ------------------------------------------------------------------ the part list (Detail 12.6; dry-run basis only; records rule at E3)
# pid: (qty, make, material, item, stock text for bought / cut)
PLAN = {
    "te_drill_flange": (1, "print", "CF-PC", "drill flange, 96T bevel teeth down, lower V race groove", ""),
    "te_iris_bevel": (1, "print", "CF-PC", "iris bevel, 96T teeth up, upper V race groove, dowel ledge", ""),
    "te_iris_flange": (1, "print", "PLA", "iris flange disc and hub, hex pocket 16 A/F", ""),
    "te_race_ball": (74, "bought", "steel", "steel ball 12.7 (1/2 in), grade G25", "ball 12.7 G25"),
    "te_pinion_drill": (3, "print", "CF-PC", "drill pinion 16T m 3.5", ""),
    "te_pinion_iris": (3, "print", "CF-PC", "iris pinion 16T m 3.5", ""),
    "te_stub_shaft": (6, "cut", "steel", "stub shaft x 93.11: 3 drill D12 with D3 cross hole, flat 1.0; 3 iris D8 case-hardened chrome, ground flat 0.67, no cross hole (Quinn 2026-12-13)",
                      "drill: ground steel rod D12 (2 x 300 bought); iris: D8 case-hardened chrome rod (on hand)"),
    "te_bushing": (12, "bought", "bronze", "flanged sintered bronze bushings: 6 drill uxcell 12 x 16 x 15 (flange 22 x 1.5 ASSUMED); 6 iris 8 x 10 x 12 on hand (flange 14 x 1.5 ASSUMED)",
                   "drill: uxcell flanged sintered bronze 12 x 16 x 15 (cart); iris: flanged sintered bronze 8 x 10 x 12 (on hand)"),
    "te_jaw_coupling": (6, "bought", "aluminium", "shaft couplings: 3 drill uxcell flexible D25 x L30, bores 12-to-6 (NEMA 23 shaft D6, Quinn 2026-12-13); 3 iris 5-to-8 flexible D19 x L25 ASSUMED (NEMA 17, on hand)",
                        "drill: uxcell 12-to-6 flexible coupling D25 x L30 (cart); iris: 5-to-8 flexible coupler (on hand)"),
    "te_support_box": (3, "print", "CF-PC", "support box with bushing tubes and NEMA 23 / NEMA 17 mounts", ""),
    "te_backcap": (1, "print", "PLA", "one-piece back cap: cup, floor and barrel skirt, printed M6 threads (12.6.6a B2; was te_backcap_cup + te_backcap_plate)", ""),
    "te_psru_housing": (1, "print", "CF-PC", "PSRU housing, input and output 100T ring gears in one print (12.6.6a B1; was te_ring_spacer_lower, te_ring_out, "
                        "te_ring_spacer_mid, te_ring_in)", ""),
    "te_planet_in": (5, "print", "CF-PC", "input planet 20T helical", ""),
    "te_planet_out": (3, "print", "CF-PC", "output planet 40T helical", ""),
    "te_spider_in": (1, "print", "PLA", "input spider D192 x 12, cone seat for the sun", ""),
    "te_spider_out": (1, "print", "PLA", "output spider D168 x 12 with 3 posts D16, rim r 92, spigot into the inner barrel (12.6.6a C2)", ""),
    "te_carrier_out_top": (1, "print", "PLA", "output carrier top ring r 30 to 92", ""),
    "te_sun_shaft": (1, "print", "CF-PC", "sun shaft with input sun 60T and output sun 20T, hex socket 16 A/F", ""),
    "te_planet_pin_in": (5, "bought", "steel", "input planet pin ISO 2338 m6 D16 x 40, tapped M4 x 10", "ISO 2338 D16 m6 x 40"),
    "te_planet_pin_out": (3, "bought", "steel", "output planet pin ISO 8734 D20 m6 x 45", "ISO 8734 D20 m6 x 45"),
    "te_rod": (1, "cut", "aluminium", "iris rod hex 16 A/F x 81.24, D3 cross hole", "aluminium hex bar 16 A/F"),
    "te_sun_bushing_upper": (1, "bought", "bronze", "sun shaft upper bushing, SpinCo SAE 841 flanged 1 x 1-1/4 x 1 in, sleeve cut to 11.8 overall (Quinn, hacksaw + file), in the input spider D31.85 bore and top recess (te_sun.bushing_upper)", "SpinCo SAE 841 flanged sintered bronze 1 x 1-1/4 x 1 in (2-pack)"),
    "te_thrust_washer": (16, "cut", "PTFE", "PTFE planet thrust washers 1.0 cut from sheet: output planets D40/20 x 3 and D28/20 x 3, input planets D30/16 x 5 and D22/16 x 5 (sun washer deleted, cone seat)", "PTFE sheet on hand"),
    "te_ptfe_washer": (3, "cut", "PTFE", "PTFE thrust washers: aft and bottom 2.0, sun upper 1.0", "PTFE sheet 2.0 and 1.0"),
    "te_retainer_in": (5, "cut", "steel", "input planet retainer D22 x 2, centre hole D4.5", "steel plate 2.0"),
    "te_dowel_iris_flange": (6, "bought", "steel", "dowel D4 x 12, iris flange to iris bevel", "ISO 8734 D4 x 12"),
    "te_cross_pin": (1, "bought", "steel", "rod cross pin D3 x 28", "ISO 8734 D3 x 28"),
    "te_motor_envelope": (6, "bought", "none", "motors: 3 NEMA 23 (drill), 3 NEMA 17 (iris); proxy carries bodies, keep-outs, lead box", ""),
    "te_fastener_heads": (None, "bought", "none", "fastener head proxy; counts by size in the Fasteners table", ""),
}
PARTS = tuple(PLAN)

# CF-PC and non-PETG reasons (TE-L5); orientation text where the record gives none
REASON = {"CF-PC": "gear or support box, CF-PC (12.6.6a A; te_mass.print_material)", "steel": "ground D12 journal in bronze bushings (Detail 12.6 make route)",
          "aluminium": "16 A/F hex bar from stock (DN 32 (e))", "PTFE": "thrust washer cut from PTFE sheet on hand (DN 32 (f))"}
CUT_REASON = {"te_retainer_in": "flat steel disc under the M4 retainer screw, cut and drilled from 2 mm plate (te_retainer_in record make_detail)"}
ORIENT = {"te_drill_flange": "race face on the bed (HR, LR2 1), round, whole", "te_iris_bevel": "race face on the bed (HR, LR2 1), round, whole",
          "te_support_box": "on a side wall: build Z tangential, mesh and thrust loads in the layer plane (te_box.print_orientation)",
          "te_backcap": "skirt foot (z_F -217) on the bed, build Z = z_F + 217 (12.6.6a BC-1; te_backcap record.print_orientation)",
          "te_psru_housing": "bottom face (z_F -116.5) on the bed (build_parts/pd_te_psru_housing.py)"}
ORIENT_DEFAULT = "largest flat face on the bed, axis along printer Z"
# Support per print row (Designer W2-2, 12.6.7); a record orientation text with a "support ..." clause overrides; default "none"
SUPPORT = {"te_psru_housing": "none; 100 % part fan on the ledge layers: mid-band underside z_F -71.0 (r 97 to 103) and the tooth-band starts z_F -88.3 and "
                              "-56.2 (12.6.6a HS-2)",
           "te_support_box": "none: horizontal bores D16 and pilots D38.1 / D22 carry 45 deg print roofs with a flat bridge at the bore top, roofs toward +t "
                             "(te_box.roof_form, te_box.print_bed_face)",
           "te_backcap": "none: 45 deg web under the floor; the 3.1 lip ledge prints without support",
           "te_drill_flange": "none: pocket cells open upward, race face on the bed", "te_iris_bevel": "none: race face on the bed",
           "top_ring_tower": "none (12.6.6a TR-3)", "top_ring_bridge": "none (12.6.6a TR-3)"}


def support(pid, orient_txt):
    m = re.search(r"\bsupport\b.*", orient_txt or "", re.I)
    return m.group(0) if m and not orient_txt.lower().startswith("on a side wall") else SUPPORT.get(pid, "none")

# stock the human has declared (DN 32 (e), (f), (h); DN 45 via Sean's bom); token -> (state, source)
DECLARED_STOCK = {"aluminium hex bar 16 A/F": ("on hand", "DN 32 (e)"), "PTFE sheet 2.0": ("on hand", "DN 32 (f)"),
                  "fastener M3 to M6": ("on hand", "DN 32 (h)"), "NEMA 23": ("on hand", "Detail 12.6 part list: on hand / found")}


# ------------------------------------------------------------------ inputs
def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def records():
    # part records only: *.build_log.json (PartBuild stage lists) share the folder
    return {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(CACHE.glob("*.json")) if "." not in jp.stem} if CACHE.is_dir() else {}


def part(pid, recs):
    """One merged part row: record values where the record exists, plan values otherwise. Printed parts take the material ruling
    te_mass.print_material (12.6.6a A): CF-PC on its list, the default (PLA) on every other print."""
    q, make, mat, item, stock = PLAN[pid]
    if make == "print":
        pm = g("te_mass.print_material")
        mat = "CF-PC" if pid in pm["CF-PC"] else pm["default"]
    r = recs.get(pid)
    if r is None:
        return {"pid": pid, "qty": q, "make": make, "material": mat, "item": item, "stock": stock, "basis": "plan", "inst": [], "rec": {}}
    inst = r.get("instances", [])
    built = r.get("make") in ("print", "cut")
    qty = len(inst) if built else r.get("qty", len(inst))
    return {"pid": pid, "qty": qty, "make": r.get("make", make), "material": mat if r.get("make", make) == "print" else (r.get("material") or mat), "item": item, "stock": stock, "basis": "record",
            "inst": inst, "rec": r}


# 12.6.6a radial joints: ISO 7380 M6 button heads into printed M6 x 1 threads (te_c0). Lengths DECLARED in the 12.6.6a layout
# (research/quinn/cr_scratch/step12.6.6a_engineer_layout.md B1, B2, C1, C2); no params length key yet. key: params block giving count and position.
M6_BUTTON = {"te_flange.joint": 16, "te_backcap.c1": 16, "te_psru.housing_screw": int(g("te_psru.housing_screw").get("length", 16)), "te_psru.spigot_screw": 12}
ISO7380_M6_K = 3.3      # ISO 7380-1 M6 button head height k (DECLARED, standard)
RING_BORE_D = 260.0     # drill ring bore (params ring.mass source text "bore 260"; Sean's drill_ring, DECLARED)
DROP_R = g("te_flange.joint")["bear_r"] + ISO7380_M6_K   # flange skirt button-head top radius (DERIVED)


def fasteners():
    """(cache part, item, standard, qty, use, key) from params; cache part is the params section that sizes it (not a PARTS id)."""
    lobes = len(g("te_join.lobes"))
    n_box = len(g("ring.support_box_holes")) * lobes
    m5n, m5l = g("te_fast.n23_screw")
    m3n, m3l = g("te_fast.n17_screw")
    fj, c1, hs, ss = (g(k) for k in M6_BUTTON)
    return [
        ("te_fast", f"M6 x {g('te_fast.box_bolt_l'):.0f}", "ISO 4762", n_box, "box to ring, 4 per lobe, from under the lobe into pad nuts", "te_fast.box_bolt_l"),
        ("te_fast", f"M6 x {M6_BUTTON['te_flange.joint']} button head", "ISO 7380", fj["n"],
         f"drill flange skirt to back cap wall, radial at z_F {fj['z']:g}, theta {fj['theta0']:g} + {360 / fj['n']:g}n, into printed threads", "te_flange.joint"),
        ("te_fast", f"M6 x {M6_BUTTON['te_backcap.c1']} button head", "ISO 7380", c1["n"],
         f"back cap skirt to outer barrel (C1), radial at z_F {g('te_backcap.tube_end_z') - c1['below_end']:.2f}, through the barrel wall into printed threads",
         "te_backcap.c1"),
        ("te_fast", f"M6 x {M6_BUTTON['te_psru.housing_screw']} button head", "ISO 7380", hs["n"],
         f"back cap wall to PSRU housing, radial at z_F {hs['z']:g}, theta {hs['theta0']:g} + {360 / hs['n']:g}n, into printed threads", "te_psru.housing_screw"),
        ("te_fast", f"M6 x {M6_BUTTON['te_psru.spigot_screw']} button head", "ISO 7380", ss["n"],
         f"inner barrel to output spider spigot (C2), radial at z_F {ss['z']:g}, theta {ss['theta0']:g} + {360 / ss['n']:g}n, through the floor access ports",
         "te_psru.spigot_screw"),
        ("te_fast", "M6 hex nut", "ISO 4032", n_box, "box pad pockets, 4 per lobe", "ring.support_box_holes"),
        ("te_fast", f"M5 x {g('te_fast.carrier_screw_l'):.0f} countersunk", "ISO 10642", g("te_psru.carrier_screw_n"), "carrier top ring to spider posts",
         "te_fast.carrier_screw_l"),
        ("te_fast", "M5 hex nut", "ISO 4032", g("te_psru.carrier_screw_n") + 4 * lobes, "spider post pockets 3, NEMA 23 mounts 12", "te_psru.carrier_nut_pocket"),
        ("te_fast", f"M4 x {g('te_fast.retainer_in_screw_l'):.0f}", "ISO 4762", g("te_psru.n_in"), "input planet retainers into the tapped pin ends",
         "te_fast.retainer_in_screw_l"),
        ("te_fast", f"M{m5n:.0f} x {m5l:.0f}", "ISO 4762", 4 * lobes, "NEMA 23 to box mount, with nut (ASSUMED length)", "te_fast.n23_screw"),
        ("te_fast", f"M{m3n:.0f} x {m3l:.0f}", "ISO 4762", 4 * lobes, "NEMA 17 to box mount, into the motor flange (ASSUMED length)", "te_fast.n17_screw"),
        ("te_fast", f"M{g('te_sun.tie_screw')[0]:.0f} x {g('te_sun.tie_screw')[1]:.0f}", "ISO 4762", 1,
         "sun +Z tie: up through the output spider counterbore and throat into the sun shaft", "te_sun.tie_screw"),
        ("te_fast", f"M{g('te_sun.tie_screw')[0]:.0f} nylon-insert nut", "DIN 985", 1, "sun shaft waist side pocket, locks the tie screw to the sun",
         "te_sun.tie_nut"),
        ("te_pinion.cross_pin", f"dowel D{g('te_pinion.cross_pin_d'):.0f} x {g('te_pinion.cross_pin_l'):.0f}", "ISO 8734", lobes,
         "drill pinion to D12 stub shaft, axial location pin (iris D8 hardened stubs: flat only, no pin; Quinn 2026-12-13)", "te_pinion.cross_pin_l"),
    ]


def sean_bought():
    """Sean's bought rows with on-hand pools: [(item text, sku, qty, owned text)]."""
    t = RC.read_tables(ROOT / "release" / "bom.md") or {}
    return [(r.get("item", ""), r.get("sku or standard", ""), int(RC.num(r.get("qty")) or 0), r.get("owned", "")) for r in t.get("bought", [])]


def stock_state(pid, need, sean):
    """on hand / Sean-allocated / to buy for a bought or stock line; draws on Sean's on-hand pool only past his count."""
    if pid == "te_motor_envelope":
        out = []
        n17 = next((s for s in sean if "17HS19" in s[1]), None)
        if n17:
            m = re.search(r"at least (\d+)", n17[3])
            pool = int(m.group(1)) if m else n17[2]
            left = pool - n17[2]
            half = need // 2 if need else 3
            st = "on hand" if left >= half else ("Sean-allocated" if left <= 0 else f"to buy {half - left}")
            out.append(f"NEMA 17 x {half}: {st} ({pool} on hand per DN 45, Sean's liftmotor takes {n17[2]}, {left} left)")
        out.append(f"NEMA 23 x {need // 2 if need else 3}: on hand ({DECLARED_STOCK['NEMA 23'][1]})")
        return ("on hand" if all("on hand (" in o for o in out) else "to buy"), "; ".join(out)
    if pid in ("te_fastener_heads", "te_fast"):
        return "on hand", "M3 to M6 screws and nuts on hand (DN 32 (h)); Sean's fastener rows are his own count"
    if pid in ("te_rod",):
        return "on hand", "hex 16 A/F on hand (DN 32 (e)); not on Sean's lists"
    if pid == "te_stub_shaft":
        return "to buy", "drill: 3 x 93.11 from one of the 2 x 300 D12 chrome rods in Quinn's cart (279.33 + 2 kerfs); iris: 3 x 93.11 from Quinn's on-hand D8 case-hardened chrome rod"
    if pid == "te_race_ball":
        return "on hand", "Quinn's 100 steel balls 12.7 on hand (Amazon, Quinn 2026-12-13): 74 in the race + 8 spares = 82 used, 18 left"
    if pid == "te_bushing":
        return "to buy", "drill 6 + 2 spares uxcell 12 x 16 x 15 in Quinn's cart; iris 6 x 8 x 10 x 12 on hand (Quinn 2026-12-13)"
    if pid == "te_jaw_coupling":
        return "to buy", "drill 3 uxcell flexible D25 x L30 in Quinn's cart (12-to-6, NEMA 23 shaft D6); iris 3 x 5-to-8 on hand"
    if pid in ("te_ptfe_washer",):
        return "on hand", "PTFE on hand (DN 32 (f)); Sean's PTFE 1.3 sheet is on his buy list, separate"
    return "to buy", "buy-list walk at 12.6.8; nothing ordered before it"


def area_mm2(pid, inst, tp):
    if inst.get("area_mm2"):
        return inst["area_mm2"]
    pi = ((tp or {}).get("parts", {}).get(pid) or {}).get("instances", {}).get(inst.get("id"), {})
    return pi.get("area_mm2")


def print_hours(pt_row, sean_pt, tp):
    """Machine hours each, Sean's print_plan rule: extruded = V f + brim, f from the shell when the area is known, else Sean's plan ratio."""
    walls, infill = (4, 0.25) if pt_row["material"] == "CF-PC" else (3, 0.15)
    ratio = sean_pt["extruded_total_cm3"] / sean_pt["solid_total_cm3"]
    hs, basis = [], set()
    for i in pt_row["inst"]:
        V = (i.get("volume_mm3") or 0.0) / 1e3
        A = area_mm2(pt_row["pid"], i, tp)
        if A and V:
            shell = min(1.0, (A / 1e2) * (walls * PP.LINE_W / 10.0) / V)
            f = shell + infill * (1.0 - shell)
            basis.add("shell")
        else:
            f = ratio
            basis.add("ratio")
        hs.append((V * f + PP.BRIM_CM3) / PP.RATE)
    if not hs:
        return None, "no record"
    return sum(hs) / len(hs), "+".join(sorted(basis))


def orientation(pid, rec):
    """Print orientation text: record.print_orientation (where the builders write it), then a top-level print_orientation, then ORIENT."""
    inner = rec.get("record") if isinstance(rec.get("record"), dict) else {}
    return inner.get("print_orientation") or rec.get("print_orientation") or ORIENT.get(pid, ORIENT_DEFAULT)


def env(pt_row):
    bb = [i.get("bbox") for i in pt_row["inst"] if i.get("bbox")]
    if not bb:
        return None
    return sorted((max(b[k + 3] - b[k] for b in bb) for k in range(3)), reverse=True)


C1_TUBE_HOLE_D = 6.4   # outer barrel C1 holes, D4.2 template pilot opened to D6.4 (12.6.6a layout C1, DECLARED)
# outer barrel drill guide r2, repo root DRILL GUIDE r2.step (build_parts/pd_outer_drill_guide_r2.py, step 12.8, from Quinn's DRILL GUIDE.step):
# OD D195, bore D153.0, 2.0 lip ID D140 (stop face z 988.5), 12 x D4.2 at 30 deg, row z 918.57 (69.93 below the stop face)
DRILL_GUIDE = ("the outer barrel drill guide r2 (print of the repo-root file `DRILL GUIDE r2.step`, PLA, lip down on the bed, no supports): bore D153.0 "
               "slid over the outer barrel until the tube end touches the 2.0 lip (stop face, ID D140), 12 x D4.2 guide holes at 30 deg on the row "
               "69.93 below the tube end")
C2_TUBE_HOLE_D = 6.4   # inner barrel C2 holes, D4.2 guide pilot opened to D6.4, as C1 (te_barrel.in_holes d; step 12.8, was 6.6)
# inner barrel drill guide, repo root INNER DRILL GUIDE.step (build_parts/pd_inner_drill_guide.py, step 12.8): bore D140.2, lip stop face, 6 x D4.2 at 60 deg
INNER_DRILL_GUIDE = ("the inner barrel drill guide (print of the repo-root file `INNER DRILL GUIDE.step`, PLA, lip down on the bed, no supports): bore D140.2 "
                     "slid over the inner barrel top end until the end touches the 2.0 lip (stop face), 6 x D4.2 guide holes at theta 30 + 60n on the row "
                     "{below:g} below the barrel top end")


def ptfe_txt(which):
    di, do = g(f"te_backcap.ptfe_{which}_d")
    return f"D{do:g} x D{di:g}"


def ptfe_discs(rec):
    """PTFE discs from the te_ptfe_washer record rows [name, id, od, z, t], plus the sun tie washer (te_sun.tie_ptfe, part of the tie screw stack)."""
    rows = ((rec or {}).get("record") or {}).get("rows") or [["aft", *g("te_backcap.ptfe_aft_d"), 0, 2.0], ["bottom", *g("te_backcap.ptfe_bottom_d"), 0, 2.0]]
    out = [f"{n.replace('_', ' ')} D{od:g} x D{di:g} x {t:g}" for n, di, od, _z, t in rows]
    ti, to_, tt = g("te_sun.tie_ptfe")
    out.append(f"tie screw D{to_:g} x D{ti:g} x {tt:g} (te_sun.tie_ptfe)")
    return out


def top_ring_records():
    """Quinn's top tie ring records in parts_cache/step8 (module build_parts/pd_top_ring.py), read as they stand at run time."""
    out = {}
    for jp in sorted(STEP8.glob("*.json")):
        if "." in jp.stem:
            continue
        try:
            r = json.loads(jp.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(r, dict) and r.get("module") == TOP_RING_MODULE:
            out[jp.stem] = r
    return out


def top_ring_row(pid, rec):
    """Print row for one top ring part: instances, PLA (params default unless the record names another), envelope and bed face from print_placement."""
    inst = rec.get("instances", [])
    mat = rec.get("material") or g("te_mass.print_material")["default"]
    pp = rec.get("print_placement") or {}
    env_ = sorted((max(v[k] for v in pp.values()) for k in ("x", "y", "z")), reverse=True) if pp else None
    faces = sorted({v.get("face_on_bed", "") for v in pp.values()} - {""})
    spins = ", ".join(f"{k} {v['spin_deg']:g}" for k, v in pp.items() if "spin_deg" in v)
    orient = "bed face: " + "; ".join(faces) + (f"; spin on the bed deg: {spins} (record print_placement)" if spins else "") if pp else ORIENT_DEFAULT
    dens = g("te_mass.density").get(mat.replace("-", "_"))
    vols = [i.get("volume_mm3") for i in inst if i.get("volume_mm3")]
    mass = (sum(vols) / len(vols)) * dens / 1e6 if vols and dens else None
    return {"pid": pid, "qty": len(inst), "material": mat, "inst": inst, "rec": rec, "env": env_, "orient": orient, "mass": mass,
            "fits_rec": all(v.get("fits") for v in pp.values()) if pp else None}


# ------------------------------------------------------------------ tables
class Ids:
    def __init__(self, pre):
        self.pre, self.n = pre, 0

    def __call__(self):
        self.n += 1
        return f"{self.pre}-{self.n:02d}"


def build(recs, tp, sean_pt, dry):
    sean = sean_bought()
    rows = {pid: part(pid, recs) for pid in PARTS}
    fast = fasteners()
    if rows["te_fastener_heads"]["qty"] is None:
        rows["te_fastener_heads"]["qty"] = sum(f[3] for f in fast if f[0] == "te_fast")
    T = {}
    bom_id = {}
    tb = Ids("TB")
    hdr = ["Id", "Cache part", "Item", "Qty", "Spares", "Route", "Stock", "Material", "Basis", "Note"]

    # ---- bom
    built_rows, bought_rows, proxy_rows, fast_rows, stock_rows = [], [], [], [], []
    for pid in PARTS:
        r = rows[pid]
        if pid in ("te_motor_envelope", "te_fastener_heads"):
            st, note = stock_state(pid, r["qty"], sean)
            i = tb()
            proxy_rows.append([i, pid, r["item"], r["qty"], 0, "on hand" if st == "on hand" else "buy", st, r["material"], r["basis"], note])
        elif r["make"] in ("print", "cut"):
            i = tb()
            note = f"{r['material']} print" if r["make"] == "print" else f"cut from {r['stock']}"
            built_rows.append([i, pid, r["item"], r["qty"], 0, r["make"], "made", r["material"], r["basis"], note])
        else:
            st, note = stock_state(pid, r["qty"], sean)
            sp = g("te_race.spares") if pid == "te_race_ball" else (2 if pid == "te_bushing" else G.spares(r["qty"]))
            i = tb()
            bought_rows.append([i, pid, f"{r['item']} ({r['stock']})" if r["stock"] else r["item"], r["qty"], sp, "buy" if st != "on hand" else "on hand",
                                st, r["material"], r["basis"], note])
        bom_id.setdefault(pid, []).append(i)
    for cp, item, std, q, use, key in fast:
        i = tb()
        st = "to buy" if cp != "te_fast" else "on hand"
        fast_rows.append([i, cp, f"{item} {std}", q, G.spares(q), "buy" if st == "to buy" else "on hand", st, "steel", key,
                          use + ("; buy-list walk at 12.6.8" if st == "to buy" else "; DN 32 (h)")])
        bom_id.setdefault(cp, []).append(i)
        bom_id.setdefault(f"fast:{key}", []).append(i)      # per-step hardware (W2-1): a step names the fastener rows it uses by params key
    # stock for the cut parts (cache part stock:<pid> keeps these rows out of the per-part qty sums)
    kerf = 3.0
    for pid, cut_key in (("te_stub_shaft", "te_pinion.shaft_l"), ("te_rod", "te_rod.length"), ("te_ptfe_washer", None), ("te_retainer_in", None)):
        r = rows[pid]
        if r["make"] != "cut":
            continue
        if cut_key:
            L = g(cut_key)
            need = r["qty"] * (L + kerf)
            size = f"{need:.0f} mm ({r['qty']} x ({L:.2f} + kerf {kerf:.0f}), kerf ASSUMED)"
        elif pid == "te_ptfe_washer":
            size = "sheet 2.0 and 1.0 (1.0 sheet thickness not on file, te_sun.thrust_washer_upper), discs: " + "; ".join(ptfe_discs(r["rec"]))
        else:
            od, t, hole = g("te_psru.retainer_in")
            size = f"plate {t:g}, {r['qty']} discs D{od:g}, centre hole D{hole:g} (te_psru.retainer_in; {r['rec'].get('purchase', 'buy if none on hand')})"
        st, note = stock_state(pid, 1, sean)
        i = tb()
        stock_rows.append([i, f"stock:{pid}", r["stock"], 1, 0, "buy" if st == "to buy" else "on hand", st, r["material"], "DECLARED", size + "; " + note])
        bom_id.setdefault(f"stock:{pid}", []).append(i)
    alloc = RC.allocation()
    onh = RC.on_hand()
    lead = ("# Bill of materials, top end (Step 12.6.7)\n\nCounts: built and bought parts from parts_cache/topend records (Basis record, MEASURED); "
            "fasteners and pins from params.yaml te_ keys (DERIVED). Qty is the build count; spares are separate (te_race.spares 8, bushings 2, fasteners 10 % "
            "over 6 per Sean's rule, ASSUMED). Stock column: on hand, Sean-allocated or to buy. Nothing is ordered here; the buy-list walk with the human is at 12.6.8.\n\n"
            f"Sean's stock allocation (bom_stock_allocation.md): the top end draws 0 of the {sum(k * v for k, v in onh.items())} mm of 30-6060 on hand; his "
            f"{len(alloc)} allocated members ({', '.join(a['member'] + ' ' + a['cut_mm'] for a in alloc)}) are untouched. Sean's on-hand bought rows are subtracted "
            "from a shared pool before a top-end line is marked on hand (NEMA 17: DN 45).\n")
    if dry:
        lead += f"\nDry run: {sum(1 for r in rows.values() if r['basis'] == 'plan')} of {len(PARTS)} parts from the Detail 12.6 part list (Basis plan).\n"
    txt = lead
    for head, body in (("Built parts", built_rows), ("Bought parts", bought_rows), ("Proxies", proxy_rows), ("Fasteners and pins", fast_rows), ("Stock", stock_rows)):
        txt += f"\n## {head}\n\n" + G.table(hdr, body)
    buy = [r for r in bought_rows + fast_rows + stock_rows + proxy_rows if r[6] != "on hand"]
    txt += f"\nTo buy: {len(buy)} lines ({', '.join(r[1] for r in buy)}). On hand: {sum(1 for r in bought_rows + fast_rows + stock_rows + proxy_rows if r[6] == 'on hand')} lines.\n"
    T["bom.md"] = txt

    # ---- print list
    tp_id = Ids("TP")
    prow, total = [], 0.0
    pt_parts = {}
    for pid in PARTS:
        r = rows[pid]
        if r["make"] != "print":
            continue
        h, basis = print_hours(r, sean_pt, tp)
        e = env(r)
        rnd = r["rec"].get("print_round")
        lim = 360.0 if rnd else 300.0
        fits = "" if e is None else ("yes" if e[0] <= lim else f"NO: {e[0]:.1f} > {lim:.0f}")
        mass = r["rec"].get("mass_kg")
        hh = round(h, 2) if h is not None else 0.0
        total += hh * r["qty"]
        pt_parts[pid] = {"qty": r["qty"], "hours_each": hh, "hours": round(hh * r["qty"], 2), "material": r["material"], "basis": basis}
        prow.append([tp_id(), pid, r["qty"], f"{hh:.2f}", f"{hh * r['qty']:.2f}", r["material"], "" if r["material"] == g("te_mass.print_material")["default"] else REASON.get(r["material"], "by route (Detail 12.6)"),
                     orientation(pid, r["rec"]), support(pid, orientation(pid, r["rec"])), "round" if rnd else ("" if rnd is None else "no"),
                     " x ".join(f"{x:.1f}" for x in e) if e else "", fits, f"{mass:.3f}" if isinstance(mass, (int, float)) else "", basis, ""])
    te_total = round(total, 2)
    # top tie ring (Quinn's, ruling 22): second table, counted in TOTAL (orchestrator ruling D1, 12.6.7); rows from parts_cache/step8 as they stand
    trow, tr_total, tr_parts = [], 0.0, {}
    for pid, rec in top_ring_records().items():
        r = top_ring_row(pid, rec)
        h, basis = print_hours(r, sean_pt, None)
        hh = round(h, 2) if h is not None else 0.0
        tr_total += hh * r["qty"]
        e = r["env"]
        fits = "" if e is None else ("yes" if e[0] <= 300.0 and r["fits_rec"] is not False else f"NO: {e[0]:.1f} > 300")
        tr_parts[pid] = {"qty": r["qty"], "hours_each": hh, "hours": round(hh * r["qty"], 2), "material": r["material"], "basis": basis, "group": "top_ring"}
        trow.append([tp_id(), pid, r["qty"], f"{hh:.2f}", f"{hh * r['qty']:.2f}", r["material"],
                     "" if r["material"] == g("te_mass.print_material")["default"] else REASON.get(r["material"], "by route (ruling 22)"), r["orient"], support(pid, ""), "no",
                     " x ".join(f"{x:.1f}" for x in e) if e else "", fits, f"{r['mass']:.3f}" if r["mass"] is not None else "", basis, ""])
    tr_total = round(tr_total, 2)
    total = round(te_total + tr_total, 2)
    sean_h = sean_pt["total_machine_h"]
    ratio = sean_pt["extruded_total_cm3"] / sean_pt["solid_total_cm3"]
    txt = ("# Print list, top end (Step 12.6.7)\n\nSource: parts_cache/topend records (volume and bbox MEASURED; mass = solid-model volume x density, DERIVED: "
           "a print at 15 or 25 % infill weighs less, so weigh against the slicer's estimate). Hours each = (V x f + brim "
           f"{PP.BRIM_CM3:.0f} cm3) / {PP.RATE:.0f} cm3/h per instance, Sean's print_plan rule and rate (ASSUMED): f from the shell (walls x {PP.LINE_W} mm "
           f"over the area; PLA 3 walls 15 % infill, CF-PC 4 walls 25 %, ASSUMED) when the area is recorded, else Sean's plan ratio {ratio:.3f} "
           "(results/step8_print_time.json extruded / solid, DERIVED). The slicer sets the real hours; the Real hours column is for them. "
           "Material per the 12.6.6a ruling A (te_mass.print_material): CF-PC on every gear, the 3 support boxes and te_psru_housing; every other print PLA. Fit: round parts to 360, others to 300 (DN 32).\n\n## Printed parts\n\n")
    cols = ["Id", "Cache part", "Qty", "Hours", "Hours total", "Material", "Reason", "Orientation", "Support", "Round", "Envelope", "Fits",
            "Solid-model mass kg each (DERIVED; printed mass follows slicer infill)", "Hours basis", "Real hours"]
    txt += G.table(cols, prow)
    txt += (f"\nTop end subtotal {te_total:.2f} h.\n\n## Top tie ring\n\nQuinn's top tie ring (ruling 22; build_parts/pd_top_ring.py), records in "
            "parts_cache/step8 read as they stand at generation: 3 tower pieces and 3 bridge pieces, printed on Quinn's side, integrated into Sean's jig "
            "assembly by Sean. Same hours rule; envelope and bed face from the record print_placement (plate top on the bed, part flipped); mass = volume x "
            f"te_mass.density (DERIVED). Counted in TOTAL (12.6.7 ruling D1).\n\n")
    txt += G.table(cols, trow) if trow else "No top ring record in parts_cache/step8 at generation.\n"
    txt += f"\nTop tie ring subtotal {tr_total:.2f} h.\n\n## Total\n\n"
    txt += G.table(["Id", "Cache part", "Qty", "Hours", "Hours total", "Note"],
                   [["TOTAL", "", "", f"{total:.2f}", f"{total:.2f}", f"top end {te_total:.2f} h + top tie ring {tr_total:.2f} h"]])
    txt += (f"\nSean's jig {sean_h:.1f} h (results/step8_print_time.json) plus the top end and top tie ring {total:.1f} h: {sean_h + total:.1f} h on the one "
            f"printer. Sean's release cap is {RC.HOURS_CAP:g} h for his jig alone (release/release_check.py HOURS_CAP); his {sean_h:.1f} h is "
            f"{'under' if sean_h <= RC.HOURS_CAP else 'over'} it; the top-end and top tie ring hours are outside its scope.\n")
    T["print_list.md"] = txt
    pt = {"rate_cm3_per_h": PP.RATE, "line_w_mm": PP.LINE_W, "brim_cm3": PP.BRIM_CM3, "fallback_ratio": round(ratio, 4), "parts": {**pt_parts, **tr_parts},
          "topend_h": te_total, "top_ring_h": tr_total, "total_h": total, "sean_total_h": sean_h, "combined_h": round(sean_h + total, 2)}

    # ---- cut list
    tc = Ids("TC")
    crow = []
    for pid in PARTS:
        r = rows[pid]
        if r["make"] != "cut":
            continue
        if pid == "te_stub_shaft":
            cut, tool, note = f"{g('te_pinion.shaft_l'):.2f}", "hacksaw (D12) / abrasive disc (hardened D8), file the ends square", "drill D12: D3 cross hole through the pinion hub at assembly (drilling_templates.md); iris D8: flat 0.67 ground over r 137.72 to 168.83, no hole"
        elif pid == "te_rod":
            cut, tool, note = f"{g('te_rod.length'):.2f}", "hacksaw, file the ends square", "D3 cross hole at 12.00 from the top end (drilling_templates.md)"
        elif pid == "te_ptfe_washer":
            cut, tool, note = "discs", "knife or circle cutter", "; ".join(ptfe_discs(r["rec"]))
        else:
            od, t, hole = g("te_psru.retainer_in")
            cut, tool, note = f"disc D{od:g}", "hacksaw and file round, or hole saw; drill press", f"centre hole D{hole:g} drilled after cutting (te_psru.retainer_in)"
        crow.append([tc(), pid, r["stock"], cut, r["qty"], r["material"], CUT_REASON.get(pid) or REASON.get(r["material"].split()[0] if r["material"] else "", "by route (Detail 12.6)"),
                     tool, ", ".join(bom_id.get(f"stock:{pid}", [])), note])
    txt = ("# Cut list, top end (Step 12.6.7)\n\nEvery saw or knife cut on top-end parts. Kerf 3 mm (ASSUMED, Sean's value). Printed parts are net shape "
           "(Detail 12.6); no top-end part is machined.\n\n## Cuts\n\n")
    txt += G.table(["Id", "Cache part", "Stock", "Cut mm", "Qty", "Material", "Reason", "Tool", "Stock row", "Note"], crow)
    use = ("Mark the cut line with the 1 m scale. Slide the jig over the tube end, lead-in (chamfered) end first, screws loose. Set the flat reference "
           "face (the bed-down face) on the line, tighten both M5. Saw along the reference face, blade flat on it. File the end square to the face.")
    txt += ("\n## Saw cut jigs\n\nPrinted PLA squaring collars (build_parts/pd_cut_jig.py, Step 12.8): perpendicularity only, no stops; the cut length "
            "is marked by layout. Print reference face down, no supports.\n\n")
    txt += G.table(["Id", "Part", "Jig", "Use"], [
        ["TJ-01", "outer_barrel", "OUTER CUT JIG (repo-root `OUTER CUT JIG.step`): bore D152.7 on the 6.000 in tube, 2 x ISO 4762 M5 x 35 + ISO 4032 nuts", use],
        ["TJ-02", "inner_barrel", "INNER CUT JIG (repo-root `INNER CUT JIG.step`): bore D140.0 on the 5.500 in tube, 2 x ISO 4762 M5 x 35 + ISO 4032 nuts",
         "Same, on the 5.500 in tube."]])
    T["cut_list.md"] = txt

    # ---- drilling templates
    td = Ids("TD")
    hd = g("ring.support_box_hole_d")
    hs = [(list(h), "existing") for h in g("ring.support_box_holes")]
    new = [(list(h), f"Sean's ring: new hole ({k})") for k, v in (P.get("te_box") or {}).items() if k.startswith("ring_holes_") and common.is_leaf(v)
           for h in v["value"]]
    lobes = ", ".join(f"{a:.0f}" for a in g("te_join.lobes"))
    drow = [[td(), "drill_ring", f"{h[0]:g}", f"{h[1]:g}", f"{hd:g}", f, lobes, "Sean's drill_ring hole, drilled by Sean (ring.support_box_holes); the box pad lands on it"
             if f == "existing" else "drill to the drilling template; send to Sean"] for h, f in hs + new]
    probe = (tp or {}).get("parts", {})

    def probed_d(pid, nominal):
        ds = sorted({d for ie in (probe.get(pid) or {}).get("instances", {}).values() for d in ie.get("hole_d", [])})
        near = [d for d in ds if any(abs(d - n) <= 0.5 for n in nominal)]
        return (min(near, key=lambda d: min(abs(d - n) for n in nominal)), "MEASURED") if near else (nominal[0], "DECLARED (probe absent)")
    hand = []
    d, tag = probed_d("te_rod", [g("te_rod.cross_pin_d")])
    hand.append([td(), "te_rod", "cross hole", f"{d:g}", 1, f"{g('te_rod.top_z') - g('te_rod.cross_pin_z'):.2f} from the top end, across two flats",
                 "drill press, V block", f"te_rod.cross_pin_z; {tag}"])
    d, tag = probed_d("te_stub_shaft", [g("te_pinion.cross_pin_d")])
    hand.append([td(), "te_stub_shaft", "cross hole (drill set D12 only)", f"{d:g}", g("te_join.lobes").__len__(),
                 f"{g('te_pinion.cross_pin_r') - g('te_pinion.shaft_r')[0]:.2f} from the inner (toe) end; through the printed pinion hub hole as the guide",
                 "hand drill through the pinion hub, shaft in the hub", f"te_pinion.cross_pin_r; {tag}"])
    tap_d, tap_l = g("te_psru.pin_in_tap")
    d, tag = probed_d("te_planet_pin_in", [3.3, tap_d])
    hand.append([td(), "te_planet_pin_in", f"tap drill, tap M{tap_d:.0f} x {tap_l:.0f}", f"{d:g}", rows["te_planet_pin_in"]["qty"], "lower end, on the axis",
                 "drill press, pin in a V block; hand tap", f"te_psru.pin_in_tap; {tag}"])
    c1, ss = g("te_backcap.c1"), g("te_psru.spigot_screw")
    hand.append([td(), "outer_barrel", "C1 screw clearance hole, radial through the wall", f"{C1_TUBE_HOLE_D:g}", c1["n"],
                 f"z_F {g('te_backcap.tube_end_z') - c1['below_end']:.2f} ({c1['below_end']:g} below the tube end), theta {c1['theta0']:g} + {360 / c1['n']:g}n",
                 f"D4.2 pilot through {DRILL_GUIDE}, opened to D{C1_TUBE_HOLE_D:g}", "te_backcap.c1, te_backcap.tube_end_z; barrel is an R14 part"])
    hand.append([td(), "inner_barrel", "C2 screw clearance hole, radial through the wall", f"{C2_TUBE_HOLE_D:g}", ss["n"],
                 f"z_F {ss['z']:g} ({g('te_barrel.in')['z'][1] - ss['z']:.1f} below the barrel top z_F {g('te_barrel.in')['z'][1]:g}; "
                 f"end ligament {g('te_barrel.in')['z'][1] - ss['z'] - C2_TUBE_HOLE_D / 2:.1f}), theta {ss['theta0']:g} + {360 / ss['n']:g}n",
                 f"D4.2 pilot through {INNER_DRILL_GUIDE.format(below=g('te_barrel.in')['z'][1] - ss['z'])}, opened to D{C2_TUBE_HOLE_D:g}",
                 "te_psru.spigot_screw, te_barrel.in, te_barrel.in_holes; barrel is an R14 part"])
    newtxt = (f"{len(new)} new ring holes: listed above and marked for Sean's ring." if new else
              "The 12.6.2 box bolt choice (F2 option (ii), te_box.pad_r_out 262) uses Sean's four existing holes per lobe. No new hole goes in Sean's drill_ring "
              "and his drill_ring is not edited.")
    txt = ("# Drilling templates, top end (Step 12.6.7)\n\nRing holes are in the lobe frame: R from the jig axis, T tangential from the lobe radial, the same "
           f"pattern at each lobe. {newtxt} Printed parts carry their holes as printed (net shape). Hand-drilled holes in top-end parts are listed below; "
           "D is the probed hole diameter (results/probes/topend.json) when present.\n\n## Ring holes\n\n")
    txt += G.table(["Id", "Cache part", "R", "T", "D", "For", "Lobes", "Note"], drow)
    txt += "\n## Hand-drilled holes\n\n" + G.table(["Id", "Cache part", "Feature", "D", "Qty", "Position", "Method", "Source"], hand)
    T["drilling_templates.md"] = txt

    # ---- assembly order
    def bom(*pids):
        return ", ".join(i for p in pids for i in bom_id.get(p, []))
    A = [
        # bench: back-cap stack, cup upright (aft end z_F 0 up), loaded from the open top (12.6.6a layout B2 loading order 1 to 8)
        ("Outer barrel (R14 part, PTFE sleeve bonded in, C1 holes drilled: drilling_templates.md) into the back cap skirt bore D152.6, tube end on the "
         "lip at z_F -138.0; 12 M6 x 16 button heads (C1) through the barrel holes into the skirt threads.", "te_backcap outer_barrel te_fast",
         ("te_backcap", "fast:te_backcap.c1"), 20),
        ("Inner barrel (R14 part, C2 holes drilled) into the outer barrel's PTFE sleeve.", "inner_barrel", (), 5),
        ("Bottom PTFE washer on the back cap floor.", "te_ptfe_washer", ("te_ptfe_washer",), 3),
        ("Output stage on the bench: 3 output pins D20 into the output spider pockets; washers, 3 output planets, washers; 3 M5 nuts into the post pockets; "
         f"carrier top ring on the pin tops and posts, 3 M5 x {g('te_fast.carrier_screw_l'):.0f} countersunk, heads flush. DIN 985 M5 nut into the sun waist side pocket; "
         "sun shaft (both suns, one part) lowered through the carrier ring bore, its male 90 deg cone on the spider's female seat (no lower bushing: the cone is "
         f"the lower bearing, te_sun.envelope), planets meshed; tie washer and M{g('te_sun.tie_screw')[0]:.0f} x {g('te_sun.tie_screw')[1]:.0f} up through the "
         "spider counterbore and throat into the nut, snug (the nylon insert holds it).",
         "te_spider_out te_planet_pin_out te_thrust_washer te_planet_out te_carrier_out_top te_sun_shaft te_fast",
         ("te_spider_out", "te_planet_pin_out", "te_thrust_washer", "te_planet_out", "te_carrier_out_top", "te_sun_shaft", "fast:te_fast.carrier_screw_l",
          "fast:te_psru.carrier_nut_pocket", "fast:te_sun.tie_screw", "fast:te_sun.tie_nut", "stock:te_ptfe_washer"), 30),
        ("Output stage down the cup onto the bottom PTFE washer, spigot into the inner barrel; turn the barrel to line up the 6 holes; 6 M6 x 12 button "
         "heads (C2) through the 6 floor access ports and the barrel holes into the spigot threads.", "te_spider_out inner_barrel te_fast",
         ("te_spider_out", "fast:te_psru.spigot_screw"), 20),
        ("PSRU housing down the cup over the output stage, output ring twisted onto the output planets (turning the housing rotates the planets through the "
         "mesh) until its 6 threads face the 6 cup-wall counterbores, then seated on the floor (z_F -116.5); "
         "6 M6 x 16 button heads through the cup wall counterbores into the housing threads.", "te_psru_housing te_fast", ("te_psru_housing", "fast:te_psru.housing_screw"), 20),
        ("Input stage on the bench: upper sun bushing (25 x 30 x 7) into the input spider counterbore; 5 input pins pressed into the spider underside (tapped ends down); "
         "thrust washers, 5 input planets, washers, 5 retainers, 5 M4 x 10.", "te_spider_in te_sun_bushing_upper te_planet_pin_in te_thrust_washer te_planet_in "
         "te_retainer_in te_fast", ("te_spider_in", "te_sun_bushing_upper", "te_planet_pin_in", "te_thrust_washer", "te_planet_in", "te_retainer_in", "fast:te_fast.retainer_in_screw_l"), 30),
        ("Sun upper PTFE washer (D40 x D25.5 x 1.0) on the input sun hub top; input stage down into the housing, planets twisted into the input ring and onto the "
         "input sun, upper bushing over the sun top journal D25. No shim, no float measurement (the sun sits on its cone seat, DN 32 (g)).",
         "te_spider_in te_ptfe_washer", ("te_spider_in", "te_ptfe_washer"), 15),
        ("Aft PTFE washer on the input spider, centred on the D20.5 rod bore.", "te_ptfe_washer", ("te_ptfe_washer",), 3),
        ("Drill flange lid plug into the cup bore, skirt over the cup OD; turn the flange until the 12 skirt spot faces line up with the 12 cup-wall threads; "
         "12 M6 x 16 button heads through the skirt spot faces into the cup wall threads.",
         "te_drill_flange te_fast", ("te_drill_flange", "fast:te_flange.joint"), 20),
        # onto the ring (Detail 12.6.7 order)
        ("Bushings: 2 flanged bronze per tube pressed into each box tube, 4 per box.", "te_bushing te_support_box", ("te_bushing",), 15),
        ("Support boxes onto the three lobes: 4 M6 nuts into each pad's pockets, 4 M6 x 25 from under the lobe through Sean's existing holes; snug.",
         "te_support_box te_fastener_heads te_fast", ("te_support_box", "te_fastener_heads", "fast:te_fast.box_bolt_l", "fast:ring.support_box_holes"), 30),
        ("Drill pinions and shafts: each stub shaft through the lower tube from the inner end, drill pinion on the toe end, D3 hole drilled through the hub "
         "into the shaft (drilling_templates.md), D3 x 28 cross pin pressed.", "te_pinion_drill te_stub_shaft te_pinion.cross_pin",
         ("te_pinion_drill", "te_stub_shaft", "te_pinion.cross_pin"), 40),
        ("74 balls into the lower V groove of the drill flange; iris bevel set on the balls, upper V groove down.", "te_race_ball te_iris_bevel",
         ("te_race_ball", "te_iris_bevel"), 20),
        (f"Back cap stack, flange, race and iris bevel lowered as one group through the ring bore D{RING_BORE_D:g} until the drill bevel meshes the 3 drill "
         f"pinions. Drop clearance: the largest radius below the bevel is the flange skirt button heads, r {DROP_R:.1f} (te_flange.joint bear_r "
         f"{g('te_flange.joint')['bear_r']:g} + ISO 7380 M6 k {ISO7380_M6_K:g}), in the bore r {RING_BORE_D / 2:g}: {RING_BORE_D / 2 - DROP_R:.1f} mm radial. "
         "Keep the group on axis; lower it level.", "te_drill_flange te_iris_bevel te_backcap", ("te_drill_flange", "te_iris_bevel", "te_backcap"), 20),
        ("Iris pinions radially: each D8 hardened stub through the upper tube (8 x 10 x 12 bushings), iris pinion D bore onto the ground flat at the toe end until "
         "the bore step meets the flat end; no cross pin (hardened rod, Quinn 2026-12-13); pinion meshed with the iris bevel.", "te_pinion_iris te_stub_shaft",
         ("te_pinion_iris", "te_stub_shaft"), 40),
        ("Rod pinned in the iris flange hub with the D3 x 28 cross pin; 6 dowels D4 x 12 into the iris bevel ledge; rod dropped through the D20.5 bores into the "
         "sun-shaft hex socket; iris flange onto the ledge on its 6 dowels.", "te_rod te_cross_pin te_dowel_iris_flange te_iris_flange",
         ("te_rod", "te_cross_pin", "te_dowel_iris_flange", "te_iris_flange"), 20),
        ("Flexible couplings on the stub shaft outer ends: 12-to-6 on the drill shafts, 5-to-8 on the iris shafts; clamp the iris coupler on the stub (it locates the D8 stub axially).", "te_jaw_coupling", ("te_jaw_coupling",), 15),
        ("Motors: NEMA 23 on the lower mounts (pilot in the D38.1 bore, 4 M5 x 20 with nuts), NEMA 17 on the upper mounts (4 M3 x 10), leads to +z_F; coupling "
         "couplings clamped on the motor shafts.", "te_motor_envelope te_jaw_coupling te_fast", ("te_motor_envelope", "fast:te_psru.carrier_nut_pocket", "fast:te_fast.n23_screw", "fast:te_fast.n17_screw"), 40),
    ]
    ta = Ids("TA")
    arow = [[ta(), cp, k + 1, op, bom(*b), mins] for k, (op, cp, b, mins) in enumerate(A)]
    txt = ("# Assembly order, top end (Step 12.6.7)\n\nBack-cap stack on the bench first, cup upright and loaded from the open top (12.6.6a layout B2 loading "
           "order: barrels, floor washer, output stage, PSRU housing, input stage, aft washer, flange lid; the sun seats on the output spider cone, DN 32 (g)); then "
           "onto Sean's drill ring per Detail 12.6.7: boxes, drill pinions and shafts; stack, flange, race and iris bevel lowered as one (through bore D260); "
           "iris pinions radially; rod and iris flange on its 6 dowels; couplings and motors. Minutes ASSUMED.\n\n## Steps\n\n")
    txt += G.table(["Id", "Cache part", "Step", "Operation", "Bom rows", "Min"], arow)
    txt += ("\n## Pinch-point operating rule\n\nThe three drill and three iris meshes between the support boxes are unguarded and have no interlock (12.3 placeholder, "
            "SE 5). Rule: unplug the motor supply before a hand goes into a box sector, onto a bevel or onto a pinion. With the supply connected, hands stay out of "
            "the mesh band at every lobe (r 137 to 178, z_F -11 to 39). Turn the bevels by hand only with the supply unplugged.\n"
            "\n## Overnight park rule\n\nPark the drill on a wood block overnight and whenever the jig is left standing, so the printed parts do not carry the "
            "drill weight for hours (PLA creep; 12.6.6a material ruling A, Quinn 2026-12-11).\n")
    T["assembly_order.md"] = txt

    # ---- basement hours
    to = Ids("TO")
    rate = dict(G.RATES)
    n_jobs = sum(r[2] for r in prow + trow)
    ops = [("saw", "te_stub_shaft", "cut 93.11 from ground D12 rod, file ends", rows["te_stub_shaft"]["qty"], 4 + 3),
           ("saw", "te_rod", "cut 81.24 from 16 A/F hex, file ends", 1, 4 + 3),
           ("knife", "te_ptfe_washer", "cut discs from PTFE sheet, 3 washers plus the tie washer (5 min each, ASSUMED)", rows["te_ptfe_washer"]["qty"] + 1, 5),
           ("saw", "te_retainer_in", "cut D22 disc from 2 mm steel plate, file round (ASSUMED 10 min)", rows["te_retainer_in"]["qty"], 10),
           ("drill", "te_retainer_in", "D4.5 centre hole", rows["te_retainer_in"]["qty"], 2),
           ("drill", "te_rod", "D3 cross hole", 1, 2),
           ("drill", "te_planet_pin_in", "tap drill 3.3, 10 deep", rows["te_planet_pin_in"]["qty"], 2),
           ("tap", "te_planet_pin_in", "hand tap M4 x 10", rows["te_planet_pin_in"]["qty"], 3),
           ("drill", "te_stub_shaft", "D3 cross hole through the pinion hub at assembly", rows["te_stub_shaft"]["qty"], 2),
           ("drill", "outer_barrel", f"C1 hole: D4.2 pilot through {DRILL_GUIDE}, opened to D{C1_TUBE_HOLE_D:g}", g("te_backcap.c1")["n"], 2 + 2),
           ("drill", "inner_barrel", f"C2 hole: D4.2 pilot through the inner barrel drill guide (`INNER DRILL GUIDE.step`), opened to D{C2_TUBE_HOLE_D:g}", g("te_psru.spigot_screw")["n"], 2 + 2),
           ("print", "print_list.md", "print set-up and removal, one job per printed instance (top end and top tie ring)", n_jobs, 20)]
    orow = [[to(), cp, proc, op, q, m, q * m, "parts"] for proc, cp, op, q, m in ops]
    orow += [[to(), r[1], "assembly", f"step {r[2]}", 1, r[5], r[5], "assembly"] for r in arow]
    tot = sum(r[6] for r in orow)
    rates = [[f"RT-{n + 1:02d}", "", k, v] for n, (k, v) in enumerate((k, v) for k, v in G.RATES if any(s in k for s in ("hacksaw cut, small", "drill press hole up to D9", "hand tap", "deburr", "print set-up", "assembly")))]
    txt = ("# Basement hours, top end (Step 12.6.7)\n\nEvery top-end operation with minutes. Rates are Sean's (release/basement_hours.md, ASSUMED); counts are "
           "DERIVED from the cut list, the drilling templates and the assembly order. Printer machine hours are in print_list.md, not here.\n\n## Rates\n\n")
    txt += G.table(["Id", "Cache part", "Operation", "Rate (ASSUMED)"], rates)
    txt += "\n## Operations\n\n" + G.table(["Id", "Cache part", "Process", "Operation", "Qty", "Min each", "Total min", "Phase"], orow)
    txt += f"\nTop-end basement total {tot} min ({tot / 60:.1f} h).\n"
    T["basement_hours.md"] = txt

    # ---- renders index
    pngs = (sorted(RENDERS.glob("*.png")) + sorted((RENDERS / "12.6.6a").glob("*.png"))) if RENDERS.is_dir() else []
    tr = Ids("TR")
    rrow = [[tr(), next((p for p in sorted(PARTS, key=len, reverse=True) if p in f.stem), "assembly"), f.relative_to(ROOT).as_posix()] for f in pngs]
    trp = sorted((ROOT / "output" / "step8" / "renders").glob("top_ring_*.png"))
    rrow += [[tr(), next((p for p in ("top_ring_tower", "top_ring_bridge") if f.stem.startswith(p)), "assembly"), f.relative_to(ROOT).as_posix()] for f in trp]
    txt = ("# Renders, top end (Step 12.6.7)\n\nImages in output/topend/renders/ (12.6.4 builds) and output/topend/renders/12.6.6a/ (12.6.6a rebuilds and "
           "the joined model), then the top tie ring renders in output/step8/renders/top_ring_*.png (pieces and the ring on the towers). Renders of retired "
           "and superseded parts are in output/topend/renders/superseded/ and are not listed.\n")
    txt += ("\n## Renders\n\n" + G.table(["Id", "Cache part", "File"], rrow)) if rrow else "\nNo images in output/topend/renders/ at generation.\n"
    T["renders.md"] = txt
    return T, pt, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    recs = records()
    missing = [p for p in PARTS if p not in recs]
    if missing and not a.dry_run:
        print("GEN_TOPEND_FAIL missing records:", ", ".join(missing))
        sys.exit(1)
    out = ROOT / "release" / "topend" / ("_dryrun" if a.dry_run else "")
    out.mkdir(parents=True, exist_ok=True)
    T, pt, rows = build(recs, load(TPROBE), load(SEAN_PT), a.dry_run)
    for name, txt in T.items():
        (out / name).write_text(txt, encoding="utf-8")
    ptp = out / "print_time.json" if a.dry_run else ROOT / "results" / "topend" / "print_time.json"
    ptp.parent.mkdir(parents=True, exist_ok=True)
    ptp.write_text(json.dumps(pt, indent=1), encoding="utf-8")
    heads = {n: {h: len(r) for h, r in (RC.read_tables(out / n) or {}).items()} for n in T}
    print("GEN_TOPEND_OK", out.relative_to(ROOT).as_posix(), f"records {len(recs)} of {len(PARTS)}", f"top end {pt['topend_h']:.2f} h, top ring {pt['top_ring_h']:.2f} h, total {pt['total_h']:.2f} h",
          json.dumps(heads))


if __name__ == "__main__":
    main()
