"""Top-frame 60 deg gusset plates (Detail 12.7 lane 1): printed PLA, one on top and one under the bars at each triangle vertex (6). Ids top_gusset_<pair>_<u|l>, pair
ab (azimuth 90), ac (210), bc (330); u on the bar tops (z_S 1681.05 up), l under the bar bottoms (down to 1621.05).
Outline (plan, jig frame): each bar's footprint from its end back jig2.frame.gusset_plate[2] 100 with a full round r 30 end (lobe), plus the convex hull of the
last 60 of both bars (the corner web over the vertex gap); convex corners r 10, concave junctions r 5 (sketch arcs, frozen outline transcribed by from_face).
Thickness 8; 4 x D6.6 through, 2 per bar on its slot lines s 296 / 326 at the lobe centre, M6 into roll-in T-nuts; r 1 edge break on every edge.
Tree: Plate (Pad of the outline, XY sketch at the plate bottom, 8 up), Holes (Hole through, sketch at the plate top), EdgeBreak (Fillet r 1, all edges).
Body.Placement identity (jig frame). Run: freecadcmd build_parts/pd_top_gusset.py from the repo root (STEP8_PD_REBUILD=1 to replace)."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402

PAIRS = {"ab": 90.0, "ac": 210.0, "bc": 330.0}
FEATS = {f"top_gusset_{k}_{lv}": ["Plate", "Holes", "EdgeBreak"] for k in PAIRS for lv in "ul"}
PLA = 1.24e-6
JUNCTION_R = 5.0
EDGE_R = 1.0


def hull(pts):
    pts = sorted(set(pts))
    cross = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], q) <= 0:
            up.pop()
        up.append(q)
    return lo[:-1] + up[:-1]


def outline(p, pair):
    """(plan face at z 0, [hole centres xy]) for the vertex of `pair`."""
    import FreeCAD as App
    import Part
    g = lambda k: L.G(p, k)
    R = g("frame_upper.radius")
    ln, sh = g("jig2.frame.top_bar_length"), g("jig2.frame.top_bar_shift")
    _, _, back, rc = g("jig2.frame.gusset_plate")
    COL = pd.load_module("frame_upper").C.COL
    vaz = math.radians(PAIRS[pair])
    vtx = (math.cos(vaz), math.sin(vaz))
    faces, front, holes = [], [], []
    for x in pair:
        a = math.radians(COL[x])
        u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        P = lambda s, t: (s * u[0] + t * v[0], s * u[1] + t * v[1])
        sg = 1.0 if vtx[0] * v[0] + vtx[1] * v[1] > 0 else -1.0
        te = sg * ln / 2 + sh
        tb = te - sg * back
        rect = [P(R - 30, tb), P(R + 30, tb), P(R + 30, te), P(R - 30, te)]
        faces.append(Part.Face(Part.makePolygon([App.Vector(*q, 0) for q in rect + rect[:1]])))
        c = P(R, tb)
        faces.append(Part.Face(Part.Wire(Part.makeCircle(30.0, App.Vector(*c, 0)))))
        front += [P(R - 30, te - sg * 60), P(R + 30, te - sg * 60), P(R + 30, te), P(R - 30, te)]
        holes += [P(R - 15, tb), P(R + 15, tb)]
    hp = hull(front)
    faces.append(Part.Face(Part.makePolygon([App.Vector(*q, 0) for q in hp + hp[:1]])))
    sol = [q.extrude(App.Vector(0, 0, 1)) for q in faces]
    so = sol[0].fuse(sol[1:]).removeSplitter()
    f = [q for q in so.Faces if abs(q.BoundBox.ZMax) < 1e-9 and abs(q.BoundBox.ZMin) < 1e-9][0]
    f = f.makeOffset2D(-rc, 0).makeOffset2D(rc, 0)
    f = f.makeOffset2D(JUNCTION_R, 0).makeOffset2D(-JUNCTION_R, 0)
    f = f.Faces[0]
    return f, holes


def main():
    import FreeCAD as App
    p = L.params()
    g = lambda k: L.G(p, k)
    zb0, zb1 = g("jig2.frame.top_bar_z")
    th, hd, _, _ = g("jig2.frame.gusset_plate")
    pb = pd.PartBuild("top_gusset", FEATS)
    pb.preflight({})
    for pair in PAIRS:
        face, holes = outline(p, pair)
        for lv, z0 in (("u", zb1), ("l", zb0 - th)):
            b = pb.body(f"top_gusset_{pair}_{lv}")
            sk = pb.sketch(b, "Outline", "XY", pd.off(0, 0, z0))
            pb.from_face(sk, face, note="Frozen lobed outline (bar straps r 30 lobes, corner web, r 10 convex, r 5 concave). Edit handles: Pad Plate.Length, AttachmentOffset.")
            plate = pb.pad(b, sk, th, "Plate")
            sk = pb.sketch(b, "HoleCentres", "XY", pd.off(0, 0, z0 + th))
            for i, (hx, hy) in enumerate(holes):
                pb.circle(sk, hx, hy, hd, f"m6_{i}")
            hl = pb.hole(b, sk, hd, "Holes")
            fl = b.newObject("PartDesign::Fillet", "EdgeBreak")
            fl.Base = (hl, ["Edge1"])
            fl.UseAllEdges = True
            fl.Radius = EDGE_R
            pb._done(fl)
            print(f"GUSSET top_gusset_{pair}_{lv} volume {fl.Shape.Volume:.1f} bbox {fl.Shape.BoundBox}", flush=True)
    pb.save()
    d = App.openDocument(str(pd.PART_DIR / "top_gusset.FCStd"))
    try:
        inst = [(o.Label, o.Shape.copy()) for o in d.Objects if o.TypeId == "PartDesign::Body"]
        L.export_part("top_gusset", inst, {
            "module": "build_parts/pd_top_gusset.py", "make": "printed PLA, 6 off (3 vertices x top and bottom), printed flat", "material": "printed",
            "mass_kg": {i: round(s.Volume * PLA, 4) for i, s in inst},
            "features": [f"plate {th:.0f} thick, lobed outline over both bars at each 60 deg vertex, r 10 convex, r 5 concave junctions, r 1 edge break",
                         f"4 x D{hd} through, 2 per bar on the slot lines, M6 x 16 into roll-in T-nuts (24 total)"]})
    finally:
        App.closeDocument(d.Name)
    print("LANE1_EXPORT_OK top_gusset 6", flush=True)


pd.run(main)
