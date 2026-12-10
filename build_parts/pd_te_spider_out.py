"""te_spider_out: PETG output carrier (Step 12.6.4 lane C3). Disc D168 x 12, z_F -114.30 to -102.30 (BC), revolve seam theta 0 (Topologist PSRU 3).
  female seat cone 45 deg semi from the mouth r 12.50 at z_F -102.30 to r 9.50 at -105.30 (DN 32 (g); te_sun.seat_*), floor -105.30 r 3.0 to 9.5,
  tie throat D6.0 to -107.30, counterbore D13.0 to the underside (M5 tie head and PTFE washer, te_sun.tie_*)
  3 posts D16 at r 80, theta 90 / 210 / 330, to the carrier ring underside z_F -71.10 (LR2 F4), each run down to the underside -114.30 (te_psru.post_z): the post
     reaches r 88 and the disc ends at r 84, so a post started on the disc top would print its outer 4 mm in air (lane C3 fix C3-1)
  3 output pin holes D20 at r 60, theta 30 / 150 / 270, blind 8.8 from the top (floor -111.10 = pin bottom; te_psru.pin_out_hole_depth)
  3 screw holes D5.5 down each post from -71.10 to -111.60 (ISO 10642 M5 x 45, tip -111.10; te_fast.carrier_screw_l)
  3 nut pockets z_F -109.75 to -104.85 (te_psru.carrier_nut_z -107.30, carrier_nut_pocket 8.2 x 4.9), open at the post OD, inner end at the ISO 4032 nut
     inner corner r 80 - 4.619 (corners radial)
Run: freecadcmd build_parts/pd_te_spider_out.py from the repo root. Sentinels STEP8_PD_OK, TE_C3_RECORD_OK."""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("c3lib", os.path.join(HERE, "pd_te_planet_out.py"))
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)
pd, common, B = L.pd, L.common, L.B
PART = "te_spider_out"
FEATS = ["disc and seat bore", "post", "pin hole", "screw hole", "nut pocket"]


def dims(p):
    g = L.g
    ps = L.geo(p)
    s = ps["seat"]
    zb, zt = g(p, "te_psru.spider_out_z")
    R = g(p, "te_psru.spider_out")[0] / 2.0
    fe = s["female"]
    prof = [(fe["counterbore"]["d"] / 2.0, zb), (R, zb), (R, zt), tuple(fe["mouth"]), tuple(fe["bottom"]), (fe["floor"]["r"][0], fe["floor"]["z"]),
            (fe["throat"]["d"] / 2.0, fe["throat"]["z"][0]), (fe["counterbore"]["d"] / 2.0, fe["counterbore"]["z"][1])]
    if abs(fe["mouth"][1] - zt) > 1e-9 or abs(fe["counterbore"]["z"][0] - zb) > 1e-9:
        raise RuntimeError("seat mouth or counterbore not on the spider faces")
    post_d, post_r, post_th = g(p, "te_psru.post_d"), g(p, "te_psru.post_r"), g(p, "te_psru.post_theta")
    post_bot, post_top = g(p, "te_psru.post_z")
    if abs(post_bot - zb) > 1e-9:
        raise RuntimeError(f"post bottom {post_bot} is not the spider underside {zb} (C3-1: posts print from the bed)")
    if abs(post_top - g(p, "te_psru.carrier_z")[0]) > 1e-9:
        raise RuntimeError("post top differs from the carrier ring underside")
    pin_d, pin_r, pin_th = g(p, "te_psru.pin_out_d"), g(p, "te_psru.centre_out"), g(p, "te_psru.planet_theta_out")
    pin_depth = g(p, "te_psru.pin_out_hole_depth")
    sc_d = g(p, "te_psru.carrier_screw_hole_d")
    sc_tip = post_top + (g(p, "te_psru.carrier_z")[1] - g(p, "te_psru.carrier_z")[0]) - g(p, "te_fast.carrier_screw_l")   # head flush at the ring top
    sc_bot = sc_tip - 0.5                                                                                                     # hole 0.5 past the tip
    nut_s, nut_m = g(p, "te_fast.m5_nut")
    pw, ph = g(p, "te_psru.carrier_nut_pocket")
    nz = g(p, "te_psru.carrier_nut_z")
    pk = [nz - ph / 2.0, nz + ph / 2.0]
    r_in, r_out = g(p, "te_psru.carrier_nut_pocket_r")      # inner end at the ISO 4032 corner (corners radial), outer 1.0 past the post OD
    if abs(r_in - (post_r - nut_s / math.sqrt(3.0))) > 1e-5:
        raise RuntimeError(f"carrier_nut_pocket_r inner {r_in} vs nut corner {post_r - nut_s / math.sqrt(3.0)}")
    return {"ps": ps, "zb": zb, "zt": zt, "R": R, "prof": prof, "post": (post_d, post_r, post_th, post_bot, post_top), "pin": (pin_d, pin_r, pin_th, pin_depth),
            "screw": (sc_d, post_top, sc_bot, sc_tip), "pocket": (pw, pk, r_in, r_out), "nut": (nut_s, nut_m)}


def pocket_pts(d, th):
    pw, pk, r_in, r_out = d["pocket"]
    a = math.radians(th)
    loc = [(r_in, -pw / 2.0), (r_out, -pw / 2.0), (r_out, pw / 2.0), (r_in, pw / 2.0)]
    return [(u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)) for u, v in loc]


def clean(v):
    return 0.0 if abs(v) < 1e-9 else v


def reference(d):
    import Part
    ref = L.rz_reference(L.poly_segs(d["prof"]), 0.0)
    post_d, post_r, post_th, z0, z1 = d["post"]
    ref = ref.fuse([B.cyl_z(post_d / 2.0, z0, z1, *B.polar(post_r, t)) for t in post_th]).removeSplitter()
    pin_d, pin_r, pin_th, depth = d["pin"]
    for t in pin_th:
        ref = L.solid1(ref).cut(B.cyl_z(pin_d / 2.0, d["zt"] - depth, d["zt"] + L.OVERRUN, *B.polar(pin_r, t)))
    sc_d, top, bot, _ = d["screw"]
    for t in post_th:
        ref = L.solid1(ref).cut(B.cyl_z(sc_d / 2.0, bot, top + L.OVERRUN, *B.polar(post_r, t)))
    pk = d["pocket"][1]
    for t in post_th:
        w = Part.makePolygon([L.V(x, y, pk[0]) for x, y in pocket_pts(d, t)] + [L.V(*pocket_pts(d, t)[0], pk[0])])
        ref = L.solid1(ref).cut(Part.Face(w).extrude(L.V(0, 0, pk[1] - pk[0])))
    return L.solid1(ref.removeSplitter())


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def main():
    p = L.params()
    d = dims(p)
    refs = {PART: reference(d)}
    feats = {PART: FEATS}
    pb = pd.PartBuild(PART, feats)
    if pb.path.is_file() and not pd.REBUILD:
        common.preflight_check(pb.path, expected_features=FEATS, body=PART, expected_shape=refs[PART], params_lookup=pd.params_now)
    pb.refs = refs
    new_doc(pb)
    post_d, post_r, post_th, z0, z1 = d["post"]
    pin_d, pin_r, pin_th, depth = d["pin"]
    sc_d, top, bot, tip = d["screw"]
    pk = d["pocket"][1]
    with B.dup_labels():
        b = pb.body(PART)
        sk = pb.sketch(b, "DiscSketch", "XZ")
        L.rz_profile(pb, sk, L.poly_segs(d["prof"]))
        pb.doc.recompute()
        L.check_xz_axis(sk)
        L.lab(pb.revolve(b, sk, "disc_and_seat_bore"), "disc and seat bore")
        sk = pb.sketch(b, "PostSketch", "XY", pd.off(n=z0))
        for k, t in enumerate(post_th):
            x, y = B.polar(post_r, t)
            pb.circle(sk, clean(x), clean(y), post_d, f"post{k}")
        L.lab(pb.pad(b, sk, z1 - z0, "post"), "post")
        sk = pb.sketch(b, "PinHoleSketch", "XY", pd.off(n=d["zt"]))
        for k, t in enumerate(pin_th):
            x, y = B.polar(pin_r, t)
            pb.circle(sk, clean(x), clean(y), pin_d, f"pin{k}")
        L.lab(pb.pocket(b, sk, depth, "pin_hole"), "pin hole")
        sk = pb.sketch(b, "ScrewHoleSketch", "XY", pd.off(n=top))
        for k, t in enumerate(post_th):
            x, y = B.polar(post_r, t)
            pb.circle(sk, clean(x), clean(y), sc_d, f"screw{k}")
        L.lab(pb.pocket(b, sk, top - bot, "screw_hole"), "screw hole")
        sk = pb.sketch(b, "NutPocketSketch", "XY", pd.off(n=pk[1]))
        for k, t in enumerate(post_th):
            pb.poly(sk, [(clean(x), clean(y)) for x, y in pocket_pts(d, t)], f"k{k}_")
        L.lab(pb.pocket(b, sk, pk[1] - pk[0], "nut_pocket"), "nut pocket")
        print(f"C3 {PART}: Body volume {b.Shape.Volume:.3f} (ref {refs[PART].Volume:.3f})", flush=True)
        pb.save()
    L.write_record(PART, {
        "ids": [PART], "module": "build_parts/pd_te_spider_out.py", "features": FEATS, "rotates": True,
        "rotation_axis": "z_F axis (output carrier, 1/6 of the sun)", "print_round": False,
        "record": {"profile_rz": [list(q) for q in d["prof"]], "seam_deg": 0.0, "seat_cone": {"semi_deg": 45.0, "apex_z": d["ps"]["seat"]["female"]["cone_apex_z"],
                   "mouth": d["ps"]["seat"]["female"]["mouth"], "bottom": d["ps"]["seat"]["female"]["bottom"]},
                   "posts": {"d": post_d, "r": post_r, "theta_deg": post_th, "z": [z0, z1], "note": "run to the underside (C3-1; te_psru.post_z)"},
                   "pin_holes": {"d": pin_d, "r": pin_r, "theta_deg": pin_th, "z": [d["zt"] - depth, d["zt"]]},
                   "screw_holes": {"d": sc_d, "z": [bot, top], "screw_tip_z": tip}, "nut_pockets": {"w": d["pocket"][0], "z": pk, "r": [d["pocket"][2], d["pocket"][3]]},
                   "print_orientation": "flat, underside z_F -114.30 on the bed, posts up"}})


if __name__ in ("pd_te_spider_out", "__main__"):
    pd.run(main)
