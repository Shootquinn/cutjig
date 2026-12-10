"""te_backcap_plate: PETG plate closing the cup rim (BC; LR2 F7). Revolve of the te_geo_backcap profile: OD D220 line-to-line in the cup bore, floor bore
D141 (z_F -118.5 to -116.5), barrel socket D152.6 x 10 from the bottom face; 6 radial D4 barrel dowel holes (theta 30 + 60n, z_F -123.5) through the socket wall.
One Body, z_F, identity placement. Prints top face (z_F -116.5) on the bed, socket opening up. Revolve seam at theta 15 deg (Topologist, 12.6.3).
Geometry from build_parts/te_geo_backcap.py backcap(p).
Run: freecadcmd build_parts/pd_te_backcap_plate.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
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
SEAM_DEG = 15.0             # DECLARED 12.6.3 (Topologist)
OVERRUN = 1.0               # DECLARED 12.6.4: the dowel-hole tool starts 1.0 outside the plate OD
FEATS = ["plate and bores", "barrel dowel hole", "barrel dowel hole pattern"]


def radial_off(theta, r):
    """YZ-plane sketch turned by theta about z_F, origin at radius r: normal radial, sketch x tangential, sketch y = z_F."""
    import FreeCAD as App
    a = math.radians(theta)
    return App.Placement(pd.V(r * math.sin(a), 0.0, r * math.cos(a)), App.Rotation(pd.V(0, 1, 0), theta))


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
    db = [f for f in geo["parts"][PART]["features"] if f.get("name") == "barrel dowel hole"][0]
    db_th, db_z = db["theta_deg"], db["z_F"]
    cup_db = [f for f in geo["parts"]["te_backcap_cup"]["features"] if f.get("name") == "barrel dowel hole"][0]
    r_end = cup_db["r"][0]                       # dowel inner end r 73.0 (te_backcap.dowel_barrel_hole_depth); passes the socket bore r 76.3
    sp = 360.0 / len(db_th)
    if any(abs(db_th[i] - db_th[0] - sp * i) > 1e-9 for i in range(len(db_th))):
        raise RuntimeError(f"azimuths {db_th} are not an even polar pattern")
    if not r_end < db["r"][0]:
        raise RuntimeError(f"dowel inner end r {r_end} does not pass the socket bore r {db['r'][0]}")

    w = Part.makePolygon([pd.V(r, 0, z) for r, z in prof] + [pd.V(prof[0][0], 0, prof[0][1])])
    ref = Part.Face(w).revolve(pd.V(), pd.V(0, 0, 1), 360.0)
    for t in db_th:
        ref = ref.cut(B.cyl_radial(db["d"], r_end, ro + OVERRUN, db_z, t))
    refs = {PART: B.solid(ref.removeSplitter())}

    feats = {PART: FEATS}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    sk = pb.sketch(b, "PlateProfile", "XZ", App.Placement(pd.V(), App.Rotation(pd.V(0, 1, 0), SEAM_DEG)))
    pb.poly(sk, list(prof), "p", ("r", "z"))
    B.lab(pb.revolve(b, sk, "plate_and_bores"), "plate and bores")
    sk = pb.sketch(b, "BarrelDowelHoleSketch", "YZ", radial_off(db_th[0], ro + OVERRUN))
    pb.circle(sk, 0.0, db_z, db["d"], "barrel")
    pb.doc.recompute()
    check_sketch(sk, db_th[0], ro + OVERRUN)
    f = B.lab(pb.pocket(b, sk, ro + OVERRUN - r_end, "barrel_dowel_hole"), "barrel dowel hole")
    B.lab(pb.polar(b, f, len(db_th), "barrel_dowel_hole_pattern"), "barrel dowel hole pattern")
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_backcap_plate.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": FEATS,
                          "record": {"profile_rz": [list(q) for q in prof], "seam_deg": SEAM_DEG,
                                     "barrel_dowel_holes": [db["d"], db_th, db_z, [db["r"][0], ro]],
                                     "feature_counts": {"bore": 2, "barrel dowel hole": len(db_th)},
                                     "print_orientation": "top face (z_F -116.5) on the bed, socket opening up"}})


pd.run(main)
