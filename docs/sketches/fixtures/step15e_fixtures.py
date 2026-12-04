"""Controls registered at the 1.5 (d) iteration P6c (research/sean/cr_scratch/step1.5_engineer_draw_r1c.md): the Software
Engineer's P6j-swe items (judge budget BUDGET; multi-leader callout CALL; the K4 (b) leg of an unplaceable label K4UNPL,
Designer P6j-des Correction 1), the Topologist's P6j-top items (sym_of SYMOF, non-contact pairs F NF, no plan relief between
true-section rows CUTC, drawn z hull ZHULL, the cross-view hub lint RHUB, cropped k3 on every section Axes RCV2) and the
Designer's P6j-des premises (stub_at STUB, arrow in view ARROWV, legend row names LEGEND-B2). Every B is red on the
pre-change code: the plant restores the pre-change branch or value (a module flag), or deletes the new branch."""
import contextlib
import copy
import io
import math
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_sketch as cs  # noqa: E402
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec, load_yaml  # noqa: E402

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


def _d():
    import step15d_fixtures as d
    return d


def _f6():
    import s6_fixtures as f6
    return f6


def _row(spec, rid):
    return next(r for r in spec["features"] if r["id"] == rid)


def _s6_build(spec_mut=None, values=None):
    """(P, spec, stack, figs, ctx) of a fresh S6 script build with a spec mutation or overlay values (a build-time plant)."""
    P = Params()
    for k, v in (values or {}).items():
        P.leaves[k] = dict(P.leaves[k], value=v)
    spec = load_spec(S6)
    if spec_mut:
        spec_mut(spec)
    stack = check_stack.evaluate_spec(P, spec)
    figs = cs.load_module(SK / "s6_ring_gear.py", "s6_ring_gear").build(P, spec, stack)
    ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / "s6_ring_gear.py"],
                 overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
    ctx.record_name = cs.record_name("s6", 99)
    return P, spec, stack, figs, ctx


def _subs(ctx):
    return [c for _, c in sc.axes_contexts(ctx)] if sc.needs_split(ctx) else [ctx]


# ---------------------------------------------------------------- BUDGET (P6j-swe 2.1, 2.4)

BUDGET_VIEWS_RULE = ("plan_xy", "side_xz")   # the views the rule admits a budget in (the Z's own copy)


def _script_live(s):
    """(P, spec, stack, figs) of the live sN script build with the placer judge on (draw_cache, one build per run)."""
    import builders
    name = {"s1": "s1_side_poses", "s2": "s2_plan", "s3": "s3_jackscrew_section", "s4": "s4_base_section", "s6": "s6_ring_gear"}[s]
    path = SK / f"{name}.py"

    def make():
        P = Params()
        spec = load_spec(SK / f"{s}_spec.yaml")
        stack = check_stack.evaluate_spec(P, spec)
        return P, spec, stack, cs.load_module(path, name).build(P, spec, stack)
    return builders.draw_cache(f"{s} script live", [SK / f"{s}_spec.yaml", path], make)


def budget_issues(figs, view, spec=None):
    """BUDGET rule: per placer record, a label is drawn at its judge-off choice (placed budget true), or keeps its choice
    with its search stopped in the placer passes (budget_stop), exactly when its judge calls reached its budget (the row's
    label_budget, else NP_BUDGET; 1.5 (d) P6d) in a budget view; no label without the flag has more judge calls than its
    budget; no flag outside BUDGET_VIEWS_RULE."""
    rows_ = {r["id"]: r for r in (spec or {}).get("features", [])}
    out = []
    for pid, fig in figs.items():
        for ax in sc.real_figure(fig).axes:
            rec = getattr(ax, "_sc_placer", None)
            if not rec:
                continue
            v = getattr(ax, "sketch_view", None) or view
            calls = rec.get("judge_calls") or {}
            stop = set(rec.get("budget_stop") or [])
            for f, n in sorted(calls.items()):
                flag = (rec.get("placed", {}).get(f) or {}).get("budget") or f in stop
                pl_ = rec.get("placed", {}).get(f) or {}
                if pl_.get("free"):   # P9i-swe 3 D: a budget label at its free_space text
                    ft = ((rec.get("free_space") or {}).get(f) or {}).get("text")
                    if ft is None or any(abs(float(a_) - float(b_)) > 0.01 for a_, b_ in zip(ft, pl_.get("text") or [])):
                        out.append(f"{pid}/{f}: budget label flagged free, not at its free_space text")
                nb_ = sc.np_budget(rows_.get(f))
                if flag and v not in BUDGET_VIEWS_RULE:
                    out.append(f"{pid}/{f}: budget label in {v}, outside the budget views {BUDGET_VIEWS_RULE}")
                elif v in BUDGET_VIEWS_RULE and n >= nb_ and not flag:
                    out.append(f"{pid}/{f}: budget label not at its judge-off choice ({n} judge calls, no budget flag)")
                elif not flag and n > nb_:
                    out.append(f"{pid}/{f}: {n} judge calls over its budget {nb_} without the budget flag")
    return out


def budget_z():
    """BUDGET-Z (P6j-swe 2.4): the S2 r12 plan drawing (judge on): every label recorded budget true is drawn at its
    judge-off choice, no label without the flag has a judge count over NP_BUDGET."""
    P, spec, stack, figs = _script_live("s2")
    return _res("BUDGET", budget_issues(figs, "plan_xy", spec), "budget flags where the judge budget was spent, none elsewhere (S2)")


def budget_z2():
    """BUDGET-Z2: the same on the S1 r11 side drawings (four poses)."""
    P, spec, stack, figs = _script_live("s1")
    return _res("BUDGET", budget_issues(figs, "side_xz", spec), "budget flags where the judge budget was spent, none elsewhere (S1)")


def budget_b1():
    """BUDGET-B1: the fallback deleted (BUDGET_FALLBACK False): a label over budget is left unplaceable at cands[0].
    1.5 (d) P6d: NP_BUDGET 32 planted with it (no S2 r12 label reaches 64 since frame_upper_c's label is null; drill_tube
    reaches 32 with no passing candidate)."""
    with _flag(sc, "BUDGET_FALLBACK", False), _flag(sc, "NP_BUDGET", 32):
        P = Params()
        spec = load_spec(SK / "s2_spec.yaml")
        for r in spec["features"]:   # P9b re-plant: drill_tube's label_budget 4096 (Designer r2 S2) deleted with the fallback
            if r["id"] == "drill_tube":
                r.pop("label_budget", None)
        stack = check_stack.evaluate_spec(P, spec)
        figs = cs.load_module(SK / "s2_plan.py", "s2_plan").build(P, spec, stack)
        return _res("BUDGET", budget_issues(figs, "plan_xy", spec), "budget flags where the judge budget was spent")   # judged at the planted budget


def budget_b2():
    """BUDGET-B2: NP_BUDGET_VIEWS with section_yz added: an S6 label takes a judge-off choice in a section view."""
    with _flag(sc, "NP_BUDGET_VIEWS", sc.NP_BUDGET_VIEWS + ("section_yz",)):
        figs = _s6_build()[3]
    return _res("BUDGET", budget_issues(figs, "section_yz"), "no budget flag in a section view")


# ---------------------------------------------------------------- CALL (P6j-swe 4.4) and STUB (Designer P6j-des 1.3)

def call_issues(ctx, judge=True):
    """CALL: callout_leg_issues (no own artist, one leg per target from one start, ends on the target ink, stub_at) and
    the K4 (n) to (p) judge on each callout leg (fid = the leg's own row)."""
    out = []
    for c in _subs(ctx):
        out += sc.callout_leg_issues(c)
        if not judge:
            continue
        for pose, fig in c.figs.items():
            ax = fig.axes[0]
            calls = {r["id"] for r in c.spec.get("features", []) if r.get("kind") == "callout"}
            legs = [t for t in ax.texts if (t.get_gid() or "").startswith("label:")
                    and (t.get_gid()[len("label:"):].partition("@")[0] in calls)]
            if not legs:
                continue
            j = sc._np_axes_judge(ax, c.view)
            if j is None:
                continue
            rnd = sc.real_figure(ax.figure).canvas.get_renderer()
            kids = ax.get_children()
            for t in legs:
                d = sc.drawn_leader(t, rnd)
                if d is None:
                    continue
                lz = (t.get_zorder(), max(i for i, k in enumerate(kids) if k is t))
                own = sc.leader_own_row(t.get_gid(), c.spec, ax)
                out += [f"{t.get_gid()[len('label:'):]}: {m}" for m in j(pose, own, d, lz, sc._grey(t.arrow_patch.get_edgecolor()))]
    return out


def call_z():
    """CALL-Z (P6j-swe 4.4): S6 section_full: each callout row draws no artist of its own, len(leaders_to) leaders from one
    start, each ending on its target's drawn ink at its stub_at point; K4 (n) to (p) clean on them."""
    return _res("CALL", call_issues(_d().s6_script()[4]), "callouts drawn as their leaders, one per target, (n) to (p) clean")


def call_z2():
    """CALL-Z2: callout_hanger with two targets (both drawn struts, stub_at mid-strut): two legs from one start, each
    ending at its stub_at point (structure only; the leg to 210_270 crosses u = 0, the reason the spec keeps one target)."""
    return _res("CALL", call_issues(_s6_build(spec_mut=_two_targets)[4], judge=False), "two legs from one start")


def _two_targets(sp):
    # 2.R R4 (Software Engineer R3 FIX 5): retargeted to callout_cutter_joint (a margin callout; callout_hanger left the
    # margin for the inset, where the legs branch does not run)
    r = _row(sp, "callout_cutter_joint")
    r["leaders_to"] = ["drill_tube", "back_cap"]


def call_b1():
    """CALL-B1: the pre-P6c stub Line2D restored (CALLOUT_STUB_B): callout rows draw their own artist."""
    with _flag(sc, "CALLOUT_STUB_B", True):
        ctx = _s6_build()[4]
    return _res("CALL", [m for m in call_issues(ctx, judge=False) if "draws its own artist" in m], "no own artist")


def call_b2():
    """CALL-B2: the ink alias deleted (CALLOUT_ALIAS False) when the legs are judged: each leg's own row is the callout,
    which has no ink: (p) fires on each leg."""
    ctx = _d().s6_script()[4]
    with _flag(sc, "CALLOUT_ALIAS", False):
        out = call_issues(ctx)
    return _res("CALL", [m for m in out if "not on its row's ink" in m], "(p) clean on the legs")


def call_b3():
    """CALL-B3: two targets with the second leg dropped (CALLOUT_LEGS False): '1 leader for 2 targets'."""
    with _flag(sc, "CALLOUT_LEGS", False):
        ctx = _s6_build(spec_mut=_two_targets)[4]
    return _res("CALL", [m for m in call_issues(ctx, judge=False) if "leader for" in m], "one leader per target")


def stub_b():
    """STUB-B (Designer P6j-des 1.3 premise): the stub_at point moved 10 in u off the strut (STUB_OFFSET_B 10)."""
    with _flag(sc, "STUB_OFFSET_B", 10.0):
        ctx = _s6_build()[4]
    return _res("STUB", [m for m in call_issues(ctx, judge=False) if "stub_at premise" in m], "stub_at points on the target ink")


def stub_z():
    """STUB-Z: every S6 stub_at point lies on its target's drawn ink and the target's leg ends there."""
    return _res("STUB", [m for m in call_issues(_d().s6_script()[4], judge=False) if "stub_at" in m], "stub_at points on the target ink, legs end there")


# ---------------------------------------------------------------- K4UNPL (Designer P6j-des Correction 1)

def _cross_issues(ctx):
    return [m for c in _subs(ctx) for m in sc.leader_issues(c) if " cross" in m]


def k4unpl_z():
    """K4UNPL-Z: on the S6 script drawing no two leaders cross, the legs of unplaceable labels included."""
    return _res("K4UNPL", _cross_issues(_d().s6_script()[4]), "no two leaders cross, unplaceable legs included")


def _unpl_plant(ctx):
    """Two labels of section_full: A recorded unplaceable, its leg drawn across B's (start above B's start, end below
    B's anchor)."""
    for pose, fig in ctx.figs.items():
        for ax in sc.real_figure(fig).axes:
            if getattr(ax, "sketch_axes", None) != "section_full":
                continue
            anns = [t for t in ax.texts if (t.get_gid() or "").startswith("label:") and hasattr(t, "xy") and "@" not in t.get_gid()]
            a, b = anns[0], anns[1]
            (bx0, by0), (bx1, by1) = b.xyann, b.xy
            a.xyann = (bx0, by0 + 20.0)
            a.xy = (bx1, by1 - 20.0)
            rec = ax._sc_placer
            rec.setdefault("unplaceable", {})[a.get_gid()[len("label:"):]] = {"candidates": 1, "table": [], "final": ["plant"]}
            return a.get_gid()[len("label:"):], b.get_gid()[len("label:"):]


def k4unpl_b():
    """K4UNPL-B: the planted unplaceable leg crosses a placed leader; with K4B_SKIP_UNPL (the pre-change branch) the
    crossing is not tested."""
    ctx = _d().s6_script(fresh=True)[4]   # a copy: the plant mutates the drawing
    _unpl_plant(ctx)
    return _res("K4UNPL", _cross_issues(ctx), "no crossing")


# ---------------------------------------------------------------- ARROWV, LEGEND-B2 (Designer P6j-des 1.2, 1.1 premises)

def _arrow_issues(ctx):
    return [m for m in _k6(ctx) if "outside the Axes view" in m]


def arrowv_z():
    """ARROWV-Z: every S6 arrow row lies inside its Axes view (reaction arrow 25 under the cutter face, crop tip - 30)."""
    return _res("ARROWV", _arrow_issues(_d().s6_script()[4]), "every arrow inside its Axes view")


def arrowv_b():
    """ARROWV-B: drill.reaction_arrow_length 35: the tail lies below the section_full crop (tip - 30)."""
    return _res("ARROWV", _arrow_issues(_s6_build(values={"drill.reaction_arrow_length": 35})[4]), "every arrow inside its Axes view")


def legend_b2():
    """LEGEND-B2 (Designer P6j-des 1.1 B): the legend drawn without the row-name tail (the pre-change generator)."""
    ctx = _d().s6_script(fresh=True)[4]
    for f in ctx.figs.values():
        rf = sc.real_figure(f)
        sax = [ax for ax in rf.axes if getattr(ax, "sketch_axes", None) in ("section", "section_full")]
        with _flag(sc, "LEGEND_TAIL_OFF", True):
            old = sc.hatch_legend_text(ctx.spec, sax)
        for ax in rf.axes:
            for t in ax.texts:
                if t.get_gid() == sc.LEGEND_GID:
                    t.set_text(old)
    out = []
    for _, c in sc.axes_contexts(ctx):
        if getattr(c, "axes_role", None) == "main":
            out += sc.hatch_legend_issues(c)
    return _res("LEGEND", out, "legend lists the drawn patterns and row names")


# ---------------------------------------------------------------- SYMOF, NF (Topologist P6j-top items 1, 2)

def _symof(mut=None):
    sp = load_spec(S6)
    if mut:
        mut(sp)
    return [m for m in sc.c_pair_axes_issues(sp) if "drill_tube" in m]


def symof_z():
    """SYMOF-Z: roller_a, roller_b|drill_tube C rolling sym_of roller_c pass (s1) to (s3) on the live spec."""
    return _res("SYMOF", _symof(), "roller a, b to the barrel certified by symmetry from roller c")


def _nb(sp, a, b):
    return next(n for n in _row(sp, a)["neighbours"] if n["id"] == b)


def symof_b1():
    """SYMOF-B1: sym_of removed: the two C pairs share no Axes."""
    def m(sp):
        for r in ("roller_a", "roller_b"):
            _nb(sp, r, "drill_tube").pop("sym_of")
    return _res("SYMOF", _symof(m), "")


def symof_b2():
    """SYMOF-B2 (s1): roller_a placed 1 further out (place r_in + 1)."""
    def m(sp):
        pl = _row(sp, "roller_a")["place"]
        pl["r_in"] = f"{pl['r_in']} + 1"
    return _res("SYMOF", _symof(m), "")


def symof_b3():
    """SYMOF-B3 (s1, s3): roller_a sym_of roller_carrier_c (other z_rule and place; carrier c to the barrel is G)."""
    def m(sp):
        _nb(sp, "roller_a", "drill_tube")["sym_of"] = "roller_carrier_c"
    return _res("SYMOF", _symof(m), "")


def symof_b4():
    """SYMOF-B4 (s2): the barrel placed off the pattern axis (place r_in 1)."""
    def m(sp):
        _row(sp, "drill_tube")["place"]["r_in"] = 1
    return _res("SYMOF", _symof(m), "")


def _nf_plant(sp, cls="F"):
    r = _row(sp, "hanger_210_270")
    r["z_rule"]["z_min"] = f"{r['z_rule']['z_min']} - 25"
    r["ends"]["bottom"][2] = f"{r['ends']['bottom'][2]} - 25"
    if cls == "N":   # the pre-change declaration
        for row in sp["features"]:
            for n in row.get("neighbours") or []:
                pair = {row["id"], n["id"]}
                if n.get("class") == "F" and any(x.startswith("hanger_") for x in pair) and pair & {"ring", "stabilizer_ring"}:
                    n["class"] = "N"


def _k7(ctx):
    return [m for m in str(sc.CHECKS["K7"](ctx)["reason"]).split("; ") if "stabilizer_ring" in m and "hanger_210_270" in m]


def nf_b():
    """NF-B (Topologist P6j-top item 2): strut 210_270 bottom 25 lower (5 into the stabilizer ring): the F pair
    stabilizer_ring|hanger_210_270 fires K7 (as N it was silent)."""
    old = sc._summ
    sc._summ = lambda issues, n=6: "; ".join(map(str, issues))
    try:
        return _res("NF", _k7(_f6().s6_ctx(spec_mut=_nf_plant)), "")
    finally:
        sc._summ = old


def nf_z():
    """NF-Z: the 14 hanger|ring and stabilizer_ring|hanger pairs are F on the live spec and K7 holds them on the faithful
    drawing."""
    sp = load_spec(S6)
    out = []
    for row in sp["features"]:
        for n in row.get("neighbours") or []:
            pair = {row["id"], n["id"]}
            if any(x.startswith("hanger_") for x in pair) and pair & {"ring", "stabilizer_ring"} and n.get("class") == "N":
                out.append(f"{row['id']}|{n['id']} N (a non-contact pair is F)")
    old = sc._summ
    sc._summ = lambda issues, n=6: "; ".join(map(str, issues))
    try:
        r = sc.CHECKS["K7"](_f6().s6_ctx())
    finally:
        sc._summ = old
    out += [m for m in str(r["reason"]).split("; ") if r["result"] != "pass" and "hanger_" in m and ("ring|" in m or "|ring" in m)]
    return _res("NF", out, "14 non-contact hanger pairs F, K7 clean on them")


# ---------------------------------------------------------------- CUTC (Topologist TP-P6j-1), ZHULL (TP-P6j-2)

def _cutc_k7(ctx):
    old = sc._summ
    sc._summ = lambda issues, n=6: "; ".join(map(str, issues))
    try:
        r = sc.CHECKS["K7"](ctx)
    finally:
        sc._summ = old
    return [] if r["result"] == "pass" else [m for m in str(r["reason"]).split("; ")]


def cutc_z():
    """CUTC-Z: K7 with the true-section relief refused: the S6, S3, S4 script drawings clean."""
    import builders
    out = [f"s6 {m}" for m in _cutc_k7(_d().s6_script()[4])]
    for s in ("s3", "s4"):
        out += [f"{s} {m}" for m in _cutc_k7(builders._script_ctx(s))]
    return _res("CUTC", out, "K7 clean on S6, S3, S4 with no plan relief between true-section rows")


def cutc_b():
    """CUTC-B: the pinion hub planted 1 into the bushing flange (vertices.hub_to + 1): drill_bush_in_c|pinion_c overlap
    10.000 mm2 (CUTC_OFF, the pre-change relief, passes it as plan-contact)."""
    def m(sp):
        v = _row(sp, "pinion_c")["vertices"]
        v["hub_to"] = f"{v['hub_to']} + 1"
    return _res("CUTC", [x for x in _cutc_k7(_f6().s6_ctx(spec_mut=m)) if "pinion_c" in x and "drill_bush_in_c" in x], "")


def _k6(ctx):
    old = sc._summ
    sc._summ = lambda issues, n=6: "; ".join(map(str, issues))
    try:
        r = sc.CHECKS["K6"](ctx)
    finally:
        sc._summ = old
    return [] if r["result"] == "pass" else str(r["reason"]).split("; ")


def zhull_z():
    """ZHULL-Z (Topologist TP-P6j-2): every row's drawn z extent in every section Axes equals its z_rule band (K6) on the
    S6 faithful drawing."""
    return _res("ZHULL", [m for m in _k6(_f6().s6_ctx()) if "drawn z" in m], "drawn z extents equal the z_rule bands")


def zhull_b():
    """ZHULL-B: node_block_270 z_rule + 1 with its section_u unmoved: K6 fires in section_full."""
    def m(sp):
        zr = _row(sp, "node_block_270")["z_rule"]
        zr["z_min"], zr["z_max"] = f"{zr['z_min']} + 1", f"{zr['z_max']} + 1"
    return _res("ZHULL", [x for x in _k6(_f6().s6_ctx(spec_mut=m)) if "node_block_270" in x and "section_full" in x], "")


# ---------------------------------------------------------------- RHUB (R-HUB cross-view lint), RCV2 (R-CV rule 2)

def _hub(ctx):
    return sc.hub_view_issues(next(c for _, c in sc.axes_contexts(ctx) if getattr(c, "axes_role", None) == "main"))


def rhub_z():
    """RHUB-Z: the S6 section hub half-height and inset hub half-width both equal vertices.hub_h (15); the lint measured
    the hub in both Axes of every pinion row (a pass on no measurement is an issue)."""
    tr = []
    with _flag(sc, "HUB_LINT_TRACE", tr):
        out = _hub(_d().s6_script()[4])
    for pose, rid, got in tr:
        if len(got) < 2:
            out.append(f"{pose}/{rid}: hub measured in {sorted(got)} only (section and inset expected)")
    return _res("RHUB", out, "hub half 15 in the section and the inset: " + "; ".join(f"{rid} {sorted(g)}" for _, rid, g in tr))


def rhub_b():
    """RHUB-B: the inset hub drawn at w / 2 (HUB_INSET_W_B, the pre-P6b inset): 16.497 against 15."""
    with _flag(sc, "HUB_INSET_W_B", True):
        ctx = _s6_build()[4]
    return _res("RHUB", _hub(ctx), "")


def _k3crop(ctx):
    main = next(c for _, c in sc.axes_contexts(ctx) if getattr(c, "axes_role", None) == "main")
    return [m for m in sc.not_drawn_band_issues(main, main.parent) if "(k3)" in m]


def rcv2_z():
    """RCV2-Z (R-CV rule 2): k3 on both S6 section Axes: nothing visible above the crop."""
    return _res("RCV2", _k3crop(_d().s6_script()[4]), "the crop drawn in both section Axes")


def rcv2_b():
    """RCV2-B: section_full drawn 200 above the crop (its view top raised); with CROPK3_MAIN_ONLY (pre-change) unseen."""
    ctx = _d().s6_script(fresh=True)[4]   # a copy: the plant mutates the drawing
    for f in ctx.figs.values():
        for ax in sc.real_figure(f).axes:
            if getattr(ax, "sketch_axes", None) == "section_full":
                y0, y1 = ax.get_ylim()
                ax.set_ylim(y0, y1 + RCV2_RAISE)
    return _res("RCV2", _k3crop(ctx), "")


RCV2_RAISE = 700.0   # P9b: re-planted from 200 (the crop entry now reads detail T's top, jackscrew.top_guide_z + 10, Designer r2 F7)


def _rcv_above(ctx):
    """(ax, artist) pairs in section_full whose drawn extent reaches above that Axes' view top (the above-crop artists)."""
    out = []
    for f in ctx.figs.values():
        for ax in sc.real_figure(f).axes:
            if getattr(ax, "sketch_axes", None) != "section_full":
                continue
            for gid, arts in sc.tagged(ax).items():
                for a in arts:
                    ys = [p[1] for poly in sc.artist_polys(a) for p in poly]
                    if ys and max(ys) > max(ax.get_ylim()) + 0.05:
                        out.append((ax, a))
    return out


def rcv2_b2():
    """RCV2-B2 (FIX TP-P6k-1 v2): on a copy, every above-crop artist of section_full clipped to the figure box: the screw and
    column run above the Axes to the figure top. Silent on the P6c relief (CROPK3_P6C: no clip path passes)."""
    ctx = _d().s6_script(fresh=True)[4]
    for ax, a in _rcv_above(ctx):
        a.set_clip_box(ax.figure.bbox)
    return _res("RCV2", _k3crop(ctx), "")


def rcv2_b3():
    """RCV2-B3 (FIX TP-P6k-1 v1): on a copy, section_full set to adjustable 'datalim' and judged undrawn: the view as drawn
    ends above the crop. Silent on the P6c relief (CROPK3_P6C: the top read before the draw)."""
    ctx = _d().s6_script(fresh=True)[4]
    for f in ctx.figs.values():
        for ax in sc.real_figure(f).axes:
            if getattr(ax, "sketch_axes", None) == "section_full":
                y0, y1 = ax.get_ylim()
                ax.set_ylim(y0, y1 + RCV2_RAISE)   # P9b: re-planted with the RCV2-B raise (the crop entry at detail T's top)
                ax.set_adjustable("datalim")
    return _res("RCV2", _k3crop(ctx), "")


def rcv2_z2():
    """RCV2-Z2 (FIX TP-P6k-1 v2): on a copy, a clip path in data on every above-crop artist of section_full, the Axes clip box
    kept: matplotlib clips by both, nothing is visible above the crop. Fires 5 on the P6c relief (CROPK3_P6C)."""
    from matplotlib.path import Path as MP
    ctx = _d().s6_script(fresh=True)[4]
    for ax, a in _rcv_above(ctx):
        a.set_clip_path(MP([(-1000, 0), (1000, 0), (1000, 3000), (-1000, 3000), (-1000, 0)], closed=True), ax.transData)
    return _res("RCV2", _k3crop(ctx), "the crop drawn in both section Axes, clip path with the Axes clip box")


# ---------------------------------------------------------------- SIBL-RUN-B (P6j-swe 5.3)

def sibl_run_b():
    """SIBL-RUN-B: a runner control: --controls --only K6-B2,K6-B2b on a temporary manifest with K6-B2's reason cut to
    ["core_500"]: the run post-pass (sibling_lint on this run's rows) exits 1 with the sibling issue. Before P6c the run
    had no post-pass and K6-B2 matched on its own firing (exit 0)."""
    import argparse
    import yaml
    man = {e["id"]: e for e in load_yaml(cs.MANIFEST)["controls"]}
    e2 = dict(man["K6-B2"], reason=["core_500"], reason_values={})
    old_out = cs.output_path
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        mp = tmp / "manifest.yaml"
        mp.write_text(yaml.safe_dump({"controls": [e2, dict(man["K6-B2b"])]}, sort_keys=False), encoding="utf-8")

        def out_path(name, wip=True):
            p = tmp / "wip" / name
            p.parent.mkdir(parents=True, exist_ok=True)
            return p
        buf = io.StringIO()
        try:
            cs.output_path = out_path
            with contextlib.redirect_stdout(buf):
                rc = cs.controls(argparse.Namespace(only="K6-B2,K6-B2b", manifest=str(mp), jobs=1))
        finally:
            cs.output_path = old_out
    txt = buf.getvalue()
    hit = [ln.strip() for ln in txt.splitlines() if "K6-B2: reason and planted count match sibling K6-B2b" in ln]
    fired = rc == 1 and bool(hit)
    return {"id": "SIBL", "result": "fail" if fired else "pass",
            "reason": f"run exit {rc}; post-pass " + ("names K6-B2 against K6-B2b" if hit else "silent"), "n_issues": 1 if fired else 0}


# ---------------------------------------------------------------- PLC-Z2 (P6j-swe 2.4: PLC-Z extends to S2 and S1)

def plc_z2():
    """PLC-Z2: on the S2 r12 and S1 r11 script drawings every label placed by the judge (not unplaceable, no budget flag,
    search not stopped at the budget) has no K4 (n) to (p) firing."""
    out = []
    for s in ("s2", "s1"):
        P, spec, stack, figs = _script_live(s)
        ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / "x.py"])
        ctx.record_name = cs.record_name(s, 99)
        skip = set()
        for fig in figs.values():
            for ax in sc.real_figure(fig).axes:
                rec = getattr(ax, "_sc_placer", None) or {}
                skip |= set(rec.get("unplaceable") or {}) | set(rec.get("budget_stop") or [])
                skip |= {f for f, v in (rec.get("placed") or {}).items() if v.get("budget")}
        for c in _subs(ctx):
            c.record_name = ctx.record_name
            out += [f"{s} {m}" for m in sc.k4_np(c)[2] if m.split(": ", 1)[0].split("/", 1)[-1] not in skip]
    return _res("PLC", out, "every judge-placed S2 and S1 label has no K4 (n) to (p) firing")


# ---------------------------------------------------------------- P6k-swe 1: fast-tier Bs, plants on a copy of the cached S6 drawing
# Each B below plants after the build on a copy (s6_script(fresh=True)) and judges the same check branch as the build-time B
# it stands beside (STUB-B, ARROWV-B, RHUB-B, PLC-B stay in the full set for the build-time path).

def stub_b2():
    """STUB-B2: every stub_at point of the copy moved 10 in u after the build (the premise read, STUB-B's branch)."""
    ctx = _d().s6_script(fresh=True)[4]
    for f in ctx.figs.values():
        for ax in sc.real_figure(f).axes:
            st = getattr(ax, "_sc_stub_at", None)
            if st:
                ax._sc_stub_at = {c: {t: (p[0] + 10.0, p[1]) for t, p in m.items()} for c, m in st.items()}
    return _res("STUB", [m for m in call_issues(ctx, judge=False) if "stub_at premise" in m], "stub_at points on the target ink")


def arrowv_b2():
    """ARROWV-B2: on the copy, load_stall_down in section_full moved 400 in u (past the view edge u 340): both ends outside
    the Axes view."""
    ctx = _d().s6_script(fresh=True)[4]
    from matplotlib.patches import FancyArrowPatch
    for f in ctx.figs.values():
        for ax in sc.real_figure(f).axes:
            if getattr(ax, "sketch_axes", None) != "section_full":
                continue
            for a in sc.tagged(ax).get("load_stall_down", []):
                if isinstance(a, FancyArrowPatch) and getattr(a, "_posA_posB", None) is not None:
                    (x0, y0), (x1, y1) = a._posA_posB
                    a.set_positions((x0 + 400.0, y0), (x1 + 400.0, y1))
    return _res("ARROWV", _arrow_issues(ctx), "every arrow inside its Axes view")


def rhub_b2():
    """RHUB-B2: on the copy, pinion_c vertices.hub_h + 1.5 after the build: the drawn hub (15) differs from the key in every
    Axes that draws it."""
    ctx = _d().s6_script(fresh=True)[4]
    v = _row(ctx.spec, "pinion_c")["vertices"]
    v["hub_h"] = f"({v['hub_h']}) + 1.5"
    return _res("RHUB", _hub(ctx), "")


def plc_b2():
    """PLC-B2: on the copy, the leader end of the first score-0 label of the section Axes moved to the Axes view's lower
    left corner: K4 (n) to (p) fires on a label placed with score 0."""
    P, spec, stack, figs, ctx = _d().s6_script(fresh=True)
    un = _d()._unplaceable(figs)
    done = False
    for f in figs.values():
        for ax in sc.real_figure(f).axes:
            if done or getattr(ax, "sketch_axes", None) != "section":
                continue
            for t in ax.texts:
                g = t.get_gid() or ""
                if g.startswith("label:") and "@" not in g and hasattr(t, "xy") and g[len("label:"):] not in un:
                    (x0, x1), (y0, y1) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
                    t.xy = (x0 + 0.02 * (x1 - x0), y0 + 0.02 * (y1 - y0))
                    done = True
                    break
    fir = [m for m in _d()._np_firings(ctx) if m.split(": ", 1)[0].split("/", 1)[-1] not in un]
    return _res("PLC", fir, "no firing")
