"""Controls registered at the 1.5 (d) iteration P6b (research/sean/cr_scratch/step1.5_engineer_draw_r1b.md): the Software
Engineer's P6i-swe items (section 1 placer: PLC, LEG, N1F, DET, PREM, SCORE; section 2 P6 harness changes: LAYOUT, HALT,
NARC, HELP, OMIT; section 3 causes: CERT-B, VERDF-B), the Topologist's P6i-top family rules (R-SP, R-CT hull, R-HN, R-ST,
R-CV, R-PT, R-PK, R-TK, R-RB) and the Designer's P6i-des premises (hatch legend). Every B is red on the pre-change code
(the plant restores the pre-change branch or value) or by branch deletion (a module flag)."""
import contextlib
import json
import math
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_sketch as cs  # noqa: E402
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec  # noqa: E402

S6 = SK / "s6_spec.yaml"


def _res(cid, issues, ok_text):
    return {"id": cid, "result": "fail" if issues else "pass", "reason": sc._summ(issues) if issues else ok_text,
            "n_issues": len(issues)}


@contextlib.contextmanager
def _flag(mod, name, value):
    old = getattr(mod, name)
    setattr(mod, name, value)
    try:
        yield
    finally:
        setattr(mod, name, old)


def _f6():
    import s6_fixtures as f6
    return f6


def _verd(c):
    """The plant judged as S6-VERD on the faithful drawing (verdicts and K4 to K8 issue identity, s6_verd_issues.json)."""
    return _f6().s6_verdicts(c)


def _row(spec, rid):
    return next(r for r in spec["features"] if r["id"] == rid)


# ---------------------------------------------------------------- the S6 script drawing (placer controls)

_SCRIPT = {}


def s6_script(fresh=False):
    """(P, spec, stack, figs, ctx) of the live S6 script build (s6_ring_gear.build), cached per worker process unless fresh."""
    if _SCRIPT and fresh is False:
        return _SCRIPT["v"]

    def make():
        P_ = Params()
        sp_ = load_spec(S6)
        st_ = check_stack.evaluate_spec(P_, sp_)
        return P_, sp_, st_, cs.load_module(SK / "s6_ring_gear.py", "s6_ring_gear").build(P_, sp_, st_)
    if fresh == "build":   # P6j-swe 1: a build-time plant (NP_PLACER, SCORE_B) builds; every other caller gets a cache copy
        P, spec, stack, figs = make()
    else:
        import builders
        P, spec, stack, figs = builders.draw_cache("s6 script", [S6, SK / "s6_ring_gear.py"], make)
    ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / "s6_ring_gear.py"],
                 overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
    ctx.record_name = cs.record_name("s6", 99)
    v = (P, spec, stack, figs, ctx)
    if not fresh:
        _SCRIPT["v"] = v
    return v


def _np_firings(ctx):
    subs = [c for _, c in sc.axes_contexts(ctx)] if sc.needs_split(ctx) else [ctx]
    out = []
    for c in subs:
        c.record_name = ctx.record_name
        out += sc.k4_np(c)[2]
    return out


def _unplaceable(figs):
    out = set()
    for fig in figs.values():
        for ax in sc.real_figure(fig).axes:
            out |= set(((getattr(ax, "_sc_placer", None) or {}).get("unplaceable") or {}).keys())
    return out


def plc_z():
    """PLC-Z (P6i-swe 1.8): on the S6 script drawing every label placed with score 0 (not unplaceable) has no K4 (n) to (p)
    firing."""
    P, spec, stack, figs, ctx = s6_script()
    un = _unplaceable(figs)
    fir = [m for m in _np_firings(ctx) if m.split(": ", 1)[0].split("/", 1)[-1] not in un]
    return _res("PLC", fir, f"every label placed with score 0 has no K4 (n) to (p) firing ({len(un)} unplaceable, recorded)")


def plc_b():
    """PLC-B: NP_PLACER False (the placer judge deleted): placed labels fire K4 (n) to (p)."""
    with _flag(sc, "NP_PLACER", False):
        P, spec, stack, figs, ctx = s6_script(fresh="build")
        un = _unplaceable(figs)
        fir = [m for m in _np_firings(ctx) if m.split(": ", 1)[0].split("/", 1)[-1] not in un]
    return _res("PLC", ["K4 (n) to (p) firings on labels placed with score 0"] if fir else [], "no firing")


def _leg_dev(figs, plant=None, rel_override=None):
    dev, n = [], 0
    for pid, fig in figs.items():
        rf = sc.real_figure(fig)
        r = rf.canvas.get_renderer()
        for ax in rf.axes:
            for t in ax.texts:
                g = t.get_gid() or ""
                if not g.startswith("label:") or not hasattr(t, "xy"):
                    continue
                if plant and n == 0:
                    plant(t)
                d = sc.drawn_leader(t, r)
                if d is None:
                    continue
                n += 1
                e = sc.Text.get_window_extent(t, r)
                rel = rel_override or t.arrowprops.get("relpos", (0.5, 0.5))
                pred = sc.np_leg(ax, r, (e.width, e.height), tuple(t.xyann), tuple(t.xy), t.get_ha(), rel)
                m = max(abs(float(pred[0][0] - d[0][0])), abs(float(pred[0][1] - d[0][1])), abs(float(pred[-1][0] - d[-1][0])),
                        abs(float(pred[-1][1] - d[-1][1])))
                if m > LEG_TOL_PX:
                    dev.append(f"{pid}/{g}: predicted leg off the drawn leader by more than {LEG_TOL_PX} px")
    return dev, n


LEG_TOL_PX = 0.05


def leg_z():
    """LEG-Z (P6i-swe 1.2): np_leg equals the drawn leader within LEG_TOL_PX px at both ends on every S6 label."""
    dev, n = _leg_dev(s6_script()[3])
    return _res("LEG", dev, f"{n} legs within {LEG_TOL_PX} px")


def leg_b1():
    """LEG-B1: a bbox patch planted on one label annotation (matplotlib then clips the leader at the box): the prediction
    deviates."""
    figs = s6_script(fresh=True)[3]
    dev, n = _leg_dev(figs, plant=lambda t: t.set_bbox({"boxstyle": "round", "pad": 1.0}))
    return _res("LEG", dev[:1], "no deviation")


def leg_b2():
    """LEG-B2: the prediction made with relpos (0.5, 0.5) on the edge_leaders labels: the prediction deviates."""
    dev, n = _leg_dev(s6_script()[3], rel_override=(0.5, 0.5))
    return _res("LEG", ["relpos centre under edge_leaders deviates"] if dev else [], "no deviation")


def _n1f_issues(stop_first=False):
    """For every label of the S6 section Axes and each anchor on its ink (one per piece vertex), both columns: a pair the
    pre-filter drops must fire the judge's (n1) clause on the straight leg."""
    P, spec, stack, figs, ctx = s6_script()
    out, n = [], 0
    for fig in figs.values():
        rf = sc.real_figure(fig)
        for ax in rf.axes:
            view = getattr(ax, "sketch_view", None) or spec["view"]
            if view not in sc.NP_N1_VIEWS:
                continue
            j = sc._np_axes_judge(ax, view)
            kx = ax.transData.transform([(1, 0)])[0][0] - ax.transData.transform([(0, 0)])[0][0]
            tu = sc.NP_CROSS_MM * rf.dpi / 25.4 / abs(kx)
            x0, x1 = ax.get_xlim()
            for t in ax.texts:
                g = t.get_gid() or ""
                if not g.startswith("label:"):
                    continue
                fid = g[len("label:"):]
                for q, _c in sc.ink_pieces(ax, fid):
                    for anc in q:
                        for tx in (x1, x0):
                            txy = (tx, anc[1])
                            if not sc.n1_prefilter(txy, anc, tu):
                                continue
                            n += 1
                            disp = ax.transData.transform([txy, anc])
                            if not j("p", fid, disp, (sc.LEADER_ZORDER, 10 ** 9), 0.35, only=("n1",)):
                                out.append(f"{fid}: pre-filter drops a leg the judge passes")
                                if stop_first:
                                    return out, n
    return out, n


def n1f_z():
    """N1F-Z (P6i-swe 1.3): the (n1) pre-filter drops only legs the judge's (n1) clause fails."""
    out, n = _n1f_issues()
    return _res("N1F", out[:1], f"{n} dropped legs, each fails the judge (n1)")


def n1f_b():
    """N1F-B: the pre-filter sign flipped: it drops legs the judge passes."""
    s6_script()   # the drawing as placed; only the pre-filter sign is planted
    with _flag(sc, "N1F_FLIP", True):
        out, n = _n1f_issues(stop_first=True)
    return _res("N1F", out[:1], "no wrong drop")


def _placer_records(seed, det_b=False):
    code = ("import sys, json; sys.path.insert(0, r'%s'); import sketch_common as sc; sc.DET_B = %s; "
            "import check_stack, check_sketch as cs; from sketch_loader import Params, load_spec; P = Params(); "
            "sp = load_spec(cs.HERE / 's6_spec.yaml'); st = check_stack.evaluate_spec(P, sp); "
            "m = cs.load_module(cs.HERE / 's6_ring_gear.py', 's6_ring_gear'); figs = m.build(P, sp, st); "
            "print(json.dumps({getattr(a, 'sketch_axes', '?'): getattr(a, '_sc_placer', None) for f in figs.values() "
            "for a in sc.real_figure(f).axes}, sort_keys=True, default=str))") % (str(SK), det_b)
    env = dict(os.environ, PYTHONHASHSEED=str(seed))
    pr = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, timeout=1800, cwd=str(SK))
    return pr.stdout.strip().splitlines()[-1] if pr.stdout.strip() else pr.stderr[-400:]


def det_z():
    """DET-Z (P6i-swe 1.6): two spawn builds with PYTHONHASHSEED 1 and 2 give equal placer records."""
    a, b = _placer_records(1), _placer_records(2)
    return _res("DET", [] if a == b else ["placer records differ between hash seeds"], "placer records equal across hash seeds")


def det_b():
    """DET-B: candidate order tie-broken by hash(str): the records differ between hash seeds."""
    a, b = _placer_records(1, True), _placer_records(2, True)
    return _res("DET", [] if a == b else ["placer records differ between hash seeds"], "placer records equal")


def prem_z():
    """PREM-Z (P6i-swe 1.7 a): the gid area-artist fingerprint at the first placer call equals the one after the build."""
    figs = s6_script()[3]
    out = [m for f in figs.values() for m in sc.placer_premise_issues(f)]
    return _res("PREM", out, "fingerprint unchanged after the first placer call")


def prem_b():
    """PREM-B: a Rectangle with a gid added after place_plan_labels: the fingerprint differs."""
    from matplotlib.patches import Rectangle
    figs = s6_script(fresh=True)[3]
    f = next(iter(figs.values()))
    ax = sc.real_figure(f).axes[0]
    sc.draw("drill_tube", Rectangle((0, 0), 5, 5, facecolor="w"), ax)
    out = [m for g in figs.values() for m in sc.placer_premise_issues(g)]
    return _res("PREM", out, "fingerprint unchanged")


def _score_issues(figs):
    out = []
    for fig in figs.values():
        for ax in sc.real_figure(fig).axes:
            for f, u in ((getattr(ax, "_sc_placer", None) or {}).get("unplaceable") or {}).items():
                if "least" in u and u["score"] > u["least"]:
                    out.append(f"{f}: unplaceable label drawn at score above the least")
    return out


def _s3_live(build=False):
    """1.5 (d) P6c: the live S3 script drawing with the placer judge (S6 r1 has no unplaceable label since P6c; S3 r10 has
    four, so SCORE judges S3)."""
    import step15e_fixtures as e
    if not build:
        return e._script_live("s3")[3]
    P = Params()
    spec = load_spec(SK / "s3_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    return cs.load_module(SK / "s3_jackscrew_section.py", "s3_jackscrew_section").build(P, spec, stack)


def _s4_live(build=False, unplaceable=False):
    """1.5 (d) P6d: the live S4 r3 script drawing with the placer judge. 1.5 (d) P6e: S4 r3 (detail D) has no unplaceable
    label either; with unplaceable=True the build runs with SUBP_PARENT False (the P6l-des relief deleted), which leaves both
    slit labels unplaceable (SUBP-B), so SCORE has unplaceable labels to judge."""
    import step15e_fixtures as e
    if not build:
        return e._script_live("s4")[3]
    P = Params()
    spec = load_spec(SK / "s4_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    with _flag(sc, "SUBP_PARENT", False) if unplaceable else contextlib.nullcontext():
        return cs.load_module(SK / "s4_base_section.py", "s4_base_section").build(P, spec, stack)


def score_z():
    """SCORE-Z (P6i-swe 1.5): every unplaceable label is drawn at its least-score candidate (S3 r10, S4 r3, S6 r1 scripts;
    1.5 (d) P6e: and the S4 build with the slit labels unplaceable)."""
    out = (_score_issues(_s3_live()) + _score_issues(_s4_live()) + _score_issues(s6_script()[3])
           + _score_issues(_s4_live(build=True, unplaceable=True)))
    return _res("SCORE", out, "unplaceable labels at the least score")


def score_b():
    """SCORE-B: the fallback to cands[0] restored: an unplaceable S4 label scores above the least (1.5 (d) P6e: on the S4
    build with the slit labels unplaceable; S3 r10, S4 r3 and S6 r1 have none)."""
    with _flag(sc, "SCORE_B", True):
        figs = _s4_live(build=True, unplaceable=True)
    return _res("SCORE", _score_issues(figs)[:1], "unplaceable labels at the least score")


# ---------------------------------------------------------------- section 3 causes

def _guard(fn):
    import step14_fixtures as f14
    return getattr(f14, "_frozen", lambda f: f)(fn)


def cert_b():
    """CERT-B (P6i-swe 3.1): resolve_certifiers not called by run_sketch: the S2 run writes no certifier (DEPS-Z4 fires)."""
    import step14_fixtures as f14
    with _flag(sc, "_CERT_B", True) if hasattr(sc, "_CERT_B") else contextlib.nullcontext():
        sc._CERT_B = True
        try:
            r = f14.deps_run_s2()
        finally:
            sc._CERT_B = False
    return r


def verdf_b():
    """VERDF-B (P6i-swe 3.3): the passing-Axes filter deleted: passing Axes summaries count as issues."""
    f6 = _f6()
    with _flag(f6, "VERDF_B", True):
        return f6.s6_verdicts_b()


# ---------------------------------------------------------------- section 2 P6 harness changes

def layout_z():
    """LAYOUT-Z (P6i-swe 2.1): setup_figure(layout='s6') places every Axes at FIGURE_LAYOUTS['s6'] within 1e-9, no two
    rectangles overlap."""
    spec = load_spec(S6)
    fig, ax = sc.setup_figure(spec["view"], title="layout", insets=spec.get("insets"), layout="s6")
    out = []
    rects = sc.FIGURE_LAYOUTS["s6"]
    got = {}
    for a in fig.axes:
        aid = getattr(a, "sketch_axes", None) or "section"
        b = a.get_position(original=True).bounds
        got[aid] = b
        if aid in rects and any(abs(x - y) > 1e-9 for x, y in zip(b, rects[aid])):
            out.append(f"Axes {aid} at {tuple(round(v, 3) for v in b)} against its layout rectangle")
    ks = sorted(got)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            (x0, y0, w0, h0), (x1, y1, w1, h1) = got[ks[i]], got[ks[j]]
            if x0 < x1 + w1 and x1 < x0 + w0 and y0 < y1 + h1 and y1 < y0 + h0:
                out.append(f"Axes {ks[i]} and {ks[j]} overlap")
    return _res("LAYOUT", out, "every Axes at its layout rectangle, none overlapping")


def layout_b():
    """LAYOUT-B: layout=None (insets at INSET_RECT): the positions differ from FIGURE_LAYOUTS['s6']."""
    spec = load_spec(S6)
    fig, ax = sc.setup_figure(spec["view"], title="layout", insets=spec.get("insets"), layout=None)
    rects = sc.FIGURE_LAYOUTS["s6"]
    out = [f"Axes {getattr(a, 'sketch_axes', None) or 'section'} off its layout rectangle" for a in fig.axes
           if any(abs(x - y) > 1e-9 for x, y in zip(a.get_position(original=True).bounds, rects[getattr(a, 'sketch_axes', None) or 'section']))]
    return _res("LAYOUT", out[:1], "every Axes at its layout rectangle")


def _bronze(ctx):
    out = []
    for pose, fig in ctx.figs.items():
        for ax in sc.real_figure(fig).axes:
            for gid in ("drill_bush_in_c", "iris_bush_in_c"):
                for a in sc._area_artists(ax, gid):
                    if a.get_hatch() != ctx.spec["section"]["hatch_alt"]["bronze"]:
                        out.append(f"{gid}: hatch {a.get_hatch()!r} against bronze hatch_alt")
    return out


def halt_z():
    """HALT-Z (P6i-swe 2.3): on the S6 script drawing the bronze bushings carry section.hatch_alt bronze (cut_hatch falls
    back for a material with no base pattern)."""
    return _res("HALT", _bronze(s6_script()[4]), "bronze bushings drawn OO")


def _render_bushings(spec_mut=None):
    """cut_hatch on the S6 bushing rows (the renderer's call) for every drawn piece of the cached script drawing."""
    P, spec, stack, figs, ctx = s6_script()
    sp = json.loads(json.dumps(spec))
    if spec_mut:
        spec_mut(sp)
    c = sc.Ctx(P=P, spec=sp, figs=figs, stack=stack, view=sp["view"])
    out = []
    for fig in figs.values():
        for ax in sc.real_figure(fig).axes:
            for gid in ("drill_bush_in_c", "iris_bush_in_c"):
                for a in sc._area_artists(ax, gid):
                    try:
                        h = sc.cut_hatch(c, "capture_end", _row(sp, gid), a)
                    except ValueError as e:
                        return [f"refused: {e}"]
                    if h != spec["section"]["hatch_alt"]["bronze"]:
                        out.append(f"{gid}: cut_hatch {h!r} against bronze hatch_alt")
    return out


def halt_b1():
    """HALT-B1: the fallback deleted (HATCH_ALT_FALLBACK False): cut_hatch gives the bushings no OO (refused)."""
    s6_script()   # the drawing of record first (built with the fallback); the plant reaches cut_hatch only
    with _flag(sc, "HATCH_ALT_FALLBACK", False):
        return _res("HALT", _render_bushings()[:1], "bronze bushings OO")


def halt_b2():
    """HALT-B2: a material with neither a base pattern nor an alternate (drill_bush_in_c hatch copper): refused by name."""
    return _res("HALT", _render_bushings(lambda sp: _row(sp, "drill_bush_in_c").__setitem__("hatch", "copper"))[:1], "no refusal")


def _groove_n_arc(n_arc):
    P = Params()
    spec = load_spec(S6)
    stack = check_stack.evaluate_spec(P, spec)
    names = stack["poses"]["capture_end"]["vars_z_A"]
    row = _row(spec, "arc_insert")
    want = [q for _s, q in sc.groove_section_polys(P, names, row, z_S=True, n_arc=sc.GROOVE_N_ARC)]
    got = [q for _s, q in sc.groove_section_polys(P, names, row, z_S=True, n_arc=n_arc)]
    return [f"arc_insert piece differs from groove_section_polys at GROOVE_N_ARC"] if any(
        not any(sc.poly_match(g, w) for w in want) for g in got) else []


def narc_z():
    """NARC-Z (P6i-swe 2.6): the arc groove piece at GROOVE_N_ARC equals the helper's piece."""
    return _res("NARC", _groove_n_arc(sc.GROOVE_N_ARC), "arc piece at GROOVE_N_ARC")


def narc_b():
    """NARC-B: the script drawing with n_arc 16: the piece differs."""
    return _res("NARC", _groove_n_arc(16), "arc piece at GROOVE_N_ARC")


HELP_SPLIT_BY = {"back_cap": ["flange_bolts"], "drill_flange": ["flange_bolts", "v_insert"], "iris_bevel": ["arc_insert"]}
HELP_TOL = 1e-6   # mm2


def _help_rects(s, offset=0.0):
    """Spec section rectangles (u_in, u_out, z_lo, z_hi) of one sketch at capture_end, tip-relative, u >= 0 half; the fill
    rows read section_u (flange_bolts) or r_in..r_out over their z_rule (v_insert, arc_insert) (P6j-swe 3.1)."""
    P = Params()
    spec = load_spec(SK / f"{s}_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    pose = "capture_end" if "capture_end" in stack["poses"] else next(iter(stack["poses"]))
    names = stack["poses"][pose]["vars_z_A"]
    zt = stack["poses"][pose]["tip_z_S"]
    fills = {"flange_bolts": None, "v_insert": ["race.v_insert_r_in", "race.v_insert_r_out"],
             "arc_insert": ["race.arc_insert_r_in", "race.arc_insert_r_out"]}
    out = {}
    for r in spec["features"]:
        if r["id"] in fills:
            r = dict(r, section=r.get("section_u") or fills[r["id"]])
        if not r.get("section"):
            continue
        f = stack["poses"][pose]["features"].get(r["id"])
        if f is None or f.get("z_min") is None:
            continue
        got = sc.section_pieces(P, names, r, (f["z_min"], f["z_max"]))
        off = offset if s == "s1" else 0.0
        out[r["id"]] = [(max(a, 0.0) + off, b + off, c - zt, d - zt) for a, b, c, d in got if b > 0]
    return out


def _help_area(rects, outside):
    """Area of U(rects) - U(outside), exact for rectangles by coordinate compression."""
    xs = sorted({v for r in rects + outside for v in (r[0], r[1])})
    zs = sorted({v for r in rects + outside for v in (r[2], r[3])})
    A = 0.0
    for i in range(len(xs) - 1):
        cx = (xs[i] + xs[i + 1]) / 2
        for j in range(len(zs) - 1):
            cz = (zs[j] + zs[j + 1]) / 2
            hit = lambda R: any(r[0] < cx < r[1] and r[2] < cz < r[3] for r in R)  # noqa: E731
            if hit(rects) and not hit(outside):
                A += (xs[i + 1] - xs[i]) * (zs[j + 1] - zs[j])
    return A


def _help(offset=0.0, split_by=None):
    """1.5 (d) P6c (P6j-swe 3.1, region rule): for each row R of HELP_SPLIT_BY and each sketch k in S1, S3, at
    capture_end, tip-relative, u >= 0: (a) U(S6 R) - U(Sk R) has area 0 (S6 adds no material); (b) U(Sk R) - U(S6 R) -
    U(S6 rows in SPLIT_BY[R]) has area 0 (every region S6 removes is held by a named row S6 draws). Tolerance HELP_TOL."""
    split_by = HELP_SPLIT_BY if split_by is None else split_by
    p6 = _help_rects("s6")
    out = []
    for k in ("s1", "s3"):
        pk = _help_rects(k, offset)
        for R in HELP_SPLIT_BY:
            a6, ak = p6.get(R, []), pk.get(R, [])
            if not ak or not a6:
                out.append(f"{k} {R}: no section pieces" + (" in S6" if not a6 else ""))
                continue
            fill = [q for b_ in split_by.get(R, []) for q in p6.get(b_, [])]
            extra = _help_area(a6, ak)
            miss = _help_area(ak, a6 + fill)
            if extra > HELP_TOL:
                out.append(f"{k} {R}: (a) S6 draws {extra:.3f} mm2 outside {k}")
            if miss > HELP_TOL:
                out.append(f"{k} {R}: (b) {miss:.3f} mm2 of {k} neither in S6 {R} nor in {split_by.get(R, [])}")
    return out


def help_z():
    """HELP-Z (P6j-swe 3.1): the region rule on the live specs."""
    return _res("HELP", _help(), "S1 and S3 regions of back_cap, drill_flange, iris_bevel equal S6's with its split rows")


def help_b1():
    """HELP-B1 (P6j-swe 3.3): S1's pieces offset +1 mm: (a) and (b) fire."""
    return _res("HELP", _help(offset=1.0), "regions equal")


def help_b2():
    """HELP-B2 (P6j-swe 3.3, new form): SPLIT_BY emptied: every split row fires (b)."""
    return _res("HELP", _help(split_by={}), "regions equal")


# ---------------------------------------------------------------- Topologist P6i-top rules

def rsp_b1():
    """R-SP B1 (K5): the hub piece moved 1 off the back face (vertices.hub_to + 1 with place r_out unchanged)."""
    def m(fig, ax, P, spec, stack, pid):
        for a in sc.tagged(ax["section"])["pinion_c"]:
            xy = a.get_xy()
            if len(xy) == 5 and abs(min(x for x, _ in xy) - P.get("pinion.r_heel")) < sc.TOL_Z:   # the hub rectangle
                a.set_xy([(x + 1.0, y) for x, y in xy])
                break
    return _verd(_f6().s6_ctx(mutate=m))


def rsp_b2():
    """R-SP B2 (K5): hub_d 70 (half 35 above the heel half 32.995): the pieces are refused by the premise."""
    try:
        return _verd(_f6().s6_ctx(values={"pinion.hub_d": 70}))
    except ValueError as e:   # the premise refuses the pieces by name
        return _res("S6-VERD", [f"refused: {e}"], "")


def rsp_b3():
    """R-SP B3 (K7): the pinions drawn unsplit (bore filled, PINION_SPLIT False): stub|pinion overlap."""
    import importlib
    with _flag(sc, "PINION_SPLIT", False):
        return _verd(_f6().s6_ctx(spec_mut=lambda sp: None))


def hull_b():
    """R-CT B (K7): arc_insert drawn 1 lower: v_insert|arc_insert hull distance below g_min 3."""
    return _verd(_f6().s6_ctx(mutate=lambda fig, ax, *a: _f6()._shift_art(sc.tagged(ax["section"])["arc_insert"], dz=-1.0)))


def hull_b2():
    """HULL-B (K7): HULL_OFF restores the refusal of a G pair with groove pieces on both sides."""
    with _flag(sc, "HULL_OFF", True):
        return _verd(_f6().s6_ctx(spec_mut=lambda sp: None))


def rhn_b():
    """R-HN rule 3 B (K7): a C pair between two rows that share no Axes (roller_carrier_b|drill_flange C)."""
    def mut(sp):
        _row(sp, "roller_carrier_b")["neighbours"].append({"id": "drill_flange", "class": "C", "g_min": 0, "source": "plant"})
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rst_b1():
    """R-ST B1 (K8): hanger_90_150 top end moved to x +1 (crossing) and drawn whole."""
    def mut(sp):
        r = _row(sp, "hanger_90_150")
        r["ends"]["top"][0] = f"({r['ends']['top'][0]}) + 1"
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rst_b2():
    """R-ST B2 (K8): hanger_210_150 drawn in section_full (past the band)."""
    def mut(sp):
        _row(sp, "hanger_210_150")["axes"] = ["section_full", "inset_plan"]
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rst_b3():
    """R-ST B3 (K8): the converse and the band fed the strip band (STAND_IN_CENTRELINE False)."""
    with _flag(sc, "STAND_IN_CENTRELINE", False):
        return _verd(_f6().s6_ctx(spec_mut=lambda sp: None))


def rcv1_b():
    """R-CV rule 1 B (K8): CONVERSE_SKIPS_ENTRIES False: rows named in a not_drawn entry judged again by the converse."""
    with _flag(sc, "CONVERSE_SKIPS_ENTRIES", False):
        return _verd(_f6().s6_ctx(spec_mut=lambda sp: None))


def _nd(sp, head):
    return next(e for e in sp["not_drawn"] if str(e.get("part", "")).startswith(head))


def rcv3_b1():
    """R-CV rule 3 B1 (K8): the anchor / lift motor entry deferred to S2 (plan view): (d1) fires."""
    def mut(sp):
        _nd(sp, "anchor block c")["owner"] = "S2 r12 plan"
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rcv3_b2():
    """R-CV rule 3 B2 (K8): the entry names a row S3 does not declare (node_block_270)."""
    def mut(sp):
        _nd(sp, "anchor block c")["rows"] = ["anchor_c", "liftmotor_c", "node_block_270"]
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rpt_b1():
    """R-PT B1 (K8): one in-plane flange bolt removed: the pattern positions differ."""
    return _verd(_f6().s6_1_b3())


def rpt_b2():
    """R-PT B2 (K8): flange bolt pattern phase 15 (no position in the plane, two drawn)."""
    def mut(sp):
        _nd(sp, "10 flange bolts")["phase"] = 15
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rpt_b3():
    """R-PT B3 (K8): the race-ball pattern entry without of."""
    def mut(sp):
        _nd(sp, "72 race balls").pop("of")
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rpk_b1():
    """R-PK B1 (K7): slot half-width 15 (stabilizer.pocket_half_width): the roller overlaps the slot wall."""
    return _verd(_f6().s6_ctx(values={"stabilizer.pocket_half_width": 15}))


def rpk_b2():
    """R-PK B2 (K7): no slots (the annulus_slots pieces dropped, the ring a disc annulus): roller overlap."""
    def mut(sp):
        _row(sp, "stabilizer_ring").pop("plan_poly")
        _row(sp, "stabilizer_ring")["projection_by_axes"]["inset_plan"] = "circle"
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rtk_b1():
    """R-TK B1 (K5): the drill-bevel ticks on the +u half (spec ticks.side +u, drawn as the spec says): they end in
    pinion_c."""
    def mut(sp):
        _row(sp, "drill_bevel")["ticks"]["side"] = "+u"
    return _verd(_f6().s6_ctx(spec_mut=mut))


def rtk_b2():
    """R-TK B2 (K5): the iris tick normal reversed (TICK_FLIP)."""
    with _flag(sc, "TICK_FLIP", {"iris_bevel": True}):
        return _verd(_f6().s6_ctx(spec_mut=lambda sp: None))


def rrb_b():
    """R-RB B (K5): the race drawn as a body circle pair under the bare row id as well as its balls."""
    from matplotlib.patches import Circle

    def m(fig, ax, P, spec, stack, pid):
        b = next(a for a in sc.tagged(ax["section"])["race:balls"])
        sc.draw("race", Circle(b.center, b.radius, fill=False), ax["section"])
    return _verd(_f6().s6_ctx(mutate=m))


# ---------------------------------------------------------------- Designer P6i-des premise: hatch legend

def legend_z():
    """LEGEND-Z (Designer P6i-des 1.12): the S6 script legend equals the patterns drawn."""
    ctx = s6_script()[4]
    out = []
    for _, c in sc.axes_contexts(ctx):
        if getattr(c, "axes_role", None) == "main":
            out += sc.hatch_legend_issues(c)
    return _res("LEGEND", out, "legend lists the drawn patterns")


def legend_b():
    """LEGEND-B: the legend text with bronze xx: it differs from the drawn bronze OO."""
    ctx = s6_script(fresh=True)[4]
    for f in ctx.figs.values():
        for ax in sc.real_figure(f).axes:
            for t in ax.texts:
                if t.get_gid() == sc.LEGEND_GID:
                    t.set_text(t.get_text().replace("bronze OO", "bronze xx"))
    out = []
    for _, c in sc.axes_contexts(ctx):
        if getattr(c, "axes_role", None) == "main":
            out += sc.hatch_legend_issues(c)
    return _res("LEGEND", out, "legend lists the drawn patterns")


cert_b = _guard(cert_b)   # DEPS fixtures carry the frozen-tree guard (DEPS-Z6 premise)
