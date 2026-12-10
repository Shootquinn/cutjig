"""te_dowel_iris_flange: 6 vertical Ø4 x 12 torque dowels, iris flange disc to iris bevel ledge, r 120 at 30 + 60n deg (LR2 F5).

Run: freecadcmd build_parts/pd_te_dowel_iris_flange.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_dowel_iris_flange"



def spec(p):

    d, l, r = B.g(p, "te_bevel.iris_flange_dowel_d"), B.g(p, "te_bevel.iris_flange_dowel_l"), B.g(p, "te_bevel.iris_flange_dowel_r")

    th, db = B.g(p, "te_bevel.iris_flange_dowel_theta"), B.g(p, "te_bevel.iris_flange_dowel_depth_bevel")

    z0 = B.g(p, "te_bevel.iris_flange_disc_z")[0] - db

    out = []

    for t in th:

        x, y = B.polar(r, t)

        out.append({"id": f"te_dowel_iris_flange_{int(round(t)):03d}", "placement": (x, y, 0.0), "ref": B.cyl_z(d / 2.0, z0, z0 + l, x, y),

                    "ops": [{"label": "dowel", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, d, "dowel")], "len": l}]})

    return out, {"make": "bought", "material": "steel", "rotates": True, "record": {"d": d, "l": l, "r": r, "theta": th, "z": [z0, z0 + l]},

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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_dowel_iris_flange.py")

    B.write_record(PART, meta)





pd.run(main)

