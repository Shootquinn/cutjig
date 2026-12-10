"""Step 12.6 top-end probe for tests/test_topend.py. Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_topend.py
Read-only on every FCStd (never saves). Writes results/probes/topend.json (sentinel TOPEND_PROBE_OK; TOPEND_PROBE_MISSING with the missing inputs named).
Parts are read in z_F from parts_cache/topend/<part>.FCStd (one Body per instance, Label = instance id); the assembly from output/topend/topend_assembly.FCStd.

Sections written:
  parts.<pid>: feature_labels (Body Group labels per instance), n_boolean (PartDesign::Boolean count), teeth (count per record `teeth` entry: solids of
               the common with a 0.2 mm shell at the entry radius about the entry axis over its band), hole_d (distinct cylinder diameters <= 40 of the
               part's inner cylindrical faces), params_slice and params_sha (Body ParamsSlice, ParamsSha256)
  internal:    every top-end instance pair at its z_F position: pair count, common volume per pair over 1e-9, the pairs over 0.01 mm3 (TE-B8)
  box_holes:   te_support_box hole axes (vertical cylinders of diameter te_box.bolt_hole_d) in the lobe frame [r, t] per instance (TE-H2)
  ring_holes:  Sean's drill_ring FCStd vertical cylinders of diameter ring.support_box_hole_d per lobe in the lobe frame (TE-H3)
  tooth_surface: per geometry_samples.json member, the largest distance of a sample point to the built part (TE-B15)
  pinion_axes, bevel_face, gear_pairs, psru, race, stack, rod (TE-M1 to TE-M7)
  assembly, step, links, poses, join (TE-A1 to TE-A5; same schema as probe_step8_assembly.py, whose `rows` is loaded from its AST: that probe runs
               its main() at import)
Env: TOPEND_PROBE_OUT (output json), TOPEND_CACHE (records and FCStds), TOPEND_ASM_OUT (folder with topend_assembly.FCStd and .step),
TOPEND_NO_MAIN=1 (import the functions only)."""
import ast
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
OUT = pathlib.Path(os.environ.get("TOPEND_PROBE_OUT") or ROOT / "results" / "probes" / "topend.json")
CACHE = pathlib.Path(os.environ.get("TOPEND_CACHE") or ROOT / "parts_cache" / "topend")
ASM_DIR = pathlib.Path(os.environ.get("TOPEND_ASM_OUT") or ROOT / "output" / "topend")
FCSTD, STEP = ASM_DIR / "topend_assembly.FCStd", ASM_DIR / "topend_assembly.step"
SAMPLES = ROOT / "results" / "topend" / "geometry_samples.json"
SEAN_RING = ROOT / "parts_cache" / "step8" / "drill_ring.FCStd"
ASM_SRC = ROOT / "tests" / "probes" / "probe_step8_assembly.py"
POSES = ("load", "start", "capture_end", "park", "top_stop")
LOBES_DEG = (90.0, 210.0, 330.0)
SENTINEL = "TOPEND_PROBE_OK"
OVL = 0.01


def sean_rows():
    """`rows` from probe_step8_assembly.py, loaded from its AST (the module runs main() at import)."""
    tree = ast.parse(ASM_SRC.read_text(encoding="utf-8"))
    fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "rows"]
    ns = {}
    exec(compile(ast.Module(body=fn, type_ignores=[]), str(ASM_SRC), "exec"), ns)
    return ns["rows"]


def params():
    sys.path.insert(0, str(ROOT / "build_parts"))
    import common
    return common, common.load_params()


def bbox(sh):
    b = sh.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


def box_gap(a, b):
    d = [max(0.0, max(a[k], b[k]) - min(a[k + 3], b[k + 3])) for k in range(3)]
    return math.sqrt(sum(v * v for v in d))


def internal_sweep(shapes, gear_ids=()):
    """{id: shape} in one frame: every pair; returns {"pairs": n, "common": {a|b: v > 1e-9}, "over": [[a, b, v] with v > OVL]}.
    A pair with an id in gear_ids takes its common through clip_common with a 1 mm grow (amendment 12.6.4 P4d)."""
    ids = sorted(shapes)
    gear_ids = set(gear_ids)
    n, com, over = 0, {}, []
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            n += 1
            if box_gap(bbox(shapes[a]), bbox(shapes[b])) > 1e-6:
                continue
            v = clip_common(shapes[a], shapes[b], 1.0)[0] if (a in gear_ids or b in gear_ids) else shapes[a].common(shapes[b]).Volume
            if v > 1e-9:
                com[f"{a}|{b}"] = v
            if v > OVL:
                over.append([a, b, v])
    return {"pairs": n, "common": com, "over": over}


def vertical_holes(sh, d, tol=0.05):
    """Centres [x, y] of cylindrical faces of diameter d (within tol) with a vertical axis."""
    out = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Cylinder" or abs(2 * s.Radius - d) > tol:
            continue
        ax = s.Axis
        if abs(abs(ax.z) - 1.0) > 1e-6:
            continue
        c = s.Center
        if not any(math.hypot(c.x - x, c.y - y) < 1e-3 for x, y in out):
            out.append([c.x, c.y])
    return out


def to_lobe(xy, lobe_deg):
    a = math.radians(lobe_deg)
    x, y = xy
    return [x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)]


def by_lobe(points):
    """{lobe_deg: [[r, t], ...]} assigning each point to the nearest lobe azimuth."""
    out = {str(l): [] for l in LOBES_DEG}
    for x, y in points:
        az = math.degrees(math.atan2(y, x)) % 360.0
        l = min(LOBES_DEG, key=lambda L: abs((az - L + 180.0) % 360.0 - 180.0))
        out[str(l)].append(to_lobe((x, y), l))
    return out


def teeth_entries(rec, ins):
    """Tooth shells for one instance: the instance teeth list (own axis), else the record list (amendment 12.6.4 P4a)."""
    return ins.get("teeth") or rec.get("teeth", [])


def clip_near(a, b, margin):
    """(small, big clipped to small's bbox grown by margin, clip box [xmin, ymin, zmin, xmax, ymax, zmax]); small = the shape with the
    shorter bbox diagonal. One helper for P4b (flank_gap) and P4d (clip_common)."""
    import FreeCAD as App
    import Part
    small, big = (a, b) if a.BoundBox.DiagonalLength <= b.BoundBox.DiagonalLength else (b, a)
    bb = small.BoundBox
    box = [bb.XMin - margin, bb.YMin - margin, bb.ZMin - margin, bb.XMax + margin, bb.YMax + margin, bb.ZMax + margin]
    clip = Part.makeBox(box[3] - box[0], box[4] - box[1], box[5] - box[2], App.Vector(*box[:3]))
    return small, big.common(clip), box


def clip_common(a, b, margin=3.0):
    """(common volume, clip box). The common of a and b lies inside small's bbox, which the clip contains, so the volume equals the
    full-shape common; the boolean runs on the clipped big shape (amendment 12.6.4 P4d: full helical gears about 500 s per pair)."""
    small, near, box = clip_near(a, b, margin)
    return (small.common(near).Volume if near.Solids else 0.0), box


def flank_gap(a, b, margin=3.0):
    """Least distance a to b with the larger shape clipped to the smaller's bbox enlarged by margin (amendment 12.6.4 P4b:
    full-gear distToShape on the 96T drill set returns a false 0 at a toe vertex 69 to 268 from the pinion). Falls back to the
    full call when the clip is empty (gap over margin)."""
    small, near, _ = clip_near(a, b, margin)
    return small.distToShape(near)[0] if near.Solids else small.distToShape(b if small is a else a)[0]


def count_teeth(sh, entry):
    """Solids in the common of the part with a 0.2 mm cylindrical shell of radius entry['r'] about entry['axis'] ([[point], [dir]]) over entry['band']."""
    import FreeCAD as App
    import Part
    V = App.Vector
    (px, py, pz), (dx, dy, dz) = entry["axis"]
    lo, hi = entry["band"]
    d = V(dx, dy, dz).normalize()
    base = V(px, py, pz) + d * lo
    shell = Part.makeCylinder(entry["r"] + 0.1, hi - lo, base, d).cut(Part.makeCylinder(entry["r"] - 0.1, hi - lo, base, d))
    return len(sh.common(shell).Solids)


def cyl_axes(sh, d, tol=0.05):
    out = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ == "Cylinder" and abs(2 * s.Radius - d) <= tol:
            out.append({"point": [s.Center.x, s.Center.y, s.Center.z], "dir": [s.Axis.x, s.Axis.y, s.Axis.z]})
    return out


def hole_diams(sh, dmax=40.0):
    ds = set()
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Cylinder" or 2 * s.Radius > dmax:
            continue
        u0, u1, v0, v1 = f.ParameterRange
        pt = f.valueAt((u0 + u1) / 2, (v0 + v1) / 2)
        n = f.normalAt((u0 + u1) / 2, (v0 + v1) / 2)
        rad = pt - s.Center
        rad = rad - s.Axis * rad.dot(s.Axis)
        if rad.dot(n) < 0:                       # face normal points at the axis: material outside, a hole
            ds.add(round(2 * s.Radius, 3))
    return sorted(ds)


def tip_radius_at(sh, z):
    import FreeCAD as App
    pts = []
    for w in sh.slice(App.Vector(0, 0, 1), z):
        for e in w.Edges:
            pts += [math.hypot(p.x, p.y) for p in e.discretize(Deflection=0.005)]
    return max(pts) if pts else None


def sym_axis(sh):
    """Unit symmetry axis of a solid of revolution-like part: the principal axis whose moment differs most from the other two."""
    import FreeCAD as App
    m = sh.MatrixOfInertia
    import numpy as np  # FreeCAD ships numpy
    a = np.array([[m.A11, m.A12, m.A13], [m.A21, m.A22, m.A23], [m.A31, m.A32, m.A33]])
    w, v = np.linalg.eigh(a)
    gaps = [min(abs(w[i] - w[j]) for j in range(3) if j != i) for i in range(3)]
    k = int(max(range(3), key=lambda i: gaps[i]))
    ax = v[:, k]
    ax = ax if ax[2] >= 0 else -ax
    return [float(ax[0]), float(ax[1]), float(ax[2])]


def axis_xy(sh, tol=0.005):
    """Plan position of a part's revolve axis from geometry (amendment 12.6.4 P4c): cylindrical faces parallel to z grouped by
    centre xy within tol; the group with the largest face area wins (journals, bores, tip cylinders), so an off-axis pocket
    does not move it. Centre of mass when no such face exists."""
    groups = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Cylinder" or abs(abs(s.Axis.z) - 1.0) > 1e-9:
            continue
        c = (s.Center.x, s.Center.y)
        for gr in groups:
            if abs(gr[0][0] - c[0]) <= tol and abs(gr[0][1] - c[1]) <= tol:
                gr[1] += f.Area
                break
        else:
            groups.append([c, f.Area])
    if not groups:
        return [sh.CenterOfMass.x, sh.CenterOfMass.y]
    return list(max(groups, key=lambda gr: gr[1])[0])


def hex_faces(sh, af, tol=0.5):
    """Planar faces with a horizontal normal at distance af / 2 (within tol) from the z axis: z band [min, max] and the measured across-flats (2 x mean distance)."""
    ds, zs = [], []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Plane":
            continue
        n = f.normalAt(0, 0)
        if abs(n.z) > 1e-6:
            continue
        c = f.CenterOfMass
        dist = abs(c.x * n.x + c.y * n.y)
        if abs(dist - af / 2.0) <= tol and math.hypot(c.x, c.y) < af:
            ds.append(dist)
            zs += [f.BoundBox.ZMin, f.BoundBox.ZMax]
    if not ds:
        return None
    return {"af": 2 * sum(ds) / len(ds), "z": [min(zs), max(zs)], "n_faces": len(ds)}


# ------------------------------------------------------------------ readers
def open_bodies(path):
    """{Label: (Body or feature object, global shape, doc)}; caller closes the doc."""
    import FreeCAD as App
    import Part
    doc = App.openDocument(str(path))
    out = {}
    for o in doc.Objects:
        if o.TypeId in ("PartDesign::Body", "App::Link") or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup()):
            sh = Part.getShape(o).copy()
            if sh.ShapeType == "Compound" and len(sh.Solids) == 1:   # FreeCAD 1.1.4: Body shape is a one-solid compound (A-B2-4)
                sh = sh.Solids[0]
            out[o.Label] = (o, sh)
    return doc, out


def missing_inputs(common, p):
    miss = []
    if not CACHE.is_dir() or not any(CACHE.glob("*.json")):
        miss.append(f"{CACHE} records (12.6.4)")
    if not any(k.startswith("te_") for k in p):
        miss.append("params te_ block (12.6.2)")
    return miss


def main():
    t0 = time.time()
    common, p = params()
    data = {"sentinel": SENTINEL, "run_started_epoch": t0, "parts": {}, "assembly": {"path": str(FCSTD), "exists": FCSTD.is_file()},
            "step": {"path": str(STEP), "exists": STEP.is_file()}, "links": {}, "poses": {}}
    miss = missing_inputs(common, p)
    if miss:
        data = {"sentinel": "TOPEND_PROBE_MISSING", "missing": miss, "run_started_epoch": t0}
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
        print("TOPEND_PROBE_MISSING " + "; ".join(miss), flush=True)
        return
    import FreeCAD as App
    V = App.Vector
    recs = {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(CACHE.glob("*.json"))}
    shapes = {}
    for pid, r in recs.items():
        fc = CACHE / f"{pid}.FCStd"
        e = {"exists": fc.is_file(), "instances": {}}
        data["parts"][pid] = e
        if not fc.is_file():
            continue
        e["mtime"] = fc.stat().st_mtime
        doc, objs = open_bodies(fc)
        try:
            for ins in r.get("instances", []):
                got = objs.get(ins["id"])
                if got is None:
                    continue
                o, sh = got
                b = o if o.TypeId == "PartDesign::Body" else (o.LinkedObject if o.TypeId == "App::Link" else None)
                ie = {"type": o.TypeId}
                if b is not None and b.TypeId == "PartDesign::Body":
                    ie["feature_labels"] = [f.Label for f in b.Group if f.isDerivedFrom("PartDesign::Feature")]
                    ie["n_boolean"] = sum(1 for f in b.Group if f.TypeId == "PartDesign::Boolean")
                    props = b.PropertiesList
                    ie["params_slice"] = b.ParamsSlice if "ParamsSlice" in props else None
                    ie["params_sha"] = b.ParamsSha256 if "ParamsSha256" in props else None
                ie["teeth"] = {t["name"]: count_teeth(sh, t) for t in teeth_entries(r, ins)}
                ie["hole_d"] = hole_diams(sh)
                ie["com"] = list(sh.CenterOfMass) if sh.Solids else None
                ie["bbox"] = bbox(sh)
                e["instances"][ins["id"]] = ie
                shapes[ins["id"]] = (pid, sh)
        finally:
            App.closeDocument(doc.Name)
    gear_ids = {i["id"] for r in recs.values() for i in r.get("instances", []) if r.get("teeth") or i.get("teeth")}
    data["internal"] = internal_sweep({k: v[1] for k, v in shapes.items()}, gear_ids)
    # box and ring holes
    bd = common.get(p, "te_box.bolt_hole_d")
    data["box_holes"] = {k: by_lobe(vertical_holes(sh, bd)) for k, (pid, sh) in shapes.items() if pid == "te_support_box"}
    if SEAN_RING.is_file():
        doc, objs = open_bodies(SEAN_RING)
        try:
            ring = objs.get("drill_ring")
            data["ring_holes"] = by_lobe(vertical_holes(ring[1], common.get(p, "ring.support_box_hole_d"))) if ring else None
            data["ring_mtime"] = SEAN_RING.stat().st_mtime
        finally:
            App.closeDocument(doc.Name)
    # tooth surfaces
    if SAMPLES.is_file():
        smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
        ts = {}
        for member, m in (smp.get("members") or {}).items():
            got = shapes.get(m.get("instance"))
            if got is None:
                ts[member] = {"n": 0, "max_dist": None, "error": f"instance {m.get('instance')} not built"}
                continue
            d = [got[1].distToShape(__import__("Part").Vertex(V(*pt)))[0] for pt in m["points"]]
            ts[member] = {"n": len(d), "max_dist": max(d) if d else None}
        data["tooth_surface"] = ts
    # mesh relations (z_F)
    data["pinion_axes"] = []
    for k, (pid, sh) in shapes.items():
        if pid in ("te_pinion_drill", "te_pinion_iris"):
            ax = cyl_axes(sh, common.get(p, "te_pinion.bore_d"))
            if ax:
                pt, d = ax[0]["point"], ax[0]["dir"]
                data["pinion_axes"].append({"id": k, "set": "drill" if pid.endswith("drill") else "iris", "point": pt, "dir": d})
    data["bevel_face"] = {}
    for k, (pid, sh) in shapes.items():
        if pid in ("te_drill_flange", "te_iris_bevel"):
            band = recs[pid].get("tooth_band_z")
            if band:
                z1, z2 = band[0] + 0.25 * (band[1] - band[0]), band[0] + 0.75 * (band[1] - band[0])
                data["bevel_face"]["drill" if pid == "te_drill_flange" else "iris"] = {"z": [z1, z2], "tip_r": [tip_radius_at(sh, z1), tip_radius_at(sh, z2)],
                                                                                      "axis": sym_axis(sh), "com_xy": [sh.CenterOfMass.x, sh.CenterOfMass.y]}
    data["gear_pairs"] = []
    for pid, r in recs.items():
        for ins in r.get("instances", []):
            for other in ins.get("meshes_with", []):
                if ins["id"] < other and ins["id"] in shapes and other in shapes:
                    a, b = shapes[ins["id"]][1], shapes[other][1]
                    v, box = clip_common(a, b, 3.0)   # P4d
                    data["gear_pairs"].append({"a": ins["id"], "b": other, "common": v, "clip_box": box, "least_flank": flank_gap(a, b)})
    data["psru"] = {}
    for stage in ("in", "out"):
        pl = [list(sh.CenterOfMass)[:2] for k, (pid, sh) in shapes.items() if pid == f"te_planet_{stage}"]
        ring = [list(sh.CenterOfMass)[:2] for k, (pid, sh) in shapes.items() if pid == f"te_ring_{stage}"]
        sun = [axis_xy(shapes["te_sun_shaft"][1])] if "te_sun_shaft" in shapes else []   # geometric axis (P4c)
        data["psru"][stage] = {"planet_centres": pl, "ring_axis": ring[0] if ring else None, "sun_axis": sun[0] if sun else None}
    balls = [sh for k, (pid, sh) in shapes.items() if pid == "te_race_ball"]
    fl = [sh for k, (pid, sh) in shapes.items() if pid == "te_drill_flange"]
    ib = [sh for k, (pid, sh) in shapes.items() if pid == "te_iris_bevel"]
    data["race"] = {"centres": [list(b.CenterOfMass) for b in balls],
                    "to_flank": [[fl[0].distToShape(b)[0] if fl else None, ib[0].distToShape(b)[0] if ib else None] for b in balls]}
    data["stack"] = {pid: [sh.BoundBox.ZMin, sh.BoundBox.ZMax] for k, (pid, sh) in shapes.items()
                     if pid in ("te_backcap_cup", "te_backcap_plate", "te_ring_spacer_lower", "te_ring_spacer_mid")}
    rod = next((sh for k, (pid, sh) in shapes.items() if pid == "te_rod"), None)
    sun = shapes.get("te_sun_shaft", (None, None))[1]
    hub = next((sh for k, (pid, sh) in shapes.items() if pid == "te_iris_flange"), None)
    af = common.get(p, "te_rod.af")
    seat_on = recs.get("te_sun_shaft", {}).get("seat_on")
    seat = shapes.get(seat_on, (None, None))[1] if seat_on else None
    data["rod"] = {"z": [rod.BoundBox.ZMin, rod.BoundBox.ZMax] if rod else None, "length": rod.BoundBox.ZLength if rod else None,
                   "af": (hex_faces(rod, af) or {}).get("af") if rod else None,
                   "sun_hex": hex_faces(sun, af) if sun else None, "hub_hex": hex_faces(hub, af) if hub else None,
                   "seat": {"partner": seat_on, "least": sun.distToShape(seat)[0], "common": clip_common(sun, seat, 1.0)[0]} if (sun and seat) else None,   # P4d
                   "sun_seated_from": "te_sun_shaft built on its seat (z_F)"}
    # assembly
    if FCSTD.is_file():
        rows = sean_rows()
        import Part
        data["assembly"]["mtime"] = FCSTD.stat().st_mtime
        doc = App.openDocument(str(FCSTD))
        try:
            sh = doc.getObject("Poses")
            links = [o for o in doc.Objects if o.TypeId == "App::Link"]
            for o in links:
                lo = o.LinkedObject
                data["links"][o.Label] = {"type": o.TypeId, "linked_type": lo.TypeId if lo is not None else None, "linked_label": lo.Label if lo is not None else None,
                                          "link_transform": bool(o.LinkTransform), "placement": {}, "bbox": {},
                                          "source_z": lo.Placement.Base.z if lo is not None else None}   # TE-A2 base = link z - source z (12.6.4 P3)
            if sh is not None:
                for i, n in enumerate(POSES):
                    data["poses"][n] = {"index": i, "dz_cell": float(sh.get("B%d" % (4 + i)))}
                for i, n in enumerate(POSES):
                    sh.set("B1", str(i))
                    doc.recompute()
                    data["poses"][n]["dz_moving_selected"] = float(sh.get("B2"))
                    for o in links:
                        r = data["links"][o.Label]
                        r["placement"][n] = rows(o.Placement)
                        r["bbox"][n] = bbox(Part.getShape(o))
                        if n == "start":
                            r["volume"] = Part.getShape(o).Volume
                sh.set("B1", "1")
            zs = [r["placement"]["start"][2][3] - (r["source_z"] or 0.0) for r in data["links"].values() if "start" in r["placement"]]
            data["join"] = {"base_z_start": zs[0] if zs else None, "spread": (max(zs) - min(zs)) if zs else None}
            data["assembly"]["link_volume_sum_start"] = sum(r.get("volume", 0.0) for r in data["links"].values())
            data["shim_instances"] = [k for k in data["links"] if "shim" in k.lower()]
        finally:
            App.closeDocument(doc.Name)
        if STEP.is_file():
            import Import
            data["step"]["mtime"] = STEP.stat().st_mtime
            d2 = App.newDocument("te_stepvol")
            Import.insert(str(STEP), d2.Name)
            data["step"]["volume"] = sum(o.Shape.Volume for o in d2.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids)
            App.closeDocument(d2.Name)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("%s %d parts, %d internal pairs %.1f s" % (SENTINEL, len(data["parts"]), data["internal"]["pairs"], time.time() - t0), flush=True)


if "FreeCAD" in sys.modules and os.environ.get("TOPEND_NO_MAIN") != "1":
    try:
        main()
    except BaseException:
        import traceback
        traceback.print_exc()
        print("TOPEND_PROBE_FAIL", flush=True)
