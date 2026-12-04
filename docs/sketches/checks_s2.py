"""S2 checks S2-1 to S2-6 (contributor gameplan (sean) detail 1.2 table, lines 250-258; Design Notes 27).
Skeleton written at 1.2 (b) from the spec block s2_checks; fixtures (S2-x Z and B), STUB_EXPECT, STUB_CAUSE and SOURCES
come at 1.2 (c). Each check reads drawn patches located by gid in the plan figure and fails closed (cause "absent")
when a part it needs is not drawn, so it is red on the floor-only stub. Plan coordinates in mm; heights from check_stack
in z_A (S2-5b is a z premise and has no drawn z in plan).
S2-3 (1.2 (c)): the drawn pitch point is the midpoint of the heel edge of each pinion's toothed trapezoid (the outer of its
two edges across the radial direction; sketch_common.heel_point); the pinion is drawn as that trapezoid (toe to
pinion.r_heel, narrowing inward) plus its hub rectangle to the place r_out (K5 hub admission). 1.5 (c) fix pass
(Loftsman FIX 1 expression, Designer FIX 3 geometry): the drawn heel edge is the pinion blank back face (Gleason) at
R + a_p sin(gamma_p); pitch point = heel-edge midpoint radius - pinion.addendum sin(pinion.pitch_angle) (blank back face
to the heel pitch circle), at the gear pitch radius R within tol; drill and iris pinions.
1.2 (c) tables: STUB_EXPECT, STUB_CAUSE and SOURCES for check_sketch.py (run_sketch, --baseline s2).
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402

TOL = sc.TOL_Z


class Absent(Exception):
    pass


class Content(Exception):
    pass


def _fig_pose(ctx):
    pf = (ctx.spec.get("plan_figure") or {}).get("pose", "load")
    if pf not in ctx.figs:
        raise Absent(f"plan figure (pose {pf}) not built")
    return pf


def _pieces(ctx, fid):
    pose = _fig_pose(ctx)
    p = sc.pieces(ctx.figs[pose].axes[0], fid)
    if not p:
        raise Absent(f"{fid} not drawn")
    return p


def _centre(ctx, fid):
    return sc.centroid(_pieces(ctx, fid))


def _az(xy):
    return math.degrees(math.atan2(xy[1], xy[0])) % 360


def _cfg(ctx, cid):
    c = (ctx.spec.get("s2_checks") or {}).get(cid)
    if not c:
        raise Content(f"spec s2_checks has no {cid} block")
    return c


def _run(cid, fn, ctx):
    try:
        return fn(ctx)
    except Absent as e:
        return sc.result(cid, False, f"measured: none; {e}", cause="absent")
    except Content as e:
        return sc.result(cid, False, str(e), cause="content")


def _spacing_issues(name, azs, spacing, tol):
    out = []
    s = sorted(azs)
    for i in range(len(s)):
        d = (s[(i + 1) % len(s)] - s[i]) % 360
        if abs(d - spacing) > tol:
            out.append(f"{name} spacing {d:.2f} deg, want {spacing} +- {tol}")
    return out


def s2_1(ctx):
    """Azimuths from drawn centres: screws and pinions 120 deg apart, pinion = screw + phase (mod spacing)."""
    c = _cfg(ctx, "S2-1")
    sp, ph, tol = c["spacing_deg"], c["phase_deg"], c["tol_deg"]
    sa = {f: _az(_centre(ctx, f)) for f in c["screws"]}
    pa = {f: _az(_centre(ctx, f)) for f in c["pinions"]}
    issues = _spacing_issues("screw", list(sa.values()), sp, tol) + _spacing_issues("pinion", list(pa.values()), sp, tol)
    worst = 0.0
    for p, a in pa.items():
        for s, b in sa.items():
            d = ((a - b) % sp) - ph
            worst = max(worst, abs(d))
            if abs(d) > tol:
                issues.append(f"{p} - {s} = {(a - b) % 360:.2f} deg, phase mod {sp} off {ph} by {d:+.2f}")
    return sc.result("S2-1", not issues, sc._summ(issues) if issues else
                     f"screws {sorted(round(v, 2) for v in sa.values())}, pinions {sorted(round(v, 2) for v in pa.values())}, phase {ph} within {worst:.3f}",
                     measured=round(worst, 4), threshold=tol, n_issues=len(issues))


def _radius_of(polys):
    ex, ey = sc.extent_x(polys), sc.extent_z(polys)
    return max(ex[1] - ex[0], ey[1] - ey[0]) / 2


def s2_2(ctx):
    """Screws clear the keep-out: drawn screw centre radius - drawn nut flange radius - drawn keep-out radius >= g_min."""
    c = _cfg(ctx, "S2-2")
    ko = _radius_of(_pieces(ctx, "keepout"))
    issues, worst = [], None
    for s in c["screws"]:
        r = math.hypot(*_centre(ctx, s))
        nut = _radius_of(_pieces(ctx, s.replace("screw_", "nut_")))
        m = r - nut - ko
        worst = m if worst is None else min(worst, m)
        if m < c["g_min"] - sc.TOL_C:
            issues.append(f"{s}: {r:.2f} - {nut:.2f} - {ko:.2f} = {m:.2f} < {c['g_min']}")
    return sc.result("S2-2", not issues, sc._summ(issues) if issues else f"least margin {worst:.2f} mm over g_min {c['g_min']}",
                     measured=round(worst, 3), threshold=c["g_min"], n_issues=len(issues))


def s2_3(ctx):
    """Pinion mesh: each drawn pinion pitch point lies at the gear pitch radius (spec expression pitch_r) within tol; the
    gear must be drawn. Pitch point = heel-edge midpoint radius of the toothed trapezoid (the blank back face, at the
    placed azimuth) - heel_offset (spec expression pinion.addendum * sind(pinion.pitch_angle): blank back face to the heel
    pitch circle; Loftsman 1.5 (c) FIX 1, Designer 1.5 (c) FIX 3)."""
    c = _cfg(ctx, "S2-3")
    _pieces(ctx, c["gear"])
    pose = _fig_pose(ctx)
    want = check_stack.eval_expr(c["pitch_r"], ctx.P, {})
    off = check_stack.eval_expr(c["heel_offset"], ctx.P, {}) if c.get("heel_offset") else 0.0
    issues, worst, got = [], 0.0, {}
    for p in c["pinions"]:
        polys = _pieces(ctx, p)
        pl = ctx.stack["poses"][pose]["features"][p].get("place")
        if not pl:
            raise Content(f"S2-3: {p} has no place (no azimuth for the radial frame)")
        traps = [q for q in polys if len(q) == 4 and not sc._is_rect(q)]
        if not traps:
            issues.append(f"{p}: no toothed trapezoid drawn (no heel edge)")
            continue
        hp = sc.heel_point(traps[0], pl["theta"])
        if hp is None:
            issues.append(f"{p}: trapezoid has no edge pair across the radial direction (no heel edge)")
            continue
        r = math.hypot(*hp) - off   # heel edge = blank back face, off outboard of the heel pitch point
        got[p] = round(r, 3)
        worst = max(worst, abs(r - want))
        if abs(r - want) > c["tol"]:
            issues.append(f"{p}: pitch point r {r:.2f} vs gear pitch radius {want:.2f} (off {r - want:+.2f})")
    return sc.result("S2-3", not issues, sc._summ(issues) if issues else f"pitch points {got} at the gear pitch radius {want:.2f} within {worst:.3f}",
                     measured=round(worst, 4), threshold=c["tol"], n_issues=len(issues))


def s2_4(ctx):
    """Nominal coaxiality: drawn centres of drill tube, datum B mark, ring and gear coincide within tol."""
    c = _cfg(ctx, "S2-4")
    cen = {}
    for f in c["rows"]:
        P = _pieces(ctx, f)
        ex, ey = sc.extent_x(P), sc.extent_z(P)
        cen[f] = ((ex[0] + ex[1]) / 2, (ey[0] + ey[1]) / 2)
    ref = cen[c["rows"][0]]
    issues, worst = [], 0.0
    for f, xy in cen.items():
        d = math.hypot(xy[0] - ref[0], xy[1] - ref[1])
        worst = max(worst, d)
        if d > c["tol"]:
            issues.append(f"{f} centre ({xy[0]:.2f}, {xy[1]:.2f}) is {d:.2f} from {c['rows'][0]}")
    return sc.result("S2-4", not issues, sc._summ(issues) if issues else f"{len(cen)} centres within {worst:.3f} mm",
                     measured=round(worst, 4), threshold=c["tol"], n_issues=len(issues))


def _outline(ctx, fid):
    """Plan outline of a drawn row (sketch_common.plan_outline: the spec footprint that contains the drawn part, K8);
    the drawn pieces when the row has no plan basis. Absent when the row is not drawn."""
    P = _pieces(ctx, fid)
    o = sc.plan_outline(ctx, {r["id"]: r for r in ctx.spec["features"]}[fid], _fig_pose(ctx))
    return o or ("polys", P, True)


def s2_5a(ctx):
    """Operator sector free in plan of every fixed part at all z (K7 F: overlap <= 0.01 mm2 and distance > 0.05).
    1.2 (c): the drawn sector (K8 holds it equal to the spec wedge) against each fixed part's plan outline (the spec
    footprint containing the drawn part, K8 plan_extent), so a part drawn narrower than its footprint cannot pass."""
    c = _cfg(ctx, "S2-5a")
    S = ("polys", _pieces(ctx, c["sector"]), True)
    issues, worst = [], None
    for f in c["fixed"]:
        d, a = sc.outline_measure(S, _outline(ctx, f), sc.TOL_C)
        worst = d if worst is None else min(worst, d)
        if a > sc.TOL_AREA or d <= sc.TOL_C:
            issues.append(f"{c['sector']}|{f}: distance {d:.3f}, overlap {a:.3f} mm2")
    return sc.result("S2-5a", not issues, sc._summ(issues) if issues else f"{len(c['fixed'])} fixed parts clear of the sector, least {worst:.2f} mm",
                     measured=None if worst is None else round(worst, 3), threshold="F", n_issues=len(issues))


def moving_parts(spec):
    """S2-5b premise set (Topologist 1.2 (e) FIX TP1.2-3): every row with moves: true that is not a reference row and not
    of a line kind (sketch_common.NO_AREA_KINDS). A hand list is refused: the set is read from the spec."""
    return [r["id"] for r in spec.get("features", [])
            if r.get("moves") and not r.get("reference") and r.get("kind") not in sc.NO_AREA_KINDS]


def s2_5b(ctx):
    """Premise of the S2-5a relief: at the load pose every moving row (moving_parts) whose plan outline enters the drawn
    sector has its lowest z (check_stack, z_A) at least g_min above the top of operator.hand_band."""
    c = _cfg(ctx, "S2-5b")
    if c.get("parts") != "moves":
        raise Content("S2-5b: spec parts must be 'moves' (every moving row; a hand list misses rows, TP1.2-3)")
    S = ("polys", _pieces(ctx, c["sector"]), True)
    top = ctx.P.get(c["band"])[1]
    feats = ctx.stack["poses"][c["pose"]]["features"]
    issues, worst, n, least = [], None, 0, None
    for f in moving_parts(ctx.spec):
        if f not in feats or "z_min" not in feats[f]:
            continue
        if sc.outline_measure(S, _outline(ctx, f), sc.TOL_C)[1] <= sc.TOL_AREA:
            continue
        n += 1
        z = check_stack.from_shop_floor(feats[f]["z_min"], ctx.P)
        m = z - top
        if worst is None or m < worst:
            worst, least = m, f
        if m < c["g_min"] - sc.TOL_C:
            issues.append(f"{f}: lowest z {z:.2f} z_A, {m:.2f} above the hand band top {top}, need {c['g_min']}")
    if n == 0:
        raise Content("S2-5b: no moving part enters the drawn sector (premise untested)")
    return sc.result("S2-5b", not issues, sc._summ(issues) if issues else f"{n} moving parts in the sector, least {worst:.2f} mm above the hand band ({least})",
                     measured=round(worst, 3), threshold=c["g_min"], n_issues=len(issues))


def s2_6(ctx):
    """Member seats: each member's drawn outline lies inside its seat's drawn pieces (contained within tol; plate pieces
    exclude the column notches); a member seated on the frame also clears the plate by notch_clear."""
    c = _cfg(ctx, "S2-6")
    issues = []
    for m, seat in c["seats"].items():
        M, S = _pieces(ctx, m), _pieces(ctx, seat)
        area = sum(sc.poly_area(p) for p in M)
        on = sum(sc.overlap_area(p, q) for p in M for q in S if len(q) >= 3)
        if area - on > sc.TOL_AREA + c["tol"] * 1e-3 * area:
            issues.append(f"{m}: {area - on:.2f} mm2 of {area:.2f} outside {seat}")
        if seat != "base_plate":
            plate = _pieces(ctx, "base_plate")
            d = min(sc.min_distance(p, q) for p in M for q in plate if len(q) >= 3)
            if d < c["notch_clear"] - c["tol"]:
                issues.append(f"{m}: {d:.2f} from the plate edge in the notch, want {c['notch_clear']}")
    return sc.result("S2-6", not issues, sc._summ(issues) if issues else f"{len(c['seats'])} members seated",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def _wrap(d):
    return (d + 180.0) % 360.0 - 180.0


def s2_7(ctx):
    """2.R R1 (Design Note 46 D5 B; Step 2 R2-10): the descent pad set. One pad row per member, as many as the count key
    (frame_upper.stop_pad_count); each pad azimuth key entry follows the rule angle[k] + offset x side[k] (jackscrew.angle,
    descent.pad_offset_deg, guide.rail_side: the pad on the member face away from the operator sector, Designer 2.R R0 1.1); each drawn
    pad centroid sits at its key azimuth; the axis lies inside the triangle of the drawn pad centroids (premise of 'closes
    by geometry': the over-run reaction of the three pads brackets the axis). The sector itself is S2-5a (pads in its list)."""
    c = _cfg(ctx, "S2-7")
    P = ctx.P
    tol = float(c.get("tol_deg", 0.1))
    pads = c["pads"]
    issues = []
    n = int(round(P.get(c["count"])))
    if len(pads) != n:
        issues.append(f"{len(pads)} pad row(s) against {c['count']} {n}")
    th, ang, side, off = list(P.get(c["theta"])), list(P.get(c["angle"])), list(P.get(c["side"])), P.get(c["offset"])
    cents = []
    for fid, k in pads.items():
        rule = (ang[k] + off * side[k]) % 360
        if abs(_wrap(th[k] - rule)) > tol:
            issues.append(f"{fid}: {c['theta']}[{k}] {th[k]:g} against the rule {c['angle']}[{k}] + {c['offset']} x {c['side']}[{k}] = {rule:g}")
        xy = _centre(ctx, fid)
        a = _az(xy)
        if abs(_wrap(a - th[k])) > tol:
            issues.append(f"{fid}: drawn centroid azimuth {a:.2f} against {c['theta']}[{k}] {th[k]:g}")
        cents.append(xy)
    inside = None
    if len(cents) == 3 and len(pads) == n:
        cr = [(cents[(i + 1) % 3][0] - cents[i][0]) * (0 - cents[i][1]) - (cents[(i + 1) % 3][1] - cents[i][1]) * (0 - cents[i][0]) for i in range(3)]
        inside = all(v > 0 for v in cr) or all(v < 0 for v in cr)
        if not inside:
            issues.append("axis outside the triangle of the drawn pad centroids (the pad set does not close by geometry)")
    return sc.result("S2-7", not issues, sc._summ(issues) if issues else
                     f"{len(pads)} pads at " + ", ".join(f"{fid} {th[k]:g}" for fid, k in pads.items()) + " on the rule and drawn there; axis inside the pad triangle",
                     measured=None, threshold=tol, n_issues=len(issues))


def accepted_s1_mass_report(ctx):
    """1.3 (h) r2 (Loftsman LF1.3-3): s1_mass_report_r<k>.json of the latest accepted, unsuperseded S1 record in the records
    directory (ctx.records_dir, default docs/sketches/; --docs-dir), so the S2 tip force follows the S1 revision Sean
    accepted. Missing report: an error naming the path."""
    import json
    d = Path(getattr(ctx, "records_dir", None) or Path(__file__).resolve().parent)
    best = None
    for q in d.glob("s1_checks_r*.json"):
        rec = json.loads(q.read_text(encoding="utf-8"))
        if rec.get("accepted") and rec.get("superseded_by") is None:
            k = int(q.stem.rsplit("_r", 1)[1])
            best = k if best is None or k > best else best
    if best is None:
        raise FileNotFoundError(f"no accepted S1 record in {d}")
    path = d / f"s1_mass_report_r{best}.json"
    if not path.is_file():
        raise FileNotFoundError(f"accepted S1 r{best} has no mass report {path}")
    # 1.4 P0f (Loftsman P0L FIX 3): the S1 record resolved here is a certifier of the S2 record, and the report read
    # through it a certifier file; run_sketch writes both into deps, so --stale names S2 when either changes.
    if not hasattr(ctx, "certifiers"):
        ctx.certifiers = {}
    ctx.certifiers["s1"] = d / f"s1_checks_r{best}.json"
    if not hasattr(ctx, "certifier_files"):
        ctx.certifier_files = {}
    ctx.certifier_files["s1"] = sorted(set(ctx.certifier_files.get("s1") or []) | {path})
    return path


def reported(ctx):
    """Drawn reported values for the summary (no threshold, never asserted). Outline extents over parts only: rows with
    reference: true and line kinds are out (Designer M1 r1 ruling 3, Loftsman LF1.2-5). Rows: (quantity, value, basis)."""
    pose = _fig_pose(ctx)
    ax = ctx.figs[pose].axes[0]
    rows = {r["id"]: r for r in ctx.spec["features"]}
    feats = ctx.stack["poses"][pose]["features"]
    parts = [f for f, r in rows.items() if not r.get("reference") and r.get("kind") not in sc.NO_AREA_KINDS and sc.pieces(ax, f)]
    plate_bottom = feats["base_plate"]["z_min"]   # parts standing on the plate or on the frame top in the notch

    def ext(ids):
        b = sc.bbox([p for f in ids for p in sc.pieces(ax, f)])
        return f"x {b[0]:.2f} to {b[1]:.2f}, y {b[2]:.2f} to {b[3]:.2f}"
    above = [f for f in parts if f not in ("base_plate", "base_frame") and feats.get(f, {}).get("z_min", -1e9) >= plate_bottom - sc.TOL_Z]
    out = [("Outline extents, every drawn part (reference rows excluded: " + ", ".join(f for f, r in rows.items() if r.get("reference")) + ")",
            ext(parts), "MEASURED (drawn pieces)"),
           ("Outline extents, parts above the plate", ext(above), "MEASURED (drawn pieces)")]
    # highest point over parts at every pose (check_stack, reference rows out)
    ref = [f for f, r in rows.items() if r.get("reference")]
    for pid, pr in ctx.stack["poses"].items():
        tops = [(v["z_max"], k) for k, v in pr["features"].items() if k not in ref and "z_max" in v]
        z, k = max(tops)
        out.append((f"Highest point over parts, {pid}", f"{z:.2f} z_S ({k})", "MEASURED (check_stack)"))
    # tight spots
    # 1.5 (d): the drill pinion toe against the back cap OD (handoff H3) and the pinion against its support box
    cap = _outline(ctx, "back_cap")
    toe = min(sc.outline_measure(_outline(ctx, p), cap, sc.TOL_C)[0] for p in ("pinion_a", "pinion_b", "pinion_c"))
    box = min(sc.outline_measure(_outline(ctx, f"pinion_{s}"), _outline(ctx, f"support_box_{s}"), sc.TOL_C)[0] for s in ("a", "b", "c"))
    toe = (toe, box)
    out.append(("Tight spot: drill pinion toe to the back cap OD; pinion to its support box (plan)", f"{toe[0]:.2f}; {toe[1]:.2f}",
                "MEASURED; circumscribed outline (pinion radial footprint) against the cap circle and the support-box footprint"))
    S = ("polys", _pieces(ctx, "operator_sector"), True)
    lm = min(sc.outline_measure(S, _outline(ctx, f), sc.TOL_C)[0] for f in ("liftmotor_a", "liftmotor_b"))
    lm_d = min(min(sc.min_distance(p, q) for p in _pieces(ctx, f) for q in S[1]) for f in ("liftmotor_a", "liftmotor_b"))
    out.append(("Tight spot: lift motors to the sector edge", f"{lm:.2f} (bound) / {lm_d:.2f} (drawn square)", "MEASURED: circumscribed outline (S2-5a) / drawn pieces"))
    # S2-5b strike list
    c = _cfg(ctx, "S2-5b")
    top = ctx.P.get(c["band"])[1]
    lf = ctx.stack["poses"][c["pose"]]["features"]
    strike = []
    for f in moving_parts(ctx.spec):
        if f in lf and "z_min" in lf[f] and sc.outline_measure(S, _outline(ctx, f), sc.TOL_C)[1] > sc.TOL_AREA:
            z = check_stack.from_shop_floor(lf[f]["z_min"], ctx.P)
            strike.append((z - top, f, lf[f]["z_min"], lf[f]["z_max"]))
    out.append((f"S2-5b strike list at {c['pose']} (z_S band; margin over the hand-band top {top} z_A)",
                "; ".join(f"{f} {a:.2f} to {b:.2f} ({m:.2f})" for m, f, a, b in sorted(strike)), "MEASURED (check_stack)"))
    return {"id": "reported", "result": "pass", "rows": out, "items": _reported_items(ctx, out, toe, lm, lm_d)}


def _reported_items(ctx, rows, toe, lm, lm_d):
    """{id: {value, basis, tag}} for the spec's reported_items (1.3 P1Rf, Designer P1Rd section 5; RPT reads it). Rows
    already computed by reported() are reused by their quantity text; the rest are computed here."""
    import json
    P = ctx.P
    by = {q: (v, b) for q, v, b in rows}

    def row(prefix):
        return by[next(q for q in by if q.startswith(prefix))]
    items = {}
    v, b = row("Outline extents, every drawn part")
    items["outline_extents_all"] = {"value": v, "basis": b, "tag": "MEASURED"}
    v, b = row("Outline extents, parts above the plate")
    items["outline_extents_above_plate"] = {"value": v, "basis": b, "tag": "MEASURED"}
    xe, ye = P.get("icd.footprint_x") / 2, P.get("icd.footprint_y") / 2
    ab = min(xe - max(abs(x) for poly in _pieces(ctx, m) for x, _ in poly) for m in ("frame_upper_a", "frame_upper_b"))
    cy = min(y for poly in _pieces(ctx, "frame_upper_c") for _, y in poly)
    items["members_to_plate_edge"] = {"value": f"a, b {ab:.2f} inside the x edge {xe:g}; c {abs(cy + ye):.2f} to the plate y edge -{ye:g}",
                                      "basis": "drawn pieces of frame_upper_a/b/c against the plate edges (icd.footprint_x, icd.footprint_y)",
                                      "tag": "MEASURED"}
    mr = accepted_s1_mass_report(ctx)   # 1.3 (h) r2 (Loftsman LF1.3-3): the latest accepted S1 report, not a fixed r7
    rep = json.loads(mr.read_text(encoding="utf-8"))
    tips = [rep[k]["tip_force_at_com_N"] for k in ("load", "start", "capture_end", "park")]
    items["tip_force_footprint"] = {"value": " / ".join(f"{t:.0f}" for t in tips) + f" N (load, start, capture_end, park) over lever {ye:g}",
                                    "basis": f"{mr.name} tip_force_at_com_N (latest accepted S1 report); lever icd.footprint_y / 2",
                                    "tag": "DERIVED"}
    items["cutter_overhang"] = {"value": f"{P.get('drill.head_od') / 2 - P.get('icd.keepout_radius'):.2f}",
                                "basis": "drill.head_od / 2 - icd.keepout_radius (drill.head_od ASSUMED, Q2)", "tag": "DERIVED"}
    ce = ctx.stack["poses"]["capture_end"]["features"]
    zt, w = ce["drill_head"]["z_min"], P.get("operator.watch_r")
    lim = []
    for nm, zr, R in (("stabilizer ring", ce["stabilizer_ring"]["z_min"], P.get("stabilizer.ring_od") / 2),
                      ("ring rim", ce["ring"]["z_min"], P.get("ring.r_base"))):
        eye = [(zt + (zr - zt) * (w - rt) / (R - rt)) / 1000 for rt in (0.0, P.get("drill.head_od") / 2)]
        lim.append(f"{nm}: {eye[0]:.2f} m (axis), {eye[1]:.2f} m (cutter rim) z_S")
    items["f6_eye_limits"] = {"value": "; ".join(lim),
                              "basis": "line from the cut at capture_end (drill_head z_min; r 0 or drill.head_od / 2) through the stabilizer ring rim "
                                       "(stabilizer.ring_od / 2, its z_min) and the ring rim (ring.r_base, ring z_min) to r = operator.watch_r "
                                       "(check_stack, z_S); the lower limit governs (sightline_f6: the stabilizer ring)",
                              "tag": "DERIVED"}
    v, b = row("S2-5b strike list")
    items["s2_5b_strike_list"] = {"value": v, "basis": b, "tag": "MEASURED"}
    ring = _outline(ctx, "ring")
    rod = min(sc.outline_measure(_outline(ctx, f"{p}_{s}"), _outline(ctx, f"{q}_{s}"), sc.TOL_C)[0]
              for s in ("a", "b", "c") for p in ("ring_ear", "carriage") for q in ("rail", "frame_upper") if (p, q) != ("carriage", "rail"))
    mem = min(sc.outline_measure(ring, _outline(ctx, g), sc.TOL_C)[0] for g in ("frame_upper_a", "frame_upper_b", "frame_upper_c"))
    items["tight_rim_to_rod"] = {"value": f"{rod:.2f}", "basis": "plan outlines ring_ear_a/_b/_c and carriage_a/_b/_c against rail and frame_upper of the same set (carriage on its rail excluded), the K7 plan measure", "tag": "MEASURED"}
    items["tight_rim_to_member"] = {"value": f"{mem:.2f}", "basis": "plan outlines ring and frame_upper_a/b/c, the K7 plan measure", "tag": "MEASURED"}
    items["tight_liftmotor_sector"] = {"value": f"{lm:.2f} (bound) / {lm_d:.2f} (drawn square)", "basis": "circumscribed outline (S2-5a) / drawn pieces", "tag": "MEASURED"}
    items["tight_pinion_toe_hub"] = {"value": f"toe to cap OD {toe[0]:.2f}; pinion to support box {toe[1]:.2f}",
                                     "basis": "circumscribed outline (pinion radial footprint) against back_cap and support_box_a/_b/_c (plan); "
                                              "the hub-to-bushing thrust face is an S6 section contact", "tag": "MEASURED"}
    hp = [(q, v) for q, v, _ in rows if q.startswith("Highest point over parts")]
    items["highest_point_parts"] = {"value": "; ".join(f"{q.split(', ')[-1]} {v}" for q, v in hp),
                                    "basis": "check_stack, reference rows excluded (LF1.2-5)", "tag": "MEASURED"}
    return items


# Per-sketch tables (1.2 (c); check_sketch.sketch_table reads them). Every S2 check reads drawn patches and fails closed
# (absent) on the floor-only stub; the content evidence is the S2-x B fixtures in run 1 (fixtures/manifest.yaml).
_ABS = ("absent", "red (absent, fail-closed; content evidence run 1, S2-x B fixtures 1.2 (c))")
_ABS_K = ("absent", "red (absent, fail-closed; content evidence run 1)")
STUB_EXPECT = {"guard": ["K1", "K2", "K3", "K5", "X1"],
               "red": ["K4", "K6", "K7", "K8", "K9", "S2-1", "S2-2", "S2-3", "S2-4", "S2-5a", "S2-5b", "S2-6", "S2-7", "S2-8", "S2-9", "S2-10", "S2-11"]}
STUB_CAUSE = {"K6": _ABS_K, "K7": _ABS_K, "K8": _ABS_K,
              **{k: _ABS for k in ("S2-1", "S2-2", "S2-3", "S2-4", "S2-5a", "S2-5b", "S2-6", "S2-7", "S2-8", "S2-9", "S2-10", "S2-11")}}
SOURCES = {
    "S2-8": "Design Note 48 item (3) (M6 tool access); Designer 2.L L0 2 (3), L0b 1.5; every reading of the DECLARED hole layout (2.L L3, Loftsman FIX 1); bolt sizes ASSUMED (user cell data replaces)",
    "S2-9": "Design Note 48 item (4) (cable path from each cell to the box, clear of motor and coupling); route Designer 2.L L2d 2 (loadcell.cable_route_*, cable_d, cable_off_footprint)",
    "S2-11": "Design Note 48 item (1) (the end spacers the beam needs to flex); premise Designer 2.L L2d 3 F1 to F10; Topologist 2.L FIX 3",
    "S2-10": "Design Note 48 addendum D3 A (box on the base); Designer 2.L L0 2 (4); loadcell.box, box_xy DECLARED / ASSUMED",
    "S2-7": "Design Note 46 D5 B (three pads); Designer 2.R R0 1.1 (azimuth rule, DERIVED); premise of 'closes by geometry' (Step 2 R2-10)",
    "S2-1": "[DN23], [CP §15]; phase 60 Designer 1.2 (a) section 4, Design Notes 27 (O1-B) ASSUMED",
    "S2-2": "keep-out DERIVED; 10 mm ASSUMED",
    "S2-3": "overlay gear.*, pinion.r_heel, pinion.addendum ASSUMED/DERIVED; pitch point = heel-edge midpoint radius - pinion.addendum sin(pinion.pitch_angle) (blank back face to the heel pitch circle, Loftsman 1.5 (c) FIX 1; Designer 1.5 (c) FIX 3)",
    "S2-4": "R13 ASSUMED [CP §14]; nominal only",
    "S2-5a": "sector ASSUMED (operator.*, Designer 1.2 (a) section 5; Design Notes 27 O1-B)",
    "S2-5b": "hand band ASSUMED (operator.hand_band); premise of S2-5a (detail 1 common (h)); every moves: true row (TP1.2-3)",
    "S2-6": "params base.*, overlay frame_upper.foot, frame_upper.radius 274 (Design Notes 27)",
}


def resolve_certifiers(ctx):
    """1.5 (d) P6b (Software Engineer P6i-swe 3.1): the S1 certifier of an S2 run is a read of the run, resolved by
    run_sketch before any check body (never as the side effect of a reported item succeeding)."""
    accepted_s1_mass_report(ctx)


RECORD_SET = ()   # 1.5 step 0 R4: no side file of an S2 revision is read downstream

# ---------------------------------------------------------------- 2.L L1: load-cell provision gates (Design Note 48)

_LC_IDX = {"b": 0, "a": 1, "c": 2}


def _lc_xy(P, letter, s, t, far=False):
    """Plan point of local (s, |t|) at screw letter: s radial at jackscrew.angle, t on the cell side (loadcell.side)."""
    i = _LC_IDX[letter]
    th = P.get("jackscrew.angle")[i]
    sg = -P.get("loadcell.side")[i] if far else P.get("loadcell.side")[i]
    c, sn = math.cos(math.radians(th)), math.sin(math.radians(th))
    return (s * c - sg * t * sn, s * sn + sg * t * c)


CABLE_PREFIX = "loadcell_cable_"


def _lc_cable_segs(P, fid):
    """2.L L3: [(z_min, z_max (z_S), plan piece)] per route segment of a cable row (loadcell_cable_<l>): the row's one z
    band spans the whole route, so the cable is judged segment by segment (plan strip of half-width cable_d / 2, a
    vertical leg as its D cable_d section)."""
    r = P.get("loadcell.cable_d") / 2
    pts = _lc_route(P, fid[len(CABLE_PREFIX):])
    out = []
    for p, q in zip(pts, pts[1:]):
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        if L <= sc.TOL_Z:
            pc = sc._ngon(p[0], p[1], r)
        else:
            nx, ny = -(q[1] - p[1]) / L * r, (q[0] - p[0]) / L * r
            pc = [(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)]
        out.append((check_stack.to_shop_floor(min(p[2], q[2]) - r, P), check_stack.to_shop_floor(max(p[2], q[2]) + r, P), pc))
    return out


def _lc_rows_at(ctx, pose, z0, z1, skip=()):
    """[(row id, plan pieces)] of every non-reference row with a plan basis whose z band at pose meets (z0, z1) (z_S); a
    cable row by its route segments in that band (_lc_cable_segs)."""
    out = []
    for r in ctx.spec.get("features", []):
        fid = r["id"]
        if fid in skip or r.get("reference") or not sc.applies(r, pose):
            continue
        if fid.startswith(CABLE_PREFIX):
            pcs = [pc for a, b, pc in _lc_cable_segs(ctx.P, fid) if not (b <= z0 + sc.TOL_C or a >= z1 - sc.TOL_C)]
            if pcs:
                out.append((fid, pcs))
            continue
        f = sc._feat(ctx, pose, fid)
        if "z_min" not in f or f["z_max"] <= z0 + sc.TOL_C or f["z_min"] >= z1 - sc.TOL_C:
            continue
        pcs = sc._gap_pieces(r, f)
        if pcs:
            out.append((fid, pcs))
    return out


def s2_8(ctx):
    """2.L L1 (Design Note 48 item (3)): M6 tool access at both cell ends, every screw, at the swap pose (load: cells are
    swapped with the ring raised; at capture_end the ring covers the free-end columns, Software Engineer 2.L NOTE 1). Per M6
    hole a vertical access column of the head diameter (loadcell.end_bolt_head[0]) runs from the bolted face away from the
    cell over the bolt length plus the head height (loadcell.end_bolt_len, end_bolt_head[1]): fixed end below the seat
    shelf underside, free end above the carrier foot top. 2.L L3 (Loftsman 2.L FIX 1, Software Engineer 2.L FIX 1): the hole
    s at loadcell.hole_from_end from each end, the hole |t| at every reading of the DECLARED layout: the cell centre line
    and the pair loadcell.hole_across apart across the width (centre line -+ hole_across / 2); the rows an end's columns
    meet depend on the end only (read once per end). No row of the spec (moving rows at the swap pose) may overlap a column
    in plan where their z bands meet (overlap <= TOL_AREA)."""
    c = _cfg(ctx, "S2-8")
    P = ctx.P
    pose = c["pose"]
    g = P.get
    tm = (g("loadcell.t_in") + g("loadcell.t_out")) / 2
    ha = g("loadcell.hole_across") / 2
    ts = (tm - ha, tm, tm + ha)
    D, k = g("loadcell.end_bolt_head")
    Lf, Lfree = g("loadcell.end_bolt_len")
    zs = lambda z: check_stack.to_shop_floor(z, P)  # noqa: E731
    ends = {"fixed": ([g("loadcell.s_out") - h for h in g("loadcell.hole_from_end")], zs(g("loadcell.seat_shelf_z")[0] - Lf - k), zs(g("loadcell.seat_shelf_z")[0])),
            "free": ([g("loadcell.s_in") + h for h in g("loadcell.hole_from_end")], zs(g("loadcell.foot_z")[1]), zs(g("loadcell.foot_z")[1] + Lfree + k))}
    issues, n, least = [], 0, {}
    for end, (ss, z0, z1) in ends.items():
        rows = _lc_rows_at(ctx, pose, z0, z1)
        for letter in c["screws"]:
            for s in ss:
                for t in ts:
                    cx, cy = _lc_xy(P, letter, s, t)
                    col = sc._ngon(cx, cy, D / 2)
                    n += 1
                    for fid, pcs in rows:
                        a = sum(sc.overlap_area(col, q) for q in pcs if len(q) >= 3)
                        d = min(sc.min_distance(col, q) for q in pcs)
                        least[end] = d if end not in least else min(least[end], d)
                        if a > sc.TOL_AREA:
                            issues.append(f"{letter} {end} M6 at s {s:g}, |t| {t:g}: access column D{D:g} z_S {z0:.1f} to {z1:.1f} overlaps {fid} by {a:.2f} mm2")
    return sc.result("S2-8", not issues, sc._summ(issues) if issues else
                     f"{n} M6 access columns clear at {pose} (fixed end below the shelf, free end above the foot; hole |t| "
                     f"{', '.join(f'{t:g}' for t in ts)}: centre line and the pair loadcell.hole_across apart), least plan distance "
                     f"fixed {least.get('fixed', 0):.2f}, free {least.get('free', 0):.2f} mm",
                     measured=len(issues), threshold=0, n_issues=len(issues))


def _lc_route(P, letter):
    """Cable route of cell letter: [(x, y, z_A)] from loadcell.cable_route_<letter> (Designer 2.L L2d 2)."""
    return [tuple(float(v) for v in p) for p in P.get(f"loadcell.cable_route_{letter}")]


def _lc_st(P, letter, x, y):
    """Local (s, signed t on the cell side) of a plan point at screw letter (inverse of _lc_xy)."""
    i = _LC_IDX[letter]
    th = math.radians(P.get("jackscrew.angle")[i])
    c, sn = math.cos(th), math.sin(th)
    return x * c + y * sn, (-x * sn + y * c) * P.get("loadcell.side")[i]


def _lc_pose_rows(ctx):
    """{pose: [(row id, z_min, z_max (z_S), plan pieces)]} of every non-reference row with a plan basis; a cable row as one
    entry per route segment (_lc_cable_segs)."""
    out = {}
    for pose in (ctx.stack or {}).get("poses", {}):
        lst = []
        for r in ctx.spec.get("features", []):
            if r.get("reference") or not sc.applies(r, pose):
                continue
            if r["id"].startswith(CABLE_PREFIX):
                lst += [(r["id"], a, b, [pc]) for a, b, pc in _lc_cable_segs(ctx.P, r["id"])]
                continue
            f = sc._feat(ctx, pose, r["id"])
            if "z_min" not in f:
                continue
            pcs = sc._gap_pieces(r, f)
            if pcs:
                lst.append((r["id"], min(f["z_min"], f["z_max"]), max(f["z_min"], f["z_max"]), pcs))
        out[pose] = lst
    return out


def s2_9(ctx):
    """2.L L1 (Design Note 48 item (4)), 2.L L3 (Software Engineer 2.L FIX 2, Loftsman 2.L FIX 2; route Designer 2.L L2d 2):
    each cable as its route polyline loadcell.cable_route_<l> ([x, y, z_A] points, cable diameter loadcell.cable_d).
    Drop branch: the drop line lies outboard of the cell end (loadcell.cable_s >= s_out); the route head lies on the cell
    fixed end (s_out, |t| t_in to t_out) and leaves along +s; the first vertical leg stands at s >= cable_s. Footprint
    branch: every route vertex keeps the cable edge inside the base-plate outline (icd.footprint_x, footprint_y), except on
    the allow_edge edge by up to loadcell.cable_off_footprint. Route branch: at every pose, each segment buffered by
    cable_d / 2 clears (> TOL_C) every row whose z band meets the segment's band, apart from the touch rows the cable is
    tied to or lies on (the first segment also leaves its own cell face); and, plan only, the coupling sleeve square under
    the anchor (liftmotor.coupling_sleeve_side, not drawn in S2)."""
    c = _cfg(ctx, "S2-9")
    P = ctx.P
    g = P.get
    d2 = g("loadcell.cable_d") / 2
    issues, least = [], {}
    if g("loadcell.cable_s") < g("loadcell.s_out") - sc.TOL_C:
        issues.append(f"cable drop s {g('loadcell.cable_s'):g} inboard of the cell outer end s {g('loadcell.s_out'):g}")
    hx, hy = g("icd.footprint_x") / 2, g("icd.footprint_y") / 2
    allow, edge = g("loadcell.cable_off_footprint"), c["allow_edge"]
    rows = _lc_pose_rows(ctx)
    touch_all = set(c["touch"])
    for letter in c["screws"]:
        R = _lc_route(P, letter)
        s0, t0 = _lc_st(P, letter, R[0][0], R[0][1])
        s1, _ = _lc_st(P, letter, R[1][0], R[1][1])
        if abs(s0 - g("loadcell.s_out")) > sc.TOL_Z or not g("loadcell.t_in") - sc.TOL_Z <= t0 <= g("loadcell.t_out") + sc.TOL_Z or s1 <= s0 + sc.TOL_Z:
            issues.append(f"cable {letter} route head at s {s0:.2f}, |t| {t0:.2f}: not on the cell fixed end (s {g('loadcell.s_out'):g}, |t| "
                          f"{g('loadcell.t_in'):g} to {g('loadcell.t_out'):g}) leaving along +s")
        drop = next(((p, q) for p, q in zip(R, R[1:]) if math.hypot(q[0] - p[0], q[1] - p[1]) <= sc.TOL_Z and abs(q[2] - p[2]) > sc.TOL_Z), None)
        if drop is None:
            issues.append(f"cable {letter}: no vertical leg in the route")
        else:
            sd, _ = _lc_st(P, letter, drop[0][0], drop[0][1])
            if sd < g("loadcell.cable_s") - sc.TOL_Z:
                issues.append(f"cable {letter} first drop at s {sd:.2f} inboard of loadcell.cable_s {g('loadcell.cable_s'):g}")
        worst = None
        for (x, y, z) in R:
            for nm, ex in (("+x", x + d2 - hx), ("-x", -x + d2 - hx), ("+y", y + d2 - hy), ("-y", -y + d2 - hy)):
                lim = allow if nm == edge else 0.0
                worst = ex - lim if worst is None else max(worst, ex - lim)
                if ex > lim + sc.TOL_C:
                    issues.append(f"cable {letter} at ({x:g}, {y:g}, z_A {z:g}): edge {ex:.2f} outside the base-plate {nm} edge "
                                  f"(allowance {lim:g}; loadcell.cable_off_footprint {allow:g} on the {edge} edge only)")
        least[f"footprint {letter}"] = -worst
        touch = {x.format(l=letter) for x in touch_all}
        own = f"loadcell_{letter}"
        cs_ = g("liftmotor.coupling_sleeve_side") / 2
        sq = [_lc_xy(P, letter, g("jackscrew.pitch_radius") + a * cs_, b * cs_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        hits = {}
        for i, (p, q) in enumerate(zip(R, R[1:])):
            seg = [(p[0], p[1]), (q[0], q[1])] if math.hypot(q[0] - p[0], q[1] - p[1]) > sc.TOL_Z else [(p[0], p[1])]
            dq = sc.min_distance(seg, sq) - d2
            least["coupling"] = dq if "coupling" not in least else min(least["coupling"], dq)
            if dq <= sc.TOL_C:
                hits.setdefault(("coupling sleeve " + letter + " (square, plan)", "plan"), (dq, i))
            z0 = check_stack.to_shop_floor(min(p[2], q[2]) - d2, P)
            z1 = check_stack.to_shop_floor(max(p[2], q[2]) + d2, P)
            for pose, lst in rows.items():
                for fid, zr0, zr1, pcs in lst:
                    if fid in touch or (fid == own and i == 0) or zr1 <= z0 + sc.TOL_C or zr0 >= z1 - sc.TOL_C:
                        continue
                    dd = min(sc.min_distance(seg, pc) for pc in pcs) - d2
                    least["route"] = dd if "route" not in least else min(least["route"], dd)
                    if dd <= sc.TOL_C and ((fid, pose) not in hits or dd < hits[(fid, pose)][0]):
                        hits[(fid, pose)] = (dd, i)
        for (fid, pose), (dd, i) in sorted(hits.items(), key=lambda e: (e[0][0], e[0][1])):
            issues.append(f"cable {letter} segment {i} to {fid}" + ("" if pose == "plan" else f" at {pose}") + f": {dd:.2f}")
    return sc.result("S2-9", not issues, sc._summ(issues) if issues else
                     f"drop at s >= loadcell.cable_s {g('loadcell.cable_s'):g} outboard of the cell end; {len(c['screws'])} cable routes on the base "
                     f"plate but the {edge} edge (allowance {allow:g}); least clearance over every pose {least.get('route', 0):.2f} mm (rows), "
                     f"{least.get('coupling', 0):.2f} mm (coupling sleeve square)",
                     measured=None if "route" not in least else round(least["route"], 3), threshold="F", n_issues=len(issues))


def s2_11(ctx):
    """2.L L3 (Topologist 2.L FIX 3; premise Designer 2.L L2d 3, clauses F1 to F10): the single-point beam measures. The
    inner end (s_in) is the free end: bolted from above through the free-end spacer to the carrier foot; the outer end
    (s_out) is the fixed and cable end: bolted from below through the fixed-end spacer to the seat shelf; between the
    spacers the beam is unsupported and nothing touches it. F1 to F9 are sign checks on the overlay; F10 is geometric: no
    row other than loadcell_<l> meets the flex box (s between the spacers, |t| t_in to t_out, z cell_z -+ flex_gap_min) at
    any pose (plan distance <= TOL_C where the z bands overlap)."""
    c = _cfg(ctx, "S2-11")
    P = ctx.P
    g = P.get
    sp, cz, fz, fs = g("loadcell.spacer"), g("loadcell.cell_z"), g("loadcell.foot_z"), g("loadcell.foot_s")
    shz, shs, legs = g("loadcell.seat_shelf_z"), g("loadcell.seat_shelf_s"), g("loadcell.seat_leg_s")
    si, so, ti, to = g("loadcell.s_in"), g("loadcell.s_out"), g("loadcell.t_in"), g("loadcell.t_out")
    gmin, hfe, hr = g("loadcell.flex_gap_min"), g("loadcell.hole_from_end"), g("loadcell.spacer_hole_d") / 2
    tm, ha = (ti + to) / 2, g("loadcell.hole_across") / 2
    issues = []

    def need(tag, ok, txt):
        if not ok:
            issues.append(f"flexure {tag}: {txt}")
    need("F1", abs(fz[0] - cz[1] - sp[2]) <= sc.TOL_Z, f"free spacer does not fill foot to cell: foot_z[0] - cell_z[1] - spacer[2] = {fz[0] - cz[1] - sp[2]:.2f}")
    need("F2", abs(cz[0] - shz[1] - sp[2]) <= sc.TOL_Z, f"fixed spacer does not fill cell to shelf: cell_z[0] - seat_shelf_z[1] - spacer[2] = {cz[0] - shz[1] - sp[2]:.2f}")
    gaps = (fz[0] - cz[1], cz[0] - shz[1])
    need("F3", min(gaps) >= gmin - sc.TOL_Z, f"flex gaps above / below the beam {gaps[0]:.2f} / {gaps[1]:.2f} against loadcell.flex_gap_min {gmin:g}")
    need("F4", fs[0] <= si + sc.TOL_Z and si + sp[1] <= fs[1] + sc.TOL_Z, f"free end not inner under the foot: foot_s {fs[0]:g} to {fs[1]:g}, free spacer s {si:g} to {si + sp[1]:g}")
    need("F5", (so - sp[1]) - fs[1] > sc.TOL_Z, f"foot reaches the fixed spacer: (s_out - spacer[1]) - foot_s[1] = {(so - sp[1]) - fs[1]:.2f}")
    need("F6", shs[0] <= so - sp[1] + sc.TOL_Z and so <= shs[1] + sc.TOL_Z, f"fixed end not outer on the shelf: shelf s {shs[0]:g} to {shs[1]:g}, fixed spacer s {so - sp[1]:g} to {so:g}")
    need("F7", legs[0] - (si + sp[1]) > sc.TOL_Z, f"seat leg reaches the free spacer: seat_leg_s[0] - (s_in + spacer[1]) = {legs[0] - (si + sp[1]):.2f}")
    need("F8", min(hfe) - hr >= -sc.TOL_Z and max(hfe) + hr <= sp[1] + sc.TOL_Z and ti <= tm - ha - hr + sc.TOL_Z and tm + ha + hr <= to + sc.TOL_Z,
         f"end holes (s {min(hfe):g} / {max(hfe):g} from the end, |t| {tm - ha:g} to {tm + ha:g}, r {hr:g}) not inside the spacers (s {sp[1]:g}, |t| {ti:g} to {to:g})")
    heads = [_lc_st(P, l, *_lc_route(P, l)[0][:2])[0] for l in c["screws"]]
    need("F9", g("loadcell.cable_s") >= so - sc.TOL_Z and all(abs(h - so) <= sc.TOL_Z for h in heads),
         f"cable not at the fixed end: loadcell.cable_s {g('loadcell.cable_s'):g}, route heads at s {', '.join(f'{h:.2f}' for h in heads)} against s_out {so:g}")
    z0 = check_stack.to_shop_floor(cz[0] - gmin, P)
    z1 = check_stack.to_shop_floor(cz[1] + gmin, P)
    rows = _lc_pose_rows(ctx)
    hits, least = {}, None
    for letter in c["screws"]:
        box = [_lc_xy(P, letter, s, t) for s, t in ((si + sp[1], ti), (so - sp[1], ti), (so - sp[1], to), (si + sp[1], to))]
        for pose, lst in rows.items():
            for fid, zr0, zr1, pcs in lst:
                if fid == f"loadcell_{letter}" or zr1 <= z0 + sc.TOL_C or zr0 >= z1 - sc.TOL_C:
                    continue
                d = min(sc.min_distance(box, pc) for pc in pcs)
                least = d if least is None else min(least, d)
                if d <= sc.TOL_C and (letter, fid) not in hits:
                    hits[(letter, fid)] = (pose, d)
    for (letter, fid), (pose, d) in sorted(hits.items()):
        issues.append(f"flexure F10: {fid} meets the flex box of cell {letter} at {pose} (s {si + sp[1]:g} to {so - sp[1]:g}, |t| {ti:g} to {to:g}, z_A {cz[0] - gmin:g} to {cz[1] + gmin:g}): {d:.2f}")
    return sc.result("S2-11", not issues, sc._summ(issues) if issues else
                     f"F1 to F10 hold: free end inner under the foot, fixed end outer on the shelf, flex gaps {gaps[0]:.2f} / {gaps[1]:.2f} "
                     f"(min {gmin:g}), free length {(so - sp[1]) - (si + sp[1]):g}; flex box clear at every pose, least {least if least is not None else 0:.2f} mm",
                     measured=None if least is None else round(least, 3), threshold="F", n_issues=len(issues))


def s2_10(ctx):
    """2.L L1 (Design Note 48 item (4), addendum D3 A): the transmitter box on the base plate. The drawn box lies inside the
    drawn base-plate pieces (area outside <= TOL_AREA), clear (> TOL_C) of the plate's through features (rows in `holes`)
    and of the debris-tray footprint (tray.length x tray.width on the axis). Fixed parts above the plate: K7."""
    c = _cfg(ctx, "S2-10")
    P = ctx.P
    B = _pieces(ctx, c["box"])
    plate = [q for q in _pieces(ctx, "base_plate") if len(q) >= 3]
    issues = []
    area = sum(sc.poly_area(p) for p in B)
    on = sum(sc.overlap_area(p, q) for p in B for q in plate)
    if area - on > sc.TOL_AREA:
        issues.append(f"{c['box']}: {area - on:.2f} mm2 of {area:.2f} off the base plate")
    least = None
    for h in c["holes"]:
        pcs = _pieces(ctx, h)
        d = min(sc.min_distance(p, q) for p in B for q in pcs)
        least = d if least is None else min(least, d)
        if d <= sc.TOL_C:
            issues.append(f"{c['box']} to {h}: {d:.2f}")
    hx, hy = P.get("tray.length") / 2, P.get("tray.width") / 2
    tray = [(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)]
    dt = min(sc.min_distance(p, tray) for p in B)
    if dt <= sc.TOL_C or any(sc.overlap_area(p, tray) > sc.TOL_AREA for p in B):
        issues.append(f"{c['box']} to the tray footprint: {dt:.2f}")
    return sc.result("S2-10", not issues, sc._summ(issues) if issues else
                     f"{c['box']} on the plate, {least:.2f} mm from the nearest through feature, {dt:.2f} mm from the tray footprint",
                     measured=round(min(least, dt), 3), threshold="F", n_issues=len(issues))


CHECKS = [("S2-1", s2_1), ("S2-2", s2_2), ("S2-3", s2_3), ("S2-4", s2_4), ("S2-5a", s2_5a), ("S2-5b", s2_5b), ("S2-6", s2_6), ("S2-7", s2_7), ("S2-8", s2_8), ("S2-9", s2_9), ("S2-10", s2_10), ("S2-11", s2_11)]


def run(ctx):
    return [_run(cid, fn, ctx) for cid, fn in CHECKS]
