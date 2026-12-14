"""te_jaw_coupling (part id kept; content = the 6 shaft couplings, 12.7 lane 10, Quinn ruling 2026-12-13) as PartDesign Bodies, Step 12.6.4 lane B1. Bought.
Drill set: uxcell 12-to-6 flexible coupling D25 x L30 (Quinn's cart), r te_box.coupling_r 220.83 to 250.83, stub bore D12 15 deep (stub end 230.83,
10 engaged), motor bore D6 (NEMA 23 shaft, DECLARED by the purchase) 15 deep. Iris set: Quinn's on-hand 5-to-8 flexible coupler, uxcell class D19 x L25
ASSUMED, r te_box.coupling_r_iris 220.83 to 245.83, stub bore D8 12.5 deep (10 engaged), motor bore D5 12.5 deep. Envelope solids: Hub, Stub bore,
Motor bore; bores line to line with the shafts.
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
    z, cs = d["z_stub"][s], d["cpl_s"][s]
    r0, r1 = cs["r"]
    sb, mb = d["cpl_bores"][s]
    sp = cs["split"]
    sol = C.cyl_x(cs["d"], r0, r1, 0.0, z).cut(C.cyl_x(sb, r0 - 1, r0 + sp, 0.0, z)).cut(C.cyl_x(mb, r1 - sp, r1 + 1, 0.0, z))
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
            z, cs = d["z_stub"][s], d["cpl_s"][s]
            r0, r1 = cs["r"]
            sb, mb = d["cpl_bores"][s]
            b = pb.body(iid, pd.azimuth(a))
            sk = pb.sketch(b, "HubSection", "YZ", pd.off(0, 0, r0))
            pb.circle(sk, 0.0, z, cs["d"], "hub")
            C.lab(pb.pad(b, sk, r1 - r0, "Hub"), "Hub")
            sk = pb.sketch(b, "StubBoreCentre", "YZ", pd.off(0, 0, r0, flip=True))     # flipped: normal -r, the hole cuts toward +r
            pb.circle(sk, 0.0, z, sb, "stub_bore")
            C.lab(pb.hole(b, sk, sb, "StubBore", depth=cs["split"]), "Stub bore")
            sk = pb.sketch(b, "MotorBoreCentre", "YZ", pd.off(0, 0, r1))
            pb.circle(sk, 0.0, z, mb, "motor_bore")
            C.lab(pb.hole(b, sk, mb, "MotorBore", depth=cs["l"] - cs["split"]), "Motor bore")
        pb.save()
    C.write_record(PART, {
        "module": "build_parts/pd_te_jaw_coupling.py", "make": "bought", "material": "aluminium", "density_key": "aluminium", "rotates": True,
        "features": FEATS, "ids": [i for i, _, _ in ids(d)],
        "mass_basis": "envelope volume x 2.70 g/cm3 aluminium (ASSUMED; flexible beam couplings, slots not modelled)",
        "instance_extra": {i: {"set": s, "lobe_deg": a, "bores": d["cpl_bores"][s], "od_l": [d["cpl_s"][s]["d"], d["cpl_s"][s]["l"]], "spin_axis": C.spin_axis(a, d["z_stub"][s])} for i, s, a in ids(d)},
        "purchase": "drill: 3 uxcell 12-to-6 flexible couplings D25 x L30 (Quinn's cart); iris: 3 5-to-8 flexible couplers on hand (Quinn ruling 2026-12-13; "
                    "D19 x L25 ASSUMED, not on file)"})


pd.run(main)
