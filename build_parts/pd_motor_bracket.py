"""Lift-motor brackets a, b, c (12.7 E lane 4, bought proxy, Part::Feature like lift_nut): folded steel NEMA 17 L-bracket (jig2.drive.motor_bracket, dims ASSUMED
for the common 3 mm StepperOnline ST-M1 class bracket). Column frame, then rotated to the column azimuth. Base leg t 44 to 47 up the screw-support flange,
z_S 402.39 to 433.39, 2 x 6.5 x 14 slots at s 296 / 326 centred z 420 (the support's upper M6 row passes through them into the T-nuts); motor leg z_S 402.39 to 405.39,
t 44 to 95, D23 pilot hole and 4 x D3.5 on the 31 square about the screw axis s 311 t 70. Motor face on the leg underside, shaft up into the coupling.
Run: freecadcmd build_parts/pd_motor_bracket.py. Sentinels STEP8_PD_OK, CAGE_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import cage_common as K  # noqa: E402

pd, L, C = K.pd, K.L, K.C


def bracket(p):
    import Part
    mb = K.J(p, "drive.motor_bracket")
    sa, ta = K.J(p, "drive.screw_axis_st")
    th, w = mb["thk"], mb["width"]
    t0 = mb["base_t"]
    z0, z1 = mb["base_z"]
    mt0, mt1 = mb["motor_leg_t"]
    s0 = sa - w / 2.0
    base = Part.makeBox(w, th, z1 - z0 - th, pd.V(s0, t0, z0 + th))
    leg = Part.makeBox(w, mt1 - mt0, th, pd.V(s0, mt0, z0))
    sh = base.fuse(leg)
    cut = [Part.makeCylinder(mb["center_hole_d"] / 2.0, th + 2.0, pd.V(sa, ta, z0 - 1.0))]
    a = L.G(p, "liftmotor.bolt_pattern") / 2.0
    cut += [Part.makeCylinder(mb["m3_hole_d"] / 2.0, th + 2.0, pd.V(sa + i * a, ta + j * a, z0 - 1.0)) for i in (-1, 1) for j in (-1, 1)]
    sw, sl = mb["slot"]
    zc = mb["slot_z"]
    for s in mb["slot_s"]:
        h = sl - sw
        cut.append(Part.makeBox(sw, th + 2.0, h, pd.V(s - sw / 2.0, t0 - 1.0, zc - h / 2.0)))
        cut += [Part.makeCylinder(sw / 2.0, th + 2.0, pd.V(s, t0 - 1.0, zc + k * h / 2.0), pd.V(0, 1, 0)) for k in (-1, 1)]
    return sh.cut(Part.makeCompound(cut)).removeSplitter()


def main():
    p = L.params()
    sh = bracket(p)
    items = [(f"motor_bracket_{x}", K.rot(sh, C.COL[x])) for x in "abc"]
    pd.proxy_part("motor_bracket", items, "folded steel NEMA 17 L-bracket, StepperOnline ST-M1 class, 3 mm, dims ASSUMED (jig2.drive.motor_bracket)")
    mb = K.J(p, "drive.motor_bracket")
    K.write_record("motor_bracket", [i for i, _ in items], {
        "module": "build_parts/pd_motor_bracket.py", "make": "bought", "material": "steel",
        "features": ["folded 3 mm steel NEMA 17 L-bracket (StepperOnline ST-M1 class, dims ASSUMED), 49 wide",
                     "base leg t 44 to 47 on the screw-support flange, z_S %.2f to %.2f, 2 x 6.5 x 14 slots at s 296 / 326, z 420 (M6 x 25 ISO 4762, grip 17 through the flange into roll-in T-nuts)" % tuple(mb["base_z"]),
                     "motor leg z_S %.2f to %.2f, t 44 to 95: D23 pilot hole, 4 x D3.5 on 31 square; NEMA 17 face on its underside, 4 x M3 x 6 from above" % (mb["base_z"][0], mb["base_z"][0] + mb["thk"])]})


pd.run(main)
