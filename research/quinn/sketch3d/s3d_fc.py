"""Step 12.2 FreeCAD stage (freecadcmd, FreeCAD 1.1.4, Python 3.11): solids, clash matrix, STEP/FCStd export, STEP re-import.

Environment: S3D_PLAN (plan.json from s3d_plan.py), S3D_OUT (output dir), S3D_POSES (comma list), S3D_STAGES
(subset of solids,clash,export), S3D_MESH (dir for render meshes, optional), S3D_LOG (log file).
FreeCAD exits 0 on uncaught exceptions: the caller checks the sentinel line and the artifact mtimes.
"""
import json
import math
import os
import time
import traceback

import FreeCAD as App
import Part

V = App.Vector
PLAN = json.load(open(os.environ["S3D_PLAN"], encoding="utf-8"))
OUT = os.environ["S3D_OUT"]
POSES = [p for p in os.environ.get("S3D_POSES", ",".join(PLAN["poses_order"])).split(",") if p]
STAGES = set(os.environ.get("S3D_STAGES", "solids,clash,export").split(","))
MESH = os.environ.get("S3D_MESH")
LOG = open(os.environ.get("S3D_LOG", os.path.join(OUT, "fc_stage.log")), "a", encoding="utf-8")
ROOT = PLAN["root"]
FUZZ, V_MIN, T_MIN, PITCH_TOL = 0.05, 1.0, 0.05, 0.05


def log(msg):
    LOG.write(time.strftime("%H:%M:%S ") + msg + "\n")
    LOG.flush()


def dump(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1)


# ---------------------------------------------------------------- primitives

def face_xz(poly):
    pts = [V(r, 0, z) for r, z in poly]
    return Part.Face(Part.makePolygon(pts + [pts[0]]))


def prim_shape(p):
    t = p["type"]
    if t == "revolve_z":
        out = []
        for poly in p["polys"]:
            f = face_xz(poly)
            if f.Area < 1e-9:
                continue
            out.append(f.revolve(V(0, 0, 0), V(0, 0, 1), 360))
        return out
    if t == "revolve_radial":
        th = math.radians(p["theta"])
        d = V(math.cos(th), math.sin(th), 0)
        out = []
        for poly in p["polys"]:
            pts = [V(u * d.x, u * d.y, p["zc"] + h) for u, h in poly]
            f = Part.Face(Part.makePolygon(pts + [pts[0]]))
            if f.Area < 1e-9:
                continue
            out.append(f.revolve(V(0, 0, p["zc"]), d, 360))
        return out
    z0, z1 = p["z"]
    if t == "prism":
        out = []
        for poly in p["polys"]:
            pts = [V(x, y, z0) for x, y in poly]
            w = Part.makePolygon(pts + [pts[0]])
            f = Part.Face(w)
            if f.Area < 1e-9:
                continue
            out.append(f.extrude(V(0, 0, z1 - z0)))
        return out
    if t == "cyl":
        return [Part.makeCylinder(p["r"], z1 - z0, V(p["c"][0], p["c"][1], z0), V(0, 0, 1))]
    raise ValueError(t)


def fuse_all(shapes):
    if len(shapes) == 1:
        s = shapes[0]
    else:
        s = shapes[0].multiFuse(shapes[1:])
    try:
        s = s.removeSplitter()
    except Exception:
        pass
    if s.ShapeType == "Compound" and len(s.Solids) == 1:
        s = s.Solids[0]
    return s


def load_base(file):
    doc = App.openDocument(os.path.join(ROOT, file), True)
    best = None
    for o in doc.Objects:
        sh = getattr(o, "Shape", None)
        if sh is None or sh.isNull() or not sh.Solids:
            continue
        if not getattr(o, "Visibility", True) and best is not None:
            continue
        if o.InList:   # consumed by a later feature
            continue
        if best is None or sh.Volume > best[1].Volume:
            best = (o.Name, sh.copy())
    App.closeDocument(doc.Name)
    s = best[1]
    if s.ShapeType == "Compound" and len(s.Solids) == 1:
        s = s.Solids[0]
    return best[0], s


def bbox_list(s):
    b = s.optimalBoundingBox()
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


# ---------------------------------------------------------------- per pose

def build_pose(pose):
    t0 = time.time()
    pp = PLAN["poses"][pose]
    shapes, rows, base_parts, errors = {}, [], {}, []
    for sd in pp["solids"]:
        i = sd["id"]
        try:
            if sd["form"] == "base_part":
                name, s = load_base(sd["base"]["file"])
                b = s.optimalBoundingBox()
                dz = sd["base"]["s1_z_min"] - b.ZMin
                s = s.copy()
                s.translate(V(0, 0, dz))
                base_parts[i] = {"file": sd["base"]["file"], "object": name,
                                 "transform": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, dz], [0, 0, 0, 1]]}
            else:
                parts = []
                for p in sd["prims"]:
                    parts += prim_shape(p)
                s = fuse_all(parts)
                if sd.get("rotate_z"):
                    s.rotate(V(0, 0, 0), V(0, 0, 1), sd["rotate_z"])
            if sd.get("translate"):
                s.translate(V(*sd["translate"]))
        except Exception as e:
            errors.append(f"{i}: {e}")
            log(f"BUILD ERROR {pose} {i}: {traceback.format_exc()}")
            continue
        shapes[i] = s
        row = {k: sd[k] for k in ("id", "source_sketch", "revision", "form", "moves") if k in sd}
        row.update(bbox=bbox_list(s), volume=s.Volume, is_valid=bool(s.isValid()), axis_theta=sd.get("axis_theta"),
                   n_solids=len(s.Solids))
        for k in ("simplification", "xy_exempt", "status", "copy_of", "screw", "note"):
            if sd.get(k) is not None:
                row[k] = sd[k]
        rows.append(row)
    dump(f"solids_{pose}.json", {"pose": pose, "tip_z_S": pp["tip_z_S"], "solids": rows, "build_errors": errors,
                                 "base_parts": base_parts})
    log(f"POSE {pose} solids {len(rows)} errors {len(errors)} {time.time() - t0:.1f}s")
    return shapes, rows, base_parts


def gap(b1, b2):
    return max(max(b1[k] - b2[k + 3], b2[k] - b1[k + 3]) for k in range(3))


def pitch_r_3d(shape, theta):
    """Back-face radius of a revolved pinion (largest planar face normal to the radial axis) less the S2-3 heel offset."""
    d = V(math.cos(math.radians(theta)), math.sin(math.radians(theta)), 0)
    best = None
    for f in shape.Faces:
        if f.Surface.__class__.__name__ != "Plane":
            continue
        n = f.normalAt(*f.Surface.parameter(f.CenterOfMass))
        if abs(abs(n.dot(d)) - 1) > 1e-6:
            continue
        u = f.CenterOfMass.dot(d)
        key = (round(f.Area, 3), -u)
        if best is None or key > best[0]:
            best = (key, u)
    return None if best is None else best[1] - PLAN["s23"]["heel_offset"]


def nested(ba, bb, tol=0.05):
    """Plan box of one solid inside the other's: a part in a bore, pocket or seat the outer solid's form does not cut
    (round or radial footprints are full discs and boxes; plan_poly rows carry no holes; section rows only their drawn pieces)."""
    inside = lambda p, q, ks: all(p[k] >= q[k] - tol and p[k + 3] <= q[k + 3] + tol for k in ks)  # noqa: E731
    # plan nesting (vertical parts), or nesting across a radial axis along x or y (bushing, coupling, shaft in a bore)
    return any(inside(ba, bb, ks) or inside(bb, ba, ks) for ks in ((0, 1), (0, 2), (1, 2)))


def tag_of(sa, sb, err, ra, rb, over):
    """(tag, reason). build_artefact: boolean failure, a rule 2 (d) / 4 / 5 stand-in, or a nested pair."""
    if err:
        return "build_artefact", "boolean"
    if sa.get("simplification") or sb.get("simplification"):
        return "build_artefact", "stand-in (rule 2 (d), 4 or 5)"
    if over and nested(ra["bbox"], rb["bbox"]):
        return "build_artefact", "nested in plan: bore or pocket not in the outer form"
    return "geometry", None


def clash_pose(pose, shapes, rows):
    t0 = time.time()
    pp = PLAN["poses"][pose]
    by = {r["id"]: r for r in rows}
    sd = {s["id"]: s for s in pp["solids"]}
    ids = [r["id"] for r in rows]
    out, n = [], 0
    pins = set(PLAN["s23"]["pinions"])
    for x in range(len(ids)):
        for y in range(x + 1, len(ids)):
            n += 1
            a, b = ids[x], ids[y]
            key = "|".join(sorted((a, b)))
            c = pp["classes"].get(key, {"class": "F", "g_min": None, "views": []})
            grow = max(PLAN["grow"], c["g_min"] or 0) if c["class"] == "G" else PLAN["grow"]
            if gap(by[a]["bbox"], by[b]["bbox"]) > grow:
                continue
            sa, sb = shapes[a], shapes[b]
            err, vol, area, loc = None, 0.0, 0.0, None
            try:
                cm = sa.common(sb, FUZZ)
                if cm.isNull():
                    vol = 0.0
                else:
                    if cm.Solids and not cm.isValid():
                        err = "common returned an invalid shape"
                    vol, area = cm.Volume, cm.Area
                    if vol > 1e-9:
                        bb = cm.BoundBox
                        loc = [bb.Center.x, bb.Center.y, bb.Center.z]
            except Exception as e:
                err = f"common raised: {e}"
            try:
                dres = sa.distToShape(sb)
                dist = dres[0]
                if loc is None and dres[1]:
                    p1, p2 = dres[1][0]
                    loc = [(p1.x + p2.x) / 2, (p1.y + p2.y) / 2, (p1.z + p2.z) / 2]
            except Exception as e:
                dist = None
                err = (err + "; " if err else "") + f"distToShape raised: {e}"
            t = 2 * vol / area if area > 0 else 0.0
            pair = sorted((a, b))
            row = {"pair": pair, "class": c["class"], "views": c["views"], "volume": vol, "area": area, "penetration_t": t,
                   "dist": dist if dist is not None else -1.0, "boolean_error": err, "location": loc,
                   "g_min": c["g_min"]}
            over = vol > V_MIN and t > T_MIN
            cl = c["class"]
            if err:
                v = "finding"
            elif cl == "N":
                v = "n_table"
            elif cl == "M":
                v = "ok"
                hit = [p for p in pair if p in pins]
                if hit:
                    pr = pitch_r_3d(shapes[hit[0]], by[hit[0]]["axis_theta"])
                    row["pitch_r_3d"] = pr
                    v = "finding" if pr is None or abs(pr - PLAN["s23"]["pitch_r"]) > PITCH_TOL else "ok"
            elif cl == "C":
                v = "finding" if over or dist > FUZZ else "ok"
            elif cl == "G":
                v = "finding" if over or dist < c["g_min"] - FUZZ else "ok"
            else:
                v = "finding" if over else "ok"
            row["verdict"] = v
            row["tag"], row["tag_reason"] = tag_of(sd[a], sd[b], err, by[a], by[b], over) if v == "finding" else (None, None)
            if v == "finding" and row["tag"] == "geometry" and (c["class"] == "C" and not over):
                row["tag_reason"] = "C pair open"
            out.append(row)
    dump(f"clash_{pose}.json", {"pose": pose, "separated_count": n - len(out), "pair_count": n, "rows": out})
    log(f"CLASH {pose} pairs {n} booleans {len(out)} findings {sum(r['verdict'] == 'finding' for r in out)} {time.time() - t0:.1f}s")


def export_pose(pose, shapes, rows):
    t0 = time.time()
    import Import
    doc = App.newDocument(f"jig3d_{pose}")
    objs = []
    for r in rows:
        o = doc.addObject("Part::Feature", r["id"])
        o.Shape = shapes[r["id"]]
        o.Label = f"{r['id']}|{r['source_sketch']}|{r['revision']}"
        objs.append(o)
    doc.recompute()
    step = os.path.join(OUT, f"jig3d_{pose}.step")
    Import.export(objs, step)
    doc.saveAs(os.path.join(OUT, f"jig3d_{pose}.FCStd"))
    App.closeDocument(doc.Name)
    sh = Part.read(step)
    sols = sh.Solids
    dump(f"reimport_{pose}.json", {"solid_count": len(sols), "total_volume": sum(s.Volume for s in sols),
                                   "all_valid": all(bool(s.isValid()) for s in sols)})
    log(f"EXPORT {pose} step solids {len(sols)} {time.time() - t0:.1f}s")
    if MESH:
        mesh = {}
        for r in rows:
            v, f = shapes[r["id"]].tessellate(1.0)
            mesh[r["id"]] = {"v": [[round(p.x, 2), round(p.y, 2), round(p.z, 2)] for p in v], "f": [list(t) for t in f],
                             "moves": r["moves"], "form": r["form"]}
        with open(os.path.join(MESH, f"mesh_{pose}.json"), "w") as fh:
            json.dump(mesh, fh)
        sec = {}
        for r in rows:
            try:
                ws = shapes[r["id"]].slice(V(1, 0, 0), 0.0)
            except Exception:
                continue
            if ws:
                sec[r["id"]] = [[[round(e.y, 3), round(e.z, 3)] for e in w.discretize(Deflection=0.2)] for w in ws]
        with open(os.path.join(MESH, f"section_x0_{pose}.json"), "w") as fh:
            json.dump(sec, fh)


def main():
    log(f"START poses {POSES} stages {sorted(STAGES)} control {PLAN.get('control')}")
    for pose in POSES:
        shapes, rows, bp = build_pose(pose)
        if "clash" in STAGES:
            clash_pose(pose, shapes, rows)
        if "export" in STAGES:
            export_pose(pose, shapes, rows)
    dump("fc_stage_done.json", {"poses": POSES, "stages": sorted(STAGES), "freecad_version": ".".join(App.Version()[:3])})
    log("FC STAGE COMPLETE")


try:
    main()
except Exception:
    log("FC STAGE FAILED\n" + traceback.format_exc())
LOG.close()
