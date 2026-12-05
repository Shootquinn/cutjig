"""Shared plot and check library for the Step 1 sketches (contributor gameplan (sean) detail 1.0).

- Loader: re-exported from sketch_loader (params.yaml, then the overlay, leaf merge; load_spec rejects non-string keys).
- setup_figure(view): the only place figure size, dpi, aspect and grid are set.
- draw(feature_id, artist, ax): tags the artist with gid = feature_id and adds it.
- K1 to K9: each takes a Ctx and returns a result dict {id, result: pass|fail, reason, measured, threshold, n_issues, cause}.
  cause: "absent" when every issue is an undrawn part (fail-closed), else "content" (SW-7).
Geometry (K7) in plain Python: Sutherland-Hodgman convex clipping, convex polygon minimum distance, convex hull.
All measurements are in rendered data coordinates: each artist's own transform is applied (TP-1).
"""
import ast
import contextlib
import functools
import importlib.util
import math
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import numpy as np  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.colors as mcolors  # noqa: E402
from matplotlib.backends.backend_agg import FigureCanvasAgg  # noqa: E402
from matplotlib.collections import Collection, LineCollection  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Annulus, Circle, Ellipse, FancyArrowPatch, Patch, Polygon, Rectangle  # noqa: E402
from matplotlib.path import Path as MPath  # noqa: E402
from matplotlib.text import Text  # noqa: E402,F401

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from sketch_loader import LEGAL_STATUS, LEAF_FIELDS, Params, load_yaml, load_spec, find_root  # noqa: E402,F401

TOL_Z = 0.05          # K6, K8 rests_on, K8 placement: mm in data coordinates
TOL_C = 0.05          # K7 contact distance, mm
TOL_AREA = 0.01       # K7 overlap area, mm^2
TOL_ANCHOR = 0.01     # K6 stack anchors (test_P18 tolerance)
K1_ALLOWED = {0, 1, -1, 2, 0.5}
TAG_GRID = (30, 6)   # 1.5 (h) r2: script tag search grid (half-count of steps per side, steps per profile width; s2_plan._tags)
DATUM_KS = (0.5, 1.0, 1.5, 2.0)   # 1.5 (h) r2: datum-text offsets in arrowhead lengths (s2_plan._datum_b)
DATUM_ANGLES = (45, 35, 55, 25, 65)   # deg, theta text candidates (s2_plan._datum_b)
DATUM_GRID = (12, 4, 0.7)   # theta text grid: half-count, steps per arrowhead, start radius fraction
SOFT_KEYS = ("jig.height_target", "jig.height_is_soft", "core.length_install", "core.length_optional")
SIDE_VIEWS = ("side_xz", "section_xz", "section_yz")
# 1.3 P4 (O4): section_yz, plane x = 0 seen from +X, u = +Y right, z up, depth along X (Design Notes 4, s3_spec section).
# Checks evaluate it as the side view of the plan reflected across x = y (reflect_stack): u = plan y, depth = plan x.
SECTION_VIEWS = ("section_yz",)
VIEW_NORMAL = {"side_xz": "Y", "section_xz": "Y", "plan_xy": "Z", "section_yz": "X"}
VIEW_LABELS = {"side_xz": ("x (mm)", "z (mm)"), "section_xz": ("x (mm)", "z (mm)"), "section_yz": ("y (mm)", "z (mm)"),
               "plan_xy": ("x (mm)", "y (mm)"), "stock": ("length (mm)", "bar (mm)")}
FIGSIZE = {"plan_xy": (10, 10), "section_yz": (20, 30)}   # 1.3 (h) r3: section_yz per Designer r2 pick 1 (M1 S3 r1 F1, option A, about 2.45 px/mm)
FIGSIZE_DEFAULT = (14, 10)
FIGSIZE_SKETCH = {"s1": {"side_xz": (14, 30)}, "s2": {"plan_xy": (13, 13)}, "s3": {"section_yz": (20, 44)}, "s4": {"section_yz": (44, 38)}, "s5": {"stock": (14, 20)}}   # 1.6 (d) s5: Designer 1.6 (c) re-sign FIX 1 (ASSUMED; research/sean/cr_scratch/step1.6_designer_resign.md); 1.5 (d) P6c (Designer P6j-des 1.9, 1.10; s3 P6d, P6k-des 1): per sketch,
# read through setup_figure(layout=<sketch>); record scripts and fixture drawers call setup_figure without it and keep FIGSIZE


def figsize_for(view, sketch=None):
    return (FIGSIZE_SKETCH.get(sketch) or {}).get(view) or FIGSIZE.get(view, FIGSIZE_DEFAULT)
DPI = 150
CITATION = re.compile(r"\[CP §\s*\d+(\.\d+)*,\s*\d{1,2}:\d{2}\]|\[DN23\]")
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")
ROUND_KINDS = ("cylinder", "screw", "cone", "gear")
NO_AREA_KINDS = ("line", "arrow", "callout")


class Ctx:
    """What a check sees: params, spec (the feature table), figures per pose, check_stack values, file paths."""

    def __init__(self, P=None, spec=None, figs=None, stack=None, view=None, script_paths=None,
                 overlay_path=None, check_stack_path=None, anchors=None):
        self.P, self.spec, self.figs, self.stack = P, spec or {}, figs or {}, stack
        self.view = view or (spec or {}).get("view")
        self.script_paths = [Path(p) for p in (script_paths or [])]
        self.overlay_path = overlay_path
        self.check_stack_path = check_stack_path
        self.anchors = anchors


def result(cid, ok, reason, measured=None, threshold=None, n_issues=None, cause=None, **extra):
    out = {"id": cid, "result": "pass" if ok else "fail", "reason": reason, "measured": measured, "threshold": threshold,
           "n_issues": n_issues if n_issues is not None else (0 if ok else 1),
           "cause": None if ok else (cause or "content")}
    out.update(extra)
    return out


def _summ(issues, n=6):
    s = "; ".join(issues[:n])
    return s + (f"; ... {len(issues) - n} more" if len(issues) > n else "")


def _cause(n_absent, n_total):
    return "absent" if n_total and n_absent == n_total else "content"


# ======================================================================== figure and drawing helpers

def setup_figure(view, title="", insets=None, layout=None):
    """Sole owner of figsize, dpi, aspect and grid (K3). Side views are seen from -Y looking along +Y (+X right, +Z up);
    section_yz from +X looking along -X (+Y right, +Z up). 1.3 P4 (TP-7): every Axes carries its view and its Axes id
    (sketch_view, sketch_axes); insets (the spec's insets list) are added by add_inset with their own view."""
    fig = Figure(figsize=figsize_for(view, layout), dpi=DPI)
    FigureCanvasAgg(fig)
    ax = fig.add_subplot(111)
    ax.set_title(f"{view}: {title}" if title else view)
    xl, yl = VIEW_LABELS.get(view, ("x (mm)", "y (mm)"))
    ax.set_xlabel(xl)
    ax.set_ylabel(yl)
    ax.set_aspect("equal")
    ax.minorticks_on()
    ax.grid(True, which="major", linewidth=0.6)
    ax.grid(True, which="minor", linewidth=0.3, alpha=0.5)
    fig.sketch_view = view
    fig.sketch_layout = layout
    ax.sketch_view, ax.sketch_axes = view, main_axes_id(view)
    rects = FIGURE_LAYOUTS.get(layout) or {}
    if rects.get(ax.sketch_axes):   # 1.5 (d) P6: per-Axes rectangle of a multi-Axes figure (harness item 1.5 (b) section 7, 8)
        ax.set_position(list(rects[ax.sketch_axes]))
    for d in insets or []:
        add_inset(fig, d, rect=rects.get(d["id"], INSET_RECT))
    return fig, ax


INSET_RECT = (0.60, 0.50, 0.36, 0.42)   # figure fraction (left, bottom, width, height): upper right, height >= 0.3 (s3_spec)
# 1.5 (d) P6 (harness item, 1.5 (b) section 7 item 8: per-inset rectangle): figure-fraction rectangles per Axes id of a
# sketch whose figure holds more than one inset. S6: Axes 1 (section, top-end close-up) upper left; Axes 2 (section_full)
# lower left at full drill height; Axes 3 (inset_plan) lower right (s6_spec insets[].position). Label columns right of each.
FIGURE_LAYOUTS = {"s4": {"section": (0.03, 0.04, 0.42, 0.92), "detail_d": (0.64, 0.04, 0.33, 0.92)},   # P6l-des: detail D right of the main label column
                  "s6": {"section": (0.04, 0.73, 0.78, 0.25), "section_full": (0.04, 0.04, 0.56, 0.62),
                         "inset_plan": (0.70, 0.36, 0.26, 0.26), "detail_t": (0.70, 0.13, 0.22, 0.16)},
                  "s5": {"main": (0.08, 0.42, 0.88, 0.55), "bought_table": (0.04, 0.02, 0.92, 0.32)}}   # H-S5-2 (1.6 (c), Software Engineer ruling): bars across the top, the bought-stock table full width below; rectangles Designer 1.6 (c) re-sign FIX 1 (ASSUMED)   # P9b (Designer r2 inputs F7): detail T under the plan inset   # 1.5 (d) P6c (Designer P6j-des 1.4): no white band, close-up 0.78 wide;   # 1.5 (d) P6b (Designer P6i-des 3.7): close-up across the width, notes under it, Axes 2 and the inset in the lower band


def main_axes_id(view):
    """Axes id of a figure's main Axes: rows name it in their `axes` field (s3_spec: section); a row without `axes` is drawn
    in the main Axes only."""
    return "section" if str(view).startswith("section") else "main"


def add_inset(fig, decl, rect=INSET_RECT):
    """1.3 P4 (TP-7): an inset Axes with its own view (title "<view>: <title>", (mm) labels, equal aspect, both grids, the
    declared extent). Returns the Axes; sketch_view and sketch_axes name its view and Axes id for K3 to K9."""
    view = decl["view"]
    ax = fig.add_axes(list(rect))
    ax.set_title(f"{view}: {decl.get('title', decl['id'])}", fontsize=8)
    xl, yl = VIEW_LABELS.get(view, ("x (mm)", "y (mm)"))
    ax.set_xlabel(xl, fontsize=7)
    ax.set_ylabel(yl, fontsize=7)
    ax.tick_params(labelsize=6)
    ax.set_aspect("equal")
    ax.minorticks_on()
    ax.grid(True, which="major", linewidth=0.6)
    ax.grid(True, which="minor", linewidth=0.3, alpha=0.5)
    ext = decl.get("extent") or {}
    if ext.get("x"):
        ax.set_xlim(*ext["x"])
    if ext.get("y"):
        ax.set_ylim(*ext["y"])
    ax.sketch_view, ax.sketch_axes = view, decl["id"]
    return ax


def draw(feature_id, artist, ax=None):
    ax = ax if ax is not None else plt.gca()
    artist.set_gid(feature_id)
    if isinstance(artist, Patch):
        ax.add_patch(artist)
    elif isinstance(artist, Line2D):
        ax.add_line(artist)
    elif isinstance(artist, Collection):
        ax.add_collection(artist)
    else:
        ax.add_artist(artist)
    return artist


def draw_rect(ax, fid, x0, x1, z0, z1, **kw):
    kw.setdefault("fill", False)
    return draw(fid, Rectangle((min(x0, x1), min(z0, z1)), abs(x1 - x0), abs(z1 - z0), **kw), ax)


def draw_trap(ax, fid, x0, x1, h0, h1, z0, **kw):
    """Four-vertex trapezoid: height h0 at x0, h1 at x1, base at z0."""
    kw.setdefault("fill", False)
    return draw(fid, Polygon([(x0, z0), (x1, z0), (x1, z0 + h1), (x0, z0 + h0)], closed=True, **kw), ax)


def draw_gear_section(ax, fid, r_in, r_out, z0, z1, rise, **kw):
    """Bevel ring gear in side section, teeth facing down onto pinions below (TP-2 ruling, gameplan Design Notes 22):
    two four-vertex pieces mirrored about x = 0; flat back face on top (z1) from r_in to r_out; bore edge vertical;
    tooth face underneath rising outward from (r_in, z0) (toe) to (r_out, z0 + rise) (heel). Each piece narrows downward.
    1.5 step 0 R8 (S6-b, TP1.1-6): every geometric parameter is an argument, rise (the face slope) included; the former
    literal default (rise = half the gear height) sat outside the K1 scan, so a caller passes it from keys."""
    kw.setdefault("fill", False)
    if rise is None:
        raise ValueError("draw_gear_section: rise (tooth face slope) is required; pass it from keys")
    right = [(r_in, z0), (r_out, z0 + rise), (r_out, z1), (r_in, z1)]
    left = [(-x, z) for x, z in right]
    return [draw(fid, Polygon(right, closed=True, **kw), ax), draw(fid, Polygon(left, closed=True, **kw), ax)]


def draw_hline(ax, fid, x0, x1, z, **kw):
    return draw(fid, Line2D([x0, x1], [z, z], **kw), ax)


def _spec_path(spec, path):
    """1.3 P4 (label value_from): a dotted path into the spec; a list segment selects the entry whose id equals the
    segment; a missing first segment is skipped (s3_checks.load_cases reads spec load_cases), a dict with `cases` is
    entered. Returns the value or None."""
    def walk(node, segs):
        for sg in segs:
            if isinstance(node, dict) and sg in node:
                node = node[sg]
            elif isinstance(node, dict) and isinstance(node.get("cases"), list):
                node = next((c for c in node["cases"] if isinstance(c, dict) and c.get("id") == sg), None)
            elif isinstance(node, list):
                node = next((c for c in node if isinstance(c, dict) and c.get("id") == sg), None)
            else:
                return None
            if node is None:
                return None
        return node
    segs = str(path).split(".")
    v = walk(spec or {}, segs)
    return v if v is not None or len(segs) < 2 else walk(spec or {}, segs[1:])


LOAD_TOL = 0.005   # N: a load_cases per_screw literal agrees with checks_s3.loads() within this (1.3 (h) r6)
LOAD_PATH = "load_cases"


def computed_per_screw(spec, P):
    """1.3 (h) r6 (M1 S3 r5 Rule 1 fix): {case id: N per screw} computed by checks_s3.loads from the keys (stall_up and
    stall_down: F_stall at the governing mu), or None when the spec has no load_cases / s3_checks. Labels print these;
    the spec per_screw literals are held to them (load_literal_issues)."""
    if not (spec or {}).get("load_cases") or not (spec or {}).get("s3_checks"):
        return None
    import importlib
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    ld = importlib.import_module("checks_s3").loads(P, spec)
    out = dict(ld["per_screw"])
    out["stall_down"] = ld["F_stall_max"]
    return out


def _load_case_of(path):
    """Case id of a value_from path '<...>.load_cases.<case>.per_screw', else None."""
    segs = str(path).split(".")
    if LOAD_PATH in segs and segs[-1] == "per_screw" and len(segs) >= segs.index(LOAD_PATH) + 3:
        return segs[segs.index(LOAD_PATH) + 1]
    return None


def load_literal_issues(spec, P):
    """1.3 (h) r6: premise of the load labels. Every load_cases case's per_screw literal (its first number when text)
    agrees with checks_s3.loads() within LOAD_TOL, so a change of W or of any load key fails here unless the spec follows."""
    comp = computed_per_screw(spec, P)
    if comp is None:
        return []
    out = []
    for c in (spec.get("load_cases") or {}).get("cases") or []:
        v = _first_number(c.get("per_screw"))
        if v is None or c.get("id") not in comp:
            continue
        if abs(v - comp[c["id"]]) > LOAD_TOL:
            out.append(f"load_cases {c['id']} per_screw literal {v:g} against loads() {comp[c['id']]:.4f} N (W or a load key changed)")
        out += stall_literal_issues(c, spec, P)
        if c.get("uplift"):
            out += uplift_literal_issues(c, spec, P)
    return out


def uplift_literal_issues(c, spec, P):
    """2.R R1s (orchestrator A.4 ruling on Software Engineer FIX 3; premise of the retired K4-B107): a case's uplift text
    '... = <v> ... at mu <m>' holds its first number to n F_stall_up - W from checks_s3.loads() at that mu (F_stall at the
    case's torque: homing at full current since D13 (ii)), within LOAD_TOL; W enters, so a W change fails here unless the
    spec follows."""
    txt = str(c.get("uplift"))
    m = re.search(r"=\s*([-+]?\d+(?:\.\d+)?)", txt)
    mm = re.search(r"at mu\s+(\d+(?:\.\d+)?)", txt)
    if not m or not mm:
        return [f"load_cases {c['id']} stall_up uplift literal {txt!r}: no '= <value> ... at mu <m>' form (rule (j))"]
    import importlib
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    ld = importlib.import_module("checks_s3").loads(P, spec)
    th = ld["thread"]
    mu = float(mm.group(1))
    k = next((x for x in th if abs(float(x) - mu) < 1e-9), None)
    if k is None:
        return [f"load_cases {c['id']} stall_up uplift literal mu {mu:g} is not a thread_mu value {sorted(th)} (rule (j))"]
    want = ld["n"] * th[k]["F_stall_up_per_screw"] - ld["W"]
    v = float(m.group(1))
    if abs(v - want) > LOAD_TOL:
        return [f"load_cases {c['id']} uplift literal {v:g} at mu {mu:g} against loads() n F_stall_up - W {want:.4f} N (rule (j))"]
    return []


_MU_LIST = re.compile(r"^(?P<vals>[^(]*)\(\s*mu\s+(?P<mus>[^)]*)\)")


def stall_literal_issues(c, spec, P):
    """1.4 step 0 R5 d (r6 reviewer NOTE on rule (j)): every number of a text per_screw literal of the form
    '<v1> / <v2> ... (mu <m1> / <m2> ...)' is held, not only the first. Each mu is one of the thread_mu values loads()
    uses, values and mus pair in order, and each value after the first (the first is held above against the governing
    case) agrees with F_stall per screw at its mu within LOAD_TOL. Designer P0D FIX J1: a text literal with two or more
    numbers and no mu list fails (all but its first number would be unheld)."""
    txt = c.get("per_screw")
    if not isinstance(txt, str):
        return []
    if "mu" not in txt:
        n_ = len(NUMBER.findall(txt))
        return [f"load_cases {c['id']} per_screw literal {txt!r}: {n_} numbers with no '(mu ...)' list (rule (j))"] if n_ > 1 else []
    m = _MU_LIST.match(txt.strip())
    if not m:
        return [f"load_cases {c['id']} per_screw literal {txt!r}: numbers with no '(mu ...)' list (rule (j))"]
    vals = [float(x) for x in NUMBER.findall(m.group("vals"))]
    mus = [float(x) for x in NUMBER.findall(m.group("mus"))]
    if len(vals) != len(mus):
        return [f"load_cases {c['id']} per_screw literal {txt!r}: {len(vals)} value(s) against {len(mus)} mu (rule (j))"]
    import importlib
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    th = importlib.import_module("checks_s3").loads(P, spec)["thread"]
    # 1.5 (c) p5f-B: premise, a case driven at s3_checks.S3-2.stall.torque_up (its torque field names that key: stall_up,
    # the homing cap) is held to F_stall at that torque (loads() F_stall_up_per_screw), as its first number already is
    # (computed_per_screw stall_up); every other case to F_stall at the holding torque.
    tup = (((spec or {}).get("s3_checks") or {}).get("S3-2") or {}).get("stall", {}).get("torque_up")
    fkey = "F_stall_up_per_screw" if tup and c.get("torque") == tup else "F_stall_per_screw"
    out = []
    for i, (v, mu) in enumerate(zip(vals, mus)):
        k = next((x for x in th if abs(float(x) - mu) < 1e-9), None)
        if k is None:
            out.append(f"load_cases {c['id']} per_screw literal mu {mu:g} is not a thread_mu value {sorted(th)} (rule (j))")
            continue
        f = th[k][fkey]
        if i and abs(v - f) > LOAD_TOL:
            out.append(f"load_cases {c['id']} per_screw literal {v:g} at mu {mu:g} against loads() F_stall {f:.4f} N (rule (j), every number)")
    return out


S3_KEPT_PATH = "s3_checks.load_cases.stall_down.kept_parts"   # the S3 kept-parts load, 3 F_stall + W (governing mu)


def label_value(lab, P, spec=None):
    """1.3 P4: the value a label must print, as a string, or None when the label carries no single value (its text
    carries it). expr: the expression's value in fmt; value_from: the spec value at that path (a number, str());
    fmt "s": the key's value when it is a string or number; else the key's value in fmt."""
    fmt = lab.get("fmt", ".1f")
    if lab.get("key") is None and not lab.get("value_from") and not lab.get("expr") and not lab.get("expr_ref"):
        return None   # 1.5 (d) P6b: a text-only callout carries no value (Designer P6i-des 3.10, cutter joint)
    if lab.get("expr_ref"):   # 1.3 (h) r5 (M1 S3 r4 N5): the expression is a spec value read by the label and by RPT
        import check_stack as _cs
        return format(_cs.eval_expr(_spec_path(spec, lab["expr_ref"]), P, {}), fmt if fmt != "s" else ".2f")
    if lab.get("expr"):
        import check_stack as _cs
        return format(_cs.eval_expr(lab["expr"], P, {}), fmt if fmt != "s" else ".2f")
    if lab.get("value_from") == S3_KEPT_PATH:   # 1.5 (d) P6b (Designer P6i-des 3.10): 3 F_stall + W from checks_s3.loads on s3_spec
        import importlib
        from sketch_loader import load_spec as _ls
        if str(HERE) not in sys.path:
            sys.path.insert(0, str(HERE))
        ld = importlib.import_module("checks_s3").loads(P, _ls(HERE / "s3_spec.yaml"))
        return format(ld["n"] * ld["F_stall_max"] + ld["W"], fmt if fmt != "s" else ".2f")
    if lab.get("value_from") and _load_case_of(lab["value_from"]):   # 1.3 (h) r6: a computed load, not the literal
        comp = computed_per_screw(spec, P)
        cid = _load_case_of(lab["value_from"])
        if comp is not None and cid in comp:
            return format(comp[cid], ".2f").rstrip("0").rstrip(".")
    if lab.get("value_from"):
        v = _spec_path(spec, lab["value_from"])
        return (format(v, ".2f").rstrip("0").rstrip(".") if isinstance(v, float) else str(v)) if isinstance(v, (int, float, str)) else None
    v = P.get(lab["key"])
    if fmt == "s":
        return str(v) if isinstance(v, (str, int, float)) else None
    return format(v, fmt)


def _first_number(v):
    if isinstance(v, (int, float)):
        return float(v)
    m = NUMBER.search(str(v))
    return float(m.group(0)) if m else None


def label_cases(lab, P, spec):
    """1.3 (h) r5 (M1 S3 r4 F1): [(case id, printed name, printed value)] of a cases label. label.value_from names the
    load_cases block; label.cases lists [case id, name] pairs (a name may carry {dotted.key}, formatted from P); the value
    is the case's per_screw (its first number when the entry is text, the governing mu) in label.fmt."""
    fmt = lab.get("fmt", ".0f")
    comp = computed_per_screw(spec, P)   # 1.3 (h) r6: values from checks_s3.loads, not the spec literals
    out = []
    for cid, name in lab["cases"]:
        nm = re.sub(r"\{([\w.\[\]]+)\}", lambda m: format(P.get(m.group(1)), "g"), str(name))
        v = comp.get(cid) if comp is not None else _first_number(_spec_path(spec, f"{lab['value_from']}.{cid}.per_screw"))
        out.append((cid, nm, None if v is None else format(v, fmt)))
    return out


def label_text(row, P, rec=None, spec=None):
    """Label text: text + key value [+ suffix]. Label field z_S: true (a z_A height key) writes
    '<text> z_S <key + jig.datum_a_above_floor> (<key> <value> z_A)'. Field z_edge: z_min | z_max appends the row's
    stack edge in z_S at this pose (rec = check_stack feature record), e.g. the cutter tip (r3, Designer M1 F4)."""
    lab = row["label"]
    if "label_text_override" in row:
        return row["label_text_override"]
    if lab.get("template"):   # 1.4 P6 (Designer P3a FIX 1): a sub-artist label printed from its keys
        return label_template_text(lab, P)
    fmt = lab.get("fmt", ".1f")
    if lab.get("key") is None and not lab.get("value_from") and not lab.get("expr"):   # 1.5 (d) P6b: a text-only callout (no value)
        return lab["text"] + (f" {lab['suffix']}" if lab.get("suffix") else "")
    v = P.get(lab["key"]) if lab.get("key") is not None else None   # H-S5-1 (b), 1.6 (c): an expr label with no key
    if lab.get("z_S") and isinstance(v, (int, float)) and fmt != "s":
        txt = f"{lab['text']} z_S {format(v + P.get('jig.datum_a_above_floor'), fmt)} ({lab['key']} {format(v, fmt)} z_A)"
    elif lab.get("stack_z") and rec and lab["stack_z"] in rec:   # 1.3 (h) r6 (M1 S3 r5 F2): the row's stack height, z_S
        txt = f"{lab['text']} z_S {rec[lab['stack_z']]:.2f}"
    elif lab.get("cases"):   # 1.3 (h) r5 (M1 S3 r4 F1): one value per load case, read from load_cases at run time
        txt = f"{lab['text']} " + ", ".join(f"{name} {v}" for _, name, v in label_cases(lab, P, spec))
    else:
        lv = label_value(lab, P, spec)
        txt = f"{lab['text']}" + (f" {lv}" if lv is not None else "")
    txt += f" {lab['suffix']}" if lab.get("suffix") else ""
    edge = lab.get("z_edge")
    if edge and rec and edge in rec:
        txt += f"; {lab.get('z_edge_text', edge)} z_S {rec[edge]:.2f}"
    return txt


_TEMPLATE_FIELD = re.compile(r"\{([A-Za-z_][\w.\[\]]*)(?::([^}]*))?\}")


def label_template_text(lab, P):
    """1.4 P6 (Designer P3a FIX 1): the text of a label {template, keys, map}: every {dotted.key[:fmt]} field of the
    template is the key's value from P in fmt (str when no fmt); a key named in map prints map[key][value] (thread.hand
    right -> RH). The printed value is read from params, never a spec literal (1.3 position)."""
    mp = lab.get("map") or {}

    def field(m):
        k, fmt = m.group(1), m.group(2)
        v = P.get(k)
        if k in mp:
            return str(mp[k].get(v, v))
        return format(v, fmt) if fmt else str(v)
    return _TEMPLATE_FIELD.sub(field, str(lab["template"]))


def sub_label_rows(spec):
    """1.4 P6 (Designer P3a FIX 1): label rows of declared sub-artists, one per sub-artist whose spec block carries a
    label (collet:slits, collet_105:slits through same_as, receiver:root, wingnut:wing): {id: <row>:<sub>, label, poses,
    sub_of, on}. on (+u or -u) names the side of the sub-artist the leader ends on."""
    rows = {r["id"]: r for r in (spec or {}).get("features", [])}
    out = []
    for r in (spec or {}).get("features", []):
        for sub in r.get("sub_artists") or []:
            blk = slit_spec(rows, r) if sub == "slits" else r.get(sub)
            lab = blk.get("label") if isinstance(blk, dict) else None
            if lab:
                out.append({"id": f"{r['id']}:{sub}", "label": lab, "poses": r.get("poses"), "sub_of": r["id"], "on": lab.get("on"),
                            "kind": "sub", "label_poses": blk.get("label_poses"), "label_poses_note": blk.get("label_poses_note")})
    return out


def sub_note_lines(spec, P, pose=None):
    """P9r3 (M1 s15r2 S3 F5, S4 F2): figure-note lines of declared sub-artists labelled in the note: a sub-artist block
    {note: {template, keys}} prints label_template_text in the figure notes (the -X wing of the wing nut, whose leader
    would run inside the carrier or the core). Rows outside the pose (applies) give none."""
    out = []
    for r in (spec or {}).get("features", []):
        if pose is not None and not applies(r, pose):
            continue
        for sub in r.get("sub_artists") or []:
            blk = r.get(sub)
            nt = blk.get("note") if isinstance(blk, dict) else None
            if nt:
                out.append(label_template_text(nt, P))
    return out


def sub_label_issues(ctx, ax, sr, ann):
    """1.4 P6 (Designer P3a FIX 1), the K4 reader of a sub-artist label (sr from sub_label_rows; ann the Text gid
    label:<row>:<sub> or None): (s1) the annotation exists; (s2) a template label prints label_template_text exactly and
    every template field is listed in label.keys; a text/key label carries its text and the key value; (s3) a label with
    on: +u / -u ends its leader on that side (sign of the anchor u). The leader rules (ink, cover, hatch, crossing,
    collinearity) read it as any label (leader_issues, collinear_issues)."""
    lab = sr["label"]
    if ann is None:
        return [f"no annotation label:{sr['id']} (sub-artist label, Designer P3a FIX 1)"]
    txt = ann.get_text()
    out = []
    if lab.get("template"):
        miss = [m.group(1) for m in _TEMPLATE_FIELD.finditer(str(lab["template"])) if m.group(1) not in (lab.get("keys") or [])]
        if miss:
            out.append(f"spec error: template field(s) {', '.join(miss)} not in label.keys")
        want = label_template_text(lab, ctx.P)
        if txt != want:
            out.append(f"label {txt!r} differs from its template printed from the keys {want!r}")
    else:
        want = label_value(lab, ctx.P, ctx.spec)
        if lab.get("text") not in txt:
            out.append(f"label {txt!r} lacks text {lab.get('text')!r}")
        elif want is not None and not any(abs(float(m) - float(want)) < 1e-9 for m in NUMBER.findall(txt.replace(lab["text"], " "))):
            out.append(f"label {txt!r} number differs from {lab.get('key')} = {want}")
    on = sr.get("on")
    if on in ("+u", "-u") and hasattr(ann, "xy"):
        u = float(ann.xy[0])
        if (u > TOL_Z) != (on == "+u") or abs(u) <= TOL_Z:
            out.append(f"label leader ends at u {u:.2f}, not on the {on} side named by label.on")
    elif on is not None and on not in ("+u", "-u"):
        out.append(f"spec error: label.on {on!r} (known: +u, -u)")
    return out


LABEL_FONTSIZE = 7
LABEL_LINESPACING = 1.2
LABEL_GAP_LINES = 0.5      # free space between stacked label boxes, in text lines (Designer M1 r2 F4)
LEADER_ZORDER = 100        # r3 (Designer M1 S2 r2 F1, S1 r6 F1): labels and leaders above every drawn area
ANCHOR_SAMPLES = 24        # r3: points per ink segment searched for an anchor no other area covers


def ink_pieces(ax, gid):
    """Drawn pieces of a row as (points, closed): a Patch is a closed outline, a Line2D or a Collection path an open
    polyline (1.2 (h), Designer M1 r1 F4: a leader ends on ink)."""
    out = []
    t_ = tagged(ax)
    for a in t_.get(gid) or ([] if ":" in gid else t_.get(gid + ":" + BODY_SUB, [])):   # R-RB: a sphere row's ink is its balls
        closed = isinstance(a, Patch)
        out += [(poly, closed) for poly in artist_polys(a)]
    return out


def ink_distance(p, ink):
    """Distance from p to the nearest ink of a row (0 inside a closed outline)."""
    best = None
    for poly, closed in ink:
        if closed and len(poly) >= 3 and _inside(p, poly):
            return 0.0
        segs = _edges(poly) if closed else ([(poly[i], poly[i + 1]) for i in range(len(poly) - 1)] or [(poly[0], poly[0])])
        d = min(_pt_seg(p, a, b) for a, b in segs)
        best = d if best is None else min(best, d)
    return float("inf") if best is None else best


def _ray_hit(ink, theta):
    """Farthest point of a row's ink on the ray from the drill axis at theta (deg); None when the ray misses."""
    c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
    best = None
    for poly, closed in ink:
        segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
        for a, b in segs:
            ex, ey = b[0] - a[0], b[1] - a[1]
            den = c * ey - s * ex
            if abs(den) < 1e-12:
                continue
            t = (a[0] * ey - a[1] * ex) / den        # distance along the ray
            u = (a[0] * s - a[1] * c) / den          # position along the edge
            if t >= 0 and -1e-9 <= u <= 1 + 1e-9 and (best is None or t > best):
                best = t
    return None if best is None else (best * c, best * s)


def _rank(ax):
    """Draw order of the axes' artists: (zorder, index among the children); greater draws later (on top)."""
    kids = ax.get_children()
    return {id(a): (a.get_zorder(), i) for i, a in enumerate(kids)}


PHANTOM = (0, (12, 3, 3, 3, 3, 3))   # 1.3 P1Rf (Designer FIX D3): phantom line (long dash, two short) for plan stand-ins
STAND_IN_COLOR = "#8c510a"           # 1.3 P1Rf (Designer FIX D3): dark brown, apart from hidden black and rim blue
OPAQUE_ALPHA = 0.75     # 1.3 P1R (TP1.2-19): a fill whose rendered alpha is at least this hides what is under it
TRANSLUCENT_MAX = 0.5   # 1.3 P1R premise of the alpha rule: a fill counted see-through renders at alpha at most this


def fill_alpha(a):
    """Rendered alpha of a Patch's fill (0 for no fill). matplotlib folds a set artist alpha into the face colour (and
    forces it on the fill at draw time), so the face colour's alpha is the rendered one."""
    if not isinstance(a, Patch) or not a.get_fill():
        return 0.0
    fc = a.get_facecolor()
    return 0.0 if fc is None else float(fc[3])


def is_opaque(a):
    """A Patch whose fill hides what is under it (1.3 P1R alpha rule, TP1.2-19): filled with a rendered alpha of at least
    OPAQUE_ALPHA (0.75: what lies under shows at a quarter of its contrast or less). Premise, K8 cover opacity lint: no
    plan fill renders at an alpha between TRANSLUCENT_MAX and OPAQUE_ALPHA, so every fill is either opaque or shows what
    is under it at half its contrast or more."""
    return fill_alpha(a) >= OPAQUE_ALPHA - 1e-9


def is_area(a):
    """A drawn area that hides what is under it: a Patch with a visible fill or a hatch. A FancyArrowPatch (load and look
    arrows, line kinds) is no area (P5f: its filled head is a mark)."""
    if not isinstance(a, Patch) or isinstance(a, FancyArrowPatch):
        return False
    fc = a.get_facecolor()
    return (bool(a.get_fill()) and fc is not None and fc[3] > 0) or bool(a.get_hatch())


def in_rings(p, polys):
    """p inside a patch's closed rings by the even-odd rule (an Annulus's bore is outside; a one-ring patch as _inside)."""
    return sum(1 for q in polys if len(q) >= 3 and _inside(p, q)) % 2 == 1


def in_drawn(a, p, polys=None):
    """p inside the area artist a as drawn: inside its rings (even-odd) and inside its clip region (1.3 P1R renderer:
    a split piece draws only inside its clip path; an artist with no clip path of its own draws everywhere)."""
    polys = polys if polys is not None else artist_polys(a)
    if not in_rings(p, polys):
        return False
    reg = drawn_region(a)
    return reg is None or reg.contains(p)


SUBH_DRAWN = True   # P6l-swe 4 (SUBH-B2 by deletion: False)
SUBLABEL_HOME = True   # P6l-des (SUBH-B by deletion: False): sub-artist labels follow the row label home (sub_spec)
ONEBODY_OWN = True   # P6l-des, P6l-swe 3 (ONEB-B by deletion: False): K4 (p) relief at the end for the row's one_body group outline


SUBP_PARENT = True   # P6l-des (SUBP-B by deletion: False): K4 (p) relief, a sub-artist label's end on its parent's lines


def _p_parent(g, fid, ax=None):
    """K4 (p) only (P6l-des): for a sub-artist label <row>:<sub>, the lines of the parent row (its pieces, its :outline and
    the outline of its one_body group) are not 'another row' at the leader end; (p) still needs the end on the sub-artist's
    own ink within NP_END_MM. The hatch, cover and (n) clauses keep the parent as another row (1.4 P6)."""
    if not SUBP_PARENT or ":" not in fid:
        return False
    par = fid.split(":")[0]
    return (_own_gid(g, par) or (getattr(ax, "_sc_one_body", None) or {}).get(par) == g) and not g.startswith(fid)


def _own_gid(g, fid):
    """g is ink of the labelled row fid: the row itself or one of its sub-artists (a sub-artist label's parent row is not
    its own ink; no relief for it, 1.4 P6). A one_body group outline is relieved at the (p) end only (_p_relief).
    1.5 (h) P9b (Designer r2 inputs R1): the rows a label_with names are the target's own ink for K4."""
    return g == fid or g.startswith(fid + ":") or any(g == t or g.startswith(t + ":") for t in LABEL_WITH.get(fid, ()))


# 1.5 (h) P9b, Designer r2 inputs section 1 (rules for enclosed targets; premise lints in k4 with their own Z and B):
#   R1 label_with: [rows]  the named rows (enclosing, or equal footprint) are the target's own ink for K4: (p) end relief,
#                          (q2) and (q3); a named row drawn as an uncut outline is crossed with no (q2) (LABELWITH_Q2).
#                          Premise (K4 label_with): every ink sample of the target lies inside a named row's outline or
#                          within TOL_Z of it, or the two rows have equal `place`.
#   R2 label_poses: [poses]  the label is placed and judged at those poses only (row or sub-artist block). Premise
#                          (K4 label_poses): the row does not move (moves: false); at the other poses the figure's notes
#                          carry the row's label_poses_note.
#   R3 key mark: label {text: <one character>, key: null, mark: {text, key, fmt}}: the figure note carries the line
#                          "<mark>: <mark.text> <value>" (key_mark_notes); K4 reads the value there (K4 key mark).
LABEL_WITH = {}    # label row -> rows its label_with names (set per spec by set_label_rules)
LABEL_POSES = {}   # label row (or <row>:<sub>) -> poses that carry its label
LABELWITH_ON = True    # LABELWITH-B by deletion: False
LABELWITH_Q2 = True    # the (q2) relief on a named uncut outline (LABELWITH-B3 by deletion: False)
LABELPOSES_ON = True   # LABELPOSES-B by deletion: False
LAT_CHECK = True       # P9b: the label_at lint (LAT-PRE-Z: False)
KEYMARK_ON = True      # KEYMARK-B2 by deletion (the note lint): False
SUBNOTE_ON = True      # P9r3b (Designer r3 FIX W1): K4 reads the sub-artist note line (SUBNOTE-PRE-Z: False, the pre-change K4)


def set_label_rules(spec):
    """Reads label_with and label_poses from a spec (rows and sub-artist blocks) into LABEL_WITH and LABEL_POSES."""
    LABEL_WITH.clear()
    LABEL_POSES.clear()
    for r in (spec or {}).get("features", []) or []:
        if LABELWITH_ON and r.get("label_with"):
            LABEL_WITH[r["id"]] = tuple(r["label_with"])
        if LABELPOSES_ON and r.get("label_poses"):
            LABEL_POSES[r["id"]] = tuple(r["label_poses"])
    for sr in sub_label_rows(spec):
        if LABELPOSES_ON and sr.get("label_poses"):
            LABEL_POSES[sr["id"]] = tuple(sr["label_poses"])


@contextlib.contextmanager
def label_rules(spec):
    """P9r3b (Design Note 40 R1; Software Engineer r3 FIX 3, finding P9r3-1): LABEL_WITH and LABEL_POSES hold the rules of
    spec inside the block (set_label_rules); on exit their saved contents are put back. Restore, not clear: k4 calls
    leader_issues while its own rules are in force. Every entry point that reads the rules runs under it
    (_scoped_label_rules), so no spec's rules outlive the call (DRAW-Z3, DRAW-B7)."""
    saved = (dict(LABEL_WITH), dict(LABEL_POSES))
    try:
        set_label_rules(spec)
        yield
    finally:
        LABEL_WITH.clear()
        LABEL_WITH.update(saved[0])
        LABEL_POSES.clear()
        LABEL_POSES.update(saved[1])


def _scoped_label_rules(spec_of):
    """P9r3b: decorator running the function under label_rules(spec_of(*args, **kwargs))."""
    def deco(f):
        @functools.wraps(f)
        def run(*a, **k):
            with label_rules(spec_of(*a, **k)):
                return f(*a, **k)
        return run
    return deco


def _ctx_spec(*a, **k):
    return getattr(a[0] if a else k.get("ctx"), "spec", None)


def label_applies(row, pose):
    """applies() for a label: the row's poses, narrowed by its label_poses (R2)."""
    return applies(row, pose) and (not LABEL_POSES.get(row["id"]) or pose in LABEL_POSES[row["id"]])


def key_mark_notes(spec, P):
    """R3: the figure-note lines of key marks, "<mark>: <mark.text> <value>" (the value from mark.key in mark.fmt)."""
    out = []
    for r in (spec or {}).get("features", []) or []:
        lab = r.get("label") or {}
        mk = lab.get("mark") if isinstance(lab, dict) else None
        if mk:
            v = label_value(mk, P, spec)
            out.append(f"{lab['text']}: {mk['text']}" + (f" {v}" if v is not None else ""))
    return out


def label_poses_notes(spec, pose):
    """R2: the figure-note lines of label_poses rows at a pose outside their label_poses."""
    out = []
    for r in list((spec or {}).get("features", []) or []) + sub_label_rows(spec):
        lp = r.get("label_poses")
        if lp and applies(r, pose) and pose not in lp and r.get("label_poses_note"):
            out.append(r["label_poses_note"])
    return out


def label_rule_issues(ctx):
    """K4 premise lints of R1, R2, R3 (Designer r2 inputs section 1) on one Axes context."""
    issues = []
    spec = ctx.spec or {}
    rows = {r["id"]: r for r in spec.get("features", []) or []}
    for pose, fig in ctx.figs.items():
        ax = fig.axes[0]
        t_ = tagged(ax)
        texts = [" ".join(t.get_text().split()) for a_ in fig.axes for t in a_.texts] + \
                [" ".join(t.get_text().split()) for t in fig.texts]
        noted = any(t.get_gid() == NOTE_GID for a_ in fig.axes for t in a_.texts) or any(t.get_gid() == NOTE_GID for t in fig.texts)
        for fid, named in list(LABEL_WITH.items()):
            r = rows.get(fid)
            if r is None or not label_applies(r, pose) or not t_.get(fid):
                continue
            ink = ink_pieces(ax, fid)
            pts = []
            for poly, closed in ink:
                pl = list(poly) + ([poly[0]] if closed and len(poly) > 2 else [])
                for i in range(len(pl) - 1):
                    a_, b_ = np.asarray(pl[i], dtype=float), np.asarray(pl[i + 1], dtype=float)
                    n_ = max(1, int(math.ceil(float(np.hypot(*(b_ - a_))) / 0.5)))
                    pts += [tuple(a_ + (b_ - a_) * k / n_) for k in range(n_ + 1)]
            _nrm = lambda d: {k: " ".join(str(v).split()) for k, v in (d or {}).items()}   # noqa: E731
            if any(rows.get(t) is not None and r.get("place") and _nrm(rows[t].get("place")) == _nrm(r.get("place")) for t in named):
                continue   # equal footprints after normalisation
            rings = [np.asarray(q, dtype=float) for t in named for a_ in t_.get(t, []) for q in artist_polys(a_) if len(q) >= 3]
            if not rings:
                continue   # no named row drawn in this Axes: the relief grants nothing here
            ok = bool(pts)
            if ok:
                P_ = np.asarray(pts, dtype=float)
                ins = np.zeros(len(P_), dtype=bool)
                for q in rings:
                    ins |= MPath(q).contains_points(P_, radius=0.0)
                if not ins.all():
                    A_ = np.vstack(rings)
                    B_ = np.vstack([np.roll(q, -1, axis=0) for q in rings])
                    for i in np.nonzero(~ins)[0]:
                        if float(_np_seg_dists(P_[i], A_, B_).min()) > TOL_Z:
                            ok = False
                            break
            if not ok:
                issues.append(f"{pose}/{fid}: label_with {', '.join(named)}: the target's ink is not inside the named outlines (TOL_Z) "
                              f"and no named row has its place (K4 label_with premise)")
        for fid, lp in list(LABEL_POSES.items()):
            r = rows.get(fid)
            if r is None and ":" in fid:
                par = rows.get(fid.split(":")[0])
                r = next((x for x in sub_label_rows(spec) if x["id"] == fid), None) if par is not None else None
                mover = par
            else:
                mover = r
            if r is None:
                continue
            if mover is not None and mover.get("moves") is not False:
                issues.append(f"{pose}/{fid}: label_poses on a row that moves (moves: {mover.get('moves')!r}; K4 label_poses premise)")
            if applies(r, pose) and pose not in lp and t_.get(fid) and noted:   # the script's figure note drawn (a fixture drawing without notes is not read)
                nt = r.get("label_poses_note")
                if not nt or " ".join(str(nt).split()) not in " ".join(texts):
                    issues.append(f"{pose}/{fid}: labelled at {', '.join(lp)} only; the figure note lacks its label_poses_note "
                                  f"{nt!r} (K4 label_poses)")
        if SUBNOTE_ON and noted:   # P9r3b (Designer r3 FIX W1): a sub-artist labelled in the note ({note: {template, keys}})
            joined = " ".join(texts)
            for r in rows.values():
                if not applies(r, pose):
                    continue
                for sub in r.get("sub_artists") or []:
                    blk = r.get(sub)
                    nt = blk.get("note") if isinstance(blk, dict) else None
                    if not nt or not t_.get(f"{r['id']}:{sub}"):
                        continue
                    want = " ".join(label_template_text(nt, ctx.P).split())
                    k_ = joined.count(want)
                    if k_ != 1:
                        issues.append(f"{pose}/{r['id']}:{sub}: sub-artist note {want!r} printed {k_} time(s) in the figure texts, "
                                      f"want once (K4 sub note)")
        anns_ = {t.get_gid(): t for t in ax.texts if t.get_gid()}
        lat_rec = set((getattr(ax, "_sc_placer", None) or {}).get("label_at") or [])
        if LABEL_AT and LAT_CHECK:   # P9b (LAT): a row the placer put at its label_at point keeps its text there
            for r in rows.values():
                la = r.get("label_at")
                t = anns_.get(f"label:{r['id']}")
                if not la or t is None or not label_applies(r, pose) or r["id"] not in lat_rec:
                    continue
                f_ = _feat(ctx, pose, r["id"])
                zt = float(la["z"]) if "z" in la else float(f_.get(la.get("ref", "z_min")) or 0.0) + float(la["dz"])
                xt, yt = (t.xyann if hasattr(t, "xyann") else t.get_position())
                if math.hypot(float(xt) - float(la["x"]), float(yt) - zt) > TOL_Z:
                    issues.append(f"{pose}/{r['id']}: label text at ({float(xt):.2f}, {float(yt):.2f}), not at its label_at point ({float(la['x']):.2f}, {zt:.2f}) (K4 label_at)")
        if KEYMARK_ON and getattr(ctx, "axes_role", "main") == "main":
            for r in rows.values():
                lab = r.get("label") or {}
                mk = lab.get("mark") if isinstance(lab, dict) else None
                if not mk or not applies(r, pose):
                    continue
                if len(str(lab.get("text", ""))) != 1:
                    issues.append(f"{pose}/{r['id']}: key mark {lab.get('text')!r} is not one character (K4 key mark)")
                if not noted:
                    continue
                v = label_value(mk, ctx.P, spec)
                want = f"{lab['text']}: {mk['text']}" + (f" {v}" if v is not None else "")
                if " ".join(want.split()) not in " ".join(texts):
                    issues.append(f"{pose}/{r['id']}: key mark {lab['text']!r}: the figure note lacks {want!r} (K4 key mark)")
    return issues


def _p_relief(g, fid, ax=None):
    """K4 (p) other-line relief at the leader end (P6l-swe 3): the parent's lines for a sub-artist label (_p_parent), and
    the outline of the row's one_body group. The end-on-own-ink test reads the row's own pieces only (ink_pieces)."""
    return _p_parent(g, fid, ax) or (ONEBODY_OWN and (getattr(ax, "_sc_one_body", None) or {}).get(fid) == g)


CALLOUT_STUB_B = False   # CALL-B1 plants True: s6_ring_gear draws the pre-P6c stub Line2D under the callout id
STUB_OFFSET_B = 0.0   # STUB-B plants 10: the stub_at point moved 10 in u off the target's ink (Designer P6j-des 1.3 B)
CALLOUT_ALIAS = True   # CALL-B2 plants False: a callout leader's own row is the callout (no ink: (p) fires on each leg)
_CALLOUT_CACHE = {}


def _callouts(spec):
    k = id(spec)
    if k not in _CALLOUT_CACHE:
        _CALLOUT_CACHE[k] = (spec, {r["id"]: list(r.get("leaders_to") or []) for r in (spec or {}).get("features", [])
                                    if r.get("kind") == "callout"})
    return _CALLOUT_CACHE[k][1]


def leader_own_row(gid, spec, ax=None):
    """1.5 (d) P6c (P6j-swe 4.2): the row whose ink a label leader names. gid 'label:<id>' or '<id>'; for a callout row
    (kind callout) that draws no artist of its own in the Axes (the S6 form; S3's callouts draw their own stub and dotted
    leaders and keep them as ink) leg 0 'label:<callout>' belongs to leaders_to[0] and leg k 'label:<callout>@<target>'
    to that target; every other label to its own row."""
    g = gid[len("label:"):] if gid.startswith("label:") else gid
    base, _, tgt = g.partition("@")
    if not CALLOUT_ALIAS:
        return base
    if tgt:
        return tgt
    lt = _callouts(spec).get(base)
    if not lt or (ax is not None and tagged(ax).get(base)):
        return base
    return lt[0]


def callout_leg_gids(spec, fid):
    """gids of the drawn leaders of a callout row: label:<id> and label:<id>@<target> for leaders_to[1:]."""
    lt = _callouts(spec).get(fid) or []
    return [f"label:{fid}"] + [f"label:{fid}@{t}" for t in lt[1:]]


def covering_areas(ax, fid, p, rank=None):
    """gids of area artists of other rows that contain p and draw above every artist of row fid that carries ink at p.
    1.3 P1R: containment as drawn (even-odd rings, clip region of a renderer piece)."""
    rank = rank or _rank(ax)
    mine = [a for a in tagged(ax).get(fid, []) if ink_distance(p, [(q, isinstance(a, Patch)) for q in artist_polys(a)]) <= TOL_Z]
    top = max((rank[id(a)] for a in mine), default=(-1e9, -1))
    out = []
    for a in artists(ax):
        g = a.get_gid()
        if not g or _own_gid(g, fid) or not is_area(a) or rank[id(a)] <= top:
            continue
        if in_drawn(a, p):
            out.append(g)
    return out


def hatch_areas(ax):
    """(gid, closed pieces, artist) of every hatched Patch with a gid: dense ink a thin leader disappears into (Designer
    M1 S1 r6 F1). The artist is kept so containment reads the piece as drawn (1.3 P1R clip regions)."""
    return [(a.get_gid(), [q for q in artist_polys(a) if len(q) >= 3], a) for a in artists(ax)
            if a.get_gid() and isinstance(a, Patch) and a.get_hatch()]


LEADER_END = 0.25        # r3: the end quarter of a leader, next to its anchor
LEADER_HATCH_MAX = 0.25  # r3: at most this share of the end samples may lie in other rows' hatch (a thread strip passes)


def leader_hatch(fid, p0, p1, hatches):
    """gids of other rows' hatched areas the end of a leader (text p0, anchor p1) runs in, when more than
    LEADER_HATCH_MAX of the samples over its last LEADER_END (next to the anchor) lie in such hatch (Designer M1 S1 r6
    F1: a leader whose end runs through hatch is lost); empty otherwise."""
    k0 = int(ANCHOR_SAMPLES * (1 - LEADER_END))
    ks = list(range(k0, ANCHOR_SAMPLES))
    hit, gids = 0, set()
    for k in ks:
        q = (p0[0] + (p1[0] - p0[0]) * k / ANCHOR_SAMPLES, p0[1] + (p1[1] - p0[1]) * k / ANCHOR_SAMPLES)
        inq = {h[0] for h in hatches if not _own_gid(h[0], fid) and
               (in_drawn(h[2], q, h[1]) if len(h) > 2 else any(_inside(q, pp) for pp in h[1]))}
        if inq:
            hit += 1
            gids |= inq
    return gids if hit > LEADER_HATCH_MAX * len(ks) else set()


def _reanchor(ax, fid, anc, text_xy, hatches, rank, left=False):
    """r3: an anchor on the row's ink, nearest the first choice, whose leader from text_xy crosses no other row's hatch
    and that no other row's area covers; the first choice when none exists."""
    ink = ink_pieces(ax, fid)
    cands = []
    for poly, closed in ink:
        segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
        for a, b in segs:
            cands += [(a[0] + (b[0] - a[0]) * k / ANCHOR_SAMPLES, a[1] + (b[1] - a[1]) * k / ANCHOR_SAMPLES) for k in range(ANCHOR_SAMPLES + 1)]
    if left:   # r4: a left-column label searches from the left edge of its ink
        x_min = min(q[0] for q in cands)
        cands.sort(key=lambda q: (q[0] > x_min + TOL_Z, math.hypot(q[0] - x_min, q[1] - anc[1])))
    else:
        cands.sort(key=lambda q: (q[0] < anc[0] - TOL_Z, math.hypot(q[0] - anc[0], q[1] - anc[1])))   # same edge first
    for c in cands:
        if not leader_hatch(fid, text_xy, c, hatches) and not covering_areas(ax, fid, c, rank):
            return c
    return anc


def label_anchor(ax, row, zr=None):
    """Leader end of a row's label, on the row's ink (1.2 (h), Designer M1 r1 F4 and F5). A row with label_theta (deg,
    spec field; concentric circles) anchors where the ray from the drill axis at that azimuth leaves its ink. Otherwise
    (max x, mid y) of the drawn pieces when that point is on the ink (a rectangle's or circle's right edge), else the
    drawn vertex of greatest x (nearest mid y among equals): the observer end of a slanted line, the corner of a wedge.
    1.4 P6 (Designer P0D section 4, side placer change): a row with label_anchor_frac anchors at frac_anchor on its
    column-side face (zr: the row's stack z range, as the plan placer and the K4 anchor record read it)."""
    return label_anchor_src(ax, row, zr)[0]


def label_anchor_src(ax, row, zr=None):
    """(anchor, source) of label_anchor; source label_theta, label_anchor_frac, default or ink (the uncovered-ink search)."""
    ink = ink_pieces(ax, row["id"])
    if not ink:
        return None, None
    if row.get("label_theta") is not None:
        hit = _ray_hit(ink, float(row["label_theta"]))
        if hit is not None:
            return hit, "label_theta"
    if row.get("label_anchor_frac") is not None:
        q = frac_anchor(ink, row["label_anchor_frac"], "left" if row.get("label_side") == "left" else "right", zr)
        if q is not None:
            return q, "label_anchor_frac"
    pts = [p for poly, _ in ink for p in poly]
    xm = max(p[0] for p in pts)
    ym = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    if ink_distance((xm, ym), ink) <= TOL_Z:
        first = (xm, ym)
    else:
        cand = [p for p in pts if p[0] >= xm - TOL_Z]
        first = min(cand, key=lambda p: abs(p[1] - ym))
    rank = _rank(ax)
    if not covering_areas(ax, row["id"], first, rank):
        return first, "default"
    # r3 (Designer M1 S1 r6 F1): the anchor lies on ink no other row's area covers; search the ink edges, greatest x
    # first, then nearest the first choice
    cands = []
    for poly, closed in ink:
        segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
        for a, b in segs:
            cands += [(a[0] + (b[0] - a[0]) * k / ANCHOR_SAMPLES, a[1] + (b[1] - a[1]) * k / ANCHOR_SAMPLES) for k in range(ANCHOR_SAMPLES + 1)]
    cands.sort(key=lambda p: (-round(p[0], 3), math.hypot(p[0] - first[0], p[1] - first[1])))
    for c in cands:
        if not covering_areas(ax, row["id"], c, rank):
            return c, "ink"
    return first, "default"


def _stack_z(wants, hs, zlo, zhi, gap):
    """Text z for a column of labels in descending anchor z: each as near its anchor as the boxes above allow, lifted from
    the bottom if the stack runs below the axes (the right-column rule, place_labels)."""
    zs = []
    for i, (want, h) in enumerate(zip(wants, hs)):
        zs.append(min(want, zhi - h / 2) if i == 0 else min(want, zs[-1] - hs[i - 1] / 2 - gap - h / 2))
    for i in range(len(zs) - 1, -1, -1):
        floor_z = zlo + hs[i] / 2 if i == len(zs) - 1 else zs[i + 1] + hs[i + 1] / 2 + gap + hs[i] / 2
        zs[i] = max(zs[i], floor_z)
    return zs


@_scoped_label_rules(lambda *a, **k: a[1] if len(a) > 1 else k.get("spec"))   # P9r3b (Design Note 40 R1)
def place_labels(ax, spec, P, pose=None, margin=False, stack_pose=None, notes=(), collinear=False):
    """One annotation per spec row with a label, gid label:<id>, anchored at the right edge of the row's drawn pieces.
    margin=True (S1 r3, Designer M1 r2 F4): every label and every note goes into one column right of the axes, each
    with a leader to its anchor, stacked in anchor-z order with LABEL_GAP_LINES of free space between text boxes.
    Call after finish_axes (the column reads the final limits). notes: (anchor (x, z) or None, text[, gid]) tuples;
    a note without a gid is untagged (the figure note carries gid note:figure_note, Designer 1.2 (c) FIX R1)."""
    items, left_ids = [], set()
    record = {"pose": pose, "placed": {}, "unplaceable": {}}   # 1.4 P6 (Designer P0D section 4): the K4 anchor record (k) on S1
    for row in spec.get("features", []):
        if not row.get("label") or (pose and row.get("poses") and pose not in row["poses"]):
            continue
        rec = (stack_pose or {}).get(row["id"])
        zr_ = (rec["z_min"], rec["z_max"]) if rec and rec.get("z_min") is not None and rec.get("z_max") is not None and rec["z_max"] > rec["z_min"] else None
        anc, src = label_anchor_src(ax, row, zr_)
        if anc is None:
            continue
        items.append((anc, label_text(row, P, rec, spec), f"label:{row['id']}"))
        record["placed"][row["id"]] = {"column": "left" if row.get("label_side") == "left" else "right", "source": src,
                                       "anchor": [round(anc[0], 2), round(anc[1], 2)]}
        if row.get("label_side") == "left":
            left_ids.add(f"label:{row['id']}")
    ax._sc_placer = record
    if not margin:
        for (x, z), txt, gid in items:
            ann = ax.annotate(txt, xy=(x, z), xytext=(x + 60, z + 20), fontsize=LABEL_FONTSIZE,
                              arrowprops=_leader_arrowprops({"arrowstyle": "-", "linewidth": 0.5}), zorder=LEADER_ZORDER)
            ann.set_gid(gid)
        return
    items += [(n[0], n[1], n[2] if len(n) > 2 else None) for n in notes if n[0]]
    free = [(n[1], n[2] if len(n) > 2 else None) for n in notes if not n[0]]
    ax.apply_aspect()
    (_, y0), (_, y1) = ax.transData.transform([(0, 0), (0, 1)])
    line = LABEL_FONTSIZE * ax.figure.dpi / 72 * LABEL_LINESPACING / abs(y1 - y0)   # one text line in data z
    gap = line * LABEL_GAP_LINES
    zlo, zhi = ax.get_ylim()
    x_col = ax.get_xlim()[1] + line
    hatches, rank = hatch_areas(ax), _rank(ax)
    x_left = ax.get_xlim()[0] - line
    for i, (anc, txt, gid) in enumerate(items):   # r3 (Designer M1 S1 r6 F1): the end of a leader clear of other hatch
        fid = gid[len("label:"):] if gid and gid.startswith("label:") else None
        tx = x_left if gid in left_ids else x_col
        if anc and fid and leader_hatch(fid, (tx, anc[1]), anc, hatches):
            items[i] = (_reanchor(ax, fid, anc, (tx, anc[1]), hatches, rank, left=gid in left_ids), txt, gid)
            if fid in record["placed"] and tuple(items[i][0]) != tuple(anc):
                record["placed"][fid].update(source="reanchor", anchor=[round(items[i][0][0], 2), round(items[i][0][1], 2)])
    left = sorted([it for it in items if it[2] in left_ids], key=lambda it: -it[0][1])   # r4: label_side left
    items = [it for it in items if it[2] not in left_ids]
    left_z = _stack_z([it[0][1] for it in left], [line * (it[1].count("\n") + 1) for it in left], zlo, zhi, gap)
    order = sorted(items, key=lambda it: -it[0][1])
    hs = [line * (it[1].count("\n") + 1) for it in order]
    zs = []
    for i, (it, h) in enumerate(zip(order, hs)):
        want = it[0][1]
        z = min(want, zhi - h / 2) if i == 0 else min(want, zs[-1] - hs[i - 1] / 2 - gap - h / 2)
        zs.append(z)
    for i in range(len(zs) - 1, -1, -1):        # lift from the bottom if the stack runs below the axes
        floor_z = zlo + hs[i] / 2 if i == len(zs) - 1 else zs[i + 1] + hs[i + 1] / 2 + gap + hs[i] / 2
        zs[i] = max(zs[i], floor_z)
    if collinear:   # 1.4 (h) r2 (Design Notes 35 R1): rule (l) at the 12 px clearance, angled leaders where needed
        left, left_z, order, zs = _side_collinear(ax, spec, left, order, x_left, x_col, zlo, zhi, gap, line, record)
    for it, z in zip(left, left_z):
        ann = ax.annotate(it[1], xy=it[0], xytext=(x_left, z), fontsize=LABEL_FONTSIZE, ha="right", va="center",
                          zorder=LEADER_ZORDER, annotation_clip=False, arrowprops=_leader_arrowprops({"arrowstyle": "-", "linewidth": 0.4, "color": "0.35"}))
        ann.set_gid(it[2])
    # notes without an anchor: same column, below the axes bottom, so no leader crosses them
    z = zlo - gap
    for txt, gid in free:
        h = line * (txt.count("\n") + 1)
        order.append((None, txt, gid))
        zs.append(z - h / 2)
        z -= h + gap
    for (anc, txt, gid), z in zip(order, zs):
        if anc:
            ann = ax.annotate(txt, xy=anc, xytext=(x_col, z), fontsize=LABEL_FONTSIZE, ha="left", va="center", zorder=LEADER_ZORDER,
                              annotation_clip=False, arrowprops=_leader_arrowprops({"arrowstyle": "-", "linewidth": 0.4, "color": "0.35"}))
        else:
            ann = ax.annotate(txt, xy=(x_col, z), fontsize=LABEL_FONTSIZE, ha="left", va="center", annotation_clip=False)
        if gid:
            ann.set_gid(gid)


SIDE_EXTRA_ANGLES = (35.0, -35.0)   # deg: 1.4 (h) r2, side placer only (a long S1 leader between stacked labels)
SIDE_ANCHOR_ALTS = 8   # 1.4 (h) r2: other anchors on the row's ink (at least D apart) the side placer tries for a failing leader


def _side_collinear(ax, spec, left, order, x_left, x_col, zlo, zhi, gap, line, record):
    """1.4 (h) r2 (Design Notes 35 R1) side placer, option collinear (S1): every label leader is judged by rule (l) at the
    Axes clearance (collinear_scale: D = max(D_spec, COLLINEAR_PX_MIN px)) against the families of collinear_lines and
    the other label leaders; a failing label takes the text offset that gives its leader one of LEADER_ANGLES (text z =
    anchor z + tan(angle) |x_text - x_anchor|), the column is re-stacked (_stack_z), and the offset is kept only when
    the count of failing leaders and leader crossings falls (at most PLACER_PASSES rounds per label). Anchors are not
    moved (label_anchor_frac, label_theta and the default anchor stay; K4 anchor record). The angle taken is recorded in
    the placer record (leader_angle). Placer rule only: the check judges every leader (collinear_issues)."""
    import types
    D, R, prem = collinear_scale(ax)
    if prem:
        return left, _stack_z([it[0][1] for it in left], [line * (it[1].count("\n") + 1) for it in left], zlo, zhi, gap), order, None
    cx = types.SimpleNamespace(spec=spec, view=getattr(ax, "sketch_view", None) or "side_xz")
    every = collinear_lines(cx, ax, None)
    (x0, x1), (y0, y1) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
    cols = [("left", left, x_left), ("right", order, x_col)]
    ang = {(c, i): 0.0 for c, its, _ in cols for i in range(len(its))}
    memo = {}

    def layout():
        out = {}
        for c, its, xx in cols:
            wants = [it[0][1] + math.tan(math.radians(ang[(c, i)])) * abs(xx - it[0][0]) if it[0] else it[0] for i, it in enumerate(its)]
            idx = sorted(range(len(its)), key=lambda i: -wants[i])
            zs_ = _stack_z([wants[i] for i in idx], [line * (its[i][1].count("\n") + 1) for i in idx], zlo, zhi, gap)
            for i, z in zip(idx, zs_):
                out[(c, i)] = z
        return out

    def legs(pos):
        out = []
        for c, its, xx in cols:
            for i, it in enumerate(its):
                if it[0] is None:
                    continue
                seg = _clip_box((xx, pos[(c, i)]), (float(it[0][0]), float(it[0][1])), x0, x1, y0, y1)
                out.append(((c, i), it[2], seg, ((xx, pos[(c, i)]), tuple(it[0]))))
        return out

    def leg_fail(fid, seg):
        k = (fid, None if seg is None else (round(seg[0][0], 6), round(seg[0][1], 6), round(seg[1][0], 6), round(seg[1][1], 6)))
        if k not in memo:
            bad = False
            if seg is not None and math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]) > R:
                p0, p1 = seg
                for fam, nm, (a_, b_), reg in collinear_lines(cx, ax, fid, every=every):
                    if _angle_off(p0, p1, a_, b_) > COLLINEAR_DEG or seg_distance(p0, p1, a_, b_) > D:
                        continue
                    if _run_near_vis(p0, p1, a_, b_, reg, mm=D) > R:
                        bad = True
                        break
            memo[k] = bad
        return memo[k]

    hatches = hatch_areas(ax)
    hmemo = {}

    def hatch_fail(fid, t, a_):
        k = (fid, round(t[1], 6), round(a_[0], 6), round(a_[1], 6))
        if k not in hmemo:
            hmemo[k] = bool(leader_hatch(fid, t, a_, hatches))
        return hmemo[k]

    def np_fail(gid, t, a_):   # 1.5 (d) P6c (P6j-swe 2.3): the side judge retired; S1 places through place_plan_labels
        return False

    def failing(pos):
        L = legs(pos)
        bad = set()
        for key, gid, seg, full in L:
            if gid and gid.startswith("label:") and (leg_fail(gid[len("label:"):], seg)
                                                      or hatch_fail(gid[len("label:"):], full[0], full[1])
                                                      or np_fail(gid, full[0], full[1])):
                bad.add(key)
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                (ka, ga, sa, fa), (kb, gb, sb, fb) = L[i], L[j]
                if _segs_cross(fa[0], fa[1], fb[0], fb[1]):
                    bad |= {ka, kb}
                elif sa is not None and sb is not None and (ga or "").startswith("label:") and (gb or "").startswith("label:")                         and _angle_off(sa[0], sa[1], sb[0], sb[1]) <= COLLINEAR_DEG and seg_distance(sa[0], sa[1], sb[0], sb[1]) <= D                         and _run_near(sa[0], sa[1], sb[0], ((sb[1][0] - sb[0][0]) / (math.hypot(sb[1][0] - sb[0][0], sb[1][1] - sb[0][1]) or 1),
                                                           (sb[1][1] - sb[0][1]) / (math.hypot(sb[1][0] - sb[0][0], sb[1][1] - sb[0][1]) or 1)),
                                      seg=sb, mm=D) > R:
                    bad |= {ka, kb}
        return bad

    pos = layout()
    bad = failing(pos)
    tried = {}
    its_of = {c: its for c, its, _ in cols}
    moved = {}

    def alt_anchors(key):
        """The label's own anchor, then (default / ink / reanchor sources only) ink samples away from it, nearest first."""
        c, i = key
        it = its_of[c][i]
        fid = (it[2] or "")[len("label:"):]
        a0 = tuple(it[0])
        src = (record["placed"].get(fid) or {}).get("source")
        out = [a0]
        if src in ("label_anchor_frac", "label_theta") or not fid:
            return out
        rank = _rank(ax)
        smp = []
        for poly, closed in ink_pieces(ax, fid):
            segs = _edges(poly) if closed else [(poly[k], poly[k + 1]) for k in range(len(poly) - 1)]
            for a_, b_ in segs:
                smp += [(a_[0] + (b_[0] - a_[0]) * k / ANCHOR_SAMPLES, a_[1] + (b_[1] - a_[1]) * k / ANCHOR_SAMPLES) for k in range(ANCHOR_SAMPLES + 1)]
        smp = sorted({(round(q[0], 6), round(q[1], 6)) for q in smp if math.hypot(q[0] - a0[0], q[1] - a0[1]) > D},
                     key=lambda q: math.hypot(q[0] - a0[0], q[1] - a0[1]))
        for q in smp:
            if len(out) > SIDE_ANCHOR_ALTS:
                break
            if all(math.hypot(q[0] - o[0], q[1] - o[1]) > D for o in out) and not covering_areas(ax, fid, q, rank):
                out.append(q)
        return out

    for _ in range(PLACER_PASSES * max(1, len(ang))):
        if not bad:
            break
        changed = False
        for key in sorted(bad):
            if tried.get(key, 0) >= 2 * PLACER_PASSES:
                continue
            tried[key] = tried.get(key, 0) + 1
            c, i = key
            it0 = its_of[c][i]
            best = (len(bad) + 1, ang[key], it0[0])
            for anc in alt_anchors(key):
                for g in (0.0,) + LEADER_ANGLES + SIDE_EXTRA_ANGLES:
                    if g == ang[key] and tuple(anc) == tuple(it0[0]):
                        continue
                    old = ang[key]
                    ang[key] = g
                    its_of[c][i] = (anc, it0[1], it0[2])
                    b2 = failing(layout())
                    if key not in b2 and len(b2) < best[0]:
                        best = (len(b2), g, anc)
                    ang[key] = old
                    its_of[c][i] = it0
                if best[0] <= len(bad):
                    break   # the nearest anchor that clears the label
            if best[1] != ang[key] or tuple(best[2]) != tuple(it0[0]):
                ang[key] = best[1]
                if tuple(best[2]) != tuple(it0[0]):
                    its_of[c][i] = (best[2], it0[1], it0[2])
                    moved[key] = True
                changed = True
                pos = layout()
                bad = failing(pos)
                break
        if not changed:
            break
    for c, its, xx in cols:
        for i, it in enumerate(its):
            fid = (it[2] or "")[len("label:"):] if (it[2] or "").startswith("label:") else None
            if fid and fid in record["placed"]:
                if ang[(c, i)]:
                    record["placed"][fid]["leader_angle"] = ang[(c, i)]
                if moved.get((c, i)):
                    record["placed"][fid].update(source="ink", anchor=[round(it[0][0], 2), round(it[0][1], 2)])
    return left, [pos[("left", i)] for i in range(len(left))], order, [pos[("right", i)] for i in range(len(order))]


# ------------------------------------------------------------------------ plan leader placer (1.3 P1R R3)
# One function, place_plan_labels, places every label of a plan figure. Each label's candidates, in this order: label
# column (the row's label_side first, right when unset, then the other column) x anchor (the ray hit at label_theta when
# the row sets it and the ray meets its ink; then the column's default anchor: (max x, mid y) of the ink for the right
# column, (min x, mid y) for the left, or the extreme vertex nearest mid y when that point is off the ink; then every
# ink sample, at most ANCHOR_STEP apart along each ink edge, the column edge first and then by distance from the
# default anchor).
# A candidate passes when its leader passes every K4 leader rule: ends on the row's ink within TOL_Z; the anchor under
# no area of another row drawn above the row's ink there; no area drawn above the leader; at most LEADER_HATCH_MAX of
# its end-quarter samples in other rows' hatch; its last quarter outside every other row's true plan outline that does
# not contain the anchor (leader_outline_issue, Design Notes 30); and no crossing with another leader. Text inside the
# saved image is K3's rule (a margin column is inside the tight bounding box the script saves; K3 reads the premise);
# a left-column text box must also not overlap a y tick label (placer rule, margin mode).
# Labels are taken in spec row order: each takes its first candidate that passes at its wanted text position (column
# x, anchor y); the columns are then stacked (_stack_z) and every leader is re-judged at its stacked position; a label
# that fails there takes, in candidate order, the first candidate whose stacked layout gives it no failure and adds no
# failure to another label (at most PLACER_PASSES rounds). A label with no passing candidate is UNPLACEABLE: drawn at
# its first candidate, recorded with its candidate table on the axes (ax._sc_placer), and K4 fails it with reason
# "unplaceable". No silent fall-back.

LEADER_OUTLINE_STEP = 0.5   # mm: sample step along a leader's last quarter for the outline rule
ANCHOR_STEP = 2.0           # mm: placer anchor candidates along each ink edge, at most this far apart (edge ends included)
PLACER_PASSES = 3


LEADER_SEP_MIN = 4.0   # mm, DECLARED (Designer P1Rf re-check FIX D4): least distance between two plan leaders, anchor ends included


def seg_distance(a0, a1, b0, b1):
    """Least distance between segments a0-a1 and b0-b1 (0 when they cross)."""
    if _segs_cross(a0, a1, b0, b1):
        return 0.0
    return min(_pt_seg(a0, b0, b1), _pt_seg(a1, b0, b1), _pt_seg(b0, a0, a1), _pt_seg(b1, a0, a1))


def leader_outlines(ctx, pose):
    """What the K4 outline rule reads at pose: cover_table's true outlines {id: (outline, box)} and z_max per row (every
    row with a stack record, labelled reference rows included)."""
    if ctx is None or ctx.stack is None or ctx.view != "plan_xy":
        return {}, {}
    outl = cover_table(ctx, pose)[2]
    zmax = {r["id"]: _feat(ctx, pose, r["id"]).get("z_max") for r in ctx.spec.get("features", [])}
    return outl, zmax


def leader_outline_issue(outl, fid, p0, p1, zmax=None):
    """1.3 P1R K4 rule (Design Notes 30): [(row id, mm)] of the true plan outlines of rows nearer the viewer than row fid
    that the last LEADER_END of its leader (text p0, anchor p1) runs inside, with the length inside (samples at most
    LEADER_OUTLINE_STEP apart, the anchor end excluded); empty when none. Premises: (1) the anchor lies on the row's ink
    (K4 (a)); (2) an outline counts when its row's z_max is higher than fid's z_max by more than TOL_Z (seen from +Z
    the end of the leader then runs over a nearer part, as the descent-stop leader runs over tie b; a lower part, the
    plate, the base frame, a ring under a gear, lies behind the labelled part and every leader crosses it); a row with
    no z_max (a zone) counts every outline; (3) 1.3 P1Rf (Designer FIX D1): an outline that encloses the anchor (outline_
    encloses: its outer boundary with holes filled contains the anchor within TOL_Z; containing implies enclosing) is
    exempt, since no straight leader from outside reaches that anchor without crossing it. 1.3 P1Rf2 (TP1.3-8): the
    exemption is strict (outline_encloses_deep: the anchor and every point within TOL_Z of it inside). A row with visible ink anchors
    on visible ink (rule (e1), anchor_visibility_issue), so for such a row a containing outline cannot occur at the anchor;
    a wholly hidden row (e2) ends inside its cover, and its label names the cover (clause (g), cover_name_issue).
    outl: cover_table's {id: (outline, box)}; zmax: {id: z_max} (None: every outline counts)."""
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    Lq = L * LEADER_END
    n = max(int(ANCHOR_SAMPLES * LEADER_END), int(math.ceil(Lq / LEADER_OUTLINE_STEP)))
    ts = [1 - LEADER_END + LEADER_END * k / n for k in range(n)]
    pts = [(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t) for t in ts]
    sx0, sx1 = min(p[0] for p in pts), max(p[0] for p in pts)
    sy0, sy1 = min(p[1] for p in pts), max(p[1] for p in pts)
    zf = (zmax or {}).get(fid)
    out = []
    for oid, (O, (x0, x1, y0, y1)) in sorted(outl.items()):
        if oid == fid or oid.startswith(fid + ":") or x0 > sx1 or x1 < sx0 or y0 > sy1 or y1 < sy0:
            continue
        zo = (zmax or {}).get(oid)
        if zf is not None and (zo is None or zo <= zf + TOL_Z):
            continue
        if outline_encloses_deep(O, p1):
            continue
        if O[0] == "annulus":
            k = sum(1 for q in pts if outline_contains(O, q))
        else:
            rings = [ccw(q) for q in O[1] if len(q) >= 3]
            k = sum(1 for q in pts if any(_inside_c(q, C) for C in rings))
        if k:
            out.append((oid, Lq * k / n))
    return out


def outline_encloses(O, p):
    """1.3 P1Rf (Designer FIX D1): p lies inside the outer boundary of plan outline O with its holes filled, within TOL_Z.
    Annulus (a, b): r <= b (the bore is a hole, filled). Polys: p inside or within TOL_Z of a convex piece (a piece has
    no hole; premise: no counted row's pieces ring round a hole, true for every S2 row)."""
    if O[0] == "annulus":
        return math.hypot(*p) <= O[1][1] + TOL_Z
    return outline_outside(O, p) <= TOL_Z


ENCLOSE_RING = 16   # points on the TOL_Z circle about an anchor tested by outline_encloses_deep


def outline_encloses_deep(O, p):
    """1.3 P1Rf2 (Topologist TP1.3-8, orchestrator ruling): the rule (e) exemption. The anchor and every point within
    TOL_Z of it lie inside the outer boundary of O with holes filled: annulus (a, b) r <= b - TOL_Z; polys: the anchor
    and ENCLOSE_RING points on the circle of radius TOL_Z about it each inside a convex piece. outline_encloses (+TOL_Z,
    inclusive) stays the test for naming the cover (clause (g))."""
    if O[0] == "annulus":
        return math.hypot(*p) <= O[1][1] - TOL_Z
    ring = [(p[0] + TOL_Z * math.cos(2 * math.pi * k / ENCLOSE_RING), p[1] + TOL_Z * math.sin(2 * math.pi * k / ENCLOSE_RING))
            for k in range(ENCLOSE_RING)]
    return all(any(len(q) >= 3 and _inside(x, q) for q in O[1]) for x in [p] + ring)


def counted_outlines(outl, zmax, fid):
    """Rows whose true outlines rule (e) counts for row fid: z_max higher than fid's by more than TOL_Z (fid without
    z_max: every other row)."""
    zf = (zmax or {}).get(fid)
    out = {}
    for oid, v in outl.items():
        if oid == fid or oid.startswith(fid + ":"):
            continue
        zo = (zmax or {}).get(oid)
        if zf is None or (zo is not None and zo > zf + TOL_Z):
            out[oid] = v
    return out


def row_visibility(ctx, ax, pose):
    """{row id: (wholly hidden, [solid artists with their covers])} for every measurable row with an area artist, from the
    renderer split as K8 cover certifies it (plan_cover_states on drawn samples). A row is wholly hidden when every area
    artist of it reads 'hidden'. Rows absent from the map (lines, zones, reference rows) have visible ink. The ink of a
    plan_style stand_in row (drawn in its own convention line, out of the renderer) counts as visible ink."""
    cc = cover_context(ctx, ax, pose)
    states = plan_cover_states(ctx, ax, pose)
    stand_in = {r["id"] for r in ctx.spec.get("features", []) if r.get("plan_style") in PHANTOM_STYLES}
    out = {}
    for a, (fid, st, by, op) in states.items():
        hid, sol = out.get(fid, (True, []))
        if st != "hidden":
            hid = False
        if is_solid(a) or fid in stand_in:   # a stand-in's convention line is its visible ink (K8 cover exempts it)
            sol = sol + [(a, [q for q in artist_polys(a) if len(q) >= 3], artist_covers(cc, a, fid))]
        out[fid] = (hid, sol)
    return out


def anchor_visibility_issue(vis, fid, p):
    """Rule (e1) (Designer FIX D1): a row with visible ink anchors on visible ink: p within TOL_Z of the ink of a solid
    artist of the row, inside its drawn region, under no cover of that artist. None when the rule holds or the row is
    wholly hidden or has no area artist."""
    if fid not in vis or vis[fid][0]:
        return None
    for a, polys, covers in vis[fid][1]:
        if ink_distance(p, [(q, True) for q in polys]) > TOL_Z:
            continue
        reg = drawn_region(a)
        if reg is not None and not reg.contains(p):
            continue
        if cover_hits([p], covers)[0][0] is None:
            return None
    return f"label anchor ({p[0]:.2f}, {p[1]:.2f}) on hidden ink of a row with visible ink (e1)"


def cover_name_issue(ctx, vis, outl, zmax, fid, p, text):
    """Clause (g) (Designer FIX D1): the drawn label of a wholly hidden row contains 'under ' followed by the spec name of
    a counted row whose true outline contains or encloses the anchor. None when it holds or the row is not wholly
    hidden."""
    if fid not in vis or not vis[fid][0]:
        return None
    names = {r["id"]: r.get("name", r["id"]) for r in ctx.spec.get("features", [])}
    cov = sorted(oid for oid, (O, box) in counted_outlines(outl, zmax, fid).items() if outline_encloses(O, p))
    if any(f"under {names[o]}" in text for o in cov):
        return None
    return (f"label of a wholly hidden row lacks 'under <cover>' (g); covers at the anchor: "
            f"{', '.join(names[o] for o in cov) or 'none'}")


def _inside_c(p, C):
    """_inside on a ring already in counter-clockwise order (ccw(P))."""
    n = len(C)
    return all((C[(i + 1) % n][0] - C[i][0]) * (p[1] - C[i][1]) - (C[(i + 1) % n][1] - C[i][1]) * (p[0] - C[i][0]) >= -1e-12
               for i in range(n))


class _AreaInfo:
    """An area artist with its rings in ccw order and bounding box, for fast as-drawn containment (in_drawn semantics)."""

    def __init__(self, a, polys):
        self.a, self.gid = a, a.get_gid()
        self.rings = [ccw(q) for q in polys if len(q) >= 3]
        self.box = bbox(self.rings) if self.rings else (1, 0, 1, 0)

    def contains(self, p):
        x0, x1, y0, y1 = self.box
        if not (x0 - 1e-9 <= p[0] <= x1 + 1e-9 and y0 - 1e-9 <= p[1] <= y1 + 1e-9):
            return False
        if sum(1 for C in self.rings if _inside_c(p, C)) % 2 != 1:
            return False
        reg = drawn_region(self.a)
        return reg is None or reg.contains(p)


class _LeaderCtx:
    """What the leader rules read from a figure, cached for the placer: draw order, area artists with their rings, hatch,
    ink per row, true outlines at the pose, and the draw rank a label annotation gets. Same rules as leader_issues."""

    def __init__(self, ax, outl, zmax=None, vis=None):
        self.ax, self.outl, self.zmax, self.vis = ax, outl, zmax, vis or {}
        self.rank = _rank(ax)
        self.polys = {id(a): [q for q in artist_polys(a)] for a in artists(ax)}
        self.areas = [_AreaInfo(a, self.polys[id(a)]) for a in artists(ax) if a.get_gid() and is_area(a)]
        self.hatch = [h for h in self.areas if h.a.get_hatch()]
        self.lz = (LEADER_ZORDER, len(ax.get_children()))
        self.by_gid = tagged(ax)

        self._segs = {}

    def _arts(self, fid):
        return self.by_gid.get(fid) or ([] if ":" in fid else self.by_gid.get(fid + ":" + BODY_SUB, []))   # R-RB: a sphere row's ink is its balls

    def ink(self, fid):
        return [(q, isinstance(a, Patch)) for a in self._arts(fid) for q in self.polys[id(a)]]

    def _art_dist(self, a, p):
        """ink_distance from p to one artist's ink (0 inside a closed piece), vectorised over its edges."""
        k = id(a)
        if k not in self._segs:
            closed = isinstance(a, Patch)
            segs, rings = [], []
            for q in self.polys[k]:
                if closed and len(q) >= 3:
                    rings.append(ccw(q))
                es = _edges(q) if closed else ([(q[i], q[i + 1]) for i in range(len(q) - 1)] or [(q[0], q[0])])
                segs += [(e0[0], e0[1], e1[0], e1[1]) for e0, e1 in es]
            self._segs[k] = (rings, np.asarray(segs, dtype=float).reshape(-1, 4))
        rings, S = self._segs[k]
        if any(_inside_c(p, C) for C in rings):
            return 0.0
        if not len(S):
            return float("inf")
        dx, dy = S[:, 2] - S[:, 0], S[:, 3] - S[:, 1]
        L2 = dx * dx + dy * dy
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(L2 > 1e-24, np.clip(((p[0] - S[:, 0]) * dx + (p[1] - S[:, 1]) * dy) / L2, 0, 1), 0.0)
        return float(np.min(np.hypot(p[0] - (S[:, 0] + t * dx), p[1] - (S[:, 1] + t * dy))))

    def ink_dist(self, fid, p):
        return min((self._art_dist(a, p) for a in self._arts(fid)), default=float("inf"))

    def covering(self, fid, p):
        """covering_areas on the cached rings."""
        mine = [a for a in self._arts(fid) if self._art_dist(a, p) <= TOL_Z]
        top = max((self.rank[id(a)] for a in mine), default=(-1e9, -1))
        return sorted({h.gid for h in self.areas if not _own_gid(h.gid, fid)
                       and self.rank[id(h.a)] > top and h.contains(p)})

    def hatch_end(self, fid, p0, p1):
        """leader_hatch on the cached rings."""
        k0 = int(ANCHOR_SAMPLES * (1 - LEADER_END))
        ks = list(range(k0, ANCHOR_SAMPLES))
        hit, gids = 0, set()
        hs = [h for h in self.hatch if not _own_gid(h.gid, fid)]
        for k in ks:
            q = (p0[0] + (p1[0] - p0[0]) * k / ANCHOR_SAMPLES, p0[1] + (p1[1] - p0[1]) * k / ANCHOR_SAMPLES)
            inq = {h.gid for h in hs if h.contains(q)}
            if inq:
                hit += 1
                gids |= inq
        return gids if hit > LEADER_HATCH_MAX * len(ks) else set()

    def fail(self, fid, txy, anc):
        """First failing single-leader rule as (rule, detail), or None."""
        d = self.ink_dist(fid, anc)
        if d > TOL_Z:
            return ("off ink", f"{d:.2f}")
        cov = self.covering(fid, anc)
        if cov:
            return ("anchor under area", ", ".join(cov))
        if anchor_visibility_issue(self.vis, fid, anc):
            return ("anchor on hidden ink (e1)", "row has visible ink")
        over = set()
        for h in self.areas:
            if self.rank[id(h.a)] <= self.lz:
                continue
            for k in range(1, ANCHOR_SAMPLES):
                q = (txy[0] + (anc[0] - txy[0]) * k / ANCHOR_SAMPLES, txy[1] + (anc[1] - txy[1]) * k / ANCHOR_SAMPLES)
                if h.contains(q):
                    over.add(h.gid)
                    break
        if over:
            return ("area above leader", ", ".join(sorted(over)))
        hx = self.hatch_end(fid, txy, anc)
        if hx:
            return ("end in hatch", ", ".join(sorted(hx)))
        lo = leader_outline_issue(self.outl, fid, txy, anc, self.zmax)
        if lo:
            return ("end inside outline", ", ".join(f"{o} {mm:.1f} mm" for o, mm in lo))
        return None


def _column_default(ink, column):
    pts = [p for poly, _ in ink for p in poly]
    xm = max(p[0] for p in pts) if column == "right" else min(p[0] for p in pts)
    ym = (min(p[1] for p in pts) + max(p[1] for p in pts)) / 2
    if ink_distance((xm, ym), ink) <= TOL_Z:
        return (xm, ym)
    cand = [p for p in pts if abs(p[0] - xm) <= TOL_Z]
    return min(cand, key=lambda p: abs(p[1] - ym))


def frac_anchor(ink, frac, column, zr=None):
    """1.3 (h) r5, r6: the point of a row's ink at height y0 + frac (y1 - y0) farthest toward the label column (the
    column-side crossing of the ink at that height: a block face, an arrow shaft), or None."""
    pts = [p for poly, _ in ink for p in poly]
    y0, y1 = zr if zr else (min(p[1] for p in pts), max(p[1] for p in pts))   # r6: the row's stack z range when given
    y = y0 + float(frac) * (y1 - y0)
    xs = []
    for poly, closed in ink:
        segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
        for a, b in segs:
            if min(a[1], b[1]) - 1e-9 <= y <= max(a[1], b[1]) + 1e-9:
                if abs(b[1] - a[1]) < 1e-12:
                    xs += [a[0], b[0]]
                else:
                    xs.append(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]))
    if not xs:
        return None
    q = (max(xs) if column == "right" else min(xs), y)
    return q if ink_distance(q, ink) <= TOL_Z else None


def anchor_candidates(lc, row, column, zr=None):
    """[(source, anchor)] for one row in one column, in placer order (see the block comment)."""
    ink = lc.ink(row["id"])
    if not ink:
        return []
    out = []
    if row.get("label_anchor") == "centroid":   # 1.5 (d) P6c (Designer P6j-des 1.10): inside the row's own outline at its
        cl = [poly for poly, closed in ink if closed and len(poly) >= 3]   # footprint centroid; K4 (p) judges the end (NP_OTHER_MM)
        if cl:
            P_ = max(cl, key=lambda q: abs(poly_area(q)))
            q = centroid([P_])
            if q is not None and ink_distance(q, ink) <= TOL_Z:
                out.append(("centroid", q))
    if row.get("label_theta") is not None:
        hit = _ray_hit(ink, float(row["label_theta"]))
        if hit is not None:
            out.append(("label_theta", hit))
    if row.get("label_anchor_frac") is not None:   # 1.3 (h) r5 (Designer DR4-1): on the column-side face at a height fraction
        q = frac_anchor(ink, row["label_anchor_frac"], column, zr)
        if q is not None:
            out.append(("label_anchor_frac", q))
    first = _column_default(ink, column)
    out.append(("default", first))
    samples = []
    for poly, closed in ink:
        segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
        for a, b in segs:
            m = max(1, int(math.ceil(math.hypot(b[0] - a[0], b[1] - a[1]) / ANCHOR_STEP)))
            samples += [(a[0] + (b[0] - a[0]) * k / m, a[1] + (b[1] - a[1]) * k / m) for k in range(m + 1)]
    if column == "right":
        samples.sort(key=lambda q: (q[0] < first[0] - TOL_Z, math.hypot(q[0] - first[0], q[1] - first[1])))
    else:
        x_min = min(q[0] for q in samples)
        samples.sort(key=lambda q: (q[0] > x_min + TOL_Z, math.hypot(q[0] - x_min, q[1] - first[1])))
    out += [("ink", q) for q in samples]
    seen, uniq = set(), []
    for src, q in out:
        k = (round(q[0], 6), round(q[1], 6))
        if k not in seen:
            seen.add(k)
            uniq.append((src, (float(q[0]), float(q[1]))))
    return uniq


LEADER_ANGLES = (8.0, -8.0, 15.0, -15.0, 25.0, -25.0)   # deg: 1.4 (h) r2 (Design Notes 35 R1) angled leader candidates


def cand_angle(src):
    """Leader angle (deg, text above the anchor positive) of a placer candidate source 'src@deg'; 0 when horizontal."""
    return float(str(src).split("@", 1)[1]) if src and "@" in str(src) else 0.0


def cand_source(src):
    """The anchor source of a placer candidate without its angle suffix (the K4 anchor record reads it)."""
    return str(src).split("@", 1)[0] if src else src


def angled_candidates(ink, cands, D, extra=()):
    """1.4 (h) r2 (Design Notes 35 R1, placer rule; the check judges every leader by rule (l)): the candidate list with
    angled variants. Every candidate keeps its horizontal form first; then each anchor is offered with the text moved so
    the leader runs at each of LEADER_ANGLES (src suffixed '@deg'). An anchor of a default or ink source on a vertical
    face (within COLLINEAR_DEG) shorter than 2 D (a part thinner than twice the clearance) is moved to that face's
    mid-height and offered angled only (Design Notes 35: 'the leader lands angled at the part mid-height'). Anchors from
    label_anchor_frac and label_theta are kept where the spec puts them (K4 anchor record)."""
    edges = []
    for poly, closed in ink:
        segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
        edges += [(a, b) for a, b in segs if math.hypot(b[0] - a[0], b[1] - a[1]) > 1e-9]
    base, angled, seen = [], [], set()
    for col, src, anc in cands:
        mid = None
        if src not in ("label_anchor_frac", "label_theta"):
            # 1.5 step 0 R1 b2 (iv): an edge whose box lies more than 1e-6 from the anchor is farther than 1e-6 from it
            thin = [(math.hypot(b[0] - a[0], b[1] - a[1]), a, b) for a, b in edges
                    if min(a[0], b[0]) - 1e-6 <= anc[0] <= max(a[0], b[0]) + 1e-6 and min(a[1], b[1]) - 1e-6 <= anc[1] <= max(a[1], b[1]) + 1e-6
                    and _pt_seg(anc, a, b) <= 1e-6 and abs(b[0] - a[0]) <= math.tan(math.radians(COLLINEAR_DEG)) * abs(b[1] - a[1])
                    and math.hypot(b[0] - a[0], b[1] - a[1]) < 2 * D]
            if thin:
                _, a, b = min(thin)
                mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        if mid is not None:
            key = (col, round(mid[0], 6), round(mid[1], 6))
            if key not in seen:
                seen.add(key)
                angled += [(col, f"{src}@{g:g}", mid) for g in LEADER_ANGLES]
            continue
        base.append((col, src, anc))
        if src in ("label_anchor_frac", "label_theta"):   # the spec's anchor: its angled forms before any other anchor
            base += [(col, f"{src}@{g:g}", anc) for g in LEADER_ANGLES]
        else:
            angled += [(col, f"{src}@{g:g}", anc) for g in LEADER_ANGLES]
    # 2.R redraw: a row's label_angles (deg) are offered after every other candidate, so a row without a passing
    # LEADER_ANGLES candidate takes them and no other placement moves (S1 drill_head at load and park)
    more = [(col, f"{src}@{g:g}", anc) for col, src, anc in cands if "@" not in src for g in extra]
    return base + angled + more



NP_PLACER = True   # 1.5 (d) P6b (P6i-swe 1.1 to 1.8): both placers judge K4 (n1) to (p) per candidate (PLC-B: False)
ANCHOR_IN_VIEW = True   # plan placer: candidates with the anchor inside the Axes limits first (only when one exists)
NP_PLAN = True   # plan_xy placer judge: on with the judge budget (P6j-swe 2.1; P6b: off, S2 K4 39 with the full search in 1462 s)
BUDGET_FREE = True   # P9i-swe 3 D: a budget label the white-space search placed keeps budget: True and adds free: True (False: r2)
NP_BUDGET = 64   # 1.5 (d) P6c (P6j-swe 2.1): judge calls per label before the judge-off choice, in NP_BUDGET_VIEWS
NP_BUDGET_VIEWS = ("plan_xy", "side_xz")   # BUDGET-B2 adds "section_yz"


def np_budget(row):
    """1.5 (d) P6d (Designer P6k-des 1, S1 stabilizer_ring): a row's judge budget, spec `label_budget` or NP_BUDGET."""
    b = (row or {}).get("label_budget")
    return NP_BUDGET if b is None else int(b)
BUDGET_FALLBACK = True   # BUDGET-B1 plants False: a label over budget is left unplaceable at cands[0]
N1F_FLIP = False   # N1F-B plants True (pre-filter sign flipped); None turns the pre-filter off (N1F-Z compares)


def n1_prefilter(txy, anc, tu):
    """1.5 (d) P6b (P6i-swe 1.3): the (n1) pre-filter in NP_N1_VIEWS: a leg from a text right of u = +tu to an anchor left of
    u = -tu (or the mirror) crosses u = 0 (the judge's (n1) test on a straight leg; tu = NP_CROSS_MM in data mm).
    N1F_FLIP (N1F-B) flips the anchor sign."""
    sg = -1 if N1F_FLIP else 1
    return (txy[0] > tu and sg * anc[0] < -tu) or (txy[0] < -tu and sg * anc[0] > tu)


DET_B = False   # DET-B plants True: candidate order tie-broken by hash(str), not candidate index
SCORE_B = False   # SCORE-B plants True: an unplaceable label falls back to cands[0] (the least-score record kept)
# P9i-swe 2 (flags deleted at 1.5 (h) P9d, SWE r2 re-check NOTE 1): the least-score scan skips a candidate the first-firing
# judge failed once a score <= 1 is held, and a scored candidate's clause count stops at the held least score (exact argmin)


def placer_fingerprint(fig):
    """1.5 (d) P6b (P6i-swe 1.7 (a), PREM): the gid area artists of every Axes of the figure, (Axes id, gid, type, vertex
    count) sorted; the placer premise is that it equals at the first placer call and at savefig."""
    rf = real_figure(fig)
    out = []
    for ax in rf.axes:
        for a in artists(ax):
            if a.get_gid() and is_area(a):
                out.append((str(getattr(ax, "sketch_axes", "")), a.get_gid(), type(a).__name__, sum(len(q) for q in artist_polys(a))))
    return sorted(out)


def placer_premise_issues(fig):
    """PREM: the fingerprint taken at the figure's first placer call (fig._sc_prem) equals the one now."""
    rf = real_figure(fig)
    was = getattr(rf, "_sc_prem", None)
    if was is None:
        return []
    now = placer_fingerprint(rf)
    if now == was:
        return []
    add = sorted(set(now) - set(was))
    gone = sorted(set(was) - set(now))
    return [f"gid area artists changed after the first placer call: added {[g for _, g, _, _ in add]}, gone {[g for _, g, _, _ in gone]} (P6i-swe 1.7 a premise)"]


def np_leg(ax, renderer, wh, txy, anc, ha, relpos):
    """Predicted drawn leader (display, 2 x 2) of a margin label at text position txy (data, va center) with text size wh
    (px), anchor anc: from the relpos point of the text box, clipped where it leaves the box padded by 2 pt per side
    (matplotlib Annotation patchA without a bbox patch), to the anchor (shrinkA = shrinkB = 0)."""
    X, Y = ax.transData.transform([txy])[0]
    w, h = wh
    x0 = X if ha == "left" else (X - w if ha == "right" else X - w / 2)
    y0 = Y - h / 2
    bx, by = x0 + w * relpos[0], y0 + h * relpos[1]
    ex, ey = ax.transData.transform([anc])[0]
    pad = renderer.points_to_pixels(4) / 2
    lo, hi = (x0 - pad, y0 - pad), (x0 + w + pad, y0 + h + pad)
    dx, dy = ex - bx, ey - by
    t = 1.0
    for d, b, l_, h_ in ((dx, bx, lo[0], hi[0]), (dy, by, lo[1], hi[1])):
        if d > 1e-12:
            t = min(t, (h_ - b) / d)
        elif d < -1e-12:
            t = min(t, (l_ - b) / d)
    t = max(0.0, min(1.0, t))
    return np.asarray([(bx + t * dx, by + t * dy), (ex, ey)])

@_scoped_label_rules(lambda *a, **k: getattr(a[1] if len(a) > 1 else k.get("ctx"), "spec", None))   # P9r3b (Design Note 40 R1)
def place_plan_labels(ax, ctx, pose, margin=True, stack_pose=None, notes=(), edge_leaders=False, collinear=False):
    """The plan leader placer (1.3 P1R R3; rules in the block comment above). margin=True: labels in a right column
    (x = right axes limit + one text line, left-aligned) and a left column (left limit - one line, right-aligned),
    stacked in anchor-y order with LABEL_GAP_LINES between boxes, as place_labels(margin=True), no left-column text box
    over a y tick label; notes without an anchor
    go under the right column below the axes. margin=False (fixtures): text 60 right (left column: 60 left) and 20 above
    the anchor. Call after render_plan and finish_axes. Returns the placer record (also ax._sc_placer).
    edge_leaders (1.3 (h) r2, Designer M1 S3 r1 F2): the drawn leader leaves the text at the middle of its edge facing the
    anchor column (relpos (0, 0.5) right column, (1, 0.5) left column), so the drawn leader is the placer's leg from the
    text position to the anchor; without it matplotlib starts the leader at the text centre and a long label's leader
    leaves through its bottom edge into the label below (S3 r1 hold_callout through span_lt). S2 r9 keeps the default
    (K4 (i) passes on its pixels)."""
    # P9b: R1, R2 read from this spec (P9r3b: set by the label_rules scope of the decorator)
    spec, P = ctx.spec, ctx.P
    outl, zmx = leader_outlines(ctx, pose)
    vis = row_visibility(ctx, ax, pose) if ctx.view == "plan_xy" and ctx.stack is not None else {}
    lc = _LeaderCtx(ax, outl, zmx, vis)
    own_ = {}
    own = lambda f: own_.setdefault(f, leader_own_row(f, spec, ax))  # noqa: E731  1.5 (d) P6c (P6j-swe 4.2): a callout's leader names leaders_to[0]
    stub_at = getattr(ax, "_sc_stub_at", None) or {}   # 1.5 (d) P6c (Designer P6j-des 1.3): {callout: {target: (u, z)}} from the script
    rows = [r for r in spec.get("features", []) if r.get("label") and label_applies(r, pose) and lc.ink(own(r["id"]))]   # P9b R2
    rows += [r for r in sub_label_rows(spec) if label_applies(r, pose) and lc.ink(r["id"])]   # 1.4 P6 (Designer P3a FIX 1)
    order = [r["id"] for r in rows]
    byid = {r["id"]: r for r in rows}
    texts = {r["id"]: label_text(r, P, (stack_pose or {}).get(r["id"]), ctx.spec) for r in rows}
    cands = {}
    for r in rows:
        cols = ["left", "right"] if r.get("label_side") == "left" else ["right", "left"]
        f_ = (stack_pose or {}).get(r["id"]) or {}
        zr_ = (f_["z_min"], f_["z_max"]) if f_.get("z_min") is not None and f_.get("z_max") is not None and f_["z_max"] > f_["z_min"] else None
        r_own = r if own(r["id"]) == r["id"] else {**r, "id": own(r["id"])}
        st_ = (stub_at.get(r["id"]) or {}).get(own(r["id"]))
        st_ = [("stub_at", (float(st_[0]), float(st_[1])))] if st_ is not None else []
        cands[r["id"]] = [(col, src, anc) for col in cols for src, anc in st_ + anchor_candidates(lc, r_own, col, zr_)]
        if r.get("on") in ("+u", "-u"):   # 1.4 P6: a sub-artist label ends on the side its label.on names
            sg = 1 if r["on"] == "+u" else -1
            cands[r["id"]] = [c for c in cands[r["id"]] if c[2][0] * sg > TOL_Z]
    fixed = {}   # 1.5 (h) r2: label_at, the text at a spec point inside the Axes (Designer-signed white space)
    lat_ids = []
    if LABEL_AT:
        for r in rows:
            la = r.get("label_at")
            if not la:
                continue
            f_ = (stack_pose or {}).get(r["id"]) or {}
            if "z" in la:
                zt = float(la["z"])
            else:
                zt = float(f_.get(la.get("ref", "z_min")) or 0.0) + float(la["dz"])
            fixed[r["id"]] = (float(la["x"]), zt)
            lat_ids.append(r["id"])
            cands[r["id"]] = [("right" if fixed[r["id"]][0] >= anc[0] else "left", src, anc) for _c, src, anc in cands[r["id"]]]
            seen_ = set()
            cands[r["id"]] = [c for c in cands[r["id"]] if not (c[1:] in seen_ or seen_.add(c[1:]))]
    ax.apply_aspect()
    if margin and ANCHOR_IN_VIEW:   # 1.5 (d) P6b (Designer P6i-des 3.3): an anchor outside the Axes limits ends in white space
        (vx0, vx1), (vy0, vy1) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
        for f_ in list(cands):
            inv_ = [c for c in cands[f_] if vx0 - TOL_Z <= c[2][0] <= vx1 + TOL_Z and vy0 - TOL_Z <= c[2][1] <= vy1 + TOL_Z]
            cands[f_] = inv_ or cands[f_]
    if collinear:   # 1.4 (h) r2 (Design Notes 35 R1): angled leaders and the thin-face mid-height landing
        D_ = collinear_scale(ax)[0]
        if D_ is not None:
            for r in rows:
                cands[r["id"]] = angled_candidates(ink_pieces(ax, own(r["id"])), cands[r["id"]], D_, *((tuple(r["label_angles"]),) if r.get("label_angles") else ()))
    (_, y0), (_, y1) = ax.transData.transform([(0, 0), (0, 1)])
    line = LABEL_FONTSIZE * ax.figure.dpi / 72 * LABEL_LINESPACING / abs(y1 - y0)
    gap = line * LABEL_GAP_LINES
    zlo, zhi = ax.get_ylim()
    x_col, x_left = ax.get_xlim()[1] + line, ax.get_xlim()[0] - line
    ticks = []   # y bands of the y tick labels: left-column text must not overlap one
    if margin:
        rnd = ax.figure.canvas.get_renderer()
        for tl in ax.get_yticklabels():
            if tl.get_visible() and tl.get_text():
                e = tl.get_window_extent(rnd)
                ya, yb = (float(v[1]) for v in ax.transData.inverted().transform([(e.x0, e.y0), (e.x1, e.y1)]))
                if zlo <= (ya + yb) / 2 <= zhi:
                    ticks.append((min(ya, yb), max(ya, yb)))
    ylab, wd_ = None, {}   # 1.5 (h) r2 (K4 i2 on S2 r13): the y axis label box (data) a left-column text must clear
    if margin and TICK_YLABEL and ax.yaxis.label.get_visible() and ax.yaxis.label.get_text():
        rnd = ax.figure.canvas.get_renderer()
        e = ax.yaxis.label.get_window_extent(rnd)
        (xa, ya), (xb, yb) = ax.transData.inverted().transform([(e.x0, e.y0), (e.x1, e.y1)])
        ylab = (min(xa, xb), max(xa, xb), min(ya, yb), max(ya, yb))
        inv_ = ax.transData.inverted()
        for f_ in order:
            tt = ax.text(0, 0, texts[f_], fontsize=LABEL_FONTSIZE, va="center")
            ew = tt.get_window_extent(rnd)
            tt.remove()
            wd_[f_] = abs(inv_.transform([(ew.x1, 0)])[0][0] - inv_.transform([(ew.x0, 0)])[0][0])
    hgt = {f: line * (texts[f].count("\n") + 1) for f in order}

    def wanted(f, c):
        col, src, anc = c
        if f in fixed:
            return fixed[f]
        if not margin:
            return (anc[0] + (60 if col == "right" else -60), anc[1] + 20)
        h = hgt[f]
        xx = x_col if col == "right" else x_left
        z = anc[1] + math.tan(math.radians(cand_angle(src))) * abs(xx - anc[0])   # 1.4 (h) r2: angled candidate
        return (xx, min(max(z, zlo + h / 2), zhi - h / 2))

    def layout(choice):
        pos = {}
        if not margin:
            return {f: wanted(f, c) for f, c in choice.items() if c}
        pos.update({f: fixed[f] for f in fixed if choice.get(f)})
        for col, xx in (("right", x_col), ("left", x_left)):
            items = sorted([f for f in order if choice.get(f) and choice[f][0] == col and f not in fixed], key=lambda f: -wanted(f, choice[f])[1])
            zs = _stack_z([wanted(f, choice[f])[1] for f in items], [hgt[f] for f in items], zlo, zhi, gap)
            pos.update({f: (xx, z) for f, z in zip(items, zs)})
        return pos

    memo = {}
    # 1.4 P6 (S4 r1), option collinear: a candidate also passes K4 rule (l) against the figure's reference lines,
    # gridlines, part edges and drawn lines (collinear_lines; D and R from collinear_scale; the leader family is judged by
    # the check), so the placer takes the first anchor whose leader does not merge with a line. Off by default: S2 and S3
    # place as accepted, their rule (l) firings held by spec anchors (Designer P0D section 4).
    col_every = collinear_lines(ctx, ax, None) if collinear else None
    col_D, col_R, _prem = collinear_scale(ax) if collinear else (None, None, None)
    # 1.5 step 0 R1 b2 (P0S-a section 3 (b) b2 (i), (ii)): per line its bounding box and direction, computed once; the row
    # filter of collinear_lines cached per row. A line whose box lies farther than D from the leader's box is farther than
    # D from the leader (seg_distance > D), so the skip is the one the full test makes; the direction is the same
    # expression _angle_off evaluates. Placements unchanged.
    col_geo = {}
    col_rows = {}

    def col_lines(f):
        if f not in col_rows:
            ls = collinear_lines(ctx, ax, own(f), every=col_every)
            out_ = []
            for ln in ls:
                (a_, b_) = ln[2]
                k_ = id(ln)
                if k_ not in col_geo:
                    col_geo[k_] = (min(a_[0], b_[0]), max(a_[0], b_[0]), min(a_[1], b_[1]), max(a_[1], b_[1]),
                                   math.degrees(math.atan2(b_[1] - a_[1], b_[0] - a_[0])))
                out_.append((ln, col_geo[k_]))
            col_rows[f] = out_
        return col_rows[f]

    def col_fail(f, txy, anc):
        """K4 rule (l) on one leader at this text position (the test of collinear_issues, without the leader family)."""
        (x0_, x1_), (y0_, y1_) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
        seg = _clip_box((float(txy[0]), float(txy[1])), (float(anc[0]), float(anc[1])), x0_, x1_, y0_, y1_)
        if seg is None or math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]) <= col_R:
            return None
        p0, p1 = seg
        bx0, bx1 = min(p0[0], p1[0]) - col_D, max(p0[0], p1[0]) + col_D
        by0, by1 = min(p0[1], p1[1]) - col_D, max(p0[1], p1[1]) + col_D
        la = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
        for (fam, nm, (a_, b_), reg), (lx0, lx1, ly0, ly1, lb) in col_lines(f):
            if lx0 > bx1 or lx1 < bx0 or ly0 > by1 or ly1 < by0:
                continue   # box gap > D on an axis: seg_distance > D
            if abs((la - lb + 90) % 180 - 90) > COLLINEAR_DEG or seg_distance(p0, p1, a_, b_) > col_D:
                continue
            if _run_near_vis(p0, p1, a_, b_, reg, mm=col_D) > col_R:
                return ("rule (l)", f"{fam} {nm}")
        return None

    npj = None
    if margin and getattr(real_figure(ax.figure), "_sc_prem", None) is None:   # PREM: fingerprint at the first placer call
        real_figure(ax.figure)._sc_prem = placer_fingerprint(ax.figure)
    if DET_B:
        for f_ in cands:
            cands[f_] = sorted(cands[f_], key=lambda c: hash(str(c)))
    if NP_PLACER and margin and LEADER_SHRINK_PT is not None and (NP_PLAN or (getattr(ctx, "view", None) or getattr(ax, "sketch_view", None)) != "plan_xy"):
        npj = _np_axes_judge(ax, getattr(ctx, "view", None) or getattr(ax, "sketch_view", None))
        np_r = ax.figure.canvas.get_renderer()
        np_wh = {}
        for f_ in order:
            tt = ax.text(0, 0, texts[f_], fontsize=LABEL_FONTSIZE, va="center")
            e_ = tt.get_window_extent(np_r)
            np_wh[f_] = (e_.width, e_.height)
            tt.remove()
        np_lg = _grey(__import__("matplotlib").colors.to_rgba("0.35"))
        np_lz = (LEADER_ZORDER, 10 ** 9)
        np_view = getattr(ctx, "view", None) or getattr(ax, "sketch_view", None)
        _kx = ax.transData.transform([(1, 0)])[0][0] - ax.transData.transform([(0, 0)])[0][0]
        np_cross_d = NP_CROSS_MM * ax.figure.dpi / 25.4 / abs(_kx)

    def np_fail(f, txy, anc, first=True, cap=None):
        right = txy[0] >= anc[0]
        ha = "left" if right else "right"
        rel = ((0.0, 0.5) if right else (1.0, 0.5)) if edge_leaders else (0.5, 0.5)
        disp = np_leg(ax, np_r, np_wh[f], txy, anc, ha, rel)
        return npj(pose, own(f), disp, np_lz, np_lg, first=first) if cap is None else npj(pose, own(f), disp, np_lz, np_lg, first=first, cap=cap)

    def n1_pre(f, txy, anc):
        if npj is None or np_view not in NP_N1_VIEWS or N1F_FLIP is None:
            return None
        return ("K4 np", "(n1) pre-filter: the leg crosses u = 0") if n1_prefilter(txy, anc, np_cross_d) else None

    nojudge, judged, budget_stop = set(), {}, set()   # 1.5 (d) P6c (P6j-swe 2.1): labels over the judge budget; judge calls per label
    budget_on = npj is not None and np_view in NP_BUDGET_VIEWS
    bud = {f: np_budget(byid.get(f)) for f in order}   # 1.5 (d) P6d: per-row label_budget

    def fail1(f, txy, anc):
        k = (f, round(txy[0], 9), round(txy[1], 9), anc, f in nojudge)
        if k not in memo:
            r_ = (n1_pre(f, txy, anc) if f not in nojudge else None) or lc.fail(own(f), txy, anc) or (col_fail(f, txy, anc) if collinear and not _prem else None)
            if r_ is None and npj is not None and f not in nojudge:   # 1.5 (d) P6b (P6i-swe 1.4): K4 (n1) to (p) on the predicted leg, after the existing rules
                judged[f] = judged.get(f, 0) + 1
                ms = np_fail(f, txy, anc)
                if ms:
                    r_ = ("K4 np", ms[0].split(": ", 1)[1])
            memo[k] = r_
        return memo[k]

    def tick_clash(f, col, txy):
        if col != "left" or not margin or f in fixed:
            return None
        h = hgt[f]
        hit = [f"{(a + b) / 2:.0f}" for a, b in ticks if a < txy[1] + h / 2 and b > txy[1] - h / 2]
        if not hit and ylab is not None and ylab[2] < txy[1] + h / 2 and ylab[3] > txy[1] - h / 2 and txy[0] - wd_[f] < ylab[1]:
            return ("text over the y axis label", ax.yaxis.label.get_text())
        return ("text over y tick label", ", ".join(hit)) if hit else None

    def issues(choice, pos):
        out = {}
        legs = [(f, pos[f], choice[f][2]) for f in order if choice.get(f)]
        for f, t, anc in legs:
            r = fail1(f, t, anc) or tick_clash(f, choice[f][0], t)
            if r:
                out.setdefault(f, []).append(r)
        for i in range(len(legs)):
            for j in range(i + 1, len(legs)):
                (fa, a0, a1), (fb, b0, b1) = legs[i], legs[j]
                if _segs_cross(a0, a1, b0, b1):
                    out.setdefault(fa, []).append(("crosses leader", fb))
                    out.setdefault(fb, []).append(("crosses leader", fa))
                elif margin and seg_distance(a0, a1, b0, b1) < LEADER_SEP_MIN:   # (h), 1.3 P1Rf2 (Designer FIX D4)
                    out.setdefault(fa, []).append(("leader within 4.0 mm of", fb))
                    out.setdefault(fb, []).append(("leader within 4.0 mm of", fa))
        return out

    choice = {}
    for f in order:
        choice[f] = None
        for c in cands[f]:
            if budget_on and f not in nojudge and judged.get(f, 0) >= bud[f]:
                break
            if not fail1(f, wanted(f, c), c[2]) and not tick_clash(f, c[0], wanted(f, c)):
                choice[f] = c
                break
        if choice[f] is None and budget_on and BUDGET_FALLBACK and judged.get(f, 0) >= bud[f]:   # judge-off choice
            nojudge.add(f)
            choice[f] = next((c for c in cands[f] if not fail1(f, wanted(f, c), c[2]) and not tick_clash(f, c[0], wanted(f, c))), None)
    for _ in range(PLACER_PASSES):
        pos = layout(choice)
        iss = issues(choice, pos)
        bad = [f for f in order if iss.get(f) or choice[f] is None]
        if not bad:
            break
        changed = False
        for f in bad:
            base = {g: set(v) for g, v in iss.items() if g != f}
            for c in cands[f]:
                if budget_on and f not in nojudge and judged.get(f, 0) >= bud[f]:
                    if choice[f] is not None:   # a judged choice kept; a label with none is left to the record (BUDGET-B1)
                        budget_stop.add(f)
                    break   # 1.5 (d) P6c: the judge budget holds in the passes too (the label keeps its choice)
                if c == choice[f] or fail1(f, wanted(f, c), c[2]) or tick_clash(f, c[0], wanted(f, c)):
                    continue
                trial = dict(choice)
                trial[f] = c
                p2 = layout(trial)
                i2 = issues(trial, p2)
                if not i2.get(f) and all(set(v) <= base.get(g, set()) for g, v in i2.items() if g != f):
                    choice, iss, changed = trial, i2, True
                    break
        if not changed:
            break
    free_rec, held_free = {}, set()
    if LABEL_FREE and npj is not None and margin and np_view in LABEL_FREE_VIEWS:
        pos = layout(choice)
        iss = issues(choice, pos)
        bad = [f for f in order if (iss.get(f) or choice[f] is None or f in nojudge) and f not in fixed]
        if bad:
            held = {f for f in bad if f in nojudge}
            nojudge.difference_update(held)   # judged in the white-space search (a label over its budget included)
            free_rec = _free_space(ax, ctx, bad, order, cands, fixed, choice, pos, np_wh, np_r, fail1, issues, layout, own, texts, memo, hgt, line)
            nojudge.update(f for f in held if (free_rec.get(f) or {}).get("text") is None)
            held_free = {f for f in held if (free_rec.get(f) or {}).get("text") is not None} if BUDGET_FREE else set()
    pos = layout(choice)
    iss = issues(choice, pos)
    record = {"pose": pose, "placed": {}, "unplaceable": {}, "judge_calls": dict(judged), "budget_stop": sorted(budget_stop - nojudge)}
    if free_rec:
        record["free_space"] = free_rec
    if lat_ids:
        record["label_at"] = sorted(lat_ids)   # P9b: the rows placed at their label_at point (the LAT lint reads them)
    for f in order:
        if choice[f] is None or iss.get(f):
            table = [{"column": col, "source": src, "anchor": [round(anc[0], 2), round(anc[1], 2)],
                      "fails": " / ".join(fail1(f, wanted(f, (col, src, anc)), anc) or tick_clash(f, col, wanted(f, (col, src, anc)))
                                          or ("passes alone; fails in the stacked layout",))}
                     for col, src, anc in cands[f]]
            record["unplaceable"][f] = {"candidates": len(table), "table": table,
                                        "final": [" / ".join(map(str, x)) for x in iss.get(f, [])]}
            if choice[f] is None:
                if npj is not None and not (budget_on and (f in nojudge or judged.get(f, 0) >= bud[f])):   # least-firing candidate, then candidate order
                    sc_ = []
                    best_ = None
                    for j, c_ in enumerate(cands[f]):
                        w_ = wanted(f, c_)
                        r_ = lc.fail(own(f), w_, c_[2]) or (col_fail(f, w_, c_[2]) if collinear and not _prem else None)
                        if not r_ and best_ is not None and best_ <= 1:   # P9i-swe 2: a candidate the first-firing judge failed scores >= 1 and cannot beat best_ <= 1 at a later index
                            r1_ = fail1(f, w_, c_[2])
                            if r1_ is not None and r1_[0] == "K4 np" and not str(r1_[1]).startswith("(n1) pre-filter"):
                                sc_.append((10 ** 6, j))   # not scored (bound >= 1 >= best_)
                                continue
                        sc_.append((1000 if r_ else len(np_fail(f, w_, c_[2], first=False, cap=best_)), j))   # score: 1000 x an existing rule fails + clause firings
                        best_ = sc_[-1][0] if best_ is None else min(best_, sc_[-1][0])
                    least = min(sc_)
                    pick = 0 if SCORE_B else least[1]
                    choice[f] = cands[f][pick]
                    record["unplaceable"][f].update(score=sc_[pick][0], index=pick, least=least[0], least_index=least[1])
                else:
                    choice[f] = cands[f][0]
    pos = layout(choice)
    placed_ann = {}
    for f in order:
        col, src, anc = choice[f]
        record["placed"][f] = {"column": col, "source": cand_source(src), "anchor": [round(anc[0], 2), round(anc[1], 2)],
                               "text": [round(pos[f][0], 2), round(pos[f][1], 2)]}
        if cand_angle(src):   # 1.4 (h) r2: the angled candidate taken (Design Notes 35 R1)
            record["placed"][f]["leader_angle"] = cand_angle(src)
        if f in nojudge:   # 1.5 (d) P6c (P6j-swe 2.1): judge budget spent, judge-off choice
            record["placed"][f]["budget"] = True
            record["placed"][f]["judge_calls"] = judged.get(f, 0)
        elif f in held_free:   # P9i-swe 3 D: over its budget, placed by the white-space search (budget kept, free added)
            record["placed"][f]["budget"] = True
            record["placed"][f]["free"] = True
            record["placed"][f]["judge_calls"] = judged.get(f, 0)
        kw = {"ha": "left" if col == "right" else "right", "va": "center"} if margin else {}
        ann = ax.annotate(texts[f], xy=anc, xytext=pos[f], fontsize=LABEL_FONTSIZE, zorder=LEADER_ZORDER, annotation_clip=False,
                          arrowprops=_leader_arrowprops({"arrowstyle": "-", "linewidth": 0.4 if margin else 0.5, **({"color": "0.35"} if margin else {}),
                                      **({"relpos": (0.0, 0.5) if col == "right" else (1.0, 0.5)} if edge_leaders and margin else {})}), **kw)
        ann.set_gid(f"label:{f}")
        placed_ann[f] = ann
    if margin and CALLOUT_LEGS:
        jl = (npj, np_lz, np_lg) if npj is not None else (None, None, None)
        _callout_legs(ax, ctx, pose, spec, lc, placed_ann, record, choice, *jl, stub_at)
    if margin:
        z = zlo - gap
        for n_ in notes:
            if n_[0]:
                raise ValueError("place_plan_labels: notes carry no anchor (S2 notes are free text under the right column)")
            txt, gid = n_[1], (n_[2] if len(n_) > 2 else None)
            h = line * (txt.count("\n") + 1)
            ann = ax.annotate(txt, xy=(x_col, z - h / 2), fontsize=LABEL_FONTSIZE, ha="left", va="center", annotation_clip=False)
            if gid:
                ann.set_gid(gid)
            z -= h + gap
    ax._sc_placer = record
    return record


TICK_YLABEL = True   # 1.5 (h) r2 (K4 i2 on S2 r13): a left-column label clears the y axis label as it clears the tick labels
LABEL_FREE = True   # 1.5 (h) r2: a label with no clean margin candidate is searched in the Axes' white space (FREE-B: False)
LABEL_FREE_VIEWS = ("section_yz", "section_xz", "side_xz")
LABEL_FREE_MAX = 2500   # text positions tried per label, nearest the target's ink first
LABEL_FREE_ANCHORS = 8  # anchors judged per text position, nearest it first
LABEL_FREE_PAD_PX = 12.0  # px of white kept round the text box (inside the Axes, off every area, line and text); P9r3: rule (l) 12 px
                          # (M1 s15r2 S1 F4, S3 F4, S6 F4: free-placed text 3 to 10 px from an outline; was 3.0; TXCL)
LABEL_FREE_STEP = 1.0    # grid step in text lines
LABEL_FREE_WRAP = True   # a label with no white-space position is tried once more on two lines (broken at " (" or the middle space)


def _free_space(ax, ctx, bad, order, cands, fixed, choice, pos, wh, renderer, fail1, issues, layout, own, texts, memo=None, hgt=None, line=None):
    """1.5 (h) r2 (K4 (q), M1 s15r1 leader findings): for each label in bad (no clean margin candidate after the placer
    passes), the text is moved inside the Axes to the nearest white-space position whose leader passes every placer rule
    and K4 (n1) to (q) (fail1) and leaves the stacked layout clean (issues). White space: the text box grown by
    LABEL_FREE_PAD_PX lies inside the Axes window, over no part area (a hatch, a fill or a solid stroked outline of a
    tagged Patch: the K4 (i4) kinds), meets no drawn line of a tagged row (K4 (i3)) and no other text. Positions on a
    grid of one text line, nearest the target's ink first (LABEL_FREE_MAX); per position the LABEL_FREE_ANCHORS anchors
    nearest it on the side the text faces. Returns {fid: {text, anchor, tried}} (the placer record's free_space)."""
    from matplotlib.transforms import Bbox
    T, Ti = ax.transData, ax.transData.inverted()
    wb = ax.get_window_extent(renderer)
    pad = LABEL_FREE_PAD_PX
    areas, segs = [], []
    for a in artists(ax):
        g = a.get_gid() or ""
        if not g or g.startswith(("label:", "leader:", "note:")) or not a.get_visible():
            continue
        polys = artist_polys(a)
        if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch):
            ls = a.get_linestyle()
            solid = ls in SOLID_STYLES or (isinstance(ls, tuple) and not ls[1])
            if a.get_hatch() or (is_area(a) and fill_alpha(a) > 0) or (strokes_boundary(a) and solid):
                qs = [np.asarray(q, dtype=float) for q in polys if len(q) >= 3]
                if qs:
                    D_ = T.transform(np.vstack(qs))
                    areas.append((a, [MPath(q) for q in qs], (D_[:, 0].min(), D_[:, 0].max(), D_[:, 1].min(), D_[:, 1].max()), drawn_region(a)))
            if strokes_boundary(a):
                for q in polys:
                    if len(q) >= 2:
                        D_ = T.transform(np.asarray(list(q) + [q[0]], dtype=float))
                        segs += [(D_[k], D_[k + 1]) for k in range(len(D_) - 1)]
        elif isinstance(a, Line2D) and float(a.get_linewidth() or 0) > 0 and str(a.get_linestyle()).lower() not in ("none", "", " "):
            for q in polys:
                if len(q) >= 2:
                    D_ = T.transform(np.asarray(q, dtype=float))
                    segs += [(D_[k], D_[k + 1]) for k in range(len(D_) - 1)]
    SA = np.asarray([s_[0] for s_ in segs]).reshape(-1, 2)
    SB = np.asarray([s_[1] for s_ in segs]).reshape(-1, 2)
    SX0, SX1 = np.minimum(SA[:, 0], SB[:, 0]), np.maximum(SA[:, 0], SB[:, 0])
    SY0, SY1 = np.minimum(SA[:, 1], SB[:, 1]), np.maximum(SA[:, 1], SB[:, 1])
    taken = [t.get_window_extent(renderer) for t in ax.texts if t.get_visible() and t.get_text().strip()]
    taken = [(e.x0, e.y0, e.x1, e.y1) for e in taken]

    def white_np(B):
        """White-space test over boxes B (N x 4, display), vectorised (P9i-swe 2; the per-box white() deleted at P9d): Axes window,
        texts, drawn segments (_seg_box: strict inside or an edge crossing, orient tolerance 1e-12), part areas on the
        TEXT_AREA_GRID samples (even-odd, clip region, Axes clip box)."""
        B = np.asarray(B, dtype=float).reshape(-1, 4)
        x0, y0, x1, y1 = B[:, 0] - pad, B[:, 1] - pad, B[:, 2] + pad, B[:, 3] + pad
        ok = ~((x0 < wb.x0) | (x1 > wb.x1) | (y0 < wb.y0) | (y1 > wb.y1))
        for o in taken:
            ok &= ~((np.minimum(x1, o[2]) > np.maximum(x0, o[0])) & (np.minimum(y1, o[3]) > np.maximum(y0, o[1])))

        def orient(px, py, qx, qy, rx, ry):
            v = (qx - px) * (ry - py) - (qy - py) * (rx - px)
            return np.where(np.abs(v) < 1e-12, 0, np.sign(v))
        for c0 in range(0, len(B), 256):
            ii = np.nonzero(ok[c0:c0 + 256])[0] + c0
            if not len(ii) or not len(SA):
                continue
            M = (SX1[None, :] >= x0[ii, None]) & (SX0[None, :] <= x1[ii, None]) & (SY1[None, :] >= y0[ii, None]) & (SY0[None, :] <= y1[ii, None])
            bi, sk = np.nonzero(M)
            if not len(bi):
                continue
            I = ii[bi]
            bx0, by0, bx1, by1 = x0[I], y0[I], x1[I], y1[I]
            ax_, ay_, bx_, by_ = SA[sk, 0], SA[sk, 1], SB[sk, 0], SB[sk, 1]
            hit = ((bx0 < ax_) & (ax_ < bx1) & (by0 < ay_) & (ay_ < by1)) | ((bx0 < bx_) & (bx_ < bx1) & (by0 < by_) & (by_ < by1))
            cs_ = [(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)]
            for e_ in range(4):
                (cx, cy), (dx, dy) = cs_[e_], cs_[(e_ + 1) % 4]
                hit |= ((orient(ax_, ay_, bx_, by_, cx, cy) * orient(ax_, ay_, bx_, by_, dx, dy)) < 0) & \
                       ((orient(cx, cy, dx, dy, ax_, ay_) * orient(cx, cy, dx, dy, bx_, by_)) < 0)
            ok[np.unique(I[hit])] = False
        n = TEXT_AREA_GRID
        fi, fj = np.meshgrid(np.arange(n) / (n - 1), np.arange(n) / (n - 1), indexing="ij")
        fi, fj = fi.ravel(), fj.ravel()
        for a, paths, bb, reg in areas:
            ii = np.nonzero(ok & ~((bb[1] < x0) | (bb[0] > x1) | (bb[3] < y0) | (bb[2] > y1)))[0]
            if not len(ii):
                continue
            G = np.stack([(x0[ii, None] + (x1 - x0)[ii, None] * fi[None, :]).ravel(), (y0[ii, None] + (y1 - y0)[ii, None] * fj[None, :]).ravel()], axis=1)
            Gd = Ti.transform(G)
            cnt = np.zeros(len(Gd), dtype=int)
            for pth in paths:
                cnt += pth.contains_points(Gd)
            m = cnt % 2 == 1
            if reg is not None and m.any():
                m &= reg.contains_np(Gd)
            if m.any():
                m &= _clip_ok(a, ax, Gd)
            ok[ii[m.reshape(len(ii), n * n).any(axis=1)]] = False
        return ok

    out = {}

    def attempt(f):
        w, h = wh[f]
        ink = ink_pieces(ax, own(f))
        pts = [p for poly, _c in ink for p in poly]
        if not pts:
            return None, 0
        C = T.transform(np.mean(np.asarray(pts, dtype=float), axis=0).reshape(1, 2))[0]
        ancs = []
        for _col, src, anc in cands[f]:
            if (src, anc) not in ancs:
                ancs.append((src, anc))
        if any(cand_source(a_[0]) in ("label_anchor_frac", "label_theta") for a_ in ancs):   # a spec-fixed anchor stays fixed (K4 anchor record)
            ancs = [a_ for a_ in ancs if cand_source(a_[0]) in ("label_anchor_frac", "label_theta")]
        AD = T.transform(np.asarray([a_[1] for a_ in ancs], dtype=float).reshape(-1, 2)) if ancs else np.zeros((0, 2))
        step = h * LABEL_LINESPACING / max(1, texts[f].count("\n") + 1) * LABEL_FREE_STEP
        xs = np.arange(wb.x0 + pad, wb.x1 - pad, step)
        ys = np.arange(wb.y0 + pad + h / 2, wb.y1 - pad - h / 2, step)
        Q = np.asarray([(x, y) for x in xs for y in ys])
        if not len(Q):
            return None, 0
        Q = Q[np.argsort(np.hypot(Q[:, 0] - C[0], Q[:, 1] - C[1]))][:LABEL_FREE_MAX]
        tried = 0
        Wm = {"right": white_np(np.stack([Q[:, 0], Q[:, 1] - h / 2, Q[:, 0] + w, Q[:, 1] + h / 2], axis=1)),
              "left": white_np(np.stack([Q[:, 0] - w, Q[:, 1] - h / 2, Q[:, 0], Q[:, 1] + h / 2], axis=1))}
        if not (Wm["right"].any() or Wm["left"].any()):
            return None, 0   # early exit: no white box of this size in the Axes
        for qi, q in enumerate(Q):
            for side in ("right", "left"):   # right: the text runs right of q (ha left), its anchor left of q
                if not Wm[side][qi]:
                    continue
                box = (q[0], q[1] - h / 2, q[0] + w, q[1] + h / 2) if side == "right" else (q[0] - w, q[1] - h / 2, q[0], q[1] + h / 2)
                ok_side = (AD[:, 0] < q[0] - 1.0) if side == "right" else (AD[:, 0] > q[0] + 1.0)
                idx = [i for i in np.argsort(np.hypot(AD[:, 0] - q[0], AD[:, 1] - q[1])) if ok_side[i]][:LABEL_FREE_ANCHORS]
                txy = tuple(map(float, Ti.transform([q])[0]))
                for i in idx:
                    tried += 1
                    src, anc = ancs[i]
                    if fail1(f, txy, anc):
                        continue
                    old_c, old_f = choice[f], fixed.get(f)
                    choice[f], fixed[f] = (side, src, anc), txy
                    if issues(choice, layout(choice)).get(f):
                        choice[f] = old_c
                        if old_f is None:
                            fixed.pop(f, None)
                        else:
                            fixed[f] = old_f
                        continue
                    taken.append(box)
                    return {"text": [round(txy[0], 2), round(txy[1], 2)], "anchor": [round(anc[0], 2), round(anc[1], 2)], "tried": tried}, tried
        return None, tried

    for f in bad:
        r_, n_ = attempt(f)
        if r_ is None and LABEL_FREE_WRAP and ":" not in f and "\n" not in texts[f] and " " in texts[f]:
            t0, wh0, h0 = texts[f], wh[f], (hgt or {}).get(f)
            cut = t0.find(" (") if " (" in t0 else min((k for k, ch in enumerate(t0) if ch == " "), key=lambda k: abs(k - len(t0) / 2))
            t1 = t0[:cut] + "\n" + t0[cut + 1:]
            tt = ax.text(0, 0, t1, fontsize=LABEL_FONTSIZE, va="center")
            e_ = tt.get_window_extent(renderer)
            tt.remove()
            texts[f], wh[f] = t1, (e_.width, e_.height)
            if hgt is not None and line is not None:
                hgt[f] = line * 2
            for k_ in [k_ for k_ in (memo or {}) if k_[0] == f]:
                memo.pop(k_)
            r_, n2_ = attempt(f)
            n_ += n2_
            if r_ is None:
                texts[f], wh[f] = t0, wh0
                if hgt is not None and h0 is not None:
                    hgt[f] = h0
                for k_ in [k_ for k_ in (memo or {}) if k_[0] == f]:
                    memo.pop(k_)
            else:
                r_["wrapped"] = True
        out[f] = r_ if r_ is not None else {"text": None, "tried": n_}
    return out


CALLOUT_LEGS = True   # CALL-B3 plants False: a callout draws leg 0 only
LABEL_AT = True   # 1.5 (h) r2: a row's label_at {x, z} or {x, dz, ref} places its text at that point of its home Axes (LAT-B: False)


def _callout_legs(ax, ctx, pose, spec, lc, placed_ann, record, choice, npj, np_lz, np_lg, stub_at):
    """1.5 (d) P6c (P6j-swe 4.3): after the final layout, each further target k of a placed callout row gets an empty-text
    annotation from the drawn start of leg 0 (gid label:<callout>@<target>, the leader's arrowprops, shrink 0). Its anchor:
    the stub_at point on the target (Designer P6j-des 1.3) and then anchor_candidates in leg 0's column; the first the
    judge passes whose leg crosses no placed leader; else the least judge score. The record writes legs {target: {anchor,
    score}}."""
    rnd = ax.figure.canvas.get_renderer()
    inv = ax.transData.inverted()
    segs = [(tuple(map(float, a.xyann)), tuple(map(float, a.xy))) for a in placed_ann.values()]
    for f, ann in list(placed_ann.items()):
        lt = _callouts(spec).get(f) or []
        if len(lt) < 2 or tagged(ax).get(f):   # a callout with its own ink (S3) keeps its drawn leaders
            continue
        d0 = drawn_leader(ann, rnd)
        if d0 is None:
            continue
        s0 = tuple(float(v) for v in inv.transform([d0[0]])[0])
        col = choice[f][0]
        legs = record.setdefault("legs", {}).setdefault(f, {})
        for tk in lt[1:]:
            st_ = (stub_at.get(f) or {}).get(tk)
            cand = ([("stub_at", (float(st_[0]), float(st_[1])))] if st_ is not None else []) + anchor_candidates(lc, {"id": tk}, col)
            best = None
            for j, (src, anc) in enumerate(cand):
                if lc.fail(tk, s0, anc):
                    continue
                if any(_segs_cross(s0, anc, a0, a1) for a0, a1 in segs):
                    continue
                if npj is None:
                    best = (0, j, anc)
                    break
                disp = np.asarray([ax.transData.transform([s0])[0], ax.transData.transform([anc])[0]])
                ms = npj(pose, tk, disp, np_lz, np_lg, first=False)
                if not ms:
                    best = (0, j, anc)
                    break
                if best is None or len(ms) < best[0]:
                    best = (len(ms), j, anc)
            if best is None:
                best = (1000, 0, cand[0][1]) if cand else None
            if best is None:
                continue
            a2 = ax.annotate("", xy=best[2], xytext=s0, fontsize=LABEL_FONTSIZE, zorder=LEADER_ZORDER, annotation_clip=False,
                             arrowprops=_leader_arrowprops({"arrowstyle": "-", "linewidth": ann.arrow_patch.get_linewidth(),
                                                            "color": ann.arrow_patch.get_edgecolor()}))
            a2.set_gid(f"label:{f}@{tk}")
            segs.append((s0, best[2]))
            legs[tk] = {"anchor": [round(best[2][0], 2), round(best[2][1], 2)], "score": best[0]}


def finish_axes(ax):
    ax.relim()
    ax.autoscale_view()


# ======================================================================== artist access

def artists(ax):
    return list(ax.patches) + list(ax.lines) + list(ax.collections)


def tagged(ax):
    out = {}
    for a in artists(ax):
        if a.get_gid():
            out.setdefault(a.get_gid(), []).append(a)
    return out


def _to_data(a):
    """Transform from the artist's own coordinates to rendered data coordinates (TP-1). Uses the artist's full transform:
    T - transData when the chain ends in transData, else T followed by the inverse of transData (axes or figure
    coordinates mapped to where they render at the current limits)."""
    ax = a.axes
    T = a.get_transform()
    if ax is None:
        return a.get_patch_transform() if isinstance(a, Patch) else None
    if T.contains_branch(ax.transData):
        return T - ax.transData
    return T + ax.transData.inverted()


def _xy(T, pts):
    arr = np.asarray(pts, dtype=float).reshape(-1, 2)
    if T is not None:
        arr = T.transform(arr)
    return [(float(x), float(y)) for x, y in arr]


BEZIER_STEPS = 8   # samples per Bezier segment (1.2 (c)): curve points only, control points dropped


def _bezier(ctrl, t):
    pts = [np.asarray(p, dtype=float) for p in ctrl]
    while len(pts) > 1:
        pts = [(1 - t) * p + t * q for p, q in zip(pts[:-1], pts[1:])]
    return pts[0]


def flatten_path(path):
    """Polygons of a path in its own coordinates. Line segments keep their vertices; each Bezier segment is sampled at
    BEZIER_STEPS points on the curve (1.2 (c): a Circle path's control points lie up to 0.041 % outside the circle,
    which false-fires plan containment and contact tests; matplotlib's 8-segment circle is within 4e-6 r on the curve)."""
    polys, pts, cur, start = [], [], None, None
    for verts, code in path.iter_segments(curves=True, simplify=False):
        v = np.asarray(verts, dtype=float).reshape(-1, 2)
        if code == MPath.MOVETO:
            if len(pts) > 1:
                polys.append(pts)
            pts, cur, start = [(float(v[0][0]), float(v[0][1]))], v[0], v[0]
        elif code == MPath.LINETO:
            pts.append((float(v[0][0]), float(v[0][1])))
            cur = v[0]
        elif code in (MPath.CURVE3, MPath.CURVE4):
            ctrl = [cur] + list(v)
            for t in np.linspace(0, 1, BEZIER_STEPS + 1)[1:]:
                q = _bezier(ctrl, t)
                pts.append((float(q[0]), float(q[1])))
            cur = v[-1]
        elif code == MPath.CLOSEPOLY:
            if len(pts) > 1:
                polys.append(pts)
            pts, cur = [], start
    if len(pts) > 1:
        polys.append(pts)
    out = []
    for p in polys:
        if len(p) > 1 and abs(p[0][0] - p[-1][0]) < 1e-9 and abs(p[0][1] - p[-1][1]) < 1e-9:
            p = p[:-1]
        out.append(p)
    return out or [[(float(x), float(y)) for x, y in path.vertices]]


def artist_polys(a):
    """Polygons in rendered data coordinates (closing vertex dropped; curves sampled on the curve, 1.2 (c))."""
    T = _to_data(a)
    if isinstance(a, Line2D):
        return [_xy(T, list(zip(a.get_xdata(), a.get_ydata())))]
    if isinstance(a, Patch):
        path = a.get_path().transformed(T) if T is not None else a.get_path()
        return flatten_path(path)
    if isinstance(a, Collection):
        offs = np.asarray(a.get_offsets(), dtype=float).reshape(-1, 2)
        offT = a.get_offset_transform()
        if a.axes is not None and offT is not None:
            offT = offT - a.axes.transData if offT.contains_branch(a.axes.transData) else offT + a.axes.transData.inverted()
        out = []
        for i, p in enumerate(a.get_paths()):
            pts = _xy(T, p.vertices)
            if len(offs) and np.any(offs):
                ox, oy = offT.transform(offs[i % len(offs)]) if offT is not None else offs[i % len(offs)]
                pts = [(x + ox, y + oy) for x, y in pts]
            out.append(pts)
        return out
    return []


def arrow_ends(a):
    """1.3 P4: (tail, head) of an arrow artist in data coordinates: a FancyArrowPatch's posA and posB through its own
    transform (transData by default), or the first and last vertex of a Line2D drawn tail to head; None otherwise."""
    if isinstance(a, FancyArrowPatch) and getattr(a, "_posA_posB", None) is not None and a.axes is not None:
        T = a.get_transform()
        pts = T.transform(np.asarray(a._posA_posB, dtype=float))
        (x0, y0), (x1, y1) = a.axes.transData.inverted().transform(pts)
        return (float(x0), float(y0)), (float(x1), float(y1))
    if isinstance(a, Line2D):
        p = artist_polys(a)[0]
        return (p[0], p[-1]) if len(p) >= 2 else None
    return None


def terminator_issues(ax, fid, pose, script=False):
    """1.3 (h) r4 (Designer NOTE D-r3-1): premise of reading a reference line row's extent without its arrows. Every
    FancyArrowPatch of the row has its tail and head on the row's Line2D ink within TOL_Z (a terminator lies on the
    dimension line it ends), so an arrow cannot stand away from the line it marks."""
    arts = tagged(ax).get(fid, [])
    ink = [q for a in arts if isinstance(a, Line2D) for q in artist_polys(a)]
    out = []
    for a in arts:
        if not isinstance(a, FancyArrowPatch):
            continue
        ends = arrow_ends(a)
        if not ends:
            continue
        for nm, p in zip(("tail", "head"), ends):
            d = min((_pt_seg(p, q[i], q[i + 1]) for q in ink for i in range(len(q) - 1)), default=float("inf"))
            if d > TOL_Z:
                out.append(f"{pose}/{fid} terminator: arrow {nm} ({p[0]:.2f}, {p[1]:.2f}) {d:.2f} off the line (D-r3-1)")
        out += terminator_shape_issues(a, ends, fid, pose, script)
    return out


TERM_STYLE = ("CurveFilledB", 0.4, 0.2)   # 1.4 step 0 R5 c: the signed r4 terminator, arrowstyle '-|>' (head_length, head_width)
TERM_MUTATION_SCALE = LABEL_FONTSIZE * 2   # points, as s3_jackscrew_section.py draws it (Designer r4 delta read: arrowheads PASS)


def terminator_shape_issues(a, ends, fid, pose, script=False):
    """1.4 step 0 R5 c (Designer NOTE DR4-2): the relief premise bounds the arrow's form and size, not only where it
    sits. (1) The connection is straight: connection style Arc3 with rad 0 (a curved connection bulges off the line it
    marks). (2) On a script-drawn figure the head is the signed r4 terminator: arrowstyle TERM_STYLE (class, head_length,
    head_width) at mutation_scale TERM_MUTATION_SCALE, so its rendered half-width is fixed (head_width x mutation_scale
    points at the figure dpi; 2.38 mm on S3 r7, DERIVED). A numeric bound in mm is The Designer's value (P0D)."""
    out = []
    cs_ = a.get_connectionstyle() if hasattr(a, "get_connectionstyle") else None
    rad = getattr(cs_, "rad", None)
    if cs_ is not None and (type(cs_).__name__ != "Arc3" or rad is None or abs(float(rad)) > 1e-12):
        out.append(f"{pose}/{fid} terminator: connection style {type(cs_).__name__}"
                   f"{'' if rad is None else f' rad {float(rad):g}'} is not straight (Arc3 rad 0; DR4-2)")
    if script:
        st = a.get_arrowstyle()
        got = (type(st).__name__, getattr(st, "head_length", None), getattr(st, "head_width", None))
        ms = float(a.get_mutation_scale())
        if got != TERM_STYLE or abs(ms - TERM_MUTATION_SCALE) > 1e-9:
            out.append(f"{pose}/{fid} terminator: arrowstyle {got[0]} (head_length {got[1]}, head_width {got[2]}) at mutation_scale "
                       f"{ms:g}, not the signed terminator {TERM_STYLE[0]} ({TERM_STYLE[1]}, {TERM_STYLE[2]}) at {TERM_MUTATION_SCALE:g} (DR4-2)")
    return out


def terminator_half_width_mm(a):
    """Rendered head half-width of an arrow in data mm at its figure's dpi: head_width x mutation_scale points (reported)."""
    st, ax = a.get_arrowstyle(), a.axes
    hw = getattr(st, "head_width", None)
    if hw is None or ax is None:
        return None
    px = hw * float(a.get_mutation_scale()) * ax.figure.dpi / 72.0
    (x0, y0), (x1, y1) = ax.transData.transform([(0, 0), (1, 0)])
    return px / math.hypot(x1 - x0, y1 - y0)


def geom_pieces(ax, row):
    """1.3 P4: the drawn geometry of a row for centre and extent tests: its pieces, without look arrows (FancyArrowPatch)
    on a line row (an arrowhead marks the direction of a cutting-plane line; it is not the line's extent)."""
    if row.get("kind") == "line":
        return [poly for a in tagged(ax).get(row["id"], []) if not isinstance(a, FancyArrowPatch)
                and not getattr(a, "_sc_hidden_copy", False) for poly in artist_polys(a)]
    return pieces(ax, row["id"])


def pieces(ax, gid):
    """Drawn polygons of a row, each part once: a renderer hidden copy (1.3 P1R; artist attribute _sc_hidden_copy, set by
    render_plan) repeats the geometry of the piece it is split from and is left out (areas, overlaps, extents)."""
    t = tagged(ax)
    arts = t.get(gid) or ([] if ":" in gid else t.get(gid + ":" + BODY_SUB, []))   # 1.5 (d) P6b (R-RB): a sphere row's body is its balls
    return [poly for a in arts if not getattr(a, "_sc_hidden_copy", False) for poly in artist_polys(a)]


BODY_SUB = "balls"   # 1.5 (d) P6b (Topologist P6i-top R-RB, TP1.5c-9 g): a row that draws no body piece is measured on <row>:balls


def extent_z(polys):
    zs = [p[1] for poly in polys for p in poly]
    return (min(zs), max(zs)) if zs else None


def extent_x(polys):
    xs = [p[0] for poly in polys for p in poly]
    return (min(xs), max(xs)) if xs else None


def centroid(polys):
    ax_, ay_, aw = 0.0, 0.0, 0.0
    for poly in polys:
        a = poly_area(poly)
        if abs(a) > 1e-9:
            cx = cy = 0.0
            n = len(poly)
            for i in range(n):
                x0, y0 = poly[i]
                x1, y1 = poly[(i + 1) % n]
                cr = x0 * y1 - x1 * y0
                cx += (x0 + x1) * cr
                cy += (y0 + y1) * cr
            cx /= 6 * a
            cy /= 6 * a
            w = abs(a)
        else:
            cx = sum(p[0] for p in poly) / len(poly)
            cy = sum(p[1] for p in poly) / len(poly)
            w = 1e-6
        ax_ += cx * w
        ay_ += cy * w
        aw += w
    return (ax_ / aw, ay_ / aw) if aw else None


# ======================================================================== geometry (K7)

def poly_area(P):
    n = len(P)
    return 0.5 * sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)) if n >= 3 else 0.0


def ccw(P):
    return list(P) if poly_area(P) >= 0 else list(reversed(P))


def is_convex(P, eps=1e-9):
    n = len(P)
    if n < 4:
        return True
    sign = 0
    for i in range(n):
        o, a, b = P[i], P[(i + 1) % n], P[(i + 2) % n]
        cr = (a[0] - o[0]) * (b[1] - a[1]) - (a[1] - o[1]) * (b[0] - a[0])
        if abs(cr) > eps:
            s = 1 if cr > 0 else -1
            if sign and s != sign:
                return False
            sign = s
    return True


def clip(subject, clipper):
    """Sutherland-Hodgman: subject clipped by convex clipper. Either winding accepted (both normalised CCW)."""
    out = ccw(subject)
    C = ccw(clipper)
    if len(C) < 3:
        return []
    n = len(C)
    for i in range(n):
        a, b = C[i], C[(i + 1) % n]
        inside = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= -1e-12  # noqa: E731

        def cross(p, q):
            dx1, dy1 = q[0] - p[0], q[1] - p[1]
            dx2, dy2 = b[0] - a[0], b[1] - a[1]
            den = dx1 * dy2 - dy1 * dx2
            if abs(den) < 1e-15:
                return q
            t = ((a[0] - p[0]) * dy2 - (a[1] - p[1]) * dx2) / den
            return (p[0] + t * dx1, p[1] + t * dy1)
        inp, out = out, []
        if not inp:
            break
        s = inp[-1]
        for e in inp:
            if inside(e):
                if not inside(s):
                    out.append(cross(s, e))
                out.append(e)
            elif inside(s):
                out.append(cross(s, e))
            s = e
    return out


def overlap_area(A, B):
    if len(A) < 3 or len(B) < 3:
        return 0.0
    return abs(poly_area(clip(A, B)))


def _pt_seg(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _segs_cross(a, b, c, d):
    def orient(p, q, r):
        v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return 0 if abs(v) < 1e-12 else (1 if v > 0 else -1)
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    return o1 * o2 < 0 and o3 * o4 < 0


def _inside(p, P):
    if len(P) < 3:
        return False
    C = ccw(P)
    n = len(C)
    return all((C[(i + 1) % n][0] - C[i][0]) * (p[1] - C[i][1]) - (C[(i + 1) % n][1] - C[i][1]) * (p[0] - C[i][0]) >= -1e-12
               for i in range(n))


def _edges(P):
    if len(P) == 1:
        return [(P[0], P[0])]
    if len(P) == 2:
        return [(P[0], P[1])]
    return [(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]


def min_distance(A, B):
    """Minimum distance between two convex polygons (or segments). 0 when they touch or overlap."""
    if any(_inside(p, B) for p in A) or any(_inside(p, A) for p in B):
        return 0.0
    EA, EB = _edges(A), _edges(B)
    if any(_segs_cross(a, b, c, d) for a, b in EA for c, d in EB):
        return 0.0
    d = min(_pt_seg(p, c, e) for p in A for c, e in EB)
    return min(d, min(_pt_seg(p, a, b) for p in B for a, b in EA))


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def pair_measure(PA, PB):
    area = sum(overlap_area(a, b) for a in PA for b in PB)
    dist = min(min_distance(a, b) for a in PA for b in PB)
    return dist, area


def groove_rows(rows_list):
    """Row ids with a groove section-piece type (GROOVE_TYPES) in a spec's features: the rows whose non-convex section
    pieces K7 measures as simple polygons (1.5 (c) fix pass, Software Engineer FIX 2). Passed to assess_pair per call
    (1.5 (c) P5f2, Software Engineer NEW 2); no module state, so K7 leaves nothing for the draw-cache patch guard or for
    a later assess_pair caller (checks_s1) to read."""
    return frozenset(r["id"] for r in rows_list or [] if any(r.get(k) for k in GROOVE_TYPES))


def _in_poly_any(p, P):
    """Point in a simple polygon (ray cast; boundary counts as outside, the distance reads 0 there)."""
    x, y, inside = p[0], p[1], False
    n = len(P)
    for i in range(n):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            inside = not inside
    return inside


def pair_measure_nonconvex(PA, PB):
    """1.5 (c) fix pass (Software Engineer FIX 2): (distance, overlap area) when one side holds simple non-convex groove
    pieces (sketch_common.groove_section_polys; premise: simple polygons, TP1.5c-4) and the other only convex pieces.
    Distance: 0 when a vertex of one lies inside the other or two edges cross, else the least vertex-to-edge distance
    (exact for simple polygons). Area: the non-convex piece clipped by the convex one (Sutherland-Hodgman with a convex
    clipper is exact for any simple subject)."""
    if all(is_convex(p) for p in PA):
        PA, PB = PB, PA
    area, dist = 0.0, float("inf")
    for a in PA:
        for b in PB:
            if len(a) >= 3 and len(b) >= 3:
                area += abs(poly_area(clip(a, b)))
            if any(_in_poly_any(v, b) for v in a) or any(_in_poly_any(v, a) for v in b):
                dist = 0.0
                continue
            EA, EB = _edges(a), _edges(b)
            if any(_segs_cross(p, q, c, d) for p, q in EA for c, d in EB):
                dist = 0.0
                continue
            d = min(min(_pt_seg(v, c, e) for v in a for c, e in EB), min(_pt_seg(v, p, q) for v in b for p, q in EA))
            dist = min(dist, d)
    return dist, area


def pair_state(dist, area):
    if area > TOL_AREA:
        return "overlap"
    return "C" if dist <= TOL_C else "F"


def judge(cls, g_min, dist, area):
    if cls == "C":
        return dist <= TOL_C and area <= TOL_AREA
    if cls == "G":
        return area <= TOL_AREA and dist >= (g_min or 0) - TOL_C
    if cls == "F":
        return area <= TOL_AREA
    raise ValueError(f"unknown class {cls}")


def band_gap(da, db):
    """Gap between two bands along the view direction: > 0 disjoint, <= 0 overlapping, None when either is unknown."""
    if da is None or db is None:
        return None
    return max(db[0] - da[1], da[0] - db[1])


def assess_pair(cls, g_min, PA, PB, gap, names=("a", "b"), plan_gap=None, plan_contact=None, groove=frozenset()):
    """One judgement for K7 static, K7 swept and S1-5b (LF-1, LF-4, TP-11).
    gap: band gap along the view direction (side: depth bands; plan: z bands); disjoint bands settle F only.
    C: fails when the bands are more than TOL_C apart. G: the 3D distance is at least max(gap, projected distance),
    so it passes when that lower bound reaches g_min. N: nested, declared, not measured.
    plan_gap (side views; a number or a callable, evaluated only when the side-view test fails): distance between
    the two parts' plan footprints from the spec placement (LF-8 at 1.1 (b)). The plan view is a projection too, so
    the 3D distance is at least max(plan_gap, projected distance): an F pair passes when plan_gap > TOL_C, a G pair
    when that lower bound reaches g_min - TOL_C. State "plan-separated". C pairs are not relieved.
    plan_contact (side views, C pairs; callable -> (plan distance, plan overlap area) or None; r3, Designer M1 r2 F1/F2):
    a C pair whose side-view pieces overlap passes as "plan-contact" when both rows are placed prisms whose plan
    footprints touch (distance <= TOL_C) without overlap (area <= TOL_AREA). Vertical prisms with disjoint plan
    interiors cannot interpenetrate, and touching footprints with overlapping z extents (the side-view overlap
    proves it) are in contact on a vertical face. A side-view overlap at an oblique azimuth is then a projection
    artefact (bracket arm on its block and frame member at theta 150; motor shaft on its flange).
    groove: row ids measured as simple polygons when a piece is non-convex (groove_rows of the spec; empty: refused).
    Returns (ok, state, text, lower_bound)."""
    ok, st, txt, lb = _assess_pair(cls, g_min, PA, PB, gap, names, groove)
    if not ok and cls == "C" and st == "overlap" and plan_contact is not None:
        pc = plan_contact() if callable(plan_contact) else plan_contact
        if pc is None:
            return ok, st, txt + "; no placed plan footprints for the plan-contact test", lb
        pd, pa = pc
        if pd <= TOL_C and pa <= TOL_AREA:
            return True, "plan-contact", f"plan footprints touch (distance {pd:.3f} mm, overlap {pa:.3f} mm2); side view: {txt}", 0.0
        return False, st, f"{txt}; plan footprints distance {pd:.3f} mm, overlap {pa:.3f} mm2 (plan-contact needs <= {TOL_C}, <= {TOL_AREA})", lb
    if ok or plan_gap is None or cls not in ("F", "G") or st in ("non-convex", "error"):
        return ok, st, txt, lb
    pg = plan_gap() if callable(plan_gap) else plan_gap
    if pg is None:
        return ok, st, txt, lb
    g = g_min or 0
    proj = lb if (lb is not None and lb > 0) else 0.0
    lb2 = max(pg, proj)
    if (cls == "F" and pg > TOL_C) or (cls == "G" and lb2 >= g - TOL_C):
        return True, "plan-separated", f"plan footprints {pg:.3f} mm apart (side view: {txt}); lower bound {lb2:.3f}", lb2
    return False, st, f"{txt}; plan footprints {pg:.3f} mm apart, lower bound {lb2:.3f}" + (f", gap - g_min {lb2 - g:+.3f}" if cls == "G" else ""), lb


PLAN_NGON = 128


def _ngon(cx, cy, r, n=PLAN_NGON):
    """Regular n-gon circumscribing the circle (cx, cy, r): contains the circle, so distances are lower bounds."""
    R = r / math.cos(math.pi / n)
    return [(cx + R * math.cos(2 * math.pi * (i + 0.5) / n), cy + R * math.sin(2 * math.pi * (i + 0.5) / n)) for i in range(n)]


def plan_footprint(row, rec):
    """Convex plan polygon containing the part, from check_stack's placement record or, for an axis-Z round part or
    a section row without placement, the disk of its depth half-band. None when the spec gives no plan basis."""
    pl = (rec or {}).get("place")
    if pl and "r_in" in pl:
        t = math.radians(pl["theta"])
        c, s = math.cos(t), math.sin(t)
        r0, r1, w = pl["r_in"], pl["r_out"], pl["half_width"]
        if pl.get("footprint") == "radial":
            import check_stack as cs  # stdlib + sketch_loader only; no cycle
            return cs.radial_corners(r0, r1, pl["theta"], w, pl.get("rot", 0))
        pts = _ngon(r0 * c, r0 * s, w) + (_ngon(r1 * c, r1 * s, w) if abs(r1 - r0) > 1e-9 else [])
        return convex_hull(pts)
    pcs = (rec or {}).get("plan_pieces")
    if pcs:   # 1.2 (b): plan_poly row (guide tie strip); one piece is its true section, several give their hull
        return list(pcs[0]) if len(pcs) == 1 else convex_hull([p for pc in pcs for p in pc])
    dep = (rec or {}).get("depth")
    round_z = row.get("kind") in ROUND_KINDS and row.get("axis") == "Z"
    if dep and (round_z or row.get("section")) and abs(dep[0] + dep[1]) < 1e-9:
        return _ngon(0.0, 0.0, dep[1])
    return None


CUTC_OFF = False   # CUTC-B form by deletion: True restores the plan reliefs between two true-section rows


def true_section_row(ctx, row):
    """A row drawn as a true section in a side or section Axes: section_true (S1 side_xz), or section_class cut in a
    section view."""
    return bool(row.get("section_true")) or (ctx.view in SECTION_VIEWS and row.get("section_class") == "cut")


def cut_pair(ctx, rows, a, b):
    """1.5 (d) P6c (Topologist P6j-top TP-P6j-1, FIX): in a side or section Axes the plan-contact and plan-gap reliefs of
    assess_pair are refused when both rows are true sections there; the pair is judged on the drawn pieces only.
    Premise: two pieces cut by one plane lie in that plane, so a drawn overlap is a 3D overlap (the TP1.1-3 class)."""
    if CUTC_OFF:
        return False
    ra, rb = rows.get(a) or {}, rows.get(b) or {}
    return true_section_row(ctx, ra) and true_section_row(ctx, rb)


PGAP_PIECES = True   # 2.R R1b (PGAP-B by deletion: False): plan gap of a several-piece plan_poly row over its pieces


def _gap_pieces(row, rec):
    """2.R R1b: the plan pieces a plan gap reads. A plan_poly row of several convex pieces (an arc band of chords, a
    bolt group, a strut strip set) gives its pieces (same premise as plan_contact_fn, p5f-B: each piece is the row's
    true plan section of that piece; a two-point piece carries no area and is left out); any other row its
    plan_footprint. None when the row has no plan basis."""
    pcs = [list(q) for q in (rec or {}).get("plan_pieces") or [] if len(q) >= 3]
    if PGAP_PIECES and not (rec or {}).get("place") and len(pcs) > 1:
        return pcs
    fp = plan_footprint(row, rec)
    return None if fp is None else [fp]


def plan_gap_fn(ctx, rows, pose, a, b):
    """Callable for assess_pair: plan distance between rows a and b at pose, or None. 2.R R1b: a several-piece plan_poly
    row reads the least distance over its pieces (its hull read before, which bridges an arc band across the drill
    parts inside it)."""
    def f():
        fa = _gap_pieces(rows.get(a, {}), _feat(ctx, pose, a))
        fb = _gap_pieces(rows.get(b, {}), _feat(ctx, pose, b))
        if fa is None or fb is None:
            return None
        return min(min_distance(x, y) for x in fa for y in fb)
    return f


def plan_contact_fn(ctx, rows, pose, a, b):
    """Callable for assess_pair: (plan distance, plan overlap area) of rows a and b at pose from their `place`
    footprints, or None unless both rows are placed (a depth-band disk is a containment bound, no contact proof).
    1.2 (b): a plan_poly row of exactly one convex piece (guide tie strip) counts as placed; its containment premise is
    K8 projected_extent on plan_x (K8-B17).
    1.5 (c) p5f-B: a plan_poly row of several convex pieces counts as placed too (descent_arm: cleat and arm). Premise: each
    plan_poly piece is the row's true plan section of that piece (plan_outline: polys, true) and the K8 projected_extent
    premise holds on plan_x, the pieces' hull. The pair's plan distance is the least over the pieces, its overlap the sum
    over the pieces; a two-point piece (a line) carries no area and is left out. A single-piece row reads as before."""
    def pieces_of(row, r):
        if r.get("place"):
            return [plan_footprint(row, r)]
        return [list(p) for p in r.get("plan_pieces") or [] if len(p) >= 3]

    def f():
        ra, rb = _feat(ctx, pose, a), _feat(ctx, pose, b)
        pa, pb = pieces_of(rows.get(a, {}), ra), pieces_of(rows.get(b, {}), rb)
        if not (pa and pb):
            return None
        return min(min_distance(x, y) for x in pa for y in pb), sum(overlap_area(x, y) for x in pa for y in pb)
    return f


# ======================================================================== plan view (1.2 (c): SW-17, TP-13, LF-8, K6 plan)

def to_ut(pts, theta):
    """Radial frame at azimuth theta (deg): u along the radial direction, t across it (counter-clockwise positive)."""
    c, s = math.cos(math.radians(theta)), math.sin(math.radians(theta))
    return [(x * c + y * s, -x * s + y * c) for x, y in pts]


def bbox(polys):
    xs = [p[0] for poly in polys for p in poly]
    ys = [p[1] for poly in polys for p in poly]
    return (min(xs), max(xs), min(ys), max(ys)) if xs else None


def _eval_section(ctx, row, pose):
    """Plain section [r_in, r_out] (no z pieces) evaluated; None for a piecewise section or no section."""
    sec = row.get("section")
    if not sec or isinstance(sec[0], (list, tuple)):
        return None
    import check_stack as cs  # stdlib + sketch_loader only; no cycle
    names = (ctx.stack or {}).get("poses", {}).get(pose, {}).get("vars_z_A", {})
    a, b = (cs.eval_expr(e, ctx.P, names) for e in sec)
    return float(min(a, b)), float(max(a, b))


def _revolve_annulus(ctx, row, pose):
    """1.5 (c) p5f-B: plan annulus (a, b) of a row with a round place centred on the drill axis and a piecewise section
    [r_in, r_out, z_lo, z_hi] (a revolve, box tie ring): a = least r_in, b = greatest r_out. Premise: the pieces' r
    intervals cover [a, b] with no gap (their union is the plan section; a gap would be a second annulus) and b equals
    the place half_width within TOL_Z (the footprint the K8 plan extent reads). None when the row has no piecewise
    section or the premise fails (the full-disk footprint is then the containment bound, as before)."""
    sec = row.get("section")
    if not sec or not isinstance(sec[0], (list, tuple)):
        return None
    import check_stack as cs  # stdlib + sketch_loader only; no cycle
    names = (ctx.stack or {}).get("poses", {}).get(pose, {}).get("vars_z_A", {})
    iv = sorted(tuple(sorted(float(cs.eval_expr(e, ctx.P, names)) for e in pc[:2])) for pc in sec)
    a, b = iv[0][0], iv[0][1]
    for lo, hi in iv[1:]:
        if lo > b + TOL_Z:
            return None
        b = max(b, hi)
    pl = (_feat(ctx, pose, row["id"]) or {}).get("place") or {}
    if abs(b - float(pl.get("half_width", b))) > TOL_Z:
        return None
    return (a, b)


def plan_outline(ctx, row, pose):
    """Plan outline of a row from the spec, the K7 plan test geometry (1.2 (c), LF-8: true XY outlines). Returns
    (kind, data, true) or None. kind 'annulus': data (a, b), the radial interval about the drill axis (a section row:
    ring, bearing, gear, gear hub; a round place centred on the axis: drill tube, cutter rim, keep-out). kind 'polys':
    data a list of convex pieces (radial or round place footprint; plan_poly pieces, each its own piece). true: the
    outline is the part's true plan section, the premise of a plan C pass (radial footprint drawn as a rectangle,
    round footprint drawn as a circle, section annulus, plan_poly piece); a circumscribing footprint (lift motor 42
    square in a circle, pinion trapezoid in its rectangle, depth-band disk) is a containment bound for F and G only."""
    rec = _feat(ctx, pose, row["id"])
    proj = row.get("projection")
    sec = _eval_section(ctx, row, pose)
    if sec is not None and not rec.get("place"):
        return ("annulus", sec, True)
    if rec.get("plan_pieces") and any(isinstance(pc, dict) and "annulus_slots" in pc for pc in row.get("plan_poly") or []):
        # 1.5 (d) P6b (Topologist P6i-top R-PK): the slotted annulus pieces are the row's true plan section (the round
        # place stays the K8 plan extent; premise: the pieces' hull radius equals place half_width, chords inside it)
        return ("polys", [list(p) for p in rec["plan_pieces"]], True)
    pl = rec.get("place")
    if pl:
        centred = abs(pl["r_in"]) < 1e-9 and abs(pl["r_out"]) < 1e-9
        if pl["footprint"] == "round" and centred:
            ab = _revolve_annulus(ctx, row, pose)   # 1.5 (c) p5f-B: piecewise revolve on the axis (box tie ring)
            if ab is not None:
                return ("annulus", ab, proj == "circle")
            return ("annulus", (0.0, float(pl["half_width"])), proj == "circle")
        true = (pl["footprint"] == "radial" and proj == "rectangle") or \
               (pl["footprint"] == "round" and proj == "circle" and abs(pl["r_in"] - pl["r_out"]) < 1e-9)
        return ("polys", [plan_footprint(row, rec)], bool(true))
    if rec.get("plan_pieces"):
        return ("polys", [list(p) for p in rec["plan_pieces"]], True)
    dep = rec.get("depth")
    if dep and row.get("kind") in ROUND_KINDS and row.get("axis") == "Z" and abs(dep[0] + dep[1]) < 1e-9:
        return ("annulus", (0.0, float(dep[1])), False)
    return None


def _radius_range(poly):
    """(least, greatest) distance from the drill axis (origin) to a convex piece (or segment, or point)."""
    rmax = max(math.hypot(x, y) for x, y in poly)
    if len(poly) >= 3 and _inside((0.0, 0.0), poly):
        return 0.0, rmax
    rmin = min(_pt_seg((0.0, 0.0), a, b) for a, b in _edges(poly))
    return rmin, rmax


def _annulus_vs_polys(ab, polys):
    a, b = ab
    dists, area = [], 0.0
    for poly in polys:
        rmin, rmax = _radius_range(poly)
        if rmax <= a:
            dists.append(a - rmax)
        elif rmin >= b:
            dists.append(rmin - b)
        else:
            dists.append(0.0)
            if len(poly) >= 3:
                area += overlap_area(poly, _ngon(0.0, 0.0, b)) - (overlap_area(poly, _ngon(0.0, 0.0, a)) if a > 1e-9 else 0.0)
    return min(dists), max(area, 0.0)


def _bbox_gap(A, B):
    ba, bb = bbox(A), bbox(B)
    return max(bb[0] - ba[1], ba[0] - bb[1], bb[2] - ba[3], ba[2] - bb[3], 0.0)


def outline_measure(OA, OB, need=TOL_C):
    """(distance, overlap area) between two plan outlines. Annulus pairs are exact (radial intervals about the axis);
    annulus against a piece uses the piece's radius range (exact distance; area by the circumscribing 128-gons).
    Pieces against pieces: when the bounding boxes are more than need + 1 apart the box gap is returned (a lower bound
    on the distance, overlap 0), else the exact convex measure."""
    ka, kb = OA[0], OB[0]
    if ka == "annulus" and kb == "annulus":
        (a1, b1), (a2, b2) = OA[1], OB[1]
        lo, hi = max(a1, a2), min(b1, b2)
        return max(a2 - b1, a1 - b2, 0.0), (math.pi * (hi * hi - lo * lo) if hi > lo else 0.0)
    if ka == "annulus":
        return _annulus_vs_polys(OA[1], OB[1])
    if kb == "annulus":
        return _annulus_vs_polys(OB[1], OA[1])
    g = _bbox_gap(OA[1], OB[1])
    if g > need + 1:
        return g, 0.0
    area = sum(overlap_area(p, q) for p in OA[1] for q in OB[1] if len(p) >= 3 and len(q) >= 3)
    return min(min_distance(p, q) for p in OA[1] for q in OB[1]), area


def outline_outside(O, p):
    """Distance by which point p lies outside outline O (0 inside or on it)."""
    if O[0] == "annulus":
        a, b = O[1]
        r = math.hypot(*p)
        return max(a - r, r - b, 0.0)
    best = None
    for poly in O[1]:
        d = 0.0 if (len(poly) >= 3 and _inside(p, poly)) else min(_pt_seg(p, q, r) for q, r in _edges(poly))
        best = d if best is None else min(best, d)
    return best


def sector_outside(sec, p):
    """Distance by which p lies outside the spec wedge (apex on the axis, theta +- half_angle, radius r), half-angle
    <= 90 (convex wedge)."""
    r = math.hypot(*p)
    if r < 1e-12:
        return 0.0
    phi = math.degrees(math.atan2(p[1], p[0]))
    d_ang = abs((phi - sec["theta"] + 180) % 360 - 180) - sec["half_angle"]
    d_edge = r * math.sin(math.radians(d_ang)) if 0 < d_ang < 90 else (r if d_ang >= 90 else 0.0)
    return max(r - sec["r"], d_edge, 0.0)


def sector_boundary(sec, step=1.0):
    th, ha, r = sec["theta"], sec["half_angle"], sec["r"]
    n = max(2, int(math.ceil(2 * ha / step)) + 1)
    arc = [(r * math.cos(math.radians(th - ha + 2 * ha * i / (n - 1))), r * math.sin(math.radians(th - ha + 2 * ha * i / (n - 1)))) for i in range(n)]
    edges = [(f * x, f * y) for x, y in (arc[0], arc[-1]) for f in (0.25, 0.5, 0.75)]
    return [(0.0, 0.0)] + arc + edges


def _plan_judge(cls, g_min, OA, OB, gap, measure=None):
    """One judgement for the K7 plan test (1.2 (c), LF-8 remainder). gap: z band gap (> TOL_C disjoint, |gap| <= TOL_C
    touching, < -TOL_C overlapping; None unknown, read as overlapping). Disjoint or touching bands settle F (no common
    volume, z-separated / z-touch); with overlapping bands F passes on plan overlap <= TOL_AREA; G on max(z gap, plan
    distance) >= g_min - TOL_C; a C pair with disjoint bands fails (z-separated). Plan C rule: bands touching and plan
    distance <= TOL_C (overlap allowed: one part stands on the other) is z-contact; bands overlapping, plan distance
    <= TOL_C and plan overlap <= TOL_AREA (side by side on a vertical face) is plan-contact; bands overlapping with plan
    overlap > TOL_AREA is interference. Premise of both C passes: both outlines are true plan sections (plan_outline
    true). Returns (ok, state, text, lower_bound)."""
    g = g_min or 0
    if cls == "N":
        return True, "N", "nested (declared)", None
    if cls not in ("C", "G", "F"):
        return False, "error", f"unknown class {cls}", None
    if cls == "F" and gap is not None and gap >= -TOL_C:
        # F forbids overlap only (gameplan K7 classes): z bands that touch leave no common volume whatever the plan
        # overlap (a drill tube standing on its head; the side-view analogue is touching pieces, state C)
        return True, ("z-separated" if gap > TOL_C else "z-touch"), f"z bands {gap:.3f} mm apart", max(gap, 0.0)
    if gap is not None and gap > TOL_C:
        if cls == "G" and gap >= g - TOL_C:
            return True, "z-separated", f"z bands {gap:.3f} mm apart, g_min {g}", gap
        if cls == "C":
            return False, "z-separated", f"C pair z-separated by {gap:.3f} mm (contact needs z bands within {TOL_C})", gap
    d, area = (measure or outline_measure)(OA, OB, g if cls == "G" else TOL_C)
    touch = gap is not None and gap >= -TOL_C
    if cls == "F":
        st = pair_state(d, area)
        return area <= TOL_AREA, st, f"plan distance {d:.3f} mm, overlap {area:.3f} mm2, z gap {_f3(gap)}, state {st}", d if area <= TOL_AREA else -area
    if cls == "G":
        zg = gap if (gap is not None and gap > 0) else 0.0
        lb = max(zg, d if area <= TOL_AREA else 0.0)
        ok = lb >= g - TOL_C
        return ok, ("G" if ok else "short"), (f"z gap {_f3(gap)}, plan distance {d:.3f} mm, overlap {area:.3f} mm2, lower bound {lb:.3f}, "
                                              f"g_min {g}, gap - g_min {lb - g:+.3f}"), lb
    true = OA[2] and OB[2]
    if touch:
        if d > TOL_C:
            return False, "open", f"z bands touch ({gap:.3f} mm), plan distance {d:.3f} mm (contact needs <= {TOL_C})", d
        if not true:
            return False, "z-contact", f"z-contact (plan overlap {area:.3f} mm2) needs true plan sections; a circumscribing outline certifies F and G only", 0.0
        return True, "z-contact", f"z bands touch ({gap:.3f} mm), plan distance {d:.3f} mm, plan overlap {area:.3f} mm2", 0.0
    if area > TOL_AREA:
        return False, "interference", f"z bands overlap {-gap if gap is not None else float('nan'):.3f} mm, plan overlap {area:.3f} mm2 (interference)", -area
    if d > TOL_C:
        return False, "open", f"z bands overlap, plan distance {d:.3f} mm (contact needs <= {TOL_C})", d
    if not true:
        return False, "plan-contact", "plan-contact needs true plan sections; a circumscribing outline certifies F and G only", 0.0
    return True, "plan-contact", f"z bands overlap, plan outlines touch (distance {d:.3f} mm, overlap {area:.3f} mm2)", 0.0


def _f3(v):
    return "none" if v is None else f"{v:.3f}"


def plan_fig(ctx, pose):
    """The figure that carries the plan drawing at pose: its own figure, else the one plan figure (spec plan_figure)."""
    if pose in ctx.figs:
        return ctx.figs[pose]
    pf = (ctx.spec.get("plan_figure") or {}).get("pose")
    if pf in ctx.figs:
        return ctx.figs[pf]
    return next(iter(ctx.figs.values())) if len(ctx.figs) == 1 else None


HULL_OFF = False   # HULL-B: True restores the refusal of a G pair with groove pieces on both sides


def _assess_pair(cls, g_min, PA, PB, gap, names=("a", "b"), groove=frozenset()):
    g = g_min or 0
    if cls == "N":
        return True, "N", "nested (declared)", None
    if cls not in ("C", "G", "F"):
        return False, "error", f"unknown class {cls}", None
    if gap is not None and gap > 0:
        if cls == "F":
            return True, "depth-separated", f"bands {gap:.3f} mm apart", gap
        if cls == "G" and gap >= g - TOL_C:
            return True, "depth-separated", f"bands {gap:.3f} mm apart, g_min {g}", gap
        if cls == "C" and gap > TOL_C:
            return False, "depth-separated", f"C pair depth-separated by {gap:.3f} mm (contact needs bands within {TOL_C})", gap
    nonconv = [n for n, PP in zip(names, (PA, PB)) if any(not is_convex(p) for p in PP)]
    if nonconv and not all(str(n).split()[0] in groove for n in nonconv):
        return False, "non-convex", f"non-convex piece in {nonconv}; split it in the spec", None
    if nonconv:   # 1.5 (c) fix pass (Software Engineer FIX 2): a groove piece measured as the simple polygon it is
        if all(any(not is_convex(p) for p in PP) for PP in (PA, PB)):
            if cls != "G" or HULL_OFF:
                return False, "non-convex", f"non-convex pieces on both sides {list(names)}; no measure", None
            # 1.5 (d) P6b (Topologist P6i-top R-CT, Designer P6i-des 1.3): G between two groove sides on their convex hulls;
            # the hull distance is a lower bound of the true distance (any two point sets), the hull overlap an upper bound
            HA = [convex_hull([(float(x), float(y)) for x, y in p]) for p in PA]
            HB = [convex_hull([(float(x), float(y)) for x, y in p]) for p in PB]
            dist, area = pair_measure(HA, HB)
            ok = area <= TOL_AREA and dist >= g - TOL_C
            return ok, ("G" if ok else "short"), (f"hull distance {dist:.3f} mm (lower bound), hull overlap {area:.3f} mm2, "
                                                  f"g_min {g}, gap - g_min {dist - g:+.3f}"), dist
        dist, area = pair_measure_nonconvex(PA, PB)
    else:
        dist, area = pair_measure(PA, PB)
    if gap is not None and gap > 0:
        if cls == "G":
            lb = max(gap, dist)
            ok = lb >= g - TOL_C
            return ok, ("G" if ok else "short"), (f"band gap {gap:.3f} mm, projected distance {dist:.3f} mm, lower bound {lb:.3f}, "
                                                  f"g_min {g}, gap - g_min {lb - g:+.3f}"), lb
        ok = dist <= TOL_C
        return ok, ("C" if ok else "open"), f"bands touch ({gap:.3f} mm), projected distance {dist:.3f} mm", dist
    st = pair_state(dist, area)
    ok = judge(cls, g, dist, area)
    txt = f"distance {dist:.3f} mm, overlap {area:.3f} mm2, state {st}"
    if cls == "G":
        txt += f", g_min {g}, gap - g_min {dist - g:+.3f}"
    return ok, st, txt, (dist if area <= TOL_AREA else -area)


# ======================================================================== spec lint (SW-1, TP-6, TP-8)

PRED_TARGET = {"below": "of", "above": "of", "clears_above": "of", "top_within": "of", "side": "of", "outboard": "of", "rests_on": "seat",
               "mirror_about_axis": "axis", "azimuth": "expr", "taper": "narrows", "face_rises": "toward",
               "ticks_radial": "count", "outline_matches": "pieces",
               "look_direction": "toward", "axes_not_inverted": "pred", "points": "dir",   # 1.3 P4 (s3_spec)
               "mirror_about_radial": "pred",   # P5f (Topologist FIX 6)
               "between": "below", "vertical_edge": "piece"}   # 1.4 P4 (O6): washer between; S4-d bore vertical


FRAME_VALUES = ("radial",)   # sense `frame` values a predicate may carry (outboard radial form, plan_xy only: TP1.2-1)
PHANTOM_STYLES = ("stand_in", "phantom")   # 2.R R4 (S2 M1 r15 F1): plan_style phantom, a designed overhead strut drawn in the
# legend's phantom brown out of the renderer as the stand-in style is; it states phantom_reason in place of stand_in_owner
PHANTOM_COLOUR_LINT = True   # 2.R R4: a phantom-style row is drawn in sc.STAND_IN_COLOR, phantom line (PHC); False is pre-R4
def _dash_of(a_or_ls):
    """The unscaled dash pattern of an artist or a line style (offset, dashes); solid reads (0, None)."""
    if hasattr(a_or_ls, "_unscaled_dash_pattern"):
        return tuple(map(str, a_or_ls._unscaled_dash_pattern))
    from matplotlib.lines import _get_dash_pattern
    return tuple(map(str, _get_dash_pattern(a_or_ls)))


STAND_IN_OWNER = re.compile(r"\bStep\s+\d+(?:\.\d+)?\b|\b[Ss][1-6]\b")   # TP1.2-18: a Step id or a sketch id


def sense_lint(rows):
    """Spec errors in sense rows, one per bad predicate, never an exception. Returns (issues, ids of bad predicates)."""
    issues, bad = [], set()
    for row in rows:
        for pr in row.get("sense") or []:
            nonstr = [k for k in pr if not isinstance(k, str)]
            kind = pr.get("pred")
            need = PRED_TARGET.get(kind)
            msg = None
            if nonstr:
                msg = (f"{row['id']} {kind}: spec error, non-string key {nonstr[0]!r} (YAML 1.1 reads on/off/yes/no as booleans)"
                       + (f"; missing key '{need}'" if need and need not in pr else ""))
            elif need is None:
                msg = f"{row['id']}: spec error, unknown predicate {kind!r}"
            elif need not in pr:
                msg = f"{row['id']} {kind}: spec error, missing key '{need}'"
            elif "frame" in pr and pr["frame"] not in FRAME_VALUES:
                # Topologist 1.2 (c) NOTE 2 (1.3 step 0 R5 c): plan reads any frame value as radial; only a known value passes
                msg = f"{row['id']} {kind}: spec error, unknown frame {pr['frame']!r} (known: {', '.join(FRAME_VALUES)})"
            if msg:
                issues.append(msg)
                bad.add(id(pr))
    return issues, bad


def duplicate_ids(rows):
    seen, dup = set(), []
    for r in rows:
        if r["id"] in seen and r["id"] not in dup:
            dup.append(r["id"])
        seen.add(r["id"])
    return dup


# ======================================================================== K1 literals, soft keys, figure settings

# 1.5 step 0 R8 (S6-b, TP1.1-6): the drawing helpers a script calls take every geometric parameter from the script (keys
# or arguments K1 scans); a default value in the helper is a number K1 never sees. {helper: geometric parameters}.
GEOM_HELPERS = {"draw_gear_section": ("r_in", "r_out", "z0", "z1", "rise")}
# 1.5 P0F (TP1.5-5): numeric defaults of sketch_common functions a script calls are refused unless listed here
# {function: {parameter: reason}}; each is a tolerance or a sampling step, no geometry (AST scan of the four scripts' calls).
HELPER_DEFAULT_EXEMPT = {"poly_chord": {"tol": "chord tolerance (data mm), not geometry"},
                         "union_boundary": {"tol": "vertex merge tolerance, not geometry"},
                         "sector_boundary": {"step": "arc sampling step (deg), not geometry"},
                         "groove_section_polys": {"n_arc": "arc sample count of the drawn and checked groove piece (1.5 (d) P6), not geometry"}}


def helper_default_issues(tree):
    """K1 premise (R8, TP1.5-5): for each GEOM_HELPERS helper the script calls, every geometric parameter of the helper as
    it stands in this module has no default; and every sketch_common function the script calls (by name, as the call
    set reads it) carries no numeric default outside HELPER_DEFAULT_EXEMPT."""
    import inspect
    called = {n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
              for n in ast.walk(tree) if isinstance(n, ast.Call)}
    out = []
    g = globals()
    for h in sorted(called):
        fn = g.get(h)
        if not inspect.isfunction(fn):   # a function the module holds by that name (one planted on it included)
            continue
        for p, q in inspect.signature(fn).parameters.items():
            d = q.default
            if (isinstance(d, (int, float)) and not isinstance(d, bool) and p not in HELPER_DEFAULT_EXEMPT.get(h, {})
                    and not (h in GEOM_HELPERS and p in GEOM_HELPERS[h])):
                out.append(f"{h}() parameter {p} defaults to {d!r} inside sketch_common (numeric default outside the K1 scan, "
                           f"not in HELPER_DEFAULT_EXEMPT)")
    for h, params in GEOM_HELPERS.items():
        if h not in called:
            continue
        sig = inspect.signature(globals()[h])
        for p in params:
            q = sig.parameters.get(p)
            if q is None:
                out.append(f"{h}() has no parameter {p} (geometric parameter outside the K1 scan)")
            elif q.default is not inspect.Parameter.empty:
                out.append(f"{h}() parameter {p} defaults to {q.default!r} inside sketch_common (outside the K1 scan)")
    return out


FIG_CALLS = {"figure", "subplots", "set_aspect", "grid", "set_size_inches", "set_dpi", "set_figwidth",
             "set_figheight", "minorticks_on", "minorticks_off", "Figure"}
FIG_KWARGS = {"figsize", "dpi"}


def k1(ctx):
    issues = []
    for path in ctx.script_paths:
        tree = ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))
        name = Path(path).name
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                if node.value not in K1_ALLOWED:
                    issues.append(f"{name}:{node.lineno} literal {node.value!r}")
            elif isinstance(node, ast.Compare):
                soft = [n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and n.value in SOFT_KEYS]
                if soft:
                    issues.append(f"{name}:{node.lineno} comparison with soft key {soft[0]}")
            elif isinstance(node, ast.Call):
                fn = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
                if fn in FIG_CALLS:
                    issues.append(f"{name}:{node.lineno} figure setting {fn}() outside setup_figure")
                for kw in node.keywords:
                    if kw.arg in FIG_KWARGS:
                        issues.append(f"{name}:{node.lineno} figure keyword {kw.arg}= outside setup_figure")
        issues += [f"{name}: {m}" for m in helper_default_issues(tree)]
    files = ", ".join(Path(p).name for p in ctx.script_paths) or "no script"
    return result("K1", not issues, _summ(issues) if issues else f"no literal outside {sorted(K1_ALLOWED)}, no soft-key comparison, no figure setting ({files})",
                  measured=len(issues), threshold=0, n_issues=len(issues))


# ======================================================================== K2 provenance

KEYS_READ_RPT = True   # Step 2 2.R R1 (R2-17i, Design Note 46 D12 A): a record's keys_read takes the keys its reported()
# reads (the --stale blind spots: the S1 W_kg items read through the mass report, the S3 lift-speed keys of lift_pullout and
# n_crit); False is the pre-2.R scope, checks and spec rows only (KRS-B by deletion)


def keys_read_of(spec, P, check_keys, rpt_keys):
    """keys_read of a record: {key: {value, origin, status}} over the spec row keys, the keys the checks read and, with
    KEYS_READ_RPT, the keys reported() read; keys in neither params.yaml nor the overlay are left out."""
    keys = set(spec_keys(spec)) | set(check_keys)
    if KEYS_READ_RPT:
        keys |= set(rpt_keys)
    out = {}
    for k in sorted(keys):
        if P.has(k):
            out[k] = {"value": P.get(k), "origin": P.origin(k), "status": P.leaf(k).get("status")}
    return out


def spec_keys(spec):
    keys = []
    for row in spec.get("features", []):
        keys += list(row.get("keys") or [])
        if row.get("label") and row["label"].get("key") is not None:   # 1.5 (d) P6b: a text-only callout has no key
            keys.append(row["label"]["key"])
    return keys


K7_RELIEF_RULING = re.compile(r"Design Note \d+")


def k7_relief_issues(spec):
    """2.R R1b (Design Note 47 addendum (b)): a K7 neighbour that carries `relief` (a g_min below the seed g_min, granted by
    a ruling) states seed > g_min, a ruling naming a Design Note and a non-empty premise; only a G pair is relieved."""
    out = []
    for row in spec.get("features") or []:
        for nb in row.get("neighbours") or []:
            rl = nb.get("relief")
            if rl is None:
                continue
            tag = f"K7 relief {row.get('id')}|{nb.get('id')}"
            if not isinstance(rl, dict):
                out.append(f"{tag}: not a mapping")
                continue
            if nb.get("class") != "G":
                out.append(f"{tag}: class {nb.get('class')} (only a G pair is relieved)")
            try:
                seed, g = float(rl.get("seed")), float(nb.get("g_min"))
                if not seed > g:
                    out.append(f"{tag}: seed {seed:g} not above g_min {g:g}")
            except (TypeError, ValueError):
                out.append(f"{tag}: seed or g_min not a number")
            if not K7_RELIEF_RULING.search(str(rl.get("ruling") or "")):
                out.append(f"{tag}: ruling names no Design Note")
            if not str(rl.get("premise") or "").strip():
                out.append(f"{tag}: no premise")
    return out


PLAN_CONVEX_LINT = True   # 2.R R4 (Topologist FIX 1, PLANCVX): every plan_poly piece is convex (the plan K7 path, min_distance,
# _inside and the K8 plan extents read the pieces as convex); groove rows are measured as simple polygons and are exempt.
# False is the pre-R4 code (PLANCVX-B by deletion)


def plan_convex_issues(spec, stack):
    """K2 premise lint (2.R R4, Topologist FIX 1): a plan_poly piece of three or more vertices that is not convex, at any
    pose, outside the groove rows."""
    if not PLAN_CONVEX_LINT or not stack:
        return []
    groove = groove_rows(spec.get("features"))
    out, seen = [], set()
    for pose, pv in (stack.get("poses") or {}).items():
        for rid, rec in (pv.get("features") or {}).items():
            if rid in groove:
                continue
            for i, pc in enumerate(rec.get("plan_pieces") or []):
                if len(pc) >= 4 and not is_convex(pc) and (rid, i) not in seen:
                    seen.add((rid, i))
                    out.append(f"{rid} plan piece {i} not convex at {pose} ({len(pc)} vertices; split it in the spec, PLANCVX)")
    return out


def k2(ctx):
    P, issues = ctx.P, []
    for k in spec_keys(ctx.spec):
        if not P.has(k):
            issues.append(f"spec key {k} resolves in neither params.yaml nor the overlay")
    for k in P.shadowed:
        issues.append(f"overlay key {k} shadows params.yaml")
    for d in getattr(P, "duplicates", None) or []:   # 1.5 (c) duplicate-key lint (Loftsman P2f2 N1)
        issues.append(f"overlay duplicate key {d}")
    for d in getattr(P, "params_duplicates", None) or []:   # 1.5 (c) fix pass (Software Engineer FIX 3): every YAML loaded
        issues.append(f"params.yaml duplicate key {d}")
    for d in getattr(ctx.spec, "duplicates", None) or []:
        issues.append(f"{getattr(getattr(ctx.spec, 'path', None), 'name', None) or 'spec'} duplicate key {d}")
    for k, leaf in P.overlay.items():
        if leaf.get("_malformed"):
            issues.append(f"overlay {k}: {leaf['_malformed']}")
            continue
        miss = [f for f in LEAF_FIELDS if f not in leaf]
        if miss:
            issues.append(f"overlay {k}: missing {miss}")
        if not str(leaf.get("source") or "").strip():
            issues.append(f"overlay {k}: empty source")
        if leaf.get("status") not in LEGAL_STATUS:
            issues.append(f"overlay {k}: status {leaf.get('status')!r} not in {LEGAL_STATUS}")
        if leaf.get("status") == "DECLARED" and not CITATION.search(str(leaf.get("source") or "")):
            issues.append(f"overlay {k}: DECLARED without [CP §n, mm:ss] or [DN23]")
    issues += k7_relief_issues(ctx.spec)
    issues += plan_convex_issues(ctx.spec, getattr(ctx, "stack", None))   # a K2 fixture context may carry no stack (K7R)
    expr_issues, n_expr = expr_agreement_issues(P)
    issues += expr_issues
    n = len(P.overlay)
    return result("K2", not issues, _summ(issues) if issues else f"{len(spec_keys(ctx.spec))} spec keys resolve; {n} overlay leaves sourced, legal status, no shadow; "
                  f"{n_expr} expr leaves agree within {TOL_Z}",
                  measured=len(issues), threshold=0, n_issues=len(issues))


# The member-top chain (1.3 open O2): these overlay leaves, when present, must carry exactly this expr (whitespace-free
# comparison), so neither deleting nor rewriting the expr silences the agreement lint (Loftsman P0L FIX 1).
EXPR_REQUIRED = {
    "jackscrew.top_guide_z": "jackscrew.anchor_z + jackscrew.length",
    "frame_upper.member_length": "jackscrew.top_guide_z + profile.height - base.plate_thickness",
    "frame_upper.member_length_rail": "jackscrew.top_guide_z + profile.height",
}


def expr_agreement_issues(P):
    """1.3 step 0 R2 (O2): an overlay leaf with an `expr` field (arithmetic in other keys, check_stack.eval_expr) fails
    when |value - eval(expr)| > TOL_Z. Premise of every DERIVED literal that carries one (jackscrew.top_guide_z,
    frame_upper.member_length, frame_upper.member_length_rail mandatory). The evaluation does not add to P.accessed, so
    a record's keys_read is unchanged by the lint. Returns (issues, leaves with expr)."""
    import check_stack as cs  # stdlib + sketch_loader only; no cycle
    issues, n = [], 0
    norm = lambda e: "".join(str(e).split())  # noqa: E731
    for k, want in EXPR_REQUIRED.items():   # Loftsman P0L FIX 1: the chain premise is a check, not a convention
        leaf = P.overlay.get(k)
        if not isinstance(leaf, dict) or leaf.get("_malformed"):
            continue
        if "expr" not in leaf:
            issues.append(f"overlay {k}: expr required ({want}) (Loftsman P0L FIX 1)")
        elif norm(leaf["expr"]) != norm(want):
            issues.append(f"overlay {k}: expr altered, has {leaf['expr']!r}, required {want!r} (Loftsman P0L FIX 1)")
    acc = dict(P.accessed)
    try:
        for k, leaf in P.overlay.items():
            if not isinstance(leaf, dict) or "expr" not in leaf or leaf.get("_malformed"):
                continue
            n += 1
            try:
                v = cs.eval_expr(leaf["expr"], P, {})
            except Exception as e:  # noqa: BLE001
                issues.append(f"overlay {k}: expr {leaf['expr']!r} does not evaluate ({type(e).__name__}: {e})")
                continue
            val = P.get(k)
            if not isinstance(val, (int, float)) or isinstance(val, bool) or not isinstance(v, (int, float)):
                issues.append(f"overlay {k}: expr {leaf['expr']!r} on a non-numeric value {val!r}")
            elif abs(val - v) > TOL_Z:
                issues.append(f"overlay {k}: value {val:g} vs expr {leaf['expr']} = {v:.2f}, {abs(val - v):.2f} apart")
    finally:
        P.accessed.clear()
        P.accessed.update(acc)
    return issues, n


# ======================================================================== K3 plot conventions

def _grid_on(axis, which):
    ticks = axis.get_major_ticks() if which == "major" else axis.get_minor_ticks()
    return bool(ticks) and any(t.gridline.get_visible() for t in ticks)


K3_TABLE_OFF = False   # K3-T-Z red form by deletion (1.6 (c)): True judges a table Axes as a drawing Axes


def table_axes(ctx):
    """H-S5-2 (1.6 (c), Software Engineer ruling): True for the sub-context of an inset whose spec entry carries
    `table: true` (S5 bought_table)."""
    if getattr(ctx, "axes_role", "main") != "inset" or K3_TABLE_OFF:
        return False
    par = getattr(ctx, "parent", None)
    return any(d.get("id") == getattr(ctx, "axes_id", None) and d.get("table") for d in ((par.spec if par else None) or {}).get("insets") or [])


def table_axes_issues(ctx, name, fig):
    """K3 on a table Axes: title carries the view, the Axes carries its declared id, and its rectangle (figure fraction,
    as placed) does not overlap the main Axes rectangle. Axis, grids, (mm) labels and aspect are the table's own."""
    ax, out = fig.axes[0], []
    if ctx.view not in ax.get_title():
        out.append(f"{name}: table Axes {ctx.axes_id} title {ax.get_title()!r} lacks view {ctx.view}")
    if getattr(ax, "sketch_axes", None) != ctx.axes_id:
        out.append(f"{name}: table Axes id {getattr(ax, 'sketch_axes', None)!r} is not {ctx.axes_id}")
    main_id = main_axes_id((ctx.parent.spec or {}).get("view"))
    mains = [a for a in real_figure(fig).axes if getattr(a, "sketch_axes", None) == main_id]
    a = ax.get_position(original=True)
    for m in mains:
        b = m.get_position(original=True)
        w, h = min(a.x1, b.x1) - max(a.x0, b.x0), min(a.y1, b.y1) - max(a.y0, b.y0)
        if w > 1e-9 and h > 1e-9:
            out.append(f"{name}: table Axes {ctx.axes_id} overlaps the main Axes ({w:.3f} x {h:.3f} figure fraction)")
    return out


def k3(ctx):
    issues = []
    table = table_axes(ctx)
    for name, fig in ctx.figs.items():
        ax = fig.axes[0]
        view = ctx.view
        if table:
            issues += table_axes_issues(ctx, name, fig)
            continue
        if len(fig.axes) > 1 and not (ctx.spec or {}).get("insets"):
            issues.append(f"{name}: {len(fig.axes)} Axes in the figure, spec declares no inset (checks read the first Axes only)")
        if view not in ax.get_title():
            issues.append(f"{name}: title {ax.get_title()!r} lacks view {view}")
        for lab, txt in (("x", ax.get_xlabel()), ("y", ax.get_ylabel())):
            if not txt.strip().endswith("(mm)"):
                issues.append(f"{name}: {lab} label {txt!r} lacks (mm)")
        if ax.get_aspect() not in ("equal", 1.0):
            issues.append(f"{name}: aspect {ax.get_aspect()!r}")
        for which in ("major", "minor"):
            if not (_grid_on(ax.xaxis, which) and _grid_on(ax.yaxis, which)):
                issues.append(f"{name}: {which} grid off")
        if getattr(ctx, "axes_role", "main") == "inset":
            continue   # 1.3 P4 (TP-7): figure size and dpi belong to the figure, judged with the main Axes
        need = figsize_for(view, getattr(real_figure(fig), "sketch_layout", None))   # the size setup_figure drew it for
        w, h = fig.get_size_inches()
        if w < need[0] - 1e-9 or h < need[1] - 1e-9:
            issues.append(f"{name}: figsize ({w:.1f}, {h:.1f}) below {need}")
        if abs(fig.dpi - DPI) > 1e-9:
            issues.append(f"{name}: dpi {fig.dpi:g} not {DPI}")
    if getattr(ctx, "axes_role", "main") == "main":
        issues += text_clip_issues(ctx)
    sp_ = (ctx.spec or {}).get("scale_premise") or {}
    if sp_ and (sp_.get("axes") or main_axes_id((ctx.spec or {}).get("view"))) == getattr(ctx, "axes_id", main_axes_id((ctx.spec or {}).get("view"))):
        issues += scale_premise_issues(ctx)   # P6l-des: judged in the Axes the premise names (default the main Axes)
    if table and not issues:   # H-S5-2: a table Axes is judged for title, id and placement only
        return result("K3", True, f"{len(ctx.figs)} figure(s): table Axes {ctx.axes_id}, title with view {ctx.view}, Axes id, clear of the main Axes",
                      measured=0, threshold=0, n_issues=0)
    return result("K3", not issues, _summ(issues) if issues else f"{len(ctx.figs)} figure(s): one Axes, title, (mm) labels, equal aspect, grids, figsize, dpi {DPI}; every text inside the saved image",
                  measured=len(issues), threshold=0, n_issues=len(issues))


SCALE_PREMISE_OFF = False   # SCALE-B form by deletion: True skips the lint (pre-P6d)


def scale_premise_issues(ctx):
    """1.5 (d) P6d (Designer P6k-des 1, S3): spec `scale_premise: {lower, upper, clearances}`: the first Axes of every
    figure draws at least clearances x COLLINEAR_PX_MIN px per the least free gap (upper z_min - lower z_max over every
    stack pose), so that many rule (l) clearances fit in the gap at the saved scale (S3: 2 x 12 px in the 10.84 mm between
    the anchor-block top and the nut bottom at capture_end, 2.214 px/mm). Judged on figures drawn with the sketch layout
    (the sketch script); fixture and record drawers keep FIGSIZE."""
    sp = (ctx.spec or {}).get("scale_premise")
    if not sp or SCALE_PREMISE_OFF:
        return []
    out, gaps = [], []
    if sp.get("gap_key"):   # P6l-des: a gap given by a params key (S4 detail D: nut.washer_pocket_depth, the washer slot)
        gaps.append((float(ctx.P.get(sp["gap_key"])), "every pose"))
        sp = dict(sp, lower=sp["gap_key"], upper="(key)")
    for pz, v in ((ctx.stack or {}).get("poses") or {}).items() if not sp.get("gap_key") else ():
        f = v.get("features") or {}
        lo, up = f.get(sp["lower"]) or {}, f.get(sp["upper"]) or {}
        if lo.get("z_max") is None or up.get("z_min") is None:
            out.append(f"scale premise: {sp['lower']} or {sp['upper']} has no z band at {pz}")
            continue
        gaps.append((up["z_min"] - lo["z_max"], pz))
    if not gaps:
        return out
    g, gp = min(gaps)
    if g <= 0:
        return out + [f"scale premise: no free gap between {sp['lower']} and {sp['upper']} at {gp} ({g:.2f} mm)"]
    need = float(sp.get("clearances", 2)) * COLLINEAR_PX_MIN / g
    for name, fig in ctx.figs.items():
        if getattr(real_figure(fig), "sketch_layout", None) != ctx.spec.get("sketch"):
            continue   # a fixture or record drawer (setup_figure without the sketch layout, FIGSIZE; P6c Correction 8)
        ax = fig.axes[0]
        ax.apply_aspect()
        (a, b) = ax.transData.transform([(0, 0), (1, 0)])
        k = math.hypot(b[0] - a[0], b[1] - a[1])
        if k < need - 1e-9:
            out.append(f"{name}: scale {k:.3f} px/mm below the scale premise {need:.3f} ({sp.get('clearances', 2)} x "
                       f"{COLLINEAR_PX_MIN:g} px in the {g:.2f} mm gap {sp['lower']} to {sp['upper']} at {gp})")
    return out


def saves_tight(paths):
    """True when every savefig call in the scripts passes bbox_inches="tight" (and there is at least one)."""
    calls = []
    for path in paths:
        tree = ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "savefig":
                calls.append(any(kw.arg == "bbox_inches" and isinstance(kw.value, ast.Constant) and kw.value.value == "tight"
                                 for kw in node.keywords))
    return bool(calls) and all(calls)


def text_clip_issues(ctx):
    """1.2 (h), Designer M1 S1 r5 F1: every Text of the figure (labels, notes, tags, title) lies inside the saved image.
    The saved image is the figure canvas, or the tight bounding box of every artist when every savefig call of the
    script passes bbox_inches="tight" (premise read from the script source; a fixture without a script is held to the
    canvas). Window extents in pixels, tolerance half a pixel."""
    out = []
    tight = saves_tight(ctx.script_paths) if ctx.script_paths else False
    for name, fig in ctx.figs.items():
        fig = real_figure(fig)   # 1.3 P4: every Axes of the figure, the inset included
        r = fig.canvas.get_renderer()
        box = fig.get_tightbbox(r).transformed(fig.dpi_scale_trans) if tight else fig.bbox
        texts = [t for ax in fig.axes for t in ax.texts] + list(fig.texts) + [ax.title for ax in fig.axes]
        for t in texts:
            if not t.get_visible() or not t.get_text():
                continue
            e = t.get_window_extent(r)
            over = max(box.x0 - e.x0, box.y0 - e.y0, e.x1 - box.x1, e.y1 - box.y1)
            if over > 0.5:
                first = t.get_text().splitlines()[-1][:60] if t.get_text().splitlines() else t.get_text()[:60]
                out.append(f"{name}: text {first!r} runs {over:.0f} px outside the saved image")
    return out


# ======================================================================== K4 labels carry their dimension

def applies(row, pose):
    return not row.get("poses") or pose in row["poses"]


@_scoped_label_rules(_ctx_spec)   # P9r3b (Design Note 40 R1): the label rules scoped to this call
def k4(ctx):
    """Each labelled row's annotation is located by gid label:<id> (SW-3) and must carry the row's text and key value."""
    issues, n = [], 0
    # P9b: R1, R2 read from this spec (P9r3b: set by the label_rules scope of the decorator)
    for pose, fig in ctx.figs.items():
        anns = {t.get_gid(): t.get_text() for t in fig.axes[0].texts if t.get_gid()}
        for row in ctx.spec.get("features", []):
            if row.get("label_home") and f"label:{row['id']}" in anns:   # P5f (SW FIX 5)
                issues.append(f"{pose}/{row['id']}: label drawn outside its home Axes {row['label_home']}")
            if not row.get("label") or not label_applies(row, pose):
                continue
            n += 1
            lab = row["label"]
            want = label_value(lab, ctx.P, ctx.spec)   # 1.3 P4: expr, value_from and fmt "s" labels
            txt = anns.get(f"label:{row['id']}")
            if txt is None:
                issues.append(f"{pose}/{row['id']}: no annotation label:{row['id']}")
                continue
            if " ".join(lab["text"].split()) not in " ".join(txt.split()):   # 1.5 (h) r2: a label wrapped on two lines by the white-space search reads as one
                issues.append(f"{pose}/{row['id']}: label {txt!r} lacks text {lab['text']!r}")
                continue
            if lab.get("stack_z"):   # 1.3 (h) r6 (M1 S3 r5 F2): the printed z_S against check_stack nut_z at the named pose
                pz_ = lab.get("pose_of")
                st_ = (ctx.parent.stack if getattr(ctx, "parent", None) is not None else ctx.stack) or {}
                vz = ((st_.get("poses") or {}).get(pz_) or {}).get("vars_z_A", {}).get(lab.get("stack_name", "nut_z"))
                import check_stack as _cs
                m_ = re.search(r"z_S (-?\d+(?:\.\d+)?)", txt)
                if vz is None or m_ is None:
                    issues.append(f"{pose}/{row['id']}: label {txt!r} stack_z without a z_S value or pose_of {pz_!r}")
                elif abs(float(m_.group(1)) - _cs.to_shop_floor(vz, ctx.P)) > TOL_Z:
                    issues.append(f"{pose}/{row['id']}: label {txt!r} z_S {m_.group(1)} against check_stack {lab.get('stack_name', 'nut_z')} "
                                  f"at {pz_} {_cs.to_shop_floor(vz, ctx.P):.2f}, off {float(m_.group(1)) - _cs.to_shop_floor(vz, ctx.P):+.2f} (K4 stack_z)")
                continue
            if lab.get("cases"):   # 1.3 (h) r5 (M1 S3 r4 F1): every case value as load_cases per_screw prints it
                for cid, nm, v in label_cases(lab, ctx.P, ctx.spec):
                    if v is None or f"{nm} {v}" not in txt:
                        issues.append(f"{pose}/{row['id']}: label {txt!r} lacks case {cid} {nm!r} {v} (load_cases per_screw; K4 cases)")
                continue
            if want is None:
                continue   # 1.3 P4: no single value (a list key or a spec block); the text carries it
            if lab.get("fmt") == "s" and not lab.get("expr"):
                if want not in txt.replace(lab["text"], " "):
                    issues.append(f"{pose}/{row['id']}: label {txt!r} lacks the value {want!r} ({lab.get('value_from') or lab['key']})")
                continue
            nums = NUMBER.findall(txt.replace(lab["text"], " "))
            if not nums:
                issues.append(f"{pose}/{row['id']}: label {txt!r} carries no number (want {want} from {lab['key']})")
            elif not any(abs(float(m) - float(want)) < 1e-9 for m in nums):
                issues.append(f"{pose}/{row['id']}: label {txt!r} number differs from {('expr ' + lab['expr']) if lab.get('expr') else lab['key']} = {want}")
    for pose, fig in ctx.figs.items():   # 1.4 P6 (Designer P3a FIX 1): sub-artist labels, read where the sub-artist is drawn
        ax_ = fig.axes[0]
        drawn_ = tagged(ax_)
        anns_ = {t.get_gid(): t for t in ax_.texts if t.get_gid()}
        for sr in sub_label_rows(ctx.spec):
            if (SUBLABEL_HOME and SUBH_DRAWN and getattr(ctx, "axes_id", None) is not None and applies(sr, pose)
                    and drawn_.get(sr["sub_of"]) and not drawn_.get(sr["id"])):   # P6l-swe 4: premise of SUBLABEL_HOME
                issues.append(f"{pose}/{sr['id']}: labelled sub-artist not drawn in its row's label home {ctx.axes_id} (K4 sub home)")
            if not label_applies(sr, pose) or not drawn_.get(sr["id"]):
                continue
            n += 1
            issues += [f"{pose}/{sr['id']}: {m}" for m in sub_label_issues(ctx, ax_, sr, anns_.get(f"label:{sr['id']}"))]
    issues += figure_note_issues(ctx)
    issues += label_rule_issues(ctx)   # P9b: R1, R2, R3 premises
    issues += leader_issues(ctx)
    issues += text_overlap_issues(ctx)   # 1.3 (h) r2: K4 (i), Designer M1 S3 r1 F2, F3
    if getattr(ctx, "axes_role", "main") == "main":   # 1.3 (h) r6: load literals, anchor record, frac lint, collinearity
        issues += load_literal_issues(ctx.spec, ctx.P)
    issues += anchor_record_issues(ctx)
    issues += callout_leg_issues(ctx)   # 1.5 (d) P6c (P6j-swe 4.4, Designer P6j-des 1.3 premise)
    issues += own_callout_issues(ctx)   # 1.5 (d) P6d (Designer P6k-des 2): the S3 own-artist callout form
    issues += collinear_issues(ctx)
    np_iss, np_rec, np_fir = k4_np(ctx)   # 1.5 step 0 R2: K4 (n) to (p) on the drawn leader, with their premise
    issues += np_iss
    extra = {}
    if np_rec:
        extra["k4_np_exempt"] = {"record": np_rec, "note": K4NP_EXEMPT[np_rec], "firings": np_fir}
    for pose, fig in ctx.figs.items():   # 1.3 P1R: the placer's UNPLACEABLE candidate tables go into the record
        for fid, u in ((getattr(fig.axes[0], "_sc_placer", None) or {}).get("unplaceable") or {}).items():
            extra.setdefault("unplaceable", {})[f"{pose}/{fid}"] = u
    ok_txt = f"{n} label(s) carry their key value, each leader ends on its part, no two leaders cross; figure note names every not_drawn part"
    if np_rec:
        ok_txt += f"; K4 (n) to (p): exempt, accepted before K4 (n) to (p): {np_rec} ({len(np_fir)} firing(s) listed)"
    return result("K4", not issues, _summ(issues) if issues else ok_txt,
                  measured=len(issues), threshold=0, n_issues=len(issues), **extra)


NOTE_GID = "note:figure_note"
CALL_START_PX = 0.05   # px: the legs of one callout start at one point (P6j-swe 4.4)


OWNCALL_OFF = False   # OWNCALL-B form by deletion: True skips the lint (pre-P6d)


def own_callout_issues(ctx):
    """1.5 (d) P6d (Designer P6k-des 2, S3 callout scope): a callout row either draws no own artist (the S6 form, judged by
    callout_leg_issues) or draws its own Line2D leaders (the S3 form: hold_callout stub, sync_callout dotted leaders), each
    with one end on a leaders_to row's drawn ink (within TOL_Z) or inside a closed piece of it."""
    if OWNCALL_OFF:
        return []
    out = []
    rows = {r["id"]: r for r in ctx.spec.get("features", []) if r.get("kind") == "callout"}
    for pose, fig in (ctx.figs or {}).items():
        ax = fig.axes[0]
        if getattr(ax, "_sc_stub_at", None) is not None:
            continue
        tg = tagged(ax)
        for cid, row in rows.items():
            tgts = list(row.get("leaders_to") or [])
            for a in tg.get(cid) or []:
                if not hasattr(a, "get_xydata"):
                    continue
                xy = [tuple(map(float, p)) for p in a.get_xydata()]
                if len(xy) < 2:
                    continue
                inks = [ink_pieces(ax, t) for t in tgts]
                if not any(ink_distance(e, ink) <= TOL_Z for e in (xy[0], xy[-1]) for ink in inks if ink):
                    out.append(f"{pose}/{cid}: own leader ({xy[0][0]:.2f}, {xy[0][1]:.2f}) to ({xy[-1][0]:.2f}, {xy[-1][1]:.2f}) "
                               f"has no end on the ink of {', '.join(tgts) or 'a leaders_to row'} (own-artist callout form)")
    return out


def callout_leg_issues(ctx):
    """1.5 (d) P6c (P6j-swe 4.1 to 4.4; Designer P6j-des 1.3): a callout row drawn in the S6 form (scripts that set
    ax._sc_stub_at, the stub_at points of its callouts) draws no artist under its own id and len(leaders_to) leaders
    (label:<id>, label:<id>@<target> for the further targets) from one drawn start (within CALL_START_PX), each ending
    within NP_END_MM (paper) of its target's drawn ink. Premise of stub_at (Designer 1.3): the stub_at point lies within
    TOL_Z of the target's drawn ink (the placer offers it first; a leg that fails the leader rules there takes the next
    anchor on the target)."""
    out = []
    rows = {r["id"]: r for r in ctx.spec.get("features", [])}
    for pose, fig in (ctx.figs or {}).items():
        ax = fig.axes[0]
        stubs = getattr(ax, "_sc_stub_at", None)
        if stubs is None:
            continue
        rnd = real_figure(ax.figure).canvas.get_renderer()
        kx = abs(ax.transData.transform([(1, 0)])[0][0] - ax.transData.transform([(0, 0)])[0][0])
        end_d = NP_END_MM * real_figure(ax.figure).dpi / 25.4 / kx
        anns = {t.get_gid(): t for t in ax.texts if (t.get_gid() or "").startswith("label:") and hasattr(t, "xy")}
        for cid, row in rows.items():
            if row.get("kind") != "callout":
                continue
            aid = getattr(ax, "sketch_axes", None)
            if aid is not None and row.get("axes") and aid not in row["axes"]:
                continue
            if f"label:{cid}" not in anns and not tagged(ax).get(cid):
                continue
            lt = list(row.get("leaders_to") or [])
            if tagged(ax).get(cid):
                out.append(f"{pose}/{cid}: {cid} draws its own artist ({len(tagged(ax)[cid])}); a callout is drawn as its leaders (P6j-swe 4.1)")
            legs = [g for g in callout_leg_gids(ctx.spec, cid) if g in anns]
            if len(legs) != len(lt):
                out.append(f"{pose}/{cid}: {len(legs)} leader{'s' if len(legs) != 1 else ''} for {len(lt)} target{'s' if len(lt) != 1 else ''}")
            starts = []
            for g in legs:
                t = anns[g]
                tgt = leader_own_row(g, ctx.spec, ax)
                d = drawn_leader(t, rnd)
                if d is not None:
                    starts.append(d[0])
                xy = tuple(float(v) for v in t.xy)
                ink = ink_pieces(ax, tgt)
                dd = ink_distance(xy, ink) if ink else float("inf")
                if dd > end_d:
                    out.append(f"{pose}/{g[len('label:'):]}: leg ends {dd:.2f} off {tgt}'s drawn ink (callout leg)")
                st = (stubs.get(cid) or {}).get(tgt)
                if st is not None:
                    ds = ink_distance(tuple(st), ink) if ink else float("inf")
                    if ds > TOL_Z:
                        out.append(f"{pose}/{cid}: stub_at point ({st[0]:.2f}, {st[1]:.2f}) {ds:.2f} off {tgt}'s drawn ink (stub_at premise)")
            for q in starts[1:]:
                if math.hypot(q[0] - starts[0][0], q[1] - starts[0][1]) > CALL_START_PX:
                    out.append(f"{pose}/{cid}: legs start {math.hypot(q[0] - starts[0][0], q[1] - starts[0][1]):.2f} px apart (one start)")
    return out
K4B_SKIP_UNPL = False   # K4UNPL-B plants True: an unplaceable label's leg is left out of the crossing test (pre-P6c)


@_scoped_label_rules(_ctx_spec)   # P9r3b (Design Note 40 R1): the label rules scoped to this call
def leader_issues(ctx):
    """1.2 (h), Designer M1 r1 F4 and F5. (a) Every label annotation (gid label:<id>) ends its leader (xy) on the ink of
    its row, within TOL_Z: on a closed outline or inside it, or on a drawn line. (b) No two label leaders cross: the
    leader is the segment from the text position (xytext; the label xy when the label has no separate text position)
    to xy, in data coordinates, and two leaders that properly intersect fail. r3 (Designer M1 S2 r2 F1, S1 r6 F1):
    (a') the anchor lies on ink no area of another row covers (an area artist, filled or hatched, drawn above the
    row's ink there); (c) no area artist is drawn above a leader where the leader runs (sampled along the segment), so
    the visible end of the leader is its anchor. 1.3 P1R, plan view: (e) the last quarter of a leader lies outside every
    other row's true plan outline that does not contain its anchor (leader_outline_issue; Design Notes 30); (f) a label
    the placer recorded UNPLACEABLE (ax._sc_placer) fails with reason "unplaceable" and is not judged again by (a) to (e).
    1.3 P1Rf2: (h) in plan, two leaders that do not cross keep at least LEADER_SEP_MIN (4.0 mm) apart, anchor ends
    included (segment distance; Designer FIX D4).
    Containment of an area is as drawn (even-odd rings, clip region of a renderer piece)."""
    out = []
    plan = ctx.view == "plan_xy"
    for pose, fig in ctx.figs.items():
        ax = fig.axes[0]
        legs = []
        rank = _rank(ax)
        rec = getattr(ax, "_sc_placer", None) or {}
        unpl = rec.get("unplaceable", {})
        for fid in sorted(unpl):   # 1.3 P1R: the placer found no candidate passing every rule (no silent fall-back)
            out.append(f"{pose}/{fid}: label unplaceable ({unpl[fid]['candidates']} candidate(s), none passes every leader rule; "
                       f"table in the placer record)")
        outl, zmx = leader_outlines(ctx, pose)
        vis = row_visibility(ctx, ax, pose) if plan and ctx.stack is not None else {}
        areas = [(a, [q for q in artist_polys(a) if len(q) >= 3]) for a in artists(ax) if a.get_gid() and is_area(a)]
        hatches = hatch_areas(ax)
        for t in ax.texts:
            g = t.get_gid() or ""
            if not g.startswith("label:") or not hasattr(t, "xy"):
                continue
            lid = g[len("label:"):]
            fid = leader_own_row(g, ctx.spec, ax)   # 1.5 (d) P6c (P6j-swe 4.2): a callout leg is judged on its target's ink
            ink = ink_pieces(ax, fid)
            xy = tuple(float(v) for v in t.xy)
            xt0 = getattr(t, "xyann", None)
            if lid.partition("@")[0] in unpl and not K4B_SKIP_UNPL and xt0 is not None and (abs(xt0[0] - xy[0]) > 1e-9 or abs(xt0[1] - xy[1]) > 1e-9):
                legs.append((lid, (float(xt0[0]), float(xt0[1])), xy))   # 1.5 (d) P6c (Designer P6j-des C1): (b) judges its fallback leg
            if not ink or lid.partition("@")[0] in unpl:
                continue          # K9 reports an undrawn row; an unplaceable label is reported once, above
            d = ink_distance(xy, ink)
            if d > TOL_Z:
                out.append(f"{pose}/{lid}: label leader ends at ({xy[0]:.2f}, {xy[1]:.2f}), {d:.2f} off the drawn part")
            else:
                cov = covering_areas(ax, fid, xy, rank)
                if cov:
                    out.append(f"{pose}/{lid}: label anchor ({xy[0]:.2f}, {xy[1]:.2f}) under the area of {', '.join(sorted(set(cov)))}")
            xt = getattr(t, "xyann", None)
            if xt is not None and (abs(xt[0] - xy[0]) > 1e-9 or abs(xt[1] - xy[1]) > 1e-9):
                lz = (t.get_zorder(), max(i for i, k in enumerate(ax.get_children()) if k is t))
                over = set()
                for a, polys in areas:
                    if rank[id(a)] <= lz:
                        continue
                    for k in range(1, ANCHOR_SAMPLES):
                        q = (xt[0] + (xy[0] - xt[0]) * k / ANCHOR_SAMPLES, xt[1] + (xy[1] - xt[1]) * k / ANCHOR_SAMPLES)
                        if in_drawn(a, q, polys):
                            over.add(a.get_gid())
                            break
                if over:
                    out.append(f"{pose}/{lid}: label leader runs under the area of {', '.join(sorted(over))}")
                hx = leader_hatch(fid, (float(xt[0]), float(xt[1])), xy, hatches)
                if hx:
                    out.append(f"{pose}/{lid}: label leader ends across the hatch of {', '.join(sorted(hx))}")
                if plan:   # 1.3 P1Rf (Designer FIX D1): (e1) visible ink, (g) a wholly hidden row names its cover
                    for msg in (anchor_visibility_issue(vis, fid, xy), cover_name_issue(ctx, vis, outl, zmx, fid, xy, t.get_text())):
                        if msg:
                            out.append(f"{pose}/{lid}: {msg}")
                for oid, mm in leader_outline_issue(outl, fid, (float(xt[0]), float(xt[1])), xy, zmx):   # 1.3 P1R, Design Notes 30
                    out.append(f"{pose}/{lid}: label leader ends inside the outline of {oid} ({mm:.1f} mm of its last quarter)")
            if xt is not None and (abs(xt[0] - xy[0]) > 1e-9 or abs(xt[1] - xy[1]) > 1e-9):
                legs.append((lid, (float(xt[0]), float(xt[1])), xy))
        for i in range(len(legs)):
            for j in range(i + 1, len(legs)):
                (fa, a0, a1), (fb, b0, b1) = legs[i], legs[j]
                if _segs_cross(a0, a1, b0, b1):
                    out.append(f"{pose}: label leaders {fa} and {fb} cross")
                elif plan:   # (h) 1.3 P1Rf2 (Designer FIX D4): leaders, anchor ends included, at least LEADER_SEP_MIN apart
                    d = seg_distance(a0, a1, b0, b1)
                    if d < LEADER_SEP_MIN:
                        out.append(f"{pose}: label leaders {fa} and {fb} {d:.2f} mm apart (h, least {LEADER_SEP_MIN:g})")
    return out




def anchor_record_issues(ctx):
    """1.3 (h) r6 (M1 S3 r5 Rule 2 fix (a), (c)): a row declaring label_anchor_frac has frac in [0, 1] (lint) and its
    placed leader ends at that anchor (placer record source label_anchor_frac, anchor within TOL_Z of frac_anchor on the
    row's ink); a fallback to another candidate is an issue, so the premise of the frac input is checked."""
    out = []
    for pose, fig in (ctx.figs or {}).items():
        ax = fig.axes[0]
        rec = (getattr(ax, "_sc_placer", None) or {}).get("placed") or {}
        for row in ctx.spec.get("features", []):
            fr = row.get("label_anchor_frac")
            if fr is None or not row.get("label"):
                continue
            if not isinstance(fr, (int, float)) or not 0 <= float(fr) <= 1:
                out.append(f"{row['id']}: spec error, label_anchor_frac {fr!r} outside [0, 1]")
                continue
            got = rec.get(row["id"])
            if got is None:
                continue
            f_ = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("features", {}).get(row["id"]) or {}
            zr_ = (f_["z_min"], f_["z_max"]) if f_.get("z_min") is not None and f_.get("z_max") is not None and f_["z_max"] > f_["z_min"] else None
            q = frac_anchor(ink_pieces(ax, row["id"]), fr, got["column"], zr_) if ink_pieces(ax, row["id"]) else None
            if got.get("source") != "label_anchor_frac" or q is None or math.hypot(got["anchor"][0] - q[0], got["anchor"][1] - q[1]) > TOL_Z + 0.01:
                out.append(f"{pose}/{row['id']}: label leader ends at {got['anchor']} ({got.get('source')}), not at its label_anchor_frac {fr:g} anchor "
                           f"{None if q is None else [round(q[0], 2), round(q[1], 2)]} (K4 anchor record)")
        if STUB_END:   # 1.5 (h) r2 (M1 s15r1 S6 F3): a callout leg ends at its stub_at point (the feature the callout names)
            stubs = getattr(ax, "_sc_stub_at", None) or {}
            anns = {t.get_gid(): t for t in ax.texts if (t.get_gid() or "").startswith("label:") and hasattr(t, "xy")}
            for row in ctx.spec.get("features", []):
                st = stubs.get(row["id"]) or {}
                legs = row.get("leaders_to") or []
                for k, tid in enumerate(legs):
                    if tid not in st:
                        continue
                    t = anns.get(f"label:{row['id']}" if k == 0 else f"label:{row['id']}@{tid}")
                    if t is None:
                        continue
                    q = st[tid]
                    d = math.hypot(float(t.xy[0]) - q[0], float(t.xy[1]) - q[1])
                    if d > TOL_Z + 0.01:
                        out.append(f"{pose}/{row['id']}: callout leg to {tid} ends at ({t.xy[0]:.2f}, {t.xy[1]:.2f}), {d:.2f} from its stub_at point "
                                   f"({q[0]:.2f}, {q[1]:.2f}) (K4 stub end)")
    return out


STUB_END = True   # 1.5 (h) r2 (M1 s15r1 S6 F3): K4 stub end lint (STUBE-B by deletion: False)


# P0D FIX L1: thresholds in mm on paper at the figure dpi, converted per Axes to data mm. Premise of the FIX (Designer P0D
# 1.2): equal to the signed 1.3 r6 S3 section values, 1.0 and 5.0 data mm at 2.45136 px per data mm and 150 dpi (0.41510,
# 2.07549 paper mm, DERIVED), rounded up at the fourth decimal so the section reads D 1.00025, R 5.00027 data mm. The
# sign-off's rounded 0.4 / 2.0 read D 0.9636 on the section and drop the K4-B28, K4-B29 r95 firing at 1.00 data mm
# (P0f file, FIX L1 dry run); the constant goes back to The Designer for signature.
COLLINEAR_PAPER_MM = 0.4152
COLLINEAR_PAPER_RUN_MM = 2.0756
COLLINEAR_DEG = 2.0            # 1.3 (h) r6: within this angle of a line a leader runs along it (M1 S3 r5 F1, Rule 2 fix (b))
COLLINEAR_ASPECT_TOL = 1e-6    # premise of the paper conversion: px per data mm equal in x and y (relative)
COLLINEAR_PX_MIN = 12.0        # 1.4 (h) r2 (Design Notes 35 R1, M1 S4 r1 F2): least clearance in px at the saved scale


def collinear_scale(ax):
    """Rule (l) thresholds of one Axes in data mm (P0D FIX L1): (D, R, premise issue or None). D = max(COLLINEAR_PAPER_MM,
    COLLINEAR_PX_MIN px) and R = COLLINEAR_PAPER_RUN_MM, converted at the Axes' px per data mm (transData at the figure
    dpi). 1.4 (h) r2 (Design Notes 35 R1): the clearance is judged in pixels of the saved image at 100 percent, at least
    COLLINEAR_PX_MIN px; premise of reading it from the figure dpi: every script saves at the figure dpi (savefig without
    a dpi argument, rcParams savefig.dpi 'figure'; K3 dpi and the save lint). Premise: equal aspect (px per data mm equal
    in x and y within COLLINEAR_ASPECT_TOL); an Axes that breaks it is reported and not judged."""
    (a, b, c) = ax.transData.transform([(0, 0), (1, 0), (0, 1)])
    kx, ky = math.hypot(b[0] - a[0], b[1] - a[1]), math.hypot(c[0] - a[0], c[1] - a[1])
    if kx <= 0 or ky <= 0 or abs(kx - ky) > COLLINEAR_ASPECT_TOL * max(kx, ky):
        return None, None, (f"rule (l) premise: px per data mm {kx:.4f} in x against {ky:.4f} in y; the paper-mm conversion needs "
                            f"equal aspect (K4 collinear)")
    f = ax.figure.dpi / 25.4 / kx
    return max(COLLINEAR_PAPER_MM * f, COLLINEAR_PX_MIN / kx), COLLINEAR_PAPER_RUN_MM * f, None


def _run_near(p0, p1, line_pt, line_dir, seg=None, step=0.25, mm=1.0):
    """Longest run (mm) of segment p0-p1 within mm of a line (point, unit direction; seg = (a, b) bounds it)."""
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if L < 1e-9:
        return 0.0
    n = max(2, int(L / step) + 1)
    best = run = 0.0
    for k in range(n):
        t = k / (n - 1)
        q = (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)
        d = _pt_seg(q, seg[0], seg[1]) if seg else abs((q[0] - line_pt[0]) * line_dir[1] - (q[1] - line_pt[1]) * line_dir[0])
        run = run + L / (n - 1) if d <= mm and k else (0.0 if d > mm else run)
        best = max(best, run)
    return best


def _clip_box(p0, p1, x0, x1, y0, y1):
    """Segment p0-p1 clipped to the box [x0, x1] x [y0, y1] (Liang-Barsky); None when it misses the box."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, p0[0] - x0), (dx, x1 - p0[0]), (-dy, p0[1] - y0), (dy, y1 - p0[1])):
        if abs(p) < 1e-12:
            if q < 0:
                return None
            continue
        r = q / p
        if p < 0:
            t0 = max(t0, r)
        else:
            t1 = min(t1, r)
        if t0 > t1:
            return None
    return (p0[0] + t0 * dx, p0[1] + t0 * dy), (p0[0] + t1 * dx, p0[1] + t1 * dy)


# 1.4 step 0 R4 (Step 1.3 gate G2, G3; C1.3-a); P0f: drawn line (Designer P0D FIX L2, Topologist P0T TP1.4-1 "part line")
# and leader (Designer P0D FIX L4).
COLLINEAR_FAMILIES = ("reference line", "gridline", "part edge", "drawn line", "leader")
VIEW_AXES = {"side_xz": ("x", "z"), "plan_xy": ("x", "y"), "section_yz": ("u", "z"), "section_xz": ("u", "z")}
OWN_ROW_FAMILIES = ("part edge", "drawn line")   # the labelled row's own edges and lines are outside the rule (N-l3)


def strokes_boundary(a):
    """Topologist P0T TP1.4-1: a visible Patch whose boundary is drawn: a filled face or a hatch (is_area), or a stroked
    edge (linewidth > 0, edge alpha > 0, line style not none): every renderer solid or dashed piece, stand-in outline and
    unfilled part outline. A FancyArrowPatch is a mark, never a part boundary."""
    if not isinstance(a, Patch) or isinstance(a, FancyArrowPatch) or not a.get_visible():
        return False
    if is_area(a):
        return True
    ec = a.get_edgecolor()
    ls = a.get_linestyle()
    return (float(a.get_linewidth() or 0) > 0 and ec is not None and ec[3] > 0
            and not (isinstance(ls, str) and ls.strip().lower() in ("", "none")))


def collinear_lines(ctx, ax, fid, every=None):
    """The lines rule (l) holds a leader of row fid against, in the Axes ax: [(family, line id, (a, b), visible)] where
    visible is None or a RegionIndex (the clip region the artist draws in; a sample counts only where the line is drawn).
    Families: reference line (every Line2D segment of a reference line row, its :sub-artists and the labelled row's own
    included); gridline (major and minor, both axes, inside the limits); part edge (every edge of every ring of every
    visible Patch of another row whose boundary is drawn: strokes_boundary, renderer solid and dashed pieces and stand-in
    outlines included, counted inside their clip region; TP1.4-1); drawn line (every segment of every visible Line2D or
    Collection of another row that is not a reference line row, counted inside its clip region; P0D FIX L2, TP1.4-1).
    Hatch strokes, FancyArrowPatch marks and text are in no family. The leader family is added by collinear_issues.
    every: the result of collinear_lines(ctx, ax, None) for the same Axes state, filtered here by row (one geometry pass
    per Axes)."""
    if every is not None:
        return [ln for ln in every if not (ln[0] in OWN_ROW_FAMILIES and ln[1].split(":")[0] == fid)]
    (x0, x1), (y0, y1) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
    refs = {r["id"] for r in ctx.spec.get("features", []) if r.get("reference") and r.get("kind") == "line"}
    hn, vn = VIEW_AXES.get(ctx.view, ("x", "z"))
    out = []
    for g, arts in tagged(ax).items():
        row = g.split(":")[0]
        for a in arts:
            if row in refs and isinstance(a, Line2D):
                q = artist_polys(a)[0]
                out += [("reference line", g, (q[i], q[i + 1]), None) for i in range(len(q) - 1)]
            elif row == fid:
                continue
            elif getattr(a, "_sc_outlined", False):   # 1.4 (h) r2 (M1 S4 F3): the body's edge is its :outline drawn line
                continue
            elif strokes_boundary(a):
                reg = drawn_region(a)
                for q in artist_polys(a):
                    if len(q) < 2:
                        continue
                    ring = list(q) + [q[0]] if len(q) >= 3 else list(q)
                    out += [("part edge", g, (ring[i], ring[i + 1]), reg) for i in range(len(ring) - 1)
                            if math.hypot(ring[i + 1][0] - ring[i][0], ring[i + 1][1] - ring[i][1]) > 1e-9]
            elif row not in refs and isinstance(a, (Line2D, Collection)) and a.get_visible():
                reg = drawn_region(a)
                for q in artist_polys(a):
                    out += [("drawn line", g, (q[i], q[i + 1]), reg) for i in range(len(q) - 1)
                            if math.hypot(q[i + 1][0] - q[i][0], q[i + 1][1] - q[i][1]) > 1e-9]
    out += [("gridline", f"gridline {vn} %g" % v, ((x0, v), (x1, v)), None)
            for v in sorted(set(ax.yaxis.get_majorticklocs()) | set(ax.yaxis.get_minorticklocs())) if y0 < v < y1]
    out += [("gridline", f"gridline {hn} %g" % v, ((v, y0), (v, y1)), None)
            for v in sorted(set(ax.xaxis.get_majorticklocs()) | set(ax.xaxis.get_minorticklocs())) if x0 < v < x1]
    return out


def _run_near_vis(p0, p1, a, b, reg, step=0.25, mm=1.0):
    """Longest run (mm) of segment p0-p1 within mm of segment a-b, counting a sample only where the nearest point of a-b
    is drawn (reg None, or reg contains it or a point within 0.05 across the line)."""
    if reg is None:
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        return _run_near(p0, p1, a, ((b[0] - a[0]) / L, (b[1] - a[1]) / L), seg=(a, b), step=step, mm=mm)
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    if L < 1e-9:
        return 0.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    ln = math.sqrt(L2) or 1.0
    nx, ny = -dy / ln, dx / ln
    n = max(2, int(L / step) + 1)
    best = run = 0.0
    for k in range(n):
        t = k / (n - 1)
        q = (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)
        s = 0.0 if L2 == 0 else max(0.0, min(1.0, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / L2))
        c = (a[0] + s * dx, a[1] + s * dy)
        near = math.hypot(q[0] - c[0], q[1] - c[1]) <= mm and any(
            reg.contains((c[0] + e * nx, c[1] + e * ny)) for e in (0.0, 0.05, -0.05))
        run = run + L / (n - 1) if near and k else (0.0 if not near else run)
        best = max(best, run)
    return best


def _angle_off(p0, p1, a, b):
    """Angle (deg, 0 to 90) between the directions p0-p1 and a-b."""
    la = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
    lb = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return abs((la - lb + 90) % 180 - 90)


def own_continuation(ax, row, t):
    """Designer P0D FIX L3, terms (1) to (3): [(e, o)] segments of the labelled row's own open ink when the row is a line row
    (kind line), the segment has an end e within TOL_Z of the leader's anchor, and the leader leaves e away from the ink
    ((o - e) . (text - e) < 0). Term (4) (the segment runs along the line judged) is tested in collinear_issues."""
    if row.get("kind") != "line":
        return []
    anc = (float(t.xy[0]), float(t.xy[1]))
    tx = (float(t.xyann[0]), float(t.xyann[1]))
    out = []
    for poly, closed in ink_pieces(ax, row["id"]):
        if closed:
            continue
        for i in range(len(poly) - 1):
            for e, o in ((poly[i], poly[i + 1]), (poly[i + 1], poly[i])):
                if (math.hypot(e[0] - anc[0], e[1] - anc[1]) <= TOL_Z
                        and (o[0] - e[0]) * (tx[0] - e[0]) + (o[1] - e[1]) * (tx[1] - e[1]) < 0):
                    out.append((e, o))
    return out


def collinear_issues(ctx):
    """K4 rule (l), leader collinearity. 1.3 (h) r6 (M1 S3 r5 F1 and Rule 2 fix (b)); 1.4 step 0 R4 (Step 1.3 gate G2 rule
    scope, G3; C1.3-a; r6 reviewer N1); P0f (Designer P0D FIX L1 to L4, Topologist P0T TP1.4-1). Premise: a leader is
    followed by eye only where it does not merge with another line. On a script-drawn figure (the context's script, or
    its parent's for an inset Axes), in every view and every declared Axes, no label leader (text position to anchor,
    data coordinates, clipped to the Axes box) runs within COLLINEAR_DEG of, and within D of, a line of the families in
    COLLINEAR_FAMILIES (collinear_lines, plus every other label leader of the Axes, clipped the same way) over more than
    R; D and R are COLLINEAR_PAPER_MM and COLLINEAR_PAPER_RUN_MM on paper, converted per Axes (collinear_scale; an Axes
    without equal aspect is reported, premise). Relief (FIX L3): a line row's leader that leaves an end of its own open
    ink away from the ink (own_continuation) is exempt against a line that ink segment itself runs along under the same
    test (premise: the line marks the row's own position). One issue per leader and reference-line segment or gridline,
    per leader and tagged artist id for part edges and drawn lines, per pair of leaders for the leader family."""
    sp = getattr(ctx, "script_paths", None) or getattr(getattr(ctx, "parent", None), "script_paths", None)
    if not sp:
        return []
    rows_ = {r["id"]: r for r in ctx.spec.get("features", [])}
    out = []
    for pose, fig in (ctx.figs or {}).items():
        ax = fig.axes[0]
        D, R, prem = collinear_scale(ax)
        if prem:
            out.append(f"{pose}: {prem}")
            continue
        (x0, x1), (y0, y1) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
        legs = []
        for t in ax.texts:
            g = t.get_gid() or ""
            xt = getattr(t, "xyann", None)
            if not g.startswith("label:") or xt is None:
                continue
            seg = _clip_box((float(xt[0]), float(xt[1])), (float(t.xy[0]), float(t.xy[1])), x0, x1, y0, y1)
            if seg is None or math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]) <= R:
                continue
            legs.append((g[len("label:"):], seg[0], seg[1], t))
        if not legs:
            continue
        every = collinear_lines(ctx, ax, None)
        pairs = set()
        for i, (fid, p0, p1, t) in enumerate(legs):
            orow = leader_own_row(fid, ctx.spec, ax)   # 1.5 (d) P6c: a callout leg's own-row families are its target's
            lines = collinear_lines(ctx, ax, orow, every=every) + [
                ("leader", (j, ofid), (q0, q1), None) for j, (ofid, q0, q1, _) in enumerate(legs) if j != i]
            own = own_continuation(ax, rows_.get(orow) or {}, t)
            seen = set()
            for fam, nm, (a, b), reg in lines:
                if _angle_off(p0, p1, a, b) > COLLINEAR_DEG or seg_distance(p0, p1, a, b) > D:
                    continue
                if fam in OWN_ROW_FAMILIES and nm in seen:
                    continue
                if fam == "leader" and frozenset((i, nm[0])) in pairs:
                    continue
                if own and any(_angle_off(oa, ob, a, b) <= COLLINEAR_DEG and _run_near_vis(oa, ob, a, b, None, mm=D) > R
                               for oa, ob in own):
                    continue
                run = _run_near_vis(p0, p1, a, b, reg, mm=D)
                if run <= R:
                    continue
                if fam in OWN_ROW_FAMILIES:   # one issue per leader and tagged artist id (its edges and hidden copy)
                    seen.add(nm)
                if fam == "leader":
                    pairs.add(frozenset((i, nm[0])))
                lab = {"part edge": f"part edge of {nm}", "drawn line": f"drawn line of {nm}",
                       "leader": f"leader of {nm[1] if fam == 'leader' else ''}"}.get(fam, nm)
                out.append(f"{pose}/{fid}: label leader runs {run:.1f} mm along {lab} within {D:.2f} mm (K4 collinear)")
    return out


# ======================================================================== K4 (n) to (p): the drawn leader (1.5 step 0 R2)
# Step 1.4 gate D3 A; docs/sketches/s4_visual_gate_r2.md F1, s3_visual_gate_r9.md F1 and F2, s1_visual_gate_r10.md F1.
# Each clause reads the leader as drawn: the FancyArrowPatch path of the label annotation after matplotlib's shrink
# (shrinkA, shrinkB, the text-box clip) in display coordinates of the saved figure (Agg renderer at the figure dpi; a
# tight bounding box crops without scaling), mapped to the Axes' data coordinates, and the artists as drawn (zorder, draw
# order, clip region, later Axes). Thresholds in mm on paper at the figure dpi, converted per Axes (equal-aspect premise,
# collinear_scale); every message prints the px equivalent. Values DECLARED by the gate findings, for The Designer's
# signature at P0D.
# 1.5 P0F: values signed by The Designer at P0D (research/sean/cr_scratch/step1.5_designer_step0_signoff.md): n1 0.5 mm,
# n2 corner 30 deg, n3 5 deg, 2.0756 mm and the straight-edge rule, o step 0.25 mm, p end 0.5 mm SIGNED; FIX N2-1 (n2 1.0 mm,
# own-end radius NP_OTHER_MM), N3-1 (band 8.0 mm), P-1 (p other line 0.75 mm), O-1 (o2), N1-1 / TP1.5-4 (n1 side views).
NP_VERTEX_MM = 1.0     # (n2) least distance from a leader to a drawn vertex of another row (P0D FIX N2-1)
NP_EDGE_DEG = 5.0      # (n3) a leader inside another row's part within this angle of one of its straight edges
NP_INSIDE_MM = 2.0756  # (n3) least run inside the part that counts (COLLINEAR_PAPER_RUN_MM, rule (l) R); (o2) least run
NP_EDGE_BAND_MM = 8.0  # (n3) the run's median distance to that straight edge segment at most this (P0D FIX N3-1)
NP_CROSS_MM = 0.5      # (n1) a leader crosses u = 0 when it reaches this far on both sides
NP_N1_VIEWS = ("section_yz", "section_xz", "side_xz", "side_yz")   # (n1) views drawn about the drill axis u = 0 (N1-1, TP1.5-4)
NP_END_MM = 0.5        # (p) the drawn end within this of its row's drawn ink
NP_OTHER_MM = 0.75     # (p) no other row's drawn line within this of the drawn end; (n2) own-end radius (P0D FIX P-1, N2-1)
NP_O2_GREY = 0.40      # (o2) least grey difference between the leader stroke and the face of the area under it (P0D FIX O-1)
NP_O2_HATCH_DEG = 15.0  # (o2) a leader within this of a hatch direction of the area under it merges with it (P0D FIX O-1)
# (o2) hatch directions (deg on paper) per hatch character; dot and circle hatches carry none (P0D FIX O-1). Premise: a
# hatch character outside this table is refused (leader_premise_issues).
NP_HATCH_DIRS = {"/": (45.0,), "\\": (135.0,), "|": (90.0,), "-": (0.0,), "+": (0.0, 90.0), "x": (45.0, 135.0),
                 "X": (45.0, 135.0), ".": (), "o": (), "O": (), "*": ()}
NP_STEP_MM = 0.25      # sample step along the drawn path (paper mm)
NP_CORNER_DEG = 30.0   # (n2) a polygon vertex is a drawn vertex where the outline turns by at least this
NP_STRAIGHT_DEG = 15.0  # (n3) an edge is straight when an end of it turns by at least this (a curve's chords turn less)
NP_MERGE_DEG = 0.5     # (n3) consecutive collinear edges within this merge into one edge
# (q) 1.5 (h) r2 (orchestrator A.4 on the M1 s15r1 leader findings): a drawn leader against every part area it crosses or
# runs inside, per artist kind (hatch, fill, outline; a dashed outline on its own row only). NPQ_OFF True is the
# pre-change reader. Plan underlay: in NPQ_UNDERLAY_VIEWS another row's area drawn below the target's top piece is
# admitted (the stack the target is drawn on; QU-B by deletion: NPQ_UNDERLAY False).
NPQ_OFF = False
NPQ_UNDERLAY = True
NPQ_UNDERLAY_VIEWS = ("plan_xy",)
NPQ_UNDER_ENCL = True   # (q1) Topologist P9i-top 2: the underlay admits only an area whose outer boundary encloses the target's ink (False: the r2 rank-only form, Q-UNDER-B2)
NPQ_NESTED = True   # (q3) a target wholly inside another row's uncut outline is admitted (QN-B by deletion: False)
# Records exempt from K4 (n) to (p) by record name (the RPT_EXEMPT pattern). Emptied at Step 2 2.R R1 (Design Note 44 D2):
# the four records it named (s1_checks_r10, s2_checks_r11, s3_checks_r9, s4_checks_r2) are superseded and no run judges
# them (--stale reads the accepted records S1 r14, S2 r14, S3 r12, S4 r6, S6 r5, all drawn under K4 (n) to (p)); K4-Z22
# (the exemption Z) retired with it, K4-B106 shows a formerly exempt record judged, K4-B76 a later revision judged.
K4NP_EXEMPT = {}
# The remedy for the 2 pt end gap (s1_visual_gate_r10.md F1): shrinkA = shrinkB = this (points) at the four placer
# annotate sites. None keeps matplotlib's default (the drawings of record); P6 sets it to 0.
LEADER_SHRINK_PT = 0   # 1.5 (d) P6: the K4 (n) to (p) remedy at every placer annotate site


def _leader_arrowprops(props):
    """arrowprops of a placer leader with the end-gap remedy applied when LEADER_SHRINK_PT is set."""
    if LEADER_SHRINK_PT is None:
        return props
    return dict(props, shrinkA=LEADER_SHRINK_PT, shrinkB=LEADER_SHRINK_PT)


def leader_piece_issue(ann):
    """K4 premise (d) (TP1.5-1): the arrow of a label annotation is one open piece, the path drawn_leader reads: arrowstyle
    '-' (no head, whose wings would join the shaft and move the end), a straight or polyline connection (Arc3 or Angle with
    rad 0), the arrow patch visible, line width > 0 and alpha > 0. Returns the reason it is not, or None.
    1.5 P0F2 (TP1.5r-2, ruling A.4 (4)): the stroke as rendered: a line style 'None' (set as 'none', ' ' or '') or a dash
    pattern with no ink draws nothing at any width. 1.5 P0F3 (TP1.5r2-1, Sean): the rendered alpha is the edge colour's
    alpha alone, as fill_alpha reads the face: matplotlib folds a set artist alpha into the edge colour, except an edge
    colour 'none', which stays (0, 0, 0, 0) at any artist alpha."""
    from matplotlib.patches import ArrowStyle, ConnectionStyle
    ap = getattr(ann, "arrow_patch", None)
    if ap is None:
        return None
    st = ap.get_arrowstyle()
    if not isinstance(st, ArrowStyle.Curve) or type(st) is not ArrowStyle.Curve:
        return f"arrowstyle {type(st).__name__}, not '-' (one open piece)"
    cn = ap.get_connectionstyle()
    if not isinstance(cn, (ConnectionStyle.Arc3, ConnectionStyle.Angle)) or abs(float(getattr(cn, "rad", 0.0) or 0.0)) > 1e-12:
        return f"connection {type(cn).__name__} rad {getattr(cn, 'rad', None)}, not straight or polyline"
    if not ap.get_visible():
        return "arrow patch not visible"
    if not ap.get_linewidth() > 0:
        return "arrow line width 0"
    ec = ap.get_edgecolor()
    if not (0.0 if ec is None else float(ec[3])) > 0:
        return "arrow stroke alpha 0 (edge colour alpha; nothing renders)"
    ls = ap.get_linestyle()
    if ls is None or (isinstance(ls, str) and ls.strip().lower() in ("none", "")):
        return f"arrow line style {ls!r} (nothing renders)"
    if isinstance(ls, tuple) and len(ls) == 2 and ls[1] is not None and not sum(float(v) for v in ls[1][0::2]) > 0:
        return f"arrow dash pattern {ls!r} has no ink (nothing renders)"
    return None


def drawn_leader(ann, renderer):
    """The drawn path of a label annotation's leader: display points (N x 2 array) after update_positions and the shrink
    at the renderer's dpi, start (text end) first; None without an arrow, or when the arrow is not one open piece
    (leader_piece_issue; the premise lint names it)."""
    ap = getattr(ann, "arrow_patch", None)
    if ap is None or leader_piece_issue(ann) is not None:
        return None
    ann.update_positions(renderer)
    old = ap._dpi_cor
    ap._dpi_cor = renderer.points_to_pixels(1.0)
    try:
        path, _ = ap._get_path_in_displaycoord()
    finally:
        ap._dpi_cor = old
    pts = []
    for p in (path if isinstance(path, (list, tuple)) else [path]):
        for poly in p.to_polygons(closed_only=False):
            pts += [tuple(map(float, v)) for v in poly]
    return np.asarray(pts, dtype=float) if len(pts) >= 2 else None


def _np_judged(ctx):
    """K4 (n) to (p) run on every sketch run (run_sketch sets record_name) and on a control context that sets
    leader_drawn; returns (judged, record name or None)."""
    c = ctx
    rec = getattr(c, "record_name", None) or getattr(getattr(c, "parent", None), "record_name", None)
    on = rec is not None or getattr(c, "leader_drawn", False) or getattr(getattr(c, "parent", None), "leader_drawn", False)
    return on, rec


def _turns(ring, closed=True):
    """Turn angle (deg) at each vertex of a polyline (closed: every vertex; open: interior vertices, ends 180)."""
    n = len(ring)
    out = []
    for i in range(n):
        if not closed and (i == 0 or i == n - 1):
            out.append(180.0)
            continue
        a, b, c = ring[i - 1], ring[i], ring[(i + 1) % n]
        d1 = math.atan2(b[1] - a[1], b[0] - a[0])
        d2 = math.atan2(c[1] - b[1], c[0] - b[0])
        if math.hypot(b[0] - a[0], b[1] - a[1]) < 1e-12 or math.hypot(c[0] - b[0], c[1] - b[1]) < 1e-12:
            out.append(0.0)
            continue
        out.append(abs(math.degrees((d2 - d1 + math.pi) % (2 * math.pi) - math.pi)))
    return out


def drawn_vertices(a):
    """(n2) Drawn vertices of an artist in data coordinates: corners of each closed ring (turn >= NP_CORNER_DEG) of a Patch,
    interior corners and both ends of each open polyline of a Line2D or Collection; a vertex outside the artist's clip
    region is not drawn."""
    out = []
    reg = drawn_region(a)
    for q in artist_polys(a):
        if len(q) < 2:
            continue
        closed = isinstance(a, Patch) and len(q) >= 3
        for v, t in zip(q, _turns(q, closed)):
            if t >= NP_CORNER_DEG and (reg is None or reg.contains(v)):
                out.append((float(v[0]), float(v[1])))
    return out


def straight_edges(ring, min_len):
    """(n3) Straight edges of a closed ring: consecutive collinear edges (turn < NP_MERGE_DEG) merged; a merged edge counts
    when it is at least min_len long and an end of it turns by NP_STRAIGHT_DEG or more (a polygon standing for a circle or
    an arc turns less at every vertex)."""
    n = len(ring)
    if n < 3:
        return []
    t = _turns(ring, True)
    corners = [i for i in range(n) if t[i] >= NP_MERGE_DEG]
    if not corners:
        return []
    out = []
    for j, i0 in enumerate(corners):
        i1 = corners[(j + 1) % len(corners)]
        a, b = ring[i0], ring[i1]
        if math.hypot(b[0] - a[0], b[1] - a[1]) < min_len:
            continue
        if t[i0] >= NP_STRAIGHT_DEG or t[i1] >= NP_STRAIGHT_DEG:
            # the merged edge must be one straight run: every vertex between the ends within NP_MERGE_DEG
            out.append((tuple(a), tuple(b)))
    return out


def _seg_pts_dist(P, a, b):
    """Distances (array) from points P (N x 2) to segment a-b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    L2 = float(d @ d)
    if L2 == 0:
        return np.hypot(P[:, 0] - a[0], P[:, 1] - a[1])
    t = np.clip(((P - a) @ d) / L2, 0.0, 1.0)
    C = a + t[:, None] * d
    return np.hypot(P[:, 0] - C[:, 0], P[:, 1] - C[:, 1])


def _poly_dist(P, path):
    """Distances from points P to a polyline path (M x 2)."""
    return np.min(np.vstack([_seg_pts_dist(P, path[i], path[i + 1]) for i in range(len(path) - 1)]), axis=0)


def _samples(path, step):
    """Points along a polyline every step (ends included), with the index of the segment each lies on."""
    out, seg = [], []
    for i in range(len(path) - 1):   # 1.5 (h) r2: numpy per segment, the same float operations in the same order
        a, b = path[i], path[i + 1]
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(2, int(L / step) + 1)
        m = n if i == len(path) - 2 else n - 1
        sv = np.arange(m) / (n - 1)
        ax_, ay_ = float(a[0]), float(a[1])
        xs = ax_ + (float(b[0]) - ax_) * sv
        ys = ay_ + (float(b[1]) - ay_) * sv
        out += list(zip(xs.tolist(), ys.tolist()))
        seg += [i] * m
    return out, seg


def leader_premise_issues(ctx):
    """Premise of K4 (n) to (p) (rule (h)): every leader in a script-drawn figure is an annotation whose drawn path K4
    reads. (a) An artist other than text carrying a label: or leader: gid (a leader drawn as a bare Line2D) is refused;
    (b) a text carrying a label: gid is an annotation; (c) an annotation whose text stands off its anchor draws its leader
    (arrowprops)."""
    out = []
    for pose, fig in (ctx.figs or {}).items():
        ax = fig.axes[0]
        for a in artists(ax):
            g = a.get_gid() or ""
            if g.startswith("label:") or g.startswith("leader:"):
                out.append(f"{pose}/{g}: leader drawn as a bare {type(a).__name__}, not an annotation K4 reads (K4 premise of (n) to (p))")
        for t in ax.texts:
            g = t.get_gid() or ""
            if not g.startswith("label:"):
                continue
            if not hasattr(t, "xy"):
                out.append(f"{pose}/{g}: label drawn as a bare Text, not an annotation (K4 premise of (n) to (p))")
                continue
            xt = getattr(t, "xyann", None)
            if xt is not None and (abs(xt[0] - t.xy[0]) > 1e-9 or abs(xt[1] - t.xy[1]) > 1e-9) and getattr(t, "arrow_patch", None) is None:
                out.append(f"{pose}/{g}: label off its anchor without a drawn leader (K4 premise of (n) to (p))")
            why = leader_piece_issue(t)   # (d) TP1.5-1
            if why:
                out.append(f"{pose}/{g}: leader not one open piece: {why} (K4 premise of (n) to (p))")
        # (o2) premise (P0D FIX O-1): one leader stroke (colour, line width) per figure; hatch characters from NP_HATCH_DIRS.
        # 1.5 P0F2 (P0R-1): the figure is the real figure: the strokes of every Axes of it (a split context judges each
        # Axes as an AxesFig); reported once, by the context of the first Axes of the figure that holds a label leader.
        strokes, first = {}, None
        for ax_ in real_figure(fig).axes:
            for t in ax_.texts:
                g = t.get_gid() or ""
                ap = getattr(t, "arrow_patch", None)
                if g.startswith("label:") and ap is not None:
                    first = ax_ if first is None else first
                    strokes.setdefault((tuple(round(float(c), 4) for c in ap.get_edgecolor()), round(float(ap.get_linewidth()), 4)), []).append(g)
        if len(strokes) > 1 and first is ax:
            n_ax = len(real_figure(fig).axes)
            out.append(f"{pose}: {len(strokes)} leader strokes in one figure ({n_ax} Axes): " +
                       "; ".join(f"{k[0]} lw {k[1]} ({v[0]})" for k, v in sorted(strokes.items())) + " (K4 premise of (o2))")
        for a in artists(ax):
            h = a.get_hatch() if isinstance(a, Patch) else None
            bad = sorted(set(ch for ch in (h or "") if ch not in NP_HATCH_DIRS))
            if bad and a.get_gid():
                out.append(f"{pose}/{a.get_gid()}: hatch {h!r} holds {bad}, outside the (o2) hatch table (K4 premise of (o2))")
    return out


def _later_axes(fig, ax):
    """Axes of the figure drawn after ax (figure draw order: zorder, then order of addition)."""
    order = sorted(enumerate(fig.axes), key=lambda p: (p[1].get_zorder(), p[0]))
    idx = [a for _, a in order]
    return idx[idx.index(ax) + 1:] if ax in idx else []


def _clip_ok(a, ax, P):
    """(TP1.5-3 b) Bool array: points P (data, N x 2) inside the artist's Axes clip box when clipping is on (matplotlib
    clips an added Patch to the Axes box; get_clip_path() is then None, so drawn_region alone counts a part lying past the
    Axes limits as drawn)."""
    P = np.asarray(P, dtype=float).reshape(-1, 2)
    if not a.get_clip_on():
        return np.ones(len(P), dtype=bool)
    bb = a.get_clip_box()
    if bb is None:
        return np.ones(len(P), dtype=bool)
    Dp = ax.transData.transform(P)
    e = 1e-6
    return (Dp[:, 0] >= bb.x0 - e) & (Dp[:, 0] <= bb.x1 + e) & (Dp[:, 1] >= bb.y0 - e) & (Dp[:, 1] <= bb.y1 + e)


def _np_drawn(a, ax, S, polys=None):
    """Bool array: samples S (data) inside the area artist a as drawn: rings (even-odd), clip region and Axes clip box."""
    S = np.asarray(S, dtype=float).reshape(-1, 2)
    polys = polys if polys is not None else artist_polys(a)
    m = in_drawn_np(a, polys, S[:, 0], S[:, 1])
    if m.any():
        m &= _clip_ok(a, ax, S)
    return m


def _grey(rgba):
    """Grey of a colour composited over white paper (0.299 R + 0.587 G + 0.114 B; P0D FIX O-1)."""
    r, g, b, al = (float(c) for c in rgba)
    al = 1.0 if al is None else al
    y = 0.299 * r + 0.587 * g + 0.114 * b
    return y * al + (1.0 - al)


def _paper_grey(rf, ax):
    """(o2) Grey under every area of an Axes: paper white, then the figure background, then the Axes background, each
    composited at its alpha when visible (1.5 P0F2, TP1.5r-1)."""
    g = 1.0
    for p in (rf.patch, ax.patch):
        fc = p.get_facecolor() if p.get_visible() else None
        if fc is not None and float(fc[3]) > 0:
            al = float(fc[3])
            g = g * (1.0 - al) + _grey(tuple(fc[:3]) + (1.0,)) * al
    return g


def hatch_dirs(h):
    """(o2) Directions (deg) of a hatch string from NP_HATCH_DIRS (characters outside the table carry none; the premise
    lint refuses them)."""
    return sorted(set(d for ch in (h or "") for d in NP_HATCH_DIRS.get(ch, ())))


def _dir_off(theta, d):
    """Least angle (deg, 0 to 90) between a line at theta and a line at d."""
    x = abs((theta - d) % 180.0)
    return min(x, 180.0 - x)


def _np_inside_rings(rings, xs, ys):
    """Even-odd count over convex ccw rings (each an array n x 2, the _inside_np half-plane test, inclusive within 1e-12),
    vectorised over the ring edges."""
    cnt = np.zeros(xs.shape, dtype=int)
    for C in rings:
        B = np.roll(C, -1, axis=0)
        cr = ((B[:, 0] - C[:, 0])[:, None] * (ys[None, :] - C[:, 1][:, None])
              - (B[:, 1] - C[:, 1])[:, None] * (xs[None, :] - C[:, 0][:, None]))
        cnt += np.all(cr >= -1e-12, axis=0)
    return cnt


def _np_seg_dists(E, A, B):
    """Distances from one point E to segments A[i]-B[i] (arrays M x 2), as _seg_pts_dist per segment."""
    d = B - A
    L2 = np.einsum("ij,ij->i", d, d)
    w = E[None, :] - A
    t = np.where(L2 > 0, np.clip(np.einsum("ij,ij->i", w, d) / np.where(L2 > 0, L2, 1.0), 0.0, 1.0), 0.0)
    C = A + t[:, None] * d
    return np.hypot(E[0] - C[:, 0], E[1] - C[:, 1])


def _np_axes_judge(ax, view):
    """K4 (n1) to (p) judge of one Axes (1.5 (d) P6b, Software Engineer P6i-swe 1.1): the per-Axes setup (equal-aspect
    premise, scale, ranks, area and line artists with their polygons, rings, bounding boxes, drawn vertices, straight
    edges and segment arrays, the later Axes) is done once; judge(pose, fid, disp, lz, lg) returns the K4 (n1) to (p)
    messages of one drawn leader path (display coordinates) at draw rank lz with leader grey lg. leader_drawn_issues and
    both placers call this one judge. Returns None when the equal-aspect premise fails (rule (l) reports it).
    Every pre-filter is lossless: an artist whose bounding box lies farther from the leader's box than the clause radius
    cannot fire that clause (P6i-swe 1.7 (d))."""
    rf = real_figure(ax.figure)
    D, R, prem = collinear_scale(ax)
    if prem:
        return None
    kx = ax.transData.transform([(1, 0)])[0][0] - ax.transData.transform([(0, 0)])[0][0]
    f = rf.dpi / 25.4                       # px per paper mm
    mm = lambda v: v * f / abs(kx)          # noqa: E731  paper mm -> data mm
    to_mm = lambda d: d * abs(kx) / f       # noqa: E731  data mm -> paper mm
    px = lambda v: v * f                    # noqa: E731  paper mm -> px
    renderer = rf.canvas.get_renderer()
    inv = ax.transData.inverted()
    section = view in NP_N1_VIEWS
    rank = _rank(ax)
    arts = [a for a in artists(ax) if a.get_gid() and a.get_visible()]
    later = _later_axes(rf, ax)
    lim, own, thr_p = mm(NP_VERTEX_MM), mm(NP_OTHER_MM), mm(NP_OTHER_MM)
    step_d = mm(NP_STEP_MM)
    run_min = mm(NP_INSIDE_MM)

    class _A:
        __slots__ = ("a", "gid", "row", "polys", "rings", "box", "reg", "clip", "verts", "edges", "pseg", "area",
                     "alpha", "opaque", "hatch", "rank", "fc", "_q", "_qp", "_qe")

    def info(a, axx):
        o = _A()
        o.a, o.gid = a, a.get_gid()
        o.row = o.gid.split(":")[0]
        o.polys = artist_polys(a)
        qs = [q for q in o.polys if len(q) >= 3]
        o.rings = [np.asarray(ccw(q), dtype=float) for q in qs]
        o.box = None
        if qs:
            xs = [p[0] for q in qs for p in q]
            ys = [p[1] for q in qs for p in q]
            o.box = (min(xs), max(xs), min(ys), max(ys))
        o.reg = drawn_region(a)
        o.area = is_area(a)
        o.alpha = fill_alpha(a)
        o.opaque = is_opaque(a)
        o.hatch = a.get_hatch() if isinstance(a, Patch) else None
        o.rank = rank.get(id(a))
        o.fc = a.get_facecolor() if isinstance(a, Patch) else None
        o.clip = (lambda P, a=a, axx=axx: _clip_ok(a, axx, P))
        o.verts = o.edges = o.pseg = None
        return o

    def drawn_mask(o, S):
        """_np_drawn on cached rings: inside (even-odd), clip region, Axes clip box."""
        if o.box is None:
            return np.zeros(len(S), dtype=bool)
        m = _np_inside_rings(o.rings, S[:, 0], S[:, 1]) % 2 == 1
        if o.reg is not None and m.any():
            idx = np.nonzero(m)[0]
            m[idx] = o.reg.contains_np(S[idx])   # 1.5 (h) r2: vectorised, the same inclusive tests
        if m.any():
            m &= o.clip(S)
        return m

    I = [info(a, ax) for a in arts]
    for o in I:
        a = o.a
        if not (isinstance(a, FancyArrowPatch) or not isinstance(a, (Patch, Line2D, Collection))):
            vs = drawn_vertices(a)
            if vs:
                ok = _clip_ok(a, ax, vs)
                vs = [v for v, k in zip(vs, ok) if k]
            o.verts = np.asarray(vs, dtype=float).reshape(-1, 2)
        if strokes_boundary(a) and o.box is not None:
            o.edges = [e for q in o.polys if len(q) >= 3 for e in straight_edges(q, run_min)]
        rings = None
        if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch):
            if strokes_boundary(a):
                rings = [list(q) + [q[0]] for q in o.polys if len(q) >= 2]
        elif isinstance(a, (Line2D, Collection)):
            rings = [list(q) for q in o.polys if len(q) >= 2]
        if rings:
            A_ = np.asarray([q[i] for q in rings for i in range(len(q) - 1)], dtype=float).reshape(-1, 2)
            B_ = np.asarray([q[i + 1] for q in rings for i in range(len(q) - 1)], dtype=float).reshape(-1, 2)
            if len(A_):
                o.pseg = (A_, B_, (min(A_[:, 0].min(), B_[:, 0].min()), max(A_[:, 0].max(), B_[:, 0].max()),
                                   min(A_[:, 1].min(), B_[:, 1].min()), max(A_[:, 1].max(), B_[:, 1].max())))
    LA = []
    for ax2 in later:
        a2 = [info(a, ax2) for a in artists(ax2) if a.get_gid() and a.get_visible() and is_area(a) and (is_opaque(a) or a.get_hatch())]
        LA.append((ax2, getattr(ax2, "sketch_axes", None) or "Axes", ax2.transData.inverted(), ax2.get_window_extent(renderer), a2))
    g_paper = _paper_grey(rf, ax)
    ink_of = {}
    cut_rows = {o.row for o in I if o.hatch}   # (q) rows cut in this Axes: a row with a hatched piece

    def hit_box(b, box, r=0.0):
        return b is not None and not (b[1] < box[0] - r or b[0] > box[1] + r or b[3] < box[2] - r or b[2] > box[3] + r)

    def npq_kind(o):
        """(q) kind of an area artist (cached): hatch, fill (rendered fill alpha > 0), outline (a solid stroked boundary,
        no fill or hatch; judged on another row when that row is cut in this Axes, cut_rows), hidden outline (a dashed
        one: judged on its own row only), or None."""
        if not hasattr(o, "_q"):
            a = o.a
            k = None
            if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch) and o.box is not None:
                if o.hatch:
                    k = "hatch"
                elif o.area and o.alpha > 0:
                    k = "fill"
                elif strokes_boundary(a):
                    ls = a.get_linestyle()
                    k = "outline" if ls in SOLID_STYLES or (isinstance(ls, tuple) and not ls[1]) else "hidden outline"
            o._q = k
        return o._q

    def npq_edge_dist(o, p):
        """(q3) least distance from point p (data) to the edges of the area's rings."""
        if not hasattr(o, "_qe"):
            A_ = [q[i] for q in o.polys if len(q) >= 3 for i in range(len(q))]
            B_ = [q[(i + 1) % len(q)] for q in o.polys if len(q) >= 3 for i in range(len(q))]
            o._qe = (np.asarray(A_, dtype=float).reshape(-1, 2), np.asarray(B_, dtype=float).reshape(-1, 2))
        A_, B_ = o._qe
        return float(_np_seg_dists(np.asarray(p, dtype=float), A_, B_).min()) if len(A_) else math.inf

    nested_of = {}
    top_of = {}

    def npq_top(fid):
        """(q1 plan) draw rank of the target row's top piece (its own gid and sub-artists)."""
        if fid not in top_of:
            rs = [o.rank for o in I if _own_gid(o.gid, fid) and o.rank is not None]
            top_of[fid] = max(rs) if rs else (math.inf, 0)
        return top_of[fid]

    def npq_nested(o, fid):
        """(q3) the row's own ink (ink_pieces, sampled every NP_STEP_MM) lies inside o's outline or within TOL_Z of it."""
        key = (id(o), fid)
        if key not in nested_of:
            if fid not in ink_of:
                ink_of[fid] = ink_pieces(ax, fid)
            pts = []
            for poly, closed in ink_of[fid]:
                pl = list(poly) + ([poly[0]] if closed and len(poly) > 2 else [])
                pts += _samples(pl, step_d)[0] if len(pl) >= 2 else list(pl)
            P_ = np.asarray(pts, dtype=float).reshape(-1, 2)
            ok = bool(len(P_))
            if ok:
                ins = npq_mask(o, P_)
                ok = all(ins[i] or npq_edge_dist(o, P_[i]) <= TOL_Z for i in range(len(P_)))
            nested_of[key] = ok
        return nested_of[key]

    encl_of = {}

    def npq_enclosed(o, fid):
        """(q1 plan underlay, Topologist P9i-top 2) every ink sample of the target (ink_pieces at NP_STEP_MM, as
        npq_nested) lies inside, or within TOL_Z of, o's outer boundary: a sample is inside when any ring of o holds it
        (holes ignored, so a target in a ring bore is enclosed). Jordan premise: a path from outside to the target then
        crosses that boundary."""
        key = (id(o), fid)
        if key not in encl_of:
            if fid not in ink_of:
                ink_of[fid] = ink_pieces(ax, fid)
            pts = []
            for poly, closed in ink_of[fid]:
                pl = list(poly) + ([poly[0]] if closed and len(poly) > 2 else [])
                pts += _samples(pl, step_d)[0] if len(pl) >= 2 else list(pl)
            P_ = np.asarray(pts, dtype=float).reshape(-1, 2)
            ok = bool(len(P_))
            if ok:
                if not hasattr(o, "_qp"):
                    o._qp = [MPath(np.asarray(q, dtype=float)) for q in o.polys if len(q) >= 3]
                ins = np.zeros(len(P_), dtype=bool)
                for pth in o._qp:
                    ins |= pth.contains_points(P_, radius=0.0)
                ok = all(ins[i] or npq_edge_dist(o, P_[i]) <= TOL_Z for i in range(len(P_)))
            encl_of[key] = ok
        return encl_of[key]

    def npq_mask(o, P):
        """(q) samples P (data) inside the area as drawn: even-odd over its rings (general polygons, MPath), its clip
        region and the Axes clip box."""
        P = np.asarray(P, dtype=float).reshape(-1, 2)
        if not hasattr(o, "_qp"):
            o._qp = [MPath(np.asarray(q, dtype=float)) for q in o.polys if len(q) >= 3]
        cnt = np.zeros(len(P), dtype=int)
        for pth in o._qp:
            cnt += pth.contains_points(P, radius=0.0)
        m = cnt % 2 == 1
        if o.reg is not None and m.any():
            idx = np.nonzero(m)[0]
            m[idx] = o.reg.contains_np(P[idx])
        if m.any():
            m &= o.clip(P)
        return m

    def judge(pose, fid, disp, lz, lg, first=False, only=None, cap=None):
        """Messages of every clause in the order n1, n2, n3, o, o2, p; first=True (placer pass / fail): the clauses in
        the order n1, p, n2, n3, o, o2, returning at the first that fires (the same messages that clause gives)."""
        path = inv.transform(disp)
        path = np.asarray([p for i, p in enumerate(path) if i == 0 or math.hypot(*(p - path[i - 1])) > 1e-12])
        if len(path) < 2:
            return []
        end = (float(path[-1][0]), float(path[-1][1]))
        E = np.asarray(end)
        samp = {}

        def sampled():
            if not samp:
                S, seg = _samples([tuple(p) for p in path], step_d)
                Sx = np.asarray(S)
                samp.update(S=S, seg=seg, Sx=Sx, sb=(Sx[:, 0].min(), Sx[:, 0].max(), Sx[:, 1].min(), Sx[:, 1].max()), masks={})
            return samp

        def dm(o):
            m_ = samp["masks"]
            if id(o) not in m_:
                m_[id(o)] = drawn_mask(o, samp["Sx"])
            return m_[id(o)]

        def c_n1():
            out = []
            if not section:
                return out
            tu = mm(NP_CROSS_MM)
            lo, hi = float(path[:, 0].min()), float(path[:, 0].max())
            if lo < -tu and hi > tu:
                m = to_mm(min(-lo, hi))
                out.append(f"{pose}/{fid}: drawn leader crosses u = 0 (u {lo:.1f} to {hi:.1f}; {m:.2f} mm, {px(m):.1f} px past it on the shorter side) (K4 n1, {view})")
            return out

        def c_n2():
            out = []
            best = {}
            pb = (path[:, 0].min() - lim, path[:, 0].max() + lim, path[:, 1].min() - lim, path[:, 1].max() + lim)
            for o in I:
                if o.verts is None or not len(o.verts) or _own_gid(o.gid, fid):
                    continue
                V = o.verts
                k = ((V[:, 0] >= pb[0]) & (V[:, 0] <= pb[1]) & (V[:, 1] >= pb[2]) & (V[:, 1] <= pb[3])
                     & (np.hypot(V[:, 0] - end[0], V[:, 1] - end[1]) > own))
                if not k.any():
                    continue
                V = V[k]
                d = _poly_dist(V, path)
                i = int(np.argmin(d))
                if d[i] < lim:
                    if o.row not in best or d[i] < best[o.row][0]:
                        best[o.row] = (float(d[i]), (float(V[i][0]), float(V[i][1])))
            for row, (d, v) in sorted(best.items()):
                m = to_mm(d)
                out.append(f"{pose}/{fid}: drawn leader passes {m:.2f} mm ({px(m):.1f} px) from a drawn vertex of {row} at ({v[0]:.1f}, {v[1]:.1f}) "
                           f"(K4 n2, least {NP_VERTEX_MM} mm, {px(NP_VERTEX_MM):.1f} px)")
            return out

        def c_n3():
            out = []
            sm = sampled()
            S, seg, Sx, sb = sm["S"], sm["seg"], sm["Sx"], sm["sb"]
            found3 = {}
            for o in I:
                if not o.edges or _own_gid(o.gid, fid) or not hit_box(o.box, sb):
                    continue
                inside = list(dm(o))
                runs, cur, cseg = [], [], None
                for k, ins in enumerate(inside):
                    if ins and (cseg is None or seg[k] == cseg):
                        cur.append(k)
                        cseg = seg[k]
                    else:
                        if cur:
                            runs.append((cur, cseg))
                        cur, cseg = ([k], seg[k]) if ins else ([], None)
                if cur:
                    runs.append((cur, cseg))
                for ks, si in runs:
                    L = (len(ks) - 1) * step_d
                    if L < run_min:
                        continue
                    p0, p1 = path[si], path[si + 1]
                    Pr = Sx[ks]
                    cand = []
                    for e0, e1 in o.edges:
                        ang = _angle_off(p0, p1, e0, e1)
                        if ang <= NP_EDGE_DEG:
                            cand.append((float(np.median(_seg_pts_dist(Pr, e0, e1))), ang))
                    band = [c for c in cand if c[0] <= mm(NP_EDGE_BAND_MM)]
                    if band:
                        dist, ang = min(band)
                        if o.row not in found3 or L > found3[o.row][0]:
                            found3[o.row] = (L, ang, dist)
            for row, (L, ang, dist) in sorted(found3.items()):
                m, dm_ = to_mm(L), to_mm(dist)
                out.append(f"{pose}/{fid}: drawn leader runs {m:.1f} mm ({px(m):.0f} px) inside the part of {row} within {ang:.1f} deg of its edge, "
                           f"{dm_:.2f} mm ({px(dm_):.0f} px) from it (K4 n3, {NP_EDGE_DEG:g} deg, band {NP_EDGE_BAND_MM:g} mm)")
            return out

        def c_o():
            out = []
            sm = sampled()
            S, seg, Sx, sb = sm["S"], sm["seg"], sm["Sx"], sm["sb"]
            over, transl = {}, {}
            for o in I:
                if _own_gid(o.gid, fid) or not o.area or o.rank <= lz:
                    continue
                hides = o.opaque or bool(o.hatch)
                tr = TRANSLUCENT_MAX + 1e-9 < o.alpha < OPAQUE_ALPHA - 1e-9
                if (not hides and not tr) or not hit_box(o.box, sb):
                    continue
                n_ = int(dm(o).sum())
                if n_ and hides:
                    over[o.row] = over.get(o.row, 0) + n_
                if n_ and tr:
                    transl[o.row] = o.alpha
            if LA:
                DS = np.asarray(disp_samples(disp, f * NP_STEP_MM))
                for ax2, aid, inv2, bb, a2 in LA:
                    inb = (DS[:, 0] >= bb.x0) & (DS[:, 0] <= bb.x1) & (DS[:, 1] >= bb.y0) & (DS[:, 1] <= bb.y1)
                    fc = ax2.patch.get_facecolor()
                    if ax2.patch.get_visible() and fc is not None and fc[3] > 0 and inb.any():
                        over[f"{aid} Axes background"] = int(inb.sum())
                    if not inb.any():
                        continue
                    D2 = inv2.transform(DS)
                    b2 = (D2[:, 0].min(), D2[:, 0].max(), D2[:, 1].min(), D2[:, 1].max())
                    for o in a2:
                        if not hit_box(o.box, b2):
                            continue
                        n_ = int((inb & drawn_mask(o, D2)).sum())
                        if n_:
                            key = f"{o.row} ({aid})"
                            over[key] = over.get(key, 0) + n_
            for row, n_ in sorted(over.items()):
                m = n_ * NP_STEP_MM
                out.append(f"{pose}/{fid}: drawn leader runs under {row} over about {m:.1f} mm ({px(m):.0f} px) (K4 o)")
            for row, al in sorted(transl.items()):
                out.append(f"{pose}/{fid}: a fill of {row} at rendered alpha {al:.2f} renders above the drawn leader "
                           f"(between {TRANSLUCENT_MAX} and {OPAQUE_ALPHA}) (K4 premise of (o))")
            return out

        def c_o2():
            out = []
            sm = sampled()
            S, seg, Sx, sb = sm["S"], sm["seg"], sm["Sx"], sm["sb"]
            below = []
            for o in I:
                if not o.area or o.rank >= lz or not hit_box(o.box, sb):
                    continue
                m_ = dm(o)
                if m_.any():
                    below.append((o.rank, o, m_))
            below.sort(key=lambda x: x[0])
            stack_at = [[] for _ in S]
            for _, o, m_ in below:
                for k in np.nonzero(m_)[0]:
                    stack_at[k].append(o)
            bad = []
            for k, st in enumerate(stack_at):
                why, judged = None, None
                if st:
                    si = seg[k]
                    dd = path[si + 1] - path[si]
                    th = math.degrees(math.atan2(float(dd[1]), float(dd[0])))
                    hit, fill_a = None, None
                    for o in reversed(st):
                        if not _own_gid(o.gid, fid):
                            hd = [d for d in hatch_dirs(o.hatch) if _dir_off(th, d) <= NP_O2_HATCH_DEG]
                            if hd and hit is None:
                                hit = (o, min(_dir_off(th, d) for d in hd))
                            if fill_a is None and o.alpha > 0:
                                fill_a = o
                        if o.opaque:
                            break
                    g = g_paper
                    for o in st:
                        al = o.alpha
                        if al > 0:
                            g = g * (1.0 - al) + _grey(tuple(o.fc[:3]) + (1.0,)) * al
                    if hit is not None:
                        why, judged = ("hatch", hit[0].hatch, hit[1]), hit[0]
                    elif fill_a is not None and abs(g - lg) < NP_O2_GREY:
                        why, judged = ("fill", None, abs(g - lg)), fill_a
                bad.append((judged.row, why) if why else None)
            found2 = {}
            k = 0
            while k < len(bad):
                if bad[k] is None:
                    k += 1
                    continue
                row, kind = bad[k][0], bad[k][1][0]
                j = k
                while j + 1 < len(bad) and bad[j + 1] is not None and bad[j + 1][0] == row and bad[j + 1][1][0] == kind:
                    j += 1
                Lm = (j - k) * NP_STEP_MM
                if Lm >= NP_INSIDE_MM - 1e-9 and ((row, kind) not in found2 or Lm > found2[(row, kind)][0]):
                    found2[(row, kind)] = (Lm, bad[k][1])
                k = j + 1
            for (row, kind), (Lm, why) in sorted(found2.items()):
                if kind == "fill":
                    out.append(f"{pose}/{fid}: drawn leader runs {Lm:.1f} mm ({px(Lm):.0f} px) over the fill of {row} at grey difference {why[2]:.2f} "
                               f"(K4 o2, fill, least {NP_O2_GREY})")
                else:
                    out.append(f"{pose}/{fid}: drawn leader runs {Lm:.1f} mm ({px(Lm):.0f} px) over the hatch {why[1]!r} of {row} within {why[2]:.1f} deg of its direction "
                               f"(K4 o2, hatch, {NP_O2_HATCH_DEG:g} deg)")
            return out

        def c_p():
            out = []
            if fid not in ink_of:
                ink_of[fid] = ink_pieces(ax, fid)
            ink = ink_of[fid]
            if ink:
                d = ink_distance(end, ink)
                if d > mm(NP_END_MM):
                    m = to_mm(d)
                    out.append(f"{pose}/{fid}: drawn leader ends {m:.2f} mm ({px(m):.1f} px) off its part (K4 p, least {NP_END_MM} mm, {px(NP_END_MM):.1f} px)")
            else:   # 1.5 (d) P6c (P6j-swe 4.4, CALL-B2): a leader whose row draws no ink here ends on no part of its own
                out.append(f"{pose}/{fid}: drawn leader end not on its row's ink ({fid} draws no ink in this Axes) (K4 p)")
            near = {}
            for o in I:
                if o.pseg is None or _own_gid(o.gid, fid) or _p_relief(o.gid, fid, ax):
                    continue
                A_, B_, bx = o.pseg
                if end[0] < bx[0] - thr_p or end[0] > bx[1] + thr_p or end[1] < bx[2] - thr_p or end[1] > bx[3] + thr_p:
                    continue
                dd_ = _np_seg_dists(E, A_, B_)
                for i in np.nonzero(dd_ < thr_p)[0]:
                    dd = float(dd_[i])
                    c = _closest_on(end, tuple(A_[i]), tuple(B_[i]))
                    if o.reg is not None and not o.reg.contains(c):
                        continue
                    if not _clip_ok(o.a, ax, [c])[0]:
                        continue
                    near[o.row] = min(near.get(o.row, dd), dd)
            for row, dd in sorted(near.items()):
                m = to_mm(dd)
                out.append(f"{pose}/{fid}: drawn leader end {m:.2f} mm ({px(m):.1f} px) from a drawn line of {row} "
                           f"(K4 p, least {NP_OTHER_MM} mm, {px(NP_OTHER_MM):.1f} px)")
            return out

        def c_q():
            """(q) 1.5 (h) r2 (orchestrator A.4, M1 s15r1 leader findings): the drawn leader against every part area it
            crosses or runs inside, per artist kind (npq_kind), samples within the (p) end relief NP_OTHER_MM of the
            drawn end excepted:
            (q1) another row's cut-part area (a hatch, a fill, or a solid outline of a row cut in this Axes): any run;
                 in plan views (NPQ_UNDERLAY_VIEWS) an area drawn below the target's top piece (draw rank) whose outer
                 boundary encloses every ink sample of the target (TOL_Z; P9i-top 2, NPQ_UNDER_ENCL) is admitted
                 (the stack the target is drawn on; premise: in plan the later-drawn part covers, the K8 cover reading);
            (q2) its own row's area (its pieces and sub-artists, its one_body group and parent, _p_relief), every kind
                 including a dashed outline: any run;
            (q3) another row's uncut solid outline holding the last sample before the end relief (the leader ends inside
                 another part), outside the underlay views: the final run; a target nested inside that part (every
                 sample of its own ink inside that outline or on it, NPQ_NESTED) is admitted."""
            out = []
            if NPQ_OFF:
                return out
            sm = sampled()
            S, seg, Sx, sb = sm["S"], sm["seg"], sm["Sx"], sm["sb"]
            far = np.hypot(Sx[:, 0] - E[0], Sx[:, 1] - E[1]) > own
            if not far.any():
                return out
            last = int(np.nonzero(far)[0].max())
            under = NPQ_UNDERLAY and view in NPQ_UNDERLAY_VIEWS
            found = {}
            for o in I:
                kind = npq_kind(o)
                if kind is None or not hit_box(o.box, sb):
                    continue
                mine = _own_gid(o.gid, fid) or _p_relief(o.gid, fid, ax)
                cut = kind in ("hatch", "fill") or (kind == "outline" and o.row in cut_rows)
                if (LABELWITH_Q2 and mine and kind == "outline" and not cut and not (o.gid == fid or o.gid.startswith(fid + ":"))
                        and any(o.gid == t or o.gid.startswith(t + ":") for t in LABEL_WITH.get(fid, ()))):
                    continue   # P9b R1: a named enclosing uncut outline (white inside) is crossed to reach the target
                if not mine and not cut and (kind != "outline" or under):
                    continue
                m_ = npq_mask(o, Sx) & far
                if not m_.any():
                    continue
                if not mine and not cut:   # (q3) uncut outline: the final run only, when it holds the end
                    if not m_[last]:
                        continue
                    if NPQ_NESTED and npq_nested(o, fid):
                        continue   # the target lies wholly inside the other part (nested): no end outside it exists
                    k = last
                    while k >= 0 and m_[k]:
                        k -= 1
                    L = float(last - k) * step_d
                    tag = "q3"
                else:
                    if not mine and under and o.rank is not None and o.rank < npq_top(fid) and (not NPQ_UNDER_ENCL or npq_enclosed(o, fid)):
                        continue   # plan underlay: drawn below the target and enclosing its ink (P9i-top 2), the stack it stands on
                    L = float(m_.sum()) * step_d
                    tag = "q2" if mine else "q1"
                key = (o.row, kind, tag)
                if key not in found or L > found[key]:
                    found[key] = L
            for (row, kind, tag), L in sorted(found.items()):
                m = to_mm(L)
                where = {"q2": f"inside its own part {row} ({kind}) past the (p) end relief {NP_OTHER_MM} mm",
                         "q1": f"through the {kind} of {row}",
                         "q3": f"and ends inside the {kind} of {row}"}[tag]
                out.append(f"{pose}/{fid}: drawn leader runs {m:.2f} mm ({px(m):.0f} px) {where} (K4 q, {kind})")
            return out

        if only:   # P6j-swe 1 (dry run): the named clauses only
            return [m for nm in only for m in {"n1": c_n1, "n2": c_n2, "n3": c_n3, "o": c_o, "o2": c_o2, "p": c_p, "q": c_q}[nm]()]
        if first:
            for c_ in (c_n1, c_p, c_q, c_n2, c_n3, c_o, c_o2):
                r_ = c_()
                if r_:
                    return r_
            return []
        if cap is not None:   # P9i-swe 2: count with a ceiling (least-score scan): stop once cap messages are held
            out = []
            for c_ in (c_n1, c_p, c_q, c_n2, c_n3, c_o, c_o2):
                out += c_()
                if len(out) >= cap:
                    return out
            return out
        return c_n1() + c_n2() + c_n3() + c_o() + c_o2() + c_p() + c_q()
    return judge


def _np_axes_judge_ref(ax, view):
    """P6i-swe prototype: per-Axes setup of leader_drawn_issues; returns judge(pose, fid, disp, lz, lg) or None (premise)."""
    rf = real_figure(ax.figure)
    D, R, prem = collinear_scale(ax)
    if prem:
        return None
    kx = ax.transData.transform([(1, 0)])[0][0] - ax.transData.transform([(0, 0)])[0][0]
    f = rf.dpi / 25.4                       # px per paper mm
    mm = lambda v: v * f / abs(kx)          # noqa: E731  paper mm -> data mm
    to_mm = lambda d: d * abs(kx) / f       # noqa: E731  data mm -> paper mm
    px = lambda v: v * f                    # noqa: E731  paper mm -> px
    renderer = rf.canvas.get_renderer()
    inv = ax.transData.inverted()
    section = view in NP_N1_VIEWS
    rank = _rank(ax)
    kids = ax.get_children()
    arts = [a for a in artists(ax) if a.get_gid() and a.get_visible()]
    later = _later_axes(rf, ax)
    polys_of = {}

    def polys(a):
        if id(a) not in polys_of:
            polys_of[id(a)] = artist_polys(a)
        return polys_of[id(a)]
    _vx = {}
    _dv = globals()["drawn_vertices"]

    def drawn_vertices(a):   # noqa: F811  cached per artist
        if id(a) not in _vx:
            _vx[id(a)] = _dv(a)
        return _vx[id(a)]

    def judge(pose, fid, disp, lz, lg):
        out = []
        path = inv.transform(disp)
        path = np.asarray([p for i, p in enumerate(path) if i == 0 or math.hypot(*(p - path[i - 1])) > 1e-12])
        if len(path) < 2:
            return out
        end = (float(path[-1][0]), float(path[-1][1]))
        # (n1)
        if section:
            tu = mm(NP_CROSS_MM)
            lo, hi = float(path[:, 0].min()), float(path[:, 0].max())
            if lo < -tu and hi > tu:
                m = to_mm(min(-lo, hi))
                out.append(f"{pose}/{fid}: drawn leader crosses u = 0 (u {lo:.1f} to {hi:.1f}; {m:.2f} mm, {px(m):.1f} px past it on the shorter side) (K4 n1, {view})")
        # (n2)
        best = {}
        lim, own = mm(NP_VERTEX_MM), mm(NP_OTHER_MM)
        pb = (path[:, 0].min() - lim, path[:, 0].max() + lim, path[:, 1].min() - lim, path[:, 1].max() + lim)
        for a in arts:
            ga = a.get_gid()
            if _own_gid(ga, fid) or isinstance(a, FancyArrowPatch) or not isinstance(a, (Patch, Line2D, Collection)):
                continue
            vs = [v for v in drawn_vertices(a) if pb[0] <= v[0] <= pb[1] and pb[2] <= v[1] <= pb[3]
                  and math.hypot(v[0] - end[0], v[1] - end[1]) > own]
            if vs:
                ok = _clip_ok(a, ax, vs)
                vs = [v for v, k in zip(vs, ok) if k]
            if not vs:
                continue
            V = np.asarray(vs)
            d = _poly_dist(V, path)
            i = int(np.argmin(d))
            if d[i] < lim:
                row = ga.split(":")[0]
                if row not in best or d[i] < best[row][0]:
                    best[row] = (float(d[i]), vs[i])
        for row, (d, v) in sorted(best.items()):
            m = to_mm(d)
            out.append(f"{pose}/{fid}: drawn leader passes {m:.2f} mm ({px(m):.1f} px) from a drawn vertex of {row} at ({v[0]:.1f}, {v[1]:.1f}) "
                       f"(K4 n2, least {NP_VERTEX_MM} mm, {px(NP_VERTEX_MM):.1f} px)")
        # samples of the drawn path
        S, seg = _samples([tuple(p) for p in path], mm(NP_STEP_MM))
        Sx = np.asarray(S)
        sb = (Sx[:, 0].min(), Sx[:, 0].max(), Sx[:, 1].min(), Sx[:, 1].max())
        step_d = mm(NP_STEP_MM)

        def near_box(a):
            qs = [q for q in polys(a) if len(q) >= 3]
            if not qs:
                return None
            xs = [p[0] for q in qs for p in q]
            ys = [p[1] for q in qs for p in q]
            if max(xs) < sb[0] or min(xs) > sb[1] or max(ys) < sb[2] or min(ys) > sb[3]:
                return None
            return qs
        # (n3)
        found3 = {}
        for a in arts:
            ga = a.get_gid()
            if _own_gid(ga, fid) or not strokes_boundary(a):
                continue
            qs = near_box(a)
            if qs is None:
                continue
            edges = [e for q in qs for e in straight_edges(q, mm(NP_INSIDE_MM))]
            if not edges:
                continue
            inside = list(_np_drawn(a, ax, Sx, qs))
            runs, cur, cseg = [], [], None
            for k, ins in enumerate(inside):
                if ins and (cseg is None or seg[k] == cseg):
                    cur.append(k)
                    cseg = seg[k]
                else:
                    if cur:
                        runs.append((cur, cseg))
                    cur, cseg = ([k], seg[k]) if ins else ([], None)
            if cur:
                runs.append((cur, cseg))
            for ks, si in runs:
                L = (len(ks) - 1) * step_d
                if L < mm(NP_INSIDE_MM):
                    continue
                p0, p1 = path[si], path[si + 1]
                Pr = Sx[ks]
                cand = []
                for e0, e1 in edges:
                    ang = _angle_off(p0, p1, e0, e1)
                    if ang <= NP_EDGE_DEG:
                        cand.append((float(np.median(_seg_pts_dist(Pr, e0, e1))), ang))
                band = [c for c in cand if c[0] <= mm(NP_EDGE_BAND_MM)]
                if band:
                    dist, ang = min(band)
                    row = ga.split(":")[0]
                    if row not in found3 or L > found3[row][0]:
                        found3[row] = (L, ang, dist)
        for row, (L, ang, dist) in sorted(found3.items()):
            m, dm = to_mm(L), to_mm(dist)
            out.append(f"{pose}/{fid}: drawn leader runs {m:.1f} mm ({px(m):.0f} px) inside the part of {row} within {ang:.1f} deg of its edge, "
                       f"{dm:.2f} mm ({px(dm):.0f} px) from it (K4 n3, {NP_EDGE_DEG:g} deg, band {NP_EDGE_BAND_MM:g} mm)")
        # (o) and its premise
        over, transl = {}, {}
        for a in arts:
            ga = a.get_gid()
            if _own_gid(ga, fid) or not is_area(a) or rank[id(a)] <= lz:
                continue
            al = fill_alpha(a)
            hides = is_opaque(a) or bool(a.get_hatch())
            tr = TRANSLUCENT_MAX + 1e-9 < al < OPAQUE_ALPHA - 1e-9
            if not hides and not tr:
                continue
            n_ = int(_np_drawn(a, ax, Sx, polys(a)).sum())
            if n_ and hides:
                over[ga.split(":")[0]] = over.get(ga.split(":")[0], 0) + n_
            if n_ and tr:
                transl[ga.split(":")[0]] = al
        for ax2 in later:
            aid = getattr(ax2, "sketch_axes", None) or "Axes"
            inv2 = ax2.transData.inverted()
            bb = ax2.get_window_extent(renderer)
            DS = disp_samples(disp, f * NP_STEP_MM)
            inb = np.asarray([(bb.x0 <= x <= bb.x1 and bb.y0 <= y <= bb.y1) for x, y in DS])
            D2 = inv2.transform(DS)
            fc = ax2.patch.get_facecolor()
            if ax2.patch.get_visible() and fc is not None and fc[3] > 0 and inb.any():
                over[f"{aid} Axes background"] = int(inb.sum())
            for a in artists(ax2):
                if not a.get_gid() or not a.get_visible() or not is_area(a) or not (is_opaque(a) or a.get_hatch()):
                    continue
                n_ = int((inb & _np_drawn(a, ax2, D2, artist_polys(a))).sum())
                if n_:
                    key = f"{a.get_gid().split(':')[0]} ({aid})"
                    over[key] = over.get(key, 0) + n_
        for row, n_ in sorted(over.items()):
            m = n_ * NP_STEP_MM
            out.append(f"{pose}/{fid}: drawn leader runs under {row} over about {m:.1f} mm ({px(m):.0f} px) (K4 o)")
        for row, al in sorted(transl.items()):
            out.append(f"{pose}/{fid}: a fill of {row} at rendered alpha {al:.2f} renders above the drawn leader "
                       f"(between {TRANSLUCENT_MAX} and {OPAQUE_ALPHA}) (K4 premise of (o))")
        # (o2) contrast against the topmost area below the leader
        below = []
        for a in arts:
            if not is_area(a) or rank[id(a)] >= lz:
                continue
            qs = near_box(a)
            if qs is None:
                continue
            m_ = _np_drawn(a, ax, Sx, polys(a))
            if m_.any():
                below.append((rank[id(a)], a, m_))
        below.sort(key=lambda x: x[0])
        stack_at = [[] for _ in S]   # areas under each sample, bottom (drawn first) to top
        for _, a, m_ in below:
            for k in np.nonzero(m_)[0]:
                stack_at[k].append(a)
        g_paper = _paper_grey(rf, ax)
        bad = []
        for k, st in enumerate(stack_at):
            why, judged = None, None
            if st:
                si = seg[k]
                dd = path[si + 1] - path[si]   # equal-aspect premise: data direction is paper direction
                th = math.degrees(math.atan2(float(dd[1]), float(dd[0])))
                hit, fill_a = None, None
                for a in reversed(st):   # top down; nothing under an opaque fill renders
                    if not _own_gid(a.get_gid(), fid):
                        hd = [d for d in hatch_dirs(a.get_hatch()) if _dir_off(th, d) <= NP_O2_HATCH_DEG]
                        if hd and hit is None:
                            hit = (a, min(_dir_off(th, d) for d in hd))
                        if fill_a is None and fill_alpha(a) > 0:
                            fill_a = a
                    if is_opaque(a):
                        break
                g = g_paper
                for a in st:   # bottom up
                    al = fill_alpha(a)
                    if al > 0:
                        g = g * (1.0 - al) + _grey(tuple(a.get_facecolor()[:3]) + (1.0,)) * al
                if hit is not None:
                    why, judged = ("hatch", hit[0].get_hatch(), hit[1]), hit[0]
                elif fill_a is not None and abs(g - lg) < NP_O2_GREY:
                    why, judged = ("fill", None, abs(g - lg)), fill_a
            bad.append((judged.get_gid().split(":")[0], why) if why else None)
        found2 = {}
        k = 0
        while k < len(bad):
            if bad[k] is None:
                k += 1
                continue
            row, kind = bad[k][0], bad[k][1][0]
            j = k
            while j + 1 < len(bad) and bad[j + 1] is not None and bad[j + 1][0] == row and bad[j + 1][1][0] == kind:
                j += 1
            L = j - k   # sample steps
            Lm = L * NP_STEP_MM
            if Lm >= NP_INSIDE_MM - 1e-9 and ((row, kind) not in found2 or Lm > found2[(row, kind)][0]):
                found2[(row, kind)] = (Lm, bad[k][1])
            k = j + 1
        for (row, kind), (Lm, why) in sorted(found2.items()):
            if kind == "fill":
                out.append(f"{pose}/{fid}: drawn leader runs {Lm:.1f} mm ({px(Lm):.0f} px) over the fill of {row} at grey difference {why[2]:.2f} "
                           f"(K4 o2, fill, least {NP_O2_GREY})")
            else:
                out.append(f"{pose}/{fid}: drawn leader runs {Lm:.1f} mm ({px(Lm):.0f} px) over the hatch {why[1]!r} of {row} within {why[2]:.1f} deg of its direction "
                           f"(K4 o2, hatch, {NP_O2_HATCH_DEG:g} deg)")
        # (p)
        ink = ink_pieces(ax, fid)
        if ink:
            d = ink_distance(end, ink)
            if d > mm(NP_END_MM):
                m = to_mm(d)
                out.append(f"{pose}/{fid}: drawn leader ends {m:.2f} mm ({px(m):.1f} px) off its part (K4 p, least {NP_END_MM} mm, {px(NP_END_MM):.1f} px)")
        E = np.asarray([end])
        near = {}
        for a in arts:
            ga = a.get_gid()
            if _own_gid(ga, fid) or _p_relief(ga, fid, ax) or isinstance(a, FancyArrowPatch):
                continue
            if isinstance(a, Patch):
                if not strokes_boundary(a):
                    continue
                rings = [list(q) + [q[0]] for q in polys(a) if len(q) >= 2]
            elif isinstance(a, (Line2D, Collection)):
                rings = [list(q) for q in polys(a) if len(q) >= 2]
            else:
                continue
            reg = drawn_region(a)
            for q in rings:
                for i in range(len(q) - 1):
                    dd = float(_seg_pts_dist(E, q[i], q[i + 1])[0])
                    if dd < mm(NP_OTHER_MM):
                        c = _closest_on(end, q[i], q[i + 1])
                        if reg is not None and not reg.contains(c):
                            continue
                        if not _clip_ok(a, ax, [c])[0]:
                            continue
                        row = ga.split(":")[0]
                        near[row] = min(near.get(row, dd), dd)
        for row, dd in sorted(near.items()):
            m = to_mm(dd)
            out.append(f"{pose}/{fid}: drawn leader end {m:.2f} mm ({px(m):.1f} px) from a drawn line of {row} "
                       f"(K4 p, least {NP_OTHER_MM} mm, {px(NP_OTHER_MM):.1f} px)")
        return out
    return judge


@_scoped_label_rules(_ctx_spec)   # P9r3b (Design Note 40 R1): the label rules scoped to this call
def leader_drawn_issues(ctx):
    """K4 (n) to (p) on the drawn leader of every label annotation (gid label:<id>) of every Axes of the context, on a
    script-drawn figure (the context's script or its parent's):
    (n1) views drawn about the drill axis (NP_N1_VIEWS: section_yz, section_xz, side_xz, side_yz; P0D FIX N1-1, TP1.5-4):
         the drawn leader crosses u = 0 (the view's horizontal data coordinate; reaches NP_CROSS_MM on both sides);
    (n2) the drawn leader passes within NP_VERTEX_MM of a drawn vertex of another row (drawn_vertices, inside the Axes
         clip box), a vertex within NP_OTHER_MM of its own drawn end excepted (P0D FIX N2-1);
    (n3) the drawn leader runs inside a drawn part of another row (an artist whose boundary is drawn: strokes_boundary,
         as drawn: rings, clip region and Axes clip box) over at least NP_INSIDE_MM, within NP_EDGE_DEG of one of that
         part's straight edges (straight_edges) whose segment lies within NP_EDGE_BAND_MM of the run (median sample
         distance; P0D FIX N3-1);
    (o)  a sample of the drawn leader (every NP_STEP_MM) lies, inside the artist's drawn region, under an opaque fill
         (rendered alpha at least OPAQUE_ALPHA, the renderer rule) or a hatch of another row that renders above it (higher
         zorder, or equal zorder drawn later), or under an Axes drawn after its own (its background or such an artist of
         it) (TP1.5-2, TP1.5-3); premise: no fill of rendered alpha in (TRANSLUCENT_MAX, OPAQUE_ALPHA) renders above a
         leader sample;
    (o2) over at least NP_INSIDE_MM the colour under the leader merges with it (P0D FIX O-1; 1.5 P0F2 TP1.5r-1, DN35
         R4): the face grey composited in draw order from paper white, the figure and Axes backgrounds and every area
         drawn below the leader at the sample (g = g (1 - alpha) + g_a alpha, rendered fill alpha; a hatch-only area
         adds alpha 0) lies within NP_O2_GREY of the leader's stroke grey, judged against the topmost filled area of
         another row with no opaque area above it; or a hatch of another row not covered by an opaque fill above it
         (any row) runs within NP_O2_HATCH_DEG of the leader;
    (p)  the drawn end lies within NP_END_MM of its row's drawn ink (ink_distance), and no drawn line of another row (a
         Line2D, a Collection, or an edge of a Patch whose boundary is drawn; inside its clip region and Axes clip box)
         lies within NP_OTHER_MM of it (P0D FIX P-1).
    One issue per leader and clause (per leader and other row for n2, n3, o, o2). Thresholds in paper mm at the figure
    dpi, the px equivalent printed."""
    # P9b: R1, R2 read from this spec (P9r3b: set by the label_rules scope of the decorator)
    sp = getattr(ctx, "script_paths", None) or getattr(getattr(ctx, "parent", None), "script_paths", None)
    if not sp:
        return []
    out = []
    for pose, fig in (ctx.figs or {}).items():
        ax = fig.axes[0]
        rf = real_figure(fig)
        judge = _np_axes_judge(ax, ctx.view)
        if judge is None:
            continue
        renderer = rf.canvas.get_renderer()
        kids = ax.get_children()
        only = getattr(ctx, "np_only", None)
        for t in ax.texts:
            g = t.get_gid() or ""
            if not g.startswith("label:") or not hasattr(t, "xy"):
                continue
            fid = leader_own_row(g, ctx.spec, ax)   # 1.5 (d) P6c (P6j-swe 4.2): a callout leg judged on its target's ink
            if only is not None and fid != only:
                continue
            disp = drawn_leader(t, renderer)
            if disp is None:
                continue
            lz = (t.get_zorder(), max(i for i, k in enumerate(kids) if k is t))
            out += judge(pose, fid, disp, lz, _grey(t.arrow_patch.get_edgecolor()))
    return out


def _closest_on(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    s = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
    return (a[0] + s * dx, a[1] + s * dy)


def disp_samples(disp, step):
    """Display points along the drawn path every step px."""
    S, _ = _samples([tuple(p) for p in disp], step)
    return S


REROUTE_MAX = 48   # 1.5 (d) P6: anchors tried per leader by reroute_leaders, nearest the placed anchor first


def reroute_leaders(ax, P, spec, pose, view):
    """1.5 (d) P6, the K4 (n) to (p) remedy, routes (Step 1.4 gate D3 A; brief 1.5 (d)): after a placer has drawn its
    labels (shrinkA = shrinkB = 0, LEADER_SHRINK_PT), every label whose drawn leader fires a clause of
    leader_drawn_issues gets the first anchor on its own ink (edge samples, ANCHOR_SAMPLES per segment, nearest the placed
    anchor first, at most REROUTE_MAX, none covered by another row's area) whose drawn leader fires none; the text stays
    where the placer stacked it. A row whose spec fixes the anchor (label_anchor_frac, label_theta) keeps it; a leader
    with no clean anchor keeps the placer's (the K4 issue stands). The placer record notes source 'reroute' with the
    anchor taken. Returns {fid: 'moved' | 'kept'}."""
    if LEADER_SHRINK_PT is None:
        return {}
    c = Ctx(P=P, spec=spec, figs={pose: AxesFig(real_figure(ax.figure), ax)}, view=view, script_paths=["reroute"])
    rows = {r["id"]: r for r in (spec or {}).get("features", [])}
    rec = (getattr(ax, "_sc_placer", None) or {}).get("placed") or {}
    issues = leader_drawn_issues(c)
    bad = []
    for m in issues:
        head = m.split(": ", 1)[0]
        fid = head.split("/", 1)[1] if "/" in head else None
        if fid and fid not in bad:
            bad.append(fid)
    anns = {t.get_gid()[len("label:"):]: t for t in ax.texts if (t.get_gid() or "").startswith("label:") and hasattr(t, "xy")}
    rank = _rank(ax)
    out = {}
    for fid in bad:
        row, t = rows.get(fid) or {}, anns.get(fid)
        if t is None or ":" in fid or row.get("label_anchor_frac") is not None or row.get("label_theta") is not None:
            continue   # sub-artist labels (label.on) and spec-fixed anchors keep the placer's anchor
        orig = tuple(t.xy)
        txy = tuple(t.xyann) if getattr(t, "xyann", None) is not None else orig
        same_side = view in NP_N1_VIEWS and abs(orig[0]) > TOL_Z
        cands = []
        for poly, closed in ink_pieces(ax, fid):
            segs = _edges(poly) if closed else [(poly[i], poly[i + 1]) for i in range(len(poly) - 1)]
            for a, b in segs:
                cands += [(a[0] + (b[0] - a[0]) * k / ANCHOR_SAMPLES, a[1] + (b[1] - a[1]) * k / ANCHOR_SAMPLES) for k in range(ANCHOR_SAMPLES + 1)]
        cands.sort(key=lambda q: math.hypot(q[0] - orig[0], q[1] - orig[1]))
        c.np_only = fid
        took = None
        if same_side:   # (n1): the anchor stays on its side of u = 0
            cands = [q for q in cands if (q[0] > 0) == (orig[0] > 0) and abs(q[0]) > TOL_Z]
        hatches = hatch_areas(ax)
        for q in [q for q in cands if math.hypot(q[0] - orig[0], q[1] - orig[1]) > 1e-9][:REROUTE_MAX]:
            if covering_areas(ax, fid, q, rank) or leader_hatch(fid, txy, q, hatches):
                continue
            t.xy = q
            if not leader_drawn_issues(c):
                took = q
                break
        c.np_only = None
        if took is None:
            t.xy = orig
            out[fid] = "kept"
            continue
        out[fid] = "moved"
        if fid in rec:
            rec[fid].update(source="reroute", anchor=[round(took[0], 2), round(took[1], 2)], rerouted_from=[round(orig[0], 2), round(orig[1], 2)])
    if getattr(ax, "_sc_placer", None) is not None:
        ax._sc_placer["reroute"] = out
    return out


@_scoped_label_rules(_ctx_spec)   # P9r3b (Design Note 40 R1): the label rules scoped to this call
def k4_np(ctx):
    """K4 (n) to (p) with their premise for a context: (issues, exempt record or None, firings). A record in K4NP_EXEMPT
    reads exempt: its firings are listed, not issues."""
    # P9b: R1, R2 read from this spec (P9r3b: set by the label_rules scope of the decorator)
    on, rec = _np_judged(ctx)
    if not on:
        return [], None, []
    fir = leader_premise_issues(ctx) + leader_drawn_issues(ctx)
    if rec in K4NP_EXEMPT:
        return [], rec, fir
    return fir, None, fir


TEXT_TOL_PX = 1.0   # 1.3 (h) r2 (Designer M1 S3 r1 F2, F3): text boxes shrunk by 1 px before a crossing or overlap counts


def _fig_texts(fig, r):
    """[(text artist, window extent)] of every visible, non-empty Text of the figure: Axes texts and annotations, titles,
    axis labels, tick labels, figure texts (display pixels)."""
    out = []
    seen = set()
    cands = list(fig.texts)
    for ax in fig.axes:
        cands += list(ax.texts) + [ax.title, ax._left_title, ax._right_title, ax.xaxis.label, ax.yaxis.label]
        for axis in (ax.xaxis, ax.yaxis):   # tick labels as drawn: ticks inside the view interval only
            cands += [lb for tk in axis._update_ticks() for lb in (tk.label1, tk.label2) if lb.get_visible()]
    for t in cands:
        if id(t) in seen or not t.get_visible() or not t.get_text().strip():
            continue
        seen.add(id(t))
        e = Text.get_window_extent(t, r)   # the letters only (an Annotation's own extent includes its arrow)
        if e.width <= 0 or e.height <= 0:
            continue
        if not (fig.bbox.x0 - 1e4 < e.x0 < fig.bbox.x1 + 1e4):
            continue
        out.append((t, e))
    return out


def _seg_box(a, b, box):
    """True when segment a-b (display) meets the open box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    if x1 <= x0 or y1 <= y0:
        return False
    inside = lambda p: x0 < p[0] < x1 and y0 < p[1] < y1  # noqa: E731
    if inside(a) or inside(b):
        return True
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return any(_segs_cross(a, b, corners[i], corners[(i + 1) % 4]) for i in range(4))


def text_overlap_issues(ctx):
    """1.3 (h) r2, K4 (i) (Designer M1 S3 r1 F2, F3). Premise of every leader and label rule: a label is read only when
    no other ink runs through its letters. (i1) The drawn leader of a label annotation (its arrow path as rendered, in
    display pixels) meets no text box of the figure: no other label, note, tick label, axis label or title, and not its
    own text (the leader leaves its own box on the side facing its anchor). (i2) No two text boxes of the figure overlap
    (labels, notes, tick labels of every Axes, titles). Boxes shrunk by TEXT_TOL_PX (1 px). Run once per figure (main
    Axes context), on a drawing of record: a figure built by a sketch script (ctx.script_paths set); a fixture figure
    without a script is a plant for another rule, not a layout."""
    if getattr(ctx, "axes_role", "main") != "main" or not getattr(ctx, "script_paths", None):
        return []
    out = []
    for name, fig in (ctx.figs or {}).items():
        fig = real_figure(fig)
        fig.canvas.draw()
        r = fig.canvas.get_renderer()
        tx = _fig_texts(fig, r)
        boxes = [(t, (e.x0 + TEXT_TOL_PX, e.y0 + TEXT_TOL_PX, e.x1 - TEXT_TOL_PX, e.y1 - TEXT_TOL_PX)) for t, e in tx]
        tname = lambda t: (t.get_gid() or repr(t.get_text().splitlines()[0][:40]))  # noqa: E731
        for t, _ in tx:
            g = t.get_gid() or ""
            ap = getattr(t, "arrow_patch", None)
            if not g.startswith("label:") or ap is None or not ap.get_visible():
                continue
            path = ap.get_path()
            vs = ap.get_transform().transform(path.vertices)
            segs = [(tuple(vs[i]), tuple(vs[i + 1])) for i in range(len(vs) - 1)]
            for t2, b2 in boxes:
                if any(_seg_box(a, b, b2) for a, b in segs):
                    who = "its own text" if t2 is t else f"the text of {tname(t2)}"
                    out.append(f"{name}/{g[len('label:'):]}: label leader runs through {who} (i1)")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                (ta, a), (tb, b) = boxes[i], boxes[j]
                if min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1]):
                    out.append(f"{name}: text {tname(ta)} overlaps text {tname(tb)} (i2)")
        on_, rec_ = _np_judged(ctx)   # (i3), (i4) judged as K4 (n) to (q): records accepted before r2 read exempt
        if on_ and rec_ not in K4NP_EXEMPT:
            if not TEXT_LINE_OFF:
                out += _text_line_issues(name, fig, tx)
            if not TEXT_AREA_OFF:
                out += _text_area_issues(name, fig, tx)
    return out


TEXT_AREA_OFF = False   # 1.5 (h) r2 (premise: a label text inside an Axes, white-space placer; P9i-swe 1.4): True drops (i4) (TXA-PRE-Z)
TEXT_AREA_GRID = 7      # (i4) samples per text-box side
TXA_LABELS_ONLY = False  # P9i-swe 1.4: (i4) reads every Axes text in section and side views (TXA-B3 by deletion: True)


def _text_area_issues(name, fig, tx):
    """(i4) 1.5 (h) r2, premise of label_at (a label text inside an Axes): the text box of a label annotation (gid
    label:..., shrunk by TEXT_TOL_PX) covers no part area of its Axes as drawn: a hatch, a fill (rendered alpha > 0) or
    the interior of a solid stroked outline, inside the area's clip region and the Axes clip box. Samples: a
    TEXT_AREA_GRID square grid over the box. One issue per label and row."""
    out = []
    for t, e in tx:
        g = t.get_gid() or ""
        ax = t.axes
        if ax is None or t not in ax.texts or not t.get_text().strip():
            continue
        lab = g.startswith("label:")
        if not lab and (TXA_LABELS_ONLY or getattr(ax, "sketch_view", None) not in SIDE_VIEWS):
            continue   # P9i-swe 1.4: every Axes text in section and side views; plan views read labels only
        wb = ax.get_window_extent()
        x0, y0, x1, y1 = (max(e.x0 + TEXT_TOL_PX, wb.x0), max(e.y0 + TEXT_TOL_PX, wb.y0), min(e.x1 - TEXT_TOL_PX, wb.x1), min(e.y1 - TEXT_TOL_PX, wb.y1))
        if x1 <= x0 or y1 <= y0:
            continue
        n = TEXT_AREA_GRID
        D_ = np.asarray([(x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * j / (n - 1)) for i in range(n) for j in range(n)])
        S_ = ax.transData.inverted().transform(D_)
        arts = [a for a in artists(ax) if a.get_gid() and a.get_visible() and isinstance(a, Patch) and not isinstance(a, FancyArrowPatch)]
        hit = set()
        for a in arts:
            gid = a.get_gid()
            if gid.startswith(("label:", "leader:", "note:")):
                continue
            row = gid.split(":")[0]
            ls = a.get_linestyle()
            solid = ls in SOLID_STYLES or (isinstance(ls, tuple) and not ls[1])
            if not (a.get_hatch() or (is_area(a) and fill_alpha(a) > 0) or (strokes_boundary(a) and solid)):
                continue
            polys = [q for q in artist_polys(a) if len(q) >= 3]
            cnt = np.zeros(len(S_), dtype=int)
            for q in polys:
                cnt += MPath(np.asarray(q, dtype=float)).contains_points(S_)
            m = cnt % 2 == 1
            reg = drawn_region(a)
            if reg is not None and m.any():
                m = np.asarray([bool(m[i]) and reg.contains((float(S_[i, 0]), float(S_[i, 1]))) for i in range(len(S_))])
            if m.any():
                m &= _clip_ok(a, ax, S_)
            if m.any():
                hit.add(row)
        for row in sorted(hit):
            if lab:
                out.append(f"{name}/{g[len('label:'):]}: the label text lies over the part area of {row} (i4)")
            else:
                out.append(f"{name}: text {t.get_text()[:40]!r} lies over the part area of {row} (i4)")
    return out


TEXT_LINE_OFF = False   # 1.5 (h) r2 (M1 s15r1 S2 F1): True is the pre-change K4 (i) (TXL-B silent)
TEXT_LINE_PX = 0.0      # (i3) a drawn part line within this of a label's text box (px, box shrunk by TEXT_TOL_PX) runs through it
TEXT_LABEL_CLEAR_PX = 12.0   # P9r3 (TXCL; M1 s15r2 S1 F4, S3 F4, S6 F4): rule (l) clearance of a label text (gid label:) inside its
                             # Axes from every drawn part line, saved-scale px (Design Note 35 R1); TXCL-B by deletion: 0.0


def _text_line_issues(name, fig, tx):
    """(i3) 1.5 (h) r2 (M1 s15r1 S2 F1, the drawn-line class of the leader rule): no drawn line of a part (a visible
    Line2D of a tagged row, or the stroked boundary of a tagged Patch, solid or dashed: strokes_boundary; inside its Axes
    clip box) runs through the text box of a text drawn in an Axes (ax.texts: label annotations, theta labels, notes)
    of the same Axes. One issue per text and row."""
    out = []
    for t, e in tx:
        ax = t.axes
        if ax is None or t not in ax.texts:
            continue
        g = t.get_gid() or ("label:" + repr(t.get_text().splitlines()[0][:40]))
        through = text_line_rows(ax, e)
        for row in through:
            out.append(f"{name}/{g[len('label:'):]}: a drawn line of {row} runs through the label text (i3)")
        if TEXT_LABEL_CLEAR_PX > 0 and (t.get_gid() or "").startswith("label:") and _inside_axes(ax, e):
            for row in text_line_rows(ax, e, px=TEXT_LABEL_CLEAR_PX + TEXT_TOL_PX):
                if row not in through:
                    out.append(f"{name}/{g[len('label:'):]}: a drawn line of {row} lies within {TEXT_LABEL_CLEAR_PX:g} px of the label text "
                               f"(i3, rule (l) text clearance)")
    return out


def _inside_axes(ax, e):
    """P9r3 (TXCL): the text box e (display) lies inside the Axes window: a label placed in the Axes (white space or
    label_at), not in a margin column."""
    w = ax.get_window_extent()
    return e.x0 >= w.x0 and e.x1 <= w.x1 and e.y0 >= w.y0 and e.y1 <= w.y1


def text_line_rows(ax, e, px=None):
    """(i3) Rows of ax whose drawn line meets the display box e (a window extent; shrunk by TEXT_TOL_PX, grown by
    TEXT_LINE_PX, or by px when given: P9r3 rule (l) text clearance). Also the scripts' tag placer test (s2_plan._tags)."""
    g_ = TEXT_LINE_PX if px is None else px
    box = (e.x0 + TEXT_TOL_PX - g_, e.y0 + TEXT_TOL_PX - g_, e.x1 - TEXT_TOL_PX + g_, e.y1 - TEXT_TOL_PX + g_)
    clip = ax.get_window_extent()
    hit = []
    for a in artists(ax):
        gid = a.get_gid() or ""
        if not gid or gid.startswith(("label:", "leader:", "note:")) or not a.get_visible():
            continue
        row = gid.split(":")[0]
        if row in hit:
            continue
        if isinstance(a, Line2D):
            if not float(a.get_linewidth() or 0) > 0 or str(a.get_linestyle()).lower() in ("none", "", " "):
                continue
            rings = [list(q) for q in artist_polys(a) if len(q) >= 2]
        elif strokes_boundary(a):
            rings = [list(q) + [q[0]] for q in artist_polys(a) if len(q) >= 2]
        else:
            continue
        done = False
        for q in rings:
            D_ = ax.transData.transform(np.asarray(q, dtype=float))
            for k in range(len(D_) - 1):
                a0, b0 = tuple(D_[k]), tuple(D_[k + 1])
                if max(a0[0], b0[0]) < box[0] or min(a0[0], b0[0]) > box[2] or max(a0[1], b0[1]) < box[1] or min(a0[1], b0[1]) > box[3]:
                    continue
                if a.get_clip_on():
                    mid = ((a0[0] + b0[0]) / 2, (a0[1] + b0[1]) / 2)
                    if not (clip.x0 - 1e-6 <= mid[0] <= clip.x1 + 1e-6 and clip.y0 - 1e-6 <= mid[1] <= clip.y1 + 1e-6):
                        continue
                if _seg_box(a0, b0, box):
                    hit.append(row)
                    done = True
                    break
            if done:
                break
    return sorted(hit)


def part_head(part):
    """Name head of a not_drawn part: the text before the first ' (' or ' at ' ('descent-stop pads at ...' -> 'descent-stop
    pads', 'LM20UU bushing (OD 32 x 42)' -> 'LM20UU bushing')."""
    return re.split(r" \(| at ", str(part), maxsplit=1)[0].strip()


def figure_note_issues(ctx):
    """Detail 1 common (b), from S2 on (1.2 (c), Designer 1.2 (b) FIX 3): the spec figure_note (plan_figure.figure_note
    or a top-level figure_note) names the head of every not_drawn part, and each figure carries a Text with gid
    note:figure_note whose text names every head. A spec with not_drawn and no figure_note fails, whatever its sketch id
    (Designer 1.2 (c) FIX R1). The only exempt record is one accepted before the rule with no not_drawn entry (S1 r4),
    which this branch passes because its not_drawn is empty; S1 r5 on carries a figure_note."""
    spec = ctx.spec or {}
    note = (spec.get("plan_figure") or {}).get("figure_note") or spec.get("figure_note")
    nd = spec.get("not_drawn") or []
    if note is None:
        return [f"spec error: not_drawn ({len(nd)}) without figure_note"] if nd else []
    norm = lambda s: " ".join(str(s).split())  # noqa: E731
    heads = [part_head(e.get("part") if isinstance(e, dict) else e) for e in nd]
    out = [f"spec figure_note lacks not_drawn part {h!r}" for h in heads if norm(h) not in norm(note)]
    for pose, fig in ctx.figs.items():
        texts = [t.get_text() for t in fig.axes[0].texts if t.get_gid() == NOTE_GID]
        if not texts:
            out.append(f"{pose}: no figure note ({NOTE_GID})")
            continue
        drawn = norm(" ".join(texts))
        out += [f"{pose}: drawn figure note lacks not_drawn part {h!r}" for h in heads if norm(h) not in drawn]
    return out


# ======================================================================== K5 projection

def _is_rect(pts, rel=1e-7):
    """Four vertices with four right angles (any orientation; TP-13 at 1.2 (c))."""
    for i in range(4):
        o, a, b = pts[i - 1], pts[i], pts[(i + 1) % 4]
        e1, e2 = (a[0] - o[0], a[1] - o[1]), (b[0] - a[0], b[1] - a[1])
        n1, n2 = math.hypot(*e1), math.hypot(*e2)
        if n1 < 1e-12 or n2 < 1e-12 or abs(e1[0] * e2[0] + e1[1] * e2[1]) > rel * n1 * n2:
            return False
    return True


def classify(a):
    """Projection class of an artist. 1.2 (c) TP-13: a four-vertex Polygon with four right angles is a rectangle at any
    orientation (a radial rectangle at an oblique azimuth read as trapezoid before); an Annulus is the circle
    projection of an axis-Z part with a bore."""
    if isinstance(a, (Circle, Ellipse, Annulus)):
        return "circle"
    if isinstance(a, FancyArrowPatch):   # 1.3 P4: load and look arrows draw no area (line, arrow kinds)
        return "line"
    if isinstance(a, Rectangle):
        return "rectangle"
    if isinstance(a, Line2D):
        return "line"
    if isinstance(a, Polygon):
        pts = artist_polys(a)[0]
        if len(pts) == 4:
            return "rectangle" if _is_rect(pts) else "trapezoid"
        return "polygon"
    return type(a).__name__


RADIAL_TOL_DEG = 0.1


def _tangential_edges(pts, theta):
    """Edges of a piece that run across the radial direction at theta (within RADIAL_TOL_DEG), with their mean u."""
    out = []
    for p, q in _edges(pts):
        (u0, t0), (u1, t1) = to_ut([p, q], theta)
        L = math.hypot(u1 - u0, t1 - t0)
        if L > 1e-9 and abs(u1 - u0) / L <= math.sin(math.radians(RADIAL_TOL_DEG)):
            out.append(((u0 + u1) / 2, (p, q)))
    return out


def heel_point(pts, theta):
    """Pitch point of a bevel pinion drawn in plan (S2-3, 1.2 (c)): midpoint of the outer of the toothed trapezoid's
    two tangential edges (the heel). None when the piece has no tangential edge pair."""
    te = _tangential_edges(pts, theta)
    if len(te) < 2:
        return None
    _, (p, q) = max(te, key=lambda e: e[0])
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


TICKS_SUFFIX = ":ticks"


def ticks_admission_issue(row, artist, plan, siblings):
    """1.2 (h), Designer M1 r1 F1 rule: K5 admits, under a gear row, one LineCollection sub-artist <row>:ticks (the
    dashed tooth ticks on the underside face) in plan_xy, only when the row carries the K8 ticks_radial predicate that
    enforces the premise (radial direction, ends between toe and heel, count). None when admitted, else the reason."""
    if row is None:
        return "sub-artist of no spec row"
    if row.get("kind") != "gear" or row.get("axis") != "Z" or not plan:
        return f"tick sub-artist admitted only for a gear row with axis Z in plan_xy ({row.get('kind')}, axis {row.get('axis')})"
    if not isinstance(artist, LineCollection):
        return f"tick sub-artist must be a LineCollection (drawn as {type(artist).__name__})"
    if len(siblings) != 1:
        return f"{len(siblings)} tick sub-artists, one admitted"
    if not any(pr.get("pred") == "ticks_radial" for pr in row.get("sense") or []):
        return "tick sub-artist without the K8 ticks_radial predicate on its row (premise unenforced)"
    return None


OUTLINE_SUFFIX = ":outline"
SUB_SUFFIXES = (TICKS_SUFFIX, OUTLINE_SUFFIX)


def outline_admission_issue(row, artist, plan, siblings):
    """r4 (Designer sign-off r3, M1 S2 r2 N2): K5 admits, under a plate row with plan_poly pieces, one unfilled closed
    Polygon <row>:outline in plan_xy, only when the row carries the K8 outline_matches predicate (its premise check).
    None when admitted, else the reason."""
    if row is None:
        return "sub-artist of no spec row"
    if not plan and row.get("section_true"):   # 1.4 (h) r2 (M1 S4 F3): the cut-body outline, judged by K8 cut_outline_issues
        if not isinstance(artist, Line2D):
            return f"section outline sub-artist must be a Line2D (drawn as {type(artist).__name__})"
        return None
    if row.get("kind") != "plate" or not row.get("plan_poly") or not plan:
        return f"outline sub-artist admitted only for a plate row with plan_poly in plan_xy ({row.get('kind')})"
    if not isinstance(artist, Polygon) or artist.get_fill():
        return f"outline sub-artist must be an unfilled Polygon (drawn as {type(artist).__name__}, fill {getattr(artist, 'get_fill', lambda: None)()})"
    if len(siblings) != 1:
        return f"{len(siblings)} outline sub-artists, one admitted"
    if not any(pr.get("pred") == "outline_matches" for pr in row.get("sense") or []):
        return "outline sub-artist without the K8 outline_matches predicate on its row (premise unenforced)"
    return None


def union_boundary(pieces, tol=1e-6):
    """Boundary ring of the union of convex pieces that meet along shared edges (plate pieces): every edge is cut at the
    vertices of the other pieces lying on it; sub-edges carried by two pieces are interior and dropped; the rest are
    chained into one ring and collinear vertices are merged. Counter-clockwise; None when the edges do not close
    into one ring."""
    verts = [tuple(v) for pc in pieces for v in pc]
    subs = {}
    for pc in pieces:
        pc = ccw([tuple(v) for v in pc])
        for a, b in _edges(pc):
            L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
            ts = sorted({0.0, 1.0} | {((v[0] - a[0]) * (b[0] - a[0]) + (v[1] - a[1]) * (b[1] - a[1])) / L2
                                     for v in verts if _pt_seg(v, a, b) <= tol})
            for t0, t1 in zip(ts, ts[1:]):
                if t1 - t0 < 1e-12:
                    continue
                p0 = (round(a[0] + (b[0] - a[0]) * t0, 6), round(a[1] + (b[1] - a[1]) * t0, 6))
                p1 = (round(a[0] + (b[0] - a[0]) * t1, 6), round(a[1] + (b[1] - a[1]) * t1, 6))
                k = frozenset((p0, p1))
                subs.setdefault(k, []).append((p0, p1))
    edges = [v[0] for v in subs.values() if len(v) == 1]
    if not edges:
        return None
    nxt = {}
    for p0, p1 in edges:
        if p0 in nxt:
            return None
        nxt[p0] = p1
    start = edges[0][0]
    ring, cur = [start], nxt[start]
    while cur != start:
        if cur not in nxt or len(ring) > len(edges):
            return None
        ring.append(cur)
        cur = nxt[cur]
    if len(ring) != len(edges):
        return None
    out = []
    for i, q in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        if abs((q[0] - a[0]) * (b[1] - a[1]) - (q[1] - a[1]) * (b[0] - a[0])) > tol:
            out.append(q)
    return out


def outline_matches_issue(ax, ctx, pose, fid):
    """K8 outline_matches (r4, Designer sign-off r3): the <fid>:outline Polygon, through its artist transform, has the
    vertex ring of the boundary of the union of the row's plan_poly pieces: same vertex count, same orientation, every
    vertex within TOL_Z of its partner under one cyclic shift. Returns a list of issue texts."""
    arts = tagged(ax).get(fid + OUTLINE_SUFFIX, [])
    if not arts:
        return ["no outline sub-artist drawn"]
    pcs = _feat(ctx, pose, fid).get("plan_pieces") or []
    want = union_boundary(pcs)
    if want is None:
        return ["plan_poly pieces do not close into one boundary ring"]
    out = []
    for a in arts:
        got = artist_polys(a)[0]
        if len(got) != len(want):
            out.append(f"outline has {len(got)} vertices, the union boundary {len(want)}")
            continue
        if (poly_area(got) > 0) != (poly_area(want) > 0):
            out.append("outline runs clockwise, the union boundary counter-clockwise")
            continue
        best = min(max(math.hypot(got[(i + k) % len(got)][0] - want[i][0], got[(i + k) % len(got)][1] - want[i][1])
                       for i in range(len(want))) for k in range(len(got)))
        if best > TOL_Z:
            out.append(f"outline vertices off the union boundary by {best:.2f}")
    return out


def ticks_radial_issue(ax, fid, pr, P):
    """K8 ticks_radial (1.2 (h), Designer M1 r1 F1 premise): the row's <fid>:ticks LineCollection, through its artist
    transform, holds exactly `count` segments; each lies on a radius (the line through its ends passes within TOL_Z of
    the drill axis, and its ends lie on one side of it) with both ends between r_in - TOL_Z and r_out + TOL_Z.
    Returns a list of issue texts."""
    arts = tagged(ax).get(fid + TICKS_SUFFIX, [])
    if not arts:
        return ["no tick sub-artist drawn"]
    import check_stack as cs  # stdlib + sketch_loader only; no cycle
    r_in, r_out = cs.eval_expr(pr["r_in"], P, {}), cs.eval_expr(pr["r_out"], P, {})
    want = int(round(cs.eval_expr(pr["count"], P, {})))
    segs = [poly for a in arts for poly in artist_polys(a)]
    out = []
    if len(segs) != want:
        out.append(f"{len(segs)} ticks drawn, count {pr['count']} = {want}")
    for i, poly in enumerate(segs):
        if len(poly) != 2:
            out.append(f"tick {i} has {len(poly)} points, needs 2")
            continue
        (x0, y0), (x1, y1) = poly
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1e-9:
            out.append(f"tick {i} has zero length")
            continue
        off = abs(x0 * y1 - x1 * y0) / L
        same_side = (x0 * x1 + y0 * y1) > 0
        ra, rb = math.hypot(x0, y0), math.hypot(x1, y1)
        if off > TOL_Z or not same_side:
            out.append(f"tick {i} not radial: its line passes {off:.2f} from the drill axis")
        if min(ra, rb) < r_in - TOL_Z or max(ra, rb) > r_out + TOL_Z:
            out.append(f"tick {i} r [{min(ra, rb):.2f}, {max(ra, rb):.2f}] outside [{r_in:.2f}, {r_out:.2f}]")
    return out


def expected_projection(kind, axis, normal):
    if normal is None or axis is None:
        return None
    if kind in ("cylinder", "screw"):
        return "circle" if axis == normal else "rectangle"
    if kind in ("cone", "gear"):
        return "circle" if axis == normal else "trapezoid"
    return None


def expected_projection_par(kind, axis, parallel):
    """expected_projection with the axis-normal relation given (1.3 P4: section views)."""
    if axis is None or parallel is None:
        return None
    if kind in ("cylinder", "screw"):
        return "circle" if parallel else "rectangle"
    if kind in ("cone", "gear"):
        return "circle" if parallel else "trapezoid"
    return None


def axis_parallel(row, rec, view, normal):
    """1.3 P4 (O4): is the row's axis along the view normal? In a section view (reflected frame, normal along y') a row
    with axis X or Y and a place is radial (X) or tangential (Y) at its placed theta (S1, S2 meaning of X); without a
    place X and Y are literal. Axis Z lies in every vertical section plane. The record is in the reflected section frame
    (reflect_record: theta' = 90 - theta, normal along y'), so |sin t'| > |cos t'| is |a . n| > |a x n| for the true
    normal X (1.5 (c) fix pass: Topologist TP1.5c-8 returned with this measurement)."""
    axis = row.get("axis")
    if axis is None:
        return None
    if view in SECTION_VIEWS:
        if axis == "Z":
            return False
        pl = (rec or {}).get("place")
        if pl:
            t = math.radians(pl["theta"]) + (math.pi / 2 if axis == "Y" else 0.0)
            return abs(math.sin(t)) > abs(math.cos(t))
        return axis == normal
    return axis == normal


MARK_SUB = "line"


def _hull_contains(hull, v, tol=TOL_Z):
    """Half-space test of point v against every edge (p, q) of the CCW convex hull: cross(q - p, v - p) >= -tol |q - p|."""
    for i in range(len(hull)):
        p, q = hull[i], hull[(i + 1) % len(hull)]
        ex, ey = q[0] - p[0], q[1] - p[1]
        if ex * (v[1] - p[1]) - ey * (v[0] - p[0]) < -tol * math.hypot(ex, ey):
            return False
    return True


def _on_vertical_edge(v, polys, tol=TOL_Z):
    for P in polys:
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]
            if abs(a[0] - b[0]) <= tol and abs(v[0] - a[0]) <= tol and min(a[1], b[1]) - tol <= v[1] <= max(a[1], b[1]) + tol:
                return True
    return False


def _z_S_expr(ctx, pose, expr):
    import check_stack as _cs   # lazy: check_stack imports no sketch module (K6 import guard)
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    return _cs.to_shop_floor(_cs.eval_expr(expr, ctx.P, names), ctx.P)


def mark_issues(ctx, ax, pose, prow, arts):
    """Topologist P0T section 4 (signed in advance; landed 1.3 P4): K5 admits one Line2D <row>:line per row per pose as
    ink on its parent when M1 to M5 hold. Section form (1.3 P4, s3_spec anchor_bearing_c): M4 reads the convex hull of
    the parent's drawn pieces and M5 an endpoint on a vertical edge of any parent piece, which for a one-piece parent
    (S1 anchors) is the signed form."""
    fid = prow["id"] if prow else None
    m = (prow or {}).get("mark")
    if not m or m.get("sub") != MARK_SUB:   # M1
        return ["mark sub-artist without a mark declaration on its row (premise unenforced) (M1)"]
    if prow.get("kind") in NO_AREA_KINDS:   # M2
        return [f"mark on a {prow.get('kind')} row: the parent draws no area (M2)"]
    own = [x for x in tagged(ax).get(fid, []) if isinstance(x, Patch) and not getattr(x, "_sc_hidden_copy", False) and least_thickness(x) > TOL_Z]
    if not own:
        return [f"mark on {fid}: parent {fid} not drawn as an area at this pose (M2)"]
    if len(arts) != 1:   # M3 count
        return [f"{len(arts)} mark artists on {fid} (one per row per pose) (M3)"]
    a = arts[0]
    if not isinstance(a, Line2D):   # M3 type
        return [f"mark drawn as a {type(a).__name__}, not a Line2D (M3)"]
    pts = artist_polys(a)[0]
    if len(pts) != 2:
        return [f"mark with {len(pts)} vertices, needs 2 (M3)"]
    if ctx.view not in SIDE_VIEWS:
        return [f"mark not admitted in {ctx.view} (side and section views only) (M5)"]
    polys = [p for x in own for p in artist_polys(x)]
    hull = convex_hull([q for P in polys for q in P])
    out = []
    for v in pts:   # M4
        if not _hull_contains(hull, v):
            out.append(f"mark endpoint ({v[0]:.2f}, {v[1]:.2f}) outside the drawn {fid} (M4)")
    (x0, z0), (x1, z1) = pts
    if abs(z1 - z0) > TOL_Z:   # M5 direction
        out.append(f"mark not normal to the axis: dz {z1 - z0:.2f} (M5)")
    zw = _z_S_expr(ctx, pose, m["z"])
    if abs((z0 + z1) / 2 - zw) > TOL_Z:   # M5 place
        out.append(f"mark at z {(z0 + z1) / 2:.2f} against mark.z {zw:.2f} z_S ({m['z']}) (M5)")
    for v in pts:
        if not _on_vertical_edge(v, polys):
            out.append(f"mark endpoint ({v[0]:.2f}, {v[1]:.2f}) not on a vertical edge of {fid} (M5)")
    return out


def _in_any(v, polys, tol=TOL_Z):
    return any(len(P) >= 3 and (_inside(v, P) or min_distance([v], P) <= tol) for P in polys)


def sub_artist_issues(ctx, ax, pose, rows, gid, arts):
    """1.3 P4: admission of a <row>:<sub> artist. :line is a mark (mark_issues). Any other sub must be declared in the
    row's sub_artists; balls: Circle patches, every drawn point inside a drawn piece of the row (ink on the part);
    lever: one two-vertex Line2D whose ends equal the row's lever.from and lever.to (section frame u, z_A) within TOL_Z."""
    fid, sub = gid.rsplit(":", 1)
    prow = rows.get(fid)
    if prow is None:
        return [f"sub-artist of no spec row {fid}"]
    arts = [a for a in arts if not getattr(a, "_sc_hidden_copy", False)]   # 1.4 (h) r2 (TP1.4-5): a renderer hidden copy repeats the stroke; clause (6) judges it
    if sub == MARK_SUB:
        return mark_issues(ctx, ax, pose, prow, arts)
    if sub not in (prow.get("sub_artists") or []):
        return [f"sub-artist {sub} not declared in {fid} sub_artists"]
    if sub == "arc":   # 1.3 (h) r2 (Topologist TP1.3-13): the plan theta arc, no parent area needed
        return arc_issues(ctx, ax, pose, prow, arts)
    if sub == "ext":   # 1.3 (h) r3 (Designer r2 item 3): dimension extension lines, the parent is a line row
        return ext_issues(ctx, ax, pose, prow, arts)
    if sub == "balls" and prow.get("kind") == "sphere":   # 1.5 (d) P6b (R-RB): the balls are the row's only artists
        return sphere_balls_issues(ctx, ax, pose, prow, arts)
    own = [x for x in tagged(ax).get(fid, []) if isinstance(x, Patch) and not getattr(x, "_sc_hidden_copy", False)]
    if not own and not prow.get("body_out"):
        return [f"{sub} on {fid}: parent {fid} not drawn at this pose"]
    if sub == "pin":   # 1.5 (c) fix pass (TP1.5c-9 b): cross pin through the named row
        return pin_sub_issues(ctx, ax, pose, prow, arts)
    if sub == "root":   # 1.3 (h) r2 (Topologist TP1.3-15): the simplified thread, two dashed root lines
        return root_issues(ctx, ax, pose, prow, arts, own)
    if sub == "slits":   # 1.4 P4: section-view tick class (Topologist P2r 3.1, form (a))
        return slit_issues(ctx, ax, pose, prow, arts, own, rows)
    if sub == "wing":   # 1.4 P4: beyond part by declared x_band (Designer P3a O3)
        return wing_issues(ctx, ax, pose, prow, arts, own)
    if sub == "sweep":   # 1.4 P4: S3 sweep form as a sub-artist
        return sweep_issues(ctx, ax, pose, prow, arts, own)
    if sub == "balls":
        polys = [p for x in own for p in artist_polys(x)]
        out = []
        for a in arts:
            if not isinstance(a, Circle):
                out.append(f"balls drawn as a {type(a).__name__}, not a Circle")
                continue
            bad = [v for P in artist_polys(a) for v in P if not _in_any(v, polys)]
            if bad:
                out.append(f"ball at ({a.center[0]:.2f}, {a.center[1]:.2f}) outside the drawn {fid} ({len(bad)} points)")
        return out
    if sub == "pitch":   # 1.5 (c) fix pass (TP1.5c-9 a): the dashed pitch line from the spec pitch block
        return pitch_sub_issues(ctx, pose, prow, arts)
    if sub == "ticks" and ctx.view in SIDE_VIEWS:   # 1.5 (d) P6b (Designer P6i-des 1.7, Topologist R-TK)
        return section_tick_issues(ctx, ax, pose, prow, arts, rows)
    if sub == "lever":
        lv = prow.get("lever") or {}
        if not lv.get("from") or not lv.get("to"):
            return [f"lever on {fid} without lever.from / lever.to in the spec"]
        if len(arts) != 1 or not isinstance(arts[0], Line2D) or len(artist_polys(arts[0])[0]) != 2:
            return [f"lever on {fid}: needs one two-vertex Line2D ({len(arts)} artists)"]
        import check_stack as _cs
        names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
        want = [(_cs.eval_expr(e[0], ctx.P, names), _cs.to_shop_floor(_cs.eval_expr(e[1], ctx.P, names), ctx.P)) for e in (lv["from"], lv["to"])]
        got = artist_polys(arts[0])[0]
        out = []
        for w, g, nm in zip(want, got, ("from", "to")):
            if math.hypot(w[0] - g[0], w[1] - g[1]) > TOL_Z:
                out.append(f"lever {nm} drawn ({g[0]:.2f}, {g[1]:.2f}) vs spec ({w[0]:.2f}, {w[1]:.2f})")
        return out
    if sub == "beyond_edge":   # P9b (Topologist P9i-top 5): horizontal Line2D pieces, each from a drawn piece of the row toward a strut node
        out = []
        for a in arts:
            if not isinstance(a, Line2D) or len(artist_polys(a)[0]) != 2:
                out.append(f"beyond_edge on {fid}: needs two-vertex Line2D pieces")
                continue
            (u0, z0), (u1, z1) = artist_polys(a)[0]
            if abs(z1 - z0) > TOL_Z:
                out.append(f"beyond_edge on {fid}: not along a face (dz {z1 - z0:.2f})")
        return out
    blk = prow.get(sub)
    if BLOCK_ADMIT and isinstance(blk, dict) and blk.get("u") and blk.get("z") and ctx.view in SIDE_VIEWS:   # P9b (Designer r2 R4)
        return block_sub_issues(ctx, ax, pose, prow, sub, blk, arts, own)
    return [f"sub-artist {sub} has no admission rule"]


BLOCK_ADMIT = True   # P9b (Designer r2 inputs R4): the block sub-artist admission (BLOCK-B by deletion: False)


def block_sub_issues(ctx, ax, pose, prow, sub, blk, arts, own):
    """R4 block sub-artist (Designer r2 inputs section 1; S6 F8 PSRU): <sub>: {u: [a, b], z: [c, d], hatch} is one closed
    hatched rectangle under gid <row>:<sub>, its corners at the spec u (section frame) and z (z_A expr, plotted z_S)
    within TOL_Z. Premise: the block lies inside the parent's bore at every z: the block shrunk by TOL_Z on every side
    overlaps no drawn piece of the parent row (exact path intersection, filled; P9d FIX TP1.5r2-1)."""
    import check_stack as _cs
    fid = prow["id"]
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    u0, u1 = sorted(float(_cs.eval_expr(e, ctx.P, names)) for e in blk["u"])
    z0, z1 = sorted(_z_S_expr(ctx, pose, e) for e in blk["z"])
    if len(arts) != 1 or not isinstance(arts[0], Patch):
        return [f"block {sub} on {fid}: needs one closed Patch ({len(arts)} artists) (R4)"]
    a = arts[0]
    out = []
    if not a.get_hatch():
        out.append(f"block {sub} on {fid}: not hatched (R4)")
    P_ = np.asarray(artist_polys(a)[0], dtype=float)
    if len(P_) >= 2 and np.allclose(P_[0], P_[-1]):
        P_ = P_[:-1]
    want = [(u0, z0), (u1, z0), (u1, z1), (u0, z1)]
    if len(P_) != 4 or any(min(math.hypot(w[0] - q[0], w[1] - q[1]) for q in P_) > TOL_Z for w in want):
        out.append(f"block {sub} on {fid}: drawn corners {[(round(float(q[0]), 2), round(float(q[1]), 2)) for q in P_]} against the spec "
                   f"u {u0:.2f} to {u1:.2f}, z {z0:.2f} to {z1:.2f} (R4)")
    # 1.5 (h) P9d (Topologist FIX TP1.5r2-1): exact polygon overlap of the block shrunk by TOL_Z with every drawn piece
    # of the parent (hidden copies excluded), in place of the 9 x 9 grid that missed a block across the cup wall
    # P9r3 (Design Note 38 R2, TP1.5r2-1 repeat): the first vertex repeated, as for the parent pieces; with closed=True the
    # last vertex becomes CLOSEPOLY and its coordinates are dropped (4 vertices lost the u0 edge)
    bp = MPath([(u0 + TOL_Z, z0 + TOL_Z), (u1 - TOL_Z, z0 + TOL_Z), (u1 - TOL_Z, z1 - TOL_Z), (u0 + TOL_Z, z1 - TOL_Z),
                (u0 + TOL_Z, z0 + TOL_Z)], closed=True)
    hit = []
    for q in (q for x in own for q in artist_polys(x) if len(q) >= 3):
        Q = np.asarray(q, dtype=float)
        if bp.intersects_path(MPath(np.vstack([Q, Q[:1]]), closed=True), filled=True):
            hit.append(Q)
    if hit:
        out.append(f"block {sub} on {fid} (u {u0:.2f} to {u1:.2f}): overlaps {len(hit)} drawn piece(s) of {fid}, first u "
                   f"{hit[0][:, 0].min():.2f} to {hit[0][:, 0].max():.2f}, z {hit[0][:, 1].min():.2f} to {hit[0][:, 1].max():.2f} "
                   f"(R4 premise: the block lies in the parent's bore)")
    return out


TICK_PREMISE_STEP = 0.25   # mm: sample step along a section tooth tick for the R-TK premise


def section_tick_segments(P, names, row, z_S=True):
    """1.5 (d) P6b (Designer P6i-des 1.7, Topologist P6i-top R-TK): tooth ticks of a gear row in a section view, from the
    spec ticks block {count, side (-u or +u), dir (up or down), length, face: [[r, z], [r, z]] toe corner to heel corner
    (z_A expressions)}: feet at k / (count + 1) of the face edge, mirrored to the side; each tick along the face normal
    whose z component has the sign of dir, of the spec length. Returns [((u0, z0), (u1, z1))]."""
    import check_stack as _cs
    t = row.get("ticks") or {}
    if not t.get("count") or not t.get("face"):
        return []
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    zf = (lambda e: _cs.to_shop_floor(ev(e), P)) if z_S else ev
    sg = -1.0 if t.get("side", "-u") == "-u" else 1.0
    (r0, e0), (r1, e1) = t["face"]
    a = (sg * ev(r0), zf(e0))
    b = (sg * ev(r1), zf(e1))
    dx, dz = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dz)
    nx, nz = -dz / L, dx / L
    if (nz > 0) != (t.get("dir") == "up"):
        nx, nz = -nx, -nz
    if TICK_FLIP.get(row["id"]):
        nx, nz = -nx, -nz
    ln = ev(t["length"])
    n = int(t["count"])
    out = []
    for k in range(1, n + 1):
        f = k / (n + 1)
        x0, z0 = a[0] + dx * f, a[1] + dz * f
        out.append(((x0, z0), (x0 + nx * ln, z0 + nz * ln)))
    return out


TICK_FLIP = {}   # R-TK B2 plants {row: True}: the tick normal reversed


def section_tick_issues(ctx, ax, pose, prow, arts, rows):
    """1.5 (d) P6b: <gear>:ticks in a side or section view. Each drawn tick is a two-vertex Line2D equal (TOL_Z) to one of
    section_tick_segments, one per segment; premise (Topologist R-TK, widened from the Designer's foot u < 0): every
    tick sample (TICK_PREMISE_STEP) lies outside every drawn area piece of every other row in its Axes, so no tick ends
    in a mating member."""
    import check_stack as _cs
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    want = section_tick_segments(ctx.P, names, prow)
    out = []
    got = []
    for a in arts:
        q = artist_polys(a)[0] if isinstance(a, Line2D) and artist_polys(a) else None
        if q is None or len(q) != 2:
            out.append(f"tick drawn as a {type(a).__name__} with {len(q) if q else 0} vertices, needs a two-vertex Line2D")
            continue
        got.append(q)
    if len(got) != len(want):
        out.append(f"{len(got)} ticks drawn against count {len(want)} (spec ticks)")
    for q in got:
        if not any(poly_match(q, list(w)) for w in want):
            out.append(f"tick ({q[0][0]:.2f}, {q[0][1]:.2f}) to ({q[1][0]:.2f}, {q[1][1]:.2f}) is no spec tick (face, side, normal, length)")
    others = [(a.get_gid().split(":")[0], [Q for Q in artist_polys(a) if len(Q) >= 3]) for a in artists(ax)
              if a.get_gid() and isinstance(a, Patch) and not isinstance(a, FancyArrowPatch) and a.get_gid().split(":")[0] != prow["id"]]
    own = [Q for a in tagged(ax).get(prow["id"], []) for Q in artist_polys(a) if len(Q) >= 3]
    for q in got:   # outward: past the foot no tick sample lies inside the row's own pieces
        L = math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1])
        n = max(2, int(L / TICK_PREMISE_STEP) + 1)
        if any(any(_inside(v, Q) and min(_pt_seg(v, a_, b_) for a_, b_ in _edges(Q)) > TOL_Z for Q in own) for v in
               ((q[0][0] + (q[1][0] - q[0][0]) * k / (n - 1), q[0][1] + (q[1][1] - q[0][1]) * k / (n - 1)) for k in range(1, n))):
            out.append(f"tick at ({q[0][0]:.2f}, {q[0][1]:.2f}) points into {prow['id']} (R-TK premise: outward normal)")
    for q in got:
        L = math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1])
        n = max(2, int(L / TICK_PREMISE_STEP) + 1)
        for k in range(n):
            v = (q[0][0] + (q[1][0] - q[0][0]) * k / (n - 1), q[0][1] + (q[1][1] - q[0][1]) * k / (n - 1))
            hit = next((r for r, polys in others if any(_inside(v, Q) for Q in polys)), None)
            if hit:
                out.append(f"tick at ({q[0][0]:.2f}, {q[0][1]:.2f}) runs into {hit} at ({v[0]:.2f}, {v[1]:.2f}) (R-TK premise)")
                break
    return out


def sphere_balls_issues(ctx, ax, pose, prow, arts):
    """1.5 (d) P6b (Topologist P6i-top R-RB): a sphere row (no body piece) draws its in-plane balls as <row>:balls, one Circle
    per side at u = +-balls.r, z = balls.z (z_S), radius balls.d / 2, each within TOL_Z; and no artist under the bare row
    id (one body, drawn once)."""
    import check_stack as _cs
    b = prow.get("balls") or {}
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    ev = lambda e: float(_cs.eval_expr(str(e), ctx.P, names))  # noqa: E731
    r, z, rad = ev(b["r"]), _cs.to_shop_floor(ev(b["z"]), ctx.P), ev(b["d"]) / 2
    out = []
    if tagged(ax).get(prow["id"]):
        out.append(f"{prow['id']}: body drawn under the row id and as balls (R-RB: the balls are the only artists)")
    want = [(r, z), (-r, z)]
    got = []
    for a in arts:
        if not isinstance(a, Circle):
            out.append(f"balls drawn as a {type(a).__name__}, not a Circle")
            continue
        c = a.center   # data coordinates (sc.draw adds the Circle in transData)
        got.append((float(c[0]), float(c[1])))
        if abs(a.radius - rad) > TOL_Z:
            out.append(f"ball radius {a.radius:.3f} against {rad:.3f}")
    if len(got) != 2 or not all(any(math.dist(w, g) <= TOL_Z for g in got) for w in want):
        out.append(f"balls at {[(round(g[0], 2), round(g[1], 2)) for g in got]} against the spec (+-{r:.2f}, {z:.2f})")
    return out


def pitch_sub_issues(ctx, pose, prow, arts):
    """1.5 (c) fix pass (Topologist TP1.5c-9 (a)): <gear>:pitch admitted as dashed two-vertex Line2D, one per side for a
    gear row (two), one for a pinion row (spec vertices); one end equals the spec pitch heel point (u = +-heel r, z_S)
    within TOL_Z; the slope equals the spec angle within 0.5 percent (gear: |dr / dz| = tan(angle), the gear cone
    generator; pinion: |dz / dr| = tan(angle))."""
    import check_stack as _cs
    pt = prow.get("pitch")
    if not pt:
        return [f"pitch on {prow['id']} without a spec pitch block"]
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    r_h = float(_cs.eval_expr(str(pt["heel"][0]), ctx.P, names))
    z_h = _cs.to_shop_floor(float(_cs.eval_expr(str(pt["heel"][1]), ctx.P, names)), ctx.P)
    tn = math.tan(math.radians(float(_cs.eval_expr(str(pt["angle"]), ctx.P, names))))
    pinion = bool(prow.get("vertices"))
    want_n = 1 if pinion else 2
    out = []
    if len(arts) != want_n:
        out.append(f"pitch on {prow['id']}: {len(arts)} line(s), {want_n} expected")
    for a in arts:
        if not isinstance(a, Line2D) or len(artist_polys(a)[0]) != 2:
            out.append(f"pitch on {prow['id']}: needs a two-vertex Line2D ({type(a).__name__})")
            continue
        if a.get_linestyle() in ("-", "solid", "None", "none"):
            out.append(f"pitch on {prow['id']}: line not dashed")
        (u0, z0), (u1, z1) = artist_polys(a)[0]
        if not any(math.hypot(abs(u) - r_h, z - z_h) <= TOL_Z for u, z in ((u0, z0), (u1, z1))):
            out.append(f"pitch on {prow['id']}: no end at the spec heel point (r {r_h:.2f}, z {z_h:.2f})")
        du, dz = abs(u1 - u0), abs(z1 - z0)
        got = (dz / du if du > 1e-12 else float("inf")) if pinion else (du / dz if dz > 1e-12 else float("inf"))
        if abs(got - tn) > 0.005 * tn:
            out.append(f"pitch on {prow['id']}: slope {got:.4f} against tan(angle) {tn:.4f}")
    return out


def pin_sub_issues(ctx, ax, pose, prow, arts):
    """1.5 (c) fix pass (Topologist TP1.5c-9 (b)): <row>:pin admitted as one Circle of radius pin.d / 2 (within TOL_Z) at
    z = pin.z (z_S, within TOL_Z), its centre inside the drawn u extent of the row named by pin.through."""
    import check_stack as _cs
    pn = prow.get("pin") or {}
    if not pn.get("through"):
        return [f"pin on {prow['id']}: spec error, pin block without through (the row the pin crosses)"]
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    zp = _cs.to_shop_floor(float(_cs.eval_expr(str(pn["z"]), ctx.P, names)), ctx.P)
    rp = float(_cs.eval_expr(str(pn["d"]), ctx.P, names)) / 2
    host = pieces(ax, pn["through"])
    if len(arts) != 1 or not isinstance(arts[0], Circle):
        return [f"pin on {prow['id']}: needs one Circle ({len(arts)} artists)"]
    out = []
    c = arts[0]
    if abs(c.center[1] - zp) > TOL_Z or abs(c.radius - rp) > TOL_Z:
        out.append(f"pin on {prow['id']}: centre z {c.center[1]:.2f} r {c.radius:.2f} against spec z {zp:.2f} r {rp:.2f}")
    if not host:
        out.append(f"pin on {prow['id']}: {pn['through']} not drawn")
    else:
        ex = extent_x(host)
        if not ex[0] - TOL_Z <= c.center[0] <= ex[1] + TOL_Z:
            out.append(f"pin on {prow['id']}: centre u {c.center[0]:.2f} outside {pn['through']} u [{ex[0]:.2f}, {ex[1]:.2f}]")
    return out


ARC_DEG_TOL = 0.1   # deg: the arc ends at theta0 and theta1 within this


def arc_issues(ctx, ax, pose, prow, arts):
    """1.3 (h) r2 (Topologist TP1.3-13). Admission of <row>:arc, the theta-sense arc of a plan axes mark. Premise: the arc
    is the one artist that states the theta sense, counter-clockwise from +X seen from +Z (ASSEMBLY.md Coordinate frame),
    so its sense is a sign check. Spec: row field arc {r, theta0, theta1} (r an expression). (a1) plan_xy only. (a2) one
    Line2D; every point on the circle about the origin at r within TOL_Z. (a3) consecutive points turn counter-clockwise:
    cross(p_i, p_i+1) > 0. (a4) first point at theta0, last at theta1 within ARC_DEG_TOL, theta1 > theta0. (a5) an optional
    FancyArrowPatch head: both ends on the circle within TOL_Z, the head end at theta1 within 5 deg, and (head - tail) .
    (-sin theta1, cos theta1) > 0. K8 plan_extent reads the parent row only (the gid <row>:arc is not the row)."""
    import check_stack as _cs
    if ctx.view != "plan_xy":
        return [f"arc on {prow['id']} admitted in plan_xy only (view {ctx.view})"]
    spec_arc = prow.get("arc") or {}
    if not all(k in spec_arc for k in ("r", "theta0", "theta1")):
        return [f"arc on {prow['id']} without arc.r / theta0 / theta1 in the spec"]
    r = float(_cs.eval_expr(str(spec_arc["r"]), ctx.P, {}))
    t0, t1 = float(spec_arc["theta0"]), float(spec_arc["theta1"])
    out = []
    if not t1 > t0:
        out.append(f"arc theta1 {t1:g} not above theta0 {t0:g}")
    lines = [a for a in arts if isinstance(a, Line2D)]
    heads = [a for a in arts if isinstance(a, FancyArrowPatch)]
    if len(lines) != 1 or len(lines) + len(heads) != len(arts) or len(heads) > 1:
        return out + [f"arc on {prow['id']}: needs one Line2D and at most one FancyArrowPatch head ({len(arts)} artists)"]
    pts = artist_polys(lines[0])[0]
    for x, y in pts:
        d = abs(math.hypot(x, y) - r)
        if d > TOL_Z:
            out.append(f"arc point ({x:.2f}, {y:.2f}) {d:.2f} off the circle r {r:g}")
            break
    for i in range(len(pts) - 1):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        if xa * yb - ya * xb <= 0:
            out.append(f"arc turns clockwise at point {i} (cross {xa * yb - ya * xb:.3f}); theta runs counter-clockwise from +X")
            break
    ang = lambda q: math.degrees(math.atan2(q[1], q[0]))  # noqa: E731
    for nm, q, want in (("start", pts[0], t0), ("end", pts[-1], t1)):
        dd = (ang(q) - want + 180) % 360 - 180
        if abs(dd) > ARC_DEG_TOL:
            out.append(f"arc {nm} at {ang(q):.2f} deg against {want:g}")
    for h in heads:
        tail, head = arrow_ends(h)
        if any(abs(math.hypot(*q) - r) > TOL_Z for q in (tail, head)):
            out.append("arc head ends off the circle")
        tx, ty = -math.sin(math.radians(t1)), math.cos(math.radians(t1))
        if (head[0] - tail[0]) * tx + (head[1] - tail[1]) * ty <= 0:
            out.append("arc head points against theta (clockwise)")
        if abs((ang(head) - t1 + 180) % 360 - 180) > 5:
            out.append(f"arc head at {ang(head):.2f} deg, not at theta1 {t1:g}")
    return out


EXT_OVERSHOOT_MAX = 3.0   # mm: an extension line ends past its dimension line by 0 to this (Designer 1.3 (h) r2 e3)


def ext_issues(ctx, ax, pose, prow, arts):
    """1.3 (h) r3 (Designer r2 item 3, raised by The Designer). Admission of <row>:ext, the extension lines of a dimension
    row. Premise: an extension line carries the measured feature out to the dimension line and states no part, so it is
    admitted only where (e4) its parent is a reference row of kind line (spec ext {screw: row}); (e1) it is a horizontal
    two-vertex solid Line2D at the z of one end of the parent's z_rule (TOL_Z), one line per end; (e2) it starts on the
    measured feature, the screw edge facing the dimension line, u_c -+ place half_width (TOL_Z); (e3) it ends past the
    dimension line (the parent's drawn vertical line) by 0 to EXT_OVERSHOOT_MAX and no further. The admitted artist has
    no area; the parent's projected_x and projected_extent read the dimension line alone (gid <row>:ext is not the row)."""
    fid = prow["id"]
    if not prow.get("reference") or prow.get("kind") != "line":
        return [f"ext on {fid}: parent is not a reference line row (e4)"]
    spec_ext = prow.get("ext") or {}
    scr = spec_ext.get("screw")
    f, fs = _feat(ctx, pose, fid), _feat(ctx, pose, scr) if scr else {}
    pl = (fs or {}).get("place")
    if not scr or not pl or f.get("z_min") is None:
        return [f"ext on {fid}: spec ext.screw names no placed row, or the parent has no z_rule"]
    uc, half = sum(pl["x"]) / 2, pl["half_width"]
    dim = [q for a in tagged(ax).get(fid, []) if isinstance(a, Line2D) for q in artist_polys(a)]
    xs = [v[0] for q in dim for v in q]
    if not xs:
        return [f"ext on {fid}: dimension line {fid} not drawn"]
    ud = sum(xs) / len(xs)
    side = 1.0 if ud > uc else -1.0
    u0 = uc + side * half
    out, ends = [], []
    for a in arts:
        if not isinstance(a, Line2D) or len(artist_polys(a)[0]) != 2:
            out.append(f"ext on {fid}: {type(a).__name__} is not a two-vertex Line2D")
            continue
        if a.get_linestyle() not in SOLID_STYLES:
            out.append(f"ext on {fid}: drawn {a.get_linestyle()!r}, extension lines are solid")
        (xa, za), (xb, zb) = artist_polys(a)[0]
        if abs(za - zb) > TOL_Z:
            out.append(f"ext on {fid}: not horizontal (dz {zb - za:.2f}) (e1)")
            continue
        z = (za + zb) / 2
        near = min((f["z_min"], f["z_max"]), key=lambda e: abs(e - z))
        if abs(near - z) > TOL_Z:
            out.append(f"ext on {fid}: at z {z:.2f}, not at a z_rule end ({f['z_min']:.2f} or {f['z_max']:.2f}) (e1)")
            continue
        ends.append(near)
        p_in, p_out = sorted(((xa, za), (xb, zb)), key=lambda q: abs(q[0] - uc))
        if abs(p_in[0] - u0) > TOL_Z:
            out.append(f"ext on {fid}: starts at u {p_in[0]:.2f}, not on the screw edge {u0:.2f} (e2)")
        over = (p_out[0] - ud) * side
        if over < -TOL_Z or over > EXT_OVERSHOOT_MAX + TOL_Z:
            out.append(f"ext on {fid}: ends {over:.2f} past the dimension line u {ud:.2f} (0 to {EXT_OVERSHOOT_MAX:g}) (e3)")
    if not out and sorted(ends) != sorted((f["z_min"], f["z_max"])):
        out.append(f"ext on {fid}: one line per z_rule end needed, drawn at {sorted(round(e, 2) for e in ends)} (e1)")
    return out


def root_issues(ctx, ax, pose, prow, arts, own):
    """1.3 (h) r2 (Topologist TP1.3-15). Admission of <row>:root, the simplified thread of a screw drawn in a side or
    section view: two dashed root lines. Spec: row field root {from, to, d} (z_A expressions; d the root diameter).
    Premise: the lead is in the label; the lines state where the thread runs and its root, nothing else. (r1) side or
    section view. (r2) exactly two Line2D, each two vertices, vertical (|dx| <= TOL_Z), dashed. (r3) the two lines at
    u_c - d / 2 and u_c + d / 2 within TOL_Z, u_c the centre of the parent's drawn pieces over the thread span. (r4) each
    runs from `from` to `to` (z_S) within TOL_Z. (r5) every vertex inside the drawn parent pieces."""
    import check_stack as _cs
    if ctx.view not in SIDE_VIEWS:
        return [f"root on {prow['id']} admitted in a side or section view only (view {ctx.view})"]
    rt = prow.get("root") or {}
    if not all(k in rt for k in ("from", "to")) or not ("d" in rt or "r" in rt):
        return [f"root on {prow['id']} without root.from / to / d (or r) in the spec"]
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    z0 = _cs.to_shop_floor(_cs.eval_expr(str(rt["from"]), ctx.P, names), ctx.P)
    z1 = _cs.to_shop_floor(_cs.eval_expr(str(rt["to"]), ctx.P, names), ctx.P)
    d = float(_cs.eval_expr(str(rt["d"]), ctx.P, names)) if "d" in rt else 2 * float(_cs.eval_expr(str(rt["r"]), ctx.P, names))
    polys = [q for x in own for q in artist_polys(x) if len(q) >= 3]
    if prow.get("section_true"):   # 1.4 P4: a true section mirrored about u = 0 (section_true_issues): u_c is the axis
        uc = 0.0
    else:
        span = [q for q in polys if min(v[1] for v in q) <= z0 + TOL_Z and max(v[1] for v in q) >= z1 - TOL_Z]
        if not span:
            return [f"root on {prow['id']}: no drawn piece of {prow['id']} spans z {z0:.2f} to {z1:.2f}"]
        xs = [v[0] for v in span[0]]
        uc = (min(xs) + max(xs)) / 2
    out = []
    if len(arts) != 2 or not all(isinstance(a, Line2D) and len(artist_polys(a)[0]) == 2 for a in arts):
        return [f"root on {prow['id']}: needs two two-vertex Line2D ({len(arts)} artists)"]
    got = []
    for a in arts:
        (xa, ya), (xb, yb) = artist_polys(a)[0]
        if abs(xa - xb) > TOL_Z:
            out.append(f"root line not vertical (dx {xb - xa:.2f})")
        if a.get_linestyle() in SOLID_STYLES:
            out.append("root line drawn solid (dashed: hidden thread root)")
        lo, hi = sorted((ya, yb))
        if abs(lo - z0) > TOL_Z or abs(hi - z1) > TOL_Z:
            out.append(f"root line z {lo:.2f} to {hi:.2f} against {z0:.2f} to {z1:.2f}")
        if not all(_in_any(v, polys) for v in ((xa, ya), (xb, yb))):
            out.append(f"root line at u {xa:.2f} leaves the drawn {prow['id']}")
        got.append((xa + xb) / 2)
    want = sorted((uc - d / 2, uc + d / 2))
    for w, g in zip(want, sorted(got)):
        if abs(w - g) > TOL_Z:
            out.append(f"root line at u {g:.2f} against {w:.2f} (u_c {uc:.2f} -+ d_r {d:g} / 2)")
    return out


STAND_IN_R1 = "co-signed Topologist P5f3"   # Designer 1.5 (c) re-check R1 (V7): status of the stand-in admission


def stand_in_issue(row, a, rows):
    """Designer 1.5 (c) re-check R1 (V7; 1.5 (c) P5f2; STAND_IN_R1: co-signed by the Topologist, 1.5 (c) P5f3): a strut row that
    carries stand_in {callout, owner, retires} may draw its node-to-node centreline (one two-point Line2D) under its own id;
    a second Line2D under the id in the same Axes fails each of them (Topologist TP-P5f2-1, 1.5 (c) P5f3; K5SI-B3).
    Premise: the named row is a callout (kind callout) declared in the same Axes (its axes name the Axes the line is drawn
    in) whose leaders_to names a stand-in strut. Else the existing TP1.1-9 issue stands. Retired at the designed-hanger
    revision (Design Note 37 A12), where the strut is drawn as its projected tube outline."""
    si = row.get("stand_in") or {}
    if not (si.get("callout") and si.get("owner") and si.get("retires")):
        return f"stand_in on {row['id']} without callout, owner or retires (spec error)"
    aid = getattr(getattr(a, "axes", None), "sketch_axes", None)
    c = (rows or {}).get(si["callout"]) or {}
    lead = [i for i in c.get("leaders_to") or [] if ((rows or {}).get(i) or {}).get("stand_in")]
    if c.get("kind") != "callout" or aid not in (c.get("axes") or []) or not lead:
        return (f"stand-in {row['id']}: callout {si['callout']} is no callout in Axes {aid} leading to a stand-in strut; "
                f"Line2D on a strut row draws no area (TP1.1-9)")
    if len(a.get_xdata()) != 2:
        return f"stand-in {row['id']}: centreline with {len(a.get_xdata())} points (node to node needs 2)"
    n_ln = sum(isinstance(x, Line2D) and not getattr(x, "_sc_hidden_copy", False) for x in tagged(a.axes).get(row["id"], []))   # TP-P5f2-1: one centreline per Axes (a renderer hidden copy is its dashed part, P9b)
    if n_ln != 1:
        return f"stand-in {row['id']}: {n_ln} Line2D in Axes {aid} (the admission is one centreline)"
    return None


def zero_area_issue(row, a, rows=None):
    """TP1.1-9 (1.3 step 0 R5 a; Topologist P0T FIX 1): on a row whose kind draws an area (not line, arrow or callout),
    (1) a non-Patch artist (Line2D, Collection) under the row's own id draws no area and fails; (2) a Patch whose least
    drawn thickness (least_thickness: least 2A/P over its pieces in data coordinates, transform chain applied; Annulus:
    radial width of the transformed rings) is <= TOL_Z (0.05 mm) is no projection of a solid part and fails."""
    kind = row.get("kind")
    if kind in NO_AREA_KINDS:
        return None
    # 2.R R4 (Software Engineer R3 FIX 2): the stand-in centreline admission (stand_in_issue) retired with the stand-in
    # (S6-12 refuses stand_in fields on the designed struts, S6-7 refuses a strut in section_full); K5SI controls retired
    if not isinstance(a, Patch):   # Topologist P0T FIX 1 (c): a line under a part row's own id draws no area
        return f"{type(a).__name__} on a {kind} row draws no area (TP1.1-9)"
    t = least_thickness(a)
    if t <= TOL_Z:
        return f"zero-area {type(a).__name__} (least thickness {t:.4f} mm <= {TOL_Z}) on a {kind} row (TP1.1-9)"
    return None


def _perimeter(P):
    return sum(math.hypot(P[(i + 1) % len(P)][0] - P[i][0], P[(i + 1) % len(P)][1] - P[i][1]) for i in range(len(P)))


def least_thickness(a):
    """Topologist P0T FIX 1 (a): least drawn thickness of a patch in data coordinates (transform chain applied). Annulus:
    radial width, from the transformed rings (outer minus inner mean radius about the ring centre). Any other patch: the
    least 2A/P over its pieces (a w x h rectangle gives wh / (w + h), the short side to first order); a piece with fewer
    than three distinct vertices, or no piece, is 0."""
    polys = [p for p in artist_polys(a) if len(p) >= 1]
    if isinstance(a, Annulus) and len(polys) >= 2:
        rings = sorted(polys, key=lambda p: -poly_area_abs(p) if len(p) >= 3 else 0)[:2]
        cx = sum(x for x, _ in rings[0]) / len(rings[0])
        cy = sum(y for _, y in rings[0]) / len(rings[0])
        r = [sum(math.hypot(x - cx, y - cy) for x, y in q) / len(q) for q in rings]
        return abs(r[0] - r[1])
    ts = []
    for p in polys:
        per = _perimeter(p) if len(p) >= 2 else 0.0
        ts.append(0.0 if len(p) < 3 or per <= 0 else 2 * poly_area_abs(p) / per)
    return min(ts) if ts else 0.0


def _pinion_outline(P, names, row, rec):
    """Section outline (u, z_S) of a pinion row from its spec vertices (offsets from the pinion axis): toe tip, heel tip
    and back face, mirrored about the axis, on the side of its place footprint (u = plan y; in a reflected record,
    place x = plan y)."""
    import check_stack as _cs
    v = row["vertices"]
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    pl = rec.get("place") or {}
    uu = pl.get("x") if rec.get("depth_true") is not None else pl.get("y")
    side = 1 if sum(uu or [1.0]) > 0 else -1
    zc = (rec["z_min"] + rec["z_max"]) / 2
    r_toe, h_toe = ev(v["toe_tip"][0]), float(v["toe_tip"][1])
    r_ht, h_heel = ev(v["heel_tip"][0]), float(v["heel_tip"][1])
    r_back = ev(v["back_face"])
    rz = [(r_toe, zc - h_toe), (r_ht, zc - h_heel), (r_back, zc - h_heel), (r_back, zc + h_heel), (r_ht, zc + h_heel), (r_toe, zc + h_toe)]
    return [(side * r, z) for r, z in rz]


PINION_SPLIT = True   # R-SP B3 plants False: the pinion drawn as one filled outline (bore not split)


def pinion_section_pieces(P, names, row, rec):
    """1.5 (d) P6b (Topologist P6i-top R-SP, R-HUB; Designer P6i-des 1.1, 1.2): section pieces (u, z_S) of a pinion row from
    its spec vertices, about the pinion axis on the side of its place footprint. The D bore (vertices.bore_h, half of
    pinion.stub_shaft_d) splits the toothed outline into an upper and a lower piece, each convex: toe (r_toe_tip, +-bore_h)
    to (r_toe_tip, +-h_toe), heel tip (r_heel_tip, +-h_heel), back face (r_back, +-h_heel), (r_back, +-bore_h); the hub
    (vertices.hub_to, vertices.hub_h = pinion.hub_d / 2) adds one rectangle per side, r_back to hub_to, h bore_h to hub_h.
    Premise (R-SP): bushing_flange_d / 2 <= hub_h <= h_heel; a ValueError names a breach. Returns [(name, pts)]."""
    import check_stack as _cs
    v = row["vertices"]
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    pl = rec.get("place") or {}
    uu = pl.get("x") if rec.get("depth_true") is not None else pl.get("y")
    side = 1 if sum(uu or [1.0]) > 0 else -1
    zc = (rec["z_min"] + rec["z_max"]) / 2
    r_toe, h_toe = ev(v["toe_tip"][0]), float(v["toe_tip"][1])
    r_ht, h_heel = ev(v["heel_tip"][0]), float(v["heel_tip"][1])
    r_back = ev(v["back_face"])
    if not v.get("bore_h") or not v.get("hub_h"):
        return [("outline", _pinion_outline(P, names, row, rec))]
    b, hh, r_hub = ev(v["bore_h"]), ev(v["hub_h"]), ev(v["hub_to"])
    fl = ev("pinion.bushing_flange_d / 2")
    if not (fl - TOL_Z <= hh <= h_heel + TOL_Z):
        raise ValueError(f"{row['id']}: hub half-height {hh:.3f} outside [bushing flange {fl:.3f}, heel {h_heel:.3f}] (R-SP premise)")
    if not PINION_SPLIT:
        rz = [(r_toe, -h_toe), (r_ht, -h_heel), (r_back, -h_heel), (r_back, -hh), (r_hub, -hh), (r_hub, hh), (r_back, hh),
              (r_back, h_heel), (r_ht, h_heel), (r_toe, h_toe)]
        return [("outline", [(side * r, zc + h) for r, h in rz])]
    out = []
    for sg, nm in ((1, "upper"), (-1, "lower")):
        tooth = [(r_toe, b), (r_toe, h_toe), (r_ht, h_heel), (r_back, h_heel), (r_back, b)]
        hub = [(r_back, b), (r_back, hh), (r_hub, hh), (r_hub, b)]
        for k, pts in (("tooth", tooth), ("hub", hub)):
            q = [(side * r, zc + sg * h) for r, h in pts]
            out.append((f"{k}_{nm}", q if side * sg > 0 else q[::-1]))
    return out


def section_piece_admission(ctx, pose, row, a):
    """1.5 (c) fix pass, K5 admissions in a side or section view (Topologist TP1.5c-9 (c), (d), (e); Software Engineer FIX 2).
    None when no admission applies; "" when admitted; else the reason. Each premise is the equality itself:
    (c) a row with a groove type (section_poly, section_arc): every drawn polygon equals a groove_section_polys piece within
        TOL_Z (poly_match), the piece type's premise read there (TP1.5c-4);
    (d) a gear row's rectangle listed in its `section` field (ledge, rim: true-cut body pieces under the tooth rim) equals
        that rectangle, mirrored about u = 0, within TOL_Z;
    (e) a gear row with spec `vertices` (pinion: tooth trapezoid with its blank back face) drawn as one outline equal to
        the vertices outline within TOL_Z."""
    if ctx.view not in SIDE_VIEWS:
        return None
    import check_stack as _cs
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    polys = [Q for Q in artist_polys(a) if len(Q) >= 3]
    if not polys:
        return None
    if any(row.get(k) for k in GROOVE_TYPES):
        try:
            gp = [pts for _s, pts in groove_section_polys(ctx.P, names, row)]
        except ValueError as e:
            return f"groove piece: {e}"
        if all(any(poly_match(Q, g) for g in gp) for Q in polys):
            return ""
        return "groove piece differs from groove_section_polys (TP1.5c-9 c)"
    if row.get("kind") != "gear":
        return None
    got = classify(a)
    sec = row.get("section")
    if got == "rectangle" and sec and isinstance(sec[0], list):
        ev = lambda e: float(_cs.eval_expr(str(e), ctx.P, names))  # noqa: E731
        rects = []
        for pc in sec:
            r0, r1 = ev(pc[0]), ev(pc[1])
            z0, z1 = _cs.to_shop_floor(ev(pc[2]), ctx.P), _cs.to_shop_floor(ev(pc[3]), ctx.P)
            for sd in (1, -1):
                rects.append([(sd * r0, z0), (sd * r1, z0), (sd * r1, z1), (sd * r0, z1)])
        if all(any(poly_match(Q, R) for R in rects) for Q in polys):
            return ""
        return "gear rectangle is no piece of the row's section field (TP1.5c-9 d)"
    if row.get("vertices") and got in ("polygon", "rectangle", "trapezoid"):   # 1.5 (d) P6b: hub rectangle, bored tooth piece
        rec = _feat(ctx, pose, row["id"])
        if not rec or rec.get("z_min") is None:
            return None
        try:   # 1.5 (d) P6b (R-SP): the bored, hubbed pieces; the outline when the spec carries no bore
            want = [q for _n, q in pinion_section_pieces(ctx.P, names, row, rec)]
        except ValueError as e:
            return f"pinion pieces: {e}"
        if all(any(poly_match(Q, w) for w in want) for Q in polys):
            return ""
        return "pinion outline differs from its spec vertices (TP1.5c-9 e)"
    return None


HUB_LINT_OFF = False   # True drops the cross-view hub lint
HUB_LINT_TRACE = None   # a list: the measured hub halves per row and Axes are appended (RHUB-Z reports them)
HUB_INSET_W_B = False   # RHUB-B plants True: s6_ring_gear draws the inset hub at the pre-P6b w / 2


def hub_view_issues(ctx):
    """1.5 (d) P6c (Topologist P6i-top R-HUB, cross-view lint): one key for the pinion hub in every view. For each gear row
    with vertices.hub_h, in every Axes of the figure that draws it: in plan, the piece lying wholly outboard of the heel
    (radial distance along its own centroid direction >= vertices.back_face) has half-width vertices.hub_h; in a section
    Axes, the pieces wholly outboard of the back face (|u| >= back_face) reach vertices.hub_h above and below the row's
    mid-height. Each within TOL_Z. A view that draws no hub piece is not judged (S1 and S3 hub held, Designer P6j-des 1.6)."""
    if HUB_LINT_OFF:
        return []
    import check_stack as _cs
    top = ctx.parent if getattr(ctx, "parent", None) is not None else ctx
    rows = [r for r in (top.spec or {}).get("features", []) if r.get("kind") == "gear" and (r.get("vertices") or {}).get("hub_h")]
    out = []
    for pose, fig in (top.figs or {}).items():
        names = ((top.stack or {}).get("poses", {}).get(pose) or {}).get("vars_z_A", {})
        for r in rows:
            v = r["vertices"]
            try:
                hh = float(_cs.eval_expr(str(v["hub_h"]), top.P, names))
                rb = float(_cs.eval_expr(str(v["back_face"]), top.P, names))
            except Exception as e:   # noqa: BLE001
                out.append(f"{r['id']}: hub lint cannot evaluate vertices ({e})")
                continue
            got = {}
            for ax in real_figure(fig).axes:
                polys = [q for a in tagged(ax).get(r["id"], []) if isinstance(a, Patch) for q in artist_polys(a) if len(q) >= 3]
                if not polys:
                    continue
                aid = getattr(ax, "sketch_axes", None) or "main"
                if getattr(ax, "sketch_view", None) == "plan_xy" or aid.startswith("inset_plan") or ctx.view == "plan_xy" and len(real_figure(fig).axes) == 1:
                    vals = []
                    for q in polys:
                        cx, cy = sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)
                        L = math.hypot(cx, cy)
                        if L < 1e-9:
                            continue
                        ux, uy = cx / L, cy / L
                        rad = [p[0] * ux + p[1] * uy for p in q]
                        if min(rad) >= rb - TOL_Z:
                            vals.append(max(abs(-p[0] * uy + p[1] * ux) for p in q))
                    if vals:
                        got[aid] = max(vals)
                else:
                    zs = [p[1] for q in polys for p in q]
                    zc = (min(zs) + max(zs)) / 2
                    hub = [q for q in polys if min(abs(p[0]) for p in q) >= rb - TOL_Z]
                    if hub:
                        got[aid] = max(abs(p[1] - zc) for q in hub for p in q)
            if HUB_LINT_TRACE is not None:
                HUB_LINT_TRACE.append((pose, r["id"], dict(got)))
            for aid, m in sorted(got.items()):
                if abs(m - hh) > TOL_Z:
                    out.append(f"{pose}/{r['id']}: hub half {m:.3f} in Axes {aid} against vertices.hub_h {hh:.3f} "
                               f"({', '.join(f'{k} {x:.3f}' for k, x in sorted(got.items()))}; R-HUB one key in every view)")
    return out


def k5(ctx):
    """1.2 (c) plan rules (TP-13): in plan_xy a row with axis X or Y is a radial-axis part (the spec's X means radial,
    as in S1). Premise: its place footprint is radial (spec lint). Its four-vertex pieces have a tangential edge pair at
    the placed azimuth (radial axis, RADIAL_TOL_DEG). A gear row's rectangle piece is admitted as its hub when it starts
    on the heel edge of the row's trapezoid piece and is no wider than the heel."""
    issues, n = [], 0
    if ctx.view in SECTION_VIEWS and ctx.stack and not str(ctx.stack.get("frame_view") or "").startswith(REFLECTED_FRAME):
        # 1.5 (c) P5f2 (Topologist re-check N1): axis_parallel reads the reflected record (theta' = 90 - theta); a section
        # context whose stack is not reflected (k5 called unsplit) would test the wrong normal
        return result("K5", False, "section record not reflected (run K5 per Axes: per_axes)", n_issues=1, cause="content")
    rows_list = ctx.spec.get("features", [])
    rows = {r["id"]: r for r in rows_list}
    plan = ctx.view == "plan_xy"
    for r in rows_list:
        if r.get("kind") in ROUND_KINDS and r.get("axis") not in ("X", "Y", "Z"):
            issues.append(f"{r['id']}: spec error, {r.get('kind')} row needs axis X, Y or Z (has {r.get('axis')!r})")
        if plan and r.get("kind") in ROUND_KINDS and r.get("axis") in ("X", "Y"):
            fp = (r.get("place") or {}).get("footprint")
            if fp != "radial":
                issues.append(f"{r['id']}: spec error, radial-axis {r.get('kind')} row in plan_xy needs a radial place footprint (TP-13; has {fp!r})")
    if getattr(ctx, "axes_role", "main") == "main":   # 1.5 (d) P6c (R-HUB cross-view lint), once per figure
        issues += hub_view_issues(ctx)
    normal = VIEW_NORMAL.get(ctx.view)
    sub_seen = {}
    for pose, fig in ctx.figs.items():
        drawn = tagged(fig.axes[0])
        for a in artists(fig.axes[0]):
            gid = a.get_gid()
            if not gid:
                issues.append(f"{pose}: untagged {type(a).__name__}")
                continue
            row = rows.get(gid)
            if row is None and ":" in gid and (not gid.endswith(SUB_SUFFIXES) or (gid.endswith(TICKS_SUFFIX) and ctx.view in SIDE_VIEWS)):   # 1.5 (d) P6b: section ticks (R-TK)
                # 1.3 P4: mark admission <row>:line (Topologist P0T section 4, M1 to M5) and declared sub-artists
                # (<row>:balls, <row>:lever; spec field sub_artists)
                n += 1
                if gid in sub_seen.setdefault(pose, set()):
                    continue
                sub_seen[pose].add(gid)
                for t in sub_artist_issues(ctx, fig.axes[0], pose, rows, gid, drawn.get(gid, [])):
                    issues.append(f"{pose}/{gid}: {t}")
                continue
            if row is None:
                if gid.endswith(TICKS_SUFFIX):
                    n += 1
                    t = ticks_admission_issue(rows.get(gid[:-len(TICKS_SUFFIX)]), a, plan, drawn.get(gid, []))
                    if t:
                        issues.append(f"{pose}/{gid}: {t}")
                elif gid.endswith(OUTLINE_SUFFIX):
                    n += 1
                    t = outline_admission_issue(rows.get(gid[:-len(OUTLINE_SUFFIX)]), a, plan, drawn.get(gid, []))
                    if t:
                        issues.append(f"{pose}/{gid}: {t}")
                continue
            n += 1
            za = zero_area_issue(row, a, rows)
            if za:
                issues.append(f"{pose}/{gid}: {za}")
                continue
            if ctx.view in SIDE_VIEWS and st_admitted(ctx, pose, row, a):   # 1.4 P4 (O7): true-section piece
                continue
            adm = section_piece_admission(ctx, pose, row, a)   # 1.5 (c) fix pass (TP1.5c-9 c, d, e)
            if adm is not None:
                if adm:
                    issues.append(f"{pose}/{gid}: {adm}")
                continue
            if ctx.view in SECTION_VIEWS:   # 1.3 P4 (O4): a radial axis X at its placed theta, against the section normal
                want = expected_projection_par(row.get("kind"), row.get("axis"), axis_parallel(row, _feat(ctx, pose, gid), ctx.view, normal))
            else:
                want = expected_projection(row.get("kind"), row.get("axis"), normal)
            got = classify(a)
            spec_proj = row.get("projection")
            pl = _feat(ctx, pose, gid).get("place") if plan else None
            radial = plan and row.get("axis") in ("X", "Y") and pl is not None and pl.get("footprint") == "radial"
            if radial and got in ("rectangle", "trapezoid"):
                pts = artist_polys(a)[0]
                if len(_tangential_edges(pts, pl["theta"])) < 2:
                    issues.append(f"{pose}/{gid}: {got} not radial: no edge pair across the radial direction at theta {pl['theta']:g} (TP-13)")
                    continue
            if radial and got == "rectangle" and want == "trapezoid":
                traps = [artist_polys(t)[0] for t in drawn.get(gid, []) if classify(t) == "trapezoid"]
                if traps:
                    th = pl["theta"]
                    ru, tu = zip(*to_ut(artist_polys(a)[0], th))
                    heel = max(max(u for u, _ in to_ut(tp, th)) for tp in traps)
                    heel_w = max(max(abs(t) for u, t in to_ut(tp, th) if abs(u - heel) <= TOL_Z) for tp in traps)
                    if abs(min(ru) - heel) <= TOL_Z and max(abs(t) for t in tu) <= heel_w + TOL_Z:
                        continue
                    issues.append(f"{pose}/{gid}: hub rectangle u [{min(ru):.2f}, {max(ru):.2f}], half-width {max(abs(t) for t in tu):.2f} "
                                  f"not on the heel of the toothed piece (u {heel:.2f}, half-width {heel_w:.2f})")
                    continue
            mate = row.get("bore_cone")
            if mate and got == "trapezoid" and want == "rectangle":
                # TP1.1-3: a section row whose bore follows a mating cone (holder over the collet) draws that zone as a
                # four-vertex piece; it is admitted only inside the mate's drawn z extent
                ez, mz = extent_z(artist_polys(a)), extent_z(pieces(fig.axes[0], mate))
                if mz is None or ez[0] < mz[0] - TOL_Z or ez[1] > mz[1] + TOL_Z:
                    issues.append(f"{pose}/{gid}: bore_cone trapezoid z [{ez[0]:.2f}, {ez[1]:.2f}] outside mate {mate} z "
                                  + (f"[{mz[0]:.2f}, {mz[1]:.2f}]" if mz else "(not drawn)"))
                continue
            if plan and _slotted(row):   # 1.5 (d) P6b (R-PK): each drawn piece is one annulus_slots plan piece
                pcs_ = _feat(ctx, pose, gid).get("plan_pieces") or []
                if not any(poly_match(artist_polys(a)[0], list(q)) for q in pcs_):
                    issues.append(f"{pose}/{gid}: drawn piece is no annulus_slots plan piece (R-PK)")
                continue
            if want:
                if got != want:
                    issues.append(f"{pose}/{gid}: {row.get('kind')} axis {row.get('axis')} in {ctx.view} drawn as {got}, needs {want}")
                if spec_proj and spec_proj != want:
                    issues.append(f"{pose}/{gid}: spec projection {spec_proj} disagrees with {want}")
            elif spec_proj:
                if got != spec_proj:
                    issues.append(f"{pose}/{gid}: {row.get('kind')} drawn as {got}, spec projection {spec_proj}")
            elif got == "circle" and normal in ("Y", "X") and row.get("kind") not in ("sphere",):
                issues.append(f"{pose}/{gid}: circle in side view for kind {row.get('kind')}")
    return result("K5", not issues, _summ(issues) if issues else f"{n} tagged artist(s) projected per kind, axis and spec projection (view normal {normal})",
                  measured=len(issues), threshold=0, n_issues=len(issues))


# ======================================================================== K6 stack

def import_violations(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    bad = []
    std = set(sys.stdlib_module_names)
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = ["." * node.level + (node.module or "")]
        for nm in names:
            top = nm.split(".")[0]
            if nm.startswith(".") or (top not in std and top != "sketch_loader"):
                bad.append(f"{Path(path).name}:{node.lineno} imports {nm}")
    return bad


_STACK_MODS = {}


def load_stack_module(path):
    path = Path(path).resolve()
    key = (str(path), path.stat().st_mtime_ns)
    if key not in _STACK_MODS:
        spec = importlib.util.spec_from_file_location(f"_check_stack_{len(_STACK_MODS)}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _STACK_MODS[key] = mod
    return _STACK_MODS[key]


def stack_anchor_issues(mod, P, hand=None):
    """LF-2: frame signs and the collar stack against independent numbers. Sign anchors: datum A sits
    jig.datum_a_above_floor above the shop floor; the receiver floor sits icd.floor_above_datum_a above datum A.
    Collar top from the test_P18 formula equals params stop.collar_top_z within 0.01. hand: manifest numbers in z_S."""
    bad = []
    a, r = P.get("jig.datum_a_above_floor"), P.get("icd.floor_above_datum_a")
    v = mod.to_shop_floor(0, P)
    if abs(v - a) > 1e-9:
        bad.append(f"to_shop_floor(0) = {v:.2f}, want +{a}")
    v = mod.from_shop_floor(0, P)
    if abs(v + a) > 1e-9:
        bad.append(f"from_shop_floor(0) = {v:.2f}, want -{a}")
    v = mod.receiver_to_datum_a(0, P)
    if abs(v - r) > 1e-9:
        bad.append(f"receiver_to_datum_a(0) = {v:.2f}, want +{r}")
    ct, want = mod.collar_top_z_A(P), P.get("stop.collar_top_z")
    if abs(ct - want) > TOL_ANCHOR:
        bad.append(f"collar_top_z_A {ct:.3f} vs params stop.collar_top_z {want}")
    if hand:
        got = {"floor_z_S": mod.to_shop_floor(mod.from_shop_floor(0, P), P),
               "datum_a_z_S": mod.to_shop_floor(0, P),
               "receiver_floor_z_S": mod.to_shop_floor(mod.receiver_to_datum_a(0, P), P),
               "collar_top_z_S": mod.to_shop_floor(mod.collar_top_z_A(P), P)}
        for k, w in hand.items():
            if abs(got[k] - w) > TOL_ANCHOR:
                bad.append(f"{k} {got[k]:.2f}, hand {w}")
    return bad


PLANE_FIELDS = ("load_plane", "entry_plane")


def _plane_owner(field, lp, feat, sketch):
    """Name of another spec beside this file (s*_spec.yaml) that has row feat and carries field equal to lp after
    whitespace normalisation, else None."""
    norm = lambda d: {k: " ".join(str(v).split()) for k, v in (d or {}).items()}  # noqa: E731
    for p in sorted(HERE.glob("s*_spec.yaml")):
        name = p.stem.replace("_spec", "")
        if name == sketch:
            continue
        other = load_spec(p)
        if any(r["id"] == feat for r in other.get("features", [])) and norm(other.get(field)) == norm(lp):
            return name
    return None


def plane_agreement_issues(ctx):
    """LF-16: a spec plane field names one plane twice, as a stack term (read by the park rule) and as a feature edge
    plus offset (read by S1-3). Both must resolve to the same z_A within TOL_Z. Reads the spec rows' stack z, not the
    drawing, so it holds on the stub. Only fields the spec states are linted."""
    issues = []
    if not ctx.stack or not ctx.spec:
        return issues
    import check_stack as cs  # stdlib + sketch_loader only; no cycle
    glob = ctx.stack.get("global_z_A", {})
    # LF1.1-1: stack_ties are the same agreement for a feature edge that the params stack reaches by a chain of terms
    # (holder z_max + nut plate + collar.top_above_plate = collar_top, test_P18). Each entry: {id, term, feature, edge, offset}.
    fields = [(f, ctx.spec.get(f)) for f in PLANE_FIELDS]
    fields += [(f"stack_tie {t.get('id', i)}", t) for i, t in enumerate(ctx.spec.get("stack_ties") or [])]
    row_ids = {r["id"] for r in ctx.spec.get("features", [])}
    for field, lp in fields:
        if not lp:
            continue
        term, feat, edge = lp.get("term"), lp.get("feature"), lp.get("edge", "z_max")
        if term not in glob:
            issues.append(f"LF-16 {field}: term {term!r} is not a stack name")
            continue
        if feat not in row_ids and field in PLANE_FIELDS:
            # 1.2 (c): the field names a feature that is a row of another sketch (S2 carries the S1 park-rule planes for
            # check_stack; core_seat and collar are S1 rows). The agreement is linted where the row is drawn; premise:
            # a spec with that row carries the same field, equal after whitespace normalisation (K6-B9).
            owner = _plane_owner(field, lp, feat, ctx.spec.get("sketch"))
            if owner is None:
                issues.append(f"LF-16 {field}: feature {feat!r} is not a row of this spec and no other spec with that row carries an equal {field}")
            continue
        rec = next(((p, pr["features"][feat]) for p, pr in ctx.stack["poses"].items()
                    if feat in pr["features"] and "z_min" in pr["features"][feat]), None)
        if rec is None:
            issues.append(f"LF-16 {field}: feature {feat!r} has no z_rule in any pose")
            continue
        pose, f = rec
        shift = ctx.stack["poses"][pose]["tip_z_S"] - ctx.stack["poses"][pose]["tip_z_A"]
        fz = (f["z_max"] if edge == "z_max" else f["z_min"]) - shift + cs.eval_expr(lp.get("offset", 0), ctx.P, {})
        d = abs(glob[term] - fz)
        if d > TOL_Z:
            issues.append(f"LF-16 {field}: term {term} {glob[term]:.2f} z_A vs {feat}.{edge} + offset {fz:.2f} z_A, {d:.2f} apart")
    return issues


ARROW_VIEW_OFF = False   # ARROWV-B form by deletion: True drops the arrow-in-view premise


def k6(ctx):
    issues, worst, n, absent = [], 0.0, 0, 0
    issues += plane_agreement_issues(ctx)
    if ctx.check_stack_path:
        imp = [f"import guard: {b}" for b in import_violations(ctx.check_stack_path)]
        issues += imp
        if not imp and ctx.P is not None:
            bad = stack_anchor_issues(load_stack_module(ctx.check_stack_path), ctx.P, ctx.anchors)
            if bad:
                issues.append("stack anchors: " + "; ".join(bad))
    if ctx.view == "plan_xy":
        return _k6_plan(ctx, issues)
    body_out = {r["id"] for r in ctx.spec.get("features", []) if r.get("body_out")}   # 1.5 (c) P5f2 (Designer N1)
    for pose, fig in ctx.figs.items():
        feats = ctx.stack["poses"][pose]["features"]
        drawn = tagged(fig.axes[0])
        for fid in list(feats):   # 1.5 (d) P6b (R-RB): a row with no body piece is measured on <row>:balls
            if fid not in drawn and drawn.get(fid + ":" + BODY_SUB):
                drawn[fid] = drawn[fid + ":" + BODY_SUB]
        for fid, rec in feats.items():
            if "z_min" not in rec or fid in body_out:
                continue
            n += 1
            if fid not in drawn:
                issues.append(f"{pose}/{fid}: z_rule [{rec['z_min']:.2f}, {rec['z_max']:.2f}] z_S, nothing drawn")
                absent += 1
                continue
            if any(isinstance(a, FancyArrowPatch) for a in drawn[fid]):   # 1.3 P4: an arrow spans tail to head
                ez = extent_z([list(e) for e in (arrow_ends(a) for a in drawn[fid]) if e])
                if not ARROW_VIEW_OFF:   # 1.5 (d) P6c (Designer P6j-des 1.2 premise): the whole arrow inside its Axes view
                    (vx0, vx1), (vy0, vy1) = sorted(fig.axes[0].get_xlim()), sorted(fig.axes[0].get_ylim())
                    for e in (arrow_ends(a) for a in drawn[fid] if isinstance(a, FancyArrowPatch)):
                        for q in (e or ()):
                            if not (vx0 - TOL_Z <= q[0] <= vx1 + TOL_Z and vy0 - TOL_Z <= q[1] <= vy1 + TOL_Z):
                                issues.append(f"{pose}/{fid}: arrow end ({q[0]:.2f}, {q[1]:.2f}) outside the Axes view "
                                              f"u [{vx0:.2f}, {vx1:.2f}], z [{vy0:.2f}, {vy1:.2f}] (arrow cropped)")
            else:
                ez = extent_z([p for a in drawn[fid] for p in artist_polys(a)])
            d = max(abs(ez[0] - rec["z_min"]), abs(ez[1] - rec["z_max"]))
            worst = max(worst, d)
            if d > TOL_Z:
                issues.append(f"{pose}/{fid}: drawn z [{ez[0]:.2f}, {ez[1]:.2f}] vs stack [{rec['z_min']:.2f}, {rec['z_max']:.2f}] z_S, off {d:.2f}")
    return result("K6", not issues, _summ(issues) if issues else f"{n} z_rule(s) match drawn extents within {TOL_Z} mm; check_stack imports and anchors clean",
                  measured=round(worst, 4), threshold=TOL_Z, n_issues=len(issues), cause=_cause(absent, len(issues)))


def _slotted(row):
    """1.5 (d) P6b (R-PK): the row's plan silhouette is an annulus_slots plan_poly."""
    return any(isinstance(pc, dict) and "annulus_slots" in pc for pc in row.get("plan_poly") or [])


def plan_centre(ctx, row, pose):
    """K6 plan basis (1.2 (c)): ('ut', r_c, theta) for a placed row (centre compared in the radial frame: the drawn u
    mid-extent equals r_c and the t mid-extent is 0, which holds for rectangles, trapezoids symmetric about their axis,
    circles and footprints turned about their centre); ('xy', cx, cy) for a plan_poly row (mid-extent of its pieces), a
    sector (mid-extent of the wedge) or an axis-Z section or depth-band row (the drill axis); None (no plan basis)."""
    rec = _feat(ctx, pose, row["id"])
    pl = rec.get("place")
    if pl and not (ctx.view == "plan_xy" and _slotted(row) and rec.get("plan_pieces")):   # R-PK: the pieces' mid-extent
        return ("ut", pl["r_c"], pl["theta"])
    if rec.get("plan_pieces"):
        b = bbox(rec["plan_pieces"])
        return ("xy", (b[0] + b[1]) / 2, (b[2] + b[3]) / 2)
    if rec.get("sector"):
        s = rec["sector"]
        return ("xy", (s["x"][0] + s["x"][1]) / 2, (s["y"][0] + s["y"][1]) / 2)
    dep = rec.get("depth")
    if row.get("section") or (dep and row.get("kind") in ROUND_KINDS and row.get("axis") == "Z" and abs(dep[0] + dep[1]) < 1e-9):
        return ("xy", 0.0, 0.0)
    return None


def _k6_plan(ctx, issues):
    """K6 in plan_xy (1.2 (c)): z bands are not drawn in plan, so K6 asserts the z stack only through its spec lints
    (plane agreement, stack ties, check_stack anchors and import guard, above) and asserts placement in x and y: every
    row with a plan basis (plan_centre) is drawn with its centre on the spec centre within TOL_Z. Extent containment is
    K8 (plan outline containment)."""
    worst, n, absent = 0.0, 0, 0
    rows_list = ctx.spec.get("features", [])
    for pose, fig in ctx.figs.items():
        ax = fig.axes[0]
        for row in rows_list:
            if not applies(row, pose):
                continue
            basis = plan_centre(ctx, row, pose)
            if basis is None:
                continue
            n += 1
            me = geom_pieces(ax, row)
            if not me:
                issues.append(f"{pose}/{row['id']}: plan centre from the spec, nothing drawn")
                absent += 1
                continue
            if basis[0] == "ut":
                b = bbox([to_ut(p, basis[2]) for p in me])
                du, dt = (b[0] + b[1]) / 2 - basis[1], (b[2] + b[3]) / 2
                d = math.hypot(du, dt)
                txt = f"drawn centre u {(b[0] + b[1]) / 2:.2f}, t {dt:.2f} vs r_c {basis[1]:.2f}, t 0 at theta {basis[2]:g}"
            else:
                b = bbox(me)
                cx, cy = (b[0] + b[1]) / 2, (b[2] + b[3]) / 2
                d = math.hypot(cx - basis[1], cy - basis[2])
                txt = f"drawn centre ({cx:.2f}, {cy:.2f}) vs spec ({basis[1]:.2f}, {basis[2]:.2f})"
            worst = max(worst, d)
            if d > TOL_Z:
                issues.append(f"{pose}/{row['id']}: {txt}, off {d:.2f}")
    return result("K6", not issues, _summ(issues) if issues else f"{n} plan centre(s) on the spec within {TOL_Z} mm (z not drawn in plan); check_stack imports and anchors clean",
                  measured=round(worst, 4), threshold=TOL_Z, n_issues=len(issues), cause=_cause(absent, len(issues)))


# ======================================================================== K7 overlap between neighbours

def _feat(ctx, pose, fid):
    return ((ctx.stack or {}).get("poses", {}).get(pose, {}).get("features", {}).get(fid, {}) or {})


def _depth(ctx, pose, fid):
    return _feat(ctx, pose, fid).get("depth")


def _sep_band(ctx, pose, fid):
    """Band along the view direction: depth in side views, z band in plan (z_S; a relative gap is frame-free)."""
    f = _feat(ctx, pose, fid)
    if ctx.view in SIDE_VIEWS:
        return f.get("depth")
    if ctx.view == "plan_xy" and "z_min" in f:
        return [f["z_min"], f["z_max"]]
    return None


def _depth_separated(da, db):
    g = band_gap(da, db)
    return g is not None and g > 0


def _measurable(row):
    return not row.get("reference") and row.get("kind") not in NO_AREA_KINDS


K7_TEST_FIELDS = ["pose", "pair", "class", "state", "z_gap", "distance", "overlap", "basis"]


def _r3(v):
    return None if v is None else round(float(v), 3)


def _side_measure(st, lb, fp="plan footprint (spec placement, exact)"):
    """(distance, overlap, basis) of a side-view K7 judgement from its state and lower bound (assess_pair). r3 (Loftsman
    re-check r2 NOTE R2-2): a depth-separated entry carries no distance (null; the basis says depth band), and a plan
    footprint basis names a circumscribed 128-gon (fp from _fp_basis)."""
    if lb is None:
        return None, None, "declared N" if st == "N" else "none"
    d, a = (float(lb), 0.0) if lb >= 0 else (0.0, float(-lb))
    if st == "depth-separated":
        return None, None, "depth band"
    if st in ("plan-separated", "plan-contact"):
        return d, a, fp
    return d, a, "XZ projection (exact)"


def _fp_basis(ctx, pose, a, b):
    """Basis of a side-view plan-footprint distance: circumscribed 128-gon when either row's footprint is round or a
    depth-band disk (plan_footprint), else the exact spec placement (radial corners, one plan_poly piece)."""
    for fid in (a, b):
        rec = _feat(ctx, pose, fid)
        pl = rec.get("place")
        if (pl and pl.get("footprint") != "radial") or (not pl and not rec.get("plan_pieces")):
            return "plan footprint (circumscribed 128-gon)"
        if not pl and len(rec.get("plan_pieces") or []) > 1:
            return "plan footprint (hull of plan_poly pieces)"
    return "plan footprint (spec placement, exact)"


def _plan_basis(OA, OB, need, st):
    """Basis of a plan K7 distance (Loftsman 1.2 (e) LF1.2-1): z band, box bound, circumscribed outline, depth disk, exact."""
    if st in ("z-separated", "z-touch"):
        return "z band"
    kinds = []
    for O in (OA, OB):
        if O[0] == "annulus" and not O[2] and O[1][0] == 0.0:
            kinds.append("depth disk")
        elif not O[2]:
            kinds.append("circumscribed outline")
    if kinds:
        return " + ".join(sorted(set(kinds)))
    if OA[0] == "polys" and OB[0] == "polys" and _bbox_gap(OA[1], OB[1]) > need + 1:
        return "box bound"
    return "exact"


def k7_record_issues(res):
    """Record lint (Loftsman 1.2 (e) LF1.2-1): a K7 result carries `tests`, one entry per state, each a list in the order
    of `test_fields` with a pose, a pair "a|b", a class, a state equal to the state list entry, and a basis."""
    out = []
    tests, states = res.get("tests"), res.get("states") or []
    if res.get("test_fields") != K7_TEST_FIELDS:
        out.append(f"K7 record: test_fields {res.get('test_fields')!r}, want {K7_TEST_FIELDS}")
    if tests is None:
        return out + ["K7 record: no per-test entries (tests)"]
    if len(tests) != len(states):
        out.append(f"K7 record: {len(tests)} test entries for {len(states)} states")
    for i, t in enumerate(tests):
        if not isinstance(t, (list, tuple)) or len(t) != len(K7_TEST_FIELDS):
            out.append(f"K7 record: entry {i} is not a {len(K7_TEST_FIELDS)}-field list")
            continue
        e = dict(zip(K7_TEST_FIELDS, t))
        miss = [k for k in ("pose", "pair", "class", "state", "basis") if not e[k]]
        if miss or "|" not in str(e["pair"]):
            out.append(f"K7 record: entry {i} lacks {miss or ['pair a|b']}")
        elif i < len(states) and e["state"] != states[i]:
            out.append(f"K7 record: entry {i} state {e['state']!r} differs from states[{i}] {states[i]!r}")
    return out


def c_pair_axes_issues(spec):
    """1.5 (d) P6b (Topologist P6i-top R-HN rule 3, the K7 converse on a multi-Axes figure): a declared C pair is judged in
    every Axes where both rows are declared (row axes; a neighbour `axes` list narrows it); at least one such Axes must
    exist. A C pair between two rows that share no Axes is an issue (it is judged nowhere)."""
    if len(declared_axes(spec)) < 2:
        return []
    main_id = main_axes_id(spec.get("view"))
    rows = {r["id"]: r for r in spec.get("features", [])}
    out = []
    for a, r in rows.items():
        for nb in r.get("neighbours") or []:
            b = nb["id"]
            if nb.get("class") != "C" or b not in rows:
                continue
            shared = set(row_axes(r, main_id)) & set(row_axes(rows[b], main_id))
            if nb.get("axes"):
                shared &= set(nb["axes"])
            if not shared:
                if nb.get("sym_of") and not SYMOF_OFF:   # 1.5 (d) P6c (Topologist P6j-top item 1): certified by symmetry
                    out += sym_of_issues(spec, rows, a, b, nb, main_id)
                    continue
                out.append(f"{a}|{b} C: the two rows share no Axes; the contact is judged nowhere (R-HN converse)")
    return out


SYMOF_OFF = False   # SYMOF-B1 form by deletion: True drops the sym_of admission (a sym_of pair reads as sharing no Axes)
_THETA_IDX = re.compile(r"^\s*'?([A-Za-z_][\w.]*)\[(\d+)\]'?\s*$")


def sym_of_issues(spec, rows, a, b, nb, main_id):
    """1.5 (d) P6c (Topologist P6j-top item 1, amends R-HN rule 3): a C pair a|b whose rows share no Axes passes the
    converse when the entry names sym_of: ref and (s1) a and ref are equal in z_rule and in place but theta, and each theta
    names its own index of one key list; (s2) b is a body of revolution on the pattern axis (axis Z, place r_in 0, theta
    0, footprint round); (s3) ref|b is declared C of the same kind, and ref and b share an Axes (K7 judges it there).
    Premise: the distance from a part at (R, theta) to a body of revolution about the same axis depends on R only."""
    ref = nb["sym_of"]
    out = []
    ra, rr, rb = rows.get(a) or {}, rows.get(ref), rows.get(b) or {}
    tag = f"{a}|{b} C sym_of {ref}"
    if rr is None:
        return [f"{tag}: (s1) {ref} is not a row"]
    if (ra.get("z_rule") or {}) != (rr.get("z_rule") or {}):
        out.append(f"{tag}: (s1) z_rule differs from {ref}")
    pa, pr = dict(ra.get("place") or {}), dict(rr.get("place") or {})
    ta, tr = pa.pop("theta", None), pr.pop("theta", None)
    if pa != pr:
        out.append(f"{tag}: (s1) place differs from {ref} beyond theta")
    ma, mr = _THETA_IDX.match(str(ta)), _THETA_IDX.match(str(tr))
    if not (ma and mr and ma.group(1) == mr.group(1) and ma.group(2) != mr.group(2)):
        out.append(f"{tag}: (s1) theta {ta!r} and {tr!r} are not two indices of one key list")
    pb = rb.get("place") or {}
    if not (rb.get("axis") == "Z" and str(pb.get("r_in")) == "0" and str(pb.get("theta")) == "0" and pb.get("footprint") == "round"):
        out.append(f"{tag}: (s2) {b} is not a body of revolution on the pattern axis (axis Z, place r_in 0, theta 0, round)")
    ent = [n for n in (rr.get("neighbours") or []) if n.get("id") == b] + [n for n in (rb.get("neighbours") or []) if n.get("id") == ref]
    if not any(n.get("class") == "C" and n.get("kind") == nb.get("kind") for n in ent):
        out.append(f"{tag}: (s3) {ref}|{b} is not declared C {nb.get('kind')}")
    elif not set(row_axes(rr, main_id)) & set(row_axes(rb, main_id)):
        out.append(f"{tag}: (s3) {ref} and {b} share no Axes (judged nowhere)")
    return out


def k7(ctx):
    rows_list = ctx.spec.get("features", [])
    rows = {r["id"]: r for r in rows_list}
    groove = groove_rows(rows_list)
    side = ctx.view in SIDE_VIEWS
    issues, states, tested, failing, absent = [], [], 0, 0, 0
    tests = []
    if getattr(ctx, "axes_role", None) == "main" and getattr(ctx, "parent", None) is not None:
        issues += class_by_axes_issues(ctx.parent.spec)   # P5f (Topologist FIX 7)
        issues += c_pair_axes_issues(ctx.parent.spec)   # 1.5 (d) P6b (Topologist P6i-top R-HN rule 3)

    def log(pose, a, b, cls, st, gap, lb):
        d, ar, basis = _side_measure(st, lb, _fp_basis(ctx, pose, a, b))
        states.append(st)
        tests.append([pose, f"{a}|{b}", cls, st, _r3(gap), _r3(d), _r3(ar), basis])
    # TP-4 / LF-5: an explicit depth band must contain the placed part's true projection
    linted = set()
    for pose in ctx.figs:
        for fid, rec in ((ctx.stack or {}).get("poses", {}).get(pose, {}).get("features", {}) or {}).items():
            if fid in linted or "depth_spec" not in rec or "depth_true" not in rec:
                continue
            linted.add(fid)
            (lo, hi), (tlo, thi) = rec["depth_spec"], rec["depth_true"]
            if lo > tlo + TOL_C or hi < thi - TOL_C:
                issues.append(f"{fid}: spec depth band [{lo:.2f}, {hi:.2f}] does not contain the placed projection [{tlo:.2f}, {thi:.2f}]")
                failing += 1
    # 1.4 (h) r2 (Topologist FIX TP1.4-3, TP1.1-11 class): the TP-4 lint on every row with section_true in a side or
    # section view. Premise: a revolved row's band along the view normal equals its radial extent, so the depth band holds
    # [-r_max, r_max], r_max the largest |r| over the row's section_true pieces with plane_cuts ignored (the revolve).
    if side:
        st_linted = set()
        for pose in ctx.figs:
            pr_ = (ctx.stack or {}).get("poses", {}).get(pose, {}) or {}
            for row in rows_list:
                fid = row["id"]
                if fid in st_linted or not row.get("section_true") or not applies(row, pose):
                    continue
                rec = (pr_.get("features") or {}).get(fid) or {}
                dep = rec.get("depth_spec") or rec.get("depth")
                if not dep:
                    continue
                st_linted.add(fid)
                prof = {k: v for k, v in row.items() if k != "plane_cuts"}
                rmax = max(abs(p[0]) for _, _, pts in section_true_polys(ctx.P, pr_.get("vars_z_A", {}), prof, z_S=False) for p in pts)
                lo, hi = sorted(dep)
                if lo > -rmax + TOL_C or hi < rmax - TOL_C:
                    issues.append(f"{fid}: spec depth band [{lo:.2f}, {hi:.2f}] does not contain the true section radius "
                                  f"[{-rmax:.2f}, {rmax:.2f}] (section_true, TP1.4-3)")
                    failing += 1
    # TP1.1-3: two coaxial rows drawn in true section intersect in 3D exactly when their half-sections overlap, so a
    # nest between them is no nest; class N is refused between two `section` rows (declare C, G or F)
    for a, row in rows.items():
        for nb in row.get("neighbours") or []:
            b = nb["id"]
            if nb["class"] == "N" and row.get("section") and rows.get(b, {}).get("section"):
                issues.append(f"spec error: {a}|{b} class N between two section rows (declare C, G or F)")
                failing += 1
    if ctx.view == "plan_xy":
        return _k7_plan(ctx, rows_list, rows, issues, failing)
    for pose, fig in ctx.figs.items():
        ax = fig.axes[0]
        # FIX 3 (Loftsman 1.1 (b)): a neighbour with `poses` declares the pair at those poses only; at every other
        # pose the pair falls to the undeclared-F test below.
        declared = set()
        for a, row in rows.items():
            for nb in row.get("neighbours") or []:
                b = nb["id"]
                if nb.get("poses") and pose not in nb["poses"]:
                    continue
                declared.add(frozenset((a, b)))
                if not applies(row, pose) or b not in rows or not applies(rows[b], pose):
                    continue
                tag = f"{pose}/{a}|{b} {nb['class']}"
                if nb.get("axes") and getattr(ctx, "axes_id", None) is not None and ctx.axes_id not in nb["axes"]:
                    log(pose, a, b, nb["class"], "axes:" + ",".join(nb["axes"]), None, None)   # 1.5 (d) P6b (R-HN rule 3): judged in its declared Axes
                    continue
                PA, PB = pieces(ax, a), pieces(ax, b)
                gap = band_gap(_sep_band(ctx, pose, a), _sep_band(ctx, pose, b))
                if nb["class"] == "N":
                    log(pose, a, b, "N", "N", gap, None)
                    continue
                needs_draw = not (gap is not None and gap > 0 and nb["class"] in ("F", "G") and gap >= (nb.get("g_min") or 0) - TOL_C)
                if needs_draw and (not PA or not PB):
                    issues.append(f"{tag}: untestable, {'/'.join(x for x, p in ((a, PA), (b, PB)) if not p)} not drawn")
                    failing += 1
                    absent += 1
                    continue
                ok, st, txt, lb = assess_pair(nb["class"], nb.get("g_min"), PA, PB, gap, (a, b),
                                              plan_gap=plan_gap_fn(ctx, rows, pose, a, b) if side and not cut_pair(ctx, rows, a, b) else None,
                                              plan_contact=plan_contact_fn(ctx, rows, pose, a, b) if side and not cut_pair(ctx, rows, a, b) else None,
                                              groove=groove)
                tested += st not in ("depth-separated",)
                log(pose, a, b, nb["class"], st, gap, lb)
                if not ok:
                    failing += 1
                    issues.append(f"{tag}: {txt}")
        # TP-5: every undeclared pair of drawn parts defaults to F
        if ctx.spec.get("undeclared_pairs", "F") == "F":
            ids = [r["id"] for r in rows_list if _measurable(r) and applies(r, pose)]
            drawn = {i: pieces(ax, i) for i in ids}
            for i in range(len(ids)):
                for j in range(i + 1, len(ids)):
                    a, b = ids[i], ids[j]
                    if frozenset((a, b)) in declared or a == b or not drawn[a] or not drawn[b]:
                        continue
                    gap = band_gap(_sep_band(ctx, pose, a), _sep_band(ctx, pose, b))
                    ok, st, txt, lb = assess_pair("F", 0, drawn[a], drawn[b], gap, (a, b),
                                                  plan_gap=plan_gap_fn(ctx, rows, pose, a, b) if side and not cut_pair(ctx, rows, a, b) else None,
                                                  groove=groove)
                    d, ar, basis = _side_measure(st, lb, _fp_basis(ctx, pose, a, b))
                    states.append(f"undeclared:{st}")
                    tests.append([pose, f"{a}|{b}", "F (undeclared)", f"undeclared:{st}", _r3(gap), _r3(d), _r3(ar), basis])
                    if not ok:
                        failing += 1
                        issues.append(f"{pose}/{a}|{b} undeclared (F): {txt}")
    # swept case: per piece, hull of the piece at the lowest and the highest pose (LF-3)
    poses = list(ctx.figs)
    if len(poses) > 1 and ctx.stack:
        order = sorted(poses, key=lambda p: ctx.stack["poses"][p]["tip_z_S"])
        lo, hi = order[0], order[-1]
        for a, row in rows.items():
            if not row.get("moves"):
                continue
            # Loftsman 1.2 (c) NOTE 1 (1.3 step 0 R5 d): the moving row's neighbours, then every fixed row's entries that
            # name this row (read as the plan branch does), so a declaration written only on the fixed row is swept too;
            # the moving row's own entry comes first, and an N on either list excepts the pair
            nbs = list(row.get("neighbours") or [])
            for b, rb in rows.items():
                if b != a and not rb.get("moves"):
                    nbs += [dict(nb, id=b) for nb in rb.get("neighbours") or [] if nb.get("id") == a]
            unrestricted = {nb["id"] for nb in nbs if not nb.get("poses")}
            rel_n = {nb["id"] for nb in nbs if nb["class"] == "N"}
            seen_pr, seen_un = set(), set()
            for nb in nbs:
                b = nb["id"]
                if b not in rows or rows[b].get("moves") or b in rel_n:
                    continue
                if not nb.get("poses"):
                    if b in seen_un:   # the pair declared on both rows: the moving row's entry governs
                        continue
                    seen_un.add(b)
                if nb.get("poses"):
                    # LF-c1 (Loftsman 1.2 (c)): a pair declared at some poses only is undeclared at every swept
                    # position between them, so it is swept as F (g_min 0); a declaration of the pair without
                    # poses governs instead when there is one
                    if b in unrestricted or b in seen_pr:
                        continue
                    seen_pr.add(b)
                    nb = {"id": b, "class": "F", "g_min": 0}
                elif nb["class"] == "C":
                    continue
                tag = f"swept {lo}..{hi}/{a}|{b} {nb['class']}"
                PL, PH = pieces(ctx.figs[lo].axes[0], a), pieces(ctx.figs[hi].axes[0], a)
                PB = pieces(ctx.figs[lo].axes[0], b)
                if side:
                    gap = band_gap(_depth(ctx, lo, a), _depth(ctx, lo, b))
                else:
                    za = [_sep_band(ctx, p, a) for p in poses]
                    zb = _sep_band(ctx, lo, b)
                    gap = band_gap([min(z[0] for z in za), max(z[1] for z in za)], zb) if all(za) and zb else None
                if not PL or not PH or not PB:
                    if gap is not None and gap > 0 and gap >= (nb.get("g_min") or 0) - TOL_C:
                        states.append("swept:depth-separated")
                        tests.append([f"swept {lo}..{hi}", f"{a}|{b}", nb["class"], "swept:depth-separated", _r3(gap), None, None, "depth band"])
                        continue
                    issues.append(f"{tag}: untestable, not drawn")
                    failing += 1
                    absent += 1
                    continue
                if len(PL) != len(PH):
                    issues.append(f"{tag}: {len(PL)} pieces at {lo}, {len(PH)} at {hi}; swept hull needs matching pieces")
                    failing += 1
                    continue
                hulls = [convex_hull(list(p) + list(q)) for p, q in zip(PL, PH)]
                ok, st, txt, lb = assess_pair(nb["class"], nb.get("g_min"), hulls, PB, gap, (f"{a} swept", b),
                                              plan_gap=plan_gap_fn(ctx, rows, lo, a, b) if side and not cut_pair(ctx, rows, a, b) else None,
                                              groove=groove)
                tested += st not in ("depth-separated",)
                d, ar, basis = _side_measure(st, lb, _fp_basis(ctx, lo, a, b))
                states.append(f"swept:{st}")
                tests.append([f"swept {lo}..{hi}", f"{a}|{b}", nb["class"], f"swept:{st}", _r3(gap), _r3(d), _r3(ar), basis + " (swept hull)"])
                if not ok:
                    failing += 1
                    issues.append(f"{tag}: swept hull {txt}")
    return result("K7", not issues, _summ(issues) if issues else f"{tested} pair test(s) clean; states {sorted(set(states))}",
                  measured=failing, threshold=0, states=states, failing=failing, n_issues=len(issues), cause=_cause(absent, len(issues)),
                  test_fields=list(K7_TEST_FIELDS), tests=tests)


def _outline_diff(A, B):
    if A[0] != B[0]:
        return float("inf")
    if A[0] == "annulus":
        return max(abs(A[1][0] - B[1][0]), abs(A[1][1] - B[1][1]))
    if len(A[1]) != len(B[1]) or any(len(p) != len(q) for p, q in zip(A[1], B[1])):
        return float("inf")
    return max((math.hypot(p[0] - q[0], p[1] - q[1]) for P, Q in zip(A[1], B[1]) for p, q in zip(P, Q)), default=0.0)


def _k7_plan(ctx, rows_list, rows, issues, failing):
    """K7 in plan_xy (1.2 (c), LF-8). Geometry: each row's true XY outline from the spec (plan_outline; a row with no
    plan basis falls back to its drawn pieces). The drawing is held to the outline by K6 plan (centre) and K8 (every
    drawn point inside the outline), so the outline is a containment bound of the drawn part. Pairs are judged per
    stack pose with that pose's z bands (_plan_judge): disjoint z bands are listed z-separated (F; G when the z gap
    reaches g_min); C pairs pass as z-contact or plan-contact on true sections only. Presence: a pair not settled by its
    z bands is tested only when both rows are drawn (else untestable, absent). One plan figure (spec plan_figure): the
    figure serves every stack pose; premise: every row's plan outline is the same at every pose (lint below, 4f).
    Swept case: each moving row's outline against every fixed row (declared F or G without poses; undeclared, or
    declared with poses only, as F, LF-c1; N excepted)
    whose z band meets the sweep band (min to max of the moving row's z over the poses), Loftsman 1.2 (b) section 5."""
    states, tested, absent = [], 0, 0
    tests = []

    def log(pose, a, b, cls, st, gap, OA=None, OB=None, need=TOL_C):
        states.append(st)
        if OA is None or OB is None or st.split(":")[-1] in ("z-separated", "z-touch"):
            tests.append([pose, f"{a}|{b}", cls, st, _r3(gap), None, None,   # r3 NOTE R2-2: no distance on a z-band entry
                          "declared N" if st == "N" else "z band"])
            return
        d, ar = measure(OA, OB, need)
        tests.append([pose, f"{a}|{b}", cls, st, _r3(gap), _r3(d), _r3(ar), _plan_basis(OA, OB, need, st.split(":")[-1])])
    poses = list((ctx.stack or {}).get("poses", {})) or list(ctx.figs)
    one_fig = len(ctx.figs) < len(poses)
    out_cache, m_cache = {}, {}

    def zb(fid, pose):
        f = _feat(ctx, pose, fid)
        return [f["z_min"], f["z_max"]] if "z_min" in f else None

    def drawn(fid, pose):
        fig = plan_fig(ctx, pose)
        return fig is not None and bool(tagged(fig.axes[0]).get(fid))

    def outline(fid, pose):
        spec_o = plan_outline(ctx, rows[fid], pose) if ctx.stack else None
        key = (fid, None) if (spec_o is not None and one_fig) else (fid, pose)
        if key not in out_cache:
            if spec_o is None:
                fig = plan_fig(ctx, pose)
                pcs = pieces(fig.axes[0], fid) if fig is not None else []
                spec_o = ("polys", pcs, True) if pcs else None
            out_cache[key] = spec_o
        return out_cache[key]

    def measure(OA, OB, need):
        k = (id(OA), id(OB), need)
        if k not in m_cache:
            m_cache[k] = outline_measure(OA, OB, need)
        return m_cache[k]

    if one_fig and ctx.stack:   # 4f premise: one figure serves every pose only if plan outlines do not move
        for fid, row in rows.items():
            ref = None
            for pose in poses:
                if not applies(row, pose):
                    continue
                o = plan_outline(ctx, row, pose)
                if o is None:
                    break
                if ref is None:
                    ref = (pose, o)
                    continue
                d = _outline_diff(ref[1], o)
                if d > TOL_Z:
                    issues.append(f"{fid}: plan outline at {pose} differs from {ref[0]} by {d:.2f} mm; one plan figure needs pose-invariant plan positions")
                    failing += 1
                    break
    all_decl = set()   # pairs declared at every pose (LF-c1: a pose-restricted declaration leaves the pair undeclared in the sweep)
    for a, row in rows.items():
        for nb in row.get("neighbours") or []:
            if not nb.get("poses"):
                all_decl.add(frozenset((a, nb["id"])))
    for pose in poses:
        declared = set()
        for a, row in rows.items():
            for nb in row.get("neighbours") or []:
                b = nb["id"]
                if nb.get("poses") and pose not in nb["poses"]:
                    continue
                declared.add(frozenset((a, b)))
                if not applies(row, pose) or b not in rows or not applies(rows[b], pose):
                    continue
                tag = f"{pose}/{a}|{b} {nb['class']}"
                if nb["class"] == "N":
                    log(pose, a, b, "N", "N", band_gap(zb(a, pose), zb(b, pose)))
                    continue
                gap = band_gap(zb(a, pose), zb(b, pose))
                if gap is not None and gap > TOL_C and nb["class"] in ("F", "G") and gap >= (nb.get("g_min") or 0) - TOL_C:
                    log(pose, a, b, nb["class"], "z-separated", gap)
                    continue
                missing = [x for x in (a, b) if not drawn(x, pose)]
                if missing:
                    issues.append(f"{tag}: untestable, {'/'.join(missing)} not drawn")
                    failing += 1
                    absent += 1
                    continue
                OA, OB = outline(a, pose), outline(b, pose)
                if OA is None or OB is None:
                    issues.append(f"{tag}: no plan outline for {'/'.join(x for x, o in ((a, OA), (b, OB)) if o is None)}")
                    failing += 1
                    continue
                ok, st, txt, _ = _plan_judge(nb["class"], nb.get("g_min"), OA, OB, gap, measure)
                tested += st != "z-separated"
                log(pose, a, b, nb["class"], st, gap, OA, OB, (nb.get("g_min") or 0) if nb["class"] == "G" else TOL_C)
                if not ok:
                    failing += 1
                    issues.append(f"{tag}: {txt}")
        if ctx.spec.get("undeclared_pairs", "F") == "F":
            ids = [r["id"] for r in rows_list if _measurable(r) and applies(r, pose) and drawn(r["id"], pose)]
            for i in range(len(ids)):
                for j in range(i + 1, len(ids)):
                    a, b = ids[i], ids[j]
                    if frozenset((a, b)) in declared:
                        continue
                    gap = band_gap(zb(a, pose), zb(b, pose))
                    if gap is not None and gap > TOL_C:
                        log(pose, a, b, "F (undeclared)", "undeclared:z-separated", gap)
                        continue
                    OA, OB = outline(a, pose), outline(b, pose)
                    ok, st, txt, _ = _plan_judge("F", 0, OA, OB, gap, measure)
                    log(pose, a, b, "F (undeclared)", f"undeclared:{st}", gap, OA, OB)
                    if not ok:
                        failing += 1
                        issues.append(f"{pose}/{a}|{b} undeclared (F): {txt}")
    if len(poses) > 1 and ctx.stack:
        order = sorted(poses, key=lambda p: ctx.stack["poses"][p]["tip_z_S"])
        lo, hi = order[0], order[-1]
        for a, row in rows.items():
            if not row.get("moves"):
                continue
            za = [zb(a, p) for p in poses if applies(row, p)]
            if not za or not all(za):
                continue
            sweep = [min(z[0] for z in za), max(z[1] for z in za)]
            rel, rel_n = {}, set()
            for nb in row.get("neighbours") or []:
                if nb["class"] == "N":
                    rel_n.add(nb["id"])
                if not nb.get("poses"):
                    rel.setdefault(nb["id"], nb)
            for b, rb in rows.items():
                if b == a or rb.get("moves"):
                    continue
                for nb in rb.get("neighbours") or []:
                    if nb["id"] == a:
                        if nb["class"] == "N":
                            rel_n.add(b)
                        if not nb.get("poses"):
                            rel.setdefault(b, nb)
                nb = rel.get(b)
                if nb is not None:
                    if nb["class"] in ("C", "N"):
                        continue
                    cls, g = nb["class"], nb.get("g_min") or 0
                else:
                    # undeclared, or declared with poses only (LF-c1): F; N excepted
                    if b in rel_n or frozenset((a, b)) in all_decl or not (_measurable(row) and _measurable(rb)):
                        continue
                    cls, g = "F", 0
                zbb = zb(b, lo)
                gap = band_gap(sweep, zbb)
                tag = f"swept {lo}..{hi}/{a}|{b} {cls}"
                if gap is not None and gap > TOL_C and (cls == "F" or gap >= g - TOL_C):
                    log(f"swept {lo}..{hi}", a, b, cls, "swept:z-separated", gap)
                    continue
                if not (drawn(a, lo) and drawn(a, hi) and drawn(b, lo)):
                    issues.append(f"{tag}: untestable, not drawn")
                    failing += 1
                    absent += 1
                    continue
                OA = outline(a, lo) if (ctx.stack and plan_outline(ctx, row, lo) is not None) else None
                if OA is None:
                    PL, PH = pieces(plan_fig(ctx, lo).axes[0], a), pieces(plan_fig(ctx, hi).axes[0], a)
                    if len(PL) != len(PH):
                        issues.append(f"{tag}: {len(PL)} pieces at {lo}, {len(PH)} at {hi}; swept hull needs matching pieces")
                        failing += 1
                        continue
                    OA = ("polys", [convex_hull(list(p) + list(q)) for p, q in zip(PL, PH)], True)
                OB = outline(b, lo)
                ok, st, txt, _ = _plan_judge(cls, g, OA, OB, gap, measure)
                tested += 1
                log(f"swept {lo}..{hi}", a, b, cls, f"swept:{st}", gap, OA, OB, g if cls == "G" else TOL_C)
                if not ok:
                    failing += 1
                    issues.append(f"{tag}: swept outline {txt}")
    return result("K7", not issues, _summ(issues) if issues else f"{tested} plan pair test(s) clean over {len(poses)} pose(s); states {sorted(set(states))}",
                  measured=failing, threshold=0, states=states, failing=failing, n_issues=len(issues), cause=_cause(absent, len(issues)),
                  test_fields=list(K7_TEST_FIELDS), tests=tests)


# ======================================================================== K8 sense and orientation

def _key_index(P, expr):
    m = re.fullmatch(r"([\w.]+)(?:\[(\d+)\])?", str(expr).strip())
    if m is None:   # 1.5 (c): an arithmetic azimuth (Designer P2 re-check R2: jackscrew.angle[k] + liftsync.switch_theta_offset)
        import check_stack as _cs
        return float(_cs.eval_expr(str(expr), P, {}))
    v = P.get(m.group(1))
    return float(v[int(m.group(2))] if m.group(2) is not None else v)


def _width_at(poly, axis, level, tol=1e-6):
    """Extent along the other axis of the vertices lying at coordinate `level` on `axis` (0 = x, 1 = z)."""
    other = 1 - axis
    vals = [p[other] for p in poly if abs(p[axis] - level) <= tol]
    return (max(vals) - min(vals)) if vals else 0.0


def taper_issue(polys, narrows):
    """TP-2: per piece, narrows up/down compares the width at z_hi with the width at z_lo; inward/outward compares the
    height at the outer x end (farther from x = 0) with the inner end."""
    for k, poly in enumerate(polys):
        if narrows in ("up", "down"):
            zs = [p[1] for p in poly]
            w_lo, w_hi = _width_at(poly, 1, min(zs)), _width_at(poly, 1, max(zs))
            ok = w_hi < w_lo - TOL_Z if narrows == "up" else w_lo < w_hi - TOL_Z
            if not ok:
                return f"piece {k}: width at bottom {w_lo:.2f}, at top {w_hi:.2f}"
        elif narrows in ("inward", "outward"):
            xs = [p[0] for p in poly]
            x_out, x_in = (max(xs), min(xs)) if abs(max(xs)) >= abs(min(xs)) else (min(xs), max(xs))
            h_out, h_in = _width_at(poly, 0, x_out), _width_at(poly, 0, x_in)
            ok = h_in < h_out - TOL_Z if narrows == "inward" else h_out < h_in - TOL_Z
            if not ok:
                return f"piece {k}: height at inner end {h_in:.2f}, at outer end {h_out:.2f}"
        else:
            return f"unknown taper {narrows!r}"
    return None


def tooth_rim_pieces(polys):
    """1.5 (c) TP1.5c-1: the tooth-rim pieces of a gear row in a side or section view, the four-vertex non-rectangular
    pieces (a ledge or rim rectangle in the same row carries no taper and no tooth face)."""
    return [P for P in polys if len(_dedup(P)) == 4 and not _is_rect(_dedup(P))]


def face_rises_issue(polys, toward):
    """TP1.1-1 (Designer TP-2 sign check (b)); 1.5 (c) TP1.5c-1: per tooth-rim piece (tooth_rim_pieces), the tooth face is
    the unique slanted edge (dz and d|x| both non-zero beyond TOL_Z; premise: exactly one, else an issue); outward
    requires s = dz * d|x| > 0 (the tooth face rises with r, cone apex below), inward requires s < 0. The sign of s does
    not depend on the edge direction, so the draw order and which vertex is lowest do not enter."""
    if toward not in ("outward", "inward"):
        return f"unknown face_rises {toward!r}"
    rim = tooth_rim_pieces(polys)
    if not rim:
        return "no four-vertex tooth-rim piece drawn"
    for k, poly in enumerate(rim):
        poly = _dedup(poly)
        n = len(poly)
        sl = [(poly[i], poly[(i + 1) % n]) for i in range(n)
              if abs(poly[(i + 1) % n][1] - poly[i][1]) > TOL_Z and abs(abs(poly[(i + 1) % n][0]) - abs(poly[i][0])) > TOL_Z]
        if len(sl) != 1:
            return f"tooth-rim piece {k}: {len(sl)} slanted edges (premise: exactly one tooth face)"
        a, b = sl[0]
        dz, dx = b[1] - a[1], abs(b[0]) - abs(a[0])
        s_ = dz * dx
        if (toward == "outward" and not s_ > 0) or (toward == "inward" and not s_ < 0):
            return (f"tooth-rim piece {k}: face from ({a[0]:.2f}, {a[1]:.2f}) to ({b[0]:.2f}, {b[1]:.2f}), "
                    f"dz {dz:+.2f} over d|x| {dx:+.2f}")
    return None


COVER_SHRINK = 0.98    # vertex samples pulled 2 % toward the piece centre (Topologist 1.2 (e) section 7)
COVER_GRID = 12        # r3 (TP1.2-13): interior grid samples per bbox side, so a partly visible piece is found
COVER_RINGS = (0.02, 0.25, 0.5, 0.75, 0.98)   # annulus samples across the width
SOLID_STYLES = ("-", "solid", None)


COVER_STEP_MAX = 2.5   # r4 (TP1.2-16): grid step at most 2.5 mm, so a 5 mm visible strip gets samples
COVER_SAMPLES_MAX = 20000


def _piece_samples(poly):
    """Points strictly inside one closed convex piece: its vertices pulled COVER_SHRINK toward the centroid, and a grid
    over its bounding box kept where inside (r3, TP1.2-13). r4 (TP1.2-16): the grid step is the short side over
    COVER_GRID, capped at COVER_STEP_MAX, so a long thin piece (a 644 x 60 rail) is sampled finely along its length."""
    if len(poly) < 3:
        return []
    cx, cy = centroid([poly])
    out = [(cx + COVER_SHRINK * (x - cx), cy + COVER_SHRINK * (y - cy)) for x, y in poly]
    x0, x1, y0, y1 = bbox([poly])
    w, h = x1 - x0, y1 - y0
    step = max(min(min(w, h) / COVER_GRID, COVER_STEP_MAX), 1e-6)
    nx, ny = max(1, int(math.ceil(w / step))), max(1, int(math.ceil(h / step)))
    while nx * ny > COVER_SAMPLES_MAX:
        nx, ny = max(1, nx // 2), max(1, ny // 2)
    I, J = np.meshgrid(np.arange(nx, dtype=float), np.arange(ny, dtype=float), indexing="ij")
    gx, gy = (x0 + w * (I.ravel() + 0.5) / nx), (y0 + h * (J.ravel() + 0.5) / ny)
    m = _inside_np(poly, gx, gy)   # 1.3 P1R: vectorised, same test and order as _inside over the i, j loop
    out += list(zip(gx[m].tolist(), gy[m].tolist()))
    return out


def _inside_np(P, xs, ys):
    """_inside for arrays of points: the same convex half-plane test on ccw(P), inclusive within 1e-12."""
    xs, ys = np.asarray(xs, dtype=float), np.asarray(ys, dtype=float)
    if len(P) < 3:
        return np.zeros(xs.shape, dtype=bool)
    C = ccw(P)
    n = len(C)
    m = np.ones(xs.shape, dtype=bool)
    for i in range(n):
        (ax_, ay_), (bx_, by_) = C[i], C[(i + 1) % n]
        m &= (bx_ - ax_) * (ys - ay_) - (by_ - ay_) * (xs - ax_) >= -1e-12
    return m


ANNULUS_ARC_STEP = 2.5   # 1.3 P1R (TP1.2-19): annulus samples step by arc length at the outer radius, at most 2.5 mm


def _annulus_samples(cx, cy, ri, ro):
    """Samples of an annulus about (cx, cy): along directions spaced by at most ANNULUS_ARC_STEP of arc at the outer
    radius (1.3 P1R, TP1.2-19; the r4 form stepped by outer-ring vertex), and across the width on m fractions evenly
    spaced from 0.02 to 0.98, m = max(5, ceil(width / ANNULUS_ARC_STEP) + 1), so the radial step is at most 2.5 mm as
    well (1.3 P1Rf, Topologist TP1.3-1; P1R used the five COVER_RINGS fractions, 27.5 mm apart on the ring)."""
    n = max(8, int(math.ceil(2 * math.pi * ro / ANNULUS_ARC_STEP)))
    m = max(len(COVER_RINGS), int(math.ceil((ro - ri) / ANNULUS_ARC_STEP)) + 1)
    lo, hi = COVER_RINGS[0], COVER_RINGS[-1]
    fs = list(COVER_RINGS) if m == len(COVER_RINGS) else [lo + (hi - lo) * k / (m - 1) for k in range(m)]
    out = []
    for i in range(n):
        t = 2 * math.pi * (i + 0.5) / n
        ux, uy = math.cos(t), math.sin(t)
        out += [(cx + (ro - f * (ro - ri)) * ux, cy + (ro - f * (ro - ri)) * uy) for f in fs]
    return out


def _cover_samples(a):
    """Points strictly inside a drawn area artist's geometry (its clip region not applied), in rendered data
    coordinates. An Annulus (outer and inner rings from artist_polys) by _annulus_samples; any other closed piece by
    _piece_samples."""
    polys = [p for p in artist_polys(a) if len(p) >= 3]
    if isinstance(a, Annulus) and len(polys) == 2:
        outer, inner = sorted(polys, key=poly_area_abs, reverse=True)
        cx, cy = centroid([outer])
        ri = sum(math.hypot(x - cx, y - cy) for x, y in inner) / len(inner)
        ro = sum(math.hypot(x - cx, y - cy) for x, y in outer) / len(outer)
        return _annulus_samples(cx, cy, ri, ro)
    return [p for poly in polys for p in _piece_samples(poly)]


def poly_area_abs(P):
    return abs(poly_area(P))


def is_solid(a):
    """A drawn artist reads as visible: solid line style, or a fill, or a hatch."""
    ls = a.get_linestyle()
    fill = bool(a.get_fill()) if isinstance(a, Patch) else False
    hatch = a.get_hatch() if isinstance(a, Patch) else None
    return (ls in SOLID_STYLES) or fill or bool(hatch)


def outline_contains(O, p, eps=1e-9):
    """True when p lies inside or on plan outline O (the fast form of outline_outside(O, p) <= eps)."""
    if O[0] == "annulus":
        a, b = O[1]
        r = math.hypot(*p)
        return a - eps <= r <= b + eps
    return any(len(q) >= 3 and _inside(p, q) for q in O[1])


def _outline_box(O):
    if O[0] == "annulus":
        b = O[1][1]
        return (-b, b, -b, b)
    return bbox(O[1])


def cover_table(ctx, pose):
    """Per measurable row at pose: its z_max and its true plan outline with bounding box (the cover candidates)."""
    rows = [r for r in ctx.spec.get("features", []) if applies(r, pose) and _measurable(r)]
    zmax = {r["id"]: _feat(ctx, pose, r["id"]).get("z_max") for r in rows}
    outl = {}
    for r in rows:
        o = plan_outline(ctx, r, pose)
        if o is not None and o[2] and zmax[r["id"]] is not None:
            outl[r["id"]] = (o, _outline_box(o))
    return rows, zmax, outl


def _covers_of(fid, zmax, outl):
    z = zmax.get(fid)
    if z is None:
        return []
    return [(oid, o, box) for oid, (o, box) in outl.items() if oid != fid and zmax[oid] is not None and zmax[oid] > z + TOL_Z]


def _covered_by(p, covers):
    for oid, o, (x0, x1, y0, y1) in covers:
        if x0 - 1e-9 <= p[0] <= x1 + 1e-9 and y0 - 1e-9 <= p[1] <= y1 + 1e-9 and outline_contains(o, p):
            return oid
    return None


# ------------------------------------------------------------------------ plan renderer (1.3 P1R)
# One entry point, render_plan(ctx, ax, pose), called once per plan figure after every row is drawn and before the
# labels. Visibility rule (gameplan K8 row, 1.3 P1R R1): a point of a drawn area artist is hidden when it lies inside
# the true plan outline (plan_outline true) of a row whose z_max is higher by more than TOL_Z, or inside an opaque fill
# (is_opaque, the alpha rule) of another row drawn above the artist. Premise: only true outlines cover (a circumscribing
# outline is a bound for K7 F and G, never a cover: K8-Z7, K8-B33); opacity per the alpha rule (K8 cover opacity lint,
# K8-B45). The covered region is exact: a union of covers is a union (slab decomposition below), an annulus outline is
# an annulus (its bore open), a convex piece is itself; circles of annulus outlines are polygons with sagitta at most
# RENDER_SAGITTA, the outer one inscribed and the bore one circumscribed, so the hidden region lies inside the true
# covered region. A partly hidden artist keeps its style and draws only inside its visible region (clip path); a hidden
# copy (dashed, or its own non-solid line style; no fill, no hatch) draws only inside its hidden region, inserted in the
# draw order right after it. A wholly hidden artist is restyled in place. Rows with plan_style: stand_in (Step 2
# stand-ins drawn dashed by convention) are drawn as styled.

RENDER_SAGITTA = 0.01   # mm: chord error of the polygon standing for an annulus outline circle in the renderer
RENDER_MARGIN = 5.0     # mm: the region box extends this far past the artist (strokes at its edge stay inside)
REGION_BUCKETS = 512


def _circle_ring(r, circumscribe=False):
    n = 16 if r <= RENDER_SAGITTA else max(16, int(math.ceil(math.pi / math.acos(1 - RENDER_SAGITTA / r))))
    R = r / math.cos(math.pi / n) if circumscribe else r
    return [(R * math.cos(2 * math.pi * i / n), R * math.sin(2 * math.pi * i / n)) for i in range(n)]


def _seg_cross_xs(A, B):
    """x of every proper intersection between the edges in A and in B (numpy arrays n x 4, m x 4: x0, y0, x1, y1)."""
    px, py = A[:, 0][:, None], A[:, 1][:, None]
    rx, ry = (A[:, 2] - A[:, 0])[:, None], (A[:, 3] - A[:, 1])[:, None]
    qx, qy = B[:, 0][None, :], B[:, 1][None, :]
    sx, sy = (B[:, 2] - B[:, 0])[None, :], (B[:, 3] - B[:, 1])[None, :]
    den = rx * sy - ry * sx
    with np.errstate(divide="ignore", invalid="ignore"):
        t = ((qx - px) * sy - (qy - py) * sx) / den
        u = ((qx - px) * ry - (qy - py) * rx) / den
    ok = (np.abs(den) > 1e-12) & (t >= 0) & (t <= 1) & (u >= 0) & (u <= 1)
    return (px + t * rx)[ok]


def region_split(shapes, box):
    """Exact split of a box by a union of shapes (1.3 P1R, TP1.2-13). shapes: list of shapes, each a list of closed rings
    (membership even-odd within a shape: an annulus is its outer ring and its bore ring); the union is over shapes.
    box: (x0, x1, y0, y1), every shape inside it in y. Vertical slab decomposition: slab edges at every vertex x and every
    x where edges of two shapes cross, so inside a slab every edge is one straight line and the order of the crossings
    is fixed; the union is merged per slab at the slab middle. Returns (hidden, visible): disjoint vertical-sided
    trapezoids [(xa, ya_lo), (xb, yb_lo), (xb, yb_hi), (xa, ya_hi)] (counter-clockwise), the union and its complement
    in the box, merged along x where the bounding edges continue."""
    bx0, bx1, by0, by1 = box
    E = []
    for si, rings in enumerate(shapes):
        for ring in rings:
            n = len(ring)
            for i in range(n):
                (xa, ya), (xb, yb) = ring[i], ring[(i + 1) % n]
                if abs(xb - xa) > 1e-12:
                    E.append((xa, ya, xb, yb, si))
    if not E:
        return [], [[(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)]]
    arr = np.asarray(E, dtype=float)
    X0, Y0, X1, Y1, S = arr[:, 0], arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4].astype(int)
    xmin, xmax = np.minimum(X0, X1), np.maximum(X0, X1)
    slope = (Y1 - Y0) / (X1 - X0)
    ev = [np.array([bx0, bx1]), X0, X1]
    sb = []
    for si in range(len(shapes)):
        idx = np.nonzero(S == si)[0]
        sb.append(None if not len(idx) else (idx, xmin[idx].min(), xmax[idx].max(),
                                             min(Y0[idx].min(), Y1[idx].min()), max(Y0[idx].max(), Y1[idx].max())))
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            a, b = sb[i], sb[j]
            if a is None or b is None or a[1] > b[2] or b[1] > a[2] or a[3] > b[4] or b[3] > a[4]:
                continue
            ev.append(_seg_cross_xs(arr[a[0], :4], arr[b[0], :4]))
    xs = np.unique(np.concatenate(ev))
    xs = xs[(xs >= bx0) & (xs <= bx1)]
    keep = np.concatenate([[True], np.diff(xs) > 1e-9])
    xs = xs[keep]
    xa_s, xb_s = xs[:-1], xs[1:]
    xm = (xa_s + xb_s) / 2
    recs = []
    for si, b in enumerate(sb):
        if b is None:
            continue
        idx = b[0]
        j0, j1 = int(np.searchsorted(xm, b[1], "right")), int(np.searchsorted(xm, b[2], "left"))
        if j1 <= j0:
            continue
        xmm = xm[j0:j1][:, None]
        act = (xmin[idx][None, :] < xmm) & (xmax[idx][None, :] > xmm)
        Y = np.where(act, Y0[idx][None, :] + (xmm - X0[idx][None, :]) * slope[idx][None, :], np.inf)
        order = np.argsort(Y, axis=1, kind="stable")
        Ys = np.take_along_axis(Y, order, 1)
        cnt = act.sum(1)
        for j in range(0, int(cnt.max()) - 1, 2):
            rows = np.nonzero(cnt >= j + 2)[0]
            if len(rows):
                recs.append(np.column_stack([rows + j0, Ys[rows, j], Ys[rows, j + 1], idx[order[rows, j]], idx[order[rows, j + 1]]]))
    R = np.concatenate(recs) if recs else np.zeros((0, 5))
    R = R[np.lexsort((R[:, 1], R[:, 0]))]

    def yat(e, x):
        if e == -1:
            return by0
        if e == -2:
            return by1
        return float(Y0[e] + (x - X0[e]) * slope[e])

    hid, vis, open_h, open_v = [], [], {}, {}
    k, nrec = 0, len(R)
    for s in range(len(xm)):
        xa, xb = float(xa_s[s]), float(xb_s[s])
        merged = []
        while k < nrec and int(R[k, 0]) == s:
            _, ylo, yhi, elo, ehi = R[k]
            if merged and ylo <= merged[-1][1] + 1e-12:
                if yhi > merged[-1][1]:
                    merged[-1][1], merged[-1][3] = yhi, int(ehi)
            else:
                merged.append([ylo, yhi, int(elo), int(ehi)])
            k += 1
        hs = [(m[2], m[3]) for m in merged]
        bounds = [-1] + [e for m in merged for e in (m[2], m[3])] + [-2]
        vs = [(bounds[i], bounds[i + 1]) for i in range(0, len(bounds), 2)]
        for keys, opn, out in ((hs, open_h, hid), (vs, open_v, vis)):
            nxt = {}
            for key in keys:
                if key in opn:
                    out[opn[key]][3] = xb
                    nxt[key] = opn[key]
                else:
                    out.append([key[0], key[1], xa, xb])
                    nxt[key] = len(out) - 1
            opn.clear()
            opn.update(nxt)

    def traps(lst):
        return [[(xa, yat(lo, xa)), (xb, yat(lo, xb)), (xb, yat(hi, xb)), (xa, yat(hi, xa))] for lo, hi, xa, xb in lst]
    return traps(hid), traps(vis)


def region_path(traps):
    """Compound Path of disjoint closed pieces (all counter-clockwise; the non-zero fill is their union)."""
    if not traps:
        return MPath(np.zeros((0, 2)))
    verts, codes = [], []
    for t in traps:
        verts += list(t) + [t[0]]
        codes += [MPath.MOVETO] + [MPath.LINETO] * (len(t) - 1) + [MPath.CLOSEPOLY]
    return MPath(np.asarray(verts, dtype=float), codes)


class RegionIndex:
    """Point membership in a region given as closed pieces (from a clip path): vertical-sided trapezoids by x bucket and
    linear bounds, any other piece by bounding box and crossing number. Membership is inclusive within eps."""

    def __init__(self, polys, eps=1e-9):
        self.eps = eps
        self.traps, self.polys = [], []
        for q in polys:
            q = [tuple(map(float, v)) for v in q]
            if len(q) > 1 and abs(q[0][0] - q[-1][0]) < 1e-12 and abs(q[0][1] - q[-1][1]) < 1e-12:
                q = q[:-1]
            if len(q) == 4 and abs(q[0][0] - q[3][0]) < 1e-9 and abs(q[1][0] - q[2][0]) < 1e-9 and q[1][0] > q[0][0]:
                self.traps.append((q[0][0], q[1][0], q[0][1], q[1][1], q[3][1], q[2][1]))
            elif len(q) >= 3:
                self.polys.append((bbox([q]), q))
        xs = [t[0] for t in self.traps] + [t[1] for t in self.traps] + [b[0] for b, _ in self.polys] + [b[1] for b, _ in self.polys]
        self.x0, self.x1 = (min(xs), max(xs)) if xs else (0.0, 1.0)
        self.w = max((self.x1 - self.x0) / REGION_BUCKETS, 1e-9)
        self.buckets = {}
        for i, t in enumerate(self.traps):
            for b in range(self._b(t[0] - eps), self._b(t[1] + eps) + 1):
                self.buckets.setdefault(b, []).append(i)

    def _b(self, x):
        return int(math.floor((x - self.x0) / self.w))

    def contains_np(self, P):
        """contains for an array of points (N x 2): the same inclusive tests, the trapezoids vectorised (1.5 (h) r2, K4
        (q) cost), the other pieces by _pip on the points their box holds."""
        P = np.asarray(P, dtype=float).reshape(-1, 2)
        e = self.eps
        m = np.zeros(len(P), dtype=bool)
        if not len(P):
            return m
        if self.traps:
            T = getattr(self, "_T", None)
            if T is None:
                T = self._T = np.asarray(self.traps, dtype=float)
            x, y = P[:, 0][:, None], P[:, 1][:, None]
            xa, xb, ya0, yb0, ya1, yb1 = (T[:, k][None, :] for k in range(6))
            dx = xb - xa
            f = np.where(dx < 1e-15, 0.0, np.clip((x - xa) / np.where(dx < 1e-15, 1.0, dx), 0.0, 1.0))
            ins = (x >= xa - e) & (x <= xb + e) & (y >= ya0 + f * (yb0 - ya0) - e) & (y <= ya1 + f * (yb1 - ya1) + e)
            m |= ins.any(axis=1)
        for (x0, x1, y0, y1), q in self.polys:
            k = np.nonzero(~m & (P[:, 0] >= x0 - e) & (P[:, 0] <= x1 + e) & (P[:, 1] >= y0 - e) & (P[:, 1] <= y1 + e))[0]
            for i in k:
                if _pip((float(P[i, 0]), float(P[i, 1])), q):
                    m[i] = True
        return m

    def contains(self, p):
        x, y = p
        e = self.eps
        for i in self.buckets.get(self._b(x), ()):
            xa, xb, ya0, yb0, ya1, yb1 = self.traps[i]
            if xa - e <= x <= xb + e:
                f = 0.0 if xb - xa < 1e-15 else min(1.0, max(0.0, (x - xa) / (xb - xa)))
                if ya0 + f * (yb0 - ya0) - e <= y <= ya1 + f * (yb1 - ya1) + e:
                    return True
        for (x0, x1, y0, y1), q in self.polys:
            if x0 - e <= x <= x1 + e and y0 - e <= y <= y1 + e and _pip(p, q):
                return True
        return False


def _pip(p, ring):
    """Crossing-number point-in-polygon (any simple ring)."""
    x, y = p
    c = False
    n = len(ring)
    for i in range(n):
        x0, y0 = ring[i]
        x1, y1 = ring[(i + 1) % n]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
            c = not c
    return c


def drawn_region(a):
    """RegionIndex of an artist's own clip path in data coordinates, or None when it has none (the axes box only): the
    region a renderer piece draws in (1.3 P1R). Read from the figure (Artist.get_clip_path), cached per clip path."""
    cp = a.get_clip_path()
    if cp is None or a.axes is None:
        return None
    path = cp._path if hasattr(cp, "_path") else cp.get_fully_transformed_path()
    cache = getattr(a, "_sc_region", None)
    if cache is not None and cache[0] is path:
        return cache[1]
    T = getattr(cp, "_transform", None)
    if T is a.axes.transData:
        data = path
    else:
        full = cp.get_fully_transformed_path()
        data = MPath(a.axes.transData.inverted().transform(full.vertices), full.codes)
    reg = RegionIndex(data.to_polygons(closed_only=False))
    a._sc_region = (path, reg)
    return reg


def cover_context(ctx, ax, pose):
    """What the visibility rule reads at pose: cover_table (true outlines, z_max), the draw order, the opaque fills."""
    rows, zmax, outl = cover_table(ctx, pose)
    rank = _rank(ax)
    opaque = [(a, [q for q in artist_polys(a) if len(q) >= 3]) for a in artists(ax) if a.get_gid() and is_opaque(a)]
    return {"rows": rows, "zmax": zmax, "outl": outl, "rank": rank, "drawn": tagged(ax),
            "opaque": [(a, polys, bbox(polys)) for a, polys in opaque if polys]}


def artist_covers(cc, a, fid):
    """Covers of one drawn area artist of row fid: ('ann', id, (r_in, r_out), box) for an annulus outline, ('poly', id,
    piece, box) per convex piece of a polys outline (true outlines of rows higher by more than TOL_Z), and ('patch', id,
    (artist, rings), box) per opaque fill of another row drawn above a (as drawn: even-odd rings, clip region)."""
    out = []
    for oid, o, box in _covers_of(fid, cc["zmax"], cc["outl"]):
        if o[0] == "annulus":
            out.append(("ann", oid, o[1], box))
        else:
            out += [("poly", oid, q, bbox([q])) for q in o[1] if len(q) >= 3]
    ra = cc["rank"].get(id(a), (-1e9, -1))
    for o_a, polys, box in cc["opaque"]:
        g = o_a.get_gid()
        if g == fid or g.startswith(fid + ":") or cc["rank"].get(id(o_a), (-1e9, -1)) <= ra:
            continue
        out.append(("patch", g, (o_a, polys), box))
    return out


def _edge_depth(p, polys):
    return min((_pt_seg(p, q[i], q[(i + 1) % len(q)]) for q in polys for i in range(len(q))), default=0.0)


def cover_hit(p, covers, deep=None):
    """(id of the first cover containing p or None, True when some cover contains p by more than deep). Containment is
    inclusive (a point on a cover's boundary is covered)."""
    hit, is_deep = None, False
    for kind, oid, data, (x0, x1, y0, y1) in covers:
        if not (x0 - 1e-9 <= p[0] <= x1 + 1e-9 and y0 - 1e-9 <= p[1] <= y1 + 1e-9):
            continue
        if kind == "ann":
            a, b = data
            r = math.hypot(*p)
            if not (a - 1e-9 <= r <= b + 1e-9):
                continue
            d = (b - r) if a <= 0 else min(r - a, b - r)
        elif kind == "poly":
            if not _inside(p, data):
                continue
            d = None
        else:
            if not in_drawn(data[0], p, data[1]):
                continue
            d = None
        hit = hit or oid
        if deep is None:
            return hit, False
        if d is None:
            d = _edge_depth(p, [data] if kind == "poly" else data[1])
        if d > deep:
            return hit, True
    return hit, is_deep


def _seg_dist_np(xs, ys, a, b):
    ax_, ay_ = a
    dx, dy = b[0] - ax_, b[1] - ay_
    L2 = dx * dx + dy * dy
    t = np.zeros_like(xs) if L2 < 1e-24 else np.clip(((xs - ax_) * dx + (ys - ay_) * dy) / L2, 0.0, 1.0)
    return np.hypot(xs - (ax_ + t * dx), ys - (ay_ + t * dy))


def in_drawn_np(a, polys, xs, ys):
    """in_drawn for arrays of points (even-odd over the closed rings, then the clip region)."""
    cnt = np.zeros(xs.shape, dtype=int)
    for q in polys:
        if len(q) >= 3:
            cnt += _inside_np(q, xs, ys)
    m = cnt % 2 == 1
    reg = drawn_region(a)
    if reg is not None and m.any():
        idx = np.nonzero(m)[0]
        m[idx] = [reg.contains((float(xs[i]), float(ys[i]))) for i in idx]
    return m


def cover_hits(pts, covers, deep=None):
    """cover_hit for a list of points, vectorised: (ids of the first cover containing each point or None, flags: some
    cover contains the point by more than deep)."""
    N = len(pts)
    if not N:
        return [], []
    X = np.fromiter((p[0] for p in pts), float, N)
    Y = np.fromiter((p[1] for p in pts), float, N)
    hit = np.full(N, -1)
    dp = np.zeros(N, dtype=bool)
    for ci, (kind, oid, data, (x0, x1, y0, y1)) in enumerate(covers):
        cand = (X >= x0 - 1e-9) & (X <= x1 + 1e-9) & (Y >= y0 - 1e-9) & (Y <= y1 + 1e-9)
        cand &= (hit < 0) if deep is None else ~dp
        if not cand.any():
            continue
        idx = np.nonzero(cand)[0]
        x, y = X[idx], Y[idx]
        d = None
        if kind == "ann":
            a, b = data
            r = np.hypot(x, y)
            m = (r >= a - 1e-9) & (r <= b + 1e-9)
            d = (b - r) if a <= 0 else np.minimum(r - a, b - r)
            rings = None
        elif kind == "poly":
            m = _inside_np(data, x, y)
            rings = [data]
        else:
            m = in_drawn_np(data[0], data[1], x, y)
            rings = data[1]
        sel = idx[m]
        if not len(sel):
            continue
        hit[sel[hit[sel] < 0]] = ci
        if deep is not None:
            if d is None:
                xs_, ys_ = X[sel], Y[sel]
                dd = np.full(len(sel), np.inf)
                for q in rings:
                    for i in range(len(q)):
                        dd = np.minimum(dd, _seg_dist_np(xs_, ys_, q[i], q[(i + 1) % len(q)]))
            else:
                dd = d[m]
            dp[sel[dd > deep]] = True
    return [covers[h][1] if h >= 0 else None for h in hit.tolist()], dp.tolist()


def _hidden_linestyle(a):
    ls = a.get_linestyle()
    return "--" if ls in SOLID_STYLES else ls


def _restyle_hidden(a):
    a.set_linestyle(_hidden_linestyle(a))
    if isinstance(a, Patch):
        a.set_fill(False)
        a.set_hatch(None)


def _patch_copy(a):
    """A new patch with a's geometry (same class where the class carries it: Polygon, Circle, Annulus, Rectangle)."""
    ax = a.axes
    plain = ax is not None and isinstance(a, (Circle, Annulus, Rectangle, Ellipse)) and \
        a.get_transform() == a.get_patch_transform() + ax.transData
    if isinstance(a, Polygon) and ax is not None and a.get_transform() == ax.transData:
        return Polygon(np.asarray(a.get_xy(), dtype=float), closed=a.get_closed())
    if plain and isinstance(a, Annulus):
        return Annulus(a.get_center(), a.get_radii(), a.get_width(), angle=a.get_angle())
    if plain and isinstance(a, Circle):
        return Circle(a.get_center(), a.get_radius())
    if plain and isinstance(a, Rectangle):
        return Rectangle(a.get_xy(), a.get_width(), a.get_height(), angle=a.get_angle())
    from matplotlib.patches import PathPatch
    return PathPatch(a.get_path().transformed(_to_data(a)))


def _cover_shapes(covers):
    """Renderer shapes (closed rings, even-odd per shape) of covers: an annulus outline by its polygons (outer
    inscribed, bore circumscribed), a convex piece as itself, an opaque fill by its rings, or, when the fill is a renderer
    piece with a clip region, by its rings intersected with each convex clip piece."""
    shapes = []
    for kind, oid, data, box in covers:
        if kind == "ann":
            a, b = data
            shapes.append([_circle_ring(b)] + ([_circle_ring(a, circumscribe=True)] if a > 0 else []))
        elif kind == "poly":
            shapes.append([data])
        else:
            o_a, polys = data
            reg = drawn_region(o_a)
            if reg is None:
                shapes.append(polys)
            else:
                outer = max(polys, key=poly_area_abs)
                for t in reg.traps:
                    q = [(t[0], t[2]), (t[1], t[3]), (t[1], t[5]), (t[0], t[4])]
                    c = clip(q, outer)
                    if len(c) >= 3:
                        shapes.append([c])
    return shapes


def _rendered_rows(ctx, pose):
    return [r for r in ctx.spec.get("features", []) if applies(r, pose) and _measurable(r) and r.get("plan_style") not in PHANTOM_STYLES]


def render_plan(ctx, ax, pose):
    """Plan hidden-line renderer (1.3 P1R R1, R2): the single entry point a plan script calls per figure, after every
    row is drawn and before the labels. Every area artist (Patch) of a measurable row that is not a stand-in is taken
    from the top of the draw order down (so the opaque fills above an artist are final when it is taken): no covered
    sample, unchanged; every sample covered, restyled in place (hidden line style, no fill, no hatch); otherwise split:
    the artist keeps its style and gets the visible region as its clip path, and a hidden copy (hidden line style, no
    fill, no hatch, same edge colour and width) gets the hidden region and is inserted in the draw order right after it.
    Samples as K8 cover (_cover_samples). Returns {artist: (row id, 'visible' | 'hidden' | 'split', cover ids)}."""
    cc = cover_context(ctx, ax, pose)
    rows = {r["id"] for r in _rendered_rows(ctx, pose)}
    todo = [a for g in rows for a in cc["drawn"].get(g, []) if isinstance(a, Patch) and a.get_clip_path() is None
            and not getattr(a, "_sc_hidden_copy", False)]   # a second call takes only pieces not yet split
    todo.sort(key=lambda a: cc["rank"][id(a)], reverse=True)
    out = {}
    for a in todo:
        fid = a.get_gid()
        covers = artist_covers(cc, a, fid)
        pts = _cover_samples(a)
        hits = cover_hits(pts, covers)[0]
        by = {h for h in hits if h}
        if not by:
            out[a] = (fid, "visible", by)
            continue
        if all(hits):
            _restyle_hidden(a)
            cc["opaque"] = [o for o in cc["opaque"] if o[0] is not a]   # no longer a fill over what lies under it
            out[a] = (fid, "hidden", by)
            continue
        polys = [q for q in artist_polys(a) if len(q) >= 3]
        x0, x1, y0, y1 = bbox(polys)
        box = (x0 - RENDER_MARGIN, x1 + RENDER_MARGIN, y0 - RENDER_MARGIN, y1 + RENDER_MARGIN)
        near = [c for c in covers if not (c[3][0] > box[1] or c[3][1] < box[0] or c[3][2] > box[3] or c[3][3] < box[2])]
        shapes = _cover_shapes(near)
        ys = [v[1] for s in shapes for ring in s for v in ring]
        box = (box[0], box[1], min([box[2]] + ys) - RENDER_MARGIN, max([box[3]] + ys) + RENDER_MARGIN)
        hid, vis = region_split(shapes, box)
        cp = _patch_copy(a)
        cp.set_edgecolor(a.get_edgecolor())
        cp.set_linewidth(a.get_linewidth())
        cp.set_linestyle(_hidden_linestyle(a))
        cp.set_fill(False)
        cp.set_hatch(None)
        cp.set_zorder(a.get_zorder())
        cp._sc_hidden_copy = True
        a.set_clip_path(region_path(vis), ax.transData)
        draw(fid, cp, ax)
        cp.set_clip_path(region_path(hid), ax.transData)
        kids = ax._children
        kids.remove(cp)
        kids.insert(kids.index(a) + 1, cp)
        out[a] = (fid, "split", by)
    return out


def plan_cover_states(ctx, ax, pose):
    """{artist: (row id, state, covering ids, uncovered sample points)} for every drawn area artist of a measurable row in
    plan (Line2D pieces and reference rows out), on the samples inside the artist's drawn region (its clip region):
    'hidden' when every such sample is covered, 'visible' when none is, else 'partial'."""
    cc = cover_context(ctx, ax, pose)
    out = {}
    for r in cc["rows"]:
        for a in cc["drawn"].get(r["id"], []):
            if isinstance(a, Line2D):
                continue
            covers = artist_covers(cc, a, r["id"])
            reg = drawn_region(a)
            pts = [p for p in _cover_samples(a) if reg is None or reg.contains(p)]
            hits = cover_hits(pts, covers)[0]
            by = {h for h in hits if h}
            open_pts = [p for p, h in zip(pts, hits) if h is None]
            st = "visible" if not pts or not by else ("hidden" if not open_pts else "partial")
            out[a] = (r["id"], st, by, open_pts)
    return out


def cover_issues(ctx, ax, pose, rows_list):
    """K8 cover (1.2 (h); Topologist TP1.2-2, TP1.2-9, TP1.2-13, TP1.2-15; Designer M1 r1 F2 rule; 1.3 P1R N2), plan
    view. Hidden: inside a true plan outline of a row with z_max higher by more than TOL_Z, or inside an opaque fill
    (alpha rule) of another row drawn above (1.3 P1R). Samples: interior grid plus pulled-in vertices of each piece,
    annulus rings by arc length (TP1.2-19); the drawn region of an artist is its geometry inside its clip region.
    (1) A solid artist (solid line, fill or hatch) whose every drawn sample is hidden fails. (2) 1.3 P1R (N2): a solid
    artist with a drawn sample hidden by more than TOL_Z (and some not hidden) fails: the covered part of a partly
    covered piece is drawn by the renderer as a hidden copy, not solid. (3) r3 converse: every uncovered sample of a
    non-solid artist's geometry lies in the drawn region of a solid artist of the same row under no opaque fill of
    another row drawn above that solid artist (TP1.2-15); rows with plan_style: stand_in and a stand_in_owner naming a
    Step or sketch id are out of (3). (4) 1.3 P1R premise of the alpha rule: no plan fill renders at an alpha between
    TRANSLUCENT_MAX and OPAQUE_ALPHA. Premise of the rule set: only true outlines (plan_outline true) cover (K8-Z7,
    K8-B33). (5) 1.3 P1Rf (TP1.3-2): an opaque fill of another row drawn above an artist and over one of its
    drawn samples belongs to a row with z_max at least the artist's z_max - TOL_Z (the draw order agrees with depth); a
    fill of a row without z_max hides nothing and fails here. Returns (artists tested, issues)."""
    rows = {r["id"]: r for r in rows_list}
    cc = cover_context(ctx, ax, pose)
    n, out = 0, []
    for a in artists(ax):
        g = a.get_gid()
        fa = fill_alpha(a)
        if g and TRANSLUCENT_MAX + 1e-9 < fa < OPAQUE_ALPHA - 1e-9:
            out.append(f"{pose}/{g} cover: fill alpha {fa:.2f} between {TRANSLUCENT_MAX:g} and {OPAQUE_ALPHA:g} (alpha rule "
                       f"premise: a fill is opaque or shows what is under it at half its contrast or more)")
    exempt = set()
    for fid, r in rows.items():
        if r.get("plan_style") == "stand_in":
            owner = str(r.get("stand_in_owner") or "").strip()
            if not owner:
                out.append(f"{pose}/{fid} cover: spec error, plan_style stand_in without stand_in_owner (TP1.2-17)")
            elif not STAND_IN_OWNER.search(owner):
                out.append(f"{pose}/{fid} cover: spec error, stand_in_owner {owner!r} names no Step id (Step 2) or sketch id (S3, s1 to s6) (TP1.2-18)")
            else:
                exempt.add(fid)
        elif r.get("plan_style") == "phantom":   # 2.R R4: designed overhead strut drawn phantom (S2 hanger_90_30, 90_150)
            if not str(r.get("phantom_reason") or "").strip():
                out.append(f"{pose}/{fid} cover: spec error, plan_style phantom without phantom_reason")
            else:
                exempt.add(fid)
        if r.get("plan_style") in PHANTOM_STYLES and PHANTOM_COLOUR_LINT:   # PHC: the legend colour, read from the artists
            for a in tagged(ax).get(fid, []):
                ec = a.get_color() if isinstance(a, Line2D) else a.get_edgecolor()
                ls = a.get_linestyle()
                if mcolors.to_hex(ec) != STAND_IN_COLOR or _dash_of(a) != _dash_of(PHANTOM):
                    out.append(f"{pose}/{fid} cover: phantom-style row drawn {mcolors.to_hex(ec)} {ls!r}, not the legend phantom brown {STAND_IN_COLOR} (PHC)")
                    break
    solid_arts = {}
    for r in cc["rows"]:
        for a in cc["drawn"].get(r["id"], []):
            if not isinstance(a, Line2D) and is_solid(a):
                above = [c for c in artist_covers(cc, a, r["id"]) if c[0] == "patch"]
                solid_arts.setdefault(r["id"], []).append((a, [q for q in artist_polys(a) if len(q) >= 3], above))

    def shown(fid, pts):
        """Flags: each point lies in the drawn region of a solid artist of fid that no opaque fill of another row draws
        over (TP1.2-15)."""
        if not pts:
            return []
        X = np.fromiter((p[0] for p in pts), float, len(pts))
        Y = np.fromiter((p[1] for p in pts), float, len(pts))
        ok = np.zeros(len(pts), dtype=bool)
        for s_a, polys, above in solid_arts.get(fid, []):
            m = in_drawn_np(s_a, polys, X, Y) & ~ok
            if m.any():
                idx = np.nonzero(m)[0]
                h = cover_hits([pts[i] for i in idx], above)[0]
                ok[idx[[x is None for x in h]]] = True
        return ok.tolist()
    for r in cc["rows"]:
        fid = r["id"]
        for a in cc["drawn"].get(fid, []):
            if isinstance(a, Line2D):
                continue
            n += 1
            covers = artist_covers(cc, a, fid)
            reg = drawn_region(a)
            solid = is_solid(a)
            geo = _cover_samples(a)
            # (5) 1.3 P1Rf (Topologist TP1.3-2): an opaque fill hides only what lies behind it. An opaque fill of another
            # row drawn above the artist over a drawn sample belongs to a row whose z_max is not lower than the artist's
            # by more than TOL_Z; a fill of a row without z_max (a zone, a fixture row) hides nothing.
            zf = cc["zmax"].get(fid)
            inv = [c for c in covers if c[0] == "patch" and
                   (cc["zmax"].get(c[1]) is None or (zf is not None and cc["zmax"][c[1]] < zf - TOL_Z))]
            if inv:
                dpts = [p for p in geo if reg is None or reg.contains(p)]
                ih = cover_hits(dpts, inv)[0] if dpts else []
                bad = sorted({h for h in ih if h})
                if bad:
                    zs = ", ".join(f"{b} {cc['zmax'].get(b):.2f}" if cc["zmax"].get(b) is not None else f"{b} none" for b in bad)
                    out.append(f"{pose}/{fid} cover: opaque fill of {', '.join(bad)} drawn above it lies behind it or is no part "
                               f"(z_max {zs} against {fid} {'none' if zf is None else format(zf, '.2f')}); an opaque fill hides "
                               f"only what lies behind it (TP1.3-2)")
            if solid:
                pts = [p for p in geo if reg is None or reg.contains(p)]
                hits = list(zip(*cover_hits(pts, covers, deep=TOL_Z))) if pts else []
                by = {h for h, _ in hits if h}
                if pts and all(h for h, _ in hits):
                    out.append(f"{pose}/{fid} cover: {type(a).__name__} wholly under {', '.join(sorted(by))} drawn solid "
                               f"(linestyle {a.get_linestyle()!r}, fill {a.get_fill() if isinstance(a, Patch) else False}, "
                               f"hatch {a.get_hatch() if isinstance(a, Patch) else None!r}); a hidden part is dashed, no fill")
                elif any(d for _, d in hits):
                    deep = [p for p, (h, d) in zip(pts, hits) if d]
                    dby = {h for h, d in hits if d}
                    out.append(f"{pose}/{fid} cover: {type(a).__name__} partly covered drawn solid ({len(deep)} of {len(pts)} "
                               f"drawn samples under {', '.join(sorted(dby))} by more than {TOL_Z:g}, e.g. ({deep[0][0]:.2f}, "
                               f"{deep[0][1]:.2f})); the covered part is drawn hidden (dashed, no fill) by the renderer (N2)")
            elif fid not in exempt:
                open_pts = [p for p, h in zip(geo, cover_hits(geo, covers)[0]) if h is None]
                bare = [p for p, ok in zip(open_pts, shown(fid, open_pts)) if not ok]
                if bare:
                    out.append(f"{pose}/{fid} cover: {type(a).__name__} partly visible drawn dashed ({len(bare)} of "
                               f"{len(open_pts)} uncovered samples not shown by a solid piece of the row under no opaque fill, "
                               f"e.g. ({bare[0][0]:.2f}, {bare[0][1]:.2f})); its visible area is drawn solid")
    return n, out


def style_hidden(ctx, ax, pose):
    """r3 drawing helper, superseded at 1.3 P1R by render_plan (one renderer for scripts and fixtures). Returns
    plan_cover_states after rendering."""
    render_plan(ctx, ax, pose)
    return plan_cover_states(ctx, ax, pose)


def hidden_rows(ctx, pose):
    """Rows whose own plan outline lies wholly under true outlines of higher rows at pose (reports). 1.3 P1R (TP1.2-13):
    the outline is sampled as K8 cover samples a drawn piece (annulus by arc length, convex pieces by grid and pulled-in
    vertices) and each sample is tested against the exact covers (annulus as annulus, union as union)."""
    rows, zmax, outl = cover_table(ctx, pose)
    out = set()
    for r in rows:
        fid = r["id"]
        o = plan_outline(ctx, r, pose)
        covers = _covers_of(fid, zmax, outl)
        if o is None or not covers:
            continue
        if o[0] == "annulus":
            a, b = o[1]
            pts = _annulus_samples(0.0, 0.0, a, b)
        else:
            pts = [p for poly in o[1] for p in _piece_samples(poly)]
        if pts and all(_covered_by(p, covers) for p in pts):
            out.add(fid)
    return out


def k8(ctx):
    rows_list = ctx.spec.get("features", [])
    rows = {r["id"]: r for r in rows_list}
    lint, bad = sense_lint(rows_list)
    issues, n, absent = list(lint), 0, 0
    if getattr(ctx, "axes_role", None) == "main" and getattr(ctx, "parent", None) is not None:
        issues += orphan_predicates(ctx.parent.spec)   # 1.3 P4 (TP-7)
        if ctx.view in SECTION_VIEWS:
            issues += section_look_issues(ctx.parent.spec, ctx.view)   # P5f (Topologist FIX 2)
            if ctx.parent.stack:
                issues += omitted_row_issues(ctx, ctx.parent)   # P5f (Topologist FIX 3 b)
                issues += not_drawn_band_issues(ctx, ctx.parent)   # 1.3 (h) r2 (Topologist TP1.3-12)
            issues += hatch_legend_issues(ctx)   # 1.5 (d) P6b (Designer P6i-des 1.12 premise)
    side, plan = ctx.view in SIDE_VIEWS, ctx.view == "plan_xy"
    # TP1.2-1: the radial outboard form reads the plan centroid (x, y) in the drill-axis frame; in a side view the
    # centroid is (x, z) and its hypot is no radius. frame: radial outside plan_xy is a spec error, reported once.
    if not plan:
        for fid, row in rows.items():
            for pr in row.get("sense") or []:
                if pr.get("pred") == "outboard" and pr.get("frame") == "radial" and id(pr) not in bad:
                    issues.append(f"{fid} outboard of {pr.get('of')}: spec error, frame radial needs plan_xy (view {ctx.view})")
                    bad.add(id(pr))
    issues += side_extent_issues(ctx)   # P9r4 (Design Note 41 R2): side extent by pose (SIDEXT)
    for pose, fig in ctx.figs.items():
        ax = fig.axes[0]
        n += 1
        if ax.xaxis_inverted() or ax.yaxis_inverted():
            issues.append(f"{pose}: axis inverted (x {ax.xaxis_inverted()}, y {ax.yaxis_inverted()})")
        if ctx.stack is not None:
            issues += depth_issues(ctx, ax, pose)   # P9b (Topologist P9i-top 4): section convention (3) by depth
            # 2.R R4 (Software Engineer R3 FIX 2): strut_px_issues (HDPX) and node_issues (NODE) on section_full stand-in
            # centrelines retired; no strut reaches section_full (S6-7 FIX 3) and no stand-in field survives S6-12
            issues += side_hidden_issues(ctx, ax, pose)   # 2.R R4 (S1 M1 r15 F1): side hidden lines by depth (SIDEHID)
        for fid, row in rows.items():
            if not applies(row, pose) or row.get("body_out"):   # 1.5 (c) P5f2 (Designer N1): body not drawn in this Axes
                continue
            me = pieces(ax, fid)
            if row.get("kind") == "line" and row.get("reference") and side:
                # 1.3 (h) r4 (Designer D-r3-1): a dimension's arrowhead terminators are marks on its line, not its extent
                # (the geom_pieces premise, P4); premise check: both ends of every arrow of the row lie on the row's line ink
                me = geom_pieces(ax, row)
                issues += terminator_issues(ax, fid, pose, script=bool(getattr(ctx, "script_paths", None)))
            # TP-3: every placed row sits at its projected position (x = r_c cos theta in side views; x and y in plan)
            pl = _feat(ctx, pose, fid).get("place")
            # 1.2 (c) plan: every drawn point lies inside the row's plan outline (premise of the K7 plan test and of the
            # plan_poly and annulus outlines, 4g); the drawn centre is K6 plan. A sector is drawn equal to its wedge.
            if plan:
                po = plan_outline(ctx, row, pose) if ctx.stack else None
                sec = _feat(ctx, pose, fid).get("sector")
                if (po or sec) and not me:
                    issues.append(f"{pose}/{fid} plan_extent: untestable, {fid} not drawn")
                    absent += 1
                elif po:
                    n += 1
                    pts = [p for poly in geom_pieces(ax, row) for p in poly]
                    d, p = max(((outline_outside(po, q), q) for q in pts), key=lambda e: e[0])
                    if d > TOL_Z:
                        issues.append(f"{pose}/{fid} plan_extent: drawn point ({p[0]:.2f}, {p[1]:.2f}) outside its plan outline (by {d:.2f})")
                elif sec:
                    n += 1
                    pts = [p for poly in me for p in poly]
                    d_out = max(sector_outside(sec, q) for q in pts)
                    d_in = max(min(min_distance([q], poly) if len(poly) >= 3 and not _inside(q, poly) else 0.0 for poly in me)
                               for q in sector_boundary(sec))
                    if d_out > TOL_Z or d_in > TOL_Z:
                        issues.append(f"{pose}/{fid} sector: drawn wedge differs from the spec wedge (theta {sec['theta']:g}, half-angle "
                                      f"{sec['half_angle']:g}, r {sec['r']:g}): {d_out:.2f} outside, spec boundary {d_in:.2f} outside the drawing")
            if side and row.get("section_true") and row.get("kind") not in NO_AREA_KINDS:   # 1.4 P4 (O7) premise
                if me:
                    n += 1
                    issues += [f"{pose}/{fid} section_true: {t}" for t in section_true_issues(ctx, ax, pose, row)]
                else:
                    issues.append(f"{pose}/{fid} section_true: untestable, {fid} not drawn")
                    absent += 1
            if ctx.view in SECTION_VIEWS and row.get("section_u"):
                if me:
                    n += 1
                    issues += [f"{pose}/{fid} section_u: {t}" for t in section_u_issues(ctx, pose, row, me)]
                elif not pl:
                    issues.append(f"{pose}/{fid} section_u: untestable, {fid} not drawn")
                    absent += 1
            if pl and side:
                if not me:
                    issues.append(f"{pose}/{fid} projected_x: untestable, {fid} not drawn")
                    absent += 1
                else:
                    n += 1
                    ex = extent_x(me)
                    cx = (ex[0] + ex[1]) / 2
                    want = pl["r_c"] * math.cos(math.radians(pl["theta"]))
                    if ctx.view in SECTION_VIEWS and row.get("section_u"):
                        want = cx   # 1.3 P4: the true section need not be centred on the footprint; section_u_issues rules it
                    if abs(cx - want) > TOL_Z:
                        issues.append(f"{pose}/{fid} projected_x: drawn x centre {cx:.2f} vs r_c cos(theta) {want:.2f} (r_c {pl['r_c']:.2f}, theta {pl['theta']:g})")
                    # TP1.1-11 (r4): the whole drawn part lies inside its spec footprint's projection. K7 plan tests
                    # (plan-separated, plan-contact) read the spec footprint, so they hold only for a part it contains.
                    fx0, fx1 = pl["x"]
                    if ex[0] < fx0 - TOL_Z or ex[1] > fx1 + TOL_Z:
                        issues.append(f"{pose}/{fid} projected_extent: drawn x [{ex[0]:.2f}, {ex[1]:.2f}] outside the spec footprint x "
                                      f"[{fx0:.2f}, {fx1:.2f}] (by {max(fx0 - ex[0], ex[1] - fx1):.2f})")
                    if plan:
                        ey = extent_z(me)
                        wy = pl["r_c"] * math.sin(math.radians(pl["theta"]))
                        if abs((ey[0] + ey[1]) / 2 - wy) > TOL_Z:
                            issues.append(f"{pose}/{fid} projected_y: drawn y centre {(ey[0] + ey[1]) / 2:.2f} vs r_c sin(theta) {wy:.2f}")
                        fy0, fy1 = pl["y"]
                        if ey[0] < fy0 - TOL_Z or ey[1] > fy1 + TOL_Z:
                            issues.append(f"{pose}/{fid} projected_extent_y: drawn y [{ey[0]:.2f}, {ey[1]:.2f}] outside the spec footprint y [{fy0:.2f}, {fy1:.2f}]")
            # 1.2 (b): a plan_poly row with no place (guide tie) lies inside its plan pieces' extent: the premise of its
            # plan-separated and plan-contact relief in K7 (detail 1 common (h); K8-B17)
            pf = _feat(ctx, pose, fid)
            if not pl and pf.get("plan_x") and side and me:
                n += 1
                ex = extent_x(me)
                fx0, fx1 = pf["plan_x"]
                if ex[0] < fx0 - TOL_Z or ex[1] > fx1 + TOL_Z:
                    issues.append(f"{pose}/{fid} projected_extent: drawn x [{ex[0]:.2f}, {ex[1]:.2f}] outside the plan_poly x "
                                  f"[{fx0:.2f}, {fx1:.2f}] (by {max(fx0 - ex[0], ex[1] - fx1):.2f})")
                if plan:
                    ey = extent_z(me)
                    fy0, fy1 = pf["plan_y"]
                    if ey[0] < fy0 - TOL_Z or ey[1] > fy1 + TOL_Z:
                        issues.append(f"{pose}/{fid} projected_extent_y: drawn y [{ey[0]:.2f}, {ey[1]:.2f}] outside the plan_poly y [{fy0:.2f}, {fy1:.2f}]")
            me_all = me
            for pr in row.get("sense") or []:
                if id(pr) in bad or (pr.get("poses") and pose not in pr["poses"]):
                    continue
                kind = pr["pred"]
                other_id = None if kind == "between" else (pr.get("of") or pr.get("seat") or pr.get("axis"))
                other = pieces(ax, other_id) if other_id else None
                # 1.4 P4 (O6): piece / of_piece / seat_piece read the named section_true pieces only (PIECE_ATTR)
                me = named_pieces(ax, fid, pr["piece"]) if pr.get("piece") else me_all
                op = pr.get("of_piece") or pr.get("seat_piece")
                if op and other:
                    other = named_pieces(ax, other_id, op)
                if not me or (other_id and not other):
                    nd = (f"{fid}" + (f" piece {pr['piece']}" if pr.get("piece") and me_all else "")) if not me else (f"{other_id}" + (f" piece {op}" if op else ""))
                    issues.append(f"{pose}/{fid} {kind} {other_id or ''}: untestable, {nd} not drawn")
                    absent += 1
                    continue
                n += 1
                if kind == "between":   # 1.4 P4 (O6, Designer 1.4 (a) section 12); P5f: min(z_mid - z_max(below), z_min(above) - z_mid) > 0
                    lo_id, hi_id = pr.get("below"), pr.get("above")
                    lo_p = named_pieces(ax, lo_id, pr["below_piece"]) if pr.get("below_piece") else pieces(ax, lo_id or "")
                    hi_p = named_pieces(ax, hi_id, pr["above_piece"]) if pr.get("above_piece") else pieces(ax, hi_id or "")
                    if not lo_id or not hi_id:
                        issues.append(f"{pose}/{fid} between: spec error, needs below and above")
                    elif not lo_p or not hi_p:
                        issues.append(f"{pose}/{fid} between {lo_id} and {hi_id}: untestable, {lo_id if not lo_p else hi_id} not drawn")
                        absent += 1
                    else:
                        ez_ = extent_z(me)
                        zm = (ez_[0] + ez_[1]) / 2
                        a_, b_ = zm - extent_z(lo_p)[1], extent_z(hi_p)[0] - zm
                        if min(a_, b_) <= 0:   # P5f (Topologist F4): the order, both factors > 0 (the product passed two negatives)
                            issues.append(f"{pose}/{fid} between {lo_id} and {hi_id}: (z_mid - {lo_id} z_max) {a_:.2f}, ({hi_id} z_min - z_mid) {b_:.2f}, needs both > 0")
                    continue
                if kind == "vertical_edge":   # 1.4 P4: S4-d (Sean STOP S4-A), the bore edge of the piece vertical
                    t = vertical_edge_issue(me, float(pr.get("tol", TOL_Z)))
                    if t:
                        issues.append(f"{pose}/{fid} vertical_edge {pr.get('piece')}: {t}")
                    continue
                if kind == "taper" and pr.get("edge") == "inner":   # 1.4 P4: holder bore cone narrows on its inner edge
                    t = inner_taper_issue(me, pr["narrows"])
                    if t:
                        issues.append(f"{pose}/{fid} taper narrows {pr['narrows']} (inner edge): {t}")
                    continue
                if kind in ("below", "above"):
                    za, zb = centroid(me)[1], centroid(other)[1]
                    ok = za < zb if kind == "below" else za > zb
                    if not ok:
                        issues.append(f"{pose}/{fid} {kind} {other_id}: centroid z {za:.1f} vs {zb:.1f}")
                elif kind == "clears_above":
                    # TP-9 ring_on_tube (a): z_min(me) - z_max(of) > 0, me wholly above of
                    d = extent_z(me)[0] - extent_z(other)[1]
                    if d <= 0:
                        issues.append(f"{pose}/{fid} clears_above {other_id}: z_min minus {other_id} z_max {d:.2f}, needs > 0")
                elif kind == "top_within":
                    # TP-9 ring_on_tube (b), motor below the gear back face: z_max(of) - z_max(me) > 0
                    d = extent_z(other)[1] - extent_z(me)[1]
                    if d <= 0:
                        issues.append(f"{pose}/{fid} top_within {other_id}: {other_id} z_max minus z_max {d:.2f}, needs > 0")
                elif kind == "rests_on":
                    d = extent_z(me)[0] - extent_z(other)[1]
                    if abs(d) > pr.get("tol", TOL_Z):
                        issues.append(f"{pose}/{fid} rests_on {other_id}: bottom minus seat top {d:.3f} mm")
                    if pr.get("min_bearing") is not None:   # 1.4 P2f (Designer P3a FIX 3): radial bearing, not z only
                        w, per = bearing_width(me, other)
                        if w < float(pr["min_bearing"]) - 1e-9:
                            issues.append(f"{pose}/{fid} rests_on {other_id}: bearing width {w:.3f} mm on the seat top face "
                                          f"(per side {', '.join(f'{v:.3f}' for v in per) or 'none'}), needs >= {float(pr['min_bearing']):g} (min_bearing)")
                elif kind == "mirror_about_axis":
                    x0 = centroid(other)[0]
                    pts = [p for poly in me for p in poly]
                    unmatched = [p for p in pts if not any(abs(2 * x0 - p[0] - q[0]) <= TOL_Z and abs(p[1] - q[1]) <= TOL_Z for q in pts)]
                    if unmatched or len(me) < 2:
                        issues.append(f"{pose}/{fid} not mirrored about x = {x0:.2f} ({len(unmatched)} unmatched vertices, {len(me)} pieces)")
                elif kind == "side":
                    d = centroid(me)[0] - centroid(other)[0]
                    if d * pr["sign"] <= 0:
                        issues.append(f"{pose}/{fid} side of {other_id}: centroid x minus {other_id} x {d:.2f}, spec sign {pr['sign']:+d}")
                elif kind == "outboard" and plan:
                    # 1.2 (c): radial form, the centroid farther from the drill axis than the other's (S2 rows carry
                    # frame: radial; at theta 90 the side form x cos(theta) reads 0)
                    ra, rb = math.hypot(*centroid(me)), math.hypot(*centroid(other))
                    if ra - rb <= 0:
                        issues.append(f"{pose}/{fid} outboard of {other_id} (radial): centroid radius {ra:.2f} vs {rb:.2f}, needs greater")
                elif kind == "outboard":
                    th = (pl or {}).get("theta")
                    if th is None or (side and abs(math.cos(math.radians(th))) < 1e-6):
                        issues.append(f"{pose}/{fid} outboard of {other_id}: spec error, no placed theta that shows in {ctx.view}")
                    else:
                        d = (centroid(me)[0] - centroid(other)[0]) * math.cos(math.radians(th))
                        if d <= 0:
                            issues.append(f"{pose}/{fid} outboard of {other_id}: (x - x_{other_id}) cos(theta) {d:.2f}, needs > 0")
                elif kind == "azimuth" and ctx.view in SECTION_VIEWS:
                    # 1.3 P4 (O4): a section shows the azimuth as the drawn u centre, u = r_c sin(azimuth) (reflected
                    # frame: x' centre = r_c cos(90 - azimuth)); a row with no place has no section azimuth (spec error)
                    if not pl:
                        issues.append(f"{pose}/{fid} azimuth: spec error, no place to project in {ctx.view}")
                    else:
                        want = _key_index(ctx.P, pr["expr"])
                        ex = extent_x(me)
                        wu = pl["r_c"] * math.sin(math.radians(want))
                        if abs((ex[0] + ex[1]) / 2 - wu) > TOL_Z:
                            issues.append(f"{pose}/{fid} azimuth (section): drawn u centre {(ex[0] + ex[1]) / 2:.2f} vs r_c sin({pr['expr']} = {want:g}) {wu:.2f}")
                elif kind == "azimuth":
                    cx, cy = centroid(me)
                    got = math.degrees(math.atan2(cy, cx)) % 360
                    want = _key_index(ctx.P, pr["expr"]) % 360
                    d = abs((got - want + 180) % 360 - 180)
                    if d > pr.get("tol_deg", 0.1):
                        issues.append(f"{pose}/{fid} azimuth {got:.2f} deg vs {pr['expr']} = {want:.2f}")
                elif kind == "taper" and plan and pl:
                    # 1.2 (c): plan form in the radial frame (u plays x, t plays z); the toothed trapezoid pieces only
                    # (a hub rectangle carries no taper)
                    tp = [to_ut(p, pl["theta"]) for p in me if len(p) == 4 and not _is_rect(p)]
                    t = taper_issue(tp, pr["narrows"]) if tp else "no four-vertex tapered piece drawn"
                    if t:
                        issues.append(f"{pose}/{fid} taper narrows {pr['narrows']} (radial frame): {t}")
                elif kind == "taper":   # 1.5 (c) TP1.5c-1: the non-rectangular pieces only (ledge and rim rectangles carry no taper)
                    tp = [P for P in me if not (len(_dedup(P)) == 4 and _is_rect(_dedup(P)))]
                    t = taper_issue(tp, pr["narrows"]) if tp else "no four-vertex tapered piece drawn"
                    if t:
                        issues.append(f"{pose}/{fid} taper narrows {pr['narrows']}: {t}")
                elif kind == "face_rises":
                    t = face_rises_issue(me, pr["toward"])
                    if t:
                        issues.append(f"{pose}/{fid} face_rises {pr['toward']}: {t}")
                elif kind == "ticks_radial":
                    for t in ticks_radial_issue(ax, fid, pr, ctx.P):
                        issues.append(f"{pose}/{fid} ticks_radial: {t}")
                elif kind == "outline_matches":
                    for t in outline_matches_issue(ax, ctx, pose, fid):
                        issues.append(f"{pose}/{fid} outline_matches: {t}")
                elif kind == "points":
                    for t in points_issues(ax, fid, pr["dir"]):
                        issues.append(f"{pose}/{fid} points {pr['dir']}: {t}")
                elif kind == "look_direction":
                    for t in look_direction_issues(ax, fid, pr["toward"]):
                        issues.append(f"{pose}/{fid} look_direction {pr['toward']}: {t}")
                elif kind == "axes_not_inverted":
                    for t in axes_arrows_issues(ax, fid):
                        issues.append(f"{pose}/{fid} axes_not_inverted: {t}")
                elif kind == "mirror_about_radial":
                    t = mirror_radial_issue(me, pl, plan)
                    if t:
                        issues.append(f"{pose}/{fid} mirror_about_radial: {t}")
        if plan and ctx.stack:
            nc, ci = cover_issues(ctx, ax, pose, rows_list)
            n += nc
            issues += ci
        if ctx.view in SECTION_VIEWS and ctx.stack:   # 1.3 P4: renderer section convention
            nc, ci = section_convention_issues(ctx, ax, pose)
            n += nc
            issues += ci
        elif ctx.view in SIDE_VIEWS and ((ctx.spec or {}).get("section") or {}).get("hatch_adjacency_gap") is not None:
            n += 1   # 1.4 P6 (Designer P2r 1.4 item 5): the adjacency lint on every Axes of a spec that declares the gap (S1 r9)
            issues += hatch_adjacency_issues(ctx, ax, pose)
        if ctx.view in SIDE_VIEWS and one_body_groups(ctx.spec):   # 1.4 (h) r2 (M1 S4 F3): one outlined region per cut body
            n += 1
            issues += cut_outline_issues(ctx, ax, pose)
    return result("K8", not issues, _summ(issues) if issues else f"{n} predicate(s) hold, axes not inverted", measured=len(issues), threshold=0,
                  n_issues=len(issues), cause=_cause(absent, len(issues)), issues=list(issues), absent=absent)


# ======================================================================== 1.3 P4: arrows and the section convention

DIRS = {"+Z": (0.0, 1.0), "-Z": (0.0, -1.0), "+X": (1.0, 0.0), "-X": (-1.0, 0.0), "+Y": (0.0, 1.0), "-Y": (0.0, -1.0),
        "+U": (1.0, 0.0), "-U": (-1.0, 0.0)}
DIR_TOL = 0.1   # |cross| / |d|: an arrow within about 5.7 deg of its stated direction


def _arrows(ax, fid):
    return [e for e in (arrow_ends(a) for a in tagged(ax).get(fid, []) if isinstance(a, FancyArrowPatch)) if e]


def points_issues(ax, fid, d):
    """1.3 P4 (s3_spec load arrows): the row's FancyArrowPatch arrows point along d (+Z, -Z: head minus tail along the
    direction, |cross| <= DIR_TOL |d|), or, for d = apart, two arrows on one line with the heads farther apart than the
    tails (tension in the member between them)."""
    arr = _arrows(ax, fid)
    if not arr:
        return ["no arrow (FancyArrowPatch) drawn"]
    if d == "apart":
        if len(arr) != 2:
            return [f"{len(arr)} arrows, needs 2"]
        (t0, h0), (t1, h1) = arr
        d0, d1 = (h0[0] - t0[0], h0[1] - t0[1]), (h1[0] - t1[0], h1[1] - t1[1])
        n0, n1 = math.hypot(*d0), math.hypot(*d1)
        out = []
        if d0[0] * d1[0] + d0[1] * d1[1] >= 0 or abs(d0[0] * d1[1] - d0[1] * d1[0]) > DIR_TOL * n0 * n1:
            out.append("arrows not of opposite senses on one line (P5f, Topologist FIX 4)")
        if math.dist(h0, h1) <= math.dist(t0, t1):
            out.append(f"heads {math.dist(h0, h1):.2f} apart against tails {math.dist(t0, t1):.2f} (arrows point together: compression)")
        return out
    if d not in DIRS:
        return [f"spec error, unknown direction {d!r}"]
    ux, uy = DIRS[d]
    out = []
    for t, h in arr:
        dx, dy = h[0] - t[0], h[1] - t[1]
        L = math.hypot(dx, dy)
        if L <= TOL_Z or dx * ux + dy * uy <= 0 or abs(dx * uy - dy * ux) > DIR_TOL * L:
            out.append(f"arrow ({t[0]:.1f}, {t[1]:.1f}) -> ({h[0]:.1f}, {h[1]:.1f}) does not point {d}")
    return out


def look_direction_issues(ax, fid, toward):
    """1.3 P4 (s3_spec section_line): a cutting-plane line in plan on x = 0 (a two-vertex Line2D, both ends |x| <= TOL_Z)
    and at least one look arrow (FancyArrowPatch) under the row, every arrow pointing `toward` (the viewer looks that
    way; A-A from +X looks toward -X)."""
    lines = [artist_polys(a)[0] for a in tagged(ax).get(fid, []) if isinstance(a, Line2D)]
    out = []
    if not any(len(p) >= 2 and all(abs(x) <= TOL_Z for x, _ in p) for p in lines):
        out.append("no cutting-plane line on x = 0")
    out += points_issues(ax, fid, toward)
    return out


def axes_arrows_issues(ax, fid):
    """1.3 P4 (s3_spec plan_axes): the Axes is not inverted and the row's drawn axis marks run from the origin toward +X
    and +Y (drawn points with x >= -TOL_Z and y >= -TOL_Z, reaching x > TOL_Z and y > TOL_Z)."""
    out = []
    if ax.xaxis_inverted() or ax.yaxis_inverted():
        out.append(f"Axes inverted (x {ax.xaxis_inverted()}, y {ax.yaxis_inverted()})")
    pts = [q for P in pieces(ax, fid) for q in P]
    if not pts:
        return out + ["axis marks not drawn"]
    if min(x for x, _ in pts) < -TOL_Z or min(y for _, y in pts) < -TOL_Z or max(x for x, _ in pts) <= TOL_Z or max(y for _, y in pts) <= TOL_Z:
        out.append("axis marks do not run from the origin toward +X and +Y")
    return out


HATCH = {"aluminium": "//", "extrusion": "xx", "steel": "\\\\", "brass": "..", "plastic": "oo"}
SECTION_CLASSES = ("cut", "unsectioned", "beyond", "reference")


LEGEND_GID = "note:hatch_legend"
LEGEND_NAMES = {"plastic": "PTFE"}   # printed material names (spec material plastic is the PTFE sleeve)
LEGEND_TAIL_OFF = False   # LEGEND-B2 plants True: the generator without the row-name tail (the pre-change legend)


def hatch_legend_text(spec, section_axes):
    """1.5 (d) P6b (Designer P6i-des 1.12): the one hatch legend, generated from the patterns cut_hatch drew: per material
    with a cut piece inside the saved view limits of a section Axes, its base pattern and, when a hatch_variant piece is
    drawn, its second pattern. Premise (hatch_legend_issues): each legend pattern equals the pattern on every drawn
    piece of that material."""
    base, alt, drawn_by = {}, {}, {}
    rows = {r["id"]: r for r in spec.get("features", [])}
    for ax in section_axes:
        (x0, x1), (y0, y1) = sorted(ax.get_xlim()), sorted(ax.get_ylim())
        for gid, arts in tagged(ax).items():
            r = rows.get(gid)
            if not r or r.get("section_class") != "cut" or not r.get("hatch"):
                continue
            for a in arts:
                h = a.get_hatch() if isinstance(a, Patch) else None
                if not h or not any(x0 <= p[0] <= x1 and y0 <= p[1] <= y1 for q in artist_polys(a) for p in q):
                    continue
                m = r["hatch"]
                (alt if r.get("hatch_variant") == "alt" else base).setdefault(m, set()).add(h)
                drawn_by.setdefault(m, set()).add(gid)
    nm = lambda m: LEGEND_NAMES.get(m, m)  # noqa: E731

    def tail(m):   # 1.5 (d) P6c (Designer P6j-des 1.1): a material none of whose drawn cut rows carries a label names its rows
        ids = sorted(drawn_by.get(m, ()))
        if LEGEND_TAIL_OFF or not ids or any(rows[i].get("label") for i in ids):
            return ""
        return " (" + ", ".join(sorted({rows[i].get("legend_name") or rows[i].get("name") or i for i in ids})) + ")"
    one = lambda d: ", ".join(f"{nm(m)} {' / '.join(sorted(v))}{tail(m)}" for m, v in sorted(d.items()))  # noqa: E731
    txt = "Hatch, cut parts by material: " + one(base)
    if alt:
        txt += "; second of two touching cut parts of one material: " + one(alt)
    txt += (".\nOutline over the hatch, unsectioned: stub and motor shafts, rod, screw, bolts, pins, stud, race balls. "
            "Grey fill: motor bodies. Dashed: pitch lines, hidden edges, parts behind the plane where hidden.")
    return txt


def hatch_legend_issues(ctx):
    """1.5 (d) P6b (Designer P6i-des 1.12 premise): the legend text (gid note:hatch_legend) lists, per material, the
    patterns drawn on the cut pieces of that material in the figure's section Axes, and no other."""
    spec = getattr(ctx, "parent", None).spec if getattr(ctx, "parent", None) is not None else ctx.spec
    out = []
    for pose, fig in (ctx.figs or {}).items():
        rf = real_figure(fig)
        texts = [t.get_text() for ax in rf.axes for t in ax.texts if t.get_gid() == LEGEND_GID]
        if not texts:
            continue
        sax = [ax for ax in rf.axes if getattr(ax, "sketch_view", None) in SECTION_VIEWS or getattr(ax, "sketch_axes", None) in ("section", "section_full")]
        want = hatch_legend_text(spec, sax)
        if texts[0] != want:
            out.append(f"{pose}: hatch legend differs from the drawn patterns: drawn {texts[0].split(chr(10))[0]!r} against {want.split(chr(10))[0]!r}")
    return out


def _area_artists(ax, fid):
    return [a for a in tagged(ax).get(fid, []) if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch)]


def _cut_polys(ctx, ax):
    rows = ctx.spec.get("features", [])
    return [P for r in rows if r.get("section_class") == "cut" for a in _area_artists(ax, r["id"]) for P in artist_polys(a) if len(P) >= 3]


def _behind(a, cut):
    """(inside, outside) sample counts of artist a against the drawn cut pieces (strict inside)."""
    smp = _cover_samples(a)
    ins = sum(1 for p in smp if any(_inside(p, P) for P in cut))
    return ins, len(smp) - ins


def render_section(ctx, ax, pose, aid=None):
    """1.3 P4 renderer section convention (s3_spec section.convention): cut rows hatched with their material pattern
    (HATCH[row.hatch]); unsectioned rows unhatched, outline drawn above the cut rows (zorder 3); beyond rows unhatched,
    solid where visible and dashed where every sample lies inside a drawn cut piece; reference rows untouched. Rows in
    front of the plane or past one profile width are not drawn by the script (figure note); the check reports any."""
    sctx = axes_context(ctx, aid or main_axes_id(ctx.spec.get("view"))) if needs_split(ctx) else ctx   # 1.5 (d) P6: aid, a second section Axes
    rows = sctx.spec.get("features", [])
    for r in rows:
        if r.get("section_class") == "cut":
            for a in _area_artists(ax, r["id"]):
                a.set_hatch(cut_hatch(sctx, pose, r, a))
                a.set_zorder(1)
    for r in rows:
        if r.get("section_class") == "unsectioned":
            for a in _area_artists(ax, r["id"]):
                a.set_hatch(None)
                a.set_zorder(3)
    cut = _cut_polys(sctx, ax)
    if HDEP_SPLIT:   # P9b (Topologist P9i-top 4, M1 s15r1 S6 F5): section convention (3) by depth
        depth_split(sctx, ax, pose, cut)
    if NODE_DRAW:   # P9b (Topologist P9i-top 5, M1 s15r1 S6 F6): partner edge through a strut node
        node_edges(sctx, ax, pose, cut)
    for r in rows:
        if r.get("section_class") == "beyond":
            for a in _area_artists(ax, r["id"]):
                a.set_hatch(None)
                if getattr(a, "_sc_depth", None) is not None:
                    continue   # styled by depth_split
                ins, outs = _behind(a, cut)
                a.set_linestyle("--" if ins and not outs else "-")
    draw_cut_outlines(sctx.spec, ax)   # 1.4 (h) r2 (M1 S4 F3): one outlined region per cut body, before the occlusion split
    render_occlusion(sctx, ax)


# ---------------------------------------------------------------- P9b: section convention (3) by depth (Topologist P9i-top 4)
# In a section Axes a drawn sample of a row behind the plane (a section_class beyond row, a stand-in strut) is dashed
# exactly where it is hidden and solid elsewhere. A sample (x < -TOL_Z, u, z) is taken at its own depth: a beyond row at
# the front-most point of its plan footprint at that u, a strut on its node-to-node centreline. Hidden by (i) a drawn cut
# piece holding (u, z) in the picture; (ii) the far half of an axisymmetric cut row (place r_in 0, theta 0, footprint
# round), a drawn u > 0 piece whose chord [a, b] at z has b > |u| + TOL_Z and a < hypot(x, u) - TOL_Z (the (h3) chord);
# (iii) an unsectioned row in front (render_occlusion, TP1.4-4, unchanged). Premise lint: a revolved cut row (section or
# section_true) drawn in such an Axes without the axisymmetric place is a spec error; a beyond row with no plan
# footprint, or a strut with no ends, is a spec error.
HDEP_SPLIT = True    # renderer (HDEP-B: False, the r2 drawing)
HDEP_CHECK = True    # K8 depth convention check (HDEP-PRE-Z: False)
HDEP_STEP = 0.25     # mm: sample step for the hidden-state split
HDEP_NZ = 5          # z samples per beyond piece (at least)
# 2.L L3 (Software Engineer 2.L FIX 4): the 2.L L1 z-step refinement HDEP_DZ 2.0 is reverted. Clause (iv) closes the bore
# see-through at its cause; dry runs at HDEP_DZ 1e9 drew the same pieces with the same hidden states and 0 HDEP issues
# in S3 r14 and S6 r7 (l3/logs/probe_s3.log, probe_s6dz.log), so its B had no live plant.
HDEP_BAND = 2.0      # mm: half-width of the clip band round a hidden strut interval
# 2.L L3 (Topologist 2.L FIX 1, research/sean/cr_scratch/step2_topologist_lcross.md): clause (iv), the closed-outline
# occluder. A sample (x < 0, u, z) is hidden by a cut prism row R (section_class cut, not axisymmetric, with a plan
# footprint) when R's closed plan outline meets the line u = const in the depth chord [x_far, x_near] with x_near >= 0
# (R is cut by the plane), z lies in R's z band and x <= x_far + TOL_Z: the ray from the viewer enters R's outline and
# leaves through its far face, whatever R's interior holds (tube, wrap, bore). Before L3 the interior of a cut hollow
# body read as see-through (rule (i) judges the drawn cut pieces only).
HDEP_OUTLINE_SPLIT = True   # renderer (HDEP-B4: False, the L1 drawing)
HDEP_OUTLINE_CHECK = True   # HDEP check (with the renderer False: the L1 drawing refused)


def _axisym(r):
    pl = r.get("place") or {}
    return str(pl.get("r_in", "")).strip() in ("0", "0.0") and str(pl.get("theta", "")).strip() in ("0", "0.0") and pl.get("footprint") == "round"


def depth_rows(spec):
    """Rows behind the plane in a section Axes: beyond rows and stand-in struts."""
    return [r for r in (spec or {}).get("features", []) if r.get("section_class") == "beyond" or (r.get("kind") == "strut" and r.get("stand_in"))]


def depth_occluders(sctx, ax):
    """(ii) occluders: [(row id, [(u, z) polys])] the drawn u > 0 pieces of each axisymmetric revolved cut row."""
    out = []
    t_ = tagged(ax)
    for r in sctx.spec.get("features", []):
        if r.get("section_class") != "cut" or not (r.get("section") or r.get("section_true")) or not _axisym(r):
            continue
        ps = [q for a in _area_artists(ax, r["id"]) if not getattr(a, "_sc_hidden_copy", False) for q in artist_polys(a)
              if len(q) >= 3 and min(v[0] for v in q) >= -TOL_Z]
        if ps and r["id"] in t_:
            out.append((r["id"], ps))
    return out


class _Occ(list):
    """(ii) occluders as a list, with the (iv) closed outlines in .outlines: [(row id, footprint, z_min, z_max)]."""
    outlines = ()


def _fp_chord(fp, u):
    """(least, greatest) depth of footprint polygon fp (view frame, as _fp_front_x) on the line u = const; None off it."""
    xs = []
    n = len(fp)
    for i in range(n):
        (u0, y0), (u1, y1) = fp[i], fp[(i + 1) % n]
        if abs(u1 - u0) <= 1e-12:
            if abs(u - u0) <= 1e-9:
                xs += [y0, y1]
            continue
        if min(u0, u1) - 1e-9 <= u <= max(u0, u1) + 1e-9:
            xs.append(y0 + (y1 - y0) * (u - u0) / (u1 - u0))
    return (min(xs), max(xs)) if xs else None


OUTLINE_KINDS = ("prism", "plate")   # (iv): extruded in z, so the plan outline holds over the whole z band


def exact_outlines(row, rec):
    """(iv) the exact plan outline of an extruded row, as convex pieces (view frame of rec): the plan_poly pieces of a
    row without place; a radial footprint's rectangle; a single-centre place drawn as a square (projection rectangle,
    half-diagonal half_width, faces radial, as the plan scripts draw it) or a circle. [] when the spec gives only a
    containment bound (plan_footprint's circumscribing hull), which would hide what is in view."""
    if row.get("kind") not in OUTLINE_KINDS:
        return []
    pl = (rec or {}).get("place")
    if not pl:
        return [list(q) for q in (rec or {}).get("plan_pieces") or [] if len(q) >= 3]
    if "r_in" not in pl:
        return []
    if pl.get("footprint") == "radial":
        import check_stack as cs  # stdlib + sketch_loader only; no cycle
        return [cs.radial_corners(pl["r_in"], pl["r_out"], pl["theta"], pl["half_width"], pl.get("rot", 0))]
    if abs(pl["r_out"] - pl["r_in"]) > 1e-9:
        return []
    t = math.radians(pl["theta"] + pl.get("rot", 0))
    c, s = math.cos(t), math.sin(t)
    cx, cy, w = pl["r_in"] * math.cos(math.radians(pl["theta"])), pl["r_in"] * math.sin(math.radians(pl["theta"])), pl["half_width"]
    if row.get("projection") == "rectangle":
        h = w / math.sqrt(2)
        return [[(cx + u * c - v * s, cy + u * s + v * c) for u, v in ((-h, -h), (h, -h), (h, h), (-h, h))]]
    if row.get("projection") == "circle":
        return [_ngon(cx, cy, w)]
    return []


def depth_outlines(sctx, ax, pose):
    """(iv) occluders: [(row id, outline piece, z_min, z_max)] of each cut extruded row drawn in this Axes (section_class
    cut, not axisymmetric, an exact plan outline (exact_outlines) and a z band at the pose)."""
    out = []
    t_ = tagged(ax)
    for r in sctx.spec.get("features", []):
        if r.get("section_class") != "cut" or _axisym(r) or r["id"] not in t_:
            continue
        rec = _feat(sctx, pose, r["id"])
        if rec.get("z_min") is None or rec.get("z_max") is None:
            continue
        for fp in exact_outlines(r, rec):
            out.append((r["id"], fp, min(rec["z_min"], rec["z_max"]), max(rec["z_min"], rec["z_max"])))
    return out


def depth_premise_issues(sctx, ax):
    """Premise lint of the depth convention (spec errors)."""
    if not depth_rows(sctx.spec):
        return []
    t_ = tagged(ax)
    out = []
    for r in sctx.spec.get("features", []):
        if r["id"] not in t_:
            continue
        if r.get("section_class") == "cut" and (r.get("section") or r.get("section_true")) and not _axisym(r) and r.get("place"):
            out.append(f"{r['id']}: revolved cut row used as a depth occluder without place r_in 0, theta 0, footprint round (spec error, HDEP premise)")
    return out


def _depth_hidden(occ, cut, x, u, z):
    if x >= -TOL_Z:
        return False
    if any(_inside((u, z), P) for P in cut):   # (i)
        return True
    rs = math.hypot(x, u)
    for _rid, ps in occ:   # (ii)
        for q in ps:
            c = poly_chord(q, z)
            if c is not None and c[1] > abs(u) + TOL_Z and c[0] < rs - TOL_Z:
                return True
    for _rid, fp, z0, z1 in getattr(occ, "outlines", ()):   # (iv) 2.L L3: closed outline of a cut prism row
        if z0 - TOL_Z <= z <= z1 + TOL_Z:
            c = _fp_chord(fp, u)
            if c is not None and c[1] >= -TOL_Z and x <= c[0] + TOL_Z:
                return True
    return False


def _fp_front_x(fp, u):
    """Front-most depth of footprint polygon fp on the line u = const. fp is the stack's plan footprint in the view frame
    (first coordinate the drawn horizontal u, second the depth, larger toward the viewer; plan_footprint of the stack
    place record). None when the line misses it."""
    xs = []
    n = len(fp)
    for i in range(n):
        (u0, y0), (u1, y1) = fp[i], fp[(i + 1) % n]
        if abs(u1 - u0) <= 1e-12:
            if abs(u - u0) <= 1e-9:
                xs += [y0, y1]
            continue
        if min(u0, u1) - 1e-9 <= u <= max(u0, u1) + 1e-9:
            xs.append(y0 + (y1 - y0) * (u - u0) / (u1 - u0))
    return max(xs) if xs else None


def _strut_xyz(sctx, pose, row):
    import check_stack as _cs
    names = ((sctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    e = row.get("ends") or {}
    if not e.get("top") or not e.get("bottom"):
        return None
    return [(float(_cs.eval_expr(str(e[k][0]), sctx.P, names)), float(_cs.eval_expr(str(e[k][1]), sctx.P, names)),
             _z_S_expr(sctx, pose, str(e[k][2]))) for k in ("top", "bottom")]


def _breaks(f, a, b, step):
    """Parameter values in (a, b) where the boolean f changes, refined by bisection to 1e-4 of the step."""
    n = max(2, int(math.ceil((b - a) / step)))
    ts = [a + (b - a) * k / n for k in range(n + 1)]
    vs = [f(t) for t in ts]
    out = []
    for k in range(n):
        if vs[k] != vs[k + 1]:
            lo, hi = ts[k], ts[k + 1]
            for _ in range(30):
                mid = (lo + hi) / 2
                if f(mid) == vs[k]:
                    lo = mid
                else:
                    hi = mid
                if hi - lo < step * 1e-4:
                    break
            out.append((lo + hi) / 2)
    return out


def _dedupe(bs, eps):
    """Sorted breakpoints with neighbours closer than eps merged (the first kept; the ends stay)."""
    out = []
    for v in bs:
        if out and abs(v - out[-1]) < eps:
            if v == bs[-1]:
                out[-1] = v
            continue
        out.append(v)
    return out


STRUT_HIDDEN_LS = (0, (10.0, 3.0))   # P9r3 (M1 s15r2 S6 F5): a strut's hidden run long-dashed, apart from the "--" of hidden
                                     # edges and the "oo" sleeve hatch it crosses (was "--")
STRUT_SPLIT = True   # P9r4 (Design Note 41 R1, M1 s15r3 S6 F1): each hidden run its own dashed Line2D from the break at the
                     # occluder face (HDPX-B3: False, the r4 form: one node-to-node copy dashed from the top node)


def strut_hidden_style(at_break):
    """Line style of a strut's hidden run: STRUT_HIDDEN_LS; a run that starts at a break with a visible run opens on its
    gap (dash offset = the dash length), so the solid run ends at the occluder face and the dashes start one gap later."""
    off, seq = STRUT_HIDDEN_LS
    return (seq[0], seq) if at_break else (off, seq)


def depth_split(sctx, ax, pose, cut):
    """Renderer of the depth convention: each beyond area artist and each stand-in strut Line2D in this section Axes is
    replaced by pieces split where the hidden state ((i) or (ii)) changes, each piece solid or dashed by its state
    (artist attribute _sc_depth = True / False for hidden / visible)."""
    rows = depth_rows(sctx.spec)
    if not rows:
        return
    occ = _Occ(depth_occluders(sctx, ax))
    if HDEP_OUTLINE_SPLIT:   # 2.L L3 clause (iv)
        occ.outlines = depth_outlines(sctx, ax, pose)
    t_ = tagged(ax)
    for r in rows:
        fid = r["id"]
        if fid not in t_:
            continue
        if r.get("kind") == "strut":
            xyz = _strut_xyz(sctx, pose, r)
            if xyz is None:
                continue
            (xa, ua, za), (xb, ub, zb) = xyz
            P3 = lambda t: (xa + (xb - xa) * t, ua + (ub - ua) * t, za + (zb - za) * t)  # noqa: E731
            hid = lambda t: _depth_hidden(occ, cut, *P3(t))  # noqa: E731
            L = math.dist((ua, za), (ub, zb))
            for a in [x for x in t_[fid] if isinstance(x, Line2D) and not getattr(x, "_sc_hidden_copy", False) and x.get_clip_path() is None]:
                if len(a.get_xdata()) != 2:
                    continue
                cuts_ = _dedupe([0.0] + _breaks(hid, 0.0, 1.0, HDEP_STEP / max(L, 1e-9)) + [1.0], 0.01 / max(L, 1e-9))
                hid_iv = [(t0, t1) for t0, t1 in zip(cuts_, cuts_[1:]) if hid((t0 + t1) / 2)]
                a._sc_depth = False
                if not hid_iv:
                    continue
                # one node-to-node centreline kept (the stand-in admission), clipped to its visible region; a dashed
                # hidden copy clipped to the hidden region (the render_occlusion form)
                du, dz = ub - ua, zb - za
                nn = math.hypot(du, dz) or 1.0
                pu, pz = -dz / nn * HDEP_BAND, du / nn * HDEP_BAND
                quads = []
                ex = HDEP_BAND / nn if STRUT_SPLIT else 0.0   # P9r4 (HDPX p1): a hidden node end takes the stroke cap
                for t0, t1 in hid_iv:
                    p0, p1 = P3(t0 - ex if t0 <= 1e-9 else t0), P3(t1 + ex if t1 >= 1.0 - 1e-9 else t1)
                    quads.append([[(p0[1] + pu, p0[2] + pz), (p1[1] + pu, p1[2] + pz), (p1[1] - pu, p1[2] - pz), (p0[1] - pu, p0[2] - pz)]])
                xs = [ua, ub] + [v[0] for q in quads for v in q[0]]
                ys = [za, zb] + [v[1] for q in quads for v in q[0]]
                box = (min(xs) - RENDER_MARGIN, max(xs) + RENDER_MARGIN, min(ys) - RENDER_MARGIN, max(ys) + RENDER_MARGIN)
                hidr, visr = region_split(quads, box)
                a._sc_depth_iv = hid_iv
                a.set_clip_path(region_path(visr), ax.transData)
                at = kids_at = None
                for t0, t1 in hid_iv:
                    if STRUT_SPLIT:   # P9r4 (Design Note 41 R1): one run per hidden interval, from its break with a
                        # visible run (the occluder face), dashes phased to open on the gap there
                        s0, s1 = (t1, t0) if t0 <= 1e-9 < 1.0 - t1 else (t0, t1)
                        p0, p1 = P3(s0), P3(s1)
                        xs_, ys_, ls_ = [p0[1], p1[1]], [p0[2], p1[2]], strut_hidden_style(s0 > 1e-9 and s0 < 1.0 - 1e-9)
                    elif at is not None:
                        break
                    else:   # pre-P9r4 form (STRUT_SPLIT False): one node-to-node copy, phase from the top node
                        xs_, ys_, ls_ = list(a.get_xdata()), list(a.get_ydata()), STRUT_HIDDEN_LS
                    cp = Line2D(xs_, ys_, color=a.get_color(), linewidth=a.get_linewidth(), linestyle=ls_, zorder=a.get_zorder())
                    cp._sc_hidden_copy = True
                    cp._sc_depth = True
                    cp._sc_depth_iv = hid_iv
                    draw(fid, cp, ax)
                    cp.set_clip_path(region_path(hidr), ax.transData)
                    kids = ax._children
                    kids.remove(cp)
                    kids_at = kids.index(a) + 1 if kids_at is None else kids_at + 1
                    kids.insert(kids_at, cp)
                    at = cp
            continue
        fp = plan_footprint(r, _feat(sctx, pose, fid))
        if not fp:
            continue
        for a in list(_area_artists(ax, fid)):
            if getattr(a, "_sc_hidden_copy", False):
                continue
            ps = [q for q in artist_polys(a) if len(q) >= 3]
            if len(ps) != 1:
                continue
            u0, u1, z0, z1 = bbox(ps)
            nz = HDEP_NZ
            zs_ = [z0 + (z1 - z0) * (k + 0.5) / nz for k in range(nz)]

            def col(u):
                x = _fp_front_x(fp, u)
                return tuple(x is not None and _depth_hidden(occ, cut, x, u, z) for z in zs_)
            ub = _dedupe([u0] + _breaks(col, u0, u1, HDEP_STEP) + [u1], 0.01)
            kw = {"fill": False, "edgecolor": a.get_edgecolor(), "linewidth": a.get_linewidth(), "zorder": a.get_zorder()}
            a.remove()
            for a_, b_ in zip(ub, ub[1:]):
                if b_ - a_ <= 1e-9:
                    continue
                um = (a_ + b_) / 2
                x = _fp_front_x(fp, um)

                def rowf(z):
                    return x is not None and _depth_hidden(occ, cut, x, um, z)
                zb = _dedupe([z0] + _breaks(rowf, z0, z1, HDEP_STEP) + [z1], 0.01)
                for c_, d_ in zip(zb, zb[1:]):
                    h = rowf((c_ + d_) / 2)
                    pc = Rectangle((a_, c_), b_ - a_, d_ - c_, linestyle="--" if h else "-", **kw)
                    pc._sc_depth = h
                    draw(fid, pc, ax)


# P9b (Topologist P9i-top 5, M1 s15r1 S6 F6): when a drawn strut node's C partner (or a one_body partner of it) has no
# drawn piece holding the node's projected point, the partner's edge through the node is drawn along the partner face
# (the node's z), from the partner's nearest drawn piece to the node, as sub-artist <partner>:beyond_edge (declared in the
# partner's sub_artists), split by the depth convention (a sample at u lies on the edge circle of radius r0, the |u| of
# the piece edge it starts from, at x = -sqrt(r0^2 - u^2)). Check (K7 C-pair converse, node form; NODE): each drawn strut
# node lies within TOL_Z of a drawn line of a partner, and that line meets a drawn piece of the partner within TOL_Z;
# a partner listed in a not_drawn entry is judged by its entry.
NODE_DRAW = True    # renderer (NODE-B: False, the r2 drawing)
NODE_CHECK = True   # NODE-PRE-Z: False


def _node_partners(spec, row):
    rows = {r["id"]: r for r in (spec or {}).get("features", [])}
    out = []
    for nb in row.get("neighbours") or []:
        if nb.get("class") == "C" and nb.get("id") in rows:
            out.append(nb["id"])
            for nb2 in rows[nb["id"]].get("neighbours") or []:
                if nb2.get("kind") == "one_body" and nb2.get("id") in rows:
                    out.append(nb2["id"])
    for r in rows.values():   # one_body declared on the other side
        for nb in r.get("neighbours") or []:
            if nb.get("kind") == "one_body" and nb.get("id") in out and r["id"] not in out:
                out.append(r["id"])
    return list(dict.fromkeys(out))


def _end_partners(sctx, pose, row, z):
    """Partners of a strut end at plotted z: the C partners (and their one_body rows) of the full spec whose stack z band
    at the pose holds z within TOL_Z (a row with no band is kept)."""
    top = sctx if getattr(sctx, "parent", None) is None else sctx.parent
    full = top.spec
    row = next((x for x in full.get("features", []) if x.get("id") == row["id"]), row)   # the full row (sub_spec filters neighbours)
    out = []
    for p in _node_partners(full, row):
        f = _feat(top, pose, p)
        if f.get("z_min") is None or f.get("z_max") is None or min(f["z_min"], f["z_max"]) - TOL_Z <= z <= max(f["z_min"], f["z_max"]) + TOL_Z:
            out.append(p)
    return out


def _strut_nodes(sctx, pose, row):
    xyz = _strut_xyz(sctx, pose, row)
    return [] if xyz is None else [("top", xyz[0]), ("bottom", xyz[1])]


def node_edges(sctx, ax, pose, cut):
    t_ = tagged(ax)
    rows = {r["id"]: r for r in sctx.spec.get("features", [])}
    occ = None
    for r in depth_rows(sctx.spec):
        if r.get("kind") != "strut" or r["id"] not in t_:
            continue
        for _end, (x, u, z) in _strut_nodes(sctx, pose, r):
            parts = _end_partners(sctx, pose, r, z)
            pcs = [q for p in parts for a in _area_artists(ax, p) for q in artist_polys(a) if len(q) >= 3]
            if any(_inside((u, z), q) or min_distance([(u, z)], q) <= TOL_Z for q in pcs):
                continue
            host = next((p for p in parts if p in rows and "beyond_edge" in (rows[p].get("sub_artists") or []) and _area_artists(ax, p)), None)
            if host is None:
                continue
            best = None
            for a in _area_artists(ax, host):
                for q in artist_polys(a):
                    c = poly_chord(q, z, tol=TOL_Z) if len(q) >= 3 else None
                    if c is None:
                        continue
                    for e in c:
                        if best is None or abs(e - u) < abs(best - u):
                            best = e
            if best is None:
                continue
            if occ is None:
                occ = _Occ(depth_occluders(sctx, ax))
                if HDEP_OUTLINE_SPLIT:   # 2.L L3 clause (iv)
                    occ.outlines = depth_outlines(sctx, ax, pose)
            r0 = abs(best)
            hid = lambda v: _depth_hidden(occ, cut, -math.sqrt(max(r0 * r0 - v * v, 0.0)), v, z)  # noqa: E731
            br = [best] + (_breaks(hid, min(best, u), max(best, u), HDEP_STEP) if best < u else _breaks(hid, min(best, u), max(best, u), HDEP_STEP)[::-1]) + [u]
            for a_, b_ in zip(br, br[1:]):
                h = hid((a_ + b_) / 2)
                ln = Line2D([a_, b_], [z, z], color="k", linewidth=1, linestyle="--" if h else "-")
                ln._sc_depth = h
                draw(f"{host}:beyond_edge", ln, ax)


def node_issues(ctx, ax, pose):
    """NODE check (see node_edges)."""
    if not NODE_CHECK or ctx.view not in SECTION_VIEWS:
        return []
    out = []
    t_ = tagged(ax)
    nd = {i for e in ((ctx if getattr(ctx, "parent", None) is None else ctx.parent).spec.get("not_drawn") or []) if isinstance(e, dict) for i in (e.get("rows") or [])}
    for r in depth_rows(ctx.spec):
        if r.get("kind") != "strut" or r["id"] not in t_:
            continue
        for end, (x, u, z) in _strut_nodes(ctx, pose, r):
            parts = [p for p in _end_partners(ctx, pose, r, z) if p not in nd]   # a not_drawn partner is judged by its entry
            if not parts or not any(g == p or g.startswith(p + ":") for p in parts for g in t_):
                continue   # no partner of this end drawn in this Axes (band convention or not_drawn): judged by its entry
            pcs = [q for p in parts for a in _area_artists(ax, p) for q in artist_polys(a) if len(q) >= 3]
            ok = any(min_distance([(u, z)], q) <= TOL_Z for q in pcs)
            if not ok:
                for p in parts:
                    for g, arts in t_.items():
                        if not (g == p or g.startswith(p + ":")):
                            continue
                        for a in arts:
                            if not isinstance(a, Line2D):
                                continue
                            ln = [tuple(v) for v in artist_polys(a)[0]]
                            if len(ln) >= 2 and min_distance([(u, z)], ln) <= TOL_Z and any(
                                    min_distance([v], q) <= TOL_Z for v in (ln[0], ln[-1]) for q in pcs):
                                ok = True
                if not ok:
                    # a line that reaches the node through a chain of partner lines: the far end on a piece
                    segs = sorted((min(v[0] for v in ln), max(v[0] for v in ln)) for p in parts for a in t_.get(p + ":beyond_edge", [])
                                  if isinstance(a, Line2D) for ln in [[tuple(v) for v in artist_polys(a)[0]]]
                                  if len(ln) == 2 and abs(ln[0][1] - z) <= TOL_Z and abs(ln[1][1] - z) <= TOL_Z)
                    run = []   # contiguous runs of the partner-edge pieces along the face at z
                    for a_, b_ in segs:
                        if run and a_ <= run[-1][1] + TOL_Z:
                            run[-1] = (run[-1][0], max(run[-1][1], b_))
                        else:
                            run.append((a_, b_))
                    ok = any(lo - TOL_Z <= u <= hi + TOL_Z and any(min_distance([(e_, z)], q) <= TOL_Z for e_ in (lo, hi) for q in pcs)
                             for lo, hi in run)
            if not ok:
                dist = min((min_distance([(u, z)], q) for q in pcs), default=math.inf)
                out.append(f"{pose}/{r['id']}: {end} node ({u:.2f}, {z:.2f}) lies {dist:.2f} from the drawn ink of its partner(s) "
                           f"{', '.join(parts)} and no partner line reaches it (K7 C-pair converse, node form, NODE)")
    return out


def depth_issues(ctx, ax, pose):
    """K8 check of the depth convention: every drawn piece of a beyond row or stand-in strut in a section Axes (no
    render_occlusion clip, no hidden copy) is dashed exactly where (i) or (ii) hides its samples: a hidden sample drawn
    solid, or a visible one drawn dashed, is refused (one issue per row and kind)."""
    if not HDEP_CHECK or ctx.view not in SECTION_VIEWS:
        return []
    sctx = ctx
    rows = depth_rows(sctx.spec)
    if not rows:
        return []
    out = depth_premise_issues(sctx, ax)
    cut = _cut_polys(sctx, ax)
    occ = _Occ(depth_occluders(sctx, ax))
    if HDEP_OUTLINE_CHECK:   # 2.L L3 clause (iv)
        occ.outlines = depth_outlines(sctx, ax, pose)
    t_ = tagged(ax)
    for r in rows:
        fid = r["id"]
        arts = [a for a in t_.get(fid, []) if not getattr(a, "_sc_hidden_copy", False)
                and isinstance(a, (Line2D, Patch)) and not isinstance(a, FancyArrowPatch)]
        if not arts:
            continue
        bad = {}
        if r.get("kind") == "strut":
            xyz = _strut_xyz(sctx, pose, r)
            if xyz is None:
                out.append(f"{pose}/{fid}: stand-in strut with no ends in a section Axes (spec error, HDEP premise)")
                continue
            (xa, ua, za), (xb, ub, zb) = xyz
            lines = [a for a in t_.get(fid, []) if isinstance(a, Line2D)]
            sol = [a for a in lines if not getattr(a, "_sc_hidden_copy", False)]
            dsh = [a for a in lines if getattr(a, "_sc_hidden_copy", False) and a.get_linestyle() not in ("-", "solid")]
            if not sol:
                continue
            (p0u, p1u), (p0z, p1z) = sol[0].get_xdata(), sol[0].get_ydata()
            n = max(2, int(math.dist((p0u, p0z), (p1u, p1z)) / HDEP_STEP))

            def shown(a, uu, zz):
                cp_ = a.get_clip_path()
                if cp_ is None:
                    return True
                q = ax.transData.transform([(uu, zz)])[0]
                return bool(cp_.get_fully_transformed_path().contains_point(q))
            for k in range(1, n):
                uu, zz = p0u + (p1u - p0u) * k / n, p0z + (p1z - p0z) * k / n
                t = ((uu - ua) * (ub - ua) + (zz - za) * (zb - za)) / max((ub - ua) ** 2 + (zb - za) ** 2, 1e-12)
                h = _depth_hidden(occ, cut, xa + (xb - xa) * t, uu, zz)
                d_shown = any(shown(a, uu, zz) for a in dsh)
                s_shown = any(shown(a, uu, zz) and a.get_linestyle() in ("-", "solid") for a in sol)
                dashed = d_shown and not s_shown
                if h != dashed:
                    kind = "hidden drawn solid" if h else "visible drawn dashed"
                    bad.setdefault(kind, []).append((uu, zz))
        else:
            fp = plan_footprint(r, _feat(sctx, pose, fid))
            if not fp:
                out.append(f"{pose}/{fid}: beyond row with no plan footprint in a section Axes (spec error, HDEP premise)")
                continue
            pieces_ = [a for a in t_.get(fid, []) if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch)
                       and not getattr(a, "_sc_hidden_copy", False)]

            def in_clip(a, uu, zz):
                cp_ = a.get_clip_path()
                if cp_ is None:
                    return True
                q = ax.transData.transform([(uu, zz)])[0]
                return bool(cp_.get_fully_transformed_path().contains_point(q))
            for a in pieces_:
                dashed = a.get_linestyle() not in ("-", "solid")
                for (uu, zz) in _cover_samples(a):
                    if not in_clip(a, uu, zz):
                        continue   # (iii): the render_occlusion hidden copy holds this sample (TP1.4-4 judges it)
                    x = _fp_front_x(fp, uu)
                    h = x is not None and _depth_hidden(occ, cut, x, uu, zz)
                    if h != dashed:
                        kind = "hidden drawn solid" if h else "visible drawn dashed"
                        bad.setdefault(kind, []).append((uu, zz))
        for kind, pts in sorted(bad.items()):
            us = [p[0] for p in pts]
            zs = [p[1] for p in pts]
            out.append(f"{pose}/{fid}: {len(pts)} sample(s) {kind}, u {min(us):.2f} to {max(us):.2f}, z {min(zs):.2f} to {max(zs):.2f} "
                       f"(section convention (3) by depth, HDEP)")
    return out


# ---------------------------------------------------------------- P9r4: strut hidden run in pixels (Design Note 41 R1)
# M1 s15r3 S6 F1 (class repeat of s15r2 S6 F5): the 90-150 strut read solid across the outer barrel cut wall to its
# hidden node. HDEP reads samples on the centreline against the clip regions; this check reads the saved pixels. Per
# stand-in strut drawn in a section Axes, the strut's artists are rendered alone at the figure dpi and every ink pixel
# within the stroke width of the centreline is projected onto it (parameter t, node to node). The hidden intervals are
# recomputed from the depth rule (_depth_hidden on the centreline, as depth_split). (p1) No pixel of a solid strut
# artist (any Line2D of the row with a solid style, renderer copies included) projects into a hidden interval more than
# HDPX_TOL_PX past its ends. (p2) Where a hidden interval meets a visible run (the occluder face), the first
# HDPX_GAP_PX along the hidden side past HDPX_TOL_PX carry no strut ink: the split reads at the face.
HDPX_CHECK = True    # HDPX-PRE-Z: False
HDPX_TOL_PX = 1.5    # px: stroke end and antialias band at a break
HDPX_INK = 64        # alpha (0 to 255) above which a pixel is ink
HDPX_GAP_PX = 3.0    # px of the opening gap read past HDPX_TOL_PX (the gap is 3 pt = 6.25 px at 150 dpi)


def _render_alone(fig, arts):
    """RGBA buffer (rows top down) of the given artists alone on a transparent canvas at the figure size and dpi."""
    from matplotlib.backends.backend_agg import RendererAgg
    fig.draw_without_rendering()
    w, h = int(round(fig.bbox.width)), int(round(fig.bbox.height))
    rnd = RendererAgg(w, h, fig.dpi)
    for a in arts:
        if a.get_visible():
            a.draw(rnd)
    return np.asarray(rnd.buffer_rgba())


def strut_px_issues(ctx, ax, pose):
    """HDPX check (see the block comment)."""
    if not HDPX_CHECK or ctx.view not in SECTION_VIEWS or ctx.stack is None:
        return []
    t_ = tagged(ax)
    rows = [r for r in depth_rows(ctx.spec) if r.get("kind") == "strut" and any(isinstance(a, Line2D) for a in t_.get(r["id"], []))]
    if not rows:
        return []
    cut, occ = _cut_polys(ctx, ax), _Occ(depth_occluders(ctx, ax))
    if HDEP_OUTLINE_CHECK:   # 2.L L3 clause (iv)
        occ.outlines = depth_outlines(ctx, ax, pose)
    fig = ax.figure
    out = []
    for r in rows:
        fid = r["id"]
        xyz = _strut_xyz(ctx, pose, r)
        if xyz is None:
            continue
        (xa, ua, za), (xb, ub, zb) = xyz
        P3 = lambda t: (xa + (xb - xa) * t, ua + (ub - ua) * t, za + (zb - za) * t)  # noqa: E731
        hid = lambda t: _depth_hidden(occ, cut, *P3(t))  # noqa: E731
        L = math.dist((ua, za), (ub, zb))
        cuts_ = _dedupe([0.0] + _breaks(hid, 0.0, 1.0, HDEP_STEP / max(L, 1e-9)) + [1.0], 0.01 / max(L, 1e-9))
        hid_iv = [(t0, t1) for t0, t1 in zip(cuts_, cuts_[1:]) if hid((t0 + t1) / 2)]
        if not hid_iv:
            continue
        lines = [a for a in t_.get(fid, []) if isinstance(a, Line2D)]
        sol = [a for a in lines if a.get_linestyle() in SOLID_STYLES]
        img_s = _render_alone(fig, sol)
        img_a = _render_alone(fig, lines)
        H = img_s.shape[0]
        A = np.array(ax.transData.transform((ua, za)))
        B = np.array(ax.transData.transform((ub, zb)))
        d = B - A
        Lpx = float(np.hypot(*d))
        if Lpx < 1e-9:
            continue
        e = d / Lpx
        nrm = np.array([-e[1], e[0]])
        half = max(float(a.get_linewidth()) for a in lines) * fig.dpi / 72.0 / 2.0 + 1.0
        # (p1) solid pixels on a hidden interval
        ys_, xs_ = np.nonzero(img_s[:, :, 3] > HDPX_INK)
        bad = []
        if len(xs_):
            pc = np.stack([xs_ + 0.5, H - (ys_ + 0.5)], axis=1) - A
            s_ = pc @ e
            dn = np.abs(pc @ nrm)
            for (t0, t1) in hid_iv:
                lo = t0 * Lpx + (HDPX_TOL_PX if t0 > 1e-9 else -half)
                hi = t1 * Lpx - (HDPX_TOL_PX if t1 < 1.0 - 1e-9 else -half)
                m = (s_ > lo) & (s_ < hi) & (dn <= half)
                bad += [tuple(ax.transData.inverted().transform((xs_[k] + 0.5, H - (ys_[k] + 0.5)))) for k in np.nonzero(m)[0]]
        if bad:
            us = [p[0] for p in bad]
            zs = [p[1] for p in bad]
            out.append(f"{pose}/{fid}: {len(bad)} solid strut pixel(s) on the hidden run, u {min(us):.2f} to {max(us):.2f}, "
                       f"z {min(zs):.2f} to {max(zs):.2f} (section convention (3) by depth, pixel form, HDPX)")
        # (p2) the hidden run opens on a gap at a break with a visible run
        for (t0, t1) in hid_iv:
            for tb, sgn in ((t0, 1.0), (t1, -1.0)):
                if not (1e-9 < tb < 1.0 - 1e-9):
                    continue
                ink = []
                k = 0.0
                while k <= HDPX_GAP_PX + 1e-9:
                    q = A + e * (tb * Lpx + sgn * (HDPX_TOL_PX + k))
                    c_, r_ = int(math.floor(q[0])), int(math.floor(H - q[1]))
                    if 0 <= r_ < H and 0 <= c_ < img_a.shape[1] and img_a[r_, c_, 3] > HDPX_INK:
                        ink.append(HDPX_TOL_PX + k)
                    k += 0.5
                if ink:
                    pu, pz = P3(tb)[1], P3(tb)[2]
                    out.append(f"{pose}/{fid}: hidden run opens on ink at its break (u {pu:.2f}, z {pz:.2f}), {min(ink):.1f} to "
                               f"{max(ink):.1f} px past it: no gap at the occluder face (section convention (3) by depth, pixel form, HDPX)")
    return out


# ---------------------------------------------------------------- P9r4: side-view stacking by depth (Design Note 41 R2)
# M1 s15r3 S1 F1: at start the stabilizer ring (r 165, front surface at y = -sqrt(165^2 - x^2) <= 0) ran under the
# grey fill of the lift motors (round footprint, front y >= 72.80) and read cut short at x +-146 in that pose only.
# Renderer (side_restack, side views drawn by script): for every solid area artist T and every opaque fill O of another
# row drawn above it, overlapping by more than TOL_AREA, where T is nearer than O over the x overlap (front depth from
# the pose's placed footprint: a round footprint at y_c - sqrt(R^2 - (x - x_c)^2), any other at its depth band low end;
# scope: T and O in relative motion (spec moves differs), the pairs whose overlap, and so whose drawn extent, changes by pose;
# viewer at -Y, so a smaller y is nearer, as _hidden_by_nearer), O keeps its style outside T's pieces (clip), a dashed
# unfilled copy of O draws its hidden edges inside them, and T is drawn on top of O. Check (SIDEXT, K8 on a side view
# with more than one pose figure): a row whose projected x band is equal in every pose that draws it has its visible
# drawn x extent equal in each of them within TOL_Z; a drawn edge sample is visible when it lies inside its artist's
# drawn region and under no opaque fill of another row drawn above it (strictly, edge depth > TOL_Z).
SIDE_RESTACK = True   # renderer (SIDEXT-B: False, the r13 drawing)
SIDEXT_CHECK = True   # SIDEXT-PRE-Z: False
SIDEXT_STEP = 0.5     # mm: edge sample step
SIDE_FRONT_N = 24     # x samples over the overlap of two bodies


def side_front(spec_row, feat, x):
    """Front depth (y, viewer at -Y) of a placed row at x in a side view, or None when the row has no depth."""
    pl = (feat or {}).get("place") or {}
    if (spec_row.get("place") or {}).get("footprint") == "round" and pl.get("x") and pl.get("y"):
        xc, R = (pl["x"][0] + pl["x"][1]) / 2, (pl["x"][1] - pl["x"][0]) / 2
        yc = (pl["y"][0] + pl["y"][1]) / 2
        return yc - math.sqrt(max(R * R - (x - xc) ** 2, 0.0))
    d = (feat or {}).get("depth")
    return min(d) if d else None


def _nearer(rt, ft, ro, fo, lo, hi, n=SIDE_FRONT_N):
    """True when row rt (feature ft) is nearer than ro (fo) at every x sample over [lo, hi]."""
    if hi <= lo:
        return False
    for k in range(n):
        x = lo + (hi - lo) * (k + 0.5) / n
        a, b = side_front(rt, ft, x), side_front(ro, fo, x)
        if a is None or b is None or not (a < b - TOL_Z):
            return False
    return True


def side_restack(spec, ax, feats):
    """Renderer (see the block comment). Returns {O gid: [T gids]} of the splits made."""
    if not SIDE_RESTACK:
        return {}
    rows = {r["id"]: r for r in spec.get("features", [])}
    t_ = tagged(ax)
    rank = _rank(ax)
    out = {}
    for og, oarts in list(t_.items()):
        if og not in rows or og not in feats:
            continue
        for o in list(oarts):
            if not isinstance(o, Patch) or isinstance(o, FancyArrowPatch) or getattr(o, "_sc_hidden_copy", False) \
                    or o.get_clip_path() is not None or not is_opaque(o):
                continue
            oq = [q for q in artist_polys(o) if len(q) >= 3]
            ro_ = rank.get(id(o))
            hits = []
            for tg, tarts in t_.items():
                if tg == og or tg not in rows or tg not in feats or rows[tg].get("reference") or rows[tg].get("kind") in NO_AREA_KINDS:
                    continue
                if bool(rows[tg].get("moves")) == bool(rows[og].get("moves")):
                    continue   # scope: a pair in relative motion (the overlap, and so the drawn extent, changes by pose)
                for a in tarts:
                    if not isinstance(a, Patch) or isinstance(a, FancyArrowPatch) or getattr(a, "_sc_hidden_copy", False) \
                            or not _solid(a) or rank.get(id(a)) is None or ro_ is None or rank[id(a)] >= ro_:
                        continue
                    for p in artist_polys(a):
                        if len(p) < 3 or not any(overlap_area(p, q) > TOL_AREA for q in oq):
                            continue
                        lo = max(min(v[0] for v in p), min(v[0] for q in oq for v in q))
                        hi = min(max(v[0] for v in p), max(v[0] for q in oq for v in q))
                        if _nearer(rows[tg], feats[tg], rows[og], feats[og], lo, hi):
                            hits.append((tg, a, p))
            if not hits:
                continue
            x0, x1, y0, y1 = bbox(oq + [p for _, _, p in hits])
            hid, vis = region_split([[p] for _, _, p in hits], (x0 - RENDER_MARGIN, x1 + RENDER_MARGIN, y0 - RENDER_MARGIN, y1 + RENDER_MARGIN))
            cp = _patch_copy(o)
            cp.set_edgecolor(o.get_edgecolor())
            cp.set_linewidth(o.get_linewidth())
            cp.set_linestyle("--")
            cp.set_fill(False)
            cp.set_hatch(None)
            cp.set_zorder(o.get_zorder())
            cp._sc_hidden_copy = True
            o.set_clip_path(region_path(vis), ax.transData)
            draw(og, cp, ax)
            cp.set_clip_path(region_path(hid), ax.transData)
            kids = ax._children
            kids.remove(cp)
            kids.insert(kids.index(o) + 1, cp)
            for tg, a, _p in hits:   # the nearer part on top: drawn after O and its copy, at O's zorder at least
                if a.get_zorder() < o.get_zorder():
                    a.set_zorder(o.get_zorder())
                kids.remove(a)
                kids.insert(kids.index(cp) + 1, a)
            out.setdefault(og, []).extend(sorted({tg for tg, _, _ in hits}))
            rank = _rank(ax)
    return out


def _edge_samples(a, step=SIDEXT_STEP):
    out = []
    for q in artist_polys(a):
        ring = list(q) + ([q[0]] if len(q) >= 3 else [])
        for (x0, y0), (x1, y1) in zip(ring, ring[1:]):
            k = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
            out += [(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k) for i in range(k + 1)]
    return out


def side_visible_extent(ax, fid):
    """(x_min, x_max) of the visible drawn edge samples of row fid in ax (renderer copies included), or None."""
    t_ = tagged(ax)
    rank = _rank(ax)
    opq = [(o, [q for q in artist_polys(o) if len(q) >= 3]) for g, arts in t_.items() if g != fid and not g.startswith(fid + ":")
           for o in arts if isinstance(o, Patch) and is_opaque(o)]
    xs = []
    for a in t_.get(fid, []):
        if not isinstance(a, (Patch, Line2D)) or isinstance(a, FancyArrowPatch) or not a.get_visible():
            continue
        reg = drawn_region(a)
        ra = rank.get(id(a))
        above = [(o, qs, drawn_region(o)) for o, qs in opq if rank.get(id(o)) is not None and ra is not None and rank[id(o)] > ra]
        for p in (_edge_samples(a) if isinstance(a, Patch) else _stroke_samples(a, SIDEXT_STEP)):
            if reg is not None and not reg.contains(p):
                continue
            if any((ro is None or ro.contains(p)) and any(_inside(p, q) and _edge_depth(p, [q]) > TOL_Z for q in qs) for o, qs, ro in above):
                continue
            xs.append(p[0])
    return (min(xs), max(xs)) if xs else None



# ======================================================================== side hidden lines by depth (2.R R4)
# 2.R R4 (S1 M1 r15 F1, orchestrator A.4 (E); section convention (3) by depth in a side view). The spec lists the rows whose
# crossings are drawn by depth (spec field side_hidden_rows: the six hanger struts and descent arm b in S1). For a listed
# row L and every other drawn row O whose closed outlines overlap L's in the view, the front depth (viewer at -Y, a
# smaller y is nearer) of each at a point (x, z) of the overlap is: a strut (kind strut with ends) the near surface of its
# tube, the horizontal section of the cylinder at z (an ellipse about the axis point, semi-axes R / |u_z| along the axis
# plan direction and R across it); any other row side_front (a round footprint its circle front, else its depth band low
# end). Renderer (side_hidden_render): the overlap, grown by SIDEHID_MARGIN, is cut in SIDEHID_COL columns sampled every
# SIDEHID_COL in z; where O is nearer by more than SIDEHID_TOL the cell is hidden for L, where L is nearer it is hidden
# for O. Each solid patch of a row with hidden cells keeps its style outside them (clip) and a dashed unfilled copy draws
# its edges inside them (the side_restack form). Check (SIDEHID, K8 side): every edge sample of a solid or dashed patch of
# L or O inside both closed outlines, whose depth order is the same over the SIDEHID_PROBE neighbourhood, is drawn solid
# where its row is nearer and dashed where it is farther; a farther sample drawn solid or a nearer one drawn dashed is an
# issue (one per pose, pair and kind).

SIDE_HIDDEN = True       # renderer; False is the pre-R4 drawing (SIDEHID-B)
SIDEHID_CHECK = True     # check; False deletes it (SIDEHID-PRE)
SIDEHID_COL = 1.0        # mm: column width and z sample step of the renderer cells
SIDEHID_MARGIN = 1.5     # mm: the overlap is grown by this before it is cut in cells (a row's own edge lies inside)
SIDEHID_TOL = 0.5        # mm: depth difference below which neither row hides the other
SIDEHID_PROBE = 2.5      # mm: neighbourhood over which the check needs one depth order
SIDEHID_STEP = 1.0       # mm: check edge sample step


def _sh_strut(P, names, row, feat):
    """(T, B, R) of a strut row in a side view: top and bottom node points (x, y, z_S) and the tube radius, or None."""
    import check_stack as _cs
    e = row.get("ends") or {}
    if row.get("kind") != "strut" or not e.get("top") or not e.get("bottom") or "z_min" not in (feat or {}):
        return None
    ev = lambda s: float(_cs.eval_expr(str(s), P, names))  # noqa: E731
    T = (ev(e["top"][0]), ev(e["top"][1]), float(feat["z_max"]))
    B = (ev(e["bottom"][0]), ev(e["bottom"][1]), float(feat["z_min"]))
    return T, B, P.get("hanger.strut_od") / 2


def _sh_strut_front(sg, x, z):
    (xt, yt, zt), (xb, yb, zb), R = sg
    t = min(1.0, max(0.0, (zt - z) / (zt - zb))) if abs(zt - zb) > 1e-9 else 0.0
    cx, cy = xt + (xb - xt) * t, yt + (yb - yt) * t
    d = (xb - xt, yb - yt, zb - zt)
    L = math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2)
    hl = math.hypot(d[0], d[1])
    if hl < 1e-9:
        return cy - R
    hx, hy = d[0] / hl, d[1] / hl
    A, Bm = R / max(abs(d[2]) / L, 1e-9), R
    a1, b1 = A * hx, -Bm * hy
    K = math.hypot(a1, b1)
    dl = math.atan2(b1, a1)
    s = min(1.0, max(-1.0, (x - cx) / K)) if K > 1e-12 else 0.0
    ys = []
    for sg_ in (1, -1):
        ph = dl + sg_ * math.acos(s)
        ys.append(cy + A * math.cos(ph) * hy + Bm * math.sin(ph) * hx)
    return min(ys)


def _sh_front_fn(P, names, row, feat):
    sg = _sh_strut(P, names, row, feat)
    if sg is not None:
        return lambda x, z: _sh_strut_front(sg, x, z)
    return lambda x, z: side_front(row, feat, x)


def _sh_patches(ax, fid):
    """Solid or dashed closed patches drawn under row fid (renderer hidden copies excluded)."""
    out = []
    for g, arts in tagged(ax).items():
        if g != fid and not g.startswith(fid + ":"):
            continue
        for a in arts:
            if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch) and not getattr(a, "_sc_hidden_copy", False) and a.get_visible():
                out.append(a)
    return out


def _sh_grow(q, m):
    """Convex piece offset outward by m (each edge line moved out by m, adjacent lines intersected; a corner sharper than
    SIDEHID_MITER is mitred at m x SIDEHID_MITER)."""
    q = ccw([tuple(v) for v in q])
    n = len(q)
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = q[i], q[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        if L < 1e-12:
            continue
        nx, ny = dy / L, -dx / L   # outward normal of a counter-clockwise ring
        lines.append(((x0 + nx * m, y0 + ny * m), (dx / L, dy / L)))
    out = []
    k = len(lines)
    for i in range(k):
        (p0, d0), (p1, d1) = lines[i - 1], lines[i]
        den = d0[0] * d1[1] - d0[1] * d1[0]
        if abs(den) < 1e-12:
            out.append(p1)
            continue
        t = ((p1[0] - p0[0]) * d1[1] - (p1[1] - p0[1]) * d1[0]) / den
        v = (p0[0] + d0[0] * t, p0[1] + d0[1] * t)
        if math.dist(v, p1) > m * SIDEHID_MITER:
            v = (p1[0] - d1[0] * m, p1[1] - d1[1] * m)
        out.append(v)
    return out


SIDEHID_MITER = 4.0


def _sh_pairs(spec, ax, feats):
    """[(L id, O id)] with overlapping closed outlines in ax, L in side_hidden_rows, O any other drawn area row."""
    rows = {r["id"]: r for r in spec.get("features", [])}
    listed = [i for i in spec.get("side_hidden_rows") or [] if i in feats and i in rows]
    others = [g for g in tagged(ax) if g in rows and g in feats and not rows[g].get("reference") and rows[g].get("kind") not in NO_AREA_KINDS]
    polys = {g: [q for a in _sh_patches(ax, g) for q in artist_polys(a) if len(q) >= 3] for g in set(listed) | set(others)}
    out = []
    for L in listed:
        for O in others:
            if O == L or (O in listed and listed.index(O) < listed.index(L)):
                continue
            if any(overlap_area(p, q) > TOL_AREA for p in polys[L] for q in polys[O]):
                out.append((L, O))
    return out, rows, polys


def side_hidden_cells(spec, ax, feats, P, names):
    """{row id: [cell rectangles hidden for it]} over the listed pairs (see the block comment)."""
    pairs, rows, polys = _sh_pairs(spec, ax, feats)
    hid = {}
    for L, O in pairs:
        fL, fO = _sh_front_fn(P, names, rows[L], feats[L]), _sh_front_fn(P, names, rows[O], feats[O])
        for p in polys[L]:
            for q in polys[O]:
                if overlap_area(p, q) <= TOL_AREA:
                    continue
                ov = clip(_sh_grow(p, SIDEHID_MARGIN), _sh_grow(q, SIDEHID_MARGIN))
                if len(ov) < 3:
                    continue
                x0, x1 = min(v[0] for v in ov), max(v[0] for v in ov)
                w = SIDEHID_COL
                n = max(1, int(math.ceil((x1 - x0) / w)))
                for k in range(n):
                    xa, xb = x0 + k * w, min(x1, x0 + (k + 1) * w)
                    xm = (xa + xb) / 2
                    zs = _vertical_cut(ov, xm)
                    if zs is None:
                        continue
                    za, zb = zs
                    m = max(1, int(math.ceil((zb - za) / w)))
                    run, start = None, za
                    for j in range(m + 1):
                        z = za + (zb - za) * min(j, m) / m if j < m else zb
                        zc = za + (zb - za) * (j + 0.5) / m if j < m else None
                        st = None
                        if zc is not None:
                            dL, dO = fL(xm, zc), fO(xm, zc)
                            st = None if dL is None or dO is None or abs(dL - dO) <= SIDEHID_TOL else (O if dL < dO else L)
                        if st != run or j == m:
                            if run is not None:
                                hid.setdefault(run, []).append([(xa, start), (xb, start), (xb, z), (xa, z)])
                            run, start = st, z
    return hid


def _vertical_cut(poly, x):
    zs = []
    n = len(poly)
    for i in range(n):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % n]
        if (x0 - x) * (x1 - x) <= 0 and abs(x1 - x0) > 1e-12:
            zs.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
        elif abs(x1 - x0) <= 1e-12 and abs(x0 - x) < 1e-12:
            zs += [y0, y1]
    return (min(zs), max(zs)) if len(zs) >= 2 else None


def side_hidden_render(spec, ax, feats, P, names):
    """Renderer (see the block comment). Returns {row id: number of patches split}."""
    if not SIDE_HIDDEN or not spec.get("side_hidden_rows"):
        return {}
    hid = side_hidden_cells(spec, ax, feats, P, names)
    out = {}
    for fid, cells in hid.items():
        for o in _sh_patches(ax, fid):
            if not _solid(o):
                continue
            oq = [q for q in artist_polys(o) if len(q) >= 3]
            mine = [c for c in cells if any(overlap_area(c, q) > 0 for q in oq)]
            if not mine:
                continue
            x0, x1, y0, y1 = bbox(oq + mine)
            box = (x0 - RENDER_MARGIN, x1 + RENDER_MARGIN, y0 - RENDER_MARGIN, y1 + RENDER_MARGIN)
            h, v = region_split([[c] for c in mine], box)
            old = drawn_region(o)
            if old is not None:   # a side_restack clip already on the patch: both regions cut by it
                op = [list(map(tuple, q)) for q in old.polys] + [list(t) for t in old.traps]
                h = [r for t in h for c in op for r in [clip(t, c)] if len(r) >= 3]
                v = [r for t in v for c in op for r in [clip(t, c)] if len(r) >= 3]
            cp = _patch_copy(o)
            cp.set_edgecolor(o.get_edgecolor())
            cp.set_linewidth(o.get_linewidth())
            cp.set_linestyle("--")
            cp.set_fill(False)
            cp.set_hatch(None)
            cp.set_zorder(o.get_zorder())
            cp._sc_hidden_copy = True
            o.set_clip_path(region_path(v), ax.transData)
            draw(o.get_gid(), cp, ax)
            cp.set_clip_path(region_path(h), ax.transData)
            kids = ax._children
            kids.remove(cp)
            kids.insert(kids.index(o) + 1, cp)
            out[fid] = out.get(fid, 0) + 1
    return out


def side_hidden_issues(ctx, ax, pose):
    """SIDEHID check (see the block comment) on one side figure, on a drawing of record (a figure built by a sketch
    script, ctx.script_paths set, as the text rules (i)): a fixture figure drawn without the renderer is a plant for
    another rule (R4 selection: K8-Z5, K8-B15 to B28 fired on the builders' S1 drawing)."""
    sp_ = getattr(ctx, "script_paths", None) or getattr(getattr(ctx, "parent", None), "script_paths", None)
    if not SIDEHID_CHECK or not sp_ or ctx.view not in SIDE_VIEWS or ctx.stack is None or not ctx.spec.get("side_hidden_rows"):
        return []
    pv = ctx.stack["poses"].get(pose) or {}
    feats, names = pv.get("features") or {}, pv.get("vars_z_A") or {}
    pairs, rows, polys = _sh_pairs(ctx.spec, ax, feats)
    out = []
    t_ = tagged(ax)

    def drawn_state(fid, p):
        sol = dsh = False
        for g, arts in t_.items():
            if g != fid and not g.startswith(fid + ":"):
                continue
            for a in arts:
                if not isinstance(a, Patch) or isinstance(a, FancyArrowPatch) or not a.get_visible():
                    continue
                reg = drawn_region(a)
                if reg is not None and not reg.contains(p):
                    continue
                if not any(_pt_in_or_on(p, q) for q in artist_polys(a) if len(q) >= 3):
                    continue
                if _solid(a):
                    sol = True
                else:
                    dsh = True
        return sol, dsh
    partners = {}
    for L, O in pairs:
        partners.setdefault(L, set()).add(O)
        partners.setdefault(O, set()).add(L)
    front = {g: _sh_front_fn(ctx.P, names, rows[g], feats[g]) for g in partners}
    for me in sorted(partners):
        bad = {"hidden drawn solid": [], "visible drawn dashed": []}
        for a in _sh_patches(ax, me):
            if getattr(a, "_sc_hidden_copy", False):
                continue
            for p in _edge_samples(a, SIDEHID_STEP):
                hidden_by, clear, unsure = [], 0, False
                for o in partners[me]:
                    if not any(_pt_in_or_on(p, q) for q in polys[o]):
                        if any(min(_pt_seg(p, u, v) for u, v in _edges(q)) < SIDEHID_PROBE for q in polys[o]):
                            unsure = True   # within the renderer margin of a partner from outside
                            break
                        continue
                    if _near_edge(p, polys[o], SIDEHID_PROBE):
                        unsure = True
                        break
                    ords = set()
                    for dx, dz in ((0, 0), (SIDEHID_PROBE, 0), (-SIDEHID_PROBE, 0), (0, SIDEHID_PROBE), (0, -SIDEHID_PROBE)):
                        q_ = (p[0] + dx, p[1] + dz)
                        dm, do = front[me](*q_), front[o](*q_)
                        ords.add(None if dm is None or do is None or abs(dm - do) <= SIDEHID_TOL else (me if dm < do else o))
                    if len(ords) != 1 or None in ords:
                        unsure = True
                        break
                    if ords.pop() == o:
                        hidden_by.append(o)
                    else:
                        clear += 1
                if unsure or (not hidden_by and not clear):
                    continue
                sol, dsh = drawn_state(me, p)
                if hidden_by and sol:
                    bad["hidden drawn solid"].append((p, hidden_by[0]))
                elif not hidden_by and dsh and not sol:
                    bad["visible drawn dashed"].append((p, None))
        for k, v in bad.items():
            if v:
                p, by = v[0]
                out.append(f"{pose}/{me}: {len(v)} edge sample(s) {k} (side depth, SIDEHID; e.g. at ({p[0]:.2f}, {p[1]:.2f})"
                           + (f" behind {by})" if by else ")"))
    return out


def _pt_in_or_on(p, q, eps=0.05):
    return _inside(p, q) or min(_pt_seg(p, a, b) for a, b in _edges(q)) <= eps


def _near_edge(p, qs, d):
    """True when p lies within d of the boundary of the union's pieces it is inside (the outline's own edge band)."""
    return all(min(_pt_seg(p, a, b) for a, b in _edges(q)) < d for q in qs if _pt_in_or_on(p, q))


def side_extent_issues(ctx):
    """SIDEXT check (see the block comment): over the pose figures of a side view."""
    if not SIDEXT_CHECK or ctx.view not in SIDE_VIEWS or ctx.stack is None or len(ctx.figs) < 2:
        return []
    out = []
    for r in ctx.spec.get("features", []):
        fid = r["id"]
        if r.get("reference") or r.get("kind") in NO_AREA_KINDS:
            continue
        ext, band = {}, {}
        for pose, fig in ctx.figs.items():
            if not applies(r, pose) or r.get("body_out"):
                continue
            f = _feat(ctx, pose, fid)
            b = ((f.get("place") or {}).get("x")) or f.get("plan_x")
            e = side_visible_extent(fig.axes[0], fid)
            if b is None or e is None:
                continue
            band[pose], ext[pose] = tuple(sorted(b)), e
        if len(ext) < 2:
            continue
        b0 = next(iter(band.values()))
        if any(abs(b[0] - b0[0]) > TOL_Z or abs(b[1] - b0[1]) > TOL_Z for b in band.values()):
            continue
        lo, hi = min(e[0] for e in ext.values()), max(e[1] for e in ext.values())
        for pose, (a, b) in ext.items():
            if a > lo + TOL_Z or b < hi - TOL_Z:
                out.append(f"{pose}/{fid}: visible drawn x extent {a:.2f} to {b:.2f}, {lo:.2f} to {hi:.2f} in another pose, projected "
                           f"x band {b0[0]:.2f} to {b0[1]:.2f} equal in every pose (side extent by pose, SIDEXT)")
    return out


# ---------------------------------------------------------------- 1.4 (h) r2: one outlined region per cut body
# M1 S4 r1 F3, S3 r8 F1, S1 r9 (carried); Topologist P7b section 2 predicate. A cut body (a section_true row and its
# one_body partners) is drawn as its pieces, filled and hatched with no stroked edge, plus one outline: the boundary of
# the union of the drawn pieces (sub-artist <first row>:outline, solid Line2D polylines). The pieces stay in the spec and
# in the figure for K5 to K8 (they read the piece patches, never the outline).
OUTLINE_EPS = 0.02   # mm: side-test offset of an outline segment (Topologist P7b section 2)
OUTLINE_STEP = 0.5   # mm: sample step along outline and boundary segments (K8 cut_outline_issues)


def one_body_groups(spec):
    """[[row ids]]: the section_true rows of the spec grouped by one_body neighbour declarations (neighbour kind
    one_body, either direction), spec order; the first id of a group names its :outline sub-artist."""
    rows = [r for r in (spec or {}).get("features", []) if r.get("section_true")]
    ids = [r["id"] for r in rows]
    par = {i: i for i in ids}

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for r in rows:
        for nb in r.get("neighbours") or []:
            if nb.get("kind") == "one_body" and nb.get("id") in par:
                a, b = find(r["id"]), find(nb["id"])
                if a != b:
                    par[max(a, b, key=ids.index)] = min(a, b, key=ids.index)
    out = {}
    for i in ids:
        out.setdefault(find(i), []).append(i)
    return [out[k] for k in ids if k in out]


def _seg_x(a, b, c, d):
    """Parameter t on a-b of a proper crossing with c-d, else None."""
    r = (b[0] - a[0], b[1] - a[1])
    q = (d[0] - c[0], d[1] - c[1])
    den = r[0] * q[1] - r[1] * q[0]
    if abs(den) < 1e-12:
        return None
    t = ((c[0] - a[0]) * q[1] - (c[1] - a[1]) * q[0]) / den
    u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den
    return t if 1e-9 < t < 1 - 1e-9 and -1e-9 <= u <= 1 + 1e-9 else None


def _in_material(p, polys):
    """p in the closed union of convex polygons (a point on a seam between two pieces is in material)."""
    return any(_inside(p, q) for q in polys if len(q) >= 3)


def body_boundary(polys, eps=OUTLINE_EPS):
    """Segments [(a, b)] of the boundary of the union of convex polygons: every edge is cut at the vertices of the other
    polygons lying on it and at proper crossings with their edges; a sub-segment is kept when exactly one side of its
    midpoint (offset eps along the edge normal) lies in material; coincident sub-segments are kept once."""
    polys = [[tuple(map(float, v)) for v in q] for q in polys if len(q) >= 3]
    out, seen = [], set()
    for P in polys:
        for a, b in _edges(P):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 1e-9:
                continue
            ts = {0.0, 1.0}
            for Q in polys:
                for v in Q:
                    if _pt_seg(v, a, b) <= 1e-6:
                        ts.add(max(0.0, min(1.0, ((v[0] - a[0]) * (b[0] - a[0]) + (v[1] - a[1]) * (b[1] - a[1])) / (L * L))))
                for c, d in _edges(Q):
                    t = _seg_x(a, b, c, d)
                    if t is not None:
                        ts.add(t)
            ts = sorted(ts)
            nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
            for t0, t1 in zip(ts, ts[1:]):
                if (t1 - t0) * L < 1e-6:
                    continue
                p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0)
                p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
                m = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
                s1 = _in_material((m[0] + eps * nx, m[1] + eps * ny), polys)
                s2 = _in_material((m[0] - eps * nx, m[1] - eps * ny), polys)
                if s1 == s2:
                    continue
                k = frozenset(((round(p0[0], 5), round(p0[1], 5)), (round(p1[0], 5), round(p1[1], 5))))
                if k in seen:
                    continue
                seen.add(k)
                out.append((p0, p1))
    return out


def chain_segments(segs, tol=1e-5):
    """Polylines joining segments end to end (rounded end points), collinear inner vertices merged."""
    key = lambda p: (round(p[0] / tol), round(p[1] / tol))  # noqa: E731
    left = list(segs)
    lines = []
    while left:
        a, b = left.pop(0)
        pl = [a, b]
        grown = True
        while grown:
            grown = False
            for i, (c, d) in enumerate(left):
                if key(c) == key(pl[-1]):
                    pl.append(d)
                elif key(d) == key(pl[-1]):
                    pl.append(c)
                elif key(d) == key(pl[0]):
                    pl.insert(0, c)
                elif key(c) == key(pl[0]):
                    pl.insert(0, d)
                else:
                    continue
                left.pop(i)
                grown = True
                break
        out = [pl[0]]
        for q in pl[1:]:
            if len(out) >= 2:
                o, p = out[-2], out[-1]
                if abs((p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])) < 1e-9 and \
                        (p[0] - o[0]) * (q[0] - p[0]) + (p[1] - o[1]) * (q[1] - p[1]) > 0:
                    out[-1] = q
                    continue
            out.append(q)
        lines.append(out)
    return lines


def _body_pieces(ax, ids):
    """(piece patches, polys) of the rows ids drawn in ax: area patches carrying a piece name, hidden copies excluded."""
    arts = [a for g in ids for a in tagged(ax).get(g, []) if isinstance(a, Patch) and not isinstance(a, FancyArrowPatch)
            and getattr(a, PIECE_ATTR, None) is not None and not getattr(a, "_sc_hidden_copy", False)]
    return arts, [q for a in arts for q in artist_polys(a) if len(q) >= 3]


def draw_cut_outlines(spec, ax):
    """1.4 (h) r2 (M1 S4 F3): for every one_body group of section_true rows drawn in ax, the piece patches lose their
    stroked edge (linewidth 0; fill and hatch unchanged, flag _sc_outlined) and the union boundary of the drawn pieces is
    drawn as solid Line2D polylines tagged <first row>:outline at the pieces' edge colour and width. Idempotent."""
    out = {}
    for ids in one_body_groups(spec):
        for i_ in ids:
            if not hasattr(ax, "_sc_one_body"):
                ax._sc_one_body = {}
            ax._sc_one_body[i_] = ids[0] + OUTLINE_SUFFIX   # P6l-swe 3: per Axes, pickled with the drawing
        arts, polys = _body_pieces(ax, ids)
        if not arts or tagged(ax).get(ids[0] + OUTLINE_SUFFIX):
            continue
        lw = max(float(a.get_linewidth() or 0) for a in arts) or 1.0
        ec = arts[0].get_edgecolor()
        for a in arts:
            a.set_linewidth(0)
            a._sc_outlined = True
        n = 0
        for pl in chain_segments(body_boundary(polys)):
            draw(ids[0] + OUTLINE_SUFFIX, Line2D([p[0] for p in pl], [p[1] for p in pl], color=ec, linewidth=lw,
                                                 solid_capstyle="butt", zorder=2), ax)
            n += 1
        out[ids[0]] = n
    return out


def cut_outline_issues(ctx, ax, pose):
    """K8, 1.4 (h) r2 (M1 S4 F3; Topologist P7b section 2 predicate): for every one_body group of section_true rows drawn
    in a side or section Axes: (o1) no piece patch strokes its edge (a stroked piece edge draws a face inside the body);
    (o2) an outline <first row>:outline is drawn; (o3) every drawn outline sample (OUTLINE_STEP along each segment) has
    material of the body on exactly one side (offset OUTLINE_EPS along the segment normal): no seam, nothing off the
    body; (o4) every sample of the union boundary of the drawn pieces (body_boundary) lies within TOL_Z of the drawn
    outline. Premise: the drawn pieces are the spec pieces (section_true_issues, K8), so the outline is the spec body."""
    out = []
    for ids in one_body_groups(ctx.spec):
        arts, polys = _body_pieces(ax, ids)
        if not arts:
            continue
        g = ids[0] + OUTLINE_SUFFIX
        stroked = sorted({a.get_gid() for a in arts if float(a.get_linewidth() or 0) > 0 and a.get_edgecolor() is not None
                          and a.get_edgecolor()[3] > 0
                          and not (isinstance(a.get_linestyle(), str) and a.get_linestyle().strip().lower() in ("", "none"))})
        if stroked:
            out.append(f"{pose}/{'+'.join(ids)}: piece edges stroked on {', '.join(stroked)} (a line across the cut body; one outlined region per cut body, o1)")
        lines = [artist_polys(a)[0] for a in tagged(ax).get(g, []) if isinstance(a, Line2D) and not getattr(a, "_sc_hidden_copy", False)]
        if not lines:
            out.append(f"{pose}/{'+'.join(ids)}: no outline {g} (o2)")
            continue
        segs = [(pl[i], pl[i + 1]) for pl in lines for i in range(len(pl) - 1)]
        bad = 0
        for a, b in segs:
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if L < 1e-9:
                continue
            nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L
            k = max(2, int(L / OUTLINE_STEP))
            for j in range(k):
                t = (j + 0.5) / k
                m = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                if _in_material((m[0] + OUTLINE_EPS * nx, m[1] + OUTLINE_EPS * ny), polys) == \
                        _in_material((m[0] - OUTLINE_EPS * nx, m[1] - OUTLINE_EPS * ny), polys):
                    bad += 1
        if bad:
            out.append(f"{pose}/{'+'.join(ids)}: {bad} outline sample(s) with body material on both sides or neither (a seam or a line off the body, o3)")
        miss = 0
        for a, b in body_boundary(polys):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            k = max(2, int(L / OUTLINE_STEP))
            for j in range(k):
                t = (j + 0.5) / k
                m = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                if min(_pt_seg(m, c, d) for c, d in segs) > TOL_Z:
                    miss += 1
        if miss:
            out.append(f"{pose}/{'+'.join(ids)}: {miss} sample(s) of the body boundary not drawn by the outline (o4)")
    return out


def _solid(a):
    return a.get_linestyle() in SOLID_STYLES


def unsectioned_occluders(ctx, ax):
    """[(row id, artist, ring)] of the solid unsectioned area artists of a section Axes (convention clause 2: a solid of
    revolution with its axis in the plane, drawn whole; its front half lies at x > 0 and hides every area of the section
    inside its outline). Hidden copies and dashed pieces (sweep envelopes) are no occluders."""
    out = []
    for r in ctx.spec.get("features", []):
        if r.get("section_class") != "unsectioned":
            continue
        for a in _area_artists(ax, r["id"]):
            if getattr(a, "_sc_hidden_copy", False) or not _solid(a):
                continue
            for q in artist_polys(a):
                if len(q) >= 3:
                    out.append((r["id"], a, q))
    return out


def _front_x(c, R, u):
    return math.sqrt(max(R * R - (u - c) ** 2, 0.0))


FRONT_SAMPLES = 40   # u samples over the overlap of two unsectioned bodies (TP1.4-4 front test)


def _cr(polys):
    """(centre, half width) along u of a drawn outline (the solid of revolution it stands for, axis in the plane)."""
    xs = [v[0] for P in polys for v in P]
    return (min(xs) + max(xs)) / 2, (max(xs) - min(xs)) / 2


def _in_front(q, polys, n=FRONT_SAMPLES):
    """1.4 (h) r2 (Topologist FIX TP1.4-4, renderer clause (2)): occluder ring q, a whole unsectioned body with its axis in
    the plane, is in front of the unsectioned target polys over their u overlap: x_front(O, u) - x_front(T, u) > TOL_Z at
    every sample, x_front(B, u) = sqrt(R_B^2 - (u - c_B)^2) from the drawn outline centre c_B and half width R_B. Premise:
    every unsectioned row is a solid of revolution with its axis in the plane, drawn whole (K8-B73 straddle, K5
    rectangle projection)."""
    co, Ro = _cr([q])
    ct, Rt = _cr(polys)
    lo, hi = max(co - Ro, ct - Rt), min(co + Ro, ct + Rt)
    if hi <= lo:
        return False
    us = [lo + (hi - lo) * (k + 0.5) / n for k in range(n)]
    return all(_front_x(co, Ro, u) - _front_x(ct, Rt, u) > TOL_Z for u in us)


def _parent_unsectioned(ctx, fid):
    """The drawn outline polys of row fid when it is an unsectioned row (TP1.4-4 front test target), else None."""
    r = next((x for x in ctx.spec.get("features", []) if x["id"] == fid), None)
    return r is not None and r.get("section_class") == "unsectioned"


def _occluded_by(fid, a, occ, ctx=None, ax=None):
    """Occluder rings of other rows whose overlap with artist a exceeds TOL_AREA. 1.4 (h) r2 (TP1.4-4): when the target row
    is itself unsectioned, only an occluder whose front surface is nearer over the overlap (_in_front) hides it."""
    polys = [q for q in artist_polys(a) if len(q) >= 3]
    tgt = None
    if any(g == fid for g, _, _ in occ) or (ctx is not None and _parent_unsectioned(ctx, fid)):
        tgt = [q for q in (pieces(ax, fid) if ax is not None else []) if len(q) >= 3] or polys
    return [(g, q) for g, oa, q in occ if g != fid and oa is not a and any(overlap_area(p, q) > TOL_AREA for p in polys)
            and (tgt is None or _in_front(q, tgt))]


STROKE_STEP = 0.5   # mm: sample step along a Line2D stroke (TP1.4-5, clause (6) line family)


def _stroke_samples(a, step=STROKE_STEP):
    out = []
    for pts in artist_polys(a):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            k = max(1, int(L / step))
            out += [(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k) for i in range(k + 1)]
    return out


def _stroke_rows(ctx, ax):
    """[(gid, Line2D)] of solid, visible, tagged strokes of part rows (rows, sub-artists and :outline lines; reference
    rows and line, arrow and callout rows with their sub-artists are annotation, as the P7b dry run reads them), hidden
    copies excluded: the line family clause (6) reads (TP1.4-5)."""
    rows = {r["id"]: r for r in ctx.spec.get("features", [])}
    out = []
    for g, arts in tagged(ax).items():
        r = rows.get(g.split(":")[0])
        if r is None or r.get("reference") or r.get("kind") in NO_AREA_KINDS:
            continue
        for a in arts:
            if isinstance(a, Line2D) and a.get_visible() and not getattr(a, "_sc_hidden_copy", False) and _solid(a):
                out.append((g, a))
    return out


def _hidden_stroke(ctx, ax, g, a, occ):
    """(occluder ids, hidden samples, all samples) of stroke a (gid g): samples strictly inside (edge depth > TOL_Z) an
    occluder ring of another row; for an unsectioned parent only at u where that occluder is in front (TP1.4-4 sign)."""
    parent = g.split(":")[0]
    tgt = [q for q in pieces(ax, parent) if len(q) >= 3] if _parent_unsectioned(ctx, parent) else None
    smp = _stroke_samples(a)
    hid, names = [], set()
    rings = [(og, q) for og, oa, q in occ if og != parent]
    if tgt:
        ct, Rt = _cr(tgt)
    for p in smp:
        for og, q in rings:
            if not (_inside(p, q) and _edge_depth(p, [q]) > TOL_Z):
                continue
            if tgt:
                co, Ro = _cr([q])
                if _front_x(co, Ro, p[0]) - _front_x(ct, Rt, p[0]) <= TOL_Z:
                    continue
            hid.append(p)
            names.add(og)
            break
    return sorted(names), hid, smp


def render_occlusion(ctx, ax):
    """1.3 (h) r2 (Topologist TP1.3-11): section convention clause (2) occlusion. Every solid area artist of another row
    that overlaps a solid unsectioned piece by more than TOL_AREA is split as the plan renderer splits (render_plan): the
    artist keeps its style with the region outside the unsectioned pieces as its clip path, and a hidden copy (dashed, no
    fill, no hatch) gets the region inside them, inserted in the draw order right after it. Occluders are taken before any
    split (an unsectioned piece inside another, e.g. a shaft end inside the coupling, is split and still occludes).
    1.4 (h) r2: (TP1.4-4) an unsectioned target is hidden only by an occluder in front of it (_in_front); (TP1.4-5) every
    solid tagged Line2D stroke of a non-reference row (marks, ticks, root lines, :outline lines) with a sample hidden by
    an occluder (_hidden_stroke) is split the same way: the stroke keeps the visible region, a dashed copy the hidden one."""
    occ = unsectioned_occluders(ctx, ax)
    if not occ:
        return {}
    out = {}
    strokes = _stroke_rows(ctx, ax)
    for r in ctx.spec.get("features", []):
        if r.get("kind") in NO_AREA_KINDS or r.get("reference"):
            continue
        fid = r["id"]
        for a in list(_area_artists(ax, fid)):
            if getattr(a, "_sc_hidden_copy", False) or a.get_clip_path() is not None or not _solid(a):
                continue
            hits = _occluded_by(fid, a, occ, ctx, ax)
            if not hits:
                continue
            polys = [q for q in artist_polys(a) if len(q) >= 3]
            x0, x1, y0, y1 = bbox(polys)
            shapes = [[q] for _, q in hits]
            xs = [v[0] for sh in shapes for ring in sh for v in ring] + [x0, x1]
            ys = [v[1] for sh in shapes for ring in sh for v in ring] + [y0, y1]
            box = (min(xs) - RENDER_MARGIN, max(xs) + RENDER_MARGIN, min(ys) - RENDER_MARGIN, max(ys) + RENDER_MARGIN)
            hid, vis = region_split(shapes, box)
            cp = _patch_copy(a)
            cp.set_edgecolor(a.get_edgecolor())
            cp.set_linewidth(a.get_linewidth())
            cp.set_linestyle("--")
            cp.set_fill(False)
            cp.set_hatch(None)
            cp.set_zorder(a.get_zorder())
            cp._sc_hidden_copy = True
            a.set_clip_path(region_path(vis), ax.transData)
            draw(fid, cp, ax)
            cp.set_clip_path(region_path(hid), ax.transData)
            kids = ax._children
            kids.remove(cp)
            kids.insert(kids.index(a) + 1, cp)
            out[a] = (fid, sorted({g for g, _ in hits}))
    for g, a in strokes:   # 1.4 (h) r2 (TP1.4-5): the line family
        if a.get_clip_path() is not None:
            continue
        names, hidp, smp = _hidden_stroke(ctx, ax, g, a, occ)
        if not hidp:
            continue
        rings = [q for og, oa, q in occ if og in names]
        tgt = [q for q in pieces(ax, g.split(":")[0]) if len(q) >= 3] if _parent_unsectioned(ctx, g.split(":")[0]) else None
        if tgt:   # the hidden region of an unsectioned parent's stroke: the occluder rings over the u where they are in front
            ct, Rt = _cr(tgt)
            clipped = []
            for q in rings:
                co, Ro = _cr([q])
                us = [v[0] for v in q]
                ua, ub = min(us), max(us)
                lo, hi = None, None
                for k in range(FRONT_SAMPLES * 4 + 1):
                    u = ua + (ub - ua) * k / (FRONT_SAMPLES * 4)
                    if _front_x(co, Ro, u) - _front_x(ct, Rt, u) > TOL_Z:
                        lo = u if lo is None else lo
                        hi = u
                if lo is not None:
                    zs = [v[1] for v in q]
                    clipped.append([(lo, min(zs)), (hi, min(zs)), (hi, max(zs)), (lo, max(zs))])
            rings = clipped
        if not rings:
            continue
        xs = [p[0] for p in smp] + [v[0] for q in rings for v in q]
        ys = [p[1] for p in smp] + [v[1] for q in rings for v in q]
        box = (min(xs) - RENDER_MARGIN, max(xs) + RENDER_MARGIN, min(ys) - RENDER_MARGIN, max(ys) + RENDER_MARGIN)
        hid, vis = region_split([[q] for q in rings], box)
        cp = Line2D(list(a.get_xdata()), list(a.get_ydata()), color=a.get_color(), linewidth=a.get_linewidth(), linestyle="--",
                    zorder=a.get_zorder())
        cp._sc_hidden_copy = True
        a.set_clip_path(region_path(vis), ax.transData)
        draw(g, cp, ax)
        cp.set_clip_path(region_path(hid), ax.transData)
        kids = ax._children
        kids.remove(cp)
        kids.insert(kids.index(a) + 1, cp)
        out[a] = (g, names)
    return out


def occlusion_issues(ctx, ax, pose):
    """1.3 (h) r2, section convention clause (6) (Topologist TP1.3-11). Premise of clause (2): an unsectioned row has its
    axis in the plane and is drawn whole, so its front surface over u lies at x = +sqrt(R^2 - (u - u_c)^2) > 0 and any area
    of the section at x <= 0 inside its outline lies behind it. (6a) No interior sample of a solid area artist of another
    row, inside that artist's drawn region (its clip region, if any), lies inside a solid unsectioned piece deeper than
    TOL_Z. (6b) An artist whose samples lie there has a dashed hidden copy (same row, no hatch, no fill) whose drawn region
    holds them: its hidden edges are drawn. 1.4 (h) r2: (TP1.4-4) an unsectioned target is behind an occluder only where
    the occluder's front surface is nearer (_in_front, x_front(O, u) - x_front(T, u) > TOL_Z); (6c) converse: no hidden
    copy of an unsectioned row holds an interior sample where no occluder is in front of it. (TP1.4-5) (6a) and (6b) read
    every solid tagged Line2D stroke of a non-reference row too (_stroke_rows; samples every STROKE_STEP mm, strictly
    inside by TOL_Z): the visible part of a stroke stays solid, the hidden part has a dashed copy of the same gid."""
    occ = unsectioned_occluders(ctx, ax)
    out = []
    for r in ctx.spec.get("features", []):
        if r.get("kind") in NO_AREA_KINDS or r.get("reference"):
            continue
        fid = r["id"]
        arts = _area_artists(ax, fid)
        copies = [c for c in arts if getattr(c, "_sc_hidden_copy", False) and not _solid(c) and not c.get_hatch()]
        for a in arts:
            if getattr(a, "_sc_hidden_copy", False) or not _solid(a):
                continue
            hits = _occluded_by(fid, a, occ, ctx, ax)
            if not hits:
                continue
            reg = drawn_region(a)
            ins = [p for p in _cover_samples(a) if any(_inside(p, q) and _edge_depth(p, [q]) > TOL_Z for _, q in hits)]
            vis_in = [p for p in ins if reg is None or reg.contains(p)]
            names = ", ".join(sorted({g for g, _ in hits}))
            if vis_in:
                out.append(f"{pose}/{fid}: drawn solid inside the unsectioned outline of {names} ({len(vis_in)} of {len(ins)} "
                           f"samples; section convention 6a, occlusion)")
                continue
            held = lambda c: all((drawn_region(c) is None or drawn_region(c).contains(p)) for p in ins)  # noqa: E731
            if ins and not any(held(c) for c in copies):
                out.append(f"{pose}/{fid}: hidden inside the unsectioned outline of {names} with no dashed hidden copy "
                           f"(section convention 6b)")
    for g, a in _stroke_rows(ctx, ax):   # (TP1.4-5) the line family
        names, hidp, smp = _hidden_stroke(ctx, ax, g, a, occ)
        if not hidp:
            continue
        reg = drawn_region(a)
        vis_in = [p for p in hidp if reg is None or reg.contains(p)]
        if vis_in:
            out.append(f"{pose}/{g}: stroke drawn solid inside the unsectioned outline of {', '.join(names)} ({len(vis_in)} of "
                       f"{len(smp)} samples; section convention 6a, line family, TP1.4-5)")
            continue
        cps = [c for c in tagged(ax).get(g, []) if isinstance(c, Line2D) and getattr(c, "_sc_hidden_copy", False) and not _solid(c)]
        if not any(all(drawn_region(c) is None or drawn_region(c).contains(p) for p in hidp) for c in cps):
            out.append(f"{pose}/{g}: stroke hidden inside the unsectioned outline of {', '.join(names)} with no dashed hidden copy "
                       f"(section convention 6b, line family, TP1.4-5)")
    out += converse_issues(ctx, ax, pose, occ)   # (6c) over every artist kind (Design Notes 35 R4)
    return out


# ---------------------------------------------------------------- 1.4 (h) r2 fix pass: clause (6c) over every kind
# Design Notes 35 R4 (orchestrator ruling on Topologist FIX TP1.4r2-1, third finding of the renderer-converse class).
CONVERSE_KINDS = ("filled area", "hatched area", "solid stroke", "dashed stroke")


def artist_kind(a):
    """Drawn kind of a part artist (Design Notes 35 R4): a renderer hidden copy is a dashed stroke (an area copy draws its
    edge dashed, unfilled and unhatched; a stroke copy is a dashed Line2D); a Patch with a hatch is a hatched area, with a
    fill a filled area; any other solid Patch (an unfilled outline) or solid Line2D is a solid stroke. A spec-dashed
    artist (K5 sub-artist forms, beyond convention 3) returns None: it is dashed by its own clause, not by occlusion."""
    if getattr(a, "_sc_hidden_copy", False):
        return "dashed stroke"
    if not _solid(a) and not (isinstance(a, Patch) and (a.get_hatch() or a.get_fill())):
        return None
    if isinstance(a, Patch):
        if a.get_hatch():
            return "hatched area"
        if a.get_fill():
            return "filled area"
        return "solid stroke"
    return "solid stroke" if isinstance(a, Line2D) else None


def _ink_samples(a):
    """Samples artist a is read at, its clip region not applied: a Patch (filled, hatched, an unfilled outline or an area
    hidden copy) its interior, the body it stands for (_cover_samples, depth > TOL_Z into its own rings), and its closed
    edge every STROKE_STEP mm; a Line2D its polyline every STROKE_STEP mm."""
    if isinstance(a, Line2D):
        return _stroke_samples(a)
    rings = [q for q in artist_polys(a) if len(q) >= 3]
    edge = []
    for q in rings:
        ring = list(q) + [q[0]]
        for (x0, y0), (x1, y1) in zip(ring, ring[1:]):
            L = math.hypot(x1 - x0, y1 - y0)
            k = max(1, int(L / STROKE_STEP))
            edge += [(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k) for i in range(k)]
    return [p for p in _cover_samples(a) if _edge_depth(p, rings) > TOL_Z] + edge


def _front_hides(ctx, ax, parent, occ):
    """Predicate p -> True when p lies in (or within TOL_Z of) the ring of an occluder of another row that is in front of
    row parent at p: plain containment for a cut or beyond parent (every unsectioned front half lies at x > 0, clause 2),
    the front-surface sign at u = p[0] for an unsectioned parent (_hidden_stroke and _in_front, TP1.4-4)."""
    rings = [q for og, oa, q in occ if og != parent]
    tgt = [q for q in pieces(ax, parent) if len(q) >= 3] if _parent_unsectioned(ctx, parent) else None
    ct, Rt = _cr(tgt) if tgt else (None, None)
    crs = [_cr([q]) for q in rings]

    def hides(p):
        for q, (co, Ro) in zip(rings, crs):
            if not (_inside(p, q) or _edge_depth(p, [q]) <= TOL_Z):
                continue
            if tgt and _front_x(co, Ro, p[0]) - _front_x(ct, Rt, p[0]) <= TOL_Z:
                continue
            return True
        return False
    return hides


def converse_records(ctx, ax, occ=None):
    """[(gid, kind, artist, wrong samples, read samples)] of clause (6c) on a section Axes, one entry per part artist read
    (Design Notes 35 R4). A part artist is a tagged artist of a row that is neither reference nor line, arrow or callout
    (sub-artists and :outline lines included). Per kind:
    solid kinds (filled area, hatched area, solid stroke): a body hides another only where its front surface is nearer,
      so an ink sample of the artist outside its drawn region (clip region) must be hidden by a front occluder
      (_front_hides); read samples are the ink samples outside the drawn region (none when the artist has no clip);
    dashed stroke (renderer hidden copy, area or Line2D): converse, an ink sample inside the copy's drawn region (the
      whole Axes when it has no clip) must be hidden by a front occluder; read samples are those inside the region.
    The forward direction of each kind is (6a) and (6b) (areas, and strokes by the line family, TP1.4-5)."""
    occ = unsectioned_occluders(ctx, ax) if occ is None else occ
    rows = {r["id"]: r for r in ctx.spec.get("features", [])}
    out = []
    for g, arts in tagged(ax).items():
        parent = g.split(":")[0]
        r = rows.get(parent)
        if r is None or r.get("reference") or r.get("kind") in NO_AREA_KINDS or g.startswith("label:"):
            continue
        hides = None
        for a in arts:
            if not isinstance(a, (Patch, Line2D)) or isinstance(a, FancyArrowPatch) or not a.get_visible():
                continue
            if getattr(a, "_sc_depth", None) is not None:
                continue   # P9b: split by the depth convention (ii); judged by HDEP (depth_issues)
            kind = artist_kind(a)
            if kind is None:
                continue
            reg = drawn_region(a)
            if kind != "dashed stroke" and reg is None:
                continue
            hides = hides or _front_hides(ctx, ax, parent, occ)
            smp = _ink_samples(a)
            if kind == "dashed stroke":
                read = [p for p in smp if reg is None or reg.contains(p)]
            else:
                read = [p for p in smp if not reg.contains(p)]
            wrong = [p for p in read if not hides(p)]
            out.append((g, kind, a, wrong, read))
    return out


def converse_issues(ctx, ax, pose, occ=None):
    """Clause (6c) issues (Design Notes 35 R4; converse_records). The dashed-stroke text of an area copy keeps the
    TP1.4-4 wording."""
    out = []
    for g, kind, a, wrong, read in converse_records(ctx, ax, occ):
        if not wrong:
            continue
        if kind == "dashed stroke":
            tag = "TP1.4-4" if isinstance(a, Patch) else "line family, TP1.4r2-1"
            out.append(f"{pose}/{g}: hidden copy drawn dashed where no occluder is in front of it ({len(wrong)} of "
                       f"{len(read)} samples; section convention 6c, {tag})")
        else:
            out.append(f"{pose}/{g}: {kind} clipped from view where no occluder is in front of it ({len(wrong)} of "
                       f"{len(read)} samples; section convention 6c, Design Notes 35 R4)")
    return out


def face_spans(polys, z, tol=TOL_Z):
    """Merged x intervals of the horizontal polygon edges lying at height z (within tol)."""
    sp = []
    for q in polys:
        n = len(q)
        for i in range(n):
            a, b = q[i], q[(i + 1) % n]
            if abs(a[1] - z) <= tol and abs(b[1] - z) <= tol and abs(a[0] - b[0]) > 1e-9:
                sp.append([min(a[0], b[0]), max(a[0], b[0])])
    sp.sort()
    out = []
    for s in sp:
        if out and s[0] <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], s[1])
        else:
            out.append(s)
    return out


def bearing_width(me, seat):
    """1.4 P2f (Designer P3a FIX 3): radial bearing of a member on its seat as drawn. The member's bottom-face spans
    (horizontal edges at its z_min) overlapped with the seat's top-face spans (at its z_max), per side of the member's
    centroid x (a round row drawn mirrored about its axis). Returns (least side width, [width per side with a member
    face]); 0 when a side has a member face and no seat face under it."""
    zb, zt = extent_z(me)[0], extent_z(seat)[1]
    mb, st = face_spans(me, zb), face_spans(seat, zt)
    x0 = centroid(me)[0]
    per = []
    for lo, hi in ((-math.inf, x0), (x0, math.inf)):
        ms = [(max(a, lo), min(b, hi)) for a, b in mb if min(b, hi) - max(a, lo) > 1e-9]
        if not ms:
            continue
        per.append(sum(max(0.0, min(b1, b2) - max(a1, a2)) for a1, b1 in ms for a2, b2 in st))
    return (min(per) if per else 0.0), per


def hatch_adjacency_issues(ctx, ax, pose):
    """1.4 P2f (Designer P3a FIX 2, rule (h) premise lint): two cut rows that are separate bodies (no one_body declaration
    either way) drawn with hatch patterns of one line family (hatch_family; 1.4 P4, orchestrator ruling on Designer P2r
    R2, the 1.3 R2-4 rule: density does not separate two parts) within section.hatch_adjacency_gap mm of each other read as one solid.
    Runs on a section Axes whose spec declares section.hatch_adjacency_gap (S4 from 1.4 (b); S3 r8 at P6, carried by
    name). Returns issues."""
    gap = ((ctx.spec or {}).get("section") or {}).get("hatch_adjacency_gap")
    if gap is None:
        return []
    feats = ctx.spec.get("features", [])
    out = []
    # 1.4 P6 (Designer P2r 1.4 item 1, material truth first): in a spec that declares the gap, every cut row names its
    # material; the default steel of cut_hatch is refused there (premise: a pattern the drawing carries is a material
    # the spec states, so two parts read alike only when the spec says they are one material).
    out += [f"{pose}: {r['id']}: cut row with no hatch in a spec that declares section.hatch_adjacency_gap" for r in feats
            if r.get("section_class") == "cut" and not r.get("hatch")]
    # 1.4 P6 (Designer P2r 1.4 item 5): a spec whose rows carry no section_class (S1 side views) takes every row drawn
    # with a hatched area; the drawn hatch is read from the artist and family-compared (no material convention assumed).
    has_cls = any(r.get("section_class") for r in feats)
    rows = [r for r in feats if r.get("section_class") == "cut"] if has_cls else [r for r in feats if r.get("kind") not in NO_AREA_KINDS]
    ob = {frozenset((r["id"], n["id"])) for r in feats for n in (r.get("neighbours") or []) if n.get("kind") == "one_body"}
    drawn = {}
    for r in rows:
        arts = [a for a in _area_artists(ax, r["id"]) if not getattr(a, "_sc_hidden_copy", False) and a.get_hatch()]
        if arts:
            drawn[r["id"]] = [(a.get_hatch(), P) for a in arts for P in artist_polys(a) if len(P) >= 3]
    ids = list(drawn)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            if frozenset((a, b)) in ob:
                continue
            best = None
            for ha, pa in drawn[a]:
                for hb, pb in drawn[b]:
                    if hatch_family(ha) == hatch_family(hb):   # 1.4 P4 (orchestrator ruling on Designer P2r R2): line family
                        d = min_distance(pa, pb)
                        if best is None or d < best[0]:
                            best = (d, ha, hb)
            if best is not None and best[0] <= float(gap) + 1e-9:
                fam = "" if best[1] == best[2] else f" (line family of {best[2]!r})"
                out.append(f"{pose}: {a}|{b}: separate cut bodies with the same hatch {best[1]!r}{fam} {best[0]:.2f} mm apart "
                           f"(<= section.hatch_adjacency_gap {float(gap):g}); set hatch_variant on one (Designer P3a FIX 2)")
    return out


def hatch_alt_table(spec):
    """section.hatch_alt {material: pattern} (1.3 (h) r2, Topologist TP1.3-14): the alternate pattern a hatch_split row
    carries on its pieces above the split. Values are The Designer's."""
    return dict(((spec or {}).get("section") or {}).get("hatch_alt") or {})


def hatch_split_z(ctx, pose, row):
    """z_S of a row's hatch_split.at, or None."""
    hs = row.get("hatch_split") or {}
    if not hs.get("at"):
        return None
    import check_stack as _cs
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    return _cs.to_shop_floor(_cs.eval_expr(str(hs["at"]), ctx.P, names), ctx.P)


def cut_hatch(ctx, pose, row, a):
    """Hatch a cut artist carries: HATCH[material]; on a hatch_split row, a piece wholly above the split carries
    section.hatch_alt[material] (when declared)."""
    mat = row.get("hatch") or "steel"
    alt = hatch_alt_table(ctx.spec).get(mat)
    if row.get("hatch_variant") == "alt" and alt:   # 1.4 P2f (Designer P3a FIX 2): the whole row carries the alternate
        return alt
    zs = hatch_split_z(ctx, pose, row)
    if zs is not None and alt:
        polys = [q for q in artist_polys(a) if len(q) >= 3]
        if polys and min(v[1] for q in polys for v in q) >= zs - TOL_Z:
            return alt
    if mat not in HATCH and alt and HATCH_ALT_FALLBACK:   # 1.5 (d) P6: a material with no base pattern (S6 bronze) carries its declared alternate
        return alt
    if mat not in HATCH:   # 1.5 (d) P6b (P6i-swe 2.3, HALT-B2): neither a base pattern nor an alternate, refused by name
        raise ValueError(f"{row['id']}: material {mat!r} has no hatch pattern (HATCH) and no section.hatch_alt")
    return HATCH.get(mat)


HATCH_ALT_FALLBACK = True   # HALT-B1 plants False (the P6 fallback deleted)


def hatch_family(h):
    """1.3 (h) r3 (Topologist R2-4): the line family of a hatch pattern, the set of its stroke characters, with '+' read
    as '|' and '-' and 'x' / 'X' as '/' and '\'. A repeated character changes the density only, not the family."""
    out = set()
    for ch in str(h or ""):
        out |= {"+": {"|", "-"}, "x": {"/", "\\"}, "X": {"/", "\\"}}.get(ch, {ch})
    return frozenset(out)


def hatch_alt_issues(spec):
    """Lint (TP1.3-14; 1.3 (h) r3 Topologist R2-4): every section.hatch_alt value differs in line family (hatch_family)
    from every HATCH value and from every other alternate, so the cover reads as a separate piece and not as another
    material; a row with hatch_split names a material that has an alternate."""
    alt = hatch_alt_table(spec)
    fams = {k: hatch_family(v) for k, v in HATCH.items()}
    out = []
    for m, v in alt.items():
        hit = sorted(k for k, f in fams.items() if f == hatch_family(v))
        if hit:
            out.append(f"spec error: section.hatch_alt {m} {v!r} in the line family of material pattern(s) {', '.join(hit)} (HATCH)")
        if [hatch_family(w) for w in alt.values()].count(hatch_family(v)) > 1:
            out.append(f"spec error: section.hatch_alt {m} {v!r} in the line family of another alternate")
    for r in (spec or {}).get("features", []):
        if r.get("hatch_split") and r.get("section_class") == "cut" and not alt.get(r.get("hatch") or "steel"):
            out.append(f"{r['id']}: hatch_split declared with no section.hatch_alt for {r.get('hatch') or 'steel'} (The Designer, TP1.3-14)")
        hv = r.get("hatch_variant")   # 1.4 P2f (Designer P3a FIX 2)
        if hv is not None and hv != "alt":
            out.append(f"spec error: {r['id']}: hatch_variant {hv!r} (known: alt)")
        elif hv and r.get("section_class") == "cut" and not alt.get(r.get("hatch") or "steel"):
            out.append(f"{r['id']}: hatch_variant declared with no section.hatch_alt for {r.get('hatch') or 'steel'} (The Designer, P3a FIX 2)")
    return out


SECTION_LOOK = {"section_yz": ("-X", (0.0, 1.0, 0.0))}   # P5f (TP FIX 2): u_view = +Y; u x z = +X; look = -(u x z)


def section_look_issues(spec, view):
    """P5f (Topologist FIX 2): the cutting-plane look direction is not free. For a section view the viewer sits on
    u_view x z, so (u_view x z) . toward = -1: section_yz (u = +Y) looks toward -X. A look_direction predicate naming
    another direction is a spec error in the main Axes, once per predicate."""
    want = SECTION_LOOK.get(view, (None,))[0]
    out = []
    for r in spec.get("features", []):
        for pr in r.get("sense") or []:
            if pr.get("pred") == "look_direction" and want and pr.get("toward") != want:
                out.append(f"{r['id']} look_direction: spec error, toward {pr.get('toward')} against the {view} viewer (u x z . toward = -1 needs {want})")
    return out


STAND_IN_CENTRELINE = True   # R-ST B3 plants False: the converse and the band read the strip band of a stand-in


def stand_in_x(P, stack, pose, row):
    """1.5 (d) P6b (Topologist P6i-top R-ST): the depth band of a stand_in strut row, its centreline end depths
    [min(x_top, x_bottom), max(...)] from the spec ends (plan x; half-width 0). Premise: the drawn form is centred on the
    node-to-node centreline (STAND_IN_R1 or the N2 band). None for any other row. Retires with the stand-in."""
    if not STAND_IN_CENTRELINE or not row.get("stand_in") or not row.get("ends"):
        return None
    import check_stack as _cs
    names = stack["poses"][pose]["vars_z_A"]
    xs = [float(_cs.eval_expr(str(row["ends"][k][0]), P, names)) for k in ("top", "bottom")]
    return [min(xs), max(xs)]


def stand_in_class(xb, pw):
    """R-ST sign classes on the centreline band (viewer at +X): front, past, crossing, beyond."""
    lo, hi = xb
    if lo >= -TOL_Z:
        return "front"
    if hi < -pw - TOL_Z:
        return "past"
    if lo < -TOL_Z and hi > TOL_Z:
        return "crossing"
    return "beyond"


def _nd_rows(spec):
    """Row ids named in a not_drawn entry's rows (R-CV rule 1: the entry judges them, once)."""
    return {i for e in (spec.get("not_drawn") or []) if isinstance(e, dict) for i in (e.get("rows") or [])}


def omitted_row_issues(ctx, parent):
    """P5f (Topologist FIX 3 b): converse of the section convention. Every area row of the spec (not reference, not line,
    arrow or callout) that is not declared in the section Axes is omitted for a reason: its plan x band (place or
    plan_poly) lies wholly in front (x0 > 0.05) or wholly past one profile width (x1 < -profile.width - 0.05). A row in the
    section band that is not drawn in the section is an issue."""
    main_id = main_axes_id(parent.spec.get("view"))
    pw = ctx.P.get("profile.width") if ctx.P is not None and ctx.P.has("profile.width") else 60.0
    # 1.5 (d) P6 (harness item, 1.5 (b) section 7 item 8: the converse on the multi-Axes figure): a row drawn in another
    # declared section Axes of the same plane (S6 section_full) is drawn in the section
    sec_ids = {d["id"] for d in declared_axes(parent.spec) if d["view"] in SECTION_VIEWS}
    entry_rows = _nd_rows(parent.spec) if CONVERSE_SKIPS_ENTRIES else set()
    out = []
    for pose in ctx.figs:
        feats = parent.stack["poses"][pose]["features"]
        for r in parent.spec.get("features", []):
            if set(row_axes(r, main_id)) & sec_ids or r.get("reference") or r.get("kind") in NO_AREA_KINDS:
                continue
            if r["id"] in entry_rows:   # 1.5 (d) P6b (Topologist P6i-top R-CV rule 1): judged by its not_drawn entry
                continue
            f = feats.get(r["id"]) or {}
            xb = stand_in_x(ctx.P, parent.stack, pose, r) or (f.get("place") or {}).get("x") or f.get("plan_x")
            if not xb:
                continue
            if not (xb[0] > TOL_Z or xb[1] < -pw - TOL_Z):
                out.append(f"{pose}/{r['id']}: plan x [{xb[0]:.2f}, {xb[1]:.2f}] lies in the section band and is not drawn in the section (section convention 4, converse)")
    return out


ND_OMIT = ("off_plane", "deferred", "hidden", "cropped", "pattern")
CONVERSE_SKIPS_ENTRIES = True   # R-CV rule 1 B plants False
_OTHER_STACKS = {}
ND_SAMPLE = 2.5   # omit: hidden sample step along r and z (mm), ends included


def _nd_steps(lo, hi, h=ND_SAMPLE):
    n = max(1, math.ceil((hi - lo) / h - 1e-9))
    return [lo + (hi - lo) * i / n for i in range(n + 1)]


def hidden_occluders(ctx, parent, pose, ax):
    """omit: hidden (h3) occluders at a pose, read from the rows drawn in the figure: [("cut", row, piece, (r, z_A) poly)]
    the section_true revolve half-profile pieces of each drawn row (plane_cuts ignored: the occluder is the profile;
    premise the K8 plane_cuts lint and section_true premise, drawn = spec), and [("whole", row, half-width, (z0, z1)
    z_A)] each drawn unsectioned row, drawn whole over its depth band. Feature voids in an occluder are neglected (the
    drafting convention, section.convention.omitted)."""
    import check_stack as _cs
    st = parent.stack["poses"][pose]
    names = st["vars_z_A"]
    drawn = tagged(ax)
    out = []
    for r in parent.spec.get("features", []):
        if not applies(r, pose) or r["id"] not in drawn or r.get("kind") in NO_AREA_KINDS or r.get("reference"):
            continue
        if r.get("section_true"):
            prof = {k: v for k, v in r.items() if k != "plane_cuts"}
            for nm, side, sp in section_true_polys(ctx.P, names, prof, z_S=False):
                if side > 0:
                    out.append(("cut", r["id"], nm, sp))
        elif r.get("section_class") == "unsectioned":
            f = st["features"].get(r["id"]) or {}
            band = (f.get("place") or {}).get("y") or f.get("depth")
            if f.get("z_min") is None or not band:
                continue
            z0, z1 = sorted((_cs.from_shop_floor(f["z_min"], ctx.P), _cs.from_shop_floor(f["z_max"], ctx.P)))
            out.append(("whole", r["id"], max(abs(v) for v in band), (z0, z1)))
    return out


def hidden_entry_issues(ctx, parent, e, head):
    """P5f (Topologist F5; Designer section 3: one hidden-detail convention): not_drawn omit: hidden. Premise of omitting a
    feature of a drawn row: it lies behind the plane and is occluded along its sight line (ASME Y14.3 omits hidden lines
    in a section; declared sub-artists are the stated exceptions). Entry {rows (parent row ids), theta [deg expressions],
    r [lo, hi], z [lo, hi] (z_A expressions over keys, R2-6), t (tangential half-width), source}. Samples: r and z at <=
    ND_SAMPLE with both ends, t at -t, 0, +t (theta shifted by atan(t / r), r_f = hypot(r, t)), at every figure pose
    where a listed row is drawn; x = r_f cos theta, u = r_f sin theta. (h1) |x| <= TOL_Z: the plane cuts the feature (draw
    it, or list it as a plane_cuts entry). (h2) x > TOL_Z: cut away with the front half, only when every listed row
    drawn at the pose is section_class cut (an unsectioned parent is drawn whole). (h3) x < -TOL_Z: an occluder drawn at
    the pose covers the sample: a section_true revolve piece whose chord [a, b] at z has a < r_f - TOL_Z and b > |u| +
    TOL_Z, or an unsectioned row drawn whole whose half-width exceeds |u| + TOL_Z over z (hidden_occluders)."""
    import check_stack as _cs
    out = []
    rows = {r["id"]: r for r in parent.spec.get("features", [])}
    need = ("rows", "theta", "r", "z")
    if any(not e.get(k) for k in need) or "t" not in e:
        return [f"spec error: not_drawn {head!r} hidden without {', '.join(k for k in need + ('t',) if k not in e or (k != 't' and not e.get(k)))}"]
    unknown = [i for i in e["rows"] if i not in rows]
    if unknown:
        return [f"spec error: not_drawn {head!r} hidden names unknown row(s) {', '.join(unknown)}"]
    for k in ("r", "z"):   # R2-6: bounds read keys or stack names (a stack name is evaluated from keys)
        lit = [v for v in e[k] if not ND_KEY_REF.search(str(v)) and not re.search(r"[A-Za-z_]", str(v))]
        if lit:
            out.append(f"spec error: not_drawn {head!r} {k} bound {lit[0]!r} reads no key: write it as an expression over keys (R2-6)")
    if out:
        return out
    for pose, fig in ctx.figs.items():
        if pose not in parent.stack["poses"]:
            continue
        ax = fig.axes[0]
        drawn = tagged(ax)
        par = [rows[i] for i in e["rows"] if applies(rows[i], pose) and i in drawn]
        if not par:
            continue
        names = parent.stack["poses"][pose]["vars_z_A"]
        ev = lambda x: float(_cs.eval_expr(str(x), ctx.P, names))  # noqa: E731
        r0, r1 = sorted(ev(v) for v in e["r"])
        z0, z1 = sorted(ev(v) for v in e["z"])
        t = abs(ev(e["t"]))
        occ = hidden_occluders(ctx, parent, pose, ax)
        all_cut = all(p.get("section_class") == "cut" for p in par)
        n = inpl = front = bad = 0
        ex = None
        for th0 in (ev(v) for v in e["theta"]):
            for rr in _nd_steps(r0, r1):
                for tt in sorted({-t, 0.0, t}):
                    th = th0 + math.degrees(math.atan2(tt, rr))
                    rf = math.hypot(rr, tt)
                    x, u = rf * math.cos(math.radians(th)), rf * math.sin(math.radians(th))
                    for zz in _nd_steps(z0, z1):
                        n += 1
                        if abs(x) <= TOL_Z:
                            inpl += 1
                        elif x > TOL_Z:
                            front += 0 if all_cut else 1
                        else:
                            hit = False
                            for kind, rid, nm, g in occ:
                                if kind == "whole":
                                    hit = g[0] - TOL_Z <= zz <= g[1] + TOL_Z and nm > abs(u) + TOL_Z
                                else:
                                    c = poly_chord(g, zz)
                                    hit = c is not None and c[0] < rf - TOL_Z and c[1] > abs(u) + TOL_Z
                                if hit:
                                    break
                            if not hit:
                                bad += 1
                                ex = ex or (th, rf, zz)
        if inpl:
            out.append(f"{pose}: not_drawn {head!r} hidden: {inpl} of {n} samples in the plane (|x| <= {TOL_Z:g}): draw it or list it as a plane_cuts entry (h1)")
        if front:
            out.append(f"{pose}: not_drawn {head!r} hidden: {front} of {n} samples in front of the plane on an unsectioned parent "
                       f"({', '.join(p['id'] for p in par if p.get('section_class') != 'cut')}), drawn whole: draw it (h2)")
        if bad:
            out.append(f"{pose}: not_drawn {head!r} hidden: {bad} of {n} samples behind the plane not occluded by a drawn row, e.g. theta "
                       f"{ex[0]:.1f}, r {ex[1]:.2f}, z_A {ex[2]:.2f}: draw it as hidden or state its convention (h3)")
    return out


def _other_sketch_bands(P, sketch, ids, pose):
    """{row id: (x0, x1)} plan x extent of rows of another sketch's spec at pose (its true plan outline: plan_outline)."""
    import check_stack as _cs
    from sketch_loader import load_spec as _ls
    key = (id(P), sketch)
    if key not in _OTHER_STACKS:
        sp = _ls(HERE / f"{sketch}_spec.yaml")
        _OTHER_STACKS[key] = (sp, _cs.evaluate_spec(P, sp))
    sp, st = _OTHER_STACKS[key]
    rows = {r["id"]: r for r in sp.get("features", [])}
    c = Ctx(P=P, spec=sp, figs={}, stack=st, view=sp.get("view"))
    out = {}
    pz = pose if pose in st["poses"] else next(iter(st["poses"]))
    for i in ids:
        if i not in rows:
            out[i] = None
            continue
        po = plan_outline(c, rows[i], pz)
        if po is None:
            f = st["poses"][pz]["features"].get(i) or {}
            xb = (f.get("place") or {}).get("x") or f.get("plan_x")
            out[i] = tuple(xb) if xb else None
        elif po[0] == "annulus":
            out[i] = (-po[1][1], po[1][1])
        else:
            xs = [v[0] for q in po[1] for v in q]
            out[i] = (min(xs), max(xs))
    return out


ND_KEY_REF = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_]")   # a dotted params or overlay key inside an expression


def cropped_entry_issues(ctx, parent, e, head, pose, feats):
    """1.5 (c) p5f-B (Software Engineer FIX 7 step 1): not_drawn omit: cropped. Premise of omitting a part that lies in the
    section band: the section is cropped at a stated level and the part lies wholly above it. Entry {rows (S3 row ids)
    and/or rows_s2 (S2 row ids), z_above (z_A expression over keys, R2-6)}. (k1) z_above reads a key; (k2) every named
    row's z_min at the figure pose (its own sketch's stack) is at or above the crop, z_S, within TOL_Z; (k3) the crop is
    drawn: no tagged area artist (not a line, arrow, callout or reference row) of the section Axes reaches above the crop
    by more than TOL_Z. x bands are not judged: the crop removes the part at every x."""
    import check_stack as _cs
    zx = e.get("z_above")
    ids = list(e.get("rows") or []) + [f"s2 {i}" for i in e.get("rows_s2") or []]
    if zx is None or not ids:
        return [f"spec error: not_drawn {head!r} cropped without " + ("z_above" if zx is None else "rows or rows_s2")]
    if not ND_KEY_REF.search(str(zx)):
        return [f"spec error: not_drawn {head!r} z_above {zx!r} reads no key: write it as an expression over keys (R2-6)"]
    names = parent.stack["poses"][pose]["vars_z_A"] if parent.stack and pose in parent.stack["poses"] else {}
    crop = _cs.to_shop_floor(float(_cs.eval_expr(str(zx), ctx.P, names)), ctx.P)
    out = []
    zmins = [(i, (feats.get(i) or {}).get("z_min")) for i in e.get("rows") or []]
    if e.get("rows_s2"):
        _other_sketch_bands(ctx.P, "s2", e["rows_s2"], pose)
        st = _OTHER_STACKS[(id(ctx.P), "s2")][1]
        pz = pose if pose in st["poses"] else next(iter(st["poses"]))
        zmins += [(f"s2 {i}", (st["poses"][pz]["features"].get(i) or {}).get("z_min")) for i in e["rows_s2"]]
    for nm, z in zmins:
        if z is None:
            out.append(f"spec error: not_drawn {head!r} names {nm} with no z band")
        elif z < crop - TOL_Z:
            out.append(f"{pose}: not_drawn {head!r} ({nm}) z_min {z:.2f} below the crop {zx} = {crop:.2f}: draw it or crop above it (k2)")
    rows = {r["id"]: r for r in (parent.spec or {}).get("features", [])}
    sec_ids = {d["id"] for d in declared_axes(parent.spec) if d["view"] in SECTION_VIEWS}
    for fig in ctx.figs.values():
        axs = [fig.axes[0]]
        if not CROPK3_MAIN_ONLY:   # 1.5 (d) P6c (Topologist P6i-top R-CV rule 2): every declared section Axes of the figure
            axs += [a_ for a_ in real_figure(fig).axes if a_ is not fig.axes[0] and getattr(a_, "sketch_axes", None) in sec_ids]
        for ax in axs:
            if ax is not fig.axes[0] and not CROPK3_P6C:
                ax.apply_aspect()   # FIX TP-P6k-1 (v1): the view as drawn (an adjustable 'datalim' aspect moves the limits at draw)
            top = max(ax.get_ylim())
            aid = getattr(ax, "sketch_axes", None) or "main"
            for gid, arts in tagged(ax).items():
                r = rows.get(gid.split(":")[0]) or {}
                if r.get("kind") in NO_AREA_KINDS or r.get("reference"):
                    continue
                for a in arts:
                    ys = [p[1] for poly in artist_polys(a) for p in poly]
                    if not ys or max(ys) <= crop + TOL_Z:
                        continue
                    boxed = (a.get_clip_path() is None) if CROPK3_P6C else _clip_box_is_axes(a, ax)
                    if ax is not fig.axes[0] and top <= crop + TOL_Z and a.get_clip_on() and boxed:
                        continue   # visible crop: the Axes ends at the crop and clips the artist at its box (R-CV rule 2 premise, TP-P6k-1 v2)
                    why = (f"Axes {aid} top {top:.2f} above the crop" if top > crop + TOL_Z else
                           ("drawn unclipped" if not a.get_clip_on() else "clip box is not the Axes box")) if ax is not fig.axes[0] else "above the crop"
                    out.append(f"{pose}: not_drawn {head!r} cropped at {crop:.2f}, but {gid} is drawn to z {max(ys):.2f} in Axes {aid}, {why} (k3)")
                    break
    return out


CROPK3_MAIN_ONLY = False   # RCV2-B form by deletion: True judges k3 on the first Axes only (pre-P6c)
CROPK3_P6C = False   # RCV2-B2 / B3 form by deletion: True restores the P6c relief (view top before the draw; any clip box without a clip path)


def _clip_box_is_axes(a, ax):
    """FIX TP-P6k-1 (v2): the artist's clip box is the Axes box within 0.5 px (matplotlib clips by the clip box and any clip
    path together, so a clip path does not void the relief)."""
    cb = a.get_clip_box()
    return cb is not None and max(abs(p - q) for p, q in zip(cb.extents, ax.bbox.extents)) <= 0.5


DEFERRED_OWNER = re.compile(r"^S(\d+)\b")


def deferred_sketch_issues(spec, e, head):
    """1.5 (d) P6b (Topologist P6i-top R-CV rule 3): a deferred not_drawn entry whose owner is a sketch (owner text
    'S<n> ...') and naming rows is judged: (d1) the owner spec has the same view and section plane; (d2) every row the
    entry names is declared in the owner's main section Axes. A deferred entry with a person as owner, or naming no rows
    (a part another sketch shows in its own view: S4's 0.75 m core in S1), stays listed."""
    m = DEFERRED_OWNER.match(str(e.get("owner") or ""))
    if not m or not e.get("rows"):   # judged when the entry names rows the owner sketch is to draw in this plane
        return []
    from sketch_loader import load_spec as _ls
    path = Path(__file__).resolve().parent / f"s{m.group(1)}_spec.yaml"
    if not path.is_file():
        return [f"spec error: not_drawn {head!r} deferred to S{m.group(1)}, no {path.name} (R-CV d1)"]
    own = _ls(path)
    out = []
    pl = lambda sp: str((sp.get("section") or {}).get("plane") or "").split("(")[0].strip()  # noqa: E731
    if own.get("view") != spec.get("view") or pl(own) != pl(spec):
        out.append(f"not_drawn {head!r} deferred to S{m.group(1)}: view {own.get('view')} / plane {pl(own)!r} differ from "
                   f"{spec.get('view')} / {pl(spec)!r} (R-CV d1)")
    main_id = main_axes_id(own.get("view"))
    orow = {r["id"]: r for r in own.get("features", [])}
    for i in e.get("rows") or []:
        r = orow.get(i)
        if r is None or main_id not in row_axes(r, main_id):
            out.append(f"not_drawn {head!r} deferred to S{m.group(1)}: row {i} not declared in its main section Axes (R-CV d2)")
    return out


def pattern_entry_issues(ctx, parent, e, head, pose):
    """1.5 (d) P6b (Topologist P6i-top R-PT): not_drawn omit: pattern, a conventional representation of repeated features
    (ASME Y14.3). Entry {of: parent row, count, r, phase (expression, or free for a rotating set)}. (q1) the parent row
    is drawn in this section Axes; (q2) phase given: the parent's drawn instances (pieces grouped by their u centre)
    stand exactly at the pattern positions theta = phase + 360 k / count with |r cos theta| <= TOL_Z, at u = r sin theta;
    (q3) phase free: exactly one instance per side at u = +-r."""
    import check_stack as _cs
    of = e.get("of")
    if not of or e.get("count") is None or e.get("r") is None or e.get("phase") is None:
        return [f"spec error: not_drawn {head!r} pattern without of, count, r and phase (R-PT)"]
    ax = next(iter(ctx.figs.values())).axes[0]
    pcs = pieces(ax, of)
    if not pcs:
        return [f"{pose}: not_drawn {head!r} pattern of {of}: {of} not drawn in this Axes (R-PT q1)"]
    ev = lambda x: float(_cs.eval_expr(str(x), ctx.P, {}))  # noqa: E731
    n, r = int(round(ev(e["count"]))), ev(e["r"])
    if str(e["phase"]) == "free":
        want = [-r, r]
    else:
        ph = ev(e["phase"])
        want = sorted(r * _cs.sind(ph + 360.0 * k / n) for k in range(n) if abs(r * _cs.cosd(ph + 360.0 * k / n)) <= TOL_Z)
    us = []
    for q in pcs:
        c = (min(p[0] for p in q) + max(p[0] for p in q)) / 2
        if not any(abs(c - u) <= TOL_Z for u in us):
            us.append(c)
    us.sort()
    if len(us) != len(want) or any(abs(a - b) > TOL_Z for a, b in zip(us, want)):
        return [f"{pose}: not_drawn {head!r} pattern of {of}: drawn instances at u {[round(u, 2) for u in us]} against the "
                f"in-plane positions {[round(u, 2) for u in want]} (R-PT q2, q3)"]
    return []


def not_drawn_band_issues(ctx, parent):
    """1.3 (h) r2 (Topologist TP1.3-12): the not_drawn converse of the section convention. Premise of omitting a part
    from a section: it lies wholly in front of the plane or wholly past one profile width behind it (clause 4), or its
    omission is deferred to a named owner. Every not_drawn entry carries omit: off_plane (with rows: S3 row ids,
    rows_s2: S2 row ids read on their true plan outline, or x: plan x bands [lo, hi], expressions allowed) or omit:
    deferred (with owner). An off_plane band that meets the section band (x0 <= 0.05 and x1 >= -profile.width - 0.05)
    is an issue: draw the part (beyond row) or state its convention. Deferred entries are listed, not judged. P5f
    (Topologist F5): omit: hidden, a hidden feature of a drawn row, judged at every figure pose (hidden_entry_issues)."""
    import check_stack as _cs
    spec = parent.spec or {}
    pw = ctx.P.get("profile.width") if ctx.P is not None and ctx.P.has("profile.width") else 60.0
    out = []
    pose = next(iter(ctx.figs), None) or (spec.get("section_figure") or {}).get("pose", "capture_end")
    feats = parent.stack["poses"][pose]["features"] if parent.stack and pose in parent.stack["poses"] else {}
    for e in spec.get("not_drawn") or []:
        e = e if isinstance(e, dict) else {"part": e}
        head = part_head(e.get("part"))
        om = e.get("omit")
        if om not in ND_OMIT:
            out.append(f"spec error: not_drawn {head!r} without omit (one of {', '.join(ND_OMIT)})")
            continue
        if om == "deferred":
            if not e.get("owner"):
                out.append(f"spec error: not_drawn {head!r} deferred with no owner")
            else:
                out += deferred_sketch_issues(spec, e, head)   # 1.5 (d) P6b (Topologist P6i-top R-CV rule 3)
            continue
        if om == "hidden":   # P5f (Topologist F5, Designer section 3)
            out += hidden_entry_issues(ctx, parent, e, head)
            continue
        if om == "cropped":   # 1.5 (c) p5f-B (Software Engineer FIX 7 step 1): the section cropped above a stated z
            out += cropped_entry_issues(ctx, parent, e, head, pose, feats)
            continue
        if om == "pattern":   # 1.5 (d) P6b (Topologist P6i-top R-PT): conventional representation of repeated features
            out += pattern_entry_issues(ctx, parent, e, head, pose)
            continue
        bands = []
        rws = {r["id"]: r for r in spec.get("features", [])}
        n_si = 0
        for i in e.get("rows") or []:
            f = feats.get(i) or {}
            sx = stand_in_x(ctx.P, parent.stack, pose, rws[i]) if i in rws else None
            xb = sx or (f.get("place") or {}).get("x") or f.get("plan_x")
            if not xb:
                out.append(f"spec error: not_drawn {head!r} names S3 row {i} with no plan x band")
                continue
            if sx is not None:   # R-ST: the centreline band, classes front (lo >= -0.05) and past
                if stand_in_class(sx, pw) not in ("front", "past"):
                    out.append(f"{pose}: not_drawn {head!r} ({i}) stand-in centreline x [{sx[0]:.2f}, {sx[1]:.2f}] is {stand_in_class(sx, pw)}, not front or past: draw it (R-ST)")
                n_si += 1
                continue
            bands.append((i, tuple(xb)))
        if e.get("rows_s2"):
            for i, xb in _other_sketch_bands(ctx.P, "s2", e["rows_s2"], pose).items():
                if xb is None:
                    out.append(f"spec error: not_drawn {head!r} names S2 row {i} with no plan outline")
                else:
                    bands.append((f"s2 {i}", xb))
        for k, b in enumerate(e.get("x") or []):
            lit = [v for v in b if not ND_KEY_REF.search(str(v))]   # 1.4 step 0 R5 a (Topologist NOTE R2-6)
            if lit:
                out.append(f"spec error: not_drawn {head!r} x band {k + 1} bound {lit[0]!r} reads no key: write it as an expression "
                           f"over keys (a key edit reaches it through keys_read and --stale; R2-6)")
            lo, hi = sorted(float(_cs.eval_expr(str(v), ctx.P, {})) for v in b)
            bands.append((f"x band {k + 1}", (lo, hi)))
        if not bands and not n_si:
            out.append(f"spec error: not_drawn {head!r} off_plane with no rows, rows_s2 or x band")
            continue
        for nm, (lo, hi) in bands:
            if not (lo > TOL_Z or hi < -pw - TOL_Z):
                out.append(f"{pose}: not_drawn {head!r} ({nm}) plan x [{lo:.2f}, {hi:.2f}] lies in the section band "
                           f"(0 to -{pw:g}): draw it as a beyond row or state its convention (TP1.3-12)")
    return out


def mirror_radial_issue(me, pl, plan):
    """P5f (Topologist FIX 6): plan only. In the radial frame at the placed theta (to_ut), every vertex (u, t) of every
    drawn piece has a partner (u, -t) in the same piece within TOL_Z: the part is symmetric about its own radial line."""
    if not plan or not pl:
        return "needs plan_xy and a place"
    for P in me:
        ut = to_ut(P, pl["theta"])
        for u, t in ut:
            if not any(abs(u - u2) <= TOL_Z and abs(t + t2) <= TOL_Z for u2, t2 in ut):
                return f"vertex (u {u:.2f}, t {t:.2f}) has no mirror (u, -t) about the radial at theta {pl['theta']:g}"
    return None


def section_u_pieces(ctx, pose, row):
    """Spec section_u pieces of a row at a pose as (u0, u1, z0, z1), u along +Y, z in z_S."""
    import check_stack as _cs
    names = ctx.stack["poses"][pose]["vars_z_A"]
    out = []
    for pc in row.get("section_u") or []:
        u0, u1 = sorted((_cs.eval_expr(pc[0], ctx.P, names), _cs.eval_expr(pc[1], ctx.P, names)))
        z0, z1 = sorted((_cs.to_shop_floor(_cs.eval_expr(pc[2], ctx.P, names), ctx.P), _cs.to_shop_floor(_cs.eval_expr(pc[3], ctx.P, names), ctx.P)))
        out.append((u0, u1, z0, z1))
    return out


def section_u_issues(ctx, pose, row, me):
    """1.3 P4 (s3_spec section_u): premise of reading a section row's drawn pieces as its true section: each spec piece
    [u0, u1, z0, z1] is drawn (a drawn piece with that bounding box within TOL_Z) and every drawn piece is a spec piece."""
    spec_p = section_u_pieces(ctx, pose, row)
    drawn = [bbox([P]) for P in me if len(P) >= 3]
    near = lambda a, b: all(abs(x - y) <= TOL_Z for x, y in zip(a, b))  # noqa: E731
    out = []
    for sp in spec_p:
        if not any(near(sp, d) for d in drawn):
            out.append(f"spec piece u [{sp[0]:.2f}, {sp[1]:.2f}] z [{sp[2]:.2f}, {sp[3]:.2f}] not drawn")
    for d in drawn:
        if not any(near(sp, d) for sp in spec_p):
            out.append(f"drawn piece u [{d[0]:.2f}, {d[1]:.2f}] z [{d[2]:.2f}, {d[3]:.2f}] is no spec piece")
    return out


def section_convention_issues(ctx, ax, pose):
    """1.3 P4: the renderer section convention as a check, per section Axes and pose.
    (1) cut: every area artist hatched with its material pattern; the plane cuts the row (depth band reaches x = 0).
    (2) unsectioned: no hatch; drawn above every cut artist (zorder).
    (3) beyond: no hatch; wholly behind drawn cut pieces -> dashed, wholly visible -> solid, partly -> split required;
        depth band within 0 >= x >= -profile.width.
    (4) omitted: no drawn row lies in front of the plane (depth band x > 0) or wholly past one profile width (x <
        -profile.width): such rows are not drawn and are named in the figure note.
    (5) every area row of the section Axes carries a section_class (spec error otherwise).
    Depth is the reflected stack depth (plan x band). Returns (tests, issues)."""
    rows = ctx.spec.get("features", [])
    pw = ctx.P.get("profile.width") if ctx.P is not None and ctx.P.has("profile.width") else 60.0
    cut = _cut_polys(ctx, ax)
    cut_z = max([a.get_zorder() for r in rows if r.get("section_class") == "cut" for a in _area_artists(ax, r["id"])] or [0])
    n, out = 0, []
    for r in rows:
        fid, cls = r["id"], r.get("section_class")
        arts = _area_artists(ax, fid)
        drawn = bool(tagged(ax).get(fid))
        if r.get("kind") in NO_AREA_KINDS or r.get("reference"):
            continue
        if cls not in SECTION_CLASSES:
            out.append(f"{pose}/{fid}: spec error, section_class {cls!r} (known: {', '.join(SECTION_CLASSES)})")
            continue
        dep = _feat(ctx, pose, fid).get("depth")
        sx = stand_in_x(ctx.P, ctx.stack, pose, r) if ctx.stack else None   # 1.5 (d) P6b (R-ST): centreline depth of a stand-in
        if sx is not None:
            dep = sx
            if drawn and stand_in_class(sx, pw) == "crossing":
                out.append(f"{pose}/{fid}: stand-in centreline crosses the plane (x [{sx[0]:.2f}, {sx[1]:.2f}]) drawn whole; clip it at x = 0 (R-ST)")
        if drawn and dep:
            n += 1
            if dep[0] > TOL_Z:
                out.append(f"{pose}/{fid}: drawn in front of the plane (depth x [{dep[0]:.2f}, {dep[1]:.2f}]); omit it and name it in the figure note (section convention 4)")
                continue
            if dep[1] < -pw - TOL_Z:
                out.append(f"{pose}/{fid}: drawn past one profile width behind the plane (depth x [{dep[0]:.2f}, {dep[1]:.2f}], limit -{pw:g}); omit it (section convention 4)")
                continue
        for a in arts:
            if getattr(a, "_sc_hidden_copy", False):   # 1.3 (h) r2: judged by clause (6b)
                continue
            n += 1
            h = a.get_hatch()
            if cls == "cut":
                want = cut_hatch(ctx, pose, r, a)   # 1.3 (h) r2: hatch_split pieces above the split carry the alternate
                if not h:
                    out.append(f"{pose}/{fid}: cut row drawn without hatch (section convention 1)")
                elif h != want:
                    out.append(f"{pose}/{fid}: hatch {h!r} against material {r.get('hatch')} {want!r} (section convention 1)")
            elif cls == "unsectioned":
                if h:
                    out.append(f"{pose}/{fid}: unsectioned row hatched {h!r} (section convention 2: outline over the hatch)")
                elif a.get_zorder() <= cut_z:
                    out.append(f"{pose}/{fid}: unsectioned outline at zorder {a.get_zorder():g}, not above the cut hatch ({cut_z:g}) (section convention 2)")
            elif cls == "beyond":
                if h:
                    out.append(f"{pose}/{fid}: beyond row hatched {h!r} (section convention 3)")
                if getattr(a, "_sc_depth", None) is not None:
                    continue   # P9b: styled by the depth convention ((i) and (ii)); judged by HDEP (depth_issues)
                ins, outs = _behind(a, cut)
                dashed = a.get_linestyle() not in SOLID_STYLES
                if ins and outs:
                    out.append(f"{pose}/{fid}: beyond piece partly behind a cut part ({ins} of {ins + outs} samples): draw visible and hidden parts as separate pieces (section convention 3)")
                elif ins and not dashed:
                    out.append(f"{pose}/{fid}: beyond piece behind a cut part drawn solid; edges behind a cut part are dashed (section convention 3)")
                elif outs and dashed:
                    out.append(f"{pose}/{fid}: visible beyond piece drawn dashed (section convention 3)")
        if cls == "beyond" and dep and drawn and (dep[1] > TOL_Z):
            out.append(f"{pose}/{fid}: beyond row reaches in front of the plane (depth x up to {dep[1]:.2f}) (section convention 3)")
        if cls == "unsectioned" and dep and drawn and not (dep[0] <= TOL_Z and dep[1] >= -TOL_Z):   # P5f (TP FIX 3 a)
            out.append(f"{pose}/{fid}: unsectioned row whose axis is not in the plane (depth x [{dep[0]:.2f}, {dep[1]:.2f}]) (section convention 2)")
        if cls == "cut" and dep and drawn and not (dep[0] <= TOL_Z and dep[1] >= -TOL_Z):
            out.append(f"{pose}/{fid}: cut row the plane x = 0 does not cut (depth x [{dep[0]:.2f}, {dep[1]:.2f}]) (section convention 1)")
    out += occlusion_issues(ctx, ax, pose)   # 1.3 (h) r2: clause (6), Topologist TP1.3-11
    out += [f"{pose}: {m}" for m in hatch_alt_issues(ctx.spec)]   # 1.3 (h) r2: TP1.3-14
    adj = hatch_adjacency_issues(ctx, ax, pose)   # 1.4 P2f: Designer P3a FIX 2 premise lint
    n += 1 if ((ctx.spec or {}).get("section") or {}).get("hatch_adjacency_gap") is not None else 0
    out += adj
    return n, out


# ======================================================================== 1.4 P4: section_true (true sections), S4 sub-artists

PIECE_ATTR = "_sc_piece"   # artist attribute: the section_true piece name a drawn area stands for (draw_piece)


def _dedup(poly, tol=1e-9):
    out = []
    for v in poly:
        if not out or math.hypot(v[0] - out[-1][0], v[1] - out[-1][1]) > tol:
            out.append((float(v[0]), float(v[1])))
    if len(out) > 1 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) <= tol:
        out.pop()
    return out


def poly_match(a, b, tol=TOL_Z):
    """Two drawn polygons are the same piece: equal vertex count (consecutive and closing duplicates dropped) and every
    vertex of each within tol of a vertex of the other."""
    a, b = _dedup(a), _dedup(b)
    if len(a) != len(b):
        return False
    near = lambda p, Q: any(math.hypot(p[0] - q[0], p[1] - q[1]) <= tol for q in Q)  # noqa: E731
    return all(near(p, b) for p in a) and all(near(q, a) for q in b)


def section_pieces(P, names, row, zr):
    """1.5 (d) P6: a round row's spec section as [(r_in, r_out, z_lo, z_hi)] in z_S: section [r_in, r_out] spans the row's
    drawn z band zr = (z_min, z_max) (z_S); section [[r_in, r_out, z_lo, z_hi], ...] carries z_A expressions."""
    import check_stack as _cs
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    sec = row.get("section") or []
    pcs = sec if sec and isinstance(sec[0], (list, tuple)) else ([sec] if sec else [])
    out = []
    for pc in pcs:
        r0, r1 = sorted((ev(pc[0]), ev(pc[1])))
        lo, hi = (_cs.to_shop_floor(ev(pc[2]), P), _cs.to_shop_floor(ev(pc[3]), P)) if len(pc) > 2 else tuple(zr)
        out.append((r0, r1, lo, hi))
    return out


def bevel_tooth_rim(P, names, fid):
    """1.5 (d) P6: +r tooth-rim section [(r, z_S)] of the drill bevel (teeth down, rim top on the flange underside) or the
    iris bevel (teeth up, rim bottom on the rim top) from the tooth-corner keys; the four-vertex piece K8 face_rises and
    taper read (TP1.5c-1). None for any other row."""
    import check_stack as _cs
    zs = lambda e: _cs.to_shop_floor(float(_cs.eval_expr(e, P, names)), P)  # noqa: E731
    toe, heel = P.get("gear.toe_tip_r"), P.get("gear.heel_tip_r")
    if fid == "drill_bevel":
        zb = zs("tip + drill.cap_top_above_tip")
        return [(toe, zs("tip + gear.toe_tip_above_tip")), (heel, zs("tip + gear.heel_tip_above_tip")), (heel, zb), (toe, zb)]
    if fid == "iris_bevel":
        zb = zs("tip + gear.iris_rim_top_above_tip")
        return [(toe, zb), (heel, zb), (heel, zs("tip + gear.iris_heel_tip_above_tip")), (toe, zs("tip + gear.iris_toe_tip_above_tip"))]
    return None


def top_end_half_pieces(P, names, row, zr=None):
    """1.5 (d) P6: +r half-section polygons [[(r, z_S)]] of a drill-axis row of the 12.1 top end (back cap, flange, drill and
    iris bevels): the spec section pieces, plus the bevel tooth rim (bevel_tooth_rim); a row with neither is one piece
    from the axis to its place half_width over its z_rule band (zr, z_S; evaluated from the row when None)."""
    import check_stack as _cs
    if zr is None:
        zr = tuple(_cs.to_shop_floor(float(_cs.eval_expr(str(row["z_rule"][k]), P, names)), P) for k in ("z_min", "z_max"))
    out = [[(r0, lo), (r1, lo), (r1, hi), (r0, hi)] for r0, r1, lo, hi in section_pieces(P, names, row, zr)]
    rim = bevel_tooth_rim(P, names, row["id"])
    if rim:
        out.append(rim)
    if not out:
        hw = float(_cs.eval_expr(str(row["place"]["half_width"]), P, names))
        out.append([(0.0, zr[0]), (hw, zr[0]), (hw, zr[1]), (0.0, zr[1])])
    return out


def section_true_polys(P, names, row, z_S=True):
    """1.4 P4 (s4_spec section_true): [(piece name, side, polygon)] of a row's true section in the view plane, mirrored
    about u = 0 (side +1 at u > 0, -1 at u < 0), z in z_S (z_A when z_S is False). A rectangle piece is [r_in, r_out,
    z_lo, z_hi]; {poly: [[r, z], ...]} is a convex polygon. plane_cuts [{piece, side}] leave that piece out on that side
    (outside X1, Loftsman P3b O2 (iii)). Mirroring is keyed on the field, never on `axis` (Loftsman P3b O2)."""
    import check_stack as _cs
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    zc = (lambda z: _cs.to_shop_floor(z, P)) if z_S else (lambda z: z)
    cuts = {(c.get("piece"), c.get("side")) for c in row.get("plane_cuts") or []}
    out = []
    for name, spec in (row.get("section_true") or {}).items():
        if isinstance(spec, dict):
            rz = [(ev(r), zc(ev(z))) for r, z in spec["poly"]]
        else:
            r0, r1, z0, z1 = (ev(v) for v in spec)
            rz = [(r0, zc(z0)), (r1, zc(z0)), (r1, zc(z1)), (r0, zc(z1))]
        for side, tag in ((1, "+u"), (-1, "-u")):
            if (name, tag) in cuts:
                continue
            pts = [(side * r, z) for r, z in rz]
            out.append((name, side, pts if side > 0 else pts[::-1]))
    return out


GROOVE_N_ARC = 32   # 1.5 (d) P6: arc samples of a section_arc groove piece (the drawn and the checked piece; not geometry)
GROOVE_TYPES = ("section_poly", "section_arc")   # 1.5 (c) section-piece types (Designer FIX 8, Loftsman FIX 6)


def groove_section_polys(P, names, row, z_S=True, n_arc=GROOVE_N_ARC):
    """1.5 (c) section-piece types the race inserts need (Designer 1.5 (b) FIX 8; Loftsman 1.5 (b) FIX 6, P2 re-check
    FIX 6): [(side, polygon)] of a round row's cut, mirrored about u = 0, with its groove taken out of the rectangle
    [section r_in, r_out] x [z_rule z_min, z_max]. section_poly {points: [[r, z], ...]}: a polygon notch whose end points
    lie on the top face (the V groove, cut from the top); section_arc {centre: [r, z], r: R, open: underside}: the part of
    the rectangle inside the circle is removed (the arc notch, open on the underside). z in z_S (z_A when z_S False).
    A row with neither field returns []. The polygon is not convex (sketch_common.min_distance does not apply to it).
    1.5 (c) fix pass (Topologist TP1.5c-4), premise of the piece type: section_arc.open is read and only `underside` has a
    drawer (any other value raises ValueError); the first and last section_poly points lie on the top face (z_rule z_max)
    within TOL_Z (else ValueError). groove_seat_side gives the side of the ball centre the seat contacts lie on."""
    import check_stack as _cs
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    zc = (lambda z: _cs.to_shop_floor(z, P)) if z_S else (lambda z: z)
    if not (row.get("section_poly") or row.get("section_arc")):
        return []
    sec = row["section"]
    r0, r1 = ev(sec[0]), ev(sec[1])
    z0, z1 = zc(ev(row["z_rule"]["z_min"])), zc(ev(row["z_rule"]["z_max"]))
    if row.get("section_poly"):
        pts = [(ev(r), zc(ev(z))) for r, z in row["section_poly"]["points"]]
        for nm, v in (("first", pts[0]), ("last", pts[-1])):
            if abs(v[1] - z1) > TOL_Z:
                raise ValueError(f"{row['id']}: section_poly {nm} point z {v[1]:.2f} not on the top face {z1:.2f} (TP1.5c-4 premise)")
        notch = sorted([(ev(r), zc(ev(z))) for r, z in row["section_poly"]["points"]], key=lambda v: -v[0])
        rz = [(r0, z0), (r1, z0), (r1, z1)] + notch + [(r0, z1)]
    else:
        a = row["section_arc"]
        if a.get("open", "underside") != "underside":
            raise ValueError(f"{row['id']}: section_arc open {a.get('open')!r} has no drawer (underside only; TP1.5c-4)")
        cr, cz, R = ev(a["centre"][0]), zc(ev(a["centre"][1])), ev(a["r"])
        if abs(z0 - cz) >= R:
            rz = [(r0, z0), (r1, z0), (r1, z1), (r0, z1)]
        else:
            h = math.sqrt(R * R - (z0 - cz) ** 2)
            t0 = math.atan2(z0 - cz, -h)          # left end on the underside
            t1 = math.atan2(z0 - cz, h)           # right end
            if t0 < t1:
                t0 += 2 * math.pi
            arc = [(cr + R * math.cos(t0 + (t1 - t0) * k / n_arc), cz + R * math.sin(t0 + (t1 - t0) * k / n_arc)) for k in range(n_arc + 1)]
            rz = [(r0, z0)] + arc + [(r1, z0), (r1, z1), (r0, z1)]
    out = []
    for side in (1, -1):
        pts = [(side * r, z) for r, z in rz]
        out.append((side, pts if side > 0 else pts[::-1]))
    return out


def groove_seat_side(row):
    """1.5 (c) TP1.5c-3 / -4: the side of a seated ball's centre its contacts lie on, from the groove type: section_poly
    (V cut from the top face) -1 (contacts below the centre); section_arc open underside +1 (contacts above); None for a
    row without a groove type."""
    if row.get("section_poly"):
        return -1
    if row.get("section_arc"):
        if row["section_arc"].get("open", "underside") != "underside":
            raise ValueError(f"{row['id']}: section_arc open {row['section_arc'].get('open')!r} has no drawer (underside only)")
        return 1
    return None


def st_polys(ctx, pose, row):
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    return section_true_polys(ctx.P, names, row)


def draw_piece(ax, fid, name, pts, **kw):
    """Draw one section_true piece as a closed unfilled Polygon tagged gid = fid and PIECE_ATTR = name."""
    kw.setdefault("fill", False)
    a = draw(fid, Polygon(pts, closed=True, **kw), ax)
    setattr(a, PIECE_ATTR, name)
    return a


def _piece_artists(ax, fid):
    return [a for a in tagged(ax).get(fid, []) if isinstance(a, Patch) and not getattr(a, "_sc_hidden_copy", False)
            and not isinstance(a, FancyArrowPatch)]


def named_pieces(ax, fid, names):
    """Drawn polygons of row fid whose artists carry a piece name in names (str or list)."""
    names = [names] if isinstance(names, str) else list(names)
    return [P for a in _piece_artists(ax, fid) if getattr(a, PIECE_ATTR, None) in names for P in artist_polys(a) if len(P) >= 3]


def section_true_issues(ctx, ax, pose, row):
    """1.4 P4 (O7), premise of reading a row's drawn pieces as its true section (K5 admission, K8 piece / of_piece,
    K7): every spec piece (name, side; plane_cuts applied) is drawn as an artist carrying that piece name whose polygon
    equals the spec polygon within TOL_Z (poly_match), and every drawn area artist of the row carries a piece name and
    equals that spec piece on one side. Scope: every row with section_true in a side or section view.
    P5f (Topologist F2 c): every plane_cuts entry carries theta, and the cut lies on its side of the plane: theta 90 for
    side +u, 270 for side -u (mod 360, within 1e-6; sign(sin theta) = side), the premise of reading the revolve profile
    with plane_cuts ignored (wing (iii), not_drawn omit: hidden (h3))."""
    spec = st_polys(ctx, pose, row)
    arts = _piece_artists(ax, row["id"])
    out = []
    for c in row.get("plane_cuts") or []:
        if c.get("theta") is None:
            out.append(f"plane_cuts {c.get('piece')} {c.get('side')}: spec error, no theta (the azimuth of the cut on the plane)")
            continue
        th = _ev(ctx, pose, c["theta"]) % 360.0
        want = {"+u": 90.0, "-u": 270.0}.get(c.get("side"))
        if want is None or abs(th - want) > 1e-6:
            out.append(f"plane_cuts {c.get('piece')} {c.get('side')}: theta {th:g} does not lie on side {c.get('side')} of the plane "
                       f"(90 for +u, 270 for -u)")
    for name, side, sp in spec:
        if not any(getattr(a, PIECE_ATTR, None) == name and any(poly_match(P, sp) for P in artist_polys(a)) for a in arts):
            out.append(f"piece {name} ({'+u' if side > 0 else '-u'}) not drawn as specified")
    for a in arts:
        nm = getattr(a, PIECE_ATTR, None)
        if nm is None:
            out.append(f"drawn {type(a).__name__} carries no section_true piece name")
            continue
        cand = [sp for n_, _, sp in spec if n_ == nm]
        if not cand:
            out.append(f"drawn piece {nm} is no section_true piece (or cut by plane_cuts)")
        elif not all(any(poly_match(P, sp) for sp in cand) for P in artist_polys(a) if len(P) >= 3):
            out.append(f"drawn piece {nm} differs from its spec polygon")
    return out


def st_admitted(ctx, pose, row, a):
    """K5 admission (1.4 P4, O7): an area artist of a section_true row that carries a piece name and equals that spec
    piece (poly_match) is the true section, admitted at any vertex count (receiver rim 5, collet cone 4 on a cone or
    cylinder row); the premise is section_true_issues (K8)."""
    nm = getattr(a, PIECE_ATTR, None)
    if nm is None or not row.get("section_true"):
        return False
    cand = [sp for n_, _, sp in st_polys(ctx, pose, row) if n_ == nm]
    polys = [P for P in artist_polys(a) if len(P) >= 3]
    return bool(polys) and bool(cand) and all(any(poly_match(P, sp) for sp in cand) for P in polys)


def inner_edge(poly, tol=TOL_Z):
    """The non-horizontal edge of a piece nearest the axis (least mean |u|): ((u0, z0), (u1, z1)) ordered by z."""
    n = len(poly)
    eds = [(poly[i], poly[(i + 1) % n]) for i in range(n) if abs(poly[i][1] - poly[(i + 1) % n][1]) > tol]
    if not eds:
        return None
    a, b = min(eds, key=lambda e: (abs(e[0][0]) + abs(e[1][0])) / 2)
    return (a, b) if a[1] <= b[1] else (b, a)


def vertical_edge_issue(polys, tol=TOL_Z):
    """S4-d (Sean STOP S4-A; TP1.1-4): the inner (bore) edge of every selected piece keeps u constant within tol."""
    if not polys:
        return "no piece drawn"
    for k, P in enumerate(polys):
        e = inner_edge(P, tol)
        if e is None:
            return f"piece {k}: no non-horizontal edge"
        if abs(e[1][0] - e[0][0]) > tol:
            return f"piece {k}: inner edge u {e[0][0]:.2f} at z {e[0][1]:.2f} to u {e[1][0]:.2f} at z {e[1][1]:.2f} (du {abs(e[1][0] - e[0][0]):.2f} > {tol:g})"
    return None


def inner_taper_issue(polys, narrows, tol=TOL_Z):
    """Taper on the inner (bore) edge (holder cone: the bore narrows upward while the material widens): narrows up needs
    |u| at the edge top < |u| at its bottom - tol; down the converse."""
    for k, P in enumerate(polys):
        e = inner_edge(P, tol)
        if e is None:
            return f"piece {k}: no inner edge"
        lo, hi = abs(e[0][0]), abs(e[1][0])
        ok = hi < lo - tol if narrows == "up" else lo < hi - tol if narrows == "down" else None
        if ok is None:
            return f"unknown taper {narrows!r} on the inner edge"
        if not ok:
            return f"piece {k}: inner edge |u| {lo:.2f} at the bottom, {hi:.2f} at the top"
    return None


def _ev_S(ctx, pose, e):
    return _z_S_expr(ctx, pose, str(e))


def _ev(ctx, pose, e):
    import check_stack as _cs
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    return float(_cs.eval_expr(str(e), ctx.P, names))


def _side_polys(own, sign):
    polys = [P for a in own for P in artist_polys(a) if len(P) >= 3]
    return [P for P in polys if (centroid([P])[0] > 0) == (sign > 0)]


def slit_spec(rows, prow):
    sl = prow.get("slits") or {}
    if sl.get("same_as"):
        sl = (rows.get(sl["same_as"]) or {}).get("slits") or {}
    return sl


def poly_chord(poly, z, tol=1e-9):
    """(lo, hi) x interval of a convex drawn polygon at height z, or None (P5f, Topologist F1, F2, F5)."""
    xs, n = [], len(poly)
    for i in range(n):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % n]
        if abs(z1 - z0) <= 1e-12:
            if abs(z - z0) <= tol:
                xs += [x0, x1]
            continue
        if min(z0, z1) - tol <= z <= max(z0, z1) + tol:
            xs.append(x0 + (x1 - x0) * (z - z0) / (z1 - z0))
    return (min(xs), max(xs)) if xs else None


def union_chords(polys, z, tol=TOL_Z):
    """Merged x intervals of the pieces at height z (pieces meeting within tol are one interval)."""
    iv = sorted(c for c in (poly_chord(P, z) for P in polys) if c)
    out = []
    for a, b in iv:
        if out and a <= out[-1][1] + tol:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def slit_issues(ctx, ax, pose, prow, arts, own, rows):
    """1.4 P4 tick admission for the section-view tick class (collet:slits; Topologist P2r 3.1, Designer/Topologist form
    (a)). Premise: a slit behind the plane is shown by one dashed line per declared slit, from its open face to its closed
    end, with a dashed horizontal tick across the wall at the closed end, and the line states nothing else. Spec slits
    {count_drawn, lines [{side, theta, open, from, to}], tick: wall} (same_as: another row's slits). (i0) spec lint: every
    line's slit lies behind the plane, cos(theta) < 0 (the premise of (iv); P5f, Topologist F1 c). (n) count: count_drawn
    vertical lines and as many ticks, one per spec line, every artist a two-vertex Line2D; each drawn line is read as the
    spec line of nearest z mid. (i) sign: sin(theta) x u_drawn > 0 (the line sits on the side the slit lies). (ii)
    containment: every point of the line, sampled at <= 0.5 with both ends, inside the union of the row's drawn pieces on
    the line's side within TOL_Z (P5f, Topologist F1 b: the convex hull admitted the foot-step triangle). (iii) open face:
    the open end (top or bottom) at the side pieces' z extreme and on a horizontal face edge there (face_spans). (iv)
    dashed (hidden: the slit lies behind the plane). (t) the closed end at the spec closed z and one horizontal tick
    there on the line's side, spanning the wall: its ends equal the ends of the union chord of the side pieces that holds
    the line at the closed z within TOL_Z, so the tick lies inside the part (P5f, Topologist F1 a), and dashed (F1 d).
    Scope: every row with sub_artists slits in a side or section view."""
    fid = prow["id"]
    if ctx.view not in SIDE_VIEWS:
        return [f"slits on {fid} admitted in a side or section view only (view {ctx.view})"]
    sl = slit_spec(rows, prow)
    lines = sl.get("lines") or []
    if not lines or "count_drawn" not in sl:
        return [f"slits on {fid} without slits.lines / count_drawn in the spec"]
    if sl.get("tick") != "wall":
        return [f"slits on {fid}: spec error, slits.tick {sl.get('tick')!r} (the tick spans the wall: tick: wall; P5f, Topologist F1 a)"]
    behind = []
    for ln in lines:   # (i0)
        th = _ev(ctx, pose, ln["theta"])
        if math.cos(math.radians(th)) >= 0:
            behind.append(f"slits on {fid}: spec line theta {th:.0f} has cos(theta) {math.cos(math.radians(th)):+.4f} >= 0, "
                          f"not behind the plane (a slit in front is cut away; one in the plane is drawn) (i0)")
    if behind:
        return behind
    out, verts, ticks = [], [], []
    for a in arts:
        if not isinstance(a, Line2D) or len(artist_polys(a)[0]) != 2:
            out.append(f"slits on {fid}: {type(a).__name__} is not a two-vertex Line2D (n)")
            continue
        (xa, za), (xb, zb) = artist_polys(a)[0]
        if abs(za - zb) <= TOL_Z:
            ticks.append(a)
        elif abs(xa - xb) <= TOL_Z:
            verts.append(a)
        else:
            out.append(f"slits on {fid}: line neither vertical nor horizontal (n)")
    want_n = int(sl["count_drawn"])
    if len(verts) != want_n or len(lines) != want_n or len(ticks) != want_n:
        out.append(f"slits on {fid}: {len(verts)} slit line(s) and {len(ticks)} tick(s) drawn, count_drawn {want_n}, spec lines {len(lines)} (n)")
    if out:
        return out
    spec_l = []
    for ln in lines:
        z0, z1 = sorted((_ev_S(ctx, pose, ln["from"]), _ev_S(ctx, pose, ln["to"])))
        spec_l.append((ln, z0, z1, math.sin(math.radians(_ev(ctx, pose, ln["theta"])))))
    used = set()
    for a in verts:
        (xa, za), (xb, zb) = artist_polys(a)[0]
        u, lo, hi = (xa + xb) / 2, min(za, zb), max(za, zb)
        k = min((i for i in range(len(spec_l)) if i not in used), key=lambda i: abs((spec_l[i][1] + spec_l[i][2]) / 2 - (lo + hi) / 2))
        used.add(k)
        ln, s0, s1, sn = spec_l[k]
        tag = f"slits on {fid}, theta {_ev(ctx, pose, ln['theta']):.0f} line at u {u:.2f}"
        if sn * u <= 0:   # (i)
            out.append(f"{tag}: sin(theta) {sn:+.4f} x u {u:+.2f} <= 0, drawn on the far side (i)")
        side = _side_polys(own, 1 if u > 0 else -1)
        if not side:
            out.append(f"{tag}: no drawn piece of {fid} on that side (ii)")
            continue
        ns = max(1, math.ceil((hi - lo) / 0.5))
        miss = [z for z in (lo + (hi - lo) * i / ns for i in range(ns + 1))
                if not any(a - TOL_Z <= u <= b + TOL_Z for a, b in union_chords(side, z))]
        if miss:   # (ii)
            out.append(f"{tag}: leaves the drawn {fid} (z {lo:.2f} to {hi:.2f}; {len(miss)} of {ns + 1} samples outside the union of its pieces "
                       f"on that side, e.g. z {miss[0]:.2f}) (ii)")
        top = ln.get("open") == "top"
        zf = extent_z(side)[1] if top else extent_z(side)[0]
        ze = hi if top else lo
        spans = face_spans(side, zf)
        if abs(ze - zf) > TOL_Z or not any(s0_ - TOL_Z <= u <= s1_ + TOL_Z for s0_, s1_ in spans):   # (iii)
            out.append(f"{tag}: open {ln.get('open')} end at z {ze:.2f} does not meet the {ln.get('open')} face (z {zf:.2f}, "
                       f"spans {', '.join(f'{x0:.2f} to {x1:.2f}' for x0, x1 in spans) or 'none'}) (iii)")
        if a.get_linestyle() in SOLID_STYLES:   # (iv)
            out.append(f"{tag}: drawn solid (hidden: the slit lies behind the plane) (iv)")
        zc = lo if top else hi
        zc_spec = s0 if top else s1
        tk = [t for t in ticks if (sum(v[0] for v in artist_polys(t)[0]) > 0) == (u > 0)
              and abs(artist_polys(t)[0][0][1] - zc) <= TOL_Z]
        wall = next(((a, b) for a, b in union_chords(side, zc) if a - TOL_Z <= u <= b + TOL_Z), None)
        if abs(zc - zc_spec) > TOL_Z or len(tk) != 1 or wall is None:   # (t)
            out.append(f"{tag}: closed end at z {zc:.2f} (spec {zc_spec:.2f}) needs one horizontal tick across the wall ({len(tk)} found"
                       f"{'' if wall else ', no wall chord holds the line'}) (t)")
        else:
            t0, t1 = sorted(v[0] for v in artist_polys(tk[0])[0])
            if abs(t0 - wall[0]) > TOL_Z or abs(t1 - wall[1]) > TOL_Z:
                out.append(f"{tag}: tick u [{t0:.2f}, {t1:.2f}] at z {zc:.2f} against the wall {wall[0]:.2f} to {wall[1]:.2f} "
                           f"(tick: wall; a tick past the wall leaves the part) (t)")
            if tk[0].get_linestyle() in SOLID_STYLES:
                out.append(f"{tag}: tick drawn solid (hidden: the closed end lies behind the plane) (iv)")
    return out


def wing_issues(ctx, ax, pose, prow, arts, own):
    """1.4 P4 beyond sub-artist admission by declared x_band (Designer P3a O3; Topologist signs at (c)): a part of a row
    lying past the beyond band (0 > x >= -profile.width, section convention 3) is admitted only as a hidden outline
    occluded by its own row. Spec wing {u, z, x_band}. (w0) x_band declared (else the part is refused, as K8-B74 refuses a
    beyond row past the band). (i) every artist dashed, unfilled and unhatched (a hatch reads as cut material; P5f,
    Designer N1). (ii) drawn u and z extents equal wing.u and wing.z (z_S) within TOL_Z. (iii) P5f (Topologist F2,
    Designer D-c1): every drawn edge is covered over its whole z interval, exactly (gaps > TOL_Z fail), by the union of
    the z bands of the occluders: the row's section_true revolve half-profile pieces (plane_cuts ignored: the occluder is
    the revolve profile, plane_cuts describe the plane only) with r_out > max |u| of the edge and r_out <= -x_band[1] (the
    revolved material at r <= r_out lies between the viewer and the part at |x| >= -x_band[1]: a sufficient half-space
    condition). Premise of ignoring plane_cuts, asserted in (iii): every occluder read has its in-front material within
    asin(max |u| / r_in) < 45 deg of theta 180 (the plane cuts lie at theta 90 or 270, K8 plane_cuts lint)."""
    fid = prow["id"]
    w = prow.get("wing") or {}
    if w.get("in_plane"):
        return wing_in_plane_issues(ctx, ax, pose, prow, arts)
    if not w.get("x_band"):
        return [f"wing on {fid} without wing.x_band: a part past the beyond band is not drawn (w0)"]
    if not all(k in w for k in ("u", "z")):
        return [f"wing on {fid} without wing.u / wing.z in the spec"]
    out = []
    for a in arts:
        if not isinstance(a, Patch) or a.get_linestyle() in SOLID_STYLES or a.get_fill() or a.get_hatch():
            how = ("filled" if a.get_fill() else "hatched " + repr(a.get_hatch()) if a.get_hatch() else "solid") if isinstance(a, Patch) else "solid"
            out.append(f"wing on {fid}: {type(a).__name__} drawn {how} (dashed, unfilled, unhatched outline) (i)")
    pts = [v for a in arts for P in artist_polys(a) for v in P]
    if not pts:
        return out + [f"wing on {fid}: nothing drawn"]
    u0, u1 = sorted(_ev(ctx, pose, e) for e in w["u"])
    z0, z1 = sorted(_ev_S(ctx, pose, e) for e in w["z"])
    du = (min(v[0] for v in pts), max(v[0] for v in pts))
    dz = (min(v[1] for v in pts), max(v[1] for v in pts))
    if max(abs(du[0] - u0), abs(du[1] - u1), abs(dz[0] - z0), abs(dz[1] - z1)) > TOL_Z:   # (ii)
        out.append(f"wing on {fid}: drawn u [{du[0]:.2f}, {du[1]:.2f}] z [{dz[0]:.2f}, {dz[1]:.2f}] against spec u [{u0:.2f}, {u1:.2f}] z [{z0:.2f}, {z1:.2f}] (ii)")
    xb = sorted(_ev(ctx, pose, e) for e in w["x_band"])
    r_lim = -xb[1]
    names = ((ctx.stack or {}).get("poses", {}).get(pose, {}) or {}).get("vars_z_A", {})
    prof = {k: v for k, v in prow.items() if k != "plane_cuts"}   # the revolve half-profile
    occ = []
    for name, side, sp in section_true_polys(ctx.P, names, prof):
        if side < 0:
            continue
        rs = [v[0] for v in sp]
        occ.append((name, min(v[1] for v in sp), max(v[1] for v in sp), min(rs), max(rs)))
    gaps, wide, read = [], set(), set()
    for a in arts:
        for P in artist_polys(a):
            n = len(P)
            for i in range(n if n > 2 else n - 1):
                (ua, za), (ub, zb) = P[i], P[(i + 1) % n]
                um = max(abs(ua), abs(ub))
                lo, hi = min(za, zb), max(za, zb)
                iv = sorted((zl, zh) for nm, zl, zh, ri, ro in occ if ro > um and ro <= r_lim + TOL_Z)
                for nm, zl, zh, ri, ro in occ:
                    if ro > um and ro <= r_lim + TOL_Z:
                        read.add(nm)
                        if um >= ri * math.sin(math.radians(45)):
                            wide.add(nm)
                cur, started = lo, False
                for zl, zh in iv:
                    if zl > cur + TOL_Z:
                        break
                    if zh >= cur - TOL_Z:
                        cur, started = max(cur, zh), True
                        if cur >= hi - TOL_Z:
                            break
                if not (started and cur >= hi - TOL_Z):
                    gaps.append((cur if started else lo, hi))
    if gaps:   # (iii)
        g0 = min(g[0] for g in gaps)
        out.append(f"wing on {fid}: {len(gaps)} drawn edge(s) not occluded by a section_true piece of {fid} (r_out <= {r_lim:.2f}, r_out > |u|) "
                   f"over their whole z extent, first gap from z_S {g0:.2f} (iii)")
    if wide:   # (iii) premise of reading the revolve profile with plane_cuts ignored
        out.append(f"wing on {fid}: occluder(s) {', '.join(sorted(wide))} read with in-front material 45 deg or more off theta 180 "
                   f"(asin(max |u| / r_in) >= 45): a plane cut at theta 90 or 270 may lie in the sight band (iii p)")
    return out


def draw_in_plane_wings(ax, P, names, row):
    """1.4 (h) r2 (Design Notes 35 R2): the in-plane wing form, sub-artist <row>:wing: one solid unfilled Rectangle per
    wing at u = [r_in, r_out] cos theta_k, theta_k = k 360 / count, over the wing z band (z_S); wing_in_plane_issues
    judges it."""
    import check_stack as _cs
    wg = row["wing"]
    ev = lambda e: float(_cs.eval_expr(str(e), P, names))  # noqa: E731
    r_in, r_out = sorted(ev(e) for e in wg["u"])
    z0, z1 = sorted(_cs.to_shop_floor(ev(e), P) for e in wg["z"])
    n = int(round(ev(wg["count"])))
    for k in range(n):
        c = math.cos(math.radians(k * 360.0 / n))
        u0, u1 = sorted((r_in * c, r_out * c))
        draw(f"{row['id']}:wing", Rectangle((u0, z0), u1 - u0, z1 - z0, fill=False, edgecolor="k", linewidth=1), ax)


WING_VIEW_PLANE = {"side_xz": lambda th: math.sin(math.radians(th))}   # the view plane holds azimuth th where this is 0


def wing_in_plane_issues(ctx, ax, pose, prow, arts):
    """1.4 (h) r2 (Design Notes 35 R2, M1 S1 r9 F1): the in-plane wing form of a side view. Spec wing {in_plane: true, u:
    [r_in, r_out], z: [lo, hi], count}. (p0) premise: every wing azimuth k 360 / count (k = 0 .. count - 1) lies in the
    view plane (side_xz: sin theta = 0 within 1e-9), so each wing is seen in its true outline at u = r cos theta; a view
    without the in-plane rule is refused. (i) every artist an unfilled, unhatched, solid Patch outline (a visible edge in
    elevation). (ii) one outline per wing: the drawn rings, sorted by u, equal [r_in, r_out] x [lo, hi] (z_S) at u = r cos
    theta for each azimuth, within TOL_Z."""
    fid = prow["id"]
    w = prow.get("wing") or {}
    if not all(k in w for k in ("u", "z", "count")):
        return [f"wing on {fid} in_plane without wing.u / wing.z / wing.count in the spec"]
    rule = WING_VIEW_PLANE.get(ctx.view)
    if rule is None:
        return [f"wing on {fid} in_plane in view {ctx.view}: no in-plane rule for this view (p0)"]
    n = int(round(_ev(ctx, pose, w["count"])))
    ths = [k * 360.0 / n for k in range(n)] if n > 0 else []
    off = [th for th in ths if abs(rule(th)) > 1e-9]
    out = []
    if not ths or off:
        out.append(f"wing on {fid}: wing azimuth(s) {', '.join(f'{t:g}' for t in off) or 'none'} outside the {ctx.view} plane (p0)")
    for a in arts:
        if not isinstance(a, Patch) or a.get_fill() or a.get_hatch() or a.get_linestyle() not in SOLID_STYLES:
            out.append(f"wing on {fid}: {type(a).__name__} not an unfilled, unhatched, solid outline (i)")
    r0, r1 = sorted(_ev(ctx, pose, e) for e in w["u"])
    z0, z1 = sorted(_ev_S(ctx, pose, e) for e in w["z"])
    want = sorted(tuple(sorted((r0 * math.cos(math.radians(t)), r1 * math.cos(math.radians(t))))) for t in ths)
    got = sorted(((min(v[0] for v in P), max(v[0] for v in P)), (min(v[1] for v in P), max(v[1] for v in P)))
                 for a in arts for P in artist_polys(a) if len(P) >= 3)
    if len(got) != len(want):
        return out + [f"wing on {fid}: {len(got)} outline(s) drawn against {len(want)} wings (ii)"]
    for (ua, ub), ((ga, gb), (za, zb)) in zip(want, got):
        if max(abs(ga - ua), abs(gb - ub), abs(za - z0), abs(zb - z1)) > TOL_Z:
            out.append(f"wing on {fid}: drawn u [{ga:.2f}, {gb:.2f}] z [{za:.2f}, {zb:.2f}] against u [{ua:.2f}, {ub:.2f}] z [{z0:.2f}, {z1:.2f}] (ii)")
    return out


def sweep_issues(ctx, ax, pose, prow, arts, own):
    """1.4 P4 (S3 sweep form as a sub-artist): the wing sweep is two dashed vertical two-vertex Line2D at u = -+ sweep.r
    within TOL_Z over the row's drawn z extent. (s1) type and count; (s2) dashed; (s3) position and extent."""
    fid = prow["id"]
    sw = prow.get("sweep") or {}
    if "r" not in sw:
        return [f"sweep on {fid} without sweep.r in the spec"]
    if len(arts) != 2 or not all(isinstance(a, Line2D) and len(artist_polys(a)[0]) == 2 for a in arts):
        return [f"sweep on {fid}: needs two two-vertex Line2D ({len(arts)} artists) (s1)"]
    r = _ev(ctx, pose, sw["r"])
    ez = extent_z([P for a in own for P in artist_polys(a)])
    out = []
    got = []
    for a in arts:
        (xa, za), (xb, zb) = artist_polys(a)[0]
        if a.get_linestyle() in SOLID_STYLES:
            out.append(f"sweep on {fid} drawn solid (dashed extent line) (s2)")
        got.append((xa + xb) / 2)
        if abs(xa - xb) > TOL_Z or abs(min(za, zb) - ez[0]) > TOL_Z or abs(max(za, zb) - ez[1]) > TOL_Z:
            out.append(f"sweep on {fid}: line u {xa:.2f} z {min(za, zb):.2f} to {max(za, zb):.2f} against vertical over {ez[0]:.2f} to {ez[1]:.2f} (s3)")
    for w_, g in zip((-r, r), sorted(got)):
        if abs(w_ - g) > TOL_Z:
            out.append(f"sweep on {fid}: line at u {g:.2f} against {w_:.2f} (sweep.r) (s3)")
    return out


# ======================================================================== K9 coverage

def k9(ctx):
    rows = ctx.spec.get("features", [])
    ids = {r["id"] for r in rows}
    kinds = {r["id"]: r.get("kind") for r in rows}
    issues = [f"spec error: id {d} appears on more than one row" for d in duplicate_ids(rows)]
    if getattr(ctx, "parent", None) is None or getattr(ctx, "axes_role", None) == "main":   # 1.5 (c) P5f2 (Designer N1)
        top = ctx.parent if getattr(ctx, "parent", None) is not None else ctx
        issues += body_axes_issues(top.spec or {}, main_axes_id((top.spec or {}).get("view")))
    for pose, fig in ctx.figs.items():
        ax = fig.axes[0]
        gids = set(tagged(ax))
        gids |= {g.rsplit(":", 1)[0] for g in list(gids) if g.endswith(":" + BODY_SUB) and kinds.get(g.rsplit(":", 1)[0]) == "sphere"}   # 1.5 (d) P6b (R-RB)
        text_gids = set()
        for t in ax.texts:
            g = t.get_gid()
            if g and g.startswith("label:") and kinds.get(g[len("label:"):].partition("@")[0]) == "callout":
                gids.add(g[len("label:"):].partition("@")[0])   # 1.5 (d) P6c (P6j-swe 4.2): a callout is drawn as its leaders
                continue
            if not g or g.startswith("label:") or g.startswith("note:"):
                continue
            if kinds.get(g) == "callout":
                gids.add(g)
            else:
                text_gids.add(g)
        for r in rows:
            if applies(r, pose) and r["id"] not in gids and not r.get("body_out"):
                issues.append(f"{pose}: spec row {r['id']} has no patch" + (" (a Text carries its gid)" if r["id"] in text_gids else ""))
            if r.get("body_out") and r["id"] in gids:   # 1.5 (c) P5f2 (Designer N1)
                issues.append(f"{pose}: {r['id']} body drawn in an Axes its body_axes leave out")
            # TP1.1-2: the half-space of the pose set; a row with `poses` has no artist at a pose outside it
            if not applies(r, pose) and (r["id"] in gids or r["id"] in text_gids):
                issues.append(f"{pose}: {r['id']} drawn at a pose outside its poses {r.get('poses')}")
        rows_by = {r["id"]: r for r in rows}
        for g in sorted((gids | text_gids) - ids):
            if any(g.endswith(sfx) and g[:-len(sfx)] in ids for sfx in SUB_SUFFIXES) and g in gids:
                continue      # sub-artist of a row; K5 rules its admission (1.2 (h), Designer M1 r1 F1)
            if ":" in g and g in gids:
                par, sub = g.rsplit(":", 1)
                pr = rows_by.get(par)
                if pr is not None and (par in gids or pr.get("body_out")) and (sub == MARK_SUB or sub in (pr.get("sub_artists") or [])):
                    continue  # 1.3 P4: mark (P0T section 4) or declared sub-artist with its parent drawn; K5 rules admission
            other = (getattr(ctx, "other_axes", None) or {}).get(g)
            issues.append(f"{pose}: tagged artist {g} has no spec row" + (f" in this Axes (declared in {', '.join(other)})" if other else ""))
    return result("K9", not issues, _summ(issues) if issues else f"every spec row drawn, every tagged artist in the spec ({len(ids)} rows)",
                  measured=len(issues), threshold=0, n_issues=len(issues))


# ======================================================================== 1.3 P4 (c): per-Axes views (TP-7), section view

class AxesFig:
    """One Axes of a figure presented as a one-Axes figure (TP-7): a check written for fig.axes[0] reads this Axes. Every
    other attribute (size, dpi, canvas, texts) is the real figure's; `fig` is the real figure."""

    def __init__(self, fig, ax):
        self.fig, self._ax = fig, ax

    @property
    def axes(self):
        return [self._ax]

    def __getattr__(self, name):
        return getattr(self.fig, name)


def real_figure(fig):
    return fig.fig if isinstance(fig, AxesFig) else fig


def declared_axes(spec):
    """The Axes a spec declares: the main Axes (spec view, id main_axes_id) and each entry of `insets` (id, view)."""
    view = (spec or {}).get("view")
    out = [{"id": main_axes_id(view), "view": view, "main": True}]
    for d in (spec or {}).get("insets") or []:
        out.append({"id": d["id"], "view": d["view"], "main": False, "decl": d})
    return out


def row_axes(row, main_id):
    return list(row.get("axes") or [main_id])


def body_drawn(row, aid):
    """Designer 1.5 (c) re-check N1 (1.5 (c) P5f2): a row's own body (artists under its id) is drawn in Axes aid unless the
    row declares body_axes without aid; its declared sub-artists are drawn in every Axes of `axes`. Premise (K9,
    body_axes_issues): only the main Axes may be left out, and that figure's not_drawn carries an omit: hidden entry with
    body_of: <row id> (its samples judged hidden by K8 like any omit: hidden entry)."""
    ba = row.get("body_axes")
    return ba is None or aid in ba


def _body_expr(v):
    """Whitespace-normalised expression text of a body_of entry field or a row field (a list item by item)."""
    if isinstance(v, (list, tuple)):
        return [_body_expr(x) for x in v]
    return None if v is None else " ".join(str(v).split())


def body_axes_issues(spec, main_id):
    """Premise of body_axes (Designer 1.5 (c) re-check N1): every row whose body_axes leave out an Axes of its `axes`
    leaves out only the main Axes, and the spec's not_drawn holds an omit: hidden entry with body_of naming it whose
    theta, r, z and t expressions equal the row's place.theta, [place.r_in, place.r_out], [z_rule.z_min, z_rule.z_max]
    and place.half_width after whitespace normalisation (Topologist TP-P5f2-2, 1.5 (c) P5f3; BODYAX-B4)."""
    out = []
    nd = {e.get("body_of"): e for e in spec.get("not_drawn") or [] if e.get("body_of")}
    for r in spec.get("features", []):
        if r.get("body_axes") is None:
            continue
        left = [a for a in row_axes(r, main_id) if a not in r["body_axes"]]
        if any(a != main_id for a in left):
            out.append(f"{r['id']}: body_axes leave out {left}; only the main Axes {main_id} may be left out (body_axes premise)")
        if main_id in left and (nd.get(r["id"]) or {}).get("omit") != "hidden":
            out.append(f"{r['id']}: body not drawn in {main_id} without a not_drawn omit: hidden entry body_of {r['id']} (body_axes premise)")
        e, pl, zr = nd.get(r["id"]) or {}, r.get("place") or {}, r.get("z_rule") or {}
        if main_id in left and e.get("omit") == "hidden":   # Topologist TP-P5f2-2 (1.5 (c) P5f3): the hidden entry is the body
            want = {"theta": [pl.get("theta")], "r": [pl.get("r_in"), pl.get("r_out")], "z": [zr.get("z_min"), zr.get("z_max")],
                    "t": pl.get("half_width")}
            bad = [k for k, w in want.items() if _body_expr(e.get(k)) != _body_expr(w)]
            if bad:
                out.append(f"{r['id']}: body_of entry {bad} differ from the row's place / z_rule (body_axes premise: the hidden entry is the body)")
    return out


def needs_split(ctx):
    """Per-Axes evaluation applies when the spec declares insets or the view is a section view (TP-7, O4). S1 and S2 (one
    Axes, side_xz or plan_xy) are evaluated as before."""
    return bool((ctx.spec or {}).get("insets")) or ctx.view in SECTION_VIEWS


def axes_of_figure(fig, main_id):
    """({Axes id: Axes}, [Axes without a usable id]) of a figure; an Axes without sketch_axes counts as the main Axes when
    it is the first Axes."""
    out, extra = {}, []
    for i, ax in enumerate(real_figure(fig).axes):
        aid = getattr(ax, "sketch_axes", None)
        if aid is None and i == 0:
            aid = main_id
        if aid is None or aid in out:
            extra.append(ax)
        else:
            out[aid] = ax
    return out, extra


def sub_spec(spec, decl):
    """The spec as one Axes sees it: rows whose `axes` names this Axes; projection_by_axes[id] replaces projection;
    neighbours restricted to rows of this Axes; sense predicates with an `axes` field kept only in that Axes; the label
    only in the row's home Axes (the first entry of `axes`). The figure-level fields (figure note, not_drawn, planes,
    stack ties) stay with the main Axes."""
    main_id = main_axes_id(spec.get("view"))
    aid = decl["id"]
    rows_in = [r for r in spec.get("features", []) if aid in row_axes(r, main_id)]
    out_ids = {r["id"] for r in rows_in if not body_drawn(r, aid)}   # 1.5 (c) P5f2 (Designer N1): body_axes
    ids = {r["id"] for r in rows_in} - out_ids
    rows = []
    for r in rows_in:
        r2 = dict(r)
        if r["id"] in out_ids:   # body not drawn here: no pair, z_rule, placement or patch test; sub-artists stay
            r2["body_out"] = True
        pba = r.get("projection_by_axes") or {}
        if aid in pba:
            r2["projection"] = pba[aid]
        r2["neighbours"] = [dict(nb, **{"class": nb["class_by_axes"][aid]}) if aid in (nb.get("class_by_axes") or {}) else nb
                            for nb in (r.get("neighbours") or []) if nb.get("id") in ids and r["id"] not in out_ids]   # P5f (TP FIX 7): class per Axes
        r2["sense"] = [pr for pr in (r.get("sense") or []) if _pred_in_axes(pr, aid, decl["view"], ids)]
        if row_axes(r, main_id)[0] != aid:
            if r.get("label"):
                r2["label_home"] = row_axes(r, main_id)[0]   # P5f (SW FIX 5): a label drawn here is refused by K4
            r2["label"] = None
            for sub in (r.get("sub_artists") or []) if SUBLABEL_HOME else ():   # P6l-des: a sub-artist label is placed in its row's home Axes only
                blk = r.get(sub)
                if isinstance(blk, dict) and blk.get("label"):
                    r2[sub] = dict(blk, label=None)
        rows.append(r2)
    out = dict(spec)
    out["features"] = rows
    out["view"] = decl["view"]
    if not decl["main"]:
        for k in ("figure_note", "not_drawn", "part_list", "load_plane", "entry_plane", "stack_ties", "insets"):
            out.pop(k, None)
    return out


Z_PREDS = ("below", "above", "clears_above", "top_within", "rests_on", "mirror_about_axis", "face_rises")   # z-sense
PLAN_PREDS = ("ticks_radial", "outline_matches", "mirror_about_radial")


def _pred_in_axes(pr, aid, view, ids):
    """A sense predicate is evaluated in an Axes when its `axes` field is absent or names it, its target row is drawn
    there, and its kind reads that view: z predicates not in plan, plan-only predicates not in a side or section view."""
    if pr.get("axes") not in (None, aid):
        return False
    t = _pred_target(pr)
    if t is not None and t not in ids:
        return False
    if view == "plan_xy" and pr.get("pred") in Z_PREDS:
        return False
    if view in SIDE_VIEWS and pr.get("pred") in PLAN_PREDS:
        return False
    return True


def _pred_target(pr):
    return pr.get("of") or pr.get("seat") or (pr.get("axis") if pr.get("pred") == "mirror_about_axis" else None)


def orphan_predicates(spec):
    """1.3 P4 (TP-7): a sense predicate kept in no declared Axes (its `axes` names none, or its target shares no Axes with
    its row) is never evaluated: spec error, reported by K8 in the main Axes."""
    main_id = main_axes_id(spec.get("view"))
    decl = [d["id"] for d in declared_axes(spec)]
    rows = {r["id"]: r for r in spec.get("features", [])}
    out = []
    if not rows:
        return out
    for r in spec.get("features", []):
        ra = row_axes(r, main_id)
        for pr in r.get("sense") or []:
            views = {d["id"]: d["view"] for d in declared_axes(spec)}
            homes = [a for a in ra if a in decl and _pred_in_axes(pr, a, views[a], {k for k, rr in rows.items() if a in row_axes(rr, main_id)})]
            if not homes:
                out.append(f"{r['id']} {pr.get('pred')} {_pred_target(pr) or ''}: spec error, predicate evaluated in no declared Axes")
    return out


def class_by_axes_issues(spec):
    """P5f (Topologist FIX 7, F5): premise of a per-Axes neighbour class. A class_by_axes override to N in Axes A is
    admitted only when both rows are declared in another Axes of the figure where the pair keeps its base class C, F or
    G (so the true pieces are still tested); otherwise a K7 spec error, reported in the main Axes."""
    main_id = main_axes_id(spec.get("view"))
    decl = [d["id"] for d in declared_axes(spec)]
    rows = {r["id"]: r for r in spec.get("features", [])}
    out = []
    for r in spec.get("features", []):
        for nb in r.get("neighbours") or []:
            cba = nb.get("class_by_axes") or {}
            for aid, cls in cba.items():
                if aid not in decl:
                    out.append(f"{r['id']}|{nb.get('id')}: spec error, class_by_axes names undeclared Axes {aid}")
                    continue
                if cls != "N":
                    continue
                other = nb.get("id")
                kept = [a for a in decl if a != aid and a not in cba and a in row_axes(r, main_id)
                        and other in rows and a in row_axes(rows[other], main_id) and nb.get("class") in ("C", "F", "G")]
                if not kept:
                    out.append(f"{r['id']}|{other}: spec error, class_by_axes N in {aid} with the pair tested in no other Axes at its base class {nb.get('class')}")
    return out


def filter_stack(stack, ids):
    if not stack:
        return stack
    out = dict(stack)
    out["poses"] = {pid: dict(pr, features={k: v for k, v in pr["features"].items() if k in ids})
                    for pid, pr in stack["poses"].items()}
    return out


def _refl(pc):
    return [(y, x) for x, y in reversed(pc)]   # reflection across x = y; reversed keeps the ring orientation


def reflect_record(rec, row):
    """A check_stack feature record in the section frame (O4): reflection across x = y, so x' = plan y = section u and
    y' = plan x = depth along the section normal. A placed row's theta becomes 90 - theta and rot becomes -rot (the
    reflected footprint); the depth band is the spec depth (an x band in a section spec) hulled with the place x extent,
    or the place x extent, or the plan_poly x extent, as evaluate_spec builds it from y in a side view."""
    r = dict(rec)
    pl = rec.get("place")
    if pl:
        p = dict(pl)
        p["theta"], p["rot"] = 90.0 - pl["theta"], -pl.get("rot", 0)
        p["x"], p["y"] = list(pl["y"]), list(pl["x"])
        r["place"] = p
        r["depth_true"] = list(pl["x"])
    if rec.get("plan_pieces"):
        r["plan_pieces"] = [_refl(pc) for pc in rec["plan_pieces"]]
        r["plan_x"], r["plan_y"] = list(rec["plan_y"]), list(rec["plan_x"])
    if rec.get("sector"):
        sec = dict(rec["sector"])
        sec["theta"], sec["x"], sec["y"] = 90.0 - sec["theta"], list(rec["sector"]["y"]), list(rec["sector"]["x"])
        r["sector"] = sec
    if row.get("depth") is not None:
        if pl:
            d = rec.get("depth_spec") or rec.get("depth")
            r["depth_spec"] = list(d)
            r["depth"] = [min(d[0], pl["x"][0]), max(d[1], pl["x"][1])]
    elif pl:
        r["depth"] = list(pl["x"])
    elif rec.get("plan_pieces"):
        r["depth"] = list(rec["plan_x"])
    return r


REFLECTED_FRAME = "section_yz"   # reflect_stack's frame_view head (the K5 reflected-frame guard reads it)


def reflect_stack(stack, rows):
    """check_stack record in the section frame (reflect_record per feature); z values and stack names unchanged."""
    out = dict(stack)
    out["frame_view"] = REFLECTED_FRAME + " (reflected: x' = y, y' = x)"
    out["poses"] = {pid: dict(pr, features={k: reflect_record(v, rows.get(k, {})) for k, v in pr["features"].items()})
                    for pid, pr in stack["poses"].items()}
    return out


def axes_contexts(ctx):
    """[(decl, sub-context)] for a split context (needs_split): one sub-context per declared Axes with its view, its rows
    (sub_spec), its figures (AxesFig per pose; poses where the Axes is absent listed in missing_poses) and its stack
    (filtered to its rows; reflected for a section view). Cached on the context."""
    cache = getattr(ctx, "_axes_ctxs", None)
    if cache is not None:
        return cache
    spec = ctx.spec or {}
    main_id = main_axes_id(spec.get("view"))
    rows = {r["id"]: r for r in spec.get("features", [])}
    out = []
    for d in declared_axes(spec):
        ss = sub_spec(spec, d)
        ids = {r["id"] for r in ss["features"]}
        st = filter_stack(ctx.stack, ids)
        if st and d["view"] in SECTION_VIEWS:
            st = reflect_stack(st, rows)
        figs, missing = {}, []
        for pose, fig in (ctx.figs or {}).items():
            ax = axes_of_figure(fig, main_id)[0].get(d["id"])
            if ax is None:
                missing.append(pose)
            else:
                figs[pose] = AxesFig(real_figure(fig), ax)
        c = Ctx(P=ctx.P, spec=ss, figs=figs, stack=st, view=d["view"], script_paths=ctx.script_paths if d["main"] else [],
                overlay_path=ctx.overlay_path, check_stack_path=ctx.check_stack_path if d["main"] else None, anchors=ctx.anchors)
        c.axes_id, c.axes_role, c.parent, c.missing_poses = d["id"], "main" if d["main"] else "inset", ctx, missing
        c.other_axes = {r["id"]: row_axes(r, main_id) for r in rows.values() if d["id"] not in row_axes(r, main_id)}
        out.append((d, c))
    ctx._axes_ctxs = out
    return out


def axes_context(ctx, aid):
    """The sub-context of Axes aid (the context itself when it is not split; None when the spec does not declare aid)."""
    if not needs_split(ctx):
        return ctx
    return next((c for d, c in axes_contexts(ctx) if d["id"] == aid), None)


def undeclared_axes_issues(ctx):
    """TP-7 lint (replaces the 1.0 multi-Axes lint for split contexts): every Axes of every figure is a declared Axes."""
    out = []
    main_id = main_axes_id((ctx.spec or {}).get("view"))
    known = {d["id"] for d in declared_axes(ctx.spec)}
    for pose, fig in (ctx.figs or {}).items():
        found, extra = axes_of_figure(fig, main_id)
        for aid in sorted(set(found) - known):
            out.append(f"{pose}: Axes {aid} is not declared in the spec (insets)")
        if extra:
            out.append(f"{pose}: {len(extra)} Axes without a declared id (checks read declared Axes only)")
    return out


def _merge(cid, parts, extra):
    issues_n = sum((r.get("n_issues") or 0) for _, r in parts) + len(extra)
    ok = not extra and all(r["result"] == "pass" for _, r in parts)
    reasons = list(extra) + [f"[{d['id']}] {r['reason']}" for d, r in parts]
    failing = [r for _, r in parts if r["result"] != "pass"]
    cause = None if ok else ("absent" if not extra and failing and all(r.get("cause") == "absent" for r in failing) else "content")
    ms = [r.get("measured") for _, r in parts]
    num = all(isinstance(m, (int, float)) or m is None for m in ms)
    out = {"id": cid, "result": "pass" if ok else "fail", "reason": " | ".join(reasons), "n_issues": issues_n, "cause": cause,
           "measured": (max(m for m in ms if m is not None) if cid in ("K6",) else sum(m for m in ms if m is not None)) if num and any(m is not None for m in ms) else (None if num else ms),
           "threshold": parts[0][1].get("threshold") if parts else 0,
           "by_axes": {d["id"]: {"result": r["result"], "n_issues": r.get("n_issues"), "cause": r.get("cause")} for d, r in parts}}
    if any("states" in r for _, r in parts):
        out["states"] = [s for _, r in parts for s in r.get("states", [])]
        out["tests"] = [t for _, r in parts for t in r.get("tests", [])]
        out["test_fields"] = next((r["test_fields"] for _, r in parts if "test_fields" in r), K7_TEST_FIELDS)
        out["failing"] = sum(r.get("failing", 0) for _, r in parts)
        out["tests_axes"] = [d["id"] for d, r in parts for _ in r.get("tests", [])]
    return out


def per_axes(fn, cid):
    """TP-7: run check fn once per declared Axes with that Axes' view, rows and stack, and merge (reason prefixed by the
    Axes id). A declared Axes absent from a figure fails K3 and K9; an undeclared Axes fails K3."""
    def run(ctx):
        if not needs_split(ctx):
            return fn(ctx)
        parts, extra = [], []
        for d, c in axes_contexts(ctx):
            if c.missing_poses and cid in ("K3", "K9"):
                extra.append(f"[{d['id']}] declared Axes {d['id']} ({d['view']}) absent from figure(s) {', '.join(c.missing_poses)}")
            if not c.figs and not d["main"]:
                continue
            parts.append((d, fn(c)))
        if cid == "K3":
            extra += undeclared_axes_issues(ctx)
        return _merge(cid, parts, extra)
    run.__name__ = getattr(fn, "__name__", cid)
    run.unsplit = fn
    return run


CHECKS = {"K1": k1, "K2": k2, **{k: per_axes(f, k) for k, f in (("K3", k3), ("K4", k4), ("K5", k5), ("K6", k6), ("K7", k7), ("K8", k8), ("K9", k9))}}

