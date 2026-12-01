"""Controls for the 1.5 step 0 fix pass (research/sean/cr_scratch/step1.5_engineer_step0_fixes.md). Sources: the Software
Engineer's step 0 check (FIX 1 to 6), the Designer's P0D sign-off (FIX N1-1, N2-1, N3-1, O-1, P-1) and the Topologist's
step 0 check (TP1.5-1 to TP1.5-5; TP1.5-4 is N1-1). Harness controls return a check result {id, result, reason,
n_issues} ("pass" = clean, "fail" = fires).

K4   (n1) side views, (n2) 1.0 mm and the own-end radius, (n3) the 8.0 mm band, (o) the renderer rule (opaque fill or
     hatch; Axes clip box) and its branches, (o2) contrast, (p) 0.75 mm, premise (b), (c), (d), (o), (o2).
K1   helper lint over every called sketch_common function (TP1.5-5).
DRAW constant patch guard and the .failed wait exit (SE FIX 1). SEL absent read and FILE outside the root (SE FIX 2).
ACC  declared set against downstream deps (SE FIX 4). FPR reads-based currency (SE FIX 5). M1C redraw and key lint (FIX 6).
Every B was run on the pre-change code (scratch copy of docs/sketches/ before the first edit of the pass) and, where
named, on a branch-deletion tree; observed results in the fixes file, section 2.
"""
import argparse
import contextlib
import io
import json
import math
import os
import shutil
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_sketch as cs  # noqa: E402
import sketch_common as sc  # noqa: E402
import step15_fixtures as s15  # noqa: E402

LEADER_GREY = "0.35"   # the drawings' leader stroke (Designer P0D Correction 3): grey 0.35, 0.4 pt
LEADER_LW = 0.4


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


def _tmp(prefix="s15f_"):
    return Path(tempfile.mkdtemp(prefix=prefix))


def _sel(iss, clause=None, row=None, pose=None, tag=None):
    out = iss if clause is None else s15._np_select(iss, clause, row, pose)
    if clause is None and row is not None:
        out = [m for m in out if f"/{row}: " in m]
    if tag:
        out = [m for m in out if tag in m]
    return out


def _r(cid, sel, none):
    return _res(cid, bool(sel), sc._summ(sel) if sel else none, len(sel))


# ======================================================================== planted figures

def _paper(ax, fig, mm):
    """Data mm per paper mm in an equal-aspect Axes, times mm."""
    kx = ax.transData.transform([(1, 0)])[0][0] - ax.transData.transform([(0, 0)])[0][0]
    return mm * (fig.dpi / 25.4) / abs(kx)


def _fig(view="plan_xy", case=None, xlim=(-20, 320), ylim=(-20, 320)):
    """A planted figure: plate (square 0..200, face 0.9), boss (circle r 20 at 100, 100), block; the label "boss 40" with a
    leader (grey 0.35, 0.4 pt, '-', shrink 0) from (260, 230) to the boss rim at 45 deg. case(ax, fig, info) runs before
    the annotation when it returns nothing, and may set info["anc"], info["txt"], info["arrow"], info["after"] (a callable
    run after the annotation is added)."""
    from matplotlib.patches import Circle, Rectangle
    fig, ax = sc.setup_figure(view, "planted figure")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    info = {"anc": (100 + 20 * math.cos(math.radians(45)), 100 + 20 * math.sin(math.radians(45))), "txt": (260.0, 230.0),
            "arrow": {"arrowstyle": "-", "linewidth": LEADER_LW, "color": LEADER_GREY, "shrinkA": 0, "shrinkB": 0}, "after": None}
    fig.canvas.draw()
    if view == "plan_xy":
        sc.draw("plate", Rectangle((0, 0), 200, 200, fill=True, facecolor="0.9", edgecolor="k", zorder=1), ax)
        sc.draw("boss", Circle((100, 100), 20, fill=False, edgecolor="k", zorder=2), ax)
        sc.draw("block", Rectangle((40, 150), 30, 30, fill=False, edgecolor="k", zorder=2), ax)
    if case:
        case(ax, fig, info)
    a = ax.annotate("boss 40", xy=info["anc"], xytext=info["txt"], fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER,
                    annotation_clip=False, ha="center", va="center", arrowprops=info["arrow"])
    a.set_gid("label:" + info.get("row", "boss"))
    if info["after"]:
        info["after"](ax, fig, info, a)
    fig.canvas.draw()
    c = sc.Ctx(P=None, spec={"view": view, "features": []}, figs={"plan" if view == "plan_xy" else "side": fig}, view=view,
               script_paths=[HERE / "step15f_fixtures.py"])
    c.leader_drawn = True
    return c


def _fig_np(case, view="plan_xy", **kw):
    return sc.k4_np(_fig(view, case, **kw))[0]


def _on_leader(info, s):
    """Point at fraction s along the leader from the anchor to the text."""
    (x0, y0), (x1, y1) = info["anc"], info["txt"]
    return (x0 + (x1 - x0) * s, y0 + (y1 - y0) * s)


# ======================================================================== (n1) side views: N1-1, TP1.5-4

def _side(cross, view):
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        for sgn in (1, -1):   # one part drawn mirrored about the drill axis, as S1 draws screws and guides
            x0, x1 = sorted((sgn * 60, sgn * 80))
            sc.draw("post", Rectangle((x0, 0), x1 - x0, 100, fill=False, edgecolor="k", zorder=2), ax)
        info["row"] = "post"
        info["anc"] = (-80.0, 80.0) if cross else (80.0, 80.0)
        info["txt"] = (180.0, 130.0)
    return case


def k4f_b_n1_s1():
    """K4 (n1) B, side_xz (N1-1, TP1.5-4): S1 r10 load drawn by the live script: the "Tr12x3 screw L 900" (screw_a)
    leader crosses x = 0 (u -124.6 to 371.7)."""
    iss = s15._np_issues(s15._live_draw("s1"), "main")
    return _r("K4", _sel(iss, "n1", "screw_a", "load"), "no K4 n1 firing on screw_a")


def k4f_z_n1_side():
    """K4 (n1) Z, side_xz: a planted side figure, a part drawn mirrored about x = 0, the leader taken from the near-side
    (x > 0) instance: no (n) to (p) firing."""
    iss = _fig_np(_side(False, "side_xz"), "side_xz", xlim=(-120, 220), ylim=(-20, 200))
    return _r("K4", iss, "planted side_xz, near-side leader: no K4 (n) to (p) firing")


def k4f_b_n1_side_yz():
    """K4 (n1) B, side_yz: the planted side figure in side_yz with the leader taken from the far (u < 0) instance across
    the drill axis."""
    iss = _fig_np(_side(True, "side_yz"), "side_yz", xlim=(-120, 220), ylim=(-20, 200))
    return _r("K4", _sel(iss, "n1", "post"), "no K4 n1 firing on post")


# ======================================================================== (n2): N2-1 and SE FIX 3

def k4f_b_n2_s4_drawn():
    """K4 (n2) B (N2-1): S4 figure 1 (carrier). 1.5 (d) P6e re-plant: the S4 r2 core stop leader as drawn (0.56 mm from the
    spigot corner) is gone at r3; planted: the collet leader in detail D passing 0.56 mm on paper from the receiver vertex, inside
    the 1.0 mm threshold and outside the pre-N2-1 0.5 mm."""
    return s15.plant_n2_s4(0.56)


def _n2_line(ax, fig, info):
    """An open Line2D of row rail whose interior corner lies 0.3 data mm off the leader at its middle."""
    from matplotlib.lines import Line2D
    (x0, y0), (x1, y1) = info["anc"], info["txt"]
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    m = _on_leader(info, 0.5)
    c = (m[0] + nx * 0.3, m[1] + ny * 0.3)
    sc.draw("rail", Line2D([c[0] + nx * 30 - 20, c[0], c[0] + nx * 30 + 20], [c[1] + ny * 30, c[1], c[1] + ny * 30],
                           color="k", linewidth=0.8, zorder=2), ax)


def k4f_b_n2_line():
    """K4 (n2) B, Line2D vertices (SE FIX 3): an open Line2D of another row whose interior corner lies 0.3 data mm off the
    leader."""
    return _r("K4", _sel(_fig_np(_n2_line), "n2", "boss"), "no K4 n2 firing")


def _n2_own(ax, fig, info):
    """A corner of row tab exactly at the leader's drawn end (the anchor on the boss rim)."""
    from matplotlib.patches import Rectangle
    a = info["anc"]
    sc.draw("tab", Rectangle((a[0], a[1] - 12), 12, 12, fill=False, edgecolor="k", zorder=2), ax)   # corner at the anchor


def k4f_z_n2_own_end():
    """K4 (n2) Z, own-end exception (SE FIX 3, N2-1): another row's corner at the leader's own end: no n2 firing (the
    vertex lies within NP_OTHER_MM of the end; (p) owns that zone)."""
    return _r("K4", _sel(_fig_np(_n2_own), "n2"), "corner at the own end: no K4 n2 firing")


# ======================================================================== (n3): N3-1

def k4f_z_n3_s2_band():
    """K4 (n3) Z (N3-1): S2 r11 drawn by the live script: the drill_head leader runs inside base_plate 49.2 mm from the
    nearest parallel plate edge, outside the 8.0 mm band: no n3 firing on drill_head against base_plate."""
    iss = s15._np_issues(s15._live_draw("s2"), "main")
    sel = [m for m in _sel(iss, "n3", "drill_head") if "inside the part of base_plate" in m]
    return _r("K4", sel, "drill_head: no K4 n3 firing against base_plate")


def _band(d_mm):
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        y0 = 200 - _paper(ax, fig, d_mm)   # the leader runs d_mm (paper) below the plate's top edge
        sc.draw("boss", Rectangle((150, y0 - 10), 20, 10, fill=False, edgecolor="k", zorder=2), ax)
        info["anc"] = (160.0, y0)
        info["txt"] = (260.0, y0 + 1e-6)
    return case


def k4f_b_n3_band_in():
    """K4 (n3) B (N3-1): planted plan, the leader runs inside the plate parallel to its top edge 7.5 paper mm from it,
    inside the 8.0 mm band."""
    return _r("K4", _sel(_fig_np(_band(7.5)), "n3", "boss"), "no K4 n3 firing at 7.5 mm")


def k4f_z_n3_band_out():
    """K4 (n3) Z (N3-1): the same leader 8.5 paper mm from the top edge, outside the band: no n3 firing."""
    return _r("K4", _sel(_fig_np(_band(8.5)), "n3"), "8.5 mm from the edge: no K4 n3 firing")


# ======================================================================== (p): P-1 and SE FIX 3

def k4f_z_p_s1_keepout():
    """K4 (p) Z (P-1): S1 r10 load drawn with the remedy (shrink 0): the tube OD (drill_tube) leader ends on the tube wall
    with the keep-out line 0.89 mm away: no p firing on drill_tube."""
    iss = s15._np_issues(s15._live_draw("s1", remedy=True), "main")
    return _r("K4", _sel(iss, "p", "drill_tube", "load"), "remedied S1 load drill_tube: no K4 p firing")


def _p_edge(ax, fig, info):
    """An unfilled Rectangle of row tab whose near edge lies 0.5 paper mm from the leader's end, its corners clear."""
    from matplotlib.patches import Rectangle
    a = info["anc"]
    d = _paper(ax, fig, 0.5)
    sc.draw("tab", Rectangle((a[0] + d, a[1] - 15), 20, 30, fill=False, edgecolor="k", zorder=2), ax)


def k4f_b_p_patch_edge():
    """K4 (p) B, Patch edge (SE FIX 3): the leader's end 0.5 paper mm from an edge of another row's unfilled Rectangle."""
    return _r("K4", _sel(_fig_np(_p_edge), "p", "boss"), "no K4 p firing")


# ======================================================================== (o2): O-1

def k4f_b_o2_s3():
    """K4 (o2) B (O-1): S3 r9 drawn by the live script: the "compression per screw" (load_comp_c) leader runs over the
    motor23_c fill (face 0.6 against the 0.35 leader, difference 0.25) and along the pinion_c "++" hatch (2 issues)."""
    iss = s15._np_issues(s15._live_draw("s3"), "section")
    return _r("K4", _sel(iss, "o2", s15.NP_S3_COMP_ROW), "no K4 o2 firing on load_comp_c")


def _face(grey, hatch=None, z=1.5):
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        kw = {"fill": grey is not None, "facecolor": grey or "none", "edgecolor": "k", "zorder": z}
        if hatch:
            kw["hatch"] = hatch
        sc.draw("pad", Rectangle((150, 140), 40, 40, **kw), ax)   # under the leader's middle, below it
    return case


def k4f_b_o2_fill():
    """K4 (o2) B, fill (O-1): planted plan, the leader runs over a face of row pad, grey 0.6, drawn below it."""
    return _r("K4", _sel(_fig_np(_face("0.6")), "o2", "boss"), "no K4 o2 firing")


def _hatch_near(ax, fig, info):
    """A "//" hatched pad below the leader, the leader turned to 35 deg (10 deg off the 45 deg hatch)."""
    from matplotlib.patches import Rectangle
    sc.draw("pad", Rectangle((150, 120), 60, 60, fill=False, hatch="//", edgecolor="k", zorder=1.5), ax)
    a = info["anc"]
    info["txt"] = (a[0] + 160 * math.cos(math.radians(35)), a[1] + 160 * math.sin(math.radians(35)))


def k4f_b_o2_hatch():
    """K4 (o2) B, hatch (O-1): planted plan, the leader runs 10 deg off the 45 deg direction of a "//" hatch below it."""
    return _r("K4", _sel(_fig_np(_hatch_near), "o2", "boss"), "no K4 o2 firing")


def k4f_z_o2_tint():
    """K4 (o2) Z (O-1): planted plan, the leader over a 0.87 plate tint (difference 0.52): no (n) to (p) firing."""
    return _r("K4", [i for i in _fig_np(_face("0.87")) if "(K4 q" not in i], "0.87 tint: no K4 (n) to (p) firing")   # P9b: the (q1) crossing of the non-enclosing tint is K4 q (P9i-top 2), outside this (o2) control


def k4f_z_o2_live():
    """K4 (o2) Z (O-1): S1 r10 (four poses) and S2 r11 drawn by the live scripts: no o2 firing (S2 leaders cross the
    hatched, tinted plate; S1 leaders cross hatched parts)."""
    iss = _sel(s15._np_issues(s15._live_draw("s1"), "main"), "o2") + _sel(s15._np_issues(s15._live_draw("s2"), "main"), "o2")
    return _r("K4", iss, "live S1, S2: no K4 o2 firing")


def _two_strokes(ax, fig, info):
    def after(ax, fig, info, a):
        b = ax.annotate("block", xy=(55, 180), xytext=(20, 280), fontsize=sc.LABEL_FONTSIZE, zorder=sc.LEADER_ZORDER,
                        annotation_clip=False, ha="center", va="center",
                        arrowprops={"arrowstyle": "-", "linewidth": 0.8, "color": "k", "shrinkA": 0, "shrinkB": 0})
        b.set_gid("label:block")
    info["after"] = after


def k4f_b_o2_premise_strokes():
    """K4 premise of (o2) B (O-1): a second leader drawn black at 0.8 pt beside the 0.35 grey 0.4 pt one."""
    return _r("K4", _sel(_fig_np(_two_strokes), tag="leader strokes in one figure"), "no premise issue")


def _bad_hatch(ax, fig, info):
    from matplotlib.patches import Rectangle
    p = sc.draw("pad", Rectangle((10, 10), 20, 20, fill=False, edgecolor="k", zorder=2), ax)
    p._hatch = "~"   # a hatch character outside the (o2) table, set past matplotlib's validation (the plant)


def k4f_b_o2_premise_hatch():
    """K4 premise of (o2) B (O-1): a pad whose hatch holds "~", outside the (o2) hatch table."""
    return _r("K4", _sel(_fig_np(_bad_hatch), tag="outside the (o2) hatch table"), "no premise issue")


# ======================================================================== premise: TP1.5-1, SE FIX 3

def _arrow_head(ax, fig, info):
    info["arrow"] = dict(info["arrow"], arrowstyle="->")


def k4f_b_premise_head():
    """K4 premise (d) B (TP1.5-1): the label leader drawn with arrowstyle '->' (shaft and head, not one open piece)."""
    return _r("K4", _sel(_fig_np(_arrow_head), tag="leader not one open piece"), "no premise issue")


def _text_label(ax, fig, info):
    def after(ax, fig, info, a):
        t = ax.text(20, 290, "block", fontsize=sc.LABEL_FONTSIZE)
        t.set_gid("label:block")
    info["after"] = after


def k4f_b_premise_text():
    """K4 premise (b) B (SE FIX 3): a label: gid on a Text drawn with ax.text (not an annotation)."""
    return _r("K4", _sel(_fig_np(_text_label), tag="label drawn as a bare Text"), "no premise issue")


def _no_arrow(ax, fig, info):
    def after(ax, fig, info, a):
        b = ax.annotate("block", xy=(55, 180), xytext=(20, 290), fontsize=sc.LABEL_FONTSIZE, annotation_clip=False)
        b.set_gid("label:block")
    info["after"] = after


def k4f_b_premise_noarrow():
    """K4 premise (c) B (SE FIX 3): an annotation whose text stands off its anchor with no arrowprops."""
    return _r("K4", _sel(_fig_np(_no_arrow), tag="label off its anchor without a drawn leader"), "no premise issue")


# ======================================================================== (o): TP1.5-2, TP1.5-3, SE FIX 3

def _cover(z=200, alpha=None, hatch=None, fill=True, after=False, clip_away=False, x=(150, 190), y=(140, 180)):
    from matplotlib.patches import Rectangle

    def mk(ax):
        kw = {"fill": fill, "facecolor": "0.5" if fill else "none", "edgecolor": "k", "zorder": z}
        if alpha is not None:
            kw["alpha"] = alpha
        if hatch:
            kw["hatch"] = hatch
        r = sc.draw("cover", Rectangle((x[0], y[0]), x[1] - x[0], y[1] - y[0], **kw), ax)
        if clip_away:   # a clip path that excludes the leader (an 8 x 8 square at the cover's upper-left corner), a
            # Polygon: matplotlib turns a Rectangle clip path into a clip box, and this Z exercises the clip-path relief
            from matplotlib.patches import Polygon
            x0, y1 = x[0], y[1]
            cp = Polygon([(x0, y1 - 8), (x0 + 8, y1 - 8), (x0 + 8, y1), (x0, y1)], closed=True, transform=ax.transData)
            r.set_clip_path(cp)
        return r

    def case(ax, fig, info):
        if after:
            info["after"] = lambda ax, fig, info, a: mk(ax)
        else:
            mk(ax)
    return case


def k4f_b_o_hatch():
    """K4 (o) B, hatch (TP1.5-2): an unfilled "//" hatched cover at zorder 200 over the leader."""
    return _r("K4", _sel(_fig_np(_cover(fill=False, hatch="//")), "o", "boss", tag="(K4 o)"), "no K4 o firing")


def k4f_b_o_equal_later():
    """K4 (o) B, equal zorder drawn later (TP1.5-2): a filled cover at the leader's zorder added after the annotation."""
    return _r("K4", _sel(_fig_np(_cover(z=sc.LEADER_ZORDER, after=True)), "o", "boss", tag="(K4 o)"), "no K4 o firing")


def k4f_z_o_equal_earlier():
    """K4 (o) Z, equal zorder drawn earlier (TP1.5-2): the same cover added before the annotation: no (o) firing."""
    return _r("K4", _sel(_fig_np(_cover(z=sc.LEADER_ZORDER)), "o", tag="(K4 o)"), "equal zorder drawn earlier: no K4 o firing")


def k4f_z_o_clip():
    """K4 (o) Z, clip relief (TP1.5-2): a cover at zorder 200 whose clip path excludes the leader: no (o) firing."""
    return _r("K4", _sel(_fig_np(_cover(clip_away=True)), "o", tag="(K4 o)"), "clipped cover: no K4 o firing")


def _later_axes(bg):
    from matplotlib.patches import Rectangle

    def case(ax, fig, info):
        def after(ax, fig, info, a):
            fig.canvas.draw()
            m = _on_leader(info, 0.5)
            pm = ax.transData.transform([m])[0]
            fw, fh = fig.bbox.width, fig.bbox.height
            ax2 = fig.add_axes([pm[0] / fw - 0.03, pm[1] / fh - 0.03, 0.06, 0.06])
            ax2.sketch_axes = "later"
            ax2.set_xlim(0, 1)
            ax2.set_ylim(0, 1)
            if bg:
                ax2.patch.set_facecolor("white")
            else:
                ax2.patch.set_visible(False)
                sc.draw("lid", Rectangle((0, 0), 1, 1, fill=True, facecolor="0.4", zorder=1), ax2)
        info["after"] = after
    return case


def k4f_b_o_later_bg():
    """K4 (o) B, later Axes background (TP1.5-2, SE FIX 3): an Axes added after the main one, white background over the
    leader's middle."""
    return _r("K4", _sel(_fig_np(_later_axes(True)), "o", "boss", tag="Axes background"), "no K4 o firing")


def k4f_b_o_later_artist():
    """K4 (o) B, later Axes artist (TP1.5-2): the later Axes with no background and a filled lid of its own over the
    leader."""
    return _r("K4", _sel(_fig_np(_later_axes(False)), "o", "boss", tag="lid (later)"), "no K4 o firing")


def k4f_z_o_alpha_low():
    """K4 (o) Z, opacity (TP1.5-3 a): a fill at alpha 0.2, zorder 200, over the leader (the leader shows): no (o) issue
    and no premise issue."""
    return _r("K4", _sel(_fig_np(_cover(alpha=0.2)), tag="(K4 o)") + _sel(_fig_np(_cover(alpha=0.2)), tag="premise of (o)"),
              "alpha 0.2 fill: no K4 o firing")


def k4f_b_o_alpha_high():
    """K4 (o) B, opacity (TP1.5-3 a): a fill at alpha 0.95, zorder 200, over the leader."""
    return _r("K4", _sel(_fig_np(_cover(alpha=0.95)), "o", "boss", tag="(K4 o)"), "no K4 o firing")


def k4f_b_o_alpha_band():
    """K4 premise of (o) B (TP1.5-3 a): a fill at alpha 0.6 (between TRANSLUCENT_MAX and OPAQUE_ALPHA) above the leader."""
    return _r("K4", _sel(_fig_np(_cover(alpha=0.6)), tag="premise of (o)"), "no premise issue")


def _margin(ax, fig, info):
    """The leader runs in the label margin right of the Axes (x limit 320 moved to 230); a filled cover at zorder 200
    lies there past the Axes limit (the renderer clips it to the Axes box)."""
    from matplotlib.patches import Rectangle
    ax.set_xlim(-20, 230)
    sc.draw("cover", Rectangle((235, 150), 40, 60, fill=True, facecolor="0.5", edgecolor="k", zorder=200), ax)
    info["anc"] = (200.0, 190.0)
    info["txt"] = (300.0, 180.0)
    sc.draw("boss", Rectangle((190, 180), 10, 10, fill=False, edgecolor="k", zorder=2), ax)


def k4f_z_o_clip_box():
    """K4 (o) Z, Axes clip box (TP1.5-3 b): a filled cover past the Axes x limit, the leader in the label margin under
    it: the cover is not rendered there, so no (o) firing (pre-change: fires)."""
    return _r("K4", _sel(_fig_np(_margin), "o", tag="(K4 o)"), "cover past the Axes limit: no K4 o firing")


# ======================================================================== K1: TP1.5-5

def k1f_z_helpers_all():
    """K1 Z (TP1.5-5): the helper lint on the four live drawing scripts: every called sketch_common function's numeric
    defaults are the three exempt ones (poly_chord tol, union_boundary tol, sector_boundary step)."""
    import ast
    iss = []
    for n in ("s1_side_poses.py", "s2_plan.py", "s3_jackscrew_section.py", "s4_base_section.py"):
        iss += [f"{n}: {m}" for m in sc.helper_default_issues(ast.parse((SK / n).read_text(encoding="utf-8")))]
    return _r("K1", iss, "four live scripts: no helper default outside the exemption")


def _draw_bevel(ax, fid, r_in, r_out, z0, z1, rise=3.0, **kw):
    """Planted S6-style helper with a numeric geometric default (outside GEOM_HELPERS)."""
    return sc.draw_gear_section(ax, fid, r_in, r_out, z0, z1, rise, **kw)


def k1f_b_bevel_default():
    """K1 B (TP1.5-5): draw_bevel(ax, fid, r_in, r_out, z0, z1, rise=3.0) planted on sketch_common and called from a
    temporary script: K1 refuses the default (restored before return)."""
    t = _tmp("k1f_")
    p = t / "s6_planted.py"
    p.write_text('import sketch_common as sc\n\n\ndef build(ax, g):\n    sc.draw_bevel(ax, "drill_bevel", g("a"), g("b"), g("c"), g("d"))\n',
                 encoding="utf-8")
    sc.draw_bevel = _draw_bevel
    try:
        r = sc.k1(sc.Ctx(script_paths=[p]))
    finally:
        del sc.draw_bevel
    return {k: r[k] for k in ("id", "result", "reason", "n_issues")}


# ======================================================================== DRAW: SE FIX 1

def draw_b3_constant():
    """DRAW B3 (SE FIX 1 a): sc.LEADER_SHRINK_PT set to 0, then disk_status on script s4: the patch guard reports the
    constant (restored before return)."""
    b = s15._b()
    s4_base_section = b.script_module("s4_base_section")
    t = _tmp("draw_")
    old_env, old = os.environ.get("CUTJIG_DRAW_CACHE"), sc.LEADER_SHRINK_PT
    os.environ["CUTJIG_DRAW_CACHE"] = str(t)
    sc.LEADER_SHRINK_PT = 1   # 1.5 (d) P6: the disk value is 0 (the remedy); the plant patches it to another value
    try:
        st = b.disk_status("script s4", [SK / "s4_spec.yaml", SK / "s4_base_section.py"], mods=(s4_base_section,))
    finally:
        sc.LEADER_SHRINK_PT = old
        if old_env is None:
            os.environ.pop("CUTJIG_DRAW_CACHE", None)
        else:
            os.environ["CUTJIG_DRAW_CACHE"] = old_env
    fired = "patched sketch_common.LEADER_SHRINK_PT" in st
    return _res("DRAW", fired, st, 1 if fired else 0)


def draw_b4_failed_marker():
    """DRAW B4 (SE FIX 1 b): <key>.lock and <key>.failed planted in a temporary cache folder, wait 2 s: _disk_blob
    builds here at once and logs "built here: lock holder failed" (environment restored before return)."""
    b = s15._b()
    t = _tmp("draw_")
    old_env = os.environ.get("CUTJIG_DRAW_CACHE")
    os.environ["CUTJIG_DRAW_CACHE"] = str(t)
    name, files = "planted b4", [SK / "s4_spec.yaml"]
    try:
        k = b.disk_key(name, files, [])
        (t / f"{k}.lock").write_text("held", encoding="utf-8")
        (t / f"{k}.failed").write_text("failed", encoding="utf-8")
        n0 = len(b.DRAW_LOG)
        b._disk_blob(name, files, (), lambda: ("planted",), wait=2.0)
        log = b.DRAW_LOG[n0:]
    finally:
        if old_env is None:
            os.environ.pop("CUTJIG_DRAW_CACHE", None)
        else:
            os.environ["CUTJIG_DRAW_CACHE"] = old_env
    hit = [m for m in log if "built here: lock holder failed" in m]
    return _res("DRAW", bool(hit), "; ".join(log) or "no log", 1 if hit else 0)


# ======================================================================== SEL: SE FIX 2

def sel_b5_absent_read():
    """SEL B5 (SE FIX 2): a recorded read whose file is absent in the tree: selected, cause sha changed <path>."""
    man = [e for e in s15._man() if e["id"] == "K4-B19"]
    t = _tmp("sel_")
    root = t / "root"
    (root / "docs" / "sketches").mkdir(parents=True)
    rows = [{"id": "K4-B19", "reads": [{"path": "docs/sketches/planted_absent.yaml", "sha256": "0" * 64}]}]
    try:
        sel = cs.select_changed(man, [], s15._sel_results(t, rows), fast=[], root=root)
    except OSError as x:
        return _res("SEL", False, f"error {type(x).__name__}", 0)
    hit = [f"{e['id']}: {c}" for e, c in sel if c.startswith("sha changed docs/sketches/planted_absent.yaml")]
    return _res("SEL", bool(hit), "; ".join(hit) or f"selected {[(e['id'], c) for e, c in sel]}", len(hit))


def sel_b6_outside_root():
    """SEL B6 (SE FIX 2): --changed with a FILE outside the project root (a temporary file): exit 2."""
    t = _tmp("sel_")
    outside = t / "outside.yaml"
    outside.write_text("x: 1\n", encoding="utf-8")
    man = [dict(next(x for x in s15._man() if x["id"] == "K1-Z"))]
    mp = t / "manifest.yaml"
    mp.write_text(yaml.safe_dump({"controls": man}, sort_keys=False), encoding="utf-8")
    res = s15._sel_results(t, [{"id": "K1-Z", "reads": []}])

    def out_path(name, wip=True):
        q = t / "wip" / name
        q.parent.mkdir(parents=True, exist_ok=True)
        return q
    saved = (cs.find_output, cs.MANIFEST, cs.output_path)
    buf = io.StringIO()
    try:
        cs.find_output, cs.MANIFEST, cs.output_path = (lambda name: res), mp, out_path
        with contextlib.redirect_stdout(buf):
            rc = cs.controls(argparse.Namespace(manifest=None, only=None, fast=False, jobs=1, changed=[str(outside)]))
    finally:
        cs.find_output, cs.MANIFEST, cs.output_path = saved
    txt = buf.getvalue().strip()
    fired = rc == 2 and "outside the project root" in txt
    return _res("SEL", fired, f"exit {rc}: {'outside the project root' if 'outside the project root' in txt else txt[:120]}", 1 if fired else 0)


# ======================================================================== ACC: SE FIX 4

def acc_b3_declared_empty():
    """ACC B3 (SE FIX 4): sketch s7 declaring RECORD_SET = (), an accepted s8 record whose deps names s7_side_r1.json:
    --accept s7 r1 refused (the side file lies outside the declared set)."""
    s0 = s15._s0()
    t = _tmp("acc_")
    docs, wip = s0._dirs(t)
    (docs / "checks_s7.py").write_text('"""s7 checks (planted, empty RECORD_SET)."""\nCHECKS = []\nRECORD_SET = ()\n', encoding="utf-8")
    rec = s0._template()
    rec["sketch"], rec["rev"] = "s7", 1
    (wip / "s7_checks_r1.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    s8 = {"sketch": "s8", "rev": 1, "accepted": True, "checks": [],
          "deps": {"certifiers": [{"sketch": "s7", "path": "s7_checks_r1.json", "rev": 1, "sha256": "0" * 64,
                                   "files": [{"path": "s7_side_r1.json", "sha256": "0" * 64}]}]}}
    (docs / "s8_checks_r1.json").write_text(json.dumps(s8, indent=1), encoding="utf-8")
    rc, msgs = cs.accept("s7", 1, s0.NOTE, docs, wip, out=s0._quiet)
    fired = rc != 0
    return _res("ACC", fired, " / ".join(m for m in msgs if "refused" in m) or f"accept exit {rc}", 1 if fired else 0)


# ======================================================================== FPR: SE FIX 5

def fpr_b2_read_changed():
    """FPR B2 (SE FIX 5): a results file current on the harness whose one row read docs/sketches/s2_spec.yaml at the live
    SHA-256; in a temporary project tree that file has one byte changed: --accept prints "controls record not current"
    and copies nothing (cs.PROJECT_ROOT pointed at the temporary tree, restored before return)."""
    s0 = s15._s0()
    t = _tmp("fpr_")
    docs, wip = s0._dirs(t)
    s0._write(wip, s0._template())
    (wip / "s1_summary_r4.md").write_text("summary\n", encoding="utf-8")
    root = t / "root"
    (root / "docs" / "sketches").mkdir(parents=True)
    (root / "docs" / "sketches" / "s2_spec.yaml").write_text((SK / "s2_spec.yaml").read_text(encoding="utf-8") + " ", encoding="utf-8")
    ctrl = wip / cs.CONTROLS_RESULTS
    ctrl.parent.mkdir(parents=True, exist_ok=True)
    rows = [{"id": "K4-B19", "match": "yes", "reads": [{"path": "docs/sketches/s2_spec.yaml", "sha256": cs._sha(SK / "s2_spec.yaml")}]}]
    ctrl.write_text(json.dumps({"harness_sha256": cs.harness_sha256(), "controls": rows}), encoding="utf-8")
    saved = cs.PROJECT_ROOT
    try:
        cs.PROJECT_ROOT = root
        rc, msgs = cs.accept("s1", 4, s0.NOTE, docs, wip, out=s0._quiet)
    finally:
        cs.PROJECT_ROOT = saved
    dst = docs / cs.CONTROLS_RESULTS
    hit = [m for m in msgs if "controls record not current" in m]
    fired = bool(hit) and not dst.is_file()
    return _res("FPR", fired, f"controls record not current; copied {dst.is_file()}; exit {rc}" if hit else f"no 'not current' message; exit {rc}; copied {dst.is_file()}", 1 if fired else 0)


# ======================================================================== M1C: SE FIX 6

def m1c_b8_redraw():
    """M1C B8 (SE FIX 6): a draw that returns four (side, PASS) on its first call and a valid composition on its second:
    the generator draws twice (no plan and no FAIL in the first)."""
    calls = [0]

    def draw(rng):
        calls[0] += 1
        if calls[0] == 1:
            return [("side", "PASS")] * 4
        return [("side", "PASS"), ("side", "FAIL"), ("plan", "PASS"), ("plan", "FAIL")]
    roles = cs.m1_composition(draw)
    fired = calls[0] == 2
    return _res("M1C", fired, f"composition redrawn: {calls[0]} draw(s), {len(roles)} figure(s)", 1 if fired else 0)


def _key(roles, n=None, tokens=None, expected=None):
    exp = {"side_correct": "PASS", "side_drill_tip_up": "FAIL", "plan_ccw": "PASS", "plan_mirrored": "FAIL"}
    figs = [{"token": (tokens or [f"t{i}" for i in range(len(roles))])[i], "role": r, "criterion": "c",
             "expected": (expected or {}).get(i, exp.get(r, "PASS"))} for i, r in enumerate(roles)]
    cnt = cs.m1_counts([r for r in roles if r in exp]) if all(r in exp for r in roles) else {}
    return {"n": len(roles) if n is None else n, "counts": cnt, "figures": figs}


BASE4 = ["side_correct", "side_drill_tip_up", "plan_ccw", "plan_mirrored"]


def _m1k(key, want):
    iss = cs.m1_key_issues(key)
    hit = [m for m in iss if want in m]
    return _res("M1C", bool(hit), sc._summ(iss) if iss else "key accepted", len(hit))


def m1c_b9_n_count():
    """M1C B9 (SE FIX 6): a key whose n (5) disagrees with its four figures."""
    return _m1k(_key(BASE4, n=5), "against 4 figure(s)")


def m1c_b10_n_range():
    """M1C B10 (SE FIX 6): a key of seven figures (n 7, outside 4 to 6)."""
    return _m1k(_key(BASE4 + ["side_correct", "plan_ccw", "plan_mirrored"]), "not in [4, 5, 6]")


def m1c_b11_tokens():
    """M1C B11 (SE FIX 6): a key whose four tokens are not distinct."""
    return _m1k(_key(BASE4, tokens=["a", "b", "a", "c"]), "tokens not distinct")


def m1c_b12_role():
    """M1C B12 (SE FIX 6): a key with an unknown role."""
    return _m1k(_key(BASE4[:3] + ["plan_upside_down"]), "unknown role")


def m1c_b13_expected():
    """M1C B13 (SE FIX 6): a key whose side_correct figure carries expected FAIL."""
    return _m1k(_key(BASE4, expected={0: "FAIL"}), "expected verdict disagrees with its role")
