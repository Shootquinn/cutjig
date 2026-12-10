"""te_ptfe_washer: PTFE thrust washers cut from sheet on hand (DN 32 (f)): aft (input spider top to aft wall, 0.20 running gap), bottom (plate top to output spider, 0.20 running gap), sun upper (+Z stop, input sun hub top to input spider underside).

Run: freecadcmd build_parts/pd_te_ptfe_washer.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_ptfe_washer"



def spec(p):

    t = B.g(p, "te_backcap.ptfe_t")

    (ai, ao), (bi, bo) = B.g(p, "te_backcap.ptfe_aft_d"), B.g(p, "te_backcap.ptfe_bottom_d")

    si, so, st = B.g(p, "te_sun.thrust_washer_upper")

    sz = B.g(p, "te_sun.socket_top_z")

    rows = (("aft", ai, ao, B.g(p, "te_psru.spider_in_z")[1], t), ("bottom", bi, bo, B.g(p, "te_psru.spider_out_z")[0] - 0.2 - t, t),

            ("sun_upper", si, so, sz, st))

    out = []

    for tag, di, do, z0, tt in rows:

        out.append({"id": f"te_ptfe_washer_{tag}", "ref": B.annulus_z(di / 2.0, do / 2.0, z0, z0 + tt),

                    "ops": [{"label": "washer", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, do, "od"), (0.0, 0.0, di, "id")], "len": tt}]})

    return out, {"make": "cut", "material": "PTFE", "rotates": True, "record": {"rows": [list(r) for r in rows]},

                 "stock": "PTFE sheet on hand (2.0; the sun upper washer needs 1.0, sheet thickness not on file)"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_ptfe_washer.py")

    B.write_record(PART, meta)





pd.run(main)

