"""Step 12.4 sub-step 3a (The Engineer): Revision R2 layout. R2-6 sizing, inboard rails, jack-screw stack check,
printed brackets, stroke, frame-path stiffness (R1 frame FE, printed-bracket terms), candidate overlay keys and design rows.

Inputs: params.yaml + docs/sketches/proposed_params.yaml + research/quinn/sketch3d/proposed_overlay_12.3.yaml (the R1 layer);
research/quinn/sketch3d/out/solids_*.json (R1 build, MEASURED extents of column c); printed-bracket keys from
research/quinn/cr_scratch/step12.4_systems/printed_keys.yaml (3b) if present, else seeds marked ASSUMED-seed.
Outputs (this folder): r2_layout.json, r2_layout.log (last line SENTINEL r2_layout.py done), overlay_keys_R2.yaml,
design_rows_R2.yaml; replaces the section `## Stiffness with 3b keys` in step12.4_engineer_layout.md if that file exists.
Column-local frame: s along the column radial at jackscrew.angle, t counter-clockwise; z_S unless stated (z_S = z_A + 60).
Sub-step 3a2 (2026-12-07): material pick CF-PC for every printed part (R2-8, the Engineer), bottom bracket with a gusseted
torsion box (R2-8), top bracket blades 4 mm, base re-layout from base_layout.py (R2-7: candidates scored here with the frame FE,
column-foot fixity from the base grillage), receiver seat steel deleted (Design Notes 28).
Re-runs unattended: python research/quinn/cr_scratch/step12.4_layout/r2_layout.py (imports base_layout.py beside it)
"""
import copy
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SK = ROOT / "docs" / "sketches"
S3D = ROOT / "research" / "quinn" / "sketch3d"
sys.path.insert(0, str(SK))
import check_stack as C  # noqa: E402
import sketch_loader as L  # noqa: E402
sys.path.insert(0, str(HERE))
import base_layout as BL  # noqa: E402

LAYOUT_MD = ROOT / "research" / "quinn" / "cr_scratch" / "step12.4_engineer_layout.md"
PK_YAML = ROOT / "research" / "quinn" / "cr_scratch" / "step12.4_systems" / "printed_keys.yaml"
DES = "research/quinn/cr_scratch/step12.4_engineer_layout.md"
SE3B = "research/quinn/cr_scratch/step12.4_systems_engineer_brackets.md"
SCRIPT = "research/quinn/cr_scratch/step12.4_layout/r2_layout.py"
POSES = ("load", "start", "capture_end", "park", "top_stop")
COL = {"a": 1, "b": 0, "c": 2}
SEAN_PREFIX = ("frame_upper.", "ring.", "jackscrew.", "descent.", "base.", "guide.", "frame.", "icd.", "bolt_down.")
G = 10.0                                   # S6 neighbour g_min (DECLARED, Manager open section 2)
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def leaf(value, unit, source, status, expr=None):
    d = {"value": value, "unit": unit, "source": source, "status": status}
    if expr:
        d["expr"] = expr
    return d


def layered(*ovls):
    P = L.Params()
    for o in ovls:
        P.leaves = {**P.leaves, **o}
    return P


OVL13 = L.flatten(L.load_yaml(S3D / "proposed_overlay_12.3.yaml"))
P13 = layered(OVL13)
g13 = P13.get

# ---------------------------------------------------------------- printed keys (3b) or seeds
SEEDS = {"material": "Prusament PETG", "orientation": "load plane in XY", "E_xy": 1500.0, "E_z": 1400.0, "creep_factor": 0.65,
         "load_duration_factor": 0.8519, "k_rot_flange_oop": 1.539e7, "k_rot_flange_twist": 1.335e7, "k_rot_flange_twist_2blk": 1.3825e8,
         "k_rot_insert": 1.288e8, "k_rot_through": 1.288e8, "design_temperature": 30.0, "flange_thickness": 10.0}
PRINTED = {}
if PK_YAML.is_file():
    raw = yaml.safe_load(PK_YAML.read_text(encoding="utf-8"))
    for k, v in (raw.get("printed") or {}).items():
        if k != "candidates" and isinstance(v, dict) and "value" in v:
            PRINTED[f"printed.{k}"] = v
    for k, v in (raw.get("stabilizer") or {}).items():
        PRINTED[f"stabilizer.{k}"] = v
    PK_SRC = "3b printed_keys.yaml"
    # R2-8 (human 2026-12-07: the Engineer picks the material per part): CF-PC for every printed structural part
    MAT_PICK = "pccf"
    for k, v in (((raw.get("printed") or {}).get("candidates") or {}).get(MAT_PICK) or {}).items():
        lf = copy.deepcopy(v)
        lf["source"] = (f"R2-8 material pick (the Engineer, 2026-12-07): CF-PC for the top bracket, bottom bracket and base node brackets "
                        f"(E 1.7x PETG at 1 h, creep factor 0.80 against 0.65, HDT 114 C); 3b candidates.{MAT_PICK}; ") + str(lf.get("source", ""))
        PRINTED[f"printed.{k}"] = lf
    PK_SRC = f"3b printed_keys.yaml candidates.{MAT_PICK} (CF-PC, R2-8 pick)"
else:
    PRINTED = {f"printed.{k}": leaf(v, "", "ASSUMED-seed (3b YAML absent)", "ASSUMED") for k, v in SEEDS.items()}
    PK_SRC = "ASSUMED-seed"
say("printed keys from", PK_SRC, {k: PRINTED[k]["value"] for k in PRINTED if not isinstance(PRINTED[k]["value"], str)})


def pk(k):
    return PRINTED[f"printed.{k}"]["value"]


E_XY, E_Z, F1H, CREEP = pk("E_xy"), pk("E_z"), pk("load_duration_factor"), pk("creep_factor")
TF = pk("flange_thickness")
G_XY = E_XY * F1H / 2.76                  # shear modulus in the layer plane, E / 2(1 + nu), nu 0.38 (ASSUMED)
G_ZX = E_Z * F1H / 2.76                   # shear across layers (torsion-box walls cut by the layers), same nu (ASSUMED, conservative)

# ---------------------------------------------------------------- R1 build, column c (MEASURED)
R1S = {}
for p in POSES:
    d = json.loads((S3D / "out" / f"solids_{p}.json").read_text(encoding="utf-8"))
    R1S[p] = {"tip": d["tip_z_S"], "parts": {}}
    for s in d["solids"]:
        b = s["bbox"]
        R1S[p]["parts"][s["id"]] = {"s": [-b[4], -b[1]], "t": [b[0], b[3]], "z": [b[2], b[5]], "moves": s["moves"]}
c_ld = R1S["load"]["parts"]
STACK_IDS = ["screw_c", "screw_end_c", "nut_housing_c", "stop_sleeve_c", "guide_c", "bracket_guide_c", "anchor_c", "bracket_anchor_c",
             "liftmotor_c", "coupling_c", "coupling_sleeve_c", "loadcell_c", "loadcell_clamp_c", "loadcell_clamp_low_c", "loadcell_foot_c",
             "loadcell_seat_c", "loadcell_seat_leg_c"]
MEAS = {i: c_ld[i] for i in STACK_IDS + ["ring", "drill_bevel", "frame_upper_c", "descent_arm_c", "descent_stop_post_c", "descent_stop_c",
                                         "foot_plate_c", "camera", "stabilizer_ring", "wingnut", "rail_c", "carriage_c", "ring_ear_c"] if i in c_ld}
say("R1 column c extents at load (s, t, z_S):", json.dumps({i: [v["s"], v["t"], v["z"]] for i, v in MEAS.items()}))

# ---------------------------------------------------------------- R1 constants (keys, DECLARED in params)
R0 = g13("frame_upper.radius")
HALF = g13("profile.width") / 2
RH, RW = g13("guide.rail_height"), g13("guide.rail_width")
CH, CH1, CW, CL = g13("guide.carriage_height"), g13("guide.carriage_h1"), g13("guide.carriage_width"), g13("guide.carriage_length")
PITCH = g13("guide.stab_block_pitch")
MARGIN, OT = g13("guide.rail_end_margin"), g13("jackscrew.top_stop_overtravel")
RJ = g13("jackscrew.pitch_radius")
SCREW_R = g13("jackscrew.nominal") / 2
HOUS_R, HOUS_H = g13("ring.nut_housing_od") / 2, g13("ring.nut_housing_height")
RING_RB, RING_T, RING_POS = g13("ring.r_base"), g13("ring.thickness"), g13("ring.position_above_tip")
SP_, ST_T = g13("stabilizer.position_above_tip"), g13("stabilizer.ring_thickness")
ZOFF = g13("jig.datum_a_above_floor")
PARK_TIP = g13("upper.park_z") + ZOFF
START_TIP = g13("stop.start_z")[0] + ZOFF
RING_MID_PARK = PARK_TIP + RING_POS + RING_T / 2
STAB_MID_PARK = PARK_TIP + SP_
ANCHOR_TOP = g13("jackscrew.anchor_z") + g13("jackscrew.anchor_allowance") + ZOFF
MOTOR_BOT = MEAS["liftmotor_c"]["z"][0]
SEATLEG_BOT = MEAS["loadcell_seat_leg_c"]["z"][0]
FOOT_TOP = MEAS["foot_plate_c"]["z"][1]
BGUIDE_BOT = MEAS["bracket_guide_c"]["z"][0]
ANCHOR_SMAX = MEAS["anchor_c"]["s"][1]
say(f"datums z_S: park tip {PARK_TIP}, start tip {START_TIP}, ring mid park {RING_MID_PARK}, stab mid park {STAB_MID_PARK}, anchor top {ANCHOR_TOP}, "
    f"lift-motor bottom {MOTOR_BOT}, seat-leg bottom {SEATLEG_BOT}, foot-plate top {FOOT_TOP}, bracket_guide bottom {BGUIDE_BOT}")

# ---------------------------------------------------------------- 1. R2-6 sizing: radius bounds
def rail_s(R):
    return [R - HALF - RH, R - HALF]


def block_s(R):
    return [R - HALF - CH, R - HALF - CH1]


ring_at_rail_edge = math.sqrt(RING_RB ** 2 - (RW / 2) ** 2)
BOUNDS = {
    "ring rim (r_base) vs inboard rail, g 10": RING_RB + G + HALF + RH,
    "ring rim at the rail edge (t 7.5) vs rail, g 10": ring_at_rail_edge + G + HALF + RH,
    "nut housing (s_max r_j + 25) vs rail, g 10": RJ + HOUS_R + G + HALF + RH,
    "screw (r_j + 7) vs top-bracket flange face, g 10, flange t_f": RJ + SCREW_R + G + TF + HALF + CH,
    "anchor s_max vs rail, T12.4-5 pure-s (only if the rail shares z with the anchor)": ANCHOR_SMAX + G + HALF + RH,
    "nut housing vs top-bracket flange at any z (a = 0 possible)": RJ + HOUS_R + G + TF + HALF + CH,
}
for k, v in BOUNDS.items():
    say(f"R bound: {k}: {v:.2f}")
R_MIN = max(BOUNDS["ring rim (r_base) vs inboard rail, g 10"], BOUNDS["nut housing (s_max r_j + 25) vs rail, g 10"],
            BOUNDS["screw (r_j + 7) vs top-bracket flange face, g 10, flange t_f"])
say(f"R_MIN with a > 0 = {R_MIN:.2f}")
screw_inner = MEAS["drill_bevel"]["s"][1] + G + HOUS_R
say(f"screw inner limit (drill bevel r {MEAS['drill_bevel']['s'][1]:.2f} + g + stop-sleeve r {HOUS_R}): r_j >= {screw_inner:.2f} (r_j {RJ})")

# ---------------------------------------------------------------- 2. stroke limits by option
A_MIN = HOUS_H / 2 + G + CL / 2            # lift block / flange below the nut housing, g 10
FLANGE_HALF = {1: 13 + 7, 2: PITCH / 2 + 13 + 7}   # printed flange half length over the 26 x 26 M4 rows, 7 edge (DECLARED)


def span(n):
    return (n - 1) * PITCH + CL


def t_up(a):
    """lift carriage bottom at capture_end >= anchor top + g (carriage and flange overlap the anchor in s)."""
    return RING_MID_PARK - a - CL / 2 - (ANCHOR_TOP + G)


def b_min_motor(n):
    """stab carriage hung b below the stabilizer: carriage / flange top at top_stop <= lift-motor bottom - g."""
    return STAB_MID_PARK + OT - (MOTOR_BOT - G - max(FLANGE_HALF[n], span(n) / 2))


def b_min_seatleg(n):
    """T12.4-5 pure-s variant: rail top <= load-cell seat-leg bottom."""
    return STAB_MID_PARK + OT + span(n) / 2 + MARGIN - SEATLEG_BOT


def t_low(b, n):
    """stab carriage bottom at capture_end >= foot plate top + g."""
    return STAB_MID_PARK - b - span(n) / 2 - (FOOT_TOP + G)


def hb_height(b, n):
    """bottom bracket printed height: stabilizer underside to the flange bottom."""
    return b - ST_T / 2 + FLANGE_HALF[n]


OPT = {}
# (a) Manager: R 285, a > 0
OPT["a285"] = {"R": 285.0, "a": A_MIN, "flange_screw_gap": block_s(285.0)[0] - TF - (RJ + SCREW_R), "note": "top-bracket flange face 5.0 from the screw"}
# (a') recommended: R 290, a = A_MIN, split rail runs, stab carriage two blocks hung below
for nm, n, rule in (("a290_2blk", 2, "motor"), ("a290_1blk_pures", 1, "seatleg"), ("a290_2blk_pures", 2, "seatleg")):
    bmin = b_min_motor(n) if rule == "motor" else max(b_min_motor(n), b_min_seatleg(n))
    OPT[nm] = {"R": 290.0, "a": A_MIN, "n_stab": n, "b_min": bmin, "T_up": t_up(A_MIN), "T_low": t_low(bmin, n),
               "T": min(t_up(A_MIN), t_low(bmin, n)), "bracket_h": hb_height(bmin, n), "rule": rule}
# (c) R 298 a = 0: flange vs housing
OPT["c298"] = {"R": 298.0, "flange_housing_gap": block_s(298.0)[0] - TF - (RJ + HOUS_R), "note": "a = 0 puts the flange 0.0 from the nut housing; a >= 55.7 again"}
# (c') R 308, a set by bracket_guide (rail top < bracket_guide bottom)
a308 = RING_MID_PARK + OT + CL / 2 + MARGIN - BGUIDE_BOT
OPT["c308"] = {"R": 308.0, "a": a308, "T_up": t_up(a308), "T_low": t_low(b_min_motor(2), 2), "T": min(t_up(a308), t_low(b_min_motor(2), 2))}
# (b) R 274, stacks beside the rail (tangential offset), single 1200 rail, stab carriage above the stabilizer at b 300, a 0
S_SEP = RING_POS + RING_T / 2 - SP_
for n in (1, 2):
    OPT[f"b274_{n}blk"] = {"R": R0, "a": 0.0, "b_above": 300.0, "n_stab": n,
                           "T": g13("guide.kit_rail_length") - OT - 2 * MARGIN - (S_SEP - 0.0 - 300.0) - CL / 2 - span(n) / 2,
                           "tangential_offset": HOUS_R + CW / 2 + G}
# single rail with stab carriage above the stabilizer (the rail must stay above the anchor): Concept A
for n in (1, 2):
    OPT[f"single_above_{n}blk"] = {"R": 290.0, "b_above": 300.0, "T": STAB_MID_PARK + 300.0 - span(n) / 2 - (ANCHOR_TOP + G)}
say("options", json.dumps({k: {kk: (round(vv, 2) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in OPT.items()}))

# ---------------------------------------------------------------- 2b. gate 3g (human, 2026-12-07): capture max 500; lift stack moves UP by D_STACK
CAPTURE_MAX = 500.0
ANCHOR_TOP0, MOTOR_BOT0, SEATLEG_BOT0 = ANCHOR_TOP, MOTOR_BOT, SEATLEG_BOT
CAPTURE_R1STACK = START_TIP - (PARK_TIP - t_up(A_MIN))
D_STACK = round(CAPTURE_R1STACK - CAPTURE_MAX, 4)
ANCHOR_TOP, MOTOR_BOT, SEATLEG_BOT = ANCHOR_TOP0 + D_STACK, MOTOR_BOT0 + D_STACK, SEATLEG_BOT0 + D_STACK
STACK_UP = ["screw_end_c", "anchor_c", "bracket_anchor_c", "liftmotor_c", "coupling_c", "coupling_sleeve_c", "loadcell_c", "loadcell_clamp_c",
            "loadcell_clamp_low_c", "loadcell_foot_c", "loadcell_seat_c", "loadcell_seat_leg_c", "descent_arm_c"]
MEAS = copy.deepcopy(MEAS)
for i in STACK_UP:
    MEAS[i]["z"] = [MEAS[i]["z"][0] + D_STACK, MEAS[i]["z"][1] + D_STACK]
MEAS["screw_c"]["z"] = [MEAS["screw_c"]["z"][0] + D_STACK, MEAS["screw_c"]["z"][1]]   # screw top (guide) fixed; bar shortens by D_STACK
say(f"gate 3g: capture with the R1 stack {CAPTURE_R1STACK:.4f}; stack shift up D_STACK {D_STACK:.4f}; anchor top {ANCHOR_TOP0} -> {ANCHOR_TOP:.4f}, "
    f"lift-motor bottom {MOTOR_BOT0} -> {MOTOR_BOT:.4f}, seat-leg bottom {SEATLEG_BOT0} -> {SEATLEG_BOT:.4f} (z_S)")

# ---------------------------------------------------------------- 3. recommended layout (a'): R 290, two rail runs
R = 290.0
A = A_MIN
NB = 2
B = 235.0                                   # DECLARED (R1 stack basis b_min 233.24); after the 3g stack shift b_min is lower, b kept
STROKE = round(t_up(A), 4)
T_LOW = t_low(B, NB)
assert B >= b_min_motor(NB) and T_LOW >= STROKE and hb_height(B, NB) <= 300.0
CAPTURE = START_TIP - (PARK_TIP - STROKE)
assert abs(CAPTURE - CAPTURE_MAX) < 1e-3, CAPTURE
TIP = {"load": PARK_TIP, "start": START_TIP, "capture_end": PARK_TIP - STROKE, "park": PARK_TIP, "top_stop": PARK_TIP + OT}
RAIL_UP = [RING_MID_PARK - A - CL / 2 - STROKE - MARGIN, RING_MID_PARK + OT - A + CL / 2 + MARGIN]
RAIL_LO = [STAB_MID_PARK - STROKE - B - span(NB) / 2 - MARGIN, STAB_MID_PARK + OT - B + span(NB) / 2 + MARGIN]
LAY = {"R": R, "a": A, "b": B, "n_lift": 1, "n_stab": NB, "stroke": STROKE, "capture": CAPTURE, "T_low_limit": T_LOW,
       "lower_margin": T_LOW - STROKE, "b_min": b_min_motor(NB), "rail_up_z_S": RAIL_UP, "rail_up_len": RAIL_UP[1] - RAIL_UP[0],
       "rail_low_z_S": RAIL_LO, "rail_low_len": RAIL_LO[1] - RAIL_LO[0], "tips_z_S": TIP,
       "tie_r_out": R + HALF + (g13("frame_upper.tie_plate_r_out") - (R0 + HALF)), "column_outer": R + HALF,
       "base_frame_overhang_c": R + HALF - g13("icd.footprint_y") / 2, "d_stack": D_STACK, "anchor_top_z_S": ANCHOR_TOP, "motor_bottom_z_S": MOTOR_BOT,
       "rail_up_bottom_over_anchor": RAIL_UP[0] - ANCHOR_TOP, "rail_low_top_under_motor": MOTOR_BOT - RAIL_LO[1],
       "screw_bar_drawn": MEAS["guide_c"]["z"][1] - MEAS["screw_end_c"]["z"][0]}
say("layout", json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in LAY.items()}))

# ---------------------------------------------------------------- part boxes in column frame (s, t, z) at a pose
BS = block_s(R)
FL_S = [BS[0] - TF, BS[0]]
TOPB_T = math.sqrt(RING_RB ** 2 - 0) and 59.7   # foot outer t: 10 inside the descent pad edge t 69.7 (MEASURED pad t_min)
PAD_TMIN = MEAS["descent_stop_c"]["t"][0]
TOPB_T = PAD_TMIN - G
FOOT_T = [HOUS_R + G, TOPB_T]
FOOT_S = [190.0, math.sqrt(RING_RB ** 2 - TOPB_T ** 2)]
BB_S = [125.0, 163.0]   # body s: 125 (wingnut r 115 + g), 163 (descent arm s_min 173.8 - g, lift stack s_min 174 - g)
BB_T = MEAS["descent_stop_c"]["t"][0] - G   # 59.7: g inside the descent post / pad t
CAM = MEAS["camera"]
DR = R - R0                                  # column-side parts move with the column
# R2-8 bottom bracket: the crank becomes a gusseted torsion box over the free z band (DECLARED, the Engineer)
CR_UP = B - b_min_motor(NB)                  # box top rises to the line g under the lift motor at top_stop (81.2 above the carriage top)
CR_DOWN = 20.0                               # box bottom 20 below the flange: printed bounding box <= 300 (DECLARED)


def parts(p):
    """dict id -> (kind, geom, z). kind 'box': (s0, s1, t0, t1); 'cyl': (sc, tc, r)."""
    tip = TIP[p]
    rm, sm = tip + RING_POS + RING_T / 2, tip + SP_
    out = {}
    # fixed R1 stack (MEASURED), column-side load-cell parts shifted with the column (+DR)
    for i in STACK_IDS:
        m = MEAS[i]
        sh = DR if i in ("loadcell_seat_c", "loadcell_seat_leg_c", "loadcell_clamp_c", "loadcell_clamp_low_c") else 0.0
        s0, s1 = m["s"][0] + sh, m["s"][1] + sh
        if i == "loadcell_c":
            s0, s1 = s0 + DR, s1 + DR
        if i == "bracket_guide_c":
            s1 = R - HALF
        if i in ("nut_housing_c",):
            continue
        if i in ("screw_c", "screw_end_c", "stop_sleeve_c", "guide_c"):
            out[i] = ("cyl", (RJ, 0.0, (m["s"][1] - m["s"][0]) / 2), m["z"])
        else:
            out[i] = ("box", (s0, s1, m["t"][0], m["t"][1]), m["z"])
    out["nut_housing_c"] = ("cyl", (RJ, 0.0, HOUS_R), [rm - HOUS_H / 2, rm + HOUS_H / 2])
    out["ring"] = ("cyl", (0.0, 0.0, RING_RB), [rm - RING_T / 2, rm + RING_T / 2])
    out["frame_upper_c"] = ("box", (R - HALF, R + HALF, -HALF, HALF), MEAS["frame_upper_c"]["z"])
    out["foot_plate_c"] = ("box", (R + HALF - g13("frame_upper.foot_c_plate_y"), R + HALF, -g13("frame_upper.foot_c_plate_x") / 2, g13("frame_upper.foot_c_plate_x") / 2), MEAS["foot_plate_c"]["z"])
    da = MEAS["descent_arm_c"]
    out["descent_arm_c"] = ("box", (da["s"][0], da["s"][1] + DR, da["t"][0], da["t"][1]), da["z"])
    pad_top = RING_MID_PARK - STROKE - RING_T / 2
    out["descent_stop_c"] = ("box", (*MEAS["descent_stop_c"]["s"], *MEAS["descent_stop_c"]["t"]), [pad_top - g13("stop.pad_thickness"), pad_top])
    out["descent_stop_post_c"] = ("box", (*MEAS["descent_stop_post_c"]["s"], *MEAS["descent_stop_post_c"]["t"]), [da["z"][1], pad_top - g13("stop.pad_thickness")])
    out["wingnut"] = ("cyl", (0.0, 0.0, MEAS["wingnut"]["s"][1]), MEAS["wingnut"]["z"])
    out["camera"] = ("box", (*CAM["s"], *CAM["t"]), [sm - ST_T / 2 - (CAM["z"][1] - CAM["z"][0]), sm - ST_T / 2])
    out["stabilizer_ring"] = ("cyl", (0.0, 0.0, MEAS["stabilizer_ring"]["s"][1]), [sm - ST_T / 2, sm + ST_T / 2])
    out["drill_bevel"] = ("cyl", (0.0, 0.0, MEAS["drill_bevel"]["s"][1]), [tip + (MEAS["drill_bevel"]["z"][0] - R1S["load"]["tip"]), tip + (MEAS["drill_bevel"]["z"][1] - R1S["load"]["tip"])])
    # R2 parts
    out["rail_c"] = ("box", (*rail_s(R), -RW / 2, RW / 2), RAIL_UP)
    out["rail_low_c"] = ("box", (*rail_s(R), -RW / 2, RW / 2), RAIL_LO)
    lc = rm - A
    out["carriage_c"] = ("box", (*BS, -CW / 2, CW / 2), [lc - CL / 2, lc + CL / 2])
    out["top_bracket_c:flange"] = ("box", (FL_S[0], FL_S[1], -TOPB_T, TOPB_T), [lc - CL / 2, rm - HOUS_H / 2 - G])
    for sg, nm in ((1, "p"), (-1, "n")):
        t0, t1 = sorted((sg * FOOT_T[0], sg * FOOT_T[1]))
        out[f"top_bracket_c:foot_{nm}"] = ("box", (FOOT_S[0], FL_S[0], t0, t1), [rm - HOUS_H / 2 - G, rm - RING_T / 2])
    sc = sm - B
    out["stab_carriage_c"] = ("box", (*BS, -CW / 2, CW / 2), [sc - span(NB) / 2, sc + span(NB) / 2])
    out["bottom_bracket_c:flange_crank"] = ("box", (BB_S[0], FL_S[1], -BB_T, BB_T), [sc - FLANGE_HALF[NB] - CR_DOWN, sc + span(NB) / 2 + CR_UP])
    out["bottom_bracket_c:body"] = ("box", (BB_S[0], BB_S[1], -BB_T, BB_T), [sc + span(NB) / 2 + CR_UP, sm - ST_T / 2 - (CAM["z"][1] - CAM["z"][0]) - G])
    for sg, nm in ((1, "p"), (-1, "n")):
        t0, t1 = sorted((sg * (CAM["t"][1] + G), sg * BB_T))
        out[f"bottom_bracket_c:foot_{nm}"] = ("box", (BB_S[0], BB_S[1], t0, t1), [sm - ST_T / 2 - (CAM["z"][1] - CAM["z"][0]) - G, sm - ST_T / 2])
    return out


def plan_d(a, b):
    ka, ga = a
    kb, gb = b
    if ka == "box" and kb == "box":
        ds = max(gb[0] - ga[1], ga[0] - gb[1], 0.0)
        dt = max(gb[2] - ga[3], ga[2] - gb[3], 0.0)
        return math.hypot(ds, dt)
    if ka == "cyl" and kb == "cyl":
        return max(math.hypot(ga[0] - gb[0], ga[1] - gb[1]) - ga[2] - gb[2], 0.0)
    if ka == "cyl":
        a, b = b, a
        ka, ga, kb, gb = kb, gb, ka, ga
    ds = max(ga[0] - gb[0], gb[0] - ga[1], 0.0)
    dt = max(ga[2] - gb[1], gb[1] - ga[3], 0.0)
    inside = ds == 0 and dt == 0
    if inside:
        return 0.0
    return max(math.hypot(ds, dt) - gb[2], 0.0)


def dist(a, b):
    dp = plan_d((a[0], a[1]), (b[0], b[1]))
    dz = max(b[2][0] - a[2][1], a[2][0] - b[2][1], 0.0)
    return math.hypot(dp, dz) if (dp > 0 and dz > 0) else max(dp, dz)


NEW = ["rail_c", "rail_low_c", "carriage_c", "top_bracket_c", "stab_carriage_c", "bottom_bracket_c"]
DESIGNED = {("carriage_c", "rail_c"), ("stab_carriage_c", "rail_low_c"), ("carriage_c", "top_bracket_c"), ("stab_carriage_c", "bottom_bracket_c"),
            ("ring", "top_bracket_c"), ("bottom_bracket_c", "stabilizer_ring"), ("frame_upper_c", "rail_c"), ("frame_upper_c", "rail_low_c"),
            ("loadcell_c", "frame_upper_c"), ("bracket_guide_c", "frame_upper_c"), ("descent_stop_c", "ring")}
CLR = {}
for p in POSES:
    pt = parts(p)
    grp = {}
    for k, v in pt.items():
        grp.setdefault(k.split(":")[0], []).append(v)
    for n in NEW:
        for o, vs in grp.items():
            if o == n or tuple(sorted((n, o))) in {tuple(sorted(x)) for x in DESIGNED} or (o in NEW and NEW.index(o) < NEW.index(n)):
                continue
            d = min(dist(x, y) for x in grp[n] for y in vs)
            key = tuple(sorted((n, o)))
            if key not in CLR or d < CLR[key][0]:
                CLR[key] = (d, p)
low = sorted(((v[0], k, v[1]) for k, v in CLR.items()), key=lambda x: x[0])
say("least clearances of new parts (analytic, column c):")
for d, k, p in low[:30]:
    say(f"  {k[0]:22s} {k[1]:24s} {d:8.2f} at {p}")
BAD = [(k, d, p) for d, k, p in low if d < G - 1e-6 and not (k == ("carriage_c", "frame_upper_c") or k == ("frame_upper_c", "stab_carriage_c"))]
say("pairs below g_min 10 (excluding the designed 4.3 block over the column face):", BAD)
assert not BAD, BAD

# T12.4-5 pure-s check (signed rule) and the (s, t) footprint check, both rails
T125 = {}
for p in POSES:
    pt = parts(p)
    for rid in ("rail_c", "rail_low_c"):
        r = pt[rid]
        for i in STACK_IDS:
            k, gm, z = pt[i]
            if not (z[0] < r[2][1] - 1e-6 and r[2][0] + 1e-6 < z[1]):
                continue
            smax = gm[1] if k == "box" else gm[0] + gm[2]
            pure = smax + G <= r[1][0] + 1e-6
            phys = dist(pt[i], r)
            T125.setdefault((rid, i), {"pure_s_ok": pure, "s_max": smax, "phys": phys, "pose": p})
say("T12.4-5 rows (rail shares z with a stack part):", {f"{k[0]}/{k[1]}": v for k, v in T125.items()})

# gate 3g: moved stack and descent parts against every moving part (R2 movers + R1 moving solids shifted to the R2 tips; axis-symmetric bboxes as cylinders)
R1_GONE = ("ring_ear", "stab_ear", "stab_plate", "stab_post", "stab_top", "carriage_", "stab_carriage_", "nut_housing_c", "ring", "stabilizer_ring", "camera", "drill_bevel")
FIXED_CHK = [i for i in STACK_IDS if i != "nut_housing_c"] + ["descent_arm_c", "descent_stop_post_c", "descent_stop_c", "rail_c", "rail_low_c", "frame_upper_c"]
MOV_R2 = ["ring", "nut_housing_c", "carriage_c", "top_bracket_c", "stab_carriage_c", "bottom_bracket_c", "stabilizer_ring", "camera", "drill_bevel"]
DESIGNED_MV = {("descent_stop_c", "ring"), ("screw_c", "ring"), ("stop_sleeve_c", "nut_housing_c"), ("stop_sleeve_c", "ring"), ("rail_c", "carriage_c"), ("rail_low_c", "stab_carriage_c"), ("screw_c", "nut_housing_c"),
               ("frame_upper_c", "carriage_c"), ("frame_upper_c", "stab_carriage_c")}
MV, MV_P = {}, {}
for p in POSES:
    pt = parts(p)
    grp = {}
    for k, v in pt.items():
        grp.setdefault(k.split(":")[0], []).append(v)
    dz = TIP[p] - R1S[p]["tip"]
    for sid, sp in R1S[p]["parts"].items():
        if not sp["moves"] or sid.startswith(R1_GONE) or sid in grp or sid.startswith(("nut_a", "nut_b", "nut_c", "rod")):
            continue
        s0, s1, t0, t1 = sp["s"][0], sp["s"][1], sp["t"][0], sp["t"][1]
        z = [sp["z"][0] + dz, sp["z"][1] + dz]
        if abs(s0 + s1) < 1.0 and abs(t0 + t1) < 1.0:
            grp[sid] = [("cyl", (0.0, 0.0, max(s1, t1)), z)]
        else:
            grp[sid] = [("box", (s0, s1, t0, t1), z)]
    movers = [m for m in grp if m in MOV_R2 or m not in pt and m not in FIXED_CHK and m.split(":")[0] not in pt]
    for f in FIXED_CHK:
        if f not in grp:
            continue
        for m in movers:
            if (f, m) in DESIGNED_MV or m == f:
                continue
            d = min(dist(x, y) for x in grp[f] for y in grp[m])
            MV_P[(f, m, p)] = d
            if (f, m) not in MV or d < MV[(f, m)][0]:
                MV[(f, m)] = (d, p)
mv_low = sorted(((v[0], k, v[1]) for k, v in MV.items()), key=lambda x: x[0])
say("least clearances, fixed stack / descent / rails against moving parts (column c, after the 3g shift):")
for d, k, p in mv_low[:25]:
    say(f"  {k[0]:22s} {k[1]:24s} {d:8.2f} at {p}")
MV_BAD = [(k, round(d, 3), p) for d, k, p in mv_low if d < G - 1e-6]
say("fixed-vs-moving pairs below g_min 10:", MV_BAD)
LIMIT = min(((d, (f, m), p) for (f, m, p), d in MV_P.items() if p == "capture_end" and f in STACK_IDS and d < MV_P.get((f, m, "park"), 0.0) - 1e-6),
            key=lambda x: (round(x[0], 6), x[1][1] != "carriage_c"))
say("limiting pair (stack clearance that closes with stroke, least at capture_end):", LIMIT,
    "| ties:", [(f, m, round(d, 3)) for (f, m, p), d in MV_P.items() if p == "capture_end" and f in STACK_IDS and abs(d - LIMIT[0]) < 1e-6 and d < MV_P.get((f, m, "park"), 0.0) - 1e-6])

# ---------------------------------------------------------------- 4. brackets: geometry, bounding boxes, terms
TOPB = {"s": [FOOT_S[0], FL_S[1]], "t": [-TOPB_T, TOPB_T], "z_rel_ring_mid": [-A - CL / 2, -RING_T / 2]}
BOTB = {"s": [BB_S[0], FL_S[1]], "t": [-BB_T, BB_T], "z_rel_stab_mid": [-B - FLANGE_HALF[NB] - CR_DOWN, -ST_T / 2]}
BBOX = {"top_bracket": sorted([TOPB["s"][1] - TOPB["s"][0], TOPB["t"][1] - TOPB["t"][0], TOPB["z_rel_ring_mid"][1] - TOPB["z_rel_ring_mid"][0]]),
        "bottom_bracket": sorted([BOTB["s"][1] - BOTB["s"][0], BOTB["t"][1] - BOTB["t"][0], BOTB["z_rel_stab_mid"][1] - BOTB["z_rel_stab_mid"][0]])}
say("bracket bounding boxes (sorted edges, mm):", {k: [round(x, 2) for x in v] for k, v in BBOX.items()})
assert max(max(v) for v in BBOX.values()) <= 300.0 + 1e-6

# section and stiffness terms (per bracket, N/mm at the load plane)
# R2-8 bottom bracket (CF-PC): body box s 38 x t 119.4, walls WALL_B; torsion box (old crank) s 125 to 232 x t 119.4 over z from
# CR_DOWN below the flange to CR_UP above the carriage top, walls WALL_C, three t-z diaphragms (the gussets) at s 163, 195, 222.
W_BOX, D_BOX = 2 * BB_T, BB_S[1] - BB_S[0]
WALL_B, WALL_C, DIAPH = 10.0, 12.0, 6.0     # DECLARED


def box_I(d, w, wall):
    """closed rectangular box, depth d (in the bending direction... here s extent) x width w (t extent): I about the s axis."""
    return (d * w ** 3 - (d - 2 * wall) * (w - 2 * wall) ** 3) / 12


CAM_DROP = CAM["z"][1] - CAM["z"][0]
Z_FEET = ST_T / 2 + CAM_DROP + G                       # stabilizer mid-plane to the feet bottom / body top
Z_CRT = B - span(NB) / 2 - CR_UP                       # stabilizer mid-plane to the torsion-box top
I_FEET = D_BOX * W_BOX ** 3 / 12 - D_BOX * (2 * (CAM["t"][1] + G)) ** 3 / 12
I_T = box_I(D_BOX, W_BOX, WALL_B)                      # body box, bending in t
I_TC = box_I(FL_S[1] - BB_S[0], W_BOX, WALL_C)         # torsion-box zone, bending in t
I_S = (W_BOX * D_BOX ** 3 - (W_BOX - 2 * WALL_B) * (D_BOX - 2 * WALL_B) ** 3) / 12
SEGS = [(Z_FEET, Z_CRT, I_T), (Z_CRT, B, I_TC)]        # z from the stabilizer mid-plane; the feet above Z_FEET are the blades
# R2-8 radial flexure of the bottom bracket: each foot (|t| 35 to 59.7, beside the camera) is a 5 mm blade thin in s under an 8 mm bolting pad
BB_BLADE = {"thick_s": 5.0, "width_t": BB_T - (CAM["t"][1] + G), "height": CAM_DROP + G - 8.0}
kbb_shear = 2 * G_XY * BB_BLADE["thick_s"] * BB_BLADE["width_t"] / BB_BLADE["height"]
kbb_bend = 2 * 12 * E_XY * F1H * (BB_BLADE["thick_s"] * BB_BLADE["width_t"] ** 3 / 12) / BB_BLADE["height"] ** 3
K_BB_BLADES = 1 / (1 / kbb_shear + 1 / kbb_bend)
K_BB_RAD = 2 * 12 * E_XY * F1H * (BB_BLADE["width_t"] * BB_BLADE["thick_s"] ** 3 / 12) / BB_BLADE["height"] ** 3
FLEX_BODY = sum((z1 ** 3 - z0 ** 3) / 3 / Ii for z0, z1, Ii in SEGS) / (E_XY * F1H)   # cantilever from the carriage, load at the stabilizer
K_BODY = 1.0 / FLEX_BODY
CR_H = span(NB) / 2 + CR_UP + FLANGE_HALF[NB] + CR_DOWN
CR_L = FL_S[1] - (BB_S[0] + BB_S[1]) / 2
A_CR = (W_BOX - WALL_C) * (CR_H - WALL_C)
J_CR = 4 * A_CR ** 2 * WALL_C / (2 * ((W_BOX - WALL_C) + (CR_H - WALL_C)))
K_CRANK = G_ZX * J_CR / CR_L / B ** 2
# R1/3a crank for the record (PETG, 6 walls, 101.4 high): 640.8 N/mm
I_FOOT_B = D_BOX * (2 * BB_T) ** 3 / 12 - D_BOX * (2 * (CAM["t"][1] + G)) ** 3 / 12
BLADE = {"thick_s": 4.0, "width_t": FOOT_T[1] - FOOT_T[0], "height": HOUS_H / 2 + G - RING_T / 2}   # R2-8: 4 mm CF-PC keeps the 5 mm PETG radial stiffness
I_BL_T = BLADE["thick_s"] * BLADE["width_t"] ** 3 / 12
k_bl_shear = 2 * G_XY * BLADE["thick_s"] * BLADE["width_t"] / BLADE["height"]
k_bl_bend = 2 * 12 * E_XY * F1H * I_BL_T / BLADE["height"] ** 3
k_bl_rad = 2 * 12 * E_XY * F1H * (BLADE["width_t"] * BLADE["thick_s"] ** 3 / 12) / BLADE["height"] ** 3
KTH = g13("guide.carriage_ktheta") * 1000.0
KRAD, KRAIL = g13("guide.k_carriage_radial"), g13("guide.k_rail_mount")
terms_stab = {
    "carriage yaw couple, two blocks: (2 k_theta + k_radial p^2 / 2) / b^2": ((NB * KTH + (NB - 1) * KRAD * PITCH ** 2 / 2) / B ** 2, (0.7, 1.3)),
    "printed flange on two blocks, twist: printed.k_rot_flange_twist_2blk / b^2": (pk("k_rot_flange_twist_2blk") / B ** 2, (0.5, 1.5)),
    "body bending in t (box, torsion-box zone): 1 / sum(z^3 / 3 E I)": (K_BODY, (0.8, 1.2)),
    "radial-flexure foot blades (2), shear and bending in t": (K_BB_BLADES, (0.5, 1.5)),
    "torsion box (gusseted crank): G_zx J / L / b^2": (K_CRANK, (0.5, 2.0)),
    "stabilizer foot, through-bolts: E_z f1h I_foot / t_f / b^2": (E_Z * F1H * I_FOOT_B / TF / B ** 2, (0.5, 1.5)),
    "rail mounting": (KRAIL, (0.5, 2.0)),
    "carriage lateral": (KRAD, (0.7, 1.3)),
}
terms_ring = {
    "carriage yaw, one block: k_theta / a^2": (KTH / A ** 2, (0.7, 1.3)),
    "printed flange on one block, twist: printed.k_rot_flange_twist / a^2": (pk("k_rot_flange_twist") / A ** 2, (0.5, 1.5)),
    "radial-flexure blades (2), shear and bending in t": (1 / (1 / k_bl_shear + 1 / k_bl_bend), (0.5, 1.5)),
    "ring feet, through-bolts: printed.k_rot_through / a^2": (pk("k_rot_through") / A ** 2, (0.5, 1.5)),
    "rail mounting": (KRAIL, (0.5, 2.0)),
    "carriage lateral": (KRAD, (0.7, 1.3)),
}
say(f"bottom bracket R2-8: torsion box h {CR_H:.2f} (up {CR_UP:.2f}, down {CR_DOWN}), L {CR_L:.1f}, J {J_CR:.4g}, G_zx {G_ZX:.1f}; body segments z (from the stabilizer mid-plane) "
    f"{Z_FEET:.1f}-{Z_CRT:.1f} box I {I_T:.4g}, {Z_CRT:.1f}-{B} torsion-box zone I {I_TC:.4g}; foot blades {BB_BLADE} t {K_BB_BLADES:.1f}, radial {K_BB_RAD:.1f} N/mm")


def series(terms, which=None):
    return 1.0 / sum(1.0 / (k * (1.0 if which is None else band[which])) for k, band in terms.values())


KB = {"stab": [series(terms_stab, w) for w in (None, 0, 1)], "ring": [series(terms_ring, w) for w in (None, 0, 1)]}
for nm, (k, b) in terms_stab.items():
    say(f"  stab  {nm:72s} {k:12.1f} N/mm share {KB['stab'][0] / k * 100:5.1f} %")
for nm, (k, b) in terms_ring.items():
    say(f"  ring  {nm:72s} {k:12.1f} N/mm share {KB['ring'][0] / k * 100:5.1f} %")
say("per-bracket k (nominal, lo, hi):", {k: [round(x, 1) for x in v] for k, v in KB.items()})
K_RAD_BODY = 1 / (1 / K_BB_RAD + 1 / (3 * E_XY * F1H * I_S / ((Z_CRT - Z_FEET) ** 3)))
say(f"radial (s) stiffness: bottom bracket foot blades {K_BB_RAD:.1f} with the body in series {K_RAD_BODY:.1f} N/mm (3a: 114.8); top blades {k_bl_rad:.1f} N/mm "
    f"(3a 5 mm PETG: 1150.3)")

# ---------------------------------------------------------------- 5. frame FE (r1_layout.py frame_k, radius and lever generalised)
P_FE = P13
E_ST, I_COL, K_TOPROT = g13("frame_upper.member_E"), g13("frame_upper.member_I"), g13("frame_upper.top_restraint_plate")
Z_BASE = C.to_shop_floor(g13("base.plate_thickness") + g13("frame_upper.foot_plate_thickness"), P13)
Z_TIE = C.to_shop_floor(g13("frame_upper.top_tie_z"), P13)
ANG, SIDE = g13("jackscrew.angle"), g13("guide.rail_side")


def frame_k(Rr, heights, lever, kb_n, r_q, foot_krot=None, npts=60):
    zs = sorted(set([Z_BASE, Z_TIE] + list(np.linspace(Z_BASE, Z_TIE, npts)) + list(heights.values())))
    nn = len(zs)
    cols = list(COL.items())
    nd = 3 * 2 * nn * 2
    iT, iB = nd, nd + 3
    N = nd + 6
    K = np.zeros((N, N))

    def d(ci, pl, n, q):
        return ((ci * 2 + pl) * nn + n) * 2 + q
    EI = E_ST * I_COL
    for ci in range(3):
        for pl in range(2):
            for n in range(nn - 1):
                Ln = zs[n + 1] - zs[n]
                ke = EI / Ln ** 3 * np.array([[12, 6 * Ln, -12, 6 * Ln], [6 * Ln, 4 * Ln * Ln, -6 * Ln, 2 * Ln * Ln],
                                              [-12, -6 * Ln, 12, -6 * Ln], [6 * Ln, 2 * Ln * Ln, -6 * Ln, 4 * Ln * Ln]])
                ix = [d(ci, pl, n, 0), d(ci, pl, n, 1), d(ci, pl, n + 1, 0), d(ci, pl, n + 1, 1)]
                K[np.ix_(ix, ix)] += ke
            K[d(ci, pl, 0, 0), d(ci, pl, 0, 0)] += 1e15
            kf = 1e15 if foot_krot is None else (foot_krot[cols[ci][0]][pl] if isinstance(foot_krot, dict) else foot_krot)
            K[d(ci, pl, 0, 1), d(ci, pl, 0, 1)] += kf
            K[d(ci, pl, nn - 1, 1), d(ci, pl, nn - 1, 1)] += K_TOPROT
    PEN = 1e13
    for ci, (k, i) in enumerate(cols):
        th = math.radians(ANG[i])
        er = np.array([math.cos(th), math.sin(th)])
        et = SIDE[i] * np.array([-math.sin(th), math.cos(th)])
        p = Rr * er
        for pl, e in ((0, er), (1, et)):
            v = np.zeros(N)
            v[d(ci, pl, nn - 1, 0)] = 1.0
            v[iT:iT + 2] = -e
            v[iT + 2] = -(p[0] * e[1] - p[1] * e[0])
            K += PEN * np.outer(v, v)
        n = zs.index(heights[k])
        v = np.zeros(N)
        q = r_q * er
        v[iB:iB + 2] = et
        v[iB + 2] = q[0] * et[1] - q[1] * et[0]
        v[d(ci, 1, n, 0)] = -1.0
        v[d(ci, 1, n, 1)] = lever
        K += kb_n * np.outer(v, v)
    out = []
    for f in (np.array([1.0, 0, 0]), np.array([0, 1.0, 0])):
        F = np.zeros(N)
        F[iB:iB + 3] = f
        u = np.linalg.solve(K, F)
        out.append(1.0 / float(np.dot(f, u[iB:iB + 3])))
    return min(out)


R_Q = R - HALF - RH / 2


# ---------------------------------------------------------------- 5b. base re-layout (R2-7): column-foot fixity from the base grillage (base_layout.py)
BASE = BL.evaluate(R)
FOOT = {band: BASE[BL.PICK]["krot"][band] for band in ("nom", "lo", "hi")}     # {col: (k_radial, k_tangential)} N mm/rad


def path_k(kind, Rr=R, a=A, b=B, kb=None, foot_krot="base"):
    if isinstance(foot_krot, str):
        foot_krot = FOOT[foot_krot] if foot_krot in FOOT else (FOOT["nom"] if foot_krot == "base" else None)
    res = {}
    for p in POSES:
        if kind == "stab":
            h, lever = TIP[p] + SP_ - b, -b
        else:
            h, lever = TIP[p] + RING_POS + RING_T / 2 - a, -a
        res[p] = frame_k(Rr, {k: h for k in COL}, lever, KB[kind][0] if kb is None else kb, Rr - HALF - RH / 2, foot_krot)
    return res, min(res, key=res.get)


# candidate scoring: path k (worst pose) at nominal and low band with each candidate's foot fixity
CAND_K = {}
for nm, r_ in BASE.items():
    CAND_K[nm] = {}
    for kind in ("stab", "ring"):
        nomk = min(path_k(kind, foot_krot=r_["krot"]["nom"])[0].values()) / 1000
        lok = min(path_k(kind, kb=KB[kind][1], foot_krot=r_["krot"]["lo"])[0].values()) / 1000
        CAND_K[nm][kind] = [round(nomk, 4), round(lok, 4)]
    say(f"base candidate {nm}: path k (nominal, low band) N/um {CAND_K[nm]}; feet {[(k, v['bolts_in_slots']) for k, v in r_['feet'].items()]}; "
        f"foot variants {r_['foot_variants']}; members {r_['members']}; cut total {r_['cut_total']}; odd joints {r_['cd']['odd_joints']}")
SMIN = g13("stabilizer.stiffness_min")
ELIG = {nm: r_ for nm, r_ in BASE.items() if r_["all_bolts_in_slots"] and min(CAND_K[nm]["stab"][1], CAND_K[nm]["ring"][1]) >= SMIN}
RANK = sorted(ELIG, key=lambda nm: (ELIG[nm]["foot_variants"], ELIG[nm]["cut_total"], ELIG[nm]["cd"]["odd_joints"], -min(CAND_K[nm]["stab"][0], CAND_K[nm]["ring"][0])))
say("base candidates eligible (all foot bolts in slots, both paths >= 0.143 at the low band):", list(ELIG), "| rank (foot variants, cut total, odd joints, k):", RANK)
assert RANK and RANK[0] == BL.PICK, (RANK, BL.PICK)

PF = g13("guide.path_factor")
STIFF = {}
for kind in ("stab", "ring"):
    res, worst = path_k(kind)
    kfac = PF * KB[kind][0]
    k_eq = 1.0 / (1.0 / res[worst] - 1.0 / kfac)
    lo = path_k(kind, kb=KB[kind][1], foot_krot="lo")[0][worst]
    hi = path_k(kind, kb=KB[kind][2], foot_krot="hi")[0][worst]
    rigid = path_k(kind, kb=1e12)[0][worst]
    rigid_feet = path_k(kind, foot_krot=None)[0][worst]
    rigid_both = path_k(kind, kb=1e12, foot_krot=None)[0][worst]
    rigid274 = path_k(kind, Rr=R0, kb=1e12, foot_krot=None)[0][worst]
    # long-term (1000 h) moduli on the printed terms: the link carries the weight, so this bounds a sustained lateral case only
    STIFF[kind] = {"by_pose_N_per_mm": {p: round(v, 1) for p, v in res.items()}, "worst_pose": worst, "k_N_per_um": res[worst] / 1000,
                   "lo": lo / 1000, "hi": hi / 1000, "bracket_N_per_mm": KB[kind][0], "three_brackets_N_per_mm": kfac,
                   "frame_rigid_brackets_N_per_mm": rigid, "rigid_feet_N_per_um": rigid_feet / 1000, "frame_rigid_brackets_rigid_feet_N_per_mm": rigid_both,
                   "frame_rigid_R274_rigid_feet_N_per_mm": rigid274, "frame_equiv_N_per_mm": k_eq,
                   "drift_um_100N": 100.0 / res[worst] * 1000, "drift_lo_hi_um": [100.0 / hi * 1000, 100.0 / lo * 1000]}
    say(kind, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in STIFF[kind].items()}))

# requirement basis: stabilizer.stiffness_min on both paths (orchestrator ruling, 3g 2026-12-07: no requirement split)
BASES = {"stabilizer.stiffness_min": g13("stabilizer.stiffness_min")}
CHECK = {f"{path} vs {bn}": {"k": STIFF[kk]["k_N_per_um"], "min": bv, "pass": STIFF[kk]["k_N_per_um"] >= bv, "lo_pass": STIFF[kk]["lo"] >= bv}
         for path, kk in (("stabilizer-to-frame", "stab"), ("ring-to-frame", "ring")) for bn, bv in BASES.items()}
say("requirement checks:", json.dumps(CHECK))

# per-bracket need for 0.143 on the stabilizer path (bisection on kb)
def need_kb(kind, target):
    lo_, hi_ = 1.0, 1e6
    for _ in range(30):
        mid = math.sqrt(lo_ * hi_)
        k = path_k(kind, kb=mid)[0]
        if min(k.values()) / 1000 >= target:
            hi_ = mid
        else:
            lo_ = mid
    return hi_


NEED = {"stab_0.143": need_kb("stab", g13("stabilizer.stiffness_min")), "ring_0.143": need_kb("ring", g13("stabilizer.stiffness_min"))}
say("per-bracket need (N/mm):", {k: round(v, 1) for k, v in NEED.items()})
LONG = {kind: series({k: (v[0] * (CREEP / F1H if "printed" in k or "body" in k or "crank" in k or "foot" in k or "blades" in k else 1.0), v[1])
                      for k, v in (terms_stab if kind == "stab" else terms_ring).items()}) for kind in ("stab", "ring")}
say("per-bracket k with 1000 h moduli on printed terms (N/mm):", {k: round(v, 1) for k, v in LONG.items()})

# ---------------------------------------------------------------- 6. candidate overlay keys (R2)
SRC = f"{DES} (The Engineer, 3a, {SCRIPT})"
OV = {}
OV["frame_upper.radius"] = leaf(R, "mm", f"R2-6: inboard rail with the top-bracket flange in front of the jack screw: r_j 205 + screw 7 + g 10 + printed flange 10 + "
                                f"profile.width / 2 30 + guide.carriage_height 28 = 290; ring rim / nut housing alone give 285 ({SRC} section 1)", "DECLARED")
OV["frame_upper.tie_plate_r_out"] = leaf(R + HALF + 6.0, "mm", "box tie ring outer radius: column outer face + 6 (R1 clearance 310 - 304 kept); Sean re-draws the box", "DERIVED",
                                         "frame_upper.radius + profile.width / 2 + 6")
OV["guide.type"] = leaf("HGR15 profile rail on the inboard face of each column (R2-1), two runs per column: upper run carries the lift ring carriage (one HGH15CA under a printed top bracket below the ring), "
                        "lower run carries the stabilizer carriage (two HGH15CA under a printed bottom bracket hung below the stabilizer); the lift stack (anchor, motor, load cell) sits between the runs; column tops in the box tie ring",
                        "", f"Detail 12.4 R2-1, R2-2; {SRC} section 2", "DECLARED")
OV["guide.rail_face"] = leaf("inboard", "", "R2-1 (human, 2026-12-06): rails on the face toward the drill axis", "DECLARED")
OV["guide.stack_clear"] = leaf(G, "mm", "g_min between the lift carriage / top bracket and the anchor at capture_end, and the flange and the nut housing (S6 neighbour g_min)", "DECLARED")
OV["guide.ring_bracket_offset"] = leaf(A, "mm", "a: lift carriage centre below the ring mid-plane; block and printed flange held g below the nut housing (they overlap it in s at R 290)", "DERIVED",
                                       "ring.nut_housing_height / 2 + guide.stack_clear + guide.carriage_length / 2")
OV["guide.stroke"] = leaf(STROKE, "mm", f"geometric limit: lift carriage bottom at capture_end = anchor top + guide.stack_clear (limit pair carriage_* / anchor_*, G 10); anchor set so capture = {CAPTURE_MAX:g} (gate 3g ruling 3, human, 2026-12-07)", "DERIVED",
                          "upper.park_z + ring.position_above_tip + ring.thickness / 2 - guide.ring_bracket_offset - guide.carriage_length / 2 - jackscrew.anchor_z - jackscrew.anchor_allowance - guide.stack_clear")
OV["guide.lift_block_count"] = leaf(1, "", "one HGH15CA per lift carriage (3b: one block holds at a <= 150)", "DECLARED")
OV["guide.stab_hang_offset"] = leaf(B, "mm", f"b: stabilizer carriage pair centre below the stabilizer mid-plane (bottom bracket hangs down); >= {b_min_motor(NB):.2f} (flange top g below the lift motor at top_stop); "
                                    f"capture_end carriage bottom {STAB_MID_PARK - STROKE - B - span(NB) / 2 - FOOT_TOP:.2f} above the foot plate", "DECLARED")
OV["guide.rail_length"] = leaf(None, "mm", "upper run (lift carriage): stroke + top-stop overtravel + one block + two end margins; cut from a 1200 kit rail", "DERIVED",
                               "guide.stroke + jackscrew.top_stop_overtravel + guide.lift_block_count * guide.carriage_length + 2 * guide.rail_end_margin")
OV["guide.rail_length_low"] = leaf(None, "mm", "lower run (stabilizer carriage): stroke + overtravel + two-block span + two end margins; cut from a 1200 kit rail", "DERIVED",
                                   "guide.stroke + jackscrew.top_stop_overtravel + guide.stab_carriage_span + 2 * guide.rail_end_margin")
OV["guide.k_lift_yaw"] = leaf(None, "N/mm", "one HGH15CA in yaw (MY) under the moment F a, guide.carriage_ktheta taken for yaw (ASSUMED, MP and MY ratings equal); band x0.7 to x1.3", "DERIVED",
                              "guide.carriage_ktheta * 1000 / (guide.ring_bracket_offset * guide.ring_bracket_offset)")
OV["guide.k_stab_couple"] = leaf(None, "N/mm", "two HGH15CA end to end resist F b as a couple at pitch p plus two yaw springs; band x0.7 to x1.3", "DERIVED",
                                 "(guide.stab_block_count * guide.carriage_ktheta * 1000 + (guide.stab_block_count - 1) * guide.k_carriage_radial * guide.stab_block_pitch * guide.stab_block_pitch / 2) / (guide.stab_hang_offset * guide.stab_hang_offset)")
# printed top / bottom bracket keys (Quinn-owned printed parts)
OV["top_bracket.foot_t"] = leaf(FOOT_T, "mm", "ring-foot t band: nut housing r 25 + g to the descent pad t 69.7 - g (MEASURED pad)", "DERIVED")
OV["top_bracket.foot_s"] = leaf([FOOT_S[0], round(FOOT_S[1], 3)], "mm", "ring-foot s band under the ring: 190 to the ring rim at t 59.7", "DERIVED")
OV["top_bracket.blade_thickness"] = leaf(BLADE["thick_s"], "mm", "radial-flexure blade in each foot (thin in s); R2-8: 4 mm CF-PC keeps the 3a 5 mm PETG radial stiffness (1150 N/mm) within 5 % and raises t stiffness", "DECLARED")
OV["top_bracket.blade_height"] = leaf(BLADE["height"], "mm", "blade free height, flange-bar top to ring underside", "DERIVED", "ring.nut_housing_height / 2 + guide.stack_clear - ring.thickness / 2")
OV["top_bracket.k_blades"] = leaf(None, "N/mm", "two printed blades in t: shear G A / h and bending 12 E I / h^3 in series, E_xy x load_duration_factor, G = E / 2.76; band x0.5 to x1.5", "DERIVED",
                                  "1 / (1 / (2 * printed.E_xy * printed.load_duration_factor / 2.76 * top_bracket.blade_thickness * (top_bracket.foot_t[1] - top_bracket.foot_t[0]) / top_bracket.blade_height) "
                                  "+ 1 / (2 * printed.E_xy * printed.load_duration_factor * top_bracket.blade_thickness * (top_bracket.foot_t[1] - top_bracket.foot_t[0]) * (top_bracket.foot_t[1] - top_bracket.foot_t[0]) * (top_bracket.foot_t[1] - top_bracket.foot_t[0]) / (top_bracket.blade_height * top_bracket.blade_height * top_bracket.blade_height)))")
OV["top_bracket.material"] = leaf("printed.material", "", "R2-8 (the Engineer, 2026-12-07): CF-PC; gussets do not pay here: the governing terms are the J1 flange-on-block twist and the radial blades, which must stay thin in s", "DECLARED")
OV["top_bracket.form"] = leaf("printed CF-PC, one piece per column: flange 10 thick on the HGH15CA 26 x 26 face (4 x M4, heads counterbored), bar across t +-59.7 under the nut housing, two feet with 4 mm radial blades "
                              "up to the ring underside, 2 x M5 through-bolts per foot through the ring with washer plates on top; print lying on the flange face (s = printer Z)", "", f"{SRC} Brackets (R2-8); {SE3B} sections 1, 2", "DECLARED")
OV["top_bracket.print_orientation"] = leaf("flange face on the bed: printer Z along the column radial s; tangential load and the a lever in the layer plane; feet bolts in XY", "", f"{SE3B} section 1 (load plane in XY)", "DECLARED")
OV["bottom_bracket.body_s"] = leaf(BB_S, "mm", "body s band beside the lift stack at park: wingnut r 115 + g to the descent arm s_min 173.8 - g (MEASURED)", "DERIVED")
OV["bottom_bracket.half_width"] = leaf(BB_T, "mm", "body and foot half width in t: descent post / pad t_min 69.7 - g (MEASURED)", "DERIVED")
OV["bottom_bracket.wall"] = leaf(WALL_B, "mm", "body closed-box wall", "DECLARED")
OV["bottom_bracket.box_wall"] = leaf(WALL_C, "mm", "torsion-box wall (R2-8), the two side walls at t +-(59.7 - 6) are the s-z gussets", "DECLARED")
OV["bottom_bracket.diaphragms"] = leaf([BB_S[1], round((BB_S[1] + FL_S[0]) / 2, 2), FL_S[0]], "mm", f"three t-z diaphragms {DIAPH:g} thick inside the torsion box at these s (R2-8 gussets): hold the box section so the closed-section torsion formula holds", "DECLARED")
OV["bottom_bracket.box_up"] = leaf(round(CR_UP, 4), "mm", "torsion-box top above the carriage top: B - b_min (box top g under the lift motor at top_stop)", "DERIVED")
OV["bottom_bracket.box_down"] = leaf(CR_DOWN, "mm", "torsion-box bottom below the flange bottom; printed bounding box <= 300", "DECLARED")
OV["bottom_bracket.flange_half"] = leaf(FLANGE_HALF[NB], "mm", "flange half length over both blocks' M4 rows: p / 2 + 13 + 7 edge", "DERIVED", "guide.stab_block_pitch / 2 + 20")
OV["bottom_bracket.blade_thickness"] = leaf(BB_BLADE["thick_s"], "mm", "radial-flexure blade in each foot (thin in s), under an 8 mm bolting pad (R2-8)", "DECLARED")
OV["bottom_bracket.blade_height"] = leaf(BB_BLADE["height"], "mm", "foot blade free height: camera drop + g - 8 pad", "DERIVED")
OV["bottom_bracket.k_body"] = leaf(round(K_BODY, 3), "N/mm", f"body bending in t from the feet to the carriage: 1 / sum((z1^3 - z0^3) / 3 E_xy f1h I), box I {I_T:.4g} over z {Z_FEET:g} to {Z_CRT:.2f}, torsion-box zone I {I_TC:.4g} to b; band x0.8 to x1.2", "DERIVED")
OV["bottom_bracket.k_crank"] = leaf(round(K_CRANK, 3), "N/mm", f"gusseted torsion box (s {BB_S[0]} to {FL_S[1]}, h {CR_H:.1f}, walls {WALL_C:g}, diaphragms) under F b: G_zx J / L / b^2, J = 4 A^2 t / perimeter {J_CR:.4g}, L {CR_L:.1f}, "
                                   "G across layers (E_z); band x0.5 to x2", "ASSUMED")
OV["bottom_bracket.k_blades"] = leaf(round(K_BB_BLADES, 3), "N/mm", "two foot blades in t: shear G A / h and bending 12 E I / h^3 in series; band x0.5 to x1.5", "DERIVED")
OV["bottom_bracket.k_radial"] = leaf(round(K_RAD_BODY, 3), "N/mm", "radial (s) stiffness: foot blades in series with the body in s (the radial flexure; 3a body 114.8)", "DERIVED")
OV["bottom_bracket.k_foot"] = leaf(round(E_Z * F1H * I_FOOT_B / TF / B ** 2, 3), "N/mm", "stabilizer foot 39 x 160 less the camera notch, through-bolts: E_z f1h I_foot / t_f / b^2 (3b J4 basis); band x0.5 to x1.5", "ASSUMED")
OV["bottom_bracket.material"] = leaf("printed.material", "", "R2-8 (the Engineer, 2026-12-07): CF-PC", "DECLARED")
OV["bottom_bracket.form"] = leaf(f"printed CF-PC, one piece per column: two feet beside the camera, each a {BB_BLADE['thick_s']:g} mm radial blade under an 8 mm bolting pad (4 x M5 through-bolts with a washer plate on the stabilizer top); "
                                 f"closed box body 119.4 (t) x 38 (s), walls {WALL_B:g}, s 125 to 163; below it a gusseted torsion box s 125 to 232, t +-59.7, {CR_H:.1f} high (walls {WALL_C:g}, three t-z diaphragms) "
                                 "carrying the 10 mm flange on both HGH15CA blocks (8 x M4, heads counterbored); print lying on the flange face (s = printer Z)", "", f"{SRC} Brackets (R2-8); {SE3B} sections 1, 2", "DECLARED")
OV["bottom_bracket.print_orientation"] = leaf("flange face on the bed: printer Z along the column radial s; tangential load and the b lever in the layer plane (t-z); torsion-box shear crosses the layers (G_zx); foot bolts in XY", "", f"{SE3B} section 1 (load plane in XY)", "DECLARED")
OV["jackscrew.placement"] = leaf("inboard", "", f"R2-5: screw, nut housing, stop sleeve, guide and its bracket, anchor and its bracket, lift motor, coupling and load cell inboard of the rails; the rails run above and below the lift stack ({SRC} section 3)", "DECLARED")
OV["jackscrew.placement_reason"] = leaf("inboard holds at R 290: screw s_max 212 + g 10 + printed flange 10 <= block face 232; anchor s_max 233 + g <= rail s_min 245; nut housing s_max 230 + g <= 245; the lift stack sits in z between the two rail runs", "", f"{SRC} section 3", "DERIVED")
# ---- base re-layout (R2-7, human 2026-12-07; Design Notes 28): STAR with anchored feet (base_layout.py)
BP = BASE[BL.PICK]
SRC7 = f"{DES} Base re-layout (R2-7) ({BL.SCRIPT}, {SCRIPT})"
OV["base.layout"] = leaf("star: member C (30-6060) along column c's radial from base.node_member_back beyond the drill axis out to base.member_end_r, continuous through the node under the axis; "
                         "members A, B on the radials of columns a, b, 30 deg mitre against C's side faces at the node, two printed CF-PC wedge brackets per joint; each column on its member's centreline "
                         "on an identical anchored foot; no other base members (bottom open, Design Notes 28)", "", SRC7, "DECLARED")
OV["base.member_end_r"] = leaf(None, "mm", "outer end of each base member at the foot-plate outer edge", "DERIVED", "frame_upper.radius + frame_upper.foot_plate_y / 2")
OV["base.node_bracket_leg"] = leaf(BL.LEG, "mm", "printed node-bracket leg along each member side face", "DECLARED")
OV["base.node_member_back"] = leaf(None, "mm", "C runs past the axis to the acute-bracket leg end + 13 (T-nut end distance)", "DERIVED",
                                   "profile.width / 2 * (1 + sind(jackscrew.angle[1])) / (0 - cosd(jackscrew.angle[1])) + base.node_bracket_leg + 13")
OV["base.node_brackets"] = leaf("four printed CF-PC wedge brackets, one in each acute (60 deg) and obtuse (120 deg) corner where A and B meet C; legs base.node_bracket_leg on both side faces, 60 tall flush with the "
                                "member top and bottom; 4 x M6 roll-in T-nuts per leg in the two side slot lines (z 15, 45) at 30 and 80 from the corner; hollow wedge, 5 mm walls, a mid-height web; "
                                "print lying on a side (the 60 height along printer Z)", "", SRC7, "DECLARED")
OV["base.node_bracket_material"] = leaf("printed.material", "", "CF-PC (human: odd-angle brackets in CF-PC, on hand)", "DECLARED")
OV["base.stand_node"] = leaf("member C top face under the drill axis: the collet stand (Sean, placeholder; footprint the receiver_shoulder D200) bolts with M6 roll-in T-nuts in C's two top slots (x +-15), "
                             "and may also bolt to the A, B top faces inside r 100", "", SRC7, "DECLARED")
OV["base.footprint_tip_edge"] = leaf(BP["tip_edge"], "mm", "least distance from the drill axis to the anchor-point hull edge (bolted base)", "DERIVED")
OV["frame.members"] = leaf([{"id": nm, "cut_mm": round(float(L_), 2), "qty": q, "end": end} for nm, L_, q, end in BP["cd"]["cuts"]], "mm",
                           f"R2-7 star; stock fit {[(n_, l_, s_) for n_, l_, s_ in BP['stock']]} ({BL.SCRIPT}); replaces the R1 rails 644 x 2, end members 488 x 2, plate supports 468 x 2", "DERIVED")
OV["frame.joints"] = leaf(len(BP["cd"]["joints"]), "", "two node joints (A to C, B to C), each two printed CF-PC wedge brackets; no 90 deg joints", "DERIVED")
for k_ in ("frame.end_x", "frame.support_x", "frame.notch"):
    lf_ = copy.deepcopy(L.Params().leaves[k_])
    lf_["source"] = "NO ROLE in R2-7 (star base, Detail 12.4 item 9); " + str(lf_.get("source", ""))
    OV[k_] = lf_
OV["frame_upper.foot"] = leaf("all three columns on identical anchored feet on their base member's centreline: steel plate frame_upper.foot_plate_y (along) x frame_upper.foot_plate_x (across) x 10, "
                              "8 x M8 at +-60, +-90 along in the member's top slot lines (+-15), four floor anchors through 60 spacer tubes at the plate corners (frame_upper.foot_anchor_xy)", "", SRC7, "DECLARED")
OV["frame_upper.foot_plate_x"] = leaf(BL.FOOT_X, "mm", "R2-7: across the member, wide enough for corner anchors at +-85 outside the 60 member (was 90)", "DECLARED")
OV["frame_upper.foot_anchor_xy"] = leaf([BL.ANCH_ALONG, BL.ANCH_ACROSS], "mm", "floor anchors per foot at (+-90 along, +-85 across) about the column centre; M8 through a steel spacer tube 60 long (floor to plate underside)", "DECLARED")
OV["frame_upper.foot_anchor_k"] = leaf(round(BL.K_PAD_FOOT, 1), "N/mm", f"per corner: M8 floor anchor {BL.K_ANCHOR:g} (ASSUMED) in series with the plate overhang 3 E I / L^3 {BL.K_CORNER:.0f}; band x0.3 to x3", "ASSUMED")
OV["frame_upper.foot_bolt_slot_x"] = leaf(BL.SLOT, "mm", "member top slot lines +-15 about the member centreline, every foot (R2-7)", "DERIVED", "profile.slot_offset")
for k_ in ("frame_upper.foot_c_plate_x", "frame_upper.foot_c_plate_y", "frame_upper.foot_c_plate_mass", "frame_upper.foot_c_bolt_count", "frame_upper.foot_c_bolt_rows",
           "frame_upper.foot_c_slot_x", "frame_upper.foot_c_support_x", "frame_upper.foot_c_support_y"):
    if P13.has(k_):
        lf_ = copy.deepcopy(P13.leaves[k_])
        lf_["source"] = "NO ROLE in R2-7 (column c on the same foot as a and b); " + str(lf_.get("source", ""))
        OV[k_] = lf_
OV["frame_upper.foot_krot"] = leaf({k: [round(v[0], -3), round(v[1], -3)] for k, v in FOOT["nom"].items()}, "N mm/rad",
                                   f"column-foot rotational stiffness (radial, tangential) from the base grillage ({BL.SCRIPT}); low band {({k: [round(v[0], -3), round(v[1], -3)] for k, v in FOOT['lo'].items()})}; feeds the frame FE", "DERIVED")
OV["bolt_down.method"] = leaf("four M8 floor anchors per column foot through 60 mm spacer tubes under the foot-plate corners (frame_upper.foot_anchor_xy); no separate bolt-down feet", "", SRC7, "DECLARED")
OV["bolt_down.count"] = leaf(12, "", "3 feet x 4 anchors", "DERIVED")
OV["icd.footprint_x"] = leaf(BP["footprint"][0], "mm", f"plan extent x of members and foot plates, {BP['footprint'][2]}", "DERIVED")
OV["icd.footprint_y"] = leaf(BP["footprint"][1], "mm", f"plan extent y of members and foot plates, {BP['footprint'][3]}", "DERIVED")
OV["link.form"] = copy.deepcopy(OVL13["link.form"])
OV["link.form"]["source"] = f"kept in R2 ({SRC} section 7): the link carries the hung stabilizer so the printed brackets carry no sustained load (3b section 3); " + OV["link.form"]["source"]
# descent: arm held at its R1 build height, posts and pads re-tied to capture_end
ARM_ZA = MEAS["descent_arm_c"]["z"][0] - ZOFF
OV["descent.arm_z"] = leaf(round(ARM_ZA, 4), "mm", f"descent arm underside z_A: R1 build height + {D_STACK:g} with the lift stack (gate 3g); post from the arm top to the pad", "DECLARED")
# stiffness exprs
K_STAB_EXPR = ("1 / (1 / (guide.path_factor * 1 / (1 / guide.k_stab_couple + guide.stab_hang_offset * guide.stab_hang_offset / printed.k_rot_flange_twist_2blk "
               "+ 1 / bottom_bracket.k_body + 1 / bottom_bracket.k_blades + 1 / bottom_bracket.k_crank + 1 / bottom_bracket.k_foot + 1 / guide.k_rail_mount + 1 / guide.k_carriage_radial)) + 1 / guide.k_frame_stab) / 1000")
K_RING_EXPR = ("1 / (1 / (guide.path_factor * 1 / (1 / guide.k_lift_yaw + guide.ring_bracket_offset * guide.ring_bracket_offset / printed.k_rot_flange_twist "
               "+ 1 / top_bracket.k_blades + guide.ring_bracket_offset * guide.ring_bracket_offset / printed.k_rot_through + 1 / guide.k_rail_mount + 1 / guide.k_carriage_radial)) + 1 / guide.k_frame_ring) / 1000")
st, rg = STIFF["stab"], STIFF["ring"]
OV["guide.k_frame_stab"] = leaf(round(st["frame_equiv_N_per_mm"], 2), "N/mm", f"frame FE (r1_layout.py frame_k, R and lever generalised; {SCRIPT}): series-equivalent of the frame at the stabilizer carriage, worst pose {st['worst_pose']}", "DERIVED")
OV["guide.k_frame_ring"] = leaf(round(rg["frame_equiv_N_per_mm"], 2), "N/mm", f"as k_frame_stab, lift carriage a below the ring, worst pose {rg['worst_pose']}", "DERIVED")
OV["guide.stiffness_stabilizer_frame"] = leaf(None, "N/um", f"stabilizer-to-frame at the roller plane, printed bottom bracket, worst pose {st['worst_pose']}, band {st['lo']:.4f} to {st['hi']:.4f} ({DES} Frame-path stiffness (R2))", "DERIVED", K_STAB_EXPR)
OV["guide.stiffness_ring_frame"] = leaf(None, "N/um", f"ring-to-frame at the ring mid-plane, printed top bracket, worst pose {rg['worst_pose']}, band {rg['lo']:.4f} to {rg['hi']:.4f} ({DES} Frame-path stiffness (R2))", "DERIVED", K_RING_EXPR)
for k, v in PRINTED.items():
    OV[k] = copy.deepcopy(v)
OV.pop("stabilizer.stiffness_min_ring", None)   # orchestrator ruling 3g (2026-12-07): no requirement split; both paths gate on stabilizer.stiffness_min
# gate 3g (human, 2026-12-07): lift stack up D_STACK so capture is 500; screw top (guide) fixed, bar shorter by D_STACK
G3G = f"gate 3g ruling 3 (human, 2026-12-07): capture max 500; anchor / lift motor / coupling / load-cell stack moved up {D_STACK:g} ({SRC} Travel (R2))"
OV["jackscrew.anchor_z"] = leaf(round(g13("jackscrew.anchor_z") + D_STACK, 4), "mm", f"{g13('jackscrew.anchor_z')} + {D_STACK:g}; {G3G}", "DERIVED")
OV["jackscrew.length"] = leaf(round(g13("jackscrew.length") - D_STACK, 4), "mm", f"{g13('jackscrew.length')} - {D_STACK:g}: jackscrew.top_guide_z held at {g13('jackscrew.top_guide_z')}; "
                              f"drawn bar (screw_end bottom to guide top) {MEAS['guide_c']['z'][1] - MEAS['screw_end_c']['z'][0]:.2f}, was 911.00; {G3G}", "DECLARED")
OV["jackscrew.thread_start_z"] = leaf(round(g13("jackscrew.thread_start_z") + D_STACK, 4), "mm", f"{g13('jackscrew.thread_start_z')} + {D_STACK:g} with the anchor; {G3G}", "DERIVED")
for k in ("loadcell.carrier_bolt_z", "loadcell.cell_z", "loadcell.clamp_bolt_z", "loadcell.foot_z", "loadcell.seat_leg_z", "loadcell.seat_shelf_z", "loadcell.web_z_top"):
    v0 = g13(k)
    v1 = [round(x + D_STACK, 4) for x in v0] if isinstance(v0, list) else round(v0 + D_STACK, 4)
    OV[k] = leaf(v1, "mm", f"12.3 value {v0} + {D_STACK:g}: load-cell group rides with the anchor (Sean-owned lift train); {G3G}", "DERIVED")
# load-cell column-side parts follow the column (literal s values in params)
for k in ("loadcell.seat_leg_s", "loadcell.seat_shelf_s"):
    OV[k] = leaf([v + DR for v in g13(k)], "mm", f"R1 value + {DR:g}: the seat bolts to the column side face, which moves out with frame_upper.radius (Sean-owned lift train)", "DERIVED")
OV["loadcell.clamp_bolt_s"] = leaf(g13("loadcell.clamp_bolt_s") + DR, "mm", f"R1 value + {DR:g} with the column (Sean-owned lift train)", "DERIVED")
# stroke keys
OV["stop.height_z"] = leaf(None, "mm", "capture_end tip = park - guide.stroke", "DERIVED", "upper.park_z - guide.stroke")
OV["icd.stop_height"] = leaf(None, "mm", "equals stop.height_z", "DERIVED", "stop.height_z")
rng13 = g13("stop.height_range")
OV["stop.height_range"] = leaf([round(g13("upper.park_z") - STROKE, 4), round(g13("upper.park_z") - STROKE + (rng13[1] - rng13[0]), 4)], "mm",
                               "both ends moved with stop.height_z (span 130.16 kept, R1 rule)", "DERIVED")
OV["upper.travel_max"] = leaf(None, "mm", "capture = start - capture_end", "DERIVED", "stop.start_z[0] - stop.height_z")
OV["upper.park_stroke"] = leaf(None, "mm", "park - capture_end = guide.stroke", "DERIVED", "upper.park_z - stop.height_z")


def resolve(ovl, passes=8):
    for _ in range(passes):
        P = layered(OVL13, ovl)
        for k, lf in ovl.items():
            if lf.get("expr"):
                try:
                    v = C.eval_expr(lf["expr"], P, {})
                except Exception:   # noqa: BLE001
                    continue
                lf["value"] = round(float(v), 6)
    return layered(OVL13, ovl)


P = resolve(OV)
# closure: every expr in params + proposed + 12.3 overlay that changes under the layer is re-set here
base_leaves = {**L.Params().leaves, **OVL13}
for _ in range(6):
    P = resolve(OV)
    added = 0
    for k, lf in base_leaves.items():
        if k in OV or not isinstance(lf, dict) or not lf.get("expr") or not isinstance(lf.get("value"), (int, float)) or isinstance(lf.get("value"), bool):
            continue
        try:
            v = float(C.eval_expr(lf["expr"], P, {}))
        except Exception:   # noqa: BLE001
            continue
        if abs(v - lf["value"]) > 1e-3 * max(1e-9, abs(lf["value"])):   # stored-value rounding (< 0.1 %) is inside the T12.4-7 1 % band
            nl = copy.deepcopy(lf)
            nl["value"] = round(v, 6)
            nl["source"] = f"re-evaluated under the 12.4 layer (was {lf['value']}); " + str(lf.get("source", ""))
            if k.startswith("ring.ear_") or k in ("guide.k_ring_ear", "guide.k_stab_ear"):
                nl["source"] = "NO ROLE in R2 (ring ears and R1 drop brackets deleted); " + nl["source"]
            OV[k] = nl
            added += 1
    if not added:
        break
P = resolve(OV)
k_s, k_r = P.get("guide.stiffness_stabilizer_frame"), P.get("guide.stiffness_ring_frame")
say(f"expr stiffness: stabilizer-to-frame {k_s:.4f} (FE {st['k_N_per_um']:.4f}), ring-to-frame {k_r:.4f} (FE {rg['k_N_per_um']:.4f})")
assert abs(k_s - st["k_N_per_um"]) / st["k_N_per_um"] < 0.005 and abs(k_r - rg["k_N_per_um"]) / rg["k_N_per_um"] < 0.005
# stack check under the layer: tips
st1 = C.evaluate_spec(P, L.load_spec(SK / "s1_spec.yaml"))
TIPS_L = {p: st1["poses"][p]["tip_z_S"] for p in ("load", "start", "capture_end", "park")}
say("tips z_S under the 12.4 layer", TIPS_L, "| stroke", round(TIPS_L["park"] - TIPS_L["capture_end"], 4), "| capture", round(TIPS_L["start"] - TIPS_L["capture_end"], 4))
assert abs(TIPS_L["capture_end"] - TIP["capture_end"]) < 1e-6
# Sean-owned rows
SEAN = []
for k in sorted(OV):
    if k.startswith(SEAN_PREFIX):
        was = P13.leaves.get(k, {}).get("value") if P13.has(k) else "(absent)"
        now = OV[k]["value"]
        if not P13.has(k) or was != now:
            SEAN.append((k, was, now))
say("Sean-owned changed keys:", len(SEAN), [k for k, _, _ in SEAN])
stale_fail = []
for k, lf in OV.items():
    if lf.get("expr"):
        try:
            C.eval_expr(lf["expr"], P, {})
        except Exception as e:  # noqa: BLE001
            stale_fail.append((k, str(e)))
say("overlay exprs that do not evaluate:", stale_fail)

# ---------------------------------------------------------------- 7. candidate design rows (column-local plan polygons as expressions)
def rect_expr(i, s0, s1, t0, t1):
    def pt(s, t):
        return [f"({s}) * cosd(jackscrew.angle[{i}]) - ({t}) * sind(jackscrew.angle[{i}])",
                f"({s}) * sind(jackscrew.angle[{i}]) + ({t}) * cosd(jackscrew.angle[{i}])"]
    return [pt(s0, t0), pt(s1, t0), pt(s1, t1), pt(s0, t1)]


def nb(i, cls, g_min=None, why=""):
    return {"id": i, "class": cls, "g_min": g_min, "source": f"design 12.4 R2: {why}" if why else "design 12.4 R2"}


def row(id_, role, kind, name, shape, keys, z_rule=None, plan=None, place=None, moves=True, extra=None, neighbours=(), bodies=None):
    r = {"id": id_, "sketch": "s6", "role": role, "name": name, "shape": shape, "kind": kind, "axis": "Z" if kind == "cylinder" else None,
         "projection": "rectangle", "keys": keys, "moves": moves, "chain": ["weight"] if role == "link" else ["lateral"], "label": None, "sense": [],
         "revision": "12.4", "source": SRC, "status": "DECLARED", "neighbours": list(neighbours)}
    if z_rule is not None:
        r["z_rule"] = z_rule
    if plan is not None:
        r["plan_poly"] = plan
    if place is not None:
        r["place"] = place
    if bodies is not None:
        r["bodies"] = bodies
    if extra:
        r.update(extra)
    return r


RS0, RS1 = "frame_upper.radius - profile.width / 2 - guide.rail_height", "frame_upper.radius - profile.width / 2"
BS0, BS1 = "frame_upper.radius - profile.width / 2 - guide.carriage_height", "frame_upper.radius - profile.width / 2 - guide.carriage_h1"
FS0 = f"{BS0} - printed.flange_thickness"
RINGMID = "tip + ring.position_above_tip + ring.thickness / 2"
LIFTC = f"{RINGMID} - guide.ring_bracket_offset"
STABMID = "tip + stabilizer.position_above_tip"
STABC = f"{STABMID} - guide.stab_hang_offset"
UP_TOP = "park_tip + ring.position_above_tip + ring.thickness / 2 - guide.ring_bracket_offset + guide.carriage_length / 2 + jackscrew.top_stop_overtravel + guide.rail_end_margin"
LO_TOP = "park_tip + stabilizer.position_above_tip - guide.stab_hang_offset + guide.stab_carriage_span / 2 + jackscrew.top_stop_overtravel + guide.rail_end_margin"
CAM_DROP = "camera.body[2]"
KEYS_R = ["frame_upper.radius", "profile.width", "guide.rail_height", "guide.rail_width", "jackscrew.angle"]
KEYS_B = KEYS_R + ["guide.carriage_height", "guide.carriage_h1", "guide.carriage_width", "guide.carriage_length"]
ROWS, DELETE = [], []
for k, i in COL.items():
    dk = (lambda n: n if k == "a" else f"{n}_{k}")
    ROWS.append(row(f"rail_{k}", "rail", "prism", "guide rail, upper run", f"HGR15 on the inboard face of column {k}, cut to guide.rail_length from a 1200 kit rail; carries carriage_{k}; bottom end 5 above the anchor top",
                    KEYS_R + ["guide.rail_length", "guide.ring_bracket_offset", "ring.position_above_tip", "ring.thickness", "jackscrew.top_stop_overtravel", "guide.rail_end_margin"],
                    {"z_min": f"{UP_TOP} - guide.rail_length", "z_max": UP_TOP}, plan=[rect_expr(i, RS0, RS1, "-guide.rail_width / 2", "guide.rail_width / 2")], moves=False,
                    neighbours=[nb(f"carriage_{k}", "N", None, "block wraps the rail"), nb(f"frame_upper_{k}", "C", 0, "rail on the inboard face"),
                                nb(f"anchor_{k}", "G", G, "rail end over the anchor"), nb(f"stop_sleeve_{k}", "G", G, "stop sleeve inboard"), nb(f"nut_housing_{k}", "G", G, "nut housing inboard"),
                                nb("ring", "G", G, "ring rim inboard")]))
    ROWS.append(row(f"rail_low_{k}", "rail", "prism", "guide rail, lower run", f"HGR15 on the inboard face of column {k}, cut to guide.rail_length_low from a 1200 kit rail; carries stab_carriage_{k}; below the lift stack, beside the side-face load-cell seat",
                    KEYS_R + ["guide.rail_length_low", "guide.stab_hang_offset", "guide.stab_carriage_span", "stabilizer.position_above_tip", "jackscrew.top_stop_overtravel", "guide.rail_end_margin"],
                    {"z_min": f"{LO_TOP} - guide.rail_length_low", "z_max": LO_TOP}, plan=[rect_expr(i, RS0, RS1, "-guide.rail_width / 2", "guide.rail_width / 2")], moves=False,
                    neighbours=[nb(f"stab_carriage_{k}", "N", None, "blocks wrap the rail"), nb(f"frame_upper_{k}", "C", 0, "rail on the inboard face")]))
    ROWS.append(row(f"carriage_{k}", "carriage", "prism", "lift ring carriage", f"one HGH15CA on rail_{k}, centre guide.ring_bracket_offset below the ring mid-plane, top face toward the axis; carries top_bracket_{k}",
                    KEYS_B + ["guide.ring_bracket_offset", "ring.position_above_tip", "ring.thickness"],
                    {"z_min": f"{LIFTC} - guide.carriage_length / 2", "z_max": f"{LIFTC} + guide.carriage_length / 2"},
                    plan=[rect_expr(i, BS0, BS1, "-guide.carriage_width / 2", "guide.carriage_width / 2")], extra={"rail": f"rail_{k}"},
                    neighbours=[nb(f"rail_{k}", "N", None, "block wraps the rail"), nb(f"top_bracket_{k}", "C", 0, "flange on the block face"),
                                nb(f"frame_upper_{k}", "G", 4.3, "block body 4.3 off the column face (as R1)"),
                                nb(f"anchor_{k}", "G", G, "LIMITING PAIR (stroke): carriage bottom at capture_end g above the anchor"),
                                nb(f"nut_housing_{k}", "G", G, "block below the nut housing"), nb(f"screw_{k}", "G", G, "screw inboard")]))
    ROWS.append(row(f"stab_carriage_{k}", "stab_carriage", "prism", "stabilizer carriage (two blocks)", f"two HGH15CA end to end on rail_low_{k}, pair centre guide.stab_hang_offset below the stabilizer mid-plane; carries bottom_bracket_{k}",
                    KEYS_B + ["guide.stab_hang_offset", "guide.stab_carriage_span", "guide.stab_block_count", "guide.stab_block_pitch", "stabilizer.position_above_tip"],
                    {"z_min": f"{STABC} - guide.stab_carriage_span / 2", "z_max": f"{STABC} + guide.stab_carriage_span / 2"},
                    plan=[rect_expr(i, BS0, BS1, "-guide.carriage_width / 2", "guide.carriage_width / 2")], extra={"rail": f"rail_low_{k}"},
                    neighbours=[nb(f"rail_low_{k}", "N", None, "blocks wrap the rail"), nb(f"bottom_bracket_{k}", "C", 0, "flange on both block faces"),
                                nb(f"frame_upper_{k}", "G", 4.3, "block body 4.3 off the column face"), nb(f"foot_plate_{k}", "G", G, "capture_end: carriage over the foot plate"),
                                nb(f"liftmotor_{k}", "G", G, "top_stop: carriage under the lift motor")]))
    tb_bodies = [{"part": "flange and bar", "plan_poly": [rect_expr(i, FS0, BS0, "-top_bracket.foot_t[1]", "top_bracket.foot_t[1]")],
                  "z_rule": {"z_min": f"{LIFTC} - guide.carriage_length / 2", "z_max": f"{RINGMID} - ring.nut_housing_height / 2 - guide.stack_clear"}},
                 {"part": "feet with radial blades", "plan_poly": [rect_expr(i, "top_bracket.foot_s[0]", FS0, "top_bracket.foot_t[0]", "top_bracket.foot_t[1]"),
                                                                    rect_expr(i, "top_bracket.foot_s[0]", FS0, "-top_bracket.foot_t[1]", "-top_bracket.foot_t[0]")],
                  "z_rule": {"z_min": f"{RINGMID} - ring.nut_housing_height / 2 - guide.stack_clear", "z_max": f"{RINGMID} - ring.thickness / 2"}}]
    ROWS.append(row(f"top_bracket_{k}", "top_bracket", "prism", "printed top bracket", "printed PETG (top_bracket.form): flange on the lift block, bar under the nut housing, two feet with radial blades bolted through the ring",
                    KEYS_B + ["printed.flange_thickness", "top_bracket.foot_t", "top_bracket.foot_s", "ring.nut_housing_height", "guide.stack_clear", "guide.ring_bracket_offset", "ring.position_above_tip", "ring.thickness"],
                    bodies=tb_bodies, extra={"printed": True, "material": "printed.material", "print_orientation": "top_bracket.print_orientation"},
                    neighbours=[nb("ring", "C", 0, "feet under the ring, through-bolted"), nb(f"carriage_{k}", "C", 0, "flange on the block face"),
                                nb(f"screw_{k}", "G", G, "flange face g outboard of the screw"), nb(f"nut_housing_{k}", "G", G, "bar g under the housing, feet g beside it"),
                                nb(dk("descent_stop"), "G", G, "feet g inside the pad t"), nb(f"anchor_{k}", "G", G, "capture_end")]))
    bb_bodies = [{"part": "flange and crank", "plan_poly": [rect_expr(i, "bottom_bracket.body_s[0]", BS0, "-bottom_bracket.half_width", "bottom_bracket.half_width")],
                  "z_rule": {"z_min": f"{STABC} - bottom_bracket.flange_half", "z_max": f"{STABC} + bottom_bracket.flange_half"}},
                 {"part": "body", "plan_poly": [rect_expr(i, "bottom_bracket.body_s[0]", "bottom_bracket.body_s[1]", "-bottom_bracket.half_width", "bottom_bracket.half_width")],
                  "z_rule": {"z_min": f"{STABC} + bottom_bracket.flange_half", "z_max": f"{STABMID} - stabilizer.ring_thickness / 2 - {CAM_DROP} - guide.stack_clear"}},
                 {"part": "feet (camera notch)", "plan_poly": [rect_expr(i, "bottom_bracket.body_s[0]", "bottom_bracket.body_s[1]", "camera.body[1] / 2 + guide.stack_clear", "bottom_bracket.half_width"),
                                                              rect_expr(i, "bottom_bracket.body_s[0]", "bottom_bracket.body_s[1]", "-bottom_bracket.half_width", "-camera.body[1] / 2 - guide.stack_clear")],
                  "z_rule": {"z_min": f"{STABMID} - stabilizer.ring_thickness / 2 - {CAM_DROP} - guide.stack_clear", "z_max": f"{STABMID} - stabilizer.ring_thickness / 2"}}]
    ROWS.append(row(f"bottom_bracket_{k}", "bottom_bracket", "prism", "printed bottom bracket", "printed PETG (bottom_bracket.form): box body hung from the stabilizer underside beside the lift stack, closed-box crank to a flange on both stabilizer blocks",
                    KEYS_B + ["printed.flange_thickness", "bottom_bracket.body_s", "bottom_bracket.half_width", "bottom_bracket.flange_half", "guide.stab_hang_offset", "stabilizer.position_above_tip",
                              "stabilizer.ring_thickness", "camera.body", "guide.stack_clear"],
                    bodies=bb_bodies, extra={"printed": True, "material": "printed.material", "print_orientation": "bottom_bracket.print_orientation"},
                    neighbours=[nb("stabilizer_ring", "C", 0, "feet under the stabilizer, through-bolted"), nb(f"stab_carriage_{k}", "C", 0, "flange on both block faces"),
                                nb(f"liftmotor_{k}", "G", G, "top_stop: flange top g under the motor"), nb(f"anchor_{k}", "G", G, "park: body beside the anchor"),
                                nb(f"loadcell_foot_{k}", "G", G, "park: body beside the load-cell foot"), nb("wingnut", "G", G, "capture_end: body s 125 over the wingnut r 115"),
                                nb("camera", "G", G, "feet straddle the camera")]))
    # descent arm at the R1 build height; post from the arm top to the pad
    ROWS.append({"id": dk("descent_arm"), "replace_z_only": True, "role": "other", "sketch": "s6", "revision": "12.4", "source": SRC, "status": "DECLARED",
                 "z_rule": {"z_min": "descent.arm_z", "z_max": "descent.arm_z + frame_upper.descent_arm_thickness"},
                 "note": "12.3 row geometry kept; z re-tied to descent.arm_z (no rail on the side face; Sean-owned)"})
    ROWS.append({"id": dk("descent_stop_post"), "replace_z_only": True, "role": "other", "sketch": "s6", "revision": "12.4", "source": SRC, "status": "DECLARED",
                 "z_rule": {"z_min": "descent.arm_z + frame_upper.descent_arm_thickness", "z_max": "ring_bottom_low - stop.pad_thickness"},
                 "note": "post from the arm top to the pad at the R2 capture_end (Sean-owned)"})
    for pre in ("ring_ear", "stab_ear", "stab_plate", "stab_post", "stab_top"):
        DELETE.append({"id": f"{pre}_{k}", "reason": "superseded, Detail 12.4 R2"})
for j, ang in enumerate(g13("link.angle")):
    lr = next(r for r in L.load_yaml(S3D / "design_12.3.yaml")["rows"] if r["id"] == f"link_{int(ang)}")
    lr = copy.deepcopy(lr)
    lr["neighbours"] = [n for n in lr["neighbours"] if not n["id"].startswith("stab_ear_")] + [nb(f"bottom_bracket_{x}", "G", G, "rod 60 deg from the bracket") for x in COL]
    lr["revision"], lr["source"] = "12.4", SRC + "; link kept (section 7)"
    ROWS.append(lr)
# ---- base rows (R2-7) and deletions (R2-7, Design Notes 28)
ZB = {"z_min": "shop_floor", "z_max": "0"}
KB_ = ["frame_upper.radius", "frame_upper.foot_plate_y", "profile.width", "jackscrew.angle", "base.member_end_r", "base.node_member_back"]
ROWS.append(row("base_member_c", "base_member", "prism", "base member C (30-6060)", "30-6060 along column c's radial, continuous through the node under the drill axis; column c foot on it; stand node on its top face",
                KB_, ZB, plan=[rect_expr(2, "0 - base.node_member_back", "base.member_end_r", "0 - profile.width / 2", "profile.width / 2")], moves=False,
                neighbours=[nb("foot_plate_c", "C", 0, "foot plate on the member top"), nb("base_member_a", "C", 0, "A mitred to C's side face"), nb("base_member_b", "C", 0, "B mitred to C's side face"),
                            nb("receiver_shoulder", "C", 0, "stand flange footprint on C's top face (Sean)")]))
for k, i in (("a", 1), ("b", 0)):
    sg = "-1" if k == "a" else "1"

    def sm(tt, i=i, sg=sg):
        return f"(profile.width / 2 * ({sg}) + ({tt}) * sind(jackscrew.angle[{i}])) / cosd(jackscrew.angle[{i}])"

    def pt(s_, t_, i=i):
        return [f"({s_}) * cosd(jackscrew.angle[{i}]) - ({t_}) * sind(jackscrew.angle[{i}])", f"({s_}) * sind(jackscrew.angle[{i}]) + ({t_}) * cosd(jackscrew.angle[{i}])"]
    hp, hn = "profile.width / 2", "0 - profile.width / 2"
    ROWS.append(row(f"base_member_{k}", "base_member", "prism", f"base member {k.upper()} (30-6060)", f"30-6060 on column {k}'s radial, 30 deg mitre against C's side face at the node, out to base.member_end_r; column {k} foot on it",
                    KB_, ZB, plan=[[pt(sm(hp), hp), pt("base.member_end_r", hp), pt("base.member_end_r", hn), pt(sm(hn), hn)]], moves=False,
                    neighbours=[nb(f"foot_plate_{k}", "C", 0, "foot plate on the member top"), nb("base_member_c", "C", 0, "mitre on C's side face")]))
for bid, bb in BL.node_brackets(BP["cd"]).items():
    poly = [[f"{bb['corner'][0]}", f"{bb['corner'][1]}"], [f"{bb['legs_to'][0][0]}", f"{bb['legs_to'][0][1]}"], [f"{bb['legs_to'][1][0]}", f"{bb['legs_to'][1][1]}"]]
    kk_ = bid.rsplit("_", 1)[1]
    ROWS.append(row(bid, "base_bracket", "prism", "printed node bracket (CF-PC)", f"printed CF-PC wedge, {bb['angle_deg']:g} deg corner between C and {kk_.upper()}, legs {BL.LEG:g}, 60 tall, 8 x M6 into the side slots (base.node_brackets); bbox {bb['bbox']}",
                    ["base.node_bracket_leg", "profile.width", "profile.height"], ZB, plan=[poly], moves=False,
                    extra={"printed": True, "material": "base.node_bracket_material", "print_orientation": "side face on the bed, 60 height along printer Z"},
                    neighbours=[nb("base_member_c", "C", 0, "leg on C's side face"), nb(f"base_member_{kk_}", "C", 0, f"leg on {kk_.upper()}'s side face")]))
for k, i in COL.items():
    ROWS.append(row(f"foot_plate_{k}", "foot_plate", "plate", f"column {k} foot plate (R2-7, identical)", "steel 210 x 210 x 10 on the base member top, 8 x M8 in the member top slots at +-60, +-90 along; column tube welded on; anchors at the corners",
                    ["frame_upper.radius", "frame_upper.foot_plate_x", "frame_upper.foot_plate_y", "frame_upper.foot_plate_thickness", "jackscrew.angle"],
                    {"z_min": "0", "z_max": "frame_upper.foot_plate_thickness"},
                    plan=[rect_expr(i, "frame_upper.radius - frame_upper.foot_plate_y / 2", "frame_upper.radius + frame_upper.foot_plate_y / 2",
                                    "0 - frame_upper.foot_plate_x / 2", "frame_upper.foot_plate_x / 2")], moves=False,
                    extra={"replace": True}, neighbours=[nb(f"base_member_{k}", "C", 0, "on the member top"), nb(f"frame_upper_{k}", "C", 0, "tube welded on"),
                                                         nb(f"foot_anchor_{k}", "C", 0, "anchors under the corners")]))
    anc = [rect_expr(i, f"frame_upper.radius + ({u}) * frame_upper.foot_anchor_xy[0] - 10", f"frame_upper.radius + ({u}) * frame_upper.foot_anchor_xy[0] + 10",
                     f"({v}) * frame_upper.foot_anchor_xy[1] - 10", f"({v}) * frame_upper.foot_anchor_xy[1] + 10") for u in (-1, 1) for v in (-1, 1)]
    ROWS.append(row(f"foot_anchor_{k}", "foot_anchor", "prism", f"column {k} floor anchors (4 spacer tubes)", "four steel spacer tubes D20 (drawn 20 square) under the foot-plate corners, floor to plate underside, M8 floor anchor through each",
                    ["frame_upper.radius", "frame_upper.foot_anchor_xy", "jackscrew.angle"], ZB,
                    bodies=[{"part": f"spacer {j_}", "plan_poly": [pp_], "z_rule": ZB} for j_, pp_ in enumerate(anc)], moves=False,
                    neighbours=[nb(f"foot_plate_{k}", "C", 0, "under the plate corner"), nb(f"base_member_{k}", "G", 5.0, "spacer beside the member")]))
for r_ in ROWS:
    if r_.get("role") in ("base_member", "base_bracket", "foot_plate", "foot_anchor"):
        r_["sketch"], r_["source"] = "s2", SRC7
DELETE.append({"id": "base_frame", "reason": "superseded, Detail 12.4 R2-7"})
for i_ in ("receiver_seat", "receiver_seat_angle_px", "receiver_seat_angle_nx", "receiver_spigot"):
    DELETE.append({"id": i_, "reason": "superseded, Design Notes 28"})

# z rules evaluate under the layer
vz = st1["poses"]["load"]["vars_z_A"]
for r_ in ROWS:
    for zr in ([r_["z_rule"]] if r_.get("z_rule") else []) + [b["z_rule"] for b in r_.get("bodies") or []]:
        for e in zr.values():
            C.eval_expr(e, P, vz)

# ---------------------------------------------------------------- write
ovl_tree = {}
for k, lf in OV.items():
    a_, b_ = k.split(".", 1)
    ovl_tree.setdefault(a_, {})[b_] = lf
with open(HERE / "overlay_keys_R2.yaml", "w", encoding="utf-8") as fh:
    fh.write(f"# Step 12.4 candidate overlay keys (The Engineer, 3a, 2026-12-06; gate 3g rulings 3 and 5, 2026-12-07; 3a2: R2-7 base, R2-8 brackets, CF-PC, 2026-12-07). "
             f"Layer: params + proposed + proposed_overlay_12.3.yaml + this. Scripts: {SCRIPT}, {BL.SCRIPT}\n")
    yaml.safe_dump(ovl_tree, fh, sort_keys=False, width=200, allow_unicode=True)
with open(HERE / "design_rows_R2.yaml", "w", encoding="utf-8") as fh:
    fh.write(f"# Step 12.4 candidate design rows (The Engineer, 3a). `bodies`: one solid fused from several prisms (new field for the build). "
             f"`replace_z_only`: keep the 12.3 row, replace its z_rule. `replace`: the row replaces the s2 spec row of the same id (foot plates, R2-7). Scripts: {SCRIPT}, {BL.SCRIPT}\n")
    yaml.safe_dump({"rows": ROWS, "delete": DELETE}, fh, sort_keys=False, width=200, allow_unicode=True)
OUTJ = {"bounds": BOUNDS, "R_min": R_MIN, "options": OPT, "layout": LAY, "clearances": [[k[0], k[1], d, p] for d, k, p in low], "below_gmin": BAD,
        "t1245": {f"{k[0]}/{k[1]}": v for k, v in T125.items()}, "bracket_bbox": BBOX, "terms_stab": {k: v[0] for k, v in terms_stab.items()},
        "terms_ring": {k: v[0] for k, v in terms_ring.items()}, "bracket_k": KB, "stiffness": STIFF, "bases": BASES, "checks": CHECK, "need": NEED,
        "long_term_bracket_k": LONG, "expr_k": {"stab": k_s, "ring": k_r}, "sean": SEAN, "tips_layer": TIPS_L, "printed_source": PK_SRC,
        "radial_k": {"bottom_bracket": K_RAD_BODY, "bottom_blades": K_BB_RAD, "top_blades": k_bl_rad},
        "bottom_bracket_r28": {"box_h": CR_H, "box_up": CR_UP, "box_down": CR_DOWN, "J": J_CR, "L": CR_L, "G_zx": G_ZX, "I_body": I_T, "I_box": I_TC, "z_feet": Z_FEET, "z_box_top": Z_CRT,
                               "walls": [WALL_B, WALL_C, DIAPH], "blade": BB_BLADE},
        "base": {"pick": BL.PICK, "rank": RANK, "eligible": list(ELIG), "cand_k": CAND_K,
                 "cands": {nm: {kk: vv for kk, vv in r_.items() if kk != "cd"} | {"name": r_["cd"]["name"], "cuts": r_["cd"]["cuts"], "odd_joints": r_["cd"]["odd_joints"],
                                                                                 "printed_brackets": r_["cd"]["printed_brackets"], "stand": r_["cd"]["stand"]} for nm, r_ in BASE.items()},
                 "node_brackets": BL.node_brackets(BP["cd"]), "K_JPR": BL.K_JPR, "K_PAD_FOOT": BL.K_PAD_FOOT},
        "gate_3g": {"d_stack": D_STACK, "capture": CAPTURE, "stroke": STROKE, "limit": [LIMIT[0], list(LIMIT[1]), LIMIT[2]],
                    "fixed_vs_moving": [[k[0], k[1], d, p] for d, k, p in mv_low], "below_gmin_moving": MV_BAD}}
(HERE / "r2_layout.json").write_text(json.dumps(OUTJ, indent=1, default=str), encoding="utf-8")

# ---------------------------------------------------------------- 3s: replace `## Stiffness with 3b keys` in the layout file
if LAYOUT_MD.is_file():
    txt = LAYOUT_MD.read_text(encoding="utf-8")
    sec = ["## Stiffness with 3b keys", "",
           f"Written by `{SCRIPT}` from `{PK_SRC}` (E_xy {E_XY:g}, E_z {E_Z:g} MPa, 1 h factor {F1H}, material `{pk('material')}`); column feet from the "
           f"{BL.PICK} base grillage (`{BL.SCRIPT}`). DERIVED.", "",
           "| Path | k (N/um) | Band | Worst pose | Per bracket, N/mm | Rigid feet, N/um | Drift at 100 N, um | vs 0.143 |",
           "|---|---|---|---|---|---|---|---|"]
    for nm, kk in (("ring-to-frame", "ring"), ("stabilizer-to-frame", "stab")):
        s_ = STIFF[kk]
        sec.append(f"| {nm} | {s_['k_N_per_um']:.4f} | {s_['lo']:.3f} to {s_['hi']:.3f} | {s_['worst_pose']} | {s_['bracket_N_per_mm']:.0f} | {s_['rigid_feet_N_per_um']:.3f} | "
                   f"{s_['drift_um_100N']:.0f} | {'pass' if s_['lo'] >= g13('stabilizer.stiffness_min') else 'FAIL'} |")
    sec.append("")
    block = "\n".join(sec) + "\n"
    if "## Stiffness with 3b keys" in txt:
        head, rest = txt.split("## Stiffness with 3b keys", 1)
        tail = rest.split("\n## ", 1)
        txt = head + block + ("\n## " + tail[1] if len(tail) > 1 else "")
    elif "## Requirement and acceptance" in txt:
        head, rest = txt.split("## Requirement and acceptance", 1)
        txt = head + block + "\n## Requirement and acceptance" + rest
    else:
        txt = txt.rstrip("\n") + "\n\n" + block
    LAYOUT_MD.write_text(txt, encoding="utf-8")
    say("layout file: `## Stiffness with 3b keys` written")
say(f"rows {len(ROWS)}, delete {len(DELETE)}, overlay keys {len(OV)}")
say("SENTINEL r2_layout.py done")
(HERE / "r2_layout.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
