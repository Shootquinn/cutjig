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
    if t == "strut":
        a, b = V(*p["a"]), V(*p["b"])
        u = (b - a).normalize()
        ext = p["r"] * 2   # extend past both ends, then cut on the horizontal z band
        cyl = Part.makeCylinder(p["r"], (b - a).Length + 2 * ext, a - u * ext, u)
        z0, z1 = p["z"]
        slab = Part.makeBox(4000, 4000, z1 - z0, V(-2000, -2000, z0))
        return [cyl.common(slab)]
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


def col_box(s, i):
    """12.4: (s, t) box in a column's frame: the solid rotated by -theta about Z, its bounding box. Column from the id
    suffix (_a, _b, _c); other solids in column c's frame."""
    x = i[-1] if len(i) > 2 and i[-2] == "_" and i[-1] in "abc" else "c"
    th = PLAN["col_theta"][x]
    r = s.copy()
    r.rotate(V(0, 0, 0), V(0, 0, 1), -th)
    b = r.BoundBox
    return {"col": x, "theta": th, "s": [b.XMin, b.XMax], "t": [b.YMin, b.YMax]}


def _hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def obb(s):
    """12.4: edges of a Z-upright oriented box: least-area rectangle on the plan hull (rotating edge directions) x the
    z extent. An upper bound on the optimal 3D box."""
    vs = s.tessellate(0.2)[0]
    if not vs:
        b = s.BoundBox
        return [b.XLength, b.YLength, b.ZLength]
    h = _hull([(round(v.x, 4), round(v.y, 4)) for v in vs])
    zs = [v.z for v in vs]
    best = None
    for k in range(len(h)):
        a, b2 = h[k], h[(k + 1) % len(h)]
        L_ = math.hypot(b2[0] - a[0], b2[1] - a[1])
        if L_ < 1e-9:
            continue
        ux, uy = (b2[0] - a[0]) / L_, (b2[1] - a[1]) / L_
        us = [p[0] * ux + p[1] * uy for p in h]
        ws = [-p[0] * uy + p[1] * ux for p in h]
        e = (max(us) - min(us), max(ws) - min(ws))
        if best is None or e[0] * e[1] < best[0] * best[1]:
            best = e
    if best is None:
        b = s.BoundBox
        best = (b.XLength, b.YLength)
    return [best[0], best[1], max(zs) - min(zs)]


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
                dz = sd["base"]["datum_z"] - (0.0 if sd["base"]["datum"].startswith("receiver_floor") else b.ZMin)
                s = s.copy()
                s.translate(V(0, 0, dz))
                base_parts[i] = {"file": sd["base"]["file"], "object": name,
                                 "transform": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, dz], [0, 0, 0, 1]]}
            else:
                parts, voids = [], []
                for p in sd["prims"]:
                    (voids if p.get("cut") else parts).extend(prim_shape(p))
                s = fuse_all(parts)
                for v in voids:   # 12.4 6b Y1: hollow bodies (closed cells cut from the fused solid)
                    s = s.cut(v)
                    if s.ShapeType == "Compound" and len(s.Solids) == 1:
                        s = s.Solids[0]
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
        try:
            row["col_box"] = col_box(s, i)
            row["obb"] = obb(s)
        except Exception as e:  # noqa: BLE001
            errors.append(f"{i}: col_box/obb {e}")
        for k in ("simplification", "xy_exempt", "status", "copy_of", "screw", "note", "built_as"):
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


def nests(o, i, tol=0.05):
    """Box i inside box o on xy, xz or yz (tol 0.05)."""
    return any(all(o[k] - tol <= i[k] and i[k + 3] <= o[k + 3] + tol for k in ax) for ax in ((0, 1), (0, 2), (1, 2)))


def resolve(s, sd):
    """A rotated copy carries the form and simplification of its c row."""
    if s["form"] == "rotated_copy" and s.get("copy_of") in sd:
        c = sd[s["copy_of"]]
        return {**s, "form": c["form"], "simplification": s.get("simplification") or c.get("simplification")}
    return s


def in_omit_zone(i, loc):
    """12.3 T6: a ROW_OMITS stand-in covers a finding only inside its omitted feature (r band, within half_width of an angle)."""
    z = PLAN.get("row_omit_zones", {}).get(i)
    if z is None:
        return True
    if loc is None:
        return False
    r = math.hypot(loc[0], loc[1])
    if not z["r"][0] - FUZZ <= r <= z["r"][1] + FUZZ:
        return False
    th = math.atan2(loc[1], loc[0])
    return any(abs(r * math.sin(th - math.radians(a))) <= z["half_width"] and math.cos(th - math.radians(a)) > 0 for a in z["angles"])


def tag_of(sa, sb, err, ra, rb, sd, loc=None):
    """A3-4 (tag, reason): build_artefact on a boolean error, a declared stand-in (simplification or ASSUMED envelope;
    a ROW_OMITS stand-in only inside its zone, 12.3 T6), or nesting on xy, xz or yz whose outer solid has a full-fill
    form and is not a 12.3 design row (12.3 T6); geometry otherwise."""
    sa, sb = resolve(sa, sd), resolve(sb, sd)
    if err:
        return "build_artefact", "boolean"
    for s in (sa, sb):
        if s["form"] == "assumed_envelope" or (s.get("simplification") and in_omit_zone(s["id"], loc)):
            return "build_artefact", f"stand-in {s['id']}: " + (s.get("simplification") or "ASSUMED envelope")[:90]
    for o, ro, x, rx in ((sa, ra, sb, rb), (sb, rb, sa, ra)):
        if o.get("revision") == PLAN.get("standin_exempt_revision"):
            continue
        if o["form"] in PLAN["standin_forms"] and nests(ro["bbox"], rx["bbox"]):
            return "build_artefact", f"{x['id']} nested in {o['id']} ({o['form']}: no bore or pocket in the form)"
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
            vd = PLAN["view_disagree"].get("|".join(pair))
            if vd is not None and cl == "C" and not err and not over and abs(dist - vd) <= FUZZ:
                v = row["verdict"] = "ok"   # A3-5: designed socket clearance; C in one view, G 0 in the others
                row["tag"], row["tag_reason"] = "view_disagreement", f"open {dist:.3f} = designed clearance {vd:.3f}"
            elif v == "finding":
                row["tag"], row["tag_reason"] = tag_of(sd[a], sd[b], err, by[a], by[b], sd, loc)
                if row["tag"] == "geometry" and cl == "C" and not over:
                    row["tag_reason"] = "C pair open"
            else:
                row["tag"], row["tag_reason"] = None, None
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
        for name, pl in PLAN.get("section_planes", {}).items():   # 12.3 F7: plane s = pl["s"] at azimuth theta; coords (t, z)
            th = math.radians(pl["theta"])
            n, u = V(math.cos(th), math.sin(th), 0), (-math.sin(th), math.cos(th))
            sec = {}
            for r in rows:
                try:
                    ws = shapes[r["id"]].slice(n, pl["s"])
                except Exception:
                    continue
                if ws:
                    sec[r["id"]] = [[[round(e.x * u[0] + e.y * u[1], 3), round(e.z, 3)] for e in w.discretize(Deflection=0.2)] for w in ws]
            with open(os.path.join(MESH, f"section_{name}_{pose}.json"), "w") as fh:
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
