"""te_cross_pin: Ø3 x 28 steel pin, rod to iris flange hub (te_rod.cross_pin_*), axis x at z_F te_rod.cross_pin_z, centred, ends 1.0 inside the hub.
Run: freecadcmd build_parts/pd_te_cross_pin.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
PART = "te_cross_pin"

def spec(p):
    d, l, z = B.g(p, "te_rod.cross_pin_d"), B.g(p, "te_rod.cross_pin_l"), B.g(p, "te_rod.cross_pin_z")
    iid = PART
    return [{"id": iid, "ref": B.cyl_x(d, -l / 2.0, l / 2.0, 0.0, z),
             "ops": [{"label": "pin", "kind": "pad", "plane": "YZ", "off": {"n": -l / 2.0}, "circles": [(0.0, z, d, "pin")], "len": l}]}], \
        {"make": "bought", "material": "steel", "rotates": True, "record": {"d": d, "l": l, "z": z, "axis": "x"},
         "stock": "ISO 2338 / ISO 8734 dowel 3 x 28 (on hand or buy list)"}


def main():
    import FreeCAD as App
    p = B.params()
    insts, meta = spec(p)
    feats = {i["id"]: [op["label"] for op in i["ops"]] for i in insts}
    refs = {i["id"]: B.solid(i["ref"]) for i in insts}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    with B.dup_labels():
        for i in insts:
            B.build_ops(pb, i)
        pb.save()
    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_cross_pin.py")
    B.write_record(PART, meta)


pd.run(main)
