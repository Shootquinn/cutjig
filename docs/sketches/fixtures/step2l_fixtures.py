"""Controls registered at Step 2 block 2.L, L1 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell.md):
the load-cell provision gates of Design Note 48 (items (3), (4), addendum D3 A) as S2-8 (M6 tool access at both cell
ends), S2-9 (cable clear of the lift motor, coupling and anchor) and S2-10 (transmitter box on the base plate).
2.L L3 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell_rev.md): S2-8-B2 (free-end band), S2-9 route
branches (Designer 2.L L2d 2 route points), S2-10-B2 / B3, S2-11 (flexure F1 to F10, Topologist 2.L FIX 3), the K8
load-cell senses (Topologist 2.L FIX 2) and HDEP-B4 (depth clause (iv), Topologist 2.L FIX 1)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)


def _builders():
    import builders
    return builders


def s2_8_leg():
    """S2-8 B: seat leg widened outboard to s 248 to 285 (loadcell.seat_leg_s [248, 285]), drawn faithfully: the leg
    under the shelf covers the fixed-end M6 at s 279 (access column D10 below the shelf underside), every screw."""
    return _builders()._s2_ctx(values={"loadcell.seat_leg_s": [248, 285]})


def s2_9_drop():
    """S2-9 B: cable drop at s 205 (loadcell.cable_s 205), inboard of the cell outer end s 304: the route from the cell
    end runs back over the coupling sleeve and anchor block, every screw."""
    return _builders()._s2_ctx(values={"loadcell.cable_s": 205})


def _route_pt(letter, s, t, z):
    """[x, y, z_A] of local (s, |t| on the cell side, z_A) at screw letter (frame of checks_s2._lc_xy)."""
    import math
    from sketch_loader import Params
    P = Params()
    i = {"b": 0, "a": 1, "c": 2}[letter]
    th = math.radians(P.get("jackscrew.angle")[i])
    sd = P.get("loadcell.side")[i]
    return [round(s * math.cos(th) - sd * t * math.sin(th), 2), round(s * math.sin(th) + sd * t * math.cos(th), 2), z]


def _route(letter):
    from sketch_loader import Params
    return [list(p) for p in Params().get(f"loadcell.cable_route_{letter}")]


def _route_ctx(letter, r):
    """S2 context with loadcell.cable_route_<letter> planted as r, drawn faithfully: the cable row's strips (one per
    non-vertical segment) and z band rebuilt over the planted point indices, as the signed rows are written."""
    k = f"loadcell.cable_route_{letter}"

    def mut(s):
        row = next(x for x in s["features"] if x["id"] == f"loadcell_cable_{letter}")
        row["plan_poly"] = [{"strip": {"from": [f"{k}[{i}][0]", f"{k}[{i}][1]"], "to": [f"{k}[{i + 1}][0]", f"{k}[{i + 1}][1]"],
                                       "half_width": "loadcell.cable_d / 2"}}
                            for i in range(len(r) - 1) if (r[i][0], r[i][1]) != (r[i + 1][0], r[i + 1][1])]
        lo = min(range(len(r)), key=lambda i: r[i][2])
        hi = max(range(len(r)), key=lambda i: r[i][2])
        row["z_rule"] = {"z_min": f"{k}[{lo}][2] - loadcell.cable_d / 2", "z_max": f"{k}[{hi}][2] + loadcell.cable_d / 2"}
    return _builders()._s2_ctx(values={k: r}, spec_mut=mut)


def s2_9_route():
    """S2-9 B2 (2.L L3 re-plant, route branch): cable b exit leg turned inboard: from the drop point (s 324, |t| 47, z_A
    928.5) up to z_A 1040, inboard to the screw line (s 205, t 0), down to z_A 868.5, then on to the column face as
    signed: over the lift motor and through the coupling sleeve square and anchor block b."""
    r = _route("b")
    r[2:3] = [_route_pt("b", 324, 47, 1040), _route_pt("b", 205, 0, 1040), _route_pt("b", 205, 0, 868.5)]
    return _route_ctx("b", r)


def s2_9_edge():
    """S2-9 B3 (footprint branch): cable c exit leg at y -340 (points 1 and 2), cable edge 38.5 past the y -304 plate
    edge, beyond the loadcell.cable_off_footprint allowance."""
    r = _route("c")
    r[1][1] = r[2][1] = -340
    return _route_ctx("c", r)


def s2_9_column():
    """S2-9 B4 (route branch, Loftsman 2.L FIX 2 dry run): cable a laid on the plate top along y -290 at z_A 14.5 from
    x -295 to the box (x 212.5): through foot plate c (z_A 0 to 22 band at y -290; the column c tube stands from z_A 22)."""
    r = _route("a")
    k = next(i for i, p in enumerate(r) if p[1] < -250)
    r[k:] = [[-295, -290, 14.5], [212.5, -290, 14.5]]
    return _route_ctx("a", r)


def s2_9_head():
    """S2-9 B5 (head branch): cable c route head moved 20 inboard (point 0 at y -284, s 284): not on the cell fixed end."""
    r = _route("c")
    r[0][1] = -284
    return _route_ctx("c", r)


def s2_9_first():
    """S2-9 B6 (first-drop branch): loadcell.cable_s 340, outboard of every route's first vertical leg (s 324)."""
    return _builders()._s2_ctx(values={"loadcell.cable_s": 340})


def s2_8_free():
    """S2-8 B2 (Software Engineer 2.L FIX 1 (b)): carrier web to |t| 23 to 45 (loadcell.web_t [23, 45]): the web over the
    free-end M6 columns (|t| 39.5 to 54.5 readings), every screw."""
    return _builders()._s2_ctx(values={"loadcell.web_t": [23, 45]})


def s2_10_slot():
    """S2-10 B: box moved to x 70 to 150 (loadcell.box_xy [70, 150, -300, -270]), drawn faithfully: over the plate slot
    at (90, -289)."""
    return _builders()._s2_ctx(values={"loadcell.box_xy": [70, 150, -300, -270]})


def s2_10_edge():
    """S2-10 B2 (Software Engineer 2.L FIX 3): box at x 130 to 210, y -320 to -290, partly off the y -304 plate edge."""
    return _builders()._s2_ctx(values={"loadcell.box_xy": [130, 210, -320, -290]})


def s2_10_tray():
    """S2-10 B3 (Software Engineer 2.L FIX 3): box at x -40 to 40, y -150 to -120, inside the tray footprint."""
    return _builders()._s2_ctx(values={"loadcell.box_xy": [-40, 40, -150, -120]})


def s2_11_gap():
    """S2-11 B1: carrier foot lowered onto the cell (loadcell.foot_z [939.5, 955.5]): F1 and F3, and the foot in the flex
    box (F10), every screw."""
    return _builders()._s2_ctx(values={"loadcell.foot_z": [939.5, 955.5]})


def s2_11_foot():
    """S2-11 B2: carrier foot run outboard to s 280 (loadcell.foot_s [174, 280]): F5, and the foot in the flex box."""
    return _builders()._s2_ctx(values={"loadcell.foot_s": [174, 280]})


def s2_11_shelf():
    """S2-11 B3: seat shelf moved to the inner end (loadcell.seat_shelf_s [174, 206]): F6 (the fixed end not on the shelf)."""
    return _builders()._s2_ctx(values={"loadcell.seat_shelf_s": [174, 206]})


def s2_11_cable():
    """S2-11 B4: drop line at s 170 (loadcell.cable_s 170), inboard of the free end: F9."""
    return _builders()._s2_ctx(values={"loadcell.cable_s": 170})


def k8_flank():
    """K8 B (Topologist 2.L FIX 2): cell b drawn on the counter-clockwise flank (loadcell.side[0] negated in the
    loadcell_b row only): its plan azimuth off the D1 A ruling."""
    def mut(s):
        r = next(x for x in s["features"] if x["id"] == "loadcell_b")
        r["plan_poly"] = [[[str(c).replace("loadcell.side[0]", "(-loadcell.side[0])") for c in pt] for pt in pc] for pc in r["plan_poly"]]
    return _builders()._s2_ctx(spec_mut=mut)


def k8_stack():
    """K8 B (Topologist 2.L FIX 2): S3 cell c and seat c z_rules swapped (seat above the cell): the stack senses foot
    above cell, cell above seat and leg below seat refuse it."""
    import s3_fixtures

    def mut(s):
        rows = {x["id"]: x for x in s["features"]}
        rows["loadcell_c"]["z_rule"], rows["loadcell_seat_c"]["z_rule"] = rows["loadcell_seat_c"]["z_rule"], rows["loadcell_c"]["z_rule"]
    return s3_fixtures.s3_ctx(spec_mut=mut)


def _s3_fresh(**flags):
    """Ctx of a fresh live S3 script build (no draw_cache: the cache keys on spec and script files, not on sketch_common
    flags) with sketch_common flags set for the build only; judged with the flags restored."""
    import check_sketch as cs
    import check_stack
    import sketch_common as sc
    from sketch_loader import Params, load_spec
    import step15r2b_fixtures as r2b
    P = Params()
    spec = load_spec(SK / "s3_spec.yaml")
    stack = check_stack.evaluate_spec(P, spec)
    with r2b._flags(sc, **flags):
        figs = cs.load_module(SK / "s3_jackscrew_section.py", "s3_jackscrew_section").build(P, spec, stack)
    return sc.Ctx(P=P, spec=spec, figs=figs, stack=stack, view=spec["view"])


def hdep_b4():
    """HDEP B4 (Topologist 2.L FIX 1): S3 drawn with the clause (iv) split off in the renderer (HDEP_OUTLINE_SPLIT False),
    judged with clause (iv) on: the load-cell set c pieces behind column c and lift motor c drawn solid where hidden."""
    import sketch_common as sc
    import step15r2b_fixtures as r2b
    return r2b._res("HDEP", r2b._depth(_s3_fresh(HDEP_OUTLINE_SPLIT=False), sc.depth_issues), "")
