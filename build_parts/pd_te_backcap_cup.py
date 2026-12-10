"""te_backcap_cup: PETG cup of the back cap (BC; LR2 F1). Production build (12.6.5).
Revolve of the te_geo_backcap profile (aft wall, rod bore D20.5, upper bore D206, shoulder z_F -40.2, lower bore D220) with 0.5 x 45 deg chamfers on the
two bed-face edges (OD r 118 and rod bore r 10.25 at z_F 0); 12 x D6.6 bolt holes on PCD 221.0 blind to te_backcap.bolt_hole_z_bottom, each with a 90 deg
entry countersink D7.6 at the bed face; 12 radial M6 nut pockets (roof z_F -25.0, open at the OD, half-hex inner end, te_backcap.nut_pocket);
6 radial D4 ring-pin holes (theta 90/210/330, z_F -80.3 and -48.2) and 6 radial D4 barrel dowel holes (theta 30 + 60n, z_F -123.5), each a flat-roof
hole: round on the +z_F half, vertical sides and a flat roof tangent to the D4 circle on the -z_F half, so the print roof (build Z = -z_F) is a 4.0 bridge
and the loaded roof line stays on the dowel axis plane (Designer D-2; lane note B7).
One Body, z_F, identity placement. Prints aft face (z_F 0) on the bed. Revolve seam at te_backcap.seam_deg.
Geometry from build_parts/te_geo_backcap.py backcap(p) (profiles and feature table) plus the 12.6.5 keys te_backcap.bed_chamfer, bolt_csk.
Run: freecadcmd build_parts/pd_te_backcap_cup.py from the repo root (STEP8_PD_REBUILD=1 to replace the 12.6.4 FCStd). Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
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


def seam_off(deg):
    import FreeCAD as App
    return App.Placement(pd.V(), App.Rotation(pd.V(0, 1, 0), deg))


def chamfer_corners(prof, corners, c):
    """Replace each listed profile corner (r, z) by two points c back along its two edges (45 deg chamfer c x c); order and CCW sense kept."""
    out = []
    n = len(prof)
    for i, q in enumerate(prof):
        if not any(abs(q[0] - k[0]) < 1e-9 and abs(q[1] - k[1]) < 1e-9 for k in corners):
            out.append(q)
            continue
        a, b = prof[i - 1], prof[(i + 1) % n]
        for s in (a, b):
            L = math.hypot(s[0] - q[0], s[1] - q[1])
            out.append((round(q[0] + c * (s[0] - q[0]) / L, 6), round(q[1] + c * (s[1] - q[1]) / L, 6)))
    return out


def nut_pts(rb, af, r_out):
    """Nut pocket plan at theta 0 (x radial, y tangential): half hex about the bolt axis (corners radial, flats at y = +-af/2), slot to r_out. CCW."""
    R = af / math.sqrt(3.0)
    return [(rb - R, 0.0), (rb - R / 2.0, -af / 2.0), (r_out, -af / 2.0), (r_out, af / 2.0), (rb - R / 2.0, af / 2.0)]


def flat_roof_hole(pb, sk, z, d, name):
    """Flat-roof hole outline in a radial sketch (x tangential, y = z_F): arc of radius d/2 over the +z_F half, vertical sides x = +-d/2 tangent to it,
    flat roof at y = z - d/2 (the build top, build Z = -z_F). Named handles <name>_x / <name>_y (centre), <name>_d, <name>_roof_y. DoF 0."""
    import Part
    import Sketcher
    r = d / 2.0
    A = sk.addGeometry(Part.ArcOfCircle(Part.Circle(pd.V(0, z, 0), pd.V(0, 0, 1), r), 0.0, math.pi), False)
    L1 = sk.addGeometry(Part.LineSegment(pd.V(-r, z, 0), pd.V(-r, z - r, 0)), False)
    L2 = sk.addGeometry(Part.LineSegment(pd.V(-r, z - r, 0), pd.V(r, z - r, 0)), False)
    L3 = sk.addGeometry(Part.LineSegment(pd.V(r, z - r, 0), pd.V(r, z, 0)), False)
    sk.addConstraint(Sketcher.Constraint("Tangent", A, 2, L1, 1))
    sk.addConstraint(Sketcher.Constraint("Coincident", L1, 2, L2, 1))
    sk.addConstraint(Sketcher.Constraint("Coincident", L2, 2, L3, 1))
    sk.addConstraint(Sketcher.Constraint("Tangent", L3, 2, A, 1))
    sk.addConstraint(Sketcher.Constraint("Vertical", L1))
    sk.addConstraint(Sketcher.Constraint("Vertical", L3))
    sk.addConstraint(Sketcher.Constraint("Horizontal", L2))
    i = sk.addConstraint(Sketcher.Constraint("Diameter", A, d))
    sk.renameConstraint(i, name + "_d")
    pb._pin(sk, A, 3, 0.0, z, name + "_x", name + "_y")
    pb._pin(sk, L2, 1, -r, z - r, name + "_roof_x", name + "_roof_y", free=(name + "_roof_x",))


def flat_roof_tool(d, r0, r1, z, theta):
    """OCCT reference of flat_roof_hole run radially from r0 to r1 at azimuth theta: D cylinder fused with the roof box (-z_F half)."""
    import Part
    r = d / 2.0
    box = Part.makeBox(r1 - r0, d, r, pd.V(r0, -r, z - r))
    box.rotate(pd.V(), pd.V(0, 0, 1), theta)
    t = B.cyl_radial(d, r0, r1, z, theta).fuse(box).removeSplitter()
    return t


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
    seam = B.g(p, "te_backcap.seam_deg")
    over = B.g(p, "te_backcap.tool_overrun")
    ch = B.g(p, "te_backcap.bed_chamfer")
    csk_d, csk_a = B.g(p, "te_backcap.bolt_csk")
    prof0 = [tuple(q) for q in geo["parts"][PART]["profile"]]
    ro = max(q[0] for q in prof0)
    z_bed = max(q[1] for q in prof0)
    prof = chamfer_corners(prof0, [q for q in prof0 if abs(q[1] - z_bed) < 1e-9], ch)      # the two aft-face (bed) corners
    bh = feat(geo, "bolt hole")[0]
    pk = feat(geo, "nut pocket")[0]
    rp = feat(geo, "ring pin hole")[0]
    db = feat(geo, "barrel dowel hole")[0]
    rb = bh["pcd"] / 2.0
    th = bh["theta_deg"]
    z_top, bh_len = bh["z_F"][1], bh["z_F"][1] - bh["z_F"][0]
    pk_z0, pk_z1 = pk["z_F"]
    npts = nut_pts(rb, pk["af"], ro + over)
    if abs(npts[0][0] - pk["r"][0]) > 1e-4:
        raise RuntimeError(f"nut pocket inner corner {npts[0][0]} vs te_backcap.nut_pocket_r_in {pk['r'][0]}")
    if npts[0][0] - min(q[0] for q in prof0 if q[1] < -12.0 and q[0] > 50) < B.g(p, "te_backcap.wall_min"):
        raise RuntimeError("nut pocket inner web below te_backcap.wall_min")
    rp_len, db_len = ro - rp["r"][0], ro - db["r"][0]
    rp_th, db_th = rp["theta_deg"], db["theta_deg"]
    rp_z, db_z = rp["z_F"], db["z_F"]
    for lst in (th, rp_th, db_th):
        sp = 360.0 / len(lst)
        if any(abs(lst[i] - lst[0] - sp * i) > 1e-9 for i in range(len(lst))):
            raise RuntimeError(f"azimuths {lst} are not an even polar pattern")
    h_csk = (csk_d - bh["d"]) / 2.0 / math.tan(math.radians(csk_a / 2.0))

    # ---- reference solid (OCCT, z_F)
    w = Part.makePolygon([pd.V(r, 0, z) for r, z in prof] + [pd.V(prof[0][0], 0, prof[0][1])])
    ref = Part.Face(w).revolve(pd.V(), pd.V(0, 0, 1), 360.0)
    tools = []
    for t in th:
        x, y = B.polar(rb, t)
        tools.append(B.cyl_z(bh["d"] / 2.0, z_top - bh_len, z_top, x, y))
        tools.append(Part.makeCone(bh["d"] / 2.0, csk_d / 2.0, h_csk, pd.V(x, y, z_top - h_csk), pd.V(0, 0, 1)))
        pw = Part.makePolygon([pd.V(*B.polar(math.hypot(u, v), t + math.degrees(math.atan2(v, u))), pk_z0) for u, v in npts + npts[:1]])
        tools.append(Part.Face(pw).extrude(pd.V(0, 0, pk_z1 - pk_z0)))
    for t in rp_th:
        for z in rp_z:
            tools.append(flat_roof_tool(rp["d"], ro - rp_len, ro + over, z, t))
    for t in db_th:
        tools.append(flat_roof_tool(db["d"], ro - db_len, ro + over, db_z, t))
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

    sk = pb.sketch(b, "CupProfile", "XZ", seam_off(seam))
    pb.poly(sk, list(prof), "p", ("r", "z"))
    B.lab(pb.revolve(b, sk, "cup_and_bores"), "cup and bores")

    sk = pb.sketch(b, "BoltHoleSketch", "XY", pd.off(n=z_top))
    for k, t in enumerate(th):
        x, y = B.polar(rb, t)
        pb.circle(sk, 0.0 if abs(x) < 1e-9 else x, 0.0 if abs(y) < 1e-9 else y, bh["d"], f"bolt{k:02d}")
    B.lab(B.hole_feature(pb, b, sk, bh["d"], "bolt_hole", bh_len, (csk_d, csk_a)), "bolt hole")

    sk = pb.sketch(b, "NutPocketSketch", "XY", pd.off(n=pk_z1, spin=th[0]))
    pb.poly(sk, npts, "p", ("r", "t"))
    f = B.lab(pb.pocket(b, sk, pk_z1 - pk_z0, "nut_pocket"), "nut pocket")
    B.lab(pb.polar(b, f, len(th), "nut_pocket_pattern"), "nut pocket pattern")

    sk = pb.sketch(b, "RingPinHoleSketch", "YZ", radial_off(rp_th[0], ro + over))
    for k, z in enumerate(rp_z):
        flat_roof_hole(pb, sk, z, rp["d"], f"ringpin{k}")
    pb.doc.recompute()
    check_sketch(sk, rp_th[0], ro + over)
    f = B.lab(pb.pocket(b, sk, rp_len + over, "ring_pin_dowel_hole"), "ring pin dowel hole")
    B.lab(pb.polar(b, f, len(rp_th), "ring_pin_dowel_hole_pattern"), "ring pin dowel hole pattern")

    sk = pb.sketch(b, "BarrelDowelHoleSketch", "YZ", radial_off(db_th[0], ro + over))
    flat_roof_hole(pb, sk, db_z, db["d"], "barrel")
    pb.doc.recompute()
    check_sketch(sk, db_th[0], ro + over)
    f = B.lab(pb.pocket(b, sk, db_len + over, "barrel_dowel_hole"), "barrel dowel hole")
    B.lab(pb.polar(b, f, len(db_th), "barrel_dowel_hole_pattern"), "barrel dowel hole pattern")

    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_backcap_cup.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": FEATS,
                          "record": {"pass": "production 12.6.5", "profile_rz": [list(q) for q in prof], "seam_deg": seam, "bed_chamfer": ch,
                                     "bolt_holes": [bh["d"], bh["pcd"], th, bh["z_F"]], "bolt_csk": [csk_d, csk_a],
                                     "nut_pockets": [pk["af"], pk["height"], pk["r"], pk["z_F"]],
                                     "ring_pin_holes": [rp["d"], rp_th, rp_z, rp["r"], "flat roof toward -z_F"],
                                     "barrel_dowel_holes": [db["d"], db_th, db_z, db["r"], "flat roof toward -z_F"],
                                     "feature_counts": {"bore": 3, "bolt hole": len(th), "nut pocket": len(th), "ring pin dowel hole": len(rp_th) * len(rp_z),
                                                        "barrel dowel hole": len(db_th)},
                                     "print_orientation": "aft face (z_F 0) on the bed, build Z = -z_F"}})


pd.run(main)
