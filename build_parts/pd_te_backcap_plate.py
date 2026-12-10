"""te_backcap_plate: PETG plate closing the cup rim (BC; LR2 F7). Production build (12.6.5).
Revolve of the te_geo_backcap profile (OD D220 line-to-line in the cup bore, floor bore D141 z_F -118.5 to -116.5, barrel socket D152.6 x 10 from the
bottom face) with 0.5 x 45 deg chamfers on the two bed-face edges (OD r 110 and floor bore r 70.5 at z_F -116.5); 6 radial D4 barrel dowel holes
(theta 30 + 60n, z_F -123.5) through the socket wall, each a flat-roof hole: round on the +z_F half (the plate's own -Z load bears there, on the
hole floor in print), vertical sides and a flat roof tangent to the D4 circle on the -z_F half, a 4.0 bridge at the build top (Designer D-2).
One Body, z_F, identity placement. Prints top face (z_F -116.5) on the bed, socket opening up (build Z = -z_F). Revolve seam at te_backcap.seam_deg.
Geometry from build_parts/te_geo_backcap.py backcap(p) plus the 12.6.5 key te_backcap.bed_chamfer.
Run: freecadcmd build_parts/pd_te_backcap_plate.py from the repo root (STEP8_PD_REBUILD=1 to replace the 12.6.4 FCStd). Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402
import te_geo_backcap as GB  # noqa: E402

pd, common = B.pd, B.common
GB.common = common          # te_ key reads land in the Body ParamsSlice
PART = "te_backcap_plate"
FEATS = ["plate and bores", "barrel dowel hole", "barrel dowel hole pattern"]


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
    prof0 = [tuple(q) for q in geo["parts"][PART]["profile"]]
    ro = max(q[0] for q in prof0)
    z_bed = max(q[1] for q in prof0)
    prof = chamfer_corners(prof0, [q for q in prof0 if abs(q[1] - z_bed) < 1e-9], ch)      # the two top-face (bed) corners
    db = [f for f in geo["parts"][PART]["features"] if f.get("name") == "barrel dowel hole"][0]
    db_th, db_z = db["theta_deg"], db["z_F"]
    cup_db = [f for f in geo["parts"]["te_backcap_cup"]["features"] if f.get("name") == "barrel dowel hole"][0]
    r_end = cup_db["r"][0]                       # dowel inner end r 73.0 (te_backcap.dowel_barrel_hole_depth); passes the socket bore r 76.3
    sp = 360.0 / len(db_th)
    if any(abs(db_th[i] - db_th[0] - sp * i) > 1e-9 for i in range(len(db_th))):
        raise RuntimeError(f"azimuths {db_th} are not an even polar pattern")
    if not r_end < db["r"][0]:
        raise RuntimeError(f"dowel inner end r {r_end} does not pass the socket bore r {db['r'][0]}")
    z_bot = min(q[1] for q in prof0)
    if db_z - db["d"] / 2.0 - z_bot < B.g(p, "te_backcap.wall_min"):
        raise RuntimeError("flat roof web to the plate bottom below te_backcap.wall_min")

    w = Part.makePolygon([pd.V(r, 0, z) for r, z in prof] + [pd.V(prof[0][0], 0, prof[0][1])])
    ref = Part.Face(w).revolve(pd.V(), pd.V(0, 0, 1), 360.0)
    for t in db_th:
        ref = ref.cut(flat_roof_tool(db["d"], r_end, ro + over, db_z, t))
    refs = {PART: B.solid(ref.removeSplitter())}

    feats = {PART: FEATS}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    sk = pb.sketch(b, "PlateProfile", "XZ", seam_off(seam))
    pb.poly(sk, list(prof), "p", ("r", "z"))
    B.lab(pb.revolve(b, sk, "plate_and_bores"), "plate and bores")
    sk = pb.sketch(b, "BarrelDowelHoleSketch", "YZ", radial_off(db_th[0], ro + over))
    flat_roof_hole(pb, sk, db_z, db["d"], "barrel")
    pb.doc.recompute()
    check_sketch(sk, db_th[0], ro + over)
    f = B.lab(pb.pocket(b, sk, ro + over - r_end, "barrel_dowel_hole"), "barrel dowel hole")
    B.lab(pb.polar(b, f, len(db_th), "barrel_dowel_hole_pattern"), "barrel dowel hole pattern")
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_backcap_plate.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": FEATS,
                          "record": {"pass": "production 12.6.5", "profile_rz": [list(q) for q in prof], "seam_deg": seam, "bed_chamfer": ch,
                                     "barrel_dowel_holes": [db["d"], db_th, db_z, [db["r"][0], ro], "flat roof toward -z_F"],
                                     "feature_counts": {"bore": 2, "barrel dowel hole": len(db_th)},
                                     "print_orientation": "top face (z_F -116.5) on the bed, socket opening up, build Z = -z_F"}})


pd.run(main)
