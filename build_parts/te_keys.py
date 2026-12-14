"""Step 12.6.2 te_ key registries for tests/test_topend.py (TE-P6, TE-P7).

DERIVED  {key: fn(params)}: every te_ leaf tagged DERIVED recomputes from other params leaves (tolerance 1e-3, TE-P6).
SOURCES  {key: (path, field, decimals)}: te_ leaves equal to a value in a signed source file (path from the repo root, field path into the
         JSON or YAML, compared to `decimals` places, TE-P7). Two rows carry no file: te_rod.af (human ruling 2026-12-10, DN 32 (e)) and
         te_sun.seat_* (PSRU source STEP, MEASURED at 12.6.3).
Frame z_F: 0 at the back cap aft face, +Z aft (up). Bevel geometry: straight bevel 16/96, Gleason proportions, all cones through the pitch apex (LO 1).
"""
import math

from build_parts.common import get as g

R6 = "research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json"
VAL = "research/quinn/cr_scratch/step12.1a_values.yaml"
PG = "research/quinn/cr_scratch/step12.1a_intake/psru_gears.json"
LINK = "parts_cache/step8/link_socket.json"
PROP = "docs/sketches/proposed_params.yaml"
PSRU_STEP = "Double Planetary - Helical Gear Remix.step"
SEAT = "research/quinn/cr_scratch/step12.6.3_psru/sun_seat_probe.json"
PG_OUT_SUN_Z0 = -0.765            # PG "out sun 20" z[0], STEP frame (MEASURED, psru_gears.json)


def _rad(d):
    return math.radians(d)


def a_g(p):
    """Gleason gear addendum: m (0.54 + 0.46 / m_v), m_v = Z_g cos(delta_p) / (Z_p cos(delta_g))."""
    zg, zp = g(p, "te_bevel.z_gear"), g(p, "te_bevel.z_pinion")
    dp = math.atan(zp / zg)
    mv = zg * math.cos(dp) / (zp * math.cos(math.pi / 2 - dp))
    return g(p, "te_bevel.m") * (0.54 + 0.46 / mv)


def root_web(p, side):
    """Least distance from the race V apex to the bevel root cone (root cone through the pitch apex, heel root = heel pitch point
    moved the gear dedendum along the back-cone normal into the gear body). The V flanks run away from the root cone on both sides
    of the apex, so the apex point carries the least web (TE-G10 reads the same segments)."""
    dg = _rad(g(p, "te_bevel.delta_g"))
    rp = g(p, "te_bevel.pitch_d") / 2.0
    ded = g(p, "te_bevel.dedendum_g")
    if side == "drill":
        apex = (0.0, g(p, "te_bevel.apex_z_drill"))
        heel = (rp, g(p, "te_bevel.heel_pitch_z_drill"))
        n = (-math.cos(dg), math.sin(dg))          # teeth down: body above (+Z)
        pt = (g(p, "te_race.apex_r"), g(p, "te_race.lower_apex_z"))
    else:
        apex = (0.0, g(p, "te_bevel.apex_z_iris"))
        heel = (rp, g(p, "te_bevel.heel_pitch_z_iris"))
        n = (-math.cos(dg), -math.sin(dg))         # teeth up: body below (-Z)
        pt = (g(p, "te_race.apex_r"), g(p, "te_race.upper_apex_z"))
    root = (heel[0] + ded * n[0], heel[1] + ded * n[1])
    vx, vy = root[0] - apex[0], root[1] - apex[1]
    return abs((pt[0] - apex[0]) * vy - (pt[1] - apex[1]) * vx) / math.hypot(vx, vy)


DERIVED = {
    # bevel 16/96 (LR6 section 2, LO 1)
    "te_bevel.pitch_d": lambda p: g(p, "te_bevel.m") * g(p, "te_bevel.z_gear"),
    "te_bevel.delta_p": lambda p: math.degrees(math.atan(g(p, "te_bevel.z_pinion") / g(p, "te_bevel.z_gear"))),
    "te_bevel.delta_g": lambda p: g(p, "te_bevel.sigma") - math.degrees(math.atan(g(p, "te_bevel.z_pinion") / g(p, "te_bevel.z_gear"))),
    "te_bevel.cone_distance": lambda p: g(p, "te_bevel.pitch_d") / 2.0 / math.sin(_rad(g(p, "te_bevel.delta_g"))),
    "te_bevel.zv_p": lambda p: g(p, "te_bevel.z_pinion") / math.cos(_rad(g(p, "te_bevel.delta_p"))),
    "te_bevel.zv_g": lambda p: g(p, "te_bevel.z_gear") / math.cos(_rad(g(p, "te_bevel.delta_g"))),
    "te_bevel.a_g": a_g,
    "te_bevel.a_p": lambda p: 2.0 * g(p, "te_bevel.m") - g(p, "te_bevel.a_g"),
    "te_bevel.h": lambda p: 2.188 * g(p, "te_bevel.m") + 0.05,
    "te_bevel.dedendum_g": lambda p: g(p, "te_bevel.h") - g(p, "te_bevel.a_g"),
    "te_bevel.od": lambda p: g(p, "te_bevel.pitch_d") + 2.0 * g(p, "te_bevel.a_g") * math.cos(_rad(g(p, "te_bevel.delta_g"))),
    "te_bevel.heel_pitch_z_drill": lambda p: g(p, "te_flange.z_top") - g(p, "te_bevel.heel_back"),
    "te_bevel.heel_pitch_z_iris": lambda p: g(p, "te_bevel.iris_underside_z") + g(p, "te_bevel.heel_back"),
    "te_bevel.apex_z_drill": lambda p: g(p, "te_bevel.heel_pitch_z_drill") - g(p, "te_bevel.pitch_d") / 2.0 * math.tan(_rad(g(p, "te_bevel.delta_p"))),
    "te_bevel.apex_z_iris": lambda p: g(p, "te_bevel.heel_pitch_z_iris") + g(p, "te_bevel.pitch_d") / 2.0 * math.tan(_rad(g(p, "te_bevel.delta_p"))),
    "te_bevel.face_apex_z_drill": lambda p: g(p, "te_bevel.apex_z_drill"),
    "te_bevel.face_apex_z_iris": lambda p: g(p, "te_bevel.apex_z_iris"),
    "te_bevel.iris_flange_hex_af": lambda p: g(p, "te_rod.af"),
    "te_flange.z_top": lambda p: g(p, "te_flange.z_mount") + g(p, "te_flange.t"),
    # race (LR2 1)
    "te_race.pitch_d": lambda p: 2.0 * g(p, "te_race.apex_r"),
    "te_race.lower_apex_z": lambda p: g(p, "te_flange.z_top") - g(p, "te_race.lower_depth"),
    "te_race.centre_z": lambda p: g(p, "te_race.lower_apex_z") + g(p, "te_race.ball_d") / 2.0 * math.sqrt(2.0),
    "te_race.upper_apex_z": lambda p: g(p, "te_race.centre_z") + g(p, "te_race.ball_d") / 2.0 * math.sqrt(2.0),
    "te_race.upper_depth": lambda p: g(p, "te_race.upper_apex_z") - g(p, "te_bevel.iris_underside_z"),
    "te_race.face_gap": lambda p: g(p, "te_bevel.iris_underside_z") - g(p, "te_flange.z_top"),
    "te_race.web_min": lambda p: [root_web(p, "drill"), root_web(p, "iris")],
    # pinion stub shaft (BC)
    "te_pinion.shaft_l": lambda p: g(p, "te_pinion.shaft_r")[1] - g(p, "te_pinion.shaft_r")[0],
    # back cap (LR2 F1)
    "te_backcap.bolt_pcd": lambda p: sum(g(p, "te_backcap.upper_wall_r")),
    # PSRU (LO 3, LR2 F4)
    "te_psru.m_n": lambda p: g(p, "te_psru.m_t") * math.cos(_rad(g(p, "te_psru.beta"))),
    "te_psru.centre_in": lambda p: g(p, "te_psru.m_t") * (g(p, "te_psru.z_sun_in") + g(p, "te_psru.z_planet_in")) / 2.0,
    "te_psru.centre_out": lambda p: g(p, "te_psru.m_t") * (g(p, "te_psru.z_sun_out") + g(p, "te_psru.z_planet_out")) / 2.0,
    "te_psru.pin_out_hole_depth": lambda p: g(p, "te_psru.pin_out_l") - (g(p, "te_psru.pin_out_top_z") - g(p, "te_psru.spider_out_z")[1]),
    "te_psru.pin_in_hole_depth": lambda p: g(p, "te_psru.pin_in_l") - (g(p, "te_psru.spider_in_z")[0] - g(p, "te_psru.pin_in_bottom_z")),
    # sun shaft socket and rod (LO 6, R15, BC, DN 32 (e))
    "te_sun.socket_af": lambda p: g(p, "te_rod.af"),
    "te_sun.socket_floor": lambda p: g(p, "te_rod.top_z") - g(p, "te_rod.length") - g(p, "te_sun.floor_gap"),
    "te_sun.engagement": lambda p: g(p, "te_sun.socket_top_z") - (g(p, "te_rod.top_z") - g(p, "te_rod.length")),
    "te_rod.corner_d": lambda p: g(p, "te_rod.af") / math.cos(_rad(30.0)),
    # 12.6.3 key merge (lane proposals)
    "te_bevel.seam_theta": lambda p: 180.0 / g(p, "te_bevel.z_gear") + 4 * 360.0 / g(p, "te_bevel.z_gear"),
    "te_backcap.bolt_hole_z_bottom": lambda p: g(p, "te_backcap.nut_z") - g(p, "te_backcap.nut_pocket")[1] - 4.0,
    "te_backcap.nut_pocket_r_in": lambda p: g(p, "te_backcap.bolt_pcd") / 2.0 - g(p, "te_backcap.nut_pocket")[0] / math.sqrt(3.0),
    "te_psru.step_to_zF": lambda p: g(p, "te_sun.hub_bottom_z") - PG_OUT_SUN_Z0,
    "te_box.mount_split_z": lambda p: ((g(p, "te_bevel.apex_z_drill") + g(p, "te_box.n23_sq") / 2.0) + (g(p, "te_bevel.apex_z_iris") - g(p, "te_box.n17_sq") / 2.0)) / 2.0,
    # key merge 5: pinion hub and the C2-1 stub flat / D bore
    "te_pinion.hub_z": lambda p: [2.0 * g(p, "te_pinion.cross_pin_r") - (g(p, "te_pinion.shaft_r")[0] + g(p, "te_pinion.section")[0]),
                                  g(p, "te_pinion.shaft_r")[0] + g(p, "te_pinion.section")[0]],
    "te_pinion.shaft_flat_depth": lambda p: g(p, "te_pinion.shaft_d") / 12.0,
    "te_pinion.shaft_flat_r": lambda p: [g(p, "te_pinion.shaft_r")[0], g(p, "te_pinion.hub_z")[0]],
    "te_pinion.shaft_flat_l": lambda p: g(p, "te_pinion.shaft_flat_r")[1] - g(p, "te_pinion.shaft_flat_r")[0],
    "te_pinion.bore_across_flat": lambda p: g(p, "te_pinion.bore_d") - g(p, "te_pinion.shaft_flat_depth"),
    # 12.7 lane 10: D8 hardened iris stubs (Quinn ruling 2026-12-13)
    "te_pinion.shaft_flat_depth_iris": lambda p: g(p, "te_pinion.shaft_d_iris") / 12.0,
    "te_pinion.bore_across_flat_iris": lambda p: g(p, "te_pinion.bore_d_iris") - g(p, "te_pinion.shaft_flat_depth_iris"),
    "te_box.bushing_r_iris": lambda p: [g(p, "te_box.bushing_tube")[0] + g(p, "te_box.bushing_l_iris") / 2.0,
                                        g(p, "te_box.bushing_tube")[1] - g(p, "te_box.bushing_l_iris") / 2.0],
    "te_box.coupling_r_iris": lambda p: [g(p, "te_box.coupling_r")[0], g(p, "te_box.coupling_r")[0] + g(p, "te_box.coupling_l_iris")],
    # key merge 6: carrier nut pocket radial band (lane C3)
    "te_psru.carrier_nut_pocket_r": lambda p: [g(p, "te_psru.post_r") - g(p, "te_fast.m5_nut")[0] / math.sqrt(3.0),
                                               g(p, "te_psru.post_r") + g(p, "te_psru.post_d") / 2.0 + g(p, "te_psru.tool_overrun")],
    # join (HO, SE 3)
    "te_join.ring_top_zF": lambda p: g(p, "te_join.ring_underside_zF") + g(p, "ring.thickness"),
    "te_join.min_gap_moving": lambda p: g(p, "te_join.link_socket_r_in") - g(p, "te_backcap.od") / 2.0,
}

SOURCES = {
    "te_bevel.m": (R6, "REC_i6.m", 2),
    "te_bevel.z_gear": (R6, "REC_i6.Zg", 0),
    "te_bevel.z_pinion": (R6, "REC_i6.Zp", 0),
    "te_bevel.alpha": (R6, "REC_i6.alpha", 1),
    "te_bevel.face": (R6, "REC_i6.b", 1),
    "te_bevel.pitch_d": (R6, "REC_i6.dg", 2),
    "te_bevel.delta_g": (R6, "REC_i6.Gamma", 3),
    "te_bevel.delta_p": (R6, "REC_i6.gamma", 3),
    "te_bevel.cone_distance": (R6, "REC_i6.R", 3),
    "te_bevel.zv_p": (R6, "REC_i6.zv_p", 3),
    "te_bevel.zv_g": (R6, "REC_i6.zv_g", 3),
    "te_bevel.a_g": (R6, "REC_i6.aG", 3),
    "te_bevel.a_p": (R6, "REC_i6.aP", 3),
    "te_bevel.h": (R6, "REC_i6.h", 3),
    "te_bevel.dedendum_g": (R6, "REC_i6.bG", 3),
    "te_bevel.od": (R6, "REC_i6.od_g", 3),
    "te_bevel.heel_pitch_z_drill": (R6, "stack_REC.drill_heel_pitch[1]", 2),
    "te_bevel.heel_pitch_z_iris": (R6, "stack_REC.iris_heel_pitch[1]", 2),
    "te_bevel.apex_z_drill": (R6, "stack_REC.drill_apex", 2),
    "te_bevel.apex_z_iris": (R6, "stack_REC.iris_apex", 2),
    "te_bevel.iris_underside_z": (R6, "stack_REC.race.iris_underside", 2),
    "te_flange.z_top": (R6, "stack_REC.drill_back_face", 2),
    "te_race.apex_r": (R6, "stack_REC.race.r_pc", 2),
    "te_race.pitch_d": (R6, "stack_REC.race.d_pc", 2),
    "te_race.n_balls": (R6, "stack_REC.race.n", 0),
    "te_race.lower_apex_z": (R6, "stack_REC.race.V_apex_z", 2),
    "te_race.centre_z": (R6, "stack_REC.race.ball_centre_z", 2),
    "te_race.face_gap": (R6, "stack_REC.race.face_gap", 2),
    "te_race.ball_d": (VAL, "race.ball_d.v", 2),
    "te_race.groove_angle": (VAL, "race.V_included.v", 1),
    "te_pinion.z": (R6, "REC_i6.Zp", 0),
    "te_pinion.azimuths_drill": (VAL, "motors_layout.pinion_azimuths.v", 1),
    "te_pinion.azimuths_iris": (VAL, "motors_layout.pinion_azimuths.v", 1),
    "te_pinion.bore_d": (PROP, "pinion.stub_shaft_d.value", 1),
    "te_pinion.shaft_d": (PROP, "pinion.stub_shaft_d.value", 1),
    "te_pinion.hub_d": (PROP, "pinion.hub_d.value", 1),
    "te_box.pad_r_out": (VAL, "motors_layout.support_A.v.lobe_ro", 2),
    "te_box.coupling_r": (VAL, "motors_layout.support_A.v.cpl", 2),
    "te_box.n23_body": (VAL, "motors_layout.nema23.v.L", 1),
    "te_box.n23_sq": (VAL, "motors_layout.nema23.v.sq", 1),
    "te_box.n17_body": (VAL, "motors_layout.nema17.v.L", 1),
    "te_box.n17_sq": (VAL, "motors_layout.nema17.v.sq", 1),
    "te_box.bushing_id": (PROP, "pinion.stub_shaft_d.value", 1),
    "te_box.bushing_od": (PROP, "pinion.bushing_od.value", 1),
    "te_box.bushing_l": (PROP, "pinion.bushing_length.value", 1),
    "te_box.bushing_r": (PROP, "pinion.bushing_r.value", 2),
    "te_backcap.length": (VAL, "cap.len.v", 1),
    "te_backcap.od": (VAL, "cap.od.v", 1),
    "te_psru.beta": (VAL, "psru.beta.v", 1),
    "te_psru.n_in": (VAL, "psru.in_stage.v.np", 0),
    "te_psru.n_out": (VAL, "psru.out_stage.v.np", 0),
    "te_psru.z_sun_in": (PG, "in sun 60.teeth", 0),
    "te_psru.z_planet_in": (PG, "in planet 20 (a).teeth", 0),
    "te_psru.z_ring_in": (PG, "in ring 100.teeth", 0),
    "te_psru.z_sun_out": (PG, "out sun 20.teeth", 0),
    "te_psru.z_planet_out": (PG, "out planet 40 (a).teeth", 0),
    "te_psru.z_ring_out": (PG, "out ring 100.teeth", 0),
    "te_psru.centre_in": (PG, "in planet 20 (a).center[1]", 3),
    "te_rod.af": ("DN 32 (e)", None, None),
    "te_rod.top_z": (VAL, "rod.top_zF.v", 2),
    "te_rod.cross_pin_d": (VAL, "rod.cross_pin_d.v", 1),
    "te_sun.seat_angle": (PSRU_STEP, "seat.seat_angle_included_deg (probe " + SEAT + ")", 2),
    "te_sun.seat_d": (PSRU_STEP, "seat.seat_d (probe " + SEAT + ")", 2),
    "te_sun.seat_z": (PSRU_STEP, "seat.seat_z_F (probe " + SEAT + ")", 2),
    "te_join.ring_underside_zF": (VAL, "motors_layout.ring_zF.v.A[0]", 2),
    "te_join.link_socket_r_in": (LINK, "instances[0].bbox[1]", 2),
}
