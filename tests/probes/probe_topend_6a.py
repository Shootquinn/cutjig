"""Step 12.6.6a probe for the -m s6a tests in tests/test_topend.py (Software Engineer, 2026-12-11). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_topend_6a.py
Reads tests/probes/topend_6a_spec.json, parts_cache/topend/<part>.json + .FCStd (instances in z_F), and for the Sean pairs
output/topend/jig_with_topend.FCStd (start pose). Writes results/probes/topend_6a.json, sentinel TOPEND_6A_OK (TOPEND_6A_MISSING when a
changed part has no FCStd). Progress lines TOPEND6A_STAGE <name> <elapsed s>. No all-pairs sweep: only the declared neighbours, the C2
head envelope against the parts that turn against the inner barrel, and the insertion list. Every boolean / distance runs in the P4f
guarded worker (probe_topend.guarded_pair). The geometry functions below are pure (FreeCAD imported inside) so the controls
(tests/probes/make_topend6a_controls.py) call them on planted shapes.
Env: TOPEND6A_OUT, TOPEND6A_SPEC, TOPEND_CACHE, TOPEND6A_JIG."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
HERE = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(os.environ.get("TOPEND6A_OUT") or ROOT / "results" / "probes" / "topend_6a.json")
SPEC = pathlib.Path(os.environ.get("TOPEND6A_SPEC") or HERE / "topend_6a_spec.json")
CACHE = pathlib.Path(os.environ.get("TOPEND_CACHE") or ROOT / "parts_cache" / "topend")
JIG = pathlib.Path(os.environ.get("TOPEND6A_JIG") or ROOT / "output" / "topend" / "jig_with_topend.FCStd")
SENTINEL = "TOPEND_6A_OK"
OVL = 0.01
GROUP_MM = 50.0   # amendment 12.6.6a-I4: thread faces of one hole lie within this of each other (holes here are under 30 long)
T0 = [time.time()]

if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
os.environ.setdefault("TOPEND_NO_MAIN", "1")
import probe_topend as PT  # noqa: E402  (helpers only; its main() is off under TOPEND_NO_MAIN)


def stage(name, **kw):
    extra = " ".join(f"{k}={v}" for k, v in kw.items())
    print(f"TOPEND6A_STAGE {name} {time.time() - T0[0]:.1f} s {extra}".rstrip(), flush=True)


# ------------------------------------------------------------------ pure geometry (controls call these)
def _line_dist(p, c, u):
    d = p - c
    return (d - u * d.dot(u)).Length


def thread_holes(sh, rmin, rmaj, tol=0.02):
    """Modelled threaded holes: cylinder faces at rmin (the core strips left between the groove turns) grouped by axis line; per group
    rmax = the farthest edge point of the faces that lie wholly within rmaj + 0.5 of the line (the groove reaches the major radius).
    Returns [{center, axis, rmin, rmax, n_strips}]; a plain hole at another radius gives nothing, a core with no groove gives rmax = rmin."""
    groups = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Cylinder" or abs(s.Radius - rmin) > tol:
            continue
        u = s.Axis.normalize() if hasattr(s.Axis, "normalize") else s.Axis
        cm = f.CenterOfMass
        for gr in groups:
            # amendment 12.6.6a-I4: same axis line and near the group's first face (radial holes at theta and theta + 180 share a line)
            if abs(abs(gr["u"].dot(u)) - 1.0) <= 1e-6 and _line_dist(s.Center, gr["c"], gr["u"]) <= 0.01 and (cm - gr["cm"]).Length <= GROUP_MM:
                gr["faces"].append(f)
                gr["r"].append(s.Radius)
                break
        else:
            groups.append({"c": s.Center, "u": u, "faces": [f], "r": [s.Radius], "cm": cm})
    out = []
    lim = rmaj + 0.5
    for gr in groups:
        c, u = gr["c"], gr["u"]
        ts = [(v.Point - c).dot(u) for f in gr["faces"] for v in f.Vertexes]
        t0, t1 = min(ts) - 1.0, max(ts) + 1.0
        rmax = max(gr["r"])
        for f in sh.Faces:
            vs = f.Vertexes
            if not vs or any(_line_dist(v.Point, c, u) > lim or not (t0 <= (v.Point - c).dot(u) <= t1) for v in vs):
                continue
            for e in f.Edges:
                for p in e.discretize(24):
                    rmax = max(rmax, _line_dist(p, c, u))
        mid = c + u * ((t0 + t1) / 2.0)
        out.append({"center": [mid.x, mid.y, mid.z], "axis": [u.x, u.y, u.z], "rmin": sum(gr["r"]) / len(gr["r"]), "rmax": rmax,
                    "n_strips": len(gr["faces"])})
    return out


def spot_face_r(sh, center, axis, near=6.5):
    """Outermost planar face normal to a radial hole axis lying wholly within near of the axis line (a spot face or counterbore floor,
    not the part's own outer face): its distance from the z axis along the hole (the screw head bearing radius). None when there is none."""
    import FreeCAD as App
    c, u = App.Vector(*center), App.Vector(*axis)
    radial = App.Vector(c.x, c.y, 0)
    if radial.Length > 1e-9 and u.dot(radial) < 0:
        u = u * -1.0
    best = None
    for f in sh.Faces:
        if type(f.Surface).__name__ != "Plane":
            continue
        n = f.normalAt(*f.Surface.parameter(f.CenterOfMass))
        if abs(abs(n.dot(u)) - 1.0) > 1e-6:
            continue
        p = f.CenterOfMass
        if any(_line_dist(q, c, u) > near for e in f.Edges for q in e.discretize(16)):
            continue
        d = App.Vector(p.x, p.y, 0).dot(App.Vector(u.x, u.y, 0)) if abs(u.z) < 1e-9 else p.dot(u)
        best = d if best is None else max(best, d)
    return best


def head_envelope(zs, bear_r, dk, k):
    """Screw heads on a cylinder of radius bear_r swept 360 deg about z: per head z an annulus from the flat's chord radius to the head
    top corner radius, z +- dk / 2 (layout C2 numbers)."""
    import FreeCAD as App
    import Part
    r_in = math.sqrt(bear_r ** 2 - (dk / 2.0) ** 2)
    r_out = math.hypot(bear_r + k, dk / 2.0)
    solids = []
    for z in sorted(set(round(z, 3) for z in zs)):
        o = Part.makeCylinder(r_out, dk, App.Vector(0, 0, z - dk / 2.0))
        solids.append(o.cut(Part.makeCylinder(r_in, dk, App.Vector(0, 0, z - dk / 2.0))))
    env = solids[0]
    for s in solids[1:]:
        env = env.fuse(s)
    return env, {"r_in": r_in, "r_out": r_out, "z": sorted(set(round(z, 3) for z in zs))}


def ring_solid(r, z):
    import FreeCAD as App
    import Part
    return Part.makeCylinder(r[1], z[1] - z[0], App.Vector(0, 0, z[0])).cut(Part.makeCylinder(r[0], z[1] - z[0], App.Vector(0, 0, z[0])))


def pair_check(a, b, pair=None, dist=True):
    """(common, least) under the P4f guard; pair=callable(a, b) overrides (controls run in-process).
    Amendment 12.6.6a-I5: dist=True asks for the distance first, common only at contact (tol -1 returned no distance: every `clear` row
    read least None); dist=False (insertion offsets, common only) keeps the common-only call."""
    if pair:
        return pair(a, b)
    return PT.guarded_pair(a, b, PT.CONTACT_TOL if dist else -1.0)


def fallback_pair(a, b, gap_min):
    """Amendment 12.6.6a-I6: (common, least) of a and b when the whole guarded pair times out. a is split into GearTree leaves
    (probe_topend P4e, volume-conserving I2); each leaf runs against b clipped to the leaf box grown by cap = max(gap_min, 0) + 1 in one
    guarded call (probe_topend.tree_pair_leafwise). least is exact below cap and cap above it (a row passes on least >= gap_min).
    (None, None) when a leaf call fails."""
    cap = max(gap_min or 0.0, 0.0) + 1.0
    return PT.tree_pair_leafwise(PT.GearTree(a), b, grow=cap)


def neighbour_row(n, sa, sb, gap_min, pair=None):
    """One declared neighbour: least distance and common over the instance pairs; rotate_a turns each a-shape about z in n steps."""
    import FreeCAD as App
    row = dict(n, common=0.0, least=None, error=None, min_gap=gap_min)
    steps = int(n.get("rotate_a") or 1)
    for ia, a in sa.items():
        for ib, b in sb.items():
            for k in range(steps):
                aa = a
                if steps > 1:
                    aa = a.copy()
                    aa.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), 360.0 * k / steps)
                v, d = pair_check(aa, b, pair)
                if v is None and pair is None:   # amendment 12.6.6a-I6: whole pair timed out; leaf by leaf
                    stage("neighbour_fallback", pair=f"{ia}|{ib}")
                    v, d = fallback_pair(aa, b, gap_min)
                if v is None:
                    row["error"] = f"guard timeout {ia}|{ib}"
                    return row
                row["common"] = max(row["common"], v)
                row["least"] = d if row["least"] is None else min(row["least"], d)
    return row


def insertion_step(step, moving, placed, skip, step_mm, clear_above, pair=None):
    """Move the group `moving` {id: shape} along step axis from clear of `placed` to its final pose in step_mm increments; at each offset > 0
    record any (moving, placed) pair, not in skip, whose common exceeds OVL. Pairs whose bboxes are apart are not booleaned."""
    import FreeCAD as App
    u = App.Vector(*step["axis"])
    zmax = max(PT.bbox(s)[5] for s in placed.values())
    zmin = min(PT.bbox(s)[2] for s in moving.values())
    travel = max(0.0, (zmax - zmin) + clear_above) if u.z < 0 else max(0.0, max(PT.bbox(s)[5] for s in moving.values()) - min(PT.bbox(s)[2] for s in placed.values()) + clear_above)
    n = int(math.ceil(travel / step_mm))
    hits, checked = [], 0
    for i in range(n, 0, -1):
        off = u * (-i * step_mm)          # back along the entry direction from the final pose
        for im, m in moving.items():
            mm = m.copy()
            mm.translate(off)
            bm = PT.bbox(mm)
            for ip, s in placed.items():
                if frozenset((im, ip)) in skip or PT.box_gap(bm, PT.bbox(s)) > 1e-6 or PT.box_overlap_vol(bm, PT.bbox(s)) <= 0.0:
                    continue
                checked += 1
                v, _ = pair_check(mm, s, pair, dist=False)
                if v is None or v > OVL:
                    hits.append({"moving": im, "placed": ip, "offset_mm": i * step_mm, "common": v})
    return {"name": step["name"], "travel_mm": travel, "offsets": n, "pairs_checked": checked, "collisions": hits}


# ------------------------------------------------------------------ main
def expand(ids, recs):
    inst = {i["id"]: pid for pid, r in recs.items() for i in r.get("instances", [])}
    out = []
    for x in ids:
        if x in recs:
            out += [i["id"] for i in recs[x].get("instances", [])]
        elif x in inst:
            out.append(x)
        else:
            out += sorted(i for i in inst if i.startswith(x + "_"))
    return out


def main():
    T0[0] = time.time()
    t0 = T0[0]
    sys.path.insert(0, str(ROOT / "build_parts"))
    import common
    p = common.load_params()
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    recs = {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(CACHE.glob("*.json")) if "." not in jp.stem}   # skip *.build_log.json
    data = {"sentinel": SENTINEL, "run_started_epoch": t0, "spec": str(SPEC), "parts": {}, "c1": {}, "c2": {}, "insertion": [], "neighbours": []}
    missing = [x for x in spec["changed_parts"] if not (CACHE / f"{x}.FCStd").is_file() or x not in recs]
    if missing:
        data.update(sentinel="TOPEND_6A_MISSING", missing=missing)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
        print("TOPEND_6A_MISSING " + ", ".join(missing), flush=True)
        return
    shapes, pid_of = {}, {}
    for pid, r in recs.items():
        fc = CACHE / f"{pid}.FCStd"
        if not fc.is_file():
            continue
        stage("load", part=pid)
        doc, objs = PT.open_bodies(fc)
        e = {"exists": True, "mtime": fc.stat().st_mtime, "instances": {}}
        for ins in r.get("instances", []):
            got = objs.get(ins["id"])
            if got is None:
                continue
            sh = got[1]
            shapes[ins["id"]], pid_of[ins["id"]] = sh, pid
            e["instances"][ins["id"]] = {"valid": bool(sh.isValid()), "solids": len(sh.Solids), "bbox": PT.bbox(sh), "volume": sh.Volume}
        import FreeCAD as App
        App.closeDocument(doc.Name)
        data["parts"][pid] = e
    c0 = spec["c0"]
    for pid in spec["threads"]:
        for iid in expand([pid], recs):
            if iid in shapes:
                stage("threads", id=iid)
                data["parts"][pid].setdefault("threads", {})[iid] = thread_holes(shapes[iid], c0["rmin"], c0["rmaj"], c0["tol"])
    c1 = spec["c1"]
    holes = [h for iid in expand([c1["part"]], recs) for h in data["parts"].get(c1["part"], {}).get("threads", {}).get(iid, [])
             if abs(h["center"][2] - c1["row_z"]) <= c1["row_tol"]]
    sh_c1 = shapes.get(expand([c1["part"]], recs)[0]) if expand([c1["part"]], recs) else None
    data["c1"]["holes"] = []
    for h in holes:
        r = spot_face_r(sh_c1, h["center"], h["axis"])
        data["c1"]["holes"].append({"theta_deg": math.degrees(math.atan2(h["center"][1], h["center"][0])) % 360.0, "spot_r": r,
                                    "tip_r": None if r is None else r - c1["screw_l"]})
    c2 = spec["c2"]
    zs = [h["center"][2] for iid in expand([c2["part"]], recs) for h in data["parts"].get(c2["part"], {}).get("threads", {}).get(iid, [])
          if abs(h["center"][2] - c2["row_z"]) <= c2["row_tol"]]
    data["c2"]["n_heads"] = len(zs)
    if zs:
        env, info = head_envelope(zs, c2["bear_r"], c2["head_dk"], c2["head_k"])
        data["c2"]["envelope"] = info
        gaps = {}
        for iid in expand(c2["rotating"], recs):
            if iid in shapes:
                stage("c2_gap", id=iid)
                v, d = pair_check(env, shapes[iid])
                gaps[iid] = {"common": v, "least": d}
        for si in c2["stand_ins"]:
            v, d = pair_check(env, ring_solid(si["r"], si["z"]))
            gaps[si["name"]] = {"common": v, "least": d}
        data["c2"]["gaps"] = gaps
    ins = spec["insertion"]
    placed = {i: shapes[i] for i in expand(ins["placed"], recs) if i in shapes}
    skip = {frozenset((i["id"], o)) for r in recs.values() for i in r.get("instances", []) for o in i.get("meshes_with", [])} if ins.get("skip_meshes") else set()
    for st in ins["steps"]:
        moving = {i: shapes[i] for i in expand(st["parts"], recs) if i in shapes}
        stage("insertion", step=st["name"].replace(" ", "_"), moving=len(moving))
        row = insertion_step(st, moving, placed, skip, ins["step_mm"], ins["clear_above_mm"]) if moving and placed else \
            {"name": st["name"], "error": "no moving or placed shapes", "collisions": []}
        row["moving"] = sorted(moving)
        data["insertion"].append(row)
        placed.update(moving)
    sean = {}
    if any(n.get("sean") for n in spec["neighbours"]) and JIG.is_file():
        stage("load_jig")
        jdoc, jobjs = PT.open_bodies(JIG)
        sean = {k: v[1] for k, v in jobjs.items()}
    for n in spec["neighbours"]:
        gap = common.get(p, n["min_gap_key"]) if n.get("min_gap_key") else n.get("min_gap", 0.0)
        src_a = sean if n.get("sean") else shapes
        sa = {i: src_a[i] for i in expand([n["a"]], recs) if i in src_a}
        sb = ({n["b"]: sean[n["b"]]} if n["b"] in sean else {}) if n.get("sean") else {i: shapes[i] for i in expand([n["b"]], recs) if i in shapes}
        stage("neighbour", pair=f"{n['a']}|{n['b']}")
        row = neighbour_row(n, sa, sb, gap) if sa and sb else dict(n, error=f"shapes missing (a {len(sa)}, b {len(sb)})", min_gap=gap)
        data["neighbours"].append(row)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(f"{SENTINEL} {len(data['parts'])} parts, {len(data['neighbours'])} neighbour pairs, {len(data['insertion'])} insertion steps {time.time() - t0:.1f} s", flush=True)


if "FreeCAD" in sys.modules and os.environ.get("TOPEND6A_NO_MAIN") != "1":
    try:
        main()
    except BaseException:
        import traceback
        traceback.print_exc()
        print("TOPEND_6A_FAIL", flush=True)
