"""te_planet_pin_out: 3 ISO 8734 m6 Ø20 x 45 output planet pins (hardened), top flush with te_carrier_out_top at te_psru.pin_out_top_z (LR2 F4).

Run: freecadcmd build_parts/pd_te_planet_pin_out.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_planet_pin_out"



def spec(p):

    d, l, z1 = B.g(p, "te_psru.pin_out_d"), B.g(p, "te_psru.pin_out_l"), B.g(p, "te_psru.pin_out_top_z")

    r, th = B.g(p, "te_psru.centre_out"), B.g(p, "te_psru.planet_theta_out")

    out = []

    for k, t in enumerate(th):

        x, y = B.polar(r, t)

        out.append({"id": f"te_planet_pin_out_{'abc'[k]}", "placement": (x, y, 0.0), "ref": B.cyl_z(d / 2.0, z1 - l, z1, x, y),

                    "ops": [{"label": "pin", "kind": "pad", "off": {"n": z1 - l}, "circles": [(0.0, 0.0, d, "pin")], "len": l}]})

    return out, {"make": "bought", "material": "steel", "rotates": True, "record": {"d": d, "l": l, "z": [z1 - l, z1], "r": r, "theta": th},

                 "stock": "ISO 8734 m6 20 x 45, hardened"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_planet_pin_out.py")

    B.write_record(PART, meta)





pd.run(main)

