"""te_jaw_coupling (6, aluminium hubs with elastomer spider, D25 x 30, ASSUMED te_box.coupling_*) as PartDesign Bodies, Step 12.6.4 lane B1. Bought.
Envelope solid: Hub (D25, r te_box.coupling_r 220.83 to 250.83), Stub bore (D12, 15 deep from the stub end: stub end at 230.83, 10 engaged), Motor bore
(drill D8 for the NEMA 23, iris D5 for the NEMA 17, te_box.coupling_bores_*; 15 deep from the motor end). Bores line to line with the shafts.
Lobe frame, Body.Placement = lobe azimuth. rotates true about its own radial axis, per instance spin_axis (amendment 12.6.4 P4a).
Run: freecadcmd build_parts/pd_te_jaw_coupling.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b1_common as C  # noqa: E402  (sets STEP8_PD_DIR before step8pd)
import step8pd as pd  # noqa: E402

PART = "te_jaw_coupling"
FEATS = ["Hub", "Stub bore", "Motor bore"]


def ids(d):
    return [(f"{PART}_{s}_{int(a)}", s, a) for a in d["lobes"] for s in ("drill", "iris")]


def reference(d, s):
    z = d["z_stub"][s]
    r0, r1 = d["cpl_r"]
    sb, mb = d["cpl_bores"][s]
    sp = d["coupling_split"]
    sol = C.cyl_x(d["cpl_d"], r0, r1, 0.0, z).cut(C.cyl_x(sb, r0 - 1, r0 + sp, 0.0, z)).cut(C.cyl_x(mb, r1 - sp, r1 + 1, 0.0, z))
    return sol.removeSplitter().Solids[0]


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc



def main():
    p = C.params()
    d = C.dims(p)
    pb = pd.PartBuild(PART, {i: FEATS for i, _, _ in ids(d)})
    C.preflight_check(pb, {i: C.rotated(reference(d, s), a) for i, s, a in ids(d)}, FEATS)
    with C.dup_labels():
        new_doc(pb)
        for iid, s, a in ids(d):
            z = d["z_stub"][s]
            r0, r1 = d["cpl_r"]
            sb, mb = d["cpl_bores"][s]
            b = pb.body(iid, pd.azimuth(a))
            sk = pb.sketch(b, "HubSection", "YZ", pd.off(0, 0, r0))
            pb.circle(sk, 0.0, z, d["cpl_d"], "hub")
            C.lab(pb.pad(b, sk, r1 - r0, "Hub"), "Hub")
            sk = pb.sketch(b, "StubBoreCentre", "YZ", pd.off(0, 0, r0, flip=True))     # flipped: normal -r, the hole cuts toward +r
            pb.circle(sk, 0.0, z, sb, "stub_bore")
            C.lab(pb.hole(b, sk, sb, "StubBore", depth=d["coupling_split"]), "Stub bore")
            sk = pb.sketch(b, "MotorBoreCentre", "YZ", pd.off(0, 0, r1))
            pb.circle(sk, 0.0, z, mb, "motor_bore")
            C.lab(pb.hole(b, sk, mb, "MotorBore", depth=d["cpl_l"] - d["coupling_split"]), "Motor bore")
        pb.save()
    C.write_record(PART, {
        "module": "build_parts/pd_te_jaw_coupling.py", "make": "bought", "material": "aluminium / elastomer", "density_key": "aluminium", "rotates": True,
        "features": FEATS, "ids": [i for i, _, _ in ids(d)],
        "mass_basis": "envelope volume x 2.70 g/cm3 aluminium (ASSUMED; spider not separated)",
        "instance_extra": {i: {"set": s, "lobe_deg": a, "bores": d["cpl_bores"][s], "spin_axis": C.spin_axis(a, d["z_stub"][s])} for i, s, a in ids(d)},
        "purchase": "6 jaw couplings D25 x 30: 3 bored 12-8 (NEMA 23), 3 bored 12-5 (NEMA 17) (ASSUMED; listed for the 12.6.8 buy-list walk, not decided)"})


pd.run(main)
