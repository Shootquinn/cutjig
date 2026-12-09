"""Step 8.6.5 swept-clearance probe (Designer gate FIX 4; T-140). Run under freecadcmd from the repo root:
    freecadcmd tests/probes/probe_step8_sweep.py
Read-only on output/step8/*.step. The main probe measures five poses (load, start, capture_end, park, top_stop); the closest approaches of the moving group
sit between them (bridge arc 2 to hood_23c at dz -210, bottom bracket to the cell carrier, top bracket to the arm and pad). This probe sweeps the lift offset dz
from -500 to 130 + park_dz (top_stop) for the moving-against-static pairs below and writes results/probes/step8_sweep.json (sentinel SWEEP_OK).

Method. One body moves rigidly by dz, the other is fixed; distance(dz) is the exact distToShape. distance is 1-Lipschitz in dz (a translation of dz changes any
distance by at most |dz|), so a sample grid of step h misses the true minimum by at most h / 2.
  coarse pass: h = 10 mm over the full range; a sample whose bounding boxes are more than PREFILTER (40 mm) apart is not measured, its box gap (a lower bound
               on the distance) stands in;
  fine pass:   every coarse sample within REFINE (30 mm) of contact is re-sampled at h = 1 mm over +-10 mm around it (the Lipschitz bound shows a coarse sample
               30 mm out can fall to 20 at a neighbouring 10 mm step, so the window loses nothing below 10).
The recorded `min` is the least value seen (exact where measured); `deflection` = 0.5 mm (fine step / 2): the true minimum is at least min - deflection.
Moving Quinn solids (hood_23c, motor23_x, motor17_x) ride rigidly with Quinn's ring: accepted only when their per-pose offsets equal the ring's at all five poses."""
import json
import math
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(os.getcwd())
sys.path.insert(0, str(ROOT / "build_parts"))
import FreeCAD as App  # noqa: E402
import Import  # noqa: E402
import step8lib as L  # noqa: E402

POSES = ("load", "start", "capture_end", "park", "top_stop")
OUT = pathlib.Path(os.environ["STEP8_OUT_DEV"]) / "step8_sweep.json" if os.environ.get("STEP8_OUT_DEV") else ROOT / "results" / "probes" / "step8_sweep.json"
QSTEP = ROOT / "research" / "quinn" / "sketch3d" / "out" / "jig3d_start.step"
DZ_LO, COARSE, FINE, PREFILTER, REFINE, WIN = -500.0, 10.0, 1.0, 40.0, 30.0, 10.0
PARTS = ("tie_segment", "top_bracket", "bottom_bracket", "roller_carrier", "descent_arm", "descent_post", "descent_pad", "cleat_block", "loadcell_seat", "loadcell_carrier",
         "fastener_heads")
X = "abc"


def load_part(pid):
    doc = App.newDocument("sw_" + pid)
    Import.insert(str(L.STEP_DIR / f"{pid}.step"), doc.Name)
    return {o.Label: o.Shape.copy() for o in doc.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids}


def box_gap(a, b):
    d = [max(0.0, max(a[k], b[k]) - min(a[k + 3], b[k + 3])) for k in range(3)]
    return math.sqrt(sum(v * v for v in d))


def bb(sh):
    b = sh.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


def sweep(static, moving, dz_hi):
    """Least distance static | moving translated by dz over dz in [DZ_LO, dz_hi]; returns (min, dz_at_min, measured, samples)."""
    sb, mb = bb(static), bb(moving)
    cache = {}

    def at(dz, exact_only=False):
        gap = box_gap(sb, [mb[0], mb[1], mb[2] + dz, mb[3], mb[4], mb[5] + dz])
        if gap > PREFILTER and not exact_only:
            return gap, False
        if dz not in cache:
            m = moving.copy()
            m.translate(App.Vector(0, 0, dz))
            cache[dz] = static.distToShape(m)[0]
        return cache[dz], True

    n = int(round((dz_hi - DZ_LO) / COARSE))
    grid = [DZ_LO + k * COARSE for k in range(n + 1)] + [dz_hi]
    vals = [at(z) for z in grid]
    best = min((v for v, _ in vals))
    arg = grid[[v for v, _ in vals].index(best)]
    measured = sum(1 for _, ok in vals if ok)
    for z, (v, _) in zip(grid, vals):
        if v > REFINE:
            continue
        k = -int(WIN)
        while k <= WIN:
            zz = z + k * FINE
            if DZ_LO <= zz <= dz_hi:
                d, ok = at(round(zz, 4), True)
                measured += 1
                if d < best:
                    best, arg = d, round(zz, 4)
            k += 1
    return best, arg, measured, len(grid)


def main():
    t0 = time.time()
    p = L.params()
    dz_hi = 130.0 + L.park_dz(p)
    quinn = {ps: L.quinn(ps) for ps in POSES}
    ring = {ps: quinn[ps]["ring"]["bbox"][2] - quinn["start"]["ring"]["bbox"][2] for ps in POSES}
    shapes = {}
    for pid in PARTS:
        if (L.STEP_DIR / f"{pid}.step").exists():
            shapes.update(load_part(pid))
    qdoc = App.newDocument("sw_quinn")
    Import.insert(str(QSTEP), qdoc.Name)
    qshape = {o.Label.split("|")[0]: o.Shape.copy() for o in qdoc.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids}

    def q_rigid_moving(oid):
        try:
            for ps in POSES:
                b0, b1 = quinn["start"][oid]["bbox"], quinn[ps][oid]["bbox"]
                if abs((b1[2] - b0[2]) - ring[ps]) > 1e-3 or any(abs(b0[k] - b1[k]) > 1e-3 for k in (0, 1, 3, 4)):
                    return False
            return True
        except KeyError:
            return False

    def q_static(oid):
        try:
            return all(abs(quinn[ps][oid]["bbox"][2] - quinn["start"][oid]["bbox"][2]) < 1e-3 and abs(quinn[ps][oid]["bbox"][5] - quinn["start"][oid]["bbox"][5]) < 1e-3
                       for ps in POSES)
        except KeyError:
            return False

    pairs, notes = [], []

    def add(kind, a, b, sa, sb_):
        pairs.append((kind, a, b, sa, sb_))

    # bridge arcs (static) against the moving Quinn motors and hood
    for arc in ("tie_seg_2", "tie_seg_5", "tie_seg_8"):
        for oid in ["hood_23c"] + [f"{b}_{x}" for b in ("motor23", "motor17") for x in X]:
            if oid not in qshape:
                notes.append(f"{oid}: no Quinn solid")
            elif not q_rigid_moving(oid):
                notes.append(f"{oid}: does not ride rigidly with Quinn's ring, not swept")
            elif arc in shapes:
                add("bridge", arc, oid, shapes[arc], qshape[oid])
    # moving brackets and roller carrier against the static arm, pad, cleat block, seat, carrier, nut stacks and Quinn cell
    for x in X:
        targets = [f"descent_arm_{x}", f"descent_post_{x}", f"descent_pad_{x}", f"cleat_block_{x}", f"loadcell_seat_{x}", f"loadcell_carrier_{x}"] + \
                  [i for i in shapes if i.startswith((f"head_cleat_{x}_", f"nut_cleat_{x}_", f"head_post_{x}_"))]
        # Quinn's loadcell_x and loadcell_foot_x are not swept: the cell moved 41 mm outboard (DN 63 (j)) and his solids sit where it no longer is; the built seat and carrier stand for it
        for mv in (f"top_bracket_{x}", f"bottom_bracket_{x}", f"roller_carrier_{x}"):
            if mv not in shapes:
                notes.append(f"{mv}: no built solid")
                continue
            for t in targets:
                if t in shapes:
                    add("bracket", t, mv, shapes[t], shapes[mv])
    out = []
    for kind, a, b, sa, sb_ in pairs:
        mn, arg, meas, n = sweep(sa, sb_, dz_hi)
        out.append({"kind": kind, "static": a, "moving": b, "min": round(mn, 3), "dz_at_min": arg, "measured": meas, "samples": n})
        print("SWEEP %s | %s min %.2f at dz %.1f (%d measured) %.1f s" % (a, b, mn, arg, meas, time.time() - t0), flush=True)
    data = {"sentinel": "SWEEP_OK", "run_started_epoch": t0, "dz_range": [DZ_LO, dz_hi], "coarse_mm": COARSE, "fine_mm": FINE, "prefilter_mm": PREFILTER,
            "deflection_mm": FINE / 2.0, "pairs": out, "notes": notes}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print("SWEEP_OK %d pairs %.1f s" % (len(out), time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("SWEEP_FAIL", flush=True)
