"""Holder as a PartDesign Body (Step 8.75 pilot), at the CURRENT geometry (collar.od 181.3176 since D-1, Design Note 63 (m); was 152.4). Cone half-angle is the named constraint cone_alpha (8.75.8c; r at the cone top follows). Feature tree: Revolution of the tube / cone / flange
half-section; Pad key; Pad collar ring (annulus of two circles); Pocket index notch; Pocket collet-key notch; Hole 4 x (D6.6 counterbore over D5 insert bore).
All values from step8lib derived() as holder.step8_holder. Body.Placement identity (jig frame); heights in the sketch offsets.
Run: freecadcmd build_parts/pd_holder.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {"holder": ["Tube", "Key", "Collar", "IndexNotch", "ColletKeyNotch", "InsertHoles"]}


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    ref, rec = pd.load_module("holder").step8_holder(p)
    pb = pd.PartBuild("holder", FEATS)
    pb.preflight({"holder": ref})
    zb, Lh, tf, zt = q["hold_bot"], q["holder_L"], g("holder.flange_thickness"), q["hold_top_rel"]
    r_od, r_cb, r_ct, r_fl, Lc = q["r_hold"], q["r_cb"], q["r_ct"], q["r_fl"], q["Lc"]
    th, ct = q["key_az"], g("collar.thickness")
    b = pb.body("holder")
    sk = pb.sketch(b, "TubeProfile", "XZ")
    prof = [(r_cb, 0), (r_od, 0), (r_od, Lh), (r_fl, Lh), (r_fl, Lh + tf), (r_od, Lh + tf), (r_od, zt), (r_ct, zt), (r_ct, Lc)]
    ids = pb.poly(sk, [(r, z + zb) for r, z in prof], "p", ("r", "z"), free=("p8_r",))     # p8_r follows from the named cone angle
    pb.angle_to_axis(sk, ids[-1], 2, g("cone.alpha"), "cone_alpha")                          # closing line P8-P0 = the inner cone, half-angle to the V axis
    pb.revolve(b, sk, "Tube")
    kh, kl = g("holder.key_height"), g("holder.key_length")
    sk = pb.sketch(b, "KeyProfile", "XY", pd.off(0, 0, zb, spin=th))
    pb.poly(sk, [(r_od - 1.0, -q["key_w_holder"] / 2), (r_od + kh, -q["key_w_holder"] / 2), (r_od + kh, q["key_w_holder"] / 2), (r_od - 1.0, q["key_w_holder"] / 2)], "k", ("r", "w"))
    pb.pad(b, sk, kl, "Key")
    sk = pb.sketch(b, "CollarRing", "XY", pd.off(0, 0, zb + zt))
    pb.circle(sk, 0, 0, g("collar.od"), "od")
    pb.circle(sk, 0, 0, g("collar.id"), "id")
    pb.pad(b, sk, ct, "Collar")
    nw, nd = g("holder.index_notch_width"), g("holder.index_notch_depth")
    sk = pb.sketch(b, "IndexNotchProfile", "XY", pd.off(0, 0, zb + Lh + tf + 1.0, spin=-th))
    pb.poly(sk, [(r_fl - nd, -nw / 2), (r_fl + 1.0, -nw / 2), (r_fl + 1.0, nw / 2), (r_fl - nd, nw / 2)], "n", ("r", "w"))
    pb.pocket(b, sk, tf + 2.0, "IndexNotch")
    sk = pb.sketch(b, "ColletKeyNotchProfile", "XY", pd.off(0, 0, zb + 8.0, spin=q["collet_key_az"]))
    pb.poly(sk, [(r_cb - 1.0, -5.0), (r_od + 1.0, -5.0), (r_od + 1.0, 5.0), (r_cb - 1.0, 5.0)], "c", ("r", "w"))
    pb.pocket(b, sk, 9.0, "ColletKeyNotch")
    n, rc = g("holder.insert_count"), g("holder.insert_circle_radius")
    sk = pb.sketch(b, "InsertCentres", "XY", pd.off(0, 0, zb + zt + ct))
    for k in range(n):
        a = math.radians(360.0 / n * (k + 0.5))
        pb.circle(sk, rc * math.cos(a), rc * math.sin(a), g("holder.insert_dia"), f"i{k}")
    pb.hole(b, sk, g("holder.insert_dia"), "InsertHoles", depth=ct + g("holder.insert_depth"), cbore=(g("collar.hole_dia"), ct))
    pb.save()


pd.run(main)
