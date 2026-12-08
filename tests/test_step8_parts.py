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
import functools
import json
import math
import pathlib
import re

import pytest
import yaml

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
PROBE = ROOT / "results" / "probes" / "step8_parts.json"
RATINGS = ROOT / "results" / "step8_ratings.json"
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


def member_cut(p, mid):
    return [m for m in K("frame.members", p) if m["id"] == mid][0]["cut_mm"]


# ------------------------------------------------------------------ part table (work order sections 1 and 6)
X = "abc"


def per(tmpl, xs=X):
    return [tmpl.format(x=x) for x in xs]


def qd(base, x):
    """Quinn's descent ids: descent_arm, descent_arm_b, descent_arm_c."""
    return base if x == "a" else f"{base}_{x}"


def col(lists):
    return [[t.format(x=x) if "{x}" in t else t for t in lists] for x in X]


TAGS = ("090p0", "092p5", "095p0", "097p5", "100p0", "102p5", "105p0")

# Hole spec fields: name, d, count (per group), pitch, radius, points (params key of plan points; only holes at the points count),
# mate (instance id template or list), zone (Quinn solid id template or callable x -> id; holes outside its start bbox grown
# ZONE_GROW are dropped first), zone_axes ("xyz" or "xy"), per_x (single-instance part: one group per x in X).
PARTS = [
    # ---- Step 8.5 base and stand package
    dict(id="star_member_c", step="8.5", module="star", make="cut 8020", inst=["star_member_c"], layout=[["base_member_c"]],
         clear=[["loadcell_box"]], place=[("length", lambda p: member_cut(p, "C"), 0.5, "eq"), ("top_z", lambda p: D(p), 0.05, "eq")]),
    dict(id="star_member_ab", step="8.5", module="star", make="cut 8020", inst=["star_member_a", "star_member_b"],
         layout=[["base_member_a"], ["base_member_b"]], clear=[[], []],
         place=[("length", lambda p: member_cut(p, "A/B"), 0.5, "eq"), ("top_z", lambda p: D(p), 0.05, "eq")]),
    dict(id="node_wedge_acute", step="8.5", module="base_print", make="printed CF-PC", inst=["node_wedge_acute_a", "node_wedge_acute_b"],
         layout=[["node_bracket_acute_a"], ["node_bracket_acute_b"]], clear=[[], []], printed="base.node_bracket_print_orientation",
         place=[("top_z", lambda p: D(p), 0.05, "eq"), ("leg", lambda p: K("base.node_bracket_leg", p), 0.5, "eq")],
         holes=[dict(name="M6 T-nut, 4 per leg", d=lambda p: K("foot.m6_hole", p), count=lambda p: 8, pitch=50.0)]),
    dict(id="node_wedge_obtuse", step="8.5", module="base_print", make="printed CF-PC", inst=["node_wedge_obtuse_a", "node_wedge_obtuse_b"],
         layout=[["node_bracket_obtuse_a"], ["node_bracket_obtuse_b"]], clear=[[], []], printed="base.node_bracket_print_orientation",
         place=[("top_z", lambda p: D(p), 0.05, "eq"), ("leg", lambda p: K("base.node_bracket_leg", p), 0.5, "eq")],
         holes=[dict(name="M6 T-nut, 4 per leg", d=lambda p: K("foot.m6_hole", p), count=lambda p: 8, pitch=50.0)]),
    dict(id="foot_gusset", step="8.5", module="base_print", make="printed CF-PC",
         inst=[f"foot_gusset_{s}_{x}" for x in X for s in "lr"], layout=[[f"foot_gusset_{s}_{x}"] for x in X for s in "lr"],
         clear=[[], [], [], [], ["loadcell_box"], ["loadcell_box"]], printed="base.foot_gusset_print_orientation",
         place=[("height", lambda p: K("base.foot_gusset_height", p), 0.5, "eq"),
                ("wall", lambda p: N("base.foot_gusset_wall", p), 0.2, "ge")],
         holes=[dict(name="2 x M8 through the tube, 2 x M8 through the foot plate, spacer-sleeved", d=lambda p: N("base.foot_gusset_sleeve", p)[1],
                     count=lambda p: 4, mate="column_{x}")]),
    dict(id="stand_node_pad", step="8.5", module="stand", make="machined steel plate 8", inst=["stand_node_pad"], layout=[["stand_node"]],
         clear=[[]], place=[("top_z", lambda p: D(p) + K("base.stand_node_size", p)[2], 0.05, "eq"), ("axis_r", lambda p: 0.0,
                                                                                                         lambda p: K("base.stand_node_tol", p), "eq")],
         holes=[dict(name="4 x M6 clearance, coaxial with stand_receiver and the C slot lines", d=lambda p: K("foot.m6_hole", p),
                     count=lambda p: len(nonempty("base.stand_node_bolts", p)), points="base.stand_node_bolts", mate="stand_receiver")]),
    dict(id="stand_receiver", step="8.5", module="receiver", make="printed CF-PC", inst=["stand_receiver"], layout=None,
         env=lambda p: (N("stand.envelope_r", p), D(p) + K("base.stand_node_size", p)[2],
                        D(p) + K("base.stand_node_size", p)[2] + N("stand.height_max", p)),
         clear=[[]], printed="stand.print_orientation",
         place=[("bottom_z", lambda p: D(p) + K("base.stand_node_size", p)[2], 0.05, "eq"),
                ("axis_r", lambda p: 0.0, lambda p: K("base.stand_node_tol", p), "eq"),
                ("flange_thickness", lambda p: N("stand.flange_thickness", p), 0.2, "eq"),
                ("pocket_floor", lambda p: N("stand.floor_thickness", p), 0.2, "eq")],
         holes=[dict(name="4 x M6 clearance through the flange, heads in the plinth cavity", d=lambda p: N("stand.bolt_clear", p),
                     count=lambda p: len(nonempty("base.stand_node_bolts", p)), points="base.stand_node_bolts", mate="stand_node_pad")]),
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
         clear=[["base_member_a", "base_member_b", "base_member_c", "stand_node"]], printed="nut.print_orientation",
         place=[("axis_r", lambda p: 0.0, lambda p: K("base.stand_node_tol", p), "eq")]),
    dict(id="washer", step="8.5", module="washer", make="cut PTFE sheet", inst=["washer"], layout=None, env=None, clear=[[]],
         place=[("seat_overlap", lambda p: 0.0, 0.0, "le")]),
    dict(id="loadcell_box", step="8.5", module="stand", make="bought enclosure, 4 wood screws", inst=["loadcell_box"], layout=None,
         env="box_xy", clear=[["foot_plate_c", "foot_gusset_l_c", "foot_gusset_r_c", "base_member_c", "floor_pad_c"]],
         place=[("bottom_z", lambda p: K("base.plywood", p)[2], 0.05, "eq")],
         holes=[dict(name="lamp hole in the bought lid", d=lambda p: N("loadcell.lamp_hole_d", p), count=lambda p: 1),
                dict(name="cable entry, M20 gland in the +x wall (8.5 production, Designer gate FIX 2)", d=lambda p: N("loadcell.cable_entry", p)[1],
                     count=lambda p: N("loadcell.cable_entry", p)[0])]),
    # ---- Step 8.6 rings, columns and rail hardware package
    dict(id="column", step="8.6", module="frame_upper", make="steel tube weldment (columns + tie ring, one fixture)", inst=per("column_{x}"),
         layout=col(["frame_upper_{x}", "foot_plate_{x}", "tie_post_{x}"]), clear=[[], [], []],
         place=[("axis_r", lambda p: K("frame_upper.radius", p), 0.2, "eq"), ("foot_bottom_z", lambda p: D(p), 0.05, "eq")],
         holes=[dict(name="HGR15 rail M4 tapped, upper run", d=lambda p: N("guide.rail_bolt_tap_drill", p), zone="rail_{x}",
                     count=lambda p: rail_holes(p, "guide.rail_length"), pitch=lambda p: N("guide.rail_bolt_pitch", p), mate="rail_upper_{x}"),
                dict(name="HGR15 rail M4 tapped, lower run", d=lambda p: N("guide.rail_bolt_tap_drill", p), zone="rail_low_{x}",
                     count=lambda p: rail_holes(p, "guide.rail_length_low"), pitch=lambda p: N("guide.rail_bolt_pitch", p),
                     mate="rail_lower_{x}"),
                dict(name="load-cell seat 2 x M8, near wall", d=lambda p: K("loadcell.hole_near", p), count=lambda p: 2,
                     zone="loadcell_seat_leg_{x}", mate="loadcell_seat_{x}"),
                dict(name="foot plate 8 x M8 clearance on the member top slot lines", d=lambda p: K("foot.m8_hole", p), count=lambda p: 8,
                     points="frame_upper.foot_bolts_{x}"),
                dict(name="foot gusset l, M8 through the tube wall", d=lambda p: N("base.foot_gusset_sleeve", p)[1], count=lambda p: 2,
                     zone="foot_gusset_l_{x}", mate="foot_gusset_l_{x}"),
                dict(name="foot gusset r, M8 through the tube wall", d=lambda p: N("base.foot_gusset_sleeve", p)[1], count=lambda p: 2,
                     zone="foot_gusset_r_{x}", mate="foot_gusset_r_{x}"),
                dict(name="descent cleat through-bolts, near wall", d=lambda p: N("descent.cleat_bolts", p)[1],
                     count=lambda p: N("descent.cleat_bolts", p)[0], zone=lambda x: qd("descent_arm", x), mate="descent_arm_{x}"),
                dict(name="top guide through-bolts", d=lambda p: N("top_guide.column_bolts", p)[1],
                     count=lambda p: N("top_guide.column_bolts", p)[0], zone="bracket_guide_{x}", mate="top_guide_{x}")]),
    dict(id="tie_ring", step="8.6", module="frame_upper", make="steel weldment (with the columns)", inst=["tie_ring"], layout=[["top_tie_plate"]],
         clear=[["drill_ring", "top_bracket_a", "top_bracket_b", "top_bracket_c"]],
         place=[("r_out", lambda p: K("frame_upper.tie_plate_r_out", p), 0.2, "eq"), ("r_in", lambda p: K("frame_upper.tie_plate_r_in", p), 0.2, "eq"),
                ("bottom_z", lambda p: K("frame_upper.top_tie_z", p) + D(p), 0.1, "eq")]),
    dict(id="rail", step="8.6", module="frame_upper", make="bought HGR15, cut", inst=per("rail_upper_{x}") + per("rail_lower_{x}"),
         layout=[[f"rail_{x}"] for x in X] + [[f"rail_low_{x}"] for x in X], clear=[[] for _ in range(6)],
         place=[("length", lambda p: K("guide.rail_length", p), 0.5, "eq")]),
    dict(id="drill_ring", step="8.6", module="ring", make="flat 6061-T6 plate, profile-cut, drilled and tapped", inst=["drill_ring"],
         layout=[["ring", "ring_lobe_a", "ring_lobe_b", "ring_lobe_c", "nut_housing_a", "nut_housing_b", "nut_housing_c"]],
         clear=[per("rail_{x}") + per("rail_low_{x}") + per("frame_upper_{x}") + per("carriage_{x}") + ["top_tie_plate"]],
         place=[("r_at_rail_max", lambda p: N("ring.r_max_at_rail", p), 0.0, "le"), ("thickness", lambda p: K("ring.thickness", p), 0.1, "eq")],
         holes=[dict(name="link M8 tapped blind, helical-coil insert", d=lambda p: N("link.ring_hole_drill", p), count=lambda p: K("link.count", p),
                     radius=lambda p: K("link.radius", p)),
                dict(name="jack screw pass hole", d=lambda p: N("ring.screw_pass_hole", p), count=lambda p: 1,
                     zone="nut_housing_{x}", zone_axes="xy", per_x=True),
                dict(name="nut flange 3 x M5 tapped", d=lambda p: N("ring.nut_screw_tap_drill", p), count=lambda p: 3,
                     zone="nut_housing_{x}", zone_axes="xy", per_x=True),
                dict(name="top bracket 2 x M5 clearance per foot", d=lambda p: N("ring.bracket_bolt_hole", p), count=lambda p: 4,
                     zone="top_bracket_{x}", zone_axes="xy", per_x=True, mate="top_bracket_{x}"),
                dict(name="drive support box holes on the lobe", d=lambda p: N("ring.support_box_hole_d", p),
                     count=lambda p: len(nonempty("ring.support_box_holes", p)), zone="ring_lobe_{x}", zone_axes="xy", per_x=True)]),
    dict(id="top_bracket", step="8.6", module="ring_brackets", make="printed CF-PC", inst=per("top_bracket_{x}"), layout=col(["top_bracket_{x}"]),
         clear=col(["rail_{x}", "frame_upper_{x}", "screw_{x}", "anchor_block_{x}", "top_tie_plate", "tie_post_{x}", "top_guide_{x}"]),
         printed="top_bracket.print_orientation",
         place=[("flange_gap", lambda p: 0.0, lambda p: K("fit.model_contact_gap", p), "eq")],
         holes=[dict(name="HGH15CA 4 x M4", d=lambda p: N("guide.block_bolt_hole", p), count=lambda p: 4,
                     pitch=lambda p: N("guide.block_bolt_pattern", p)[0], mate="carriage_{x}"),
                dict(name="ring 2 x M5 heat-set inserts per foot", d=lambda p: N("ring.bracket_insert_hole", p), count=lambda p: 4, mate="drill_ring")]),
    dict(id="bottom_bracket", step="8.6", module="ring_brackets", make="printed CF-PC", inst=per("bottom_bracket_{x}"),
         layout=col(["bottom_bracket_{x}"]),
         clear=col(["coupling_sleeve_{x}", "frame_upper_{x}", "rail_low_{x}", "rail_{x}", "screw_{x}", "camera",
                    "loadcell_seat_{x}", "descent_arm_{x}"]),
         printed="bottom_bracket.print_orientation", motor=True,
         place=[("flange_gap", lambda p: 0.0, lambda p: K("fit.model_contact_gap", p), "eq")],
         holes=[dict(name="HGH15CA 4 x M4 (one block)", d=lambda p: N("guide.block_bolt_hole", p), count=lambda p: 4,
                     pitch=lambda p: N("guide.block_bolt_pattern", p)[0], mate="stab_carriage_{x}"),
                dict(name="stabilizer 4 x M5 heat-set inserts per foot", d=lambda p: N("ring.bracket_insert_hole", p), count=lambda p: 8, mate="stabilizer_ring")]),
    dict(id="stabilizer_ring", step="8.6", module="stabilizer", make="machined 6061 plate", inst=["stabilizer_ring"],
         layout=[["stabilizer_ring"]],
         clear=[per("frame_upper_{x}") + per("rail_{x}") + per("rail_low_{x}") + per("screw_{x}") + per("descent_arm_{x}")],
         place=[("od", lambda p: K("stabilizer.ring_od", p), 0.2, "eq")],
         holes=[dict(name="link D9 clearance", d=lambda p: N("link.stab_hole", p), count=lambda p: K("link.count", p),
                     radius=lambda p: K("link.radius", p)),
                dict(name="bottom bracket 4 x M5 clearance per foot", d=lambda p: N("ring.bracket_bolt_hole", p), count=lambda p: 8,
                     zone="bottom_bracket_{x}", zone_axes="xy", per_x=True, mate="bottom_bracket_{x}")]),
    dict(id="roller_carrier", step="8.6", module="stabilizer", make="machined steel", inst=per("roller_carrier_{x}"),
         layout=col(["roller_carrier_{x}"]), clear=[[], [], []], place=[("stud_r", lambda p: K("stabilizer.stud_r", p), 0.2, "eq")]),
    dict(id="anchor_block", step="8.6", module="lift_stack", make="machined 6061", inst=per("anchor_block_{x}") + per("anchor_cover_{x}"),
         layout=col(["anchor_{x}"]) * 2,
         clear=col(["rail_low_{x}", "rail_{x}", "frame_upper_{x}", "top_bracket_{x}", "descent_arm_{x}"]) * 2,
         place=[("axis_r", lambda p: K("jackscrew.pitch_radius", p), 0.1, "eq")], motor=True),
    dict(id="loadcell_carrier", step="8.6", module="lift_stack", make="machined steel", inst=per("loadcell_carrier_{x}"),
         layout=col(["bracket_anchor_{x}", "loadcell_foot_{x}"]),
         clear=col(["rail_{x}", "rail_low_{x}", "top_bracket_{x}", "descent_arm_{x}"]), place=[]),
    dict(id="loadcell_seat", step="8.6", module="lift_stack", make="machined steel L", inst=per("loadcell_seat_{x}"),
         layout=col(["loadcell_seat_{x}", "loadcell_seat_leg_{x}"]),
         clear=col(["rail_low_{x}", "rail_{x}", "stab_carriage_{x}", "bottom_bracket_{x}", "descent_arm_{x}"]),
         place=[("shelf_bottom_z", lambda p: K("loadcell.seat_shelf_z", p)[0] + D(p), 0.1, "eq")]),
    dict(id="top_guide", step="8.6", module="lift_stack", make="machined 6061", inst=per("top_guide_{x}"),
         layout=col(["guide_{x}", "bracket_guide_{x}", "stop_sleeve_{x}", "home_switch_{x}"]),
         clear=col(["carriage_{x}", "top_bracket_{x}", "rail_{x}"]),
         place=[("bearing_z", lambda p: K("jackscrew.guide_bearing_z", p) + D(p), 0.1, "eq"),
                ("axis_r", lambda p: K("jackscrew.pitch_radius", p), 0.1, "eq")],
         holes=[dict(name="column through-bolts", d=lambda p: N("top_guide.column_bolts", p)[2],
                     count=lambda p: N("top_guide.column_bolts", p)[0], mate="column_{x}")]),
    dict(id="descent_arm", step="8.6", module="lift_stack", make="steel flat weldment (arm, cleat, post), bolted to the column",
         inst=per("descent_arm_{x}"),
         layout=[[qd("descent_arm", x), qd("descent_stop_post", x)] for x in X],
         clear=[[f"rail_{x}", f"rail_low_{x}", f"carriage_{x}", f"stab_carriage_{x}", f"bottom_bracket_{x}", "stabilizer_ring",
                 f"loadcell_seat_{x}", "link_90", "link_210", "link_330"] for x in X],
         place=[("bottom_z", lambda p: K("descent.arm_z", p) + D(p), 0.1, "eq")],
         holes=[dict(name="cleat through-bolts to the column", d=lambda p: N("descent.cleat_bolts", p)[2],
                     count=lambda p: N("descent.cleat_bolts", p)[0], mate="column_{x}")]),
    dict(id="descent_pad", step="8.6", module="lift_stack", make="machined steel", inst=per("descent_pad_{x}"),
         layout=[[qd("descent_stop", x)] for x in X], clear=[[], [], []],
         place=[("face_z", lambda p: K("stop.height_z", p) + K("ring.position_above_tip", p) + D(p), 0.1, "eq")],
         holes=[dict(name="pad bolts to the post", d=lambda p: N("descent.pad_bolts", p)[1], count=lambda p: N("descent.pad_bolts", p)[0],
                     mate="descent_arm_{x}")]),
    dict(id="jackscrew", step="8.6", module="lift_stack", make="bought Tr14x3 bar, ends turned", inst=per("jackscrew_{x}"),
         layout=col(["screw_{x}", "screw_end_{x}"]), clear=col(["rail_{x}", "rail_low_{x}", "frame_upper_{x}"]),
         place=[("bar_length", lambda p: N("jackscrew.bar_length", p), 0.5, "eq"), ("axis_r", lambda p: K("jackscrew.pitch_radius", p), 0.1, "eq")]),
    dict(id="coupling_sleeve", step="8.6", module="lift_stack", make="bent steel sheet", inst=per("coupling_sleeve_{x}"),
         layout=col(["coupling_sleeve_{x}"]), clear=col(["bottom_bracket_{x}"]), motor=True,
         place=[("side", lambda p: K("liftmotor.coupling_sleeve_side", p), 0.2, "eq")]),
    dict(id="liftmotor", step="8.6", module="lift_stack", make="bought NEMA 17 (frame DECLARED, body length open)", inst=per("liftmotor_{x}"),
         layout=None, env=None, clear=[[], [], []], motor=True,
         place=[("face", lambda p: K("liftmotor.body", p), 0.05, "eq"), ("bolt_square", lambda p: K("liftmotor.bolt_pattern", p), 0.05, "eq"),
                ("pilot_d", lambda p: K("liftmotor.pilot", p)[0], 0.05, "eq"), ("shaft_d", lambda p: K("liftmotor.shaft_od", p), 0.02, "eq"),
                ("face_z", lambda p: K("jackscrew.anchor_z", p) + D(p) - K("liftmotor.coupling_length", p), 0.1, "eq")]),
    dict(id="link_rod", step="8.6", module="ring", make="bought M8 rod, cut", inst=["link_rod_90", "link_rod_210", "link_rod_330"],
         layout=[["link_90"], ["link_210"], ["link_330"]], clear=[[], [], []],
         place=[("length", lambda p: K("link.length", p), 0.5, "eq"), ("axis_r", lambda p: K("link.radius", p), 0.2, "eq")]),
]
BY_ID = {r["id"]: r for r in PARTS}
ALL_INST = {i: r["id"] for r in PARTS for i in r["inst"]}
# How the probe measures each W1 datum from the solid (SE FIX 5). A probe that copies params for any of these is out of contract.
DATUMS = {
    "length": "extent of the solid along its long axis (cut length; collet: axial extent)",
    "top_z": "max z of the solid",
    "bottom_z": "min z of the solid",
    "leg": "length of the wedge leg face along its member axis",
    "height": "z extent of the solid",
    "wall": "least web thickness of the gusset, measured on the mid-t section",
    "axis_r": "plan radius of the part axis from the jig axis (bore, screw or tube centroid axis)",
    "flange_thickness": "z thickness of the plinth flange under a bolt pocket",
    "pocket_floor": "z thickness of the plinth floor under the side pocket",
    "cone_length": "axial length of the conical outer face",
    "segment_count": "number of disjoint segments in a section across the slit band",
    "collar_top_z": "max z of the holder collar, wings included (z_S)",
    "receiver_gap": "least radial gap between the holder and the receiver bore at the start pose",
    "seat_overlap": "radial overlap of the washer past the receiver seat edge (0 or less = no overhang)",
    "holder_contact": "collet: common solid with the holder at the start pose: volume, z extent, max radial depth on radial lines at the segment centres, holder bottom minus the stand floor top (W12)",
    "foot_bottom_z": "min z of the foot plate",
    "r_out": "outer radius of the plate", "r_in": "inner radius of the plate",
    "r_at_rail_max": "max plan radius of the ring at the rail azimuths",
    "thickness": "z thickness of the plate",
    "flange_gap": "gap between the bracket flange and the carriage top face",
    "od": "outer diameter of the plate", "stud_r": "plan radius of the roller stud axis",
    "shelf_bottom_z": "min z of the seat shelf",
    "bearing_z": "z of the bearing bore mid-plane",
    "bar_length": "axial extent of the screw bar",
    "side": "outer side of the square sleeve section",
    "face_z": "z of the contact face (pad: top face; motor: mounting face)",
    "face": "side of the motor faceplate square", "bolt_square": "side of the square through the four M3 hole axes",
    "pilot_d": "diameter of the pilot boss", "shaft_d": "diameter of the shaft",
}
# Mass basis: W items rebuilt at 8.6 and their record value (step8.2_engineer_w_restatement.md section 1, kg)
W_ITEMS = {"drill_ring": ("ring.mass", None), "stabilizer_ring": (None, 2.85), "roller_carrier": (None, 0.354),
           "top_bracket": (None, 0.447), "bottom_bracket": (None, 6.595)}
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
    "stand.bolt_clear": "8.5", "base.foot_gusset_wall": "8.5", "base.foot_gusset_sleeve": "8.5", "loadcell.lamp_hole_d": "8.5",
    "loadcell.cable_entry": "8.5",  # 8.5 production pass (Designer gate FIX 2)
    "descent.cleat_bolts": "8.6", "descent.cleat_moment": "8.6", "descent.pad_bolts": "8.6", "descent.shim_set": "8.6",
    "ring.material_grade": "8.6", "ring.screw_pass_hole": "8.6", "ring.support_box_holes": "8.6", "ring.support_box_hole_d": "8.6",
    "top_guide.column_bolts": "8.6", "frame_upper.weld_sequence": "8.6", "guide.rail_seat_straightness": "8.6",
    "top_bracket.washer_plate": "8.6", "bottom_bracket.washer_plate": "8.6", "ring.bracket_insert_hole": "8.6",
}
# Fixed (Quinn) solids near each motor that stay in the build; W11 reads their distance to the keep-out as well
KEEPOUT_FIXED = ("loadcell_{x}", "stab_carriage_{x}", "rail_low_{x}", "rail_{x}", "frame_upper_{x}", "camera", "link_90", "link_210", "link_330")
RATINGS_DUE = {  # rating id: (load key, step, closes)
    "stand_path_n5": ("stop.rated_load", "8.5", "R2-13, G-1, T-030, T-038"),
    "node_wedge_n5": ("stop.rated_load", "8.5", "R2-13, G-1"),
    "core_axial_n5": ("stop.rated_load", "8.5", "G-2, N5"),
    "descent_pad_post_arm": ("stop.rated_load", "8.6", "R2-10, R2-16a, R2-16d"),
    "descent_cleat_joint": ("descent.cleat_moment", "8.6", "R2-16a, I-7"),
    "column_foot": ("icd.column_foot_moment", "8.6", "R2-16g, T-001"),
    "top_guide_stall_up": ("liftload.f_stall_up", "8.6", "G-7, R2-1"),
    "bottom_bracket_one_block": ("stabilizer.lateral_tip_load", "8.6", "G-3, N18"),
}
RATING_NOT_ASSUMED = ("column_foot",)  # the load leaf must be written back (one-pad foot moment) before the rating counts


def rail_holes(p, length_key):
    """HGR15 bolt count on a cut run: holes at end distance E, pitch P: floor((L - 2E) / P) + 1."""
    L, pitch, e = K(length_key, p), N("guide.rail_bolt_pitch", p), N("guide.rail_bolt_end", p)
    return int(math.floor((L - 2 * e) / pitch + 1e-9)) + 1


def keepout_ids(x):
    """Ids W11 reads against motor_keepout_<x>: every built instance except the motor itself and its coupling sleeve, plus the fixed solids.
    The sleeve seats on the face plane above the zone; W3 holds its lower face to Quinn's 1087.99."""
    return [i for i in ALL_INST if i not in (f"liftmotor_{x}", f"coupling_sleeve_{x}")] + [t.format(x=x) for t in KEEPOUT_FIXED]


# ------------------------------------------------------------------ artifact access
@functools.lru_cache(maxsize=None)
def quinn(pose="start"):
    d = json.loads(H.require(QUINN / f"solids_{pose}.json").read_text(encoding="utf-8"))
    return {s["id"]: s for s in d["solids"]}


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
        if dname not in datums:
            e.append(f"{name}: ABSENT FEATURE datum {dname}")
            continue
        want, got = fn(p), datums[dname]
        t = tol(p) if callable(tol) else tol
        if (kind == "eq" and abs(got - want) > t) or (kind == "le" and got > want + t) or (kind == "ge" and got < want - t):
            e.append(f"{name}: datum {dname} {got} against {kind} {want} (tol {t})")
    return e


def zone_filter(holes, zone, grow=ZONE_GROW, axes="xyz"):
    """Holes whose centre lies in the zone grown by `grow` (SE FIX 1). `zone` is a world bbox list, or a Quinn solid record: a solid with a
    col_box is tested in its own column frame (s, t from col_box, z from bbox; x, y of `axes` mean s, t), so a rotated column's box does not take
    in the far wall (Topologist 8.6 section 4, T-069)."""
    cb = zone.get("col_box") if isinstance(zone, dict) else None
    bb = zone["bbox"] if isinstance(zone, dict) else zone
    if not cb:
        ks = ["xyz".index(a) for a in axes]
        return [h for h in holes if all(bb[k] - grow <= h["c"][k] <= bb[k + 3] + grow for k in ks)]
    th = math.radians(cb["theta"])
    s0, s1 = sorted(cb["s"])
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
        r = row["place"]
        if pid == "rail":
            r = [("length", (lambda p: K("guide.rail_length", p)) if "upper" in i else (lambda p: K("guide.rail_length_low", p)), 0.5, "eq")]
        errs += place_errors(f"part {pid}/{i}{motor_note(row)}", e.get("datums", {}), r, p)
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
@pytest.mark.parametrize("pid", [r["id"] for r in PARTS if r.get("layout") or r.get("env")])
def test_W3_envelope_within_layout(pid):
    row, p = BY_ID[pid], _load_layered()
    ents = part_entries(row)
    q = quinn("start")
    errs = []
    for k, (i, e) in enumerate(ents.items()):
        if row.get("layout"):
            env = union_bbox([q[s]["bbox"] for s in row["layout"][k]])
        elif row["env"] == "box_xy":
            x0, x1, y0, y1 = K("loadcell.box_xy", p)
            z0 = K("base.plywood", p)[2]
            env = [x0, y0, z0, x1, y1, z0 + max(K("loadcell.box", p))]
        else:
            r, z0, z1 = row["env"](p)
            env = [-r, -r, z0, r, r, z1]
        errs += envelope_errors(f"part {pid}/{i}{motor_note(row)}", e["bbox"], env)
    fail_first(errs)


# ------------------------------------------------------------------ W4 hole callouts against the mating part, grouped by zone
HOLE_CASES = [(r["id"], k) for r in PARTS for k, _ in enumerate(r.get("holes", []))]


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
            if zone:
                holes = zone_filter(holes, q[zone], axes=spec.get("zone_axes", "xyz"))
            d = spec["d"](p)
            pitch = spec.get("pitch")
            pitch = pitch(p) if callable(pitch) else pitch
            rad = spec.get("radius")
            rad = rad(p) if callable(rad) else rad
            x = label[-1] if label else (suffix(i) if len(row["inst"]) > 1 else None)
            pts = K(tfill(spec["points"], x), p) if spec.get("points") else None
            errs += pattern_errors(name, holes, d, spec["count"](p), pitch, rad, pts)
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
    fail_first(errs)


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
        for spec in r.get("holes", []):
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
    for s in ("top_bracket_a", "bottom_bracket_a", "node_bracket_acute_a", "node_bracket_obtuse_a", "foot_gusset_l_a"):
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
def test_control_keepout_ids_exclude_the_seated_sleeve():
    ids = keepout_ids("a")
    assert "coupling_sleeve_a" not in ids and "liftmotor_a" not in ids
    assert "bottom_bracket_a" in ids and "loadcell_a" in ids and "coupling_sleeve_b" in ids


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
    assert rail_holes(p2, "guide.rail_length") == 12      # (701.4 - 40) / 60 = 11.02 -> 12
    assert rail_holes(p2, "guide.rail_length_low") == 13  # (762.8 - 40) / 60 = 12.05 -> 13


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
    ring_top = inst["drill_ring"]["bbox"][5] + 130.0                       # top_stop pose offset (Quinn solids_top_stop, MEASURED)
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


def head_overlap_errors(iid, e, tol=0.1):
    seats = set(e.get("seats", []))
    return [f"{iid}|{o}: {max(v.values()):.1f} mm3 at {max(v, key=v.get)}" for o, v in e.get("overlap_mm3", {}).items()
            if o not in seats and max(v.values()) > tol]


HEAD_GROUPS = ("head_cleat", "nut_cleat", "head_topguide", "head_seat", "head_gusset", "nut_gusset", "head_gflange", "head_tie", "head_pad",
               "head_topbracket", "head_botbracket", "head_ringbracket", "head_stabbracket", "head_nutscrew", "nut_rollerstud", "nut_linktop",
               "nut_linkbot", "head_stand")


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


@H.label("invariant", 4)
def test_control_head_overlap_planted_clash_fires():
    e = {"seats": ["descent_pad_a"], "overlap_mm3": {"descent_pad_a": {"start": 300.0}}}
    assert head_overlap_errors("h", e) == []
    assert head_overlap_errors("h", dict(e, overlap_mm3={"descent_pad_a": {"start": 300.0}, "drill_ring": {"capture_end": 471.2}}))


@H.label("discriminator", 8)
def test_M9_stabilizer_to_camera_declared_face_mount():
    """Quinn's camera hangs on the stabilizer underside: a declared face contact (camera top = stabilizer bottom), no volume."""
    inst, q = _probe_inst(), quinn("start")
    sb, cb = inst["stabilizer_ring"]["bbox"], q["camera"]["bbox"]
    assert abs(cb[5] - sb[2]) <= 0.05, f"camera top {cb[5]:.2f} against stabilizer bottom {sb[2]:.2f}"
    row = _md(inst, "stabilizer_ring", "camera")
    assert min(row.values()) >= 0.0
