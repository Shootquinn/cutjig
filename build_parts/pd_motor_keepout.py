"""Motor keep-outs a, b, c (12.7 lane 2, not a part): 42.3 square under the lift-motor face, liftmotor.rear_keepout 95 deep (z_S 307.39 to 402.39, 89.34 over
jig2.drive.side_face_min_z). Placement = column azimuth.
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_motor_keepout.py. Sentinels STEP8_PD_OK, DRIVE2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd = D.pd
IDS = [f"motor_keepout_{x}" for x in "abc"]


def main():
    p = D.params()
    sa, ta = D.g(p, "jig2.drive.screw_axis_st")
    z1 = D.g(p, "jig2.drive.lift_stack_z")["motor"][1]
    depth = D.g(p, "liftmotor.rear_keepout")
    assert z1 - depth >= D.g(p, "jig2.drive.side_face_min_z")
    a = D.g(p, "liftmotor.body") / 2.0
    pb = D.new_build("motor_keepout", IDS)
    insts = {}
    with D.B.dup_labels():
        for x in "abc":
            k = D.Inst(pb, f"motor_keepout_{x}")
            k.bd.pad("Keepout", "KeepoutOutline", "XY", D.xy(z1 - depth), D.face([(sa - a, ta - a), (sa + a, ta - a), (sa + a, ta + a), (sa - a, ta + a)], [0.0] * 4), depth,
                     "42.3 square, rear_keepout deep.")
            insts[x] = k
        D.finish(pb, insts, D.COL)
    D.write_record("motor_keepout", {"module": "build_parts/pd_motor_keepout.py", "make": "keep-out prism (not a part)", "material": "none", "not_a_part": True,
                                     "features": ["42.3 square from the motor face z_S %.2f down %.0f to %.2f" % (z1, depth, z1 - depth)]}, IDS)


pd.run(main)
