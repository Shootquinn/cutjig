"""te_cross_pin: Ø3 x 28 steel dowels. Rod to iris flange hub (te_rod.cross_pin_*), axis x at z_F te_rod.cross_pin_z; and 3 drill pinion-to-stub pins (iris pins dropped 12.7 lane 10: hardened D8 iris stubs, flat only) (te_pinion.cross_pin_*), axis along t at r te_pinion.cross_pin_r on each stub axis (z_F te_bevel.apex_z_drill / apex_z_iris), centred, ends 1.0 inside the D30 hub. Instance spin_axis: z_F for the rod pin, the radial stub axis for the pinion pins (amendment 12.6.4 P4a).

Run: freecadcmd build_parts/pd_te_cross_pin.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "te_cross_pin"



def spec(p):

    d, l, z = B.g(p, "te_rod.cross_pin_d"), B.g(p, "te_rod.cross_pin_l"), B.g(p, "te_rod.cross_pin_z")

    out = [{"id": PART, "ref": B.cyl_x(d, -l / 2.0, l / 2.0, 0.0, z),

            "ops": [{"label": "pin", "kind": "pad", "plane": "YZ", "off": {"n": -l / 2.0}, "circles": [(0.0, z, d, "pin")], "len": l}]}]

    extra = {PART: {"spin_axis": [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]], "joint": "rod to iris flange hub"}}

    pd_, pl, pr = B.g(p, "te_pinion.cross_pin_d"), B.g(p, "te_pinion.cross_pin_l"), B.g(p, "te_pinion.cross_pin_r")

    zs = {"drill": B.g(p, "te_bevel.apex_z_drill"), "iris": B.g(p, "te_bevel.apex_z_iris")}

    sets = ("drill",) if "no cross hole" in str(B.g(p, "te_pinion.torque_iris")) else ("drill", "iris")   # 12.7 lane 10: hardened D8 iris stubs, no pin
    for s in sets:

        for a in B.g(p, f"te_pinion.azimuths_{s}"):

            iid = f"te_cross_pin_{s}_{int(round(a)):03d}"

            ur, ut = math.radians(a), math.radians(a + 90.0)             # body x = t (azimuth a + 90), body y = -r

            x0, y0 = pr * math.cos(ur) - pl / 2.0 * math.cos(ut), pr * math.sin(ur) - pl / 2.0 * math.sin(ut)

            import Part

            ref = Part.makeCylinder(pd_ / 2.0, pl, B.V(x0, y0, zs[s]), B.V(math.cos(ut), math.sin(ut), 0.0))

            out.append({"id": iid, "placement": (0.0, 0.0, a + 90.0), "ref": ref,

                        "ops": [{"label": "pin", "kind": "pad", "plane": "YZ", "off": {"n": -pl / 2.0}, "circles": [(-pr, zs[s], pd_, "pin")], "len": pl}]})

            extra[iid] = {"spin_axis": [[0.0, 0.0, zs[s]], [round(math.cos(ur), 12), round(math.sin(ur), 12), 0.0]], "joint": f"pinion {s} {a:g} to stub shaft"}

    return out, {"make": "bought", "material": "steel", "rotates": True, "instance_extra": extra,

                 "record": {"rod_pin": {"d": d, "l": l, "z": z, "axis": "x"}, "pinion_pins": {"d": pd_, "l": pl, "r": pr, "axis": "t", "z": zs, "sets": list(sets)}},

                 "stock": f"ISO 2338 / ISO 8734 dowel 3 x 28, {1 + 3 * len(sets)} off (on hand or buy list)"}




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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_te_cross_pin.py")

    B.write_record(PART, meta)





pd.run(main)

