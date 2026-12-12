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
T0 = [time.time()]
LEAF = 60.0     # GearTree leaf edge, mm (P4e)
TOOTH_SURFACE_FULL = False   # True: tooth_surface keeps the full distToShape (P4e control p4e_tree, inside points)
SPLIT_OFF = 0.123457   # split planes off round coordinates so no drawn planar face lies on one (P4e)
SPLIT_VOL_REL = 1e-4   # amendment 12.6.6a-I2: halves sum to the parent within this (planet_out boolean noise 9.3e-6)


def stage(name, **kw):
    """P4e progress line: TOPEND_STAGE <name> <elapsed s> [k=v ...], flushed."""
    extra = " ".join(f"{k}={v}" for k, v in kw.items())
    print(f"TOPEND_STAGE {name} {time.time() - T0[0]:.1f} s {extra}".rstrip(), flush=True)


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


def link_bbox(sh):
    """Recorded link bbox: optimalBoundingBox(True, False), the basis of the part records (R-B6-7, R-S6-2). Shape.BoundBox stays the prefilter box."""
    b = sh.optimalBoundingBox(True, False)
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


def box_gap(a, b):
    d = [max(0.0, max(a[k], b[k]) - min(a[k + 3], b[k + 3])) for k in range(3)]
    return math.sqrt(sum(v * v for v in d))


def box_overlap_vol(a, b):
    """Volume of the intersection of two bboxes [xmin, ymin, zmin, xmax, ymax, zmax]; 0 when they only touch."""
    v = 1.0
    for k in range(3):
        v *= max(0.0, min(a[k + 3], b[k + 3]) - max(a[k], b[k]))
    return v


class GearTree:
    """P4e. A gear split once into axis-aligned leaves (recursive halving of the longest bbox side at SPLIT_OFF past the midpoint, down to
    LEAF). The leaf boxes partition space, so the sum of other.common(leaf) over leaves whose box meets other's bbox is the full common.
    Each halving level costs about one full-gear boolean in total (the pieces shrink as they multiply); a 96T bevel (341 x 341 x 25 box)
    takes 6 levels to leaves of about 43 x 43 x 25; halves with no solid stop early."""

    def __init__(self, sh, leaf=None):
        self.sh, self.leaves, self.leaf = sh, [], leaf or LEAF
        b = sh.BoundBox
        self._split(sh, [b.XMin - 1, b.YMin - 1, b.ZMin - 1, b.XMax + 1, b.YMax + 1, b.ZMax + 1])

    def _split(self, sh, box):
        import FreeCAD as App
        import Part
        if not sh.Solids:
            return
        ext = [box[k + 3] - box[k] for k in range(3)]
        k = max(range(3), key=lambda i: ext[i])
        if ext[k] <= self.leaf:
            self.leaves.append((box, sh))
            return
        # amendment 12.6.6a-I2: a halving common can return an empty or partial shape (te_psru_housing at the y = 0 seam plane: 0 leaves);
        # the two halves must sum to the parent volume, else retry at other offsets and axes; if none conserves, the parent is a leaf
        v0 = sh.Volume
        axes = [k] + [i for i in sorted(range(3), key=lambda i: -ext[i]) if i != k and ext[i] > self.leaf]
        for kk in axes:
            for off in (SPLIT_OFF, SPLIT_OFF + 3.1, SPLIT_OFF - 2.9):
                cut = box[kk] + ext[kk] / 2 + off
                halves = []
                for lo, hi in ((box[kk], cut), (cut, box[kk + 3])):
                    nb = list(box)
                    nb[kk], nb[kk + 3] = lo, hi
                    halves.append((sh.common(Part.makeBox(nb[3] - nb[0], nb[4] - nb[1], nb[5] - nb[2], App.Vector(*nb[:3]))), nb))
                if abs(sum(h.Volume for h, _ in halves) - v0) <= SPLIT_VOL_REL * max(v0, 1.0):
                    for h, nb in halves:
                        self._split(h, nb)
                    return
        self.leaves.append((box, sh))

    def common(self, other):
        ob = bbox(other)
        return sum(other.common(sh).Volume for box, sh in self.leaves if box_overlap_vol(box, ob) > 0)

    def near_dist(self, other, grow=1.0):
        """min(true distance, grow) without a full-gear call: the least leaf distance over leaves within grow of other's bbox,
        capped at grow. Every leaf point is a gear point (so the leaf minimum is >= the true distance) and a true nearest point
        closer than grow lies in a chosen leaf, so near_dist > tol <=> true distance > tol for any tol < grow (P4f)."""
        ob = bbox(other)
        g = [ob[0] - grow, ob[1] - grow, ob[2] - grow, ob[3] + grow, ob[4] + grow, ob[5] + grow]
        best = grow
        for lb, sh in sorted(((box_gap(box, ob), sh) for box, sh in self.leaves if box_overlap_vol(box, g) > 0), key=lambda t: t[0]):
            if lb >= best:
                break
            best = min(best, other.distToShape(sh)[0])
        return best

    def dist(self, other, grow=5.0):
        """Least distance other to the gear. Leaves within grow of other's bbox; for shapes outside the gear every leaf point is a gear point,
        so the leaf minimum is >= the true distance and equals it when the true nearest point lies in a chosen leaf, which holds when the
        result is < grow. Otherwise, or with no leaf chosen, the full call."""
        ob = bbox(other)
        if other.ShapeType == "Vertex":   # a point inside the solid reads 0 on the full call (p4e_tree); the leaf holding it decides
            pt = other.Point
            for box, sh in self.leaves:
                if all(box[k] < c < box[k + 3] for k, c in enumerate((pt.x, pt.y, pt.z))):
                    if sh.isInside(pt, 1e-7, True):
                        return 0.0
                    break
        g = [ob[0] - grow, ob[1] - grow, ob[2] - grow, ob[3] + grow, ob[4] + grow, ob[5] + grow]
        near = sorted(((box_gap(box, ob), sh) for box, sh in self.leaves if box_overlap_vol(box, g) > 0), key=lambda t: t[0])
        best = None
        for lb, sh in near:
            if best is not None and lb >= best:
                break
            d = other.distToShape(sh)[0]
            best = d if best is None else min(best, d)
        return best if best is not None and best < grow else other.distToShape(self.sh)[0]


TREES = {}
CONTACT_TOL = 1e-6   # P4f: a least distance above this means common 0 by construction (disjoint solids)


GUARD_S = float(os.environ.get("TOPEND_GUARD_S") or 180.0)
WORKER = ROOT / "tests" / "probes" / "topend_common_worker.py"


def guarded_pair(a, b, tol=-1.0, timeout=None):
    """P4f guard: (common, least) of a and b in a separate freecadcmd (BREP hand-off) with a wall-clock limit; (None, None) on timeout
    or failure. Distance first when tol >= 0 (common only at least <= tol). On coincident faces (D12 stub in the D12 pinion bore) the
    in-process common and distToShape both ran over 50 min."""
    import subprocess
    import tempfile
    common, _ = params()
    with tempfile.TemporaryDirectory() as td:
        pa, pb = os.path.join(td, "a.brep"), os.path.join(td, "b.brep")
        a.exportBrep(pa)
        b.exportBrep(pb)
        env = dict(os.environ, TOPEND_PAIR_A=pa, TOPEND_PAIR_B=pb, TOPEND_PAIR_TOL=repr(tol))
        try:
            run = subprocess.run([str(common.freecadcmd_path()), str(WORKER)], env=env, capture_output=True, text=True,
                                 timeout=timeout or GUARD_S)
        except subprocess.TimeoutExpired:
            return None, None
        for line in run.stdout.splitlines():
            if "PAIR_OK" in line:
                v, d = (float(x) for x in line.split("PAIR_OK")[1].split()[:2])
                return v, (None if d < 0 else d)
    return None, None


def guarded_common(a, b, timeout=None):
    """Common volume under the P4f guard; None on timeout."""
    return guarded_pair(a, b, -1.0, timeout)[0]


def tree_pair(tg, other, guard=True):
    """P4f distance-first gear pair: (common, least). least > CONTACT_TOL gives common 0 without a boolean (mesh flanks in line
    contact hung the leaf boolean on pinion_iris_210 | iris_bevel; the D12 stub in the D12 pinion bore hung on pinion_iris_090);
    at contact the common of the near leaves runs under guarded_common (None = unresolved)."""
    import Part
    if not guard:
        d = tg.near_dist(other, 1.0)
        if d > CONTACT_TOL:
            return 0.0, d
        return tg.common(other), d
    ob = bbox(other)
    g = [ob[0] - 1.0, ob[1] - 1.0, ob[2] - 1.0, ob[3] + 1.0, ob[4] + 1.0, ob[5] + 1.0]
    near = [sh for box, sh in tg.leaves if box_overlap_vol(box, g) > 0]
    if not near:
        return 0.0, 1.0
    v, d = guarded_pair(other, Part.makeCompound(near), CONTACT_TOL)   # whole test in the guarded worker
    if v is None:   # amendment 12.6.6a-I3: the whole near-leaf compound against a large part timed out; leaf by leaf
        stage("tree_pair_leafwise", leaves=len(near))
        return tree_pair_leafwise(tg, other)
    return v, (None if d is None else min(d, 1.0))


def tree_pair_leafwise(tg, other, grow=1.0):
    """Amendment 12.6.6a-I3: (common, least capped at grow) of the gear tree and other, one guarded call per near leaf, other clipped to
    the leaf box grown by grow. The common lies inside the leaf boxes, which partition space (exact sum); a true nearest point closer than
    grow lies in some leaf's grown box. (None, None) when any leaf call fails or times out."""
    import FreeCAD as App
    import Part
    ob = bbox(other)
    g = [ob[0] - grow, ob[1] - grow, ob[2] - grow, ob[3] + grow, ob[4] + grow, ob[5] + grow]
    vs, best = 0.0, grow
    for box, sh in tg.leaves:
        if box_overlap_vol(box, g) <= 0:
            continue
        cb = [box[0] - grow, box[1] - grow, box[2] - grow, box[3] + grow, box[4] + grow, box[5] + grow]
        clip = other.common(Part.makeBox(cb[3] - cb[0], cb[4] - cb[1], cb[5] - cb[2], App.Vector(*cb[:3])))
        if not clip.Solids:
            continue
        v, d = guarded_pair(clip, sh, CONTACT_TOL)
        if v is None:
            return None, None
        vs += v
        if d is not None:
            best = min(best, d)
    return vs, best


def mesh_pair(a, b, margin=3.0):
    """P4f for gear_pairs: (common, least flank, clip box). Clipped distance first (flank_gap, P4b); common on the clipped region
    (clip_common, P4d) only when the distance is at most CONTACT_TOL."""
    d = flank_gap(a, b, margin)
    small, near, box = clip_near(a, b, margin)
    if d > CONTACT_TOL:
        return 0.0, d, box
    return (small.common(near).Volume if near.Solids else 0.0), d, box


def tree(key, sh):
    if key not in TREES:
        stage("gear_tree", id=key)
        TREES[key] = GearTree(sh)
        stage("gear_tree_done", id=key, leaves=len(TREES[key].leaves))
    return TREES[key]


FITS = ROOT / "tests" / "probes" / "topend_fits.json"


def cyl_faces(sh, r, tol=0.5):
    out = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ == "Cylinder" and abs(s.Radius - r) <= tol:
            out.append((s.Radius, s.Center, s.Axis))
    return out


def z_faces(sh, z, nz, tol=0.5):
    """Planar faces with normal sign nz (+1 up, -1 down) at z within tol: [(z, bbox)]."""
    out = []
    for f in sh.Faces:
        s = f.Surface
        if type(s).__name__ != "Plane":
            continue
        n = f.normalAt(*f.Surface.parameter(f.CenterOfMass)) if hasattr(f, "normalAt") else s.Axis
        if abs(abs(n.z) - 1.0) > 1e-9 or (n.z > 0) != (nz > 0) or abs(f.CenterOfMass.z - z) > tol:
            continue
        out.append((f.CenterOfMass.z, f.BoundBox))
    return out


def params_expr(expr, p, common):
    """Value of an arithmetic expression over dotted params keys, a key optionally indexed key[i] (12.6.5 TE-B8 bore fits)."""
    import re
    names = {}

    def sub(m):
        v = common.get(p, m.group(1))
        if m.group(2) is not None:
            v = v[int(m.group(2))]
        names[f"k{len(names)}"] = float(v)
        return f"k{len(names) - 1}"
    code = re.sub(r"\b([a-z_][a-z0-9_]*\.[a-z_][a-z0-9_.]*)(?:\[(\d+)\])?", sub, expr)
    return float(eval(code, {"__builtins__": {}}, names))   # noqa: S307  names and + - * / ( ) only


def fit_check(fit, shapes, p, common, pid_of=None):
    """P4g declared fit by geometry, no boolean. cyl: coaxial cylinder faces near the nominal radii, gap = bore r - shaft r (the pair
    closest to want). face: least (down face z of upper) - (up face z of lower) over faces near z_key whose plan boxes overlap."""
    r = dict(fit, gap=None, ok=False)
    tol = fit.get("tol", 0.005)
    if fit["kind"] == "cyl":
        a, b = shapes.get(fit["shaft"]), shapes.get(fit["bore"])
        if a is None or b is None:
            r["error"] = "part not built"
            return r
        rs, rb = common.get(p, fit["shaft_key"]) / 2.0, common.get(p, fit["bore_key"]) / 2.0
        best = None
        for ra, ca, xa in cyl_faces(a, rs):
            for rbb, cb, xb in cyl_faces(b, rb):
                if abs(abs(xa.dot(xb)) - 1.0) > 1e-9:
                    continue
                off = (cb - ca) - xa * (cb - ca).dot(xa)
                if off.Length > 0.01:
                    continue
                g = rbb - ra
                if best is None or abs(g - fit["want"]) < abs(best - fit["want"]):
                    best = g
        if best is None:
            r["error"] = "no coaxial cylinder faces at the nominal diameters"
            return r
        r["gap"] = best
    elif fit["kind"] == "bore":   # 12.6.5: shaft through a bore it does not touch, clearance by diameter
        a, b = shapes.get(fit["shaft"]), shapes.get(fit["bore"])
        if a is None or b is None:
            r["error"] = "part not built"
            return r
        ax = fit.get("axis_xy", [0.0, 0.0])
        rb = params_expr(fit["bore_d"], p, common) / 2.0
        ba = bbox(a)
        rs = max(math.hypot(x - ax[0], y - ax[1]) for x in (ba[0], ba[3]) for y in (ba[1], ba[4]))   # shaft bbox corner: upper bound of its radius
        r.update(bore_r=rb, shaft_r_max=rs, gap=rb - rs)
        r["ok"] = r["gap"] > tol
        return r
    elif fit["kind"] == "mesh_c3":   # P4g: PSRU mesh from lane C3's clipped mesh check, with a staleness check
        src = pathlib.Path(fit.get("source_path") or ROOT / "results" / "topend" / "c3_fits.json")
        if not src.is_file():
            r["error"] = "results/topend/c3_fits.json missing"
            return r
        row = next((x for x in json.loads(src.read_text(encoding="utf-8")).get("meshes", [])
                    if {x["a"], x["b"]} == {fit["a"], fit["b"]}), None)
        if row is None:
            r["error"] = "pair not in c3_fits.json meshes"
            return r
        cache = pathlib.Path(fit.get("cache_path") or CACHE)
        fc = [cache / f"{(pid_of or {}).get(i, '')}.FCStd" for i in (fit["a"], fit["b"])]
        stale = [str(f.name) for f in fc if f.is_file() and f.stat().st_mtime > src.stat().st_mtime]
        r.update(gap=row["least"], common=row["common_mm3"], source=fit.get("source"), source_mtime=src.stat().st_mtime)
        if stale:
            r["error"] = f"c3_fits.json older than {', '.join(stale)}"
            return r
        r["ok"] = row["common_mm3"] <= OVL and row["least"] > CONTACT_TOL
        return r
    elif fit["kind"] == "clip":
        import FreeCAD as App
        import Part
        a, b = shapes.get(fit["a"]), shapes.get(fit["b"])
        if a is None or b is None:
            r["error"] = "part not built"
            return r
        g = max(3.0, fit["want"] + 2.0)
        ba, bb = bbox(a), bbox(b)
        box = [max(ba[k], bb[k]) - g for k in range(3)] + [min(ba[k + 3], bb[k + 3]) + g for k in range(3)]
        if any(box[k + 3] <= box[k] for k in range(3)):
            r["error"] = "bboxes apart"
            return r
        clip = Part.makeBox(box[3] - box[0], box[4] - box[1], box[5] - box[2], App.Vector(*box[:3]))
        v, d = guarded_pair(a.common(clip), b.common(clip), 1e9)
        if v is None:
            r["error"] = "guard timeout"
            return r
        r["gap"], r["common"] = d, v
        r["ok"] = v <= OVL and abs(d - fit["want"]) <= tol
        return r
    else:
        a, b = shapes.get(fit["upper"]), shapes.get(fit["lower"])
        if a is None or b is None:
            r["error"] = "part not built"
            return r
        z = common.get(p, fit["z_key"])
        gs = [za - zb for za, ba in z_faces(a, z, -1) for zb, bb in z_faces(b, z - fit["want"], +1)   # R-B6-1: lower face at z_key - want
              if min(ba.XMax, bb.XMax) > max(ba.XMin, bb.XMin) and min(ba.YMax, bb.YMax) > max(ba.YMin, bb.YMin)]
        if not gs:
            r["error"] = "no facing seat faces at z_key"
            return r
        r["gap"] = min(gs, key=lambda g: abs(g - fit["want"]))
    r["ok"] = abs(r["gap"] - fit["want"]) <= tol
    return r


def declared_fits(shapes, p, common, path=None, pid_of=None):
    """{frozenset(ids): [fit results]} from tests/probes/topend_fits.json (P4g)."""
    path = path or FITS
    if not path.is_file():
        return {}
    doc = json.loads(path.read_text(encoding="utf-8"))
    out = {}
    for f in doc.get("fits", []):
        f = dict(f, tol=doc.get("tol", 0.005))
        if "want_key" in f:   # 12.6.5: stated gap from a params key (C3 running clearances, merge 8)
            f["want"] = common.get(p, f["want_key"]) * f.get("want_scale", 1.0)
        ids = frozenset((f["shaft"], f["bore"]) if f["kind"] in ("cyl", "bore") else (f["upper"], f["lower"]) if f["kind"] == "face" else (f["a"], f["b"]))
        out.setdefault(ids, []).append(fit_check(f, shapes, p, common, pid_of))
    return out


def internal_sweep(shapes, gear_ids=(), fits=None):
    """{id: shape} in one frame: every pair; returns {"pairs": n, "common": {a|b: v > 1e-9}, "over": [[a, b, v] with v > OVL]}.
    Pairs whose bboxes only touch have common 0 (the common lies in the bbox intersection) and are not booleaned (P4e). A pair with an id
    in gear_ids takes its common from the gear's GearTree (P4e; was clip_common with a 1 mm grow, P4d)."""
    ids = sorted(shapes)
    gear_ids = set(gear_ids)
    fits = fits or {}
    n, k, com, over, unresolved, fit_rows = 0, 0, {}, [], [], []
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            n += 1
            ba, bb = bbox(shapes[a]), bbox(shapes[b])
            if frozenset((a, b)) in fits:   # P4g declared fit: geometry check, no boolean
                fit_rows += [dict(x, a=a, b=b) for x in fits[frozenset((a, b))]]
                continue
            if box_gap(ba, bb) > 1e-6 or box_overlap_vol(ba, bb) <= 0.0:
                continue
            k += 1
            if k % 50 == 0:
                stage("internal_sweep", booleans=k, pair=f"{a}|{b}")
            if a in gear_ids or b in gear_ids:
                g, o = (a, b) if a in gear_ids else (b, a)
                v, d = tree_pair(tree(g, shapes[g]), shapes[o])   # P4f: distance first; guarded common at contact
                if v is None:
                    unresolved.append([a, b, -1.0 if d is None else d])
                    stage("internal_unresolved", pair=f"{a}|{b}")
                    continue
            else:
                v = shapes[a].common(shapes[b]).Volume
            if v > 1e-9:
                com[f"{a}|{b}"] = v
            if v > OVL:
                over.append([a, b, v])
    return {"pairs": n, "common": com, "over": over, "unresolved": unresolved, "fits": fit_rows}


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
    if near.Solids:
        d = small.distToShape(near)[0]
        if d < margin:   # P4e: a clipped distance >= margin can come from a clip face; then the full call
            return d
    return small.distToShape(b if small is a else a)[0]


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
    T0[0] = t0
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
    recs = {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(CACHE.glob("*.json")) if "." not in jp.stem}   # skip *.build_log.json
    shapes = {}
    for pid, r in recs.items():
        fc = CACHE / f"{pid}.FCStd"
        e = {"exists": fc.is_file(), "instances": {}}
        data["parts"][pid] = e
        if not fc.is_file():
            continue
        e["mtime"] = fc.stat().st_mtime
        stage("load", part=pid)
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
                if teeth_entries(r, ins):
                    stage("count_teeth", id=ins["id"])
                ie["teeth"] = {t["name"]: count_teeth(sh, t) for t in teeth_entries(r, ins)}
                ie["hole_d"] = hole_diams(sh)
                ie["com"] = list(sh.CenterOfMass) if sh.Solids else None
                ie["bbox"] = bbox(sh)
                e["instances"][ins["id"]] = ie
                shapes[ins["id"]] = (pid, sh)
        finally:
            App.closeDocument(doc.Name)
    gear_ids = {i["id"] for r in recs.values() for i in r.get("instances", []) if r.get("teeth") or i.get("teeth")}
    stage("internal_sweep", instances=len(shapes), gears=len(gear_ids))
    sh_only = {k: v[1] for k, v in shapes.items()}
    pid_of = {k: v[0] for k, v in shapes.items()}
    data["internal"] = internal_sweep(sh_only, gear_ids, declared_fits(sh_only, p, common, pid_of=pid_of))
    # box and ring holes
    stage("holes")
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
    stage("tooth_surface")
    if SAMPLES.is_file():
        smp = json.loads(SAMPLES.read_text(encoding="utf-8"))
        ts = {}
        for member, m in (smp.get("members") or {}).items():
            got = shapes.get(m.get("instance"))
            if got is None:
                ts[member] = {"n": 0, "max_dist": None, "error": f"instance {m.get('instance')} not built"}
                continue
            stage("tooth_surface", member=member, points=len(m["points"]))
            vx = [__import__("Part").Vertex(V(*pt)) for pt in m["points"]]
            if TOOTH_SURFACE_FULL:
                d = [got[1].distToShape(v)[0] for v in vx]
            else:
                t = tree(m.get("instance"), got[1])   # P4e: leaf distance with the grow rule, full call otherwise
                d = [t.dist(v, 2.0) for v in vx]
            ts[member] = {"n": len(d), "max_dist": max(d) if d else None}
        data["tooth_surface"] = ts
    # mesh relations (z_F)
    stage("mesh_relations")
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
                    stage("gear_pair", a=ins["id"], b=other)
                    v, d, box = mesh_pair(a, b, 3.0)   # P4f: distance first, common only at contact
                    data["gear_pairs"].append({"a": ins["id"], "b": other, "common": v, "clip_box": box, "least_flank": d})
    data["psru"] = {}
    for st in ("in", "out"):
        pl = [list(sh.CenterOfMass)[:2] for k, (pid, sh) in shapes.items() if pid == f"te_planet_{st}"]
        ring = [axis_xy(sh) for k, (pid, sh) in shapes.items() if pid == "te_psru_housing"]   # both ring gears in the housing (12.6.6a B1)
        sun = [axis_xy(shapes["te_sun_shaft"][1])] if "te_sun_shaft" in shapes else []   # geometric axis (P4c)
        data["psru"][st] = {"planet_centres": pl, "ring_axis": ring[0] if ring else None, "sun_axis": sun[0] if sun else None}
    balls = [sh for k, (pid, sh) in shapes.items() if pid == "te_race_ball"]
    fl = [sh for k, (pid, sh) in shapes.items() if pid == "te_drill_flange"]
    ib = [sh for k, (pid, sh) in shapes.items() if pid == "te_iris_bevel"]
    stage("race", balls=len(balls))
    tf = tree("te_drill_flange", fl[0]) if fl else None   # P4e: leaf distance with the grow rule, full call otherwise
    ti = tree("te_iris_bevel", ib[0]) if ib else None
    data["race"] = {"centres": [list(b.CenterOfMass) for b in balls],
                    "to_flank": [[tf.dist(b) if tf else None, ti.dist(b) if ti else None] for b in balls]}
    data["stack"] = {pid: [sh.BoundBox.ZMin, sh.BoundBox.ZMax] for k, (pid, sh) in shapes.items()
                     if pid in ("te_backcap", "te_psru_housing")}   # 12.6.6a: one-piece cap, housing seated on its floor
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
    stage("assembly")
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
                        r["bbox"][n] = link_bbox(Part.getShape(o))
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
