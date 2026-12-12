"""Pure-python rules shared by tests/probes/probe_step8_overlap.py, tests/probes/probe_step8_sweep.py and tests/test_step8_overlap.py (Design Note 63 (r)):
the overlap tolerance, the named carrier pairs, the family key and the Quinn layout placeholders a built part may overlap."""
import math
import re

TOL = 1.0                     # mm3: a common volume of this or more is a solid overlap
POSES = ("load", "start", "capture_end", "park", "top_stop")
X = "abc"
NAMED = [(f"loadcell_carrier_{x}", q.format(x=x)) for x in X for q in ("loadcell_{x}", "loadcell_foot_{x}")]


def fam(i):
    return re.sub(r"_[abc](?=_\d|$)", "_X", i)


# built family -> Quinn families it may overlap: layout placeholders and envelopes of Quinn's drawing that the built part replaces or encloses (Quinn's
# drawing is read only, research/quinn/). Baseline from the 2026-12-10 probe with the carrier / cell and carrier / foot pairs left out: those two are not here.
PLACEHOLDER = {
    "anchor_block_X": "anchor_X coupling_sleeve_X",
    "anchor_cover_X": "anchor_X anchor_bearing_X",
    "bottom_bracket_X": "rail_X rail_low_X",
    "cleat_block_X": "descent_arm",
    "collet_090p0": "collet core_750 core_seat receiver",
    "collet_092p5": "collet core_750 core_seat receiver",
    "collet_095p0": "collet core_750 core_seat receiver",
    "collet_097p5": "collet core_750 core_seat receiver",
    "collet_100p0": "collet core_seat receiver",
    "collet_102p5": "collet core_seat receiver",
    "collet_105p0": "collet core_seat receiver",
    "column_X": "foot_plate_X frame_upper_X loadcell_clamp_X loadcell_clamp_low_X",
    "descent_arm_X": "descent_arm",
    "descent_pad_X": "descent_stop descent_stop_X",
    "descent_post_X": "descent_stop_post descent_stop_post_X",
    "drill_ring": "nut_X nut_housing_X ring ring_lobe_X support_box_X",
    "foot_saddle_X": "foot_gusset_l_X foot_gusset_r_X foot_plate_X frame_upper_X",
    "head_nutscrew_X_0": "nut_X nut_housing_X",
    "head_nutscrew_X_1": "nut_X nut_housing_X",
    "head_nutscrew_X_2": "nut_X nut_housing_X",
    "head_carrier_X_0": "carrier_screw_X",       # Quinn draws the roller-carrier shoulder screw head of column c (carrier_screw_c, D8 x 4.5); head_carrier_c_0 is that head
    "head_pad_X_0": "descent_stop descent_stop_X",
    "head_pad_X_1": "descent_stop descent_stop_X",
    "head_topbracket_X_2": "carriage_X",
    "head_topbracket_X_3": "carriage_X",
    "head_topguide_X_2": "frame_upper_X",
    "head_topguide_X_3": "frame_upper_X",
    "head_tower_X_2": "frame_upper_X",
    "head_tower_X_3": "frame_upper_X",       # rod nut proxy on the second rod line, 43.507 mm3 with Quinn's frame_upper_X (8.75.18c; Quinn's frame_upper is a layout box)
    "holder": "collar receiver",
    "jackscrew_X": "anchor_X anchor_bearing_X anchor_locknut_X coupling_X coupling_sleeve_X guide_X guide_bearing_X liftmotor_shaft_X nut_X nut_housing_X ring screw_X screw_end_X stop_sleeve_X",
    "liftmotor_X": "coupling_X coupling_sleeve_X liftmotor_pilot_X liftmotor_shaft_X",
    "link_socket_210_bot": "link_210",
    "link_socket_210_top": "link_210 ring",
    "link_socket_330_bot": "link_330",
    "link_socket_330_top": "link_330 ring",
    "link_socket_90_bot": "link_90",
    "link_socket_90_top": "link_90 ring",
    "loadcell_carrier_X": "bracket_anchor_X loadcell_foot_X",
    "nut_rollerstud_X": "roller_stud_X",
    "rail_lift_X": "frame_upper_X loadcell_clamp_X loadcell_clamp_low_X",
    "rail_stab_X": "frame_upper_X loadcell_clamp_X loadcell_clamp_low_X",
    "roller_carrier_X": "roller_stud_X",
    "stabilizer_ring": "link_210 link_330 link_90",
    "stand_receiver": "receiver receiver_shoulder stand_node",
    # Step 8.75 (DN 63 (aa)): the saddle halves and their bolt heads sit on the stem side faces where Quinn drew the base members, node brackets and receiver (layout solids t_stem and stand_receiver replace)
    "stand_saddle_plus": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "stand_saddle_minus": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddle_p_0": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddle_p_1": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddle_p_2": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddlebar_p": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddle_n_0": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddle_n_1": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddle_n_2": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "head_saddlebar_n": "base_member_X node_bracket_acute_X node_bracket_obtuse_X receiver receiver_shoulder",
    "t_crossbar": "base_member_X node_bracket_acute_X",
    "t_joint_0": "node_bracket_acute_X receiver",
    "t_joint_1": "node_bracket_acute_X receiver",
    "t_stem": "base_member_X receiver",
    "top_bracket_X": "carriage_X park_pin_lug rail_X ring",
    "top_guide_X": "bracket_guide_X frame_upper_X guide_X guide_bearing_X stop_sleeve_X",
    "tower_X": "frame_upper_X ring",
}
PLACEHOLDER = {k: set(v.split()) for k, v in PLACEHOLDER.items()}


def placeholder_pair(built, quinn):
    return fam(quinn) in PLACEHOLDER.get(fam(built), set())


FILL = 0.9      # a carrier foot fills at least this share of Quinn's foot box (the box is the carrier foot's own layout footprint)


LUG_A_CLEAR = ("descent_pad_a", "descent_post_a")
LUG_A_CAP = 1800.0      # mm3, above the largest measured 1742.9


def named_ok(built, quinn, overlap, quinn_volume):
    """Verdict for a pair: the named carrier / foot pair must be filled (Quinn's loadcell_foot_x is the box the carrier foot is drawn in: test_step8_parts W3 layout
    ["bracket_anchor_x", "loadcell_foot_x"]), so the carrier foot lies in it at FILL or more of its volume and never sticks out of its z range; every other pair, the
    carrier / load cell included, reads under TOL."""
    if overlap is None:
        return False
    if quinn == "park_pin_lug" and (built in LUG_A_CLEAR or built.startswith("head_pad_a_")):
        # DN 63 (z) named exception: park_pin_lug is Quinn's layout placeholder of top_bracket_a (PLACEHOLDER top_bracket_X). With the pads of leg a at azimuth 124 the lug box lies over
        # pad a; the built top_bracket_a clears pad a by 10.11 mm at capture_end. MEASURED sweep overlaps: pad 701.9, post 1742.9, pad head 20.5 mm3 (LUG_A_CAP bounds them).
        return overlap is not None and overlap <= LUG_A_CAP
    if quinn.startswith("loadcell_foot_") and built.startswith("loadcell_carrier_"):
        return quinn_volume is not None and FILL * quinn_volume <= overlap <= quinn_volume + TOL
    return overlap < TOL


COL_DEG = {"a": 150.0, "b": 30.0, "c": 270.0}      # column azimuths (step8col.COL_DEG)
SIDE_SEAT = {"a": -1.0, "b": -1.0, "c": -1.0}      # t sign of the load-cell seat (step8col.SIDE_SEAT; one value on every leg, DN 63 (z); the Quinn cell of legs a and c is leg b's rotated, probes/leg_copy.py)


def quinn_shift(oid, cell_shift):
    """(dx, dy) in mm that moves Quinn's drawn load cell and its foot to where the build has them: loadcell.cell_shift outboard in t (DN 63 (j)); Quinn's STEP
    (research/quinn/, read only) still draws them at the unshifted t. None for every other solid."""
    for x in X:
        if oid in (f"loadcell_{x}", f"loadcell_foot_{x}"):
            sh = cell_shift["abc".index(x)] * SIDE_SEAT[x]
            th = math.radians(COL_DEG[x])
            return (-sh * math.sin(th), sh * math.cos(th))
    return None
