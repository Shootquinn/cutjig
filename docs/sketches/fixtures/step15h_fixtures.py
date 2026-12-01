"""Controls registered at the 1.5 (d) iteration P6l (research/sean/cr_scratch/step1.5_software_engineer_draw_r1d_inputs.md):
SCRIPT, the premise of the script-drawn control re-base (P6l-swe 1). A script-drawn control (builders._script_ctx) of a sketch
with no RECORD_SCRIPTS entry draws the labels where the live script's build places them (placer judge as set). SCRIPT-B is
red on the pre-change code by its module flag (builders.SCRIPT_JUDGE_ALL_OFF, the P6b form)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402

SCRIPT_TOL = 1e-6   # mm: same build path, same label coordinates


def _e():
    import step15e_fixtures as e
    return e


def _labels(figs):
    """{(pose, Axes id, gid): (xy, xyann)} of every label annotation."""
    out = {}
    for pid, fig in figs.items():
        for k, ax in enumerate(sc.real_figure(fig).axes):
            aid = getattr(ax, "sketch_axes", None) or f"ax{k}"
            for t in ax.texts:
                g = t.get_gid() or ""
                if g.startswith("label:") and hasattr(t, "xyann"):
                    out[(pid, aid, g)] = (tuple(map(float, t.xy)), tuple(map(float, t.xyann)))
    return out


def script_draw_issues(s, ctx):
    """SCRIPT rule: every label of the script-drawn control ctx of sketch s sits where the live script build places it
    (step15e _script_live: the build the script's main saves), anchor and text within SCRIPT_TOL; the same label set."""
    ref = _labels(_e()._script_live(s)[3])
    got = _labels(ctx.figs)
    out = []
    for k in sorted(set(ref) | set(got)):
        pid, aid, g = k
        if k not in got or k not in ref:
            out.append(f"{s} {pid}/{g} [{aid}]: label {'missing from the control drawing' if k not in got else 'absent from the script build'} (SCRIPT)")
            continue
        d = max(abs(a - b) for p, q in zip(ref[k], got[k]) for a, b in zip(p, q))
        if d > SCRIPT_TOL:
            out.append(f"{s} {pid}/{g} [{aid}]: control label off the script build by {d:.2f} mm (SCRIPT)")
    return out


def script_z():
    """SCRIPT-Z: every script-drawn control of a sketch out of SCRIPT_JUDGE_HOLD and RECORD_SCRIPTS (S3; S4 once its hold
    is dropped) places every label as the live script build does."""
    import builders
    ss = [s for s in ("s1", "s2", "s3", "s4") if not builders.script_judge_off(s)]
    iss = [m for s in ss for m in script_draw_issues(s, builders._script_ctx(s))]
    return _e()._res("SCRIPT", iss, f"{', '.join(ss)} script-drawn controls: every label at the live script build")


def script_b():
    """SCRIPT-B: S3 drawn with SCRIPT_JUDGE_ALL_OFF (the P6b judge-off form, a fresh build): guide_c in the right column."""
    import builders
    with _e()._flag(builders, "SCRIPT_JUDGE_ALL_OFF", True):
        c = builders._script_ctx("s3", spec_mut=lambda sp: None)
    return _e()._res("SCRIPT", script_draw_issues("s3", c), "")



# ---------------------------------------------------------------- S4 detail D (Designer P6l-des, Software Engineer P6l-swe 2)
# Every B runs the live S4 r3 script (detail D) with one rule's branch deleted (its module flag) or the pre-change value,
# judged by K4 (K3 for SCALE4) inside the same flag state.

def _s4(fresh=False, spec_mut=None):
    import builders
    if fresh or spec_mut:
        return builders._script_ctx("s4", spec_mut=spec_mut or (lambda sp: None))
    return builders._script_ctx("s4")


def _k4(cid, c):
    r = sc.CHECKS["K4"](c)
    return dict(r, id=cid)


def _flagged(cid, name, value):
    with _e()._flag(sc, name, value):
        return _k4(cid, _s4(fresh=True))


def subh_b():
    """SUBH-B: S4 drawn and judged with SUBLABEL_HOME False (P6l-des item 2 deleted): the slit labels placed in the main
    section again, unplaceable (n1)."""
    return _flagged("SUBH", "SUBLABEL_HOME", False)


def subh_b2():
    """SUBH-B2 (P6l-swe 2.1, the premise of SUBLABEL_HOME): every collet:slits and collet_105:slits artist and label removed
    from detail D on a copy of the live drawing; the parent rows stay drawn there. Silent with SUBH_DRAWN False."""
    c = _s4()
    for f in c.figs.values():
        for ax in sc.real_figure(f).axes:
            if getattr(ax, "sketch_axes", None) != "detail_d":
                continue
            for a in list(ax.get_children()):
                g = getattr(a, "get_gid", lambda: None)() or ""
                if g.split("label:")[-1].startswith(("collet:slits", "collet_105:slits")):
                    a.remove()
    return _k4("SUBH", c)


def oneb_b():
    """ONEB-B: S4 drawn and judged with ONEBODY_OWN False (P6l-des item 3 as amended by P6l-swe 2.2, deleted): collar and
    core_seat leaders end at (p) 0.00 mm on their one_body group outline."""
    return _flagged("ONEB", "ONEBODY_OWN", False)


def subp_b():
    """SUBP-B: S4 drawn and judged with SUBP_PARENT False (P6l-des item 4 deleted): both slit labels unplaceable, (p) 0.00
    mm on collet / collet_105."""
    return _flagged("SUBP", "SUBP_PARENT", False)


def wfrac_b():
    """WFRAC-B: S4 drawn with the washer label_anchor_frac 0.69 deleted (P6l-des item 6, the pre-change spec)."""
    def sm(sp):
        next(r for r in sp["features"] if r["id"] == "washer").pop("label_anchor_frac", None)
    return _k4("WFRAC", _s4(spec_mut=sm))


def _scale4(size=None):
    c = _s4()
    for f in c.figs.values():
        if size:
            sc.real_figure(f).set_size_inches(*size)
    return sc.scale_premise_issues(sc.axes_context(c, "detail_d"))


def scale4_z():
    """SCALE4-Z (P6l-des item 7): live S4 detail D, 44 x 38: at least 2 x 12 px in the 0.80 mm washer slot (30.000 px/mm)."""
    return _e()._res("SCALE4", _scale4(), "detail D scale at or above the scale premise")


def scale4_b():
    """SCALE4-B: a copy of the S4 drawing resized to 44 x 26: detail D below 30.000 px/mm. Silent with SCALE_PREMISE_OFF."""
    return _e()._res("SCALE4", _scale4((44, 26)), "")
