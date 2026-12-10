"""te_ring_spacer_lower: PETG ring spacer of the back-cap stack (BC; LR2 F8). Production build (12.6.5).
Revolve of the te_geo_backcap profile: annulus r 103 to 110, OD line-to-line in the cup bore D220, faces line-to-line with the stack members above and
below (te_geo_backcap section 3), with 0.5 x 45 deg chamfers on the two bed-face edges (bottom face, r 103 and r 110). No holes.
One Body, z_F, identity placement. Prints flat, bottom face on the bed. Revolve seam at te_backcap.seam_deg.
Run: freecadcmd build_parts/pd_te_ring_spacer_lower.py from the repo root (STEP8_PD_REBUILD=1 to replace the 12.6.4 FCStd). Sentinels STEP8_PD_OK, TE_B2_RECORD_OK."""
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
PART = "te_ring_spacer_lower"
FEATS = ["spacer ring"]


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


def main():
    import FreeCAD as App
    import Part
    p = B.params()
    geo = GB.backcap(p)
    if geo["fallbacks"]:
        raise RuntimeError(f"te_ keys missing: {geo['fallbacks']}")
    seam = B.g(p, "te_backcap.seam_deg")
    ch = B.g(p, "te_backcap.bed_chamfer")
    prof0 = [tuple(q) for q in geo["parts"][PART]["profile"]]
    z_bed = min(q[1] for q in prof0)
    prof = chamfer_corners(prof0, [q for q in prof0 if abs(q[1] - z_bed) < 1e-9], ch)      # the two bottom-face (bed) corners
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
    sk = pb.sketch(b, "SpacerProfile", "XZ", App.Placement(pd.V(), App.Rotation(pd.V(0, 1, 0), seam)))
    pb.poly(sk, list(prof), "p", ("r", "z"))
    B.lab(pb.revolve(b, sk, "spacer_ring"), "spacer ring")
    pb.save()
    B.write_record(PART, {"ids": [PART], "module": "build_parts/pd_te_ring_spacer_lower.py", "make": "print", "material": "PETG", "rotates": True,
                          "print_round": True, "features": FEATS,
                          "record": {"pass": "production 12.6.5", "profile_rz": [list(q) for q in prof], "seam_deg": seam, "bed_chamfer": ch,
                                     "feature_counts": {"spacer ring": 1}, "print_orientation": "flat, bottom face on the bed"}})


pd.run(main)
