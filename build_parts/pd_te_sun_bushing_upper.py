"""te_sun_bushing_upper: plain sintered bronze bushing 25 x 30 x 7 on the sun-shaft top journal, pressed into the te_spider_in underside counterbore z_F -26.20 to -19.20 (te_sun.bushing_upper, PSRU KP).

Run: freecadcmd build_parts/pd_te_sun_bushing_upper.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_sun_bushing_upper"



def spec(p):

    di, do, l = B.g(p, "te_sun.bushing_upper")

    z1 = B.g(p, "te_sun.clear_z_top")

    z0 = z1 - l

    return [{"id": PART, "ref": B.annulus_z(di / 2.0, do / 2.0, z0, z1),

             "ops": [{"label": "bushing", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, do, "od"), (0.0, 0.0, di, "id")], "len": l}]}], \

        {"make": "bought", "material": "sintered bronze", "rotates": True, "record": {"id": di, "od": do, "l": l, "z": [z0, z1]},

         "purchase": "plain sintered bronze bushing 25 x 30 x 7 (ISO 2795 form C 25 x 30 x 10 cut to 7 if 7 is not stocked)"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_sun_bushing_upper.py")

    B.write_record(PART, meta)





pd.run(main)

