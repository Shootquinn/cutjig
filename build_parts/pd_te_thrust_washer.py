"""te_thrust_washer: planet thrust washers, PTFE cut from Quinn's sheet on hand (12.7 NEXT (2); was sintered bronze, bought), 1.0 thick, on the planet pins (BC C1 bands; IDs on the m6 dowel pins): output lower Ø40 and upper Ø28 on the Ø20 pins, input upper Ø30 and lower Ø22 on the Ø16 pins. The BC 1.0 sun thrust washer is deleted (cone seat, DN 32 (g); PSRU C2).

Run: freecadcmd build_parts/pd_te_thrust_washer.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_thrust_washer"



ROWS = (   # tag, stage, OD, z0 (BC member table; key te_psru.thrust_washers; PTFE from sheet, 12.7)

    ("out_lo", "out", 40.0, -102.30), ("out_hi", "out", 28.0, -72.30), ("in_hi", "in", 30.0, -27.20), ("in_lo", "in", 22.0, -57.20))

T = 1.0





def spec(p):

    out = []

    for tag, st, od, z0 in ROWS:

        d, r, th = B.g(p, f"te_psru.pin_{st}_d"), B.g(p, f"te_psru.centre_{st}"), B.g(p, f"te_psru.planet_theta_{st}")

        for k, t in enumerate(th):

            x, y = B.polar(r, t)

            out.append({"id": f"te_thrust_washer_{tag}_{'abcde'[k]}", "placement": (x, y, 0.0), "ref": B.annulus_z(d / 2.0, od / 2.0, z0, z0 + T, x, y),

                        "ops": [{"label": "washer", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, od, "od"), (0.0, 0.0, d, "id")], "len": T}]})

    return out, {"make": "cut", "material": "PTFE", "rotates": True,

                 "record": {"rows": [list(r) for r in ROWS], "t": T, "sun_thrust_washer": "deleted (cone seat)"},

                 "stock": "PTFE sheet on hand (Quinn), no purchase; sheet thickness not on file (model t 1.0)",
                 "make_detail": "16 discs cut from PTFE sheet (knife or punch): Ø40/20, Ø28/20 x 3 each, Ø30/16, Ø22/16 x 5 each"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_thrust_washer.py")

    B.write_record(PART, meta)





pd.run(main)

