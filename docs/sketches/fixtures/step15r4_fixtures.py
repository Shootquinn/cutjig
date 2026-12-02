"""Controls registered at Step 1.5 (h) P9r4 (research/sean/cr_scratch/step1.5_engineer_revision_r4.md; Design Note 41).

Rules and their premises (each B red on the pre-change code: the check did not exist, or the plant restores the r4 / r13
drawing; each PRE-Z is the B plant with the check flag off):
  HDPX    strut hidden run in pixels (R1, M1 s15r3 S6 F1): no solid strut pixel on a hidden run; a hidden run opens on a
          gap at its break with a visible run (the occluder face).
  SIDEXT  side extent by pose (R2, M1 s15r3 S1 F1): a row with an equal projected x band in every pose has an equal
          visible drawn x extent; renderer side_restack draws the nearer part on top, the hidden part dashed.
Live drawings come from step15e_fixtures._script_live (draw_cache); plants are made on the copy."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from step15r2b_fixtures import _depth, _flags, _live, _res  # noqa: E402


# ---------------------------------------------------------------- HDPX (Design Note 41 R1)

def _hdpx(c):
    return [i for i in _depth(c, sc.strut_px_issues) if "HDPX" in i]


def _full_ax(c):
    fig = next(iter(c.figs.values()))
    return next(a for a in fig.axes if getattr(a, "sketch_axes", None) == "section_full")


def _hidden_run(c, fid):
    """(face (u, z), node (u, z)) of the hidden run of strut fid in section_full, read from its renderer copy."""
    cp = next(a for a in sc.tagged(_full_ax(c)).get(fid, []) if isinstance(a, Line2D) and getattr(a, "_sc_hidden_copy", False))
    (u0, u1), (z0, z1) = cp.get_xdata(), cp.get_ydata()
    return (u0, z0), (u1, z1)


def _plant_solid(c, fid, t0, t1):
    """A solid Line2D under gid fid over the fraction [t0, t1] of its hidden run (face to node)."""
    (ua, za), (ub, zb) = _hidden_run(c, fid)
    ax = _full_ax(c)
    ln = Line2D([ua + (ub - ua) * t0, ua + (ub - ua) * t1], [za + (zb - za) * t0, za + (zb - za) * t1], color="k", linewidth=1)
    sc.draw(fid, ln, ax)
    return c


def hdpx_z():
    """HDPX Z: live S6: no solid strut pixel on a hidden run; each hidden run opens on a gap at the occluder face."""
    return _res("HDPX", _hdpx(_live("s6")), "strut hidden runs dashed in pixels, opening on a gap (S6)")


def hdpx_b():
    """HDPX B: the far three quarters of the hanger_210_270 hidden run (behind the ring, to the top node) drawn as a solid
    Line2D (the opening gap at the face kept)."""
    return _res("HDPX", _hdpx(_plant_solid(_live("s6"), "hanger_210_270", 0.25, 1.0)), "")


def hdpx_b2():
    """HDPX B2: one solid strut pixel run inside the barrel: a solid Line2D 1 mm long at the middle of the 90-150 hidden
    run (about 2.5 px)."""
    c = _live("s6")
    (ua, za), (ub, zb) = _hidden_run(c, "hanger_90_150")
    L = ((ub - ua) ** 2 + (zb - za) ** 2) ** 0.5
    h = 0.5 / L
    return _res("HDPX", _hdpx(_plant_solid(c, "hanger_90_150", 0.5 - h, 0.5 + h)), "")


def _r4_form(c):
    """The r4 drawing: each strut's hidden copy node to node, dashed from the top node (STRUT_SPLIT False)."""
    ax = _full_ax(c)
    for fid in ("hanger_90_150", "hanger_210_270"):
        arts = [a for a in sc.tagged(ax).get(fid, []) if isinstance(a, Line2D)]
        sol = next(a for a in arts if not getattr(a, "_sc_hidden_copy", False))
        for a in arts:
            if getattr(a, "_sc_hidden_copy", False):
                a.set_data(list(sol.get_xdata()), list(sol.get_ydata()))
                a.set_linestyle(sc.STRUT_HIDDEN_LS)
    return c


def hdpx_b3():
    """HDPX B3: the r4 form (one node-to-node hidden copy, dash phase from the top node): both hidden runs open on ink."""
    return _res("HDPX", _hdpx(_r4_form(_live("s6"))), "")


def hdpx_pre_z():
    """HDPX pre-change: the B plant with HDPX_CHECK False: silent."""
    with _flags(sc, HDPX_CHECK=False):
        return _res("HDPX", _hdpx(_plant_solid(_live("s6"), "hanger_210_270", 0.25, 1.0)), "HDPX_CHECK False: silent")


# ---------------------------------------------------------------- SIDEXT (Design Note 41 R2)

def _sidext(c):
    return [i for i in sc.side_extent_issues(c) if "SIDEXT" in i]


def sidext_z():
    """SIDEXT Z: live S1: every row with an equal projected x band keeps its visible drawn x extent in all four poses."""
    return _res("SIDEXT", _sidext(_live("s1")), "visible drawn x extents equal by pose (S1)")


def _r13_form(c):
    """The r13 drawing at start: the lift-motor splits undone (copies removed, clip off) and each motor drawn above the
    stabilizer ring (SIDE_RESTACK False)."""
    ax = c.figs["start"].axes[0]
    t_ = sc.tagged(ax)
    for g in ("liftmotor_a", "liftmotor_b"):
        for a in list(t_.get(g, [])):
            if getattr(a, "_sc_hidden_copy", False):
                a.remove()
            else:
                a.set_clip_path(None)
                kids = ax._children
                kids.remove(a)
                kids.append(a)
    for a in sc.tagged(ax).get("stabilizer_ring", []):
        a.set_zorder(1)
    return c


def sidext_b():
    """SIDEXT B: the r13 form: at start the lift-motor fills drawn over the stabilizer ring ends."""
    return _res("SIDEXT", _sidext(_r13_form(_live("s1"))), "")


def _short_ring(c, pose="load", x_end=146.0):
    """The stabilizer ring drawn to x +-x_end at one pose (a short ring)."""
    ax = c.figs[pose].axes[0]
    for a in sc.tagged(ax).get("stabilizer_ring", []):
        x0, y0 = a.get_xy()
        w = a.get_width()
        lo, hi = sorted((x0, x0 + w))
        if hi > 0:
            a.set_bounds(lo, y0, x_end - lo, a.get_height())
        else:
            a.set_bounds(-x_end, y0, hi + x_end, a.get_height())
    return c


def sidext_b2():
    """SIDEXT B2: a planted short ring: stabilizer_ring drawn to x +-146 at load."""
    return _res("SIDEXT", _sidext(_short_ring(_live("s1"))), "")


def sidext_pre_z():
    """SIDEXT pre-change: the B2 plant with SIDEXT_CHECK False: silent."""
    with _flags(sc, SIDEXT_CHECK=False):
        return _res("SIDEXT", _sidext(_short_ring(_live("s1"))), "SIDEXT_CHECK False: silent")
