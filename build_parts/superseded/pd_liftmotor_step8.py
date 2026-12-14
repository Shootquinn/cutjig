"""Lift motors a, b, c as PartDesign Bodies (Step 8.75 B3b): the DECLARED NEMA 17 (17HS19-2004S1) drawn as stock. Column frame (s radial, t tangential),
Body.Placement = column azimuth, motor axis at s = jackscrew.pitch_radius, t = 0, mounting face at z = jackscrew.anchor_z + datum - liftmotor.coupling_length.
Tree: Pad Body (octagon 42.3 square with 4 x 4.0 corner chamfers, liftmotor.length 48 long, ending at the mounting face); Pad Pilot (D22 x 2 on the face);
Pad Shaft (D5 x 24 from the face); Hole MountHoles (4 x D2.5 tapped, 4.5 deep, on the 31.0 square, from the face). No Boolean tool shapes.
Run: freecadcmd build_parts/pd_liftmotor.py from the repo root."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

FEATS = {f"liftmotor_{x}": ["Body", "Pilot", "Shaft", "MountHoles"] for x in "abc"}
CHAMFER = 4.0           # 45 deg corner chamfer of the catalogue body (literal of lift_stack.build_motor)
HOLE_D, HOLE_DEPTH = 2.5, 4.5                 # M3 tap drill D2.5, 4.5 deep (literals of lift_stack.build_motor)


def main():
    p = L.params()
    LS = pd.load_module("lift_stack")
    d = LS.dims(p)
    a, c = d["face"] / 2, CHAMFER
    rj, z1, z0 = d["rj"], d["face_z"], d["face_z"] - d["mlen"]
    pts = [(rj + a, -(a - c)), (rj + a, a - c), (rj + a - c, a), (rj - a + c, a), (rj - a, a - c), (rj - a, -(a - c)), (rj - a + c, -a), (rj + a - c, -a)]
    (pil_d, pil_h), (sh_d, sh_l) = d["pilot"], d["shaft"]
    pb = pd.PartBuild("liftmotor", FEATS)
    pb.preflight({f"liftmotor_{x}": LS.build_motor(p, x) for x in "abc"})
    for x in "abc":
        b = pb.body(f"liftmotor_{x}", pd.azimuth(LS.C.COL[x]))
        sk = pb.sketch(b, "BodyOutline", "XY", pd.off(0, 0, z0))
        pb.poly(sk, pts, "p", ("s", "t"))
        pb.pad(b, sk, d["mlen"], "Body")
        sk = pb.sketch(b, "PilotCircle", "XY", pd.off(0, 0, z1))
        pb.circle(sk, rj, 0.0, pil_d, "pilot")
        pb.pad(b, sk, pil_h, "Pilot")
        sk = pb.sketch(b, "ShaftCircle", "XY", pd.off(0, 0, z1))
        pb.circle(sk, rj, 0.0, sh_d, "shaft")
        pb.pad(b, sk, sh_l, "Shaft")
        sk = pb.sketch(b, "MountCentres", "XY", pd.off(0, 0, z1))
        h = d["m3"] / 2
        for i, (ds, dt) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
            pb.circle(sk, rj + ds * h, dt * h, HOLE_D, f"m3_{i}")
        pb.hole(b, sk, HOLE_D, "MountHoles", depth=HOLE_DEPTH)
    pb.save()


pd.run(main)
