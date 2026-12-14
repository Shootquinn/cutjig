"""Drill ring, final plate design (Step 12.7 lane 14). 6061-T6 plate 12, jigsaw-cut outline, drilled. Keys jig2.plates.drill, ring.thickness, ring.clearance_bore,
ring.support_box_holes, ring.support_box_hole_d, link.socket_bolts, link.angle; plate z from Quinn's start pose (ring.py dims: z_S 1744.39, the top-end join datum).
Outline (trefoil): band r 130 (bore D260, back cap r 118 passes) to r 185 (covers every printed link-socket flange, s 125..176.3 at the lobe azimuths), three lobes
at 90 / 210 / 330 with sides t +-40 out to s 266 under the top-end support-box pads (s 178.8..262, t +-36; box holes at s 238 / 252 sit 14 = 2.1 D from the tip).
Convex corners r 10, concave lobe roots r 20 (D40 relief or jigsaw, jig2.plates.drill). The band between lobes carries ring closure only: each lobe takes its box
on the same radial as its link socket.
Holes: 4 x D6.6 per lobe (M6, support box), 4 x D5.8 per lobe (M5 x 16 into the socket inserts).
One Body, identity placement. Feature tree: Plate (Pad of the rounded outline), LinkHoles, BoxHoles (Pockets of sketch circles).
Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_drill_ring.py from the repo root. Sentinels STEP8_PD_OK, CAGE_RECORD_OK."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import cage_common as K  # noqa: E402  (sets STEP8_PD_DIR before step8pd loads)
import te_6a_common as T  # noqa: E402

pd, L, C = K.pd, K.L, K.C
PART = "drill_ring"


def main():
    import FreeCAD as App
    import Part
    p = L.params()
    R = pd.load_module("ring")
    d = R.dims(p)
    dp = K.J(p, "plates.drill")
    z0, th = d["z0"], d["t"]
    pb = pd.PartBuild(PART, {PART: []})
    if pb.path.is_file() and not pd.REBUILD:
        raise RuntimeError(f"{pb.path} exists; STEP8_PD_REBUILD=1 to replace")
    pb.doc = App.newDocument(PART)
    b = pb.body(PART)
    bd = T.Build(pb, b)

    hw, tip = dp["lobe_hw"], dp["tip_s"]
    lobe = Part.Face(Part.makePolygon([pd.V(a, c, 0) for a, c in [(100.0, -hw), (tip, -hw), (tip, hw), (100.0, hw), (100.0, -hw)]]))
    face = K.union_face([Part.Face(Part.Wire(Part.makeCircle(dp["band_r"])))] + [K.rot(lobe, th_) for th_ in R.LOBE_THETA])
    corners = K.sharp_corners(face)
    face = K.round_face(face, dp["r_convex"], dp["r_concave"])
    ring = face.cut(Part.Face(Part.Wire(Part.makeCircle(d["bore"])))).Faces[0]
    bd.pad("Plate", "PlateOutline", "XY", pd.off(0, 0, z0), ring, th,
           "Drill ring trefoil: bore D260, band to r 185, lobes t +-40 to s 266 at 90 / 210 / 330 (jig2.plates.drill). Convex corners r 10, concave r 20 in the sketch (2D offset rounding).")
    top = pd.off(0, 0, z0 + th + 0.5)
    circ = lambda pts, r: Part.makeCompound([Part.Face(Part.Wire(Part.makeCircle(r, pd.V(x_, y_, 0)))) for x_, y_ in pts])
    link = [C.to_world_xy(t_, s, tt) for t_ in d["link_th"] for s, tt in C.LINK_BOLT_ST]
    bd.pocket("LinkHoles", "LinkCentres", "XY", top, circ(link, d["sock_d"] / 2), th + 1.0, "4 x D5.8 per lobe: M5 x 16 from the ring top into the link-socket inserts.")
    box = [C.to_world_xy(t_, r, tt) for t_ in R.LOBE_THETA for r, tt in d["box_pts"]]
    bd.pocket("BoxHoles", "BoxCentres", "XY", top, circ(box, d["box_d"] / 2), th + 1.0, "4 x D6.6 per lobe: M6 x 25 from below into the support-box nut pockets.")

    T.finish(pb, PART, bd)
    stats = K.plate_cut_stats(bd.ref, K.J(p, "plates.shop")["blank_margin"])
    K.write_record(PART, [PART], {
        "module": "build_parts/pd_drill_ring.py", "make": "jigsaw-cut 6061-T6 plate 12, drilled (output/plates/drill_ring_template)", "material": "aluminium", "moves": True,
        "features": ["plate 12, trefoil: bore D260, band to r 185, lobes t +-40 to s 266 at 90 / 210 / 330 (jig2.plates.drill); convex corners r 10, concave lobe roots r 20",
                     "band r 185 covers each printed link-socket flange (s 125..176.3); r 185 at the column azimuths 30 / 150 / 270 (limit ring.r_max_at_rail 235)",
                     "3 x 4 PVC link socket bolts D5.8 (M5 clearance) at the socket pattern, r 150 (link.angle): the ring rides the link pipes",
                     "3 x 4 drive support-box M6 clearance D6.6 per lobe at ring.support_box_holes (top-end interface positions unchanged; 14 = 2.1 D to the lobe tip)"],
        "record": {"plate": dp, "plate_z": [z0, z0 + th], "sharp_corners": len(corners), "cut": stats}})


pd.run(main)
