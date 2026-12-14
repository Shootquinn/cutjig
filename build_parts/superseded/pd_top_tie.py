"""Top tie ring on the guide caps (Quinn approval 2026-12-13, research/quinn/cr_scratch/top_tie_alt/study.md), printed PLA, as PartDesign Bodies.
Replaces Sean's column-top tie segments (tower wings) and the retired build_parts/superseded/pd_top_ring.py. Three designs, nine pieces:
  top_tie_cap_a/b/c       (one per tower, azimuth 150 / 30 / 270): plate 15 on the top_guide cap top (z_S 1949.71 to 1964.71), band r 230 to 300 over
                          tower azimuth +-(30 + half lap), bump outboard over the tower to s 355 for the M8 rods; outer rib 6 x 30 under the outer outline;
                          4 x D6.6 at the existing cap holes (cap bolts M6 x 70 + washer clamp plate and cap to the tower-head inserts), 2 x D9 for the
                          lengthened M8 column rods, lap ends at tower azimuth +-30 with 2 x D6.6 and captive M6 nut pockets in the underside.
  top_tie_bridge_90/210/330 (one per top-end lobe): plate 15 stacked on the cap-piece ends (z_S 1964.71 to 1979.71), band r 230 to 300 with the U
                          bulge round the lobe (slot |u| 46, v 357.83; outer |u| 86, v 397.83), outer rib 6 x 30, 2 x D6.6 per lap end.
  top_tie_spacer_a/b/c    (one per tower): block s 311 to 341, t +-28 on the tower stop face (z_S 1902.55) up to the plate underside (1949.71),
                          2 x D9 for the M8 rods: the ring also bears on the column rods.
Frames: Body.Placement = azimuth of the piece centre (tower or lobe); Body x = radial (s), y = tangential (t), z = z_S.
Feature tree: Plate (Pad, frozen plan via from_face), Rib (Pad), FilletJoinA (r 5, rib / plate junctions in the plate underside plane), PlateBreak (r 1,
free underside outline), holes, [NutPockets], BedChamfer (0.6 x 45, plate top = bed face), FilletBreak<i> (r 1 per face loop, 0.8 x 45 fallback).
Spacer: Block (Pad), RodHoles, EdgeBreak<i> (r 1), BedChamfer (0.6 x 45 on the bottom outline). No gussets (FBD: in-plane tie loads; see the record).
Outputs: parts_cache/step8/top_tie_cap|bridge|spacer.FCStd (+ .json); output/step8/top_tie_*.step.
Run: freecadcmd build_parts/pd_top_tie.py from the repo root. Sentinel STEP8_PD_OK per part, then TOP_TIE_BUILD_OK. TOP_TIE_ONLY=cap|bridge|spacer[:k]."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import step8pd as pd  # noqa: E402
import step8pd_ext_b5b as ext5  # noqa: E402
import step8lib as L  # noqa: E402

# ---------------------------------------------------------------- constants (params.yaml has one writer; section te_top_tie for the merge)
PLATE_T = 15.0                    # DECLARED: plate thickness, both ring designs   # PARAMS-PENDING te_top_tie.plate_t
RIB_W, RIB_D = 6.0, 30.0          # DECLARED: outer rib width and depth below the plate underside   # PARAMS-PENDING te_top_tie.rib
R_IN, R_OUT = 230.0, 300.0        # DECLARED (study 3): cap band; R_IN gives 11.0 to the D28 jackscrew removal path at r 205   # PARAMS-PENDING te_top_tie.band_r
SLOT = (46.0, 357.83)             # DECLARED (study 3): lobe slot |u|, v: support box |u| 36 + 10, n23 envelope v 347.83 + 10   # PARAMS-PENDING te_top_tie.slot
BULGE = (86.0, 397.83)            # DECLARED (study 3): bridge outer |u|, v (band 40 round the slot)   # PARAMS-PENDING te_top_tie.bulge
BUMP = (280.0, 355.0, 42.0)       # DECLARED (this build): cap-piece bump over the tower for the M8 rods: s from, s to, half width t = spacer 28 + gap 8 + rib 6   # PARAMS-PENDING te_top_tie.bump
ROUND_OUT = (15.0, 12.0)          # DECLARED: outer outline plan rounds, concave, convex (convex 12 leaves r 6 on the rib inner face for the r 5 blend)   # PARAMS-PENDING te_top_tie.round_out
ROUND_IN = (10.0, 6.0)            # DECLARED: inner outline plan rounds, slot far corners (plate concave), slot mouth (plate convex)   # PARAMS-PENDING te_top_tie.round_in
JOINT_DEG = 30.0                  # DECLARED: lap joints at tower azimuth +-30   # PARAMS-PENDING te_top_tie.joint_deg
LAP_LEN = 40.0                    # DECLARED: stacked-lap length along the mid arc (as pd_top_ring)   # PARAMS-PENDING te_top_tie.lap_len
LAP_BOLT_R = (245.0, 280.0)       # DECLARED: 2 x M6 x 35 per joint on the joint line; nut hex at r 280 ends 3.1 short of the r 5 rib blend   # PARAMS-PENDING te_top_tie.lap_bolt_r
RIB_END_GAP = 6.0                 # DECLARED: bridge rib stops this far (arc at R_OUT) short of the cap-piece end face: the r 5 blend at the rib end stays off the cap piece   # PARAMS-PENDING te_top_tie.rib_end_gap
PLAN_BREAK = 1.0                  # DECLARED (build 3): plan round on the plate end-face corners, in place of the refused 3D r 1 on those verticals   # PARAMS-PENDING te_top_tie.plan_break
RIB_END_ROUND = 2.5               # DECLARED (build 3): plan round on the free bridge rib-end corners (rib 6 wide)   # PARAMS-PENDING te_top_tie.rib_end_round
M6_HOLE, M6_NUT_AF, M6_NUT_D = 6.6, 10.2, 5.5    # DECLARED: M6 clearance, captive ISO 4032 nut pocket (across flats, depth) in the cap-piece underside
CAP_HOLES = ((255.0, -15.0), (255.0, 15.0), (276.0, -15.0), (276.0, 15.0))   # MEASURED: top_guide 4 x D6.6 (study 1), s, t
ROD_ST = (326.0, 15.0)            # MEASURED: M8 column rod axes s 326, t +-15 (tower bores D9)
ROD_HOLE = 9.0                    # DECLARED: = tower.rod[1]
SPACER = (311.0, 341.0, 28.0)     # DECLARED (study 3 option, approved): spacer s from, s to, half width t; height = tower.guide_cap   # PARAMS-PENDING te_top_tie.spacer
FIL_JOIN, FIL_BREAK = 5.0, 1.0    # DECLARED (Quinn's saddle style): junction fillets, edge breaks   # PARAMS-PENDING te_top_tie.fillets
BED_CHAMFER = 0.6                 # DECLARED: 0.6 x 45 on the bed-face outline   # PARAMS-PENDING te_top_tie.bed_chamfer
BREAK_CHAMFER = 0.8               # DECLARED: 0.8 x 45 where an r 1 break is refused   # PARAMS-PENDING te_top_tie.break_chamfer_fallback
BREAK_MIN_LEN, BREAK_MIN_FACE = 3.0, 2.5   # DECLARED: r 1 skips edges under 3.0 long and edges of faces under 2.5 wide   # PARAMS-PENDING te_top_tie.break_skip
BED = 360.0                       # DECLARED: Prusa XL bed and height

TOWER_AZ = (0.0, 120.0, 240.0)    # in a cap-piece frame (tower at 0); lobes at 60 / 180 / 300
CAP_FEATS = ["Plate", "Rib", "FilletJoinA", "PlateBreak", "CapHoles", "RodHoles", "LapHoles", "NutPockets", "BedChamfer", "FilletBreak"]
BRIDGE_FEATS = ["Plate", "Rib", "FilletJoinA", "PlateBreak", "LapHoles", "BedChamfer", "FilletBreak"]
SPACER_FEATS = ["Block", "RodHoles", "EdgeBreak", "BedChamfer"]
LOBES = (90.0, 210.0, 330.0)
AZS = {"cap": (150.0, 30.0, 270.0), "bridge": LOBES, "spacer": (150.0, 30.0, 270.0)}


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


def disc(r):
    import Part
    return Part.Face(Part.Wire(Part.makeCircle(r, V(0, 0))))


def poly(pts):
    import Part
    return Part.Face(Part.makePolygon([V(*p) for p in pts] + [V(*pts[0])]))


def rect_az(v0, v1, hu, az):
    """Rectangle v0..v1 radial, |u| <= hu, in the frame of azimuth az."""
    c, s = math.cos(math.radians(az)), math.sin(math.radians(az))
    return poly([(v * c - u * s, v * s + u * c) for v, u in ((v0, -hu), (v1, -hu), (v1, hu), (v0, hu))])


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


def rotated(f, deg):
    g = f.copy()
    g.rotate(V(0, 0), V(0, 0, 1), deg)
    return g


def union(faces):
    """Plan union as one face, taken on 1 mm prisms (Face.fuse can leave the overlap as a second face, 12.6.7 correction 4)."""
    sol = faces[0].extrude(V(0, 0, 1))
    for f in faces[1:]:
        sol = sol.fuse(f.extrude(V(0, 0, 1)))
    sol = sol.removeSplitter()
    fs = [f for f in sol.Faces if abs(f.BoundBox.ZMax) < 1e-7 and abs(f.BoundBox.ZMin) < 1e-7]
    if len(fs) != 1:
        raise RuntimeError(f"union gave {len(fs)} faces")
    return fs[0]


def half_lap_deg():
    return math.degrees(LAP_LEN / 2.0 / ((R_IN + R_OUT) / 2.0))


def full_plan():
    """Full-turn plan in a cap-piece frame (tower at 0, lobes at 60 / 180 / 300): O outer region, H hole region, P plate = O - H, R rib band."""
    O = union([disc(R_OUT)] + [rect_az(BUMP[0], BUMP[1], BUMP[2], a) for a in TOWER_AZ] + [rect_az(0.0, BULGE[1], BULGE[0], a + 60.0) for a in TOWER_AZ])
    O = opening(closing(O, ROUND_OUT[0]), ROUND_OUT[1])
    H = union([disc(R_IN)] + [rect_az(0.0, SLOT[1], SLOT[0], a + 60.0) for a in TOWER_AZ])
    H = closing(opening(H, ROUND_IN[0]), ROUND_IN[1])
    P = O.cut(H).removeSplitter()
    R = O.cut(off2(O, -RIB_W)).removeSplitter()
    return O, H, P, R


def lap_points():
    return [(r * math.cos(math.radians(sg * JOINT_DEG)), r * math.sin(math.radians(sg * JOINT_DEG))) for sg in (-1, 1) for r in LAP_BOLT_R]


def hexagon(cx, cy, af):
    r = af / math.sqrt(3.0)
    return [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]


# ---------------------------------------------------------------- fillet machinery (from the retired pd_top_ring, 12.6.7 build)
def is_concave(shape, e):
    import Part
    fs = []
    for f in shape.ancestorsOfType(e, Part.Face):
        if not any(f.isSame(g) for g in fs):
            fs.append(f)
    if len(fs) != 2:
        return None
    m = e.valueAt(0.5 * (e.FirstParameter + e.LastParameter))
    n = []
    for f in fs:
        u, v = f.Surface.parameter(m)
        n.append(f.normalAt(u, v))
    if n[0].dot(n[1]) > math.cos(math.radians(8.0)):
        return "tangent"
    q = m + n[0] * 0.05 - n[1] * 0.05
    return "concave" if shape.isInside(q, 1e-5, False) else "convex"


T0 = [None]


def stage(msg):
    import time
    if T0[0] is None:
        T0[0] = time.time()
    print(f"TOP_TIE_STAGE {time.time() - T0[0]:7.1f}s {msg}", flush=True)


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
    def key(i):
        c = shape.Edges[i].BoundBox.Center
        return (round(math.degrees(math.atan2(c.y, c.x)) / 4.0), c.z)
    o = sorted(idx, key=key)
    return [o[k:k + size] for k in range(0, len(o), size)]


EDGE_CACHE = {}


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
        if check:                                                # search pass only: valid at every instance azimuth, BOP clean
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
    """Chain of PartDesign Fillet / Chamfer features <label>1, 2, ... (planner protocol of the retired pd_top_ring). Edge-name lists are found on the
    scratch Body and replayed on every instance. Returns (last feature, edges done, log)."""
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
        if done[0] == "fillet" and done[1] not in (FIL_JOIN, FIL_BREAK):
            log.append(f"{tag}: retried at r {done[1]:g}")
        elif done[0] == "chamfer" and label in ("FilletBreak", "EdgeBreak"):
            log.append(f"{tag}: r {FIL_BREAK:g} refused, chamfer {done[1]:g} x 45 on {len(done[3])} edges")
        stage(f"{label}{len(seq)} {tag}: {done[0]} {done[1]:g}, {len(done[3])} edges")
    EDGE_CACHE[key] = seq
    EDGE_CACHE[key + "#log"] = log
    stage(f"{label}: {n} edges in {len(seq)} features; {len(log)} log lines")
    return base, n, log


def in_plane(e, z):
    return abs(e.BoundBox.ZMin - z) < 1e-4 and abs(e.BoundBox.ZMax - z) < 1e-4


def concave_planner(excl, z_under):
    """FilletJoinA: every concave rib / plate junction edge in the plate underside plane in ONE r 5 fillet; if refused, local groups of 8 (then halves)."""
    def plan(sh, failed, st):
        cand = [i for i, e in enumerate(sh.Edges) if ekey(e) not in failed and in_plane(e, z_under) and not excl(e) and is_concave(sh, e) == "concave"]
        if not cand:
            return None
        if st == 0:
            return ("all junctions", [], [("fillet", FIL_JOIN, cand)])
        g = local_groups(sh, cand, 8)[0]
        h = len(g) // 2
        return (f"group{st}", g, [("fillet", FIL_JOIN, g), ("fillet", FIL_JOIN, g[:h]), ("fillet", FIL_JOIN, g[h:])])
    return plan


def plate_break_planner(z_under):
    """PlateBreak: r 1 on the free plate underside outline (convex edges in the underside plane), one feature; runs after FilletJoinA (OCCT carries
    an r 1 along the whole tangent chain, 12.6.7 correction 1)."""
    def plan(sh, failed, st):
        if st > 0:
            return None
        idx = [i for i, e in enumerate(sh.Edges) if in_plane(e, z_under) and is_concave(sh, e) == "convex"]
        h = len(idx) // 2
        return ("underside outline", idx, [("fillet", FIL_BREAK, idx), ("chamfer", BREAK_CHAMFER, idx), ("fillet", FIL_BREAK, idx[:h]), ("fillet", FIL_BREAK, idx[h:])])
    return plan


def face_width(f):
    p = sum(e.Length for e in f.OuterWire.Edges)
    return 2.0 * f.Area / p if p > 0 else 0.0


def bed_chamfer_planner(z_face):
    """0.6 x 45 on the outer outline of the planar face at z_face (the bed face in print)."""
    def plan(sh, failed, st):
        if st > 0:
            return None
        fs = [f for f in sh.Faces if f.Surface.__class__.__name__ == "Plane" and abs(f.BoundBox.ZMin - z_face) < 1e-3 and abs(f.BoundBox.ZMax - z_face) < 1e-3]
        top = max(fs, key=lambda f: f.Area)
        idx = [i for i, e in enumerate(sh.Edges) if any(e.isSame(w) for w in top.OuterWire.Edges)]
        return ("bed outline", idx, [("chamfer", BED_CHAMFER, idx)])
    return plan


def break_planner(excl, z_lo, z_hi):
    """FilletBreak / EdgeBreak: r 1 on the convex free edges with midpoint z_lo < z < z_hi: all in one feature first (r 1, then 0.8 x 45); if refused,
    one fillet per face loop (loop, halves), then 0.8 x 45 on the same, then quarters. Skipped: edges under 3.0, edges of faces under 2.5 wide, excl (hole and nut-pocket mouths)."""
    def eligible(sh, e, narrow):
        z = emid(e).z
        return (e.Length >= BREAK_MIN_LEN and z_lo < z < z_hi and not excl(e, convex=True)
                and not any(e.isSame(x) for x in narrow) and is_concave(sh, e) == "convex")

    def plan(sh, failed, st):
        narrow = [x for f in sh.Faces if face_width(f) < BREAK_MIN_FACE for x in f.Edges]
        cand = [i for i, e in enumerate(sh.Edges) if ekey(e) not in failed and eligible(sh, e, narrow)]
        if not cand:
            return None
        if st == 0:                                              # every free edge in one feature first: loop-by-loop strands the verticals between filleted loops (build 1)
            return ("all free edges", [], [("fillet", FIL_BREAK, cand), ("chamfer", BREAK_CHAMFER, cand)])
        ce = [sh.Edges[i] for i in cand]
        best = None
        for f in sh.Faces:
            for w in f.Wires:
                g = [cand[j] for x in w.Edges for j, e in enumerate(ce) if e.isSame(x)]
                if g and (best is None or len(g) > len(best)):
                    best = g
        n = len(best)
        big = [best] + ([best[:n // 2], best[n // 2:]] if n > 1 else [])
        q = [g for g in ([best[k * n // 4:(k + 1) * n // 4] for k in range(4)] if n > 3 else []) if g]
        alts = [("fillet", FIL_BREAK, g) for g in big] + [("chamfer", BREAK_CHAMFER, g) for g in big] + \
               [("fillet", FIL_BREAK, g) for g in q] + [("chamfer", BREAK_CHAMFER, g) for g in q]
        consumed = q[0] if q else (big[1] if n > 1 else best)
        return (f"loop{st + 1}", consumed, alts)
    return plan


def sharp_count(sh, excl, z_lo, z_hi):
    narrow = [x for f in sh.Faces if face_width(f) < BREAK_MIN_FACE for x in f.Edges]
    jn = cv = cv_skip = 0
    for e in sh.Edges:
        k = is_concave(sh, e)
        if k == "concave" and not excl(e):
            jn += 1
        elif k == "convex" and z_lo < emid(e).z < z_hi and not excl(e, convex=True):
            if e.Length < BREAK_MIN_LEN or any(e.isSame(x) for x in narrow):
                cv_skip += 1
            else:
                cv += 1
    return {"concave_sharp": jn, "convex_sharp": cv, "convex_skipped_by_rule": cv_skip}


def fillets_on():
    return os.environ.get("TOP_TIE_NOFILLET") != "1"


def hole_excl(holes):
    def excl(e, convex=False):
        bb = e.BoundBox
        cx, cy = (bb.XMin + bb.XMax) / 2, (bb.YMin + bb.YMax) / 2
        return any(math.hypot(cx - a, cy - c) < 9.0 for a, c in holes)
    return excl


# ---------------------------------------------------------------- bodies
def build_ring_body(pb, design, name, az, zcap):
    """design 'cap' (tower frame, plate on the cap top) or 'bridge' (lobe frame, plate stacked on the cap-piece ends)."""
    b = pb.body(name, pd.azimuth(az))
    O, H, P, R = full_plan()
    hl = JOINT_DEG + half_lap_deg()
    if design == "bridge":
        P, R = rotated(P, 60.0), rotated(R, 60.0)               # lobe at 0, towers at +-60 / 180
        s_end = JOINT_DEG - half_lap_deg() - math.degrees(RIB_END_GAP / R_OUT)
        zu = zcap + PLATE_T
    else:
        s_end = hl
        zu = zcap
    pf = opening(one_face(P.common(wedge(-hl, hl))), PLAN_BREAK)          # r 1 plan round on the end-face corners (build 1/2: the verticals refused every 3D break)
    rf = one_face(R.common(wedge(-s_end, s_end)).common(pf))              # rib outer corner follows the plate round; inner corner at the end stays square
    if design == "bridge":
        rf = opening(rf, RIB_END_ROUND)                                     # free rib ends rounded in plan: no sharp verticals, FilletJoinA wraps the end
    sk = pb.sketch(b, "PlateProfile", "XY", pd.off(0, 0, zu))
    pb.from_face(sk, pf, "Plan profile (lines and arcs, Block constraints): band r %.0f to %.0f over azimuth +-%.2f%s; plan rounds r %.0f / %.0f outer, r %.0f / %.0f inner."
                 % (R_IN, R_OUT, hl, ", bump to s %.0f over the tower" % BUMP[1] if design == "cap" else ", U bulge round the lobe slot", ROUND_OUT[0], ROUND_OUT[1], ROUND_IN[0], ROUND_IN[1]))
    pb.pad(b, sk, PLATE_T, "Plate")
    sk = pb.sketch(b, "RibProfile", "XY", pd.off(0, 0, zu - RIB_D))
    for f in rf.Faces:
        pb.from_face(sk, f, "Rib band %.0f inside the outer outline, azimuth +-%.2f." % (RIB_W, s_end))
    pb.pad(b, sk, RIB_D, "Rib")
    lap = lap_points()                                           # joints at +-30 in both frames (tower +-30 = lobe -+30)
    rods = [(ROD_ST[0], -ROD_ST[1]), (ROD_ST[0], ROD_ST[1])]
    holes = lap + (list(CAP_HOLES) + rods if design == "cap" else [])
    excl = hole_excl(holes)
    fr = {}
    if fillets_on():
        pb.doc.recompute()
        _, fr["joinA_edges"], fr["joinA_log"] = chain(pb, b, b.Tip, f"{design}/joinA", "FilletJoinA", concave_planner(excl, zu))
        _, fr["platebreak_edges"], fr["platebreak_log"] = chain(pb, b, b.Tip, f"{design}/platebreak", "PlateBreak", plate_break_planner(zu))
    ztop = zu + PLATE_T
    if design == "cap":
        sk = pb.sketch(b, "CapHoleCentres", "XY", pd.off(0, 0, ztop))
        ext5.circles(pb, sk, list(CAP_HOLES), M6_HOLE, "c")
        pb.hole(b, sk, M6_HOLE, "CapHoles", depth=PLATE_T + 1.0)
        sk = pb.sketch(b, "RodCentres", "XY", pd.off(0, 0, ztop))
        ext5.circles(pb, sk, rods, ROD_HOLE, "r")
        pb.hole(b, sk, ROD_HOLE, "RodHoles", depth=PLATE_T + 1.0)
    sk = pb.sketch(b, "LapCentres", "XY", pd.off(0, 0, ztop))
    ext5.circles(pb, sk, lap, M6_HOLE, "l")
    pb.hole(b, sk, M6_HOLE, "LapHoles", depth=PLATE_T + 1.0)
    if design == "cap":
        sk = pb.sketch(b, "NutPocketHexes", "XY", pd.off(0, 0, zu, flip=True))   # flipped: sketch x = -s, pocket runs up into the plate
        for i, (cx, cy) in enumerate(lap):
            pb.poly(sk, hexagon(-cx, cy, M6_NUT_AF), f"n{i}_", ("u", "t"))
        pb.pocket(b, sk, M6_NUT_D, "NutPockets")
    if fillets_on():
        pb.doc.recompute()
        _, fr["chamfer_edges"], fr["chamfer_log"] = chain(pb, b, b.Tip, f"{design}/chamfer", "BedChamfer", bed_chamfer_planner(ztop))
        _, fr["break_edges"], fr["break_log"] = chain(pb, b, b.Tip, f"{design}/break", "FilletBreak", break_planner(excl, -1e9, ztop - 0.7))
        if f"{design}/sharp" not in EDGE_CACHE:
            sh = b.Tip.Shape.copy()
            sh.Placement = pd._App().Placement()
            EDGE_CACHE[f"{design}/sharp"] = sharp_count(sh, excl, -1e9, ztop - 0.7)
        fr["sharp"] = EDGE_CACHE[f"{design}/sharp"]
    return b, {"plan_half_deg": round(hl, 4), "rib_end_deg": round(s_end, 4), "z_under": zu, "z_top": ztop, "lap_bolts": [[round(x, 3), round(y, 3)] for x, y in lap],
               "fillets": fr}


def build_spacer_body(pb, name, az, zt, h):
    b = pb.body(name, pd.azimuth(az))
    s0, s1, ht = SPACER
    sk = pb.sketch(b, "BlockProfile", "XY", pd.off(0, 0, zt))
    pb.poly(sk, [(s0, -ht), (s1, -ht), (s1, ht), (s0, ht)], "b", ("s", "t"))
    pb.pad(b, sk, h, "Block")
    rods = [(ROD_ST[0], -ROD_ST[1]), (ROD_ST[0], ROD_ST[1])]
    sk = pb.sketch(b, "RodCentres", "XY", pd.off(0, 0, zt + h))
    ext5.circles(pb, sk, rods, ROD_HOLE, "r")
    pb.hole(b, sk, ROD_HOLE, "RodHoles", depth=h + 1.0)
    excl = hole_excl(rods)
    fr = {}
    if fillets_on():
        pb.doc.recompute()
        _, fr["break_edges"], fr["break_log"] = chain(pb, b, b.Tip, "spacer/break", "EdgeBreak", break_planner(excl, zt + 0.01, zt + h + 1.0))
        _, fr["chamfer_edges"], fr["chamfer_log"] = chain(pb, b, b.Tip, "spacer/chamfer", "BedChamfer", bed_chamfer_planner(zt))
        if "spacer/sharp" not in EDGE_CACHE:
            sh = b.Tip.Shape.copy()
            sh.Placement = pd._App().Placement()
            EDGE_CACHE["spacer/sharp"] = sharp_count(sh, excl, zt + 0.7, zt + h + 1.0)
        fr["sharp"] = EDGE_CACHE["spacer/sharp"]
    return b, {"z": [zt, zt + h], "fillets": fr}


def bed_fit(sol, flip=True):
    """Best spin about the vertical for the 360 x 360 bed; extents from a 0.2 mm tessellation."""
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

HARDWARE = ["12 x M6 x 70 ISO 4762 + 12 x ISO 7089 M6 washer: cap bolts through plate and cap into the tower-head inserts (replace the 12 x M6 x 55); "
            "tip at z_S 1896.31, 6.2 engaged in the s 255 inserts (bore bottom 1894.5), 7.8 before the washer",
            "6 joints x 2 = 12 x M6 x 35 ISO 4762 + 12 x ISO 7089 washer + 12 x ISO 4032 M6 nut (captive in the cap-piece underside)",
            "6 x M8 threaded rod (4.8) 375 long (was 300, +75): 20 into the column cell bore (bottom z_S 1601.05), through the stop-face lock nut, spacer and plate, "
            "top 1976.0; 6 x ISO 7093 M8 washer + 6 x ISO 4032 M8 nut on the plate top (the stop-face lock nut and washer stay)"]
FBD = ["Tie loads are in the ring plane (tower tops held together). Cap pieces take them into the cap through the 4 cap bolts and into the column through "
       "the 2 M8 rods and the spacer; the plate is 47.16 above the stop face on both paths. The rod path closes the moment of that height in rod tension "
       "and spacer compression; the cap-bolt path adds it to the head inserts. Spacer: compression block under the rod preload, layers across the load, no "
       "print-added arm, PLA.",
       "Bridge U round the lobe: the tie force line (r about 265) is offset up to about 130 from the U legs: in-plane bending of a 15 x 40 band, plate "
       "in its stiff plane. A vertical gusset adds nothing in that plane; the outer rib adds handling stiffness out of plane. No gussets.",
       "Stacked laps: shear through 2 x M6 per joint, bridge plate clamped on the cap-piece plate; no print-added arm."]


def main():
    p = L.params()
    T = pd.load_module("tower")
    d = T.dims(p)
    zt = d["zt"]
    hcap = L.G(p, "tower.guide_cap")
    zcap = zt + hcap
    C = T.C
    dry = os.environ.get("TOP_TIE_DRY") == "1"
    out = {}
    only = os.environ.get("TOP_TIE_ONLY", "")
    designs = (("top_tie_cap", CAP_FEATS, "cap", list("abc")), ("top_tie_bridge", BRIDGE_FEATS, "bridge", [int(v) for v in LOBES]),
               ("top_tie_spacer", SPACER_FEATS, "spacer", list("abc")))
    for part, feats, design, keys in designs:
        if only and not only.startswith(design):
            continue
        if ":" in only:
            keys = [type(keys[0])(only.split(":")[1])]
        fmap = {f"{part}_{k}": feats for k in keys}
        pb = pd.PartBuild(part, fmap)
        pb.preflight({})

        def make(k):
            if design == "cap":
                return build_ring_body(pb, "cap", f"{part}_{k}", C.COL[k], zcap)
            if design == "bridge":
                return build_ring_body(pb, "bridge", f"{part}_{k}", float(k), zcap)
            return build_spacer_body(pb, f"{part}_{k}", C.COL[k], zt, hcap)
        stage(f"{part}: fillet search on a scratch Body")
        bs, _ = make(keys[0])
        bs.removeObjectsFromDocument()
        pb.doc.removeObject(bs.Name)
        pb.bodies.clear()
        pb.doc.recompute()
        info, shapes = {}, []
        for k in keys:
            stage(f"{part}_{k}: build")
            b, inf = make(k)
            pb.doc.recompute()
            sh = pd._baked(b.Shape)
            iid = f"{part}_{k}"
            pb.features[iid] = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
            inf["bed"] = bed_fit(sh)
            info[iid] = inf
            shapes.append((iid, sh))
            print(f"TOP_TIE_BODY {iid} valid {sh.isValid()} solids {len(sh.Solids)} volume {sh.Volume:.1f} bed {inf['bed']} fillets {inf['fillets']}", flush=True)
        if dry:
            out[part] = info
            continue
        stage(f"{part}: save")
        pb.save()
        bed = {i: v["bed"] for i, v in info.items()}
        i0 = info[shapes[0][0]]
        if design == "cap":
            face = "plate top (part flipped), rib up"
            feats_txt = ["plate %.0f on the top_guide cap top z_S %.2f to %.2f: band r %.0f to %.0f over tower azimuth +-%.2f, bump over the tower s %.0f to %.0f, t +-%.0f"
                         % (PLATE_T, zcap, zcap + PLATE_T, R_IN, R_OUT, i0["plan_half_deg"], BUMP[0], BUMP[1], BUMP[2]),
                         "outer rib %.0f x %.0f under the outer outline (z_S %.2f to %.2f); plan rounds r %.0f concave / r %.0f convex" % (RIB_W, RIB_D, zcap - RIB_D, zcap, ROUND_OUT[0], ROUND_OUT[1]),
                         "4 x D%.1f at the cap holes (s 255 / 276, t +-15): M6 x 70 + washer through plate and cap into the tower-head inserts" % M6_HOLE,
                         "2 x D%.1f at s %.0f, t +-%.0f for the M8 column rods (nut + ISO 7093 washer on the plate top), spacer below" % (ROD_HOLE, ROD_ST[0], ROD_ST[1]),
                         "lap ends at tower azimuth +-30: 2 x D6.6 at r %.0f / %.0f per end, captive M6 nut hex pockets AF %.1f x %.1f in the underside; bridges stack on top"
                         % (LAP_BOLT_R[0], LAP_BOLT_R[1], M6_NUT_AF, M6_NUT_D),
                         "fillets: r 5 rib / plate junctions (FilletJoinA), r 1 free underside outline (PlateBreak), 0.6 x 45 bed-face chamfer, r 1 breaks per face loop "
                         "(0.8 x 45 where refused); hole and nut-pocket mouths sharp"]
        elif design == "bridge":
            face = "plate top (part flipped), rib up"
            feats_txt = ["plate %.0f stacked on the cap-piece ends z_S %.2f to %.2f: band r %.0f to %.0f over lobe azimuth +-%.2f, U bulge round the lobe slot "
                         "(slot |u| %.0f, v %.2f; outer |u| %.0f, v %.2f)" % (PLATE_T, zcap + PLATE_T, zcap + 2 * PLATE_T, R_IN, R_OUT, i0["plan_half_deg"], SLOT[0], SLOT[1], BULGE[0], BULGE[1]),
                         "outer rib %.0f x %.0f under the outer outline to lobe azimuth +-%.2f (%.0f short of the cap-piece end face)" % (RIB_W, RIB_D, i0["rib_end_deg"], RIB_END_GAP),
                         "lap tabs at lobe azimuth +-30 rest on the cap-piece ends: 2 x D6.6 per end (M6 x 35 + washer into the captive nuts)",
                         "fillets: r 5 rib / plate junctions and rib ends (FilletJoinA), r 1 free underside outline (PlateBreak), 0.6 x 45 bed-face chamfer, r 1 breaks "
                         "per face loop (0.8 x 45 where refused); lap-hole mouths sharp"]
        else:
            face = "bottom (stop-face side)"
            feats_txt = ["block s %.0f to %.0f, t +-%.0f, z_S %.2f to %.2f (tower stop face to the plate underside, = tower.guide_cap %.2f)" % (SPACER[0], SPACER[1], SPACER[2], zt, zcap, hcap),
                         "2 x D%.1f through at s %.0f, t +-%.0f for the M8 column rods (over the stop-face lock-nut pockets)" % (ROD_HOLE, ROD_ST[0], ROD_ST[1]),
                         "r 1 breaks on the vertical and top edges, 0.6 x 45 on the bottom (bed) outline; bore mouths sharp"]
        L.export_part(part, shapes, {"module": "build_parts/pd_top_tie.py", "make": "printed PLA (top tie on the guide caps, Quinn 2026-12-13)", "material": "PLA",
                                     "print_placement": {i: dict(bed[i], face_on_bed=face) for i in bed},
                                     "features": feats_txt + ["print: PLA; spin and extents per instance in print_placement"],
                                     "hardware": HARDWARE, "fbd": FBD,
                                     "build_info": {i: {k: v for k, v in inf.items() if k != "bed"} for i, inf in info.items()}})
        out[part] = info
    print("TOP_TIE_BUILD_OK" if not dry else "TOP_TIE_DRY_OK", json.dumps({k: {i: v["bed"] for i, v in vv.items()} for k, vv in out.items()}), flush=True)


pd.run(main)
