"""te_spider_out 12.6.6a additive pass (B2 option A), PLA: the output carrier drives the inner barrel directly.
Rim r 83.5 to 92 (z_F -114.3 to -102.3, r 1 edge breaks) closes the gap to the floor PTFE washer; the M5 nut pockets are re-cut through it (box from
r 75.38 to r 93, 8.2 wide, z_F -109.75 to -104.85, theta 90 / 210 / 330). Spigot r 56 to 66.575, z_F -133 to -114.3, into the inner barrel bore
(r 66.675, 0.1 radial clearance), 0.5 x 45 lead-in at the foot, r 0.5 concave junction into the disc underside (12.8, Quinn; was r 5: the inner barrel top
rises to z_F -115.0 and the C2 hole ligament grows from 1.3 to 5.8), 6 internal gussets (14 radial x 16 down x
4, theta 60n). 6 radial C0 printed M6 threads at z_F -124, theta 30 + 60n, through the spigot wall (ISO 7380 M6 x 12 from the inner barrel OD, driven
through the backcap floor access ports D11 at the same azimuths and height; the spider needs no ports of its own).
Clipped check: inside r 83 above z_F -113.7 (seat bore, pin holes, screw holes, posts, original pockets) the Body equals the pre-edit Body.
Style pass (Designer Wave 2 SO-1, SO-2; second additive pass): r 3 fillet at each post root on the disc top (z_F -102.3), r 1 break on each post top OD
edge (z_F -71.1); support instruction covers the whole disc underside, inside the spigot too.
Run: freecadcmd build_parts/pd_te_spider_out_6a.py from the repo root. main() preflights the saved production FCStd (LLM-PLM 5.2.1, F-14) before it
opens and edits it; with no saved FCStd it runs the parent builder's full build (pd_te_spider_out.py) in a new document first. Sentinels TE6A_STAGE, STEP8_PD_OK (additive 12.6.6a), TE6A_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_6a_common as C  # noqa: E402

B, pd, common = C.B, C.pd, C.common
PART = "te_spider_out"
FEATS_6A = ["rim", "spigot", "spigot gusset", "spigot gusset pattern", "nut pocket recut", "spigot screw threads"]

# ---- keys (PARAMS-PENDING)
RIM = (83.5, 92.0, -114.3, -102.3)      # PARAMS-PENDING te_psru.spider_out_rim [r_in (0.5 into the disc), r_out, z0, z1]
EDGE_F = 1.0                            # PARAMS-PENDING te_style.edge_break
SPIGOT = (56.0, 66.575, -133.0, -114.3) # PARAMS-PENDING te_psru.spigot [r_in, r_out, z_foot, z_top]
SPIGOT_F = (0.5, 0.5)                   # te_psru.spigot_fillets [junction r, foot lead-in] (12.8, Quinn: r 5 -> 0.5, barrel top z_F -115.0)
GUSSET = (14.0, 16.0, 4.0, 6, 60.0)     # PARAMS-PENDING te_psru.spigot_gusset [radial, down, thickness, n, theta0]
POCKET = (75.381198, 93.0, 8.2, (-109.75, -104.85), (90.0, 210.0, 330.0))   # te_psru.carrier_nut_pocket (params): r_in = te_psru.post_r - te_fast.m5_nut s / sqrt 3 (75.3812), r_out run through the rim
C0 = dict(n=6, theta0=30.0, z=-124.0)  # PARAMS-PENDING te_psru.spigot_screw
POST_F = (3.0, 1.0)                     # PARAMS-PENDING te_psru.post_fillets [root r on the disc top, top OD break] (SO-2)
FEATS_6B = ["post root fillet", "post top break"]
PRINT_ORIENT = ("spigot foot (z_F -133) on the bed, posts up; support under the full disc underside, r 6.5 to 56 and r 66.6 to 92, with support "
                "interface layers on the PTFE washer seat (rim underside r 83.5 to 92) and the barrel-top seat (r 66.675 to 69.85)")


def ops(bd):
    import Part
    V = C.V
    r0, r1, z0, z1 = RIM
    e = EDGE_F
    face = Part.Face(C.fillet_wire_xy([(r0, z0), (r1, z0), (r1, z1), (r0, z1)], [0, e, e, 0]))
    bd.revolve("rim", "RimSketch", face, 0.0, "Rim r 83.5 to 92 over the disc thickness, r 1 breaks on the outer corners.")
    si, so, sf, st = SPIGOT
    jr, ch = SPIGOT_F
    top = st + 0.5                       # 0.5 into the disc
    c45 = math.cos(math.radians(45))
    edges = [Part.LineSegment(V(si - jr, top), V(si - jr, st)).toShape(),
             Part.Arc(V(si - jr, st), V(si - jr + jr * c45, st - jr + jr * c45), V(si, st - jr)).toShape(),
             Part.LineSegment(V(si, st - jr), V(si, sf)).toShape(),
             Part.LineSegment(V(si, sf), V(so - ch, sf)).toShape(),
             Part.LineSegment(V(so - ch, sf), V(so, sf + ch)).toShape(),
             Part.LineSegment(V(so, sf + ch), V(so, top)).toShape(),
             Part.LineSegment(V(so, top), V(si - jr, top)).toShape()]
    # concave junction arc: centre (si - jr, st - jr), from (si - jr, st) to (si, st - jr)
    face = Part.Face(Part.Wire(Part.__sortEdges__(edges)))
    bd.revolve("spigot", "SpigotSketch", face, 0.0,
               f"Spigot r 56 to 66.575, z_F -133 to -114.3, 0.5 x 45 lead-in at the foot OD, r {jr:g} concave junction into the disc underside.")
    gr, gd, gt, gn, g0 = GUSSET
    tri = Part.Face(Part.makePolygon([V(si + 1.0, top), V(si + 1.0, st - gd), V(si - gr, top), V(si + 1.0, top)]))
    g, gadd = bd.pad("spigot gusset", "SpigotGussetSketch", "XZ", C.radial_plane_off(g0, -gt / 2), tri, gt,
                     "Triangular gusset inside the spigot: 14 radial along the disc underside, 16 down the spigot wall, 4 thick, centred on theta 60.")
    bd.polar("spigot gusset pattern", g, gadd, gn)
    pr0, pr1, pw, (pz0, pz1), pth = POCKET
    boxes = []
    for t in pth:
        bx = Part.makeBox(pr1 - pr0, pw, pz1 - pz0, V(pr0, -pw / 2, pz0))
        bx.rotate(V(), V(0, 0, 1), t)
        boxes.append(bx)
    bd.boolean("nut pocket recut", boxes)
    th = [C0["theta0"] + 360.0 / C0["n"] * k for k in range(C0["n"])]
    # thread run r 54.6 to 67.9 (tool 53.6 to 68.9); the run 55.0 to 67.575 makes an OCCT cut that removes nothing (MEASURED)
    bd.boolean("spigot screw threads", C.radial_threads(si - 1.4, so + 1.325, C0["z"], th), groups=[[2 * k, 2 * k + 1] for k in range(C0["n"])])


def posts():
    p = B.params()
    r, d, th = B.g(p, "te_psru.post_r"), B.g(p, "te_psru.post_d"), B.g(p, "te_psru.post_theta")
    z0, z1 = B.g(p, "te_psru.post_z")
    return [B.polar(r, t) for t in th], d / 2.0, z1


ROOT_R = []


def ops_style(bd):
    ctr, pr, ztop = posts()
    zdisc = RIM[3]

    def on_post_circle(e, z):
        bb = e.BoundBox
        if abs(bb.ZMin - z) > 1e-3 or abs(bb.ZMax - z) > 1e-3:
            return False
        pts = e.discretize(7)
        return any(all(abs(math.hypot(q.x - cx, q.y - cy) - pr) < 0.02 for q in pts) for cx, cy in ctr)
    for r in (POST_F[0], 2.5, 2.0, 1.5):                  # r 3 first; the rim's r 1 outer break starts at r 91, 3.0 past the post OD r 88
        if bd.fillet("post root fillet", r, lambda e: on_post_circle(e, zdisc), sectors=1):
            ROOT_R.append(r)
            break
    bd.fillet("post top break", POST_F[1], lambda e: on_post_circle(e, ztop), sectors=1)


def apply():
    import Part
    styled = C.has_label(PART, PART, FEATS_6B[0])
    if not styled and not C.has_feats(PART, PART, FEATS_6A):
        apply_6a()
    if styled:
        print(f"{pd.SENTINEL} {PART} 12.6.6a style features present, nothing to do", flush=True)
        return None
    ctr, pr, ztop = posts()
    keep = Part.makeCylinder(100.0, 80.0, C.V(0, 0, -140.0))
    for cx, cy in ctr:
        keep = keep.cut(Part.makeCylinder(pr + POST_F[0] + 1.0, 4.0, C.V(cx, cy, RIM[3] - 0.5)))
        keep = keep.cut(Part.makeCylinder(pr + 1.0, 3.0, C.V(cx, cy, ztop - 2.0)))
    pre, post, feats = C.additive_pass(PART, PART, ops_style, keep)
    C.write_log(PART)
    return C.merge_record(PART, PART, C.material(PART), feats, {
        "so2": "Designer Wave 2 SO-2: post root fillet, post top r 1", "post_fillets": list(POST_F), "post_root_r_landed": ROOT_R[0] if ROOT_R else None,
        "volume_pre_mm3": round(pre.Volume, 3), "volume_post_mm3": round(post.Volume, 3)}, key="pass_12_6_6a_style",
        record_extra={"print_orientation": PRINT_ORIENT})


def apply_6a():
    import Part
    keep = Part.makeCylinder(83.0, 11.5, C.V(0, 0, -113.7)).fuse(Part.makeCylinder(100.0, 42.0, C.V(0, 0, -102.2)))
    pre, post, feats = C.additive_pass(PART, PART, ops, keep)
    C.write_log(PART)
    return C.merge_record(PART, PART, C.material(PART), feats, {
        "b2": "option A (Quinn 2026-12-11): spigot drives the inner barrel, 6 radial C0 M6",
        "rim": list(RIM), "edge_break": EDGE_F, "spigot": list(SPIGOT), "spigot_fillets": list(SPIGOT_F), "gusset": list(GUSSET),
        "nut_pocket_recut": {"r": [POCKET[0], POCKET[1]], "w": POCKET[2], "z": list(POCKET[3]), "theta_deg": list(POCKET[4])},
        "threads_c0": {"rmin": C.THR["rmin"], "rmaj": C.THR["rmaj"], "pitch": C.THR["pitch"], **C0, "screw": "ISO 7380 M6 x 12, tip r 57.85"},
        "access": "driven through the te_backcap floor ports (6 x D11, z_F -124, theta 30 + 60n)",
        "material_change": "PETG -> PLA (12.6.6a restyle)",
        "volume_pre_mm3": round(pre.Volume, 3), "volume_post_mm3": round(post.Volume, 3),
        "print_orientation": PRINT_ORIENT})


def new_doc(pb):
    import FreeCAD as App
    pb.doc = App.newDocument(pb.part)
    return pb.doc


def main():
    """Preflight the saved production FCStd (features, volume, optimal bbox from its record; stored params slice and reference), then the passes.
    No saved FCStd: the parent builder's full build (full_part, new document, build_full), then the passes."""
    path = pd.PART_DIR / f"{PART}.FCStd"
    if path.is_file():
        print(f"PREFLIGHT {PART}: {C.preflight_line(common.preflight_check(path, **C.saved_expect(PART)))}", flush=True)
    else:
        P = C.load_parent("pd_te_spider_out")
        pb, d = P.full_part()
        new_doc(pb)
        P.build_full(pb, d)
    return apply()


if __name__ in ("pd_te_spider_out_6a", "__main__"):
    pd.run(main)
