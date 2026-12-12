"""saddle_bar_plus and saddle_bar_minus as PartDesign Bodies (Step 8.75, DN 63 (aa)). Printed CF-PC hand-slid hold-down bars, jig frame, Body.Placement identity.
Feature tree per Body: Pad Bar (XY rectangle, x tip to back, 7.6 thick); Pocket TipChamfers (XZ triangles, through the width); Pad Knob (outside the tower); Pocket Dimples (2 x D3.4 on the underside);
Pocket TapBore (D3.3, M4 self-tap, blind from the bar top). The -x bar is the mirror (every x negated). No OCCT tool shapes.
Run: freecadcmd build_parts/pd_saddle_bar.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"saddle_bar_{t}": ["Bar", "TipChamfers", "Knob", "Dimples", "TapBore"] for t in ("plus", "minus")}


def bar(pb, b, s, g):
    tip, back, hy, z0, z1, ch = g("saddle.bar")
    sk = pb.sketch(b, "BarPlan", "XY", pd.off(0, 0, z0))
    pb.poly(sk, [(s * tip, -hy), (s * back, -hy), (s * back, hy), (s * tip, hy)], "b", ("x", "y"))
    pb.pad(b, sk, z1 - z0, "Bar")
    # tip chamfers 1.5 top and bottom: triangles on an XZ plane at y = -(hy + 1), cut toward +y through the width (plane n = +(hy + 1))
    sk = pb.sketch(b, "TipChamferProfiles", "XZ", pd.off(0, 0, hy + 1.0))
    pb.poly(sk, [(s * tip, z0), (s * (tip + ch), z0), (s * tip, z0 + ch)], "lo", ("x", "z"))
    pb.poly(sk, [(s * tip, z1), (s * (tip + ch), z1), (s * tip, z1 - ch)], "hi", ("x", "z"))
    pb.pocket(b, sk, 2.0 * (hy + 1.0), "TipChamfers")
    k0, k1, ky0, ky1, kz0, kz1 = g("saddle.bar_knob")
    sk = pb.sketch(b, "KnobPlan", "XY", pd.off(0, 0, kz0))
    pb.poly(sk, [(s * k0, ky0), (s * k1, ky0), (s * k1, ky1), (s * k0, ky1)], "k", ("x", "y"))
    pb.pad(b, sk, kz1 - kz0, "Knob")
    dx0, dx1, dd, dh = g("saddle.bar_dimples")
    sk = pb.sketch(b, "DimpleCentres", "XY", pd.off(0, 0, z0 + dh))
    for k, xd in enumerate((dx0, dx1)):
        pb.circle(sk, s * xd, 0.0, dd, f"d{k}")
    pb.pocket(b, sk, dh, "Dimples")
    tx, td, th = g("saddle.bar_tap")
    sk = pb.sketch(b, "TapBorePlan", "XY", pd.off(0, 0, z1))
    pb.circle(sk, s * tx, 0.0, td, "tap")
    pb.pocket(b, sk, z1 - (z0 + th), "TapBore")


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    SS = pd.load_module("stand_saddle")
    pb = pd.PartBuild("saddle_bar", FEATS)
    pb.preflight({"saddle_bar_plus": SS.bar_plus(p), "saddle_bar_minus": SS.bar_minus(p)})
    bar(pb, pb.body("saddle_bar_plus"), 1.0, g)
    bar(pb, pb.body("saddle_bar_minus"), -1.0, g)
    pb.save()


pd.run(main)
