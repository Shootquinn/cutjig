"""te_spider_out: PETG output carrier (Step 12.6.4 lane C3). Disc D168 x 12, z_F -114.30 to -102.30 (BC), revolve seam theta 0 (Topologist PSRU 3).
  female seat cone 45 deg semi from the mouth r 12.50 at z_F -102.30 to r 9.50 at -105.30 (DN 32 (g); te_sun.seat_*), floor -105.30 r 3.0 to 9.5,
  tie throat D6.0 to -107.30, counterbore D13.0 to the underside (M5 tie head and PTFE washer, te_sun.tie_*)
  3 posts D16 at r 80, theta 90 / 210 / 330, to the carrier ring underside z_F -71.10 (LR2 F4), each run down to the underside -114.30 (te_psru.post_z): the post
     reaches r 88 and the disc ends at r 84, so a post started on the disc top would print its outer 4 mm in air (lane C3 fix C3-1)
  3 output pin holes D20 at r 60, theta 30 / 150 / 270, blind 8.8 from the top (floor -111.10 = pin bottom; te_psru.pin_out_hole_depth)
  3 screw holes D5.5 down each post from -71.10 to -111.60 (ISO 10642 M5 x 45, tip -111.10; te_fast.carrier_screw_l)
  3 nut pockets z_F -109.75 to -104.85 (te_psru.carrier_nut_z -107.30, carrier_nut_pocket 8.2 x 4.9), open at the post OD, inner end at the ISO 4032 nut
     inner corner r 80 - 4.619 (corners radial)
  12.6.5 pin hole lead-in: te_psru.pin_hole_lead_in x 45 at the 3 pin-hole mouths (z_F -102.30), the pins press in from the top (one Boolean, OCCT
     cones). Pin holes, nut pockets and screw holes hold. Additive on the existing FCStd (c3lib additive).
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
FEATS_OLD = ["disc and seat bore", "post", "pin hole", "screw hole", "nut pocket"]
FEATS = FEATS_OLD + ["pin hole lead-in"]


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
    lead = g(p, "te_psru.pin_hole_lead_in")
    return {"lead": lead, "ps": ps, "zb": zb, "zt": zt, "R": R, "prof": prof, "post": (post_d, post_r, post_th, post_bot, post_top), "pin": (pin_d, pin_r, pin_th, pin_depth),
            "screw": (sc_d, post_top, sc_bot, sc_tip), "pocket": (pw, pk, r_in, r_out), "nut": (nut_s, nut_m)}


def pocket_pts(d, th):
    pw, pk, r_in, r_out = d["pocket"]
    a = math.radians(th)
    loc = [(r_in, -pw / 2.0), (r_out, -pw / 2.0), (r_out, pw / 2.0), (r_in, pw / 2.0)]
    return [(u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a)) for u, v in loc]


def clean(v):
    return 0.0 if abs(v) < 1e-9 else v


def lead_tools(d):
    """Lead-in cones at the pin-hole mouths (top face, material below), global frame, one solid per hole."""
    pin_d, pin_r, pin_th, _ = d["pin"]
    return [L.rz_tool(L.lead_in_rz(pin_d / 2.0, d["zt"], +1, d["lead"]), *B.polar(pin_r, t)) for t in pin_th]


def compound(tools):
    import Part
    return Part.makeCompound(tools)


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
    for t in lead_tools(d):
        ref = L.solid1(ref).cut(t)
    return L.solid1(ref.removeSplitter())


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def lead_record(d):
    return {"chamfer": d["lead"], "z": d["zt"], "holes": "3 pin-hole mouths", "note": "press-in lead-in (12.6.5)"}


def main():
    path = pd.PART_DIR / f"{PART}.FCStd"

    def check(want):
        common.preflight_check(path, expected_features=want, body=PART, params_lookup=pd.params_now)
    state = L.production_state(PART, [PART], FEATS_OLD, FEATS, check)
    print(f"C3 {PART}: FCStd state {state}", flush=True)
    if state == "production":
        print(f"{pd.SENTINEL} {PART} production features present, nothing to do", flush=True)
        return
    if state == "exploratory":
        d = dims(L.params())

        def add(pb, b, iid):
            L.lab(pb.tool(b, compound(lead_tools(d)), "pin_hole_lead_in"), "pin hole lead-in")
            return lead_tools(d)
        L.additive(PART, [PART], FEATS, add, {"pin_hole_lead_in": lead_record(d)})
        return
    pb, d = full_part()
    new_doc(pb)
    build_full(pb, d)


def full_part():
    """PartBuild with the reference for a full build from params (no document yet: F-14)."""
    d = dims(L.params())
    pb = pd.PartBuild(PART, {PART: FEATS})
    pb.refs = {PART: reference(d)}
    return pb, d


def build_full(pb, d):
    """Full build into pb.doc (made by the caller after its preflight), save, record."""
    refs = pb.refs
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
        L.lab(pb.tool(b, compound(lead_tools(d)), "pin_hole_lead_in"), "pin hole lead-in")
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
                   "pin_hole_lead_in": lead_record(d),
                   "print_orientation": "flat, underside z_F -114.30 on the bed, posts up"}})


if __name__ in ("pd_te_spider_out", "__main__"):
    pd.run(main)
