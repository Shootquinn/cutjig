"""te_backcap_cup: PETG cup of the back cap (BC; LR2 F1). Revolve of the te_geo_backcap profile (aft wall, rod bore D20.5, upper bore D206, shoulder
z_F -40.2, lower bore D220), 12 x D6.6 bolt holes on PCD 221.0 blind to z_F -34.4, 12 radial M6 nut pockets (roof z_F -25.0, open at the OD, half-hex
inner end), 6 radial D4 ring-pin holes (theta 90/210/330, z_F -80.3 and -48.2), 6 radial D4 barrel dowel holes (theta 30 + 60n, z_F -123.5).
One Body, z_F, identity placement. Prints aft face (z_F 0) on the bed. Revolve seam at theta 15 deg (Topologist, 12.6.3).
Geometry from build_parts/te_geo_backcap.py backcap(p) (profiles and feature table); nothing re-derived here.
Run: freecadcmd build_parts/pd_te_backcap_cup.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402
import te_geo_backcap as GB  # noqa: E402

pd, common = B.pd, B.common
GB.common = common          # te_ key reads land in the Body ParamsSlice (step8pd records common.get)
PART = "te_backcap_cup"
SEAM_DEG = 15.0             # DECLARED 12.6.3 (Topologist): revolve seam clear of every hole and pocket
OVERRUN = 1.0               # DECLARED 12.6.4: cut tools start 1.0 outside the OD (no tangent start face); no material there
FEATS = ["cup and bores", "bolt hole", "nut pocket", "nut pocket pattern", "ring pin dowel hole", "ring pin dowel hole pattern",
         "barrel dowel hole", "barrel dowel hole pattern"]


def feat(geo, name):
    return [f for f in geo["parts"][PART]["features"] if f.get("name", f["feature"]) == name or f["feature"] == name]


def radial_off(theta, r):
    """AttachmentOffset of a YZ-plane sketch (local x = +Y, local y = +Z, normal +X): turned by theta about local y (= z_F), origin at radius r.
    Sketch normal = radial unit vector at theta, sketch x = tangential, sketch y = z_F."""
    import FreeCAD as App
    a = math.radians(theta)
    return App.Placement(pd.V(r * math.sin(a), 0.0, r * math.cos(a)), App.Rotation(pd.V(0, 1, 0), theta))


def seam_off():
    import FreeCAD as App
    return App.Placement(pd.V(), App.Rotation(pd.V(0, 1, 0), SEAM_DEG))


def nut_pts(rb, af, r_out):
    """Nut pocket plan at theta 0 (x radial, y tangential): half hex about the bolt axis (corners radial, flats at y = +-af/2), slot to r_out. CCW."""
    R = af / math.sqrt(3.0)
    return [(rb - R, 0.0), (rb - R / 2.0, -af / 2.0), (r_out, -af / 2.0), (r_out, af / 2.0), (rb - R / 2.0, af / 2.0)]


def check_sketch(sk, theta, r):
    gp = sk.getGlobalPlacement()
    n = gp.Rotation.multVec(pd.V(0, 0, 1))
    a = math.radians(theta)
    if abs(n.x - math.cos(a)) > 1e-9 or abs(n.y - math.sin(a)) > 1e-9 or abs(n.z) > 1e-9 or (gp.Base - pd.V(r * math.cos(a), r * math.sin(a), 0)).Length > 1e-9:
        raise RuntimeError(f"{sk.Label}: normal {n}, origin {gp.Base}; radial theta {theta} at r {r} expected")


def main():
    import FreeCAD as App
    import Part
    p = B.params()
    geo = GB.backcap(p)
    if geo["fallbacks"]:
        raise RuntimeError(f"te_ keys missing: {geo['fallbacks']}")
    prof = [tuple(q) for q in geo["parts"][PART]["profile"]]
    ro = max(q[0] for q in prof)
    bh = feat(geo, "bolt hole")[0]
    pk = feat(geo, "nut pocket")[0]
    rp = feat(geo, "ring pin hole")[0]
    db = feat(geo, "barrel dowel hole")[0]
    rb = bh["pcd"] / 2.0
    th = bh["theta_deg"]
    z_top, bh_len = bh["z_F"][1], bh["z_F"][1] - bh["z_F"][0]
    pk_z0, pk_z1 = pk["z_F"]
    npts = nut_pts(rb, pk["af"], ro + OVERRUN)
    if abs(npts[0][0] - pk["r"][0]) > 1e-4:
        raise RuntimeError(f"nut pocket inner corner {npts[0][0]} vs te_backcap.nut_pocket_r_in {pk['r'][0]}")
    rp_len, db_len = ro - rp["r"][0], ro - db["r"][0]
    rp_th, db_th = rp["theta_deg"], db["theta_deg"]
    rp_z, db_z = rp["z_F"], db["z_F"]
    for lst in (th, rp_th, db_th):
        sp = 360.0 / len(lst)
        if any(abs(lst[i] - lst[0] - sp * i) > 1e-9 for i in range(len(lst))):
            raise RuntimeError(f"azimuths {lst} are not an even polar pattern")

    # ---- reference solid (OCCT, z_F)
    w = Part.makePolygon([pd.V(r, 0, z) for r, z in prof] + [pd.V(prof[0][0], 0, prof[0][1])])
    ref = Part.Face(w).revolve(pd.V(), pd.V(0, 0, 1), 360.0)
    tools = []
    for t in th:
        x, y = B.polar(rb, t)
        tools.append(B.cyl_z(bh["d"] / 2.0, z_top - bh_len, z_top, x, y))
        pw = Part.makePolygon([pd.V(*B.polar(math.hypot(u, v), t + math.degrees(math.atan2(v, u))), pk_z0) for u, v in npts + npts[:1]])
        tools.append(Part.Face(pw).extrude(pd.V(0, 0, pk_z1 - pk_z0)))
    for t in rp_th:
        for z in rp_z:
            tools.append(B.cyl_radial(rp["d"], ro - rp_len, ro + OVERRUN, z, t))
    for t in db_th:
        tools.append(B.cyl_radial(db["d"], ro - db_len, ro + OVERRUN, db_z, t))
    for s in tools:
        ref = ref.cut(s)
    refs = {PART: B.solid(ref.removeSplitter())}

    feats = {PART: FEATS}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)

    sk = pb.sketch(b, "CupProfile", "XZ", seam_off())
    pb.poly(sk, list(prof), "p", ("r", "z"))
    B.lab(pb.revolve(b, sk, "cup_and_bores"), "cup and bores")

    sk = pb.sketch(b, "BoltHoleSketch", "XY", pd.off(n=z_top))
    for k, t in enumerate(th):
        x, y = B.polar(rb, t)
        pb.circle(sk, 0.0 if abs(x) < 1e-9 else x, 0.0 if abs(y) < 1e-9 else y, bh["d"], f"bolt{k:02d}")
    B.lab(pb.pocket(b, sk, bh_len, "bolt_hole"), "bolt hole")

    sk = pb.sketch(b, "NutPocketSketch", "XY", pd.off(n=pk_z1, spin=th[0]))
    pb.poly(sk, npts, "p", ("r", "t"))
    f = B.lab(pb.pocket(b, sk, pk_z1 - pk_z0, "nut_pocket"), "nut pocket")
    B.lab(pb.polar(b, f, len(th), "nut_pocket_pattern"), "nut pocket pattern")

    sk = pb.sketch(b, "RingPinHoleSketch", "YZ", radial_off(rp_th[0], ro + OVERRUN))
    for k, z in enumerate(rp_z):
        pb.circle(sk, 0.0, z, rp["d"], f"ringpin{k}")
    pb.doc.recompute()
    check_sketch(sk, rp_th[0], ro + OVERRUN)
    f = B.lab(pb.pocket(b, sk, rp_len + OVERRUN, "ring_pin_dowel_hole"), "ring pin dowel hole")
    B.lab(pb.polar(b, f, len(rp_th), "ring_pin_dowel_hole_pattern"), "ring pin dowel hole pattern")

    sk = pb.sketch(b, "BarrelDowelHoleSketch", "YZ", radial_off(db_th[0], ro + OVERRUN))
    pb.circle(sk, 0.0, db_z, db["d"], "barrel")
    pb.doc.recompute()
    check_sketch(sk, db_th[0], ro + OVERRUN)
    f = B.lab(pb.pocket(b, sk, db_len + OVERRUN, "barrel_dowel_hole"), "barrel dowel hole")
    B.lab(pb.polar(b, f, len(db_th), "barrel_dowel_hole_pattern"), "barrel dowel hole pattern")

    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_backcap_cup.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": FEATS,
                          "record": {"profile_rz": [list(q) for q in prof], "seam_deg": SEAM_DEG,
                                     "bolt_holes": [bh["d"], bh["pcd"], th, bh["z_F"]], "nut_pockets": [pk["af"], pk["height"], pk["r"], pk["z_F"]],
                                     "ring_pin_holes": [rp["d"], rp_th, rp_z, rp["r"]], "barrel_dowel_holes": [db["d"], db_th, db_z, db["r"]],
                                     "feature_counts": {"bore": 3, "bolt hole": len(th), "nut pocket": len(th), "ring pin dowel hole": len(rp_th) * len(rp_z),
                                                        "barrel dowel hole": len(db_th)},
                                     "print_orientation": "aft face (z_F 0) on the bed, build Z = -z_F"}})


pd.run(main)
