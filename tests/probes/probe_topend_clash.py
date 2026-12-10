"""Step 12.6 clash probe for tests/test_topend.py (TE-K1 to TE-K5). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_topend_clash.py
Read-only on every FCStd and STEP. Writes results/topend/clash.json (sentinel TOPEND_CLASH_OK; TOPEND_CLASH_MISSING with the missing inputs named).

Pairs. Every top-end instance (parts_cache/topend/*.json, proxies included; `rotates: true` instances as their revolved envelope about z_F) against every
instance of every parts_cache/step8/*.json record (proxies included) at the five poses. The top end is joined by pure translation
z_jig = drill_ring bbox z min - te_join.ring_underside_zF + z_F and rides with the drill ring (pose dz = step8col.POSE_DZ plus park_dz on park and top_stop);
Sean instances move by the pose dz when their record says `moves: true` (class ring-borne), else stay (class fixed). A pair skips the boolean only when its
bounding boxes are disjoint (common 0, least = box gap, a lower bound). There is no distance prefilter on the pair list and no named pair list.
Between poses (TE-K3): top end against every fixed Sean instance, Sean's `sweep` (probe_step8_sweep.py, 8.6.5 Lipschitz rule) over dz from capture_end
to top_stop. Box-bolt access (TE-K5): per fastener of the box-to-ring hole set (ring.support_box_holes plus every te_box.ring_holes_* key) on each lobe,
at the start pose, with the top end and Sean solids in place: head_clear_radius_min, key_sector_deg_min, key_arm_reach_mm.
Sean machinery: probe_step8_sweep.py runs its main() at import, so its symbols are loaded from its AST without the trailing main() call (sean_sweep_ns).
Env: TOPEND_CLASH_OUT (output json), TOPEND_CACHE (top-end records and FCStds), TOPEND_NO_MAIN=1 (import the functions only; the controls builder sets it)."""
import ast
import json
import math
import os
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(os.getcwd())
OUT = pathlib.Path(os.environ.get("TOPEND_CLASH_OUT") or ROOT / "results" / "topend" / "clash.json")
TE_CACHE = pathlib.Path(os.environ.get("TOPEND_CACHE") or ROOT / "parts_cache" / "topend")
SEAN_CACHE = ROOT / "parts_cache" / "step8"
SEAN_STEP = ROOT / "output" / "step8"
SWEEP_SRC = ROOT / "tests" / "probes" / "probe_step8_sweep.py"
POSES = ("load", "start", "capture_end", "park", "top_stop")
LOBES_DEG = (90.0, 210.0, 330.0)
TE_PROXIES = ("te_motor_envelope", "te_fastener_heads")
SENTINEL = "TOPEND_CLASH_OK"
ENV_STEP = 1.0           # mm, z step of the revolved envelope sections
ARM_W, ARM_T, SECTOR_STEP = 10.0, 6.0, 1.0   # key arm width and thickness (mm), sector scan step (deg)


# ------------------------------------------------------------------ Sean's sweep machinery, loaded without running its main()
def sean_sweep_ns(pure=False):
    """Namespace of probe_step8_sweep.py without the trailing `try: main()` block. pure=True keeps only G_MIN, named_exception, coverage_errors and
    box_gap (no FreeCAD import), for pytest."""
    tree = ast.parse(SWEEP_SRC.read_text(encoding="utf-8"))
    keep = []
    for n in tree.body:
        if isinstance(n, ast.Try):
            continue                                   # the main() call
        if isinstance(n, ast.FunctionDef) and n.name == "main":
            continue
        if pure:
            if isinstance(n, ast.FunctionDef) and n.name in ("named_exception", "coverage_errors", "box_gap"):
                keep.append(n)
            elif isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in ("G_MIN",) for t in n.targets):
                keep.append(n)
            elif isinstance(n, ast.Import) and all(a.name in ("math",) for a in n.names):
                keep.append(n)
            continue
        keep.append(n)
    mod = ast.Module(body=keep, type_ignores=[])
    ns = {"__file__": str(SWEEP_SRC), "__name__": "probe_step8_sweep_ns"}
    exec(compile(mod, str(SWEEP_SRC), "exec"), ns)
    return ns


# ------------------------------------------------------------------ geometry helpers (FreeCAD imported inside)
def bbox(sh):
    b = sh.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


def box_gap(a, b):
    d = [max(0.0, max(a[k], b[k]) - min(a[k + 3], b[k + 3])) for k in range(3)]
    return math.sqrt(sum(v * v for v in d))


def moved(sh, dz):
    import FreeCAD as App
    c = sh.copy()
    c.translate(App.Vector(0, 0, dz))
    return c


def pair_rec(a, b):
    """common volume and least distance of two shapes; boolean skipped only on disjoint bounding boxes."""
    g = box_gap(bbox(a), bbox(b))
    if g > 1e-6:
        return {"common": 0.0, "least": g, "bbox_skip": True}
    d = a.distToShape(b)[0]
    return {"common": a.common(b).Volume if d < 1e-6 else 0.0, "least": d, "bbox_skip": False}


def revolved_envelope(sh, step=ENV_STEP):
    """Solid of revolution about z covering the shape at every angle: per z section the outer radius (max) and the inner radius (min, 0 when the section
    reaches the axis), taken as the worse of neighbouring sections, revolved 360 deg."""
    import FreeCAD as App
    import Part
    V = App.Vector
    b = sh.BoundBox
    zs = [b.ZMin + k * step for k in range(int(math.ceil((b.ZMax - b.ZMin) / step)) + 1)]
    zs[-1] = b.ZMax
    rr = []
    for z in zs:
        zc = min(max(z, b.ZMin + 1e-4), b.ZMax - 1e-4)
        pts = []
        for w in sh.slice(V(0, 0, 1), zc):
            for e in w.Edges:
                pts += [(p.x, p.y) for p in e.discretize(Deflection=0.01)]
        if not pts:
            rr.append(None)
            continue
        ro = max(math.hypot(x, y) for x, y in pts)
        inside = sh.isInside(V(0, 0, zc), 1e-6, True)
        ri = 0.0 if inside else min(math.hypot(x, y) for x, y in pts)
        rr.append((ri, ro))
    prof = []
    for k in range(len(zs) - 1):
        cand = [r for r in (rr[k], rr[k + 1]) if r is not None]
        if not cand:
            continue
        ri, ro = min(c[0] for c in cand), max(c[1] for c in cand)
        prof.append((zs[k], zs[k + 1], ri, ro))
    solids = []
    for z0, z1, ri, ro in prof:
        c = Part.makeCylinder(ro, z1 - z0, V(0, 0, z0))
        if ri > 1e-6:
            c = c.cut(Part.makeCylinder(ri, z1 - z0, V(0, 0, z0)))
        solids.append(c)
    env = solids[0]
    for s in solids[1:]:
        env = env.fuse(s)
    return env.removeSplitter()


def access_at(axis_xy, z_head, solids, arm_len, band_h, step=SECTOR_STEP, arm_w=ARM_W, arm_t=ARM_T):
    """Driven-end access of one fastener with a vertical axis through axis_xy, head plane z_head, band_h below it (the head and the key).
    head_clear_radius_min: least distance from the axis segment over the band to any solid; key_sector_deg_min: the largest contiguous set of directions in
    which an arm of arm_len (width arm_w, thickness arm_t, in the band) touches no solid; key_arm_reach_mm: arm_len when that sector is > 0, else 0."""
    import FreeCAD as App
    import Part
    V = App.Vector
    x, y = axis_xy
    seg = Part.LineSegment(V(x, y, z_head - band_h), V(x, y, z_head)).toShape()
    hc = min((s.distToShape(seg)[0] for s in solids), default=1e9)
    n = int(round(360.0 / step))
    free = []
    zc = z_head - band_h / 2.0
    for k in range(n):
        a = math.radians(k * step)
        arm = Part.makeBox(arm_len, arm_w, arm_t, V(0, -arm_w / 2.0, -arm_t / 2.0))
        arm.rotate(V(0, 0, 0), V(0, 0, 1), math.degrees(a))
        arm.translate(V(x, y, zc))
        ab = bbox(arm)
        hit = False
        for s in solids:
            if box_gap(ab, bbox(s)) > 1e-6:
                continue
            if s.distToShape(arm)[0] < 1e-6:
                hit = True
                break
        free.append(not hit)
    if all(free):
        run = n
    else:
        run, cur = 0, 0
        for f in free + free:
            cur = cur + 1 if f else 0
            run = max(run, min(cur, n))
    sector = run * step
    return {"head_clear_radius_min": hc, "key_sector_deg_min": sector, "key_arm_reach_mm": arm_len if sector > 0 else 0.0}


def between(ns, static, moving_start, dz_lo, dz_hi):
    """Sean's sweep: least distance of the fixed instance against the top-end instance translated by dz over [dz_lo, dz_hi]."""
    mn, at, measured, n, ovl, odz = ns["sweep"](static, moving_start, dz_hi, dz_lo=dz_lo)
    return {"min": mn, "dz_at_min": at, "measured": measured, "coarse_samples": n, "coarse_h": ns["COARSE"], "fine_h": ns["FINE"],
            "overlap_mm3": ovl, "overlap_dz": odz}


# ------------------------------------------------------------------ inputs
def params():
    sys.path.insert(0, str(ROOT / "build_parts"))
    import common
    return common, common.load_params()


def records(d):
    return {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(pathlib.Path(d).glob("*.json"))}


def fcstd_shapes(path):
    """{Label: global shape} of every Body, Part::Feature or App::Link in an FCStd (read-only)."""
    import FreeCAD as App
    doc = App.openDocument(str(path))
    out = {}
    try:
        for o in doc.Objects:
            if o.TypeId in ("PartDesign::Body", "Part::Feature", "App::Link") and getattr(o, "Shape", None) is not None and not o.Shape.isNull():
                if o.TypeId == "Part::Feature" and any(o in getattr(p, "Group", []) for p in doc.Objects if p.TypeId == "PartDesign::Body"):
                    continue
                import Part
                out[o.Label] = Part.getShape(o).copy()
    finally:
        App.closeDocument(doc.Name)
    return out


def step_shapes(path):
    import FreeCAD as App
    import Import
    doc = App.newDocument("tc_step")
    try:
        Import.insert(str(path), doc.Name)
        return {o.Label: o.Shape.copy() for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids}
    finally:
        App.closeDocument(doc.Name)


def hole_set(common, p):
    hs = [list(h) for h in common.get(p, "ring.support_box_holes")]
    for k, v in (p.get("te_box") or {}).items():
        if k.startswith("ring_holes_") and isinstance(v, dict) and "value" in v:
            hs += [list(h) for h in v["value"]]
    return hs


def lobe_xy(lobe_deg, r, t):
    a = math.radians(lobe_deg)
    return (r * math.cos(a) - t * math.sin(a), r * math.sin(a) + t * math.cos(a))


def missing_inputs():
    miss = []
    if not TE_CACHE.is_dir() or not any(TE_CACHE.glob("*.json")):
        miss.append(f"{TE_CACHE} (12.6.4 builds)")
    if not (ROOT / "output" / "topend" / "topend_assembly.FCStd").is_file():
        miss.append("output/topend/topend_assembly.FCStd (12.6.6)")
    try:
        common, p = params()
        if "te_join" not in p:
            miss.append("params te_join (12.6.2)")
    except Exception as e:  # noqa: BLE001
        miss.append(f"params.yaml unreadable: {e}")
    return miss


# ------------------------------------------------------------------ main
def main():
    t0 = time.time()
    miss = missing_inputs()
    if miss:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps({"sentinel": "TOPEND_CLASH_MISSING", "missing": miss, "run_started_epoch": t0}, indent=1), encoding="utf-8")
        print("TOPEND_CLASH_MISSING " + "; ".join(miss), flush=True)
        return
    import FreeCAD as App  # noqa: F401
    common, p = params()
    sys.path.insert(0, str(ROOT / "build_parts"))
    import step8col as C
    import step8lib as L
    ns = sean_sweep_ns()
    pdz = L.park_dz(L.params())
    pose_dz = {k: C.POSE_DZ[k] + (pdz if k in ("park", "top_stop") else 0.0) for k in POSES}
    srec = records(SEAN_CACHE)
    ring_zmin = srec["drill_ring"]["instances"][0]["bbox"][2]
    join = ring_zmin - common.get(p, "te_join.ring_underside_zF")
    g_moving = common.get(p, "te_join.min_gap_moving")
    trec = records(TE_CACHE)
    te = {}
    for pid, r in trec.items():
        shp = fcstd_shapes(TE_CACHE / f"{pid}.FCStd")
        for ins in r.get("instances", []):
            s = shp.get(ins["id"])
            if s is None:
                continue
            env = bool(r.get("rotates"))
            s0 = revolved_envelope(s) if env else s
            te[ins["id"]] = {"pid": pid, "shape": moved(s0, join), "envelope": env, "proxy": pid in TE_PROXIES}
    sean = {}
    for pid, r in srec.items():
        src = SEAN_STEP / f"{pid}.step"
        shp = step_shapes(src) if src.is_file() else (fcstd_shapes(SEAN_CACHE / f"{pid}.FCStd") if (SEAN_CACHE / f"{pid}.FCStd").is_file() else {})
        for ins in r.get("instances", []):
            s = shp.get(ins["id"])
            sean[ins["id"]] = {"pid": pid, "shape": s, "moves": bool(r.get("moves")), "read": str(src if src.is_file() else SEAN_CACHE / f"{pid}.FCStd")}
    pairs = []
    for ti, t in te.items():
        for si, s in sean.items():
            for pose in POSES:
                a = moved(t["shape"], pose_dz[pose])
                if s["shape"] is None:
                    pairs.append({"te": ti, "sean": si, "pose": pose, "class": "ring-borne" if s["moves"] else "fixed", "envelope": t["envelope"], "error": "Sean shape not found"})
                    continue
                b = moved(s["shape"], pose_dz[pose]) if s["moves"] else s["shape"]
                rec = pair_rec(a, b)
                rec.update(te=ti, sean=si, pose=pose, envelope=t["envelope"], **{"class": "ring-borne" if s["moves"] else "fixed"})
                pairs.append(rec)
    btw = []
    lo, hi = pose_dz["capture_end"], pose_dz["top_stop"]
    for ti, t in te.items():
        for si, s in sean.items():
            if s["moves"] or s["shape"] is None:
                continue
            r = between(ns, s["shape"], t["shape"], lo, hi)
            r.update(te=ti, sean=si)
            btw.append(r)
    acc = []
    band = common.get(p, "te_fast.box_bolt_head_h")
    arm = common.get(p, "access.key_arm_length")
    # driven end = the head under the lobe (nuts sit in box pockets); the ring the head bears on and the head proxies themselves are not obstacles
    solids_start = [t["shape"] for t in te.values() if t["pid"] != "te_fastener_heads"] + \
                   [s["shape"] for s in sean.values() if s["shape"] is not None and s["pid"] != "drill_ring"]
    for lobe in LOBES_DEG:
        for h in hole_set(common, p):
            xy = lobe_xy(lobe, h[0], h[1])
            win = [xy[0] - arm, xy[1] - arm, ring_zmin - band - 1, xy[0] + arm, xy[1] + arm, ring_zmin + 1]
            near = [s for s in solids_start if box_gap(bbox(s), win) < 1e-6]
            r = access_at(xy, ring_zmin, near, arm, band)
            r.update(lobe_deg=lobe, hole=h)
            acc.append(r)
    prox = []
    for ti, t in te.items():
        if trec[t["pid"]].get("part", t["pid"]) == "te_motor_envelope" or t["pid"] == "te_motor_envelope":
            ins = next(i for i in trec[t["pid"]]["instances"] if i["id"] == ti)
            ax = ins.get("axis", [0, 0, 1])
            pts = [v.Point for v in t["shape"].Vertexes]
            proj = [x * ax[0] + y * ax[1] + z * ax[2] for x, y, z in ((q.x, q.y, q.z) for q in pts)]
            prox.append({"id": ti, "kind": ins.get("kind"), "length_along_axis": max(proj) - min(proj), "solids": len(t["shape"].Solids)})
    newest = max([pathlib.Path(s["read"]).stat().st_mtime for s in sean.values() if pathlib.Path(s["read"]).exists()] +
                 [(TE_CACHE / f"{pid}.FCStd").stat().st_mtime for pid in trec if (TE_CACHE / f"{pid}.FCStd").exists()])
    sha = subprocess.run(["git", "log", "-1", "--format=%H", "--", "parts_cache/step8", "output/step8"], cwd=str(ROOT), capture_output=True, text=True).stdout.strip()
    data = {"sentinel": SENTINEL, "run_started_epoch": t0, "sean_sha": sha, "join_dz": join, "pose_dz": pose_dz, "g_min": ns["G_MIN"], "min_gap_moving": g_moving,
            "te_instances": [{"id": k, "pid": v["pid"], "envelope": v["envelope"], "proxy": v["proxy"]} for k, v in te.items()],
            "sean_instances": [{"id": k, "pid": v["pid"], "moves": v["moves"], "read": v["read"]} for k, v in sean.items()],
            "n_te": len(te), "n_sean": len(sean), "pairs": pairs, "between": btw, "access": acc, "proxies": prox, "inputs_newest_mtime": newest}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("%s %d pairs, %d between, %d access rows %.1f s" % (SENTINEL, len(pairs), len(btw), len(acc), time.time() - t0), flush=True)


if "FreeCAD" in sys.modules and os.environ.get("TOPEND_NO_MAIN") != "1":
    try:
        main()
    except BaseException:
        import traceback
        traceback.print_exc()
        print("TOPEND_CLASH_FAIL", flush=True)
