"""te_bushing (12, flanged bronze 12 x 16 x 10, flange 22 x 1.5, ASSUMED te_box.bushing_*) as PartDesign Bodies, Step 12.6.4 lane B1. Bought.
Two per bushing tube (LR2 F3): inner bushing flange r 177.33 to 178.83 (on the tube inner end; takes the pinion hub thrust), sleeve r 178.83 to 188.83;
outer bushing sleeve r 208.83 to 218.83, flange r 218.83 to 220.33. Sleeve OD in the D16 tube bore and ID on the D12 stub, both line to line.
Tree: Flange, Sleeve (Pads of annulus sketches on YZ planes). Lobe frame, Body.Placement = lobe azimuth.
Run: freecadcmd build_parts/pd_te_bushing.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b1_common as C  # noqa: E402  (sets STEP8_PD_DIR before step8pd)
import step8pd as pd  # noqa: E402

PART = "te_bushing"
FEATS = ["Flange", "Sleeve"]


def ids(d):
    return [(f"{PART}_{s}_{int(a)}_{e}", s, a, e) for a in d["lobes"] for s in ("drill", "iris") for e in ("in", "out")]


def spans(d, e):
    """(flange r0, r1), (sleeve r0, r1)."""
    t0, t1 = d["tube_r"]
    ft, L = d["bush_fl_t"], d["bush_l"]
    return ((t0 - ft, t0), (t0, t0 + L)) if e == "in" else ((t1, t1 + ft), (t1 - L, t1))


def reference(d, s, e):
    z = d["z_stub"][s]
    (f0, f1), (s0, s1) = spans(d, e)
    sol = C.cyl_x(d["bush_fl_d"], f0, f1, 0.0, z).fuse(C.cyl_x(d["bush_od"], s0, s1, 0.0, z))
    sol = sol.cut(C.cyl_x(d["bush_id"], min(f0, s0) - 1, max(f1, s1) + 1, 0.0, z)).removeSplitter()
    return sol.Solids[0]


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc



def main():
    p = C.params()
    d = C.dims(p)
    pb = pd.PartBuild(PART, {i: FEATS for i, _, _, _ in ids(d)})
    C.preflight_check(pb, {i: C.rotated(reference(d, s, e), a) for i, s, a, e in ids(d)}, FEATS)
    with C.dup_labels():
        new_doc(pb)
        for iid, s, a, e in ids(d):
            z = d["z_stub"][s]
            (f0, f1), (s0, s1) = spans(d, e)
            b = pb.body(iid, pd.azimuth(a))
            for lab, r0, r1, od in (("Flange", f0, f1, d["bush_fl_d"]), ("Sleeve", s0, s1, d["bush_od"])):
                sk = pb.sketch(b, lab + "Annulus", "YZ", pd.off(0, 0, r0))
                pb.circle(sk, 0.0, z, od, "od")
                pb.circle(sk, 0.0, z, d["bush_id"], "id")
                C.lab(pb.pad(b, sk, r1 - r0, lab), lab)
        pb.save()
    C.write_record(PART, {
        "module": "build_parts/pd_te_bushing.py", "make": "bought", "material": "bronze", "density_key": "bronze", "rotates": False,
        "features": FEATS, "ids": [i for i, _, _, _ in ids(d)],
        "instance_extra": {i: {"set": s, "lobe_deg": a, "end": e, "centre_r": d["bush_r"][0 if e == "in" else 1]} for i, s, a, e in ids(d)},
        "purchase": "12 + 2 spares, flanged bronze 12 x 16 x 10, flange 22 x 1.5 (ASSUMED; listed for the 12.6.8 buy-list walk, not decided)"})


pd.run(main)
