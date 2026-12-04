"""Controls registered at Step 1.5 (h) P9b (research/sean/cr_scratch/step1.5_engineer_revision_r2b.md).

Rules and their premises (each B red on the pre-change code: by deletion of the clause, or by the flag that is the
pre-change form):
  POC       plant-only counting of a B on a live drawing (P9i-swe 3; check_sketch.plant_only, manifest field base).
  STUBE     K4 stub end (P9i-swe 1.5; M1 s15r1 S6 F3).
  TXA       K4 (i4), widened to every Axes text in section and side views (P9i-swe 1.4).
  WRAP      K4 label text match on a wrapped label (P9i-swe 1.7).
  FREE      white-space placer (P9i-swe 1.6).          YLAB  y-label clash (P9i-swe 1.8).
  M1PXK     M1PX shift-gap lint (P9i-swe 1.10).
  SUPSP     premise of the lever clause of support_sense_issue (Systems Engineer FIX SE1.5r2-1).
  LAT       label_at: the text at its spec point (kept: the Designer r2 values read it).
  LWITH     R1 label_with (Designer r2 inputs section 1).   LPOSES  R2 label_poses.   KEYMARK  R3 key mark.
  BLOCK     R4 block sub-artist (K5 admission, S6 F8 PSRU).   DETT  detail T (S6 F7, top stop A10).
  HDEP      section convention (3) by depth (Topologist P9i-top 4, S6 F5).
  NODE      strut node on a drawn partner line (Topologist P9i-top 5, S6 F6).
Live drawings come from step15e_fixtures._script_live (draw_cache, one build per run); plants are made on the copy
(figure plants) or by a check-time flag; a B that needs a build-time flag builds once (FREE-B, YLAB-B: full_only)."""
import contextlib
import copy
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle, Rectangle  # noqa: E402


def _res(cid, issues, ok_txt):
    return {"id": cid, "result": "fail" if issues else "pass", "reason": sc._summ(issues) if issues else ok_txt, "n_issues": len(issues)}


@contextlib.contextmanager
def _flags(mod, **kw):
    old = {k: getattr(mod, k) for k in kw}
    try:
        for k, v in kw.items():
            setattr(mod, k, v)
        yield
    finally:
        for k, v in old.items():
            setattr(mod, k, v)


def _live(s):
    """Ctx of the live sN script drawing (judge on, cached per run; a fresh copy per call)."""
    import step15e_fixtures as e
    P, spec, stack, figs = e._script_live(s)
    name = {"s1": "s1_side_poses", "s2": "s2_plan", "s3": "s3_jackscrew_section", "s4": "s4_base_section", "s6": "s6_ring_gear"}[s]
    c = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / f"{name}.py"],
               overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
    import check_sketch as cs
    c.record_name = cs.record_name(s, 99)
    return c


def _subs(ctx):
    return [c for _, c in sc.axes_contexts(ctx)] if sc.needs_split(ctx) else [ctx]


def _k4(ctx, needle=None):
    """Full K4 issue list over the Axes contexts (unlimited summary)."""
    iss = []
    old = sc._summ
    sc._summ = lambda issues, n=6: " § ".join(issues)
    try:
        for c in _subs(ctx):
            r = sc.k4(c)
            if r["result"] != "pass":
                iss += r["reason"].split(" § ")
    finally:
        sc._summ = old
    return [i for i in iss if needle is None or needle in i]


def _rules(ctx):
    out = []
    for c in _subs(ctx):
        with sc.label_rules(c.spec):   # P9r3b (Design Note 40 R1): the rules scoped, not left in the worker
            out += sc.label_rule_issues(c)
    return out


def _axes(ctx, aid):
    fig = next(iter(ctx.figs.values()))
    return next(a for a in fig.axes if getattr(a, "sketch_axes", None) == aid)


# ---------------------------------------------------------------- POC (P9i-swe 3)

_POC_BASE = ["live/a: base issue one (K4 q, fill)", "live/b: base issue two (K4 n2)"]


def poc_plant():
    return _res("POC", _POC_BASE + ["live/c: planted issue (K4 stack_z)"], "")


def poc_base():
    return _res("POC", list(_POC_BASE), "")


_POC_ENTRY = {"id": "POC-SYN", "check": "POC", "control": "B", "expected": "fires", "fixture": "step15r2b_fixtures.py::poc_plant",
              "base": "step15r2b_fixtures.py::poc_base", "reason": ["planted issue (K4 stack_z)"], "planted": 1}


def _poc(off):
    import check_sketch as cs
    with _flags(cs, POC_OFF=off):
        cs._POC_BASE.pop(_POC_ENTRY["base"], None)
        r = cs.run_control(dict(_POC_ENTRY))
        ok, obs = cs.compare(_POC_ENTRY, r)
    return _res("POC", [] if ok else [f"POC-SYN mismatch: {obs}"], f"POC-SYN matches its plant ({obs})")


def poc_z():
    """POC Z: a live-drawing B (two base issues, one planted) counted plant-only: matches its planted count 1."""
    return _poc(False)


def poc_b():
    """POC B (by deletion, POC_OFF): the same row counted absolutely: 3 issues against planted 1, a mismatch."""
    return _poc(True)


# ---------------------------------------------------------------- STUBE (P9i-swe 1.5), TXA (1.4), WRAP (1.7)

def _pfig(view="section_yz"):
    fig, ax = sc.setup_figure(view, "planted figure (p9b)")
    ax.set_xlim(-20, 320)
    ax.set_ylim(-20, 320)
    sc.draw("boss", Circle((100, 100), 20, fill=False, edgecolor="k", zorder=5), ax)
    return fig, ax


def _pctx(fig, view, spec=None):
    fig.canvas.draw()
    c = sc.Ctx(P=None, spec=spec or {"view": view, "features": []}, figs={"section" if view != "plan_xy" else "plan": fig}, view=view,
               script_paths=[HERE / "step15r2b_fixtures.py"])
    c.leader_drawn = True
    return c


def _txa(case, flags=None):
    fig, ax = _pfig("plan_xy" if case == "plan_note" else "section_yz")
    if case in ("under", "fill", "note", "plan_note"):
        r = Rectangle((220, 215), 80, 30, fill=(case == "fill"), facecolor="0.6", hatch=None if case == "fill" else "//", edgecolor="k", zorder=2)
    else:
        r = Rectangle((20, 220), 40, 40, fill=False, hatch="//", edgecolor="k", zorder=2)
    sc.draw("plate", r, ax)
    if case in ("note", "plan_note"):   # a plain Axes text (a tag), no label gid
        t = ax.text(260.0, 230.0, "tag 40", fontsize=sc.LABEL_FONTSIZE, ha="center", va="center")
        t.set_gid("tag:boss")
    else:
        a = ax.annotate("boss 40", xy=(114.14, 114.14), xytext=(260.0, 230.0), fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER,
                        annotation_clip=False, ha="center", va="center", arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
        a.set_gid("label:boss")
    c = _pctx(fig, "plan_xy" if case == "plan_note" else "section_yz")
    with _flags(sc, **(flags or {})):
        return [m for m in sc.text_overlap_issues(c) if "(i4)" in m]


def txa_z():
    """TXA Z: the label text off the hatched plate: no (i4)."""
    return _res("TXA", _txa("clear"), "label text off every part area")


def txa_b():
    """TXA B: a hatched plate under the label text: (i4) fires."""
    return _res("TXA", _txa("under"), "")


def txa_b2():
    """TXA B2: a filled plate under the label text: (i4) fires."""
    return _res("TXA", _txa("fill"), "")


def txa_b3():
    """TXA B3 (P9i-swe 1.4 widening): a plain Axes text (tag) over a hatched plate in a section view: (i4) fires."""
    return _res("TXA", _txa("note"), "")


def txa_pre_z():
    """TXA pre-change: B with TEXT_AREA_OFF, B3 with TXA_LABELS_ONLY (the r2 label-only reader), and the B3 plant in a
    plan view (plan views read labels only): silent."""
    iss = _txa("under", {"TEXT_AREA_OFF": True}) + _txa("note", {"TXA_LABELS_ONLY": True}) + _txa("plan_note")
    return _res("TXA", iss, "TEXT_AREA_OFF, TXA_LABELS_ONLY and the plan tag: silent")


def _stube(case, flags=None):
    fig, ax = _pfig()
    sc.draw("web", Rectangle((40, 20), 40, 20, fill=False, edgecolor="k", zorder=5), ax)
    ax._sc_stub_at = {"call_x": {"boss": (114.14, 114.14), "web": (60.0, 40.0)}}
    a0 = ax.annotate("boss and web", xy=(114.14, 114.14), xytext=(260.0, 230.0), fontsize=sc.LABEL_FONTSIZE, annotation_clip=False,
                     arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
    a0.set_gid("label:call_x")
    end = (60.0, 40.0) if case == "on" else (60.0, 90.0)
    a1 = ax.annotate("", xy=end, xytext=(260.0, 230.0), annotation_clip=False, arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
    a1.set_gid("label:call_x@web")
    spec = {"view": "section_yz", "features": [{"id": "call_x", "label": {"text": "boss and web", "key": None}, "leaders_to": ["boss", "web"]}]}
    c = _pctx(fig, "section_yz", spec)
    with _flags(sc, **(flags or {})):
        return [m for m in sc.anchor_record_issues(c) if "(K4 stub end)" in m]


def stube_z():
    """STUBE Z: each callout leg ends at its stub_at point."""
    return _res("STUBE", _stube("on"), "every callout leg ends at its stub_at point")


def stube_b():
    """STUBE B: the leg to web ends 50.00 above its stub point (S6 F3 form)."""
    return _res("STUBE", _stube("off"), "")


def stube_pre_z():
    """STUBE pre-change: the B plant with STUB_END False: silent."""
    return _res("STUBE", _stube("off", {"STUB_END": False}), "STUB_END False: silent")


def _wrap(txt):
    fig, ax = _pfig()
    a = ax.annotate(txt, xy=(114.14, 114.14), xytext=(260.0, 230.0), fontsize=sc.LABEL_FONTSIZE, annotation_clip=False,
                    arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
    a.set_gid("label:boss")
    spec = {"view": "section_yz", "features": [{"id": "boss", "label": {"text": "boss plate (wrapped on two lines)", "key": None}}]}
    c = _pctx(fig, "section_yz", spec)
    return [m for m in sc.k4(c)["reason"].split("; ") if "lacks text" in m]


def wrap_z():
    """WRAP Z: a label wrapped on two lines by the white-space search ('(' on line 2) passes the K4 text match."""
    return _res("WRAP", _wrap("boss plate\n(wrapped on two lines)"), "wrapped text matches its template")


def wrap_b():
    """WRAP B: the same wrapped text with one character changed fails the K4 text match."""
    return _res("WRAP", _wrap("boss plate\n(wrapped on two linez)"), "")


# ---------------------------------------------------------------- FREE (1.6), YLAB (1.8): full_only (build-time flags)

def _free_labels(ctx):
    out = set()
    for fig in ctx.figs.values():
        for ax in fig.axes:
            rec = getattr(ax, "_sc_placer", None) or {}
            out |= {f for f, v in (rec.get("free_space") or {}).items() if v.get("text") is not None}
    return out


def free_z():
    """FREE Z: live S3: no K4 issue names a label the white-space search placed."""
    c = _live("s3")
    fl = _free_labels(c)
    iss = [i for i in _k4(c) if any(f"/{f}:" in i for f in fl)]
    return _res("FREE", iss, f"{len(fl)} label(s) placed in white space, none in a K4 issue")


def free_b():
    """FREE B (by deletion, LABEL_FREE False): S3 drawn without the white-space search; K4 issues on the labels the
    live search places (absolute count)."""
    import check_stack
    import check_sketch as cs
    from sketch_loader import Params, load_spec
    fl = _free_labels(_live("s3"))
    with _flags(sc, LABEL_FREE=False):
        P = Params()
        spec = load_spec(SK / "s3_spec.yaml")
        stack = check_stack.evaluate_spec(P, spec)
        figs = cs.load_module(SK / "s3_jackscrew_section.py", "s3_jackscrew_section").build(P, spec, stack)
        c = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / "s3_jackscrew_section.py"],
                   overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
        c.record_name = cs.record_name("s3", 99)
        iss = [i for i in _k4(c) if any(f"/{f}:" in i for f in fl)]
    return _res("FREE", iss, "")


def ylab_z():
    """YLAB Z: live S2: no (i2) on the y axis label."""
    c = _live("s2")
    return _res("YLAB", [i for i in _k4(c) if "(i2)" in i and "'y (mm)'" in i], "no label over the y axis label")


def ylab_b():
    """YLAB B (TICK_YLABEL False): S2 drawn without the y-label clash: (i2) on 'y (mm)' (plant-only: the issues naming it)."""
    import check_stack
    import check_sketch as cs
    from sketch_loader import Params, load_spec
    with _flags(sc, TICK_YLABEL=False):
        P = Params()
        spec = load_spec(SK / "s2_spec.yaml")
        stack = check_stack.evaluate_spec(P, spec)
        figs = cs.load_module(SK / "s2_plan.py", "s2_plan").build(P, spec, stack)
        c = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / "s2_plan.py"],
                   overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
        c.record_name = cs.record_name("s2", 99)
        iss = [i for i in _k4(c) if "(i2)" in i and "'y (mm)'" in i]
    return _res("YLAB", iss, "")


# ---------------------------------------------------------------- M1PXK (1.10)

def m1pxk_z():
    """M1PXK Z: the four M1 control figures keep a gap of at least M1_SHIFT to every view limit in every Axes."""
    import check_sketch as cs
    figs = cs.builders_module().control_figures()
    iss = []
    for role, (fig, _c, _v) in figs.items():
        fig.canvas.draw()
        for sx in (cs.M1_SHIFT, -cs.M1_SHIFT):
            iss += cs.m1_gap_issues(fig, [(sx, sx)] * len(fig.axes), role)
    return _res("M1PXK", iss, f"control figures keep the gap {cs.M1_SHIFT} on every side")


def _m1pxk_plant():
    fig, ax = _pfig()
    sc.draw("edge_part", Rectangle((-20 + 0.02 * 340, 100), 40, 40, fill=False, edgecolor="k"), ax)   # ink 0.02 of the range from x-
    fig.canvas.draw()
    return fig


def m1pxk_b():
    """M1PXK B: planted ink 0.02 of the range from the x- limit, the view shifted toward it by 0.03: refused."""
    import check_sketch as cs
    return _res("M1PXK", cs.m1_gap_issues(_m1pxk_plant(), [(-0.03, 0.0)], "planted"), "")


def m1pxk_pre_z():
    """M1PXK pre-change: the B plant saved by m1_save with M1PX_K False returns no issue."""
    import os
    import tempfile
    import check_sketch as cs
    # P9r3 (Software Engineer r2c NOTE 2): under the harness temp root (the run's per-control folder), removed on exit
    root = os.environ.get(cs.RUN_TMP_ENV) or tempfile.gettempdir()
    with _flags(cs, M1PX_K=False), tempfile.TemporaryDirectory(prefix="m1pxk_", dir=root) as d:
        iss = cs.m1_save(_m1pxk_plant(), Path(d) / "p.png", "planted-token")
    return _res("M1PXK", iss, "M1PX_K False: no issue")


# ---------------------------------------------------------------- SUPSP (Systems Engineer FIX SE1.5r2-1)

def _supsp(mut, off=False):
    """support_sense_issue on every face link with face.support in the live S6 chains (spec mutation mut), the S6
    faithful drawing; the issues that name the SUPSP premise."""
    import s6_fixtures as s6f
    import check_sketch as cs
    sm = cs.load_module(SK / "checks_s6.py", "checks_s6")
    c = s6f.s6_ctx(spec_mut=mut) if mut else s6f.s6_ctx()
    iss = []
    with _flags(sm, SUPSP_OFF=off):
        for ch, links in (c.spec.get("chains") or {}).items():
            for l in links:
                if isinstance(l.get("face"), dict) and l["face"].get("support"):
                    w = sm.support_sense_issue(c, l, sm.SECTION_AXES)
                    if w and "SUPSP premise" in w:
                        iss.append(f"{ch}: {w}")
    return _res("SUPSP", iss, "lever clause premise holds (two journals, other is the other one)")


def _other_box(sp):
    for l in sp["chains"]["stall_down"]:
        if l["pair"] == ["iris_stub_c", "iris_bush_in_c"]:
            l["face"]["support"]["other"] = "support_box_c"


def _third_journal(sp):
    rows = {r["id"]: r for r in sp["features"]}
    rows["support_box_c"].setdefault("neighbours", []).append({"id": "iris_stub_c", "class": "C", "g_min": 0, "kind": "journal",
                                                               "source": "SUPSP-B2 plant: a third journal on iris_stub_c"})


def supsp_z():
    """SUPSP Z: the live spec (drill_stub_c and iris_stub_c, two journals each, other the other one)."""
    return _supsp(None)


def supsp_b1():
    """SUPSP B1: stall-down link face.support.other support_box_c (not a journal of iris_stub_c)."""
    return _supsp(_other_box)


def supsp_b2():
    """SUPSP B2: a third journal neighbour (support_box_c) on iris_stub_c."""
    return _supsp(_third_journal)


def supsp_pre_z():
    """SUPSP pre-change: B1 and B2 plants with SUPSP_OFF True: no premise issue."""
    iss = _supsp(_other_box, off=True)["n_issues"] + _supsp(_third_journal, off=True)["n_issues"]
    return _res("SUPSP", ["premise issue with SUPSP_OFF"] * iss, "SUPSP_OFF: B1, B2 plants silent")


# ---------------------------------------------------------------- LAT (label_at)

def lat_z():
    """LAT Z: live S3: each label_at row's text at its spec point."""
    return _res("LAT", [i for i in _rules(_live("s3")) if "(K4 label_at)" in i], "label_at texts at their points")


def _lat_moved(c):
    for r in c.spec["features"]:
        if r.get("id") == "nut_c" and r.get("label_at"):
            r["label_at"] = dict(r["label_at"], x=float(r["label_at"]["x"]) + 10)
    return c


def lat_b():
    """LAT B: S3 nut_c label_at x moved 10 in the spec after the drawing: the text is not at its point."""
    return _res("LAT", [i for i in _rules(_lat_moved(_live("s3"))) if "(K4 label_at)" in i], "")


def lat_pre_z():
    """LAT pre-change: the B plant with LAT_CHECK False: silent."""
    with _flags(sc, LAT_CHECK=False):
        return _res("LAT", [i for i in _rules(_lat_moved(_live("s3"))) if "(K4 label_at)" in i], "LAT_CHECK False: silent")


# ---------------------------------------------------------------- LWITH (R1), LPOSES (R2), KEYMARK (R3)

# 2.R R4 (Software Engineer R3 FIX 9): the Zs and LWITH-B keep only the K4 issues naming their premise rows (word-bounded),
# as LPOSES-B does; the full K4 of the live drawing is the sketch run's, not this control's (a fixture tied to a mutable
# live record, the 1.4 class)
import re as _re  # noqa: E402
_LWITH_ROWS = _re.compile(r"(?<![\w])(frame_upper_b|tie_post_b|descent_stop|descent_stop_post)(?![\w])")
_LPOSES_ROWS = _re.compile(r"(?<![\w])guide_b(?![\w])")


def _lwith_premise(issues):
    return [i for i in issues if _LWITH_ROWS.search(i)]


def lwith_z():
    """LWITH Z: live S2 (frame_upper_b with tie_post_b, descent_stop with descent_stop_post): K4 clean, premise holds."""
    return _res("LWITH", _lwith_premise(_k4(_live("s2"))), "S2 K4 clean with label_with (premise rows)")


def lwith_b():
    """LWITH B (by deletion, LABELWITH_ON False): the S2 drawing judged without label_with: the two leaders end in their
    equal-footprint partners."""
    with _flags(sc, LABELWITH_ON=False):
        return _res("LWITH", _lwith_premise(_k4(_live("s2"))), "")


def lwith_b2():
    """LWITH B2 (premise): frame_upper_b label_with names descent_stop_post (another place, no enclosure)."""
    c = _live("s2")
    for r in c.spec["features"]:
        if r["id"] == "frame_upper_b":
            r["label_with"] = ["descent_stop_post"]
    return _res("LWITH", [i for i in _rules(c) if "label_with premise" in i], "")


def lwith_b3():
    """LWITH B3 (by deletion, LABELWITH_Q2 False): S4 core_100 with label_with [drill_head, drill_tube_stub], the (q2)
    relief on the named uncut outline deleted."""
    with _flags(sc, LABELWITH_Q2=False):
        return _res("LWITH", _k4(_live("s4")), "")


def lposes_z():
    """LPOSES Z: live S1 (guide_b labelled at start and capture_end, the note at load and park): premise and K4 clean."""
    return _res("LPOSES", [i for i in _k4(_live("s1")) if _LPOSES_ROWS.search(i)], "S1 K4 clean with label_poses (premise rows)")


def lposes_b():
    """LPOSES B (by deletion, LABELPOSES_ON False): guide_b is due a label at load and park: no annotation there."""
    with _flags(sc, LABELPOSES_ON=False):
        return _res("LPOSES", [i for i in _k4(_live("s1")) if "guide_b" in i], "")


def lposes_b2():
    """LPOSES B2 (premise): guide_b declared moves true: refused at every pose."""
    c = _live("s1")
    for r in c.spec["features"]:
        if r["id"] == "guide_b":
            r["moves"] = True
    return _res("LPOSES", [i for i in _rules(c) if "label_poses premise" in i], "")


def lposes_b3():
    """LPOSES B3: the label_poses note removed from the load and park figures."""
    c = _live("s1")
    want = next(r for r in c.spec["features"] if r["id"] == "guide_b")["label_poses_note"]
    for fig in c.figs.values():
        for ax in fig.axes:
            for t in ax.texts:
                if want in t.get_text():
                    t.set_text(t.get_text().replace(want, ""))
    return _res("LPOSES", [i for i in _rules(c) if "(K4 label_poses)" in i], "")


def keymark_z():
    """KEYMARK Z: live S6: pinion_c mark '1', the figure note carries '1: drill pinion 16 T, axis above ring top 44.0'."""
    return _res("KEYMARK", [i for i in _rules(_live("s6")) if "key mark" in i], "key-mark note line present")


def keymark_b():
    """KEYMARK B: the key-mark line removed from the S6 figure note: refused."""
    c = _live("s6")
    for fig in c.figs.values():
        for ax in fig.axes:
            for t in ax.texts:
                if "1: drill pinion 16 T" in t.get_text():
                    t.set_text("\n".join(x for x in t.get_text().split("\n") if not x.startswith("1: drill pinion")))
    return _res("KEYMARK", [i for i in _rules(c) if "key mark" in i], "")


def keymark_b2():
    """KEYMARK B2: the mark text two characters ('12') in the spec: not one character, and the note line lacks '12: ...'."""
    c = _live("s6")
    for r in c.spec["features"]:
        if r["id"] == "pinion_c":
            r["label"] = dict(r["label"], text="12")
    return _res("KEYMARK", [i for i in _rules(c) if "key mark" in i], "")


def keymark_pre_z():
    """KEYMARK pre-change: the B plant with KEYMARK_ON False: silent."""
    with _flags(sc, KEYMARK_ON=False):
        return keymark_b() | {"id": "KEYMARK"}


# ---------------------------------------------------------------- BLOCK (R4), DETT (S6 F7)

def _k5(ctx, needle):
    out = []
    for c in _subs(ctx):
        old = sc._summ
        sc._summ = lambda issues, n=6: " § ".join(issues)
        try:
            r = sc.k5(c)
        finally:
            sc._summ = old
        if r["result"] != "pass":
            out += [i for i in r["reason"].split(" § ") if needle in i]
    return out


def block_z():
    """BLOCK Z: live S6: back_cap:psru admitted in both section Axes (corners, hatch, inside the bore)."""
    return _res("BLOCK", _k5(_live("s6"), "psru"), "PSRU block admitted")


def block_b():
    """BLOCK B (by deletion, BLOCK_ADMIT False): 'sub-artist psru has no admission rule' in section and section_full."""
    with _flags(sc, BLOCK_ADMIT=False):
        return _res("BLOCK", _k5(_live("s6"), "psru"), "")


def _block_wide(hw):
    c = _live("s6")
    for r in c.spec["features"]:
        if r["id"] == "back_cap":
            r["psru"] = dict(r["psru"], u=[f"-{hw:g}", f"{hw:g}"])
    for fig in c.figs.values():
        for ax in fig.axes:
            for a in sc.tagged(ax).get("back_cap:psru", []):
                xy = a.get_xy()
                a.set_xy([(math.copysign(hw, x) if abs(x) > 1 else x, y) for x, y in xy])
    return _res("BLOCK", _k5(c, "R4 premise"), "")


def block_b2():
    """BLOCK B2 (premise): the drawn block widened to u +-112 (spec and drawing), across the cup wall r 110 to 118."""
    return _block_wide(112.0)


def block_b3():
    """BLOCK B3 (premise, 1.5 (h) P9d, Topologist FIX TP1.5r2-1): the block widened to u +-125 (spec and drawing), across
    the cup wall r 110 to 118 and between the columns of the 9 x 9 grid (u +-124.9, +-93.7): silent on the grid code,
    2 overlaps (one per section Axes) on the exact path test."""
    return _block_wide(125.0)


def _block_piece(pts):
    """A drawn back_cap piece (closed Polygon under gid back_cap) planted in every S6 Axes that holds back_cap:psru."""
    from matplotlib.patches import Polygon
    c = _live("s6")
    for fig in c.figs.values():
        for ax in fig.axes:
            if sc.tagged(ax).get("back_cap:psru"):
                sc.draw("back_cap", Polygon(pts, closed=True, fill=False, edgecolor="k"), ax)
    return _res("BLOCK", _k5(c, "R4 premise"), "")


def block_b4():
    """BLOCK B4 (P9r3, Design Note 38 R2, Topologist TP1.5r2-1 repeat): a back_cap lug at u -112 to -95, z 1120 to 1130
    (z_S), across only the block's u0 edge: silent on the 4-vertex closed block path (CLOSEPOLY drops the u0 edge), 2
    overlaps (one per section Axes) with the first vertex repeated."""
    return _block_piece([(-112, 1120), (-95, 1120), (-95, 1130), (-112, 1130)])


def block_b5():
    """BLOCK B5 (P9r3, Design Note 38 R2): a back_cap piece wholly inside the block, u -98 to -90, z 1120 to 1130 (z_S),
    in its upper-left half: silent on the 4-vertex path (containment read the triangle (u0, z0), (u1, z0), (u1, z1))."""
    return _block_piece([(-98, 1120), (-90, 1120), (-90, 1130), (-98, 1130)])


def dett_z():
    """DETT Z: live S6: detail T drawn (stop_sleeve_c, screw_c, guide_c, bracket_guide_c, frame_upper_c): K9 clean there."""
    c = _live("s6")
    out = []
    for d, cc in sc.axes_contexts(c):
        if d["id"] == "detail_t":
            r = sc.k9(cc)
            out += [] if r["result"] == "pass" else [r["reason"]]
    return _res("DETT", out, "detail T rows drawn")


def dett_b():
    """DETT B: the detail T rows removed from the drawing (the top stop unanswered): K9 refuses in detail T."""
    c = _live("s6")
    ax = _axes(c, "detail_t")
    for g, arts in list(sc.tagged(ax).items()):
        if g.split(":")[0] in ("stop_sleeve_c", "guide_c", "bracket_guide_c"):
            for a in arts:
                a.remove()
    for t in list(ax.texts):
        if (t.get_gid() or "").startswith("label:stop_sleeve_c"):
            t.remove()
    out = []
    for d, cc in sc.axes_contexts(c):
        if d["id"] == "detail_t":
            old = sc._summ
            sc._summ = lambda issues, n=6: " § ".join(issues)
            try:
                r = sc.k9(cc)
            finally:
                sc._summ = old
            out += [] if r["result"] == "pass" else [i for i in r["reason"].split(" § ")]
    return _res("DETT", out, "")


# ---------------------------------------------------------------- HDEP (Topologist P9i-top 4), NODE (P9i-top 5)

def _depth(ctx, fn):
    out = []
    for c in _subs(ctx):
        if c.view not in sc.SECTION_VIEWS:
            continue
        for pose, fig in c.figs.items():
            out += fn(c, fig.axes[0], pose)
    return out


def hdep_z():
    """HDEP Z: live S6 and S3: every drawn piece of a beyond row (roller_carrier_a; S3 standoff) and the drawn struts
    dashed exactly where hidden."""
    return _res("HDEP", _depth(_live("s6"), sc.depth_issues) + _depth(_live("s3"), sc.depth_issues), "depth convention holds (S6, S3)")


def _hdep_solid(c):
    for fig in c.figs.values():
        for ax in fig.axes:
            for arts in sc.tagged(ax).values():
                for a in arts:
                    if getattr(a, "_sc_depth", None) is True:
                        a.set_linestyle("-")
    return c


def hdep_b():
    """HDEP B: the r2 form (hidden pieces drawn solid): carrier, 90_150 and 210_270 refused."""
    return _res("HDEP", _depth(_hdep_solid(_live("s6")), sc.depth_issues), "")


def hdep_pre_z():
    """HDEP pre-change: the B plant with HDEP_CHECK False: silent."""
    with _flags(sc, HDEP_CHECK=False):
        return _res("HDEP", _depth(_hdep_solid(_live("s6")), sc.depth_issues), "HDEP_CHECK False: silent")


def hdep_b2():
    """HDEP B2 (premise): drill_tube place r_in 10 (a revolved cut row used as a depth occluder without the
    axisymmetric place): spec error."""
    c = _live("s6")
    for r in c.spec["features"]:
        if r["id"] == "drill_tube":
            r["place"] = dict(r["place"], r_in=10)
    return _res("HDEP", [i for i in _depth(c, sc.depth_issues) if "HDEP premise" in i], "")


def node_z():
    """NODE Z: live S6: each drawn strut node on a drawn partner line (ring:beyond_edge at the 210_270 top node)."""
    return _res("NODE", _depth(_live("s6"), sc.node_issues), "strut nodes on partner lines")


def _node_drop(c):
    for fig in c.figs.values():
        for ax in fig.axes:
            for a in sc.tagged(ax).get("ring:beyond_edge", []):
                a.remove()
    return c


def node_b():
    """NODE B: the r2 form (no partner edge): the hanger_210_270 top node 12.50 from ring ink."""
    return _res("NODE", _depth(_node_drop(_live("s6")), sc.node_issues), "")


def node_pre_z():
    """NODE pre-change: the B plant with NODE_CHECK False: silent."""
    with _flags(sc, NODE_CHECK=False):
        return _res("NODE", _depth(_node_drop(_live("s6")), sc.node_issues), "NODE_CHECK False: silent")


# ---------------------------------------------------------------- BUDGET lint amendment (P9i-swe 3 D)

def budget_b4():
    """BUDGET-B4 (by deletion, BUDGET_FREE False): S1 drawn with the r2 record form (a budget label placed by the
    white-space search loses its budget flag): budget labels over their budget with no flag."""
    import check_stack
    import check_sketch as cs
    import step15e_fixtures as e
    from sketch_loader import Params, load_spec
    with _flags(sc, BUDGET_FREE=False):
        P = Params()
        spec = load_spec(SK / "s1_spec.yaml")
        stack = check_stack.evaluate_spec(P, spec)
        figs = cs.load_module(SK / "s1_side_poses.py", "s1_side_poses").build(P, spec, stack)
    return _res("BUDGET", e.budget_issues(figs, "side_xz", spec), "")


def budget_b5():
    """BUDGET-B5: the cached S1 drawing with the free-space record of stabilizer_ring (load) moved 10 in x: the label is
    flagged free and not at its free_space text."""
    import step15e_fixtures as e
    P, spec, stack, figs = e._script_live("s1")
    # 2.R R4 (Software Engineer R3 FIX 8): the first label a placer record flags free with a free_space text, poses in
    # figure order (was stabilizer_ring at load by name, unplaced at 2.R: TypeError; at R4 the load record holds only
    # ring and stabilizer_ring, both without a text)
    fid = None
    for _pose, _fig in figs.items():
        rec = _fig.axes[0]._sc_placer
        fid = next((k for k, v in (rec.get("free_space") or {}).items() if v and v.get("text") is not None), None)
        if fid is not None:
            break
    if fid is None:
        return _res("BUDGET", [], "no placer record flags a free label with a text (the B has no subject)")
    t = rec["free_space"][fid]["text"]
    rec["free_space"][fid]["text"] = [t[0] + 10.0, t[1]]
    return _res("BUDGET", [i for i in e.budget_issues(figs, "side_xz", spec) if "flagged free" in i], "")


# ---------------------------------------------------------------- P9r3b (research/sean/cr_scratch/step1.5_engineer_revision_r3b.md)
#   SUBNOTE  K4 reads the sub-artist note line (Designer r3 FIX W1).
#   DRAW     DRAW-Z3, DRAW-B7: the label rules scoped by sketch_common.label_rules (Software Engineer r3 FIX 3, Design Note 40 R1).
#   SLICE    checks_s4.slice_numbers reads one kerf datum (Loftsman LF1.5r3-1, Designer K1; Design Note 40 R2).
#   K2-B8    drill.kerf_standoff_jig held to drill.head_length by its expr (Designer r3 FIX K2).

def _subnote_drop(c, poses=None):
    """The live drawing with the script's sub_note_lines append deleted: every figure text equal to a sub-artist note
    line (sketch_common.sub_note_lines) removed at poses (every pose when None)."""
    lines = {" ".join(t.split()) for t in sc.sub_note_lines(c.spec, c.P)}
    for pose, fig in c.figs.items():
        if poses is not None and pose not in poses:
            continue
        for ax in sc.real_figure(fig).axes:
            for t in list(ax.texts):
                if " ".join(t.get_text().split()) in lines:
                    t.remove()
    return c


def _subnote(c):
    return [i for i in _rules(c) if "(K4 sub note)" in i]


def subnote_z():
    """SUBNOTE Z: live S3 (one figure) and live S4 (figures carrier and liner): the -X wing note line printed once in
    each figure that draws the wing: clean."""
    return _res("SUBNOTE", _subnote(_live("s3")) + _subnote(_live("s4")), "S3 and S4: the sub-artist note line once per figure")


def subnote_b():
    """SUBNOTE B: live S3 with the sub_note_lines append deleted (the wing drawn, no text names it): fires once."""
    return _res("SUBNOTE", _subnote(_subnote_drop(_live("s3"))), "")


def subnote_b2():
    """SUBNOTE B2: live S4 with the note line removed from figure 2 (pose liner) only: fires once."""
    return _res("SUBNOTE", _subnote(_subnote_drop(_live("s4"), poses=("liner",))), "")


def subnote_pre_z():
    """SUBNOTE pre-change: the B plant with SUBNOTE_ON False (K4 before P9r3b reads no note line): silent."""
    with _flags(sc, SUBNOTE_ON=False):
        return subnote_b() | {"id": "SUBNOTE"}


def _label_state(plant=False):
    """DRAW-Z3 / DRAW-B7: k4, k4_np, leader_drawn_issues and leader_issues on the live S1, S2 and S4 specs (the specs
    with label_with or label_poses; no figures), place_labels on a blank Axes with the S4 spec; then the patch guard
    (builders.patched_callables over sketch_common and check_stack) and the contents of LABEL_WITH and LABEL_POSES.
    plant: set_label_rules(S4 spec) called outside label_rules after the calls (the pre-P9r3b state every entry point
    left). The dicts are cleared on exit, so the plant reaches no later control in the worker."""
    import check_stack
    from sketch_loader import Params, load_spec
    b = sys.modules.get("builders") or __import__("builders")
    P = Params()
    mods = (sc, check_stack)
    try:
        before = set(b.patched_callables(mods))
        s4 = None
        for s in ("s1", "s2", "s4"):
            spec = load_spec(SK / f"{s}_spec.yaml")
            s4 = spec
            c = sc.Ctx(P=P, spec=spec, figs={}, view=spec["view"])
            sc.k4(c)
            sc.k4_np(c)
            sc.leader_drawn_issues(c)
            sc.leader_issues(c)
        fig, ax = sc.setup_figure("section_yz", "blank (label state)")
        sc.place_labels(ax, s4, P)
        if plant:
            sc.set_label_rules(s4)
        new = set(b.patched_callables(mods)) - before
        state = {"LABEL_WITH": len(sc.LABEL_WITH), "LABEL_POSES": len(sc.LABEL_POSES)}
    finally:
        sc.LABEL_WITH.clear()
        sc.LABEL_POSES.clear()
    iss = [f"label rules left set: sketch_common.{k} ({n} entries; patch guard {'lists it' if f'sketch_common.{k}' in new else 'silent'})"
           for k, n in state.items() if n or f"sketch_common.{k}" in new]
    return _res("DRAW", iss, "LABEL_WITH and LABEL_POSES {} after every entry point; the patch guard lists neither")


def draw_z3_label_rules():
    """DRAW-Z3 (Software Engineer r3 FIX 3, Design Note 40 R1): every label-rule entry point leaves LABEL_WITH and
    LABEL_POSES as it found them ({}): clean. Red on the pre-P9r3b code (k4 left the S4 rules set)."""
    return _label_state()


def draw_b7_label_rules():
    """DRAW-B7: the DRAW-Z3 calls, then set_label_rules(S4 spec) outside label_rules: the dicts stay set and the patch
    guard lists them (the P9r3-1 state that made DRAW-Z2 order-dependent)."""
    return _label_state(plant=True)


def _slice(kerf=None):
    """SLICE: checks_s4.slice_numbers on the live keys (params drill.kerf_standoff set to kerf when given) judged for one
    kerf datum: the kerf centre and the dome pole one iris.face_radius_core apart, and the dish the right way round
    (the slice at r 50 not longer than on the axis, the surface stubs not shorter than the axis stubs)."""
    import check_sketch as cs
    from sketch_loader import Params
    s4 = cs.load_module(SK / "checks_s4.py", "checks_s4")
    P = Params()
    if kerf is not None:
        P.leaves["drill.kerf_standoff"] = dict(P.leaves["drill.kerf_standoff"], value=kerf)
    n = s4.slice_numbers(P)
    r_s = P.get("iris.face_radius_core")
    iss = []
    if abs(n["kerf_centre"] - n["dome_pole"] - r_s) > 0.01:
        iss.append(f"kerf centre {n['kerf_centre']:.3f} - dome pole {n['dome_pole']:.3f} = {n['kerf_centre'] - n['dome_pole']:.3f}, "
                   f"not iris.face_radius_core {r_s:.4f} (two kerf data)")
    for a, b_, what in (("slice_min_surface", "slice_min_axis", "least slice"), ("stub_075_axis", "stub_075_surface", "0.75 m stub on the stop"),
                        ("stub_axis", "stub_surface", "100 mm core stub on the carrier")):
        if n[a] > n[b_] + 1e-9:
            iss.append(f"{what}: {a} {n[a]:.3f} > {b_} {n[b_]:.3f} (dish inverted)")
    return _res("SLICE", iss, f"one kerf datum: kerf centre {n['kerf_centre']:.3f}, pole {n['dome_pole']:.3f}; least slice "
                              f"{n['slice_min_axis']:.2f} (axis) / {n['slice_min_surface']:.2f} (r 50)")


def slice_z():
    """SLICE Z (Design Note 40 R2): live keys: slice_numbers on the params kerf and pole (106.369 basis): clean. Red on the
    P9r3 form (kerf centre from drill.kerf_standoff_jig 70, pole from params drill.dome_pole_offset)."""
    return _slice()


def slice_b():
    """SLICE B: params drill.kerf_standoff set to the jig value 70 with drill.dome_pole_offset left at 34.93 (the P9r3
    mixed form, LF1.5r3-1): kerf centre and pole 35.07 apart, the three dish pairs inverted: fires 4."""
    return _slice(kerf=70.0)


def k2_b8():
    """K2-B8 (Designer r3 FIX K2): live overlay with drill.kerf_standoff_jig 71 (its expr drill.head_length kept): the
    kerf line no longer follows the head top: K2 fires once. On the P9r3 overlay (no expr) the same edit passes K2."""
    b = sys.modules.get("builders") or __import__("builders")
    return b._k2_overlay({"drill.kerf_standoff_jig": 71})
