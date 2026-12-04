"""Controls for 1.5 (c) (red-first, research/sean/cr_scratch/step1.5_engineer_redfirst.md): the S6-x fixtures from the
signed s6_spec.yaml (S6-1 to S6-11; Z "fixture from the spec", one B per branch), the race-groove section-piece type
(sketch_common.groove_section_polys) and the S6 record certifiers.

The S6 fixture draws every row of the signed spec faithfully from check_stack values at the section_figure pose in the
three declared Axes: section (top end), section_full (whole drill) and inset_plan (plan inset, through the S2 plan drawer
builders._s2_draw_row). Section rows: `section` pieces mirrored about u = 0 (round rows), section_u pieces at their u,
placed rows at their plan-y span (u = +Y), gear rows as their section polygons (drill and iris bevel trapezoids from the
tooth-corner keys, pinions from the spec `vertices`), the race inserts by the groove piece types, struts as lines between
their `ends`; sub-artists pitch (spec pitch blocks), balls, pin; the stall-down arrow; callouts as tagged text. Each B
plants one defect on that drawing, or edits the spec / params and draws faithfully.

Records: the record certifiers read frozen copies of the accepted S1 r10, S2 r11, S3 r9 and S4 r2 records
(fixtures/record_tree) held in memory (ctx.records_mem), keys_read refreshed to the live params and overlay (standing for
S1 r11, S2 r12, S3 r10, S4 r3 with the same K7 entries); the live records are stale at 1.5 (c).
"""
import copy
import json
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
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Polygon  # noqa: E402

S6_SPEC = SK / "s6_spec.yaml"
CHECK_STACK_PATH = SK / "check_stack.py"
MAIN, FULL, PLAN = "section", "section_full", "inset_plan"
DET = "detail_t"   # P9b (Designer r2 inputs F7): detail T, the top stop
RECORDS = ("s1_checks_r16.json", "s2_checks_r16.json", "s3_checks_r14.json", "s4_checks_r7.json")   # 2.L L1 redraw (load-cell provision, Design Note 48): frozen copies of the redrawn wip records; were r15, r15, r13, r7 (2.R), r10, r11, r9, r2


def _builders():
    import builders
    return builders


def _axes(fig, aid):
    return next((a for a in fig.axes if getattr(a, "sketch_axes", None) == aid), fig.axes[0] if aid == MAIN else None)


# ---------------------------------------------------------------- drawing

def _names(stack, pid):
    return stack["poses"][pid]["vars_z_A"]


def _shift(stack, pid):
    pr = stack["poses"][pid]
    return pr["tip_z_S"] - pr["tip_z_A"]


def _ev(P, stack, pid, e):
    return float(check_stack.eval_expr(str(e), P, _names(stack, pid)))


def _zs(P, stack, pid, e):
    return _ev(P, stack, pid, e) + _shift(stack, pid)


def _poly(ax, fid, pts, **kw):
    kw.setdefault("fill", False)
    return sc.draw(fid, Polygon(pts, closed=True, **kw), ax)


def _mirror(ax, fid, rz):
    for s in (1, -1):
        pts = [(s * r, z) for r, z in rz]
        _poly(ax, fid, pts if s > 0 else pts[::-1])


def _bevel_rz(P, stack, pid, fid):
    """+u section polygon (r, z_S) of the drill or iris bevel tooth rim from the corner keys."""
    zs = lambda e: _zs(P, stack, pid, e)  # noqa: E731
    toe, heel = P.get("gear.toe_tip_r"), P.get("gear.heel_tip_r")
    if fid == "drill_bevel":
        zb = zs("tip + drill.cap_top_above_tip")
        return [(toe, zs("tip + gear.toe_tip_above_tip")), (heel, zs("tip + gear.heel_tip_above_tip")), (heel, zb), (toe, zb)]
    zb = zs("tip + gear.iris_rim_top_above_tip")
    return [(toe, zb), (heel, zb), (heel, zs("tip + gear.iris_heel_tip_above_tip")), (toe, zs("tip + gear.iris_toe_tip_above_tip"))]


def _pinion_rz(P, stack, pid, row, f):
    """Section polygon (u, z_S) of a pinion from the spec vertices (offsets from the pinion axis), on the side of its
    place footprint (u = plan y)."""
    v = row["vertices"]
    zc = (f["z_min"] + f["z_max"]) / 2
    side = 1 if sum(f["place"]["y"]) > 0 else -1
    r_toe, h_toe = _ev(P, stack, pid, v["toe_tip"][0]), float(v["toe_tip"][1])
    r_heel_tip, h_heel = _ev(P, stack, pid, v["heel_tip"][0]), float(v["heel_tip"][1])
    r_back = _ev(P, stack, pid, v["back_face"])
    rz = [(r_toe, zc - h_toe), (r_heel_tip, zc - h_heel), (r_back, zc - h_heel), (r_back, zc + h_heel), (r_heel_tip, zc + h_heel), (r_toe, zc + h_toe)]
    return [(side * r, z) for r, z in rz]


def draw_section_row(ax, P, spec, stack, pid, row):
    fid = row["id"]
    f = stack["poses"][pid]["features"].get(fid)
    kind = row.get("kind")
    if kind == "callout":
        t = ax.text(-320, stack["poses"][pid]["tip_z_S"] + 600 + 60 * ["callout_iris", "callout_cutter_joint", "callout_hanger"].index(fid)
                    if fid in ("callout_iris", "callout_cutter_joint", "callout_hanger") else 0, (row.get("label") or {}).get("text") or fid, fontsize=5)
        t.set_gid(fid)
        return
    if f is None:
        return
    z0, z1 = f.get("z_min"), f.get("z_max")
    if kind == "line":
        if fid == "drill_axis":
            sc.draw(fid, Line2D([0, 0], [z0, z1], linestyle="-."), ax)
        else:
            u0, u1 = sorted(f["place"]["y"]) if f.get("place") else (f.get("depth") or (-50.0, 50.0))
            sc.draw_hline(ax, fid, u0, u1, z0, linestyle="-.")
        return
    if kind == "arrow":
        sc.draw(fid, FancyArrowPatch((0.0, z0), (0.0, z1), arrowstyle="-|>", mutation_scale=8, shrinkA=0, shrinkB=0, lw=1.2), ax)
        return
    if kind == "strut":
        e = row["ends"]
        pts = [(_ev(P, stack, pid, e[k][1]), _zs(P, stack, pid, e[k][2])) for k in ("top", "bottom")]
        sc.draw(fid, Line2D([p[0] for p in pts], [p[1] for p in pts]), ax)
        return
    if fid in ("drill_bevel", "iris_bevel"):
        _mirror(ax, fid, _bevel_rz(P, stack, pid, fid))
        for pc in row.get("section") or []:
            r0, r1 = _ev(P, stack, pid, pc[0]), _ev(P, stack, pid, pc[1])
            lo, hi = _zs(P, stack, pid, pc[2]), _zs(P, stack, pid, pc[3])
            _mirror(ax, fid, [(r0, lo), (r1, lo), (r1, hi), (r0, hi)])
        return
    if kind == "gear" and row.get("vertices"):   # 1.5 (d) P6b: bored, hubbed pieces (sketch_common.pinion_section_pieces, R-SP)
        for _n, q in sc.pinion_section_pieces(P, _names(stack, pid), row, f):
            _poly(ax, fid, q)
        return
    if kind == "sphere":   # 1.5 (d) P6b (TP1.5c-9 g): no body piece; the balls are <row>:balls only (s6_ring_gear.py)
        return
    if any(row.get(k) for k in getattr(sc, "GROOVE_TYPES", ())) and hasattr(sc, "groove_section_polys"):
        for _s, pts in sc.groove_section_polys(P, _names(stack, pid), row):
            _poly(ax, fid, pts)
        return
    if row.get("section_u"):
        for pc in row["section_u"]:
            u0, u1 = sorted((_ev(P, stack, pid, pc[0]), _ev(P, stack, pid, pc[1])))
            sc.draw_rect(ax, fid, u0, u1, _zs(P, stack, pid, pc[2]), _zs(P, stack, pid, pc[3]))
        return
    sec = row.get("section")
    if sec:
        if isinstance(sec[0], list):
            for pc in sec:
                r0, r1 = _ev(P, stack, pid, pc[0]), _ev(P, stack, pid, pc[1])
                lo, hi = _zs(P, stack, pid, pc[2]), _zs(P, stack, pid, pc[3])
                _mirror(ax, fid, [(r0, lo), (r1, lo), (r1, hi), (r0, hi)])
        else:
            r0, r1 = _ev(P, stack, pid, sec[0]), _ev(P, stack, pid, sec[1])
            _mirror(ax, fid, [(r0, z0), (r1, z0), (r1, z1), (r0, z1)])
        return
    if f.get("place"):
        u0, u1 = sorted(f["place"]["y"])
    else:
        u0, u1 = f.get("depth") or (-10.0, 10.0)
    sc.draw_rect(ax, fid, u0, u1, z0, z1)


def draw_subs(ax, aid, P, spec, stack, pid, skip=()):
    """Sub-artists: pitch (gear pitch line from the spec pitch block: heel point, angle, toward the axis), balls (one
    circle per side at the race radius), pin (cross pin circle on the axis)."""
    for row in spec["features"]:
        if aid not in (row.get("axes") or [MAIN]) or row["id"] in skip:   # 1.5 (d) P6b: a skipped row draws no sub-artists (R-RB: race is its balls)
            continue
        fid = row["id"]
        pt = row.get("pitch")
        if pt and "pitch" in (row.get("sub_artists") or []):
            r_h, z_h = _ev(P, stack, pid, pt["heel"][0]), _zs(P, stack, pid, pt["heel"][1])
            ang = math.radians(_ev(P, stack, pid, pt["angle"]))
            falling = "falling" in str(pt.get("toward"))
            if fid.startswith("pinion") or fid.startswith("iris_pinion"):
                dz_dr = math.tan(ang)                      # pinion cone generator: dz / dr = tan(pinion pitch angle)
            else:
                dz_dr = 1.0 / math.tan(ang)                # gear cone generator: dr / dz = tan(gear pitch angle)
            r_e = r_h - 40.0
            z_e = z_h - (r_h - r_e) * dz_dr if falling else z_h + (r_h - r_e) * dz_dr
            for s in ((1, -1) if not row.get("vertices") else (1 if fid.endswith("_c") else -1,)):
                sc.draw(f"{fid}:pitch", Line2D([s * r_h, s * r_e], [z_h, z_e], linestyle="--"), ax)
        b = row.get("balls")
        if b and "balls" in (row.get("sub_artists") or []):
            r, z, d = _ev(P, stack, pid, b["r"]), _zs(P, stack, pid, b["z"]), _ev(P, stack, pid, b["d"])
            for s in (1, -1):
                sc.draw(f"{fid}:balls", Circle((s * r, z), d / 2, fill=False), ax)
        tk = row.get("ticks") or {}
        if "ticks" in (row.get("sub_artists") or []) and tk.get("count") and aid in (tk.get("axes") or [MAIN]):   # 1.5 (d) P6b
            for (x0, z0), (x1, z1) in sc.section_tick_segments(P, _names(stack, pid), row):
                sc.draw(f"{fid}:ticks", Line2D([x0, x1], [z0, z1]), ax)
        pn = row.get("pin")
        if pn and "pin" in (row.get("sub_artists") or []):
            sc.draw(f"{fid}:pin", Circle((0.0, _zs(P, stack, pid, pn["z"])), _ev(P, stack, pid, pn["d"]) / 2, fill=False), ax)


RING_DISK = False   # 2.R R4 (Topologist R3 FIX 2): True is the pre-R4 fixture inset ring, a disk at the outer depth r 262 (RINGI-B)


def draw_plan_row(ax, P, spec, stack, pid, row):
    """Inset row through the S2 plan drawer, projection per projection_by_axes; round rows without a place (ring) as a
    circle at the outer depth; a section list as its outer annulus."""
    b = _builders()
    fid = row["id"]
    f = stack["poses"][pid]["features"].get(fid, {})
    r2 = dict(row)
    pba = row.get("projection_by_axes") or {}
    if PLAN in pba:
        r2["projection"] = pba[PLAN]
    if row.get("kind") == "callout":   # 2.R redraw: callout_hanger moves to the inset (axes [inset_plan]); tagged text, as the section callouts
        t = ax.text(-300, 300, (row.get("label") or {}).get("text") or fid, fontsize=5)
        t.set_gid(fid)
        return
    if fid == "plane_cc":   # 1.5 (d) P6b: the cutting-plane line x = 0 (s6_ring_gear.draw_plane_cc)
        L = P.get("frame_upper.radius") + P.get("profile.width")
        sc.draw(fid, Line2D([0, 0], [-L, L], linestyle="-."), ax)
        return
    if fid in ("drill_bevel", "iris_bevel"):
        sc.draw(fid, Circle((0, 0), P.get("gear.heel_tip_r"), fill=False), ax)
        return
    if fid == "ring" and not RING_DISK:   # 2.R R4 (Topologist R3 FIX 2): the ring plate annulus to r_base, as s6_ring_gear.py
        from matplotlib.patches import Annulus   # draws it (l.346; lobes, ears and housings are their own rows)
        sc.draw(fid, Annulus((0, 0), P.get("ring.r_base"), P.get("ring.r_base") - P.get("ring.clearance_bore") / 2, fill=False), ax)
        return
    sec = row.get("section")
    if sec and isinstance(sec[0], list):
        names = _names(stack, pid)
        rs = [float(check_stack.eval_expr(str(e), P, names)) for pc in sec for e in pc[:2]]
        from matplotlib.patches import Annulus
        sc.draw(fid, Annulus((0, 0), max(rs), max(rs) - min(rs), fill=False), ax)
        return
    if not f.get("place") and not f.get("plan_pieces") and not sec and f.get("depth"):
        sc.draw(fid, Circle((0, 0), max(abs(v) for v in f["depth"]), fill=False), ax)
        return
    if row.get("kind") == "gear" and f.get("place") and f["place"]["footprint"] == "radial":   # 1.5 (d) P6c: as s6_ring_gear (hub D30, R-HUB)
        pl = f["place"]
        th, w, heel = pl["theta"], pl["half_width"], P.get("pinion.r_heel")
        c_, s_ = check_stack.cosd(th), check_stack.sind(th)
        rp = lambda r0, r1, w0, w1: [(u * c_ - v * s_, u * s_ + v * c_) for u, v in ((r0, -w0), (r1, -w1), (r1, w1), (r0, w0))]  # noqa: E731
        sc.draw(fid, Polygon(rp(pl["r_in"], heel, w * pl["r_in"] / heel, w), closed=True, fill=False), ax)
        hh = P.get("pinion.hub_d") / 2
        sc.draw(fid, Polygon(rp(heel, pl["r_out"], hh, hh), closed=True, fill=False), ax)
        return
    if r2.get("projection") == "circle" and f.get("place") and f["place"]["footprint"] == "round":
        pl = f["place"]
        sc.draw(fid, Circle((pl["r_c"] * check_stack.cosd(pl["theta"]), pl["r_c"] * check_stack.sind(pl["theta"])), pl["half_width"], fill=False), ax)
        return
    b._s2_draw_row(ax, P, spec, stack, pid, r2)


def s6_draw(P, spec, stack, mutate=None, skip=()):
    pid = (spec.get("section_figure") or {}).get("pose", "capture_end")
    fig, ax = sc.setup_figure(spec["view"], title=f"S6 fixture, section C-C at pose {pid}", insets=spec.get("insets"))
    axes = {MAIN: ax, FULL: _axes(fig, FULL), PLAN: _axes(fig, PLAN), DET: _axes(fig, DET)}   # P9b: detail T (S6 F7)
    for row in spec["features"]:
        if row["id"] in skip:
            continue
        for aid in row.get("axes") or [MAIN]:
            a = axes.get(aid)
            if a is None:
                continue
            if aid == PLAN:
                draw_plan_row(a, P, spec, stack, pid, row)
            else:
                draw_section_row(a, P, spec, stack, pid, row)
    for aid in (MAIN, FULL, DET):
        if axes.get(aid) is not None:
            draw_subs(axes[aid], aid, P, spec, stack, pid, skip=skip)
    sc.finish_axes(ax)
    for aid in (MAIN, FULL, DET):   # 1.5 (d) P6c: the spec crop, as s6_ring_gear._crop (R-CV rule 2 judges both section Axes)
        cr = (spec.get("crop") or {}).get(aid) or {}
        if axes.get(aid) is not None and cr.get("z_A_expr"):
            if cr.get("u"):
                axes[aid].set_xlim(*cr["u"])
            axes[aid].set_ylim(*(check_stack.to_shop_floor(float(check_stack.eval_expr(str(e), P, _names(stack, pid))), P) for e in cr["z_A_expr"]))
    if mutate:
        mutate(fig, axes, P, spec, stack, pid)
    return {pid: fig}


def _ctx_of(P, spec, stack, figs):
    return sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"], script_paths=[], check_stack_path=CHECK_STACK_PATH)


def s6_ctx(spec_mut=None, values=None, mutate=None, skip=(), records=True, drop=()):
    """Live S6 spec drawn faithfully (one figure at section_figure.pose). spec_mut(spec), values {key: value} (a spec or
    params decision drawn faithfully); mutate(fig, axes, P, spec, stack, pid) plants a drawing defect after the faithful
    draw; drop: overlay keys removed. records: a fresh records directory (frozen accepted records, keys_read refreshed)."""
    plain = spec_mut is None and not values and not skip and not drop

    def make(mut=None):
        P = Params()
        for k in drop:
            P.leaves.pop(k, None)
            P.overlay.pop(k, None)
        for k, v in (values or {}).items():
            P.leaves[k] = dict(P.leaves[k], value=v)
        sp = load_spec(S6_SPEC)
        if spec_mut:
            spec_mut(sp)
        stack = check_stack.evaluate_spec(P, sp)
        return P, sp, stack, s6_draw(P, sp, stack, mutate=mut, skip=skip)
    if plain:   # the faithful drawing from the per-worker cache, the plant applied to the copy
        P, spec, stack, figs = _builders().draw_cache("s6 fixture", [S6_SPEC], make, mods=(globals(),))
        if mutate:
            pid = next(iter(figs))
            fig = figs[pid]
            mutate(fig, {MAIN: _axes(fig, MAIN), FULL: _axes(fig, FULL), PLAN: _axes(fig, PLAN), DET: _axes(fig, DET)}, P, spec, stack, pid)
    else:
        P, spec, stack, figs = _builders()._timed(lambda: make(mutate))
    c = _ctx_of(P, spec, stack, figs)
    if records:
        c.records_mem = _records_mem(P, records if callable(records) else None)
    return c


# ---------------------------------------------------------------- records

def _records_mem(P, mut=None):
    """[(path, record)] of frozen copies of the S1 r16, S2 r16, S3 r14, S4 r7 records (fixtures/record_tree; 2.L L1 redraw),
    accepted, keys_read refreshed to the live params and overlay; mut(name, rec) edits one. Held in memory
    (checks_s6._records reads ctx.records_mem), so no temporary directory is left."""
    out = []
    for name in RECORDS:
        rec = json.loads((HERE / "record_tree" / name).read_text(encoding="utf-8"))
        rec.pop("superseded_by", None)
        rec["accepted"] = True
        for k, v in rec["keys_read"].items():
            if P.has(k):
                v["value"] = P.get(k)
        if mut:
            mut(name, rec)
        out.append((HERE / "record_tree" / name, rec))
    return out


# ---------------------------------------------------------------- plants (helpers)

def _shift_art(arts, dz=0.0, du=0.0):
    for a in arts:
        if isinstance(a, Polygon):
            a.set_xy([(x + du, y + dz) for x, y in a.get_xy()])
        elif isinstance(a, Line2D):
            a.set_xdata([x + du for x in a.get_xdata()])
            a.set_ydata([y + dz for y in a.get_ydata()])
        elif isinstance(a, Circle):
            c = a.center
            a.center = (c[0] + du, c[1] + dz)
        elif hasattr(a, "set_y"):
            a.set_y(a.get_y() + dz)
            a.set_x(a.get_x() + du)


def _remove(ax, gid):
    for a in list(sc.tagged(ax).get(gid, [])):
        a.remove()


def _link(spec, chain, x, y):
    return next(l for l in spec["chains"][chain] if set(l["pair"]) == {x, y})


_LIVE = {}


def s6_live():
    """Z: the signed S6 spec drawn faithfully in the three Axes, fresh records (every S6-x Z)."""
    return s6_ctx()


# ---------------------------------------------------------------- S6-1

def s6_1_b1():
    """S6-1 B: drill flange drawn 1 above the cap aft face (face open)."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(sc.tagged(ax[MAIN])["drill_flange"], dz=1.0))


def s6_1_b2():
    """S6-1 B: pilot bore = cap OD - 1 (drill.flange_pilot_wall unchanged, lip moved 0.5 inward)."""
    def mut(sp):
        r = next(r for r in sp["features"] if r["id"] == "drill_flange")
        i = next(k for k, pc in enumerate(r["section"]) if str(pc[0]).strip() == "drill.cap_od / 2")   # 1.5 (d) P6: the pilot-lip piece by its key
        r["section"][i] = ["drill.cap_od / 2 - 0.5", "drill.cap_od / 2 - 0.5 + drill.flange_pilot_wall", r["section"][i][2], r["section"][i][3]]
    return s6_ctx(spec_mut=mut)


def s6_1_b3():
    """S6-1 B: one in-plane flange bolt removed (the +u head and shank)."""
    def m(fig, ax, *a):
        for art in list(sc.tagged(ax[MAIN])["flange_bolts"]):
            if min(x for x, _ in sc.artist_polys(art)[0]) > 0:
                art.remove()
    return s6_ctx(mutate=m)


# ---------------------------------------------------------------- S6-2

def s6_2_b1():
    """S6-2 B: drill-set gear and pinion pitch angles swapped (the gear pitch line drawn at pinion.pitch_angle and the
    pinion pitch line at gear.pitch_angle)."""
    def mut(sp):
        rows = {r["id"]: r for r in sp["features"]}
        rows["drill_bevel"]["pitch"]["angle"] = "pinion.pitch_angle"
        rows["pinion_c"]["pitch"]["angle"] = "gear.pitch_angle"
    return s6_ctx(spec_mut=mut)


def s6_2_b2():
    """S6-2 B: iris bevel drawn teeth down (the tooth rim mirrored about the rim top plane)."""
    def m(fig, ax, P, spec, stack, pid):
        zb = _zs(P, stack, pid, "tip + gear.iris_rim_top_above_tip")
        for art in sc.tagged(ax[MAIN])["iris_bevel"]:
            xy = art.get_xy()
            if max(y for _, y in xy) > zb + 1:
                art.set_xy([(x, 2 * zb - y) for x, y in xy])
    return s6_ctx(mutate=m)


def s6_2_b3():
    """S6-2 B: gear.toe_tip_above_tip moved 1 mm (the drawn tooth corners: tip-line apex miss over 0.5)."""
    P = Params()
    return s6_ctx(values={"gear.toe_tip_above_tip": P.get("gear.toe_tip_above_tip") + 1.0})


# ---------------------------------------------------------------- chains (S6-3 to S6-7, S6-9)

def s6_3_b1():
    """S6-3 B: rail carriages removed (anti-rotation member absent from the inset)."""
    return s6_ctx(skip=("carriage_a", "carriage_b", "carriage_c"))


def s6_3_b2():
    """S6-3 B: flange bolts removed (the pilot alone carries no torque)."""
    return s6_ctx(skip=("flange_bolts",))


def s6_4_b1():
    """S6-4 B: support box c drawn 1 clear of the lobe top (box feet face open)."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(sc.tagged(ax[MAIN])["support_box_c"], dz=1.0))


def s6_4_b2():
    """S6-4 B: drill pinion c drawn above the drill bevel (polygon raised by 2 x the axis-to-flange distance)."""
    def m(fig, ax, P, spec, stack, pid):
        zf = _zs(P, stack, pid, "tip + drill.cap_top_above_tip")
        arts = sc.tagged(ax[MAIN])["pinion_c"]
        zc = sum(sc.extent_z(sc.pieces(ax[MAIN], "pinion_c"))) / 2
        _shift_art(arts, dz=2 * (zf - zc) + 40.0)
    return s6_ctx(mutate=m)


def s6_4_b3():
    """S6-4 B: jaw coupling replaced by a rigid shaft joint: link motor23_c|drill_stub_c (an excluded pair) on the weight
    path, in place of pinion_c|drill_stub_c."""
    def mut(sp):
        lk = _link(sp, "weight", "pinion_c", "drill_stub_c")
        lk["pair"] = ["motor23_c", "drill_stub_c"]
    return s6_ctx(spec_mut=mut)


def s6_4_b4():
    """S6-4 B: stabilizer branch removed (the hanger struts not drawn: the stabilizer weight branch open)."""
    return s6_ctx(skip=("hanger_90_30", "hanger_90_150", "hanger_210_150", "hanger_210_270", "hanger_330_270", "hanger_330_30"))


def s6_5_b1():
    """S6-5 B: race removed (no path from the iris bevel to the flange)."""
    return s6_ctx(skip=("race",))


def s6_5_b2():
    """S6-5 B: iris pinion c drawn below the iris bevel (moved down 80)."""
    return s6_ctx(mutate=lambda fig, ax, *a: _shift_art(sc.tagged(ax[MAIN])["iris_pinion_c"], dz=-80.0))


def s6_5_b3():
    """S6-5 B: rod bottomed in the sun-shaft socket: link rod|back_cap (an excluded pair) in the stall-down chain."""
    def mut(sp):
        sp["chains"]["stall_down"].insert(0, {"pair": ["rod", "back_cap"], "kind": "face", "face": {"z": "tip + drill.rod_top_above_tip - drill.rod_length", "upper": "rod"}, "certifiers": ["S6 rod|back_cap"]})
    return s6_ctx(spec_mut=mut)


def s6_5_b4():
    """S6-5 B: short-core route without an S4 record certifier (core_seat|carrier certified by declared text only)."""
    def mut(sp):
        _link(sp, "stall_down", "core_seat", "carrier")["certifiers"] = ["declared: carrier on the core seat"]
    return s6_ctx(spec_mut=mut)


def s6_5_b5():
    """S6-5 B: the base link open in every certifier. 2.R R1s: member c reaches base_frame through foot_plate_c and
    foot_bolt_c (declared); the record-certified base link of stall_down is base_frame|base_plate (S1 and S2 records),
    so the plant reads that pair F in the S1 and S2 records (pre-change plant: frame_upper_c|base_frame in S2, S3)."""
    def mut(name, rec):
        if name[:2] in ("s1", "s2"):
            k7 = next(c for c in rec["checks"] if c["id"] == "K7")
            f = k7.get("test_fields") or ["pose", "pair", "class", "state"]
            i = f.index("state")
            for tt in k7["tests"]:
                if tt[f.index("pair")] in ("base_plate|base_frame", "base_frame|base_plate"):
                    tt[i] = "F"
    return s6_ctx(records=mut)


def s6_5_b6():
    """S6-5 B (race-groove piece type): the race inserts drawn as plain rectangles (no V groove, no arc notch)."""
    def mut(sp):
        for r in sp["features"]:
            if r["id"] in ("v_insert", "arc_insert"):
                r.pop("section_poly", None)
                r.pop("section_arc", None)
    return s6_ctx(spec_mut=mut)


def s6_5_b7():
    """S6-5 B: stale S3 record (jackscrew.lead recorded 8): every S3 record certifier certifies nothing."""
    def mut(name, rec):
        if name.startswith("s3_"):
            rec["keys_read"]["jackscrew.lead"]["value"] = 8
    return s6_ctx(records=mut)


def s6_6_b1():
    """S6-6 B: stop faces removed (stop sleeve c not in the stack: the first contact is another body)."""
    def mut(sp):
        sp["features"] = [r for r in sp["features"] if r["id"] != "stop_sleeve_c"]
    return s6_ctx(spec_mut=mut)


def s6_6_b2():
    """S6-6 B: box-ring underside at 1981.25 z_A (below the support-box tops at park + overtravel + 10)."""
    return s6_ctx(values={"frame_upper.top_tie_z": 1981.25})


def s6_7_b1():
    """S6-7 B: one roller removed (roller_b at theta 30: two rollers 120 deg apart leave one direction free)."""
    return s6_ctx(skip=("roller_b",))


def s6_7_b2():
    """S6-7 B: strut hanger_90_150 inset strip drawn 1 off its spec plan_poly strip (2.R redraw: the six struts leave
    section_full, so the all_of strut test reads the inset strip; was the section_full line 1 short of its bottom pin)."""
    def m(fig, ax, *a):
        _shift_art(sc.tagged(ax[PLAN])["hanger_90_150"], du=1.0)
    return s6_ctx(mutate=m)


def s6_7_b3():
    """S6-7 B: hanger removed (lateral only through the meshes): the six struts not drawn."""
    return s6_ctx(skip=("hanger_90_30", "hanger_90_150", "hanger_210_150", "hanger_210_270", "hanger_330_270", "hanger_330_30"))


def s6_9_b1():
    """S6-9 B: rod drawn 66.11 long against the 81.24 key (bottom raised 15.13 in the drawing: hex engagement 6.97 against
    22.1; the socket mouth is set by the keys)."""
    def m(fig, ax, *a):
        for art in sc.tagged(ax[MAIN])["rod"]:
            art.set_y(art.get_y() + 15.13)
            art.set_height(art.get_height() - 15.13)
    return s6_ctx(mutate=m)


def s6_9_b2():
    """S6-9 B: callout_iris removed."""
    return s6_ctx(skip=("callout_iris",))


def s6_9_b3():
    """S6-9 B: iris flange cross pin removed."""
    return s6_ctx(mutate=lambda fig, ax, *a: _remove(ax[MAIN], "iris_flange:pin"))


def s6_9_b4():
    """S6-9 B: NEMA 23 c not drawn (reaction unclosed: motor23_c|support_box_c open)."""
    return s6_ctx(skip=("motor23_c",))


# ---------------------------------------------------------------- S6-8

def s6_8_z2():
    """S6-8 Z (premise floor): top restraint at frame_upper.top_restraint_min 2.47e8: lateral term 0.300 at park."""
    P = Params()
    return s6_ctx(values={"frame_upper.top_restraint_plate": P.get("frame_upper.top_restraint_min")})


def s6_8_b1():
    """S6-8 B: column base pinned (premise 1 and the lateral term)."""
    return s6_ctx(spec_mut=lambda sp: sp["s6_checks"]["S6-8"].__setitem__("base", "pinned"))


def s6_8_b2():
    """S6-8 B: 30-6060 columns (E 69000, I 3.0e5)."""
    return s6_ctx(values={"frame_upper.member_E": 69000, "frame_upper.member_I": 300000})


def s6_8_b3():
    """S6-8 B: tie as a pin (top restraint 0): lateral term 0.700, premise 2 fails."""
    return s6_ctx(values={"frame_upper.top_restraint_plate": 0.0})


def s6_8_b4():
    """S6-8 B: the retired 10 mm plate (top restraint 7.62e6, Designer P2f2 R5 3D FE): 0.634, premise 2 fails."""
    return s6_ctx(values={"frame_upper.top_restraint_plate": 7.62e6})


def s6_8_b5():
    """S6-8 B: box ring with joint S_j 2e8 (kt_eq 1.62e8, Designer P2f2 R5): 0.331, premise 2 fails."""
    return s6_ctx(values={"frame_upper.top_restraint_plate": 1.62e8})


# ---------------------------------------------------------------- S6-10, S6-11

def s6_10_b1():
    """S6-10 B: nuts rigid (radial float 0): the nuts cover ring x, y beside the carriages, no release named."""
    def mut(sp):
        sp["s6_checks"]["S6-10"]["constraints"]["ring"][0]["dof"] = ["z", "rx", "ry", "x", "y"]
    return s6_ctx(spec_mut=mut)


def s6_10_b2():
    """S6-10 B: rails rigid at all three carriages (flexure removed): ring rx, ry shared with the nuts, unnamed."""
    def mut(sp):
        sp["s6_checks"]["S6-10"]["constraints"]["ring"][1]["dof"] = ["x", "y", "rz", "rx", "ry"]
    return s6_ctx(spec_mut=mut)


def s6_11_b1():
    """S6-11 B: NEMA 17 and NEMA 23 swapped on the theta 90 plate."""
    def m(fig, ax, *a):
        a23, a17 = sc.tagged(ax[MAIN])["motor23_c"], sc.tagged(ax[MAIN])["motor17_c"]
        z23 = sum(sc.extent_z(sc.pieces(ax[MAIN], "motor23_c"))) / 2
        z17 = sum(sc.extent_z(sc.pieces(ax[MAIN], "motor17_c"))) / 2
        _shift_art(a23, dz=z17 - z23)
        _shift_art(a17, dz=z23 - z17)
    return s6_ctx(mutate=m)


def s6_11_b2():
    """S6-11 B: iris pinion c below the iris bevel (as S6-5 B2)."""
    return s6_5_b2()


# ---------------------------------------------------------------- groove piece type (harness)

def groove_z():
    """GROOVE-Z: the race ball circle (r 6.35) tangent to both V flanks of v_insert and to the arc crown of arc_insert,
    from sketch_common.groove_section_polys at capture_end (least distance 6.350 each)."""
    c = s6_live()
    import checks_s6
    out = [checks_s6.ball_seat_issue(c, "race", s) for s in ("v_insert", "arc_insert")]
    bad = [o for o in out if o]
    return {"id": "GROOVE", "result": "pass" if not bad else "fail", "reason": "; ".join(bad) or "ball tangent to the V flanks and the arc crown",
            "measured": None, "threshold": None, "n_issues": len(bad)}


def groove_b():
    """GROOVE-B: the inserts drawn as plain rectangles (groove piece types removed): the ball penetrates both seats."""
    c = s6_5_b6()
    import checks_s6
    out = [checks_s6.ball_seat_issue(c, "race", s) for s in ("v_insert", "arc_insert")]
    bad = [o for o in out if o]
    return {"id": "GROOVE", "result": "pass" if not bad else "fail", "reason": "; ".join(bad) or "ball tangent",
            "measured": None, "threshold": None, "n_issues": len(bad)}


def s6_full_draw():
    """Smoke (SW-8 for S6): every S6 row drawn faithfully; K1 to K9 and S6-1 to S6-11 run; none errors, none fails closed
    on an absent part."""
    import checks_s6
    return s6_live(), checks_s6.run


# ---------------------------------------------------------------- 1.5 (c) fix pass (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes.md)

def _full_issues(fn, ctx):
    """Every issue of check fn on ctx (sketch_common._summ unshortened for the call)."""
    old = sc._summ
    sc._summ = lambda issues, n=6: " ;; ".join(map(str, issues))
    try:
        r = fn(ctx)
    finally:
        sc._summ = old
    return [] if r["result"] == "pass" else [t for t in str(r["reason"]).split(" ;; ") if t]


def _hres(cid, issues, ok_text):
    return {"id": cid, "result": "pass" if not issues else "fail", "reason": sc._summ(issues) if issues else ok_text,
            "measured": len(issues), "threshold": 0, "n_issues": len(issues)}


def fx_s6_6_b3():
    """S6-6 B (Designer 1.5 (c) FIX 1): the stop-sleeve top plate pieces removed from the spec (the sleeve hangs from
    nothing drawn: stop_sleeve_c|guide_c 1.50 apart in u, the pre-fix spec)."""
    def mut(sp):
        r = next(r for r in sp["features"] if r["id"] == "stop_sleeve_c")
        r["section_u"] = [pc for pc in r["section_u"] if "stop_plate" not in str(pc)]
    return s6_ctx(spec_mut=mut)


def fx_s6_6_b4():
    """S6-6 B (Systems Engineer 1.5 (c) FIX 4; evaluator branch g, record pair absent): the S3 record without the K7 pair
    anchor_bearing_c|screw_c (the screw shoulder on the upper inner race)."""
    def mut(name, rec):
        if name.startswith("s3_"):
            k7 = next(c for c in rec["checks"] if c["id"] == "K7")
            f = k7.get("test_fields") or ["pose", "pair", "class", "state"]
            i = f.index("pair")
            k7["tests"] = [t for t in k7["tests"] if t[i] not in ("anchor_bearing_c|screw_c", "screw_c|anchor_bearing_c")]
    return s6_ctx(records=mut)


def fx_s6_9_b5():
    """S6-9 B (Designer 1.5 (c) FIX 2, Systems Engineer FIX 2): NEMA 17 shaft not drawn."""
    return s6_ctx(skip=("motor17_shaft_c",))


def fx_s6_3_b3():
    """S6-3 B (Systems Engineer 1.5 (c) FIX 3): NEMA 23 shaft not drawn (the torque chain reads it since the fix pass)."""
    return s6_ctx(skip=("motor_shaft_c",))


def fx_s6_3_b6():
    """S6-3 B (Systems Engineer 1.5 (c) FIX 5): the S4 record without the K7 pairs core_100|carrier and carrier|collet
    (face_record links gated by the S4 record)."""
    def mut(name, rec):
        if name.startswith("s4_"):
            k7 = next(c for c in rec["checks"] if c["id"] == "K7")
            f = k7.get("test_fields") or ["pose", "pair", "class", "state"]
            i = f.index("pair")
            drop = {"core_100|carrier", "carrier|core_100", "carrier|collet", "collet|carrier"}
            k7["tests"] = [t for t in k7["tests"] if t[i] not in drop]
    return s6_ctx(records=mut)


def fx_s6_5_b8():
    """S6-5 B (Topologist 1.5 (c) TP1.5c-6, plant P5): the stall-down iris stub face z sign flipped (stub resting on the
    bore bottom: - pinion.stub_shaft_d / 2), upper unchanged. 1.5 (h) r2 re-plant: the link is iris_stub_c|iris_bush_in_c
    since TP1.5e-1."""
    def mut(sp):
        lk = _link(sp, "stall_down", "iris_stub_c", "iris_bush_in_c")
        lk["face"]["z"] = lk["face"]["z"].replace("+ pinion.stub_shaft_d / 2", "- pinion.stub_shaft_d / 2")
    return s6_ctx(spec_mut=mut)


def fx_s6_4_b5():
    """S6-4 B (Topologist 1.5 (c) TP1.5c-6, plant P6): the weight drill stub face z sign flipped (+ pinion.stub_shaft_d
    / 2: the stub top on the bore top), upper drill_stub_c unchanged."""
    def mut(sp):
        lk = _link(sp, "weight", "drill_stub_c", "drill_bush_in_c")
        lk["face"]["z"] = lk["face"]["z"].replace("- pinion.stub_shaft_d / 2", "+ pinion.stub_shaft_d / 2")
    return s6_ctx(spec_mut=mut)


def fx_s6_2_z2():
    """S6-2 Z2 (Topologist 1.5 (c) TP1.5c-2, plant P1): the iris tooth trapezoid drawn after the ledge and rim (geometry
    unchanged, artist order changed): the tooth piece is found by its toe corner."""
    def m(fig, ax, *a):
        arts = list(sc.tagged(ax[MAIN])["iris_bevel"])
        traps = [x for x in arts if len(sc.artist_polys(x)[0]) == 4 and not sc._is_rect(sc.artist_polys(x)[0])]
        for x in traps:
            xy = x.get_xy()
            x.remove()
            sc.draw("iris_bevel", Polygon(xy, closed=True, fill=False), ax[MAIN])
    return s6_ctx(mutate=m)


def _ball_plant(fn):
    """mutate: move the +u race ball by fn(ax, (cx, cz), r) -> (cx, cz) on the drawing copy."""
    def m(fig, ax, *a):
        for b in sc.tagged(ax[MAIN])["race:balls"]:
            if b.center[0] > 0:
                b.center = fn(ax[MAIN], b.center, b.radius)
    return m


def _seat(ctx, rows):
    import checks_s6
    out = [checks_s6.ball_seat_issue(ctx, "race", s) for s in rows]
    return [o for o in out if o]


def _zx(ax, fid, i):
    return sc.extent_z([P for P in sc.pieces(ax, fid) if sum(v[0] for v in P) > 0])[i]


def groove_b4():
    """GROOVE-B4 (TP1.5c-3, plant P2): the ball drawn under v_insert, tangent to its underside: contact above the centre
    on a V seat (seat side -), no flank contact."""
    c = s6_ctx(mutate=_ball_plant(lambda ax, o, r: (o[0], _zx(ax, "v_insert", 0) - r)))
    return _hres("GROOVE", _seat(c, ("v_insert",)), "ball seated")


def groove_b5():
    """GROOVE-B5 (TP1.5c-3, plant P3): the ball drawn on the arc_insert top face: contact below the centre on an arc seat
    open underside (seat side +)."""
    c = s6_ctx(mutate=_ball_plant(lambda ax, o, r: (o[0], _zx(ax, "arc_insert", 1) + r)))
    return _hres("GROOVE", _seat(c, ("arc_insert",)), "ball seated")


def groove_b6():
    """GROOVE-B6 (TP1.5c-3, plant P4): the ball slid 1.0 up the outer V flank (45 deg): one flank contact."""
    import math as _m
    c = s6_ctx(mutate=_ball_plant(lambda ax, o, r: (o[0] + 1.0 / _m.sqrt(2), o[1] + 1.0 / _m.sqrt(2))))
    return _hres("GROOVE", _seat(c, ("v_insert",)), "ball seated")


def _groove_premise(mut):
    from sketch_loader import Params, load_spec
    P = Params()
    sp = load_spec(S6_SPEC)
    mut(sp)
    stack = check_stack.evaluate_spec(P, sp)
    names = stack["poses"]["capture_end"]["vars_z_A"]
    out = []
    for r in sp["features"]:
        if any(r.get(k) for k in sc.GROOVE_TYPES):
            try:
                sc.groove_section_polys(P, names, r)
                sc.groove_seat_side(r)
            except ValueError as e:
                out.append(str(e))
    return _hres("GROOVE", out, "groove piece premises hold (section_arc.open underside; V end points on the top face)")


def groove_z3():
    """GROOVE-Z3 (TP1.5c-4): the live spec: section_arc.open is underside, the V end points lie on the top face."""
    return _groove_premise(lambda sp: None)


def groove_b7():
    """GROOVE-B7 (TP1.5c-4): arc_insert section_arc.open set to top (no drawer: the arc would still be cut from the
    underside)."""
    return _groove_premise(lambda sp: next(r for r in sp["features"] if r["id"] == "arc_insert")["section_arc"].__setitem__("open", "top"))


def groove_b8():
    """GROOVE-B8 (TP1.5c-4): the last V end point 1.0 under the top face."""
    def mut(sp):
        pts = next(r for r in sp["features"] if r["id"] == "v_insert")["section_poly"]["points"]
        pts[-1] = [pts[-1][0], f"({pts[-1][1]}) - 1.0"]
    return _groove_premise(mut)


def _k_section(cid, ctx, aid=MAIN, pick=None):
    sub = sc.axes_context(ctx, aid)
    fn = {"K5": sc.k5, "K7": sc.k7, "K8": sc.k8}[cid]
    iss = _full_issues(fn, sub)
    if pick:
        iss = [t for t in iss if pick(t)]
    return iss


def groove_z2():
    """GROOVE-Z2 (Software Engineer FIX 2): on the faithful S6 drawing the groove pieces are admitted by K5 (no K5 issue
    in Axes section) and measured by K7 (no 'non-convex' refusal on a v_insert or arc_insert pair against a convex row)."""
    c = s6_live()
    k5 = _k_section("K5", c)
    k7 = _k_section("K7", c, pick=lambda t: "non-convex piece in" in t)
    return _hres("GROOVE", k5 + k7, "K5 admits the groove pieces; K7 measures them")


def groove_b2():
    """GROOVE-B2 (Software Engineer FIX 2, K5): v_insert drawn as its plain rectangle on the +u side (the V not cut)."""
    def m(fig, ax, P, spec, stack, pid):
        for a in list(sc.tagged(ax[MAIN])["v_insert"]):
            xy = a.get_xy()
            if sum(x for x, _ in xy) > 0:
                xs, zs = [x for x, _ in xy], [z for _, z in xy]
                a.set_xy([(min(xs), min(zs)), (max(xs), min(zs)), (max(xs), max(zs)), (min(xs), max(zs))])
                a._sc_groove_plant = True
    c = s6_ctx(mutate=m)
    return _hres("GROOVE", _k_section("K5", c), "K5 clean")


def face_z():
    """FACE-Z (Topologist 1.5 (c) TP1.5c-1): K8 face_rises and taper on the faithful S6 bevels (Axes section): no issue
    (the iris bevel teeth up read on the tooth-rim piece, its ledge and rim rectangles out of the taper test)."""
    c = s6_live()
    return _hres("FACE", _k_section("K8", c, pick=lambda t: "face_rises" in t or "taper" in t), "K8 face_rises and taper hold on both bevels")


def face_b():
    """FACE-B (TP1.5c-1): the iris tooth rim mirrored teeth down (S6-2-B2 plant): K8 face_rises inward and taper narrows
    up fire on the tooth-rim piece."""
    c = s6_2_b2()
    return _hres("FACE", _k_section("K8", c, pick=lambda t: "face_rises" in t or "taper" in t), "clean")


def k5adm_b1():
    """K5ADM-B1 (TP1.5c-9 a): the drawn drill_bevel pitch lines with their toward-axis end raised 5 (slope off the spec
    angle; heel end unchanged)."""
    def m(fig, ax, *a):
        for ln in sc.tagged(ax[MAIN])["drill_bevel:pitch"]:
            xs, ys = list(ln.get_xdata()), list(ln.get_ydata())
            i = 0 if abs(xs[0]) < abs(xs[1]) else 1
            ys[i] += 5.0
            ln.set_ydata(ys)
    c = s6_ctx(mutate=m)
    return _hres("K5ADM", _k_section("K5", c, pick=lambda t: "pitch on" in t), "clean")


def k5adm_b2():
    """K5ADM-B2 (TP1.5c-9 b): the cross pin drawn 20 off the rod axis: K5 pin outside the rod."""
    c = s6_ctx(mutate=lambda fig, ax, *a: _shift_art(sc.tagged(ax[MAIN])["iris_flange:pin"], du=20.0))
    return _hres("K5ADM", _k_section("K5", c), "clean")


def k5adm_b3():
    """K5ADM-B3 (TP1.5c-9 d): the iris bevel ledge rectangles drawn 1.0 wider outward than the section field."""
    def m(fig, ax, P, spec, stack, pid):
        for a in sc.tagged(ax[MAIN])["iris_bevel"]:
            xy = a.get_xy()
            pts = sc.artist_polys(a)[0]
            if len(pts) == 4 and sc._is_rect(pts) and min(abs(x) for x, _ in xy) < 120:
                a.set_xy([(x + (1.0 if x > 0 else -1.0) if abs(x) > 130 else x, z) for x, z in xy])
    c = s6_ctx(mutate=m)
    return _hres("K5ADM", _k_section("K5", c), "clean")


def k5adm_b4():
    """K5ADM-B4 (TP1.5c-9 e): pinion_c outline with its back face moved 1.0 outboard."""
    def m(fig, ax, *a):
        for x in sc.tagged(ax[MAIN])["pinion_c"]:
            xy = x.get_xy()
            mx = max(abs(u) for u, _ in xy)
            x.set_xy([((u + (1.0 if u > 0 else -1.0)) if abs(abs(u) - mx) < 1e-6 else u, z) for u, z in xy])
    c = s6_ctx(mutate=m)
    return _hres("K5ADM", _k_section("K5", c), "clean")


def k5adm_z():
    """K5ADM-Z (TP1.5c-9 a to e): K5 in Axes section on the faithful S6 drawing: pitch lines, cross pin, groove pieces,
    gear section rectangles and pinion outlines admitted."""
    return _hres("K5ADM", _k_section("K5", s6_live()), "K5 section clean")


# S6-FULL expected per-check verdicts (Software Engineer FIX 2): every K check on the faithful drawing as it stands at the
# 1.5 (c) fix pass, each red one classified. A verdict or cause that moves is a mismatch of S6-VERD.
S6_VERDICTS = {
    "K1": "pass", "K2": "pass", "K3": "pass",
    "K4": "fail",   # fixture shortcut: the fixture draws no labels or figure note (S6 r1 draws them); spec content: figure_note lacks 7 not_drawn heads
    "K5": "pass",   # 1.5 (c) P5f2: stand-in centrelines admitted by Designer R1 (stand_in, callout_hanger; pending the Topologist's co-sign)
    "K6": "pass",   # 1.5 (d) P6: iris_flange z_rule from the hub bottom (spec); was fail (hub drawn 8.00 below the disc-only z_rule)
    "K7": "pass",   # 2.R R4 (Topologist R3 FIX 2): the inset ring drawn as the script draws it (annulus to r_base); the 51 recorded inset ring pairs (ring disk at r 262) are gone; s6_ring_gear r6 K7 pass
    "K8": "fail",   # fixture shortcut: renderer conventions (hatch, zorder); harness item: section convention 4 converse on the multi-Axes figure
    "K9": "pass",
    "S6-1": "pass", "S6-2": "pass", "S6-3": "pass", "S6-4": "pass", "S6-5": "pass", "S6-6": "pass",
    "S6-7": "pass",   # 1.5 (c) P5f2: F2 closed by roller_stud_c (Designer V1)
    "S6-8": "pass", "S6-9": "pass", "S6-10": "pass", "S6-11": "pass",
}


S6_VERD_ISSUES = HERE / "s6_verd_issues.json"   # 1.5 (c) P5f2 (Software Engineer FIX 2 (c)): issue identity per expected-fail K check
S6_VERD_IDENTITY = ("K4", "K5", "K6", "K7", "K8")


def verd_issue_list(reason):
    """The issues of an unshortened check reason (_full_issues form): per-Axes segments split on " | [" and issues on
    " ;; ", each kept with its "[axes] " head, so one issue reads the same wherever it sits in the reason."""
    import re
    out, ax = [], ""
    for seg in re.split(r" \| (?=\[)", str(reason)):
        m = re.match(r"\[([^\]]+)\] ", seg)
        if m:
            ax, seg = m.group(1), seg[m.end():]
        out += [f"[{ax}] {t}" if ax else t for t in seg.split(" ;; ") if t]
    return out


def s6_verd_issue_sets(c):
    """{check: [issue, ...]} for the S6_VERD_IDENTITY checks on ctx c (unshortened reasons; pass reads as [])."""
    out = {}
    for k in S6_VERD_IDENTITY:
        old = sc._summ
        sc._summ = lambda issues, n=6: " ;; ".join(map(str, issues))
        try:
            r = sc.CHECKS[k](c)
        finally:
            sc._summ = old
        ok_axes = set() if VERDF_B else {a for a, v in (r.get("by_axes") or {}).items() if v.get("result") == "pass"}   # 1.5 (d) P6b (P6i-swe 3.3): a passing Axes' summary is no issue
        out[k] = [] if r["result"] == "pass" else [t for t in verd_issue_list(r["reason"])
                                                  if not (t.startswith("[") and t[1:t.find("]")] in ok_axes)]
    return out


VERDF_B = False   # VERDF-B: True deletes the passing-Axes filter


def write_s6_verd_issues(path=None):
    """Writes the S6-VERD issue record from the faithful S6 drawing (run by the Engineer when a recorded K content change
    is signed; never by a control). LF, sorted, one issue per line."""
    rec = {k: sorted(v) for k, v in s6_verd_issue_sets(s6_live()).items()}
    Path(path or S6_VERD_ISSUES).write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return rec


def s6_verdicts(c=None):
    """S6-VERD (Software Engineer FIX 2): K1 to K9 and S6-1 to S6-11 on the faithful S6 drawing against S6_VERDICTS;
    every difference is an issue (a K change on the faithful drawing is a mismatch, not hidden by the smoke test).
    1.5 (c) P5f2 (Software Engineer FIX 2 (c)): for K4 to K8 the issue identity is recorded too (S6_VERD_ISSUES, one
    issue text per line, a multiset): a new issue, or a recorded issue gone, inside a check whose verdict stays "fail" is
    an issue of S6-VERD ("K7: new issue ..."; "K7: issue gone ...")."""
    import collections
    import check_sketch as cs
    import checks_s6
    c = c or s6_live()
    got = {k: cs.safe(sc.CHECKS[k], k, c)["result"] for k in ("K1", "K2", "K3", "K9")}
    sets = s6_verd_issue_sets(c)
    got.update({k: ("fail" if v else "pass") for k, v in sets.items()})
    got.update({r["id"]: r["result"] for r in checks_s6.run(c)})
    bad = [f"{k}: {got.get(k)} against {v}" for k, v in S6_VERDICTS.items() if got.get(k) != v]
    rec = json.loads(S6_VERD_ISSUES.read_text(encoding="utf-8"))
    for k in S6_VERD_IDENTITY:
        now, was = collections.Counter(sets[k]), collections.Counter(rec.get(k) or [])
        bad += [f"{k}: new issue {t}" for t in sorted((now - was).elements())]
        bad += [f"{k}: issue gone {t}" for t in sorted((was - now).elements())]
    return _hres("S6-VERD", bad, "per-check verdicts as recorded: " + ", ".join(f"{k} {v}" for k, v in got.items())
                 + "; K4 to K8 issues as recorded (" + ", ".join(f"{k} {len(sets[k])}" for k in S6_VERD_IDENTITY) + ")")


def s6_verdicts_b():
    """S6-VERD-B: the iris tooth rim mirrored teeth down (S6-2-B2 plant): the S6-2 verdict moves."""
    return s6_verdicts(s6_2_b2())
