"""Jig release tables (Detail 12.7 lane 9, 2026-12-13). Writes release/{bom,cut_list,print_list,drilling_templates,weld_list,assembly_order,basement_hours}.md
and the root bom_purchased.md, bom_stock_allocation.md and report_assumptions.md from the build of record.
    python release/gen_release.py
Inputs (read only): parts_cache/step8/*.json (parts, counts, volumes, make text), parts_cache/topend/{te_barrel_*,te_bushing,te_sun_bushing_upper,te_jaw_coupling}.json
(drill tubes, collar and the top-end bought items that are on Quinn's buy list), params.yaml (jig2.*, base.*, saddle.*, te_barrel.*, link.*), results/step8_print_time.json
(hours-per-cm3 ratio only). No FreeCAD import. Pre-12.7 generator: git history.
Buy rule (Quinn 2026-12-13): fasteners and the on-hand items are BOM rows, never purchases. Tags: MEASURED (record), DERIVED (arithmetic on records or params),
DECLARED (standard, ruling or Quinn), ASSUMED (working value)."""
import json
import math
import pathlib
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
REL = ROOT / "release"
sys.path.insert(0, str(REL))
import release_check as RC  # noqa: E402

PARTS = RC.built_parts()
P = yaml.safe_load((ROOT / "params.yaml").read_text(encoding="utf-8"))
PT = json.loads((ROOT / "results" / "step8_print_time.json").read_text(encoding="utf-8"))
H_PER_CM3 = PT["total_machine_h"] / PT["solid_total_cm3"]       # machine h per solid cm3 of the 8.7 slicer-rate plan (DERIVED ratio, ASSUMED to carry over)


def G(dotted):
    v = P
    for k in dotted.split("."):
        v = v[k]
    return v["value"] if isinstance(v, dict) and "value" in v else v


def TE(stem):
    return json.loads((ROOT / "parts_cache" / "topend" / f"{stem}.json").read_text(encoding="utf-8"))


def n_of(stem):
    return len(PARTS[stem]["instances"]) if stem in PARTS else 0


def ids(stem):
    return [i["id"] for i in PARTS[stem]["instances"]]


def plate(stem):
    """Shop numbers of a 6061 plate from its record (12.7 lane 14, kept by the builder from the mid-thickness section): blank, jigsaw path, holes, concave corners."""
    c = PARTS[stem]["record"]["cut"]
    b = c["blank"]
    return dict(c, blank_txt=f"{b[0]:g} x {b[1]:g} x {b[2]:g}", env_txt=f"{c['envelope'][0]:.1f} x {c['envelope'][1]:.1f}",
                tpl=f"output/plates/{stem}_template (.pdf / .svg / .dxf, 1:1)")


PL_S, PL_D = plate("stabilizer_ring"), plate("drill_ring")


def table(head, rows):
    s = "| " + " | ".join(head) + " |\n|" + "|".join("---" for _ in head) + "|\n"
    for r in rows:
        s += "| " + " | ".join(str(c).replace("|", "/") for c in r) + " |\n"
    return s


# Shared with release/topend/gen_topend_release.py (one source): spares rule and shop rates (working values, ASSUMED).
SPARE = 0.10


def spares(q):
    return max(1, math.ceil(q * SPARE)) if q > 6 else 0


RATES = [
    ("hacksaw cut, small section (<= 40 x 12, rod, pipe, strip)", "4 min per cut"),
    ("hacksaw cut, medium (110 x 35, 90 x 35, 70 x 20, 60 x 60, 60 x 50, 40 x 15, 6061 bar)", "10 min per cut"),
    ("jigsaw in 6061: 12 mm", "5 min per 100 mm of cut"),
    ("jigsaw in 6061: 20 mm", "8 min per 100 mm of cut"),
    ("drill press hole up to D9", "2 min each including mark, clamp and chamfer"),
    ("drill press hole D10 to D29, or reamed", "4 min each"),
    ("hand tap M2.5 to M6 / M8", "3 / 4 min each"),
    ("deburr and file per part", "3 min"),
    ("layout (scribe, punch) per part type", "15 min first, 5 min each further piece"),
    ("heat-set insert", "1.5 min each"),
    ("print set-up and removal", "20 min per print job"),
    ("assembly", "per step, minutes in the Operations table"),
]


def write(path, text):
    pathlib.Path(path).write_text(text, encoding="utf-8")


def f1(x):
    return f"{x:.1f}"


def f2(x):
    return f"{x:.2f}"


# ------------------------------------------------------------------ geometry and counts from params and records
FOOT = G("jig2.frame.column_z")[0]                         # column foot z_S 81.05 (bar top)
COL_TOP = G("jig2.frame.column_z")[1]
COL_L = G("jig2.frame.column_length")
TOP_L = G("jig2.frame.top_bar_length")
TOP_SHIFT = G("jig2.frame.top_bar_shift")
GUS = G("jig2.frame.gusset_plate")                         # [t, hole D, station from bar end, round]
RAIL_PCS = G("jig2.frame.rail_pieces")                     # [200, 1200]
RAIL_Z = G("jig2.frame.rail_line_z")
RAIL_LOW_H = G("jig2.frame.rail_low_holes")
PITCH = G("jig2.frame.rail_hole_pitch")
UP_HOLES = [20.0 + PITCH * k for k in range(int((RAIL_PCS[1] - 40.0) // PITCH) + 1)]          # HGR15 1200: end 20, pitch 60 -> 20 holes (DECLARED catalogue)
LOW_FROM_FOOT = [round(RAIL_Z[0] - FOOT + h, 2) for h in RAIL_LOW_H]
UP_FROM_FOOT = [round(RAIL_Z[0] + RAIL_PCS[0] - FOOT + h, 2) for h in UP_HOLES]
STOP = G("jig2.stop.bolts")
SUP = G("jig2.drive.support_block")
GUI = G("jig2.drive.guide_block")
BRK_HOLES = [42.6, 82.3, 122.0]                            # Quinn's bracket hole stations from the inside corner, both legs (MEASURED, pd_frame_bracket.py docstring)
BRK_PER_LEG = 2 * len(BRK_HOLES)                           # 2 hole lines x 3
FRAME_BRK_Z = [round(COL_TOP - h, 2) for h in BRK_HOLES]   # z_S on the column side slots
N_FB, N_TJ, N_GU = n_of("frame_bracket"), n_of("t_joint"), n_of("top_gusset")
N_COL, N_TOP = n_of("column"), n_of("top_bar")
FOOT_BOLTS = 8                                             # per saddle, D6.6 / D12 counterbore, M6 x 22 (foot_saddle_engineer.md, DECLARED from Quinn's STEP)
FOOT_ROWS = {"ab": [75.0, 105.0], "c": [65.0, 100.0]}      # bolt rows +- from the column centre along the bar (same source)
N_FOOT = n_of("foot_saddle")                               # 3 feet + 3 inverted C at the column tops (Quinn 2026-12-13)
N_TOPC = sum(1 for i in ids("foot_saddle") if "top" in i)
N_FEET = N_FOOT - N_TOPC
PLY = G("base.plywood_bolts")
PLY_CROSS = sum(1 for x, y in PLY if y > 125.5)
SADDLE_BOLTS = G("saddle.bolts_per_half") * n_of("stand_saddle")
STAND_Y = G("jig2.stand.saddle")["bolt_y"]
N_RAIL_LOW = sum(1 for i in ids("rail") if "low" in i)
N_RAIL_UP = sum(1 for i in ids("rail") if "up" in i)
PCS_PER_BAR = int(RAIL_PCS[1] // (RAIL_PCS[0] + 40.0))     # 200 pieces with 40 scrap between them (keeps the hole pitch): 3 from one 1200 (record make text)
RAIL_BARS_CUT = math.ceil(N_RAIL_LOW / 3)
RAIL_BARS_USED = N_RAIL_UP + RAIL_BARS_CUT
RAIL_OWNED = 6                                             # HGR15 1200 on hand (Quinn, gameplan 12.7: 6 bought for stroke)
BLOCK_OWNED = 8                                            # HGH15CA on hand (2 kits x 4)
M4_RAIL = N_COL * (len(RAIL_LOW_H) + len(UP_HOLES))

# M6 roll-in T-nuts per face (each face has 2 slots; counts are per slot x 2)
TN = {
    "column +t face (screw side)": (len(STOP["z"]) + len(SUP["bolt_z"]) + len(GUI["bolt_z"]) + (len(BRK_HOLES) if N_FB else 0)) * 2,
    "column -t face": (len(STOP["z"]) + (len(BRK_HOLES) if N_FB else 0)) * 2,
    "top bar bottom face": (2 + (2 * len(BRK_HOLES) if N_FB else 0) + (FOOT_BOLTS // 2 if N_TOPC else 0)) * 2,   # top C saddle: 4 per slot line (t +-65 / +-100 from the column)
    "top bar top face": 2 * 2,
}
TN_FRAME = N_COL * (TN["column +t face (screw side)"] + TN["column -t face"]) + N_TOP * (TN["top bar bottom face"] + TN["top bar top face"])
TN_BASE = {"crossbar top face (foot saddles a, b)": 2 * FOOT_BOLTS, "crossbar -y face (T brackets)": N_TJ * BRK_PER_LEG,
           "crossbar bottom face (plywood)": PLY_CROSS, "stem top face (foot saddle c)": FOOT_BOLTS,
           "stem side faces (T brackets + stand saddles)": N_TJ * BRK_PER_LEG + SADDLE_BOLTS, "stem bottom face (plywood)": len(PLY) - PLY_CROSS}
TN_BASE_TOTAL = sum(TN_BASE.values())
assert TN_FRAME == N_FB * BRK_PER_LEG * 2 + N_TOPC * FOOT_BOLTS + N_GU * 4 + N_COL * (2 * len(STOP["z"]) * 2 + 2 * len(SUP["bolt_z"]) + 2 * len(GUI["bolt_z"])), "per-face T-nut split does not add up"
TN_ALL = TN_FRAME + TN_BASE_TOTAL
TN_PACK = 12
TN_PACKS = math.ceil(TN_ALL / TN_PACK)

# ------------------------------------------------------------------ part classes, names, BOM rows
NAME = {
    "cage_block": "rail block", "cage_bracket": "carriage bracket", "collet": "collet", "column": "column", "drill_ring": "drill ring", "foot_saddle": "foot saddle",
    "frame_bracket": "top corner bracket", "holder": "holder", "jackscrew": "lead screw", "lift_nut": "lead nut", "liftmotor": "lift motor + coupling",
    "link_pipe": "link pipe", "link_socket": "link socket", "motor_bracket": "motor bracket", "rail": "rail", "rail_stop": "rail stop", "saddle_bar": "saddle bar",
    "screw_support": "screw support", "stabilizer_ring": "stabilizer ring", "stand_receiver": "stand receiver", "stand_saddle": "stand saddle half",
    "t_crossbar": "crossbar", "t_joint": "base T bracket", "t_stem": "stem", "top_bar": "top bar", "top_guide": "top guide", "top_gusset": "top gusset",
    "vwheel": "V-wheel", "washer": "PTFE washer", "wingnut": "wingnut",
}
PRINT_MAT = {"printed": "PLA", "PLA": "PLA", "CF-PC": "CF-PC"}
DENS = {"PLA": G("printed_pla.density") / 1e6, "CF-PC": 1.2e-3}          # g/mm3 (PLA 1240 kg/m3 params; CF-PC 1.2 g/cm3 te_b1_common, DECLARED)


def klass(stem):
    m = PARTS[stem]
    if m.get("material") in PRINT_MAT:
        return "printed"
    if "30-6060" in str(m.get("make", "")):
        return "whole-8020"
    if stem in ("stabilizer_ring", "drill_ring"):
        return "plate-jigsaw"
    if stem == "washer":
        return "sheet"
    return "bought"


def real():
    return {k: m for k, m in PARTS.items() if m.get("material") != "none"}


STOCK_TXT = {
    "column": "30-6060 on hand, 1540 whole", "t_crossbar": "30-6060 on hand, 952 whole", "t_stem": "30-6060 on hand, 644 whole", "top_bar": "30-6060 on hand, 980 whole",
    "stabilizer_ring": f"marine-grade plywood 20, blank {PL_S['blank_txt']}", "drill_ring": f"6061-T6 plate 12, blank {PL_D['blank_txt']}", "washer": "PTFE sheet 1.3 (on hand)",
    "cage_block": "HIWIN HGH15CA (on hand)", "rail": "HIWIN HGR15 1200 (on hand)", "jackscrew": "ReliaBot RZ028-1000 Tr10x8 x 1000, plain (on hand)",
    "lift_nut": "RZ028 brass flange nut (on hand, with the screws)", "liftmotor": "StepperOnline 17HS19-2004S1 (on hand) + uxcell 5-to-10 coupling L25 x D19 (Quinn's cart)",
    "motor_bracket": "Anndason steel NEMA 17 L-bracket (bought)", "link_pipe": "3/4 in Sch 40 PVC (on hand), cut 722.0", "vwheel": "CR-10 S5 eccentric V-wheel kit (on hand)",
}
WHY = {
    "column": "n.a. (30-6060 stock on hand)", "t_crossbar": "n.a. (30-6060 stock on hand)", "t_stem": "n.a. (30-6060 stock on hand)", "top_bar": "n.a. (30-6060 stock on hand)",
    "stabilizer_ring": "carries both carriages, the three lead nuts and the V-wheels; 6061 plate, envelope over the bed",
    "drill_ring": "carries the top end on the link pipes; 6061 plate, envelope over the bed",
    "washer": "PTFE bearing face; cut from Quinn's sheet",
}


def bom_note(stem):
    m = PARTS[stem]
    k = klass(stem)
    if k == "printed":
        mat = PRINT_MAT[m["material"]]
        return f"{mat}; {f1(print_hours(stem))} h planned"
    if stem == "rail":
        return f"{N_RAIL_UP} upper 1200 whole + {N_RAIL_LOW} lower {RAIL_PCS[0]:g} cut from one 1200 (cut_list.md)"
    if stem == "liftmotor":
        return f"{n_of(stem) // 2} motors + {n_of(stem) // 2} couplings (record ids liftmotor_x, lift_coupling_x)"
    if k == "whole-8020":
        return "whole, no cut, no drilling"
    if k == "plate-jigsaw":
        b = m["instances"][0]["bbox"]
        c = plate(stem)
        return f"envelope {c['env_txt']} (MEASURED), blank {c['blank_txt']}; jigsaw to {c['tpl']}; holes in drilling_templates.md"
    if stem == "washer":
        return "cut OD 172.1 / ID 165.7 with tab notch from 1.3 sheet"
    return "on hand" if stem not in ("motor_bracket",) else "bought"


# ------------------------------------------------------------------ print list
def vol_cm3(stem):
    return sum(i["volume_mm3"] for i in PARTS[stem]["instances"]) / 1000.0


def print_hours(stem):
    return vol_cm3(stem) * H_PER_CM3


def mass_each(stem):
    m = PARTS[stem]
    if isinstance(m.get("mass_kg"), dict):
        v = list(m["mass_kg"].values())
        return sum(v) / len(v)
    return vol_cm3(stem) * 1000.0 * DENS[PRINT_MAT[m["material"]]] / 1000.0 / n_of(stem)


def print_box(stem):
    """smallest model-frame box over the instances (the most square-on instance), sorted largest first: an upper bound on the print envelope."""
    bbs = []
    for i in PARTS[stem]["instances"]:
        b = i["bbox"]
        bbs.append(sorted([b[3] - b[0], b[4] - b[1], b[5] - b[2]], reverse=True))
    return min(bbs, key=lambda d: d[0] * d[1] * d[2])


ORIENT = {
    "cage_bracket": "foot on the bed (lower bracket flipped)",
    "collet": "large end on the bed, axis vertical",
    "foot_saddle": "upright, socket up, plate on the bed (Quinn's 3mf); B = A mirrored in the slicer; the 3 top saddles are C, printed the same way",
    "frame_bracket": "as Quinn prints his bracket (8020_bracket_v2_good)",
    "holder": "flange face on the bed (turned over)",
    "link_socket": "ring face on the bed, bores vertical (top sockets flipped)",
    "rail_stop": "bottom face on the bed, rail pocket vertical",
    "saddle_bar": "lying on a y face; minus bar = mirror print",
    "screw_support": "column-face side (t 30, flat) on the bed, bore horizontal",
    "stand_receiver": "flange face on the bed, axis vertical",
    "stand_saddle": "cheek inner face on the bed, bar channel vertical; minus half = mirror print",
    "t_joint": "as Quinn prints his bracket (8020_bracket_v2_good)",
    "top_guide": "underside (stop face) on the bed, bore vertical",
    "top_gusset": "flat, 8 thick along Z",
    "wingnut": "skirt bottom on the bed",
}
PRINTED = [s for s in sorted(real()) if klass(s) == "printed"]
COLLET_ON_DEMAND = n_of("collet") - 1


def share_counts(rows):
    pcs = sum(r[3] for r in rows)
    pr = sum(r[3] for r in rows if r[2] == "printed")
    made = sum(r[3] for r in rows if r[2] not in ("bought", "whole-8020"))
    return pr, made, pcs


def built_rows():
    rows = []
    for s in sorted(real()):
        rows.append([s, s, klass(s), n_of(s), "Prusament PLA" if klass(s) == "printed" and PRINT_MAT[PARTS[s]["material"]] == "PLA" else
                     ("CF-PC" if klass(s) == "printed" else STOCK_TXT.get(s, "")), bom_note(s),
                     WHY.get(s, "n.a. (printed)" if klass(s) == "printed" else "n.a. (bought)"), NAME[s]])
    return rows


BUILT = built_rows()
PR, MADE, PCS = share_counts(BUILT)
SHARE = (f"Printed share by part count: {PR} of {MADE} shop-made pieces = {100 * PR / MADE:.1f} % printed; "
         f"{PR} of {PCS} all pieces = {100 * PR / PCS:.1f} %")


def print_list_md():
    rows, tot = [], 0.0
    for s in PRINTED:
        n = n_of(s)
        h = print_hours(s)
        tot += round(h / n, 2) * n
        b = print_box(s)
        rows.append([s, n, PRINT_MAT[PARTS[s]["material"]], ORIENT[s], f1(b[0]), f1(b[1]), f1(b[2]),
                     f"{mass_each(s):.3f}" if mass_each(s) >= 0.05 else f"{mass_each(s):.4f}", f2(h / n), f2(round(h / n, 2) * n), NAME[s]])
    col_h = round(print_hours("collet") / n_of("collet"), 2)
    build_h = tot - col_h * COLLET_ON_DEMAND
    te_col = TE("te_barrel_collar")
    s = "# Print list\n\nThe printed parts of the jig (parts_cache/step8 records), with material, print orientation, size, mass and hours.\n\n"
    s += (f"Hours are an estimate: solid model volume x {H_PER_CM3:.4f} h/cm3, the ratio of the 8.7 plan ({PT['total_machine_h']} h for {PT['solid_total_cm3']} cm3, 20 cm3/h). "
          "The slicer replaces them. Mass is the record mass where the record gives one, otherwise solid volume x density (PLA 1240 kg/m3, CF-PC 1.2 g/cm3). "
          "Bbox is the model-frame box of the most square-on instance, largest first: an upper bound on the print size. PLA unless the Material column says CF-PC.\n\n")
    s += "## Printed parts\n\n" + table(["Part", "Qty", "Material", "Orientation", "Bbox x", "Bbox y", "Bbox z", "Mass kg each", "Hours each", "Hours total", "Plain name"], rows)
    s += (f"\nAll {sum(n_of(p) for p in PRINTED)} pieces: {tot:.1f} h. The build prints one collet size first ({col_h:.2f} h); the other {COLLET_ON_DEMAND} collets are printed on demand, "
          f"so the build set is {build_h:.1f} h against the {RC.HOURS_CAP:g} h cap.\n")
    s += ("\nCF-PC parts: top_guide x 3 and screw_support x 3 (reprints for the Tr10x8 drive, lane 7). Everything else is PLA. "
          "Quinn's own prints (foot saddles, corner brackets) print from his files; the records carry his geometry unchanged.\n")
    s += "\n## Top-end prints in this build\n\n" + table(["Part", "Qty", "Material", "Orientation", "Note"], [
        ["te_barrel_collar", len(te_col["instances"]), "PLA", "each half standing, bottom face on the bed (196 x 98 x 43)",
         "drill-tube V-groove collar (lane 5); listed with the top end in release/topend/print_list.md"]])
    s += f"\n## Printed share\n\n{SHARE} (whole 30-6060 pieces and bought parts count in the second figure only).\n"
    return s, build_h


# ------------------------------------------------------------------ BOM
COLLARS = 2 * N_COL                     # DIN 705 A 10 set collars (top and bottom per screw), lane 7
FAST = [
    # (item, standard, qty, where, basis)
    ("M6 x 16 socket head cap screw", "ISO 4762", N_FB * 2 * BRK_PER_LEG, f"top corner brackets: {N_FB} x {2 * BRK_PER_LEG} (6 per leg, column leg + bar leg)", "DECLARED count (record); length DERIVED: bracket leg 9 MEASURED (lane 6), 7 past the slot face >= slot lip 2.2 + T-nut 4 (model values, final)"),
    ("M6 x 16 socket head cap screw", "ISO 4762", N_TJ * 2 * BRK_PER_LEG, f"base T brackets: {N_TJ} x {2 * BRK_PER_LEG}", "DECLARED count (record); length DERIVED: bracket leg 9 MEASURED (lane 6), 7 past the slot face >= slot lip 2.2 + T-nut 4"),
    ("M6 x 16 socket head cap screw", "ISO 4762", N_GU * 4, f"top gussets: {N_GU} x 4", "record"),
    ("M6 x 16 socket head cap screw", "ISO 4762", N_COL * 2 * len(STOP["s"]) * len(STOP["z"]), "rail stops: 8 per stop, heads on the leg outer faces", "record"),
    ("M6 x 16 socket head cap screw", "ISO 4762", N_COL * len(GUI["bolt_s"]) * len(GUI["bolt_z"]), "top guides: 4 per guide, D11 counterbores", "record"),
    ("M6 x 16 socket head cap screw", "ISO 4762", N_COL * 2, "screw supports: z 385 row, 2 per support in D11 counterbores", "record"),
    ("M6 x 25 socket head cap screw", "ISO 4762", N_COL * 2, "screw supports: z 420 row through the motor-bracket base leg, 2 per support", "DERIVED: grip 17 (flange 14 + bracket leg 3) + slot lip 2.26 = T-nut top at 19.26; M6 x 25 engages 5.74 of the 6.0 T-nut, tip 1.17 clear of the slot floor (17 + 9.17); x 20 engages 0.74, x 30 bottoms"),
    ("M6 x 16 socket head cap screw", "ISO 4762", SADDLE_BOLTS, "stand saddle halves, 3 per half, lower stem side slot", "record"),
    ("M6 washer 11 OD (small series)", "ISO 7092", SADDLE_BOLTS, "under the stand saddle bolt heads (OD 11 clears the r 5 cheek-tray fillet)", "record + lane 16 neighbour check"),
    ("M6 x 22 socket head cap screw", "ISO 4762", N_FOOT * FOOT_BOLTS, f"foot saddles ({N_FEET} feet into the bar top slots, {N_TOPC} top C up into the top bar bottom slots), {FOOT_BOLTS} per saddle in the D12 counterbores", "DECLARED (Quinn's saddle STEP)"),
    ("M6 x 25 socket head cap screw", "ISO 4762", len(PLY), "plywood to the bar bottom slots, from below", "params base.plywood_bolts"),
    ("M6 fender washer 18 OD", "ISO 7093-1", len(PLY), "under the plywood bolt heads", "params base.plywood_bolt"),
    ("M6 x 16 socket head cap screw", "ISO 4762", 4, "holder to stand receiver (holder tapped D5.0 x 12)", "record (holder)"),
    ("M6 roll-in T-nut, spring ball", G("hardware.tnut_sku").split(",")[0], TN_ALL, f"frame {TN_FRAME} + base {TN_BASE_TOTAL}; per face in assembly_order.md", "DERIVED from the bolt counts above"),
    ("M4 drop-in T-nut, 30 series", "M4 drop-in", M4_RAIL, f"rails: {len(RAIL_LOW_H) + len(UP_HOLES)} per column line ({len(RAIL_LOW_H)} lower + {len(UP_HOLES)} upper)", "DERIVED (rail holes)"),
    ("M4 x 16 socket head cap screw", "ISO 4762", M4_RAIL, "rail to drop-in T-nuts", "record (rail)"),
    ("M4 x 16 socket head cap screw", "ISO 4762", 4 * n_of("cage_block"), "rail block to carriage bracket, 4 per block (26 x 26)", "record (cage_bracket)"),
    ("steel washer plate 40 x 40 x 3", "S235 flat 40 x 3, 4 x D4.5 on 26 x 26", n_of("cage_bracket"), "in the carriage-bracket flange pocket under the block bolts", "record (cage_bracket)"),
    ("M5 x 55 socket head cap screw", "ISO 4762", 6 * N_COL, "carriage brackets: through both feet and the ring tongue, 6 per column", "record (cage_bracket)"),
    ("M5 nylock nut", "ISO 10511", 6 * N_COL, "carriage bracket through bolts", "DECLARED: nylock for through bolts in a printed part under vibration; same as the V-wheel nuts"),
    ("M3 x 8 socket head cap screw", "ISO 4762", 4 * n_of("lift_nut"), "lead nut flange to the stabilizer ring, 4 per nut from below", "record (lift_nut)"),
    ("M3 x 6 socket head cap screw", "ISO 4762", 4 * (n_of("liftmotor") // 2), "NEMA 17 face to the motor-bracket leg, 4 per motor", "record (liftmotor)"),
    ("M4 x 8 low head cap screw + M4 washer", "DIN 7984 + ISO 7089", SUP["retainer"][0] * N_COL, "screw-support bearing retainers, 3 per support, from below", "record (screw_support)"),
    ("Shaft collar 10 mm", "DIN 705 A 10, D20 x 10", COLLARS, "lead screw axial retention: one on the top guide, one under the screw support, per screw", "record (jackscrew); lane 7"),
    ("Shim ring 10 x 16 x 1", "DIN 988", COLLARS, "under each collar on the 6000-2RS inner race", "record (jackscrew); lane 7"),
    ("M5 x 45 socket head cap screw", "ISO 4762", n_of("vwheel"), "V-wheel axles through the eccentric spacers", "record (vwheel)"),
    ("M5 washer", "ISO 7089", 2 * n_of("vwheel"), "V-wheel bolt head and nut side", "record (vwheel)"),
    ("M5 nylock nut", "ISO 10511", n_of("vwheel"), "V-wheel bolts, under the ring", "record (vwheel)"),
    ("M5 heat-set insert", "brass, D6.4 bore", 4 * n_of("link_socket"), "link sockets, 4 per socket", "record (link_socket)"),
    ("M5 x 25 socket head cap screw", "ISO 4762", 2 * n_of("link_socket"), "link sockets to the stabilizer ring (20 plate), 4 per socket", "DERIVED: plate 20 + 5 into the insert, 3 short of the D6.4 x 8 bore floor (lane 11 C3); recheck if Quinn's plate thickness changes"),
    ("M5 x 16 socket head cap screw", "ISO 4762", 2 * n_of("link_socket"), "link sockets to the drill ring (12 plate), 4 per socket", "DERIVED: plate 12 + 4 into the insert, 4 short of the D6.4 x 8 bore floor (lane 11 C3); recheck if Quinn's plate thickness changes"),
    ("M5 x 50 screw + M5 nylock", "ISO 4762 + ISO 10511", 2 * n_of("link_pipe"), "link pipe cross pins, 1 per pipe end, drilled at fit-up", "record (link_socket)"),
    ("M5 x 35 socket head cap screw + M5 nut", "ISO 4762 + ISO 4032", 4, "drill-tube collar clamp (te_barrel_collar)", "record (te_barrel_collar)"),
    ("M4 x 12 socket head cap screw", "ISO 4762", n_of("saddle_bar"), "saddle bar retaining screws, 1 per bar", "record (saddle_bar)"),
]
FAST = [r for r in FAST if r[2]]                  # rows of retired joints (frame_bracket 0) drop out
FAST_TOTAL = sum(r[2] for r in FAST)

# Bought and on-hand items. Buy column: only real purchases carry a number.
N_MOTOR = n_of("liftmotor") // 2
JAW = TE("te_jaw_coupling")
BUSH = TE("te_bushing")
DRILL_BUSH = sum(1 for i in BUSH["instances"] if "drill" in i["id"])
IRIS_BUSH = len(BUSH["instances"]) - DRILL_BUSH
DRILL_JAW = sum(1 for i in JAW["instances"] if "drill" in i["id"])
IRIS_JAW = len(JAW["instances"]) - DRILL_JAW
SUN = TE("te_sun_bushing_upper")
BOUGHT = [
    # item, sku, qty needed, spares, owned, status, buy, basis, note
    ("Deep groove bearing", "6000-2RS 10 x 26 x 8", 2 * N_COL, 4, "bought (10-pack)", "bought", "0", "record (top_guide, screw_support)", "one in each top guide and screw support"),
    ("NEMA 17 motor bracket", "Anndason steel NEMA 17 L-bracket", n_of("motor_bracket"), 3, "bought (6)", "bought", "0", "record (motor_bracket)", "motor-centre offset 26 from the base-leg back face, slot spacing 30 (model values, final)"),
    ("Flexible coupling 5 to 10", "uxcell 5-to-10 flexible coupling L25 x D19, 4-pack", N_MOTOR, 1, "Quinn's cart", "buy", "1 pack of 4", "record (liftmotor)", "motor shaft D5 to the plain Tr10x8 end D10"),
    ("Flanged sintered bronze bushing", "uxcell 12 x 16 x 15 flanged", DRILL_BUSH, 0, "bought", "bought", "0", "gameplan F status", "drill pinion stub shafts (2 per box)"),
    ("Flanged sintered bronze bushing, iris", "8 x 10 x 12 flanged", IRIS_BUSH, 0, "on hand", "on hand", "0", "gameplan NEXT (4)", "iris pinion stub shafts (2 per box)"),
    ("Flanged sintered bronze bushing (sun)", "SpinCo SAE 841 1 x 1-1/4 x 1 in, 2-pack", len(SUN["instances"]), 1, "bought (2-pack)", "bought", "0", "record (te_sun_bushing_upper)", "cut to overall 11.8 (flange 3.175 + sleeve 8.625)"),
    ("Flexible coupling 8 to 12 (drill motors)", "Sinoblu 8-to-12 flexible coupling L30 x D25, 2-pack", DRILL_JAW, 1, "bought (2 x 2-pack), arrived 2026-12-19", "bought", "0", "gameplan NEXT (4)", "NEMA 23 shaft D8 to the D12 drill pinion stub"),
    ("Flexible coupling 5 to 8 (iris motors)", "5-to-8 coupler", IRIS_JAW, 0, "on hand", "on hand", "0", "gameplan NEXT (4)", "NEMA 17 shaft D5 to the D8 iris stub"),
    ("Hardened chrome rod 12", "12 mm x 300 case-hardened chrome rod, 2-pack", 2, 0, "Quinn's cart", "buy", "1 pack of 2", "gameplan NEXT (4)", "drill pinion stub shafts, 3 cuts"),
    ("Hardened chrome rod 8", "8 mm case-hardened chrome rod", 1, 0, "on hand", "on hand", "0", "gameplan NEXT (4)", "iris pinion stub shafts, 3 cuts"),
    ("Marine-grade plywood 20", f"stabilizer ring blank {PL_S['blank_txt']} (cut to size)", 1, 0, "Quinn's cart", "buy", "1", "record (stabilizer_ring) + jig2.plates.shop blank_margin",
     f"part envelope {PL_S['env_txt']}; jigsaw to {PL_S['tpl']}"),
    ("6061-T6 plate 12", f"drill ring blank {PL_D['blank_txt']} (cut to size)", 1, 0, "Quinn's cart", "buy", "1", "record (drill_ring) + jig2.plates.shop blank_margin",
     f"part envelope {PL_D['env_txt']}; jigsaw to {PL_D['tpl']}"),
    ("Lead screw", "ReliaBot RZ028-1000 Tr10x8, 1000, 304 stainless, plain", N_COL, 0, "on hand", "on hand", "0", "record (jackscrew)", "used as supplied, no machining"),
    ("Lead nut", "RZ028 brass flange nut (D32 flange, D16 body, L 19)", N_COL, 0, "on hand (with the screws)", "on hand", "0", "record (lift_nut)", "4 x M3 into the stabilizer ring"),
    ("Lift motor", "NEMA 17, 100:1 planetary gearbox", N_MOTOR, 0, "Quinn", "Quinn", "0", "record (liftmotor) + gameplan \"14 rulings\"", "100:1 gearbox holds the sled with the power off (Quinn 2026-12-18)"),
    ("Drill motor", "STEPPERONLINE NEMA 23, 2.4 N m, 4.0 A/phase, 0.65 ohm, 8 mm shaft, 4-wire", 3, 0, "Quinn", "Quinn", "0", "TB-28 (te_motor_envelope)", "drives the drill pinions through the 8-to-12 couplers"),
    ("Stepper driver", "ACEIRMC DM556 (Leadshine DM556 clone): 20 to 50 VDC, 1.0 to 5.6 A peak (8 DIP steps), up to 128 microsteps, opto-isolated PUL/DIR/ENA, 5 V logic, 200 kHz", 6, 2, "bought, two 4-packs (2026-12-18 $45.69, arrives 2026-12-20; 2026-12-19)", "bought", "0", "release/electrical.md", "3 drill NEMA 23, 3 iris NEMA 17; bench-test each unit before use"),
    ("Stepstick-socket adapter", "HiLetgo stepstick adapter, 6 boards + 6 six-pin cables", 2, 4, "bought 2026-12-18 ($17.99), arrives 2026-12-23", "bought", "0", "release/electrical.md", "RAMPS X (drill) and Y (iris) sockets; cut the cable far end and land STEP, DIR, EN on the ULN2803A inputs"),
    ("Darlington array", "TI ULN2803A, DIP-18", 1, 0, "Step 21", "buy", "1", "release/electrical.md (signal drive)", "U1: common-anode drive of the 18 DM556 opto inputs; replaces the 74HCT244"),
    ("Resistor 680 ohm", "680 ohm 1/4 W", 18, 0, "Quinn's stock (small hardware, not a purchase)", "on hand", "0", "release/electrical.md (signal drive)", "R1 to R18: one in series with each DM556 PUL+, DIR+, ENA+ from +12 V"),
    ("Power monitor", "INA228 breakout (TI INA228, 85 V, 20-bit, I2C)", 1, 0, "Step 21", "buy", "1", "release/instrumentation_plan.md", "U2: 36 V trunk power and energy, address 0x40; cross-check route"),
    ("Current shunt", "10 mOhm 2 W four-terminal shunt", 1, 0, "Step 21", "buy", "1", "release/electrical.md (36 V feed)", "S1, high side in the 36 V trunk; skip if the INA228 breakout shunt is at most 16.4 mOhm and rated at least 1.6 W"),
    ("Load-cell amplifier", "HX711 breakout", 1, 0, "Step 21", "buy", "1", "release/instrumentation_plan.md", "U3: reads the beam load cell at 80 samples/s"),
    ("Beam load cell", "bar-type beam load cell, rating 50 kg (ASSUMED until the label is read)", 1, 2, "on hand (3)", "on hand", "0", "release/instrumentation_plan.md", "LC1: holder reaction torque on a 50 mm arm; primary route"),
    ("Distribution block", "36 V distribution block, 1 in, 6 out", 1, 0, "Step 21", "buy", "1", "release/electrical.md (36 V feed)", "DB1: S1 to fuses F1 to F6"),
    ("Logger", "Raspberry Pi 4 Model B (40-pin header) with 5 V supply and microSD", 1, 0, "Step 21", "buy", "1", "release/instrumentation_plan.md", "LOG1: G-code host over USB, reads U2 (I2C) and U3; one clock for markers and data"),
    ("Power supply, motors", "Mean Well LRS-350-36, 36 V 9.7 A", 1, 0, "bought 2026-12-19 ($36.15)", "bought", "0", "release/electrical.md", "feeds the six DM556; input switch to 115 V"),
    ("Power supply, logic", "12 V 30 A switching supply (old Creality printer)", 1, 0, "on hand", "on hand", "0", "release/electrical.md", "RAMPS board and lift stepsticks"),
    ("Linear rail", "HIWIN HGR15, 1200", RAIL_BARS_USED, RAIL_OWNED - RAIL_BARS_USED, f"{RAIL_OWNED} on hand", "on hand", "0", "record (rail)", f"{N_RAIL_UP} whole + 1 cut into {N_RAIL_LOW} x {RAIL_PCS[0]:g}; {RAIL_OWNED - RAIL_BARS_USED} spare"),
    ("Rail block", "HIWIN HGH15CA", n_of("cage_block"), BLOCK_OWNED - n_of("cage_block"), f"{BLOCK_OWNED} on hand", "on hand", "0", "record (cage_block)", "2 per column on the one rail line"),
    ("V-wheel kit", "CR-10 S5 eccentric V-wheel (POM, 2 x 625ZZ, eccentric spacer)", n_of("vwheel"), 0, "on hand", "on hand", "0", "record (vwheel)", "ride the drill-tube collar groove"),
    ("Drill tube, outer", "6061-T6 6.000 OD x 0.125 wall", 1, 0, "on hand", "on hand", "0", "te_barrel.out", "saw 790.5"),
    ("Drill tube, inner", "6061-T6 5.500 OD x 0.125 wall", 1, 0, "on hand", "on hand", "0", "te_barrel.in", f"saw {G('te_barrel.in')['length']:g}"),
    ("PTFE sheet", "PTFE 1.3 and 3.0 etched", 1, 0, "on hand", "on hand", "0", "record (washer), te_barrel.sleeve", "PTFE washer, barrel sleeve, planet thrust washers"),
    ("30-6060 extrusion", "on-hand lengths (bom_stock_allocation.md)", N_COL + 2 + N_TOP, 0, "on hand", "on hand", "0", "bom_stock_allocation.md", "all whole, no cuts"),
    ("PVC pipe", "3/4 in Sch 40, ASTM D1785", n_of("link_pipe"), 0, "on hand", "on hand", "0", "record (link_pipe)", f"{n_of('link_pipe')} cuts of 722.0"),
]
STOCK = [
    ("Marine-grade plywood 20", PL_S["blank_txt"], 1, "stabilizer ring", "buy (Bought table)"),
    ("6061-T6 plate 12", PL_D["blank_txt"], 1, "drill ring", "buy (Bought table)"),
    ("S235 flat 40 x 3", "300", 1, "6 washer plates 40 x 40 x 3 (carriage brackets)", "shop stock; not on the buy list"),
    ("S235 flat 60 x 2", "952 + 644", 1, "floor strips under the crossbar and stem (2 mm, datum A)", "shop stock; not on the buy list"),
    ("Plywood 3/4 in (19.05)", "914.4 x 914.4", 1, "base sheet (base.plywood)", "shop stock; not on the buy list"),
]


def bom_md():
    s = "# Bill of materials\n\nEvery part the jig uses: the parts built or printed, the bought and on-hand parts, stock, and the fasteners and small hardware.\n\n"
    s += ("Counts come from parts_cache/step8 records and params.yaml (Basis column). Buy rule (Quinn 2026-12-13): fasteners and small hardware are BOM rows and are never purchases; "
          "lead screws and nuts, PTFE sheet, both drill tubes, the CR-10 S5 V-wheels, NEMA 17 motors, extrusion, rails and blocks are on hand. The purchases are the rows with a number "
          "in the Buy column of the Bought table; bom_purchased.md is the same list. Electrics (drivers, supply, wiring) are not modelled and not in this BOM.\n\n")
    s += "## Built parts\n\nPart and Cache part are the model file name (output/step8/<name>.step).\n\n"
    s += table(["Part", "Cache part", "Class", "Qty", "Stock or SKU", "Note", "Why not printed", "Name"], BUILT)
    s += f"\nPieces {PCS}; printed {PR}; shop-made (printed + plate + sheet) {MADE}. {SHARE}.\n"
    s += "\n## Bought\n\n" + table(["Item", "SKU or standard", "Qty", "Spares", "Owned", "Status", "Buy", "Basis", "Note"], BOUGHT)
    s += "\n## Stock\n\n" + table(["Stock", "Size", "Qty", "Feeds", "Status"], STOCK)
    s += "\n## Fasteners and hardware\n\nNone of these is a purchase (Quinn's stock). Spares are Quinn's call.\n\n"
    s += table(["Item", "Standard", "Qty", "Where", "Basis"], FAST)
    s += f"\n{FAST_TOTAL} pieces in {len(FAST)} rows.\n"
    return s


def purchased_md():
    buys = [r for r in BOUGHT if r[5] == "buy"]
    s = "# Buy list\n\nThe purchases for the jig and the top end, from release/bom.md (Bought rows with a Buy entry). Fasteners and small hardware are never on this list.\n\n"
    s += "## To buy\n\n" + table(["Item", "SKU or standard", "Qty needed", "Order", "Status", "Note"], [[r[0], r[1], r[2], r[6], r[5], r[8]] for r in buys])
    s += "\n## Bought (ordered or received)\n\n" + table(["Item", "Qty used", "Note"], [[r[0] + ", " + r[1], r[2], r[8]] for r in BOUGHT if r[5] == "bought"])
    s += "\n## On hand (not bought)\n\n" + table(["Item", "Qty used", "Note"], [[r[0] + ", " + r[1], r[2], r[8]] for r in BOUGHT if r[5] == "on hand"])
    s += ("\n## Not on this list\n\nFasteners, T-nuts, inserts, shaft collars, shims and washer plates: in release/bom.md (Fasteners and hardware), Quinn's stock. "
          "Shop stock (S235 strip, plywood): release/bom.md Stock.\n")
    return s


def stock_md():
    hand = [(1540, 4), (980, 4), (952, 1), (728, 2), (644, 2), (488, 2), (468, 2)]            # DECLARED, step0_human_stock_80-20.md
    alloc = [("C", 1540, N_COL, "columns a, b and c, whole length; parts_cache/step8 column"),
             ("X", 952, 1, "crossbar through columns a and b, centre y +155.5, whole length"),
             ("S", 644, 1, "stem along x 0 from the crossbar -y face (y +125.5) to y -518.5 under column c and the drill axis, whole length"),
             ("T", int(TOP_L), N_TOP, "top triangle bars top_bar_a/b/c across the column tops, whole length, square factory ends (Detail 12.7)")]
    used = {}
    for _, ln, q, _ in alloc:
        used[ln] = used.get(ln, 0) + q
    tot = sum(ln * q for ln, q in hand)
    use = sum(ln * used.get(ln, 0) for ln, _ in hand)
    s = "## On hand\n\n" + table(["Length_mm", "Qty", "Total_mm"], [[ln, q, ln * q] for ln, q in hand])
    s += f"\nTotal on hand {tot} mm (DECLARED, step0_human_stock_80-20.md; computed here). Stock is shared with other projects.\n"
    s += "\n## Allocation\n\n" + table(["Member", "Source_mm", "Cut_mm", "Qty", "Role"], [[m, ln, ln, q, r] for m, ln, q, r in alloc])
    s += "\nEvery member is a whole piece from stock on hand; no saw cut.\n"
    s += "\n## Consumption\n\n" + table(["Source_mm", "Pieces_on_hand", "Pieces_used", "Pieces_left", "Length_used_mm", "Length_left_mm"],
                                         [[ln, q, used.get(ln, 0), q - used.get(ln, 0), ln * used.get(ln, 0), ln * (q - used.get(ln, 0))] for ln, q in hand])
    s += f"\nJig consumes {use} mm of {tot} mm; {tot - use} mm remains for other projects (computed).\n"
    s += "\n## Extra cuts\n\n" + table(["Member", "Source_mm", "Cut_mm", "Qty", "Note"], [])
    s += "\nNone. Every 30-6060 member is a whole piece from stock on hand.\n"
    s += "\n## Rails\n\n" + table(["Item", "On hand", "Used", "Left", "Note"], [
        ["HIWIN HGR15 1200", RAIL_OWNED, RAIL_BARS_USED, RAIL_OWNED - RAIL_BARS_USED, f"{N_RAIL_UP} whole (upper pieces) + 1 cut into {N_RAIL_LOW} x {RAIL_PCS[0]:g} (lower pieces)"],
        ["HIWIN HGH15CA", BLOCK_OWNED, n_of("cage_block"), BLOCK_OWNED - n_of("cage_block"), "2 per column"]])
    return s


# ------------------------------------------------------------------ cut list
OUT_L = G("te_barrel.out")["length"]
IN_L = G("te_barrel.in")["length"]
SLV = G("te_barrel.sleeve")
CUTS = [
    ["30-6060", "60 x 60 profile", 1540, 1540, N_COL, "column", "column a, b, c", "whole, no cut; 4 on hand, 1 spare"],
    ["30-6060", "60 x 60 profile", 952, 952, 1, "t_crossbar", "crossbar", "whole, no cut"],
    ["30-6060", "60 x 60 profile", 644, 644, 1, "t_stem", "stem", "whole, no cut"],
    ["30-6060", "60 x 60 profile", int(TOP_L), int(TOP_L), N_TOP, "top_bar", "top bar", "whole, no cut; 4 on hand, 1 spare"],
    ["HGR15 rail", "1200 bar", 1200, f"{RAIL_PCS[0]:g}", N_RAIL_LOW, "rail", "lower rail piece",
     "all 3 from ONE 1200: mark the cuts off the rail's own holes, numbered from the end whose first hole is nearer the end: 20 past hole 1, 20 short of hole 5, 20 past hole 5, 20 short of hole 9, 20 past hole 9, 20 short of hole 13 (E+20, E+220, E+260, E+460, E+500, E+700 on the 60 pitch) (abrasive wheel, hardened rail); each piece then has holes 40 / 100 / 160 from either end"],
    ["HGR15 rail", "1200 bar", 1200, 1200, N_RAIL_UP, "rail", "upper rail piece", "whole, factory end up at the column top"],
    ["PVC 3/4 in Sch 40", "pipe on hand", "-", G("link.pipe_cut_length"), n_of("link_pipe"), "link_pipe", "link pipe", "hacksaw, deburr the bore"],
    ["6061-T6 tube 6.000 x 0.125", "tube on hand", "-", OUT_L, 1, "te_barrel_out", "outer drill tube", "face both ends; mark the top end (top-end record)"],
    ["6061-T6 tube 5.500 x 0.125", "tube on hand", "-", IN_L, 1, "te_barrel_in", "inner drill tube", "face both ends; mark the top end (top-end record)"],
    ["PTFE sheet 3.0 etched", "sheet on hand", "-", SLV["length"], 1, "te_barrel_sleeve", "tube sleeve", f"blank {SLV['length']:g} x {SLV['wrap']:g}, butt seam {SLV['seam_gap']:g} gap, epoxy into the outer tube"],
    ["PTFE sheet 1.3", "sheet on hand", "-", 172.1, 1, "washer", "PTFE washer", "OD 172.1, knife or circle cutter"],
    ["S235 flat 40 x 3", "bar 300", "-", 40, n_of("cage_bracket"), "washer plate", "washer plate", "40 x 40 x 3, 4 x D4.5 on 26 x 26"],
    ["S235 flat 60 x 2", "strip", "-", 952, 1, "floor strip", "floor strip, crossbar", ""],
    ["S235 flat 60 x 2", "strip", "-", 644, 1, "floor strip", "floor strip, stem", ""],
    ["Marine-grade plywood 20", f"blank {PL_S['blank_txt']}", "-", PL_S["jigsaw_mm"], 1, "stabilizer_ring", "stabilizer ring, jigsaw path",
     f"Cut mm = total jigsaw path (outline, bore D200, 3 windows); {PL_S['concave_corners']} inside corners r 10 = D20 relief holes drilled first; template {PL_S['tpl']}"],
    ["6061-T6 plate 12", f"blank {PL_D['blank_txt']}", "-", PL_D["jigsaw_mm"], 1, "drill_ring", "drill ring, jigsaw path",
     f"Cut mm = total jigsaw path (trefoil outline, bore D260); {PL_D['concave_corners']} inside corners r 20 by jigsaw; template {PL_D['tpl']}"],
]


def cut_list_md():
    s = ("# Cut list\n\nEvery saw cut and the stock it comes from. The 30-6060 members are whole pieces (bom_stock_allocation.md): no cuts. "
         "The only frame cut is one HGR15 1200 into three 200 lower rail pieces, cut points marked off the rail's own holes. Kerf fits in the 40 scrap between pieces. The two 6061 plates are jigsaw-cut from cut-to-size blanks (Cut mm = jigsaw path length).\n\n")
    s += "## Cuts\n\n" + table(["Stock", "Stock size", "Source mm", "Cut mm", "Qty", "Part", "Name", "Note"], CUTS)
    return s


# ------------------------------------------------------------------ drilling templates
SR = PARTS["stabilizer_ring"]["record"]
MEMBERS = [
    ["plywood", 1, "sheet corner (-457.2, -527.2) world; holes in world x, y (jig axis origin)", "Set the assembled T base on the sheet, mark through the bottom slots, drill D6.6 through, counterbore D20 x 8 from the underside.", "none (mark from the base)", "base.plywood_bolts"],
    ["stabilizer_ring", 1, "ring centre on the jig axis; column azimuths a 150, b 30, c 270; column frame s radial, t tangential (+t counterclockwise from above); template viewed from the ring top",
     "Glue the 1:1 template to the blank (check the 100 mm bar), centre-punch every cross, drill the D20 relief holes (R1) and the holes on the drill press, jigsaw outline, bore and windows tangent to the relief holes, file, deburr; N1 recesses from the underside last.",
     PL_S["tpl"], f"marine-grade plywood 20, blank {PL_S['blank_txt']}"],
    ["drill_ring", 1, "ring centre on the jig axis; lobes at 90 / 210 / 330; template viewed from the ring top",
     "Glue the 1:1 template to the blank (check the 100 mm bar), centre-punch every cross, drill the holes on the drill press, jigsaw outline and bore (inside corners r 20), file, deburr.",
     PL_D["tpl"], f"6061-T6 plate 12, blank {PL_D['blank_txt']}"],
    ["te_barrel_out", 1, "top end (marked), tube axis", f"{G('te_barrel.out_holes')['n']} x D6.4 radial on one circle {G('te_barrel.out_holes')['from_top']:g} below the top end, 30 deg pitch; D4.2 pilot through the printed `DRILL GUIDE r2.step` (stop lip on the top end), opened to D6.4; clock to the back-cap C1 lobes at assembly.", "DRILL GUIDE r2 (print)", "top-end record"],
    ["te_barrel_in", 1, "top end (marked), tube axis", f"{G('te_barrel.in_holes')['n']} x D6.4 radial on one circle {G('te_barrel.in_holes')['from_top']:g} below the top end, 60 deg pitch, first at 30 deg ({G('te_barrel.in_holes')['from_top'] - G('te_barrel.in_holes')['d'] / 2:g} ligament to the end); D4.2 pilot through the printed `INNER DRILL GUIDE.step` (stop lip on the top end), opened to D6.4.", "INNER DRILL GUIDE (print)", "top-end record"],
    ["washer_plate", n_of("cage_bracket"), "plate centre", "4 x D4.5 on 26 x 26 (rail block pattern), drill press.", "none", "S235 40 x 40 x 3"],
]


def holes():
    rows = [["plywood", f"P{k + 1}", f"x {x:g}, y {y:g}", 6.6, 1, "through, D20 x 8 counterbore underside"] for k, (x, y) in enumerate(PLY)]
    lobe = SR["lobe"]
    rows += [
        ["stabilizer_ring", "N1", f"per column at the screw axis s {SR['screw_axis_st'][0]:g}, t {SR['screw_axis_st'][1]:g}: nut recess from below", lobe["seat_d"], N_COL, f"blind {lobe['seat_depth']:g} from the underside"],
        ["stabilizer_ring", "N2", "nut pass hole on the screw axis", lobe["pass_d"], N_COL, "through"],
        ["stabilizer_ring", "N3", "nut screws, PCD 24 about the screw axis, 45 deg off the radial (4 per column)", lobe["tap_d"], 4 * N_COL, "tap M3 through"],
        ["stabilizer_ring", "B1", "carriage bracket bolts, s 170 / 200 / 230, t -40 / +10 (6 per column)", 5.5, 6 * N_COL, "through (M5)"],
        ["stabilizer_ring", "R1", "relief holes at every inside corner of the outline and the 3 windows (crosses with a D20 circle on the template)", 20.0, PL_S["concave_corners"], "through, before the jigsaw cut"],
        ["stabilizer_ring", "V1", f"V-wheel spacer shank, r {SR['vwheel_holes']['s']:g} at the column azimuths, t +{SR['vwheel_holes']['t']:g}", SR["vwheel_holes"]["d"], N_COL, "through"],
        ["stabilizer_ring", "L1", "link socket bolts at r 150, 90 / 210 / 330 (4 per socket pattern)", 5.8, 4 * N_COL, "through (M5)"],
        ["drill_ring", "L1", "link socket bolts at r 150, 90 / 210 / 330 (4 per socket pattern)", 5.8, 4 * N_COL, "through (M5)"],
        ["drill_ring", "S1", "top-end support box bolts, ring.support_box_holes (4 per lobe)", 6.6, 4 * N_COL, "through (M6)"],
        ["te_barrel_out", "C1", f"{G('te_barrel.out_holes')['from_top']:g} below the top end, 30 deg pitch", 6.4, G("te_barrel.out_holes")["n"], "radial through the wall"],
        ["te_barrel_in", "C2", f"{G('te_barrel.in_holes')['from_top']:g} below the top end, 60 deg pitch from 30 deg", 6.4, G("te_barrel.in_holes")["n"], "radial through the wall"],
        ["washer_plate", "WP1", "4 on 26 x 26 about the plate centre", 4.5, 4 * n_of("cage_bracket"), "through 3"],
    ]
    return rows


def drilling_md():
    s = ("# Drilling templates\n\nThe holes in every shop-made metal, sheet or wood part. The columns, top bars, crossbar and stem take no holes (every mount is on T-nuts). "
         "The rails are cut only (cut_list.md). The two 6061 plates are jigsaw-cut and drilled from 1:1 templates in output/plates/ (pdf and svg print at 100 %, dxf for CAD).\n\n")
    s += "## Members\n\n" + table(["Member", "Qty", "Datum", "Method", "Template", "Stock"], MEMBERS)
    s += "\n## Holes\n\n" + table(["Member", "Hole", "Position", "Diameter mm", "Count", "Depth"], holes())
    return s


def weld_md():
    return ("# Weld list\n\nNo welds. The frame is whole 30-6060 joined by Quinn's printed brackets and gussets on T-nuts; every other joint is bolted.\n\n"
            "## Welds\n\n" + table(["Weld", "Parts", "Reason"], []))


# ------------------------------------------------------------------ assembly order
def frame_build_md():
    xa, xb = -269.33, 269.33                     # foot saddle centres a, b on the crossbar (foot_saddle_engineer.md)
    cross_x0 = -476.0
    fa = sorted(round(xa + d - cross_x0, 2) for r in FOOT_ROWS["ab"] for d in (-r, r))
    fb = sorted(round(xb + d - cross_x0, 2) for r in FOOT_ROWS["ab"] for d in (-r, r))
    fc = sorted(round(125.5 - (-311.0 + d), 2) for r in FOOT_ROWS["c"] for d in (-r, r))
    tj_cross = sorted(round(sg * (30.0 + h) - cross_x0, 1) for sg in (-1, 1) for h in BRK_HOLES)
    tj_stem = [round(h, 1) for h in BRK_HOLES]
    ss = [round(125.5 - y, 1) for y in STAND_Y]
    tp = sorted(round((TOP_L / 2 + TOP_SHIFT) - (30.0 + h), 1) for h in BRK_HOLES)      # +t bracket holes from the bar +t end (bar end t 495, holes t 30 + station)
    tm = sorted(round((TOP_L / 2 - TOP_SHIFT) - (30.0 + h), 1) for h in BRK_HOLES)
    tc = sorted(round((TOP_L / 2 - TOP_SHIFT) + d, 1) for r in FOOT_ROWS["c"] for d in (-r, r))     # top C saddle holes from the bar -t end (column at t 0; MEASURED t +-65 / +-100)
    z = lambda v: round(v - FOOT, 2)
    s = "## Frame build (Monday 2026-12-14)\n\n"
    s += ("Directions: column frame s runs outward from the jig axis, t across the side faces; the +t face of every column is the side face that faces counterclockwise seen from above "
          "(the lead-screw side, same hand on a, b, c). Heights on a column are measured up from its bottom end (the bar top, z_S "
          f"{FOOT:g}). All M6 T-nuts are roll-in spring-ball ({G('hardware.tnut_sku').split(',')[0]}); they drop in anywhere along an open slot, but load each slot before a bracket, "
          "saddle or the plywood covers it. Rail T-nuts are M4 drop-in.\n\n")
    s += "### Members\n\n" + table(["Member", "Stock", "Qty", "Note"], [
        ["column", f"30-6060 {COL_L:g} whole", N_COL, "stands in a foot saddle, no holes"],
        ["t_crossbar", "30-6060 952 whole", 1, "along x through columns a and b"],
        ["t_stem", "30-6060 644 whole", 1, "butts the crossbar -y face at its centre, runs under column c"],
        ["top_bar", f"30-6060 {TOP_L:g} whole", N_TOP, f"one across each column top along its t axis, shifted {TOP_SHIFT:g} toward +t (pinwheel); centrelines an equilateral triangle"],
        ["rail", "HGR15", N_RAIL_UP + N_RAIL_LOW, f"per column: lower {RAIL_PCS[0]:g} + upper {RAIL_PCS[1]:g}"]])
    s += "\n### Cut list (rails only)\n\n" + table(["Stock", "Cut", "Qty", "Note"], [
        ["one HGR15 1200", f"{RAIL_PCS[0]:g}", N_RAIL_LOW, "mark the cuts off the rail's own holes, numbered from the end whose first hole is nearer the end: 20 past hole 1, 20 short of hole 5, 20 past hole 5, 20 short of hole 9, 20 past hole 9, 20 short of hole 13 (E+20, E+220, E+260, E+460, E+500, E+700 on the 60 pitch); abrasive cut-off wheel, deburr; holes 40 / 100 / 160 from either end of each piece"],
        ["HGR15 1200", "none (whole)", N_RAIL_UP, "upper pieces; factory end up"]])
    s += "\n### Brackets per joint\n\n" + table(["Joint", "Brackets", "Screws", "Where"], [
        ["stem to crossbar (base T)", f"{N_TJ} x Quinn's printed corner bracket (t_joint)", f"{N_TJ * 2 * BRK_PER_LEG} x M6 x 16 ({2 * BRK_PER_LEG} per bracket)",
         "one each side of the stem: leg on the stem side face, leg on the crossbar -y face"],
        ["column top to top bar", f"1 per column, {N_TOPC} x Quinn's foot saddle C inverted (foot_saddle_top)", f"{N_TOPC * FOOT_BOLTS} x M6 x 22 ({FOOT_BOLTS} per saddle, up into the top bar bottom slots)",
         "socket down over the column top (0.3 clear each side), plate under the top bar along the bar; notch in the inboard socket wall clears the upper rail and the carriage block (Quinn's test fit 2026-12-13)"],
        ["top bar to top bar (3 vertices)", f"2 per vertex (top + bottom), {N_GU} x printed gusset plate (top_gusset)", f"{N_GU * 4} x M6 x 16 (2 per bar per plate)",
         f"holes on both slot lines, {GUS[2]:g} back from each bar end"],
        ["column to bar (foot)", f"{N_FEET} x Quinn's foot saddle", f"{N_FEET * FOOT_BOLTS} x M6 x 22 ({FOOT_BOLTS} per saddle)", "column drops into the socket (0.3 clear each side); no bolt in the column"]])
    s += f"\n### M6 roll-in T-nuts per face ({TN_ALL} total: frame {TN_FRAME}, base {TN_BASE_TOTAL})\n\n"
    rows = [
        ["each column, +t face (screw side)", TN["column +t face (screw side)"] // 2, TN["column +t face (screw side)"] // 2, TN["column +t face (screw side)"],
         f"each slot (s 296 and s 326), up from the column foot: rail stop {z(STOP['z'][0]):g}, {z(STOP['z'][1]):g}; screw support {z(SUP['bolt_z'][0]):g}, {z(SUP['bolt_z'][1]):g}; "
         f"top guide {z(GUI['bolt_z'][0]):g}, {z(GUI['bolt_z'][1]):g}"],
        ["each column, -t face", TN["column -t face"] // 2, TN["column -t face"] // 2, TN["column -t face"],
         f"each slot: rail stop {z(STOP['z'][0]):g}, {z(STOP['z'][1]):g}"],
        ["each top bar, bottom face", TN["top bar bottom face"] // 2, TN["top bar bottom face"] // 2, TN["top bar bottom face"],
         f"each slot, from the bar -t end: gusset {GUS[2]:g}; top saddle {', '.join(f'{v:g}' for v in tc)}; gusset {TOP_L - GUS[2]:g}"],
        ["each top bar, top face", TN["top bar top face"] // 2, TN["top bar top face"] // 2, TN["top bar top face"], f"each slot: gusset {GUS[2]:g} from each end"],
        ["crossbar, top face", 8, 8, TN_BASE["crossbar top face (foot saddles a, b)"],
         f"each slot, from the -x end (column a side): saddle a {', '.join(f'{v:g}' for v in fa)}; saddle b {', '.join(f'{v:g}' for v in fb)}"],
        ["crossbar, -y face (stem side)", 6, 6, TN_BASE["crossbar -y face (T brackets)"], f"each slot, from the -x end: {', '.join(f'{v:g}' for v in tj_cross)}"],
        ["crossbar, bottom face", "-", "-", TN_BASE["crossbar bottom face (plywood)"], "plywood bolts: positions in drilling_templates.md (P1..P24, P41, P42); load before the base goes on the sheet"],
        ["stem, top face", 4, 4, TN_BASE["stem top face (foot saddle c)"], f"each slot, from the crossbar end: saddle c {', '.join(f'{v:g}' for v in fc)}"],
        ["stem, each side face", f"upper 3", f"lower 6", (N_TJ * BRK_PER_LEG + SADDLE_BOLTS) // 2,
         f"from the crossbar end: T bracket {', '.join(f'{v:g}' for v in tj_stem)} (both slots); stand saddle {', '.join(f'{v:g}' for v in ss)} (lower slot only)"],
        ["stem, bottom face", "-", "-", TN_BASE["stem bottom face (plywood)"], "plywood bolts P25..P40; load before the base goes on the sheet"]]
    s += table(["Face", "Slot 1", "Slot 2", "Per face", "Positions (mm)"], rows)
    s += (f"\nFrame: {N_COL} columns x ({TN['column +t face (screw side)']} + {TN['column -t face']}) + {N_TOP} bars x ({TN['top bar bottom face']} + {TN['top bar top face']}) = {TN_FRAME}. "
          f"Base: {TN_BASE_TOTAL}. Quinn's stock ({TN_PACKS} packs of {TN_PACK} = {TN_PACKS * TN_PACK}); not a purchase. Foot-saddle nut rows are from Quinn's saddle STEP (foot_saddle_engineer.md): set them by the printed saddle holes.\n")
    s += "\n### Rail installation\n\n" + table(["Item", "Value"], [
        ["slot", "column inboard face, the clockwise-side slot (t -15), same on a, b, c"],
        ["upper piece", f"{RAIL_PCS[1]:g} whole, factory end flush with the column top; bottom end {z(RAIL_Z[0] + RAIL_PCS[0]):g} above the column foot"],
        ["lower piece", f"{RAIL_PCS[0]:g}, bottom end {z(RAIL_Z[0]):g} above the column foot, butted to the upper piece"],
        ["hole positions from the column foot", f"lower {', '.join(f'{v:g}' for v in LOW_FROM_FOOT)}; upper {UP_FROM_FOOT[0]:g} to {UP_FROM_FOOT[-1]:g} at {PITCH:g} ({len(UP_FROM_FOOT)} holes); one pitch across the butt"],
        ["fasteners", f"{len(RAIL_LOW_H) + len(UP_HOLES)} x M4 drop-in T-nut + M4 x 16 per column, {M4_RAIL} total"],
        ["alignment", "snug all screws, run an HGH15CA block across the butt, tighten from the butt outward"]])
    s += "\n### Foot saddles\n\n" + table(["Saddle", "Bar", "Bolts", "Rows from the column centre"], [
        ["A (column a, az 150)", "crossbar top", f"{FOOT_BOLTS} x M6 x 22", "+-75, +-105 along the bar, both slot lines"],
        ["B (column b, az 30) = A mirrored", "crossbar top", f"{FOOT_BOLTS} x M6 x 22", "+-75, +-105"],
        ["C (column c, az 270)", "stem top", f"{FOOT_BOLTS} x M6 x 22", "+-65, +-100"]])
    s += "\n### Rail stops\n\n" + table(["Item", "Value"], [
        ["part", f"rail_stop x {n_of('rail_stop')}, printed PLA U block"],
        ["position", f"bottom {z(G('jig2.stop.z')[0]):g} above the column foot, wraps the lower rail end; slides on along +s from the jig-axis side after the lower rail piece is in"],
        ["fasteners", f"8 x M6 x 16 per stop, heads on the leg outer faces, into the side-face T-nuts at {z(STOP['z'][0]):g} / {z(STOP['z'][1]):g}"],
        ["job", f"the lower carriage bracket lands on the boss at capture_end; the Tr10x8 back-drives, so on power loss the moving group descends onto these stops"]])
    s += "\n### Frame sequence\n\n" + table(["No", "Do"], [
        [1, "Cut the 3 lower rail pieces from one HGR15 1200: mark the cuts off the rail's own holes, numbered from the end whose first hole is nearer the end: 20 past hole 1, 20 short of hole 5, 20 past hole 5, 20 short of hole 9, 20 past hole 9, 20 short of hole 13 (E+20, E+220, E+260, E+460, E+500, E+700 on the 60 pitch)."],
        [2, "Crossbar and stem: load the top, -y, side and bottom face T-nuts (table above)."],
        [3, "Base T: butt the stem to the crossbar -y face at x 0; 2 T brackets, 12 x M6 x 16 each. Square it."],
        [4, "Floor strips under the bars; base onto the plywood; 42 x M6 x 25 from below."],
        [5, "Foot saddles A, B on the crossbar, C on the stem: 8 x M6 x 22 each."],
        [6, f"Columns flat on the bench: load the +t ({TN['column +t face (screw side)']}) and -t ({TN['column -t face']}) face T-nuts (table above); fit the rails on M4 drop-in T-nuts; fit the rail stops."],
        [7, "Slide the 6 HGH15CA blocks onto the rails from the top end (lower block first) now: the top bars and rail stops close both rail ends."],
        [8, "Stand the columns in the saddles."],
        [9, f"Top bars: load the bottom ({TN['top bar bottom face']}) and top ({TN['top bar top face']}) face T-nuts; set the bars on the column tops; {N_TOPC} top saddles (Quinn's foot saddle C inverted, socket down over each column top), {FOOT_BOLTS} x M6 x 22 each up into the bar bottom slots; {N_GU} gussets (top and bottom at each vertex)."]])
    s += ("\nRing group access: the stabilizer ring model envelope (599 x 587) is wider than the gap between the top-bar inner faces (inscribed D562, DERIVED: inradius 311 - 30). "
          f"Fit the ring group before the top bars, or take one bar off later (its {FOOT_BOLTS} top-saddle screws and {N_GU * 4 // N_TOP} gusset screws).\n")
    return s


STEPS = [
    (1, "Frame build: crossbar, stem, base T brackets, plywood (Frame build section).", "t_crossbar, t_stem, t_joint", 60),
    (2, "Foot saddles on the bars.", "foot_saddle", 20),
    (3, "Columns: side-face T-nuts, rails on M4 drop-in T-nuts, rail stops; blocks onto the rails.", "column, rail, rail_stop, cage_block", 120),
    (4, "Columns into the foot saddles; top saddles (C inverted, notch to the rail) down over the column tops; top bars on the saddles (8 x M6 x 22 each), gussets.", "top_bar, top_gusset", 60),
    (5, "Screw supports on the +t face (2 x M6 x 16 at z 385), motor brackets under them (2 x M6 x 25 at z 420 through the base leg); 6000-2RS from below, 3 retainers.", "screw_support, motor_bracket", 45),
    (6, "Motors under the bracket legs (4 x M3 x 6), couplings on the shafts.", "liftmotor", 30),
    (7, "Top guides on the +t face (4 x M6 x 16), 6000-2RS in the top seat.", "top_guide", 30),
    (8, "Ring group on the bench: lead nuts into the stabilizer-ring recesses (4 x M3 x 8 from below); carriage brackets on the ring tongue (6 x M5 x 55); link sockets with inserts on both rings; link pipes; drill ring.", "stabilizer_ring, lift_nut, cage_bracket, link_socket, link_pipe, drill_ring", 120),
    (9, "Ring group into the frame; carriage brackets to the blocks (4 x M4 x 16 + washer plate per block); lower brackets on the rail stops.", "cage_block, cage_bracket", 60),
    (10, "Lead screws down through the top guides and nuts into the couplings; shim + collar on each 6000-2RS (top: on the inner race; bottom: 0.1 to 0.2 under it). Power loss: the Tr10x8 back-drives and the moving group descends onto the rail stops.", "jackscrew", 45),
    (11, "V-wheels on the stabilizer ring top (eccentric spacer, M5 x 45, nylock below) after the drill tubes and collar are lowered in; set preload with the spacer.", "vwheel", 30),
    (12, "Core stand: stand receiver on the stem, saddle halves (3 x M6 x 16 + washer each), saddle bars, holder, PTFE washer, wingnut, collet.", "stand_receiver, stand_saddle, saddle_bar, holder, washer, wingnut, collet", 45),
]


def assembly_md():
    s = "# Assembly order\n\nThe frame build for Monday first, then the order the rest of the jig goes together.\n\n"
    s += frame_build_md()
    s += "\n## Steps\n\n" + table(["No", "Step", "Parts", "Min"], [[n, t, p, m] for n, t, p, m in STEPS])
    s += "\nMinutes are planning estimates. Top-end assembly: release/topend/assembly_order.md.\n"
    return s


# ------------------------------------------------------------------ basement hours
def hours_md(build_h):
    ops = [
        ("saw", "rail", "cut HGR15 into 3 x 200 (6 cuts, abrasive)", 6, 8),
        ("saw", "link_pipe", "cut PVC 722", n_of("link_pipe"), 4),
        ("saw", "te_barrel_out / te_barrel_in", "saw and face the drill tubes", 2, 30),
        ("saw", "washer_plate", "cut 40 x 40 from S235 40 x 3", n_of("cage_bracket"), 4),
        ("drill", "plywood", "D6.6 + D20 counterbore", len(PLY), 3),
        ("drill", "te_barrel_out / te_barrel_in", "D6.4 radial through the tube wall", G("te_barrel.out_holes")["n"] + G("te_barrel.in_holes")["n"], 4),
        ("drill", "washer_plate", "D4.5", 4 * n_of("cage_bracket"), 2),
        ("drill", "stabilizer_ring", "template, punch, D20 relief + holes + 12 x M3 taps + 3 x D33 recess", sum(PL_S["through_holes_by_d"].values()) + PL_S["concave_corners"] + 3, 4),
        ("drill", "drill_ring", "template, punch, holes", sum(PL_D["through_holes_by_d"].values()), 3),
        ("saw", "stabilizer_ring", f"jigsaw {PL_S['jigsaw_mm'] / 1000:.2f} m in 20 marine plywood, sand", 1, 240),
        ("saw", "drill_ring", f"jigsaw {PL_D['jigsaw_mm'] / 1000:.2f} m in 12 aluminium, file", 1, 120),
        ("insert", "link_socket", "M5 heat-set inserts", 4 * n_of("link_socket"), 1.5),
        ("sheet", "te_barrel_sleeve / washer", "cut and bond the PTFE sleeve, cut the washer", 2, 45),
    ]
    rows_step = [[p, part, op, q, m, f1(q * m), ""] for p, part, op, q, m in ops]
    rows_step += [["assembly", parts.split(",")[0].strip(), f"assembly step {n}", 1, m, f1(m), str(n)] for n, t, parts, m in STEPS]
    tot = {}
    for r in rows_step:
        tot[r[0]] = tot.get(r[0], 0.0) + r[3] * r[4] / 60.0
    grand = sum(tot.values())
    s = "# Basement hours\n\nHands-on hours per operation (minutes are planning estimates) and the printer machine hours. Printer hours run unattended.\n\n"
    s += "## Operations\n\n" + table(["Process", "Part", "Operation", "Qty", "Min each", "Total min", "Step"], rows_step)
    s += "\n## Totals\n\n" + table(["Process", "Hours"], [[k, f2(v)] for k, v in tot.items()] + [["grand total", f2(grand)], ["printer machine hours (build set, one collet)", f1(build_h)]])
    s += "\n## Day plan\n\n" + table(["Day", "Work"], [
        ["Mon 2026-12-14", "frame build (assembly steps 1 to 4)"],
        ["after parts arrive", "drive: steps 5 to 7 (6000-2RS, couplings, motor brackets)"],
        ["after the plates are cut", "ring group and screws: steps 8 to 11"],
        ["any time", "core stand: step 12; prints run in parallel"]])
    return s


# ------------------------------------------------------------------ report assumptions (jig params; the top end is release/topend)
def _leaves(d, pre=""):
    for k, v in d.items():
        if isinstance(v, dict) and "value" in v:
            yield pre + k, v
        elif isinstance(v, dict):
            yield from _leaves(v, pre + k + ".")


def assumptions_md():
    jig = [(k, v) for k, v in _leaves(P) if not k.startswith("te_")]
    cnt = {}
    for _, v in jig:
        cnt[v.get("status")] = cnt.get(v.get("status"), 0) + 1
    s = "## Report assumptions list\n\nJig params (params.yaml without the te_ sections; the top end is in release/topend). Generated by release/gen_release.py.\n\n"
    s += "Counts: " + ", ".join(f"{k} {cnt[k]}" for k in sorted(cnt)) + f", total {len(jig)}\n\n"
    s += ("## Open: ASSUMED\n\nModel values are final (Quinn 2026-12-13, no caliper sheet). The ASSUMED leaves left are held by a test.\n\n")
    s += table(["Key", "Value", "Source"], [[f"`{k}`", v["value"], v.get("source", "")] for k, v in jig if v.get("status") == "ASSUMED"])
    s += "\n## All jig leaves\n\n" + table(["Key", "Label", "Source"], [[f"`{k}`", v.get("status"), v.get("source", "")] for k, v in jig])
    s += (f"\nSoft target: `jig.height_target` {G('jig.height_target')} mm (DECLARED, gate B6), recorded and reported, not tested.\n")
    return s


def main():
    pl, build_h = print_list_md()
    write(REL / "print_list.md", pl)
    write(REL / "bom.md", bom_md())
    write(REL / "cut_list.md", cut_list_md())
    write(REL / "drilling_templates.md", drilling_md())
    write(REL / "weld_list.md", weld_md())
    write(REL / "assembly_order.md", assembly_md())
    write(REL / "basement_hours.md", hours_md(build_h))
    write(ROOT / "bom_purchased.md", purchased_md())
    write(ROOT / "bom_stock_allocation.md", stock_md())
    write(ROOT / "report_assumptions.md", assumptions_md())
    print(f"GEN_RELEASE_OK parts {len(real())} printed {len(PRINTED)} tnuts M6 {TN_ALL} M4 {M4_RAIL} fasteners {FAST_TOTAL} build print h {build_h:.1f}")


if __name__ == "__main__":
    main()
