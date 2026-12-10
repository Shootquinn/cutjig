"""te_race_ball: 74 steel balls Ø12.7 on Ø302 at the ball centre z_F te_race.centre_z (CD bearing, LR2 1). Spares (te_race.spares) are bought, not placed.

Run: freecadcmd build_parts/pd_te_race_ball.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_race_ball"



def spec(p):

    d, n, r, z = B.g(p, "te_race.ball_d"), B.g(p, "te_race.n_balls"), B.g(p, "te_race.apex_r"), B.g(p, "te_race.centre_z")

    out = []

    for k in range(n):

        th = 360.0 * k / n

        x, y = B.polar(r, th)

        import Part

        out.append({"id": f"te_race_ball_{k:02d}", "placement": (x, y, 0.0, z), "ref": Part.makeSphere(d / 2.0, B.V(x, y, z)),

                    "ops": [{"label": "ball", "kind": "sphere", "radius": d / 2.0}]})

    return out, {"make": "bought", "material": "steel", "rotates": True,

                 "record": {"d": d, "n": n, "pitch_r": r, "centre_z": z, "theta0_deg": 0.0, "spares": B.g(p, "te_race.spares")},

                 "stock": "steel ball 1/2 in (12.7) grade G25", "purchase": "74 + 8 spares unless on hand"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_race_ball.py")

    B.write_record(PART, meta)





pd.run(main)

