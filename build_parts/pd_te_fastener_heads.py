"""te_fastener_heads: top-end fastener heads and nuts as Part::Feature proxies, no Body (Sean's pd_fastener_heads.py pattern; supplements/llm_plm_cad.md
2.5 case 1; TE A4). Material none. Placed from the te_ keys, z_F: ISO 4762 heads as dk x k cylinders, ISO 10642 heads as 90 deg cones, ISO 4032 nuts as
hex prisms (corners radial, the pocket clocking of te_backcap and te_spider_out). Box-to-ring heads hang under the lobes and do not rotate (instance
field rotates false); every other instance rides the drill flange or a carrier. Nuts in te_support_box pads and the motor screws are added by lane B1 at merge.
Run: freecadcmd build_parts/pd_te_fastener_heads.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
PART = "te_fastener_heads"
M4_HEAD = (7.0, 4.0)        # ISO 4762 M4 dk, k (DECLARED, ISO 4762)
M5_HEAD = (8.5, 5.0)        # ISO 4762 M5 dk, k (DECLARED, ISO 4762)
M3_HEAD = (5.5, 3.0)        # ISO 4762 M3 dk, k (DECLARED, ISO 4762)
# NEMA 23 fasteners per lane B1 fix 3 (step12.6.4_engineer_lane_b1.md): screw radial, from the motor side; nut in the captive pocket, bearing face on
# the pocket floor = motor wall inner face r 251.83, corners on z (first corner of the turned hex along -z: 0 deg); head underside on the motor flange
# back face r = motor face + N23_FLANGE_T (ASSUMED 5.0, flange not on file), relief cut by B1 in te_motor_envelope.
# te_box.n23_nut_seat[0] gives the floor radius. Its clocking entry (90, 'corners along t') contradicts B1's pocket (corners on z); the build keeps
# corners on z (key correction in step12.6.4_key_proposals_b2.md).
N23_NUT_CORNER_DEG = 0.0
N23_FLANGE_T = 5.0
M6_BUTTON = (10.5, 3.3)     # ISO 7380-1 M6 dk, k (DECLARED, ISO 7380-1); proxied as a dk x k cylinder
FLANGE_JOINT = dict(n=12, theta0=15.0, z=-14.0, bear_r=125.5)   # = te_flange.joint (pd_te_drill_flange_6a.py FJ): 12.6.6a radial flange-to-cap joint
M5_CSK_HEAD = 10.0          # ISO 10642 M5 head diameter at the flush face (DECLARED, ISO 10642 dk actual), 90 deg


def Part_cyl_r(dk, k, c, ur, z):
    """Head cylinder dk x k on a radial axis, from point c (lobe frame r, t at height z) outward along ur."""
    import Part
    return Part.makeCylinder(dk / 2.0, k, B.V(c.x, c.y, z), ur)


def spec(p):
    import Part
    out = []        # (iid, shape, seats, rotates)
    dk, k = B.g(p, "te_fast.m6_head")
    s6, m6 = B.g(p, "te_fast.m6_nut")
    # 12.6.6a flange-to-cap joint (B2 option A): 12 ISO 7380 M6 x 16 radial, head on the te_drill_flange skirt spot face (r 125.5, D11.5), thread in the
    # te_backcap wall C0 holes; no nuts (the axial PCD 221 bolts and their nuts in the retired te_backcap_cup are gone)
    fj = FLANGE_JOINT
    for i in range(fj["n"]):
        t = fj["theta0"] + 360.0 * i / fj["n"]
        ur = B.V(math.cos(math.radians(t)), math.sin(math.radians(t)), 0)
        c = ur * fj["bear_r"]
        out.append((f"te_head_flange_{i:02d}", Part_cyl_r(M6_BUTTON[0], M6_BUTTON[1], c, ur, fj["z"]), ["te_drill_flange"], True))
    # 12.7 lane 10 (audit E-T24 / R-7): drill-tube screws. C1: 12 ISO 7380 M6 x 16 radial from the back-cap skirt lobes into the outer barrel
    # (te_backcap.c1: theta0 + 30n, axis te_backcap.tube_end_z - below_end, head on bear_r). C2: 6 ISO 7380 M6 x 12 radial from the inner barrel OD
    # into the spigot C0 threads (te_psru.spigot_screw theta0 + 60n, z; head on te_barrel.in od / 2), driven through te_backcap.c2_port.
    c1 = B.g(p, "te_backcap.c1")
    z1c = B.g(p, "te_backcap.tube_end_z") - c1["below_end"]
    for i in range(int(c1["n"])):
        t = c1["theta0"] + 360.0 * i / c1["n"]
        ur = B.V(math.cos(math.radians(t)), math.sin(math.radians(t)), 0)
        out.append((f"te_head_c1_{i:02d}", Part_cyl_r(M6_BUTTON[0], M6_BUTTON[1], ur * c1["bear_r"], ur, z1c), ["te_backcap"], True))
    c2 = B.g(p, "te_psru.spigot_screw")
    r2 = B.g(p, "te_barrel.in")["od"] / 2.0
    for i in range(int(c2["n"])):
        t = c2["theta0"] + 360.0 * i / c2["n"]
        ur = B.V(math.cos(math.radians(t)), math.sin(math.radians(t)), 0)
        out.append((f"te_head_c2_{i:02d}", Part_cyl_r(M6_BUTTON[0], M6_BUTTON[1], ur * r2, ur, c2["z"]), ["te_barrel_in"], True))
    zu = B.g(p, "te_join.ring_underside_zF")
    hk = B.g(p, "te_fast.box_bolt_head_h")
    for lobe in B.g(p, "te_join.lobes"):
        a = math.radians(lobe)
        for rr, tv in B.g(p, "ring.support_box_holes"):      # lobe frame [r, t]
            x, y = rr * math.cos(a) - tv * math.sin(a), rr * math.sin(a) + tv * math.cos(a)
            out.append((f"te_head_box_{int(lobe):03d}_{int(rr)}_{'p' if tv > 0 else 'm'}", B.cyl_z(dk / 2.0, zu - hk, zu, x, y), ["drill_ring"], False))
    z1 = B.g(p, "te_psru.carrier_z")[1]
    s5, m5 = B.g(p, "te_fast.m5_nut")
    zc = B.g(p, "te_psru.carrier_nut_z")
    for t in B.g(p, "te_psru.post_theta"):
        x, y = B.polar(B.g(p, "te_psru.post_r"), t)
        h = (M5_CSK_HEAD - 5.0) / 2.0
        out.append((f"te_head_carrier_{int(t):03d}", Part.makeCone(2.5, M5_CSK_HEAD / 2.0, h, B.V(x, y, z1 - h), B.V(0, 0, 1)), ["te_carrier_out_top"], True))
        out.append((f"te_nut_carrier_{int(t):03d}", B.hex_prism(s5, zc - m5 / 2.0, zc + m5 / 2.0, t, x, y), ["te_spider_out"], True))
    zb = B.g(p, "te_psru.pin_in_bottom_z") - 2.0       # retainer underside (te_retainer_in T 2.0)
    for i, t in enumerate(B.g(p, "te_psru.planet_theta_in")):
        x, y = B.polar(B.g(p, "te_psru.centre_in"), t)
        out.append((f"te_head_retainer_in_{'abcde'[i]}", B.cyl_z(M4_HEAD[0] / 2.0, zb - M4_HEAD[1], zb, x, y), ["te_retainer_in"], True))
    # box pad M6 nuts (te_box.nut_pockets, nut_floor; lane B1 nut_slot_pts: corners on the t line, flats parallel to t), ring-borne, no spin
    z_pad = B.g(p, "te_join.ring_top_zF") + B.g(p, "te_box.nut_floor")
    for lobe in B.g(p, "te_join.lobes"):
        a = math.radians(lobe)
        for rr, tv in B.g(p, "ring.support_box_holes"):
            x, y = rr * math.cos(a) - tv * math.sin(a), rr * math.sin(a) + tv * math.cos(a)
            out.append((f"te_nut_box_{int(lobe):03d}_{int(rr)}_{'p' if tv > 0 else 'm'}", B.hex_prism(s6, z_pad, z_pad + m6, lobe + 90.0, x, y),
                        ["te_support_box"], False))
    # motor screws (te_fast.n23_screw, n17_screw; te_box.n23_bolt_square, n17_bolt_square on the stub axes at the motor face), ring-borne, no spin.
    # NEMA 23: M5 x 20 from the motor side, head on the motor flange back face (B1 relief in te_motor_envelope), nut in the motor-wall pocket. NEMA 17: M3 x 10 from inside the box into the tapped motor flange; head on the motor wall inner face.
    face, wall = B.g(p, "te_box.motor_face_r"), B.g(p, "te_box.motor_wall_t")
    nfr = B.g(p, "te_box.n23_nut_seat")[0]
    zst = {"n23": B.g(p, "te_bevel.apex_z_drill"), "n17": B.g(p, "te_bevel.apex_z_iris")}
    for lobe in B.g(p, "te_join.lobes"):
        a = math.radians(lobe)
        ur, ut = B.V(math.cos(a), math.sin(a), 0), B.V(-math.sin(a), math.cos(a), 0)
        for mot in ("n23", "n17"):
            h = B.g(p, f"te_box.{mot}_bolt_square") / 2.0
            for k, (tt, dz) in enumerate(((h, h), (-h, h), (-h, -h), (h, -h))):
                z = zst[mot] + dz
                if mot == "n23":
                    import Part
                    hexf = B.hex_prism(s5, -m5 / 2.0, m5 / 2.0, N23_NUT_CORNER_DEG)        # axis along z, then turned onto the radial axis
                    hexf.rotate(B.V(0, 0, 0), B.V(0, 1, 0), 90.0)                           # local z -> +x (radial), local x -> -z
                    hexf.rotate(B.V(0, 0, 0), B.V(0, 0, 1), lobe)
                    c = ur * (nfr - m5 / 2.0) + ut * tt
                    hexf.translate(B.V(c.x, c.y, z))
                    out.append((f"te_nut_n23_{int(lobe):03d}_{k}", hexf, ["te_support_box"], False))
                    c = ur * (face + N23_FLANGE_T) + ut * tt
                    out.append((f"te_head_n23_{int(lobe):03d}_{k}", Part_cyl_r(M5_HEAD[0], M5_HEAD[1], c, ur, z), ["te_motor_envelope"], False))
                else:
                    dk3, k3 = B.g(p, "te_fast.m3_head")
                    c = ur * (face - wall - k3) + ut * tt
                    out.append((f"te_head_n17_{int(lobe):03d}_{k}", Part_cyl_r(dk3, k3, c, ur, z), ["te_support_box"], False))
    # sun tie (PSRU C3, te_sun.tie_*): ISO 4762 M5 x 50 head in the te_spider_out counterbore, PTFE running washer above it, DIN 985 nut in the
    # sun waist pocket at theta 180 (corners along the pocket axis, the pocket's closed end past the axis)
    d5, l5 = B.g(p, "te_sun.tie_screw")
    tz = B.g(p, "te_sun.tie_throat")[1]                          # throat face z_F -107.30
    wi, wo, wt = B.g(p, "te_sun.tie_ptfe")
    ns, nh = B.g(p, "te_sun.tie_nut")
    nz = B.g(p, "te_sun.tie_nut_z")
    hd, hk = M5_HEAD
    out.append(("te_ptfe_sun_tie", B.annulus_z(wi / 2.0, wo / 2.0, tz - wt, tz), ["te_spider_out", "te_head_sun_tie"], True))
    out.append(("te_head_sun_tie", B.cyl_z(hd / 2.0, tz - wt - hk, tz - wt), ["te_ptfe_sun_tie"], True))
    out.append(("te_nut_sun_tie", B.hex_prism(ns, nz - nh / 2.0, nz + nh / 2.0, 0.0), ["te_sun_shaft"], True))
    return out


def main():
    p = B.params()
    lst = spec(p)
    with B.dup_labels():
        pd.proxy_part(PART, [(i, B.solid(s)) for i, s, _, _ in lst], "build_parts/pd_te_fastener_heads.py spec()")
    B.write_record(PART, {"ids": [i for i, _, _, _ in lst], "module": "build_parts/pd_te_fastener_heads.py", "make": "bought", "material": "none",
                          "mass_material": "steel", "rotates": True, "mounts_on": ["drill_ring"], "features": [
                              "ISO 7380 M6 button heads dk x k on the 12 radial flange-joint spot faces, the 12 C1 back-cap-to-outer-barrel and 6 C2 inner-barrel-to-spigot screws,ISO 4762 M6 heads dk x k (box-to-ring), ISO 4032 M6 and M5 nuts as hex prisms, ISO 10642 M5 heads as 90 deg cones, "
                              f"ISO 4762 M4 heads, box pad M6 nuts, NEMA 23 M5 heads and nuts, NEMA 17 ISO 4762 M3 heads, sun tie: ISO 4762 M5 x 50 head, PTFE washer 5.5/12 x 1.0, DIN 985 M5 nut; {len(lst)} instances"],
                          "seats": {i: s for i, _, s, _ in lst}, "instance_extra": {i: {"rotates": rot} for i, _, _, rot in lst},
                          "note": "mass_kg is the steel mass of the proxied heads and nuts; the BOM counts fasteners by line"})


pd.run(main)
