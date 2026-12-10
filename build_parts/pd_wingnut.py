"""wingnut as a PartDesign Body (Step 8.75 B5a). Printed wing nut in the jig frame at the start pose, Body.Placement identity, heights in the sketch frames.
Feature tree: Revolution Nut (bore at the thread crest, plate with holder hole, washer pocket); Pad PressPad + PolarPattern PressPads (3 x 120 deg);
Pad Tab (key azimuth); Pad SkirtFlange and SkirtWall (annuli); Pad Wing + PolarPattern Wings (2 x 180 deg, span 230); Pad TommyBoss + PolarPattern TommyBosses
(4 x 90 deg); Pocket TommyHole + PolarPattern TommyHoles; Boolean Thread (OCCT tool: the internal thread as a male stud, cadlib.thread_ridge_stud,
LLM-PLM 2.6 stud-subtract; no native helix cut into the bore). All values from step8lib derived() and params.
Run: freecadcmd build_parts/pd_wingnut.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b5a as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"wingnut": ["Nut", "PressPad", "PressPads", "Tab", "SkirtFlange", "SkirtWall", "Wing", "Wings", "TommyBoss", "TommyBosses", "TommyHole", "TommyHoles", "Thread"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    m = pd.load_module("nut")
    ref, _rec = m.step8_wingnut(p)
    pb = pd.PartBuild("wingnut", FEATS)
    pb.preflight({"wingnut": ref})
    z0, H = q["nut_z0"], g("nut.overall_height")
    h_wp = g("washer.thickness") - g("nut.washer_pocket_depth")
    z_pu = g("nut.length") + h_wp                            # plate underside, nut frame
    pdp = g("nut.washer_pocket_depth")
    rbody, rhole, rpk, rb = q["nut_r_body"], q["nut_r_plate_hole"], q["nut_r_pocket"], q["nut_r_crest"]
    th = q["key_az"]
    b = pb.body("wingnut")
    sk = pb.sketch(b, "NutProfile", "XZ")
    prof = [(rb, 0.0), (rbody, 0.0), (rbody, H), (rhole, H), (rhole, z_pu + pdp), (rpk, z_pu + pdp), (rpk, z_pu), (rb, z_pu)]
    pb.poly(sk, [(r, z + z0) for r, z in prof], "p", ("r", "z"))
    pb.revolve(b, sk, "Nut")
    # three press pads in the washer pocket (first at key azimuth + 60), pattern 3 x 120 deg
    arc = g("nut.pad_arc")
    sk = pb.sketch(b, "PressPadProfile", "XY", pd.off(0, 0, z0 + z_pu, spin=th + 60.0))
    pb.poly(sk, [(q["nut_r_pad"], -arc / 2), (rpk + 0.5, -arc / 2), (rpk + 0.5, arc / 2), (q["nut_r_pad"], arc / 2)], "pp", ("r", "w"))
    pad = pb.pad(b, sk, pdp, "PressPad")
    ext.polar(pb, b, pad, int(g("nut.pad_count")), "PressPads")
    # anti-rotation tab at the key azimuth
    tw = g("nut.tab_width")
    sk = pb.sketch(b, "TabProfile", "XY", pd.off(0, 0, z0 + z_pu, spin=th))
    pb.poly(sk, [(q["nut_r_tab"], -tw / 2), (rpk + 0.5, -tw / 2), (rpk + 0.5, tw / 2), (q["nut_r_tab"], tw / 2)], "t", ("r", "w"))
    pb.pad(b, sk, pdp, "Tab")
    # dust skirt: flange ring (2 thick, ending at skirt_z_hi) and wall ring (skirt_rim wide, skirt_z_lo to skirt_z_hi)
    zl, zh, rs = g("nut.skirt_z_lo"), g("nut.skirt_z_hi"), q["nut_r_skirt"]
    sk = pb.sketch(b, "SkirtFlangeRing", "XY", pd.off(0, 0, z0 + zh - 2.0))
    pb.circle(sk, 0, 0, 2.0 * rs, "fo")
    pb.circle(sk, 0, 0, 2.0 * (rbody - 1.0), "fi")
    pb.pad(b, sk, 2.0, "SkirtFlange")
    sk = pb.sketch(b, "SkirtWallRing", "XY", pd.off(0, 0, z0 + zl))
    pb.circle(sk, 0, 0, 2.0 * rs, "wo")
    pb.circle(sk, 0, 0, 2.0 * (rs - g("nut.skirt_rim")), "wi")
    pb.pad(b, sk, zh - zl, "SkirtWall")
    # wings: one trapezoid plate in the radial plane at key + 90, thickness symmetric about that plane; pattern 2 x 180 deg
    span, wt, tipw = q["span"] / 2.0, g("wingnut.wing_thickness"), g("wingnut.wing_tip_width")
    wz0 = z0 + zh + 2.0
    a_w = th + 90.0
    ca, sa = math.cos(math.radians(a_w)), math.sin(math.radians(a_w))
    fr = ext.frame((-wt / 2 * sa, wt / 2 * ca, 0.0), (ca, sa, 0.0), (0.0, 0.0, 1.0))
    # the wing plane contains the Z axis: its sketch rides on the XZ Origin plane, offset by the global frame
    sk = ext.sketch_at(pb, b, "WingProfile", "XZ", fr)
    pb.poly(sk, [(rbody - 1.0, wz0), (span, H + z0 - tipw), (span, H + z0), (rbody - 1.0, H + z0)], "w", ("r", "z"))
    wing = pb.pad(b, sk, wt, "Wing")
    ext.polar(pb, b, wing, 2, "Wings")
    # tommy bosses: horizontal cylinders at key + 45 + 90 k, pattern 4 x 90 deg; sockets cut from the boss end
    bo = g("nut.tommy_boss_od") / 2.0
    hr_bot = g("nut.tommy_hole_bottom_r") + q["dr"]
    hd = g("nut.tommy_hole_depth")
    zb = z0 + (zh + H) / 2.0
    a0 = th + 45.0
    sk = ext.sketch_at(pb, b, "TommyBossProfile", "XY", ext.radial_frame(a0, rbody - 1.0, zb))
    pb.circle(sk, 0, 0, 2.0 * bo, "bs")
    boss = pb.pad(b, sk, hr_bot + hd - rbody + 1.0, "TommyBoss")
    ext.polar(pb, b, boss, int(g("nut.tommy_hole_count")), "TommyBosses")
    sk = ext.sketch_at(pb, b, "TommyHoleProfile", "XY", ext.radial_frame(a0, hr_bot + hd + 1.0, zb))
    pb.circle(sk, 0, 0, g("nut.tommy_hole_dia"), "th")
    hole = pb.pocket(b, sk, hd + 1.0, "TommyHole")
    ext.polar(pb, b, hole, int(g("nut.tommy_hole_count")), "TommyHoles")
    # internal thread: male stud at the fit dimensions, one OCCT tool (same construction as the primitive)
    P = g("thread.pitch")
    tq = {"P": P, "tanf": math.tan(math.radians(g("thread.flank_deg"))), "r_c": q["nut_r_crest"], "r_root": q["nut_r_bore"], "r_pitch": q["r_maj"] - g("chain.h") / 2.0}
    tq["crest_flat"] = (P / 2.0 - g("fit.g_a")) - 2.0 * (tq["r_pitch"] - tq["r_c"]) * tq["tanf"]
    hw_cap = g("thread.tool_groove_fraction") * P / 2.0
    r_in = tq["r_c"] - (hw_cap - m.groove_hw(tq, tq["r_c"])) / tq["tanf"]
    hw_root = m.groove_hw(tq, tq["r_root"])
    z_run = q["rim_z"] - g("thread.run_turns") * P
    z_lo = z_run + P / 2.0 + P * math.floor((z0 - P - z_run - P / 2.0) / P)
    z_end = z0 + z_pu - m.groove_hw(tq, tq["r_c"])
    stud = m.C.thread_ridge_stud([(r_in, -hw_cap), (tq["r_root"], -hw_root), (tq["r_root"], hw_root), (r_in, hw_cap)], P, z_lo, z_end)
    pb.tool(b, stud, "Thread")
    pb.save()


pd.run(main)
