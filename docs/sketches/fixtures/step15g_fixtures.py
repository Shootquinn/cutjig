"""Controls registered at the 1.5 (d) iteration P6d (research/sean/cr_scratch/step1.5_engineer_draw_r1d.md): the Designer's
P6k-des premises (the S3 scale premise SCALE, the S3 own-artist callout form OWNCALL, the S1 hub hidden in the heel silhouette
S1HUB, the per-row judge budget BUDGET-Z3) and the S4 bore column (BORE). Every B is red on the pre-change code: the plant
restores the pre-change branch (a module flag) or the B judges a value the premise refuses."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec  # noqa: E402


def _e():
    import step15e_fixtures as e
    return e


def _res(cid, issues, ok_text):
    return _e()._res(cid, issues, ok_text)


def _s3_ctx():
    """Ctx of a copy of the live S3 r10 script drawing (judge on; draw_cache, one build per run)."""
    P, spec, stack, figs = _e()._script_live("s3")
    ctx = sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[SK / "s3_jackscrew_section.py"],
                 overlay_path=P.overlay_path, check_stack_path=SK / "check_stack.py")
    ctx.record_name = "s3_checks_r99"
    return ctx


# ---------------------------------------------------------------- SCALE (Designer P6k-des 1, S3 section scale premise)

def scale_z():
    """SCALE-Z: the S3 r10 drawing (section_yz 20 x 44) draws at least 2 x 12 px in the 10.84 mm anchor-to-nut gap."""
    return _res("SCALE", sc.scale_premise_issues(_s3_ctx()), "S3 section scale at or above the scale premise")


def scale_b():
    """SCALE-B: a copy of the S3 drawing resized to the P6c figsize 20 x 30 (1.58 px/mm): below 2.214. Silent with
    SCALE_PREMISE_OFF (pre-change)."""
    ctx = _s3_ctx()
    for f in ctx.figs.values():
        sc.real_figure(f).set_size_inches(20, 30)
    return _res("SCALE", sc.scale_premise_issues(ctx), "")


# ---------------------------------------------------------------- OWNCALL (Designer P6k-des 2, S3 callout form)

def _owncall(plant=None):
    ctx = _s3_ctx()
    import numpy as np
    for f in ctx.figs.values():
      for ax in sc.real_figure(f).axes:   # every Axes (sync_callout draws in inset_plan)
        tg = sc.tagged(ax)
        for a in tg.get("hold_callout", []) if plant == "hold" else []:
            if hasattr(a, "get_xydata"):
                xy = np.asarray(a.get_xydata(), float)
                a.set_data(xy[:, 0] + 10.0, xy[:, 1])
        for a in tg.get("sync_callout", []) if plant == "sync" else []:
            if hasattr(a, "get_xydata"):
                xy = np.asarray(a.get_xydata(), float)
                xy[-1] = xy[0] + 0.8 * (xy[-1] - xy[0])
                a.set_data(xy[:, 0], xy[:, 1])
    subs = [c for _, c in sc.axes_contexts(ctx)] if sc.needs_split(ctx) else [ctx]
    return [m for c in subs for m in sc.own_callout_issues(c)]


def owncall_z():
    """OWNCALL-Z: S3 r10: the hold stub and the three sync leaders each end on a leaders_to row's ink."""
    return _res("OWNCALL", _owncall(), "every own callout leader ends on a target's ink")


def owncall_b1():
    """OWNCALL-B1: the hold_callout stub moved 10 in u on a copy. Silent with OWNCALL_OFF (pre-change)."""
    return _res("OWNCALL", _owncall("hold"), "")


def owncall_b2():
    """OWNCALL-B2: the sync_callout leaders cut to 0.8 of their length on a copy (ends short of the motors)."""
    return _res("OWNCALL", _owncall("sync"), "")


# ---------------------------------------------------------------- S1HUB (Designer P6k-des 2, S1 hub hidden premise)

S1HUB_ROWS = ("pinion_a", "pinion_b", "iris_pinion_a", "iris_pinion_b")


def s1_hub_issues(P, spec, values=None):
    """S1 draws no hub piece on its pinion rows (footprint box, Designer P6k-des Correction 5). Premise: at each pinion
    azimuth t the side projection of the hub lies inside the projected heel silhouette:
    r_hub |cos t| + hub_d / 2 |sin t| <= r_heel |cos t| + OD / 2 |sin t|, and hub_d <= OD (r_hub = r_heel + hub_length)."""
    v = dict(values or {})
    g = lambda k: float(v[k]) if k in v else float(P.get(k))  # noqa: E731
    hub_d, od = g("pinion.hub_d"), g("pinion.outer_diameter")
    r_heel = g("pinion.r_heel")
    r_hub = r_heel + g("pinion.hub_length")
    out = []
    rows = {r["id"]: r for r in spec["features"]}
    for rid in S1HUB_ROWS:
        r = rows.get(rid)
        if r is None:
            out.append(f"{rid}: row missing from s1_spec")
            continue
        if (r.get("vertices") or {}).get("hub_h") is not None:
            out.append(f"{rid}: S1 draws a hub piece (vertices.hub_h); the S1 rule is the footprint box")
        th = float(check_stack.eval_expr(r["place"]["theta"], P, {}))
        c, s = abs(math.cos(math.radians(th))), abs(math.sin(math.radians(th)))
        hub_x, heel_x = r_hub * c + hub_d / 2 * s, r_heel * c + od / 2 * s
        if hub_x > heel_x + 1e-9:
            out.append(f"{rid}: hub reaches |x| {hub_x:.2f} past the heel silhouette {heel_x:.2f} at theta {th:g}")
        if hub_d > od + 1e-9:
            out.append(f"{rid}: hub_d {hub_d:g} over the pinion OD {od:g}")
    return out


def s1hub_z():
    """S1HUB-Z: the live overlay and s1_spec: no hub piece in S1; the hub lies inside the heel silhouette at 210 and 330
    (161.07 against 162.71) and at 90 (cos 0: 15 against 33)."""
    return _res("S1HUB", s1_hub_issues(Params(), load_spec(SK / "s1_spec.yaml")), "hub hidden inside the heel silhouette")


def s1hub_b():
    """S1HUB-B: pinion.hub_d 40 (163.57 past 162.71 at theta 210 and 330)."""
    return _res("S1HUB", s1_hub_issues(Params(), load_spec(SK / "s1_spec.yaml"), {"pinion.hub_d": 40}), "")


# ---------------------------------------------------------------- BUDGET-B3 (per-row label_budget, S1 stabilizer_ring)

def budget_b3():
    """BUDGET-B3: the S1 r11 drawing judged against s1_spec with stabilizer_ring's label_budget deleted (NP_BUDGET 64):
    the label carries over 64 judge calls with no budget flag. Before P6d the rule had no per-row budget."""
    e = _e()
    P, spec, stack, figs = e._script_live("s1")
    for r in spec["features"]:
        if r["id"] == BUDGET_B3_ROW:
            r.pop("label_budget", None)
    return _res("BUDGET", e.budget_issues(figs, "side_xz", spec), "")


BUDGET_B3_ROW = "drill_head"   # P9b re-plant (P9i-swe 3 D): stabilizer_ring is placed by the white-space search (budget and free flags), drill_head by the judge (866 calls at start, label_budget 4096)
