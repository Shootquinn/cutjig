"""Step 12.6 shape controls for tests/test_topend.py. Run under freecadcmd from the repo root:
    TOPEND_CTRL_OUT=<tmp>/topend_controls.json freecadcmd tests/probes/make_topend_controls.py
Builds planted shapes in memory (nothing saved but the result JSON) and measures them with the probe functions the real run uses
(probe_topend.internal_sweep, probe_topend_clash.pair_rec, .between with Sean's sweep, .access_at). Sentinel TOPEND_CONTROLS_OK.
  b8_overlap       two te solids 5 mm into each other (20 x 20 x 20 boxes): TE-B8 fires
  b8_line          two boxes face to face (line-to-line fit): common <= 0.01
  k2_ring_plant    DN 63 (r) plant: a te solid 5 mm into a drill_ring stand-in plate, 32.94 x 33.00 x 5 = 5,435 mm3, both riding the ring (relative-fixed pair)
  k2_fixed_plant   the same plant against a fixed Sean stand-in
  k2_zero          the same te solid 20 clear of the plate: common 0
  k2_gap_9_9       a fixed box 9.9 from a te solid
  k2_ring_6_9      a ring-borne box 6.9 from a te solid (min_gap_moving basis 7.0 less 0.1)
  k3_on_path       a fixed box on the te solid's path at dz -250, clear at the five poses
  k3_9_from_path   a fixed box 9 beside the path at dz -250
  k3_clear         a fixed box 30 beside the path
  k5_zero          fastener axis with nothing within the arm: sector 360, head clear 1e9
  k5_planted_20    a solid planted 20 from the head axis
  k5_sector_50     a wall ring r 60 to 70 around the axis leaving a 50 deg opening
  m3_flank_0_2     a 10 mm cube 0.2 above a 400 x 400 plate: flank_gap 0.2 (clipped)
  m3_flank_5       the cube 5 above the plate: flank_gap 5 (clip empty, full call)
  m4_sun_pocket    axis_xy of a z-axis sun (journal r 7.4, body r 26) with an off-axis pocket at theta 180: [0, 0]
  m4_sun_shift     the same sun translated 0.05 in x: [0.05, 0]
  m4_sun_pocket_com  its centre of mass xy (the old read)
  p4d_push         planet stand-in (r 20, 24 teeth) pushed 0.2 radially into a ring stand-in (inner r 60): clipped and full common, clip box
  p4d_clear        the same planet 0.2 short of the ring: clipped common 0
  p4d_sweep        internal_sweep of the pushed pair with the planet as a gear id
  p4e_tree         GearTree (LEAF 20) on 24T and 96T stand-ins against the full calls: common for a ball 0.2 into a tooth, 0.2 clear and
                   straddling the first split plane; dist for a point on a tooth face, 0.05 outside, 0.05 inside, a ball 3 clear and 10 clear
                   (fallback); flank_gap with a nonempty clip and the true nearest point outside it"""
import json
import math
import os
import pathlib
import sys
import time
import traceback

os.environ["TOPEND_NO_MAIN"] = "1"
ROOT = pathlib.Path(os.getcwd())
OUT = pathlib.Path(os.environ.get("TOPEND_CTRL_OUT") or ROOT / "results" / "probes" / "_topend_ctrl" / "topend_controls.json")
sys.path.insert(0, str(ROOT / "tests" / "probes"))

import FreeCAD as App  # noqa: E402
import Part  # noqa: E402
import probe_topend as PT  # noqa: E402
import probe_topend_clash as PC  # noqa: E402

V = App.Vector
POSE_DZ = {"load": 125.0, "start": 0.0, "capture_end": -500.0, "park": 130.16, "top_stop": 135.16}


def box(x, y, z, dx, dy, dz):
    return Part.makeBox(dx, dy, dz, V(x, y, z))


def poses_min(static, moving):
    return min(PC.pair_rec(static, PC.moved(moving, dz))["least"] for dz in POSE_DZ.values())


def stand_in_gear(r, n, h=20.0):
    g = Part.makeCylinder(r - 2.0, h, V(0, 0, 0))
    teeth = []
    for k in range(n):
        t = Part.makeBox(5.0, 2.0, h, V(r - 3.0, -1.0, 0))   # 1 into the core: one solid
        t.rotate(V(0, 0, 0), V(0, 0, 1), 360.0 * k / n)
        teeth.append(t)
    sh = g.multiFuse(teeth).removeSplitter()
    assert len(sh.Solids) == 1, f"stand-in gear {n}T: {len(sh.Solids)} solids"
    return sh.Solids[0]


def p4g_fits():
    """P4g declared fits by geometry: D12 shaft in a D12 bore (line-to-line), the shaft pushed 0.2 past line-to-line, a 0.13 declared gap;
    a ring seated under a shoulder face and the same ring 0.2 into it."""
    class C:
        @staticmethod
        def get(p, k):
            return p[k]
    p = {"s": 12.0, "b": 12.0, "z": 10.0}
    block = box(-20, -20, 0, 40, 40, 20).cut(Part.makeCylinder(6.0, 20.0, V(0, 0, 0)))
    block_13 = box(-20, -20, 0, 40, 40, 20).cut(Part.makeCylinder(6.13, 20.0, V(0, 0, 0)))
    shapes = {"shaft": Part.makeCylinder(6.0, 40.0, V(0, 0, -10)), "shaft_push": Part.makeCylinder(6.2, 40.0, V(0, 0, -10)),
              "bore": block, "bore_13": block_13,
              "upper": box(-20, -20, 10, 40, 40, 5), "lower": box(-10, -10, 0, 20, 20, 10), "lower_push": box(-10, -10, 0, 20, 20, 10.2)}
    cyl = lambda s, b, w: PT.fit_check({"kind": "cyl", "shaft": s, "bore": b, "shaft_key": "s", "bore_key": "b", "want": w, "tol": 0.005}, shapes, p, C)   # noqa: E731
    face = lambda lo: PT.fit_check({"kind": "face", "upper": "upper", "lower": lo, "z_key": "z", "want": 0.0, "tol": 0.005}, shapes, p, C)   # noqa: E731
    clip = lambda a, b, w: PT.fit_check({"kind": "clip", "a": a, "b": b, "want": w, "tol": 0.005}, shapes, p, C)   # noqa: E731
    return {"clip_seat": clip("upper", "lower", 0.0), "clip_push": clip("upper", "lower_push", 0.0),
            "line": cyl("shaft", "bore", 0.0), "push": cyl("shaft_push", "bore", 0.0), "gap_13": cyl("shaft", "bore_13", 0.13),
            "gap_13_as_line": cyl("shaft", "bore_13", 0.0), "seat": face("lower"), "seat_push": face("lower_push")}


def p4e_tree():
    """P4e precondition: GearTree common and dist against the full-shape calls (amendment 12.6.4 P4e)."""
    t0 = time.time()
    res = {"common": {}, "dist": {}}
    for name, r, n in (("g24", 20.0, 24), ("g96", 80.0, 96)):
        g = stand_in_gear(r, n)
        tr = PT.GearTree(g, leaf=20.0)
        tip = r + 2.0                                     # tooth 0 face at x = tip, y -1..1
        balls = {"push_0_2": Part.makeSphere(3.0, V(tip + 3.0 - 0.2, 0, 10)), "clear_0_2": Part.makeSphere(3.0, V(tip + 3.2, 0, 10)),
                 "straddle": Part.makeSphere(3.0, V(PT.SPLIT_OFF, r - 2.0, 10))}
        for k, b in balls.items():
            res["common"][f"{name}_{k}"] = [tr.common(b), b.common(g).Volume]
        pts = {"on_face": (tip, 0.0, 10.0), "out_0_05": (tip + 0.05, 0.5, 10.0), "in_0_05": (tip - 0.05, 0.0, 10.0)}
        for k, pt in pts.items():
            v = Part.Vertex(V(*pt))
            res["dist"][f"{name}_{k}"] = [tr.dist(v, 2.0), v.distToShape(g)[0]]
        for k, gap in (("ball_3", 3.0), ("ball_10", 10.0)):
            b = Part.makeSphere(3.0, V(tip + 3.0 + gap, 0, 10))
            res["dist"][f"{name}_{k}"] = [tr.dist(b, 5.0), b.distToShape(g)[0]]
        res[f"{name}_leaves"] = len(tr.leaves)
    g = stand_in_gear(20.0, 24)
    tr = PT.GearTree(g, leaf=20.0)
    push = box(22.0 - 0.2, -0.9, 2.0, 4.0, 1.8, 16.0)          # tooth stand-in pushed 0.2 into tooth 0 face (x 22)
    gap = box(22.0 + 0.13, -0.9, 2.0, 4.0, 1.8, 16.0)          # 0.13 flank gap
    res["p4f"] = {"tree_push": PT.tree_pair(tr, push), "tree_gap": PT.tree_pair(tr, gap),
                  "tree_push_inproc": PT.tree_pair(tr, push, guard=False), "tree_gap_inproc": PT.tree_pair(tr, gap, guard=False),
                  "mesh_push": PT.mesh_pair(push, g)[:2], "mesh_gap": PT.mesh_pair(gap, g)[:2], "full_push": push.common(g).Volume,
                  "guard_push": PT.guarded_common(push, g, 120), "guard_timeout": PT.guarded_common(push, g, 0.01)}
    small = box(0, 0, 0, 10, 10, 10)
    big = box(12.5, 12.5, 12.5, 1.5, 1.5, 1.5).fuse(box(13.5, 0, 0, 6.5, 10, 10))   # corner block in the clip at 4.33; side block outside it at 3.5
    res["flank_far"] = [PT.flank_gap(small, big, 3.0), small.distToShape(big)[0]]
    res["s"] = time.time() - t0
    return res


def s6_env_thin():
    """R-S6-1. revolved_envelope on a 1 mm thrust washer whose face-near slices come back empty (te_thrust_washer_in_hi_c, cache), its sibling in_hi_b,
    a synthetic 1 mm washer, and an empty shape (must raise a named ValueError)."""
    res = {}
    def env(sh, name):
        try:
            return {"volume": PC.revolved_envelope_about(sh, PC.Z_AXIS, name=name).Volume}
        except TypeError:                                    # pre-amendment signature: no name
            try:
                return {"volume": PC.revolved_envelope_about(sh, PC.Z_AXIS).Volume}
            except Exception as ex:
                return {"error": type(ex).__name__ + ": " + str(ex)}
        except Exception as ex:
            return {"error": type(ex).__name__ + ": " + str(ex)}
    fc = ROOT / "parts_cache" / "topend" / "te_thrust_washer.FCStd"
    shp = PC.fcstd_shapes(fc) if fc.is_file() else {}
    for iid in ("te_thrust_washer_in_hi_c", "te_thrust_washer_in_hi_b"):
        res[iid] = env(shp[iid], iid) if iid in shp else {"error": "absent from cache"}
    w = Part.makeCylinder(70.0, 1.0, V(0, 0, -27.2)).cut(Part.makeCylinder(50.0, 1.0, V(0, 0, -27.2)))
    res["synthetic_1mm"] = env(w, "syn_washer")
    res["synthetic_1mm_exact"] = math.pi * (70.0 ** 2 - 50.0 ** 2) * 1.0
    res["empty"] = env(Part.Shape(), "empty_shape")
    return res


def s6_link_bbox():
    """R-S6-2. Link bbox as probe_topend records it (link_bbox when present, else the old bbox) on a NURBS sphere, against the record bbox the builders write
    (optimalBoundingBox(True, False)); the same sphere moved 0.05 in x."""
    sph = Part.makeSphere(40.0).toNurbs()
    ob = sph.optimalBoundingBox(True, False)
    rec = [ob.XMin, ob.YMin, ob.ZMin, ob.XMax, ob.YMax, ob.ZMax]
    f = getattr(PT, "link_bbox", PT.bbox)
    mv = sph.copy()
    mv.translate(V(0.05, 0, 0))
    return {"record": rec, "loose": PT.bbox(sph), "link": f(sph), "link_moved": f(mv), "fn": f.__name__}


def s6_swept_bound(ns):
    """R-S6-7. between() with the G_MIN floor: the swept-solid lower bound skips sampling on a clear pair; a pair under the floor is sampled as before."""
    mov = box(0, 0, 0, 20, 20, 10)
    res = {}
    for tag, st in (("clear_30", box(50.0, 0, -250.0, 20, 20, 5)), ("side_9", box(29.0, 0, -250.0, 20, 20, 5)), ("on_path", box(0, 0, -250.0, 20, 20, 5))):
        try:
            res[tag] = {"floor": PC.between(ns, st, mov, -500.0, 135.16, floor=ns["G_MIN"]), "old": PC.between(ns, st, mov, -500.0, 135.16)}
        except Exception as ex:
            res[tag] = {"error": type(ex).__name__ + ": " + str(ex)}
    return res


def main():
    t0 = time.time()
    out = {"sentinel": "TOPEND_CONTROLS_OK", "run_started_epoch": t0}
    a = box(0, 0, 0, 20, 20, 20)
    out["b8_overlap"] = PT.internal_sweep({"te_a": a, "te_b": box(15, 0, 0, 20, 20, 20)})
    out["b8_line"] = PT.internal_sweep({"te_a": a, "te_b": box(20, 0, 0, 20, 20, 20)})
    plate = box(-50, -50, 0, 100, 100, 12)
    te = box(0, 0, -28, 32.94, 33.0, 33.0)                         # top at z 5: 5 mm into the plate
    out["k2_ring_plant"] = PC.pair_rec(PC.moved(te, -250.0), PC.moved(plate, -250.0))   # both ride the ring: same dz
    out["k2_fixed_plant"] = PC.pair_rec(te, plate)
    out["k2_zero"] = PC.pair_rec(PC.moved(te, -25.0), plate)
    out["k2_gap_9_9"] = PC.pair_rec(te, box(32.94 + 9.9, 0, -28, 10, 10, 10))
    out["k2_ring_6_9"] = PC.pair_rec(te, box(32.94 + 6.9, 0, -28, 10, 10, 10))
    ns = PC.sean_sweep_ns()
    mov = box(0, 0, 0, 20, 20, 10)
    on_path = box(0, 0, -250.0, 20, 20, 5)                       # met at dz -250 only (poses: 125, 0, -500, 130.16, 135.16)
    out["k3_on_path"] = PC.between(ns, on_path, mov, -500.0, 135.16)
    out["k3_on_path"]["poses_min"] = poses_min(on_path, mov)
    side9 = box(29.0, 0, -250.0, 20, 20, 5)
    out["k3_9_from_path"] = PC.between(ns, side9, mov, -500.0, 135.16)
    out["k3_9_from_path"]["poses_min"] = poses_min(side9, mov)
    out["k3_clear"] = PC.between(ns, box(50.0, 0, -250.0, 20, 20, 5), mov, -500.0, 135.16)
    out["g_min"] = ns["G_MIN"]
    zh, band, arm = 0.0, 8.0, 150.0
    out["k5_zero"] = PC.access_at((0.0, 0.0), zh, [], arm, band, step=5.0)
    out["k5_planted_20"] = PC.access_at((0.0, 0.0), zh, [box(20.0, -5, -band, 10, 10, band)], arm, band, step=5.0)
    wall = Part.makeCylinder(70, band, V(0, 0, -band)).cut(Part.makeCylinder(60, band, V(0, 0, -band)))
    h = 100 * math.tan(math.radians(25.0))                       # 50 deg wedge about +x
    gap = Part.Face(Part.makePolygon([V(0, 0, -band), V(100, -h, -band), V(100, h, -band), V(0, 0, -band)])).extrude(V(0, 0, band))
    out["k5_sector_50"] = PC.access_at((0.0, 0.0), zh, [wall.cut(gap)], arm, band, step=1.0)
    plate = box(-200, -200, -5, 400, 400, 5)
    out["m3_flank_0_2"] = PT.flank_gap(box(0, 0, 0.2, 10, 10, 10), plate)
    out["m3_flank_5"] = PT.flank_gap(plate, box(0, 0, 5.0, 10, 10, 10))
    sun = Part.makeCylinder(26.0, 40.0, V(0, 0, -60)).fuse(Part.makeCylinder(7.4, 30.0, V(0, 0, -20))).cut(box(-27.0, -6.0, -50.0, 31.7, 12.0, 5.2))
    sun = sun.removeSplitter().Solids[0]
    out["m4_sun_pocket"] = PT.axis_xy(sun)
    out["m4_sun_pocket_com"] = [sun.CenterOfMass.x, sun.CenterOfMass.y]
    sh = sun.copy()
    sh.translate(V(0.05, 0, 0))
    out["m4_sun_shift"] = PT.axis_xy(sh)
    def planet(cx):
        g = Part.makeCylinder(18.0, 20.0, V(cx, 0, 0))
        for k in range(24):
            t = Part.makeBox(4.0, 2.0, 20.0, V(16.0, -1.0, 0))
            t.rotate(V(0, 0, 0), V(0, 0, 1), 15.0 * k)
            t.translate(V(cx, 0, 0))
            g = g.fuse(t)
        return g.removeSplitter().Solids[0]
    ring = Part.makeCylinder(80.0, 20.0, V(0, 0, 0)).cut(Part.makeCylinder(60.0, 20.0, V(0, 0, 0)))
    push = planet(40.2)
    v, bx = PT.clip_common(push, ring, 3.0)
    out["p4d_push"] = {"clipped": v, "full": push.common(ring).Volume, "box": bx}
    out["p4d_clear"] = PT.clip_common(planet(39.8), ring, 3.0)[0]
    out["p4d_sweep"] = PT.internal_sweep({"te_planet_0": push, "te_ring_0": ring}, {"te_planet_0"})
    out["p4e_tree"] = p4e_tree()
    out["p4g_fits"] = p4g_fits()
    out["s6_env_thin"] = s6_env_thin()
    out["s6_link_bbox"] = s6_link_bbox()
    out["s6_swept_bound"] = s6_swept_bound(PC.sean_sweep_ns())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("TOPEND_CONTROLS_OK %.1f s" % (time.time() - t0), flush=True)


try:
    main()
except BaseException:
    traceback.print_exc()
    print("TOPEND_CONTROLS_FAIL", flush=True)
