"""S6 section C-C through the drill axis (contributor gameplan (sean) detail 1.5; Design Note 37 A1): section_yz, plane
x = 0 seen from +X, u = +Y right, z up (z_S plotted), at the spec section_figure pose (capture_end), in three Axes:
`section` (top-end close-up, the spec crop z_F -150 to +100), `section_full` (whole drill with the stabilizer ring and
the hexapod stand-in, spec crop) and `inset_plan` (end view, seen from +Z).

One figure through sketch_common.setup_figure (the spec view, its insets and the S6 Axes layout); every artist through
sc.draw with gid = spec row id (sub-artists <row>:pitch, <row>:balls, <row>:pin as the spec declares them). Every z
comes from check_stack (z_S) or from the spec's z_A expressions shifted by the pose's z_A to z_S offset; every u from
check_stack `place` (plan y), the spec section_u pieces (true cut), the spec section radii (axis-Z annulus mirrored about
u = 0), the groove piece types (sketch_common.groove_section_polys) or the spec pinion vertices. The renderer section
convention (sketch_common.render_section) sets cut hatching by material, unsectioned outlines above the hatch and beyond
edges dashed behind cut parts, in both section Axes; the inset goes through the plan renderer (render_plan). Labels go
through the leader placer (sketch_common.place_plan_labels) in every Axes; an UNPLACEABLE label is recorded by the
placer (K4 record), never hand-placed.

  python s6_ring_gear.py [--rev k]   writes s6_ring_gear_r<k>.png to wip/ (sketch_loader output rule)
"""
import argparse
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import check_stack  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec, output_path  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Annulus, Circle, FancyArrowPatch, Polygon  # noqa: E402

MAIN = "section"
FULL = "section_full"
PLAN = "inset_plan"
DET = "detail_t"   # p9ides F7: top stop detail
SECS = (MAIN, FULL, DET)
CHAIN = "-."
HIDDEN = "--"
DARK = "0.3"
GREY = "0.8"   # motor body fill: grey difference to the 0.35 leader stroke at least NP_O2_GREY (K4 o2)
LOAD = "#b2182b"
CALLOUT = "0.35"
RING_EDGE = "#1f4e79"


# ---------------------------------------------------------------- helpers

class Pose:
    """Values of one pose: features (z_S), z_A names, z_A to z_S shift, spec expression evaluation."""

    def __init__(self, P, stack, pid):
        self.P, self.pid = P, pid
        pr = stack["poses"][pid]
        self.feats, self.names = pr["features"], pr["vars_z_A"]
        self.shift = pr["tip_z_S"] - pr["tip_z_A"]

    def ev(self, e):
        return float(check_stack.eval_expr(str(e), self.P, self.names))

    def zs(self, e):
        """z_A expression to z_S."""
        return self.ev(e) + self.shift

    def u(self, fid):
        return tuple(sorted(self.feats[fid]["place"]["y"]))


def _poly(ax, fid, pts, **kw):
    kw.setdefault("fill", False)
    return sc.draw(fid, Polygon(pts, closed=True, **kw), ax)


def _mirror(ax, fid, rz, **kw):
    """One polygon per side of the drill axis from a +u half-section [(r, z)]."""
    for s in (1, -1):
        pts = [(s * r, z) for r, z in rz]
        _poly(ax, fid, pts if s > 0 else pts[::-1], **kw)


def _arrow(ax, fid, tail, head, **kw):
    kw.setdefault("color", LOAD)
    return sc.draw(fid, FancyArrowPatch(tail, head, arrowstyle="-|>", mutation_scale=sc.LABEL_FONTSIZE * 2, shrinkA=0, shrinkB=0,
                                        linewidth=2, **kw), ax)


def bevel_rz(pz, fid):
    """+u tooth-rim section (r, z_S) of the drill or iris bevel from the tooth-corner keys (toe corner, heel corner, rim
    face): drill bevel teeth down (rim top on the flange underside), iris bevel teeth up (rim bottom on the rim top)."""
    toe, heel = pz.P.get("gear.toe_tip_r"), pz.P.get("gear.heel_tip_r")
    if fid == "drill_bevel":
        zb = pz.zs("tip + drill.cap_top_above_tip")
        return [(toe, pz.zs("tip + gear.toe_tip_above_tip")), (heel, pz.zs("tip + gear.heel_tip_above_tip")), (heel, zb), (toe, zb)]
    zb = pz.zs("tip + gear.iris_rim_top_above_tip")
    return [(toe, zb), (heel, zb), (heel, pz.zs("tip + gear.iris_heel_tip_above_tip")), (toe, pz.zs("tip + gear.iris_toe_tip_above_tip"))]


def pinion_uz(pz, row):
    """Section pieces (u, z_S) of a pinion from the spec vertices: toothed piece and hub piece above and below the D12 bore
    (sketch_common.pinion_section_pieces, Topologist P6i-top R-SP, R-HUB), on the side of its place footprint."""
    return [q for _n, q in sc.pinion_section_pieces(pz.P, pz.names, row, pz.feats[row["id"]])]


# ---------------------------------------------------------------- section Axes (section and section_full)

def draw_section_row(ax, pz, row):
    fid, kind = row["id"], row.get("kind")
    f = pz.feats.get(fid)
    if kind == "callout":   # 1.5 (d) P6c (P6j-swe 4.1): no artist under the callout id; its leaders by the placer (stub_points)
        if sc.CALLOUT_STUB_B:
            draw_callout(ax, pz, row)
        return
    if f is None or f.get("z_min") is None:
        return
    z0, z1 = f["z_min"], f["z_max"]
    if kind == "line":
        if fid == "drill_axis":
            sc.draw(fid, Line2D([0, 0], [z0, z1], color="k", linestyle=CHAIN, linewidth=1), ax)
        else:
            u0, u1 = pz.u(fid)
            sc.draw_hline(ax, fid, u0, u1, z0, color="k", linestyle=CHAIN, linewidth=1)
        return
    if kind == "arrow":
        _arrow(ax, fid, (0, z0), (0, z1))
        return
    if kind == "strut":   # 2.R R4: a strut row with section_full in its axes is refused by S6-7 (no tube section form,
        # R2 item 4.2); the retired stand-in centreline is drawn for it so S6-7 and K5 read the refusal on the figure
        e = row["ends"]
        pts = [(pz.ev(e[k][1]), pz.zs(e[k][2])) for k in ("top", "bottom")]
        sc.draw(fid, Line2D([p[0] for p in pts], [p[1] for p in pts], color="k", linewidth=1), ax)
        return
    if fid in ("drill_bevel", "iris_bevel"):
        _mirror(ax, fid, bevel_rz(pz, fid))
        for e0, e1, e2, e3 in row.get("section") or []:
            r0, r1, lo, hi = pz.ev(e0), pz.ev(e1), pz.zs(e2), pz.zs(e3)
            _mirror(ax, fid, [(r0, lo), (r1, lo), (r1, hi), (r0, hi)])
        return
    if kind == "gear" and row.get("vertices"):
        for q in pinion_uz(pz, row):
            _poly(ax, fid, q)
        return
    if any(row.get(k) for k in sc.GROOVE_TYPES):
        for _s, pts in sc.groove_section_polys(pz.P, pz.names, row, z_S=True, n_arc=sc.GROOVE_N_ARC):
            _poly(ax, fid, pts)
        return
    if row.get("section_u"):
        for e0, e1, e2, e3 in row["section_u"]:
            u0, u1 = sorted((pz.ev(e0), pz.ev(e1)))
            sc.draw_rect(ax, fid, u0, u1, pz.zs(e2), pz.zs(e3))
        return
    if row.get("section"):
        for r0, r1, lo, hi in sc.section_pieces(pz.P, pz.names, row, (z0, z1)):
            _mirror(ax, fid, [(r0, lo), (r1, lo), (r1, hi), (r0, hi)])
        return
    if row.get("kind") == "sphere":   # 1.5 (d) P6b (TP1.5c-9 g; Designer P6i-des 1.8): no body piece; the balls are <row>:balls only
        return
    if f.get("place") and row.get("section_class") == "beyond":   # drawn after every cut row, split where it passes behind one
        BEYOND.append((ax, fid, pz.u(fid), (z0, z1)))
        return
    if f.get("place"):
        u0, u1 = pz.u(fid)
        kw = {"fill": True, "facecolor": GREY} if fid.startswith("motor") and not fid.startswith("motor_shaft") and "_shaft" not in fid else {}
        if "_shaft" in fid:   # unsectioned shaft: outline over the hatch (Designer P6i-des 1.12)
            kw = {}
        sc.draw_rect(ax, fid, u0, u1, z0, z1, **kw)
        return
    u0, u1 = f.get("depth") or (-pz.P.get("profile.width") / 2, pz.P.get("profile.width") / 2)
    sc.draw_rect(ax, fid, u0, u1, z0, z1)


BEYOND = []


def draw_beyond(spec):
    """1.5 (d) P6b (Topologist P6i-top R-CV: roller_carrier_a beyond in section_full): a placed beyond row as u pieces split
    at the u edges of the drawn cut pieces whose z band covers it; the renderer dashes a piece whose samples all lie
    behind a cut part (section convention 3)."""
    cut_ids = {r["id"] for r in spec["features"] if r.get("section_class") == "cut"}
    for ax, fid, (u0, u1), (z0, z1) in BEYOND:
        cuts = []
        for gid, arts in sc.tagged(ax).items():
            if gid not in cut_ids:
                continue
            for a in arts:
                for q in sc.artist_polys(a):
                    xs, ys = [p[0] for p in q], [p[1] for p in q]
                    if len(q) > 2 and min(ys) <= z0 + sc.TOL_Z and max(ys) >= z1 - sc.TOL_Z and max(xs) > u0 and min(xs) < u1:
                        cuts.append((max(min(xs), u0), min(max(xs), u1)))
        cuts_u = sorted({u0, u1} | {v for c in cuts for v in c})
        for a_, b_ in zip(cuts_u, cuts_u[1:]):
            if b_ - a_ > sc.TOL_Z:
                sc.draw_rect(ax, fid, a_, b_, z0, z1)
    BEYOND.clear()


def hatch_legend(spec, section_axes):
    """1.5 (d) P6b (Designer P6i-des 1.12): one hatch legend generated from the patterns cut_hatch drew (sketch_common
    hatch_legend_text: materials with a cut piece inside the saved view limits, base and second patterns)."""
    return sc.hatch_legend_text(spec, section_axes)


def draw_plane_cc(ax, pz):
    """Cutting plane C-C in the plan inset (Designer P6i-des 3.11): chain line x = 0 across the inset, view arrows toward
    -X at both ends (the viewer at +X looks toward -X), lettered C."""
    L = pz.P.get("frame_upper.radius") + pz.P.get("profile.width")
    a = pz.P.get("profile.width") / 2
    sc.draw("plane_cc", Line2D([0, 0], [-L, L], color="k", linestyle=CHAIN, linewidth=1), ax)
    for s in (1, -1):
        sc.draw("plane_cc", Line2D([0, -a], [s * L, s * L], color="k", linewidth=1), ax)
        sc.draw("plane_cc", Line2D([-a / 2, -a, -a / 2], [s * L + a / 2 / 2, s * L, s * L - a / 2 / 2], color="k", linewidth=1), ax)
        ax.text(-a, s * L, "C", ha="right", va="center", fontsize=sc.LABEL_FONTSIZE)


def hidden_nodes(pz, spec):
    """P9r3 (M1 s15r2 S6 F5): "; <strut> bottom node hidden behind the outer barrel at u .., z_S .." for each strut drawn
    in section_full whose bottom node lies inside the barrel silhouette (|u| < drill.tube_od / 2), from its spec ends.
    P9r3b (Designer r3 N2): the strut is named by its part name and node angles ("hanger strut (stand-in) 90-150"),
    not its row id."""
    out = []
    for row in spec["features"]:
        if row.get("kind") != "strut" or FULL not in (row.get("axes") or []):
            continue
        e = row["ends"]["bottom"]
        u, z = pz.ev(e[1]), pz.zs(e[2])
        if abs(u) < pz.P.get("drill.tube_od") / 2:
            ang = "-".join(row["id"].split("_")[1:])   # hanger_90_150 -> 90-150 (top node theta, bottom node theta)
            out.append(f"; {row.get('name') or row['id']} {ang} bottom node hidden behind the outer barrel at u {u:.1f}, z_S {z:.2f}")
    return out


def stub_points(ax, pz, spec):
    """1.5 (d) P6c (Designer P6j-des 1.3, P6j-swe 4.3): {callout: {target: (u, z_S)}}: the point stub_at names on each
    leaders_to row's drawn ink, [u, z_A] expressions or {frac} along the target's two-point Line2D. The placer puts it
    first among that target's anchors."""
    out = {}
    for row in spec["features"]:
        if row.get("kind") != "callout" or not row.get("stub_at"):
            continue
        for tid, at in row["stub_at"].items():
            if isinstance(at, dict):
                ln = [a for a in sc.tagged(ax).get(tid, []) if isinstance(a, Line2D)]
                if not ln:
                    continue
                xs, zs = ln[0].get_xdata(), ln[0].get_ydata()
                f = float(at["frac"])
                q = (xs[0] + f * (xs[-1] - xs[0]), zs[0] + f * (zs[-1] - zs[0]))
            else:
                q = (pz.ev(at[0]), pz.zs(at[1]))
            out.setdefault(row["id"], {})[tid] = (float(q[0]) + sc.STUB_OFFSET_B, float(q[1]))
    return out


def draw_callout(ax, pz, row):
    """Pre-P6c callout stub (CALL-B1 plant only): one Line2D per leaders_to row, from the row's drawn ink toward the
    left of the Axes by one profile width."""
    L = pz.P.get("profile.width")
    for tid in row.get("leaders_to") or []:
        ink = [p for a in sc.tagged(ax).get(tid, []) for poly in sc.artist_polys(a) for p in poly]
        if not ink:
            continue
        xm = min(p[0] for p in ink)
        zc = (min(p[1] for p in ink) + max(p[1] for p in ink)) / 2
        sc.draw(row["id"], Line2D([xm, xm - L], [zc, zc], color=CALLOUT, linewidth=1), ax)


def draw_subs(ax, aid, pz, spec):
    """Sub-artists: pitch (gear pitch line from the spec pitch block: heel point, angle, toward the axis), balls (one
    circle per side at the race radius), pin (cross pin circle on the axis)."""
    for row in spec["features"]:
        if aid not in (row.get("axes") or [MAIN]):
            continue
        fid = row["id"]
        subs = row.get("sub_artists") or []
        pt = row.get("pitch")
        if pt and "pitch" in subs:
            r_h, z_h = pz.ev(pt["heel"][0]), pz.zs(pt["heel"][1])
            ang = math.radians(pz.ev(pt["angle"]))
            falling = "falling" in str(pt.get("toward"))
            dz_dr = math.tan(ang) if row.get("vertices") else 1 / math.tan(ang)
            r_e = r_h - pz.P.get("gear.face_width")
            z_e = z_h - (r_h - r_e) * dz_dr if falling else z_h + (r_h - r_e) * dz_dr
            if row.get("vertices"):
                sides = (1 if sum(pz.feats[fid]["place"]["y"]) > 0 else -1,)
            else:
                sides = (1, -1)
            for s in sides:
                sc.draw(f"{fid}:pitch", Line2D([s * r_h, s * r_e], [z_h, z_e], color="k", linestyle=HIDDEN, linewidth=0.5), ax)
        b = row.get("balls")
        if b and "balls" in subs:
            r, z, d = pz.ev(b["r"]), pz.zs(b["z"]), pz.ev(b["d"])
            for s in (1, -1):
                sc.draw(f"{fid}:balls", Circle((s * r, z), d / 2, fill=False, edgecolor="k", linewidth=1), ax)
        tk = row.get("ticks") or {}
        if "ticks" in subs and tk.get("count") and aid in (tk.get("axes") or [MAIN]):   # 1.5 (d) P6b (Designer P6i-des 1.7)
            for (x0, z0), (x1, z1) in sc.section_tick_segments(pz.P, pz.names, row):
                sc.draw(f"{fid}:ticks", Line2D([x0, x1], [z0, z1], color="k", linewidth=1), ax)
        bk = row.get("psru")
        if bk and "psru" in subs and bk.get("u"):   # p9ides: PSRU block sub-artist (Designer r2 F8)
            u0, u1 = pz.ev(bk["u"][0]), pz.ev(bk["u"][1])
            z0, z1 = pz.zs(bk["z"][0]), pz.zs(bk["z"][1])
            sc.draw(f"{fid}:psru", Polygon([(u0, z0), (u1, z0), (u1, z1), (u0, z1)], closed=True, fill=False, edgecolor="k",
                                         linewidth=1, hatch=sc.HATCH.get(bk.get("hatch", "steel"))), ax)
        pn = row.get("pin")
        if pn and "pin" in subs:
            sc.draw(f"{fid}:pin", Circle((0, pz.zs(pn["z"])), pz.ev(pn["d"]) / 2, fill=False, edgecolor="k", linewidth=1), ax)


# ---------------------------------------------------------------- plan inset

def _inset_style(fid):
    pre = fid.rsplit("_", 1)[0] if fid[-2:] in ("_a", "_b", "_c") else fid
    if pre == "screw":
        return {"fill": True, "facecolor": "k", "edgecolor": "k", "zorder": sc.LABEL_FONTSIZE}
    if pre in ("nut_housing", "ring_lobe", "ring_ear") or fid == "ring":
        return {"edgecolor": RING_EDGE, "linewidth": 1, "zorder": 2}
    if pre in ("frame_upper", "tie_post"):
        return {"fill": True, "facecolor": "0.85", "edgecolor": "k", "linewidth": 1, "zorder": 2}
    return {"edgecolor": "k", "linewidth": 1, "zorder": sc.LABEL_FONTSIZE + 1}


def _radial_poly(r0, r1, th, w0, w1):
    """Four-vertex piece along the radial direction at th: half-width w0 at r0, w1 at r1."""
    c, s = check_stack.cosd(th), check_stack.sind(th)
    return [(u * c - v * s, u * s + v * c) for u, v in ((r0, -w0), (r1, -w1), (r1, w1), (r0, w0))]


def draw_inset_row(ax, pz, row):
    """Inset row: round rows without a place footprint as circles (annulus rows at the outer radius), placed rows by
    footprint (radial four-vertex pieces, round circles, rectangle projection as the inscribed square), plan_poly strips."""
    P = pz.P
    fid = row["id"]
    f = pz.feats.get(fid, {})
    kw = _inset_style(fid)
    kw.setdefault("fill", False)
    proj = (row.get("projection_by_axes") or {}).get(PLAN, row.get("projection"))
    if row.get("kind") == "callout":
        return
    if fid == "plane_cc":
        draw_plane_cc(ax, pz)
        return
    if fid in ("drill_bevel", "iris_bevel"):
        sc.draw(fid, Circle((0, 0), P.get("gear.heel_tip_r"), **kw), ax)
        return
    if fid == "top_tie_plate":   # P9r3 (M1 s15r2 S6 F6): the box tie ring as its annulus, inner edge r tie_plate_r_in drawn (was the r_out circle)
        ro, ri = P.get("frame_upper.tie_plate_r_out"), P.get("frame_upper.tie_plate_r_in")
        sc.draw(fid, Annulus((0, 0), ro, ro - ri, **kw), ax)
        return
    if fid == "ring":   # ring plate annulus, bore to r_base, as S2 (lobes, ears and housings are their own rows)
        sc.draw(fid, Annulus((0, 0), P.get("ring.r_base"), P.get("ring.r_base") - P.get("ring.clearance_bore") / 2, **kw), ax)
        return
    if f.get("plan_pieces"):
        for pc in f["plan_pieces"]:
            _poly(ax, fid, pc, **kw)
        return
    pl = f.get("place")
    if not pl:
        sec = row.get("section")
        if sec:
            rs = [pz.ev(e) for pc in (sec if isinstance(sec[0], list) else [sec]) for e in pc[:2]]
            sc.draw(fid, Circle((0, 0), max(rs), **kw), ax)
        elif f.get("depth"):
            sc.draw(fid, Circle((0, 0), max(abs(v) for v in f["depth"]), **kw), ax)
        return
    th, w = pl["theta"], pl["half_width"]
    c, s = check_stack.cosd(th), check_stack.sind(th)
    if pl["footprint"] == "radial" and row.get("kind") == "gear":   # toothed piece narrowing to the toe, hub piece (as S2)
        heel = P.get("pinion.r_heel")
        sc.draw(fid, Polygon(_radial_poly(pl["r_in"], heel, th, w * pl["r_in"] / heel, w), closed=True, **kw), ax)
        hh = P.get("pinion.hub_d") / 2 if not sc.HUB_INSET_W_B else w / 2   # hub D30 in every view (Topologist P6i-top R-HUB; RHUB-B plants w / 2)
        sc.draw(fid, Polygon(_radial_poly(heel, pl["r_out"], th, hh, hh), closed=True, **kw), ax)
        return
    if pl["footprint"] == "radial":
        sc.draw(fid, Polygon(check_stack.radial_corners(pl["r_in"], pl["r_out"], th, w, pl.get("rot", 0)), closed=True, **kw), ax)
        return
    cx, cy = pl["r_c"] * c, pl["r_c"] * s
    if proj == "rectangle":
        h = w / math.sqrt(2)
        sq = [(cx + a * c - b * s, cy + a * s + b * c) for a, b in ((-h, -h), (h, -h), (h, h), (-h, h))]
        sc.draw(fid, Polygon(sq, closed=True, **kw), ax)
    else:
        sc.draw(fid, Circle((cx, cy), w, **kw), ax)


# ---------------------------------------------------------------- figure

def _crop(ax, pz, spec, aid):
    cr = (spec.get("crop") or {}).get(aid) or {}
    if cr.get("u"):
        ax.set_xlim(*cr["u"])
    if cr.get("z_A_expr"):
        ax.set_ylim(*(pz.zs(e) for e in cr["z_A_expr"]))


def build(P, spec, stack):
    """check_sketch.py entry point: {pose id: Figure} (one figure at section_figure.pose)."""
    sf = spec.get("section_figure") or {}
    pid = sf.get("pose", "capture_end")
    pz = Pose(P, stack, pid)
    title = (f"section C-C through the drill axis (x = 0, seen from +X; u = +Y), pose {pid}: stall-down fault, "
             f"tip {stack['poses'][pid]['tip_z_S']:.2f} z_S; top end close-up")
    fig, ax = sc.setup_figure(spec["view"], title=title, insets=spec.get("insets"), layout=spec["sketch"])
    axes = {MAIN: ax}
    for a in fig.axes:
        if getattr(a, "sketch_axes", None) in (FULL, PLAN, DET):
            axes[a.sketch_axes] = a
    for row in spec["features"]:
        for aid in row.get("axes") or [MAIN]:
            a = axes.get(aid)
            if a is None or not sc.body_drawn(row, aid):
                continue
            if aid == PLAN:
                draw_inset_row(a, pz, row)
            else:
                draw_section_row(a, pz, row)
    draw_beyond(spec)
    for aid in [x for x in SECS if x in axes]:
        draw_subs(axes[aid], aid, pz, spec)
    ctx = sc.Ctx(P=P, spec=spec, figs={pid: fig}, stack=stack, view=spec["view"])
    for aid in [x for x in SECS if x in axes]:
        sc.render_section(ctx, axes[aid], pid, aid=aid)
        _crop(axes[aid], pz, spec, aid)
    sc.render_plan(sc.axes_context(ctx, PLAN), axes[PLAN], pid)
    sc.finish_axes(axes[PLAN])
    g = P.get
    notes = [
        (None, f"section C-C: plane x = 0 through the drill axis, the theta {g('pinion.angle')[0]:g} pinion pair (u > 0) and screw c at theta "
               f"{g('jackscrew.angle')[2]:g} (u = {g('jackscrew.pitch_radius') * check_stack.sind(g('jackscrew.angle')[2]):g}); viewer at +X, u = +Y right, z up (z_S plotted)"),
        (None, hatch_legend(spec, tuple(axes[x] for x in SECS if x in axes)), sc.LEGEND_GID),
    ] + [(None, t) for t in sc.key_mark_notes(spec, P)] + [   # P9d (Designer r2 re-check FIX D1): key-mark lines as their own note entries, before the figure note (as S1)
        (None, spec["figure_note"].replace("; ", ";\n"), sc.NOTE_GID),
    ] + ([(None, (spec["figure_note_drawn"] + "".join(hidden_nodes(pz, spec))).replace("; ", ";\n"))] if spec.get("figure_note_drawn") else [])   # P9r3 (brief item 5, S6 F5)
    for aid in [x for x in SECS if x in axes]:
        axes[aid]._sc_stub_at = stub_points(axes[aid], pz, spec)
    for aid in [x for x in (MAIN, FULL, PLAN, DET) if x in axes]:
        actx = sc.axes_context(ctx, aid)
        sc.place_plan_labels(axes[aid], actx, pid, margin=True, stack_pose=pz.feats, notes=notes if aid == MAIN else (),
                             edge_leaders=True, collinear=True)
    return {pid: fig}


def main(argv=None):
    ap = argparse.ArgumentParser(description="S6 section C-C through the drill axis, three Axes: write the PNG")
    ap.add_argument("--rev", type=int, default=1)
    a = ap.parse_args(argv)
    P = Params()
    spec = load_spec(HERE / "s6_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    name = (spec.get("section_figure") or {}).get("name", "s6_ring_gear")
    out = []
    for pid, fig in build(P, spec, stack).items():
        path = output_path(f"{name}_r{a.rev}.png")   # wip/ (sketch_loader output rule)
        fig.savefig(path, bbox_inches="tight")
        out.append(path)
    for p in out:
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
