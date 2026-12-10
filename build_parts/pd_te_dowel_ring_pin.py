"""te_dowel_ring_pin: 6 radial Ø4 x 12 PSRU ring anti-rotation pins, flush at the cup OD, 3 per ring (te_backcap.ring_pin_*).

Run: freecadcmd build_parts/pd_te_dowel_ring_pin.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_dowel_ring_pin"



def spec(p):

    d, l, depth = B.g(p, "te_backcap.dowel_ring_pin_d"), B.g(p, "te_backcap.dowel_ring_pin_l"), B.g(p, "te_backcap.dowel_ring_pin_hole_depth")

    r_out = B.g(p, "te_backcap.od") / 2.0

    out = []

    for z, tag in zip(B.g(p, "te_backcap.ring_pin_z"), ("out_", "in_")):

        for t in B.g(p, "te_backcap.ring_pin_theta"):

            iid = f"te_dowel_ring_pin_{tag}{int(round(t)):03d}"

            out.append({"id": iid, "placement": (0.0, 0.0, t), "ref": B.cyl_radial(d, r_out - l, r_out, z, t),

                        "ops": [{"label": "dowel", "kind": "pad", "plane": "YZ", "off": {"n": r_out - l}, "circles": [(0.0, z, d, "dowel")], "len": l}]})

    return out, {"make": "bought", "material": "steel", "rotates": True,

                 "record": {"d": d, "l": l, "hole_depth": depth, "r": [r_out - l, r_out], "z": [z for z, _ in zip(B.g(p, "te_backcap.ring_pin_z"), ("out_", "in_"))], "theta": B.g(p, "te_backcap.ring_pin_theta")},

                 "stock": "ISO 2338 m6 4 x 12"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_dowel_ring_pin.py")

    B.write_record(PART, meta)





pd.run(main)

