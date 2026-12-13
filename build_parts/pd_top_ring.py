"""Top tie ring on the tower tops (Quinn ruling 22, 2026-12-11), printed PLA, as PartDesign Bodies. Six segments, two designs:
  top_ring_tower_a/b/c  (tower pieces, one per tower at azimuth 150 / 30 / 270): plate 12 on the stop face, U cup down round the tower head, outer skirt,
                         bump box, 6 triangular gussets, hold-down on the two existing M8 tie-down rods (s 326, t +-15), lap ends at tower azimuth +-30.
  top_ring_bridge_90/210/330 (bridge pieces, one per top-end lobe): plate 12 stacked on the tower-piece ends (full-thickness stacked lap, 2 x M6 per joint),
                         bulged outboard round the lobe motor keep-out (te_motor_envelope n23 plan + 10), outer skirt, gussets.
Frames: Body.Placement = azimuth of the piece centre (tower or lobe); Body x = radial (s), y = tangential (t), z = z_S.
Feature tree per Body: Plate (Pad, frozen plan profile via from_face), [Cup (Pad, U outline)], Skirt (Pad, band profile), [BumpBox (Pocket), BoxFloor],
FilletJoinA, PlateBreak, Gusset<i> (Pad, vertical sketches), FilletJoinB<i>, Holes (Hole), [NutPockets (Pocket, hex)], BedChamfer, FilletBreak<i>.
Fillets (Designer Wave 2 TR-1 / TR-2, 12.6.7 TR-4 to TR-7): BoxFloor (r 5 on the bump box floor loop, tower), FilletJoinA (one r 5 PartDesign::Fillet on
every plate / cup / skirt junction in the plate underside plane, before the gussets), PlateBreak (r 1 on the free plate underside outline; OCCT carries it
along the whole tangent chain, so it runs after FilletJoinA), Gusset<i> (nose 10), FilletJoinB<i> (r 5 per gusset, r 3 retry logged), BedChamfer (0.6 x 45
on the plate top outline, the bed face), FilletBreak<i> (r 1 per face loop on the free convex edges, 0.8 x 45 chamfer fallback; edges under 3.0 and faces
under 2.5 wide skipped). Tower: 6 gussets (TR-4 removed the cup outer pair). Bridge gussets 2 and 4 start at the skirt's concave round centre (TR-6).
Edge lists are chosen at build time on a scratch Body and replayed on every instance.
Outputs: parts_cache/step8/top_ring_tower.FCStd, top_ring_bridge.FCStd (+ .json); output/step8/top_ring_tower.step, top_ring_bridge.step.
Run: freecadcmd build_parts/pd_top_ring.py from the repo root. Sentinel STEP8_PD_OK per part, then TOP_RING_BUILD_OK."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b1a as ext  # noqa: E402
import step8pd_ext_b5b as ext5  # noqa: E402
import step8lib as L  # noqa: E402

# ---------------------------------------------------------------- constants (params.yaml has one writer; these are this script's keys)
R_IN = 293.0            # DECLARED: inner edge; guide cap corner (s 281, t 30) is at r 282.6 -> 10.4 clearance; keeps the r 290 opening
R_OUT = 350.0           # DECLARED: outer edge of the ring arcs
PLATE_T = 12.0          # DECLARED: plate thickness, both designs
SKIRT_W, SKIRT_D = 6.0, 30.0     # DECLARED: outer skirt wall and depth below the plate underside
GUSSET_T = 5.0          # DECLARED: gusset thickness
CUP_GAP, CUP_D = 0.4, 40.0       # DECLARED: cup clearance to the 60 x 60 tower head per side, cup depth below the stop face
CUP_S0 = 295.0          # DECLARED: inboard end of the cup side walls (plate inner edge r 293 at t 36.4 is s 290.7)
BUMP = (320.0, 382.0, 42.4)      # DECLARED (12.6.7 TR-4, half width was 44): tower-piece plate bump outboard of the cup: s from, s to, half width t = cup outer 36.4 + SKIRT_W   # PARAMS-PENDING te_top_ring.bump
JOINT_DEG = 30.0        # DECLARED: joints at tower azimuth +-30 (lobe azimuth -+30)
LAP_LEN = 40.0          # DECLARED: stacked-lap length along the mid arc
LAP_BOLT_R = (303.0, 330.0)      # DECLARED: two M6 x 30 per joint at these radii on the joint line
M6_HOLE, M6_NUT_AF, M6_NUT_D = 6.6, 10.2, 5.5     # DECLARED: M6 clearance, captive ISO 4032 nut pocket (across flats, depth) in the tower piece underside
ROD_HOLE = 9.0          # DECLARED: = tower.rod[1], the M8 tie-down rod bore
MOTOR_HALF_W, MOTOR_V_MAX = 28.6, 347.83   # MEASURED: te_motor_envelope n23 plan, lobe frame (|u| 28.6, radial to 347.83; parts_cache/topend/te_motor_envelope.json)
G_MIN = 10.0            # DECLARED: Sean's g_min
BULGE_W = 45.0          # DECLARED: bridge band width round the keep-out
FIL_JOIN, FIL_BREAK = 5.0, 1.0   # DECLARED (Quinn's saddle): junction fillets, edge breaks
GUSSET_NOSE = 10.0      # DECLARED (Designer Wave 2 TR-1, was 6): gusset tip nose height, room for the r 5 blend to end on   # PARAMS-PENDING te_top_ring.gusset_nose
BED_CHAMFER = 0.6       # DECLARED (TR-2): 0.6 x 45 on the plate top (bed face) outline   # PARAMS-PENDING te_top_ring.bed_chamfer
BREAK_MIN_LEN, BREAK_MIN_FACE = 3.0, 2.5   # DECLARED (TR-2): r 1 skips edges under 3.0 long and edges of faces under 2.5 wide   # PARAMS-PENDING te_top_ring.break_skip
BOX = (376.0, 8.0, 5.0)           # DECLARED (12.6.7 TR-4): bump box pocket under the tower plate: end-wall inner face s, plan corner r, floor fillet r   # PARAMS-PENDING te_top_ring.box
CUP_SKIRT_ROUND = 5.0             # DECLARED (12.6.7 TR-5): plan round where the skirt r 344 face meets the cup side outer face   # PARAMS-PENDING te_top_ring.cup_skirt_round
SKIRT_CUP_S0 = 300.0              # DECLARED (12.6.7 TR-5): inboard end of the cup rectangle in the skirt plan (inside the cup arms, which start at CUP_S0)   # PARAMS-PENDING te_top_ring.skirt_cup_s0
PLATE_BREAK = 1.0                 # DECLARED (12.6.7 TR-7): r 1 on the free plate underside outline   # PARAMS-PENDING te_top_ring.plate_break
BREAK_CHAMFER = 0.8               # DECLARED (12.6.7 TR-7): 0.8 x 45 chamfer where an r 1 break is refused   # PARAMS-PENDING te_top_ring.break_chamfer_fallback
BRIDGE_GUSSET_REACH = 40.0        # DECLARED (12.6.7 TR-6): bridge gussets 2 and 4 start at the centre of the Oi concave round, aim through its midpoint, wall leg at the round radius, tip this far inward (less 6 to the plate edge)   # PARAMS-PENDING te_top_ring.bridge_gusset_round_aim
CUP_END_CHAMFER = (0.4, 0.8)      # DECLARED (12.6.7 TR-7): cup arm-end outer corner plan chamfer, along s x along t (inner corners BREAK_CHAMFER x 45)   # PARAMS-PENDING te_top_ring.cup_end_chamfer
BRIDGE_TIP_EDGE = 8.0             # DECLARED (12.6.7, was 6): bridge gusset tip to the plate inner edge where the edge limits the tip (gussets 3, 6, 7): room for the r 5 nose blend inside the r 1 PlateBreak   # PARAMS-PENDING te_top_ring.bridge_tip_edge
BED = 360.0             # DECLARED: Prusa XL bed and height

LOBES = (90.0, 210.0, 330.0)
TOWER_FEATS = ["Plate", "Cup", "Skirt", "BumpBox", "BoxFloor", "FilletJoinA", "PlateBreak"] + [f"Gusset{i}" for i in range(1, 7)] + ["GussetBreak", "FilletJoinB", "RodHoles", "LapHoles", "NutPockets", "BedChamfer", "FilletBreak"]   # declared order; save() takes the built list
BRIDGE_FEATS = ["Plate", "Skirt", "FilletJoinA", "PlateBreak"] + [f"Gusset{i}" for i in range(1, 8)] + ["GussetBreak", "FilletJoinB", "LapHoles", "BedChamfer", "FilletBreak"]


# ---------------------------------------------------------------- 2D helpers (Part, z = 0, Body frame)
def V(x, y, z=0.0):
    return pd.V(x, y, z)


def one_face(sh):
    import Part
    sh = sh.removeSplitter()
    fs = sh.Faces
    if len(fs) != 1:
        raise RuntimeError(f"2D op gave {len(fs)} faces")
    return Part.Face(fs[0].OuterWire) if not fs[0].Wires[1:] else fs[0]


def disc(r, c=(0.0, 0.0)):
    import Part
    return Part.Face(Part.Wire(Part.makeCircle(r, V(*c))))


def poly(pts):
    import Part
    return Part.Face(Part.makePolygon([V(*p) for p in pts] + [V(*pts[0])]))


def wedge(phi0, phi1, rr=1000.0):
    n = max(2, int(abs(phi1 - phi0) / 10) + 1)
    pts = [(0.0, 0.0)] + [(rr * math.cos(math.radians(phi0 + (phi1 - phi0) * k / n)), rr * math.sin(math.radians(phi0 + (phi1 - phi0) * k / n))) for k in range(n + 1)]
    return poly(pts)


def off2(f, d):
    return one_face(f.makeOffset2D(d, 0, False, False, False))


def closing(f, r):
    return off2(off2(f, r), -r)


def opening(f, r):
    return off2(off2(f, -r), r)


def union2(a, b):
    """Plan union of two faces as one face (Face.fuse leaves the overlap as a second face here: the union is taken on 1 mm prisms, refined)."""
    sol = a.extrude(V(0, 0, 1)).fuse(b.extrude(V(0, 0, 1))).removeSplitter()
    fs = [f for f in sol.Faces if abs(f.BoundBox.ZMax) < 1e-7 and abs(f.BoundBox.ZMin) < 1e-7]
    if len(fs) != 1:
        raise RuntimeError(f"union2 gave {len(fs)} faces")
    return fs[0]


def ray_segments(face, c, ang, rmax=700.0):
    """[(d0, d1)] distances along the ray from c at ang (deg) inside face."""
    import Part
    e = Part.makeLine(V(*c), V(c[0] + rmax * math.cos(math.radians(ang)), c[1] + rmax * math.sin(math.radians(ang))))
    out = []
    for ed in face.common(e).Edges:
        a, b = ed.Vertexes[0].Point, ed.Vertexes[-1].Point
        da, db = math.hypot(a.x - c[0], a.y - c[1]), math.hypot(b.x - c[0], b.y - c[1])
        out.append((min(da, db), max(da, db)))
    return sorted(out)


# ---------------------------------------------------------------- plan geometry
def half_lap_deg():
    return math.degrees(LAP_LEN / 2.0 / ((R_IN + R_OUT) / 2.0))


def tower_plan():
    hl = JOINT_DEG + half_lap_deg()
    band = one_face(disc(R_OUT).cut(disc(R_IN)).common(wedge(-hl, hl)))
    s0, s1, tb = BUMP
    bump = poly([(s0, -tb), (s1, -tb), (s1, tb), (s0, tb)])
    P = opening(closing(one_face(band.fuse(bump)), 15.0), 6.0)
    P = one_face(P.common(wedge(-hl, hl)).cut(disc(R_IN)))
    return P, hl


def keepout(extra):
    base = poly([(150.0, -MOTOR_HALF_W), (MOTOR_V_MAX, -MOTOR_HALF_W), (MOTOR_V_MAX, MOTOR_HALF_W), (150.0, MOTOR_HALF_W)])
    return off2(base, extra)


def bridge_plan():
    hl = JOINT_DEG + half_lap_deg()
    k10, kb = keepout(G_MIN), keepout(G_MIN + BULGE_W)
    O = closing(one_face(disc(R_OUT).fuse(kb)), 25.0)                       # outer region (full turn): ring plus bulge, concave corners r 25
    P = one_face(O.common(wedge(-hl, hl)).cut(disc(R_IN)).cut(k10))
    P = opening(P, 4.0)
    P = one_face(P.common(wedge(-hl, hl)))
    return P, O, hl, k10


# ---------------------------------------------------------------- PartDesign construction
def gusset(pb, b, name, c, ang, d0, d1, z_under, h, nose=GUSSET_NOSE):
    """Triangular gusset hanging under a plate: vertical plane through c at ang; d along the plane from c. Tall leg (h) at d1 on the wall, tip at d0
    on the plate underside with a short nose; 0.5 into the plate and 1.0 into the wall so the pad fuses."""
    sk = pb.sketch(b, name + "Profile", "XZ", ext.off_vertical(b, "XZ", c[0], c[1], v=0.0, n=-GUSSET_T / 2.0, az=ang))
    pts = [(d0, z_under + 0.5), (d1 + 1.0, z_under + 0.5), (d1 + 1.0, z_under - h), (d0, z_under - nose)] if d1 > d0 else \
          [(d1 - 1.0, z_under + 0.5), (d0, z_under + 0.5), (d0, z_under - nose), (d1 - 1.0, z_under - h)]
    pb.poly(sk, pts, "g", ("d", "z"))
    return pb.pad(b, sk, GUSSET_T, name)


def hexagon(cx, cy, af):
    r = af / math.sqrt(3.0)
    return [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]


def is_concave(shape, e):
    import Part  # noqa: F401
    fs = []
    for f in shape.ancestorsOfType(e, __import__("Part").Face):
        if not any(f.isSame(g) for g in fs):
            fs.append(f)
    if len(fs) != 2:
        return None
    m = e.valueAt(0.5 * (e.FirstParameter + e.LastParameter))
    n = []
    for f in fs:
        u, v = f.Surface.parameter(m)
        nn = f.normalAt(u, v)
        n.append(nn)
    c = n[0].dot(n[1])
    if c > math.cos(math.radians(8.0)):
        return "tangent"
    eps = 0.05
    q = m + n[0] * eps - n[1] * eps
    return "concave" if shape.isInside(q, 1e-5, False) else "convex"


def fillet_ok(shape, r, edges):
    try:
        s = shape.makeFillet(r, edges)
        return s.isValid() and len(s.Solids) == 1
    except Exception:  # noqa: BLE001
        return False


T0 = [None]


def stage(msg):
    import time
    if T0[0] is None:
        T0[0] = time.time()
    print(f"TOP_RING_STAGE {time.time() - T0[0]:7.1f}s {msg}", flush=True)


def shape_try(shape, kind, r, edges, tag):
    import time
    t = time.time()
    try:
        s = shape.makeFillet(r, edges) if kind == "fillet" else shape.makeChamfer(r, edges)
        ok = s.isValid() and len(s.Solids) == 1
    except Exception:  # noqa: BLE001
        ok = False
    stage(f"  {kind} {r:g} {tag}: {len(edges)} edges {'ok' if ok else 'FAIL'} {time.time() - t:.1f}s")
    return ok


def local_groups(shape, idx, size):
    """Chunks of edge indices ordered by the azimuth, then height, of the edge midpoint: each chunk is one small local edge set."""
    def key(i):
        c = shape.Edges[i].BoundBox.Center
        return (round(math.degrees(math.atan2(c.y, c.x)) / 4.0), c.z)
    o = sorted(idx, key=key)
    return [o[k:k + size] for k in range(0, len(o), size)]


EDGE_CACHE = {}
AZS = {"tower": (150.0, 30.0, 270.0), "bridge": (90.0, 210.0, 330.0)}


def ekey(e):
    c = e.BoundBox.Center
    return (round(c.x, 2), round(c.y, 2), round(c.z, 2), round(e.Length, 2))


def emid(e):
    return e.valueAt(0.5 * (e.FirstParameter + e.LastParameter))


def make_op(pb, b, base, label, kind, r, names, check):
    f = b.newObject("PartDesign::Fillet" if kind == "fillet" else "PartDesign::Chamfer", label)
    f.Base = (base, names)
    if kind == "fillet":
        f.Radius = r
    else:
        f.Size = r
    f.Refine = False
    try:
        pb._done(f)
        if check:                                                # search pass only (save() checks every Body): valid at every instance azimuth, BOP clean
            for az in AZS[check]:
                c = f.Shape.copy()
                c.Placement = pd._App().Placement()
                c.transformShape(pd.azimuth(az).toMatrix())
                c2 = f.Shape.copy()
                c2.Placement = pd.azimuth(az)
                if not c.isValid() or not c2.isValid() or len(c.Solids) != 1:
                    raise RuntimeError(f"result not a valid single solid at azimuth {az}")
            try:
                f.Shape.copy().check(True)
            except Exception as ex:  # noqa: BLE001
                raise RuntimeError("BOP check: " + str(ex).replace(chr(10), " | ")[:160])
    except RuntimeError as ex:
        b.removeObject(f)
        pb.doc.removeObject(f.Name)
        b.Tip = base
        pb.doc.recompute()
        if not check:
            raise
        stage(f"{label}: PartDesign {kind} refused ({ex})")
        return None
    return f


def chain(pb, b, base, key, label, planner, max_stages=200):
    """A chain of PartDesign Fillet / Chamfer features <label>1, 2, ... The planner gets (current shape, failed edge keys, stage) and returns None (done)
    or (tag, consumed edge indices, [(kind, size, edge indices), ...] alternatives tried in order). The first alternative OCCT builds and PartDesign
    keeps becomes one feature; if none does, the consumed edges are logged and left sharp. The edge-name lists are cached per design and replayed on
    the other instances (same Body-frame geometry). Returns (last feature, edges done, log)."""
    seq = EDGE_CACHE.get(key)
    log = list(EDGE_CACHE.get(key + "#log", []))
    if seq is not None:
        for k, (kind, r, names) in enumerate(seq):
            base = make_op(pb, b, base, f"{label}{k + 1}", kind, r, names, None)
            stage(f"{label}{k + 1}: {kind} {r:g}, {len(names)} edges (cache)")
        return base, sum(len(s[2]) for s in seq), log
    seq, failed, n = [], set(), 0
    design = key.split("/")[0]
    for st in range(max_stages):
        sh = base.Shape.copy()
        sh.Placement = pd._App().Placement()
        plan = planner(sh, failed, st)
        if plan is None:
            break
        tag, consumed, alts = plan
        done = None
        for kind, r, idx in alts:
            if not idx or not shape_try(sh, kind, r, [sh.Edges[i] for i in idx], f"{label}{len(seq) + 1} {tag}"):
                continue
            names = [f"Edge{i + 1}" for i in idx]
            f = make_op(pb, b, base, f"{label}{len(seq) + 1}", kind, r, names, design)
            if f is not None:
                done = (kind, r, names, idx)
                base = f
                break
        if done is None:
            failed |= {ekey(sh.Edges[i]) for i in consumed}
            log.append(f"{tag}: {len(consumed)} edges left sharp" if consumed else f"{tag}: refused as one feature, split into local groups")
            stage(f"{label} {tag}: every alternative refused, {len(consumed)} edges left sharp")
            continue
        seq.append(done[:3])
        n += len(done[3])
        if len(done[3]) < len(consumed) and tag.startswith("gusset"):
            log.append(f"{tag}: {done[0]} {done[1]:g} on {len(done[3])} of {len(consumed)} edges")
        elif done[0] == "fillet" and done[1] not in (FIL_JOIN, FIL_BREAK):
            log.append(f"{tag}: retried at r {done[1]:g}")
        elif done[0] == "chamfer" and label == "FilletBreak":
            log.append(f"{tag}: r {FIL_BREAK:g} refused, chamfer {done[1]:g} x 45 on {len(done[3])} edges")
        stage(f"{label}{len(seq)} {tag}: {done[0]} {done[1]:g}, {len(done[3])} edges")
    EDGE_CACHE[key] = seq
    EDGE_CACHE[key + "#log"] = log
    stage(f"{label}: {n} edges in {len(seq)} features; {len(log)} log lines")
    return base, n, log


def box_floor_planner(rect, z_under):
    """BoxFloor (TR-4): r 5 on the closed loop where the bump box walls meet the plate underside, one feature. rect = (s0, s1, half t)."""
    s0, s1, th = rect

    def plan(sh, failed, st):
        if st > 0:
            return None
        idx = [i for i, e in enumerate(sh.Edges) if abs(e.BoundBox.ZMin - z_under) < 1e-4 and abs(e.BoundBox.ZMax - z_under) < 1e-4
               and e.BoundBox.XMin >= s0 - 0.05 and e.BoundBox.XMax <= s1 + 0.05 and max(abs(e.BoundBox.YMin), abs(e.BoundBox.YMax)) <= th + 0.05
               and is_concave(sh, e) == "concave"]
        return ("box loop", idx, [("fillet", BOX[2], idx)])
    return plan


def plate_break_planner(z_under):
    """PlateBreak (TR-7): r 1 on the free plate underside outline (convex edges in the underside plane), one feature. OCCT carries an r 1 along the
    whole tangent chain, so it runs after FilletJoinA: where the outline meets a skirt end the chain turns onto the r 5 blend end and the skirt edge."""
    def plan(sh, failed, st):
        if st > 0:
            return None
        idx = [i for i, e in enumerate(sh.Edges) if abs(e.BoundBox.ZMin - z_under) < 1e-4 and abs(e.BoundBox.ZMax - z_under) < 1e-4
               and is_concave(sh, e) == "convex"]
        h = len(idx) // 2
        return ("underside outline", idx, [("fillet", PLATE_BREAK, idx), ("fillet", PLATE_BREAK, idx[:1]), ("fillet", PLATE_BREAK, idx[:h]), ("fillet", PLATE_BREAK, idx[h:])])
    return plan


def concave_planner(excl, z_under=None):
    """FilletJoin A: every concave junction edge (plate / cup / skirt, before any gusset) in ONE fillet; if OCCT refuses it, local groups of 8
    (r 5, then halves; refused groups logged and left sharp). z_under: only edges in the plate underside plane (12.6.7: skirt-foot steps excluded)."""
    def plan(sh, failed, st):
        cand = [i for i, e in enumerate(sh.Edges) if ekey(e) not in failed and is_concave(sh, e) == "concave" and not excl(e)
                and (z_under is None or (abs(e.BoundBox.ZMin - z_under) < 1e-4 and abs(e.BoundBox.ZMax - z_under) < 1e-4))]
        if not cand:
            return None
        if st == 0:
            return ("all junctions", [], [("fillet", FIL_JOIN, cand)])         # refused: nothing marked, the local groups follow
        g = local_groups(sh, cand, 8)[0]
        h = len(g) // 2
        # no r 3 retry here: r 3 blends at the bump channel walls pass on their own but leave BOPAlgo_InvalidCurveOnSurface after the gusset pads
        # fuse over them, and every later feature is then refused (MEASURED, 12.6.6a style run 2)
        return (f"group{st}", g, [("fillet", FIL_JOIN, g), ("fillet", FIL_JOIN, g[:h]), ("fillet", FIL_JOIN, g[h:])])
    return plan


def gusset_edges(sh, gd):
    """Concave edges on the two side faces of one gusset (side to plate, side to blend, side to wall) and the nose-to-plate edge."""
    c, ang, d0, d1, zu, h = gd
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    lo, hi = min(d0, d1) - 1.5, max(d0, d1) + 1.5
    sides, nose = [], []
    for i, e in enumerate(sh.Edges):
        m = emid(e)
        dd = (m.x - c[0]) * ux + (m.y - c[1]) * uy
        dn = -(m.x - c[0]) * uy + (m.y - c[1]) * ux
        if not (lo <= dd <= hi and zu - h - 0.5 <= m.z <= zu + 0.5):
            continue
        if abs(abs(dn) - GUSSET_T / 2.0) < 0.05 and e.Length > 0.5 and is_concave(sh, e) == "concave":
            sides.append(i)
        elif abs(dn) < GUSSET_T / 2.0 and abs(dd - d0) < 0.05 and abs(m.z - zu) < 0.05 and is_concave(sh, e) == "concave":
            nose.append(i)
    return sides, nose


def gusset_free_edges(sh, gd):
    """Free convex edges of the gusset nose face below the plate: the two nose verticals and the nose bottom (the hypotenuse side edges stay for
    FilletBreak: an r 1 there before FilletJoinB pushes the r 5 side-to-wall blends to r 3 or refusal, MEASURED 12.6.7 build 3)."""
    c, ang, d0, d1, zu, h = gd
    ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    lo, hi = min(d0, d1) - 1.5, max(d0, d1) + 1.5
    out = []
    for i, e in enumerate(sh.Edges):
        m = emid(e)
        dd = (m.x - c[0]) * ux + (m.y - c[1]) * uy
        dn = -(m.x - c[0]) * uy + (m.y - c[1]) * ux
        if abs(dd - d0) < 0.05 and abs(dn) <= GUSSET_T / 2.0 + 0.05 and zu - h - 0.5 <= m.z <= zu - 0.05 and e.Length > 0.5 and is_concave(sh, e) == "convex":
            out.append(i)
    return out


def gusset_break_planner(gl):
    """GussetBreak (12.6.7): r 1 on every gusset's nose face edges (verticals and bottom) right after the gusset pads, before FilletJoinB: the r 1
    tip verticals end on the plate underside, and FilletJoinB's r 5 then runs round the rounded tip in one tangent chain (after FilletJoinB the r 1 on
    the nose edges is refused against the r 5 nose blend, MEASURED 12.6.7 build 2).
    All gussets in one feature; if refused, one per gusset (r 1, then 0.8 x 45)."""
    def plan(sh, failed, st):
        if st == 0:
            idx = sorted({i for gd in gl for i in gusset_free_edges(sh, gd)})
            return ("all gussets", [], [("fillet", FIL_BREAK, idx)])
        k = st - 1
        while k < len(gl):
            idx = [i for i in gusset_free_edges(sh, gl[k]) if ekey(sh.Edges[i]) not in failed]
            if idx:
                return (f"gusset{k + 1}", idx, [("fillet", FIL_BREAK, idx), ("chamfer", BREAK_CHAMFER, idx)])
            k += 1
        return None
    return plan


def gusset_planner(gl):
    """FilletJoin B: one fillet per gusset, r 5 (sides + nose, then sides only), retried at r 3; a gusset that refuses both is logged."""
    def plan(sh, failed, st):
        if st >= len(gl):
            return None
        sides, nose = gusset_edges(sh, gl[st])
        alts = [("fillet", rr, ids) for rr in (FIL_JOIN, 3.0) for ids in (sides + nose, sides)]
        return (f"gusset{st + 1}", sides + nose, alts)
    return plan


def face_width(f):
    p = sum(e.Length for e in f.OuterWire.Edges)
    return 2.0 * f.Area / p if p > 0 else 0.0


def bed_chamfer_planner(z_top):
    """0.6 x 45 on the outer outline of the plate top face (the bed face in print)."""
    def plan(sh, failed, st):
        if st > 0:
            return None
        tops = [f for f in sh.Faces if f.Surface.__class__.__name__ == "Plane" and abs(f.BoundBox.ZMin - z_top) < 1e-3 and abs(f.BoundBox.ZMax - z_top) < 1e-3]
        top = max(tops, key=lambda f: f.Area)
        idx = [i for i, e in enumerate(sh.Edges) if any(e.isSame(w) for w in top.OuterWire.Edges)]
        return ("bed outline", idx, [("chamfer", BED_CHAMFER, idx)])
    return plan


def break_planner(excl, z_top):
    """FilletBreak: r 1 on the convex free edges, one fillet per face loop. Skipped: edges under 3.0 long, edges of faces under 2.5 wide, the bed
    chamfer and plate top (z above z_top - 0.7), and excl (hole and nut-pocket mouths, cup interior)."""
    def eligible(sh, e, narrow):
        return (e.Length >= BREAK_MIN_LEN and emid(e).z < z_top - 0.7 and not excl(e, convex=True)
                and not any(e.isSame(x) for x in narrow) and is_concave(sh, e) == "convex")

    def plan(sh, failed, st):
        narrow = [x for f in sh.Faces if face_width(f) < BREAK_MIN_FACE for x in f.Edges]
        cand = [i for i, e in enumerate(sh.Edges) if ekey(e) not in failed and eligible(sh, e, narrow)]
        if not cand:
            return None
        ce = [sh.Edges[i] for i in cand]
        best = None
        for f in sh.Faces:
            for w in f.Wires:
                g = [cand[j] for x in w.Edges for j, e in enumerate(ce) if e.isSame(x)]          # wire order: neighbours stay together
                if g and (best is None or len(g) > len(best)):
                    best = g
        n = len(best)
        big = [best] + ([best[:n // 2], best[n // 2:]] if n > 1 else [])
        q = [g for g in ([best[k * n // 4:(k + 1) * n // 4] for k in range(4)] if n > 3 else []) if g]
        # r 1 on the loop and its halves, then the 0.8 x 45 chamfer on the same (TR-7 fallback), then quarters (r 1, chamfer)
        alts = [("fillet", FIL_BREAK, g) for g in big] + [("chamfer", BREAK_CHAMFER, g) for g in big] + \
               [("fillet", FIL_BREAK, g) for g in q] + [("chamfer", BREAK_CHAMFER, g) for g in q]
        # every alternative refused: only the first quarter (or half) is left sharp; the rest of the loop is planned again
        consumed = q[0] if q else (big[1] if n > 1 else best)
        return (f"loop{st + 1}", consumed, alts)
    return plan


def sharp_count(sh, excl, z_top):
    """Edges left sharp at the end: concave junctions (not excl) and convex free edges (not excl, below the bed chamfer), the latter split into
    those the r 1 rule skips (short or on a narrow face) and the rest."""
    narrow = [x for f in sh.Faces if face_width(f) < BREAK_MIN_FACE for x in f.Edges]
    jn = cv = cv_skip = 0
    for e in sh.Edges:
        k = is_concave(sh, e)
        if k == "concave" and not excl(e):
            jn += 1
        elif k == "convex" and emid(e).z < z_top - 0.7 and not excl(e, convex=True):
            if e.Length < BREAK_MIN_LEN or any(e.isSame(x) for x in narrow):
                cv_skip += 1
            else:
                cv += 1
    return {"concave_sharp": jn, "convex_sharp": cv, "convex_skipped_by_rule": cv_skip}


def fillets_on():
    return os.environ.get("TOP_RING_NOFILLET") != "1"


def build_tower_body(pb, x, zt, az):
    b = pb.body(f"top_ring_tower_{x}", pd.azimuth(az))
    P, hl = tower_plan()
    sk = pb.sketch(b, "PlateProfile", "XY", pd.off(0, 0, zt))
    pb.from_face(sk, P, "Plan profile (lines and arcs, Block constraints): band r 293 to 350 over tower azimuth +-%.2f, bump outboard of the cup, r 15 / r 6 plan rounds." % hl)
    pb.pad(b, sk, PLATE_T, "Plate")
    tw = 30.0 + CUP_GAP
    two = tw + 6.0
    so = math.sqrt(R_OUT ** 2 - two ** 2)                      # cup outer face: its corner on r 350 so the skirt ends inside it
    si = 341.0 + CUP_GAP
    sk = pb.sketch(b, "CupOutline", "XY", pd.off(0, 0, zt - CUP_D))
    # TR-7: plan chamfers on the four arm-end corners at s 295 (an r 1 there carries FilletJoinA round the arm end, correction 2). Inner corners 0.8 x 45;
    # outer corners 0.4 along s x 0.8 along t, so the FilletJoinA end cap meets the plate underside in 5 / cos 26.6 = 5.59 (a 45 deg chamfer gives 7.07)
    cc, (co_s, co_t) = BREAK_CHAMFER, CUP_END_CHAMFER
    pb.poly(sk, [(CUP_S0 + co_s, -two), (so, -two), (so, two), (CUP_S0 + co_s, two), (CUP_S0, two - co_t), (CUP_S0, tw + cc), (CUP_S0 + cc, tw), (si, tw), (si, -tw),
                 (CUP_S0 + cc, -tw), (CUP_S0, -tw - cc), (CUP_S0, -two + co_t)], "c", ("s", "t"))
    pb.pad(b, sk, CUP_D, "Cup")
    # TR-5: the skirt takes the cup outer rectangle into its plan and the r 344 face runs into the cup side outer face through an r 5 plan round;
    # TR-4: no strip cut, the bump is a full skirt block, hollowed below by BumpBox
    sraw = closing(union2(P.cut(disc(R_OUT - SKIRT_W)), poly([(SKIRT_CUP_S0, -two), (so, -two), (so, two), (SKIRT_CUP_S0, two)])), CUP_SKIRT_ROUND)
    sraw = sraw.cut(poly([(SKIRT_CUP_S0 - 1.0, -tw), (si, -tw), (si, tw), (SKIRT_CUP_S0 - 1.0, tw)])).removeSplitter()
    sk = pb.sketch(b, "SkirtProfile", "XY", pd.off(0, 0, zt - SKIRT_D))
    for f in sraw.Faces:
        pb.from_face(sk, f, "Skirt: plan profile less r 344, with the cup outer rectangle from s %.0f and an r %.0f round at the cup side (TR-5); cup interior open." % (SKIRT_CUP_S0, CUP_SKIRT_ROUND))
    pb.pad(b, sk, SKIRT_D, "Skirt")
    box = opening(poly([(so, -two), (BOX[0], -two), (BOX[0], two), (so, two)]), BOX[1])
    sk = pb.sketch(b, "BumpBoxProfile", "XY", pd.off(0, 0, zt))
    pb.from_face(sk, box, "Bump box (TR-4): s %.1f (cup back outer face) to %.1f, t +-%.1f, plan corners r %.0f; pocket down to the skirt foot." % (so, BOX[0], two, BOX[1]))
    pb.pocket(b, sk, SKIRT_D, "BumpBox")
    lap = [(r * math.cos(math.radians(sg * JOINT_DEG)), r * math.sin(math.radians(sg * JOINT_DEG))) for sg in (-1, 1) for r in LAP_BOLT_R]
    holes = lap + [(326.0, -15.0), (326.0, 15.0)]

    def excl(e, convex=False):
        bb = e.BoundBox
        cx, cy = (bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2
        if any(math.hypot(cx - a, cy - c) < 9.0 for a, c in holes):         # hole and nut-pocket mouths: no fillet, no break
            return True
        if not convex and bb.XMax <= si + 0.05 and abs(cy) <= tw + 0.05 and bb.XMin >= CUP_S0 - 0.05 and bb.ZMax <= zt + 0.05:
            return True                                                       # cup interior: sharp, the tower head seats there
        if not convex and bb.XMax < CUP_S0 + BREAK_CHAMFER + 3.0 and tw - 0.05 <= abs(cy) <= two + FIL_JOIN + 0.05 and bb.ZMin >= zt - 0.05:
            return True                                                       # cup side-wall end (and its FilletJoinA end cap) to plate underside (s 295): residual class, sharp
        return False
    fr = {}
    tip = b.Tip
    if fillets_on():
        pb.doc.recompute()
        tip, fr["boxfloor_edges"], fr["boxfloor_log"] = chain(pb, b, b.Tip, "tower/boxfloor", "BoxFloor", box_floor_planner((so, BOX[0], two), zt))
        tip, fr["joinA_edges"], fr["joinA_log"] = chain(pb, b, b.Tip, "tower/joinA", "FilletJoinA", concave_planner(excl, zt))
        tip, fr["platebreak_edges"], fr["platebreak_log"] = chain(pb, b, b.Tip, "tower/platebreak", "PlateBreak", plate_break_planner(zt))
    gs, gl = [], []
    k = 1
    for sg in (-1, 1):                                          # cup side walls: tangential gussets at s 320
        gusset(pb, b, f"Gusset{k}", (320.0, 0.0), 90.0 * sg, 72.0, two - 1.0, zt, CUP_D - 2.0)
        gl.append(((320.0, 0.0), 90.0 * sg, 72.0, two - 1.0, zt, CUP_D - 2.0))
        gs.append(("cup side", 320.0, sg))
        k += 1
    # TR-4: the cup outer gussets (t +-20) are gone; the bump box walls carry the bump plate
    for phi in (-23.0, -15.0, 15.0, 23.0):                      # skirt: radial gussets
        seg = ray_segments(P, (0.0, 0.0), phi)[-1]
        r_si = seg[1] - SKIRT_W
        r_tip = max(seg[0] + 6.0, r_si - 40.0)
        gusset(pb, b, f"Gusset{k}", (0.0, 0.0), phi, r_tip, r_si, zt, SKIRT_D - 2.0)
        gl.append(((0.0, 0.0), phi, r_tip, r_si, zt, SKIRT_D - 2.0))
        gs.append(("skirt", phi, round(r_tip, 2), round(r_si, 2)))
        k += 1
    if fillets_on():
        pb.doc.recompute()
        tip, fr["gbreak_edges"], fr["gbreak_log"] = chain(pb, b, b.Tip, "tower/gbreak", "GussetBreak", gusset_break_planner(gl))
        tip, fr["joinB_edges"], fr["joinB_log"] = chain(pb, b, b.Tip, "tower/joinB", "FilletJoinB", gusset_planner(gl))
    sk = pb.sketch(b, "RodCentres", "XY", pd.off(0, 0, zt + PLATE_T))
    ext5.circles(pb, sk, [(326.0, -15.0), (326.0, 15.0)], ROD_HOLE, "r")
    pb.hole(b, sk, ROD_HOLE, "RodHoles", depth=PLATE_T + 1.0)
    sk = pb.sketch(b, "LapCentres", "XY", pd.off(0, 0, zt + PLATE_T))
    ext5.circles(pb, sk, lap, M6_HOLE, "l")
    pb.hole(b, sk, M6_HOLE, "LapHoles", depth=PLATE_T + 1.0)
    sk = pb.sketch(b, "NutPocketHexes", "XY", pd.off(0, 0, zt, flip=True))   # flipped: sketch x = -s, pocket runs up into the plate
    for i, (cx, cy) in enumerate(lap):
        pb.poly(sk, hexagon(-cx, cy, M6_NUT_AF), f"n{i}_", ("u", "t"))
    pb.pocket(b, sk, M6_NUT_D, "NutPockets")
    if fillets_on():
        pb.doc.recompute()
        ztop = zt + PLATE_T
        tip, fr["chamfer_edges"], fr["chamfer_log"] = chain(pb, b, b.Tip, "tower/chamfer", "BedChamfer", bed_chamfer_planner(ztop))
        tip, fr["break_edges"], fr["break_log"] = chain(pb, b, b.Tip, "tower/break", "FilletBreak", break_planner(excl, ztop))
        if "tower/sharp" not in EDGE_CACHE:
            sh = b.Tip.Shape.copy()
            sh.Placement = pd._App().Placement()
            EDGE_CACHE["tower/sharp"] = sharp_count(sh, excl, ztop)
        fr["sharp"] = EDGE_CACHE["tower/sharp"]
    return b, {"plan_half_deg": hl, "cup_outer_s": so, "gussets": gs, "lap_bolts": lap, "fillets": fr}


def round_gusset(Oi, P, ray_ang, pb, b, z_under):
    """TR-6: the Oi concave round (radius closing 25 + skirt 6) on the side of the old ray at ray_ang. Gusset origin = round centre, direction through
    the round's angular midpoint, wall leg d1 = round radius, tip d0 = d1 + min(reach, plate edge - 6 - d1). The wall normal at the landing point is read
    from the built Body (skirt inner face) and its deviation from the gusset direction logged (acceptance 1 deg)."""
    import Part
    want = 25.0 + SKIRT_W
    arcs = [e for e in Oi.Edges if type(e.Curve).__name__ == "Circle" and abs(e.Curve.Radius - want) < 1e-3
            and (e.Curve.Center.y > 0) == (ray_ang > 0)]
    if len(arcs) != 1:
        raise RuntimeError(f"TR-6: {len(arcs)} Oi rounds of r {want} on the {ray_ang:+.0f} side")
    e = arcs[0]
    ctr = e.Curve.Center
    m = emid(e)
    ang = math.degrees(math.atan2(m.y - ctr.y, m.x - ctr.x))
    c = (ctr.x, ctr.y)
    d1 = e.Curve.Radius
    seg = [sg for sg in ray_segments(P, c, ang) if sg[0] <= d1 + 1e-6 <= sg[1] + 1e-6]
    d_edge = seg[0][1]
    d0 = d1 + min(BRIDGE_GUSSET_REACH, d_edge - 6.0 - d1)
    sh = b.Tip.Shape.copy()
    sh.Placement = pd._App().Placement()
    q = V(m.x, m.y, z_under - SKIRT_D / 2.0)
    best = None
    for f in sh.Faces:
        d = f.distToShape(Part.Vertex(q))[0]
        if best is None or d < best[0]:
            best = (d, f)
    u, v = best[1].Surface.parameter(q)
    n = best[1].normalAt(u, v)
    g = V(math.cos(math.radians(ang)), math.sin(math.radians(ang)), 0.0)
    dev = math.degrees(math.acos(min(1.0, abs(n.x * g.x + n.y * g.y) / max(1e-12, math.hypot(n.x, n.y)))))
    stage(f"TR6_AIM ray {ray_ang:+.0f}: centre ({ctr.x:.3f}, {ctr.y:.3f}) r {d1:.3f} ang {ang:.3f} landing ({m.x:.2f}, {m.y:.2f}) plate edge {d_edge:.2f} "
          f"tip {d0:.2f} (reach {d0 - d1:.2f}) wall normal dev {dev:.3f} deg (face dist {best[0]:.3f})")
    return c, ang, d1, d0, dev


def build_bridge_body(pb, lobe, zt):
    b = pb.body(f"top_ring_bridge_{int(lobe)}", pd.azimuth(lobe))
    zb = zt + PLATE_T
    P, O, hl, k10 = bridge_plan()
    sk = pb.sketch(b, "PlateProfile", "XY", pd.off(0, 0, zb))
    pb.from_face(sk, P, "Plan profile: ring r 293 to 350 over lobe azimuth +-%.2f with the bulge round the motor keep-out (n23 plan + 10), r 25 / r 4 plan rounds." % hl)
    pb.pad(b, sk, PLATE_T, "Plate")
    s_end = JOINT_DEG - half_lap_deg() - 0.6                    # skirt stops 0.6 short of the tower-piece end face
    band = O.cut(off2(O, -SKIRT_W))
    sraw = band.common(P).common(wedge(-s_end, s_end)).removeSplitter()
    sk = pb.sketch(b, "SkirtProfile", "XY", pd.off(0, 0, zb - SKIRT_D))
    for f in sraw.Faces:
        pb.from_face(sk, f, "Skirt band: 6 inside the outer outline, |azimuth| to %.2f." % s_end)
    pb.pad(b, sk, SKIRT_D, "Skirt")
    lap = [(r * math.cos(math.radians(sg * JOINT_DEG)), r * math.sin(math.radians(sg * JOINT_DEG))) for sg in (-1, 1) for r in LAP_BOLT_R]

    def excl(e, convex=False):
        bb = e.BoundBox
        cx, cy = (bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2
        return any(math.hypot(cx - a, cy - c) < 9.0 for a, c in lap)       # lap hole mouths: no fillet, no break
    fr = {}
    if fillets_on():
        pb.doc.recompute()
        _, fr["joinA_edges"], fr["joinA_log"] = chain(pb, b, b.Tip, "bridge/joinA", "FilletJoinA", concave_planner(excl, zb))
        _, fr["platebreak_edges"], fr["platebreak_log"] = chain(pb, b, b.Tip, "bridge/platebreak", "PlateBreak", plate_break_planner(zb))
    Oi = off2(O, -SKIRT_W)
    gs, gl = [], []
    k = 1
    rays = [((0.0, 0.0), phi) for phi in (-20.0, -12.0, 0.0, 12.0, 20.0)] + [((MOTOR_V_MAX, -MOTOR_HALF_W), -45.0), ((MOTOR_V_MAX, MOTOR_HALF_W), 45.0)]
    for c, ang in rays:
        if abs(abs(ang) - 12.0) < 1e-9 and c == (0.0, 0.0):     # TR-6: gussets 2 and 4 square to the Oi concave round they land on
            c, ang, d1, d0, dev = round_gusset(Oi, P, ang, pb, b, zb)
            gusset(pb, b, f"Gusset{k}", c, ang, d0, d1, zb, SKIRT_D - 2.0)
            gl.append((c, ang, d0, d1, zb, SKIRT_D - 2.0))
            gs.append(("round", [round(c[0], 3), round(c[1], 3)], round(ang, 3), round(d0, 2), round(d1, 2), "wall normal dev %.3f deg" % dev))
            k += 1
            continue
        seg = ray_segments(P, c, ang)[-1]
        r_si = ray_segments(Oi, c, ang)[-1][1]
        r_tip = max(seg[0] + BRIDGE_TIP_EDGE, r_si - 40.0)
        gusset(pb, b, f"Gusset{k}", c, ang, r_tip, r_si, zb, SKIRT_D - 2.0)
        gl.append((c, ang, r_tip, r_si, zb, SKIRT_D - 2.0))
        gs.append((c, ang, round(r_tip, 2), round(r_si, 2)))
        k += 1
    if fillets_on():
        pb.doc.recompute()
        _, fr["gbreak_edges"], fr["gbreak_log"] = chain(pb, b, b.Tip, "bridge/gbreak", "GussetBreak", gusset_break_planner(gl))
        _, fr["joinB_edges"], fr["joinB_log"] = chain(pb, b, b.Tip, "bridge/joinB", "FilletJoinB", gusset_planner(gl))
    sk = pb.sketch(b, "LapCentres", "XY", pd.off(0, 0, zb + PLATE_T))
    ext5.circles(pb, sk, lap, M6_HOLE, "l")
    pb.hole(b, sk, M6_HOLE, "LapHoles", depth=PLATE_T + 1.0)
    if fillets_on():
        pb.doc.recompute()
        ztop = zb + PLATE_T
        _, fr["chamfer_edges"], fr["chamfer_log"] = chain(pb, b, b.Tip, "bridge/chamfer", "BedChamfer", bed_chamfer_planner(ztop))
        _, fr["break_edges"], fr["break_log"] = chain(pb, b, b.Tip, "bridge/break", "FilletBreak", break_planner(excl, ztop))
        if "bridge/sharp" not in EDGE_CACHE:
            sh = b.Tip.Shape.copy()
            sh.Placement = pd._App().Placement()
            EDGE_CACHE["bridge/sharp"] = sharp_count(sh, excl, ztop)
        fr["sharp"] = EDGE_CACHE["bridge/sharp"]
    return b, {"plan_half_deg": hl, "skirt_end_deg": s_end, "gussets": gs, "lap_bolts": lap, "fillets": fr}


def bed_fit(sol):
    """Print orientation: plate top face on the bed (flipped), best spin about the vertical for the 360 x 360 bed. Extents from the vertices of a
    0.2 mm tessellation (the outline is lines and arcs; the chord error is under 0.2)."""
    pts, _ = sol.tessellate(0.2)
    xs, ys, zs = [p.x for p in pts], [p.y for p in pts], [p.z for p in pts]
    best = None
    for a10 in range(0, 1800, 5):
        a = math.radians(a10 / 10.0)
        ca, sa = math.cos(a), math.sin(a)
        u = [x * ca - y * sa for x, y in zip(xs, ys)]
        v = [x * sa + y * ca for x, y in zip(xs, ys)]
        ex, ey = max(u) - min(u), max(v) - min(v)
        if best is None or max(ex, ey) < best[0]:
            best = (max(ex, ey), a10 / 10.0, ex, ey)
    ez = max(zs) - min(zs)
    return {"spin_deg": best[1], "x": round(best[2], 2), "y": round(best[3], 2), "z": round(ez, 2),
            "fits": best[2] <= BED and best[3] <= BED and ez <= BED}


_ORIG_DONE = pd.PartBuild._done


def _done_staged(self, f):
    stage(f"  feature {f.Label} ({f.TypeId}) recompute")
    r = _ORIG_DONE(self, f)
    if not f.TypeId.endswith("Fillet"):
        stage(f"  feature {f.Label}: valid {f.Shape.isValid()} solids {len(f.Shape.Solids)}")
    return r


pd.PartBuild._done = _done_staged


def main():
    p = L.params()
    T = pd.load_module("tower")
    d = T.dims(p)
    zt = d["zt"]
    C = T.C
    out = {}
    only = os.environ.get("TOP_RING_ONLY", "")              # e.g. "tower" or "bridge" (one design), "tower:a" (one instance)
    for part, feats, builder, keys in (("top_ring_tower", TOWER_FEATS, "tower", "abc"), ("top_ring_bridge", BRIDGE_FEATS, "bridge", [int(v) for v in LOBES])):
        if only and not only.startswith(builder):
            continue
        if ":" in only:
            keys = [type(keys[0])(only.split(":")[1])]
        fmap = {f"{part}_{k}": feats for k in keys}
        pb = pd.PartBuild(part, fmap)
        pb.preflight({})
        info, shapes = {}, []
        k0 = keys[0]                                            # search pass: a throwaway Body finds the fillet edge lists, then every instance replays them
        stage(f"{part}: fillet search on a scratch Body")
        bs, _ = build_tower_body(pb, k0, zt, C.COL[k0]) if builder == "tower" else build_bridge_body(pb, float(k0), zt)
        bs.removeObjectsFromDocument()
        pb.doc.removeObject(bs.Name)
        pb.bodies.clear()
        pb.doc.recompute()
        for k in keys:
            stage(f"{part}_{k}: build")
            if builder == "tower":
                b, inf = build_tower_body(pb, k, zt, C.COL[k])
            else:
                b, inf = build_bridge_body(pb, float(k), zt)
            pb.doc.recompute()
            sh = pd._baked(b.Shape)
            iid = f"{part}_{k}"
            pb.features[iid] = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
            inf["bed"] = bed_fit(sh)
            info[iid] = inf
            shapes.append((iid, sh))
            print(f"TOP_RING_BODY {iid} valid {sh.isValid()} solids {len(sh.Solids)} volume {sh.Volume:.1f} bed {inf['bed']} fillets {inf['fillets']}", flush=True)
        stage(f"{part}: save")
        pb.save()
        stage(f"{part}: export")
        bed = {i: v["bed"] for i, v in info.items()}
        if builder == "tower":
            feats_txt = ["plate 12 on the tower stop face z_S %.2f to %.2f: ring band r %.0f to %.0f over tower azimuth +-%.2f, bump to s %.0f over the cup" % (zt, zt + PLATE_T, R_IN, R_OUT, info[shapes[0][0]]["plan_half_deg"], BUMP[1]),
                         "U cup down round the 60 x 60 tower head, %.1f clearance per side, walls 6.0, %.0f deep (z_S %.2f to %.2f), open inboard; inside corners left sharp for the tower edges" % (CUP_GAP, CUP_D, zt - CUP_D, zt),
                         "outer skirt 6 x 30 under the arcs, run into the cup side outer faces through r %.0f plan rounds (TR-5); bump box under the bump: walls 6.0 x 30 on three sides, s %.1f to %.0f, t +-%.1f, plan corners r %.0f, floor fillet r %.0f (TR-4); 6 triangular gussets 5 thick (2 on the cup side walls, 4 radial on the skirt)" % (CUP_SKIRT_ROUND, info[shapes[0][0]]["cup_outer_s"], BOX[0], 30.0 + CUP_GAP + 6.0, BOX[1], BOX[2]),
                         "hold-down: 2 x D9.0 at s 326, t +-15 on the existing M8 tie-down rods (tower.rod); rods lengthen to 330 (M8 4.8), nut + ISO 7093 M8 washer on the plate top; the stop-face nut stays as the tower lock nut",
                         "lap ends at tower azimuth +-30: 2 x D6.6 at r 303 / 330 per end, captive M6 nut hex pockets AF 10.2 x 5.5 in the underside; bridge pieces stack on top (M6 x 30 ISO 4762 + washer)",
                         "fillets: r 5 box floor loop (BoxFloor), r 5 plate / cup / skirt junctions in one feature before the gussets (FilletJoinA), r 1 on the free plate underside outline (PlateBreak), r 5 per gusset (FilletJoinB, gusset nose 10), 0.6 x 45 bed-face outline chamfer, r 1 breaks per face loop on the free edges (0.8 x 45 chamfer where r 1 is refused); cup interior, cup side-wall ends, hole and nut-pocket mouths sharp",
                         "print: PLA, plate top face on the bed, cup and skirt up; spin and extents per instance in print_placement"]
        else:
            feats_txt = ["plate 12 at z_S %.2f to %.2f (stacked on the tower-piece ends): ring band r %.0f to %.0f over lobe azimuth +-%.2f, bulge round the motor keep-out" % (zt + PLATE_T, zt + 2 * PLATE_T, R_IN, R_OUT, info[shapes[0][0]]["plan_half_deg"]),
                         "keep-out: te_motor_envelope n23 plan |u| %.1f, radial to %.2f, plus g_min %.0f; bulge band %.0f wide outboard of it; plan rounds r 25 concave, r 4 convex" % (MOTOR_HALF_W, MOTOR_V_MAX, G_MIN, BULGE_W),
                         "outer skirt 6 x 30 under the outer outline to lobe azimuth +-%.2f (stops 0.6 short of the tower-piece end face); 7 triangular gussets 5 thick (2 and 4 square to the skirt's concave rounds, from the round centre, TR-6)" % info[shapes[0][0]]["skirt_end_deg"],
                         "lap tabs at lobe azimuth +-30 rest on the tower-piece ends: 2 x D6.6 at r 303 / 330 per end (M6 x 30 into the tower-piece captive nuts)",
                         "fillets: r 5 plate / skirt junctions in one feature before the gussets (FilletJoinA), r 1 on the free plate underside outline (PlateBreak), r 5 per gusset (FilletJoinB, gusset nose 10), 0.6 x 45 bed-face outline chamfer, r 1 breaks per face loop on the free edges (0.8 x 45 chamfer where r 1 is refused); lap-hole mouths sharp",
                         "print: PLA, plate top face on the bed, skirt up; spin and extents per instance in print_placement"]
        L.export_part(part, shapes, {"module": "build_parts/pd_top_ring.py", "make": "printed PLA (Quinn ruling 22, 2026-12-11)", "material": "PLA",
                                     "print_placement": {i: dict(bed[i], face_on_bed="plate top (part flipped)") for i in bed},
                                     "features": feats_txt, "build_info": {i: {k: v for k, v in inf.items() if k != "bed"} for i, inf in info.items()}})
        out[part] = info
    print("TOP_RING_BUILD_OK", json.dumps({k: {i: v["bed"] for i, v in vv.items()} for k, vv in out.items()}), flush=True)


pd.run(main)
