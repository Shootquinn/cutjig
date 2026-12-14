"""te_stub_shaft (6: 3 drill D12 ground bar with D3 cross hole; 3 iris D8 case-hardened chrome rod, ground flat only, no cross hole, 12.7 lane 10
Quinn ruling 2026-12-13; all sawn to 93.11) as PartDesign Bodies, Step 12.6.4 lane B1. Lobe frame (x = r, y = t, z = z_F),
Body.Placement = lobe azimuth. One drill-set and one iris-set stub per lobe, on the pinion axes z_F te_bevel.apex_z_drill / apex_z_iris.
Tree: Shaft (D te_pinion.shaft_d, r te_pinion.shaft_r 137.72 to 230.83, Pad from a YZ sketch); Cross pin hole (D te_pinion.cross_pin_d 3 at
r te_pinion.cross_pin_r 173.08, 35.36 from the toe end, axis along t; axial location only);
Flat (C2-1 free-body fix: te_pinion.shaft_flat_depth 1.0 over te_pinion.shaft_flat_r 137.72 to 168.83, across-flat 11.0; clocked to face +z_F, normal 90 deg
from the cross pin axis, on all six; the pinion D bore takes the mesh torque over the tooth band; cross pin and bushing journals stay on round bar; drilled through at assembly with the pinion hub). rotates true: the stub turns about
its own radial axis, given per instance as spin_axis [[point], [dir]] in z_F (amendment 12.6.4 P4a).
Run: freecadcmd build_parts/pd_te_stub_shaft.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b1_common as C  # noqa: E402  (sets STEP8_PD_DIR before step8pd)
import step8pd as pd  # noqa: E402

PART = "te_stub_shaft"
FEATS_S = {"drill": ["Shaft", "Flat", "Cross pin hole"], "iris": ["Shaft", "Flat"]}


def feats(d):
    return {i: FEATS_S[s] for i, s, _ in ids(d)}


def ids(d):
    return [(f"{PART}_{s}_{int(a)}", s, a) for a in d["lobes"] for s in ("drill", "iris")]


def reference(d, s):
    z, sd, fd = d["z_stub"][s], d["shaft_d_s"][s], d["flat_depth_s"][s]
    sh = C.cyl_x(sd, d["shaft_r"][0], d["shaft_r"][1], 0.0, z)
    top = z + sd / 2
    sh = sh.cut(C.box(d["flat_r"][0] - 1.0, d["flat_r"][1], -sd, sd, top - fd, top + 1.0))
    return sh.cut(C.cyl_y(d["xpin_d"], -sd, sd, d["xpin_r"], z)) if d["xpin_s"][s] else sh


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc



def main():
    p = C.params()
    d = C.dims(p)
    pb = pd.PartBuild(PART, feats(d))
    C.preflight_check(pb, {i: C.rotated(reference(d, s), a) for i, s, a in ids(d)}, feats(d))
    with C.dup_labels():
        new_doc(pb)
        for iid, s, a in ids(d):
            z, sd, fd = d["z_stub"][s], d["shaft_d_s"][s], d["flat_depth_s"][s]
            b = pb.body(iid, pd.azimuth(a))
            sk = pb.sketch(b, "ShaftSection", "YZ", pd.off(0, 0, d["shaft_r"][0]))
            pb.circle(sk, 0.0, z, sd, "shaft")
            C.lab(pb.pad(b, sk, d["shaft_r"][1] - d["shaft_r"][0], "Shaft"), "Shaft")
            top = z + sd / 2                    # flat clocked to face +z_F: normal (0, 0, 1), 90 deg from the cross pin axis (t), same on all six
            sk = pb.sketch(b, "FlatOutline", "XY", pd.off(0, 0, top))
            pb.poly(sk, [(d["flat_r"][0] - 1.0, -sd), (d["flat_r"][1], -sd), (d["flat_r"][1], sd), (d["flat_r"][0] - 1.0, sd)], "f", ("r", "t"))
            C.lab(pb.pocket(b, sk, fd, "Flat"), "Flat")
            if d["xpin_s"][s]:                  # drill set only; the hardened D8 iris rod is not drilled (te_pinion.torque_iris)
                sk = pb.sketch(b, "CrossPinCentre", "XZ", pd.off(0, 0, sd / 2 + 1.0))
                pb.circle(sk, d["xpin_r"], z, d["xpin_d"], "xpin")
                C.lab(pb.hole(b, sk, d["xpin_d"], "CrossPinHole"), "Cross pin hole")
        pb.save()
    C.write_record(PART, {
        "module": "build_parts/pd_te_stub_shaft.py", "make": "cut", "material": "steel", "density_key": "steel", "rotates": True,
        "features": FEATS_S["drill"], "ids": [i for i, _, _ in ids(d)],
        "make_detail": "D3 cross hole drilled through pinion hub and stub together at subassembly (drill press, D flat down on parallels, toes flush; "
                       "the printed D3 hub hole is the guide), before the stub goes into the box (te_pinion.cross_pin_route; agreed with lane C2). "
                       "Stock: unhardened ground D12 bar (a hardened linear shaft cannot be drilled); deburr the sawn ends. Iris set (12.7 lane 10, Quinn ruling 2026-12-13): "
                       "Quinn's on-hand D8 case-hardened chrome rod, cut with an abrasive disc, flat 0.67 deep ground on the bench grinder, no cross hole; "
                       "torque by the flat, pinion located by the flat end and the bushing flange, stub by the coupler clamp",
        "instance_extra": {i: {"set": s, "shaft_d": d["shaft_d_s"][s], "flat_depth": round(d["flat_depth_s"][s], 4), "cross_hole": d["xpin_s"][s],
                               "features": FEATS_S[s], "lobe_deg": a, "axis_z_F": d["z_stub"][s], "spin_axis": C.spin_axis(a, d["z_stub"][s])} for i, s, a in ids(d)},
        "note": "drill: ground D12 bar, saw 93.11 (te_pinion.shaft_l); flat 1.0 deep r 137.72 to 168.83 facing +z_F (normal 0, 0, 1), milled; D3 cross hole (axial location only) at r 173.08 = 35.36 from the toe end, axis along t, drilled at assembly through the pinion hub; iris: D8 hardened chrome rod 93.11, flat 0.67 deep same band, no cross hole"})


pd.run(main)
