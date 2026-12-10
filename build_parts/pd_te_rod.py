"""te_rod: 16 A/F aluminium hex bar from stock (DN 32 (e)), sawn to te_rod.length, Ø3 cross-pin hole drilled at te_rod.cross_pin_z (basement ops).
One Body, z_F. Flats normal to 0, 60, 120 deg (corners at 30 + 60n deg); the cross pin runs along x through the flats.
Run: freecadcmd build_parts/pd_te_rod.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402

pd, common = B.pd, B.common
PART = "te_rod"
HEX_ROT = 30.0          # first corner azimuth, deg (key proposal te_rod.corner_theta0)


def main():
    import FreeCAD as App
    p = B.params()
    af, L, top = B.g(p, "te_rod.af"), B.g(p, "te_rod.length"), B.g(p, "te_rod.top_z")
    pd_, pz = B.g(p, "te_rod.cross_pin_d"), B.g(p, "te_rod.cross_pin_z")
    z0 = top - L
    R = af / 2.0 / __import__("math").cos(__import__("math").radians(30))
    feats = {PART: ["hex bar", "cross pin hole"]}
    ref = B.hex_prism(af, z0, top, HEX_ROT).cut(B.cyl_x(pd_, -R - 1, R + 1, 0.0, pz))
    refs = {PART: B.solid(ref)}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    sk = pb.sketch(b, "HexSection", "XY", pd.off(n=z0))
    pb.poly(sk, B.hex_pts(af, HEX_ROT), "h")
    B.lab(pb.pad(b, sk, L, "hex bar"), "hex bar")
    sk2 = pb.sketch(b, "CrossPinHole", "YZ", pd.off(n=R + 1))
    pb.circle(sk2, 0.0, pz, pd_, "pin")
    B.lab(pb.pocket(b, sk2, 2 * R + 2, "cross pin hole"), "cross pin hole")
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_rod.py", "make": "cut", "material": "aluminium", "rotates": True,
                          "features": feats[PART], "stock": B.g(p, "te_rod.stock"),
                          "record": {"af": af, "corner_d": 2 * R, "z": [z0, top], "length": L, "cross_pin": [pd_, pz], "corner_theta0_deg": HEX_ROT,
                                     "cross_pin_axis": "x (through the flats)"},
                          "make_detail": "saw to length, drill the cross-pin hole (basement)"})


pd.run(main)
