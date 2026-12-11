"""Step 12.6.4 lane C2 check (freecadcmd, repo root): solids, tooth counts, TE-B15 tooth surface samples, mesh at the drawn phase, race groove apexes,
pinion cross-pin hole vs stub-shaft hole, overlap of the C2 instances with every other parts_cache/topend instance.
Writes results/topend/c2_tooth_check.json (sentinel C2_CHECK_OK). Read-only on every FCStd.
    freecadcmd research/quinn/cr_scratch/step12.6.4_c2_check.py"""
import json
import math
import os
import pathlib
import sys
import time
import traceback

ROOT = pathlib.Path(os.getcwd())
CACHE = ROOT / "parts_cache" / "topend"
OUT = ROOT / "results" / "topend" / "c2_tooth_check.json"
SAMPLES = ROOT / "results" / "topend" / "geometry_samples.json"
MINE = ("te_drill_flange", "te_iris_bevel", "te_pinion_drill", "te_pinion_iris")


def one(sh):
    return sh.Solids[0] if len(sh.Solids) == 1 else sh          # a Body Shape reads as a one-solid compound under FreeCAD 1.1.4


def shapes_of(pid):
    import FreeCAD as App
    import Part
    doc = App.openDocument(str(CACHE / f"{pid}.FCStd"))
    out = {}
    try:
        for o in doc.Objects:
            if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup() and not o.Label.endswith("Tool")
                                                   and not o.InList):
                out[o.Label] = Part.getShape(o).copy()
    finally:
        App.closeDocument(doc.Name)
    return out


def count_teeth(sh, e):
    import FreeCAD as App
    import Part
    V = App.Vector
    (px, py, pz), (dx, dy, dz) = e["axis"]
    lo, hi = e["band"]
    d = V(dx, dy, dz).normalize()
    base = V(px, py, pz) + d * lo
    shell = Part.makeCylinder(e["r"] + 0.1, hi - lo, base, d).cut(Part.makeCylinder(e["r"] - 0.1, hi - lo, base, d))
    return len(sh.common(shell).Solids)


def cyl_axes(sh, dia, tol=0.01):
    out = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ == "Cylinder" and abs(2 * s.Radius - dia) <= tol:
            out.append((s.Center, s.Axis))
    return out


def line_dist(c1, a1, c2, a2):
    """Angle (deg) between two axes and distance of c2 from line 1."""
    ang = math.degrees(math.acos(min(1.0, abs(a1.normalize().dot(a2.normalize())))))
    w = c2 - c1
    perp = w - a1.normalize() * w.dot(a1.normalize())
    return ang, perp.Length


def main():
    import FreeCAD as App
    import Part
    sys.path.insert(0, str(ROOT / "build_parts"))
    import common
    p = common.load_params()
    t0 = time.time()
    recs = {pid: json.loads((CACHE / f"{pid}.json").read_text(encoding="utf-8")) for pid in MINE}
    res = {"sentinel": "C2_CHECK_OK", "run_started_epoch": t0, "solids": {}, "teeth": {}, "tooth_surface": {}, "mesh": [], "race": {}, "cross_pin": [],
           "overlap_other": {}}
    sh = {}
    for pid in MINE:
        got = shapes_of(pid)
        for ins in recs[pid]["instances"]:
            s = got[ins["id"]]
            sh[ins["id"]] = (pid, one(s))
            res["solids"][ins["id"]] = {"valid": s.isValid(), "solids": len(s.Solids), "volume": s.Volume}
            ent = ins.get("teeth") or recs[pid]["teeth"]
            want = common.get(p, "te_bevel.z_gear" if pid in ("te_drill_flange", "te_iris_bevel") else "te_pinion.z")
            n = count_teeth(one(s), ent[0])
            res["teeth"][ins["id"]] = {"n": n, "want": want, "ok": n == want}
    print("solids and teeth %.1f s" % (time.time() - t0), flush=True)
    # TE-B15 samples
    smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
    for member, m in smp["members"].items():
        if m["instance"] not in sh:
            continue
        s = sh[m["instance"]][1]
        d = [s.distToShape(Part.Vertex(App.Vector(*pt)))[0] for pt in m["points"]]
        res["tooth_surface"][member] = {"instance": m["instance"], "n": len(d), "of": len(m["points"]), "max_dist": max(d), "ok": max(d) <= 0.01}
    print("tooth surface %.1f s" % (time.time() - t0), flush=True)
    # mesh at the drawn phase
    for s_, gear in (("drill", "te_drill_flange"), ("iris", "te_iris_bevel")):
        G = sh[gear][1]
        for iid, (pid, P) in sh.items():
            if pid != f"te_pinion_{s_}":
                continue
            c = G.common(P).Volume
            full = G.distToShape(P)[0]
            bb = P.BoundBox
            bb.enlarge(3.0)
            Gc = G.common(Part.makeBox(bb.XLength, bb.YLength, bb.ZLength, App.Vector(bb.XMin, bb.YMin, bb.ZMin)))
            dist = Gc.distToShape(P)[0]           # gear clipped to the pinion box + 3: full-gear distToShape returns a spurious 0 at a gear vertex far from the pinion
            res["mesh"].append({"gear": gear, "pinion": iid, "common_mm3": c, "least_mm": dist, "least_full_gear_mm": full, "ok": c <= 1e-6 and dist > 0})
    print("mesh %.1f s" % (time.time() - t0), flush=True)
    # race groove apexes from the 45 deg cone faces
    for gear, key in (("te_drill_flange", "te_race.lower_apex_z"), ("te_iris_bevel", "te_race.upper_apex_z")):
        cones = []
        for f in sh[gear][1].Faces:
            s = f.Surface
            if type(s).__name__ == "Cone" and abs(abs(math.degrees(s.SemiAngle)) - 45.0) < 1e-6:
                cones.append(s.Apex.z)
        cones = sorted(set(round(z, 6) for z in cones))
        r = {"cone_apex_z": cones}
        if len(cones) == 2:
            r["v_apex"] = [(cones[1] - cones[0]) / 2, (cones[0] + cones[1]) / 2]
            r["key"] = [common.get(p, "te_race.apex_r"), common.get(p, key)]
            r["dev"] = max(abs(r["v_apex"][0] - r["key"][0]), abs(r["v_apex"][1] - r["key"][1]))
            r["ok"] = r["dev"] < 1e-3
        # revolve seam: straight edges in a meridian plane (both ends at one azimuth, different radius) off the tooth-space flanks
        az = set()
        for e in sh[gear][1].Edges:
            if type(e.Curve).__name__ != "Line":
                continue
            a, b = e.Vertexes[0].Point, e.Vertexes[-1].Point
            ra, rb_ = math.hypot(a.x, a.y), math.hypot(b.x, b.y)
            if abs(ra - rb_) < 1e-3 or min(ra, rb_) < 1e-6:
                continue
            ta, tb = math.degrees(math.atan2(a.y, a.x)) % 360, math.degrees(math.atan2(b.y, b.x)) % 360
            if abs(ta - tb) < 1e-6:
                az.add(round(ta, 4))
        r["meridian_line_azimuths_deg"] = sorted(az)
        res["race"][gear] = r
    # cross pin vs the stub-shaft hole (lane B1)
    stubs = shapes_of("te_stub_shaft") if (CACHE / "te_stub_shaft.FCStd").is_file() else {}
    pin_d = common.get(p, "te_pinion.cross_pin_d")
    for iid, (pid, P) in sh.items():
        if not pid.startswith("te_pinion"):
            continue
        ins = next(i for i in recs[pid]["instances"] if i["id"] == iid)
        stub_id = f"te_stub_shaft_{ins['set']}_{int(ins['azimuth_deg'])}"
        pa = cyl_axes(P, pin_d)
        row = {"pinion": iid, "stub": stub_id, "pinion_hole_faces": len(pa)}
        if stub_id in stubs and pa:
            sa = cyl_axes(one(stubs[stub_id]), pin_d)
            if sa:
                ang, dist = line_dist(pa[0][0], pa[0][1], sa[0][0], sa[0][1])
                row.update(angle_deg=ang, axis_offset_mm=dist, ok=ang < 1e-6 and dist < 1e-3)
        if stub_id in stubs:
            S = one(stubs[stub_id])
            ax0, axd = App.Vector(*ins["spin_axis"][0]), App.Vector(*ins["spin_axis"][1])

            def flats(shp):
                out = []
                for fc in shp.Faces:
                    if type(fc.Surface).__name__ != "Plane":
                        continue
                    n = fc.normalAt(0, 0)
                    if abs(n.dot(axd)) > 1e-6:
                        continue
                    c = fc.CenterOfMass - ax0
                    dist = (c - axd * c.dot(axd)).Length
                    if dist < 5.5:
                        out.append({"normal": [round(v, 6) for v in n], "dist": round(dist, 6), "a": [round((v.Point - ax0).dot(axd), 3) for v in fc.Vertexes][:2]})
                return out
            row["pinion_flat"], row["stub_flat"] = flats(P), flats(S)
            row["stub_common_mm3"] = P.common(S).Volume
            row["stub_least_mm"] = P.distToShape(S)[0]
        res["cross_pin"].append(row)
    # overlap with every other instance in the cache
    others = {}
    for jp in sorted(CACHE.glob("*.json")):
        if jp.stem in MINE or not (CACHE / f"{jp.stem}.FCStd").is_file():
            continue
        try:
            for k, v in shapes_of(jp.stem).items():
                others[k] = one(v)
        except Exception as e:  # noqa: BLE001
            res["overlap_other"][jp.stem] = f"read error {e}"
    ids = sorted(sh)
    over, pairs = [], 0
    for i, a in enumerate(ids):
        A = sh[a][1]
        cand = [(b, sh[b][1]) for b in ids[i + 1:]] + list(others.items())
        for b, B in cand:
            pairs += 1
            if not A.BoundBox.intersect(B.BoundBox):
                continue
            v = A.common(B).Volume
            if v > 1e-9:
                over.append([a, b, v])
    res["overlap"] = {"pairs": pairs, "common_over_1e-9": over, "n_other_instances": len(others)}
    # 12.6.5 production features (lane C2, additive): each chamfer corner region must be empty; volumes against 12.6.4
    V = App.Vector

    def rev(tri, mat=None):
        w = Part.makePolygon([V(r, 0, z) for r, z in tri] + [V(tri[0][0], 0, tri[0][1])])
        s = Part.Face(w).revolve(V(), V(0, 0, 1), 360.0)
        if mat is not None:
            s = s.transformGeometry(mat)
        return s
    v1264 = {"te_drill_flange": 1131946.863, "te_iris_bevel": 613042.934}
    prod = {}
    corner = rev([(10.25, 12.0), (10.75, 12.0), (10.25, 11.5)])                       # rod bore edge at the bed face, 0.5 x 45 (G1)
    fl = sh["te_drill_flange"][1]
    prod["te_drill_flange"] = {"volume": fl.Volume, "volume_12_6_4": v1264["te_drill_flange"], "removed": v1264["te_drill_flange"] - fl.Volume,
                               "corner_ring_volume": corner.Volume, "common_with_corner": fl.common(corner).Volume}
    ib = sh["te_iris_bevel"][1]
    prod["te_iris_bevel"] = {"volume": ib.Volume, "volume_12_6_4": v1264["te_iris_bevel"], "delta": ib.Volume - v1264["te_iris_bevel"]}
    for pid in ("te_pinion_drill", "te_pinion_iris"):
        for ins in recs[pid]["instances"]:
            w1, w2, u = ins["w1"], ins["w2"], ins["axis_dir"]
            m = App.Matrix(w1[0], w2[0], u[0], 0.0, w1[1], w2[1], u[1], 0.0, w1[2], w2[2], u[2], ins["axis_point"][2], 0, 0, 0, 1)
            pin = sh[ins["id"]][1]
            bore_c = rev([(6.0, 177.33), (6.5, 177.33), (6.0, 176.83)], m)              # hub-face bore edge, 0.5 x 45
            flat_c = rev([(5.0, 168.83), (6.0, 168.83), (5.0, 167.83)], m)              # D-flat entry corner, 1.0 x 45 at the flat centre
            prod[ins["id"]] = {"volume": pin.Volume, "bore_corner_common": pin.common(bore_c).Volume, "flat_corner_common": pin.common(flat_c).Volume,
                               "bore_corner_ring": bore_c.Volume}
    tol = 1e-6
    prod["ok"] = (prod["te_drill_flange"]["common_with_corner"] < tol and prod["te_drill_flange"]["removed"] > 1.0 and abs(prod["te_iris_bevel"]["delta"]) < 1e-3
                  and all(v["bore_corner_common"] < tol and v["flat_corner_common"] < tol for k, v in prod.items() if k.startswith("te_pinion")))
    res["production_12_6_5"] = prod
    print("production 12.6.5 ok %s %.1f s" % (prod["ok"], time.time() - t0), flush=True)
    res["seconds"] = time.time() - t0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print("C2_CHECK_OK %.1f s" % res["seconds"], flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("C2_CHECK_FAIL", flush=True)
