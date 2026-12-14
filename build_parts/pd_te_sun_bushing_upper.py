"""te_sun_bushing_upper: SpinCo SAE 841 flanged sintered bronze 1 x 1-1/4 x 1 in (Quinn's pick, 12.7 NEXT (2b)), sleeve cut to overall 11.8 (hacksaw + file),
pressed from the top into the te_spider_in D31.70 press bore, flange in the spider top recess D41.5 x 3.2 (te_sun.bushing_upper, _flange, _bore); the sun top journal runs in it.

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
    fd, ft = B.g(p, "te_sun.bushing_upper_flange")
    bd, rd, rdep = B.g(p, "te_sun.bushing_upper_bore")
    zt = B.g(p, "te_psru.spider_in_z")[1]
    z1 = zt - rdep + ft                     # flange top, 0.025 under the spider top face (recess floor zt - rdep)
    zf = z1 - ft                            # flange underside on the recess floor
    z0 = z1 - l                             # cut sleeve end
    ref = B.annulus_z(di / 2.0, do / 2.0, z0, zf).fuse(B.annulus_z(di / 2.0, fd / 2.0, zf, z1)).removeSplitter()
    return [{"id": PART, "ref": ref,
             "ops": [{"label": "bushing", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, do, "od"), (0.0, 0.0, di, "id")], "len": zf - z0},
                     {"label": "flange", "kind": "pad", "off": {"n": zf}, "circles": [(0.0, 0.0, fd, "fd"), (0.0, 0.0, di, "id")], "len": ft}]}], \
        {"make": "bought", "material": "sintered bronze", "rotates": True,
         "record": {"id": di, "od": do, "l_overall": l, "sleeve_l": l - ft, "flange": [fd, ft], "z": [z0, z1], "flange_z": [zf, z1],
                    "catalogue": {"id": [25.45, 25.48], "od": [31.80, 31.83], "l": 25.4, "flange": [41.275, 3.175], "grade": "SAE 841 oil-impregnated"},
                    "seat": {"bore_d": bd, "recess": [rd, rdep], "note": "press bore D31.70, 0.10..0.13 interference on the catalogue OD; OD modelled line-to-line on the bore (Orchestrator ruling 2026-12-13)"}},
         "make_detail": "Quinn cuts the 25.4 sleeve to 8.625 under the flange (overall 11.8) with a hacksaw, files the end square and deburrs the bore",
         "purchase": "SpinCo SAE 841 flanged sintered bronze bushing 1 x 1-1/4 x 1 in, flange 1-5/8 x 1/8 in (2-pack; Quinn buys it)"}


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

