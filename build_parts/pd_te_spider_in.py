"""te_spider_in: PETG input carrier (Step 12.6.4 lane C3). Disc D192 x 12, z_F -26.20 to -14.20 (BC), revolve seam theta 0 (Topologist PSRU 3).
  bushing counterbore D30 from the underside -26.20 to -19.20 (te_sun.bushing_upper 25 x 30 x 7), rod clearance bore D20.5 above it (te_rod.clear_bore_d)
  5 input pin holes D16 at r 80, theta 90 / 162 / 234 / 306 / 18, blind 8.8 from the underside (top -17.40 = pin top; te_psru.pin_in_hole_depth)
Run: freecadcmd build_parts/pd_te_spider_in.py from the repo root. Sentinels STEP8_PD_OK, TE_C3_RECORD_OK."""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("c3lib", os.path.join(HERE, "pd_te_planet_out.py"))
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
pd, common, B = L.pd, L.common, L.B
PART = "te_spider_in"
FEATS = ["disc and bore", "pin hole"]


def dims(p):
    g = L.g
    zb, zt = g(p, "te_psru.spider_in_z")
    R = g(p, "te_psru.spider_in")[0] / 2.0
    bid, bod, bl = g(p, "te_sun.bushing_upper")
    rb = g(p, "te_rod.clear_bore_d") / 2.0
    prof = [(bod / 2.0, zb), (R, zb), (R, zt), (rb, zt), (rb, zb + bl), (bod / 2.0, zb + bl)]
    pin_d, pin_r, pin_th = g(p, "te_psru.pin_in_d"), g(p, "te_psru.centre_in"), g(p, "te_psru.planet_theta_in")
    depth = g(p, "te_psru.pin_in_hole_depth")
    if abs((zb + depth) - (g(p, "te_psru.pin_in_bottom_z") + g(p, "te_psru.pin_in_l"))) > 1e-9:
        raise RuntimeError("pin hole top differs from the input pin top")
    return {"zb": zb, "zt": zt, "R": R, "prof": prof, "pin": (pin_d, pin_r, pin_th, depth), "bushing": [bid, bod, bl], "rod_bore_r": rb}


def reference(d):
    ref = L.rz_reference(L.poly_segs(d["prof"]), 0.0)
    pin_d, pin_r, pin_th, depth = d["pin"]
    for t in pin_th:
        ref = L.solid1(ref).cut(B.cyl_z(pin_d / 2.0, d["zb"] - L.OVERRUN, d["zb"] + depth, *B.polar(pin_r, t)))
    return L.solid1(ref.removeSplitter())


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def main():
    p = L.params()
    d = dims(p)
    refs = {PART: reference(d)}
    pb = pd.PartBuild(PART, {PART: FEATS})
    if pb.path.is_file() and not pd.REBUILD:
        common.preflight_check(pb.path, expected_features=FEATS, body=PART, expected_shape=refs[PART], params_lookup=pd.params_now)
    pb.refs = refs
    new_doc(pb)
    pin_d, pin_r, pin_th, depth = d["pin"]
    with B.dup_labels():
        b = pb.body(PART)
        sk = pb.sketch(b, "DiscSketch", "XZ")
        L.rz_profile(pb, sk, L.poly_segs(d["prof"]))
        pb.doc.recompute()
        L.check_xz_axis(sk)
        L.lab(pb.revolve(b, sk, "disc_and_bore"), "disc and bore")
        # underside sketch turned over (normal -Z, sketch x = -x_F): the pocket runs +Z from the underside
        sk = pb.sketch(b, "PinHoleSketch", "XY", pd.off(n=d["zb"], flip=True))
        for k, t in enumerate(pin_th):
            x, y = B.polar(pin_r, t)
            pb.circle(sk, 0.0 if abs(x) < 1e-9 else -x, 0.0 if abs(y) < 1e-9 else y, pin_d, f"pin{k}")
        pb.doc.recompute()
        gp = sk.getGlobalPlacement()
        if abs(gp.Rotation.multVec(L.V(0, 0, 1)).z + 1.0) > 1e-9 or abs(gp.Base.z - d["zb"]) > 1e-9:
            raise RuntimeError(f"pin hole sketch normal {gp.Rotation.multVec(L.V(0, 0, 1))}, origin {gp.Base}")
        L.lab(pb.pocket(b, sk, depth, "pin_hole"), "pin hole")
        print(f"C3 {PART}: Body volume {b.Shape.Volume:.3f} (ref {refs[PART].Volume:.3f})", flush=True)
        pb.save()
    L.write_record(PART, {
        "ids": [PART], "module": "build_parts/pd_te_spider_in.py", "features": FEATS, "rotates": True,
        "rotation_axis": "z_F axis (input carrier, idles at 0.375 of the sun)", "print_round": True,
        "record": {"profile_rz": [list(q) for q in d["prof"]], "seam_deg": 0.0, "bushing_counterbore": {"d": d["bushing"][1], "z": [d["zb"], d["zb"] + d["bushing"][2]]},
                   "rod_bore_d": 2 * d["rod_bore_r"], "pin_holes": {"d": pin_d, "r": pin_r, "theta_deg": pin_th, "z": [d["zb"], d["zb"] + depth]},
                   "print_orientation": "flat, top face z_F -14.20 on the bed (pin holes and counterbore open upward)"}})


if __name__ in ("pd_te_spider_in", "__main__"):
    pd.run(main)
