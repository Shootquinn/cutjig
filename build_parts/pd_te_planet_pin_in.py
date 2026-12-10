"""te_planet_pin_in: 5 ISO 2338 m6 Ø16 x 40 input planet pins (unhardened), bottom at te_psru.pin_in_bottom_z, M4 tap drill Ø3.3 x 10 up the lower end (basement op, retainer screw).

Run: freecadcmd build_parts/pd_te_planet_pin_in.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_planet_pin_in"



TAP_DRILL = 3.3         # ISO 2306 M4 tap drill (key proposal te_psru.pin_in_tap_drill)





def spec(p):

    d, l, z0 = B.g(p, "te_psru.pin_in_d"), B.g(p, "te_psru.pin_in_l"), B.g(p, "te_psru.pin_in_bottom_z")

    r, th = B.g(p, "te_psru.centre_in"), B.g(p, "te_psru.planet_theta_in")

    tap_d, tap_l = B.g(p, "te_psru.pin_in_tap")

    out = []

    for k, t in enumerate(th):

        x, y = B.polar(r, t)

        iid = f"te_planet_pin_in_{'abcde'[k]}"

        ref = B.cyl_z(d / 2.0, z0, z0 + l, x, y).cut(B.cyl_z(TAP_DRILL / 2.0, z0, z0 + tap_l, x, y))

        out.append({"id": iid, "placement": (x, y, 0.0), "ref": ref, "ops": [

            {"label": "pin", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, d, "pin")], "len": l},

            {"label": "m4 tap hole", "kind": "hole", "off": {"n": z0, "flip": True}, "circles": [(0.0, 0.0, TAP_DRILL, "tap")], "dia": TAP_DRILL, "depth": tap_l}]})

    return out, {"make": "bought", "material": "steel", "rotates": True,

                 "record": {"d": d, "l": l, "z": [z0, z0 + l], "r": r, "theta": th, "tap": [tap_d, tap_l], "tap_drill": TAP_DRILL},

                 "stock": "ISO 2338 m6 16 x 40, unhardened", "make_detail": "drill 3.3 x 10 and tap M4 in the lower end (basement)"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_planet_pin_in.py")

    B.write_record(PART, meta)





pd.run(main)

