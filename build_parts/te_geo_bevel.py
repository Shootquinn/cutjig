"""Step 12.6.3 bevel and race lane (The Loftsman). Pure python, no FreeCAD.

bevel(p, set) for set in ("drill", "iris") and race(p) return the dicts tests/test_topend.py s3 reads (TE-G1 to TE-G5, TE-G8, TE-G10);
write_samples() writes results/topend/geometry_samples_bevel.json (top-level "sentinel", "bevel"; bevel-member entries under "members", TE-B15).
Definition: research/quinn/cr_scratch/step12.6.3_loftsman_geometry_bevel.md. Frame z_F, +Z aft (up); (r, z) is the axial half-section.

Straight bevel 16/96, Sigma 90, alpha 20, Gleason long-short addendum, pitch, face and root cones through the pitch apex (LO 1);
back and front cones normal to the pitch cone, apexes on the axis at apex +- A / cos(delta_g) and apex +- (A - F) / cos(delta_g).
Tredgold: the heel profile is the involute of the virtual spur gear Z_v = z / cos(delta), radius R_bc = A tan(delta), developed in the back-cone
plane at polar (rho, phi) about the back-cone apex and wrapped onto the back cone: slant rho, azimuth phi / cos(delta). The toe section is the
heel section scaled (A - F) / A about the pitch apex (it lies on the front cone).

Every value is read through k(p, key). A key absent from params.yaml returns the Detail 12.6 / LR6 / LR2 value below and prints
"FALLBACK <key>". KEYS_READ lists every key read.
"""
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from build_parts import common  # noqa: E402

OUT = ROOT / "results" / "topend" / "geometry_samples_bevel.json"
SENTINEL = "TOPEND_SAMPLES_OK"

# key: (Detail value, tag, basis).  LR6 = step12.1a_loftsman/bevel_race_r6.json; LO = step12.6.0_loftsman_review.md; LR2 = step12.6.0_loftsman_materials_r2.md
FALLBACK = {
    "te_bevel.m": (3.5, "DECLARED", "LR6 REC_i6.m"),
    "te_bevel.z_gear": (96, "DECLARED", "LR6 REC_i6.Zg"),
    "te_bevel.z_pinion": (16, "DECLARED", "LR6 REC_i6.Zp"),
    "te_bevel.alpha": (20.0, "DECLARED", "LR6 REC_i6.alpha"),
    "te_bevel.sigma": (90.0, "DECLARED", "LR6, shaft angle"),
    "te_bevel.a_p": (5.065, "DERIVED", "LR6 REC_i6.aP, 2m - a_G"),
    "te_bevel.a_g": (1.935, "DERIVED", "LR6 REC_i6.aG, Gleason"),
    "te_bevel.h": (7.708, "DERIVED", "LR6 REC_i6.h, 2.188 m + 0.05 (whole depth, heel)"),
    "te_bevel.face": (30.0, "DECLARED", "LR6 REC_i6.b"),
    "te_bevel.K": (0.0, "DECLARED", "LO 1"),
    "te_bevel.backlash": (0.30, "ASSUMED", "LO 1, circular at heel pitch"),
    "te_bevel.od": (336.64, "DERIVED", "LO 2, Gleason a_G (LR6 od_g 336.636)"),
    "te_bevel.pitch_d": (336.0, "DERIVED", "m z_gear"),
    "te_bevel.delta_p": (9.462, "DERIVED", "LR6 gamma, atan(16/96)"),
    "te_bevel.delta_g": (80.538, "DERIVED", "LR6 Gamma"),
    "te_bevel.cone_distance": (170.317, "DERIVED", "LR6 R"),
    "te_bevel.zv_p": (16.221, "DERIVED", "LR6 zv_p"),
    "te_bevel.zv_g": (583.945, "DERIVED", "LR6 zv_g"),
    "te_bevel.blank_drill": (22.5, "DERIVED", "LR2 1, z_F -10.50 to 12.00"),
    "te_bevel.blank_iris": (22.5, "DERIVED", "LR2 1, z_F 15.91 to 38.41"),
    "te_bevel.apex_z_drill": (-32.00, "DERIVED", "LR6 stack_REC.drill_apex"),
    "te_bevel.apex_z_iris": (59.91, "DERIVED", "LR6 stack_REC.iris_apex"),
    "te_bevel.face_apex_z_drill": (-32.00, "DERIVED", "LO 1, face cone through the pitch apex"),
    "te_bevel.face_apex_z_iris": (59.91, "DERIVED", "LO 1, face cone through the pitch apex"),
    "te_bevel.heel_pitch_z_drill": (-4.00, "DERIVED", "LR6 stack_REC.drill_heel_pitch[1]"),
    "te_bevel.heel_pitch_z_iris": (31.91, "DERIVED", "LR6 stack_REC.iris_heel_pitch[1]"),
    "te_bevel.iris_underside_z": (15.91, "DERIVED", "LR6 stack_REC.race.iris_underside"),
    "te_bevel.tool_ext_end": (1.0, "DECLARED", "LO 1, tooth-space tool past heel and toe"),
    "te_bevel.tool_ext_tip": (0.5, "DECLARED", "LO 1, tooth-space tool past the face cone"),
    "te_bevel.seam_theta": (16.875, "DERIVED", "Topologist bevel FIX 1: 180 / z_gear + 4 x 360 / z_gear, clear of the theta 0 counterbore"),
    "te_bevel.iris_bore_r": (114.0, "DECLARED", "BC: iris bevel bore r 114 above z_F 15.91; ledge r 114 to 126"),
    "te_bevel.iris_flange_disc_r": (126.0, "DECLARED", "BC; LR6 section 3"),
    "te_bevel.iris_flange_disc_z": ([23.91, 31.91], "DECLARED", "LR6 section 3"),
    "te_bevel.iris_flange_dowel_d": (4.0, "DECLARED", "LR2 F5"),
    "te_bevel.iris_flange_dowel_r": (120.0, "DECLARED", "LR2 F5"),
    "te_bevel.iris_flange_dowel_theta": ([30.0, 90.0, 150.0, 210.0, 270.0, 330.0], "DECLARED", "LR2 F5"),
    "te_flange.z_mount": (0.0, "DECLARED", "R6; HO H1"),
    "te_flange.pilot_skirt": ([236.0, 248.0, 4.0], "DECLARED", "BC envelope"),
    "te_flange.bolt_cbore": ([11.0, 6.0], "DECLARED", "LR2 F1"),
    "te_backcap.bolt_pcd": (221.0, "DERIVED", "LR2 F1"),
    "te_backcap.bolt_n": (12, "DECLARED", "LR2 F1"),
    "te_backcap.bolt_theta0": (0.0, "DECLARED", "LR2 F1"),
    "te_rod.clear_bore_d": (20.5, "DECLARED", "Detail 12.6 correction 5"),
    "te_pinion.cross_pin_psi": (90.0, "DECLARED", "Topologist bevel FIX 4: pin along w2"),
    "te_flange.z_top": (12.00, "DERIVED", "LR6 stack_REC.drill_back_face"),
    "te_pinion.z": (16, "DECLARED", "LR6 REC_i6.Zp"),
    "te_pinion.azimuths_drill": ([90.0, 210.0, 330.0], "DECLARED", "LO 1, gear space centres"),
    "te_pinion.azimuths_iris": ([90.0, 210.0, 330.0], "DECLARED", "LO 1, gear space centres"),
    "te_race.lower_apex_z": (4.50, "DERIVED", "LR2 1"),
    "te_race.upper_apex_z": (22.46, "DERIVED", "LR2 1"),
    "te_race.apex_r": (151.00, "DECLARED", "LR2 1, H5"),
    "te_race.ball_d": (12.70, "DECLARED", "LR2 1, CD ball"),
    "te_race.n_balls": (74, "DECLARED", "LR2 1, H5"),
    "te_race.pitch_d": (302.00, "DECLARED", "LR2 1, H5"),
    "te_race.centre_z": (13.48, "DERIVED", "LR2 1"),
    "te_race.groove_angle": (90.0, "MEASURED", "CD inner race 45.00 deg cone; G3 A"),
    "te_race.web_min": ([6.05, 7.00], "DERIVED", "Detail 12.6.3, LR2 1 (vertical at r 151; see the definition file)"),
}
KEYS_READ = []
FALLBACK_USED = []   # also holds "seam" once the seam KEYCHANGE line has printed


def k(p, key):
    if key not in KEYS_READ:
        KEYS_READ.append(key)
    try:
        return common.get(p, key)
    except KeyError:
        if key not in FALLBACK_USED:
            FALLBACK_USED.append(key)
            print(f"FALLBACK {key} = {FALLBACK[key][0]} ({FALLBACK[key][1]}, {FALLBACK[key][2]})")
        return FALLBACK[key][0]


def inv(a):
    return math.tan(a) - a


# ------------------------------------------------------------------ members
def _member(p, s, which):
    """Developed (Tredgold) and 3D data for one member of set s. which: 'gear' or 'pinion'."""
    m, al = k(p, "te_bevel.m"), math.radians(k(p, "te_bevel.alpha"))
    zg, zp = k(p, "te_bevel.z_gear"), k(p, "te_bevel.z_pinion")
    S = math.radians(k(p, "te_bevel.sigma"))
    dp = math.atan2(math.sin(S), zg / zp + math.cos(S))
    dg = S - dp
    A = m * zg / 2 / math.sin(dg)
    F = k(p, "te_bevel.face")
    ap, ag, h = k(p, "te_bevel.a_p"), k(p, "te_bevel.a_g"), k(p, "te_bevel.h")
    pc = math.pi * m
    sg0 = pc / 2 - (ap - ag) * math.tan(al) + k(p, "te_bevel.K")
    bl = k(p, "te_bevel.backlash") / 2
    if which == "gear":
        z, d, a, b, s_heel, s_mate_a = zg, dg, ag, h - ag, sg0 - bl, ap
    else:
        z, d, a, b, s_heel, s_mate_a = zp, dp, ap, h - ap, pc - sg0 - bl, ag
    zv = z / math.cos(d)
    Rv = zv * m / 2                      # virtual pitch radius = back-cone slant at the heel pitch point = A tan(delta)
    rb = Rv * math.cos(al)
    zv_mate = (zp if which == "gear" else zg) / math.cos(dg if which == "gear" else dp)
    Rv_mate = zv_mate * m / 2
    # start of active profile (virtual spur pair, x_p + x_g = 0 so working pitch = virtual pitch)
    C = Rv + Rv_mate
    t = C * math.sin(al) - math.sqrt((Rv_mate + s_mate_a) ** 2 - (Rv_mate * math.cos(al)) ** 2)
    r_sap = math.hypot(rb, t)
    half = s_heel / (2 * Rv) + inv(al)   # tooth half-angle constant in the developed plane: flank phi = +-(half - inv(acos(rb/rho)))
    return {"z": z, "delta": d, "A": A, "F": F, "Rv": Rv, "rb": rb, "a": a, "b": b, "s_heel": s_heel, "half": half,
            "r_tip": Rv + a, "r_root": Rv - b, "r_sap": r_sap, "zv": zv}


def _frame(p, s, which, az_deg=0.0):
    """Map local (axial a from the apex toward the heel, radial q, azimuth psi) to z_F xyz."""
    apex = k(p, f"te_bevel.apex_z_{s}")
    up = 1.0 if s == "drill" else -1.0            # drill gear teeth face -Z (heel above apex); iris gear teeth face +Z
    if which == "gear":
        def f(a, q, psi):
            return [q * math.cos(psi), q * math.sin(psi), apex + up * a]
        return f
    th = math.radians(az_deg)
    u = (math.cos(th), math.sin(th), 0.0)
    w1 = (0.0, 0.0, up)                            # pinion psi = 0 points at the gear pitch generator (mesh side)
    w2 = (u[1] * w1[2] - u[2] * w1[1], u[2] * w1[0] - u[0] * w1[2], u[0] * w1[1] - u[1] * w1[0])

    def f(a, q, psi):
        c, sn = math.cos(psi), math.sin(psi)
        return [a * u[i] + q * (c * w1[i] + sn * w2[i]) + (apex if i == 2 else 0.0) for i in range(3)]
    return f


def _wrap(mb, rho, phi):
    """Developed back-cone point (rho from the back-cone apex, phi) -> local (a, q, psi)."""
    d, A = mb["delta"], mb["A"]
    return A / math.cos(d) - rho * math.sin(d), rho * math.cos(d), phi / math.cos(d)


def _flank_pts(mb, n=8, lo=None):
    lo = mb["r_sap"] if lo is None else lo
    lo = max(lo, mb["rb"] * (1 + 1e-9))
    return [lo + (mb["r_tip"] - lo) * i / (n - 1) for i in range(n)]


def bevel(p, set="drill"):
    s = set
    apex_key = k(p, f"te_bevel.apex_z_{s}")
    up = 1.0 if s == "drill" else -1.0
    g, pn = _member(p, s, "gear"), _member(p, s, "pinion")
    A, F = g["A"], g["F"]
    m = k(p, "te_bevel.m")
    rp = m * k(p, "te_bevel.z_gear") / 2
    heel_z = k(p, f"te_bevel.heel_pitch_z_{s}")
    # pitch apex, reconstructed from the heel pitch point of each member
    gear_apex = [0.0, heel_z - up * rp / math.tan(g["delta"])]
    rpp = m * k(p, "te_bevel.z_pinion") / 2                      # pinion heel pitch radius about its own axis
    pin_axis_z = heel_z - up * rpp                                # pinion axis lies rpp from the heel pitch point, normal to it
    pin_apex_r = A * math.sin(g["delta"]) - A * math.cos(pn["delta"])
    pinion_apex = [pin_apex_r, pin_axis_z]
    face_apex = k(p, f"te_bevel.face_apex_z_{s}")
    fz = (A - F) / A

    def rz(rho, scale=1.0):
        a, q, _ = _wrap(g, rho, 0.0)
        return [q * scale, apex_key + up * a * scale]
    heel_tip, heel_root, heel_pitch = rz(g["r_tip"]), rz(g["r_root"]), rz(g["Rv"])
    toe_tip, toe_root, toe_pitch = rz(g["r_tip"], fz), rz(g["r_root"], fz), rz(g["Rv"], fz)
    blank = k(p, f"te_bevel.blank_{s}")
    if s == "drill":
        back_z = k(p, "te_flange.z_top")
        blank_z = [back_z - blank, back_z]
    else:
        back_z = k(p, "te_bevel.iris_underside_z")
        blank_z = [back_z, back_z + blank]
    zg = k(p, "te_bevel.z_gear")
    az = k(p, f"te_pinion.azimuths_{s}")
    pitch_g = 360.0 / zg
    space_ok = all(abs((a / pitch_g) - round(a / pitch_g)) < 1e-9 for a in az)
    seam = pitch_g / 2 + 4 * pitch_g                               # tooth centre 16.875: clear of the theta 0 counterbore (Topologist bevel FIX 1)
    seam_key = k(p, "te_bevel.seam_theta")
    if abs(seam_key - seam) > 1e-9 and "seam" not in FALLBACK_USED:
        FALLBACK_USED.append("seam")
        print(f"KEYCHANGE te_bevel.seam_theta {seam_key} -> {seam} (step12.6.3_key_proposals_bevel.md)")
    # angular clearance from the seam to every hole edge on the body (half-angle asin(d/2 / r))
    if s == "drill":
        rb_ = k(p, "te_backcap.bolt_pcd") / 2
        n_, t0 = k(p, "te_backcap.bolt_n"), k(p, "te_backcap.bolt_theta0")
        holes = [(t0 + 360.0 * i / n_, math.degrees(math.asin(k(p, "te_flange.bolt_cbore")[0] / 2 / rb_))) for i in range(n_)]
    else:
        rd = k(p, "te_bevel.iris_flange_dowel_r")
        holes = [(t, math.degrees(math.asin(k(p, "te_bevel.iris_flange_dowel_d") / 2 / rd))) for t in k(p, "te_bevel.iris_flange_dowel_theta")]
    seam_clear = min(abs((seam - t + 180) % 360 - 180) - hw for t, hw in holes)
    # closed CCW half-section (r, z_F), material on the left of each edge (Topologist bevel FIX 2)
    tanb = math.tan(math.pi / 2 - g["delta"])                     # back / front cone: dr / dz = tan(90 - delta_g) along the cone
    if s == "drill":
        z0, z1 = k(p, "te_flange.z_mount"), k(p, "te_flange.z_top")
        sk = k(p, "te_flange.pilot_skirt")
        rbore = k(p, "te_rod.clear_bore_d") / 2
        r_rim = heel_tip[0] - (z1 - heel_tip[1]) * tanb
        r_skirt = toe_tip[0] - (z0 - toe_tip[1]) * tanb
        poly = [[rbore, z0, "plane z_mount"], [sk[0] / 2, z0, "cylinder skirt ID"], [sk[0] / 2, z0 - sk[2], "plane skirt foot"],
                [sk[1] / 2, z0 - sk[2], "cylinder skirt OD"], [sk[1] / 2, z0, "plane z_mount"], [r_skirt, z0, "front cone"],
                [toe_tip[0], toe_tip[1], "face cone"], [heel_tip[0], heel_tip[1], "back cone (rim)"], [r_rim, z1, "plane z_top (race face)"],
                [rbore, z1, "cylinder bore"]]
    else:
        z0 = k(p, "te_bevel.iris_underside_z")
        mid = (k(p, "te_flange.z_top") + z0) / 2
        ztop = 2 * mid - k(p, "te_flange.z_mount")                 # mirror of the drill underside about the race mid-plane: 27.91
        dz = k(p, "te_bevel.iris_flange_disc_z")[0]
        rdisc, rbore = k(p, "te_bevel.iris_flange_disc_r"), k(p, "te_bevel.iris_bore_r")
        r_rim = heel_tip[0] - (heel_tip[1] - z0) * tanb
        r_skirt = toe_tip[0] - (toe_tip[1] - ztop) * tanb
        poly = [[rbore, z0, "plane underside (race face)"], [r_rim, z0, "back cone (rim)"], [heel_tip[0], heel_tip[1], "face cone"],
                [toe_tip[0], toe_tip[1], "front cone"], [r_skirt, ztop, "plane top"], [rdisc, ztop, "cylinder disc recess"],
                [rdisc, dz, "plane ledge"], [rbore, dz, "cylinder bore"]]
    area = 0.5 * sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))
    # pinion top land at the heel tip (developed), with and without backlash
    def land(mb, s_extra=0.0):
        rt = mb["r_tip"]
        hl = mb["half"] + s_extra / (2 * mb["Rv"]) - inv(math.acos(mb["rb"] / rt))
        return 2 * rt * hl
    ext_tip = k(p, "te_bevel.tool_ext_tip")
    ext_end = k(p, "te_bevel.tool_ext_end")

    def half_at(mb, rho):
        return mb["half"] - inv(math.acos(mb["rb"] / rho))
    return {
        "set": s, "z_p": k(p, "te_bevel.z_pinion"), "z_g": zg, "sigma_deg": k(p, "te_bevel.sigma"),
        "delta_p_deg": math.degrees(pn["delta"]), "delta_g_deg": math.degrees(g["delta"]),
        "gear_cone_apex": gear_apex, "pinion_cone_apex": pinion_apex, "face_cone_apex_z": face_apex,
        "s_heel_p": pn["s_heel"], "s_heel_g": g["s_heel"], "cone_distance": A, "face": F, "toe_scale": fz,
        "zv_p": pn["zv"], "zv_g": g["zv"], "back_cone_slant_p": pn["Rv"], "back_cone_slant_g": g["Rv"],
        "base_r_dev_p": pn["rb"], "base_r_dev_g": g["rb"], "sap_dev_p": pn["r_sap"], "sap_dev_g": g["r_sap"],
        "heel_pitch": heel_pitch, "heel_tip": heel_tip, "heel_root": heel_root, "toe_pitch": toe_pitch, "toe_tip": toe_tip, "toe_root": toe_root,
        "pitch_cone": [toe_pitch, heel_pitch], "face_cone": [toe_tip, heel_tip], "root_cone": [toe_root, heel_root],
        "back_cone_apex_z": apex_key + up * A / math.cos(g["delta"]),
        "od": 2 * heel_tip[0], "blank_z": blank_z, "back_face_z": back_z,
        "toe_tip_vs_blank": (toe_tip[1] - blank_z[0]) if s == "drill" else (blank_z[1] - toe_tip[1]),
        "pinion_axis_z": pin_axis_z, "pinion_azimuths": az, "gear_space_centres": az, "space_centres_on_pitch": space_ok,
        "seam_theta_deg": seam, "seam_hole_clearance_deg": seam_clear, "pinion_seam_psi_deg": 0.0,
        "pinion_cross_pin_psi_deg": k(p, "te_pinion.cross_pin_psi"),
        "half_section": poly, "half_section_area": area,
        "front_cone_apex_z": apex_key + up * (A - F) / math.cos(g["delta"]),
        "pinion_heel_top_land": land(pn, k(p, "te_bevel.backlash") / 2), "pinion_heel_top_land_after_backlash": land(pn),
        "pinion_half_angle_at_tool_tip_deg": math.degrees(half_at(pn, pn["r_tip"] + ext_tip)),
        "gear_half_angle_at_tool_tip_deg": math.degrees(half_at(g, g["r_tip"] + ext_tip)),
        "tool_scale_heel": (A + ext_end) / A, "tool_scale_toe": (A - F - ext_end) / A,
        # mesh sense: pinion omega about its outward radial axis -> gear Omega about +Z
        "gear_omega_per_pinion_omega": (-1.0 if s == "drill" else 1.0) * k(p, "te_bevel.z_pinion") / zg,
        # computed minus key, for the derived keys this geometry recomputes
        "key_check": {"te_bevel.pitch_d": 2 * rp - k(p, "te_bevel.pitch_d"), "te_bevel.delta_p": math.degrees(pn["delta"]) - k(p, "te_bevel.delta_p"),
                      "te_bevel.delta_g": math.degrees(g["delta"]) - k(p, "te_bevel.delta_g"), "te_bevel.cone_distance": A - k(p, "te_bevel.cone_distance"),
                      "te_bevel.zv_p": pn["zv"] - k(p, "te_bevel.zv_p"), "te_bevel.zv_g": g["zv"] - k(p, "te_bevel.zv_g"),
                      "te_bevel.od": 2 * heel_tip[0] - k(p, "te_bevel.od"), f"te_bevel.apex_z_{s}": gear_apex[1] - apex_key,
                      "te_pinion.z": pn["z"] - k(p, "te_pinion.z")},
    }


# ------------------------------------------------------------------ race
def _seg_dist(a, b, c, d):
    def pt(q, s0, s1):
        vx, vy = s1[0] - s0[0], s1[1] - s0[1]
        L2 = vx * vx + vy * vy
        t = max(0.0, min(1.0, ((q[0] - s0[0]) * vx + (q[1] - s0[1]) * vy) / L2))
        return math.hypot(q[0] - s0[0] - t * vx, q[1] - s0[1] - t * vy)
    return min(pt(a, c, d), pt(b, c, d), pt(c, a, b), pt(d, a, b))


def race(p):
    R = k(p, "te_race.apex_r")
    d = k(p, "te_race.ball_d")
    n = k(p, "te_race.n_balls")
    la, ua = k(p, "te_race.lower_apex_z"), k(p, "te_race.upper_apex_z")
    half = math.radians(k(p, "te_race.groove_angle") / 2)          # 45 deg flanks
    lower_face, upper_face = k(p, "te_flange.z_top"), k(p, "te_bevel.iris_underside_z")
    c = [R, (la + ua) / 2]

    def groove(apex_z, face_z):
        hgt = abs(face_z - apex_z)
        w = hgt * math.tan(half)
        segs = [[[R, apex_z], [R - w, face_z]], [[R, apex_z], [R + w, face_z]]]
        return {"form": "V", "apex": [R, apex_z], "flank_deg": [45.0, -45.0], "flank_segments": segs, "face_z": face_z,
                "depth": hgt, "width": 2 * w, "r_face": [R - w, R + w]}
    lo = groove(la, lower_face)
    lo.update(host="te_drill_flange", opens="+Z")
    upg = groove(ua, upper_face)
    upg.update(host="te_iris_bevel", opens="-Z")
    off = d / 2 / math.sqrt(2)
    out = {"grooves": {"lower": lo, "upper": upg}, "ball_centre": c, "ball_d": d, "n_balls": n, "pitch_d": 2 * R,
           "chord_gap": 2 * R * math.sin(math.pi / n) - d, "face_gap": upper_face - lower_face,
           "contacts": {"lower": [[R - off, c[1] - off], [R + off, c[1] - off]], "upper": [[R - off, c[1] + off], [R + off, c[1] + off]]},
           "centre_key_dz": c[1] - k(p, "te_race.centre_z"), "pitch_key_dd": 2 * R - k(p, "te_race.pitch_d")}
    web, web_vert = [], []
    for s, side in (("drill", "lower"), ("iris", "upper")):
        rc = bevel(p, s)["root_cone"]
        gr = out["grooves"][side]
        web.append(min(_seg_dist(rc[0], rc[1], f[0], f[1]) for f in gr["flank_segments"]))
        zr = rc[0][1] + (R - rc[0][0]) * (rc[1][1] - rc[0][1]) / (rc[1][0] - rc[0][0])
        web_vert.append(abs(gr["apex"][1] - zr))
    out["web"] = web
    out["web_vertical_at_apex_r"] = web_vert
    out["web_min_key"] = k(p, "te_race.web_min")
    return out


# ------------------------------------------------------------------ samples
def _sections(p, s, which, az_deg, tooth_centres_deg):
    """G3 developed records (heel, toe) and 3D flank points (heel, mid, toe) for teeth centred at tooth_centres_deg (member azimuth)."""
    mb = _member(p, s, which)
    f3 = _frame(p, s, which, az_deg)
    apex = [0.0, 0.0, k(p, f"te_bevel.apex_z_{s}")]
    A, F = mb["A"], mb["F"]
    ft, fm = (A - F) / A, (A - F / 2) / A
    radii = _flank_pts(mb)
    flanks, heel3d = [], []
    for sense in (-1, 1):                                       # -1: flank at +phi (theta0 = +half); +1: flank at -phi
        th0 = -sense * mb["half"]
        pts = [[r, th0 + sense * inv(math.acos(mb["rb"] / r))] for r in radii]
        flanks.append({"theta0": th0, "sense": sense, "points": pts})
    for tc in tooth_centres_deg:
        for fl in flanks:
            for r, th in fl["points"]:
                a, q, psi = _wrap(mb, r, th)
                heel3d.append(f3(a, q, psi + math.radians(tc)))
    scale = lambda P, f: [apex[i] + (P[i] - apex[i]) * f for i in range(3)]  # noqa: E731
    toe3d = [scale(P, ft) for P in heel3d]
    mid3d = [scale(P, fm) for P in heel3d]
    toe_fl = [{"theta0": fl["theta0"], "sense": fl["sense"], "points": [[r * ft, th] for r, th in fl["points"]]} for fl in flanks]
    rec = {"heel": {"zv": mb["zv"], "scale": 1.0, "flanks": flanks}, "toe": {"zv": mb["zv"], "scale": ft, "flanks": toe_fl},
           "heel3d": heel3d, "toe3d": toe3d}
    return rec, heel3d + mid3d + toe3d


def samples(p):
    out = {"sentinel": SENTINEL, "bevel": {}, "members": {}}
    zg = k(p, "te_bevel.z_gear")
    pg = 360.0 / zg
    for s in ("drill", "iris"):
        b = bevel(p, s)
        az = b["pinion_azimuths"]
        gear_teeth = [b["seam_theta_deg"]] + [x for a in az for x in (a - pg / 2, a + pg / 2)]
        grec, gpts = _sections(p, s, "gear", 0.0, gear_teeth)
        prec = None
        out["bevel"][s] = {"gear": grec}
        host = "te_drill_flange" if s == "drill" else "te_iris_bevel"
        out["members"][f"bevel_{s}"] = {"instance": host, "points": [[round(c, 6) for c in P] for P in gpts]}
        for a in az:
            rec, ppts = _sections(p, s, "pinion", a, [0.0, 360.0 / k(p, "te_bevel.z_pinion")])
            prec = prec or rec
            out["members"][f"pinion_{s}_{int(round(a)):03d}"] = {"instance": f"te_pinion_{s}_{int(round(a)):03d}",
                                                                 "points": [[round(c, 6) for c in P] for P in ppts]}
        out["bevel"][s]["pinion"] = prec
    return out


def write_samples(p=None):
    p = p or common.load_params()
    smp = samples(p)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(smp, indent=1), encoding="utf-8")
    return smp


if __name__ == "__main__":
    p = common.load_params()
    smp = write_samples(p)
    for s in ("drill", "iris"):
        b = bevel(p, s)
        print(s, {kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in b.items() if not isinstance(v, (list, dict))})
        print("  ", {kk: b[kk] for kk in ("gear_cone_apex", "pinion_cone_apex", "heel_tip", "heel_root", "toe_tip", "toe_root", "blank_z")})
    r = race(p)
    print("race", {kk: r[kk] for kk in ("ball_centre", "chord_gap", "face_gap", "web", "web_vertical_at_apex_r", "web_min_key", "centre_key_dz")})
    print("members", {kk: len(v["points"]) for kk, v in smp["members"].items()})
    for s in ("drill", "iris"):
        print("key_check", s, {kk: round(v, 6) for kk, v in bevel(p, s)["key_check"].items()})
    print("KEYS_READ", KEYS_READ)
    print("FALLBACK_USED", FALLBACK_USED)
