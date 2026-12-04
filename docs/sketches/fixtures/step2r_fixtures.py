"""Controls registered at Step 2 block 2.R, R1 (The Engineer, research/sean/cr_scratch/step2_engineer_rspec.md):
K4NP_EXEMPT emptied (Design Note 44 D2), S3-2 cap_key at full-current homing (Design Note 46 addendum (a), D13 (ii)),
S2-7 descent pad set (Design Note 46 D5 B), S6-12 designed-hanger gate (Design Note 46 D9 B, Design Note 37 A12), KRS
keys_read scope over the reported values (Step 2 R2-17i, Design Note 46 D12 A)."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec  # noqa: E402


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


def _s15():
    import step15_fixtures
    return step15_fixtures


def _s3():
    import s3_fixtures
    return s3_fixtures


def _s6():
    import s6_fixtures
    return s6_fixtures


def _builders():
    import builders
    return builders


# ---------------------------------------------------------------- K4NP_EXEMPT emptied (Design Note 44 D2)

def k4np_r2_judged():
    """K4 B (2.R R1): the live S4 drawing in the drawing-of-record leader form judged as s4_checks_r2.json. With
    K4NP_EXEMPT empty no record reads exempt, so the K4 (n) to (p) firings are issues. Replaces K4-Z22 (the exemption Z)."""
    f = _s15()
    c = f._live_draw("s4")
    iss = f._np_issues(c, axes=None, record="s4_checks_r2.json")
    return _res("K4", bool(iss), f"s4_checks_r2.json judged: {len(iss)} K4 (n) to (p) issue(s)" if iss else "s4_checks_r2.json exempt", 1 if iss else 0)


# ---------------------------------------------------------------- S3-2 cap_key at full-current homing (D13 (ii))

def s3_2_cap_withdrawn():
    """S3-2 B (2.R R1, D13 (ii)): liftmotor.stall_torque_up 0.45, the withdrawn homing cap: not equal to holding."""
    return _s3().s3_ctx(values={"liftmotor.stall_torque_up": 0.45})


# ---------------------------------------------------------------- S2-7 descent pad set (D5 B)

def s2_7_rule():
    """S2-7 B1: descent.pad_theta[0] 34 (pad b drawn at 34, the rule gives 4)."""
    return _builders()._s2_ctx(values={"descent.pad_theta": [34, 176, 296]})


def s2_7_count():
    """S2-7 B2: the S2-7 pad map without descent_stop_c (two pad rows against frame_upper.stop_pad_count 3)."""
    return _builders()._s2_ctx(spec_mut=lambda sp: sp["s2_checks"]["S2-7"]["pads"].pop("descent_stop_c"))


def s2_7_drawn():
    """S2-7 B3: descent_stop_c placed at descent.pad_theta[2] + 10 (drawn 306 against 296)."""
    def mut(sp):
        row = next(r for r in sp["features"] if r["id"] == "descent_stop_c")
        row["place"]["theta"] = "descent.pad_theta[2] + 10"
    return _builders()._s2_ctx(spec_mut=mut)


def s2_7_axis():
    """S2-7 B4: a rule-consistent pad set that leaves the axis outside the pad triangle: offset 70, rail sides
    (-1, 1, 1), pads at 320, 220, 340 (member a pad key frame_upper.stop_pad_theta 220 with it)."""
    return _builders()._s2_ctx(values={"descent.pad_offset_deg": 70, "descent.pad_theta": [320, 220, 340],
                                       "frame_upper.stop_pad_theta": 220})


# ---------------------------------------------------------------- S6-12 designed-hanger gate (D9 B, A12)

def s6_12_thin():
    """S6-12 B1: struts 26.9 x 2.6 (stiffness from the hanger.stiffness_struts expression below 22.5 N/um)."""
    return _s6().s6_ctx(values={"hanger.strut_od": 26.9, "hanger.strut_wall": 2.6})


def s6_12_stand_in():
    """S6-12 B2: strut hanger_90_30 still carries stand_in_owner (the gate certifies the designed hanger only)."""
    def mut(sp):
        next(r for r in sp["features"] if r["id"] == "hanger_90_30")["stand_in_owner"] = "The Designer"
    return _s6().s6_ctx(spec_mut=mut)


# ---------------------------------------------------------------- KRS keys_read scope (R2-17i)

_KRS_KEYS = ("liftload.lift_speed_loaded", "liftload.rapid_speed")


def _krs(scope_on=True):
    """keys_read of the live S3 context as check_sketch.run_sketch builds it: the check reads, then reported() reads.
    Fires when a key reported() reads (lift_pullout, n_crit: liftload.lift_speed_loaded, rapid_speed) is missing."""
    import checks_s3
    import check_sketch
    c = _s3().s3_ctx()   # 2.R R1s (Software Engineer FIX 1): a fresh context per call (the shared live one kept the keys)
    _rd, rpt = check_sketch.reported_split(c, checks_s3, c.P)   # FIX 2: the run_sketch call site itself
    old = sc.KEYS_READ_RPT
    sc.KEYS_READ_RPT = scope_on
    try:
        kr = check_sketch.record_keys_read(c.spec, c.P, rpt)
    finally:
        sc.KEYS_READ_RPT = old
    miss = [k for k in _KRS_KEYS if k not in kr]
    return _res("KRS", bool(miss), ("keys_read lacks " + ", ".join(miss) + " read by reported()") if miss
                else f"keys_read carries {', '.join(_KRS_KEYS)} read by reported()", len(miss))


def krs_z():
    """KRS Z: live S3, the 2.R scope: the lift-speed keys reported() reads are in keys_read."""
    return _krs(True)


def krs_b():
    """KRS B (by deletion): KEYS_READ_RPT False, the pre-2.R scope: the two lift-speed keys missing."""
    return _krs(False)


# ---------------------------------------------------------------- K4 rule (j) torque premise at full-current homing

def stall_up_at_cap(spec_path=None, overlay_path=None):
    """K4 B (2.R R1, replaces K4-B105, whose premise D13 (ii) withdrew): the stall_up literal's second number (mu 0.2)
    written at F_stall for the withdrawn 0.45 N m homing cap, scaled from the loads() F_stall at
    liftmotor.holding_torque. With stall_torque_up equal to holding (Design Note 46 addendum (a)) rule (j) fires."""
    import checks_s3
    f = _s15_14()
    P = Params(overlay_path=overlay_path) if overlay_path else Params()
    sp = load_spec(Path(spec_path) if spec_path else SK / "s3_spec.yaml")
    th = checks_s3.loads(P, sp)["thread"]
    hold = next(v["F_stall_per_screw"] for k, v in th.items() if abs(float(k) - 0.2) < 1e-9)
    cap = hold * 0.45 / float(P.get("liftmotor.holding_torque"))
    for c in sp["load_cases"]["cases"]:
        if c["id"] == "stall_up":
            v = f._stall_values(c["per_screw"])
            c["per_screw"] = c["per_screw"].replace(v[1], f"{cap:.2f}", 1)
    iss = sc.load_literal_issues(sp, P)
    return _res("K4", bool(iss), sc._summ(iss) if iss else "load_cases literals hold (rule (j))", len(iss))


def _s15_14():
    import step14_fixtures
    return step14_fixtures


# ---------------------------------------------------------------- K5SI re-based: the K5 stand-in branch on the 1.5 form

# The six strut rows of S6 r5 carried this field (Design Note 46 D9 B removed it at 2.R R1 with the designed hanger).
# The K5 stand-in admission stays in sketch_common until the S6 drawing pass draws the tube outlines; these fixtures
# put the 1.5 field back on the live spec so the branch keeps a Z and its Bs.
_STRUTS = ("hanger_90_30", "hanger_90_150", "hanger_210_150", "hanger_210_270", "hanger_330_270", "hanger_330_30")
_STAND_IN = {"callout": "callout_hanger", "owner": "The Designer",
             "retires": "designed-hanger revision (Design Note 37 A12): the strut drawn as its projected tube outline"}


def _with_stand_in(rows=_STRUTS, extra=None):
    def mut(sp):
        for r in sp["features"]:
            if r["id"] in rows:
                r["stand_in"] = copy.deepcopy(_STAND_IN)
        if extra:
            extra(sp)
    return mut


def _k5si(c):
    import step15f3_fixtures as f3
    iss = f3._k5_full(c)
    return iss


def k5si_z_r():
    """K5SI-Z (re-based 2.R R1): stand_in restored on the six strut rows: the centrelines admitted, no strut issue."""
    iss = _k5si(_s6().s6_ctx(spec_mut=_with_stand_in()))
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "stand-in centrelines admitted (callout_hanger)", len(iss))


def k5si_b1_r():
    """K5SI-B1 (re-based): stand_in restored on five rows, hanger_210_270 without it: its Line2D draws no area."""
    iss = _k5si(_s6().s6_ctx(spec_mut=_with_stand_in(tuple(s for s in _STRUTS if s != "hanger_210_270"))))
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "no strut issue", len(iss))


def k5si_b2_r():
    """K5SI-B2 (re-based): stand_in restored, callout_hanger removed: no callout leads to a stand-in strut."""
    def drop(sp):
        sp["features"] = [r for r in sp["features"] if r["id"] != "callout_hanger"]
    iss = _k5si(_s6().s6_ctx(spec_mut=_with_stand_in(extra=drop)))
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "no strut issue", len(iss))


def k5si_b3_r():
    """K5SI-B3 (re-based): stand_in restored, a second two-point Line2D under hanger_90_150 in section_full, 60 mm off."""
    from matplotlib.lines import Line2D

    def m(fig, ax, *a):
        A = ax["section_full"] if isinstance(ax, dict) else next(
            x for x in sc.real_figure(fig).axes if getattr(x, "sketch_axes", None) == "section_full")
        ln = sc.tagged(A)["hanger_90_150"][0]
        sc.draw("hanger_90_150", Line2D([v + 60 for v in ln.get_xdata()], list(ln.get_ydata())), A)
    iss = _k5si(_s6().s6_ctx(spec_mut=_with_stand_in(), mutate=m))
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "no strut issue", len(iss))


# ---------------------------------------------------------------- 2.R R1b (Design Note 47 addendum (a), (b), (d))

def s1_8_spec_moved():
    """S1-8 B1: pad c spec z raised 0.1 (z_min and z_max + 0.1), drawn faithfully: stack and drawn spreads 0.1 > 0.05."""
    def mut(sp):
        row = next(r for r in sp["features"] if r["id"] == "descent_stop_c")
        row["z_rule"] = {k: f"{v} + 0.1" for k, v in row["z_rule"].items()}
    return _builders()._s1_ctx(spec_mut=mut)


def s1_8_drawn_moved():
    """S1-8 B2: pad b drawn 0.1 high in every pose (the spec unchanged): drawn spread 0.1 > 0.05."""
    return _builders()._s1_ctx({(None, "descent_stop_b"): (0.1, 0.1)})


def _P(values=None, add=None):
    P = Params()
    for k, v in (values or {}).items():
        P.leaves[k] = dict(P.leaves[k], value=v)
    for k, leaf in (add or {}).items():   # a planted leaf the overlay does not carry
        P.leaves[k] = leaf
    return P


def _s6_13(spec_mut=None, values=None):
    """S6-13 spec half (checks_s6.s6_13_spec_issues) on the live S6 spec and overlay: chain count, chain lint, the foot
    moment branches and the biaxial bolt-group gate per foot a, b, c at the one-pad N5 (2.R R1s). The drawn certifiers
    are read by S6-13 on the redraw (records after re-accept)."""
    import checks_s6
    P = _P(values)
    sp = load_spec(SK / "s6_spec.yaml")
    if spec_mut:
        spec_mut(sp)
    iss, present, tm, cap, txt = checks_s6.s6_13_spec_issues(sp, P)
    return _res("S6-13", bool(iss), sc._summ(iss) if iss else f"{len(present)} landing chains lint clean; T_max {txt} against {cap:g} N", len(iss))


def s6_13_z():
    return _s6_13()


def s6_13_arm():
    """S6-13 B1: landing_b without its post|arm link (continuity)."""
    def mut(sp):
        L = sp["chains"]["landing_b"]
        L.pop(next(i for i, l in enumerate(L) if l["pair"][0] == "descent_stop_post_b"))
    return _s6_13(mut)


def s6_13_two():
    """S6-13 B2: landing_c removed (two chains for three pads)."""
    return _s6_13(lambda sp: sp["chains"].pop("landing_c"))


def s6_13_bolts():
    """S6-13 B3: 4 x M8 in one row pair at +-20 (T_max at the one-pad bound above the slot-lip capacity)."""
    return _s6_13(values={"frame_upper.foot_bolt_rows": [20], "frame_upper.foot_bolt_count": 4})


def s6_13_slot0():
    """S6-13 B4 (2.R R1s, Systems Engineer FIX 1): foot a / b slot lines on one x line (foot_bolt_slot_x 0): sum x^2 = 0,
    the My term has no lever. The uniaxial gate (pre-change) reads a finite T_max and stays silent."""
    return _s6_13(values={"frame_upper.foot_bolt_slot_x": 0})


def s6_13_open():
    """S6-13 B5 (2.R R1s, Systems Engineer FIX 2): landing_a main path without its last link nut_housing_c|ring (the
    landing loop does not close through the screw)."""
    def mut(sp):
        L = sp["chains"]["landing_a"]
        L.pop(next(i for i, l in enumerate(L) if l["pair"] == ["nut_housing_c", "ring"] and not l.get("parallel")))
    return _s6_13(mut)


def _s6_14(spec_mut=None, values=None, add=None):
    """S6-14 spec half (checks_s6.s6_14_spec_issues, 2.R R1s): both park-pin chains lint clean, closed, screws b and c in
    parallel, no certifier of the other sense; the pin links at park from the stack; the withdrawn tip and the enable
    window."""
    import checks_s6
    P = _P(values, add)
    sp = load_spec(SK / "s6_spec.yaml")
    if spec_mut:
        spec_mut(sp)
    iss, txt = checks_s6.s6_14_spec_issues(sp, P)
    return _res("S6-14", bool(iss), sc._summ(iss) if iss else f"park-pin chains lint clean, closed; {txt}", len(iss))


def s6_14_z():
    """S6-14 Z (spec half)."""
    return _s6_14()


def s6_14_lug():
    """S6-14 B1: ring|park_pin_lug link removed from park_pin_down."""
    return _s6_14(lambda sp: sp["chains"]["park_pin_down"].pop(0))


def _link(sp, ch, pair):
    return next(l for l in sp["chains"][ch] if l["pair"] == pair and not l.get("parallel"))


def s6_14_housing():
    """S6-14 B2: nut_housing_a|ring link removed from park_pin_down (chain not closed)."""
    return _s6_14(lambda sp: sp["chains"]["park_pin_down"].remove(_link(sp, "park_pin_down", ["nut_housing_a", "ring"])))


def s6_14_sense_up():
    """S6-14 B3 (Systems Engineer FIX 4): park_pin_up nut_a|nut_housing_a certified by the counterbore face (stall-down
    sense)."""
    def mut(sp):
        _link(sp, "park_pin_up", ["nut_a", "nut_housing_a"])["certifiers"] = ["S3 record S3-3 segment nut_c|nut_housing_c (SYM)"]
    return _s6_14(mut)


def s6_14_sense_down():
    """S6-14 B4 (Systems Engineer FIX 4): park_pin_down nut_a|nut_housing_a certified by the nut shoulder screws (lifting
    sense)."""
    def mut(sp):
        _link(sp, "park_pin_down", ["nut_a", "nut_housing_a"])["certifiers"] = ["S3 record nut_housing_c|nut_screws_c (SYM)"]
    return _s6_14(mut)


def s6_14_one_screw():
    """S6-14 B5 (Systems Engineer FIX 4): park_pin_up without its screw_c parallel (closes through screws a and b only)."""
    def mut(sp):
        sp["chains"]["park_pin_up"] = [l for l in sp["chains"]["park_pin_up"] if l.get("parallel") != "screw_c"]
    return _s6_14(mut)


def s6_14_lug_drop():
    """S6-14 B6 (Systems Engineer FIX 5): park_pin.lug_drop 10: the pin band (12 to 28 below the ring) below the lug."""
    return _s6_14(values={"park_pin.lug_drop": 10})


def s6_14_window():
    """S6-14 B7 (Systems Engineer FIX 6): the retired trip leaf park_pin.switch_engagement 15 planted (enable window 15)."""
    return _s6_14(add={"park_pin.switch_engagement": {"value": 15, "unit": "mm", "source": "planted (S6-14 B7)", "status": "ASSUMED"}})


def s6_14_withdrawn_clear():
    """S6-14 B8 (2.R redraw, orchestrator A.4 on Software Engineer R1s re-sign NEW 1): park_pin.switch_withdrawn_clear 40:
    the withdrawn tip (s 286) only 12 outside the lug, the clearance branch."""
    return _s6_14(values={"park_pin.switch_withdrawn_clear": 40})


def s6_14_stroke():
    """S6-14 B9 (NEW 1): park_pin.stroke 51: the withdrawn tip s 305 past the block outer face s 304."""
    return _s6_14(values={"park_pin.stroke": 51})


def s6_14_engagement_row():
    """S6-14 B10 (NEW 1): the park_pin row tip drawn 5 out of the lug (plan_poly vertices 0 and 3 at lug_s_out -
    engagement + 5): the stack engagement 15 against park_pin.engagement 20. The key alone cannot plant it: the row reads
    the key."""
    def mut(sp):
        row = next(r for r in sp["features"] if r["id"] == "park_pin")
        for i in (0, 3):
            row["plan_poly"][0][i] = [e.replace("(park_pin.lug_s_out - park_pin.engagement)", "(park_pin.lug_s_out - park_pin.engagement + 5)") for e in row["plan_poly"][0][i]]
    return _s6_14(mut)


def s6_14_block_in():
    """S6-14 B11 (NEW 1): park_pin.block_s_in 250: the block s 250 to 304 against the pin s 254 to 304 (pin not through)."""
    return _s6_14(values={"park_pin.block_s_in": 250})


def s6_14_trip():
    """S6-14 B12 (NEW 1, the window expression replaced): park_pin.switch_withdrawn_clear -3: the trip s 271 inside the lug
    band s 195 to 274 (window 3)."""
    return _s6_14(values={"park_pin.switch_withdrawn_clear": -3})


def s6_14_nolug():
    """S6-14 B (2.R redraw): park_pin_lug without plan pieces (plan_poly and place removed): no lug band for the enable
    trip; the pin-at-park branch fails with it."""
    def mut(sp):
        for r in sp["features"]:
            if r["id"] == "park_pin_lug":
                r.pop("plan_poly", None)
                r.pop("place", None)
    return _s6_14(spec_mut=mut)


def s6_14_drawn_lug():
    """S6-14 drawn half (2.R redraw, rspec 8.5 item 1): the live S6 fixture drawing with park_pin_lug removed from the
    plan inset; the full s6_14 body reads the lug pieces before the chains (CHAIN_NEED) and fails closed."""
    s6 = _s6()
    return s6.s6_ctx(mutate=lambda fig, ax, *a: s6._remove(ax[s6.PLAN], "park_pin_lug"))


def s6_4_frozen_fp():
    """S6-4 (2.R redraw, rspec 8.5 item 1, Software Engineer FIX 5): the frozen S1 r15 and S2 r15 records without the K7 tests
    of foot_plate_a|base_plate (either record certifies the pair: S1 alone reads clean, MEASURED)."""
    def mut(name, rec):
        if name.startswith(("s1_", "s2_")):
            for c in rec.get("checks", []):
                if c.get("id") == "K7":
                    c["tests"] = [t for t in c.get("tests", []) if not (len(t) > 1 and t[1] == "foot_plate_a|base_plate")]
    return _s6().s6_ctx(records=mut)


def _s6_15(values=None):
    import checks_s6
    P = _P(values)
    sp = load_spec(SK / "s6_spec.yaml")
    iss, best = checks_s6.s6_15_spec_issues(sp, P)
    return _res("S6-15", bool(iss), sc._summ(iss) if iss else f"least lift-off {best[0]:.2f} ({best[1]} to {best[2]})", len(iss))


def s6_15_z():
    """S6-15 Z (spec half): chevron carriers, 5.28 at D48.3."""
    return _s6_15()


def s6_15_rect():
    """S6-15 B1 (Loftsman FIX LF2R-2): the pre-change carrier rectangle r 82 to 112, 64 wide (0.16 at D48.3)."""
    return _s6_15(values={"stabilizer.carrier_r_out": 112, "stabilizer.carrier_apex_r": 112, "stabilizer.carrier_width": 64})


def s6_12_pinned():
    """S6-12 B3 (Designer 2.R R1j): pinned D12 joints, hanger.stiffness_joints 363 N/um per end (18.22 N/um)."""
    return _s6().s6_ctx(values={"hanger.stiffness_joints": 363})


def s3_2_relation_popped():
    """S3-2 B6 (Software Engineer FIX 4; re-plant of the retired S3-2-B4): cap_key.relation removed and
    liftmotor.stall_torque_up 0.45: the withdrawn 'below holding' branch no longer admits the cap."""
    return _s3().s3_ctx(spec_mut=lambda sp: sp["s3_checks"]["S3-2"]["cap_key"].pop("relation"), values={"liftmotor.stall_torque_up": 0.45})


def uplift_at_cap(spec_path=None, overlay_path=None):
    """K4 B (2.R R1s; orchestrator A.4 ruling, premise of the retired K4-B107): the stall_up uplift literal written at the
    withdrawn 0.45 N m homing cap, n F_stall_up(0.45) - W, scaled from the loads() F_stall_up at holding. Rule (j) holds it to
    n F_stall_up - W at full current (D13 (ii))."""
    import checks_s3
    import re
    P = Params(overlay_path=overlay_path) if overlay_path else Params()
    sp = load_spec(Path(spec_path) if spec_path else SK / "s3_spec.yaml")
    ld = checks_s3.loads(P, sp)
    up = next(v["F_stall_up_per_screw"] for k, v in ld["thread"].items() if abs(float(k) - 0.15) < 1e-9)
    cap = ld["n"] * up * 0.45 / float(P.get("liftmotor.holding_torque")) - ld["W"]
    for c in sp["load_cases"]["cases"]:
        if c["id"] == "stall_up":
            c["uplift"] = re.sub(r"=\s*[-+]?\d+(?:\.\d+)?", f"= {cap:.2f}", c["uplift"], count=1)
    iss = sc.load_literal_issues(sp, P)
    return _res("K4", bool(iss), sc._summ(iss) if iss else "load_cases literals hold (rule (j))", len(iss))


def _k7r(mut=None):
    """K2 on the live S3 spec and overlay (the K7 relief lint, sketch_common.k7_relief_issues, runs inside K2)."""
    import types
    sp = load_spec(SK / "s3_spec.yaml")
    if mut:
        nb = next(n for r in sp["features"] if r["id"] == "gear_guard_2" for n in r["neighbours"] if n.get("relief"))
        mut(nb)
    return sc.k2(types.SimpleNamespace(P=Params(), spec=sp))


def k7r_z():
    return _k7r()


def k7r_premise():
    """K7R B1: the gear_guard_2|stop_sleeve_c relief without its premise."""
    return _k7r(lambda nb: nb["relief"].pop("premise"))


def k7r_seed():
    """K7R B2: relief seed 5 at g_min 6 (a relief that raises g_min)."""
    return _k7r(lambda nb: nb["relief"].update(seed=5))


def k7r_ruling():
    """K7R B3: relief ruling naming no Design Note."""
    return _k7r(lambda nb: nb["relief"].update(ruling="Sean, verbal"))


# ---------------------------------------------------------------- PGAP plan gap over plan pieces (2.R R1b)

def _pgap(on=True):
    """K7 plan gap of drill_flange|gear_guard_1 at load on the live S1 (sketch_common.plan_gap_fn): the band chords at
    r 172 to 174 against the flange disk r 168.32. Over the pieces the gap is positive; the hull of the arc band
    (PGAP_PIECES False, the pre-R1b reading) bridges across the flange and reads 0."""
    c = _builders().s1_live()
    rows = {r["id"]: r for r in c.spec["features"]}
    old = sc.PGAP_PIECES
    sc.PGAP_PIECES = on
    try:
        g = sc.plan_gap_fn(c, rows, "load", "drill_flange", "gear_guard_1")()
    finally:
        sc.PGAP_PIECES = old
    bad = g is None or g <= 0
    return _res("PGAP", bad, f"drill_flange|gear_guard_1 plan gap {g:.3f} mm" + (" (no plan relief: the hull bridges the band)" if bad else ""), 1 if bad else 0)


def pgap_z():
    return _pgap(True)


def pgap_b():
    """PGAP B by deletion: PGAP_PIECES False (hull of the band)."""
    return _pgap(False)
