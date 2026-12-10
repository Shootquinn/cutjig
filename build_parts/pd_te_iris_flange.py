"""te_iris_flange: PETG disc on the iris bevel ledge with the hub boss below it (BC; LR6 section 3), hex pocket for te_rod through disc and hub,
Ø3 cross-pin hole through the hub on x, 6 x Ø4 torque dowel holes on r 120 through the disc (LR2 F5). One Body, z_F. Prints disc on the bed, hub up.
Run: freecadcmd build_parts/pd_te_iris_flange.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
PART = "te_iris_flange"
HEX_ROT = 30.0          # same hex clocking as te_rod (key proposal te_rod.corner_theta0)


def main():
    import FreeCAD as App
    p = B.params()
    rd, (dz0, dz1) = B.g(p, "te_bevel.iris_flange_disc_r"), B.g(p, "te_bevel.iris_flange_disc_z")
    rh, (hz0, hz1) = B.g(p, "te_bevel.iris_flange_hub_r"), B.g(p, "te_bevel.iris_flange_hub_z")
    af = B.g(p, "te_bevel.iris_flange_hex_af")
    pin_d, pin_z = B.g(p, "te_rod.cross_pin_d"), B.g(p, "te_rod.cross_pin_z")
    dw_d, dw_r = B.g(p, "te_bevel.iris_flange_dowel_d"), B.g(p, "te_bevel.iris_flange_dowel_r")
    dw_th, dw_depth = B.g(p, "te_bevel.iris_flange_dowel_theta"), B.g(p, "te_bevel.iris_flange_dowel_depth_flange")
    assert abs(hz1 - dz0) < 1e-9, "hub top must meet the disc underside"
    feats = {PART: ["disc and hub", "hex pocket", "cross pin hole", "dowel hole"]}
    dw = [B.polar(dw_r, t) for t in dw_th]
    ref = B.cyl_z(rd, dz0, dz1).fuse(B.cyl_z(rh, hz0, hz1))
    ref = ref.cut(B.hex_prism(af, hz0 - 1, dz1 + 1, HEX_ROT)).cut(B.cyl_x(pin_d, -rh - 1, rh + 1, 0.0, pin_z))
    for x, y in dw:
        ref = ref.cut(B.cyl_z(dw_d / 2.0, dz1 - dw_depth, dz1, x, y))
    refs = {PART: B.solid(ref.removeSplitter())}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    prof = [(0.0, hz0), (rh, hz0), (rh, dz0), (rd, dz0), (rd, dz1), (0.0, dz1)]
    B.build_ops(pb, {"id": PART, "ops": [
        {"label": "disc and hub", "kind": "revolve", "plane": "XZ", "poly": prof, "axes": ("r", "z")},
        {"label": "hex pocket", "kind": "pocket", "plane": "XY", "off": {"n": dz1}, "poly": B.hex_pts(af, HEX_ROT), "len": dz1 - hz0},
        {"label": "cross pin hole", "kind": "pocket", "plane": "YZ", "off": {"n": rh + 1}, "circles": [(0.0, pin_z, pin_d, "pin")], "len": 2 * rh + 2},
        {"label": "dowel hole", "kind": "pocket", "plane": "XY", "off": {"n": dz1},
         "circles": [(x, y, dw_d, f"dowel{k}") for k, (x, y) in enumerate(dw)], "len": dw_depth}]})
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_iris_flange.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": feats[PART],
                          "record": {"disc": [rd, dz0, dz1], "hub": [rh, hz0, hz1], "hex_af": af, "corner_theta0_deg": HEX_ROT,
                                     "cross_pin_hole": [pin_d, pin_z, "x"], "dowel_holes": [dw_d, dw_r, dw_th, dw_depth],
                                     "print_orientation": "disc on the bed, hub up"}})


pd.run(main)
