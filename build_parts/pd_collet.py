"""collet as seven PartDesign Bodies (Step 8.75 B6). Long collets d 90 to 105 in the jig frame (bottom on the stand floor top), Body.Placement identity, heights in the
sketch frames. Chamfer c by the params rule with the 2.0 mm top-wall floor and a 1.0 mm bore lip (Design Note 63 (m), (p); build_parts/collet_family.step8_dims).
Feature tree per Body: Revolution Collet (outline with the lip arc); Pad Key (torque key at key az - 90); Pocket SlitTop + PolarPattern SlitsTop (6 x 60 deg, open at the top
face); Pocket SlitBottom + PolarPattern SlitsBottom (6 x 60 deg, open at the foot); Pocket ReliefTop + PolarPattern ReliefsTop and ReliefBottom + ReliefsBottom (D8 relief
holes at the slit ends); Pocket RimNotches (the family-index count of notches, one sketch with one rectangle each). No Boolean tool: every feature is a sketch feature.
Run: freecadcmd build_parts/pd_collet.py from the repo root."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b5a as ext5  # noqa: E402
import step8pd_ext_b6 as ext  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = ["Collet", "Key", "SlitTop", "SlitsTop", "SlitBottom", "SlitsBottom", "ReliefTop", "ReliefsTop", "ReliefBottom", "ReliefsBottom", "RimNotches"]


def main():
    p = L.params()
    g = lambda k: L.G(p, k)
    q = L.derived(p)
    cf = pd.load_module("collet_family")
    fam = cf.step8_family(p)                                   # [(id, solid, record)] primitive references, same params
    feats = {iid: list(FEATS) for iid, _s, _r in fam}
    pb = pd.PartBuild("collet", feats)
    pb.preflight({iid: s for iid, s, _r in fam})
    nseg = int(g("collet.segment_count"))
    w, rh, lig = g("collet.slit_width_seed"), g("collet.relief_hole_dia") / 2.0, g("collet.slit_ligament")
    offs = g("collet.notch_azimuth_offsets_deg")
    for iid, _s, rec in fam:
        d = rec["d"]
        Dm = cf.step8_dims(p, d)
        Lc, zf, r_base, r_b, lw, c = Dm["Lc"], Dm["zf"], Dm["r_base"], Dm["r_b"], Dm["lw"], Dm["c"]
        top = zf + Lc
        pbp, mid, pap, _cen = cf.step8_lip_points(Dm)
        b = pb.body(iid)
        # revolve outline: ledge, foot, cone, top face, chamfer, lip arc (pb -> pa), bore, seat; pins p<i>_r / p<i>_z, arc radius lip_r
        sk = pb.sketch(b, "ColletProfile", "XZ")
        outline = [(r_b - lw, zf), (r_base, zf), (Dm["r_top"], top), (r_b + c, top), pbp, pap, (r_b, zf + Dm["seat"]), (r_b - lw, zf + Dm["seat"])]
        ext.outline_arc(pb, sk, outline, 4, mid, "p", ("r", "z"), "lip_r")
        pb.revolve(b, sk, "Collet")
        # torque key: rectangle r_base - 1.5 to r_reg + slot depth - 0.4, width collet_key_w, 6 high, at key az - 90
        sk = pb.sketch(b, "KeyProfile", "XY", pd.off(0, 0, zf, spin=q["collet_key_az"]))
        pb.poly(sk, [(r_base - 1.5, -q["collet_key_w"] / 2), (q["r_reg"] + g("receiver.key_slot_depth") - 0.4, -q["collet_key_w"] / 2),
                     (q["r_reg"] + g("receiver.key_slot_depth") - 0.4, q["collet_key_w"] / 2), (r_base - 1.5, q["collet_key_w"] / 2)], "k", ("r", "w"))
        pb.pad(b, sk, 6.0, "Key")
        # slits: radial frame at the first azimuth of each kind (top-open at 15, bottom-open at 45), pocket through the wall from r_base + 1 to the inner ledge radius - 1
        r0 = r_b - lw - 1.0
        zc_top, zc_bot = zf + lig + rh, zf + Lc - lig - rh        # centre heights: top-open slits end low (7 above the foot), bottom-open end high
        count = nseg // 2
        for kind, az, zlo, zhi, zc in (("Top", 15.0, zc_top, top + 1.0, zc_top), ("Bottom", 15.0 + 360.0 / nseg, zf - 1.0, zc_bot, zc_bot)):
            sk = ext5.sketch_at(pb, b, f"Slit{kind}Profile", "XY", ext5.radial_frame(az, r_base + 1.0, 0.0))
            pb.poly(sk, [(zlo, -w / 2), (zhi, -w / 2), (zhi, w / 2), (zlo, w / 2)], "s", ("z", "t"))
            pk = pb.pocket(b, sk, r_base + 1.0 - r0, f"Slit{kind}")
            pb.polar(b, pk, count, f"Slits{kind}")
        for kind, az, zc in (("Top", 15.0, zc_top), ("Bottom", 15.0 + 360.0 / nseg, zc_bot)):
            sk = ext5.sketch_at(pb, b, f"Relief{kind}Profile", "XY", ext5.radial_frame(az, r_base + 2.0, 0.0))
            pb.circle(sk, zc, 0.0, 2.0 * rh, "rh")
            pk = pb.pocket(b, sk, r_base + 2.0 - r0, f"Relief{kind}")
            pb.polar(b, pk, count, f"Reliefs{kind}")
        # rim notches at key az + offsets[:family index], 3 deep, one rectangle per notch in one plan sketch
        idx = cf.family_index(p, d)
        nd, nw = g("collet.rim_notch_depth"), g("collet.rim_notch_width")
        sk = pb.sketch(b, "RimNotchProfile", "XY", pd.off(0, 0, top + 1.0))
        for k, a in enumerate(offs[:idx]):
            ext.rect_at(pb, sk, q["key_az"] + a, r_b - 1.0, r_base + 1.0, nw / 2.0, f"n{k}_", ("x", "y"))
        pb.pocket(b, sk, nd + 1.0, "RimNotches")
    pb.save()


pd.run(main)
