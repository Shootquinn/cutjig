"""Step 12.7 lane 3 (cage) helpers: jig2 reads, column-frame rotation, step8 json records and STEP export for the cage builders
(pd_stabilizer_ring.py, pd_cage_bracket.py, pd_cage_hardware.py, pd_drill_ring.py). Runs under freecadcmd."""
import json
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
ROOT = pathlib.Path(HERE).parent
os.environ["STEP8_PD_DIR"] = str(ROOT / "parts_cache" / "step8")
import step8pd as pd  # noqa: E402
import step8lib as L  # noqa: E402
import step8col as C  # noqa: E402


def J(p, k):
    return L.G(p, "jig2." + k)


def heights(p):
    """Start-pose z_S of the cage: ring bottom/top, upper and lower block spans (column frame, moving group at dz 0)."""
    S = pd.load_module("stabilizer")
    d = S.dims(p)
    dz = J(p, "poses.dz")
    cl = L.G(p, "guide.carriage_length")
    up_top = J(p, "cage.upper_block_top_at_top_stop") - dz["top_stop"]
    lo_bot = J(p, "cage.lower_block_bottom_min_at_capture_end") - dz["capture_end"]
    return dict(S=S, d=d, zb=d["z0"], zt=d["z0"] + d["t"], up=(up_top - cl, up_top), lo=(lo_bot, lo_bot + cl), dz=dz)


def rot(sh, deg):
    s = sh.copy()
    s.rotate(pd.V(), pd.V(0, 0, 1), deg)
    return s


def write_record(part, ids, meta):
    """parts_cache/step8/<part>.json in the shape step8_assemble reads, from the saved FCStd; STEP of all instances to output/step8/<part>.step."""
    import FreeCAD as App
    import Part
    path = pathlib.Path(pd.PART_DIR) / f"{part}.FCStd"
    doc = App.openDocument(str(path))
    shapes = []
    try:
        objs = {o.Label: o for o in doc.Objects if o.TypeId in ("PartDesign::Body", "Part::Feature") and not (o.TypeId == "Part::Feature" and o.getParentGeoFeatureGroup() is not None and o.getParentGeoFeatureGroup().TypeId == "PartDesign::Body")}
        insts = []
        for iid in ids:
            sh = Part.getShape(objs[iid]).copy()
            b = sh.optimalBoundingBox(True, False)
            insts.append({"id": iid, "valid": bool(sh.isValid()), "solids": len(sh.Solids), "volume_mm3": round(sh.Volume, 3),
                          "bbox": [round(v, 3) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)]})
            shapes.append(sh)
    finally:
        App.closeDocument(doc.Name)
    step = ROOT / "output" / "step8" / f"{part}.step"
    Part.makeCompound(shapes).exportStep(str(step))
    rec = dict(meta)
    rec.update({"part": part, "step": f"output/step8/{part}.step", "instances": insts})
    path.with_suffix(".json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"CAGE_RECORD_OK {part} {len(insts)} instances", flush=True)
    return rec


# ------------------------------------------------------------------ plate outlines (12.7 lane 14: pd_stabilizer_ring.py, pd_drill_ring.py)
def sharp_corners(face):
    """[(x, y, convex)] at every vertex of the outer wire where the two edges meet at an angle (tangent joins skipped)."""
    import Part
    w = face.OuterWire
    out = []
    for v in w.Vertexes:
        p = v.Point
        es = [e for e in w.Edges if any((x.Point - p).Length < 1e-6 for x in e.Vertexes)]
        if len(es) != 2:
            continue
        dirs = []
        for e in es:
            u = e.FirstParameter if (e.valueAt(e.FirstParameter) - p).Length < 1e-6 else e.LastParameter
            tg = e.tangentAt(u)
            q = e.valueAt(u + (1e-3 if u == e.FirstParameter else -1e-3) * (e.LastParameter - e.FirstParameter))
            if tg.dot(q - p) < 0:
                tg = -tg
            dirs.append(tg.normalize())
        if dirs[0].dot(dirs[1]) < -1 + 1e-6:          # straight through: tangent join
            continue
        bis = (dirs[0] + dirs[1]).normalize()
        convex = face.distToShape(Part.Vertex(p + bis * 0.05))[0] < 1e-7      # bisector point on the material: interior angle < 180
        out.append((p.x, p.y, convex))
    return out


def rounded_rect(s0, s1, t0, t1, r):
    import Part
    import te_6a_common as T
    return Part.Face(T.fillet_wire_xy([(s0, t0), (s1, t0), (s1, t1), (s0, t1)], [r] * 4))


def plate_cut_stats(solid, margin):
    """Shop numbers for a flat plate from its mid-thickness section: through holes by diameter, jigsaw path (outline, bore, windows), concave corner arcs
    (each one a relief hole or a jigsaw turn), envelope and the blank (envelope + 2 margin, up to the next 5 mm)."""
    import math as m
    import Part
    import FreeCAD as App
    bb = solid.BoundBox
    wires = solid.slice(App.Vector(0, 0, 1), (bb.ZMin + bb.ZMax) / 2)
    face = Part.makeFace(wires, "Part::FaceMakerBullseye")
    holes, path, concave = {}, 0.0, 0
    for w in wires:
        e = w.Edges
        if len(e) == 1 and type(e[0].Curve).__name__ == "Circle" and e[0].Curve.Radius < 20:
            k = round(2 * e[0].Curve.Radius, 2)
            holes[k] = holes.get(k, 0) + 1
            continue
        path += w.Length
        for ed in e:
            if type(ed.Curve).__name__ == "Circle" and ed.Curve.Radius < 25 and not ed.isClosed():
                c = ed.Curve.Center
                if face.distToShape(Part.Vertex(App.Vector(c.x, c.y, (bb.ZMin + bb.ZMax) / 2)))[0] > 1e-6:
                    concave += 1
    up5 = lambda v: 5.0 * m.ceil((v - 1e-6) / 5.0)
    env = [round(bb.XLength, 2), round(bb.YLength, 2), round(bb.ZLength, 2)]
    return {"through_holes_by_d": {f"{k:g}": n for k, n in sorted(holes.items())}, "jigsaw_mm": round(path, 1), "concave_corners": concave,
            "envelope": env, "blank": [up5(max(env[:2]) + 2 * margin), up5(min(env[:2]) + 2 * margin), env[2]], "net_area_mm2": round(face.Area, 1)}


def union_face(faces):
    """One planar face (outer wire only) from overlapping XY faces at z 0: extrude 1, fuse, refine, take the z 0 face."""
    import Part
    sols = [f.extrude(pd.V(0, 0, 1)) for f in faces]
    s = sols[0].fuse(sols[1:]).removeSplitter()
    if len(s.Solids) != 1:
        raise RuntimeError(f"union_face: {len(s.Solids)} solids")
    bot = [f for f in s.Faces if f.BoundBox.ZLength < 1e-9 and abs(f.BoundBox.ZMin) < 1e-9]
    if len(bot) != 1:
        raise RuntimeError(f"union_face: {len(bot)} bottom faces")
    return Part.Face(bot[0].OuterWire)


def round_face(face, r_convex, r_concave):
    """Every concave corner r_concave (offset out, back in), then every convex corner r_convex (offset in, back out); arc joins, lines and circles stay."""
    f = face.makeOffset2D(r_concave, 0).makeOffset2D(-r_concave, 0).makeOffset2D(-r_convex, 0).makeOffset2D(r_convex, 0)
    if len(f.Faces) != 1 or not f.isValid():
        raise RuntimeError("round_face: offset result not one valid face")
    return f.Faces[0]
