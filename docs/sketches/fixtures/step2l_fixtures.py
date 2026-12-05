"""Controls registered at Step 2 block 2.L, L1 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell.md):
the load-cell provision gates of Design Note 48 (items (3), (4), addendum D3 A) as S2-8 (M6 tool access at both cell
ends), S2-9 (cable clear of the lift motor, coupling and anchor) and S2-10 (transmitter box on the base plate).
2.L L3 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell_rev.md): S2-8-B2 (free-end band), S2-9 route
branches (Designer 2.L L2d 2 route points), S2-10-B2 / B3, S2-11 (flexure F1 to F10, Topologist 2.L FIX 3), the K8
load-cell senses (Topologist 2.L FIX 2) and HDEP-B4 (depth clause (iv), Topologist 2.L FIX 1).
2.L L7 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell_m2l.md): the S2-9 builders and route helpers
retired with the cable routes (Design Note 50 (b)); S2-11-B5 to B8 (orchestrator A.4: the branches F2, F4, F7, F8 with
no B), S2-11-B9 to B11 (carrier-hole clauses F11 to F13, Topologist 2.L re-check FIX 1 on the Designer 2.L L6d M4
pattern), S2-10-B4, B5 (tray-band branch on the Designer 2.L L5d outline).
2.L L9 (The Engineer, research/sean/cr_scratch/step2_engineer_loadcell_final.md): S2-8-B3 (carrier-bolt heads with the
assembly-order premise withdrawn, Design Note 50 addendum 2 (c))."""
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


def s2_8_free():
    """S2-8 B2 (Software Engineer 2.L FIX 1 (b)): carrier web to |t| 23 to 45 (loadcell.web_t [23, 45]): the web over the
    free-end M6 columns (|t| 39.5 to 54.5 readings), every screw."""
    return _builders()._s2_ctx(values={"loadcell.web_t": [23, 45]})


def s2_8_bolted():
    """S2-8 B3 (2.L L9, Design Note 50 addendum 2 (c), Loftsman 2.L FIX LF2L-C1): the assembly-order premise withdrawn
    (s2_checks S2-8 free_end_carrier: bolted): the inner M4 carrier-bolt heads stand in the free-end M6 column at s 186,
    |t| 39.5, two heads per screw."""
    def mut(s):
        s["s2_checks"]["S2-8"]["free_end_carrier"] = "bolted"
    return _builders()._s2_ctx(spec_mut=mut)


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


def s2_11_fixed_spacer():
    """S2-11 B5 (orchestrator A.4, F2): seat shelf 1 lower (loadcell.seat_shelf_z [890.5, 910.5]): the fixed spacer no
    longer fills cell to shelf."""
    return _builders()._s2_ctx(values={"loadcell.seat_shelf_z": [890.5, 910.5]})


def s2_11_free_end():
    """S2-11 B6 (orchestrator A.4, F4): carrier foot from s 180 (loadcell.foot_s [180, 226]): the free spacer (s 174 to
    206) not wholly under the foot."""
    return _builders()._s2_ctx(values={"loadcell.foot_s": [180, 226]})


def s2_11_leg():
    """S2-11 B7 (orchestrator A.4, F7): seat leg from s 200 (loadcell.seat_leg_s [200, 272]): the leg reaches the free
    spacer (s to 206)."""
    return _builders()._s2_ctx(values={"loadcell.seat_leg_s": [200, 272]})


def s2_11_hole():
    """S2-11 B8 (orchestrator A.4, F8): end-spacer hole D20 (loadcell.spacer_hole_d 20): the outer hole (25 from the end,
    r 10) runs past the 32 spacer."""
    return _builders()._s2_ctx(values={"loadcell.spacer_hole_d": 20})


def s2_11_seat_wall():
    """S2-11 B9 (F11): bearing seat D34 (jackscrew.anchor_bearing_od 34): the upper-row tap drill end 6.17 from the seat,
    under carrier_wall_min[0]."""
    return _builders()._s2_ctx(values={"jackscrew.anchor_bearing_od": 34})


def s2_11_m3_wall():
    """S2-11 B10 (F12): standoff thread D10 (liftmotor.standoff_thread_d 10): plan wall 1.00 from the carrier hole to the
    standoff hole, under carrier_wall_min[1]."""
    return _builders()._s2_ctx(values={"liftmotor.standoff_thread_d": 10})


def s2_11_end_wall():
    """S2-11 B11 (F13): anchor block 50 long (jackscrew.anchor_block_length 50): the carrier hole breaks the block end
    (wall -0.50), drawn faithfully."""
    return _builders()._s2_ctx(values={"jackscrew.anchor_block_length": 50})


def s2_10_notch():
    """S2-10 B4 (tray-band branch): c notch narrowed to |x| 100 (tray.notch_c_x_jig 100): foot plate c (x -+110) inside
    the tray outline."""
    return _builders()._s2_ctx(values={"tray.notch_c_x_jig": 100})


def s2_10_hole():
    """S2-10 B5 (tray-band branch, hole): tray hole at the filed params radius (tray.hole_r_jig 81.2): the receiver shoulder
    (r 100) inside the tray outline (Designer 2.L L5d Correction 2)."""
    return _builders()._s2_ctx(values={"tray.hole_r_jig": 81.2})
