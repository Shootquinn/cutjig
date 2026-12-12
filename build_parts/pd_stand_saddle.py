"""stand_saddle_plus and stand_saddle_minus as PartDesign Bodies (Step 8.75, DN 63 (aa), saddle 2). Printed CF-PC halves on the stem side faces, jig frame, Body.Placement identity.
Feature tree per Body: Pad Cheek (7 thick on the stem side face with the top rail, YZ sketch); Pocket Windows (two lightening windows); Hole BoltHoles (3 x D6.6 along x);
Pad RibA and RibB (XZ sketches, y bands +-6.9 to 12.9); Pad WallA and WallB (tower side walls, plan sketch); Pad GuideFloor; Pad Roof; Boolean ArcCut (OCCT cylinder r saddle.arc_r from z 79.5, the one tool
shape: the tower inner faces follow the plinth); Pocket ScrewSlot; Pad DetentBump; Pad KeyPeg (+x half only). The -x half is the mirror (every x negated), no peg.
Run: freecadcmd build_parts/pd_stand_saddle.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

COMMON = ["Cheek", "Windows", "BoltHoles", "RibA", "RibB", "WallA", "WallB", "GuideFloor", "Roof", "ArcCut", "ScrewSlot", "DetentBump"]
FEATS = {"stand_saddle_plus": COMMON + ["KeyPeg"], "stand_saddle_minus": COMMON}


def half(pb, b, s, g, with_peg):
    """s = +1 for the +x half, -1 for the mirror. x of every sketch point is multiplied by s."""
    x0, x1, y0, y1, z0, z1 = g("saddle.cheek")
    y_stop, z_stop = g("saddle.cheek_stop")
    # cheek on the stem side face: YZ sketch (x_sk = y, y_sk = z), pad along +x from the inner face (+x half) or from the outer face (-x half)
    xs = x0 if s > 0 else -x1
    sk = pb.sketch(b, "CheekProfile", "YZ", pd.off(0, 0, xs))
    pb.poly(sk, [(y0, z0), (y1, z0), (y1, z_stop), (y_stop, z_stop), (y_stop, z1), (y0, z1)], "c", ("y", "z"))
    pb.pad(b, sk, x1 - x0, "Cheek")
    # lightening windows: from 1 mm outside the outer face to 1 mm inside the inner face, as the primitive tool
    wz0, wz1 = g("saddle.cheek_window_z")
    xp = x1 + 1.0 if s > 0 else -(x0 - 1.0)
    sk = pb.sketch(b, "WindowProfiles", "YZ", pd.off(0, 0, xp))
    for k, (a, c) in enumerate(g("saddle.cheek_windows")):
        pb.poly(sk, [(a, wz0), (c, wz0), (c, wz1), (a, wz1)], f"w{k}_", ("y", "z"))
    pb.pocket(b, sk, x1 - x0 + 2.0, "Windows")
    sk = pb.sketch(b, "BoltCentres", "YZ", pd.off(0, 0, xp))
    for k, y in enumerate(g("saddle.bolt_y")):
        pb.circle(sk, y, g("saddle.bolt_z"), g("saddle.bolt_hole_d"), f"h{k}")
    pb.hole(b, sk, g("saddle.bolt_hole_d"), "BoltHoles", depth=x1 - x0 + 2.0)
    # gusset ribs: XZ sketch (x_sk = x, y_sk = z); the plane sits at the +y face of the band (n = -y), the pad runs toward -y
    w0, w1 = g("saddle.wall_y")
    rib = [(s * a, c) for a, c in g("saddle.rib_xz")]
    for lab, ypl in (("RibA", w1), ("RibB", -w0)):
        sk = pb.sketch(b, lab + "Profile", "XZ", pd.off(0, 0, -ypl))
        pb.poly(sk, rib, lab[-1].lower(), ("x", "z"))
        pb.pad(b, sk, w1 - w0, lab)
    tx0, tx1, tz0, tz1 = g("saddle.tower")
    fz0, fz1 = g("saddle.floor_z")
    gz0, gz1 = g("saddle.guide_z")
    for lab, (a, c) in (("WallA", (w0, w1)), ("WallB", (-w1, -w0))):
        sk = pb.sketch(b, lab + "Plan", "XY", pd.off(0, 0, tz0))
        pb.poly(sk, [(s * tx0, a), (s * tx1, a), (s * tx1, c), (s * tx0, c)], lab[-1].lower(), ("x", "y"))
        pb.pad(b, sk, tz1 - tz0, lab)
    for lab, zp, ln in (("GuideFloor", fz0, fz1 - fz0), ("Roof", gz1, tz1 - gz1)):
        sk = pb.sketch(b, lab + "Plan", "XY", pd.off(0, 0, zp))
        pb.poly(sk, [(s * tx0, -w1), (s * tx1, -w1), (s * tx1, w1), (s * tx0, w1)], lab[0].lower(), ("x", "y"))
        pb.pad(b, sk, ln, lab)
    # tower inner faces follow the plinth: one OCCT cylinder tool (a sketch arc would do; the tool keeps the primitive's cut exact)
    pb.tool(b, L.cyl(L.V(0, 0, tz0 + 0.5), L.V(0, 0, 1), g("saddle.arc_r"), 40.0), "ArcCut")
    sx0, sx1, sy0, sy1, sz0, sz1 = g("saddle.slot")
    sk = pb.sketch(b, "ScrewSlotPlan", "XY", pd.off(0, 0, sz1))
    pb.poly(sk, [(s * sx0, sy0), (s * sx1, sy0), (s * sx1, sy1), (s * sx0, sy1)], "s", ("x", "y"))
    pb.pocket(b, sk, sz1 - sz0, "ScrewSlot")
    bx, by, bd, bh = g("saddle.detent_bump")
    sk = pb.sketch(b, "DetentBumpPlan", "XY", pd.off(0, 0, gz0))
    pb.circle(sk, s * bx, by, bd, "bump")
    pb.pad(b, sk, bh, "DetentBump")
    if with_peg:
        px, py, pdia, pz0, pz1 = g("saddle.peg")
        sk = pb.sketch(b, "KeyPegPlan", "XY", pd.off(0, 0, pz0))
        pb.circle(sk, px, py, pdia, "peg")
        pb.pad(b, sk, pz1 - pz0, "KeyPeg")


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    SS = pd.load_module("stand_saddle")
    pb = pd.PartBuild("stand_saddle", FEATS)
    pb.preflight({"stand_saddle_plus": SS.half_plus(p), "stand_saddle_minus": SS.half_minus(p)})
    half(pb, pb.body("stand_saddle_plus"), 1.0, g, True)
    half(pb, pb.body("stand_saddle_minus"), -1.0, g, False)
    pb.save()


pd.run(main)
