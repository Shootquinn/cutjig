"""T-frame joint brackets t_joint_0 (x > 30) and t_joint_1 (x < -30) as PartDesign Bodies (Step 8.75.11, B1a): bought 80/20 8020-14089 inside-corner bracket drawn as stock hardware.
Feature tree per Body: Pad Bracket (L-shaped plan outline, 6 plate thickness, 57 high); Hole StemHoles (4 x D6.6 through the stem-side leg, sketch on a YZ plane);
Hole CrossHoles (4 x D6.6 through the crossbar-side leg, sketch on an XZ plane). Body.Placement identity (jig frame); heights in the sketch offsets. No Boolean tool shapes.
Run: freecadcmd build_parts/pd_t_joint.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"t_joint_{i}": ["Bracket", "StemHoles", "CrossHoles"] for i in (0, 1)}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    FT = pd.load_module("frame_t")
    leg, pt, wd = FT.STOCK_BRK
    D, h = g("jig.datum_a_above_floor"), g("profile.height")
    z1 = D
    xl, yc = g("base.t_crossbar")
    yf = yc - h / 2.0                       # crossbar -y face
    hw = h / 2.0                            # stem half width
    zm = (D - h + z1) / 2.0
    lz0 = zm - wd / 2.0
    d = g("foot.m6_hole")
    pb = pd.PartBuild("t_joint", FEATS)
    pb.preflight({f"t_joint_{i}": FT.build_joint(p, sg) for i, sg in ((0, 1), (1, -1))})
    for i, sg in ((0, 1), (1, -1)):
        b = pb.body(f"t_joint_{i}")
        # L outline in plan (x, y): the stem leg on the stem side face, the crossbar leg on the crossbar -y face
        pts = [(sg * hw, yf), (sg * (hw + leg), yf), (sg * (hw + leg), yf - pt), (sg * (hw + pt), yf - pt), (sg * (hw + pt), yf - leg), (sg * hw, yf - leg)]
        if sg < 0:
            pts = pts[::-1]
        sk = pb.sketch(b, "Outline", "XY", pd.off(0, 0, lz0))
        pb.poly(sk, pts, "p", ("x", "y"))
        pb.pad(b, sk, wd, "Bracket")
        rows = (14.0, 14.0 + 29.2)
        # stem leg: holes along x, sketch on the YZ plane (x_sk = y, y_sk = z); the plane sits 1 mm outside the plate (tool of the primitive: 1 mm before, 8 long)
        xs = hw + pt + 1.0 if sg > 0 else -hw + 1.0
        sk = pb.sketch(b, "StemHoleCentres", "YZ", pd.off(0, 0, xs))
        for k, (a, dz) in enumerate([(a, dz) for a in rows for dz in (-FT.SLOT_HALF, FT.SLOT_HALF)]):
            pb.circle(sk, yf - a, zm + dz, d, f"s{k}")
        pb.hole(b, sk, d, "StemHoles", depth=pt + 2.0)
        # crossbar leg: holes along -y, sketch on the XZ plane (normal -y, x_sk = x, y_sk = z) at y = yf - pt - 1 cutting toward +y
        sk = pb.sketch(b, "CrossHoleCentres", "XZ", pd.off(0, 0, -(yf - pt - 1.0)))
        for k, (a, dz) in enumerate([(a, dz) for a in rows for dz in (-FT.SLOT_HALF, FT.SLOT_HALF)]):
            pb.circle(sk, sg * (hw + a), zm + dz, d, f"c{k}")
        pb.hole(b, sk, d, "CrossHoles", depth=pt + 2.0)
    pb.save()


pd.run(main)
