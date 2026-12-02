"""Controls registered at Step 1.5 (h) r2 (research/sean/cr_scratch/step1.5_engineer_revision_r2.md).

Q: K4 (q), the drawn leader against every part area it crosses or runs inside (orchestrator A.4 on the M1 s15r1 leader
findings), one Z and one B per artist kind (hatch, fill, cut outline, own part, uncut end-inside, plan underlay, nested
target), on a planted figure; every B is silent with sc.NPQ_OFF True (the pre-change reader, Q-PRE-Z).
TXL: K4 (i3), a drawn part line through a label's text (M1 s15r1 S2 F1).
SUPS: the support-sense clause of checks_s6 (Topologist 1.5 (e) TP1.5e-1).
M1PX: distinct pixels per M1 control instance (Software Engineer note on byte-identical M1 control figures)."""
import hashlib
import io
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


# ---------------------------------------------------------------- Q: planted figures

def _q_fig(case, view="section_yz"):
    """A planted figure (equal aspect): label 'boss 40' with a leader from (260, 230) to the rim of row boss (circle r 20
    at (100, 100), unfilled solid outline) at 45 deg, end gap 0. case plants one part on or off the leader's path:
      clean_*   the part beside the path (Z);   hatch, fill, cut, uncut_end, nested, own, under, over (B or Z per kind).
    The leader runs from (260, 230) to (114.14, 114.14)."""
    from matplotlib.patches import Circle, Polygon, Rectangle
    fig, ax = sc.setup_figure(view, "planted figure (q)")
    ax.set_xlim(-20, 320)
    ax.set_ylim(-20, 320)
    anc = (100 + 20 * math.cos(math.radians(45)), 100 + 20 * math.sin(math.radians(45)))
    txt = (260.0, 230.0)
    boss_kw = {"fill": False, "edgecolor": "k", "zorder": 5}
    on_path = Polygon([(170, 150), (200, 150), (200, 200), (170, 200)], closed=True)   # the path crosses x 170..200 at y 166..198
    off_path = Polygon([(20, 220), (60, 220), (60, 260), (20, 260)], closed=True)
    if case in ("hatch", "clean_hatch"):
        p = on_path if case == "hatch" else off_path
        p.set(fill=False, hatch="//", edgecolor="k", zorder=2)
        sc.draw("plate", p, ax)
    if case in ("fill", "clean_fill"):
        p = on_path if case == "fill" else off_path
        p.set(fill=True, facecolor="0.6", edgecolor="k", zorder=2)
        sc.draw("motor", p, ax)
    if case in ("cut", "uncut_cross"):   # row wall: a hatched piece off the path; its outline piece on the path
        sc.draw("wall", Rectangle((20, 20), 30, 30, fill=False, hatch="//" if case == "cut" else None, edgecolor="k", zorder=2), ax)
        on_path.set(fill=False, edgecolor="k", zorder=2)
        sc.draw("wall:skin", on_path, ax)
    if case in ("uncut_end", "nested", "nested_straddle"):   # an unfilled solid outline of row bracket around the leader end
        if case == "uncut_end":   # holds the end; the boss reaches out of it (a clean end outside exists)
            br = Rectangle((105, 105), 40, 40, fill=False, edgecolor="k", zorder=2)
        elif case == "nested_straddle":   # P9i-top 3: low corner 81, the boss 1.00 outside the bracket edge
            br = Rectangle((81, 81), 60, 60, fill=False, edgecolor="k", zorder=2)
        else:   # holds the whole boss
            br = Rectangle((70, 70), 60, 60, fill=False, edgecolor="k", zorder=2)
        sc.draw("bracket", br, ax)
    if case == "own":   # the leader enters the boss's own hatched web and runs through it to the far rim
        sc.draw("boss:web", Rectangle((60, 60), 80, 80, fill=False, hatch="//", edgecolor="k", zorder=3), ax)
        anc = (100 - 20 * math.cos(math.radians(45)), 100 - 20 * math.sin(math.radians(45)))
    if case in ("under", "over"):   # plan: a filled plate drawn below (under) or above (over) the boss, across the path
        on_path.set(fill=True, facecolor="0.6", edgecolor="k", zorder=1 if case == "under" else 9)
        sc.draw("deck", on_path, ax)
    if case == "under_encl":   # P9i-top 2: a filled deck 60..210 square drawn below, enclosing the boss
        sc.draw("deck", Polygon([(60, 60), (210, 60), (210, 210), (60, 210)], closed=True, fill=True, facecolor="0.6", edgecolor="k", zorder=1), ax)
    sc.draw("boss", Circle((100, 100), 20, **boss_kw), ax)
    a = ax.annotate("boss 40", xy=anc, xytext=txt, fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER, annotation_clip=False,
                    ha="center", va="center", arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
    a.set_gid("label:boss")
    fig.canvas.draw()
    c = sc.Ctx(P=None, spec={"view": view, "features": []}, figs={"plan" if view == "plan_xy" else "section": fig}, view=view,
               script_paths=[HERE / "step15r2_fixtures.py"])
    c.leader_drawn = True
    return c


def _q(case, view="section_yz", flags=None):
    old = {k: getattr(sc, k) for k in (flags or {})}
    try:
        for k, v in (flags or {}).items():
            setattr(sc, k, v)
        iss = [m for m in sc.k4_np(_q_fig(case, view))[0] if "(K4 q" in m]
    finally:
        for k, v in old.items():
            setattr(sc, k, v)
    return _res("Q", bool(iss), sc._summ(iss) if iss else f"{case}: no K4 q firing", len(iss))


def q_hatch_z():
    """Q Z (hatch): a hatched part beside the leader's path: no firing."""
    return _q("clean_hatch")


def q_hatch_b():
    """Q B (hatch, q1): the leader crosses a hatched part of another row."""
    return _q("hatch")


def q_fill_z():
    """Q Z (fill): a filled part beside the path: no firing."""
    return _q("clean_fill")


def q_fill_b():
    """Q B (fill, q1): the leader crosses a filled (0.6 grey) part of another row."""
    return _q("fill")


def q_cut_z():
    """Q Z (uncut outline crossed): an unfilled solid outline of a row with no hatch in the Axes, crossed: no firing."""
    return _q("uncut_cross")


def q_cut_b():
    """Q B (cut outline, q1): the same outline piece, its row hatched elsewhere in the Axes (a cut part): fires."""
    return _q("cut")


def q_end_b():
    """Q B (q3): the leader ends inside an unfilled solid outline of another row; the target reaches outside it."""
    return _q("uncut_end")


def q_nested_z():
    """Q Z (q3 nested): the target wholly inside the other row's outline: no firing."""
    return _q("nested")


def q_nested_b():
    """Q B (q3 nested, by deletion): the same figure with NPQ_NESTED False: fires."""
    return _q("nested", flags={"NPQ_NESTED": False})


def q_own_b():
    """Q B (q2): the leader runs through the target's own hatched web to the far rim."""
    return _q("own")


def q_under_z():
    """Q Z (plan underlay, P9i-top 2): plan view, a filled deck drawn below the target that encloses it (60..210 square):
    no firing."""
    return _q("under_encl", view="plan_xy")


def q_under_b():
    """Q B (plan underlay, by deletion): the enclosing deck with NPQ_UNDERLAY False: fires."""
    return _q("under_encl", view="plan_xy", flags={"NPQ_UNDERLAY": False})


def q_under_b2():
    """Q B2 (plan underlay premise, P9i-top 2): a filled deck drawn below the target, across the path but off the target
    (the r2 Q-UNDER-Z figure, admitted on draw rank alone): fires."""
    return _q("under", view="plan_xy")


def q_under_b2_pre_z():
    """Q-UNDER-B2 plant with NPQ_UNDER_ENCL False (the r2 rank-only underlay): silent."""
    return _q("under", view="plan_xy", flags={"NPQ_UNDER_ENCL": False})


def q_nested_b2():
    """Q B2 (q3 nested premise, P9i-top 3): the bracket moved to low corner 81, the boss 1.00 outside its edge: fires."""
    return _q("nested_straddle")


def q_over_b():
    """Q B (plan, drawn above): a filled deck drawn above the target across the path: fires."""
    return _q("over", view="plan_xy")


def q_pre_z():
    """Q pre-change: every planted B with NPQ_OFF True (the reader before r2) is silent. A Z: no firing on any plant."""
    fired = []
    for case, view in (("hatch", "section_yz"), ("fill", "section_yz"), ("cut", "section_yz"), ("uncut_end", "section_yz"),
                       ("own", "section_yz"), ("over", "plan_xy")):
        r = _q(case, view, flags={"NPQ_OFF": True})
        if r["result"] == "fail":
            fired.append(f"{case}: {r['reason']}")
    return _res("Q", bool(fired), "; ".join(fired) if fired else "NPQ_OFF: six plants silent (the pre-change reader)", len(fired))


# ---------------------------------------------------------------- TXL: K4 (i3)

def _txl(case, flags=None):
    from matplotlib.lines import Line2D
    fig, ax = sc.setup_figure("plan_xy", "planted figure (i3)")
    ax.set_xlim(-20, 320)
    ax.set_ylim(-20, 320)
    from matplotlib.patches import Circle
    sc.draw("boss", Circle((100, 100), 20, fill=False, edgecolor="k", zorder=5), ax)
    a = ax.annotate("boss 40", xy=(114.14, 114.14), xytext=(260.0, 230.0), fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER,
                    annotation_clip=False, ha="center", va="center", arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
    a.set_gid("label:boss")
    y = 230.0 if case == "through" else 290.0
    ln = Line2D([200, 320], [y, y], color="k", linewidth=1)
    ln.set_gid("rail")
    ax.add_line(ln)
    fig.canvas.draw()
    c = sc.Ctx(P=None, spec={"view": "plan_xy", "features": []}, figs={"plan": fig}, view="plan_xy", script_paths=[HERE / "step15r2_fixtures.py"])
    c.leader_drawn = True
    old = {k: getattr(sc, k) for k in (flags or {})}
    try:
        for k, v in (flags or {}).items():
            setattr(sc, k, v)
        iss = [m for m in sc.text_overlap_issues(c) if "(i3)" in m]
    finally:
        for k, v in old.items():
            setattr(sc, k, v)
    return _res("TXL", bool(iss), sc._summ(iss) if iss else f"{case}: no K4 i3 firing", len(iss))


def txl_z():
    """TXL Z: a drawn line 60 mm above the label text: no firing."""
    return _txl("clear")


def txl_b():
    """TXL B: a drawn line of row rail through the label text (M1 s15r1 S2 F1: the r 310 circle through the pinion labels)."""
    return _txl("through")


def txl_pre_z():
    """TXL pre-change: the B plant with TEXT_LINE_OFF True is silent."""
    r = _txl("through", flags={"TEXT_LINE_OFF": True})
    return r


# ---------------------------------------------------------------- SUPS: support sense (TP1.5e-1)

def _sups(chain_mut, off=False):
    import copy
    import s6_fixtures as s6f
    import check_sketch as cs
    sm = cs.load_module(SK / "checks_s6.py", "checks_s6")
    old = sm.SUPPORT_SENSE_OFF
    sm.SUPPORT_SENSE_OFF = off
    try:
        c = s6f.s6_ctx(spec_mut=chain_mut) if chain_mut else s6f.s6_ctx()
        fns = dict(sm.CHECKS)
        out = []
        for cid in ("S6-4", "S6-5"):
            r = sm._run(cid, fns[cid], c)
            out += [f"{cid}: {t}" for t in r["reason"].split("; ") if "support sense" in t]
    finally:
        sm.SUPPORT_SENSE_OFF = old
    return _res("SUPS", bool(out), sc._summ(out) if out else "S6-4, S6-5: no support-sense issue", len(out))


def _filed_outer(sp):
    """The stall-down link as filed at r1 (stub on the outer bushing, upper outer), the support field written as statics
    give it."""
    for l in sp["chains"]["stall_down"]:
        if l["pair"] == ["iris_stub_c", "iris_bush_in_c"]:
            l["pair"] = ["iris_stub_c", "iris_bush_out_c"]
            l["face"]["upper"] = "iris_bush_out_c"
            l["face"]["support"] = {"load": "iris_pinion_c:pitch", "other": "iris_bush_in_c", "load_sense": "up"}
            l["certifiers"] = ["S6 iris_stub_c|iris_bush_out_c"]
        if l["pair"] == ["iris_bush_in_c", "support_box_c"]:
            l["pair"] = ["iris_bush_out_c", "support_box_c"]
            l["certifiers"] = ["S6 iris_bush_out_c|support_box_c"]


def _no_support(sp):
    """Both face links of the class with no face.support (the r1 spec form)."""
    for ch in ("weight", "stall_down"):
        for l in sp["chains"][ch]:
            if isinstance(l.get("face"), dict):
                l["face"].pop("support", None)


def sups_z():
    """SUPS Z: the live spec (weight drill_stub_c|drill_bush_in_c down, stall_down iris_stub_c|iris_bush_in_c up)."""
    return _sups(None)


def sups_b1():
    """SUPS B1: the r1 stall-down link (stub bearing up on the outer bushing), support field written: fires once."""
    return _sups(_filed_outer)


def sups_b2():
    """SUPS B2: the two face links with no face.support: fires on S6-4 and S6-5."""
    return _sups(_no_support)


def sups_pre_z():
    """SUPS pre-change: B1 and B2 plants with SUPPORT_SENSE_OFF True are silent."""
    a, b = _sups(_filed_outer, off=True), _sups(_no_support, off=True)
    n = a["n_issues"] + b["n_issues"]
    return _res("SUPS", n > 0, (a["reason"] + " | " + b["reason"]) if n else "SUPPORT_SENSE_OFF: B1, B2 plants silent", n)


# ---------------------------------------------------------------- M1PX: distinct pixels per control instance

def _m1px(perturb):
    import tempfile
    import check_sketch as cs
    t = Path(tempfile.mkdtemp(prefix="m1px_"))
    old = cs.M1_PERTURB
    cs.M1_PERTURB = perturb
    try:
        roles = [("side", "FAIL")] * 3 + [("plan", "PASS"), ("side", "PASS")]   # the s15r1 case: side_drill_tip_up three times
        code, msgs, toks = cs.m1_controls(t / "out", t / "key" / "key.json", draw=lambda rng: roles)
    finally:
        cs.M1_PERTURB = old
    dup = [m for m in msgs if "byte-identical" in m]
    return _res("M1PX", bool(dup) or code != 0, "; ".join(msgs), len(dup))


def m1px_z():
    """M1PX Z: five control figures with side_drill_tip_up three times: written, every file distinct (MD5)."""
    return _m1px(True)


def m1px_b():
    """M1PX B (by deletion): the same round with M1_PERTURB False: the three side_drill_tip_up files are byte-identical,
    two issues, nothing written."""
    return _m1px(False)


# ---------------------------------------------------------------- TXCL: K4 (i3) rule (l) text clearance (P9r3)

def _txcl(gap_px, flags=None, margin=False, inside_deleted=False):
    """P9r3 (M1 s15r2 S1 F4, S3 F4, S6 F4): a label text inside the Axes and a drawn line of row rail parallel to the
    text box's bottom edge, gap_px below it (display px at the figure dpi, the saved scale).
    P9r3b (Software Engineer r3 FIX 1): margin=True puts the text in a margin column (xytext (322, 230), ha left, outside
    xlim -20 to 320) and the rail vertical, gap_px left of the text box and inside the Axes; inside_deleted=True replaces
    sc._inside_axes by always True (the margin exemption deleted)."""
    from matplotlib.lines import Line2D
    fig, ax = sc.setup_figure("plan_xy", "planted figure (i3 text clearance)")
    ax.set_xlim(-20, 320)
    ax.set_ylim(-20, 320)
    from matplotlib.patches import Circle
    sc.draw("boss", Circle((100, 100), 20, fill=False, edgecolor="k", zorder=5), ax)
    a = ax.annotate("boss 40", xy=(114.14, 114.14), xytext=(322.0, 230.0) if margin else (260.0, 230.0), fontsize=sc.LABEL_FONTSIZE,
                    zorder=sc.LEADER_ZORDER, annotation_clip=False, ha="left" if margin else "center", va="center",
                    arrowprops={"arrowstyle": "-", "linewidth": 0.5, "shrinkA": 0, "shrinkB": 0})
    a.set_gid("label:boss")
    fig.canvas.draw()
    from matplotlib.text import Text
    e = Text.get_window_extent(a, fig.canvas.get_renderer())   # the letters only (an Annotation's own extent includes its arrow)
    if margin:
        x = float(ax.transData.inverted().transform([(e.x0 - gap_px, e.y0)])[0][0])
        ln = Line2D([x, x], [0, 320], color="k", linewidth=1)
    else:
        y = float(ax.transData.inverted().transform([(e.x0, e.y0 - gap_px)])[0][1])
        ln = Line2D([200, 320], [y, y], color="k", linewidth=1)
    ln.set_gid("rail")
    ax.add_line(ln)
    fig.canvas.draw()
    c = sc.Ctx(P=None, spec={"view": "plan_xy", "features": []}, figs={"plan": fig}, view="plan_xy", script_paths=[HERE / "step15r2_fixtures.py"])
    c.leader_drawn = True
    fl = dict(flags or {})
    if inside_deleted:
        fl["_inside_axes"] = lambda ax_, e_: True
    old = {k: getattr(sc, k) for k in fl}
    try:
        for k, v in fl.items():
            setattr(sc, k, v)
        iss = [m for m in sc.text_overlap_issues(c) if "(i3" in m]
    finally:
        for k, v in old.items():
            setattr(sc, k, v)
    return _res("TXCL", bool(iss), sc._summ(iss) if iss else f"gap {gap_px} px: no K4 i3 firing", len(iss))


def txcl_z():
    """TXCL Z: a drawn line 14 px below the label text (outside the 12 px clearance): no firing. P9r3b (Software Engineer
    r3 FIX 2): 14 px with TXCL-B at 10 px brackets the rule value 12 (the pair 20 / 6 passed any value from 7 to 19)."""
    return _txcl(14.0)


def txcl_b():
    """TXCL B: a drawn line 10 px below the label text (inside the 12 px rule (l) clearance; the M1 s15r2 S3 F4 measured
    case). P9r3b (Software Engineer r3 FIX 2): was 6 px."""
    return _txcl(10.0)


def txcl_pre_z():
    """TXCL pre-change: the B plant with TEXT_LABEL_CLEAR_PX 0 (the K4 (i3) before P9r3) is silent."""
    return _txcl(10.0, flags={"TEXT_LABEL_CLEAR_PX": 0.0})


def txcl_z2():
    """TXCL Z2 (P9r3b, Software Engineer r3 FIX 1): the label text in the right margin column (outside the Axes window,
    _inside_axes False) and a vertical drawn line of rail 10 px left of the text box inside the Axes: the margin
    exemption holds, no firing."""
    return _txcl(10.0, margin=True)


def txcl_b2():
    """TXCL B2 (P9r3b, Software Engineer r3 FIX 1, by deletion): the TXCL-Z2 plant with sc._inside_axes always True (the
    margin exemption deleted): the rail fires once."""
    return _txcl(10.0, margin=True, inside_deleted=True)
