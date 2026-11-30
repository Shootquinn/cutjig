"""Controls for the 1.5 step 0 residual fix pass P0F2 (research/sean/cr_scratch/step1.5_engineer_step0_fixes2.md) under
the orchestrator rulings A.4: SE FIX 1 (a) (the constant guard over every module-level constant, mutable included),
the Designer's P0R-1 ((o2) stroke premise per real figure) and P0R-2 (n2 value-edge pair), the Topologist's TP1.5r-1
((o2) judges the composited colour) and TP1.5r-2 (premise (d) reads the rendered stroke). Harness controls return a
check result {id, result, reason, n_issues} ("pass" = clean, "fail" = fires).

Every B was run on the pre-change code (scratch copy of docs/sketches/ before the first edit of the pass) and, where
named, on a branch-deletion tree; observed results in the fixes file, sections 2 and 3.
"""
import math
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
import step15_fixtures as s15  # noqa: E402
import step15f_fixtures as f1  # noqa: E402

_r, _sel, _fig, _fig_np, _paper, _on_leader = f1._r, f1._sel, f1._fig, f1._fig_np, f1._paper, f1._on_leader


# ======================================================================== DRAW: SE FIX 1 (a), ruling A.4 (1)

def _draw_guard(mutate, restore, want, prime=False):
    b = s15._b()
    s4_base_section = b.script_module("s4_base_section")
    t = f1._tmp("draw_")
    old_env = os.environ.get("CUTJIG_DRAW_CACHE")
    os.environ["CUTJIG_DRAW_CACHE"] = str(t)
    files = [SK / "s4_spec.yaml", SK / "s4_base_section.py"]
    try:
        if prime:   # the guard's first sight of the module (a non-literal name is judged against it)
            b.disk_status("script s4", files, mods=(s4_base_section,))
        mutate()
        try:
            st = b.disk_status("script s4", files, mods=(s4_base_section,))
        finally:
            restore()
    finally:
        if old_env is None:
            os.environ.pop("CUTJIG_DRAW_CACHE", None)
        else:
            os.environ["CUTJIG_DRAW_CACHE"] = old_env
        shutil.rmtree(t, ignore_errors=True)
    fired = want in st
    return f1._res("DRAW", fired, st, 1 if fired else 0)


def draw_b5_mutable_literal():
    """DRAW B5 (SE FIX 1 a, ruling A.4 (1)): sc.FIGSIZE (a dict the source assigns as a literal) reassigned with one view
    changed, then disk_status on script s4: the patch guard names the constant (restored before return)."""
    old = sc.FIGSIZE

    def mutate():
        sc.FIGSIZE = dict(old, **{k: (1.0, 1.0) for k in list(old)[:1]})

    def restore():
        sc.FIGSIZE = old
    return _draw_guard(mutate, restore, "patched sketch_common.FIGSIZE")


def draw_b6_mutable_snapshot():
    """DRAW B6 (SE FIX 1 a, ruling A.4 (1)): sc.WING_VIEW_PLANE (a dict the source builds, no literal) changed in place
    after the guard's first sight: the patch guard names it by its repr digest (restored before return)."""
    d = sc.WING_VIEW_PLANE

    def mutate():
        d["__planted__"] = "plan_xy"

    def restore():
        d.pop("__planted__", None)
    return _draw_guard(mutate, restore, "patched sketch_common.WING_VIEW_PLANE", prime=True)


# ======================================================================== (n2) value edge: P0R-2

def _n2_corner(d_mm):
    """A corner of row tab (unfilled Rectangle, its other corners and edges running away from the leader) d_mm paper mm
    off the leader's middle, on its upper-left side."""
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        (x0, y0), (x1, y1) = info["anc"], info["txt"]
        L = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / L, (x1 - x0) / L   # nx < 0, ny > 0: the corner is the rectangle's lower right
        m = _on_leader(info, 0.5)
        d = _paper(ax, fig, d_mm)
        c = (m[0] + nx * d, m[1] + ny * d)
        sc.draw("tab", Rectangle((c[0] - 20, c[1]), 20, 20, fill=False, edgecolor="k", zorder=2), ax)
    return case


def k4f2_z_n2_edge_out():
    """K4 (n2) Z (P0R-2): planted plan, another row's corner 1.05 paper mm off the leader: no n2 firing."""
    return _r("K4", _sel(_fig_np(_n2_corner(1.05)), "n2"), "corner 1.05 mm off: no K4 n2 firing")


def k4f2_b_n2_edge_in():
    """K4 (n2) B (P0R-2): the same corner 0.95 paper mm off the leader: n2 fires at least 1.0 mm."""
    return _r("K4", _sel(_fig_np(_n2_corner(0.95)), "n2", "boss"), "no K4 n2 firing")


# ======================================================================== (o2) premise per real figure: P0R-1

def k4f2_b_o2_strokes_two_axes():
    """K4 premise of (o2) B (P0R-1): one figure of two Axes judged as two AxesFig contexts (the split form S3 uses): the
    main leader grey 0.35 at 0.4 pt, an inset leader black at 0.8 pt. One issue, from the first Axes."""
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        def after(ax, fig, info, a):
            ax2 = fig.add_axes([0.62, 0.55, 0.3, 0.3])
            ax2.set_xlim(0, 100)
            ax2.set_ylim(0, 100)
            ax2.set_aspect("equal")
            sc.draw("lug", Rectangle((40, 40), 20, 20, fill=False, edgecolor="k", zorder=2), ax2)
            b = ax2.annotate("lug", xy=(60, 60), xytext=(85, 90), fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER,
                             annotation_clip=False, ha="center", va="center",
                             arrowprops={"arrowstyle": "-", "linewidth": 0.8, "color": "k", "shrinkA": 0, "shrinkB": 0})
            b.set_gid("label:lug")
        info["after"] = after
    c = _fig("plan_xy", case)
    fig = c.figs["plan"]
    fig.canvas.draw()
    iss = []
    for ax in fig.axes:
        cc = sc.Ctx(P=None, spec={"view": "plan_xy", "features": []}, figs={"plan": sc.AxesFig(fig, ax)}, view="plan_xy",
                    script_paths=[HERE / "step15f2_fixtures.py"])
        cc.leader_drawn = True
        iss += sc.leader_premise_issues(cc)
    return _r("K4", _sel(iss, tag="leader strokes in one figure"), "no premise issue")


# ======================================================================== (o2) composited colour: TP1.5r-1

def _stack(*layers):
    """Areas drawn below the leader over its middle, bottom first: (row, kw) with kw for a Rectangle 60 x 60 at (150, 120)."""
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        for i, (row, kw) in enumerate(layers):
            k = {"edgecolor": "k", "zorder": 1.5 + 0.01 * i}
            k.update(kw)
            sc.draw(row, Rectangle((150, 120), 60, 60, **k), ax)
    return case


def _turn35(case):
    def c2(ax, fig, info):
        case(ax, fig, info)
        a = info["anc"]
        info["txt"] = (a[0] + 160 * math.cos(math.radians(35)), a[1] + 160 * math.sin(math.radians(35)))
    return c2


FILL02 = ("pad", {"fill": True, "facecolor": "0.2"})
VEIL = ("veil", {"fill": True, "facecolor": "white", "alpha": 0.3, "edgecolor": "none"})
SCREEN = ("screen", {"fill": False, "hatch": "\\\\", "edgecolor": "0.5"})


def k4f2_b_o2_hatch_over_fill():
    """K4 (o2) B (TP1.5r-1): a 0.2 fill of pad under an unfilled "\\\\" hatch of screen (83 deg off the leader): the
    composited face is 0.2 against the 0.35 leader, fires on pad."""
    return _r("K4", _sel(_fig_np(_stack(FILL02, SCREEN)), "o2", "boss", tag="over the fill of pad"), "no K4 o2 firing")


def k4f2_z_o2_hatch_over_plate():
    """K4 (o2) Z (TP1.5r-1): the same unfilled "\\\\" hatch over the 0.9 plate alone: composited 0.9, no o2 firing."""
    return _r("K4", _sel(_fig_np(_stack(SCREEN)), "o2"), "hatch over the 0.9 plate: no K4 o2 firing")


def k4f2_b_o2_veil_over_fill():
    """K4 (o2) B (TP1.5r-1): white at alpha 0.3 (veil) over the 0.2 fill of pad: composited 0.44 against the 0.35
    leader, fires on veil (the topmost filled row)."""
    return _r("K4", _sel(_fig_np(_stack(FILL02, VEIL)), "o2", "boss", tag="over the fill of veil"), "no K4 o2 firing")


def k4f2_z_o2_veil_over_plate():
    """K4 (o2) Z (TP1.5r-1): the same veil over the 0.9 plate alone: composited 0.93, no o2 firing."""
    return _r("K4", _sel(_fig_np(_stack(VEIL)), "o2"), "veil over the 0.9 plate: no K4 o2 firing")


def k4f2_b_o2_hatch_under_veil():
    """K4 (o2) B (TP1.5r-1): a "//" hatch of pad (unfilled, leader at 35 deg, 10 deg off) seen through the veil at alpha
    0.3: fires on the hatch of pad."""
    hatch = ("pad", {"fill": False, "hatch": "//"})
    return _r("K4", _sel(_fig_np(_turn35(_stack(hatch, VEIL))), "o2", "boss", tag="over the hatch '//' of pad"), "no K4 o2 firing")


def k4f2_z_o2_hatch_under_opaque():
    """K4 (o2) Z (TP1.5r-1): the same "//" hatch under an opaque 0.9 fill of lid: the hatch does not render, no o2 firing."""
    hatch = ("pad", {"fill": False, "hatch": "//"})
    lid = ("lid", {"fill": True, "facecolor": "0.9"})
    return _r("K4", _sel(_fig_np(_turn35(_stack(hatch, lid))), "o2"), "hatch under an opaque fill: no K4 o2 firing")


# ======================================================================== premise (d) rendered stroke: TP1.5r-2

def _arrow(**kw):
    def case(ax, fig, info):
        info["arrow"] = dict(info["arrow"], **kw)
    return case


def k4f2_b_premise_edge_alpha0():
    """K4 premise (d) B (TP1.5r-2): the label leader's colour (0.35, 0.35, 0.35, 0.0), artist alpha None: nothing renders."""
    return _r("K4", _sel(_fig_np(_arrow(color=(0.35, 0.35, 0.35, 0.0))), tag="arrow stroke alpha 0"), "no premise issue")


def k4f2_b_premise_linestyle_none():
    """K4 premise (d) B (TP1.5r-2): the label leader drawn with linestyle 'none': nothing renders."""
    return _r("K4", _sel(_fig_np(_arrow(linestyle="none")), tag="arrow line style"), "no premise issue")


def k4f3_b_premise_ec_none_alpha():
    """K4 premise (d) B (TP1.5r2-1, P0F3): the label leader's edge colour 'none' under artist alpha 0.5: matplotlib keeps
    an edge colour 'none' at (0, 0, 0, 0) at any artist alpha, so nothing renders."""
    def case(ax, fig, info):
        a = {k: v for k, v in info["arrow"].items() if k != "color"}
        info["arrow"] = dict(a, edgecolor="none", facecolor="none", alpha=0.5)
    return _r("K4", _sel(_fig_np(case), tag="arrow stroke alpha 0"), "no premise issue")


# ======================================================================== 1.5 (c) p5f-B: not_drawn omit: cropped (SE FIX 7 step 1)
# Premise (sketch_common.cropped_entry_issues): an S3 not_drawn part in the section band may be omitted when the section is
# cropped at a stated level (z_above, an expression over keys) and the part lies wholly above it; the crop is drawn (no
# area ink above it). Harness controls on the S3 fixture drawing, the cropped entry's issues only.

CROP_HEAD = "steel-tube column tops and tie plate"


def _crop(spec_mut=None, mutate=None):
    import s3_fixtures as s3
    c = s3.s3_ctx(spec_mut=spec_mut, mutate=mutate)
    iss = [i for i in sc.not_drawn_band_issues(sc.axes_context(c, "section"), c) if CROP_HEAD in i]
    return {"id": "K8", "result": "fail" if iss else "pass", "reason": sc._summ(iss) if iss else "cropped entry holds (k1 to k3)",
            "n_issues": len(iss)}


def _crop_entry(fn):
    def mut(sp):
        fn(next(e for e in sp["not_drawn"] if isinstance(e, dict) and str(e.get("part", "")).startswith(CROP_HEAD)))
    return mut


def k8crop_z():
    """K8 Z: the live S3 entry (tie posts and box tie ring, z_above jackscrew.top_guide_z + profile.height) on the faithful
    S3 fixture drawing: clean."""
    return _crop()


def k8crop_b1_crop_high():
    """K8 B (k2): z_above raised by 100: every named row's z_min lies below the crop (tie posts a, b, c and the ring)."""
    return _crop(spec_mut=_crop_entry(lambda e: e.__setitem__("z_above", f"{e['z_above']} + 100")))


def k8crop_b2_ink_above():
    """K8 B (k3): the screw c line drawn 10 above the crop (one extra Line2D under screw_c's gid): the figure is not
    cropped there."""
    from matplotlib.patches import Rectangle

    def m(fig, ax, axi, P, spec, stack, pid):
        import check_stack
        z = check_stack.to_shop_floor(P.get("jackscrew.top_guide_z") + P.get("profile.height"), P)
        sc.draw("screw_c", Rectangle((-207.0, z - 5), 14.0, 15.0, fill=False), ax)
    return _crop(mutate=m)


def k8crop_b3_literal():
    """K8 B (k1): z_above written as the literal 1995.5: reads no key (R2-6)."""
    return _crop(spec_mut=_crop_entry(lambda e: e.__setitem__("z_above", 1995.5)))
