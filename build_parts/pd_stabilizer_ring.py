"""Stabilizer ring as a PartDesign Body (Step 8.75.11, batch B4). 6061-T6 plate 20: annulus OD 330 / ID 200 (Pad of two circles), RollerPockets (Pocket, three
rectangles 36 wide from r 90 to r 112 at the column azimuths 150 / 30 / 270, full depth), then Hole features, each its own sketch of world-frame centres:
CarrierHoles 6 x D5 (ISO 7379 D5 shoulder, r 104, t +-23), LinkHoles 12 x D5.8 (link.socket_bolts), BracketHoles 18 x D5.5 (bottom-bracket M5, arm side
step8col.ARM_SIDE). No Boolean tool shape. Body.Placement identity; plate height is the sketch AttachmentOffset (Quinn's start pose).
Run: freecadcmd build_parts/pd_stabilizer_ring.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b4 as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"stabilizer_ring": ["Plate", "RollerPockets", "CarrierHoles", "LinkHoles", "BracketHoles"]}


def main():
    p = L.params()
    S = pd.load_module("stabilizer")
    C = S.C
    d = S.dims(p)
    pb = pd.PartBuild("stabilizer_ring", FEATS)
    pb.preflight({"stabilizer_ring": S.build_ring(p)})
    z0, t = d["z0"], d["t"]
    b = pb.body("stabilizer_ring")
    sk = pb.sketch(b, "PlateOutline", "XY", pd.off(0, 0, z0))
    pb.circle(sk, 0, 0, 2 * d["ro"], "od")
    pb.circle(sk, 0, 0, 2 * d["ri"], "id")
    pb.pad(b, sk, t, "Plate")
    top = pd.off(0, 0, z0 + t)
    sk = pb.sketch(b, "RollerPocketOutlines", "XY", top)
    for x in "abc":
        th = math.radians(C.COL[x])
        pts = [C.to_world(x, s, tt) for s, tt in ((d["ri"] - 10.0, -d["pk_hw"]), (d["pk_r"], -d["pk_hw"]), (d["pk_r"], d["pk_hw"]), (d["ri"] - 10.0, d["pk_hw"]))]
        pb.poly(sk, pts, f"pk{x}", ("x", "y"))
    pb.pocket(b, sk, t + 2.0, "RollerPockets")
    sk = pb.sketch(b, "CarrierCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world(x, d["cs_r"], sg * d["cs_t"]) for x in "abc" for sg in (-1, 1)], 5.0, "c")
    pb.hole(b, sk, 5.0, "CarrierHoles")
    sk = pb.sketch(b, "LinkCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world_xy(th, s, tt) for th in d["link_th"] for s, tt in C.LINK_BOLT_ST], d["sock_d"], "l")
    pb.hole(b, sk, d["sock_d"], "LinkHoles")
    sk = pb.sketch(b, "BracketCentres", "XY", top)
    ext.circles(pb, sk, [C.to_world(x, s, C.ARM_SIDE[x] * tt) for x in "abc" for s, tt in C.BOT_FOOT_ST], d["m5"], "m")
    pb.hole(b, sk, d["m5"], "BracketHoles")
    pb.save()


pd.run(main)
