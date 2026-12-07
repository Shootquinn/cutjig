"""Step 12.3 sub-step 4: assemble research/quinn/sketch3d/proposed_overlay_12.3.yaml and design_12.3.yaml.

Sources: overlay_keys_R1.yaml / design_rows_R1.yaml (R1 layout, e0a4cb8), the gate ruling (human, 2026-12-06: split
0 / 600, stroke 600, two HGH15CA blocks per stabilizer carriage, node blocks deleted, receiver seat option B, link 3 x M8),
step12.3_systems_engineer.md (option B key list, stabilizer.stiffness_min 0.143). Every overlay expr is re-evaluated
under params + proposed + overlay before writing; every design dimension is an expression over keys.
Stiffness: the R1 frame FE (r1_layout.py frame_k, copied unchanged) on the option-B, two-block geometry.
Output also: make_layer.json (stiffness, travel, masses) and make_layer.log; last log line SENTINEL make_layer.py done.
"""
import copy
import json
import math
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

DES = "research/quinn/cr_scratch/step12.3_hanger_design.md"
SE = "research/quinn/cr_scratch/step12.3_systems_engineer.md"
BUILD = "research/quinn/cr_scratch/step12.3_engineer_build.md"
RULING = "gate ruling (human, 2026-12-06)"
POSES = ("load", "start", "capture_end", "park", "top_stop")
COL = {"a": 1, "b": 0, "c": 2}            # column letter -> jackscrew.angle index (a 150, b 30, c 270)
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


P0 = L.Params()
R1 = yaml.safe_load((HERE.parent / "step12.3_hanger" / "overlay_keys_R1.yaml").read_text(encoding="utf-8"))["leaves"]


def leaf(value, unit, source, status, expr=None):
    d = {"value": value, "unit": unit, "source": source, "status": status}
    if expr:
        d["expr"] = expr
    return d


def r1(k, **kw):
    d = copy.deepcopy(R1[k])
    d.update(kw)
    return d


DROP = P0.get("base.plate_thickness")      # option B: the stack drops by the run-7 plate thickness (12)
STROKE = 600.0


def minus(k):
    v = P0.get(k)
    return [round(x - DROP, 4) for x in v] if isinstance(v, list) else round(v - DROP, 4)


OB = f"{SE} section 3 option B and Deletion effects key rows; {RULING} item 4 (receiver seat option B, base stack down 12)"
OVL = {
    # ---------------------------------------------------------------- option B: base plate deleted, stack -12
    "base.plate_thickness": leaf(0.0, "mm", f"base plate deleted (Design Notes 26); {OB}", "DECLARED"),
    "icd.floor_above_datum_a": leaf(minus("icd.floor_above_datum_a"), "mm", f"receiver floor 40 - 12: receiver shoulder on the seat flush with the frame top; {OB}", "DERIVED"),
    "icd.datum_a": leaf("frame top plane (base-frame top, receiver-seat top, foot-plate underside, z = 0); receiver floor 28 above it", "",
                        f"{OB}; was base-plate underside", "DECLARED"),
    "receiver.shoulder_z": leaf(0.0, "mm", f"shoulder underside on receiver_seat top flush with the frame top; {OB}", "DERIVED", "base.plate_thickness"),
    "collet.core_stop_z": leaf(minus("collet.core_stop_z"), "mm", "core-seat ledge top = receiver floor + collet.core_seat_height (params rule, G4); option B floor 28", "DERIVED",
                               "icd.floor_above_datum_a + collet.core_seat_height"),
    "stop.collar_top_z": leaf(minus("stop.collar_top_z"), "mm", "check_stack.collar_top_z_A under the layer (receiver frame + floor 28); was 159.84", "DERIVED"),
    "stop.collar_top_z_min": leaf(minus("stop.collar_top_z_min"), "mm", "152.75 - 12 (option B, floor 28)", "DERIVED"),
    "upper.park_z": leaf(minus("upper.park_z"), "mm", "U13 rule: stop.collar_top_z + core.length_install + upper.load_clearance (option B, -12)", "DERIVED",
                         "stop.collar_top_z + core.length_install + upper.load_clearance"),
    "jackscrew.anchor_z": leaf(minus("jackscrew.anchor_z"), "mm", f"975.5 - 12; anchor rides with the stack ({OB})", "DERIVED"),
    "jackscrew.anchor_bearing_z": leaf(minus("jackscrew.anchor_bearing_z"), "mm", "params expr re-set under the layer", "DERIVED", P0.leaf("jackscrew.anchor_bearing_z")["expr"]),
    "jackscrew.top_guide_z": leaf(minus("jackscrew.top_guide_z"), "mm", "params expr re-set under the layer", "DERIVED", P0.leaf("jackscrew.top_guide_z")["expr"]),
    "jackscrew.guide_bearing_z": leaf(minus("jackscrew.guide_bearing_z"), "mm", "params expr re-set under the layer", "DERIVED", P0.leaf("jackscrew.guide_bearing_z")["expr"]),
    "jackscrew.thread_start_z": leaf(minus("jackscrew.thread_start_z"), "mm", "1010.5 - 12 (option B)", "DERIVED"),
    "frame_upper.top_tie_z": leaf(minus("frame_upper.top_tie_z"), "mm", f"params expr re-set under the layer: tie underside 1975.40 z_A, 2035.40 z_S; column 1965.40 unchanged ({OB})",
                                  "DERIVED", P0.leaf("frame_upper.top_tie_z")["expr"]),
    "frame_upper.member_length_rail": leaf(minus("frame_upper.member_length_rail"), "mm", "params expr re-set under the layer (member c top z_A 1923.5)", "DERIVED",
                                           P0.leaf("frame_upper.member_length_rail")["expr"]),
    "tray.z_min_jig": leaf(0.0, "mm", "tray band bottom on the frame top (option B)", "DERIVED", P0.leaf("tray.z_min_jig")["expr"]),
    "tray.z_max_jig": leaf(P0.get("tray.depth"), "mm", "tray band top (option B)", "DERIVED", P0.leaf("tray.z_max_jig")["expr"]),
    **{f"loadcell.{k}": leaf(minus(f"loadcell.{k}"), "mm", "z_A band - 12 (option B: the lift train and its load cell ride with the anchor)", "DERIVED")
       for k in ("carrier_bolt_z", "cell_z", "clamp_bolt_z", "foot_z", "seat_leg_z", "seat_shelf_z", "web_z_top")},
    # ---------------------------------------------------------------- stroke 600 (ruling item 2) under option B
    "guide.stroke": r1("guide.stroke"),
    "stop.height_z": leaf(round(P0.get("upper.park_z") - DROP - STROKE, 4), "mm",
                          f"capture_end tip = park - guide.stroke ({RULING} item 2; R1 pending_stroke_keys 359.84 before the option-B drop, 347.84 after)", "DERIVED",
                          "upper.park_z - guide.stroke"),
    "icd.stop_height": leaf(round(P0.get("upper.park_z") - DROP - STROKE, 4), "mm", "equals stop.height_z (stroke 600, option B)", "DERIVED", "stop.height_z"),
    "stop.height_range": leaf([round(x - DROP + (P0.get("upper.park_z") - P0.get("stop.height_z") - STROKE), 4) for x in P0.get("stop.height_range")], "mm",
                              "both ends raised with stop.height_z (+175) and dropped 12 (option B); stop.start_z = height_range + travel_max", "DERIVED"),
    "stop.start_z": leaf(minus("stop.start_z"), "mm", "unchanged by the stroke ruling; -12 (option B)", "DERIVED"),
    "upper.travel_max": leaf(round(P0.get("stop.start_z")[0] - (P0.get("upper.park_z") - STROKE), 4), "mm",
                             f"start - capture_end with start unchanged: 650 -> 475, core capture 175 lost ({RULING} item 2)", "DERIVED", "stop.start_z[0] - stop.height_z"),
    "upper.park_stroke": leaf(STROKE, "mm", "park - capture_end = guide.stroke", "DERIVED", "upper.park_z - stop.height_z"),
    # ---------------------------------------------------------------- R1 rails, carriages, bracket (ruling items 1 and 3)
    "guide.rail_length": r1("guide.rail_length"),
    "guide.kit_rail_length": r1("guide.kit_rail_length"),
    "guide.block_length_listing": r1("guide.block_length_listing"),
    "guide.ring_bracket_offset": r1("guide.ring_bracket_offset", source=f"lift ring carriage centre below the ring mid-plane: 0, on the run-7 ear ({RULING} item 1; {DES} R1 1)"),
    "guide.stab_block_count": leaf(2, "", f"two HGH15CA blocks in tandem per stabilizer carriage ({RULING} item 3); 9 blocks needed, 8 bought", "DECLARED"),
    "guide.stab_block_pitch": leaf(P0.get("guide.carriage_length"), "mm", "block centre to centre, blocks end to end (end seals touching), one 10 mm plate on both", "DECLARED",
                                   "guide.carriage_length"),
    "guide.stab_lower_block_offset": leaf(600.0, "mm", f"lower block centre above the stabilizer mid-plane: the R1 b = 600 position, which holds the 615.6 rail limit ({RULING} item 1)", "DECLARED"),
    "guide.stab_bracket_offset": leaf(None, "mm", f"b: block-pair centre above the stabilizer mid-plane; second block stacked above ({RULING} items 1, 3: b about 600 to 630)", "DERIVED",
                                      "guide.stab_lower_block_offset + (guide.stab_block_count - 1) * guide.stab_block_pitch / 2"),
    "guide.stab_carriage_span": leaf(None, "mm", "two blocks end to end: overall length of the stabilizer carriage", "DERIVED",
                                     "(guide.stab_block_count - 1) * guide.stab_block_pitch + guide.carriage_length"),
    "guide.carriage_separation": r1("guide.carriage_separation"),
    "guide.path_factor": r1("guide.path_factor"),
    "guide.stab_section_inertia": leaf(None, "mm4", "SHS stab_bracket.tube x stab_bracket.wall, square corners", "DERIVED",
                                       "(stab_bracket.tube * stab_bracket.tube * stab_bracket.tube * stab_bracket.tube - (stab_bracket.tube - 2 * stab_bracket.wall) * (stab_bracket.tube - 2 * stab_bracket.wall) * (stab_bracket.tube - 2 * stab_bracket.wall) * (stab_bracket.tube - 2 * stab_bracket.wall)) / 12"),
    "guide.stab_post_length": leaf(None, "mm", "post free length: ear top to the top-member underside", "DERIVED",
                                   "guide.stab_bracket_offset - stab_bracket.tube / 2 - stabilizer.ring_thickness / 2 - stab_bracket.ear_thickness"),
    "guide.k_stab_post": leaf(None, "N/mm", "post as a cantilever from the top member, load at the ear (flexure at the ear root: no moment); band x0.9 to x4", "DERIVED",
                              "3 * frame_upper.member_E * guide.stab_section_inertia / (guide.stab_post_length * guide.stab_post_length * guide.stab_post_length)"),
    "guide.stab_joint_krot": r1("guide.stab_joint_krot"),
    "guide.stab_plate_krot": r1("guide.stab_plate_krot", source="10 mm plate on one HGH15CA top face, 4 x M4 12.9 at 26 x 26, joint closed at 40 N m; per block, not credited for the second block (conservative); band x0.5 to x1.5"),
    "guide.stab_top_length": leaf(None, "mm", "top member along t from the plate face to the post outer face", "DERIVED",
                                  "stab_bracket.post_t_outer - profile.width / 2 - guide.carriage_height - stab_bracket.plate_thickness"),
    "guide.k_stab_ear": leaf(None, "N/mm", "ear arm stab_bracket.ear_thickness x stab_bracket.tube, in-plane cantilever from the ear-root centre to the post centre plane edge", "DERIVED",
                             "3 * frame_upper.member_E * stab_bracket.ear_thickness * stab_bracket.tube * stab_bracket.tube * stab_bracket.tube / 12 / ((frame_upper.radius + stab_bracket.tube / 2 - (stab_bracket.ear_root_s[0] + stab_bracket.ear_root_s[1]) / 2) * (frame_upper.radius + stab_bracket.tube / 2 - (stab_bracket.ear_root_s[0] + stab_bracket.ear_root_s[1]) / 2) * (frame_upper.radius + stab_bracket.tube / 2 - (stab_bracket.ear_root_s[0] + stab_bracket.ear_root_s[1]) / 2))"),
    "guide.k_flexure": r1("guide.k_flexure"),
    "guide.k_carriage_radial": r1("guide.k_carriage_radial", source="HGH15CA class radial rigidity about 200 N/um per block (guide.carriage_ktheta source); one block credited in the tangential series term; band x0.7 to x1.3"),
    "guide.k_rail_mount": r1("guide.k_rail_mount"),
    "guide.k_ring_ear": r1("guide.k_ring_ear"),
    "guide.k_stab_pitch": leaf(None, "N/mm", "two-block pitch term: (n k_theta + (n - 1) k_radial p^2 / 2) / b^2; blocks in tandem resist the bracket moment F b as a couple at pitch p", "DERIVED",
                               "(guide.stab_block_count * guide.carriage_ktheta * 1000 + (guide.stab_block_count - 1) * guide.k_carriage_radial * guide.stab_block_pitch * guide.stab_block_pitch / 2) / (guide.stab_bracket_offset * guide.stab_bracket_offset)"),
    # k_frame_stab, k_frame_ring, stiffness_* filled below from the FE
    "link.form": r1("link.form", source=f"{DES} R1 5; {RULING} item 5; Loftsman L5 (step12.3_cross_review.md, orchestrator ruling 6b): top end tapped, nothing above the ring top",
                    value="three M8 steel threaded rods (class 4.6, zinc), vertical at r 150 under the ring at 90 / 210 / 330 (pinion.angle), ring underside to stabilizer underside; "
                          "top end M8 tapped blind into the ring underside (M8 x 1.25 helical-coil insert, 1.0 d, in the 12 aluminium-class ring) with a lock nut under the ring, nothing above the ring top; "
                          "bottom end through the stabilizer D9 hole, spherical washer pair (DIN 6319 C/D), nut and jam nut under the stabilizer (spherical washer pair at the stabilizer end only); "
                          "tension only, no lateral role; length set by the bottom nut to level the stabilizer"),
    "link.count": r1("link.count"),
    "link.rod_d": r1("link.rod_d"),
    "link.radius": r1("link.radius", source="inside the stabilizer ring (r 100 to 165) and the ring (bore r 130); D9 clearance hole in the stabilizer, M8 tapped blind (insert) in the ring underside (L5; was D9 clearance, Sean-owned change)"),
    "link.angle": r1("link.angle"),
    "link.length": r1("link.length"),
    "stab_bracket.tube": leaf(50.0, "mm", "steel SHS 50 x 50 x 3 (EN 10219) post and top member", "DECLARED"),
    "stab_bracket.wall": leaf(3.0, "mm", "SHS wall", "DECLARED"),
    "stab_bracket.plate_thickness": leaf(10.0, "mm", "steel carriage plate on both block top faces (8 x M4 12.9)", "DECLARED"),
    "stab_bracket.ear_thickness": leaf(15.0, "mm", "steel ear plate on the stabilizer top, two pieces", "DECLARED"),
    "stab_bracket.post_t_outer": leaf(175.0, "mm", "post outer face, column-local t (outboard of the descent stop t 69.7 to 112.2)", "DECLARED"),
    "stab_bracket.ear_root_s": leaf([90.0, 130.0], "mm", "ear root s band, column-local (beside the roller carrier at |t| 28)", "DECLARED"),
    "stab_bracket.ear_root_t": leaf([40.0, 135.0], "mm", "ear root t band, column-local", "DECLARED"),
    "stab_bracket.form": r1("stab_bracket.form", value="per rail: 10 mm plate on the two stabilizer carriage blocks (8 x M4), SHS 50 x 50 x 3 top member along t, SHS 50 x 50 x 3 post down to a 15 mm ear plate on the stabilizer top; ear bolted to the stabilizer through a two-blade radial flexure; all joints bolted, no welding"),
    "receiver_seat.thickness": leaf(DROP, "mm", f"seat member 12 thick, top flush with the frame top (z_A 0); carries the shoulder and the spigot ({OB})", "DECLARED"),
    "receiver_seat.size_y": leaf(220.0, "mm", "seat y extent: receiver.shoulder_od + 20 (SE section 4 receiver_seat.size y)", "DERIVED", "receiver.shoulder_od + 20"),
    "receiver_seat.spigot_hole_dia": leaf(P0.get("base.spigot_hole_dia"), "mm", "spigot hole moves from the plate to the seat (SE Deletion effects s2:base_spigot_hole)", "DERIVED", "base.spigot_hole_dia"),
    "receiver_seat.material": leaf("6061-T6", "", "SE section 4", "ASSUMED"),
    "receiver_seat.form": leaf("6061-T6 plate between the base-frame plate supports (x +-82, touching their inner faces), y +-110, z_A -12 to 0, D160.4 spigot hole, 4 x M5 tapped on PCD 180 for the shoulder bolts; hung on two 30 x 30 x 3 angles bolted into the support inner-face slots (angles drawn as ASSUMED envelopes receiver_seat_angle_px / _nx; bolts not drawn)",
                               "", f"{OB}; the Engineer picks the member form (sub-step 4)", "DECLARED"),
    "stabilizer.mass": leaf(round(P0.get("stabilizer.mass") - 0.57 - 0.30, 3), "kg",
                            "4.371 - node blocks 0.57 (deleted, R1 gate item 4) - bottom clevis cheeks 0.30 (deleted with the hanger); ring 2.85, carriers 0.354, rollers 0.30 remain (Topologist T2, step12.3_cross_review.md)", "DERIVED"),
    "receiver_seat.angle_leg": leaf(30.0, "mm", "seat hanger angle leg, 30 x 30 x 3 (receiver_seat.form); drawn as an ASSUMED envelope (visual gate F3)", "DECLARED"),
    "receiver_seat.angle_thickness": leaf(3.0, "mm", "seat hanger angle wall (receiver_seat.form)", "DECLARED"),
    "stabilizer.stiffness_min": leaf(0.143, "N/um", f"{SE} section R1: stabilizer-to-frame >= 0.143 (100 N on the rollers, k_r = 0 bound, e_b 1.290); single gating key for both frame paths", "DERIVED"),
    "hanger.residual_stiffness_min": r1("hanger.residual_stiffness_min"),
}

# ---------------------------------------------------------------- evaluate the layer (exprs and the stack)


def layered(ovl):
    P = L.Params()
    P.leaves = {**P.leaves, **ovl}
    return P


def resolve(ovl, passes=6):
    """Fill expr values in dependency order (re-evaluate until stable)."""
    for _ in range(passes):
        P = layered(ovl)
        for k, lf in ovl.items():
            if lf.get("expr"):
                try:
                    v = C.eval_expr(lf["expr"], P, {})
                except Exception:   # noqa: BLE001 (a not-yet-filled input)
                    continue
                lf["value"] = round(float(v), 6)
    return layered(ovl)


P = resolve(OVL)
g = P.get
say("collar_top_z_A under the layer", round(C.collar_top_z_A(P), 4), "| stop.collar_top_z", g("stop.collar_top_z"))
assert abs(C.collar_top_z_A(P) - g("stop.collar_top_z")) < 1e-6

# ---------------------------------------------------------------- stiffness (R1 basis, two-block pitch term)
E_ST, R_ = g("frame_upper.member_E"), g("frame_upper.radius")
B = g("guide.stab_bracket_offset")
terms_stab = {
    "carriage pitch, two blocks": (g("guide.k_stab_pitch"), (0.7, 1.3)),
    "post-top and top-plate joints (2)": (g("guide.stab_joint_krot") / 2 / B ** 2, (0.33, 2.0)),
    "post bending (cantilever)": (g("guide.k_stab_post"), (0.9, 4.0)),
    "top member bending": (E_ST * g("guide.stab_section_inertia") / (g("guide.stab_top_length") * B ** 2), (0.9, 1.1)),
    "plate on block (one block credited)": (g("guide.stab_plate_krot") / B ** 2, (0.5, 1.5)),
    "ear in-plane": (g("guide.k_stab_ear"), (0.7, 1.3)),
    "rail mounting": (g("guide.k_rail_mount"), (0.5, 2.0)),
    "flexure blades": (g("guide.k_flexure"), (0.5, 2.0)),
    "carriage radial": (g("guide.k_carriage_radial"), (0.7, 1.3)),
}
terms_ring = {
    "ring ear plate": (g("guide.k_ring_ear"), (0.7, 1.5)),
    "flexure blades": (g("guide.k_flexure"), (0.5, 2.0)),
    "carriage radial": (g("guide.k_carriage_radial"), (0.7, 1.3)),
    "rail mounting": (g("guide.k_rail_mount"), (0.5, 2.0)),
}


def series(terms, which=None):
    return 1.0 / sum(1.0 / (k * (1.0 if which is None else band[which])) for k, band in terms.values())


kb = {"stab": [series(terms_stab, w) for w in (None, 0, 1)], "ring": [series(terms_ring, w) for w in (None, 0, 1)]}
for nm, (k, b) in terms_stab.items():
    say(f"  stab  {nm:36s} {k:12.1f} N/mm  share {kb['stab'][0] / k * 100:5.1f} %")
for nm, (k, b) in terms_ring.items():
    say(f"  ring  {nm:36s} {k:12.1f} N/mm  share {kb['ring'][0] / k * 100:5.1f} %")
say("per-bracket k (N/mm) nominal, lo, hi: stab", [round(x, 1) for x in kb["stab"]], "ring", [round(x, 1) for x in kb["ring"]])

# poses from the layered S1 stack (z_S)
raw_s1 = L.load_spec(SK / "s1_spec.yaml")
st1 = C.evaluate_spec(P, raw_s1)
TIP = {p: st1["poses"][p]["tip_z_S"] for p in ("load", "start", "capture_end", "park")}
TIP["top_stop"] = TIP["park"] + g("jackscrew.top_stop_overtravel")
say("tips z_S under the layer", {p: round(v, 2) for p, v in TIP.items()}, "| stroke park - capture_end", round(TIP["park"] - TIP["capture_end"], 2))
Z_BASE = C.to_shop_floor(g("base.plate_thickness") + g("frame_upper.foot_plate_thickness"), P)   # column foot (frame_upper z_min)
Z_TIE = C.to_shop_floor(g("frame_upper.top_tie_z"), P)
I_COL, K_TOPROT = g("frame_upper.member_I"), g("frame_upper.top_restraint_plate")
ANG, SIDE = g("jackscrew.angle"), g("guide.rail_side")
say("frame FE: column foot z_S", Z_BASE, "tie underside z_S", round(Z_TIE, 2))


def frame_k(heights, lever, kb_n, foot_krot=None, npts=60):
    """r1_layout.py frame_k, unchanged: three columns fixed at the foot, tops on a rigid tie ring with the plate
    rotational restraint, brackets as tangential springs on a rigid arm `lever` below the column node."""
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
            K[d(ci, pl, 0, 1), d(ci, pl, 0, 1)] += 1e15 if foot_krot is None else foot_krot
            K[d(ci, pl, nn - 1, 1), d(ci, pl, nn - 1, 1)] += K_TOPROT
    PEN = 1e13
    for ci, (k, i) in enumerate(cols):
        th = math.radians(ANG[i])
        er = np.array([math.cos(th), math.sin(th)])
        et = SIDE[i] * np.array([-math.sin(th), math.cos(th)])
        p = R_ * er
        for pl, e in ((0, er), (1, et)):
            v = np.zeros(N)
            v[d(ci, pl, nn - 1, 0)] = 1.0
            v[iT:iT + 2] = -e
            v[iT + 2] = -(p[0] * e[1] - p[1] * e[0])
            K += PEN * np.outer(v, v)
        n = zs.index(heights[k])
        v = np.zeros(N)
        q = R_ * er + 40.0 * et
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
    return min(out), out[0], out[1]


SP_ = g("stabilizer.position_above_tip")
RING_MID = g("ring.position_above_tip") + g("ring.thickness") / 2


def path_k(kind, foot_krot=None, kb_override=None):
    res = {}
    for p in POSES:
        if kind == "stab":
            h, lever = TIP[p] + SP_ + B, B
        else:
            h, lever = TIP[p] + RING_MID - g("guide.ring_bracket_offset"), g("guide.ring_bracket_offset")
        res[p] = frame_k({k: h for k in COL}, lever, kb_override if kb_override is not None else kb[kind][0], foot_krot)[0]
    return res, min(res, key=res.get)


STIFF = {}
for kind in ("stab", "ring"):
    res, worst = path_k(kind)
    kfac = g("guide.path_factor") * kb[kind][0]
    k_eff_frame = 1.0 / (1.0 / res[worst] - 1.0 / kfac)
    lo = path_k(kind, foot_krot=5e8, kb_override=kb[kind][1])[0][worst]
    hi = path_k(kind, kb_override=kb[kind][2])[0][worst]
    rigid = path_k(kind, kb_override=1e12)[0][worst]
    STIFF[kind] = {"by_pose_N_per_mm": {p: round(v, 1) for p, v in res.items()}, "worst_pose": worst,
                   "k_N_per_um": res[worst] / 1000, "lo": lo / 1000, "hi": hi / 1000,
                   "bracket_N_per_mm": kb[kind][0], "three_brackets_N_per_mm": kfac, "frame_rigid_brackets_N_per_mm": rigid,
                   "frame_equiv_N_per_mm": k_eff_frame, "drift_um_100N": 100.0 / res[worst] * 1000,
                   "drift_lo_hi_um": [100.0 / hi * 1000, 100.0 / lo * 1000]}
    say(kind, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in STIFF[kind].items()}))
st, rg = STIFF["stab"], STIFF["ring"]
OVL["guide.k_frame_stab"] = leaf(round(st["frame_equiv_N_per_mm"], 2), "N/mm",
                                 f"frame FE ({BUILD} Stiffness; r1_layout.py frame_k): three 60 x 60 x 4 columns, fixed feet, tie-ring tops (frame_upper.top_restraint_plate), lateral load on the stabilizer at its worst pose ({st['worst_pose']}), two-block carriage at b; series-equivalent of the frame given the bracket springs", "DERIVED")
OVL["guide.k_frame_ring"] = leaf(round(rg["frame_equiv_N_per_mm"], 2), "N/mm", f"as k_frame_stab, ring carriages at the ring mid-plane, worst pose {rg['worst_pose']}", "DERIVED")
K_STAB_EXPR = ("1 / (1 / (guide.path_factor * 1 / (1 / guide.k_stab_pitch + 2 * guide.stab_bracket_offset * guide.stab_bracket_offset / guide.stab_joint_krot "
               "+ 1 / guide.k_stab_post + guide.stab_top_length * guide.stab_bracket_offset * guide.stab_bracket_offset / (frame_upper.member_E * guide.stab_section_inertia) "
               "+ guide.stab_bracket_offset * guide.stab_bracket_offset / guide.stab_plate_krot + 1 / guide.k_stab_ear + 1 / guide.k_rail_mount + 1 / guide.k_flexure "
               "+ 1 / guide.k_carriage_radial)) + 1 / guide.k_frame_stab) / 1000")
OVL["guide.stiffness_stabilizer_frame"] = leaf(None, "N/um",
                                               f"stabilizer-to-frame lateral stiffness at the roller plane, two-block carriage, worst pose {st['worst_pose']}, band {st['lo']:.4f} to {st['hi']:.4f} ({DES} Frame-path stiffness (R1))", "DERIVED", K_STAB_EXPR)
OVL["guide.stiffness_ring_frame"] = r1("guide.stiffness_ring_frame", value=None,
                                       source=f"ring-to-frame lateral stiffness at the ring mid-plane, worst pose {rg['worst_pose']}, band {rg['lo']:.4f} to {rg['hi']:.4f} ({DES} Frame-path stiffness (R1))")
P = resolve(OVL)
k_s, k_r = P.get("guide.stiffness_stabilizer_frame"), P.get("guide.stiffness_ring_frame")
say(f"expr stiffness: stabilizer-to-frame {k_s:.4f} (FE {st['k_N_per_um']:.4f}), ring-to-frame {k_r:.4f} (FE {rg['k_N_per_um']:.4f}); requirement {P.get('stabilizer.stiffness_min')}")
GATE = k_s >= P.get("stabilizer.stiffness_min") and k_r >= P.get("stabilizer.stiffness_min")
say("GATE (both paths >= stabilizer.stiffness_min):", "PASS" if GATE else "FAIL")

# ---------------------------------------------------------------- masses (kg), steel 7.85e-6 kg/mm3 (DECLARED)
RHO = 7.85e-6
tube, wall = g("stab_bracket.tube"), g("stab_bracket.wall")
A_SHS = tube ** 2 - (tube - 2 * wall) ** 2
m_post = A_SHS * g("guide.stab_post_length") * RHO
m_top = A_SHS * g("guide.stab_top_length") * RHO
rs, rt = g("stab_bracket.ear_root_s"), g("stab_bracket.ear_root_t")
m_ear = ((rs[1] - rs[0]) * (rt[1] - rt[0]) + (R_ + tube / 2 - rs[1]) * tube) * g("stab_bracket.ear_thickness") * RHO
m_plate = tube * g("guide.stab_carriage_span") * g("stab_bracket.plate_thickness") * RHO
m_fast = 0.17     # 8 M4, 8 M6, flexure blades, clamp bars per bracket (ASSUMED)
m_bracket = m_post + m_top + m_ear + m_plate + m_fast
m_blocks = 3 * g("guide.stab_block_count") * g("guide.carriage_mass")
# L5 link: rod from 8 into the ring underside to 21.5 under the stabilizer (washer pair 7, nut 6.8, jam nut 5, 2 pitches); per rod 3 nuts, 1 washer pair, 1 insert 0.02 kg (ASSUMED)
LINK_ROD = g("link.length") + g("stabilizer.ring_thickness") + 8.0 + 21.5
m_link = 3 * (math.pi / 4 * 6.8 ** 2 * LINK_ROD * RHO + 0.02)
MASS = {"post": m_post, "top": m_top, "ear": m_ear, "plate": m_plate, "fasteners": m_fast, "bracket_each": m_bracket,
        "brackets_3": 3 * m_bracket, "stab_blocks_6": m_blocks, "links_3": m_link,
        "stabilizer_hung_kg": g("stabilizer.mass") + 3 * m_bracket + m_blocks}   # stabilizer.mass 3.501: node blocks and cheeks out (T2)
MASS["R1_set_in_W"] = 3 * m_bracket + m_blocks + m_link
MASS["link_force_N"] = MASS["stabilizer_hung_kg"] * 9.81 / 3
say("mass", {k: round(v, 3) for k, v in MASS.items()})
OVL["stab_bracket.mass"] = leaf(round(3 * m_bracket, 3), "kg",
                                f"three brackets: post {m_post:.3f}, top {m_top:.3f}, ear {m_ear:.3f}, plate {m_plate:.3f}, fasteners and flexure {m_fast} each; steel 7850 kg/m3; in W (hung on the link)", "DERIVED")
OVL["link.mass"] = leaf(round(m_link, 3), "kg", f"three rods {LINK_ROD:.1f} long (d 6.8 stress-area class) + 9 nuts + 3 spherical washer pairs + 3 inserts (L5 form); in W", "DERIVED")
# L5 thread engagement, top end in the ring (ring.thickness ASSUMED; ring material not keyed: ring.mass over the plate volume)
_ra = math.pi * (g("ring.r_base") ** 2 - (g("ring.clearance_bore") / 2) ** 2) + 3 * (g("ring.lobe_r_out") - g("ring.r_base")) * 2 * g("ring.lobe_half_width")
RING_RHO = g("ring.mass") / (_ra * g("ring.thickness"))
_full = g("ring.thickness") - 1.0 - 1.5 * 1.25     # floor 1.0 (ASSUMED) and bottoming-tap runout 1.5 P (ASSUMED)
THREAD = {"ring_thickness": g("ring.thickness"), "ring_plate_area_mm2": _ra, "ring_density_kg_mm3": RING_RHO,
          "ring_material_class": "aluminium" if RING_RHO < 3.5e-6 else "steel",
          "direct_full_thread_mm": _full, "direct_engagement_d": _full / 8.0, "need_d_aluminium": 1.5, "need_d_steel": 1.0,
          "direct_ok": _full / 8.0 >= (1.5 if RING_RHO < 3.5e-6 else 1.0),
          "insert": "M8 x 1.25 helical-coil insert, stainless wire, nominal length 1.0 d (8.0); STI tap depth 8 + 1.5 P runout + floor 1.0 = 10.9 <= 12",
          "insert_depth_mm": 8.0 + 1.5 * 1.25 + 1.0, "rod_force_N": MASS["link_force_N"]}
say("thread", {k: (round(v, 9) if isinstance(v, float) else v) for k, v in THREAD.items()})

# ---------------------------------------------------------------- travel
TRAVEL = {"stroke": TIP["park"] - TIP["capture_end"], "capture": TIP["start"] - TIP["capture_end"]}
rail_top = TIP["park"] + RING_MID + g("guide.carriage_length") / 2 + g("jackscrew.top_stop_overtravel") + g("guide.rail_end_margin")
rail_bot = rail_top - g("guide.rail_length")
stab_bot_ce = TIP["capture_end"] + SP_ + B - g("guide.stab_carriage_span") / 2
TRAVEL.update(rail_z_S=[rail_bot, rail_top], stab_carriage_bottom_ce=stab_bot_ce, spare_below=stab_bot_ce - g("guide.rail_end_margin") - rail_bot,
              block_gap=(TIP["load"] + RING_MID - g("guide.carriage_length") / 2) - (TIP["load"] + SP_ + B + g("guide.stab_carriage_span") / 2))
TRAVEL["max_stroke"] = TRAVEL["stroke"] + TRAVEL["spare_below"]
_zoff = C.to_shop_floor(0.0, P)
ARM_ZA = [rail_bot - _zoff - g("frame_upper.descent_arm_gap") - g("frame_upper.descent_arm_thickness"), rail_bot - _zoff - g("frame_upper.descent_arm_gap")]   # L10 text
say("travel", {k: (round(v, 2) if isinstance(v, float) else [round(x, 2) for x in v]) for k, v in TRAVEL.items()})

# ---------------------------------------------------------------- design rows


def rect_expr(i, s0, s1, t0, t1):
    def pt(s, t):
        return [f"({s}) * cosd(jackscrew.angle[{i}]) - guide.rail_side[{i}] * ({t}) * sind(jackscrew.angle[{i}])",
                f"({s}) * sind(jackscrew.angle[{i}]) + guide.rail_side[{i}] * ({t}) * cosd(jackscrew.angle[{i}])"]
    return [pt(s0, t0), pt(s1, t0), pt(s1, t1), pt(s0, t1)]


SPEC = {}
for sk in ("s4", "s3", "s6", "s2", "s1"):
    for r_ in L.load_spec(SK / f"{sk}_spec.yaml")["features"]:
        SPEC.setdefault(r_["id"], []).append((sk, r_))


def spec_row(i, sketch=None):
    return copy.deepcopy(next(r for s, r in SPEC[i] if sketch in (None, s)))


SRC = f"{BUILD}; {DES} R1"
SPZ = "tip + stabilizer.position_above_tip"
ZC = f"{SPZ} + guide.stab_bracket_offset"
STAB_TOP = f"{SPZ} + stabilizer.ring_thickness / 2"
S_LO, S_HI = "frame_upper.radius - stab_bracket.tube / 2", "frame_upper.radius + stab_bracket.tube / 2"
T_BLK = "profile.width / 2 + guide.carriage_height"
T_PL = f"{T_BLK} + stab_bracket.plate_thickness"
POST_T0 = "stab_bracket.post_t_outer - stab_bracket.tube"
GK = ["guide.stab_bracket_offset", "guide.stab_carriage_span", "stabilizer.position_above_tip", "jackscrew.angle", "guide.rail_side", "frame_upper.radius",
      "stab_bracket.tube"]


def nb(i, cls, g_min=None, why=""):
    return {"id": i, "class": cls, "g_min": g_min, "source": f"design 12.3 R1: {why}" if why else "design 12.3 R1"}


def row(id_, role, sketch, kind, name, shape, keys, z_rule, plan=None, place=None, moves=True, extra=None, neighbours=()):
    r = {"id": id_, "sketch": sketch, "role": role, "name": name, "shape": shape, "kind": kind, "axis": "Z" if kind == "cylinder" else None,
         "projection": "rectangle", "keys": keys, "z_rule": z_rule, "moves": moves, "chain": ["weight"] if role == "link" else ["lateral"],
         "label": None, "sense": [], "revision": "12.3", "source": SRC, "status": "DECLARED", "neighbours": list(neighbours)}
    if plan is not None:
        r["plan_poly"] = plan
    if place is not None:
        r["place"] = place
    if extra:
        r.update(extra)
    return r


ROWS = []
RAIL_ZMAX = ("park_tip + ring.position_above_tip + ring.thickness / 2 + guide.carriage_length / 2 + jackscrew.top_stop_overtravel + guide.rail_end_margin")
RAIL_ZMIN = f"{RAIL_ZMAX} - guide.rail_length"
G10 = 10.0
for k, i in COL.items():
    dk = (lambda n: n if k == "a" else f"{n}_{k}")   # descent-stop ids: member a carries no suffix
    rs6 = spec_row(f"rail_{k}", "s6")
    ROWS.append(row(f"rail_{k}", "rail", "s6", "prism", "guide rail",
                    f"HGR15 cut to guide.rail_length 850 from the 1200 kit rail (hole ends 35 / 35 on the 60 pitch), column {k} rail-side face as run 7; top at park + top stop + half block + margin; bottom 10 above descent_arm_{k}; carries carriage_{k} and stab_carriage_{k}",
                    rs6["keys"] + ["guide.rail_length"], {"z_min": RAIL_ZMIN, "z_max": RAIL_ZMAX}, place=rs6["place"], moves=False,
                    neighbours=[nb(f"stab_carriage_{k}", "N", None, "block wraps the rail (as carriage / rail N)")]))
    cs6 = spec_row(f"carriage_{k}", "s6")
    ROWS.append(row(f"stab_carriage_{k}", "stab_carriage", "s6", "prism", "stabilizer carriage (two blocks)",
                    f"two HGH15CA blocks in tandem on rail_{k}, end to end (pitch guide.stab_block_pitch); pair centre guide.stab_bracket_offset above the stabilizer mid-plane; carries stab_plate_{k}; moves with the stabilizer",
                    cs6["keys"] + GK + ["guide.stab_block_count", "guide.stab_block_pitch"],
                    {"z_min": f"{ZC} - guide.stab_carriage_span / 2", "z_max": f"{ZC} + guide.stab_carriage_span / 2"}, place=cs6["place"], extra={"rail": f"rail_{k}"},
                    neighbours=[nb(f"rail_{k}", "N", None, "block wraps the rail"), nb(f"stab_plate_{k}", "C", 0, "plate on the block top faces"),
                                nb(f"frame_upper_{k}", "G", 4.3, "block body 4.3 over the column face, as carriage_*"),
                                nb(f"carriage_{k}", "G", G10, "lift carriage above on the same rail")]))
    parts = {
        "stab_plate": ("plate", "stabilizer carriage plate", "steel plate 10 thick on both block top faces, 8 x M4 12.9; two M6 to the top member",
                       [rect_expr(i, S_LO, S_HI, T_BLK, T_PL)], {"z_min": f"{ZC} - guide.stab_carriage_span / 2", "z_max": f"{ZC} + guide.stab_carriage_span / 2"},
                       [nb(f"stab_carriage_{k}", "C", 0, "plate on the blocks"), nb(f"stab_top_{k}", "C", 0, "bolted end plate"),
                        nb(f"rail_{k}", "G", G10, "plate over the rail"), nb(f"frame_upper_{k}", "G", G10, "plate beside the column")]),
        "stab_top": ("prism", "stabilizer bracket top member", "SHS 50 x 50 x 3 along t from the plate to over the post, at the block-pair height; bolted end plates",
                     [rect_expr(i, S_LO, S_HI, T_PL, "stab_bracket.post_t_outer")], {"z_min": f"{ZC} - stab_bracket.tube / 2", "z_max": f"{ZC} + stab_bracket.tube / 2"},
                     [nb(f"stab_plate_{k}", "C", 0, "bolted end plate"), nb(f"stab_post_{k}", "C", 0, "post under the top member"),
                      nb(dk("descent_arm"), "G", G10, "descent arm below"), nb(dk("descent_stop_post"), "G", G10, "descent post inboard"),
                      nb(dk("descent_stop"), "G", G10, "descent pad inboard")]),
        "stab_post": ("prism", "stabilizer bracket post", "SHS 50 x 50 x 3 vertical, outboard of the descent stop, ear top to the top member; bolted end plates",
                      [rect_expr(i, S_LO, S_HI, POST_T0, "stab_bracket.post_t_outer")],
                      {"z_min": f"{STAB_TOP} + stab_bracket.ear_thickness", "z_max": f"{ZC} - stab_bracket.tube / 2"},
                      [nb(f"stab_top_{k}", "C", 0, "post under the top member"), nb(f"stab_ear_{k}", "C", 0, "post on the ear arm"),
                       nb(dk("descent_arm"), "G", G10, "post beside the descent arm"), nb(dk("descent_stop_post"), "G", G10, "post outboard of the descent post"),
                       nb(dk("descent_stop"), "G", G10, "post outboard of the pad")]),
        "stab_ear": ("plate", "stabilizer ear", "steel plate 15 thick, two pieces: root on the stabilizer top (two-blade radial flexure under the root, not drawn), arm out under the post; clear of the rollers and the lift train",
                     [rect_expr(i, "stab_bracket.ear_root_s[0]", "stab_bracket.ear_root_s[1]", "stab_bracket.ear_root_t[0]", "stab_bracket.ear_root_t[1]"),
                      rect_expr(i, "stab_bracket.ear_root_s[1]", S_HI, POST_T0, "stab_bracket.post_t_outer")],
                     {"z_min": STAB_TOP, "z_max": f"{STAB_TOP} + stab_bracket.ear_thickness"},
                     [nb(f"stab_post_{k}", "C", 0, "post on the ear arm"), nb("stabilizer_ring", "C", 0, "ear root on the stabilizer top (flexure)"),
                      nb(f"roller_carrier_{k}", "G", G10, "roller carrier beside the ear root")]),
    }
    for nm, (kind, name, shape, plan, zr, nbs) in parts.items():
        ROWS.append(row(f"{nm}_{k}", "bracket", "s6", kind, name, shape, GK + ["stabilizer.ring_thickness", "stab_bracket.plate_thickness", "stab_bracket.ear_thickness",
                                                                                 "stab_bracket.post_t_outer", "profile.width", "guide.carriage_height"],
                        zr, plan=plan, neighbours=nbs))
    # Sean-owned changed rows (z only; plan and place from the spec row)
    arm = spec_row(dk("descent_arm"), "s6")
    assert "965.64 to 985.64 z_A" in arm["shape"], f"{dk('descent_arm')}: run-7 arm z_A text not found"
    arm["shape"] = arm["shape"].replace("965.64 to 985.64 z_A", f"{ARM_ZA[0]:.2f} to {ARM_ZA[1]:.2f} z_A (run-7 height + 1.40, then option B -12)")   # L10
    ROWS.append(row(dk("descent_arm"), "other", "s6", arm["kind"], arm["name"], arm["shape"] + " | 12.3 R1: z held 10 under the cut rail bottom (run-7 height + 1.40), not tied to the raised capture_end (Sean-owned change)",
                    arm["keys"] + ["guide.rail_length"], {"z_min": f"{RAIL_ZMIN} - frame_upper.descent_arm_gap - frame_upper.descent_arm_thickness",
                                                          "z_max": f"{RAIL_ZMIN} - frame_upper.descent_arm_gap"}, plan=arm.get("plan_poly"), place=arm.get("place"), moves=False))
    post = spec_row(dk("descent_stop_post"), "s6")
    ROWS.append(row(dk("descent_stop_post"), "other", "s6", post["kind"], post["name"], post["shape"] + " | 12.3 R1: post from the arm top up to the pad raised with capture_end (+175.00 against the base stack; +163.00 z_S against run 7, stack down 12) (Sean-owned change)",
                    post["keys"] + ["guide.rail_length"], {"z_min": f"{RAIL_ZMIN} - frame_upper.descent_arm_gap", "z_max": "ring_bottom_low - stop.pad_thickness"},
                    plan=post.get("plan_poly"), place=post.get("place"), moves=False))
for j in range(3):
    ROWS.append(row(f"link_{int(P0.get('pinion.angle')[j])}", "link", "s6", "cylinder", "stabilizer link rod",
                    "M8 steel threaded rod at r link.radius, theta link.angle[j], ring underside to stabilizer top (drawn face to face); top end tapped blind into the ring underside (helical-coil insert) "
                    "with a lock nut under the ring, nothing above the ring top; bottom end through the stabilizer D9 hole, spherical washer pair, nut and jam nut under the stabilizer; tension only",
                    ["link.radius", "link.angle", "link.rod_d", "ring.position_above_tip", "stabilizer.position_above_tip", "stabilizer.ring_thickness"],
                    {"z_min": STAB_TOP, "z_max": "ring_bottom"},
                    place={"r_in": "link.radius", "r_out": "link.radius", "theta": f"link.angle[{j}]", "half_width": "link.rod_d / 2", "footprint": "round"},
                    neighbours=[nb("stabilizer_ring", "C", 0, "rod nut under the stabilizer"), nb("ring", "C", 0, "rod at the ring underside (tapped, L5)")]
                    + [nb(f"stab_ear_{k}", "G", G10, "rod beside the ear root") for k in COL]))
assert [int(x) for x in P0.get("pinion.angle")] == [int(x) for x in OVL["link.angle"]["value"]], "link.angle != pinion.angle"
# node blocks deleted (ruling item 4): replaced by geometry-free rows (no z_rule), reason carried for not_modelled
for a in P0.get("stabilizer.roller_angle"):
    nid = f"node_block_{int(a)}"
    nr = spec_row(nid, "s6")
    ROWS.append({"id": nid, "sketch": "s6", "role": "other", "name": nr["name"], "kind": nr["kind"], "shape": "deleted with the triangle hanger",
                 "deleted": f"deleted, Detail 12.3 R1 gate item 4 ({RULING}): no hanger strut lands on the stabilizer", "revision": "12.3", "source": SRC,
                 "status": "DECLARED", "moves": True, "neighbours": []})
# receiver seat (option B): plate between the plate supports, top flush with the frame top, spigot hole
NSEG = 36   # per half circle; vertices on r / cos(half step): chords tangent to the hole circle (hole >= the drawn diameter)


def seat_half(sign):
    hx, hy = "frame.support_x - profile.width / 2", "receiver_seat.size_y / 2"
    rr = f"receiver_seat.spigot_hole_dia / 2 / cosd({90 / NSEG:g})"
    pts = [[f"-({hx})", "0"], [f"-({rr})", "0"]]
    for n in range(1, NSEG):
        a = 180.0 - n * 180.0 / NSEG
        pts.append([f"({rr}) * cosd({a:g})", f"{sign} * ({rr}) * sind({a:g})"])
    pts += [[f"{rr}", "0"], [f"{hx}", "0"], [f"{hx}", f"{sign} * ({hy})"], [f"-({hx})", f"{sign} * ({hy})"]]
    return pts


ROWS.append(row("receiver_seat", "receiver_seat", "s2", "plate", "receiver seat",
                "6061-T6 plate between the base-frame plate supports (x +-82, on their inner faces), y +-110, z_A -12 to 0, top flush with the frame top; D160.4 spigot hole; 4 x M5 tapped on PCD 180 for the shoulder bolts; hung on two 30 x 30 x 3 angles in the support slots (angles drawn as ASSUMED envelopes receiver_seat_angle_px / _nx)",
                ["frame.support_x", "profile.width", "receiver_seat.size_y", "receiver_seat.thickness", "receiver_seat.spigot_hole_dia"],
                {"z_min": "-receiver_seat.thickness", "z_max": 0}, plan=[seat_half(1), seat_half(-1)], moves=False,
                neighbours=[nb("receiver_shoulder", "C", 0, "shoulder on the seat (Design Notes 32 seat face)"), nb("base_frame", "C", 0, "seat on the support inner faces"),
                            nb("receiver_spigot", "G", 0.1, "spigot in the seat hole (was base_plate G 0.10)"), nb("receiver", "G", 0.1, "Step 7 receiver spigot in the seat hole"),
                            nb("stabilizer_ring", "G", G10, "S1-5b floor clearance (was base_plate)")]))
sp4 = spec_row("receiver_spigot", "s4")
sp4.update(z_rule={"z_min": "-receiver_seat.thickness", "z_max": 0}, revision="12.3", source=SRC, status="DECLARED", sketch="s4", role="other",
           shape=sp4["shape"] + " | 12.3 option B: spigot z_A -12 to 0 in the receiver_seat hole")
sp4["section_true"] = {"spigot": ["receiver.floor_hole_dia / 2", "receiver.spigot_od / 2", "-receiver_seat.thickness", 0]}
sp4["neighbours"] = []
sp4["keys"] = [k for k in sp4["keys"] if k not in ("base.plate_thickness", "base.spigot_hole_dia")] + ["receiver_seat.thickness", "receiver_seat.spigot_hole_dia"]   # T7
ROWS.append(sp4)

# verify: every row expression evaluates under the layer at every pose (S6 stack names; s2/s4 hosts use their own)
for r_ in ROWS:
    if not r_.get("z_rule"):
        continue
    for e in list(r_["z_rule"].values()):
        C.eval_expr(e, P, {**st1["poses"]["load"]["vars_z_A"]})

# ---------------------------------------------------------------- write
ovl_tree = {}
for k, lf in OVL.items():
    a, b = k.split(".", 1)
    ovl_tree.setdefault(a, {})[b] = lf
with open(S3D / "proposed_overlay_12.3.yaml", "w", encoding="utf-8") as fh:
    fh.write("# Step 12.3 overlay (The Engineer, 2026-12-06): option-B drop, stroke 600, R1 rail-guided stabilizer with two-block carriages.\n"
             "# Layer after T3D-0: params.yaml + docs/sketches/proposed_params.yaml + this file, this file winning. Script: "
             "research/quinn/cr_scratch/step12.3_build/make_layer.py\n")
    yaml.safe_dump(ovl_tree, fh, sort_keys=False, width=200, allow_unicode=True)
design = {"receiver_seat": {"option": "B", "seat_id": "receiver_seat", "ruled_by": "human (gate, Detail 12.3 item 3 R1)", "date": "2026-12-06",
                            "source": f"{RULING} item 4; Design Notes 26 R1; {SE} section 3 option B"},
          "rows": ROWS}
with open(S3D / "design_12.3.yaml", "w", encoding="utf-8") as fh:
    fh.write("# Step 12.3 design rows (The Engineer, 2026-12-06): spec-row schema plus sketch, role, rail, deleted.\n"
             "# Dimensions are expressions over params + proposed + proposed_overlay_12.3.yaml. Script: research/quinn/cr_scratch/step12.3_build/make_layer.py\n")
    yaml.safe_dump(design, fh, sort_keys=False, width=200, allow_unicode=True)

json.dump({"stiffness": STIFF, "terms_stab": {k: v[0] for k, v in terms_stab.items()}, "terms_ring": {k: v[0] for k, v in terms_ring.items()},
           "bracket_k": kb, "mass": MASS, "thread": THREAD, "travel": TRAVEL, "tips_z_S": TIP, "gate": GATE, "k_expr": {"stab": k_s, "ring": k_r}},
          open(HERE / "make_layer.json", "w"), indent=1)
say(f"rows {len(ROWS)}, overlay keys {len(OVL)}")
say("SENTINEL make_layer.py done")
(HERE / "make_layer.log").write_text("\n".join(LOG) + "\n", encoding="utf-8")
