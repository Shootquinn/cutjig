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
sys.path.insert(0, str(ROOT / "tests" / "probes"))
from overlap_rules import NAMED, TOL as OVERLAP_TOL, named_ok, placeholder_pair, quinn_shift  # noqa: E402
import leg_copy as LEG  # noqa: E402  (DN 63 (z): legs a and c read leg b's Quinn solids rotated)

POSES = ("load", "start", "capture_end", "park", "top_stop")
OUT = pathlib.Path(os.environ["STEP8_SWEEP_OUT"]) if os.environ.get("STEP8_SWEEP_OUT") else (pathlib.Path(os.environ["STEP8_OUT_DEV"]) / "step8_sweep.json" if os.environ.get("STEP8_OUT_DEV") else ROOT / "results" / "probes" / "step8_sweep.json")
QSTEP = ROOT / "research" / "quinn" / "sketch3d" / "out" / "jig3d_start.step"
DZ_LO, COARSE, FINE, PREFILTER, REFINE, WIN = -500.0, 10.0, 1.0, 40.0, 30.0, 10.0
PARTS = ("tie_segment", "top_bracket", "bottom_bracket", "roller_carrier", "descent_arm", "descent_post", "descent_pad", "cleat_block", "loadcell_seat", "loadcell_carrier",
         "fastener_heads")
# Step 8.75.6b item 1: the column and tower parts the 8.6.5 sweep left out are swept as static members against every moving part they can meet;
# the moving parts the records mark `moves: true` and the Quinn rigid movers (hood, motors) are the moving members.
ADDED_STATIC = ("anchor_block", "liftmotor", "top_guide", "jackscrew", "tower")
ADDED_MOVING = ("drill_ring", "stabilizer_ring", "link_pipe", "link_socket", "fastener_heads_mov")
NEAR_RECORD = 100.0      # an added pair is written to `pairs` when its least gap is under this (mm); every pair is in the coverage count
X = "abc"
G_MIN = 10.0             # mm, least gap in the sweep (suite SWEEP_GAP)


def named_exception(a, b, mn):
    """Step 8.75 D-S1/S2 (Design Note 63 (n), Sean): the bottom-bracket bolt heads to the anchor block and cover (S-1) and the jack screw to its ring pass hole and to the
    nut shoulder-screw heads (S-2) hold their measured gap under g_min as named exceptions. Any other pair under g_min stays an open failure."""
    if mn >= G_MIN:
        return None
    if a.startswith(("anchor_block_", "anchor_cover_")) and b.startswith("head_botbracket_"):
        fam = "S-1 bottom-bracket bolt heads to anchor block / cover"
    elif a.startswith("jackscrew_") and (b == "drill_ring" or b.startswith("head_nutscrew_")):
        fam = "S-2 jack screw to ring pass hole / nut shoulder-screw heads"
    else:
        return None
    return {"by": "Sean, DN 63 (n)", "family": fam, "gap_mm": round(mn, 3)}


def coverage_errors(pairs, required_static, required_moving):
    """Item 1 coverage assertion: every required part id appears in the pair list (as static or as moving); a part dropped from the pair list shows by name."""
    have_s = {p[1] for p in pairs}
    have_m = {p[2] for p in pairs}
    return [f"{i}: static member absent from the swept pair list" for i in sorted(required_static) if i not in have_s] +            [f"{i}: moving member absent from the swept pair list" for i in sorted(required_moving) if i not in have_m]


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


def sweep(static, moving, dz_hi, dz_lo=DZ_LO, prefilter=PREFILTER, refine=REFINE, ovl_only=False):
    """Least distance static | moving translated by dz over dz in [dz_lo, dz_hi]; returns (min, dz_at_min, measured, samples, overlap_mm3, overlap_dz).
    Step 8.75 (DN 63 (r)): every exactly measured sample at distance 0 also reads the common volume (distToShape reads 0 for a contact and for an overlap alike);
    overlap_mm3 is the largest common volume seen and overlap_dz the offset where it occurred. ovl_only: the pair is sought for overlap alone (our part against a Quinn
    solid, no gap rule): a sample is measured exactly only when the two boxes meet, `min` then reads a box gap (a lower bound) where nothing was measured."""
    sb, mb = bb(static), bb(moving)
    cache, ov = {}, {}

    def at(dz, exact_only=False):
        gap = box_gap(sb, [mb[0], mb[1], mb[2] + dz, mb[3], mb[4], mb[5] + dz])
        if gap > prefilter and (not exact_only or (ovl_only and gap > 1e-6)):
            return gap, False
        if dz not in cache:
            m = moving.copy()
            m.translate(App.Vector(0, 0, dz))
            cache[dz] = static.distToShape(m)[0]
            if cache[dz] < 1e-6:
                ov[dz] = static.common(m).Volume
        return cache[dz], True

    n = int(round((dz_hi - dz_lo) / COARSE))
    grid = [dz_lo + k * COARSE for k in range(n + 1) if dz_lo + k * COARSE < dz_hi - 1e-9] + [dz_hi]      # Step 8.75.6b: the grid stops at dz_hi (it ran to 140.0, 4.84 past top_stop)
    vals = [at(z) for z in grid]
    best = min((v for v, _ in vals))
    arg = grid[[v for v, _ in vals].index(best)]
    measured = sum(1 for _, ok in vals if ok)
    for z, (v, _) in zip(grid, vals):
        if v > refine:
            continue
        k = -int(WIN)
        while k <= WIN:
            zz = z + k * FINE
            if dz_lo <= zz <= dz_hi:
                d, ok = at(round(zz, 4), True)
                measured += 1
                if d < best:
                    best, arg = d, round(zz, 4)
            k += 1
    odz = max(ov, key=ov.get) if ov else 0.0
    return best, arg, measured, len(grid), (ov[odz] if ov else 0.0), odz


def main():
    t0 = time.time()
    p = L.params()
    dz_hi = 130.0 + L.park_dz(p)
    quinn = {ps: LEG.apply_json(L.quinn(ps)) for ps in POSES}      # DN 63 (z) named exception
    ring = {ps: quinn[ps]["ring"]["bbox"][2] - quinn["start"]["ring"]["bbox"][2] for ps in POSES}
    shapes, load_ids = {}, {}
    for pid in PARTS + ADDED_STATIC + ADDED_MOVING:
        if (L.STEP_DIR / f"{pid}.step").exists():
            ls = load_part(pid)
            load_ids[pid] = sorted(ls)
            shapes.update(ls)
    qdoc = App.newDocument("sw_quinn")
    Import.insert(str(QSTEP), qdoc.Name)
    qshape = {o.Label.split("|")[0]: o.Shape.copy() for o in qdoc.Objects if o.TypeId == "Part::Feature" and o.Shape.Solids}

    LEG.apply_shapes(qshape, App)                                      # DN 63 (z) named exception
    cs = L.G(p, "loadcell.cell_shift")
    for oid in list(qshape):                  # Quinn draws the cell and its foot unshifted; the build has them loadcell.cell_shift outboard (DN 63 (j)); the Quinn STEP is read only
        v = quinn_shift(oid, cs)
        if v:
            qshape[oid].translate(App.Vector(v[0], v[1], 0.0))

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
        # Quinn's loadcell_x and loadcell_foot_x are paired in the overlap section below, moved loadcell.cell_shift outboard to where the build has them (DN 63 (r))
        for mv in (f"top_bracket_{x}", f"bottom_bracket_{x}", f"roller_carrier_{x}"):
            if mv not in shapes:
                notes.append(f"{mv}: no built solid")
                continue
            for t in targets:
                if t in shapes:
                    add("bracket", t, mv, shapes[t], shapes[mv])
    # Step 8.75.6b item 1: added static members (anchor block and cover, lift motor, top guide, jack screw, tower) against every moving member
    static_ids = sorted(i for pid in ADDED_STATIC for i in load_ids.get(pid, []))
    moving_ids = [f"{b}_{x}" for b in ("top_bracket", "bottom_bracket", "roller_carrier") for x in X]
    moving_ids += [i for pid in ADDED_MOVING for i in load_ids.get(pid, [])]
    moving_shapes = {i: shapes[i] for i in moving_ids if i in shapes}
    for oid in ["hood_23c"] + [f"{b}_{x}" for b in ("motor23", "motor17") for x in X]:
        if oid in qshape and q_rigid_moving(oid):
            moving_shapes[oid] = qshape[oid]
    for sid in static_ids:
        for mid, msh in moving_shapes.items():
            add("added", sid, mid, shapes[sid], msh)
    required_static = set(static_ids)
    required_moving = set(moving_shapes)
    out, least = [], {}
    n_added = 0
    only = bool(os.environ.get("STEP8_SWEEP_OVERLAP_ONLY"))      # quick run of the overlap section alone (scratch output; the record run leaves this unset)
    if only:
        pairs = []
    for kind, a, b, sa, sb_ in pairs:
        mn, arg, meas, n, ovv, odz = sweep(sa, sb_, dz_hi)
        rec = {"kind": kind, "static": a, "moving": b, "min": round(mn, 3), "dz_at_min": arg, "measured": meas, "samples": n, "overlap_mm3": round(ovv, 3)}
        if ovv >= OVERLAP_TOL:
            rec["overlap_dz"] = odz
        exc = named_exception(a, b, mn)
        if exc:
            rec["exception"] = exc
        if kind == "added":
            n_added += 1
            for pid, ids in load_ids.items():
                if pid in ADDED_STATIC and a in ids and (pid not in least or mn < least[pid]["min"]):
                    least[pid] = {"min": round(mn, 3), "static": a, "moving": b, "dz_at_min": arg}
            if mn >= NEAR_RECORD:
                continue
        out.append(rec)
        print("SWEEP %s | %s min %.2f at dz %.1f (%d measured) %.1f s" % (a, b, mn, arg, meas, time.time() - t0), flush=True)
    # Step 8.75 (DN 63 (r)): our parts against Quinn's solids. The sweep above pairs a Quinn solid only when it moves with the ring; a Quinn fixed solid (load cell,
    # foot, clamps) was never a pair, and the carrier / cell pair is static against static. distToShape reads 0 for a contact and for an overlap alike, so each
    # pair here reads the common volume. Quinn solids a built part replaces (overlap_rules.PLACEHOLDER) are skipped; every other pair must read under 1 mm3.
    built = {}
    for fp in sorted(L.STEP_DIR.glob("*.step")):
        pid = fp.stem
        if pid == "jig_assembly":      # the assembly STEP replaces part shapes by label (collet alternates on the park row); it is not a part
            continue
        mp = L.META_DIR / f"{pid}.json"
        mv = bool(json.loads(mp.read_text(encoding="utf-8")).get("moves")) if mp.exists() else False
        ls = {i: shapes[i] for i in load_ids[pid]} if pid in load_ids else load_part(pid)
        for i, sh in ls.items():
            built[i] = (sh, mv)
    shadow = set(built) & set(quinn["start"])
    qstat = sorted(o for o in qshape if o in quinn["start"] and o not in shadow and q_static(o))
    qmov = sorted(o for o in qshape if o in quinn["start"] and o not in shadow and not q_static(o) and q_rigid_moving(o))
    for o in sorted(set(qshape) & set(quinn["start"]) - shadow - set(qstat) - set(qmov)):
        notes.append(f"{o}: Quinn solid changes shape with the pose, not paired for overlap")
    named_ids = set(NAMED)
    ovl_pairs, n_ovl = [], 0

    def ovl_pair(kind, a, b, sa, sb_, lo, hi, pf, rf):
        mn, arg, meas, n, ovv, odz = sweep(sa, sb_, hi, lo, pf, rf, True)
        rec = {"kind": kind, "static": a, "moving": b, "min": round(mn, 3), "dz_at_min": arg, "overlap_mm3": round(ovv, 3), "overlap_dz": odz}
        return rec

    boxes = {i: bb(sh) for i, (sh, _) in built.items()}
    qboxes = {o: bb(qshape[o]) for o in qshape}
    for i, (sh, mv) in sorted(built.items()):
        for o in qstat:
            if placeholder_pair(i, o) and (i, o) not in named_ids:
                continue
            if mv:        # our moving part swept against Quinn's fixed solid
                lo, hi = DZ_LO, dz_hi
                if box_gap(qboxes[o], [boxes[i][0], boxes[i][1], boxes[i][2] + lo, boxes[i][3], boxes[i][4], boxes[i][5] + hi]) > 1e-6:
                    continue
                n_ovl += 1
                rec = ovl_pair("quinn_static_vs_moving_part", o, i, qshape[o], sh, lo, hi, 0.0, 10.0)
            else:
                if box_gap(qboxes[o], boxes[i]) > 1e-6 and (i, o) not in named_ids:
                    continue
                n_ovl += 1
                rec = ovl_pair("quinn_static", o, i, qshape[o], sh, 0.0, 0.0, 0.0, 0.0)
            if (i, o) in named_ids:
                rec["quinn_volume_mm3"] = round(qshape[o].Volume, 3)
            if rec["overlap_mm3"] > 0.01 or (i, o) in named_ids:
                ovl_pairs.append(rec)
        for o in qmov:    # Quinn's rigid mover swept against our fixed part
            if mv or placeholder_pair(i, o):
                continue
            if box_gap([qboxes[o][0], qboxes[o][1], qboxes[o][2] + DZ_LO, qboxes[o][3], qboxes[o][4], qboxes[o][5] + dz_hi], boxes[i]) > 1e-6:
                continue
            n_ovl += 1
            rec = ovl_pair("quinn_mover", i, o, sh, qshape[o], DZ_LO, dz_hi, 0.0, 10.0)
            if rec["overlap_mm3"] > 0.01:
                ovl_pairs.append(rec)
        print("OVL %s %d recorded %.1f s" % (i, len(ovl_pairs), time.time() - t0), flush=True)
    # known-bad control: a copy of the carrier moved 5 down must overlap the load cell through the same pair path
    cc = built["loadcell_carrier_a"][0].copy()
    cc.translate(App.Vector(0, 0, -5.0))
    ctl = ovl_pair("control", "loadcell_a", "loadcell_carrier_a_down5", qshape["loadcell_a"], cc, 0.0, 0.0, 0.0, 0.0)
    ctl_rec = {"pair": "loadcell_a | loadcell_carrier_a moved 5 down", "overlap_mm3": ctl["overlap_mm3"], "fired": ctl["overlap_mm3"] >= OVERLAP_TOL}
    if not ctl_rec["fired"]:
        raise RuntimeError("OVERLAP_CONTROL_FAIL: the carrier copy moved 5 down read %.3f mm3 against the load cell" % ctl["overlap_mm3"])
    print("OVERLAP_CONTROL fired: %.0f mm3" % ctl["overlap_mm3"], flush=True)
    open_ovl = [f"{r_['static']}|{r_['moving']}" for r_ in out if r_.get("overlap_mm3", 0.0) >= OVERLAP_TOL]
    open_ovl += [f"{r_['static']}|{r_['moving']}" for r_ in ovl_pairs
                 if not named_ok(*((r_["moving"], r_["static"]) if r_["kind"] == "quinn_static" else (r_["static"], r_["moving"])), r_["overlap_mm3"], r_.get("quinn_volume_mm3"))]
    # coverage assertion and its zero control (a pair list with one part dropped must fire)
    cov = [] if only else coverage_errors(pairs, required_static, required_moving)
    dropped = next(iter(sorted(required_static)))
    zero = coverage_errors([p_ for p_ in pairs if p_[1] != dropped and p_[2] != dropped], required_static, required_moving)
    if cov:
        raise RuntimeError("COVERAGE_FAIL " + "; ".join(cov))
    if not only and (not zero or dropped not in zero[0]):
        raise RuntimeError("COVERAGE_ZERO_CONTROL_FAIL: dropping %s did not fire" % dropped)
    print("COVERAGE_OK %d static, %d moving, %d added pairs; zero control (%s dropped) fired: %s" % (len(required_static), len(required_moving), n_added, dropped, zero[0] if zero else ""), flush=True)
    data = {"sentinel": "SWEEP_OVERLAP" if open_ovl else ("SWEEP_PARTIAL" if only else "SWEEP_OK"), "run_started_epoch": t0, "dz_range": [DZ_LO, dz_hi], "coarse_mm": COARSE, "fine_mm": FINE, "prefilter_mm": PREFILTER,
            "deflection_mm": FINE / 2.0, "pairs": out, "overlap_pairs": ovl_pairs, "notes": notes,
            "coverage": {"overlap_control": ctl_rec, "overlap_pairs_measured": n_ovl, "open_overlap": open_ovl, "static_added": sorted(required_static), "moving_added": sorted(required_moving), "added_pairs_total": n_added, "added_pairs_recorded_under_mm": NEAR_RECORD,
                         "named_exceptions": sum(1 for r_ in out if "exception" in r_), "open_under_g_min": [f"{r_['static']}|{r_['moving']}" for r_ in out if r_["min"] < G_MIN and "exception" not in r_],
                         "least_gap_by_added_part": least, "zero_control": {"dropped": dropped, "fired": zero[0] if zero else ""}}}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=1), encoding="utf-8")
    if open_ovl:
        raise RuntimeError("OVERLAP_FAIL %d pair(s) share volume: %s" % (len(open_ovl), "; ".join(open_ovl[:10])))
    print("SWEEP_OK %d pairs %d overlap pairs measured %.1f s" % (len(out), n_ovl, time.time() - t0), flush=True)


try:
    main()
except BaseException:
    import traceback
    traceback.print_exc()
    print("SWEEP_FAIL", flush=True)
