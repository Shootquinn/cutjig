"""Load-cell enclosure loadcell_box as a PartDesign Body (Step 8.75.11, B1a): bought enclosure, walls 2.5. Feature tree: Pad Box (plan rectangle loadcell.box_xy on the plywood top, height loadcell.box[1]);
Pocket Cavity (inner rectangle, a closed void under the lid); Hole LampHole (D16 through the lid, from the top); Hole CableGland (D20.5 through the +x wall, sketch on a YZ plane);
Hole WoodScrews (4 x D4.5 through the floor, sketch inside the cavity). Body.Placement identity. No Boolean tool shapes.
Run: freecadcmd build_parts/pd_loadcell_box.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"loadcell_box": ["Box", "Cavity", "LampHole", "CableGland", "WoodScrews"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    S = pd.load_module("stand")
    ref, _ = S.build_box(p)
    x0, x1, y0, y1 = g("loadcell.box_xy")
    z0 = g("base.plywood")[2]
    h = g("loadcell.box")[1]
    w = S.BOX_WALL
    xc, yc = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    ld = g("loadcell.lamp_hole_d")
    _, d_ce, _ = g("loadcell.cable_entry")
    pb = pd.PartBuild("loadcell_box", FEATS)
    pb.preflight({"loadcell_box": ref})
    b = pb.body("loadcell_box")
    sk = pb.sketch(b, "Outline", "XY", pd.off(0, 0, z0))
    pb.poly(sk, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "o", ("x", "y"))
    pb.pad(b, sk, h, "Box")
    # cavity: sketch on the cavity ceiling, pocket down to the cavity floor (closed void)
    sk = pb.sketch(b, "CavityOutline", "XY", pd.off(0, 0, z0 + h - w))
    pb.poly(sk, [(x0 + w, y0 + w), (x1 - w, y0 + w), (x1 - w, y1 - w), (x0 + w, y1 - w)], "i", ("x", "y"))
    pb.pocket(b, sk, h - 2 * w, "Cavity")
    # lamp hole: from the lid top down through the lid and 1 mm into the cavity (tool of the primitive)
    sk = pb.sketch(b, "LampCentre", "XY", pd.off(0, 0, z0 + h))
    pb.circle(sk, xc, yc, ld, "lamp")
    pb.hole(b, sk, ld, "LampHole", depth=w + 1.0)
    # cable gland: YZ plane (x_sk = y, y_sk = z) at the outer face of the +x wall, cutting toward -x through the wall and 1 mm into the cavity
    sk = pb.sketch(b, "GlandCentre", "YZ", pd.off(0, 0, x1 + 1.0))
    pb.circle(sk, yc, z0 + h / 2.0, d_ce, "gland")
    pb.hole(b, sk, d_ce, "CableGland", depth=w + 2.0)
    # wood screws: sketch 1 mm above the cavity floor, through the floor and 1 mm below it
    sk = pb.sketch(b, "ScrewCentres", "XY", pd.off(0, 0, z0 + w + 1.0))
    k = 0
    for x in (x0 + S.SCREW_INSET, x1 - S.SCREW_INSET):
        for y in (y0 + w + 5.0, y1 - w - 5.0):
            pb.circle(sk, x, y, S.SCREW_D, f"w{k}")
            k += 1
    pb.hole(b, sk, S.SCREW_D, "WoodScrews", depth=w + 2.0)
    pb.save()


pd.run(main)
