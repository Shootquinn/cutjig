"""Drill ring as a PartDesign Body (Step 8.75.11, batch B4). 6061-T6 plate 12: base disc r 230 with three lobes to r 262 (80 wide) at 90 / 210 / 330 deg and the
D260 clearance bore (one outline sketch, arcs and straight lobe sides, DoF 0), then five Hole features, each its own sketch of world-frame centres:
LinkHoles 12 x D5.8 (link.socket_bolts), PassHoles 3 x D29 (jack-screw nut pass, r 205), NutTaps 9 x D3.3 (M4 tap drill, PCD 38), BracketHoles 12 x D5.5
(top-bracket M5 clearance), BoxHoles 12 x D6.6 (drive support box, per lobe). No Boolean tool shape: every feature is a sketch feature.
Body.Placement identity (jig frame); the plate height is the sketch AttachmentOffset (ring z_S from Quinn's start pose).
Run: freecadcmd build_parts/pd_drill_ring.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b4 as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"drill_ring": ["Plate", "LinkHoles", "PassHoles", "NutTaps", "BracketHoles", "BoxHoles"]}


def main():
    p = L.params()
    R = pd.load_module("ring")
    C = R.C
    d = R.dims(p)
    pb = pd.PartBuild("drill_ring", FEATS)
    pb.preflight({"drill_ring": R.build_ring(p)})
    z0, t = d["z0"], d["t"]
    b = pb.body("drill_ring")
    sk = pb.sketch(b, "PlateOutline", "XY", pd.off(0, 0, z0))
    ext.lobed_outline(pb, sk, d["r_base"], d["r_lobe"], d["lobe_hw"], R.LOBE_THETA, "lobe")
    pb.circle(sk, 0, 0, 2 * d["bore"], "bore")
    pb.pad(b, sk, t, "Plate")
    top = pd.off(0, 0, z0 + t)
    link = [C.to_world_xy(th, s, tt) for th in d["link_th"] for s, tt in C.LINK_BOLT_ST]
    sk = pb.sketch(b, "LinkCentres", "XY", top)
    ext.circles(pb, sk, link, d["sock_d"], "l")
    pb.hole(b, sk, d["sock_d"], "LinkHoles")
    sk = pb.sketch(b, "PassCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world(x, d["rj"], 0.0) for x in "abc"], d["pass"], "j")
    pb.hole(b, sk, d["pass"], "PassHoles")
    sk = pb.sketch(b, "TapCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world(x, s, tt) for x in "abc" for s, tt in R.nut_screw_points(d, x)], d["tap5"], "n")
    pb.hole(b, sk, d["tap5"], "NutTaps")
    sk = pb.sketch(b, "BracketCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world(x, s, sg * tt) for x in "abc" for s, tt in C.TOP_FOOT_ST for sg in (-1, 1)], d["m5"], "m")
    pb.hole(b, sk, d["m5"], "BracketHoles")
    sk = pb.sketch(b, "BoxCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world_xy(th, r, tt) for th in R.LOBE_THETA for r, tt in d["box_pts"]], d["box_d"], "b")
    pb.hole(b, sk, d["box_d"], "BoxHoles")
    pb.save()


pd.run(main)
