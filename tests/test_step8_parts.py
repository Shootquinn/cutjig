"""Step 8.4 CAD suite for the Step 8.5 and 8.6 parts (LLM-PLM 7.1, 7.2). Work order and part list:
research/sean/cr_scratch/step8.4_engineer_work_order.md (sections 1 and 6). Red on stubs: every discriminator fails with "part <id>: MISSING"
or "ABSENT FEATURE" until the module named in PARTS builds the part and the probe measures it. Controls (invariant, green_at_4) call the
same predicates with a good value (passes) and a planted bad value (fires).

ARTIFACT CONTRACT (8.5 and 8.6 build to these names; 8.4 has none of them)
---------------------------------------------------------------------------
build_parts/<module>.py            module named in PARTS["module"]; one build entry per part design; printed parts export
                                   PRINT_PLACEMENT[<part id>], the rigid placement from the jig frame to the print bed
output/step8/<part id>.step        one STEP per part design (all instances in one compound), jig frame z_S (floor 0), start pose
results/probes/step8_parts.json    written by tests/probes/probe_step8_parts.py (an 8.5 deliverable) under freecadcmd, read-only on the
                                   STEP files; sentinel PROBE_OK; key "instances": {<instance id>: {
                                     valid, solids, volume_mm3, mass_kg, bbox [x0, y0, z0, x1, y1, z1] (z_S, start pose),
                                     min_dist {<other id>: {<pose>: mm}}  (pose in load, start, capture_end, park, top_stop; the other id is a
                                                                           built instance id or a Quinn solid id from solids_<pose>.json),
                                     holes [{"d": mm, "c": [x, y, z], "axis": [ux, uy, uz]}]  (one entry per cylindrical bore; c is the
                                                                           midpoint of the bore axis inside the solid; bought mates carry
                                                                           their catalogue holes),
                                     print_bbox [dx, dy, dz]  (printed parts only: bbox of the solid after PRINT_PLACEMENT[<part id>]),
                                     datums {<name>: value}  (each name measured from the solid as DATUMS states; never copied from params)}}
                                   min_dist keys found in ALL_INST name the built instance; the probe does not measure the Quinn solid of
                                   the same id (Quinn ids are read only by W3 and the hole zones through quinn()).
results/step8_ratings.json         8.5 and 8.6 strength checks: {<rating id>: {"load": value, "capacity": value, "unit": params leaf unit,
                                   "basis": text}}
Quinn's layout solids: research/quinn/sketch3d/out/solids_<pose>.json (fixed items and envelopes, z_S).
Params: params.yaml, then docs/sketches/proposed_params.yaml for keys params.yaml lacks (liftmotor.*, ring.*, loadcell.*).
Lift motor: NEMA 17 frame geometry is DECLARED (NEMA ICS 16 frame 17: face 42.3 square, M3 on a 31.0 square, pilot 22.0 x 2.0, shaft 5;
Sean, Step 8.4). Body length is not constrained: the probe builds motor_keepout_<x>, a 42.3 square prism from the motor mounting face down
liftmotor.rear_keepout (NEW), and W11 fails on any part inside it. Holding torque and pull-out curve stay pending (Step 8.6).
"""
import ast
import copy
import functools
import json
import math
import os
import pathlib
import re

import pytest
import yaml

import sys

import cad_helpers as H
from build_parts import common

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "probes"))
import leg_copy as LEG  # noqa: E402  (DN 63 (z) named exception: Quinn solids of the handed leg parts, legs a and c = leg b rotated)

ROOT = common.ROOT
PROBE = ROOT / "results" / "probes" / "step8_parts.json"
RATINGS = pathlib.Path(os.environ["STEP8_RATINGS"]) if os.environ.get("STEP8_RATINGS") else ROOT / "results" / "step8_ratings.json"     # env: scratch copy (red-first runs)
STEP_DIR = ROOT / "output" / "step8"
QUINN = ROOT / "research" / "quinn" / "sketch3d" / "out"
WORK_ORDER = ROOT / "research" / "sean" / "cr_scratch" / "step8.4_engineer_work_order.md"
POSES = ("load", "start", "capture_end", "park", "top_stop")
ENV_TOL = 0.5      # mm, envelope containment
POS_TOL = 0.2      # mm, hole coaxiality and plan points
D_TOL = 0.1        # mm, hole diameter
ZONE_GROW = 5.0    # mm, hole zone = Quinn start-pose bbox grown by this: bore midpoint sits half the 4 mm tube wall inside the mating face, plus 3 (column c faces are axis-aligned)
MOTOR = "lift motor: NEMA 17 frame DECLARED (NEMA ICS 16), body length open behind the rear keep-out"


# ------------------------------------------------------------------ params (layered)
@functools.lru_cache(maxsize=1)
def _load_layered():
    p = common.load_params()
    over = yaml.safe_load((ROOT / "docs" / "sketches" / "proposed_params.yaml").read_text(encoding="utf-8")) or {}

    def fill(dst, src):
        for k, v in src.items():
            if k not in dst:
                dst[k] = v
            elif isinstance(dst[k], dict) and isinstance(v, dict) and not common.is_leaf(dst[k]):
                fill(dst[k], v)
    fill(p, over)
    return p


def K(key, p=None):
    """Existing key; a missing one is a MISSING params key."""
    try:
        return common.get(p or _load_layered(), key)
    except KeyError:
        raise AssertionError(f"MISSING: params key {key}")


def N(key, p=None):
    """NEW key proposed by the 8.4 work order: absent until 8.5 / 8.6 writes it back (params gap)."""
    try:
        return common.get(p or _load_layered(), key)
    except KeyError:
        raise AssertionError(f"ABSENT FEATURE: params key {key} (NEW at 8.4, write-back at 8.5 / 8.6)")


def nonempty(key, p=None):
    """NEW list key whose length is a hole count: an empty list would pass a count of 0, so it reads as absent."""
    v = N(key, p)
    assert v, f"ABSENT FEATURE: params key {key} is empty (NEW at 8.4, write-back at 8.5 / 8.6)"
    return v


def D(p=None):
    return K("jig.datum_a_above_floor", p)


# ------------------------------------------------------------------ part table (work order sections 1 and 6; re-pinned at 8.6.2, Design Notes 62, 63)
X = "abc"
COL_DEG = {"a": 150.0, "b": 30.0, "c": 270.0}   # column azimuths (DECLARED, Quinn 12.4; params jackscrew.angle lists the same three)
QUINN_R = 290.0                                 # mm, column radius of Quinn's layout solids (DECLARED); params frame_upper.radius is 311 (DN 63 (a))
SLOT_HALF = 15.0                                # mm, 30-series T-slot centre lines sit 15 either side of the face centre (slot pitch 30, DECLARED)
HGR15_THRU, HGR15_CBORE = 4.5, 7.5              # mm, HIWIN HGR15 rail bolt hole and counterbore (DECLARED, catalogue; read on the built rail, MEASURED)
def _quinn_park_z():
    """T-130: upper.park_z of Quinn's solids is read from his overlay (DECLARED there, 947.84 today), not copied here; the built top of stack sits park_dz above it (DN 63 (h))."""
    ov = yaml.safe_load((ROOT / "research" / "quinn" / "sketch3d" / "proposed_overlay_12.3.yaml").read_text(encoding="utf-8"))
    return float(ov["upper"]["park_z"]["value"])


QUINN_PARK_Z = _quinn_park_z()
POSE_DZ_Q = {"load": 125.0, "start": 0.0, "capture_end": -500.0, "park": 125.0, "top_stop": 130.0}   # Quinn's moving group offsets (MEASURED, solids_<pose>.json ring; the probe asserts them)
LINK_AZ = (90, 210, 330)
SIDE_SEAT = {"a": -1.0, "b": -1.0, "c": -1.0}   # t sign of the load-cell seat leg: every leg is a copy of leg b (DN 63 (z); Quinn drew leg a at +1, solids_start.json col_box; build_parts/step8col.py SIDE_SEAT)
TOWER_RODS = 2                                  # two M8 rods per tower (params tower.rod text, Step 8.6.4 close; the key carries diameters, not a count)
TIE_IDS = [f"tie_seg_{k}" for k in range(1, 10)]      # 9 printed arcs (round 3, DN 63 (a)), three per bay, bay order 1-2-3, 4-5-6, 7-8-9
TIE_BRIDGE_IDS = ["tie_seg_2", "tie_seg_5", "tie_seg_8"]   # T-133: the middle arc of each bay is a printed bridge arc outboard of the motors and hood (DN 63 (i), B1 (ii))
TIE_BAYS = [TIE_IDS[b:b + 3] for b in (0, 3, 6)]
BRIDGE_CLEAR = 10.0                                   # mm, least gap bridge arc to motor and hood (DN 63 (i), B1 (ii): 10.0 at the worst pose, DERIVED by the Engineer)
BRIDGE_NEAR = ("hood_23c", "motor23_{x}", "motor17_{x}")      # Quinn solids the review close measured the arcs against (step8.6.4_engineer_review_close.md section 5)
CLEAT_BLOCK_BOLTS = 4       # T-134: steel cleat block on the arm plate, 4 M8 through-bolts (DN 63 (i), B3); height, bolt z and s are read from params (T-139)
CLEAT_EDGE_MIN = 1.0       # x bolt diameter, centre to block end (ASSUMED working value; 1.0 d)
LINK_PIPES = [f"link_pipe_{a}_{k}" for a in LINK_AZ for k in (0, 1)]
LINK_SOCKETS = [f"link_socket_{a}_{e}" for a in LINK_AZ for e in ("top", "bot")]
# Quinn 12.4 solids that the 8.6.1 layout replaces (columns at R 311, rails at t -15 / +15, PVC links, printed tie ring and tower): no clearance list names them
SUPERSEDED_Q = tuple(f"{b}_{x}" for b in ("rail", "rail_low", "carriage", "stab_carriage", "frame_upper", "tie_post", "foot_plate", "floor_pad",
                                          "foot_gusset_l", "foot_gusset_r", "node_bracket_acute", "node_bracket_obtuse", "base_member") for x in X) + \
    ("top_tie_plate", "link_90", "link_210", "link_330", "stand_node")


def per(tmpl, xs=X):
    return [tmpl.format(x=x) for x in xs]


def qd(base, x):
    """Quinn's descent ids: descent_arm, descent_arm_b, descent_arm_c."""
    return base if x == "a" else f"{base}_{x}"


def col(lists):
    return [[t.format(x=x) if "{x}" in t else t for t in lists] for x in X]


def ride_dr(p=None):
    """Radial shift of everything that rides the column, from Quinn's R 290 to params frame_upper.radius (DN 63 (a)); never negative."""
    return max(0.0, K("frame_upper.radius", p) - QUINN_R)


def ride_box(env, i, dr):
    """Layout box grown by `dr` on the outward side of the column azimuth of instance i (suffix a, b, c); the inboard side keeps Quinn's value."""
    c, s_ = math.cos(math.radians(COL_DEG[i[-1]])), math.sin(math.radians(COL_DEG[i[-1]]))
    return [env[0] - dr * max(-c, 0.0), env[1] - dr * max(-s_, 0.0), env[2], env[3] + dr * max(c, 0.0), env[4] + dr * max(s_, 0.0), env[5]]


def col_env(p, i):
    """World box of the whole 60 x 60 column on its azimuth at R, z from datum A for the column length (ruling 17: whole 1540)."""
    th, h = math.radians(COL_DEG[i[-1]]), K("profile.width", p) / 2.0
    cx, cy, hx, hy = K("frame_upper.radius", p) * math.cos(th), K("frame_upper.radius", p) * math.sin(th), h * (abs(math.cos(th)) + abs(math.sin(th))), \
        h * (abs(math.sin(th)) + abs(math.cos(th)))
    return [cx - hx, cy - hy, D(p), cx + hx, cy + hy, D(p) + K("frame_upper.column_length", p)]


def t_member_env(key):
    """World box of a whole T-frame member lying on the strips: crossbar along x at y_c, stem along y at x 0 (params base.t_crossbar, base.t_stem)."""
    def f(p, i):
        h, d = K("profile.width", p) / 2.0, D(p)
        if key == "base.t_crossbar":
            length, yc = K(key, p)
            return [-length / 2.0, yc - h, d - 2 * h, length / 2.0, yc + h, d]
        length, y_end = K(key, p)
        return [-h, y_end, d - 2 * h, h, y_end + length, d]
    return f


def saddle_points(x, p):
    """Plan points of the 12 top M6 of the foot saddle on column x: rows |u| from the column centre along the member, on both slot lines (DN 63 (f))."""
    th, R = math.radians(COL_DEG[x]), K("frame_upper.radius", p)
    cx, cy = R * math.cos(th), R * math.sin(th)
    m, n = ((1.0, 0.0), (0.0, 1.0)) if x in "ab" else ((0.0, 1.0), (1.0, 0.0))      # a, b on the crossbar (x), c on the stem (y)
    return [[cx + sg * u * m[0] + v * n[0], cy + sg * u * m[1] + v * n[1]] for u in K("base.t_foot_bolt_rows", p) for sg in (-1, 1) for v in (-SLOT_HALF, SLOT_HALF)]


# Hole positions of the 8.6.4 close (DECLARED build constants, build_parts/step8col.py BOT_FOOT_ST, ARM_SIDE, LINK_BOLT_ST; Step 8.6.4 close, Loftsman F1, F3, F4)
BOT_FOOT_ST = [(s_, t_) for s_ in (125.0, 135.0, 145.0) for t_ in (37.0, 49.0)]      # bottom bracket / stabilizer ring: 3 rows x 2 = 6 inserts per foot, column frame (s, t)
ARM_SIDE = {"a": 1.0, "b": 1.0, "c": 1.0}                                              # t sign of the bracket arm, opposite the load-cell seat (one value on every leg, DN 63 (z))
LINK_BOLT_ST = [(137.5, -44.0), (137.5, 44.0), (146.5, -44.0), (146.5, 44.0)]         # PVC link socket bolts, link frame (s radial at the link azimuth, t)


def foot_points(x, p=None):
    """T-131: plan points of the 6 bracket inserts / clearance holes of column x (world xy, from the column frame)."""
    th = math.radians(COL_DEG[x])
    return [[s_ * math.cos(th) - ARM_SIDE[x] * t_ * math.sin(th), s_ * math.sin(th) + ARM_SIDE[x] * t_ * math.cos(th)] for s_, t_ in BOT_FOOT_ST]


def link_points(az, p=None):
    """T-131: plan points of the 4 socket bolts at one link azimuth (all three azimuths when az is None)."""
    azs = LINK_AZ if az is None else (az,)
    return [[s_ * math.cos(math.radians(a)) - t_ * math.sin(math.radians(a)), s_ * math.sin(math.radians(a)) + t_ * math.cos(math.radians(a))]
            for a in azs for s_, t_ in LINK_BOLT_ST]


def tower_insert_count(p):
    """HGR15 holes per tower: the rail holes above the column top (heat-set inserts in the tower face), for both rails of the column."""
    e, pitch = N("guide.rail_bolt_end", p), N("guide.rail_bolt_pitch", p)
    top = D(p) + K("frame_upper.column_top_z", p)
    n = rail_holes(p, "guide.rail_length")
    return sum(sum(1 for k in range(n) if K(key, p)[0] + D(p) + e + k * pitch > top) for key in ("guide.lift_rail_z", "guide.rail_z"))   # [Step 8.75 S-4, DN 63 (o)] one lift and one stabilizer rail per tower


TAGS = ("090p0", "092p5", "095p0", "097p5", "100p0", "102p5", "105p0")

# Hole spec fields: name, d, count (per group), pitch, radius, points (params key of plan points, or a callable (x, p) -> points; only holes at the points count),
# mate (instance id template or list, or a callable x -> id), zone (Quinn solid id template or callable x -> id; holes outside its start bbox grown
# ZONE_GROW are dropped first), zone_axes ("xyz" or "xy"), per_x (single-instance part: one group per x in X), ride (zone s range grows outward by
# ride_dr: the column carries the item at R 311, Quinn drew it at R 290). A None entry in "holes" is a RETIRED spec: it keeps its index so the other
# W4 ids do not change (RETIRE rows in step83_change_list.md section 5).
# Part rows with `envb` take their W3 box from params (callable (p, instance id) -> box); `ride` grows a Quinn layout envelope by ride_dr in x and y.
PARTS = [
    # ---- Step 8.5 base and stand package, re-pinned to the T frame (DN 63 (c), (f); ruling 17)
    dict(id="t_crossbar", step="8.6.2", module="frame_t", make="whole 30-6060 952, no cut (ruling 17)", inst=["t_crossbar"], layout=None,
         envb=t_member_env("base.t_crossbar"), clear=[[]],
         place=[("length", lambda p: K("base.t_crossbar", p)[0], 0.5, "eq"), ("top_z", lambda p: D(p), 0.05, "eq")]),
    dict(id="t_stem", step="8.6.2", module="frame_t", make="whole 30-6060 644, no cut (ruling 17)", inst=["t_stem"], layout=None,
         envb=t_member_env("base.t_stem"), clear=[["loadcell_box"]],
         place=[("length", lambda p: K("base.t_stem", p)[0], 0.5, "eq"), ("top_z", lambda p: D(p), 0.05, "eq")]),
    dict(id="foot_saddle", step="8.6.2", module="frame_t", make="printed CF-PC, one identical part x3 (DN 63 (f))", inst=per("foot_saddle_{x}"),
         layout=None, clear=[[], [], ["loadcell_box"]], printed="base.t_foot_saddle",
         place=[("socket_axis_r", lambda p: K("frame_upper.radius", p), 0.2, "eq"), ("height", lambda p: K("base.t_foot_saddle", p)[3], 0.5, "ge")],
         holes=[dict(name="12 x M6 clearance on the two T-slot lines, rows |u| 55 / 95 / 135", d=lambda p: K("foot.m6_hole", p),
                     count=lambda p: K("base.t_foot_bolts", p)[0], points=saddle_points)]),
    dict(id="t_joint", step="8.6.2", module="frame_t", make="bought stock 8020 joining hardware, x2, in place of the printed Qmod bracket (DN 63 (i))",
         inst=["t_joint_0", "t_joint_1"], layout=None, clear=[[], []], bought=True,      # T-132: no `printed` flag (W5 no longer applies); B4 tests read material bought and the print plan
         holes=[None]),      # W4-0 RETIRED, simplicity gate, Step 8.6.2; W0 covers the part
    dict(id="stand_receiver", step="8.5", module="receiver", make="printed CF-PC", inst=["stand_receiver"], layout=None,
         env=lambda p: (N("stand.envelope_r", p), D(p) + K("base.stand_node_size", p)[2],
                        D(p) + K("base.stand_node_size", p)[2] + N("stand.height_max", p)),
         clear=[[]], printed="stand.print_orientation",
         place=[("bottom_z", lambda p: D(p) + K("base.stand_node_size", p)[2], 0.05, "eq"),
                ("axis_r", lambda p: 0.0, lambda p: K("base.stand_node_tol", p), "eq"),
                ("flange_thickness", lambda p: N("stand.flange_thickness", p), 0.2, "eq"),
                ("pocket_floor", lambda p: N("stand.floor_thickness", p), 0.2, "eq")],
         holes=[dict(name="4 x M6 clearance through the flange on the stem slot lines, heads in the plinth cavity (DN 63 (c))",
                     d=lambda p: N("stand.bolt_clear", p), count=lambda p: len(nonempty("base.stand_node_bolts", p)), points="base.stand_node_bolts")]),
    dict(id="collet", step="8.5", module="collet_family", make="printed", inst=[f"collet_{t}" for t in TAGS], layout=None,
         env=None, clear=[[] for _ in TAGS], printed="collet.print_orientation",
         place=[("length", lambda p: N("collet.length", p)[0], 0.0, "ge"), ("length", lambda p: N("collet.length", p)[1], 0.0, "le"),
                ("cone_length", lambda p: N("collet.cone_length", p), 0.2, "eq"),
                ("segment_count", lambda p: N("collet.segment_count", p), 0, "eq")]),
    dict(id="holder", step="8.5", module="holder", make="printed", inst=["holder"], layout=None, env=None, clear=[[]],
         printed="holder.print_orientation",
         place=[("collar_top_z", lambda p: K("stop.height_z", p) - K("stop.g_stop", p) + D(p), 0.0, "le"),
                ("receiver_gap", lambda p: N("fit.holder_receiver_gap", p), 0.0, "ge")]),
    dict(id="wingnut", step="8.5", module="nut", make="printed", inst=["wingnut"], layout=None, env=None,
         clear=[["t_stem", "t_crossbar"]], printed="nut.print_orientation",
         place=[("axis_r", lambda p: 0.0, lambda p: K("base.stand_node_tol", p), "eq")]),
    dict(id="washer", step="8.5", module="washer", make="cut PTFE sheet", inst=["washer"], layout=None, env=None, clear=[[]],
         place=[("seat_overlap", lambda p: 0.0, 0.0, "le")]),
    dict(id="loadcell_box", step="8.5", module="stand", make="bought enclosure, 4 wood screws", inst=["loadcell_box"], layout=None,
         env="box_xy", clear=[["foot_saddle_c", "t_stem"]],
         place=[("bottom_z", lambda p: K("base.plywood", p)[2], 0.05, "eq")],
         holes=[dict(name="lamp hole in the bought lid", d=lambda p: N("loadcell.lamp_hole_d", p), count=lambda p: 1),
                dict(name="cable entry, M20 gland in the +x wall (8.5 production, Designer gate FIX 2)", d=lambda p: N("loadcell.cable_entry", p)[1],
                     count=lambda p: N("loadcell.cable_entry", p)[0])]),
    # ---- Step 8.6 rings, columns and rail hardware package (8.6.2 re-pin: whole columns, towers, printed tie ring, two rails per column, PVC links)
    dict(id="column", step="8.6", module="frame_upper", make="whole 1540 30-6060, no weld (rulings 11, 17)", inst=per("column_{x}"),
         layout=None, envb=col_env, clear=[[], [], []],
         place=[("axis_r", lambda p: K("frame_upper.radius", p), 0.2, "eq"), ("foot_bottom_z", lambda p: D(p), 0.05, "eq"),
                ("length", lambda p: K("frame_upper.column_length", p), 0.5, "eq")],
         holes=[None,   # 0 RETIRED: rail M4 tapped, upper run (ruling 17: rails sit on drop-in T-nuts, the column carries no rail holes)
                None,   # 1 RETIRED: rail M4 tapped, lower run (ruling 4, 17)
                dict(name="load-cell seat 2 x M8, near wall", d=lambda p: K("loadcell.hole_near", p), count=lambda p: 2,
                     zone="loadcell_seat_leg_{x}", mate="loadcell_seat_{x}", ride=True, near_wall=True),
                None,   # 3 RETIRED: foot plate 8 x M8 (steel foot plates void, DN 63 (c), (f))
                None,   # 4 RETIRED: foot gusset l (gussets void, DN 63 (c))
                None,   # 5 RETIRED: foot gusset r
                dict(name="descent cleat through-bolts, near wall, in the cleat block footprint (T-137)", d=lambda p: N("descent.cleat_bolts", p)[1],
                     count=lambda p: N("descent.cleat_bolts", p)[0], zone="cleat_footprint_{x}", mate="cleat_block_{x}", near_wall=True),
                None]),  # 7 RETIRED: top guide through-bolts (the guide sits on the tower, DN 63 (a))
    dict(id="tower", step="8.6.2", module="tower", make="printed CF-PC, one per column (DN 63 (a), (e))", inst=per("tower_{x}"), layout=None,
         clear=col(["drill_ring", "screw_{x}"]), printed="tower.print_orientation",
         place=[("top_z", lambda p: K("top_guide.stop_face_z", p) + D(p), 0.05, "eq")],
         holes=[dict(name="rail M4 heat-set insert holes above the column top, both rails, 60 pitch", d=lambda p: N("tower.insert_hole", p),
                     count=tower_insert_count, pitch=lambda p: N("guide.rail_bolt_pitch", p)),
                dict(name="guide cap bolts, coaxial with the cap", d=lambda p: N("tower.cap_bolts", p)[2], count=lambda p: N("tower.cap_bolts", p)[0],
                     mate="top_guide_{x}"),
                dict(name="tie-down rod bores, 2 per tower (params tower.rod: two M8 rods in the cell bores, 8.6.4 close)", d=lambda p: K("tower.rod", p)[1], count=lambda p: TOWER_RODS),
                dict(name="skirt bolts through the outer wall", d=lambda p: K("tower.skirt_bolts", p)[1], count=lambda p: K("tower.skirt_bolts", p)[0])]),
    dict(id="tie_segment", step="8.6.2", module="tie_ring", make="printed CF-PC arcs, 9 in all: 6 ring arcs and 3 bridge arcs (arcs 2, 5, 8) (DN 63 (a), (i))", inst=TIE_IDS, layout=None,
         clear=[["drill_ring"]] + [[] for _ in TIE_IDS[1:]], printed="frame_upper.tie_form",      # simplicity gate, Step 8.6.2: one clearance check; the bridge arcs have T2c
         place=[("r_out", lambda p: K("frame_upper.tie_plate_r_out", p), 0.2, "eq"), ("r_in", lambda p: K("frame_upper.tie_plate_r_in", p), 0.2, "eq"),
                ("bottom_z", lambda p: K("frame_upper.top_tie_z", p) + D(p), 0.1, "eq")],
         place_skip={"r_out": TIE_BRIDGE_IDS, "r_in": TIE_BRIDGE_IDS}),      # T-133: a bridge arc leaves the ring radii (outboard of the motors and hood, DN 63 (i)); bottom_z still holds
    dict(id="rail", step="8.6", module="frame_upper", make="bought HGR15, uncut 1200, two per column (ruling 4)", inst=per("rail_lift_{x}") + per("rail_stab_{x}"),
         layout=None, clear=[[] for _ in range(6)],
         place=[("length", lambda p: K("guide.rail_length", p), 0.5, "eq"), ("rail_abs_t", lambda p: abs(K("guide.lift_rail_t", p)), 0.2, "eq")],      # bottom_z, top_z per rail: test_R5 (S-4, DN 63 (o))
         holes=[dict(name="HGR15 bolt holes (4.5 through), 60 pitch from 20", d=lambda p: HGR15_THRU, count=lambda p: rail_holes(p, "guide.rail_length"),
                     pitch=lambda p: N("guide.rail_bolt_pitch", p)),
                dict(name="HGR15 counterbores (7.5), 60 pitch from 20", d=lambda p: HGR15_CBORE, count=lambda p: rail_holes(p, "guide.rail_length"),
                     pitch=lambda p: N("guide.rail_bolt_pitch", p))]),
    dict(id="drill_ring", step="8.6", module="ring", make="saw-cut, drilled bar-stock spider (DN 62 (b))", inst=["drill_ring"],
         layout=[["ring", "ring_lobe_a", "ring_lobe_b", "ring_lobe_c", "nut_housing_a", "nut_housing_b", "nut_housing_c"]],
         clear=[per("rail_lift_{x}") + per("rail_stab_{x}") + per("column_{x}") + per("tower_{x}") + TIE_IDS],
         place=[("r_at_rail_max", lambda p: N("ring.r_max_at_rail", p), 0.0, "le"), ("thickness", lambda p: K("ring.thickness", p), 0.1, "eq")],
         holes=[None,   # 0 RETIRED: link M8 tapped blind (M8 link rods void, DN 63 (d))
                dict(name="jack screw pass hole", d=lambda p: N("ring.screw_pass_hole", p), count=lambda p: 1,
                     zone="nut_housing_{x}", zone_axes="xy", per_x=True),
                dict(name="nut flange 3 x M5 tapped", d=lambda p: N("ring.nut_screw_tap_drill", p), count=lambda p: 3,
                     zone="nut_housing_{x}", zone_axes="xy", per_x=True),
                dict(name="top bracket 2 x M5 clearance per foot", d=lambda p: N("ring.bracket_bolt_hole", p), count=lambda p: 4,
                     zone="top_bracket_{x}", zone_axes="xy", per_x=True, mate="top_bracket_{x}"),
                dict(name="drive support box holes on the lobe", d=lambda p: N("ring.support_box_hole_d", p),
                     count=lambda p: len(nonempty("ring.support_box_holes", p)), zone="ring_lobe_{x}", zone_axes="xy", per_x=True),
                dict(name="PVC link sockets, 4 x M5 clearance per position", d=lambda p: N("link.socket_bolts", p)[1],
                     count=lambda p: len(LINK_AZ) * N("link.socket_bolts", p)[0], points=lambda x, p: link_points(None), mate=[f"link_socket_{a}_top" for a in LINK_AZ])]),
    dict(id="top_bracket", step="8.6", module="ring_brackets", make="printed CF-PC, gusseted", inst=per("top_bracket_{x}"),
         layout=col(["top_bracket_{x}"]), ride=True,
         clear=col(["rail_lift_{x}", "rail_stab_{x}", "column_{x}", "screw_{x}", "anchor_block_{x}", "tower_{x}", "top_guide_{x}"]),
         printed="top_bracket.print_orientation",
         place=[("flange_face_s", lambda p: flange_face_s_want(p), lambda p: K("fit.model_contact_gap", p), "eq")],
         holes=[dict(name="HGH15CA 4 x M4 on 26 x 26", d=lambda p: N("guide.block_bolt_hole", p), count=lambda p: 4,
                     pitch=lambda p: N("guide.block_bolt_pattern", p)[0]),
                dict(name="ring 2 x M5 heat-set inserts per foot", d=lambda p: N("ring.bracket_insert_hole", p), count=lambda p: 4, mate="drill_ring")]),
    dict(id="bottom_bracket", step="8.6", module="ring_brackets", make="printed CF-PC, gusseted, stands on the stabilizer ring", inst=per("bottom_bracket_{x}"),
         layout=None,
         clear=col(["column_{x}", "rail_lift_{x}", "rail_stab_{x}", "screw_{x}", "camera", "loadcell_seat_{x}", "descent_arm_{x}", "roller_carrier_{x}"]),
         printed="bottom_bracket.print_orientation", motor=True,
         place=[("flange_face_s", lambda p: flange_face_s_want(p), lambda p: K("fit.model_contact_gap", p), "eq"),
                ("height", lambda p: K("bottom_bracket.stand_height", p), 0.5, "eq")],
         holes=[dict(name="HGH15CA 4 x M4 (one block)", d=lambda p: N("guide.block_bolt_hole", p), count=lambda p: 4,
                     pitch=lambda p: N("guide.block_bolt_pattern", p)[0]),
                dict(name="stabilizer 6 x M5 heat-set inserts per foot (s 125 / 135 / 145, |t| 37 / 49; 8.6.4 close)", d=lambda p: N("ring.bracket_insert_hole", p),
                     count=lambda p: len(BOT_FOOT_ST), points=foot_points, mate="stabilizer_ring")]),
    dict(id="stabilizer_ring", step="8.6", module="stabilizer", make="saw-cut, drilled bar-stock (DN 62 (b))", inst=["stabilizer_ring"],
         layout=[["stabilizer_ring"]],
         clear=[per("column_{x}") + per("rail_lift_{x}") + per("rail_stab_{x}") + per("screw_{x}") + per("descent_arm_{x}")],
         place=[("od", lambda p: K("stabilizer.ring_od", p), 0.2, "eq")],
         holes=[None,   # 0 RETIRED: link D9 clearance (M8 link rods void, DN 63 (d))
                dict(name="bottom bracket 6 x M5 clearance per foot (8.6.4 close)", d=lambda p: N("ring.bracket_bolt_hole", p), count=lambda p: len(BOT_FOOT_ST),
                     zone="bottom_bracket_{x}", zone_axes="xy", per_x=True, points=foot_points, mate="bottom_bracket_{x}"),
                dict(name="PVC link sockets, 4 x M5 clearance per position", d=lambda p: N("link.socket_bolts", p)[1],
                     count=lambda p: len(LINK_AZ) * N("link.socket_bolts", p)[0], points=lambda x, p: link_points(None), mate=[f"link_socket_{a}_bot" for a in LINK_AZ])]),
    dict(id="roller_carrier", step="8.6", module="stabilizer", make="machined steel", inst=per("roller_carrier_{x}"),
         layout=col(["roller_carrier_{x}"]), env_top_grow=1.0, clear=[[], [], []], place=[("stud_r", lambda p: K("stabilizer.stud_r", p), 0.2, "eq")]),
    dict(id="anchor_block", step="8.6", module="lift_stack", make="machined 6061 block and cover (build meta, 8.6.3 rebuild)",
         inst=per("anchor_block_{x}") + per("anchor_cover_{x}"), machined="aluminium",
         layout=col(["anchor_{x}"]) * 2, layout_dz=lambda p: -K("guide.capture_margin", p),     # [Step 8.75 S-4, DN 63 (o)] Quinn's anchor box moves down with the stack
         clear=col(["rail_lift_{x}", "rail_stab_{x}", "column_{x}", "top_bracket_{x}", "descent_arm_{x}"]) * 2,
         place=[("axis_r", lambda p: K("jackscrew.pitch_radius", p), 0.1, "eq")], motor=True),
    dict(id="loadcell_carrier", step="8.6", module="lift_stack", make="machined steel (build meta, 8.6.3 rebuild)", inst=per("loadcell_carrier_{x}"),
         layout=col(["bracket_anchor_{x}", "loadcell_foot_{x}"]), machined="steel", cell_shift=True,     # [DN 63 (r)] the carrier sits on the cell top again: Quinn's boxes, no layout_dz (S-4 had -5)
         clear=col(["rail_lift_{x}", "rail_stab_{x}", "top_bracket_{x}", "descent_arm_{x}"]), place=[]),
    dict(id="loadcell_seat", step="8.6", module="lift_stack", make="machined steel L (build meta, 8.6.3 rebuild)", inst=per("loadcell_seat_{x}"),
         layout=col(["loadcell_seat_{x}", "loadcell_seat_leg_{x}"]), ride=True, machined="steel", cell_shift=True,
         clear=col(["rail_lift_{x}", "rail_stab_{x}", "bottom_bracket_{x}", "descent_arm_{x}"]),
         place=[("shelf_bottom_z", lambda p: K("loadcell.seat_shelf_z", p)[0] + D(p), 0.1, "eq")]),
    dict(id="top_guide", step="8.6", module="lift_stack", make="machined 6061 guide cap on the tower (build meta, 8.6.3 rebuild)", inst=per("top_guide_{x}"),
         layout=col(["guide_{x}", "bracket_guide_{x}", "stop_sleeve_{x}", "home_switch_{x}"]), ride=True, machined="aluminium", env_top_park=True,
         clear=col(["top_bracket_{x}", "rail_lift_{x}"]),
         place=[("bearing_z", lambda p: K("jackscrew.guide_bearing_z", p) + D(p), 0.1, "eq"),
                ("axis_r", lambda p: K("jackscrew.pitch_radius", p), 0.1, "eq"),
                ("stop_face_z", lambda p: K("top_guide.stop_face_z", p) + D(p), 0.05, "eq")],
         holes=[None,   # 0 RETIRED: column through-bolts (DN 63 (a): the cap bolts to the tower)
                dict(name="cap bolts to the tower", d=lambda p: N("tower.cap_bolts", p)[1], count=lambda p: N("tower.cap_bolts", p)[0],
                     mate="tower_{x}")]),
    dict(id="descent_arm", step="8.6", module="lift_stack", make="steel plate 20, sawn and drilled, no weld (DN 63 (l): the post is a separate bolted part)",
         inst=per("descent_arm_{x}"),
         layout=[[qd("descent_arm", x)] for x in X], ride=True,
         clear=[[f"rail_lift_{x}", f"rail_stab_{x}", f"bottom_bracket_{x}", "stabilizer_ring", f"loadcell_seat_{x}"] + LINK_PIPES for x in X],
         place=[("bottom_z", lambda p: K("descent.arm_z", p) + D(p), 0.1, "eq")],
         holes=[dict(name="keeper hole through the tongue, D6.6 (the column bolts moved to the cleat block, T-137)", d=lambda p: K("descent.cleat_block", p)[4][0],
                     count=lambda p: 1 + N("descent.post_bolts", p)[0]),      # the D6.6 holes of the plate: keeper plus the post joint bolts (Step 8.7)
                dict(name="post joint bolts, clearance through the plate (Step 8.7, DN 63 (l))", d=lambda p: N("descent.post_bolts", p)[2], count=lambda p: N("descent.post_bolts", p)[0],
                     mate="descent_post_{x}", zone=lambda x: qd("descent_stop_post", x), zone_axes="xy", ride=True)]),
    dict(id="descent_post", step="8.7", module="lift_stack", make="sawn 40 x 15 flat bar, square ends, bolted to the arm plate (DN 63 (l))", inst=per("descent_post_{x}"),
         layout=[[qd("descent_stop_post", x)] for x in X], ride=True,
         clear=[[f"rail_lift_{x}", f"rail_stab_{x}", f"bottom_bracket_{x}", "stabilizer_ring", f"loadcell_seat_{x}"] + LINK_PIPES for x in X],
         place=[("top_z", lambda p: quinn("start")["descent_stop_post"]["bbox"][5], 0.05, "eq")],
         holes=[dict(name="4 x D5.0 taps: 2 joint bolts in the bottom, 2 pad bolts in the top (Step 8.7, DN 63 (l))", d=lambda p: N("descent.post_bolts", p)[1],
                     count=lambda p: N("descent.post_bolts", p)[0] + N("descent.pad_bolts", p)[0], mate=["descent_arm_{x}", "descent_pad_{x}"])]),
    dict(id="cleat_block", step="8.6.5", module="lift_stack", make="machined steel block 60 tall, bolted through the column (DN 63 (i), B3)", inst=per("cleat_block_{x}"),
         layout=None, machined="steel", clear=[[], [], []],
         holes=[dict(name="4 x M8 clearance through along t, coaxial with the column bores", d=lambda p: N("descent.cleat_bolts", p)[2],
                     count=lambda p: N("descent.cleat_bolts", p)[0], mate="column_{x}")]),
    dict(id="descent_pad", step="8.6", module="lift_stack", make="machined steel", inst=per("descent_pad_{x}"),
         layout=[[qd("descent_stop", x)] for x in X], clear=[[], [], []],
         place=[("face_z", lambda p: K("stop.height_z", p) + K("ring.position_above_tip", p) + D(p), 0.1, "eq")],
         holes=[dict(name="pad bolts to the post", d=lambda p: N("descent.pad_bolts", p)[1], count=lambda p: N("descent.pad_bolts", p)[0],
                     mate="descent_post_{x}")]),
    dict(id="jackscrew", step="8.6", module="lift_stack", make="bought Tr14x3 bar, ends turned", inst=per("jackscrew_{x}"),
         layout=col(["screw_{x}", "screw_end_{x}"]), env_top_park=True, layout_dz_bottom=lambda p: -K("guide.capture_margin", p), clear=col(["rail_lift_{x}", "rail_stab_{x}", "column_{x}"]),
         place=[("bar_length", lambda p: N("jackscrew.bar_length", p), 0.5, "eq"), ("axis_r", lambda p: K("jackscrew.pitch_radius", p), 0.1, "eq")]),
    dict(id="liftmotor", step="8.6", module="lift_stack", make="bought NEMA 17 (frame DECLARED, body length open)", inst=per("liftmotor_{x}"),
         layout=None, env=None, clear=[[], [], []], motor=True,
         place=[("face", lambda p: K("liftmotor.body", p), 0.05, "eq"), ("bolt_square", lambda p: K("liftmotor.bolt_pattern", p), 0.05, "eq"),
                ("pilot_d", lambda p: K("liftmotor.pilot", p)[0], 0.05, "eq"), ("shaft_d", lambda p: K("liftmotor.shaft_od", p), 0.02, "eq"),
                ("face_z", lambda p: K("jackscrew.anchor_z", p) + D(p) - K("liftmotor.coupling_length", p), 0.1, "eq")]),
    dict(id="link_pipe", step="8.6.2", module="link", make="bought 3/4 in Sch 40 PVC, hacksaw cut (DN 63 (d))", inst=LINK_PIPES, layout=None,
         clear=[[] for _ in LINK_PIPES],
         place=[("length", lambda p: K("link.pipe_cut_length", p), 0.5, "eq"), ("od", lambda p: K("link.pipe", p)[0], 0.05, "eq"),
                ("axis_r", lambda p: math.hypot(K("link.radius", p), K("link.pipe_pitch", p) / 2.0), 0.2, "eq")]),
    dict(id="link_socket", step="8.6.2", module="link", make="printed CF-PC double socket, one per position per end (DN 63 (d))", inst=LINK_SOCKETS,
         layout=None, clear=[[] for _ in LINK_SOCKETS],      # W5 RETIRED, simplicity gate, Step 8.6.2 (45 tall; L1 reads the height)
         place=[("height", lambda p: K("link.socket_height", p), 0.5, "eq")],
         holes=[dict(name="2 pipe bores", d=lambda p: N("link.socket_bore", p), count=lambda p: K("link.pipe_count", p)),
                dict(name="4 x M5 heat-set insert holes to the ring face (s 137.5 / 146.5, t +-44 in the link frame; 8.6.4 close)", d=lambda p: N("link.socket_bolts", p)[2],
                     count=lambda p: N("link.socket_bolts", p)[0], points_i=lambda i, p: link_points(int(i.split("_")[2])),
                     mate=lambda x: "drill_ring" if x == "top" else "stabilizer_ring")]),
]
BY_ID = {r["id"]: r for r in PARTS}
ALL_INST = {i: r["id"] for r in PARTS for i in r["inst"]}
# How the probe measures each W1 datum from the solid (SE FIX 5). A probe that copies params for any of these is out of contract.
DATUMS = {
    "length": "extent of the solid along its long axis (cut length; collet: axial extent; column, T-frame member, rail, pipe: whole-stock length)",
    "top_z": "max z of the solid",
    "bottom_z": "min z of the solid",
    "height": "z extent of the solid",
    "axis_r": "plan radius of the part axis from the jig axis (bore, screw or tube centroid axis)",
    "socket_axis_r": "plan radius of the closed socket axis of the foot saddle: centre of the plan box of a z slice through the socket wall at mid-height",
    "flange_thickness": "z thickness of the plinth flange under a bolt pocket",
    "pocket_floor": "z thickness of the plinth floor under the side pocket",
    "cone_length": "axial length of the conical outer face",
    "segment_count": "number of disjoint segments in a section across the slit band",
    "collar_top_z": "max z of the holder collar, wings included (z_S)",
    "receiver_gap": "least radial gap between the holder and the receiver bore at the start pose",
    "seat_overlap": "radial overlap of the washer past the receiver seat edge (0 or less = no overhang)",
    "holder_contact": "collet: common solid with the holder at the start pose: volume, z extent, max radial depth on radial lines at the segment centres, holder bottom minus the stand floor top (W12)",
    "foot_bottom_z": "min z of the column",
    "r_out": "outer radius of the tie segment arc about the jig axis", "r_in": "inner radius of the tie segment arc about the jig axis",
    "r_at_rail_max": "max plan radius of the ring at the rail azimuths",
    "thickness": "z thickness of the plate",
    "flange_face_s": "column-frame s of the bracket flange face against the block: max s of the bracket in the column frame",
    "rail_abs_t": "column-frame |t| of the rail axis (centre of the rail bbox in the column frame)",
    "rail_t": "column-frame t of the rail axis, signed (column frame as step8col: s radial, t counter-clockwise)",
    "block_zc": "bracket: z of the mean of its 4 block bolt holes, start pose (the HGH15CA block centre)",
    "block_t": "bracket: column-frame t of the mean of its 4 block bolt holes (the block centre on the rail)",
    "od": "outer diameter: plate OD (x extent), pipe OD (x extent of the vertical pipe)", "stud_r": "plan radius of the roller stud axis",
    "shelf_bottom_z": "min z of the seat shelf",
    "bearing_z": "z of the bearing bore mid-plane",
    "stop_face_z": "min z of the guide cap (the stop face the nut top lands on)",
    "bar_length": "axial extent of the screw bar",
    "face_z": "z of the contact face (pad: top face; motor: mounting face)",
    "face": "side of the motor faceplate square", "bolt_square": "side of the square through the four M3 hole axes",
    "pilot_d": "diameter of the pilot boss", "shaft_d": "diameter of the shaft",
}
# Mass basis: W items rebuilt at 8.6 and their record value (step8.2_engineer_w_restatement.md section 1, kg)
W_ITEMS = {"drill_ring": ("ring.mass", None), "stabilizer_ring": (None, 2.85), "roller_carrier": (None, 0.354),
           "top_bracket": (None, 0.447), "bottom_bracket": (None, 6.595),
           "link_pipe": (None, 0.737), "link_socket": (None, 0.0)}   # 8.6.2: the three M8 rods (record 0.737) give way to six pipes and six sockets (DN 63 (d))
NEW_KEYS = {  # key: step that writes it back (work order sections 1.4 and 6)
    "printed.envelope_max": "8.5", "printed.density": "8.5", "layout.g_min": "8.5", "w.moving_mass": "8.5", "rating.sf_min": "8.5",
    "stand.form": "8.5", "stand.envelope_r": "8.5", "stand.height_max": "8.5", "stand.print_orientation": "8.5", "base.stand_node_bolts": "8.5", "collet.length": "8.5", "collet.segment_count": "8.5",
    "collet.print_orientation": "8.5", "holder.print_orientation": "8.5", "nut.print_orientation": "8.5", "fit.holder_receiver_gap": "8.5",
    "ring.r_max_at_rail": "8.6", "link.ring_hole_drill": "8.6", "link.stab_hole": "8.6", "ring.nut_screw_tap_drill": "8.6",
    "ring.bracket_bolt_hole": "8.6", "guide.block_bolt_hole": "8.6", "guide.block_bolt_pattern": "8.6", "guide.rail_bolt_pitch": "8.6",
    "guide.rail_bolt_end": "8.6", "guide.rail_bolt_tap_drill": "8.6", "jackscrew.bar_length": "8.6", "liftload.f_stall_up": "8.6",
    "liftmotor.rear_keepout": "8.6",
    # fix pass (section 6)
    "collet.cone_length": "8.5", "stand.flange_thickness": "8.5", "stand.floor_thickness": "8.5", "stand.drain_pocket": "8.5",
    "stand.bolt_clear": "8.5", "loadcell.lamp_hole_d": "8.5",
    "loadcell.cable_entry": "8.5",  # 8.5 production pass (Designer gate FIX 2)
    "descent.cleat_bolts": "8.6", "descent.cleat_moment": "8.6", "descent.pad_bolts": "8.6", "descent.shim_set": "8.6",
    "ring.material_grade": "8.6", "ring.screw_pass_hole": "8.6", "ring.support_box_holes": "8.6", "ring.support_box_hole_d": "8.6",
    "top_guide.column_bolts": "8.6", "frame_upper.weld_sequence": "8.6", "guide.rail_seat_straightness": "8.6",
    "top_bracket.washer_plate": "8.6", "bottom_bracket.washer_plate": "8.6", "ring.bracket_insert_hole": "8.6",
    # 8.6.2 (suite re-pin): keys the new rows read that params.yaml does not carry yet; the Engineer writes them at the rebuild
    "tower.insert_hole": "8.6.2", "tower.cap_bolts": "8.6.2", "link.socket_bolts": "8.6.2", "link.socket_bore": "8.6.2",
}
# Fixed (Quinn) solids near each motor that stay in the build; W11 reads their distance to the keep-out as well
KEEPOUT_FIXED = ("loadcell_{x}", "camera")     # Quinn solids that stay; the rails, columns, carriages and links are built ids (or void) from 8.6.2
RATINGS_DUE = {  # rating id: (load key, step, closes)
    "stand_path_n5": ("stop.rated_load", "8.5", "R2-13, G-1, T-030, T-038"),
    # node_wedge_n5 RETIRED, Step 8.6.4 (T-117): the wedges retired with the T frame, DN 63 (c); no rating is written for them
    "core_axial_n5": ("stop.rated_load", "8.5", "G-2, N5"),
    "descent_pad_post_arm": ("stop.rated_load", "8.6", "R2-10, R2-16a, R2-16d"),   # Step 8.7: split into post compression, post bearing, joint bolt tension, arm bar bending
    "descent_cleat_joint": ("descent.cleat_moment", "8.6", "R2-16a, I-7"),
    "column_foot": ("icd.column_foot_moment", "8.6", "R2-16g, T-001"),
    "top_guide_stall_up": ("liftload.f_stall_up", "8.6", "G-7, R2-1"),
    "bottom_bracket_one_block": ("stabilizer.lateral_tip_load", "8.6", "G-3, N18"),
    "link_pvc_buckling": ("link.fault_load", "8.6.2", "DN 63 (d): two 3/4 in Sch 40 pipes per position, fault jam 402.61 N"),
    "jackscrew_bar_buckling": ("liftload.f_stall_up", "8.75", "DN 63 (o), plan R-16: Euler buckling of the 841.72 bar, fixed-pinned"),       # [Step 8.75 S-4]
    "jackscrew_bar_critical_speed": ("liftmotor.rapid_rpm_max", "8.75", "DN 63 (o), plan R-16: rotating critical speed of the bar against the 450 rpm rapid cap"),
}
RATING_BASIS_MUST = {"column_foot": (r"N5", "the N5 axial credit (DN 63 (f): SF 2.40 with it, 1.93 on moment alone)")}
RATING_NOT_ASSUMED = ("column_foot",)  # the load leaf must be written back (one-pad foot moment) before the rating counts


def rail_holes(p, length_key):
    """HGR15 bolt count on a cut run: holes at end distance E, pitch P: floor((L - 2E) / P) + 1."""
    L, pitch, e = K(length_key, p), N("guide.rail_bolt_pitch", p), N("guide.rail_bolt_end", p)
    return int(math.floor((L - 2 * e) / pitch + 1e-9)) + 1


def keepout_ids(x):
    """Ids W11 reads against motor_keepout_<x>: every built instance except the motor itself, plus the fixed solids (the coupling sleeve is void, DN 63 (f))."""
    return [i for i in ALL_INST if i != f"liftmotor_{x}"] + [t.format(x=x) for t in KEEPOUT_FIXED]


# ------------------------------------------------------------------ artifact access
@functools.lru_cache(maxsize=None)
def quinn(pose="start"):
    d = json.loads(H.require(QUINN / f"solids_{pose}.json").read_text(encoding="utf-8"))
    out = {s["id"]: s for s in d["solids"]}
    da = out.get("descent_arm")
    if da and da.get("col_box", {}).get("col") != "a":      # T-123: Quinn's solids_*.json writes descent_arm (column a) as column c, theta 270; corrected here, research/quinn/ untouched
        out["descent_arm"] = dict(da, col_box=DESCENT_ARM_A_COL_BOX)
    out = LEG.apply_json(out, envelope=True)      # DN 63 (z): load cell, foot, seat, clamps, carrier wall, descent arm, stop and post of legs a and c are leg b's solids rotated
    p = _load_layered()      # T-137: the cleat block footprint per column (not a Quinn solid): the arm's column frame and t side, block s and z from params
    ch, _, _, s_blk, _ = K("descent.cleat_block", p)
    zc = sum(K("descent.cleat_bolt_z", p)) / len(K("descent.cleat_bolt_z", p)) + D(p)
    for x in X:
        cb = out[qd("descent_arm", x)]["col_box"]
        sg = 1.0 if sum(cb["t"]) > 0 else -1.0
        out[f"cleat_footprint_{x}"] = {"id": f"cleat_footprint_{x}", "bbox": [0.0, 0.0, zc - ch / 2.0, 0.0, 0.0, zc + ch / 2.0],
                                       "col_box": {"col": x, "theta": cb["theta"], "s": [s_blk, K("frame_upper.radius", p) + K("profile.width", p) / 2.0 + 4.0],
                                                   "t": sorted([sg * 30.0, sg * 62.5])}}
    return out


# descent_arm_b mirrored across the y axis (column a is at 150 deg, b at 30 deg): same s, t sign flipped (T-123)
DESCENT_ARM_A_COL_BOX = {"col": "a", "theta": 150, "s": [173.7588, 310.0], "t": [30.0, 110.9620]}


def park_dz(p=None):
    """T-126: rise of the upper stack over Quinn's solids, params upper.park_z less QUINN_PARK_Z (5.16 at Design Note 63 (h)); follows any later ruling."""
    return K("upper.park_z", p) - QUINN_PARK_Z


def pose_dz(p=None):
    """T-130: pose offsets of the BUILT moving group: Quinn's ring offsets, with park = 125 + park_dz and top_stop = 130 + park_dz read from params (DN 63 (h))."""
    d = dict(POSE_DZ_Q)
    d["park"] += park_dz(p)
    d["top_stop"] += park_dz(p)
    return d


def part_entries(row):
    """The stub gate: module, STEP and probe entries. Fails naming the part."""
    pid = row["id"]
    mod = ROOT / "build_parts" / f"{row['module']}.py"
    assert mod.exists() and mod.stat().st_size > 0, f"part {pid}: MISSING module {mod.relative_to(ROOT)}"
    step = STEP_DIR / f"{pid}.step"
    assert step.exists() and step.stat().st_size > 0, f"part {pid}: MISSING built STEP {step.relative_to(ROOT)}"
    assert PROBE.exists() and PROBE.stat().st_size > 0, f"part {pid}: MISSING probe {PROBE.relative_to(ROOT)}"
    assert PROBE.stat().st_mtime >= step.stat().st_mtime, f"part {pid}: MISSING probe older than {step.name}"
    data = json.loads(PROBE.read_text(encoding="utf-8"))
    assert data.get("sentinel") == "PROBE_OK", f"part {pid}: MISSING PROBE_OK sentinel"
    out = {}
    for i in row["inst"]:
        e = data.get("instances", {}).get(i)
        assert e, f"part {pid}: MISSING probe entry for instance {i}"
        out[i] = e
    return out


def leaf_of(key, p=None):
    try:
        return common.leaf(p or _load_layered(), key)
    except KeyError:
        if key in NEW_KEYS:
            raise AssertionError(f"ABSENT FEATURE: params key {key} (NEW at 8.4, write-back at Step {NEW_KEYS[key]})")
        raise AssertionError(f"MISSING: params key {key}")


# ------------------------------------------------------------------ predicates (shared with the controls)
def solid_errors(pid, e):
    if not e.get("valid") or e.get("solids") != 1 or not (e.get("volume_mm3") or 0) > 0:
        return [f"part {pid}: empty or invalid solid (valid {e.get('valid')}, solids {e.get('solids')}, volume {e.get('volume_mm3')})"]
    if not (e.get("mass_kg") or 0) > 0:
        return [f"part {pid}: no mass_kg"]
    return []


def union_bbox(boxes):
    return [min(b[0] for b in boxes), min(b[1] for b in boxes), min(b[2] for b in boxes),
            max(b[3] for b in boxes), max(b[4] for b in boxes), max(b[5] for b in boxes)]


def envelope_errors(name, bb, env, tol=ENV_TOL):
    e = []
    for k, ax in enumerate("xyz"):
        if bb[k] < env[k] - tol or bb[k + 3] > env[k + 3] + tol:
            e.append(f"{name}: {ax} {bb[k]:.2f} to {bb[k + 3]:.2f} outside the layout envelope {env[k]:.2f} to {env[k + 3]:.2f}")
    return e


def clearance_errors(name, min_dist, pairs, gmin, poses=POSES):
    e = []
    for o in pairs:
        d = min_dist.get(o)
        if not d or any(ps not in d for ps in poses):
            e.append(f"{name}: ABSENT FEATURE min_dist to {o} at every pose")
            continue
        worst = min(poses, key=lambda ps: d[ps])
        if d[worst] < gmin:
            e.append(f"{name}|{o}: {d[worst]:.2f} < g_min {gmin} at {worst}")
    return e


def place_errors(name, datums, rules, p):
    e = []
    for dname, fn, tol, kind in rules:
        if datums.get(dname) is None:
            e.append(f"{name}: ABSENT FEATURE datum {dname}")
            continue
        want, got = fn(p), datums[dname]
        t = tol(p) if callable(tol) else tol
        if (kind == "eq" and abs(got - want) > t) or (kind == "le" and got > want + t) or (kind == "ge" and got < want - t):
            e.append(f"{name}: datum {dname} {got} against {kind} {want} (tol {t})")
    return e


def zone_filter(holes, zone, grow=ZONE_GROW, axes="xyz", dr=0.0):
    """Holes whose centre lies in the zone grown by `grow` (SE FIX 1). `zone` is a world bbox list, or a Quinn solid record: a solid with a
    col_box is tested in its own column frame (s, t from col_box, z from bbox; x, y of `axes` mean s, t), so a rotated column's box does not take
    in the far wall (Topologist 8.6 section 4, T-069). `dr` moves the outer s edge of a column-frame zone out by the column radius change, R 290 to
    311 (DN 63 (a), T-073): the build and the Quinn drawing both pass, the far-wall bore of the same through-bolt still falls outside in t."""
    cb = zone.get("col_box") if isinstance(zone, dict) else None
    bb = zone["bbox"] if isinstance(zone, dict) else zone
    if not cb:
        ks = ["xyz".index(a) for a in axes]
        return [h for h in holes if all(bb[k] - grow <= h["c"][k] <= bb[k + 3] + grow for k in ks)]
    th = math.radians(cb["theta"])
    s0, s1 = sorted(cb["s"])
    s1 += dr
    t0, t1 = sorted(cb["t"])
    out = []
    for h in holes:
        x, y, z = h["c"]
        s, t = x * math.cos(th) + y * math.sin(th), -x * math.sin(th) + y * math.cos(th)
        ok = ("x" not in axes or s0 - grow <= s <= s1 + grow) and ("y" not in axes or t0 - grow <= t <= t1 + grow)
        if "z" in axes:
            ok = ok and bb[2] - grow <= z <= bb[5] + grow
        if ok:
            out.append(h)
    return out


def near_wall_filter(holes, zone, half, grow=ZONE_GROW, dr=0.0):
    """T-124: holes of a column's near-wall bolt on the side of the mating Quinn solid. Column frame (s, t) from the solid's col_box; the built 30-6060
    column is `half` wide each side of its axis, a through hole shows as one merged cylinder span per side, so the near-wall span centre lies at
    0 < sign * t <= half (the far-wall span has the other sign). s runs over the Quinn s range grown by `grow` and the ride shift dr; z over the bbox grown by `grow`."""
    cb, bb = zone["col_box"], zone["bbox"]
    th = math.radians(cb["theta"])
    s0, s1 = sorted(cb["s"])
    sign = 1.0 if sum(cb["t"]) > 0 else -1.0
    out = []
    for h in holes:
        x, y, z = h["c"]
        s, t = x * math.cos(th) + y * math.sin(th), -x * math.sin(th) + y * math.cos(th)
        if s0 - grow <= s <= s1 + dr + grow and 0.0 < sign * t <= half and bb[2] - grow <= z <= bb[5] + grow:
            out.append((round(s, 1), round(z, 1), abs(t), h))
    best = {}
    for s_, z_, at, h in out:                              # a bolt through a slotted face is several spans (lip, web) on one axis: one hole per bolt, the outermost span
        if (s_, z_) not in best or at > best[(s_, z_)][0]:
            best[(s_, z_)] = (at, h)
    return [h for _, h in best.values()]


def slot_clear_errors(name, holes, d, s_face, slot_open, slot_offset):
    """T-124: a near-wall bolt must pass through solid profile material: its edge clears both T-slot openings of the face (each `slot_open` wide,
    centred `slot_offset` either side of the face centre s_face; 30-6060 has two slots per face)."""
    out = []
    for h in holes:
        if abs(h["d"] - d) > D_TOL:
            continue
        gap = min(abs(h["s"] - (s_face + sg * slot_offset)) for sg in (-1, 1)) - h["d"] / 2 - slot_open / 2
        if gap < -1e-6:
            out.append(f"{name}: hole D{h['d']} at s {h['s']:.2f} cuts the T-slot opening (edge to opening edge {gap:.2f}, needs >= 0)")
    return out


def pattern_errors(name, holes, d, count, pitch=None, radius=None, points=None):
    hit = [h for h in holes if abs(h["d"] - d) <= D_TOL]
    if points:
        hit = [h for h in hit if min(math.hypot(h["c"][0] - pt[0], h["c"][1] - pt[1]) for pt in points) <= POS_TOL]
    if len(hit) != count:
        return [f"{name}: {len(hit)} holes of d {d} against {count}"]
    e = []
    if pitch:
        gaps = sorted({round(math.dist(a["c"], b["c"]), 1) for a in hit for b in hit if a is not b})
        if not any(abs(g - pitch) <= POS_TOL for g in gaps):
            e.append(f"{name}: no hole spacing at pitch {pitch} (spacings {gaps[:6]})")
    if radius:
        off = [abs(math.hypot(h["c"][0], h["c"][1]) - radius) for h in hit]
        if max(off) > POS_TOL:
            e.append(f"{name}: hole radius off {max(off):.3f} from r {radius}")
    for pt in points or []:
        off = min((math.hypot(h["c"][0] - pt[0], h["c"][1] - pt[1]) for h in hit), default=math.inf)
        if off > POS_TOL:
            e.append(f"{name}: no hole at plan point {pt} (off {off:.3f})")
    return e


def coaxial_errors(name, holes, mate_holes, d):
    e = []
    for h in [h for h in holes if abs(h["d"] - d) <= D_TOL]:
        u = h["axis"]
        best = min((math.dist([a - b for a, b in zip(m["c"], h["c"])],
                              [sum((a - b) * w for a, b, w in zip(m["c"], h["c"], u)) * w for w in u]) for m in mate_holes), default=None)
        if best is None or best > POS_TOL:
            e.append(f"{name}: hole at {h['c']} has no coaxial mate hole (off {best})")
    return e


def print_errors(name, e, limit):
    pb = e.get("print_bbox")
    if not pb:
        return [f"{name}: ABSENT FEATURE print_bbox"]
    return [f"{name}: print bbox {pb} exceeds the {limit} build volume"] if max(pb) > limit else []


def rating_errors(rid, r, load, sf, unit):
    """A strength check covers the params load at sf_min, in the params unit (SE FIX 3, 8)."""
    miss = [f for f in ("load", "capacity", "unit", "basis") if f not in r]
    if miss:
        return [f"rating {rid}: MISSING fields {miss}"]
    e = []
    if r["unit"] != unit:
        e.append(f"rating {rid}: unit {r['unit']!r} against the params unit {unit!r}")
    if r["load"] < load - 0.01:
        e.append(f"rating {rid}: load {r['load']} below the params load {load}")
    if r["capacity"] < sf * r["load"]:
        e.append(f"rating {rid}: capacity {r['capacity']} below {sf} x {r['load']}")
    return e


BAR_D3, BAR_E, BAR_RHO, BAR_K, BAR_LAMBDA, BAR_WORK = 10.5, 210000.0, 7850.0, 0.7, 3.9266, 0.8
# Tr14x3 root diameter d3 10.5 (DIN 103, DECLARED; the standard text is not on disk, plan U-3); steel E 210 GPa and rho 7850 kg/m3 ASSUMED; fixed-pinned K 0.7 and the
# first-mode constant 3.9266; working speed at most 0.8 of critical (ASSUMED). [Step 8.75 S-4, DN 63 (o), plan R-16]


def bar_limits(d3, span):
    """Euler buckling load (N) and rotating critical speed (rpm) of a round bar of root diameter d3 over `span` mm, fixed-pinned."""
    I, A = math.pi / 64.0 * d3 ** 4, math.pi / 4.0 * d3 ** 2                                   # mm4, mm2
    pcr = math.pi ** 2 * BAR_E * I / (BAR_K * span) ** 2
    w = BAR_LAMBDA ** 2 / (span / 1000.0) ** 2 * math.sqrt(BAR_E * 1e6 * I * 1e-12 / (BAR_RHO * A * 1e-6))
    return pcr, w * 60.0 / (2.0 * math.pi)


def bar_errors(d3, span, f_load, rapid_rpm, sf):
    pcr, crit = bar_limits(d3, span)
    e = [f"bar d3 {d3} over {span}: buckling {pcr:.0f} N below {sf} x {f_load}"] if pcr < sf * f_load else []
    return e + ([f"bar d3 {d3} over {span}: {BAR_WORK} x critical {BAR_WORK * crit:.0f} rpm below the rapid cap {rapid_rpm}"] if BAR_WORK * crit < rapid_rpm else [])


def basis_errors(rid, r, must=None):
    """A rating whose acceptance rests on a stated credit names it in its basis (RATING_BASIS_MUST)."""
    pat, what = (must or RATING_BASIS_MUST).get(rid, (None, None))
    return [f"rating {rid}: basis does not state {what}"] if pat and not re.search(pat, str(r.get("basis", ""))) else []


def w_rollup(w_record, budget, built):
    """Moving mass with the rebuilt items swapped in: W - sum(record values) + sum(built masses)."""
    return w_record - sum(budget.values()) + sum(built.values())


def banned_hits(text, rx):
    return [m.group(0) for m in rx.finditer(text)]


def lang_banned():
    src = (ROOT / "tests" / "test_params_bom.py").read_text(encoding="utf-8")
    m = re.search(r'LANG_BANNED = re\.compile\(r"([^"]+)", re\.I\)', src)
    assert m, "MISSING: LANG_BANNED in tests/test_params_bom.py"
    return re.compile(m.group(1), re.I)


def fail_first(errs):
    assert not errs, errs[0] if len(errs) == 1 else f"{errs[0]} (+{len(errs) - 1} more)"


def suffix(i):
    return i.rsplit("_", 1)[-1]


def tfill(t, x):
    if t is None:
        return None
    if callable(t):
        return t(x)
    return t.format(x=x) if "{x}" in t else t


def hole_groups(row, spec, i):
    """(label, zone id, mate ids) per check group: per_x parts give one group per x; others one group for the instance."""
    xs = list(X) if spec.get("per_x") else [suffix(i) if len(row["inst"]) > 1 else None]
    m = spec.get("mate")
    mates = m if isinstance(m, list) else ([m] if m else [])
    return [(f" at {x}" if spec.get("per_x") else "", tfill(spec.get("zone"), x), [tfill(t, x) for t in mates]) for x in xs]


def motor_note(row):
    return f" [{MOTOR}]" if row.get("motor") else ""


# ------------------------------------------------------------------ W0 built, valid, one solid per instance, mass measured
@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", list(BY_ID))
def test_W0_part_built_valid_one_solid_per_instance(pid):
    row = BY_ID[pid]
    ents = part_entries(row)
    fail_first([x for i, e in ents.items() for x in solid_errors(f"{pid}/{i}", e)])


# ------------------------------------------------------------------ W1 placement against the layout and params
@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", [r["id"] for r in PARTS if r.get("place")])
def test_W1_placement_against_layout(pid):
    row, p = BY_ID[pid], _load_layered()
    ents = part_entries(row)
    errs = []
    for i, e in ents.items():
        rules = [r for r in row["place"] if i not in row.get("place_skip", {}).get(r[0], ())]
        errs += place_errors(f"part {pid}/{i}{motor_note(row)}", e.get("datums", {}), rules, p)
    fail_first(errs)


# ------------------------------------------------------------------ W2 clearance g_min to Quinn's fixed solids and neighbours
@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", [r["id"] for r in PARTS if any(r["clear"])])
def test_W2_clearance_g_min(pid):
    row = BY_ID[pid]
    ents = part_entries(row)
    gmin = N("layout.g_min")
    errs = []
    for k, (i, e) in enumerate(ents.items()):
        errs += clearance_errors(f"part {pid}/{i}{motor_note(row)}", e.get("min_dist", {}), row["clear"][k], gmin)
    fail_first(errs)


# ------------------------------------------------------------------ W3 envelope within the 12.4 layout
@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", [r["id"] for r in PARTS if r.get("layout") or r.get("env") or r.get("envb")])
def test_W3_envelope_within_layout(pid):
    row, p = BY_ID[pid], _load_layered()
    ents = part_entries(row)
    q = quinn("start")
    errs = []
    for k, (i, e) in enumerate(ents.items()):
        if row.get("envb"):
            env = row["envb"](p, i)
        elif row.get("layout"):
            env = union_bbox([q[s]["bbox"] for s in row["layout"][k]])
            if row.get("ride"):                                   # the column carries it at R 311, Quinn drew it at R 290 (DN 63 (a)): grow outward only
                env = ride_box(env, i, ride_dr(p))
        elif row["env"] == "box_xy":
            x0, x1, y0, y1 = K("loadcell.box_xy", p)
            z0 = K("base.plywood", p)[2]
            env = [x0, y0, z0, x1, y1, z0 + max(K("loadcell.box", p))]
        else:
            r, z0, z1 = row["env"](p)
            env = [-r, -r, z0, r, r, z1]
        if row.get("layout_dz") or row.get("layout_dz_bottom"):      # [Step 8.75 S-4, DN 63 (o)] the anchor stack sits capture_margin below Quinn's drawing: the box (or its bottom edge) follows
            env = list(env)
            if row.get("layout_dz"):
                env[2] += row["layout_dz"](p)
                env[5] += row["layout_dz"](p)
            else:
                env[2] += row["layout_dz_bottom"](p)
        if row.get("cell_shift"):        # T-138 (DN 63 (j)): the cell, seat shelf and carrier foot sit loadcell.cell_shift outboard in t of Quinn's cell box; the box grows that way
            sh, th = K("loadcell.cell_shift", p)["abc".index(suffix(i))] * SIDE_SEAT[suffix(i)], math.radians(COL_DEG[suffix(i)])
            dx, dy = -sh * math.sin(th), sh * math.cos(th)
            env = [min(env[0], env[0] + dx), min(env[1], env[1] + dy), env[2], max(env[3], env[3] + dx), max(env[4], env[4] + dy), env[5]]
        if row.get("env_top_park"):      # T-126: the stack rides park_dz above Quinn's solids (DN 63 (h)); top edge only
            env = list(env)
            env[5] += park_dz(p)
        if row.get("env_top_grow"):      # T-122: KRE32 collar bore 11 is DECLARED catalog data and wins over Quinn's envelope top; clash pairs still judge the neighbours
            env = list(env)
            env[5] += row["env_top_grow"]
        errs += envelope_errors(f"part {pid}/{i}{motor_note(row)}", e["bbox"], env)
    fail_first(errs)


# ------------------------------------------------------------------ W4 hole callouts against the mating part, grouped by zone
HOLE_CASES = [(r["id"], k) for r in PARTS for k, sp in enumerate(r.get("holes", [])) if sp]


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,k", HOLE_CASES, ids=[f"{a}-{b}" for a, b in HOLE_CASES])
def test_W4_hole_callouts(pid, k):
    row, p = BY_ID[pid], _load_layered()
    spec = row["holes"][k]
    ents = part_entries(row)
    probe_all = json.loads(PROBE.read_text(encoding="utf-8"))["instances"]
    q = quinn("start")
    errs = []
    for i, e in ents.items():
        for label, zone, mates in hole_groups(row, spec, i):
            name = f"part {pid}/{i} {spec['name']}{label}"
            holes = e.get("holes", [])
            near = bool(zone) and spec.get("near_wall")
            if near:
                holes = near_wall_filter(holes, q[zone], K("profile.width", p) / 2.0, dr=ride_dr(p) if spec.get("ride") else 0.0)
            elif zone:
                holes = zone_filter(holes, q[zone], axes=spec.get("zone_axes", "xyz"), dr=ride_dr(p) if spec.get("ride") else 0.0)
            d = spec["d"](p)
            pitch = spec.get("pitch")
            pitch = pitch(p) if callable(pitch) else pitch
            rad = spec.get("radius")
            rad = rad(p) if callable(rad) else rad
            x = label[-1] if label else (suffix(i) if len(row["inst"]) > 1 else None)
            pts = spec["points_i"](i, p) if spec.get("points_i") else spec["points"](x, p) if callable(spec.get("points")) else                 (K(tfill(spec["points"], x), p) if spec.get("points") else None)
            errs += pattern_errors(name, holes, d, spec["count"](p), pitch, rad, pts)
            if near:
                th = math.radians(q[zone]["col_box"]["theta"])
                sh = [dict(h, s=h["c"][0] * math.cos(th) + h["c"][1] * math.sin(th)) for h in holes]
                errs += slot_clear_errors(name, sh, d, K("frame_upper.radius", p), K("profile.slot_opening", p), K("profile.slot_offset", p))
            mate_holes = []
            for m in mates:
                if not probe_all.get(m):
                    errs.append(f"{name}: MISSING mate {m} in the probe")
                else:
                    mate_holes += probe_all[m].get("holes", [])
            if mates:
                errs += coaxial_errors(name, holes, mate_holes, d)
    fail_first(errs)


# ------------------------------------------------------------------ W5 printed parts: 300 build volume after PRINT_PLACEMENT
@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", [r["id"] for r in PARTS if r.get("printed")])
def test_W5_printed_within_build_volume(pid):
    row = BY_ID[pid]
    ents = part_entries(row)
    limit = N("printed.envelope_max")
    fail_first([x for i, e in ents.items() for x in print_errors(f"part {pid}/{i}", e, limit)])


# W5 skips machined parts (T-120). The row's `machined` value is checked against the build meta material in the probe, so a part that goes back
# to printing (or a printed row that is really machined) fails here instead of being skipped or drawing a print_bbox error.
@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", [r["id"] for r in PARTS if r.get("machined")])
def test_W5_machined_rows_match_the_build_meta_material(pid):
    row = BY_ID[pid]
    errs = [f"part {pid}/{i}: build meta material {e.get('material')!r}, PARTS row says {row['machined']!r}" for i, e in part_entries(row).items()
            if e.get("material") != row["machined"]]
    fail_first(errs)


# ------------------------------------------------------------------ W6 mass rollup against W 63.67 kg
@H.label("discriminator", 8)
def test_W6_moving_mass_rollup_within_W():
    p = _load_layered()
    w = N("w.moving_mass", p)
    budget, built = {}, {}
    for pid, (key, val) in W_ITEMS.items():
        budget[pid] = K(key, p) if key else val
        ents = part_entries(BY_ID[pid])
        built[pid] = sum(e.get("mass_kg") or 0 for e in ents.values())
        assert built[pid] > 0, f"part {pid}: ABSENT FEATURE mass_kg"
    got = w_rollup(w, budget, built)
    assert got <= w + 0.005, f"W {got:.3f} kg exceeds W of record {w} kg: restate W at 8.6 (built {built}, record {budget})"


# ------------------------------------------------------------------ W7 naming (F-8): segments, no banned words
@H.label("invariant", 4)
def test_W7_naming_no_banned_words_in_work_order_suite_and_new_keys():
    rx = lang_banned()
    hits = banned_hits(pathlib.Path(__file__).read_text(encoding="utf-8"), rx)
    hits += banned_hits(H.require(WORK_ORDER).read_text(encoding="utf-8"), rx)
    hits += banned_hits(" ".join(NEW_KEYS), rx)
    assert not hits, f"banned words: {sorted(set(hits))}"


# ------------------------------------------------------------------ W8 lift motor frame DECLARED to NEMA ICS 16 (Sean, 8.4)
MOTOR_FRAME = (("liftmotor.body", 42.3), ("liftmotor.bolt_pattern", 31.0), ("liftmotor.pilot", [22.0, 2.0]), ("liftmotor.shaft_od", 5))


def motor_frame_errors(p):
    e = []
    for k, want in MOTOR_FRAME:
        try:
            lf = common.leaf(p, k)
        except KeyError:
            e.append(f"MISSING: params key {k}")
            continue
        if lf["value"] != want and not (isinstance(want, float) and abs(lf["value"] - want) < 1e-6):
            e.append(f"{k} {lf['value']} against {want} (NEMA ICS 16 frame 17)")
        if lf.get("status") != "DECLARED":
            e.append(f"{k} status {lf.get('status')} against DECLARED (standard dimension)")
        if "NEMA ICS 16" not in str(lf.get("source", "")):
            e.append(f"{k} source does not cite NEMA ICS 16")
    return e


@H.label("discriminator", 8)
def test_W8_lift_motor_frame_declared_to_nema_ics_16():
    fail_first(motor_frame_errors(_load_layered()))


# ------------------------------------------------------------------ W9 strength ratings written by 8.5 / 8.6
@H.label("discriminator", 8)
@pytest.mark.parametrize("rid", list(RATINGS_DUE))
def test_W9_rating_capacity_covers_the_load(rid):
    key, step, closes = RATINGS_DUE[rid]
    assert RATINGS.exists(), f"rating {rid} (Step {step}; closes {closes}): MISSING {RATINGS.relative_to(ROOT)}"
    r = json.loads(RATINGS.read_text(encoding="utf-8")).get(rid)
    assert r, f"rating {rid} (Step {step}; closes {closes}): MISSING entry"
    lf = leaf_of(key)
    errs = rating_errors(rid, r, lf["value"], N("rating.sf_min"), lf["unit"])
    if rid in RATING_NOT_ASSUMED and lf.get("status") == "ASSUMED":
        errs.append(f"rating {rid}: load {key} still ASSUMED (write back the one-pad value at Step {step})")
    errs += basis_errors(rid, r)
    fail_first(errs)


@H.label("discriminator", 8)
def test_R16_jackscrew_bar_buckling_and_critical_speed_records_equal_the_arithmetic():
    """[Step 8.75 S-4, DN 63 (o), plan R-16] the 841.72 bar over its 830.72 free span: records recomputed from params, d3 and the stated material."""
    p = _load_layered()
    rec = json.loads(RATINGS.read_text(encoding="utf-8"))
    span = K("jackscrew.length", p)
    pcr, crit = bar_limits(BAR_D3, span)
    errs = bar_errors(BAR_D3, span, K("liftload.f_stall_up", p), K("liftmotor.rapid_rpm_max", p), N("rating.sf_min", p))
    for rid, cap in (("jackscrew_bar_buckling", pcr), ("jackscrew_bar_critical_speed", BAR_WORK * crit)):
        r = rec.get(rid)
        assert r, f"rating {rid}: MISSING entry"
        errs += close_errors(f"{rid} capacity", r["capacity"], cap, 0.5)
        errs += [f"{rid}: basis does not state DERIVED / ASSUMED tags"] if not re.search(r"DERIVED", str(r.get("basis", ""))) else []
    fail_first(errs)


# ------------------------------------------------------------------ W9b the 8 ratings outside RATINGS_DUE (DN 63 (t) (5), (w); plan R-01, R-08, R-09, R-17)
# Each record is recomputed from params leaves and the stated geometry; the stored capacity is the least stated element (where the basis lists elements);
# the stored sf equals capacity / load; SF reaches rating.sf_min except the one named exception.
TIE_LEVER = (1621.05 - 81.05) - (1125.53 - 81.05)     # mm, column top z_S to the pad contact z_S in the column frame (DERIVED; literals of build_parts/step8_ratings.py, no params leaf)
SEAT_CLAMP_S, SEAT_PITCH = 311.0, 60.0                # mm, clamp at column s 311 on the 60 pitch (DECLARED in the record basis)
T_FRAME_BASE_KG, T_FRAME_CORE_TOP_M = 108.0, 1.059    # base 108 kg (ASSUMED, 8.6.1 figure) and the lateral lever 1.059 m


def _eta(p):
    lead, d2, half = K("jackscrew.lead", p), K("jackscrew.mean_diameter", p), K("jackscrew.thread_half_angle", p)
    lam = math.atan(lead / (math.pi * d2))
    return math.tan(lam) / math.tan(lam + math.atan(K("liftload.capture_mu", p) / math.cos(math.radians(half))))


def capture_demand(p):
    """N m per screw at the capture lift: (w.moving_mass + liftload.core_mass_capture) x 9.81 / jackscrew.count x lead / (2 pi eta)."""
    f = (K("w.moving_mass", p) + K("liftload.core_mass_capture", p)) * 9.81 / K("jackscrew.count", p)
    return f * K("jackscrew.lead", p) / (2.0 * math.pi * _eta(p)) / 1000.0


def stack_couple(rec_cases, p):
    """collet_stack_L112 load: lateral x lever (core top to collet top) over 2/3 of the collet length."""
    c = rec_cases["collet_length"]["lateral_100N"]
    moment = K("loads.lateral", p) * (c["core_top_z"] - c["collet_top_z"]) / 1000.0
    return moment / (2.0 / 3.0 * max(K("collet.length", p)) / 1000.0), moment, c["moment_Nm"]


# rating id: (unit, expected load fn(p, rec) -> value, load tolerance, closes)
RATINGS_OUTSIDE = {
    "foot_saddle_a": ("N m", lambda p, r: K("icd.column_foot_moment", p), 0.05, "DN 63 (f), plan R-08"),
    "tower_stall_up": ("N", lambda p, r: K("liftload.f_stall_up", p), 0.01, "DN 63 tower"),
    "loadcell_seat_clamp": ("N", lambda p, r: K("liftload.f_stall_up", p) * (SEAT_CLAMP_S - K("jackscrew.pitch_radius", p)) / SEAT_PITCH, 0.05, "Topologist F3"),
    "tie_segment_lap": ("N", lambda p, r: K("icd.column_foot_moment", p) * 1000.0 / TIE_LEVER / 2.0, 0.05, "DN 63 tie"),
    "t_frame_tipping": ("N m", lambda p, r: K("loads.lateral", p) * T_FRAME_CORE_TOP_M, 0.005, "DN 63 (c)"),
    "collet_stack_L112": ("N", lambda p, r: stack_couple(r["_cases_8_5"], p)[0], 0.1, "DN 63 (b)"),
    "capture_lift_motor": ("N m", lambda p, r: capture_demand(p), 0.00005, "DN 62 (d), plan R-09"),
    "stand_bolt_tipping": ("N", lambda p, r: stand_tipping(p)[0], 0.1, "DN 63 (v) 4, (w), plan R-17"),
}
NAMED_EXCEPTIONS = ("capture_lift_motor", "stand_bolt_tipping")        # SF under rating.sf_min accepted by name
ELEMENT_RATINGS = ("tower_stall_up", "loadcell_seat_clamp", "tie_segment_lap")        # basis ends "elements (N): {...}": capacity is the least element


def basis_elements(basis):
    m = re.search(r"elements \((?:N|N m)\): (\{.*\})\s*$", str(basis))
    return ast.literal_eval(m.group(1)) if m else None


def outside_rating_errors(rid, rec, p, sf_tol=0.001):
    """Errors of one of the 8 ratings outside RATINGS_DUE against the params recompute (the single gate for the W9b tests and their controls)."""
    unit, load_fn, tol, _ = RATINGS_OUTSIDE[rid]
    r = rec.get(rid)
    if not r:
        return [f"rating {rid}: MISSING entry"]
    miss = [f for f in ("load", "capacity", "unit", "sf", "basis") if f not in r]
    if miss:
        return [f"rating {rid}: MISSING fields {miss}"]
    e = []
    if r["unit"] != unit:
        e.append(f"rating {rid}: unit {r['unit']!r} against {unit!r}")
    want = load_fn(p, rec)
    if abs(r["load"] - want) > tol:
        e.append(f"rating {rid}: load {r['load']} against the recompute {want:.4f} (tol {tol})")
    if abs(r["sf"] - r["capacity"] / r["load"]) > sf_tol:
        e.append(f"rating {rid}: stored sf {r['sf']} against capacity / load {r['capacity'] / r['load']:.4f}")
    sfm = N("rating.sf_min", p)
    if rid == "capture_lift_motor":
        e += named_exception_errors(r, p, sfm)
    elif rid == "stand_bolt_tipping":
        e += stand_exception_errors(r, p, sfm)
    elif r["capacity"] < sfm * r["load"]:
        e.append(f"rating {rid}: capacity {r['capacity']} below {sfm} x {r['load']}")
    if rid in ELEMENT_RATINGS:
        el = basis_elements(r["basis"])
        if not el:
            e.append(f"rating {rid}: basis lists no elements")
        elif abs(min(el.values()) - r["capacity"]) > 1.0:
            e.append(f"rating {rid}: capacity {r['capacity']} against the least stated element {min(el.values()):.1f}")
    if rid == "foot_saddle_a":
        cf = rec.get("column_foot") or {}
        if r["capacity"] != cf.get("capacity") or r["sf"] != cf.get("sf"):
            e.append(f"rating {rid}: capacity {r['capacity']} and sf {r['sf']} differ from column_foot ({cf.get('capacity')}, {cf.get('sf')})")
    if rid == "collet_stack_L112":
        _, mom, stored = stack_couple(rec["_cases_8_5"], p)
        e += close_errors("collet_stack_L112 moment", stored, mom, 0.01)
    if rid == "t_frame_tipping":
        cap = T_FRAME_BASE_KG * 9.81 * K("base.footprint_tip_edge", p) / 1000.0
        e += close_errors("t_frame_tipping capacity", r["capacity"], cap, 0.05)
    return e


def named_exception_errors(r, p, sfm):
    """capture_lift_motor: SF under rating.sf_min is accepted by name (Sean, DN 62 (d)); the record says so, carries the grease rule and the rapid cap, and reads its capacity from params."""
    e = []
    if r.get("status") != "NAMED_EXCEPTION":
        e.append(f"capture_lift_motor: status {r.get('status')!r}, NAMED_EXCEPTION expected")
    if not re.search(r"Sean.*DN 62 \(d\)", str(r.get("acceptance", ""))):
        e.append("capture_lift_motor: acceptance does not name Sean and DN 62 (d)")
    if not (r.get("grease_rule") or {}).get("relube_cycles"):
        e.append("capture_lift_motor: grease_rule carries no relube cycle count")
    if r.get("rapid_cap_rpm") != K("liftmotor.rapid_rpm_max", p):
        e.append(f"capture_lift_motor: rapid_cap_rpm {r.get('rapid_cap_rpm')} against liftmotor.rapid_rpm_max {K('liftmotor.rapid_rpm_max', p)}")
    if abs(r["capacity"] - K("liftmotor.pullout_150rpm", p)) > 1e-9:
        e.append(f"capture_lift_motor: capacity {r['capacity']} against liftmotor.pullout_150rpm {K('liftmotor.pullout_150rpm', p)}")
    if r["capacity"] >= sfm * r["load"] or r.get("meets_sf_min") is not False:
        e.append(f"capture_lift_motor: meets_sf_min {r.get('meets_sf_min')} with sf {r['sf']} against sf_min {sfm} (the exception is the SF under sf_min)")
    return e


def stand_exception_errors(r, p, sfm):
    """stand_bolt_tipping: SF under rating.sf_min is accepted by name (Sean, DN 63 (w)) from STAND_SF_ACCEPTED up; the capacity is the T-nut pull-out of the base.stand_node_bolts source text."""
    e = []
    if r.get("status") != "NAMED_EXCEPTION":
        e.append(f"stand_bolt_tipping: status {r.get('status')!r}, NAMED_EXCEPTION expected")
    if not re.search(r"Sean.*DN 63 \(w\)", str(r.get("acceptance", ""))):
        e.append("stand_bolt_tipping: acceptance does not name Sean and DN 63 (w)")
    per, pull, sf = stand_tipping(p)
    if r["capacity"] != pull:
        e.append(f"stand_bolt_tipping: capacity {r['capacity']} against the pull-out {pull} of the base.stand_node_bolts source text")
    if r["capacity"] < sfm * r["load"] and r.get("meets_sf_min") is not False:
        e.append(f"stand_bolt_tipping: meets_sf_min {r.get('meets_sf_min')} with sf {r['sf']} against sf_min {sfm}")
    if r["sf"] < STAND_SF_ACCEPTED - 1e-9:
        e.append(f"stand_bolt_tipping: sf {r['sf']} is under the SF {STAND_SF_ACCEPTED} accepted in DN 63 (w); the named exception does not cover it")
    return e


def _ratings_record():
    assert RATINGS.exists(), f"MISSING {RATINGS}"
    return json.loads(RATINGS.read_text(encoding="utf-8"))


@H.label("discriminator", 8)
@pytest.mark.parametrize("rid", list(RATINGS_OUTSIDE))
def test_W9b_rating_outside_gate_recomputes_from_params(rid):
    """[DN 63 (t) (5)] the 8 ratings outside RATINGS_DUE: load from params, sf = capacity / load, capacity covers sf_min x load (capture_lift_motor, stand_bolt_tipping: the named exceptions)."""
    fail_first(outside_rating_errors(rid, _ratings_record(), _load_layered()))


@H.label("discriminator", 8)
def test_W9b_every_rating_is_in_the_gate_or_in_the_outside_set():
    """No rating record escapes both lists: RATINGS_DUE + RATINGS_OUTSIDE equal the non-underscore keys of the record."""
    keys = {k for k in _ratings_record() if not k.startswith("_")}
    listed = set(RATINGS_DUE) | set(RATINGS_OUTSIDE)
    fail_first([f"rating {k}: in the record, in neither RATINGS_DUE nor RATINGS_OUTSIDE" for k in sorted(keys - listed)] + [f"rating {k}: listed, absent from the record" for k in sorted(listed - keys)])


# controls: the live record is the zero; a planted record is the known-bad
def _mut(rid, **kw):
    rec = copy.deepcopy(_ratings_record())
    rec[rid].update(kw)
    return rec


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("rid", list(RATINGS_OUTSIDE))
def test_control_W9b_zero_live_record_passes(rid):
    assert not outside_rating_errors(rid, _ratings_record(), _load_layered()), rid


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("rid", [r for r in RATINGS_OUTSIDE if r not in NAMED_EXCEPTIONS])
def test_control_W9b_capacity_199_percent_fires(rid):
    rec = _ratings_record()
    cap = 1.99 * rec[rid]["load"]
    errs = outside_rating_errors(rid, _mut(rid, capacity=cap, sf=round(cap / rec[rid]["load"], 3)), _load_layered())
    assert any("below" in e for e in errs), errs


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("field,val,reason", [("status", "PASS", "NAMED_EXCEPTION expected"), ("acceptance", "", "acceptance does not name Sean"), ("acceptance", "Sean", "acceptance does not name Sean"),
                                              ("capacity", 2100.0, "the pull-out"), ("meets_sf_min", None, "meets_sf_min")])
def test_control_W9b_stand_exception_record_fields_fire(field, val, reason):
    errs = outside_rating_errors("stand_bolt_tipping", _mut("stand_bolt_tipping", **{field: val}), _load_layered())
    assert any(reason in e for e in errs), errs


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_W9b_stand_sf_under_the_accepted_1_88_fires_with_the_exception_present():
    rec = _ratings_record()
    load = rec["stand_bolt_tipping"]["load"]
    p = copy.deepcopy(_load_layered())
    src = common.leaf(p, "base.stand_node_bolts")
    src["source"] = src["source"].replace("pull-out 2045 N", "pull-out %d N" % round(1.87 * load))        # SF 1.87
    cap = float(round(1.87 * load))
    errs = outside_rating_errors("stand_bolt_tipping", _mut("stand_bolt_tipping", capacity=cap, sf=round(cap / load, 3)), p)
    assert any("does not cover" in e for e in errs), errs
    cap = float(round(1.89 * load))
    src["source"] = src["source"].replace("pull-out %d N" % round(1.87 * load), "pull-out %d N" % cap)
    assert not outside_rating_errors("stand_bolt_tipping", _mut("stand_bolt_tipping", capacity=cap, sf=round(cap / load, 3)), p)


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("rid", list(RATINGS_OUTSIDE))
def test_control_W9b_load_one_percent_off_the_recompute_fires(rid):
    rec = _ratings_record()
    errs = outside_rating_errors(rid, _mut(rid, load=rec[rid]["load"] * 1.01), _load_layered())
    assert any("against the recompute" in e for e in errs), errs


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("rid", list(RATINGS_OUTSIDE))
def test_control_W9b_stored_sf_off_capacity_over_load_fires(rid):
    errs = outside_rating_errors(rid, _mut(rid, sf=_ratings_record()[rid]["sf"] + 0.5), _load_layered())
    assert any("stored sf" in e for e in errs), errs


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("rid", ELEMENT_RATINGS)
def test_control_W9b_capacity_over_the_least_element_fires(rid):
    r = _ratings_record()[rid]
    cap = r["capacity"] * 1.5
    errs = outside_rating_errors(rid, _mut(rid, capacity=cap, sf=round(cap / r["load"], 3)), _load_layered())
    assert any("least stated element" in e for e in errs), errs


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("field,val,reason", [("status", "PASS", "NAMED_EXCEPTION expected"), ("acceptance", "", "acceptance does not name Sean"), ("grease_rule", {}, "relube cycle count"),
                                              ("rapid_cap_rpm", 2400, "rapid_cap_rpm"), ("capacity", 0.9, "liftmotor.pullout_150rpm"), ("meets_sf_min", True, "meets_sf_min")])
def test_control_W9b_named_exception_record_fields_fire(field, val, reason):
    errs = outside_rating_errors("capture_lift_motor", _mut("capture_lift_motor", **{field: val}), _load_layered())
    assert any(reason in e for e in errs), errs


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_W9b_foot_saddle_a_must_equal_column_foot_and_a_missing_rating_fires():
    rec = _ratings_record()
    rec["column_foot"] = dict(rec["column_foot"], capacity=rec["column_foot"]["capacity"] + 5.0)
    assert any("differ from column_foot" in e for e in outside_rating_errors("foot_saddle_a", rec, _load_layered()))
    rec2 = _ratings_record()
    del rec2["t_frame_tipping"]
    assert outside_rating_errors("t_frame_tipping", rec2, _load_layered()) == ["rating t_frame_tipping: MISSING entry"]


# ------------------------------------------------------------------ DN 63 (v) 4: the stand flange takes the 4 inner bolts (plan rows G-33, R-17)
STAND_INNER = {(-15.0, -25.0), (15.0, -25.0), (-15.0, 25.0), (15.0, 25.0)}


def stand_hole_errors(holes, bolts):
    """G-33: the probe's D6.6 holes of stand_receiver are the base.stand_node_bolts positions (count and xy within POS_TOL); none sits on a retired outer position."""
    d66 = [h for h in holes if abs(h["d"] - 6.6) < 0.05]
    e = []
    if len(d66) != len(bolts):
        e.append(f"stand_receiver: {len(d66)} holes of D6.6, base.stand_node_bolts has {len(bolts)}")
    for x, y in bolts:
        if not any(math.hypot(h["c"][0] - x, h["c"][1] - y) <= POS_TOL for h in d66):
            e.append(f"stand_receiver: no D6.6 hole at ({x:g}, {y:g})")
    for h in d66:
        if abs(h["c"][1]) > 60.0:
            e.append(f"stand_receiver: D6.6 hole at ({h['c'][0]:g}, {h['c'][1]:g}), the outer positions at |y| 65 are retired (DN 63 (v) 4)")
    return e


STAND_PIVOT_X = 30.0       # mm, the stem edge the pad tips on: half the 60 mm 30-6060 stem section (DECLARED; step8_ratings.py pad_joint_lateral "pad tips on C's top-wall edge x +-30")
STAND_SF_ACCEPTED = 1.88   # SF floor of the named exception: Sean accepts 1.88 and above under rating.sf_min 2.0 (DECLARED, DN 63 (w))


def stand_tipping(p):
    """(worst per-bolt tension N, T-nut pull-out N, SF): the pad_joint_lateral model of step8_ratings.py rebuilt from params. Moment = stabilizer.lateral_tip_load x the lever from the
    pad top (jig.datum_a_above_floor + base.stand_node_size z) to the core top (datum + icd.floor_above_datum_a + collet.core_seat_height + the 1000 mm core on the collet) = 100 N x 1.0305 m
    = 103.05 N m. The pad is rigid and tips about the stem edge at x 30: bolt tension is proportional to the distance from the pivot, T_i = M l_i / sum(l_j^2) over the bolts of
    base.stand_node_bolts (levers 45 and 15, 2 bolts each: worst 103050 / 100 = 1030.5 N). The pull-out figure (ASSUMED, no leaf) is read from the base.stand_node_bolts source text."""
    src = str(common.leaf(p, "base.stand_node_bolts").get("source", ""))
    m = re.search(r"pull-out (\d+(?:\.\d+)?) N", src)
    pull = float(m.group(1)) if m else None
    pad_top = D(p) + K("base.stand_node_size", p)[2]
    core_top = D(p) + K("icd.floor_above_datum_a", p) + K("collet.core_seat_height", p) + max(K("core.length_capture", p), K("core.length_optional", p))
    moment = K("stabilizer.lateral_tip_load", p) * (core_top - pad_top)           # N mm
    levers = [STAND_PIVOT_X - x for x, _ in K("base.stand_node_bolts", p)]
    per = moment * max(levers) / sum(l * l for l in levers)
    return per, pull, (pull / per if pull else None)


def stand_tipping_errors(p, rec):
    """R-17: SF reaches rating.sf_min, or the record is the named exception accepted by Sean (DN 63 (w)) and the SF is at STAND_SF_ACCEPTED or above (an SF under it fires with the exception present)."""
    per, pull, sf = stand_tipping(p)
    sfm = N("rating.sf_min", p)
    if pull is None:
        return ["stand bolts: base.stand_node_bolts source text states no T-nut pull-out figure"]
    if sf >= sfm:
        return []
    r = rec.get("stand_bolt_tipping") or {}
    if not (r.get("status") == "NAMED_EXCEPTION" and re.search(r"Sean", str(r.get("acceptance", "")))):
        return [f"stand bolts: cross-stem tipping {per:.1f} N per bolt on a pull-out of {pull:.0f} N is SF {sf:.3f}, under rating.sf_min {sfm}; no NAMED_EXCEPTION accepted by Sean in the ratings record"]
    if sf < STAND_SF_ACCEPTED - 1e-9:
        return [f"stand bolts: SF {sf:.3f} (per bolt {per:.1f} N, pull-out {pull:.0f} N) is under the SF {STAND_SF_ACCEPTED} Sean accepted in DN 63 (w); the named exception does not cover it"]
    if abs(r.get("load", -1) - per) > 0.1 or abs(r.get("sf", -1) - sf) > 0.001 or r.get("capacity") != pull:
        return [f"stand bolts: record stand_bolt_tipping (load {r.get('load')}, capacity {r.get('capacity')}, sf {r.get('sf')}) against the recompute ({per:.1f}, {pull}, {sf:.3f})"]
    return []


@H.label("discriminator", 8)
def test_G33_stand_receiver_flange_holes_are_the_four_inner_positions():
    d = json.loads(PROBE.read_text(encoding="utf-8"))
    holes = d["instances"]["stand_receiver"].get("holes", [])
    fail_first(stand_hole_errors(holes, [tuple(b) for b in K("base.stand_node_bolts")]))


@H.label("discriminator", 8)
def test_R17_stand_bolt_tipping_reaches_sf_min_or_is_a_named_exception():
    fail_first(stand_tipping_errors(_load_layered(), _ratings_record()))


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_G33_stand_holes():
    inner = [{"d": 6.6, "c": [x, y, 88.0]} for x, y in sorted(STAND_INNER)]
    assert not stand_hole_errors(inner, sorted(STAND_INNER))
    outer = inner + [{"d": 6.6, "c": [15.0, -65.0, 88.5]}, {"d": 6.6, "c": [-15.0, 65.0, 88.5]}]
    assert any("retired" in e for e in stand_hole_errors(outer, sorted(STAND_INNER)))
    assert any("holes of D6.6" in e for e in stand_hole_errors(outer, sorted(STAND_INNER)))
    assert any("no D6.6 hole at" in e for e in stand_hole_errors(inner[:3], sorted(STAND_INNER)))


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_R17_stand_tipping_exception_and_pull_out():
    p = copy.deepcopy(_load_layered())
    per, pull, sf = stand_tipping(p)
    assert abs(per - 1030.5) < 0.05 and pull == 2045.0 and abs(sf - 1.984) < 0.001          # 103.05 N m, levers 45 and 15
    exc = {"stand_bolt_tipping": {"status": "NAMED_EXCEPTION", "acceptance": "Sean, DN 63 (w)", "load": round(per, 1), "capacity": pull, "sf": round(sf, 3)}}
    assert not stand_tipping_errors(p, _ratings_record())                                   # the live record: the exception holds
    src = common.leaf(p, "base.stand_node_bolts")

    def pull_at(n, rec_sf=None):
        src["source"] = re.sub(r"pull-out \d+(?:\.\d+)?(?: N|\b)", f"pull-out {n} N", src["source"], count=1) if "pull-out" in src["source"] else src["source"]
        _, pl, s = stand_tipping(p)
        return {"stand_bolt_tipping": dict(exc["stand_bolt_tipping"], capacity=pl, sf=round(s, 3))}

    orig = src["source"]
    pull_at(2400)                                                                            # SF 2.33: passes with no record
    assert not stand_tipping_errors(p, {})
    rec = pull_at(2045)                                                                      # SF 1.984: fires without the exception, passes with it
    assert stand_tipping_errors(p, {}) and not stand_tipping_errors(p, rec)
    rec = pull_at(1940)                                                                      # SF 1.883, inside the accepted band: passes with the exception
    assert not stand_tipping_errors(p, rec)
    rec = pull_at(1930)                                                                      # SF 1.873: under the 1.88 Sean accepted: fires with the exception present
    assert any("does not cover" in e for e in stand_tipping_errors(p, rec))
    rec = pull_at(1850)                                                                      # SF 1.795 (the old 103.05 N m on lever 45 alone read 1.79)
    assert any("does not cover" in e for e in stand_tipping_errors(p, rec))
    rec = pull_at(2045)
    bad = {"stand_bolt_tipping": dict(rec["stand_bolt_tipping"], acceptance="")}
    assert stand_tipping_errors(p, bad)                                                      # exception without Sean
    bad = {"stand_bolt_tipping": dict(rec["stand_bolt_tipping"], load=1087.0)}
    assert any("against the recompute" in e for e in stand_tipping_errors(p, bad))           # the stale 97.8 N m figure
    src["source"] = orig.replace("pull-out 2045 N", "no figure")
    assert any("states no T-nut pull-out" in e for e in stand_tipping_errors(p, {}))



@H.label("invariant", 4)
def test_control_bar_buckling_and_critical_speed_fire():
    pcr, crit = bar_limits(10.5, 830.72)
    assert round(pcr) == 3657 and abs(BAR_WORK * crit - 2318) < 2 and abs(crit - 2898) < 2.5      # plan R-16 plan-time arithmetic (lambda 3.9266 gives 2896.7)
    assert bar_errors(10.5, 830.72, 402.61, 450, 2.0) == []
    assert bar_errors(6.0, 830.72, 402.61, 450, 2.0)                                           # d3 6.0: buckling 390 N under 805 N
    assert round(bar_limits(6.0, 830.72)[0]) == 390
    assert bar_errors(10.5, 830.72, 402.61, 2400, 2.0)                                         # rapid cap 2400 rpm over 0.8 x critical


# ------------------------------------------------------------------ W10 NEW keys written back with status and source
@H.label("discriminator", 8)
def test_W10_new_keys_written_back():
    p = common.load_params()
    errs = []
    for key, step in NEW_KEYS.items():
        try:
            lf = common.leaf(p, key)
        except KeyError:
            errs.append(f"ABSENT FEATURE: params key {key} (NEW at 8.4, write-back at Step {step})")
            continue
        if lf.get("status") not in common.STATUSES or not lf.get("source"):
            errs.append(f"{key}: status or source missing (Step {step})")
    fail_first(errs)


# ------------------------------------------------------------------ W11 rear keep-out behind each lift motor (wiring room, Sean 8.4)
def keepout_errors(name, min_dist, ids, poses=POSES):
    """No part inside the keep-out prism: distance strictly above 0 at every pose (0 means touching or inside)."""
    e = []
    for o in ids:
        d = min_dist.get(o)
        if not d or any(ps not in d for ps in poses):
            e.append(f"{name}: ABSENT FEATURE distance to {o} at every pose")
            continue
        worst = min(poses, key=lambda ps: d[ps])
        if d[worst] <= 0.0:
            e.append(f"{name}: {o} enters the rear keep-out at {worst}")
    return e


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", list(X))
def test_W11_rear_keepout_behind_lift_motor_is_empty(x):
    assert PROBE.exists() and PROBE.stat().st_size > 0, f"motor_keepout_{x} (part liftmotor_{x}): MISSING probe {PROBE.relative_to(ROOT)}"
    data = json.loads(PROBE.read_text(encoding="utf-8")).get("instances", {})
    ko = data.get(f"motor_keepout_{x}")
    assert ko, f"motor_keepout_{x} (part liftmotor_{x}): MISSING probe entry"
    N("liftmotor.rear_keepout")
    fail_first(keepout_errors(f"motor_keepout_{x} [{MOTOR}]", ko.get("min_dist", {}), keepout_ids(x)))


# ------------------------------------------------------------------ W12 collet / holder declared clamp contact (8.5 production; Designer gate 3(d))
def collet_contact_bounds(p):
    """(z_lo, z_hi, depth_max): the collet cone z band in z_S and the clamp closure at K d+1 plus 0.05."""
    z_lo = D(p) + K("base.stand_node_size", p)[2] + N("stand.flange_thickness", p) + N("stand.drain_pocket", p)[2] + N("stand.floor_thickness", p)
    close = (K("core.tol", p) + K("collet.c_i", p) - K("collet.grip_window_hi", p)) / 2.0
    return z_lo, z_lo + N("collet.cone_length", p), close + 0.05


def contact_errors(name, c, z_lo, z_hi, depth_max, tol=0.05):
    """The collet / holder overlap is a declared clamp contact only inside three bounds; anything else is a clash."""
    if not c or any(k not in c for k in ("overlap_mm3", "z_lo", "z_hi", "depth_max", "holder_floor_gap")):
        return [f"{name}: ABSENT FEATURE holder_contact datum"]
    e = []
    if c["overlap_mm3"] > 0 and (c["z_lo"] < z_lo - tol or c["z_hi"] > z_hi + tol):
        e.append(f"{name}: overlap z {c['z_lo']:.2f} to {c['z_hi']:.2f} outside the cone band {z_lo:.2f} to {z_hi:.2f}")
    if c["depth_max"] > depth_max:
        e.append(f"{name}: overlap depth {c['depth_max']:.3f} over the closure bound {depth_max:.3f}")
    if not c["holder_floor_gap"] > 0.0:
        e.append(f"{name}: holder bottom to floor gap {c['holder_floor_gap']:.3f}, not above zero")
    return e


@H.label("discriminator", 8)
@pytest.mark.parametrize("tag", list(TAGS))
def test_W12_collet_holder_overlap_is_a_bounded_clamp_contact(tag):
    ents = part_entries(BY_ID["collet"])
    p = _load_layered()
    fail_first(contact_errors(f"collet_{tag}|holder", ents[f"collet_{tag}"].get("datums", {}).get("holder_contact"), *collet_contact_bounds(p)))


@H.label("invariant", 4)
def test_control_collet_contact_bounds_good_passes_planted_bad_fires():
    good = {"overlap_mm3": 17000.0, "z_lo": 118.2, "z_hi": 205.0, "depth_max": 0.5, "holder_floor_gap": 9.0}
    assert contact_errors("c", good, 109.05, 205.05, 0.55) == []
    assert contact_errors("c", dict(good, z_lo=100.0), 109.05, 205.05, 0.55)          # overlap below the cone band (holder on the collet base)
    assert contact_errors("c", dict(good, depth_max=0.9), 109.05, 205.05, 0.55)       # deeper than the closure
    assert contact_errors("c", dict(good, holder_floor_gap=0.0), 109.05, 205.05, 0.55)  # holder bottomed on the floor
    assert contact_errors("c", {}, 109.05, 205.05, 0.55)


# ------------------------------------------------------------------ invariants on the table (green_at_4)
@H.label("invariant", 4)
def test_Z_layout_zone_mate_and_datum_ids_resolve():
    q = quinn("start")
    errs = [f"{r['id']}: layout id {s} not in solids_start.json" for r in PARTS for lst in (r.get("layout") or []) for s in lst if s not in q]
    errs += [f"{r['id']}: clearance id {o} unknown" for r in PARTS for lst in r["clear"] for o in lst if o not in q and o not in ALL_INST]
    errs += [f"{r['id']}: {len(r['clear'])} clearance lists for {len(r['inst'])} instances" for r in PARTS if len(r["clear"]) != len(r["inst"])]
    errs += [f"{r['id']}: {len(r['layout'])} layout lists for {len(r['inst'])} instances" for r in PARTS
             if r.get("layout") and len(r["layout"]) != len(r["inst"])]
    for r in PARTS:
        for spec in [sp for sp in r.get("holes", []) if sp]:
            for i in r["inst"]:
                for _, zone, mates in hole_groups(r, spec, i):
                    if zone and zone not in q:
                        errs.append(f"{r['id']} {spec['name']}: zone {zone} not in solids_start.json")
                    errs += [f"{r['id']} {spec['name']}: mate {m} neither a part instance nor a Quinn solid" for m in mates if m not in ALL_INST and m not in q]
    errs += [f"{r['id']}: datum {d[0]} has no DATUMS definition" for r in PARTS for d in r.get("place", []) if d[0] not in DATUMS]
    fail_first(errs)


@H.label("invariant", 4)
def test_Z_quinn_printed_envelopes_fit_300_and_the_park_pin_and_guard_are_not_parts():
    q = quinn("start")
    for s in ("top_bracket_a", "bottom_bracket_a"):
        b = q[s]["bbox"]
        assert max(b[3] - b[0], b[4] - b[1], b[5] - b[2]) <= 300, f"{s}: Quinn envelope over 300"
    assert not any(re.search(r"park_pin|gear_guard", i) for i in ALL_INST), "dropped parts in the table (Design Note 55 (7), (8))"


# ------------------------------------------------------------------ controls (green_at_4): good passes, planted bad fires
@H.label("invariant", 4)
def test_control_stub_gate_names_the_part_and_solid_needs_mass():
    row = dict(BY_ID["top_bracket"], module="_no_such_module_step84")
    with pytest.raises(AssertionError, match="part top_bracket: MISSING module"):
        part_entries(row)
    good = {"valid": True, "solids": 1, "volume_mm3": 1.0, "mass_kg": 0.1}
    assert solid_errors("top_bracket/top_bracket_a", good) == []
    assert "part top_bracket/top_bracket_a: empty" in solid_errors("top_bracket/top_bracket_a", dict(good, solids=0, volume_mm3=0.0))[0]
    assert solid_errors("top_bracket/top_bracket_a", dict(good, mass_kg=0)) == ["part top_bracket/top_bracket_a: no mass_kg"]


@H.label("invariant", 4)
def test_control_keepout_and_motor_frame_fire():
    good = {"bottom_bracket_a": {ps: 3.0 for ps in POSES}}
    assert keepout_errors("k", good, ["bottom_bracket_a"]) == []
    assert keepout_errors("k", {"bottom_bracket_a": dict(good["bottom_bracket_a"], top_stop=0.0)}, ["bottom_bracket_a"])
    leaf = lambda v: {"value": v, "unit": "mm", "source": "NEMA ICS 16 frame 17", "status": "DECLARED"}
    p = {"liftmotor": {"body": leaf(42.3), "bolt_pattern": leaf(31.0), "pilot": leaf([22.0, 2.0]), "shaft_od": leaf(5)}}
    assert motor_frame_errors(p) == []
    p["liftmotor"]["body"] = dict(leaf(42.3), status="ASSUMED")
    assert motor_frame_errors(p)


@H.label("invariant", 4)
def test_control_envelope_good_passes_planted_bad_fires():
    q = quinn("start")
    env = q["top_bracket_a"]["bbox"]
    assert envelope_errors("good", env, env) == []
    bad = list(env)
    bad[3] += 5.0
    assert envelope_errors("bad", bad, env)


@H.label("invariant", 4)
def test_control_clearance_good_passes_planted_bad_fires():
    good = {"rail_a": {ps: 12.0 for ps in POSES}}
    assert clearance_errors("x", good, ["rail_a"], 10) == []
    bad = {"rail_a": dict(good["rail_a"], top_stop=9.9)}
    assert "top_stop" in clearance_errors("x", bad, ["rail_a"], 10)[0]
    assert "ABSENT" in clearance_errors("x", {}, ["rail_a"], 10)[0]


@H.label("invariant", 4)
def test_control_placement_eq_le_ge_fire():
    p = _load_layered()
    rules = [("top_z", lambda p: D(p), 0.05, "eq"), ("c", lambda p: 10.0, 0.0, "le"), ("g", lambda p: 0.2, 0.0, "ge")]
    assert place_errors("x", {"top_z": D(p), "c": 10.0, "g": 0.2}, rules, p) == []
    assert len(place_errors("x", {"top_z": D(p) + 1, "c": 10.1, "g": 0.125}, rules, p)) == 3


@H.label("invariant", 4)
def test_control_hole_pattern_and_coaxial_fire():
    holes = [{"d": 4.5, "c": [x, y, 0.0], "axis": [0, 0, 1]} for x in (0, 26) for y in (0, 26)]
    assert pattern_errors("x", holes, 4.5, 4, pitch=26) == []
    assert pattern_errors("x", holes, 4.5, 4, pitch=30)
    assert pattern_errors("x", holes[:3], 4.5, 4)
    assert pattern_errors("x", holes, 4.5, 2, points=[[0, 0], [26, 26]]) == []
    assert pattern_errors("x", holes, 4.5, 2, points=[[0, 0], [26, 27]])
    mate = [{"d": 3.3, "c": [h["c"][0], h["c"][1], -10.0], "axis": [0, 0, 1]} for h in holes]
    assert coaxial_errors("x", holes, mate, 4.5) == []
    mate[0]["c"][0] += 0.5
    assert coaxial_errors("x", holes, mate, 4.5)


@H.label("invariant", 4)
def test_control_hole_groups_by_zone_share_a_diameter():
    up = [{"d": 3.3, "c": [0.0, 0.0, z], "axis": [1, 0, 0]} for z in (100.0, 160.0)]
    low = [{"d": 3.3, "c": [0.0, 0.0, z], "axis": [1, 0, 0]} for z in (10.0, 70.0)]
    holes = up + low
    zu, zl = [-5, -5, 95, 5, 5, 165], [-5, -5, 5, 5, 5, 75]
    assert pattern_errors("all", holes, 3.3, 2, pitch=60)            # diameter alone: a correct column fails
    assert pattern_errors("u", zone_filter(holes, zu), 3.3, 2, pitch=60) == []
    assert pattern_errors("l", zone_filter(holes, zl), 3.3, 2, pitch=60) == []
    moved = up + [dict(low[0], c=[0.0, 0.0, 99.0])] + low[1:]
    assert pattern_errors("u", zone_filter(moved, zu), 3.3, 2, pitch=60)
    assert zone_filter([{"d": 1, "c": [0.0, 0.0, 500.0]}], zu, axes="xy")  # plan-only zone ignores z
    q = quinn("start")  # column c: tube x -30 to 30, wall 4, mid-wall x -28; seat-leg zone ends at x -30 + grow
    assert zone_filter([{"d": 14.2, "c": [-28.0 + 1e-6, -276.0, 1005.0]}], q["loadcell_seat_leg_c"]["bbox"])  # column c mid-wall hole stays in its zone


@H.label("invariant", 4)
def test_control_points_count_only_holes_at_the_points():
    holes = [{"d": 9.0, "c": [x, 0.0, 0.0], "axis": [0, 0, 1]} for x in (0.0, 30.0, 200.0)]
    assert pattern_errors("p", holes, 9.0, 2, points=[[0, 0], [30, 0]]) == []
    assert pattern_errors("p", holes, 9.0, 3, points=[[0, 0], [30, 0]])


@H.label("invariant", 4)
def test_control_keepout_ids_exclude_the_seated_sleeve():      # id kept; the sleeve is void (DN 63 (f)), so only the own motor is excluded
    ids = keepout_ids("a")
    assert "liftmotor_a" not in ids and "coupling_sleeve_a" not in ids and "coupling_sleeve_b" not in ids
    assert "bottom_bracket_a" in ids and "loadcell_a" in ids and "liftmotor_b" in ids and "rail_lift_a" in ids


@H.label("invariant", 4)
def test_control_rating_fires():
    good = {"load": 100.0, "capacity": 250.0, "unit": "N m", "basis": "x"}
    assert rating_errors("r", good, 100.0, 2.0, "N m") == []
    assert rating_errors("r", dict(good, capacity=199.0), 100.0, 2.0, "N m")
    assert rating_errors("r", dict(good, load=90.0), 100.0, 2.0, "N m")
    assert rating_errors("r", dict(good, unit="N"), 100.0, 2.0, "N m")
    assert rating_errors("r", {"load": 100.0}, 100.0, 2.0, "N m")


@H.label("invariant", 4)
def test_control_empty_count_list_reads_absent():
    p = {"ring": {"support_box_holes": {"value": [], "unit": "mm", "source": "control", "status": "ASSUMED"}}}
    with pytest.raises(AssertionError, match="is empty"):
        nonempty("ring.support_box_holes", p)
    p["ring"]["support_box_holes"]["value"] = [[0, 0]]
    assert nonempty("ring.support_box_holes", p) == [[0, 0]]


@H.label("invariant", 4)
def test_control_every_place_datum_has_a_measurement_definition():
    names = {d[0] for r in PARTS for d in r.get("place", [])}
    assert names <= set(DATUMS), sorted(names - set(DATUMS))
    assert "block_count" not in names and "lamp_hole" not in names and "collar_top_z_A" not in names


@H.label("invariant", 4)
def test_control_print_volume_fires():
    e = {"print_bbox": [42, 80.4, 119.4]}
    assert print_errors("x", e, 300) == []
    assert print_errors("x", dict(e, print_bbox=[42, 80.4, 301]), 300)
    assert "ABSENT" in print_errors("x", {}, 300)[0]


@H.label("invariant", 4)
def test_control_w_rollup_reproduces_record_and_fires_on_heavy_bracket():
    budget = {"top_bracket": 0.447, "bottom_bracket": 6.595}
    assert abs(w_rollup(63.668, budget, dict(budget)) - 63.668) < 1e-9
    assert w_rollup(63.668, budget, dict(budget, bottom_bracket=6.595 + 0.01)) > 63.668 + 0.005


@H.label("invariant", 4)
def test_control_banned_word_planted_fires():
    rx = lang_banned()
    assert banned_hits("collet segments, segment count 12", rx) == []
    assert banned_hits("collet " + "fin" + "ger count", rx)


@H.label("invariant", 4)
def test_control_rail_hole_count_arithmetic():
    p = _load_layered()
    p2 = json.loads(json.dumps(p))
    p2.setdefault("guide", {})["rail_bolt_pitch"] = {"value": 60.0, "unit": "mm", "source": "control", "status": "ASSUMED"}
    p2["guide"]["rail_bolt_end"] = {"value": 20.0, "unit": "mm", "source": "control", "status": "ASSUMED"}
    assert rail_holes(p2, "guide.rail_length") == 20      # (1200 - 40) / 60 = 19.33 -> 20: holes at 20 .. 1160, last 40 from the far end
    for length, want in ((1180.0, 20), (1179.0, 19), (1160.0, 19)):   # planted lengths: the count steps at 20 + 19 x 60 + 20 = 1180
        p2["guide"]["rail_length"] = {"value": length, "unit": "mm", "source": "control", "status": "ASSUMED"}
        assert rail_holes(p2, "guide.rail_length") == want


# ================================================================== Step 8.6 production pass (T-069 onward; step83_change_list.md section 5)
@H.label("invariant", 4)
def test_control_zone_filter_column_frame_drops_the_far_wall_bore():
    """T-069 control: a gusset on column theta 150 at t +30..+80; the far-wall bore at t -28 must be dropped, the near one kept."""
    th = math.radians(150.0)
    def w(s, t, z):
        return [s * math.cos(th) - t * math.sin(th), s * math.sin(th) + t * math.cos(th), z]
    zone = {"bbox": [-400.0, -400.0, 100.0, 400.0, 400.0, 200.0], "col_box": {"col": "a", "theta": 150, "s": [260.0, 390.0], "t": [30.0, 80.0]}}
    near, far = {"d": 8.5, "c": w(290.0, 28.0, 121.05)}, {"d": 8.5, "c": w(290.0, -28.0, 121.05)}
    assert zone_filter([near, far], zone) == [near]
    assert len(zone_filter([near, far], zone["bbox"])) == 2          # the world-box form takes in the far wall (the planted bad case fires)


def _probe_inst():
    assert PROBE.exists() and PROBE.stat().st_size > 0, f"MISSING probe {PROBE.relative_to(ROOT)}"
    data = json.loads(PROBE.read_text(encoding="utf-8"))
    assert data.get("sentinel") == "PROBE_OK", "MISSING PROBE_OK sentinel"
    return data["instances"]


def _md(inst, a, b):
    e = inst.get(a)
    assert e, f"{a}: MISSING probe entry"
    row = e.get("min_dist", {}).get(b)
    assert row, f"{a}|{b}: MISSING min_dist"
    return row


def stopset_errors(name, nut_top, boss_bottom, ring_gap, stand, tol=0.05):
    """Ordered stop set (O3): the nut body top lands on the stop boss at top_stop; the ring stays >= the drawn stand - 0.1 below the boss."""
    e = []
    if abs(nut_top - boss_bottom) > tol:
        e.append(f"{name}: nut top {nut_top:.2f} against boss bottom {boss_bottom:.2f} (the nut does not land first)")
    if ring_gap < stand - 0.1:
        e.append(f"{name}: ring to boss {ring_gap:.2f} < drawn {stand:.2f} - 0.1")
    return e


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_O3_ordered_stop_set_nut_lands_first(x):
    p, inst = _load_layered(), _probe_inst()
    stand = K("jackscrew.nut_length", p) - K("jackscrew.nut_flange_thickness", p) - K("ring.thickness", p)
    ring_top = inst["drill_ring"]["bbox"][5] + pose_dz(p)["top_stop"]    # built top_stop offset: Quinn 130 plus the park rise, both read (DN 63 (h); T-127, T-130)
    boss = inst[f"top_guide_{x}"]["bbox"][2]
    gap = min(_md(inst, "drill_ring", f"top_guide_{x}").get("top_stop", 1e9), _md(inst, f"top_guide_{x}", "drill_ring").get("top_stop", 1e9))
    fail_first(stopset_errors(f"drill_ring|top_guide_{x}", ring_top + stand, boss, gap, stand))


@H.label("invariant", 4)
def test_control_stopset_planted_ring_first_fires():
    assert stopset_errors("c", 1897.39, 1897.39, 11.0, 11.0) == []
    assert stopset_errors("c", 1896.39, 1897.39, 11.0, 11.0)              # nut short of the boss: ring would land first
    assert stopset_errors("c", 1897.39, 1897.39, 9.0, 11.0)               # ring gap under the drawn stand


# Topologist 8.6 section 1.5 pairs M1 to M9 (new; none relaxes an existing criterion)
@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M1_drill_ring_to_jackscrew_running_clearance(x):
    row = _md(_probe_inst(), "drill_ring", f"jackscrew_{x}")
    lo = min(row.values())
    assert lo > 0.5, f"drill_ring|jackscrew_{x}: {lo:.2f} <= 0.5 running float at {min(row, key=row.get)}"


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M2_drill_ring_to_top_guide_stop_set_clearance(x):
    p = _load_layered()
    stand = K("jackscrew.nut_length", p) - K("jackscrew.nut_flange_thickness", p) - K("ring.thickness", p)
    row = _md(_probe_inst(), "drill_ring", f"top_guide_{x}")
    assert min(row.values()) >= stand - 0.1, f"drill_ring|top_guide_{x}: {min(row.values()):.2f} < {stand - 0.1:.2f} at {min(row, key=row.get)}"


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M3_nut_body_through_the_pass_hole_and_screw_ligament(x):
    p, inst = _load_layered(), _probe_inst()
    th = math.radians({"a": 150.0, "b": 30.0, "c": 270.0}[x])
    rj = K("jackscrew.pitch_radius", p)
    ax = (rj * math.cos(th), rj * math.sin(th))
    hs = inst["drill_ring"]["holes"]
    ph = [h for h in hs if math.hypot(h["c"][0] - ax[0], h["c"][1] - ax[1]) < 1.0]
    assert ph, f"drill_ring: no pass hole on the screw axis of {x}"
    need = K("jackscrew.nut_body_od", p) + 2 * K("ring.nut_float", p)
    assert ph[0]["d"] >= need - 0.05, f"drill_ring pass hole {x}: d {ph[0]['d']:.2f} < nut body + 2 x float {need:.2f}"
    sc = [h for h in hs if abs(h["d"] - N("ring.nut_screw_tap_drill", p)) < 0.05 and math.hypot(h["c"][0] - ax[0], h["c"][1] - ax[1]) < 25.0]
    assert len(sc) == 3, f"drill_ring {x}: {len(sc)} nut screws against 3"
    lig = min(math.hypot(h["c"][0] - ax[0], h["c"][1] - ax[1]) for h in sc) - ph[0]["d"] / 2 - K("ring.nut_screw_thread_d", p) / 2
    assert lig >= 2.5 - 0.05, f"drill_ring {x}: nut-screw ligament {lig:.2f} < 2.5"


def _col_gap_t(a, b):
    """t gap between two Quinn col_boxes of one column when their s ranges overlap (column frame)."""
    (as0, as1), (bs0, bs1) = sorted(a["s"]), sorted(b["s"])
    (at0, at1), (bt0, bt1) = sorted(a["t"]), sorted(b["t"])
    assert min(as1, bs1) > max(as0, bs0)
    return max(bt0 - at1, at0 - bt1)


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M4_top_guide_to_home_switch_no_closer_than_quinns_stop_sleeve(x):
    """The tab and arm clear the switch by g_min (O2); the stop boss is Quinn's stop_sleeve footprint, so the part may come no closer to the
    switch than Quinn's own stop_sleeve does, and never into it."""
    q = quinn("start")
    bound = min(N("layout.g_min"), _col_gap_t(q[f"stop_sleeve_{x}"]["col_box"], q[f"home_switch_{x}"]["col_box"]))
    row = _md(_probe_inst(), f"top_guide_{x}", f"home_switch_{x}")
    assert min(row.values()) >= bound - 0.05, f"top_guide_{x}|home_switch_{x}: {min(row.values()):.2f} < {bound:.2f} at {min(row, key=row.get)}"


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M5_roller_carrier_seats_the_kre32_eccentric_collar(x):
    p, e = _load_layered(), _probe_inst().get(f"roller_carrier_{x}")
    assert e, f"roller_carrier_{x}: MISSING probe entry"
    d = N("stabilizer.stud_d", p)
    hs = [h for h in e.get("holes", []) if abs(h["d"] - d) <= 0.05 and abs(h["axis"][2]) > 0.99]
    assert len(hs) == 1, f"roller_carrier_{x}: {len(hs)} collar bores of d {d}"
    assert hs[0].get("len", 0.0) >= 11.0 - 0.05, f"roller_carrier_{x}: collar bore {hs[0].get('len')} < KRE32-PP collar width Be 11"


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M6_descent_pad_heads_below_the_ring_at_capture_end(x):
    inst = _probe_inst()
    for j in (0, 1):
        row = _md(inst, f"head_pad_{x}_{j}", "drill_ring")
        assert row["capture_end"] >= 0.5 - 0.05, f"head_pad_{x}_{j}|drill_ring: {row['capture_end']:.2f} at capture_end"


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_M7_top_bracket_heads_clear_the_jackscrew(x):
    inst, gmin = _probe_inst(), N("layout.g_min")
    lo = min(min(_md(inst, f"head_topbracket_{x}_{j}", f"jackscrew_{x}").values()) for j in range(4))
    assert lo >= gmin, f"head_topbracket_{x}|jackscrew_{x}: {lo:.2f} < g_min {gmin}"


# DN 63 (z) named exception: Quinn's park_pin_lug is the layout placeholder of the ring-borne top bracket of leg a (overlap_rules.PLACEHOLDER top_bracket_X). With the pads on leg a
# moved to azimuth 124 the pad M6 head proxy touches the lug box at capture_end (20.5 mm3 MEASURED); the built top_bracket_a clears pad a by 10.11 mm there, as top_bracket_b and
# _c clear pads b and c (step8_parts.json min_dist). Only this head family, this Quinn solid, this pose.
HEAD_PLACEHOLDER_OK = {("head_pad_", "park_pin_lug", "capture_end"): "DN 63 (z): placeholder of top_bracket_a, built bracket 10.11 mm from the pad"}


def head_overlap_errors(iid, e, tol=0.1):
    seats = set(e.get("seats", []))
    named = lambda o, v: any(iid.startswith(f) and o == q and max(v, key=v.get) == ps and sum(1 for x in v.values() if x > tol) == 1 for f, q, ps in HEAD_PLACEHOLDER_OK)
    return [f"{iid}|{o}: {max(v.values()):.1f} mm3 at {max(v, key=v.get)}" for o, v in e.get("overlap_mm3", {}).items()
            if o not in seats and max(v.values()) > tol and not named(o, v)]


HEAD_GROUPS = ("head_cleat", "nut_cleat", "head_topguide", "head_seat", "head_pad", "head_post",
               "head_topbracket", "head_botbracket", "head_ringbracket", "head_stabbracket", "head_nutscrew", "head_carrier", "nut_rollerstud", "head_stand",
               "head_tower", "head_linksocket")   # 8.6.2: gusset, gusset-flange and link-rod nut groups retired (DN 63 (c), (d)); tower and link socket groups new


@H.label("discriminator", 8)
@pytest.mark.parametrize("grp", HEAD_GROUPS)
def test_M8_fastener_heads_clash_only_with_their_seats(grp):
    inst = _probe_inst()
    hs = {i: e for i, e in inst.items() if i.startswith(grp + "_")}
    assert hs, f"{grp}: MISSING head instances in the probe"
    errs = []
    for i, e in sorted(hs.items()):
        assert "overlap_mm3" in e, f"{i}: MISSING overlap record"
        errs += head_overlap_errors(i, e)
    fail_first(errs)


UNSEATED_KINDS_OK = ("washer", "envelope")     # `open` is a finding: a gap with no part or BOM row behind it (step8_heads.UNSEATED)


def head_seat_errors(iid, e, gaps, tol=0.05, pose="start", built=None):
    """Floating-head rule (Topologist FIX-6, 8.75.18c): a head touches one of its seats (min distance at the start pose within tol) or the record lists it in `unseated_gap` with the
    measured distance (within tol: `min_dist_mm` where the nearest solid is a wall and not the seat floor, else `gap_mm`) and a kind of washer (a bought washer or plate in the BOM) or
    envelope (the gap is Quinn's drawn solid, nothing missing); a listed head that touches is a stale entry; kind `open` fails. `built` limits the seats to built instances: a head that
    meets only a Quinn layout envelope (Quinn's frame_upper box overlaps the tower rod nuts by 43.5 mm3) does not count as seated, and a washer entry is measured to the built seats only
    (an envelope entry to every seat, Quinn's solid included)."""
    md = e.get("min_dist", {})
    g = gaps.get(iid)
    dist = lambda only: [md[s][pose] for s in e.get("seats", []) if s in md and pose in md[s] and (not only or built is None or s in built)]
    ds = dist(True)
    if g and g.get("seat_kind") == "envelope":
        ds_gap = dist(False)
    else:
        ds_gap = ds
    if not dist(False):
        return [f"{iid}: no distance to any seat in the probe"]
    if not ds:
        ds = [1e9]                                 # no built seat distance: only Quinn solids seat it
    d = min(ds)
    if d <= tol:
        return [f"{iid}: listed in unseated_gap ({g['gap_mm']} mm) and touches its seat (stale entry)"] if g else []
    if g is None:
        return [f"{iid}: {d:.2f} mm above its seats and no unseated_gap entry (a washer, plate or Quinn envelope must be named)"]
    e_ = []
    want = g.get("min_dist_mm", g["gap_mm"])
    dg = min(ds_gap) if ds_gap else d
    if abs(want - dg) > tol:
        e_.append(f"{iid}: unseated_gap {want} mm against the measured {dg:.2f}")
    if g["seat_kind"] not in UNSEATED_KINDS_OK:
        e_.append(f"{iid}: unseated_gap kind {g['seat_kind']!r}, a gap with no part behind it is a finding")
    return e_


@H.label("discriminator", 8)
@pytest.mark.parametrize("part", ["fastener_heads", "fastener_heads_mov"])
def test_M8b_every_head_seats_or_names_its_gap(part):
    rec = json.loads((ROOT / "parts_cache" / "step8" / f"{part}.json").read_text(encoding="utf-8"))
    inst = _probe_inst()
    errs = []
    built = set(ALL_INST) | {i for p in ("fastener_heads", "fastener_heads_mov")
                             for i in json.loads((ROOT / "parts_cache" / "step8" / f"{p}.json").read_text(encoding="utf-8"))["seats"]}
    for i in rec["seats"]:
        if i not in inst:
            errs.append(f"{i}: MISSING probe entry")
            continue
        errs += head_seat_errors(i, inst[i], rec.get("unseated_gap", {}), built=built)
    fail_first(errs)


@H.label("invariant", 4)
def test_control_M8b_floating_head_fires_and_named_gap_passes():
    e = {"seats": ["a", "b"], "min_dist": {"a": {"start": 3.0}, "b": {"start": 7.5}}}
    gap = {"gap_mm": 3.0, "seat_kind": "washer", "reason": "plate"}
    assert head_seat_errors("h", e, {"h": gap}) == []                                           # a named washer gap passes
    assert head_seat_errors("h", e, {"h": dict(gap, seat_kind="envelope")}) == []
    assert head_seat_errors("h", e, {})                                                         # an unnamed 3.0 gap fires
    assert head_seat_errors("h", e, {"h": dict(gap, gap_mm=2.0)})                               # wrong gap fires
    assert head_seat_errors("h", e, {"h": dict(gap, seat_kind="open")})                         # open fires
    seated = {"seats": ["a"], "min_dist": {"a": {"start": 0.0}}}
    assert head_seat_errors("h", seated, {}) == []                                              # touching head passes
    assert head_seat_errors("h", seated, {"h": gap})                                            # stale entry fires
    assert head_seat_errors("h", {"seats": ["a"], "min_dist": {}}, {})                          # no distance fires
    q = {"seats": ["a", "q"], "min_dist": {"a": {"start": 2.0}, "q": {"start": 0.0}}}
    assert head_seat_errors("h", q, {"h": dict(gap, gap_mm=2.0)}, built={"a"}) == []            # touching only a Quinn envelope does not seat it
    assert head_seat_errors("h", q, {}, built={"a"})                                            # and without an entry it fires
    assert head_seat_errors("h", q, {"h": dict(gap, gap_mm=2.0)})                               # counted as a seat, the entry is stale
    w = {"seats": ["a"], "min_dist": {"a": {"start": 0.81}}}
    assert head_seat_errors("h", w, {"h": dict(gap, gap_mm=2.0, min_dist_mm=0.81)}) == []       # a nut 2.0 over the pocket floor, 0.81 from the wall
    assert head_seat_errors("h", w, {"h": dict(gap, gap_mm=2.0)})                               # without min_dist_mm the entry disagrees
    n = {"seats": ["b", "qn"], "min_dist": {"b": {"start": 12.0}, "qn": {"start": 3.0}}}
    assert head_seat_errors("h", n, {"h": dict(gap, seat_kind="envelope")}, built={"b"}) == []  # envelope: the gap is to Quinn's drawn nut
    assert head_seat_errors("h", n, {"h": dict(gap, seat_kind="washer")}, built={"b"})          # a washer entry is measured to the built seats


@H.label("invariant", 4)
def test_control_head_overlap_planted_clash_fires():
    e = {"seats": ["descent_pad_a"], "overlap_mm3": {"descent_pad_a": {"start": 300.0}}}
    assert head_overlap_errors("h", e) == []
    assert head_overlap_errors("h", dict(e, overlap_mm3={"descent_pad_a": {"start": 300.0}, "drill_ring": {"capture_end": 471.2}}))
    lug = {"seats": ["descent_pad_a"], "overlap_mm3": {"park_pin_lug": {"capture_end": 20.5}}}      # DN 63 (z) named exception passes, any other pose, solid or head family fires
    assert head_overlap_errors("head_pad_a_0", lug) == []
    assert head_overlap_errors("head_pad_a_0", {"seats": [], "overlap_mm3": {"park_pin_lug": {"capture_end": 20.5, "start": 5.0}}})
    assert head_overlap_errors("head_pad_a_0", {"seats": [], "overlap_mm3": {"park_pin_lug": {"start": 20.5}}})
    assert head_overlap_errors("head_post_a_0", lug) and head_overlap_errors("head_pad_a_0", {"seats": [], "overlap_mm3": {"ring": {"capture_end": 20.5}}})


@H.label("discriminator", 8)
def test_M9_stabilizer_to_camera_declared_face_mount():
    """Quinn's camera hangs on the stabilizer underside: a declared face contact (camera top = stabilizer bottom), no volume."""
    inst, q = _probe_inst(), quinn("start")
    sb, cb = inst["stabilizer_ring"]["bbox"], q["camera"]["bbox"]
    assert abs(cb[5] - sb[2]) <= 0.05, f"camera top {cb[5]:.2f} against stabilizer bottom {sb[2]:.2f}"
    row = _md(inst, "stabilizer_ring", "camera")
    assert min(row.values()) >= 0.0


# ================================================================== Step 8.6.2 re-pin (T-072 onward; step83_change_list.md section 5)
# Rulings: DN 63 (a) to (f), DN 62, rulings 4, 11, 12, 17, 19. Each predicate below has a control that passes a good value and fires on a planted bad one.
def flange_face_s_want(p):
    """Column-frame s of a bracket flange face: the HGH15CA inboard face, 58.0 inboard of the column radius in Quinn's drawing (MEASURED from
    solids_start.json carriage_a col_box s 232.0 at R 290), moved with R to 311 (DN 63 (a))."""
    return K("frame_upper.radius", p) - (QUINN_R - min(quinn("start")["carriage_a"]["col_box"]["s"]))


def whole_stock_errors(members, stock):
    """Ruling 17: every 30-6060 piece is a whole stock length (cut = source) and the stock on hand has the count."""
    have = {s["length"]: s["qty"] for s in stock}
    e = [f"member {m['id']}: cut {m['cut_mm']} from {m['source_mm']} (ruling 17: no cut)" for m in members if m["cut_mm"] != m["source_mm"]]
    e += [f"member {m['id']}: {m['qty']} x {m['source_mm']} against {have.get(m['source_mm'], 0)} on hand" for m in members if have.get(m["source_mm"], 0) < m["qty"]]
    return e


def rail_set_errors(rails, kit, tol=0.5):
    """Ruling 4: six uncut rails at the kit length, one lift rail and one stabilizer rail per column on opposite slot lines."""
    e = [f"rail count {len(rails)} against 6 (ruling 4)"] if len(rails) != 6 else []
    for i, d in sorted(rails.items()):
        if d.get("length") is None or abs(d["length"] - kit) > tol:
            e.append(f"{i}: length {d.get('length')} against the uncut kit length {kit}")
    for x in X:
        a, b = rails.get(f"rail_lift_{x}", {}).get("rail_t"), rails.get(f"rail_stab_{x}", {}).get("rail_t")
        if a is None or b is None or a * b >= 0:
            e.append(f"column {x}: lift rail t {a} and stabilizer rail t {b} are not on opposite slot lines")
    return e


LIFT_END_GAP_MIN = 10.0   # mm, lift block end to lift rail end at every pose, top_stop the least (Sean, Step 8.75 S-4, Design Note 63 (o); was 5.00)


def block_margin_errors(name, zc, length, z0, z1, offs, margin=0.0, tol=0.005):
    """One carriage block on its rail at every pose: both block ends stay on the rail (end margin >= `margin`; 0 for the stabilizer block, LIFT_END_GAP_MIN for the lift block)."""
    e = []
    for ps, dz in offs.items():
        lo, hi = (zc + dz - length / 2.0) - z0, z1 - (zc + dz + length / 2.0)
        if min(lo, hi) < margin - tol:
            e.append(f"{name}: block end margin {min(lo, hi):.2f} {'at the bottom' if lo < hi else 'at the top'} of the rail, below {margin:.2f}, at {ps}")
    return e


def rail_z_errors(rails, lift_z, stab_z, D_, tol=0.1):
    """[Step 8.75 S-4, DN 63 (o)] Rail ends per rail: the lift rails stand on guide.lift_rail_z, the stabilizer rails on guide.rail_z (z_A + datum)."""
    e = []
    for i, d in sorted(rails.items()):
        want = lift_z if i.startswith("rail_lift_") else stab_z if i.startswith("rail_stab_") else None
        if want is None:
            e.append(f"{i}: neither a lift nor a stabilizer rail")
            continue
        for k, nm in ((0, "bottom_z"), (1, "top_z")):
            if d.get(nm) is None or abs(d[nm] - (want[k] + D_)) > tol:
                e.append(f"{i}: {nm} {d.get(nm)} against {want[k] + D_:.2f}")
    return e


def stroke_capture_errors(name, zc, length, rail_top, anchor_top, gmin, capture, stroke, tol=0.05):
    """Lift block at start: room down to the anchor cover plus g_min must hold the capture; the whole room between the anchor limit and the rail top
    must hold the stroke (arithmetic on the built positions)."""
    down = (zc - length / 2.0) - (anchor_top + gmin)
    room = rail_top - (anchor_top + gmin) - length
    e = [f"{name}: capture room {down:.2f} below {capture}"] if down < capture - tol else []
    return e + ([f"{name}: stroke room {room:.2f} below {stroke}"] if room < stroke - tol else [])


def close_errors(name, got, want, tol):
    return [] if abs(got - want) <= tol else [f"{name}: {got:.2f} against {want:.2f} (tol {tol})"]


def tie_chord_errors(iid, e, limit):
    """T-133: per arc, from the probe record. The arcs are not equal (three shapes, bridge arcs among them): the least bed the arc prints in is its own print_bbox,
    and both plan sides must fit the build volume."""
    pb = e.get("print_bbox")
    if not pb:
        return [f"{iid}: ABSENT FEATURE print_bbox"]
    side = sorted(pb[:2], reverse=True)
    return [] if side[0] <= limit else [f"{iid}: print bed {side[0]:.1f} x {side[1]:.1f} over the {limit} print limit"]


def tie_lap_errors(bay, holes_by_id, d, tongue, tol=POS_TOL):
    """T-133: half-lap joints of one bay, per arc from the probe holes. Each joint is a pair of vertical holes of diameter d, coaxial, one in each of two
    neighbouring arcs, whose centres sit `tongue` apart in z (upper tongue over lower) and which are `tongue` long. The bay has len(bay) - 1 joints; the
    holes with no partner in the bay (the wing-tongue bolts) sit on the first and last arc only."""
    hs = {i: [h for h in holes_by_id.get(i, []) if abs(h["d"] - d) <= D_TOL and abs(h["axis"][2]) > 0.99] for i in bay}
    e, matched = [], {i: set() for i in bay}
    for k in range(len(bay) - 1):
        a, b = bay[k], bay[k + 1]
        pairs = [(m, n) for m, h in enumerate(hs[a]) for n, g in enumerate(hs[b]) if math.dist(h["c"][:2], g["c"][:2]) <= tol]
        if not pairs:
            e.append(f"{a}|{b}: no coaxial lap hole")
            continue
        for m, n in pairs:
            matched[a].add(m)
            matched[b].add(n)
            h, g = hs[a][m], hs[b][n]
            if abs(abs(h["c"][2] - g["c"][2]) - tongue) > tol or abs(h["len"] - tongue) > tol or abs(g["len"] - tongue) > tol:
                e.append(f"{a}|{b}: lap holes at z {h['c'][2]:.2f} / {g['c'][2]:.2f}, lengths {h['len']} / {g['len']}: not a half-lap of tongue {tongue}")
    for k, i in enumerate(bay):
        free = [h for m, h in enumerate(hs[i]) if m not in matched[i]]
        if free and k not in (0, len(bay) - 1):
            e.append(f"{i}: {len(free)} lap hole(s) with no partner on a middle arc")
    return e


def socket_fit_errors(bore, od, lo=0.1, hi=0.8):
    """Printed socket on the PVC pipe: bore within OD + 0.1 to OD + 0.8 (slip fit, ASSUMED window)."""
    return [] if od + lo <= bore <= od + hi else [f"link_socket: bore {bore} against pipe OD {od}: fit window {od + lo:.2f} to {od + hi:.2f}"]


@H.label("discriminator", 8)
def test_T1_t_frame_and_columns_are_whole_stock_lengths():
    p = _load_layered()
    cols = {"id": "columns", "source_mm": K("frame_upper.column_length", p), "cut_mm": K("frame_upper.column_length", p), "qty": len(X)}
    fail_first(whole_stock_errors(list(K("frame.members", p)) + [cols], K("stock.on_hand", p)))


@H.label("invariant", 4)
def test_control_whole_stock_cut_and_missing_length_fire():
    stock = [{"length": 952, "qty": 1}, {"length": 1540, "qty": 4}]
    good = [{"id": "X", "source_mm": 952, "cut_mm": 952, "qty": 1}]
    assert whole_stock_errors(good, stock) == []
    assert whole_stock_errors([dict(good[0], cut_mm=950)], stock)
    assert whole_stock_errors([dict(good[0], source_mm=953, cut_mm=953)], stock)
    assert whole_stock_errors([dict(good[0], qty=2)], stock)


@H.label("discriminator", 8)
def test_R1_six_uncut_1200_rails_two_per_column_on_opposite_slot_lines():
    p = _load_layered()
    assert K("guide.rail_length", p) == K("guide.kit_rail_length", p) == 1200.0, "params: uncut 1200"      # rail-count assert RETIRED, simplicity gate, Step 8.6.2
    ents = part_entries(BY_ID["rail"])
    fail_first(rail_set_errors({i: e.get("datums", {}) for i, e in ents.items()}, K("guide.kit_rail_length", p)))


@H.label("invariant", 4)
def test_control_rail_set_good_passes_cut_short_and_same_side_fire():
    good = {f"rail_{k}_{x}": {"length": 1200.0, "rail_t": t} for x in X for k, t in (("lift", -15.0), ("stab", 15.0))}
    assert rail_set_errors(good, 1200.0) == []
    assert rail_set_errors(dict(good, rail_lift_a={"length": 701.4, "rail_t": -15.0}), 1200.0)          # a cut run
    assert rail_set_errors(dict(good, rail_stab_b={"length": 1200.0, "rail_t": -15.0}), 1200.0)        # both rails on one slot line
    assert rail_set_errors({k: v for k, v in good.items() if k != "rail_stab_c"}, 1200.0)              # five rails


def _bracket_datum(inst, iid, name):
    e = inst.get(iid)
    assert e, f"{iid}: MISSING probe entry"
    v = e.get("datums", {}).get(name)
    assert v is not None, f"part {e.get('part', iid)}/{iid}: ABSENT FEATURE datum {name}"
    return v


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_R2_blocks_sit_on_their_rails_with_end_margin_at_every_pose(x):
    p, inst = _load_layered(), _probe_inst()
    length = K("guide.carriage_length", p)
    errs = []
    for br, rl in ((f"top_bracket_{x}", f"rail_lift_{x}"), (f"bottom_bracket_{x}", f"rail_stab_{x}")):
        assert inst.get(rl), f"{rl}: MISSING probe entry"
        zc, tb = _bracket_datum(inst, br, "block_zc"), _bracket_datum(inst, br, "block_t")
        rb, rt = inst[rl]["bbox"], _bracket_datum(inst, rl, "rail_t")
        errs += block_margin_errors(f"{br} on {rl}", zc, length, rb[2], rb[5], pose_dz(p), LIFT_END_GAP_MIN if br.startswith("top_bracket") else 0.0)
        errs += close_errors(f"{br}: block t against {rl} t", tb, rt, POS_TOL)
    fail_first(errs)


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_R3_stroke_and_capture_by_arithmetic_on_the_built_positions(x):
    p, inst = _load_layered(), _probe_inst()
    zc, rb = _bracket_datum(inst, f"top_bracket_{x}", "block_zc"), inst.get(f"rail_lift_{x}")
    assert rb, f"rail_lift_{x}: MISSING probe entry"
    cover = inst.get(f"anchor_cover_{x}")
    assert cover, f"anchor_cover_{x}: MISSING probe entry"
    fail_first(stroke_capture_errors(f"top_bracket_{x}", zc, K("guide.carriage_length", p), rb["bbox"][5], cover["bbox"][5], K("guide.stack_clear", p),
                                     K("core.length_capture", p) + K("guide.capture_margin", p), K("guide.stroke", p)))     # [Step 8.75 S-4, DN 63 (o)] capture 500 + margin 5


@H.label("discriminator", 8)
def test_R5_rail_ends_per_rail_lift_rails_5_higher_than_the_stabilizer_rails():
    """[Step 8.75 S-4, DN 63 (o)] lift rails z_A [589.5, 1789.5], stabilizer rails [584.5, 1784.5]; each rail's built ends read from the probe."""
    p, ents = _load_layered(), part_entries(BY_ID["rail"])
    assert K("guide.lift_rail_z", p) == [589.5, 1789.5] and K("guide.rail_z", p) == [584.5, 1784.5]
    fail_first(rail_z_errors({i: e.get("datums", {}) for i, e in ents.items()}, K("guide.lift_rail_z", p), K("guide.rail_z", p), D(p)))


@H.label("discriminator", 8)
def test_S4_capture_margin_anchor_stack_and_bar_follow_the_ruling():
    """[Step 8.75 S-4, DN 63 (o)] capture margin 5 DECLARED; anchor stack 5 lower; bar 5 longer; park, stroke, bore feed unchanged."""
    p = _load_layered()
    assert K("guide.capture_margin", p) == 5 and p["guide"]["capture_margin"]["status"] == "DECLARED"
    assert K("jackscrew.anchor_z", p) == pytest.approx(1037.94, abs=1e-6) and K("jackscrew.bar_length", p) == pytest.approx(841.72, abs=1e-6)
    assert K("jackscrew.top_guide_z", p) == pytest.approx(1868.66, abs=1e-6)         # top guide held: the bar grows at the anchor end
    assert K("guide.stroke", p) == pytest.approx(630.16, abs=0.005) and K("upper.park_z", p) == 953 and K("stop.height_z", p) == pytest.approx(322.84, abs=0.005)
    assert K("tower.rail_overrun", p) == pytest.approx(249.5, abs=1e-6)
    assert K("guide.lift_rail_z", p)[1] + D(p) - (K("frame_upper.column_top_z", p) + D(p)) == pytest.approx(K("tower.rail_overrun", p), abs=0.01)


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_R4_block_positions_follow_the_ring_offsets(x):
    """Lift block centre 55.7 below the drill ring mid-plane; stabilizer block centre 200 above the stabilizer ring top (start pose)."""
    p, inst = _load_layered(), _probe_inst()
    dr, sr = inst.get("drill_ring"), inst.get("stabilizer_ring")
    assert dr and sr, "drill_ring or stabilizer_ring: MISSING probe entry"
    fail_first(close_errors(f"top_bracket_{x}: lift block centre", _bracket_datum(inst, f"top_bracket_{x}", "block_zc"),
                            (dr["bbox"][2] + dr["bbox"][5]) / 2.0 - K("guide.ring_bracket_offset", p), 0.3) +
               close_errors(f"bottom_bracket_{x}: stabilizer block centre", _bracket_datum(inst, f"bottom_bracket_{x}", "block_zc"),
                            sr["bbox"][5] + K("guide.stab_stand_offset", p), 0.3))


@H.label("invariant", 4)
def test_control_block_margin_stroke_and_position_fire():
    offs = POSE_DZ_Q
    assert block_margin_errors("b", 1695.1, 61.4, 660.39, 1860.39, offs) == []
    assert block_margin_errors("b", 1695.1, 61.4, 660.39, 1820.0, offs)                    # rail 40 short: top_stop block end past the rail
    assert block_margin_errors("b", 1695.1, 61.4, 1200.0, 1860.39, offs)                    # block bottom 1164 below a rail bottom at 1200 at capture_end
    assert block_margin_errors("b", 1695.1, 61.4, 660.39, 1865.8, offs, LIFT_END_GAP_MIN) == []                # [S-4, DN 63 (o)] top_stop end gap 10.00 holds
    assert block_margin_errors("b", 1695.1, 61.4, 660.39, 1860.8, offs, LIFT_END_GAP_MIN)                      # gap 5.00 (the pre-S-4 rail): fires
    assert block_margin_errors("b", 1695.1, 61.4, 660.39, 1860.8, offs) == []                                  # stabilizer margin 0: same rail passes
    zl, zs = [589.5, 1789.5], [584.5, 1784.5]
    good_rails = {f"rail_{k}_{x}": {"bottom_z": z[0] + 81.05, "top_z": z[1] + 81.05} for x in X for k, z in (("lift", zl), ("stab", zs))}
    assert rail_z_errors(good_rails, zl, zs, 81.05) == []
    assert rail_z_errors(dict(good_rails, rail_lift_b={"bottom_z": 665.55, "top_z": 1865.55}), zl, zs, 81.05)   # a lift rail left at the stabilizer height
    assert rail_z_errors(dict(good_rails, rail_stab_c={"bottom_z": 670.55, "top_z": 1870.55}), zl, zs, 81.05)   # a stabilizer rail raised with the lift rails
    assert stroke_capture_errors("b", 1695.1, 61.4, 1860.39, 1154.39, 10.0, 500, 625) == []
    assert stroke_capture_errors("b", 1695.1, 61.4, 1860.39, 1194.39, 10.0, 500, 625)      # anchor 40 higher: capture room 460
    assert stroke_capture_errors("b", 1695.1, 61.4, 1860.39, 1154.39, 10.0, 505, 625)      # [S-4, DN 63 (o)] margin 5 on the old anchor: room 500 fires
    assert stroke_capture_errors("b", 1695.1, 61.4, 1865.39, 1149.39, 10.0, 505, 625) == []   # anchor 5 lower: room 505 holds
    assert stroke_capture_errors("b", 1695.1, 61.4, 1800.0, 1154.39, 10.0, 500, 625)       # rail 60 short: stroke room 574
    assert close_errors("c", 1695.1, 1694.9, 0.3) == [] and close_errors("c", 1695.1, 1696.0, 0.3)
    assert all(abs(POSE_DZ_Q[ps] - (quinn(ps)["ring"]["bbox"][2] - quinn("start")["ring"]["bbox"][2])) < 1e-3 for ps in POSES)      # offsets read from Quinn's ring
    pz = pose_dz(_load_layered())                                                                                              # T-130: park and top_stop follow params, no frozen 5.16
    assert pz["park"] == pytest.approx(125.0 + park_dz(_load_layered())) and pz["top_stop"] == pytest.approx(130.0 + park_dz(_load_layered()))
    assert pz["load"] == 125.0 and pz["start"] == 0.0 and pz["capture_end"] == -500.0


@H.label("discriminator", 8)
def test_T2_tie_arc_chord_fits_the_print_volume_per_arc():
    """T-133 (DN 63 (i)): the nine arcs are no longer equal; each arc's own print bed must fit (arcs 2, 5, 8 are bridge arcs)."""
    p, inst = _load_layered(), _probe_inst()
    assert len(TIE_IDS) == 9 == K("frame_upper.tie_segments", p), "params tie_segments must be 9 printed arcs (round 3, DN 63 (a)), 3 per bay"
    errs = []
    for i in TIE_IDS:
        assert inst.get(i), f"{i}: MISSING probe entry"
        errs += tie_chord_errors(i, inst[i], N("printed.envelope_max", p))
    fail_first(errs)


@H.label("discriminator", 8)
@pytest.mark.parametrize("bay", range(3))
def test_T2b_tie_bay_laps_join_the_arcs_with_half_lap_bolts(bay):
    """T-133: lap holes per arc from the probe: two coaxial half-lap joints per bay (arc 1-2, arc 2-3); the wing-tongue bolts sit on the outer arcs only."""
    p, inst = _load_layered(), _probe_inst()
    lap = K("frame_upper.tie_lap", p)
    ids = TIE_BAYS[bay]
    assert all(inst.get(i) for i in ids), f"{ids}: MISSING probe entry"
    fail_first(tie_lap_errors(ids, {i: inst[i].get("holes", []) for i in ids}, lap[2], lap[1]))


@H.label("discriminator", 8)
def test_T2c_bridge_arcs_are_the_middle_arc_of_each_bay_and_clear_the_motors_and_hood():
    """T-133 (DN 63 (i), B1 (ii)): arcs 2, 5, 8 are the bridge arcs; each holds BRIDGE_CLEAR (10.0) to the Quinn motors and hood at the five poses.
    The probe poses are load, start, capture_end, park, top_stop only: the review close found its worst gap at dz -210, between them (see the suite report)."""
    inst = _probe_inst()
    assert TIE_BRIDGE_IDS == [b[1] for b in TIE_BAYS]
    errs = []
    for i in TIE_BRIDGE_IDS:
        assert inst.get(i), f"{i}: MISSING probe entry"
        md = inst[i].get("min_dist", {})
        for t in BRIDGE_NEAR:
            for x in (X if "{x}" in t else [None]):
                o = t.format(x=x)
                if o not in md:
                    continue            # Quinn solid beyond the probe's NEAR window: farther than the limit
                d = md[o]
                worst = min(POSES, key=lambda ps: d[ps])
                if d[worst] < BRIDGE_CLEAR:
                    errs.append(f"{i}|{o}: {d[worst]:.2f} < {BRIDGE_CLEAR} at {worst}")
        assert any(o.startswith(("hood_23c", "motor")) for o in md), f"{i}: ABSENT FEATURE no motor or hood distance in the probe record"
    fail_first(errs)


@H.label("invariant", 4)
def test_control_tie_arc_chord_and_lap_planted_bad_fire():
    ok = {"print_bbox": [210.6, 152.9, 12.0]}
    assert tie_chord_errors("a", ok, 300) == []
    assert tie_chord_errors("a", {"print_bbox": [310.0, 70.0, 12.0]}, 300)         # one over-long arc fires
    assert tie_chord_errors("a", {}, 300)                                           # no record reads absent
    assert tie_chord_errors("a", {"print_bbox": [347.0 * 2 * math.sin(math.pi / 6), 100.0, 12.0]}, 300)   # a six-arc ring: 347.0
    bay = ["u", "v", "w"]
    hole = lambda x, y, z: {"d": 5.5, "c": [x, y, z], "axis": [0.0, 0.0, 1.0], "len": 6.0}
    good = {"u": [hole(0, 0, 1.0), hole(9, 9, 5.0)], "v": [hole(0, 0, 7.0), hole(50, 0, 1.0)], "w": [hole(50, 0, 7.0), hole(99, 9, 1.0)]}
    assert tie_lap_errors(bay, good, 5.5, 6.0) == []
    assert tie_lap_errors(bay, dict(good, w=[hole(60, 0, 7.0)]), 5.5, 6.0)          # arc 2-3 joint off 10 mm: no coaxial hole
    assert tie_lap_errors(bay, dict(good, v=[hole(0, 0, 7.0), hole(50, 0, 1.0), hole(20, 20, 1.0)]), 5.5, 6.0)   # stray hole on the middle arc
    assert tie_lap_errors(bay, dict(good, v=[hole(0, 0, 1.0), hole(50, 0, 1.0)]), 5.5, 6.0)                      # both tongues at one z: not a half-lap


@H.label("discriminator", 8)
def test_L1_socket_bore_fits_the_pvc_pipe_and_is_deep_enough():
    p = _load_layered()
    od, bore = K("link.pipe", p)[0], N("link.socket_bore", p)
    errs = socket_fit_errors(bore, od)
    inst = _probe_inst()
    for iid in LINK_SOCKETS:
        e = inst.get(iid)
        assert e, f"part link_socket: MISSING probe entry for instance {iid}"
        deep = [h for h in e.get("holes", []) if abs(h["d"] - bore) <= D_TOL and abs(h["axis"][2]) > 0.99]
        if not deep or min(h["len"] for h in deep) < K("link.socket_depth", p) - 0.05:
            errs.append(f"part link_socket/{iid}: pipe bore shorter than the {K('link.socket_depth', p)} socket depth")
    fail_first(errs)


@H.label("invariant", 4)
def test_control_socket_fit_window_fires_both_ways():
    assert socket_fit_errors(26.97, 26.67) == []
    assert socket_fit_errors(26.67, 26.67)         # no clearance: the pipe does not enter
    assert socket_fit_errors(27.80, 26.67)         # loose: the cross pin carries a sloppy joint


@H.label("invariant", 4)
def test_control_tower_insert_count_moves_with_the_column_top():
    p = _load_layered()
    p2 = json.loads(json.dumps(p))
    assert tower_insert_count(p2) == 8
    p2["frame_upper"]["column_top_z"]["value"] = 1480.0                  # column 60 shorter: one more hole per rail is above the top
    assert tower_insert_count(p2) == 10


@H.label("invariant", 4)
def test_control_envb_boxes_column_crossbar_and_saddle_points():
    p = _load_layered()
    bx = col_env(p, "column_c")
    assert abs(bx[0] + 30.0) < 1e-6 and abs(bx[3] - 30.0) < 1e-6 and abs(bx[1] + 341.0) < 1e-6 and abs(bx[4] + 281.0) < 1e-6   # R 311 on 270 deg, 60 x 60
    ba = col_env(p, "column_a")
    assert abs((ba[3] - ba[0]) - 60.0 * (math.cos(math.radians(30)) + math.sin(math.radians(30)))) < 1e-6      # rotated square on 150 deg
    xb = t_member_env("base.t_crossbar")(p, "t_crossbar")
    assert xb[0] == -476.0 and xb[3] == 476.0 and abs(xb[1] - 125.5) < 1e-6 and abs(xb[5] - D(p)) < 1e-9
    sb = t_member_env("base.t_stem")(p, "t_stem")
    assert abs(sb[1] + 518.5) < 1e-6 and abs(sb[4] - 125.5) < 1e-6                                        # stem butts the crossbar -y face
    pa, pc = saddle_points("a", p), saddle_points("c", p)
    assert len(pa) == len(pc) == 12 and {round(pt[1], 2) for pt in pa} == {140.5, 170.5} and {round(pt[0], 2) for pt in pc} == {-15.0, 15.0}
    holes = [{"d": 6.6, "c": [pt[0], pt[1], 90.0], "axis": [0, 0, 1]} for pt in pa]
    assert pattern_errors("a", holes, 6.6, 12, points=pa) == []
    assert pattern_errors("a", holes, 6.6, 12, points=pc)                                                   # a saddle drilled for the stem axis fires


@H.label("invariant", 4)
def test_control_zone_filter_grows_outward_with_the_column_radius():
    th = math.radians(150.0)
    def w(s, t, z):
        return [s * math.cos(th) - t * math.sin(th), s * math.sin(th) + t * math.cos(th), z]
    zone = {"bbox": [-400.0, -400.0, 900.0, 400.0, 400.0, 1100.0], "col_box": {"col": "a", "theta": 150, "s": [264.0, 288.0], "t": [30.0, 50.0]}}
    near, far = {"d": 14.2, "c": w(300.0, 28.0, 1000.0)}, {"d": 14.2, "c": w(300.0, -28.0, 1000.0)}
    assert zone_filter([near, far], zone) == []                      # R 290 zone: the R 311 bolt at s 300 is outside
    assert zone_filter([near, far], zone, dr=21.0) == [near]         # grown 21: the near-wall bolt is in, the far-wall bore of the same bolt is not
    assert ride_dr(_load_layered()) == 21.0
    assert ride_box([0, 0, 0, 10, 10, 10], "x_a", 20.0)[0] < -17.0 and ride_box([0, 0, 0, 10, 10, 10], "x_a", 20.0)[3] == 10      # 150 deg grows -x and +y only


@H.label("invariant", 4)
def test_control_rating_basis_must_state_the_credit():
    must = {"column_foot": (r"N5", "the N5 axial credit")}
    assert basis_errors("column_foot", {"basis": "SF 2.40 with the N5 axial credit"}, must) == []
    assert basis_errors("column_foot", {"basis": "SF 1.93 moment only"}, must)
    assert basis_errors("descent_cleat_joint", {"basis": "anything"}, must) == []


@H.label("invariant", 4)
def test_Z_clear_lists_name_no_superseded_quinn_solid_and_instances_match_params():
    bad = [f"{r['id']}: clear list names superseded Quinn solid {o}" for r in PARTS for lst in r["clear"] for o in lst if o in SUPERSEDED_Q]
    p = _load_layered()
    bad += [f"{r['id']}: layout names superseded Quinn solid {s}" for r in PARTS for lst in (r.get("layout") or []) for s in lst if s in SUPERSEDED_Q]
    assert len(BY_ID["rail"]["inst"]) == K("guide.rail_count", p) and len(BY_ID["link_pipe"]["inst"]) == len(LINK_AZ) * K("link.pipe_count", p)
    fail_first(bad)
    assert [o for o in ("rail_a", "carriage_b", "top_tie_plate") if o in SUPERSEDED_Q] == ["rail_a", "carriage_b", "top_tie_plate"]    # the filter fires


@H.label("discriminator", 8)
def test_control_near_wall_zone_takes_the_built_column_wall_and_clears_the_slot():
    """T-124 planted-bad control. Column a (theta 150), seat leg on the +t side. Near-wall span centre at t +19.58 (built column, MEASURED), far-wall at -19.58."""
    th = math.radians(150.0)
    def at(s_, t_, z=1000.0, d=9.0):
        return {"d": d, "c": [s_ * math.cos(th) - t_ * math.sin(th), s_ * math.sin(th) + t_ * math.cos(th), z]}
    zone = {"bbox": [-400.0, 0.0, 970.0, 0.0, 200.0, 1040.0], "col_box": {"col": "a", "theta": 150, "s": [264.0, 288.0], "t": [30.0, 50.0]}}
    near, far, off_z = at(305.0, 19.58), at(305.0, -19.58), at(305.0, 19.58, z=1500.0)
    assert near_wall_filter([near, far, off_z], zone, 30.0, dr=21.0) == [near]            # far wall and a hole off the z band drop
    assert zone_filter([near, far], zone, dr=21.0) == []                                  # the old Quinn-t zone loses the near wall (the planted bad case)
    bad_s = dict(near, s=296.0)                                                           # on the slot centre line (face 311, offset 15)
    good_s = dict(near, s=311.0)                                                          # on the rib between the two slots
    assert slot_clear_errors("x", [bad_s], 9.0, 311.0, 8.0, 15.0)
    assert slot_clear_errors("x", [good_s], 9.0, 311.0, 8.0, 15.0) == []
    assert slot_clear_errors("x", [dict(near, s=311.0 + 15 + 8.6)], 9.0, 311.0, 8.0, 15.0) == []   # D9 edge 0.1 clear of the opening edge
    assert slot_clear_errors("x", [dict(near, s=311.0 + 15 + 8.0)], 9.0, 311.0, 8.0, 15.0)         # 0.5 mm into the opening
    # descent_arm column a is column a, theta 150; DN 63 (z): leg a is a copy of leg b, so t is on the - side like b (Quinn drew it on the + side, data fault T-123; the overlay in quinn() supersedes both)
    cb = quinn("start")["descent_arm"]["col_box"]
    assert cb["col"] == "a" and cb["theta"] == 150 and max(cb["t"]) < 0


# ================================================================== Step 8.6.5 (T-130 onward): Design Note 63 (i) parts and the print-plan cap
PRINT_TIME = ROOT / "results" / "step8_print_time.json"
PRINT_CAP_H = 300.0       # machine hours, Design Note 63 (g)


def cleat_through_errors(name, col_holes, d, count, want, half=30.0):
    """T-134, T-139: the cleat bolts go through the whole column: on one axis at one (s, z) the probe shows bore spans (two walls with the void between, or one
    span where the bolt runs through a rib); together they must reach both faces, |t| >= half - 1. `count` such axes, each at a wanted (s, z) from params."""
    axes = {}
    for h in col_holes:
        if abs(h["d"] - d) <= D_TOL:
            axes.setdefault((round(h["s"], 1), round(h["c"][2], 1)), []).append((h["t"] - h["len"] / 2.0, h["t"] + h["len"] / 2.0))
    e = []
    if len(axes) != count:
        e.append(f"{name}: {len(axes)} bolt axes of d {d} in the cleat zone against {count}")
    for (s_, z_), ts in axes.items():
        if min(a for a, _ in ts) > -half + 1.0 or max(b for _, b in ts) < half - 1.0:
            e.append(f"{name}: bolt at s {s_}, z {z_} bored over t {min(a for a, _ in ts):.1f} to {max(b for _, b in ts):.1f} only, not through the column (faces at +-{half})")
    for ws, wz in want:
        if not any(abs(s_ - ws) <= POS_TOL and abs(z_ - wz) <= POS_TOL for s_, z_ in axes):
            e.append(f"{name}: no bolt axis at s {ws:.1f}, z {wz:.1f} (params)")
    return e


def cleat_edge_errors(name, zs, z_lo, z_hi, d):
    """T-139: centre-to-end distance of every bolt in the block height is at least CLEAT_EDGE_MIN x d."""
    return [f"{name}: bolt z {z:.1f} is {min(z - z_lo, z_hi - z):.1f} from a block end, under {CLEAT_EDGE_MIN} x d {d}" for z in zs if min(z - z_lo, z_hi - z) < CLEAT_EDGE_MIN * d]


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_B3_cleat_block_four_m8_bolts_through_the_column(x):
    """T-134, T-139 (DN 63 (i), B3): a steel cleat block on the arm plate, 4 M8 through-bolts through the column. Height, bolt z and bolt s come from params
    (descent.cleat_block[0], descent.cleat_bolt_z, descent.cleat_bolt_s); the pitch is not pinned. Checks: count 4, block steel and the params height, block holes
    coaxial with the column bores, column bores through both faces at the params positions, edge distance >= 1.0 d to both block ends."""
    p, inst = _load_layered(), _probe_inst()
    bolts = N("descent.cleat_bolts", p)
    assert bolts[0] == CLEAT_BLOCK_BOLTS, f"ABSENT FEATURE: descent.cleat_bolts count {bolts[0]} against {CLEAT_BLOCK_BOLTS} through-bolts (DN 63 (i))"
    height = K("descent.cleat_block", p)[0]
    zs = [z + D(p) for z in K("descent.cleat_bolt_z", p)]
    want = list(zip(K("descent.cleat_bolt_s", p), zs))
    assert len(want) == CLEAT_BLOCK_BOLTS, f"params cleat_bolt_s / cleat_bolt_z list {len(want)} bolts against {CLEAT_BLOCK_BOLTS}"
    blocks = [i for i in inst if i.startswith("cleat_block") and i.endswith(f"_{x}")]
    assert blocks, f"ABSENT FEATURE: no cleat_block_{x} instance in the probe (DN 63 (i), B3: steel cleat block on the arm plate)"
    errs = []
    for i in blocks:
        e = inst[i]
        if e.get("material") != "steel":
            errs.append(f"{i}: material {e.get('material')!r} against steel")
        h = e["bbox"][5] - e["bbox"][2]
        if abs(h - height) > ENV_TOL:
            errs.append(f"{i}: height {h:.2f} against params {height}")
        mine = [g for g in e.get("holes", []) if abs(g["d"] - bolts[2]) <= D_TOL]
        if len(mine) != CLEAT_BLOCK_BOLTS:
            errs.append(f"{i}: {len(mine)} holes of d {bolts[2]} against {CLEAT_BLOCK_BOLTS}")
        errs += coaxial_errors(i, mine, inst[f"column_{x}"].get("holes", []), bolts[2])
        errs += cleat_edge_errors(i, zs, e["bbox"][2], e["bbox"][5], bolts[1])
    th = math.radians(COL_DEG[x])
    z0, z1 = min(zs) - height / 2.0, max(zs) + height / 2.0
    ch = []
    for g in inst[f"column_{x}"].get("holes", []):         # column frame (s, t); bolts lie along t, so their axis has no z part
        cx, cy, cz = g["c"]
        if abs(g["axis"][2]) < 0.5 and z0 <= cz <= z1:
            ch.append(dict(g, s=cx * math.cos(th) + cy * math.sin(th), t=-cx * math.sin(th) + cy * math.cos(th)))
    errs += cleat_through_errors(f"column_{x}", ch, bolts[1], CLEAT_BLOCK_BOLTS, want, K("profile.width", p) / 2.0)
    fail_first(errs)


@H.label("discriminator", 8)
def test_B3_cleat_joint_rating_with_the_block_reaches_sf_min():
    """T-134: results/step8_ratings.json descent_cleat_joint is computed for the block (named in its basis) and its capacity is at least sf_min (2.0) x the load.
    W9 judges the same entry against params; this adds the block. Red until the block is rated."""
    r = json.loads(H.require(RATINGS).read_text(encoding="utf-8")).get("descent_cleat_joint")
    assert r, "rating descent_cleat_joint: MISSING entry"
    sf = N("rating.sf_min")
    errs = [] if r["capacity"] >= sf * r["load"] else [f"descent_cleat_joint: capacity {r['capacity']} against {sf} x {r['load']} = {sf * r['load']:.1f} (SF {r['capacity'] / r['load']:.3f})"]
    if not re.search(r"cleat block", str(r.get("basis", "")), re.I):
        errs.append("descent_cleat_joint: basis does not name the cleat block (DN 63 (i), B3)")
    fail_first(errs)


@H.label("invariant", 4)
def test_control_cleat_through_bolts_planted_bad_fire():
    bolt = lambda s_, z_, t_: {"d": 9.0, "s": s_, "t": t_, "len": 12.0, "c": [0, 0, z_]}
    zs = (1106.0, 1146.0, 1176.0, 1196.0)
    good = [bolt(311.0, z_, t_) for z_ in zs for t_ in (-24.0, 24.0)]
    want = [(311.0, z_) for z_ in zs]
    assert cleat_through_errors("c", good, 9.0, 4, want) == []
    assert cleat_through_errors("c", [b for b in good if not (b["t"] < 0 and b["c"][2] == 1196.0)], 9.0, 4, want)          # one bolt bored on one wall only
    assert cleat_through_errors("c", good[:6], 9.0, 4, want)                                                              # three bolts only
    assert cleat_through_errors("c", [dict(b, s=300.0) for b in good], 9.0, 4, want)                                      # line moved off params s
    assert cleat_edge_errors("b", zs, 1096.0, 1206.0, 9.0) == [] and cleat_edge_errors("b", zs, 1100.0, 1206.0, 9.0)      # 6 from the end: fires


@H.label("discriminator", 8)
def test_B4_t_joints_are_bought_hardware_and_absent_from_the_print_plan():
    """T-132 (DN 63 (i)): the two T joints are stock 8020 joining hardware: build material bought, no print flag, no print-plan group and no print-geometry entry."""
    row = BY_ID["t_joint"]
    assert not row.get("printed") and row.get("bought"), "suite row t_joint must be a bought row (T-132)"
    inst = _probe_inst()
    errs = []
    for i in row["inst"]:
        e = inst.get(i)
        assert e, f"{i}: MISSING probe entry"
        if e.get("material") != "bought":
            errs.append(f"{i}: build material {e.get('material')!r} against 'bought' (printed Qmod bracket still in the build)")
        if e.get("print_bbox"):
            errs.append(f"{i}: carries a print_bbox")
    plan = json.loads(H.require(PRINT_TIME).read_text(encoding="utf-8"))
    errs += ["print plan results/step8_print_time.json still has a t_joint group"] if "t_joint" in plan.get("groups", {}) else []
    geom = json.loads(H.require(ROOT / "results" / "step8_print_geom.json").read_text(encoding="utf-8"))
    errs += [f"print geometry results/step8_print_geom.json still has {i}" for i in row["inst"] if i in geom]
    fail_first(errs)


def print_plan_errors(plan, cap):
    """T-135: the stated total equals the sum of the group hours (so a stale total cannot pass) and stays within the cap."""
    s = sum(g["machine_h"] for g in plan["groups"].values())
    e = [f"print plan total_machine_h {plan['total_machine_h']} does not equal the group sum {s:.1f}"] if abs(plan["total_machine_h"] - s) > 0.5 else []
    return e + ([f"print plan {plan['total_machine_h']} h over the {cap} h cap (DN 63 (g))"] if plan["total_machine_h"] > cap else [])


@H.label("discriminator", 8)
def test_B5_print_plan_total_within_the_300_hour_cap():
    """T-135 (DN 63 (g)): total machine hours of results/step8_print_time.json at most 300. Red while the plan is over the cap (design pending: 325.2 h at 8.6.4)."""
    fail_first(print_plan_errors(json.loads(H.require(PRINT_TIME).read_text(encoding="utf-8")), PRINT_CAP_H))


@H.label("invariant", 4)
def test_control_print_plan_cap_and_stale_total_fire():
    plan = {"total_machine_h": 30.0, "groups": {"a": {"machine_h": 10.0}, "b": {"machine_h": 20.0}}}
    assert print_plan_errors(plan, 300) == []
    assert print_plan_errors(dict(plan, total_machine_h=325.2, groups={"a": {"machine_h": 325.2}}), 300)      # over the cap
    assert print_plan_errors(dict(plan, total_machine_h=20.0), 300)                                           # a stale total


# ================================================================== Step 8.6.5 swept clearances (T-140; Designer gate FIX 4)
SWEEP = ROOT / "results" / "probes" / "step8_sweep.json"
SWEEP_PARTS = ("tie_segment", "top_bracket", "bottom_bracket", "roller_carrier", "descent_arm", "descent_post", "descent_pad", "cleat_block", "loadcell_seat", "loadcell_carrier", "fastener_heads")   # same list as the probe
SWEEP_GAP = 10.0                  # mm, least gap in the sweep (DN 63 (i): the bridge arcs, brackets and the arm / pad / cell hold 10.0)
SWEEP_BRIDGE_ARCS = ("tie_seg_2", "tie_seg_5", "tie_seg_8")
SWEEP_BRACKETS = tuple(f"{b}_{x}" for b in ("top_bracket", "bottom_bracket") for x in X)
SWEEP_TARGETS = ("descent_arm", "descent_post", "descent_pad", "cleat_block", "loadcell_seat", "loadcell_carrier")      # per column, against each bracket


def sweep_errors(data, gap, pairs_want):
    """T-140: every wanted (static, moving) pair is in the sweep record and its least distance over dz -500 to top_stop is at least gap minus the deflection
    (fine step / 2 = 0.5 mm: the grid can sit that far from the true minimum, distance being 1-Lipschitz in dz)."""
    defl = data.get("deflection_mm", 0.5)
    have = {(r["static"], r["moving"]): r for r in data.get("pairs", [])}
    e = []
    for pr in pairs_want:
        r = have.get(pr)
        if r is None:
            e.append(f"{pr[0]}|{pr[1]}: ABSENT FEATURE in the sweep record")
        elif r["min"] < gap - defl:
            e.append(f"{pr[0]}|{pr[1]}: swept min {r['min']:.2f} at dz {r['dz_at_min']:.1f} < {gap} - {defl} (deflection)")
    return e


def _sweep_data():
    assert SWEEP.exists() and SWEEP.stat().st_size > 0, f"MISSING sweep record {SWEEP.relative_to(ROOT)} (run tests/probes/probe_step8_sweep.py)"
    data = json.loads(SWEEP.read_text(encoding="utf-8"))
    assert data.get("sentinel") == "SWEEP_OK", "MISSING SWEEP_OK sentinel"
    newest = max((STEP_DIR / f"{n}.step").stat().st_mtime for n in SWEEP_PARTS if (STEP_DIR / f"{n}.step").exists())
    assert SWEEP.stat().st_mtime >= newest, "MISSING sweep record older than a swept part STEP file (re-run tests/probes/probe_step8_sweep.py)"
    return data


@H.label("discriminator", 8)
def test_S1_sweep_record_covers_the_lift_range_at_a_stated_step():
    """T-140: the sweep runs dz -500 to 130 + park_dz (top_stop), coarse step 10, fine step 1 near contact; the deflection it states is half the fine step."""
    data, p = _sweep_data(), _load_layered()
    assert data["dz_range"][0] == -500.0 and abs(data["dz_range"][1] - pose_dz(p)["top_stop"]) < 1e-6, f"sweep range {data['dz_range']} against -500 to {pose_dz(p)['top_stop']}"
    assert data["coarse_mm"] <= 10.0 and data["fine_mm"] <= 1.0 and abs(data["deflection_mm"] - data["fine_mm"] / 2.0) < 1e-9


@H.label("discriminator", 8)
def test_S2_bridge_arcs_hold_the_gap_to_the_motors_and_hood_over_the_whole_stroke():
    data = _sweep_data()
    want = [(a, o) for a in SWEEP_BRIDGE_ARCS for o in ["hood_23c"] + [f"{b}_{x}" for b in ("motor23", "motor17") for x in X]]
    have = {(r["static"], r["moving"]) for r in data["pairs"]}
    # a Quinn solid that does not ride rigidly with his ring is named in the notes and is not a wanted pair
    skipped = {n.split(":")[0] for n in data.get("notes", [])}
    want = [w for w in want if w[1] not in skipped or w in have]
    assert any(w[1] == "hood_23c" for w in want), "hood_23c missing from the sweep"
    fail_first(sweep_errors(data, SWEEP_GAP, want))


@H.label("discriminator", 8)
def test_S3_brackets_hold_the_gap_to_arm_pad_cleat_block_nuts_cell_seat_and_carrier():
    data = _sweep_data()
    want = [(f"{t}_{x}", f"{b}_{x}") for x in X for b in ("top_bracket", "bottom_bracket") for t in SWEEP_TARGETS]
    names = {r["static"] for r in data["pairs"]}
    want += [(n, f"{b}_{x}") for x in X for b in ("top_bracket", "bottom_bracket") for n in sorted(names) if n.startswith((f"head_cleat_{x}_", f"nut_cleat_{x}_", f"head_post_{x}_"))]
    assert any(w[0].startswith("nut_cleat") for w in want), "no nut stack in the sweep record"
    fail_first(sweep_errors(data, SWEEP_GAP, want))


@H.label("invariant", 4)
def test_control_sweep_gap_deflection_and_absent_pair_fire():
    data = {"deflection_mm": 0.5, "pairs": [{"static": "a", "moving": "b", "min": 10.0, "dz_at_min": -210.0}, {"static": "c", "moving": "d", "min": 9.6, "dz_at_min": 0.0}]}
    assert sweep_errors(data, 10.0, [("a", "b"), ("c", "d")]) == []                 # 9.6 passes: inside the 0.5 deflection of 10.0 is 9.5
    assert sweep_errors(dict(data, pairs=[dict(data["pairs"][0], min=9.4)]), 10.0, [("a", "b")])      # 9.4 fires
    assert sweep_errors(data, 10.0, [("a", "x")])                                   # a missing pair reads absent


# ------------------------------------------------------------------ Step 8.7 descent arm plate and bolted post (Design Note 63 (l))
POST_BOLT_ELEMENTS = ("post compression", "post bearing on the plate", "joint bolt tension", "arm bar bending")


def arm_plate_errors(name, bb, t, tol=0.05):
    ext = bb[5] - bb[2]
    return [] if abs(ext - t) <= tol else [f"{name}: z extent {ext:.2f} against the plate thickness {t} (a fused post makes it taller)"]


def post_seat_errors(name, post_bb, arm_bb, pad_bb, top_z, tol=0.05, ptol=POS_TOL):
    e = []
    if abs(post_bb[2] - arm_bb[5]) > tol:
        e.append(f"{name}: post bottom z {post_bb[2]:.2f} against the plate top {arm_bb[5]:.2f}")
    if abs(post_bb[5] - top_z) > tol:
        e.append(f"{name}: post top z {post_bb[5]:.2f} against the pad seat {top_z:.2f}")
    if any(abs(post_bb[k] - pad_bb[k]) > ptol for k in (0, 1, 3, 4)):
        e.append(f"{name}: post plan box {[round(post_bb[k], 2) for k in (0, 1, 3, 4)]} against the pad {[round(pad_bb[k], 2) for k in (0, 1, 3, 4)]}")
    return e


def joint_overlap_errors(name, ov, md, tol=0.1, gap=0.05):
    e = []
    if ov is None:
        return [f"{name}: ABSENT FEATURE datum arm_overlap_mm3"]
    if ov > tol:
        e.append(f"{name}: post and plate overlap {ov:.1f} mm3 (a bolted joint has none)")
    if md is None or max(md.values()) > gap:
        e.append(f"{name}: post bottom does not bear on the plate top (min_dist {md})")
    return e


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_P87_1_descent_arm_is_a_20_thick_plate(x):
    inst = _probe_inst()
    e = inst.get(f"descent_arm_{x}")
    assert e, f"descent_arm_{x}: MISSING probe entry"
    fail_first(arm_plate_errors(f"descent_arm_{x}", e["bbox"], K("descent.cleat_plate")[0]))      # plate thickness 20 (params descent.cleat_plate; the builder reads frame_upper.descent_arm_thickness, also 20)


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_P87_2_descent_post_stands_on_the_plate_top_at_the_pad_seat(x):
    inst = _probe_inst()
    for i in (f"descent_post_{x}", f"descent_arm_{x}", f"descent_pad_{x}"):
        assert inst.get(i), f"{i}: MISSING probe entry"
    top = quinn("start")["descent_stop_post"]["bbox"][5]
    fail_first(post_seat_errors(f"descent_post_{x}", inst[f"descent_post_{x}"]["bbox"], inst[f"descent_arm_{x}"]["bbox"], inst[f"descent_pad_{x}"]["bbox"], top))


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_P87_3_post_and_plate_share_no_volume_and_the_post_bears_on_the_plate(x):
    inst = _probe_inst()
    e = inst.get(f"descent_post_{x}")
    assert e, f"descent_post_{x}: MISSING probe entry"
    md = e.get("min_dist", {}).get(f"descent_arm_{x}")
    fail_first(joint_overlap_errors(f"descent_post_{x}|descent_arm_{x}", e.get("datums", {}).get("arm_overlap_mm3"), md))


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_P87_4_post_is_bolted_to_the_plate_two_bolts_coaxial_holes_in_both(x):
    """Holes: the W4 rows descent_arm (post joint bolts) and descent_post (4 x D5.0 taps, coaxial with the plate and pad holes) carry the count, diameter and coaxiality;
    this one names the pair and reads the joint bolt count from params."""
    inst, p = _probe_inst(), _load_layered()
    n, tap, clr = N("descent.post_bolts", p)[:3]
    post = [h for h in inst[f"descent_post_{x}"]["holes"] if abs(h["d"] - tap) <= D_TOL and abs(h["axis"][2]) > 0.99]
    low = sorted(h["c"][2] for h in post)[:n]
    arm_z = inst[f"descent_arm_{x}"]["bbox"]
    plate = [h for h in inst[f"descent_arm_{x}"]["holes"] if abs(h["d"] - clr) <= D_TOL and abs(h["axis"][2]) > 0.99 and arm_z[2] <= h["c"][2] <= arm_z[5]]
    errs = []
    if len(post) != n + N("descent.pad_bolts", p)[0]:
        errs.append(f"descent_post_{x}: {len(post)} vertical D{tap} holes against {n + N('descent.pad_bolts', p)[0]}")
    mates = [h for h in plate if any(math.hypot(h["c"][0] - c[0], h["c"][1] - c[1]) <= POS_TOL for c in [hh["c"] for hh in post])]
    if len(mates) != n:
        errs.append(f"descent_arm_{x}: {len(mates)} plate holes D{clr} coaxial with the post taps against {n}")
    fail_first(errs)


@H.label("discriminator", 8)
def test_P87_5_descent_pad_post_arm_rating_is_split_and_every_element_reaches_sf_min():
    r = json.loads(H.require(RATINGS).read_text(encoding="utf-8")).get("descent_pad_post_arm")
    assert r, "rating descent_pad_post_arm: MISSING entry"
    el = r.get("elements", {})
    sf = N("rating.sf_min")
    errs = []
    for key in POST_BOLT_ELEMENTS:
        hit = {k: v for k, v in el.items() if key in k}
        if not hit:
            errs.append(f"descent_pad_post_arm: ABSENT FEATURE element {key!r}")
        for k, v in hit.items():
            if v < sf * r["load"]:
                errs.append(f"descent_pad_post_arm: {k} {v} below {sf} x {r['load']}")
    if not re.search(r"lever", str(r.get("basis", "")), re.I):
        errs.append("descent_pad_post_arm: basis does not state the tipping lever")
    fail_first(errs)


@H.label("invariant", 4)
def test_control_post_plate_joint_planted_bad_fire():
    bb_arm, bb_post, bb_pad = [0, 0, 1116.0, 1, 1, 1136.0], [0, 0, 1136.0, 1, 1, 1232.4], [0, 0, 1232.4, 1, 1, 1244.4]
    assert arm_plate_errors("a", bb_arm, 20.0) == [] and arm_plate_errors("a", [0, 0, 1116.0, 1, 1, 1232.4], 20.0)
    assert post_seat_errors("p", bb_post, bb_arm, bb_pad, 1232.4) == []
    assert post_seat_errors("p", [0, 0, 1135.5, 1, 1, 1232.4], bb_arm, bb_pad, 1232.4) and post_seat_errors("p", bb_post, bb_arm, bb_pad, 1240.0)
    assert joint_overlap_errors("j", 0.0, {"start": 0.0}) == [] and joint_overlap_errors("j", 37.0, {"start": 0.0}) and joint_overlap_errors("j", 0.0, {"start": 3.0})
    assert joint_overlap_errors("j", None, {"start": 0.0})


# ---- Step 8.75 DN 63 (r): the load-cell carrier sits on the cell top; its pad and bolts stay on the anchor block (5 lower than the cell group since S-4)
def carrier_fit_errors(tag, car, cell_top, blk, bolt_z, tol=0.01):
    """car, blk: probe instances (bbox, holes). The carrier bottom is on the cell top; the carrier wall top is flush with the block top; the carrier M4 clearance holes
    (D4.5, horizontal) and the block taps (D3.3, horizontal) are coaxial at loadcell.carrier_bolt_z (+ datum) in both parts."""
    errs = []
    if abs(car["bbox"][2] - cell_top) > tol:
        errs.append(f"{tag}: carrier bottom {car['bbox'][2]:.2f} is {car['bbox'][2] - cell_top:+.2f} from the cell top {cell_top:.2f}")
    if abs(car["bbox"][5] - blk["bbox"][5]) > tol:
        errs.append(f"{tag}: carrier wall top {car['bbox'][5]:.2f} is {car['bbox'][5] - blk['bbox'][5]:+.2f} from the block top {blk['bbox'][5]:.2f}")
    hz = lambda e, d: [h for h in e["holes"] if abs(h["d"] - d) < 0.01 and abs(h["axis"][2]) < 1e-3]
    ch, bh = hz(car, 4.5), hz(blk, 3.3)
    if sorted(round(h["c"][2], 2) for h in ch) != sorted(round(z, 2) for z in bolt_z for _ in (0, 1)):
        errs.append(f"{tag}: carrier bolt holes at z {sorted(round(h['c'][2], 2) for h in ch)} are not at loadcell.carrier_bolt_z {bolt_z} (two s positions each)")
    for h in ch:
        m = [b for b in bh if abs(b["c"][2] - h["c"][2]) < tol and abs(abs(sum(u * v for u, v in zip(b["axis"], h["axis"]))) - 1.0) < 1e-4]
        off = []
        for b in m:
            dv = [b["c"][k] - h["c"][k] for k in range(3)]
            al = sum(dv[k] * h["axis"][k] for k in range(3))
            off.append(math.sqrt(sum((dv[k] - al * h["axis"][k]) ** 2 for k in range(3))))
        if not off or min(off) > 0.05:
            errs.append(f"{tag}: carrier hole at {h['c']} has no coaxial block tap (best offset {min(off) if off else None})")
    return errs


@H.label("discriminator", 8)
@pytest.mark.parametrize("x", X)
def test_S5_carrier_on_cell_top_and_bolted_to_the_block(x):
    inst, q = _probe_inst(), quinn("start")
    bz = [z + D() for z in K("loadcell.carrier_bolt_z")]
    errs = carrier_fit_errors(f"column {x}", inst[f"loadcell_carrier_{x}"], q[f"loadcell_{x}"]["bbox"][5], inst[f"anchor_block_{x}"], bz)
    fail_first(errs)


@H.label("invariant", 4)
def test_control_carrier_fit_fires_on_the_s4_state_and_passes_the_fit():
    blk = {"bbox": [0, 0, 1118.99, 1, 1, 1141.99], "holes": [{"d": 3.3, "c": [0, 0, z], "axis": [0.0, 1.0, 0.0]} for z in (1123.99, 1136.99)]}
    car = {"bbox": [0, 0, 1093.99, 1, 1, 1141.99], "holes": [{"d": 4.5, "c": [0, 5, z], "axis": [0.0, 1.0, 0.0]} for z in (1123.99, 1136.99)]}
    bz = [1123.99, 1136.99]
    two = lambda e: {"bbox": e["bbox"], "holes": e["holes"] * 2}      # two s positions per height: the same holes listed twice stand in for them
    assert carrier_fit_errors("ok", two(car), 1093.99, two(blk), bz) == []
    s4 = dict(car, bbox=[0, 0, 1088.99, 1, 1, 1141.99])
    assert carrier_fit_errors("s4", two(s4), 1093.99, two(blk), bz), "the S-4 state (carrier 5 into the cell) must fire"
    up = dict(car, bbox=[0, 0, 1093.99, 1, 1, 1146.99])
    assert carrier_fit_errors("top", two(up), 1093.99, two(blk), bz), "a wall top 5 over the block top must fire"
    off = dict(car, holes=[dict(h, c=[0, 5, h["c"][2] + 5.0]) for h in car["holes"]])
    assert carrier_fit_errors("holes", two(off), 1093.99, two(blk), bz), "bolt holes 5 off the block taps must fire"
