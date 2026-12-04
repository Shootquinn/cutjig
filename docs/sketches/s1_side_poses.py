"""S1 side poses (contributor gameplan (sean) detail 1.1): side XZ of the whole jig at load, start, capture_end and park.

One figure per pose through sketch_common.setup_figure; every artist through sc.draw with gid = spec row id.
Every z comes from check_stack (z_S, shop floor); every x from check_stack `place` or from params named below.
Shapes follow each row's `shape` field (Designer 1.1 (a) section 2) as far as the K checks admit: an artist tagged
with a round-kind row must be its declared projection, so section detail is drawn as extra rectangles of that row.

  python s1_side_poses.py [--rev k]   writes s1_pose_<pose>_r<k>.png to wip/ (sketch_loader output rule; default rev 1)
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
from matplotlib.patches import Polygon  # noqa: E402

GREY = "0.8"
DARK = "0.45"
BRASS = "goldenrod"
HATCH_GEAR, HATCH_PINION = "////", "\\\\\\\\"     # F1 (c): gear and pinions hatched in opposite directions


# ---------------------------------------------------------------- shape helpers (x from params, z from check_stack)

def _sides(ax, fid, r0, r1, z0, z1, **kw):
    """Annulus in section: one rectangle per side, mirrored about x = 0."""
    for s in (-1, 1):
        sc.draw_rect(ax, fid, s * r0, s * r1, z0, z1, **kw)


def _cone_sides(ax, fid, r_in, r_out, z0, z1, alpha_deg):
    """Collet cone in section: per side a four-vertex piece, bore edge vertical at r_in, outer face narrowing upward
    by (z1 - z0) tan(alpha) (TP-2: narrows up)."""
    t = (z1 - z0) * math.tan(math.radians(alpha_deg))
    for s in (-1, 1):
        pts = [(s * r_in, z0), (s * r_out, z0), (s * (r_out - t), z1), (s * r_in, z1)]
        sc.draw(fid, Polygon(pts, closed=True, fill=False), ax)


def _pinion(ax, fid, x0, x1, z0, z1, toe_over_heel, **kw):
    """Bevel pinion projected at its azimuth: full outer diameter at the outer (heel and hub) end, toe height scaled by
    r_toe / r_heel at the inner end (cone apex on the drill axis), centred on the pinion axis (TP-2: narrows inward)."""
    inner, outer = (x0, x1) if abs(x0) < abs(x1) else (x1, x0)
    zc, h = (z0 + z1) / 2, (z1 - z0) * toe_over_heel
    pts = [(inner, zc - h / 2), (outer, z0), (outer, z1), (inner, zc + h / 2)]
    sc.draw(fid, Polygon(pts, closed=True, fill=False, **kw), ax)


def _hidden_by_nearer(feats, fid):
    """True when a placed part wholly nearer the viewer (side view seen from -Y: depth band below this row's band)
    overlaps this row in z and covers at least half its projected x length. Designer M1 r2 F2: such an arm is drawn
    dashed (guide arm behind the NEMA 23 at load and park); a 20 mm guide rod in front of an arm leaves it solid."""
    me = feats[fid]
    mx0, mx1 = me["place"]["x"]
    for oid, o in feats.items():
        if oid == fid or "place" not in o or "z_min" not in o or "depth" not in o:
            continue
        x_ov = min(mx1, o["place"]["x"][1]) - max(mx0, o["place"]["x"][0])
        z_ov = min(me["z_max"], o["z_max"]) > max(me["z_min"], o["z_min"])
        if z_ov and x_ov >= (mx1 - mx0) * 0.5 and o["depth"][1] < me["depth"][0]:
            return True
    return False


# ---------------------------------------------------------------- one pose

def _strut_outline(P, names, row, z0, z1, xr):
    """2.R redraw (Design Note 46 D9 B): projected outline of a tube strut in the xz view. A cylinder of radius
    hanger.strut_od / 2 projects to the band of that half-width about its projected axis (top node to bottom node, the
    row's ends); the band is cut to the row's projected extent, the plan_poly x band xr by the z band (node planes)."""
    e = row["ends"]
    xt = float(check_stack.eval_expr(str(e["top"][0]), P, names))
    xb = float(check_stack.eval_expr(str(e["bottom"][0]), P, names))
    dx, dz = xb - xt, z0 - z1
    hw = P.get("hanger.strut_od") / 2 * math.hypot(dx, dz) / abs(dz)   # half-width of the band along a horizontal line
    band = [(xt - hw, z1), (xt + hw, z1), (xb + hw, z0), (xb - hw, z0)]
    return sc.clip(band, [(xr[0], z0), (xr[1], z0), (xr[1], z1), (xr[0], z1)])


def draw_pose(P, spec, stack, pose):
    pid = pose["id"]
    pr = stack["poses"][pid]
    feats = pr["features"]
    g = P.get
    title = f"S1 pose {pid}, tip {pr['tip_z_S']:.2f} z_S ({pose.get('purpose', '')})"
    fig, ax = sc.setup_figure(spec["view"], title=title, layout=spec["sketch"])   # 1.5 (d) P6c: per-sketch figsize
    half_fp = g("icd.footprint_x") / 2
    rows = {r["id"]: r for r in spec["features"]}

    def z(fid):
        return feats[fid]["z_min"], feats[fid]["z_max"]

    def px(fid):
        return feats[fid]["place"]["x"]

    def on(fid):
        return fid in feats and "z_min" in feats[fid] and sc.applies(rows[fid], pid)

    # floor and soft target: lines across the footprint
    z0, _ = z("floor")
    sc.draw_hline(ax, "floor", -half_fp, half_fp, z0, linewidth=2)
    # margin notes, untagged Text (Designer M1 r2 F4: every label in the right margin, the drawing left clear)
    notes = [((half_fp, z0), f"shop floor z_S {z0:g}"),
             # TP1.1-7: parts at x = 0 behind or in front of the drill axis are not drawn in the side view
             (None, f"not drawn (project onto x = 0): third screw set, theta {g('jackscrew.angle')[-1]:g};\n"
                    f"third pinion and NEMA 23, theta {g('pinion.angle')[0]:g}; see S2 plan")]
    z0, _ = z("height_target")
    sc.draw_hline(ax, "height_target", -half_fp, half_fp, z0, linestyle="--", color=DARK)

    # base frame: side rail band over footprint_x, end members as profile sections at x = +/- frame.end_x
    z0, z1 = z("base_frame")
    sc.draw_rect(ax, "base_frame", -half_fp, half_fp, z0, z1)
    for s in (-1, 1):
        xc = s * g("frame.end_x")
        sc.draw_rect(ax, "base_frame", xc - g("profile.width") / 2, xc + g("profile.width") / 2, z0, z0 + g("profile.height"), hatch="xx")

    # base plate in section
    z0, z1 = z("base_plate")
    sc.draw_rect(ax, "base_plate", -half_fp, half_fp, z0, z1, hatch="//")

    # 1.4 P6 (S4-b, Sean STOP S4-A, Design Notes 34): the base stack in true section, piece by piece from each row's
    # section_true (sketch_common.section_true_polys, mirrored about x = 0, every piece named; X1 equal to S3 and S4).
    # Hatch by the S1 patterns (no material convention in S1): receiver || (Designer P2r 1.4 item 5), collar and base
    # plate //, core seat dark fill; collet, holder, wing nut and washer outlined.
    st_kw = {"receiver": {"hatch": "||"}, "collar": {"hatch": "//"}, "core_seat": {"fill": True, "facecolor": DARK}}
    for fid in ("receiver", "collet", "core_seat", "holder", "wingnut", "washer", "collar"):
        for name, _side, pts in sc.section_true_polys(P, pr["vars_z_A"], rows[fid]):
            sc.draw_piece(ax, fid, name, pts, **st_kw.get(fid, {}))
    # 1.4 (h) r2 (M1 S4 r1 F3 class, carried to S1): each cut body one outlined region (sketch_common.draw_cut_outlines)
    sc.draw_cut_outlines(spec, ax)
    # 1.4 (h) r2 (Design Notes 35 R2, M1 S1 r9 F1): the wing-nut wings in the xz plane, sub-artist wingnut:wing, one solid
    # unfilled outline per wing at u = r cos theta (theta k 360 / wingnut.wing_count), wing z band from the spec
    sc.draw_in_plane_wings(ax, P, pr["vars_z_A"], rows["wingnut"])
    # TP1.4-2 (Topologist P0T): the wing-nut sweep envelope is the reference row wingnut_sweep, two dashed lines at -+ r
    z0, z1 = z("wingnut_sweep")
    r_sw = g("wingnut.sweep_clear_radius")
    for s in (-1, 1):
        sc.draw("wingnut_sweep", Line2D([s * r_sw] * 2, [z0, z1], color="k", linestyle="--", linewidth=1), ax)

    # capture core: solid outline, absent at park
    if on("core_750"):
        z0, z1 = z("core_750")
        r_core = g("core.diameter_nominal") / 2
        sc.draw_rect(ax, "core_750", -r_core, r_core, z0, z1, linewidth=2)

    # drill: head (cutter teeth strip, iris throat dashed), outer barrel (bore dashed); 1.5 (d): the top-end block retired
    # (Quinn 12.1 (A)); back cap, flange and the two bevels in true section below
    z0, z1 = z("drill_head")
    x0, x1 = px("drill_head")
    sc.draw_rect(ax, "drill_head", x0, x1, z0, z1, linewidth=2)
    teeth = (g("drill.head_od") - g("drill.tube_od")) / 2
    sc.draw_rect(ax, "drill_head", x0, x1, z0, z0 + teeth, hatch="||")
    sc.draw_rect(ax, "drill_head", -g("drill.tube_id") / 2, g("drill.tube_id") / 2, z0, z1, linestyle="--")
    z0, z1 = z("drill_tube")
    x0, x1 = px("drill_tube")
    sc.draw_rect(ax, "drill_tube", x0, x1, z0, z1)
    sc.draw_rect(ax, "drill_tube", -g("drill.tube_id") / 2, g("drill.tube_id") / 2, z0, z1, linestyle="--")
    z0, _ = z("bore_ceiling")
    sc.draw_hline(ax, "bore_ceiling", -g("drill.tube_id") / 2, g("drill.tube_id") / 2, z0, linestyle="--", color=DARK)
    z0, z1 = z("keepout")
    for s in (-1, 1):
        sc.draw(ax=ax, feature_id="keepout", artist=sc.Line2D([s * g("icd.keepout_radius")] * 2, [z0, z1], linestyle="--", linewidth=0.5))
    done = {"drill_head", "drill_tube", "bore_ceiling", "keepout"}

    # 1.5 (d): drill-axis rows of the 12.1 top end in true section (sketch_common.top_end_half_pieces), mirrored about x = 0
    for fid in ("back_cap", "drill_flange", "drill_bevel", "iris_bevel"):
        kw = {"hatch": HATCH_GEAR} if fid in ("drill_bevel", "iris_bevel") else {}
        for pc in sc.top_end_half_pieces(P, pr["vars_z_A"], rows[fid]):
            for s in (-1, 1):
                sc.draw(fid, Polygon([(s * r, zz) for r, zz in pc], closed=True, fill=False, **kw), ax)
        done.add(fid)

    # ring plate in section either side of the clearance bore (to r_base); lobes, ears, housings, boxes as placed parts
    z0, z1 = z("ring")
    _sides(ax, "ring", g("ring.clearance_bore") / 2, g("ring.r_base"), z0, z1, hatch="//")
    done.add("ring")
    for fid in ("stabilizer_ring", "top_tie_plate"):
        for r0, r1, lo, hi in sc.section_pieces(P, pr["vars_z_A"], rows[fid], z(fid)):
            _sides(ax, fid, r0, r1, lo, hi)
        done.add(fid)

    # bevel pinions (drill and iris sets) toe inward; NEMA 23 and NEMA 17 bodies outboard
    for fid in ("pinion_a", "pinion_b", "iris_pinion_a", "iris_pinion_b"):
        z0, z1 = z(fid)
        x0, x1 = px(fid)
        _pinion(ax, fid, x0, x1, z0, z1, g("pinion.r_toe") / g("pinion.r_heel"), hatch=HATCH_PINION)
        done.add(fid)
    for fid in ("motor23_a", "motor23_b", "motor17_a", "motor17_b", "liftmotor_a", "liftmotor_b"):
        z0, z1 = z(fid)
        x0, x1 = px(fid)
        sc.draw_rect(ax, fid, x0, x1, z0, z1, fill=True, facecolor=GREY, edgecolor="k")
        done.add(fid)
    # F1 (a): NEMA 23 output shaft, radial, from motor_r_in - shaft_length to the flange face, on the pinion axis
    for fid in ("motor_shaft_a", "motor_shaft_b"):
        z0, z1 = z(fid)
        x0, x1 = px(fid)
        sc.draw_rect(ax, fid, x0, x1, z0, z1, fill=True, facecolor=DARK, edgecolor="k")
        done.add(fid)
    # F1 (b): pinion centreline, dash-dot, toe tip to the motor outer end
    for fid in ("pinion_axis_a", "pinion_axis_b"):
        z0, _ = z(fid)
        x0, x1 = px(fid)
        sc.draw(ax=ax, feature_id=fid, artist=sc.Line2D([x0, x1], [z0, z0], linestyle="-.", color="k"))
        done.add(fid)

    # jack screws (lead hatch), nuts, anchors (thrust-bearing line), top guides, frame members
    for s in ("a", "b"):
        z0, z1 = z(f"screw_{s}")
        x0, x1 = px(f"screw_{s}")
        sc.draw_rect(ax, f"screw_{s}", x0, x1, z0, z1, hatch="--")
        z0, z1 = z(f"nut_{s}")
        x0, x1 = px(f"nut_{s}")
        sc.draw_rect(ax, f"nut_{s}", x0, x1, z0, z1, fill=True, facecolor=BRASS, edgecolor="k")
        z0, z1 = z(f"anchor_{s}")
        x0, x1 = px(f"anchor_{s}")
        sc.draw_rect(ax, f"anchor_{s}", x0, x1, z0, z1, hatch="xx")
        # r8 (K5 mark admission, Topologist P0T section 4): bearing line anchor_<s>:line at the spec mark z across the block
        zm = check_stack.to_shop_floor(check_stack.eval_expr(rows[f"anchor_{s}"]["mark"]["z"], P, pr["vars_z_A"]), P)
        sc.draw(f"anchor_{s}:{sc.MARK_SUB}", Line2D([x0, x1], [zm, zm], color="k", linewidth=2, solid_capstyle="butt"), ax)
        z0, z1 = z(f"guide_{s}")
        x0, x1 = px(f"guide_{s}")
        sc.draw_rect(ax, f"guide_{s}", x0, x1, z0, z1, hatch="..")
        # F2: bracket arms, block face to the frame member face at the block height; dashed where a nearer part covers
        for arm in (f"bracket_guide_{s}",):   # 2.L L1: bracket_anchor_<s> is the load-cell carrier web (plan_poly), drawn by the generic loop below
            z0, z1 = z(arm)
            x0, x1 = px(arm)
            sc.draw_rect(ax, arm, x0, x1, z0, z1, linestyle="--" if _hidden_by_nearer(feats, arm) else "-")
        done |= {f"screw_{s}", f"nut_{s}", f"anchor_{s}", f"guide_{s}", f"bracket_guide_{s}"}

    # descent stop pad (metal hatch) and its post
    z0, z1 = z("descent_stop")
    x0, x1 = px("descent_stop")
    sc.draw_rect(ax, "descent_stop", x0, x1, z0, z1, hatch=HATCH_PINION)   # 1.4 P6 (Designer P2r 1.4 item 5): metal pad, off the ring's / family
    z0, z1 = z("descent_stop_post")
    x0, x1 = px("descent_stop_post")
    sc.draw_rect(ax, "descent_stop_post", x0, x1, z0, z1, fill=True, facecolor=DARK)
    done |= {"descent_stop", "descent_stop_post"}

    # 1.5 (d): every other placed or plan_poly row (housings, lobes, support boxes, rails, carriages, ears, columns, tie
    # posts, stop sleeves, descent arm) as its projected x extent over its z band; plan_poly rows over the plan x extent
    for row in spec["features"]:
        fid = row["id"]
        if fid in done or not on(fid) or row.get("section_true") or row["kind"] == "line" or fid in ("floor", "height_target", "base_frame", "base_plate", "core_750", "wingnut_sweep"):
            continue
        z0, z1 = z(fid)
        f = feats[fid]
        if row["kind"] == "strut" and row.get("ends"):   # 2.R redraw (Design Note 46 D9 B): the designed strut as its projected tube outline
            sc.draw(fid, Polygon(_strut_outline(P, pr["vars_z_A"], row, z0, z1, f["plan_x"]), closed=True, fill=False), ax)
            continue
        x0, x1 = f["place"]["x"] if f.get("place") else f["plan_x"]
        sc.draw_rect(ax, fid, x0, x1, z0, z1)

    # V9 (F2, F5): the axial loop, named along the drawn members (margin note under the axes)
    notes.append((None, f"axial loop: ring nut - Tr{g('jackscrew.nominal'):g}x{g('jackscrew.lead'):g} screw - anchor blocks on load-cell carriers, cells (fillers) and\n"
                        "clamped seats; guide blocks on bracket arms -\n"
                        "steel-tube columns - base plate - base frame - floor"))
    # F4: on the park figure, the lift stroke and the park rule (spec park_rule.park)
    if pid == "park":
        glob = stack["global_z_A"]
        low_id = min(stack["poses"], key=lambda k: stack["poses"][k]["tip_z_S"])
        low = stack["poses"][low_id]["tip_z_S"]
        notes.append(((px("drill_head")[1], pr["tip_z_S"]),
                      f"lift stroke {glob['lift_stroke']:.0f} (park {pr['tip_z_S']:.2f} - {low_id} {low:.2f} z_S)"))
        notes.append((None, f"park rule (option R, Design Notes 22):\npark = {spec['park_rule']['park']}\n"
                            f"= {glob['park_tip']:.2f} z_A = {pr['tip_z_S']:.2f} z_S"))

    notes += [(None, t) for t in sc.label_poses_notes(spec, pid) + sc.key_mark_notes(spec, P)]   # P9b (Designer r2 inputs R2, R3)
    # Designer 1.2 (c) FIX R1: the spec figure note (not_drawn parts) on every pose figure, tagged for K4
    if spec.get("figure_note"):
        notes.append((None, spec["figure_note"].replace("; ", ";\n").replace(". ", ".\n"), sc.NOTE_GID))   # 2.L L3 (M1 s2l1 S1 NOTE): one clause per line, as S3 and S6

    sc.side_restack(spec, ax, feats)   # P9r4 (Design Note 41 R2, M1 s15r3 S1 F1): the nearer part on top, the hidden part dashed
    sc.side_hidden_render(spec, ax, feats, P, pr["vars_z_A"])   # 2.R R4 (S1 M1 r15 F1): struts and arm b by depth, hidden runs dashed (SIDEHID)
    sc.finish_axes(ax)
    # 1.5 (d) P6c (P6j-swe 2.2, column alternative signed by the Designer P6j-des 1.9): the section placer (both columns,
    # predicted legs, the judge with the side_xz budget); the park lift-stroke note is a free note (no anchored notes there)
    cx_ = sc.Ctx(P=P, spec=spec, stack=stack, view=spec["view"])
    sc.place_plan_labels(ax, cx_, pid, margin=True, stack_pose=feats, notes=[(None,) + tuple(n[1:]) for n in notes],
                         edge_leaders=True, collinear=True)
    return fig


def build(P, spec, stack):
    """check_sketch.py entry point: {pose id: Figure}."""
    return {pose["id"]: draw_pose(P, spec, stack, pose) for pose in spec["poses"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description="S1 side poses: write one PNG per pose")
    ap.add_argument("--rev", type=int, default=1)
    a = ap.parse_args(argv)
    P = Params()
    spec = load_spec(HERE / "s1_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    out = []
    for pid, fig in build(P, spec, stack).items():
        path = output_path(f"s1_pose_{pid}_r{a.rev}.png")   # wip/ (sketch_loader output rule)
        fig.savefig(path, bbox_inches="tight")   # every text inside the saved image (1.2 (h), Designer M1 S1 r5 F1; K3)
        out.append(path)
    for p in out:
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
