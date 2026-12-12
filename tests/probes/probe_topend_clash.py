"""Step 12.6 clash probe for tests/test_topend.py (TE-K1 to TE-K5). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_topend_clash.py
Read-only on every FCStd and STEP. Writes results/topend/clash.json (sentinel TOPEND_CLASH_OK; TOPEND_CLASH_MISSING with the missing inputs named).

Pairs. Every top-end instance (parts_cache/topend/*.json, proxies included; `rotates: true` instances as their revolved envelope about the record
`rotates_axis` [[point], [dir]] in z_F (instance `spin_axis` first, z_F axis when absent; written per instance as `envelope_axis`, amendment 12.6.4 P4)) against every
instance of every parts_cache/step8/*.json record (proxies included) at the five poses; Sean's shapes are the world shapes of the App::Links of his
output/step8/jig_assembly.FCStd at its saved start pose (8.75), pose dz from his probe of that assembly (build_parts/te_assemble.pose_table). The top end is joined by pure translation
z_jig = drill_ring bbox z min - te_join.ring_underside_zF + z_F and rides with the drill ring (pose dz = step8col.POSE_DZ plus park_dz on park and top_stop);
Sean instances move by the pose dz when their record says `moves: true` (class ring-borne), else stay (class fixed). A pair skips the boolean only when its
bounding boxes are disjoint (common 0, least = box gap, a lower bound); a skipped pair whose box gap is under the floor of its class (G_MIN fixed,
te_join.min_gap_moving ring-borne) has its distance read exactly. A ring-borne Sean instance named in the te record `mounts_on` is a mount pair:
floor 0, common <= 0.01 (P1). Floors compare as least < floor - 1e-6 (P2). There is no distance prefilter on the pair list and no named pair list.
Between poses (TE-K3): top end against every fixed Sean instance, Sean's `sweep` (probe_step8_sweep.py, 8.6.5 Lipschitz rule) over dz from capture_end
to top_stop. Box-bolt access (TE-K5): per fastener of the box-to-ring hole set (ring.support_box_holes plus every te_box.ring_holes_* key) on each lobe,
at the start pose, with the top end and Sean solids in place: head_clear_radius_min, key_sector_deg_min, key_arm_reach_mm.
Sean machinery: probe_step8_sweep.py runs its main() at import, so its symbols are loaded from its AST without the trailing main() call (sean_sweep_ns).
Also written: findings (each with notes), named (Sean load cell group, foot saddle, anchor block top 1148.99 named explicitly), timing per pose.
A crash writes TOPEND_CLASH_FAIL with the traceback to the output json.
Envelopes (R-S6-6): one per part, spin axis and rotation-invariant shape key, cached in memory and as <ckpt>.env/*.brep (rebuilt when the part FCStd is newer). Stage lines TOPEND_CLASH_STAGE (per top-end instance as it loads, Sean load, per pose, per top-end instance at each pose and between poses, elapsed s). Checkpoint (R-S6-5): every exact pose pair
and every between-pose row is appended to TOPEND_CLASH_CKPT (default <out>.ckpt.jsonl) as it lands, under a header line that fingerprints the inputs;
`--skip-done` (or TOPEND_CLASH_SKIP_DONE=1) reuses the rows of a checkpoint with the same header and computes the rest; a checkpoint that is not reused is moved aside (R-S6-9). Between poses (R-S6-7): one distToShape against the instance swept over the stroke; Sean's sampled sweep only where that bound is under G_MIN. TOPEND_CLASH_DIE_AFTER=N (controls only)
ends the process after N new checkpoint rows, as a kill would.
Env: TOPEND_CLASH_OUT (output json), TOPEND_CACHE (top-end records and FCStds), TOPEND_ASM_OUT (folder with topend_assembly.FCStd), TOPEND_NO_MAIN=1 (import the functions only; the controls builder sets it)."""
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
SEAN_ASM = SEAN_STEP / "jig_assembly.FCStd"
ASM_DIR = pathlib.Path(os.environ.get("TOPEND_ASM_OUT") or ROOT / "output" / "topend")
SWEEP_SRC = ROOT / "tests" / "probes" / "probe_step8_sweep.py"
POSES = ("load", "start", "capture_end", "park", "top_stop")
LOBES_DEG = (90.0, 210.0, 330.0)
TE_PROXIES = ("te_motor_envelope", "te_fastener_heads")
SENTINEL = "TOPEND_CLASH_OK"
CKPT = pathlib.Path(os.environ.get("TOPEND_CLASH_CKPT") or str(OUT) + ".ckpt.jsonl")
SKIP_DONE = "--skip-done" in sys.argv or os.environ.get("TOPEND_CLASH_SKIP_DONE") == "1"
DIE_AFTER = int(os.environ.get("TOPEND_CLASH_DIE_AFTER") or 0)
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


def revolved_envelope(sh, step=ENV_STEP, name=None):
    """Solid of revolution about z covering the shape at every angle: per z section the outer radius (max) and the inner radius (min, 0 when the section
    reaches the axis), taken as the worse of the sections at both ends and the middle of each step, revolved 360 deg. A section that slices empty is retried
    1e-3 and 1e-2 further inside the shape (R-S6-1: Part.slice returns no wire 1e-4 from a planar face on some placements); an empty profile raises a
    ValueError naming the shape."""
    import FreeCAD as App
    import Part
    V = App.Vector
    if sh.isNull() or not sh.Solids:
        raise ValueError(f"revolved_envelope: {name or 'shape'} has no solid")
    b = sh.BoundBox
    zs = [b.ZMin + k * step for k in range(int(math.ceil((b.ZMax - b.ZMin) / step)) + 1)]
    zs[-1] = b.ZMax

    def section(z):
        last = None
        for inset in (1e-4, 1e-3, 1e-2):
            zc = min(max(z, b.ZMin + inset), b.ZMax - inset)
            if zc == last:
                break                                      # interior sample: a larger inset does not move it
            last = zc
            pts = []
            for w in sh.slice(V(0, 0, 1), zc):
                for e in w.Edges:
                    pts += [(p.x, p.y) for p in e.discretize(Deflection=0.01)]
            if pts:
                ro = max(math.hypot(x, y) for x, y in pts)
                inside = sh.isInside(V(0, 0, zc), 1e-6, True)
                ri = 0.0 if inside else min(math.hypot(x, y) for x, y in pts)
                return (ri, ro)
        return None

    rr = [section(z) for z in zs]
    mids = [section(0.5 * (zs[k] + zs[k + 1])) for k in range(len(zs) - 1)]
    prof = []
    for k in range(len(zs) - 1):
        cand = [r for r in (rr[k], mids[k], rr[k + 1]) if r is not None]
        if not cand:
            continue
        ri, ro = min(c[0] for c in cand), max(c[1] for c in cand)
        prof.append((zs[k], zs[k + 1], ri, ro))
    if not prof:
        raise ValueError(f"revolved_envelope: no section of {name or 'shape'} sliced (z {b.ZMin:.4f} to {b.ZMax:.4f})")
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


Z_AXIS = [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]]
FLOOR_TOL = 1e-6         # gap floors compare as least < floor - FLOOR_TOL (amendment 12.6.4 P2)


def spin_axis(rec, ins):
    """Spin axis [[point], [dir]] in z_F: instance spin_axis, else record rotates_axis, else the z_F axis (amendment 12.6.4 P4, P4a)."""
    ax = ins.get("spin_axis") or rec.get("rotates_axis") or Z_AXIS
    return [[float(v) for v in ax[0]], [float(v) for v in ax[1]]]


def revolved_envelope_about(sh, axis, step=ENV_STEP, name=None):
    """revolved_envelope about an arbitrary axis [[point], [dir]]: the shape is moved rigidly so the axis lies on z through the origin, revolved, and moved back."""
    import FreeCAD as App
    V = App.Vector
    pt, d = V(*axis[0]), V(*axis[1])
    if d.Length < 1e-12:
        raise ValueError(f"rotates_axis direction is zero: {axis}")
    d.normalize()
    if pt.Length < 1e-9 and abs(d.z - 1.0) < 1e-12:
        return revolved_envelope(sh, step, name)
    to_z = App.Placement(V(0, 0, 0), App.Rotation(d, V(0, 0, 1))).multiply(App.Placement(-pt, App.Rotation()))
    c = sh.copy()
    c.transformShape(to_z.toMatrix())
    env = revolved_envelope(c, step, name)
    env.transformShape(to_z.inverse().toMatrix())
    return env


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


def swept_bound(static, moving_start, dz_lo, dz_hi):
    """R-S6-7. Least distance from the fixed shape to the moving shape swept by translation over dz [dz_lo, dz_hi], in one distToShape: the swept solid's
    boundary is covered by the shape at both ends and every face extruded over the stroke. None when the fixed shape's box lies inside the swept box (it
    could sit wholly inside the swept solid, clear of its boundary), so the caller samples."""
    import FreeCAD as App
    import Part
    V = App.Vector
    H = dz_hi - dz_lo
    m0 = moving_start.copy()
    m0.translate(V(0, 0, dz_lo))
    m1 = m0.copy()
    m1.translate(V(0, 0, H))
    mb, sb = bbox(m0), bbox(static)
    swept = [mb[0], mb[1], mb[2], mb[3], mb[4], mb[5] + H]
    if all(sb[k] >= swept[k] for k in range(3)) and all(sb[k] <= swept[k] for k in range(3, 6)):
        return None
    parts = [m0, m1] + [f.extrude(V(0, 0, H)) for f in m0.Faces]
    return static.distToShape(Part.Compound(parts))[0]


def between(ns, static, moving_start, dz_lo, dz_hi, floor=None):
    """Sean's sweep: least distance of the fixed instance against the top-end instance translated by dz over [dz_lo, dz_hi]. With floor (R-S6-7) the
    swept-solid bound is read first; when it is at or over the floor the pair is not sampled and `min` is that bound (the least gap over the stroke)."""
    lb = None
    if floor is not None:
        lb = swept_bound(static, moving_start, dz_lo, dz_hi)
        if lb is not None and lb >= floor:
            return {"min": lb, "dz_at_min": None, "measured": 0, "coarse_samples": 0, "coarse_h": ns["COARSE"], "fine_h": ns["FINE"],
                    "overlap_mm3": 0.0, "overlap_dz": None, "swept_bound": lb, "swept_skip": True}
    mn, at, measured, n, ovl, odz = ns["sweep"](static, moving_start, dz_hi, dz_lo=dz_lo)
    r = {"min": mn, "dz_at_min": at, "measured": measured, "coarse_samples": n, "coarse_h": ns["COARSE"], "fine_h": ns["FINE"],
         "overlap_mm3": ovl, "overlap_dz": odz}
    if floor is not None:
        r.update(swept_bound=lb, swept_skip=False)
    return r


# ------------------------------------------------------------------ inputs
def params():
    sys.path.insert(0, str(ROOT / "build_parts"))
    import common
    return common, common.load_params()


def records(d):
    # part records only: *.build_log.json (PartBuild stage lists) share the folder
    return {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(pathlib.Path(d).glob("*.json")) if "." not in jp.stem}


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
    if not (ASM_DIR / "topend_assembly.FCStd").is_file():
        miss.append(f"{ASM_DIR / 'topend_assembly.FCStd'} (12.6.6)")
    if not SEAN_ASM.is_file():
        miss.append(f"{SEAN_ASM} (Sean 8.75)")
    try:
        common, p = params()
        if "te_join" not in p:
            miss.append("params te_join (12.6.2)")
    except Exception as e:  # noqa: BLE001
        miss.append(f"params.yaml unreadable: {e}")
    return miss


# ------------------------------------------------------------------ driver helpers
NAMED = (("loadcell_", "Sean load cell group (seat, carrier, box): DN 63 (r) carrier ran 5 into Quinn's load cell (5,435 mm3) and foot (7,690 mm3)"),
         ("foot_saddle", "Sean foot saddle"),
         ("anchor_", "Sean anchor block and cover, top z 1148.99 (DN 63 (o))"))


def pose_table():
    """{pose: dz} from Sean's probe of his assembly; build_parts/te_assemble.pose_table cross-checks it against his ledger and step8col + park_dz."""
    os.environ["TE_ASM_NO_MAIN"] = "1"
    sys.path.insert(0, str(ROOT / "build_parts"))
    import te_assemble as A
    common, p = params()
    return A.pose_table(p)[0], A.join_numbers(p)


def sean_assembly_shapes(path=None):
    """{instance id: world shape at the start pose} from the App::Links of Sean's jig_assembly.FCStd (read-only; his Poses sheet left at start)."""
    import FreeCAD as App
    import Part
    before = set(App.listDocuments())
    doc = App.openDocument(str(path or SEAN_ASM))
    try:
        sh = doc.getObject("Poses")
        if sh is not None and str(sh.get("B1")) not in ("1", "1.0"):
            raise RuntimeError(f"Sean's assembly saved at pose_index {sh.get('B1')}, start (1) expected")
        return {o.Label: Part.getShape(o).copy() for o in doc.Objects if o.TypeId == "App::Link"}
    finally:
        for name in [n for n in App.listDocuments() if n not in before]:
            App.closeDocument(name)


def exact_floor(a, b, rec, floor):
    """pair_rec skipped the boolean on disjoint boxes and wrote the box gap (a lower bound). Under the floor of its class the distance is read exactly
    (boxes disjoint: common stays 0)."""
    if rec["bbox_skip"] and rec["least"] < floor:
        rec["least_box"] = rec["least"]
        rec["least"] = a.distToShape(b)[0]
        rec["bbox_skip"] = False
    return rec


def finding_note(r, te, sean):
    tb, sb = te.get("bbox"), sean.get("bbox")
    loc = ""
    if tb and sb:
        loc = f"; te z {tb[2]:.1f} to {tb[5]:.1f}, Sean z {sb[2]:.1f} to {sb[5]:.1f} at start"
    if r.get("common", 0.0) > 0.01:
        what = f"overlap {r['common']:.3f} mm3"
    else:
        what = f"least gap {r['least']:.3f} mm"
    mount = ""
    if r.get("class") == "ring-borne" and r.get("least", 1.0) < 1e-6 and r.get("common", 0.0) <= 0.01:
        mount = f"; face contact with a ring-borne Sean part not in this part's mounts_on ({sorted(te.get('mounts_on') or [])})"
    fl = r.get("floor")
    eq = ""
    if fl is not None and r.get("common", 0.0) <= 0.01 and fl - FLOOR_TOL <= r["least"] < fl:
        eq = f"; equals the floor {fl} to {FLOOR_TOL} (float noise {r['least'] - fl:.1e})"
    return f"{r['te']} ({te['pid']}) to {r['sean']} ({sean['pid']}, {r.get('class')}) at {r.get('pose', 'between poses')}: {what}{loc}{mount}{eq}"


# ------------------------------------------------------------------ checkpoint (R-S6-5)
class Ckpt:
    """Append-only JSON lines: line 1 {"header": fingerprint}, then {"key": [...], "rec": {...}} per finished row."""

    def __init__(self, path, header, resume):
        self.path, self.done, self.new = pathlib.Path(path), {}, 0
        hdr = json.dumps({"header": header}, sort_keys=True)
        if resume and self.path.is_file():
            lines = self.path.read_text(encoding="utf-8").splitlines()
            try:
                same = bool(lines) and json.dumps(json.loads(lines[0]), sort_keys=True) == hdr
            except ValueError:
                same = False
            if same:
                for ln in lines[1:]:
                    try:
                        d = json.loads(ln)
                    except ValueError:
                        break                                   # a torn last line from a kill
                    self.done[tuple(d["key"])] = d["rec"]
                self.fh = self.path.open("a", encoding="utf-8")
                return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.is_file():                                  # R-S6-9: never overwrite a checkpoint; move it aside
            k = 0
            while True:
                aside = self.path.with_name(f"{self.path.name}.aside-{time.strftime('%Y%m%d-%H%M%S')}-{k}")
                if not aside.exists():
                    break
                k += 1
            self.path.rename(aside)
            self.aside = str(aside)
        self.fh = self.path.open("w", encoding="utf-8")
        self.fh.write(hdr + "\n")
        self.fh.flush()

    def get(self, key):
        r = self.done.get(tuple(key))
        return None if r is None else dict(r)

    def put(self, key, rec):
        self.fh.write(json.dumps({"key": list(key), "rec": rec}) + "\n")
        self.fh.flush()
        self.new += 1
        if DIE_AFTER and self.new >= DIE_AFTER:
            self.fh.close()
            os._exit(3)


def env_key(pid, shape, ax):
    """Envelope identity: part, spin axis, and a key that does not change when the shape turns about that axis (volume, axial extent, radial extent of
    the vertices about the axis). Instances of one part at the same radius share it (R-S6-6)."""
    import FreeCAD as App
    V = App.Vector
    pt, d = V(*ax[0]), V(*ax[1])
    d.normalize()
    ax_s, rad = [], []
    for v in shape.Vertexes:
        w = v.Point - pt
        a = w.dot(d)
        ax_s.append(a)
        rad.append((w - d * a).Length)
    parts = [pid, [round(x, 6) for x in ax[0]], [round(x, 6) for x in d], round(shape.Volume, 3), round(min(ax_s), 4), round(max(ax_s), 4),
             round(min(rad), 4), round(max(rad), 4), len(shape.Vertexes)]
    import hashlib
    return hashlib.sha1(json.dumps(parts).encode()).hexdigest()[:20]


def envelope_cached(pid, shape, ax, name, mem, env_dir, src_mtime):
    import Part
    k = env_key(pid, shape, ax)
    if k in mem:
        return mem[k], "memory"
    f = env_dir / f"{pid}_{k}.brep"
    if f.is_file() and f.stat().st_mtime > src_mtime:
        e = Part.Shape()
        e.read(str(f))
        mem[k] = e
        return e, "disk"
    e = revolved_envelope_about(shape, ax, name=name)
    env_dir.mkdir(parents=True, exist_ok=True)
    e.exportBrep(str(f))
    e = Part.Shape()
    e.read(str(f))                                         # use the shape as read back, so a fresh run and a resumed run see the same envelope
    mem[k] = e
    return e, "built"


def stage(t0, msg):
    print(f"TOPEND_CLASH_STAGE {msg} {time.time() - t0:.1f} s", flush=True)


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
    ns = sean_sweep_ns()
    pose_dz, jn = pose_table()
    join = jn["join_dz"]
    srec = records(SEAN_CACHE)
    ring_zmin = jn["ring_zmin"]
    g_min, g_moving = ns["G_MIN"], common.get(p, "te_join.min_gap_moving")
    timing = {"start": time.time() - t0}
    # top-end instances (z_F, joined by translation; rotates -> revolved envelope)
    trec = records(TE_CACHE)
    te, te_missing = {}, []
    env_mem, env_dir, env_src = {}, pathlib.Path(str(CKPT) + ".env"), {"built": 0, "memory": 0, "disk": 0}
    for pid, r in trec.items():
        fc = TE_CACHE / f"{pid}.FCStd"
        shp = fcstd_shapes(fc) if fc.is_file() else {}
        for ins in r.get("instances", []):
            s = shp.get(ins["id"])
            if s is None:
                te_missing.append({"id": ins["id"], "pid": pid, "error": f"no Body / Part::Feature labelled {ins['id']} in {fc.name}"})
                continue
            env = bool(r.get("rotates"))
            stage(t0, f"load te {ins['id']}{' envelope' if env else ''}")
            ax = spin_axis(r, ins) if env else None
            if env:
                s0, how = envelope_cached(pid, s, ax, ins["id"], env_mem, env_dir, fc.stat().st_mtime)
                env_src[how] += 1
            else:
                s0 = s
            te[ins["id"]] = {"pid": pid, "shape": moved(s0, join), "envelope": env, "envelope_axis": ax, "proxy": pid in TE_PROXIES,
                             "mounts_on": set(ins.get("mounts_on") or r.get("mounts_on") or ())}
    timing["te_load_s"] = time.time() - t0 - timing.pop("start")
    # Sean instances: world shapes of his assembly links at start; class from his records
    t1 = time.time()
    stage(t0, "load sean assembly")
    ashp = sean_assembly_shapes()
    sean = {}
    for pid, r in srec.items():
        for ins in r.get("instances", []):
            s = ashp.get(ins["id"])
            src = SEAN_CACHE / f"{pid}.FCStd"
            sean[ins["id"]] = {"pid": pid, "shape": s, "moves": bool(r.get("moves")), "read": str(src)}
    timing["sean_load_s"] = time.time() - t1
    for d in (te, sean):
        for v in d.values():
            v["bbox"] = bbox(v["shape"]) if v["shape"] is not None else None
    header = {"join_dz": join, "pose_dz": pose_dz, "g_min": g_min, "g_moving": g_moving, "te_cache": str(TE_CACHE), "sean_assembly": str(SEAN_ASM),
              "te": sorted(te), "sean": sorted(sean), "te_mtime": max([(TE_CACHE / f"{pid}.FCStd").stat().st_mtime for pid in trec
                                                                        if (TE_CACHE / f"{pid}.FCStd").exists()] or [0.0]),
              "sean_asm_mtime": SEAN_ASM.stat().st_mtime, "probe": "R-S6-5"}
    ck = Ckpt(CKPT, header, SKIP_DONE)
    reused = 0
    stage(t0, f"loaded te {len(te)} sean {len(sean)} checkpoint {len(ck.done)} rows")
    # pairs at the five poses: the top end and ring-borne Sean parts share the pose dz
    pairs, per_pose = [], {}
    for pose in POSES:
        stage(t0, f"pose {pose}")
        tp = time.time()
        dz = pose_dz[pose]
        tsh = {k: moved(v["shape"], dz) for k, v in te.items()}
        tbb = {k: [b + (dz if i in (2, 5) else 0.0) for i, b in enumerate(v["bbox"])] for k, v in te.items()}
        n_bool = 0
        for ti, t in te.items():
            stage(t0, f"pose {pose} te {ti}")
            for si, s in sean.items():
                cls = "ring-borne" if s["moves"] else "fixed"
                base = {"te": ti, "sean": si, "pose": pose, "class": cls, "envelope": t["envelope"]}
                if s["shape"] is None:
                    pairs.append(dict(base, error="Sean shape not found in jig_assembly.FCStd"))
                    continue
                sbb = [b + (dz if (s["moves"] and i in (2, 5)) else 0.0) for i, b in enumerate(s["bbox"])]
                g = box_gap(tbb[ti], sbb)
                mount = s["moves"] and si in t["mounts_on"]
                floor = 0.0 if mount else (g_moving if s["moves"] else g_min)
                if g > 1e-6 and g >= floor:
                    rec = {"common": 0.0, "least": g, "bbox_skip": True}
                else:
                    key = ("pose", ti, si, pose)
                    rec = ck.get(key)
                    if rec is None:
                        b = moved(s["shape"], dz) if s["moves"] else s["shape"]
                        rec = exact_floor(tsh[ti], b, pair_rec(tsh[ti], b), floor)
                        ck.put(key, rec)
                    else:
                        reused += 1
                    n_bool += 1
                rec.update(base)
                pairs.append(rec)
        per_pose[pose] = {"s": round(time.time() - tp, 2), "exact_pairs": n_bool}
    timing["poses"] = per_pose
    # between poses: top end against every fixed Sean instance over dz capture_end .. top_stop (Sean's sweep, imported)
    tb = time.time()
    btw = []
    lo, hi = pose_dz["capture_end"], pose_dz["top_stop"]
    for ti, t in te.items():
        stage(t0, f"between te {ti}")
        for si, s in sean.items():
            if s["moves"]:
                continue
            if s["shape"] is None:
                btw.append({"te": ti, "sean": si, "error": "Sean shape not found", "min": 0.0, "overlap_mm3": 0.0, "overlap_dz": None, "dz_at_min": None})
                continue
            key = ("between", ti, si)
            r = ck.get(key)
            if r is None:
                r = between(ns, s["shape"], t["shape"], lo, hi, floor=g_min)
                r.update(te=ti, sean=si)
                ck.put(key, r)
            else:
                reused += 1
            btw.append(r)
    timing["between_s"] = round(time.time() - tb, 2)
    # box-bolt access at the start pose
    ta = time.time()
    acc = []
    band = common.get(p, "te_fast.box_bolt_head_h")
    arm = common.get(p, "access.key_arm_length")
    solids_start = [t["shape"] for t in te.values() if t["pid"] != "te_fastener_heads"] + \
                   [s["shape"] for s in sean.values() if s["shape"] is not None and s["pid"] != "drill_ring"]
    for lobe in LOBES_DEG:
        for h in hole_set(common, p):
            xy = lobe_xy(lobe, h[0], h[1])
            win = [xy[0] - arm, xy[1] - arm, ring_zmin - band - 1, xy[0] + arm, xy[1] + arm, ring_zmin + 1]
            near = [s for s in solids_start if box_gap(bbox(s), win) < 1e-6]
            r = access_at(xy, ring_zmin, near, arm, band)
            r.update(lobe_deg=lobe, hole=h, xy=list(xy), n_near=len(near))
            acc.append(r)
    timing["access_s"] = round(time.time() - ta, 2)
    stage(t0, "access done")
    # motor envelope proxies (record contract: instance `kind` n23 / n17 and motor `axis`)
    prox = []
    for ti, t in te.items():
        if t["pid"] == "te_motor_envelope":
            ins = next(i for i in trec[t["pid"]]["instances"] if i["id"] == ti)
            ax = ins.get("axis", [0, 0, 1])
            pts = [v.Point for v in t["shape"].Vertexes]
            proj = [q.x * ax[0] + q.y * ax[1] + q.z * ax[2] for q in pts]
            prox.append({"id": ti, "kind": ins.get("kind"), "length_along_axis": max(proj) - min(proj), "solids": len(t["shape"].Solids), "axis": ax})
    # findings, each with notes
    find = []
    for r in pairs:
        t, s = te[r["te"]], sean[r["sean"]]
        if r.get("error"):
            find.append({"kind": "error", "te": r["te"], "sean": r["sean"], "pose": r["pose"], "notes": f"{r['te']} to {r['sean']} at {r['pose']}: {r['error']}"})
            continue
        mount = r["sean"] in t["mounts_on"]
        if mount and r["class"] == "fixed":
            find.append({"kind": "mount", "te": r["te"], "sean": r["sean"], "pose": r["pose"], "class": r["class"],
                         "notes": f"{r['te']} ({t['pid']}) mounts_on names {r['sean']} ({s['pid']}), a fixed Sean part; mount contact is allowed on ring-borne parts only (P1)"})
        floor = 0.0 if (mount and r["class"] == "ring-borne") else (g_moving if r["class"] == "ring-borne" else g_min)
        exc = ns["named_exception"](r["sean"], r["te"], r["least"]) if r["class"] == "fixed" else None
        if r["common"] > 0.01 or (r["least"] < floor - FLOOR_TOL and not exc):
            find.append({"kind": "overlap" if r["common"] > 0.01 else "gap", "te": r["te"], "sean": r["sean"], "pose": r["pose"], "class": r["class"],
                         "common": r["common"], "least": r["least"], "floor": floor, "notes": finding_note(dict(r, floor=floor), t, s)})
    for r in btw:
        if r.get("error"):
            find.append({"kind": "error", "te": r["te"], "sean": r["sean"], "pose": "between", "notes": f"{r['te']} to {r['sean']} between poses: {r['error']}"})
            continue
        exc = ns["named_exception"](r["sean"], r["te"], r["min"])
        if r["overlap_mm3"] > 0.01 or (r["min"] < g_min - FLOOR_TOL and not exc):
            rr = {"te": r["te"], "sean": r["sean"], "pose": f"between poses (dz {r['dz_at_min']})", "class": "fixed", "common": r["overlap_mm3"], "least": r["min"],
                  "floor": g_min}
            find.append({"kind": "overlap" if r["overlap_mm3"] > 0.01 else "gap", "te": r["te"], "sean": r["sean"], "pose": "between", "class": "fixed",
                         "common": r["overlap_mm3"], "least": r["min"], "dz_at_min": r["dz_at_min"], "overlap_dz": r["overlap_dz"], "floor": g_min,
                         "notes": finding_note(rr, te[r["te"]], sean[r["sean"]])})
    hc, sec = common.get(p, "access.head_clear_radius"), common.get(p, "access.key_sector_deg")
    for a in acc:
        if a["head_clear_radius_min"] < hc or a["key_sector_deg_min"] < sec or a["key_arm_reach_mm"] < arm:
            find.append({"kind": "access", "lobe_deg": a["lobe_deg"], "hole": a["hole"],
                         "notes": f"box bolt lobe {a['lobe_deg']:g} hole {a['hole']} at the start pose: head clear {a['head_clear_radius_min']:.2f} (>= {hc}), "
                                  f"key sector {a['key_sector_deg_min']:.0f} deg (>= {sec}), arm {a['key_arm_reach_mm']:.0f} (>= {arm}); {a['n_near']} solids in the window"})
    for m in te_missing:
        find.append({"kind": "error", "te": m["id"], "notes": f"top-end instance {m['id']} ({m['pid']}) not swept: {m['error']}"})
    # named Sean parts: load cell group, foot, anchor top
    te_zmin = min((v["bbox"][2] for v in te.values()), default=None)
    named = []
    for prefix, why in NAMED:
        ids = [k for k in sean if k.startswith(prefix)]
        rows = [r for r in pairs if r["sean"] in ids and not r.get("error")]
        brow = [r for r in btw if r["sean"] in ids and not r.get("error")]
        best = min(rows, key=lambda r: r["least"], default=None)
        bbest = min(brow, key=lambda r: r["min"], default=None)
        ztop = max((sean[k]["bbox"][5] for k in ids if sean[k]["bbox"]), default=None)
        low = None if te_zmin is None else te_zmin + min(pose_dz.values())
        named.append({"group": prefix, "instances": ids, "why": why, "z_top": ztop, "pairs": len(rows), "max_common": max((r["common"] for r in rows), default=0.0),
                      "least_at_poses": None if best is None else best["least"], "least_at": None if best is None else [best["te"], best["sean"], best["pose"]],
                      "least_between": None if bbest is None else bbest["min"], "between_overlap_mm3": max((r["overlap_mm3"] for r in brow), default=0.0),
                      "te_lowest_z_over_travel": low, "vertical_clearance": None if (low is None or ztop is None) else low - ztop,
                      "notes": (f"{why}: {len(ids)} instances, top z {ztop if ztop is None else round(ztop, 2)}; top end lowest z over the travel "
                                f"{low if low is None else round(low, 2)} (capture_end), vertical clearance {None if (low is None or ztop is None) else round(low - ztop, 2)}; "
                                f"least gap at the poses {None if best is None else round(best['least'], 3)}, between poses {None if bbest is None else round(bbest['min'], 3)}, "
                                f"largest common {max((r['common'] for r in rows), default=0.0):.3f} mm3")})
    newest = max([pathlib.Path(s["read"]).stat().st_mtime for s in sean.values() if pathlib.Path(s["read"]).exists()] +
                 [(TE_CACHE / f"{pid}.FCStd").stat().st_mtime for pid in trec if (TE_CACHE / f"{pid}.FCStd").exists()])
    sha = subprocess.run(["git", "log", "-1", "--format=%H", "--", "parts_cache/step8", "output/step8"], cwd=str(ROOT), capture_output=True, text=True).stdout.strip()
    timing["total_s"] = round(time.time() - t0, 2)
    data = {"sentinel": SENTINEL, "run_started_epoch": t0, "sean_sha": sha, "sean_assembly": str(SEAN_ASM), "te_cache": str(TE_CACHE),
            "join_dz": join, "join": jn, "pose_dz": pose_dz, "g_min": g_min, "min_gap_moving": g_moving,
            "te_instances": [{"id": k, "pid": v["pid"], "envelope": v["envelope"], "envelope_axis": v["envelope_axis"], "proxy": v["proxy"],
                              "mounts_on": sorted(v["mounts_on"]), "bbox_jig_start": v["bbox"]} for k, v in te.items()],
            "te_missing": te_missing,
            "sean_instances": [{"id": k, "pid": v["pid"], "moves": v["moves"], "read": v["read"]} for k, v in sean.items()],
            "n_te": len(te), "n_sean": len(sean), "pairs": pairs, "between": btw, "access": acc, "proxies": prox, "named": named, "findings": find,
            "notes": (f"{len(find)} findings over {len(pairs)} pose pairs, {len(btw)} between-pose rows, {len(acc)} access rows" if find else
                      f"no findings: {len(pairs)} pose pairs, {len(btw)} between-pose rows, {len(acc)} access rows"),
            "timing": timing, "inputs_newest_mtime": newest,
            "checkpoint": {"path": str(CKPT), "resumed": SKIP_DONE, "reused_rows": reused, "new_rows": ck.new, "envelopes": env_src}}
    ck.fh.close()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("%s %d te x %d Sean, %d pairs, %d between, %d access rows, %d findings, %.1f s" % (SENTINEL, len(te), len(sean), len(pairs), len(btw), len(acc), len(find),
                                                                                         time.time() - t0), flush=True)


if "FreeCAD" in sys.modules and os.environ.get("TOPEND_NO_MAIN") != "1":
    try:
        main()
    except BaseException:
        import traceback
        tb = traceback.format_exc()
        print(tb, flush=True)
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps({"sentinel": "TOPEND_CLASH_FAIL", "traceback": tb}, indent=1), encoding="utf-8")
        print("TOPEND_CLASH_FAIL", flush=True)
