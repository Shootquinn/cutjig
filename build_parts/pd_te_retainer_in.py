"""te_retainer_in: 5 steel retainer discs Ø22 x 2 under the input pin lower ends, clamped by ISO 4762 M4 x 10 into the pin tap (BC C1).

Run: freecadcmd build_parts/pd_te_retainer_in.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_retainer_in"



OD, T, HOLE = 22.0, 2.0, 4.5     # BC C1 retainer; M4 clearance ISO 273 medium (key proposal te_psru.retainer_in)





def spec(p):

    z1, r, th = B.g(p, "te_psru.pin_in_bottom_z"), B.g(p, "te_psru.centre_in"), B.g(p, "te_psru.planet_theta_in")

    out = []

    for k, t in enumerate(th):

        x, y = B.polar(r, t)

        out.append({"id": f"te_retainer_in_{'abcde'[k]}", "placement": (x, y, 0.0), "ref": B.annulus_z(HOLE / 2.0, OD / 2.0, z1 - T, z1, x, y),

                    "ops": [{"label": "disc", "kind": "pad", "off": {"n": z1 - T}, "circles": [(0.0, 0.0, OD, "od"), (0.0, 0.0, HOLE, "hole")], "len": T}]})

    return out, {"make": "cut", "material": "steel", "rotates": True, "record": {"od": OD, "t": T, "hole": HOLE, "z": [z1 - T, z1]},

                 "make_detail": "cut and drill from 2 mm steel plate (basement)", "purchase": "2 mm steel plate if none on hand"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_retainer_in.py")

    B.write_record(PART, meta)





pd.run(main)

