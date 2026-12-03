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
    c = _s3().s3_live()
    acc = dict(c.P.accessed)
    checks_s3.reported(c)
    rpt = {k: v for k, v in c.P.accessed.items() if k not in acc}
    c.P.accessed.clear()
    c.P.accessed.update(acc)
    old = sc.KEYS_READ_RPT
    sc.KEYS_READ_RPT = scope_on
    try:
        kr = sc.keys_read_of(c.spec, c.P, acc, rpt)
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
