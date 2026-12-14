"""Lift motors and couplings a, b, c (12.7 lane 2, motor mount 12.7 E lane 4; bought proxies): 17HS19-2004S1 NEMA 17 hung under the steel L-bracket motor leg (pd_motor_bracket), screw axis s 311 t 70.
liftmotor_<x>: body 42.3 square, 4.0 corner chamfers, z_S 354.39 to 402.39 (face), pilot D22 x 2, shaft D5 x 24. lift_coupling_<x>: 5-to-10 D20 x 25 flexible
coupling z_S 412.39 to 437.39 (jig2.drive.lift_stack_z), bores D5 x 14 (motor) and D10 x 11 (plain Tr10x8 screw end, 12.7 lane 7). Placement = column azimuth.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_liftmotor.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"liftmotor_{x}" for x in "abc"] + [f"lift_coupling_{x}" for x in "abc"]


def main():
    p = D.params()
    sa, ta = D.g(p, "jig2.drive.screw_axis_st")
    z = D.g(p, "jig2.drive.lift_stack_z")
    a = D.g(p, "liftmotor.body") / 2.0
    pil = D.g(p, "liftmotor.pilot")
    sod, slen = D.g(p, "liftmotor.shaft_od"), D.g(p, "liftmotor.shaft_length")
    m0, m1 = z["motor"]
    c0, c1 = z["coupling"]
    ch = 4.0
    oct_ = [(sa - a + ch, ta - a), (sa + a - ch, ta - a), (sa + a, ta - a + ch), (sa + a, ta + a - ch), (sa + a - ch, ta + a), (sa - a + ch, ta + a), (sa - a, ta + a - ch), (sa - a, ta - a + ch)]
    pb = D.new_build("liftmotor", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            m = D.Inst(pb, f"liftmotor_{x}")
            m.bd.pad("Body", "BodyOutline", "XY", D.xy(m0), D.face(oct_, [0.0] * 8), m1 - m0, "NEMA 17 body 42.3 square, 4.0 chamfers.")
            m.bd.pad("Pilot", "PilotCircle", "XY", D.xy(m1), D.circles([(sa, ta, pil[0])]), pil[1], "Pilot D22 x 2.")
            m.bd.pad("Shaft", "ShaftCircle", "XY", D.xy(m1 + pil[1]), D.circles([(sa, ta, sod)]), slen - pil[1], "Shaft D5 to 24 over the face.")
            insts[x] = m
            c = D.Inst(pb, f"lift_coupling_{x}")
            c.bd.pad("Coupling", "CouplingCircle", "XY", D.xy(c0), D.circles([(sa, ta, 20.0)]), c1 - c0, "5-to-10 flexible coupling D20 x 25.")
            c.bd.pocket("Screw bore", "ScrewBoreCircle", "XY", D.xy(c1), D.circles([(sa, ta, 10.0)]), 11.0, "D10 x 11 on the plain Tr10x8 screw end.")
            c.bd.pocket("Motor bore", "MotorBoreCircle", "XY", D.xy_down(c0), D.circles([(-sa, ta, sod)]), c1 - c0 - 11.0, "D5 x 14 on the motor shaft.")
            pb.features[c.iid] = list(c.bd.feats)
            c.b.Placement = pd.azimuth(D.COL[x])
        D.finish(pb, insts, D.COL)
    D.write_record("liftmotor", {
        "module": "build_parts/pd_liftmotor.py", "make": "bought: StepperOnline 17HS19-2004S1 (on hand) and a D20 x 25 5-to-10 flexible coupling", "material": "bought",
        "mass_kg": {f"liftmotor_{x}": D.g(p, "liftmotor.mass") for x in "abc"},
        "features": ["17HS19-2004S1: face z_S %.2f on the steel L-bracket motor leg underside (4 x M3 x 6), body 48, pilot D22 x 2, shaft D5 x 24; rear keep-out 95 (motor_keepout)" % m1,
                     "coupling D20 x 25, z_S %.2f to %.2f: D5 x 14 on the motor shaft, D10 x 11 on the plain Tr10x8 screw end (screw 10 in, shaft end 1 under the screw end)" % (c0, c1)]}, IDS)


pd.run(main)
