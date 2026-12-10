"""te_carrier_out_top: PETG ring over the output stage (LR2 F4), holding the three output planet pin tops (pins flush at the top face) and held to the
three te_spider_out posts by ISO 10642 M5 x 45 countersunk screws, heads flush, running the full post into nuts in the spider rim (PSRU F-P1).
The pins locate the ring radially; the posts clamp it axially. One Body, z_F. Prints flat.
Run: freecadcmd build_parts/pd_te_carrier_out_top.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
PART = "te_carrier_out_top"
SCREW_HOLE_D = 5.5      # ISO 273 medium M5 (key proposal te_psru.carrier_screw_hole_d)
CSK = (10.4, 90.0)      # ISO 15065 M5 countersink diameter, included angle (key proposal te_psru.carrier_csk)


def main():
    import FreeCAD as App
    import Part
    p = B.params()
    (r0, r1), (z0, z1) = B.g(p, "te_psru.carrier_r"), B.g(p, "te_psru.carrier_z")
    pin_d, pin_r, pin_th = B.g(p, "te_psru.pin_out_d"), B.g(p, "te_psru.centre_out"), B.g(p, "te_psru.planet_theta_out")
    post_r, post_th = B.g(p, "te_psru.post_r"), B.g(p, "te_psru.post_theta")
    assert abs(B.g(p, "te_psru.pin_out_top_z") - z1) < 1e-9, "output pin tops flush with the ring top"
    pins = [B.polar(pin_r, t) for t in pin_th]
    scr = [B.polar(post_r, t) for t in post_th]
    feats = {PART: ["ring", "pin hole", "countersink"]}
    ref = B.annulus_z(r0, r1, z0, z1)
    for x, y in pins:
        ref = ref.cut(B.cyl_z(pin_d / 2.0, z0 - 1, z1 + 1, x, y))
    hc = (CSK[0] - SCREW_HOLE_D) / 2.0 / __import__("math").tan(__import__("math").radians(CSK[1] / 2.0))
    for x, y in scr:
        ref = ref.cut(B.cyl_z(SCREW_HOLE_D / 2.0, z0 - 1, z1 + 1, x, y))
        ref = ref.cut(Part.makeCone(SCREW_HOLE_D / 2.0, CSK[0] / 2.0, hc, B.V(x, y, z1 - hc), B.V(0, 0, 1)))
    refs = {PART: B.solid(ref.removeSplitter())}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    B.build_ops(pb, {"id": PART, "ops": [
        {"label": "ring", "kind": "pad", "off": {"n": z0}, "circles": [(0.0, 0.0, 2 * r1, "outer"), (0.0, 0.0, 2 * r0, "inner")], "len": z1 - z0},
        {"label": "pin hole", "kind": "pocket", "off": {"n": z1}, "circles": [(x, y, pin_d, f"pin{k}") for k, (x, y) in enumerate(pins)], "len": z1 - z0},
        {"label": "countersink", "kind": "hole", "off": {"n": z1}, "circles": [(x, y, SCREW_HOLE_D, f"screw{k}") for k, (x, y) in enumerate(scr)],
         "dia": SCREW_HOLE_D, "csk": CSK}]})
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_carrier_out_top.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": feats[PART],
                          "record": {"r": [r0, r1], "z": [z0, z1], "pin_holes": [pin_d, pin_r, pin_th], "screw_holes": [SCREW_HOLE_D, post_r, post_th],
                                     "countersink": list(CSK), "screw": f"ISO 10642 M5 x {B.g(p, 'te_fast.carrier_screw_l'):g}",
                                     "nut_z": B.g(p, "te_psru.carrier_nut_z"), "print_orientation": "flat"}})


pd.run(main)
