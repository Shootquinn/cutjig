"""te_ring_spacer_lower: PETG ring spacer of the back-cap stack (BC; LR2 F8). Revolve of the te_geo_backcap profile: annulus r 103 to 110, OD line-to-line
in the cup bore D220, faces line-to-line with the stack members above and below (te_geo_backcap section 3). No holes.
One Body, z_F, identity placement. Prints flat. Revolve seam at theta 15 deg (Topologist, 12.6.3).
Run: freecadcmd build_parts/pd_te_ring_spacer_lower.py from the repo root. Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import te_b2_common as B  # noqa: E402
import te_geo_backcap as GB  # noqa: E402

pd, common = B.pd, B.common
GB.common = common          # te_ key reads land in the Body ParamsSlice
PART = "te_ring_spacer_lower"
SEAM_DEG = 15.0             # DECLARED 12.6.3 (Topologist)
FEATS = ["spacer ring"]


def main():
    import FreeCAD as App
    import Part
    p = B.params()
    geo = GB.backcap(p)
    if geo["fallbacks"]:
        raise RuntimeError(f"te_ keys missing: {geo['fallbacks']}")
    prof = [tuple(q) for q in geo["parts"][PART]["profile"]]
    w = Part.makePolygon([pd.V(r, 0, z) for r, z in prof] + [pd.V(prof[0][0], 0, prof[0][1])])
    refs = {PART: B.solid(Part.Face(w).revolve(pd.V(), pd.V(0, 0, 1), 360.0))}
    feats = {PART: FEATS}
    pb = pd.PartBuild(PART, feats)
    for iid, r in refs.items():
        if pb.path.is_file() and not pd.REBUILD:
            common.preflight_check(pb.path, expected_features=feats[iid], body=iid, expected_shape=r, params_lookup=pd.params_now)
    B.preflight_refs(pb, feats, refs)
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    sk = pb.sketch(b, "SpacerProfile", "XZ", App.Placement(pd.V(), App.Rotation(pd.V(0, 1, 0), SEAM_DEG)))
    pb.poly(sk, list(prof), "p", ("r", "z"))
    B.lab(pb.revolve(b, sk, "spacer_ring"), "spacer ring")
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_ring_spacer_lower.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": FEATS,
                          "record": {"profile_rz": [list(q) for q in prof], "seam_deg": SEAM_DEG, "feature_counts": {"spacer ring": 1},
                                     "print_orientation": "flat"}})


pd.run(main)
