"""Writes the lane B2 pd_te_<part>.py scripts that share one main() shape (spec(p) -> instances, record meta). Run with plain python from the repo root."""

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]



HEAD = '''"""{doc}

Run: freecadcmd build_parts/{fname} from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK. Written by research/quinn/cr_scratch/step12.6.4_b2/gen_scripts.py."""

import math

import os

import sys



HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")

if HERE not in sys.path:

    sys.path.insert(0, HERE)

import te_b2_common as B  # noqa: E402



pd, common = B.pd, B.common

PART = "{part}"



'''

MAIN = '''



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

    meta.update(ids=[i["id"] for i in insts], features=feats[insts[0]["id"]], module="build_parts/pd_{part}.py")

    B.write_record(PART, meta)





pd.run(main)

'''



PARTS = {}



PARTS["te_cross_pin"] = ("te_cross_pin: Ø3 x 28 steel dowels. Rod to iris flange hub (te_rod.cross_pin_*), axis x at z_F te_rod.cross_pin_z; and 6 pinion-to-stub pins "

                         "(te_pinion.cross_pin_*), axis along t at r te_pinion.cross_pin_r on each stub axis (z_F te_bevel.apex_z_drill / apex_z_iris), centred, "

                         "ends 1.0 inside the D30 hub. Instance spin_axis: z_F for the rod pin, the radial stub axis for the pinion pins (amendment 12.6.4 P4a).", '''

def spec(p):

    d, l, z = B.g(p, "te_rod.cross_pin_d"), B.g(p, "te_rod.cross_pin_l"), B.g(p, "te_rod.cross_pin_z")

    out = [{"id": PART, "ref": B.cyl_x(d, -l / 2.0, l / 2.0, 0.0, z),

            "ops": [{"label": "pin", "kind": "pad", "plane": "YZ", "off": {"n": -l / 2.0}, "circles": [(0.0, z, d, "pin")], "len": l}]}]

    extra = {PART: {"spin_axis": [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]], "joint": "rod to iris flange hub"}}

    pd_, pl, pr = B.g(p, "te_pinion.cross_pin_d"), B.g(p, "te_pinion.cross_pin_l"), B.g(p, "te_pinion.cross_pin_r")

    zs = {"drill": B.g(p, "te_bevel.apex_z_drill"), "iris": B.g(p, "te_bevel.apex_z_iris")}

    for s in ("drill", "iris"):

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

                 "record": {"rod_pin": {"d": d, "l": l, "z": z, "axis": "x"}, "pinion_pins": {"d": pd_, "l": pl, "r": pr, "axis": "t", "z": zs}},

                 "stock": "ISO 2338 / ISO 8734 dowel 3 x 28, 7 off (on hand or buy list)"}

''')



PARTS["te_race_ball"] = ("te_race_ball: 74 steel balls Ø12.7 on Ø302 at the ball centre z_F te_race.centre_z (CD bearing, LR2 1). Spares (te_race.spares) are bought, not placed.", '''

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

''')



PARTS["te_planet_pin_in"] = ("te_planet_pin_in: 5 ISO 2338 m6 Ø16 x 40 input planet pins (unhardened), bottom at te_psru.pin_in_bottom_z, M4 tap drill Ø3.3 x 10 up the lower end (basement op, retainer screw).", '''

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

''')



PARTS["te_planet_pin_out"] = ("te_planet_pin_out: 3 ISO 8734 m6 Ø20 x 45 output planet pins (hardened), top flush with te_carrier_out_top at te_psru.pin_out_top_z (LR2 F4).", '''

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

''')





def radial_dowels(name, doc, dkey, lkey, depth_key, zs, thetas, stock):

    return (doc, f'''

def spec(p):

    d, l, depth = B.g(p, "{dkey}"), B.g(p, "{lkey}"), B.g(p, "{depth_key}")

    r_out = B.g(p, "te_backcap.od") / 2.0

    out = []

    for z, tag in {zs}:

        for t in {thetas}:

            iid = f"{name}_{{tag}}{{int(round(t)):03d}}"

            out.append({{"id": iid, "placement": (0.0, 0.0, t), "ref": B.cyl_radial(d, r_out - l, r_out, z, t),

                        "ops": [{{"label": "dowel", "kind": "pad", "plane": "YZ", "off": {{"n": r_out - l}}, "circles": [(0.0, z, d, "dowel")], "len": l}}]}})

    return out, {{"make": "bought", "material": "steel", "rotates": True,

                 "record": {{"d": d, "l": l, "hole_depth": depth, "r": [r_out - l, r_out], "z": [z for z, _ in {zs}], "theta": {thetas}}},

                 "stock": "{stock}"}}

''')





PARTS["te_dowel_barrel"] = radial_dowels("te_dowel_barrel", "te_dowel_barrel: 6 radial Ø4 x 45 dowels, cup wall and plate into the barrel, flush at the cup OD (te_backcap.dowel_barrel_*).",

                                         "te_backcap.dowel_barrel_d", "te_backcap.dowel_barrel_l", "te_backcap.dowel_barrel_hole_depth",

                                         '[(B.g(p, "te_backcap.dowel_barrel_z"), "")]', 'B.g(p, "te_backcap.dowel_barrel_theta")', "ISO 2338 m6 4 x 45")

PARTS["te_dowel_ring_pin"] = radial_dowels("te_dowel_ring_pin", "te_dowel_ring_pin: 6 radial Ø4 x 12 PSRU ring anti-rotation pins, flush at the cup OD, 3 per ring (te_backcap.ring_pin_*).",

                                           "te_backcap.dowel_ring_pin_d", "te_backcap.dowel_ring_pin_l", "te_backcap.dowel_ring_pin_hole_depth",

                                           'zip(B.g(p, "te_backcap.ring_pin_z"), ("out_", "in_"))', 'B.g(p, "te_backcap.ring_pin_theta")', "ISO 2338 m6 4 x 12")



PARTS["te_dowel_iris_flange"] = ("te_dowel_iris_flange: 6 vertical Ø4 x 12 torque dowels, iris flange disc to iris bevel ledge, r 120 at 30 + 60n deg (LR2 F5).", '''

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

''')



PARTS["te_thrust_washer"] = ("te_thrust_washer: planet thrust washers, 1.0 thick, on the planet pins (BC C1 bands; IDs on the m6 dowel pins): output lower Ø40 and upper Ø28 on the Ø20 pins, input upper Ø30 and lower Ø22 on the Ø16 pins. The BC 1.0 sun thrust washer is deleted (cone seat, DN 32 (g); PSRU C2).", '''

ROWS = (   # tag, stage, OD, z0 (BC member table; ASSUMED bronze, key proposal te_psru.thrust_washers)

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

    return out, {"make": "bought", "material": "sintered bronze", "rotates": True,

                 "record": {"rows": [list(r) for r in ROWS], "t": T, "sun_thrust_washer": "deleted (cone seat)"},

                 "purchase": "16 bronze washers, sizes not catalogue: Ø40/20, Ø28/20 x 3 each, Ø30/16, Ø22/16 x 5 each, 1.0 thick"}

''')



PARTS["te_retainer_in"] = ("te_retainer_in: 5 steel retainer discs Ø22 x 2 under the input pin lower ends, clamped by ISO 4762 M4 x 10 into the pin tap (BC C1).", '''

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

''')



PARTS["te_sun_bushing_upper"] = ("te_sun_bushing_upper: plain sintered bronze bushing 25 x 30 x 7 on the sun-shaft top journal, pressed into the te_spider_in underside counterbore z_F -26.20 to -19.20 (te_sun.bushing_upper, PSRU KP).", '''

def spec(p):

    di, do, l = B.g(p, "te_sun.bushing_upper")

    z1 = B.g(p, "te_sun.clear_z_top")

    z0 = z1 - l

    return [{"id": PART, "ref": B.annulus_z(di / 2.0, do / 2.0, z0, z1),

             "ops": [{"label": "bushing", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, do, "od"), (0.0, 0.0, di, "id")], "len": l}]}], \\

        {"make": "bought", "material": "sintered bronze", "rotates": True, "record": {"id": di, "od": do, "l": l, "z": [z0, z1]},

         "purchase": "plain sintered bronze bushing 25 x 30 x 7 (ISO 2795 form C 25 x 30 x 10 cut to 7 if 7 is not stocked)"}

''')



# te_sun_bushing_lower deleted (Topologist ruling on PSRU C2, 2026-12-10)



PARTS["te_ptfe_washer"] = ("te_ptfe_washer: PTFE thrust washers cut from sheet on hand (DN 32 (f)): aft (input spider top to aft wall, 0.20 running gap), bottom (plate top to output spider, 0.20 running gap), sun upper (+Z stop, input sun hub top to input spider underside).", '''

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

''')



for part, (doc, body) in PARTS.items():

    fname = f"pd_{part}.py"

    (ROOT / "build_parts" / fname).write_text(HEAD.format(doc=doc, fname=fname, part=part) + body.strip("\n") + "\n" + MAIN.replace("{part}", part), encoding="utf-8")

    print("wrote", fname)

