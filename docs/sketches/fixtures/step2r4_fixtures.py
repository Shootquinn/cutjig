"""Controls registered at Step 2 block 2.R, R4 (The Engineer, research/sean/cr_scratch/step2_engineer_rrevision.md):
PLANCVX (Topologist R3 FIX 1: plan pieces convex), S6-14-B15 (Software Engineer R3 FIX 1: the enable trip from the key
against the drawn lug band), S6-7-B7 (FIX 3: a strut in section_full refused), RINGI (Topologist R3 FIX 2: the S6 fixture
inset ring as the script draws it), PHC (S2 M1 r15 F1: the phantom-style rows in the legend phantom brown), SIDEHID (S1 M1
r15 F1: side hidden lines by depth).
2.R fix pass after STOP M2-R (Design Note 49 (a); The Engineer, research/sean/cr_scratch/step2_engineer_rfinal.md): PLANCVX-B
and SIDEHID-B judged through K2 and K8 (Software Engineer R4 re-check NEW 2), PLANCVX-PRE-Z and SIDEHID-PRE-Z (the flag off on
the B plant: silent), S6-14-B16 (NEW 3: the withdrawn-tip branch reads the drawn lug)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
import check_stack  # noqa: E402
from sketch_loader import Params, load_spec  # noqa: E402


def _res(cid, issues, ok_txt):
    return {"id": cid, "result": "fail" if issues else "pass", "reason": sc._summ(issues) if issues else ok_txt, "n_issues": len(issues)}


# ---------------------------------------------------------------- PLANCVX (K2 premise lint)

_LUG_L = ("lug_s_in", "lug_t_in"), ("lug_s_out", "lug_t_in"), ("lug_s_out", "lug_leg_t_out"), ("lug_foot_s_out", "lug_leg_t_out"), \
         ("lug_foot_s_out", "lug_t_out"), ("lug_s_in", "lug_t_out")


def _v(s, t):
    a = "jackscrew.angle[1]"
    return [f"(park_pin.{s}) * cosd({a}) - (park_pin.{t}) * sind({a})", f"(park_pin.{s}) * sind({a}) + (park_pin.{t}) * cosd({a})"]


def _plancvx(sk, mut=None):
    P = Params()
    sp = load_spec(SK / f"{sk}_spec.yaml")
    if mut:
        mut(sp)
    st = check_stack.evaluate_spec(P, sp)
    return sc.plan_convex_issues(sp, st)


def plancvx_z():
    """PLANCVX Z: the live S1, S2 and S6 specs (park_pin_lug in two convex pieces, leg and foot): no non-convex piece."""
    iss = [f"{s}: {i}" for s in ("s1", "s2", "s6") for i in _plancvx(s)]
    return _res("PLANCVX", iss, "S1, S2, S6 plan pieces convex at every pose")


def _lug_l(sp):
    r = next(x for x in sp["features"] if x["id"] == "park_pin_lug")
    r["plan_poly"] = [[_v(s, t) for s, t in _LUG_L]]


def _full_issues(check, ctx):
    """sc.CHECKS[check] on ctx with the whole issue list in the reason (joined by " ;; "; an issue text may hold ";")."""
    old_s = sc._summ
    sc._summ = lambda issues, n=6: " ;; ".join(map(str, issues))
    try:
        r = sc.CHECKS[check](ctx)
    finally:
        sc._summ = old_s
    return [] if r["result"] == "pass" else str(r["reason"]).split(" ;; ")


def _plancvx_k2(lint=True):
    """K2 (the entry point, sketch_common.k2 calls plan_convex_issues) on the S6 spec with park_pin_lug as the filed L; the
    PLANCVX issues of its reason. lint False: PLAN_CONVEX_LINT off (the pre-R4 code)."""
    P = Params()
    sp = load_spec(SK / "s6_spec.yaml")
    _lug_l(sp)
    st = check_stack.evaluate_spec(P, sp)
    old = sc.PLAN_CONVEX_LINT
    sc.PLAN_CONVEX_LINT = lint
    try:
        iss = _full_issues("K2", sc.Ctx(P=P, spec=sp, stack=st, view=sp["view"]))
    finally:
        sc.PLAN_CONVEX_LINT = old
    return [i for i in iss if "PLANCVX" in i]


def plancvx_b():
    """PLANCVX B: S6 park_pin_lug as the filed 6-vertex L (pre-R4 row), judged through K2: one non-convex piece (deleting the
    K2 call turns it red; Software Engineer R4 re-check NEW 2)."""
    return _res("PLANCVX", _plancvx_k2(True), "")


def plancvx_pre_z():
    """PLANCVX PRE-Z: the B plant through K2 with PLAN_CONVEX_LINT False (the pre-R4 code): silent."""
    return _res("PLANCVX", _plancvx_k2(False), "PLAN_CONVEX_LINT False: silent")


# ---------------------------------------------------------------- S6-14 B15 (enable trip from the key)

def s6_14_lug_past():
    """S6-14 B15 (Software Engineer R3 FIX 1, orchestrator A.4 (A)): park_pin_lug drawn 5 past park_pin.lug_s_out (the leg
    piece vertices at lug_s_out + 5), park_pin.switch_withdrawn_clear 3: the trip s 277 (key 274 + 3) inside the drawn
    lug band s 195 to 279, window 2. The pre-R4 code read the trip from the drawn band (279 + 3) and passed."""
    import step2r_fixtures as f

    def mut(sp):
        row = next(r for r in sp["features"] if r["id"] == "park_pin_lug")
        row["plan_poly"] = [[[e.replace("(park_pin.lug_s_out)", "(park_pin.lug_s_out + 5)") for e in v] for v in pc] for pc in row["plan_poly"]]
    return f._s6_14(spec_mut=mut, values={"park_pin.switch_withdrawn_clear": 3})


def s6_14_lug_past_tip():
    """S6-14 B16 (Software Engineer R4 re-check NEW 3): park_pin_lug drawn 5 past park_pin.lug_s_out (the leg piece vertices
    at lug_s_out + 5), live keys: the withdrawn tip (key s 286) only 7 outside the drawn lug outer s 279, want
    park_pin.switch_withdrawn_clear 10; the enable window is 0, so the withdrawn-tip branch is the only detector. The
    withdrawn-tip read of the key alone (lug_out = park_pin.lug_s_out) passes 0."""
    import step2r_fixtures as f

    def mut(sp):
        row = next(r for r in sp["features"] if r["id"] == "park_pin_lug")
        row["plan_poly"] = [[[e.replace("(park_pin.lug_s_out)", "(park_pin.lug_s_out + 5)") for e in v] for v in pc] for pc in row["plan_poly"]]
    return f._s6_14(spec_mut=mut)


# ---------------------------------------------------------------- S6-7 B7 (strut in section_full refused)

def s6_7_full_strut():
    """S6-7 B7 (Software Engineer R3 FIX 3): hanger_90_30 axes [section_full, inset_plan]: refused, no tube section form."""
    import s6_fixtures as f

    def mut(sp):
        r = next(x for x in sp["features"] if x["id"] == "hanger_90_30")
        r["axes"] = ["section_full", "inset_plan"]
    return f.s6_ctx(spec_mut=mut)


# ---------------------------------------------------------------- RINGI (S6 fixture inset ring)

def _ringi(disk):
    import s6_fixtures as f
    old = f.RING_DISK
    f.RING_DISK = disk
    try:
        c = f.s6_ctx(spec_mut=lambda sp: None)   # a fresh build (the flag is read at draw time)
        old_s = sc._summ
        sc._summ = lambda issues, n=6: " ;; ".join(map(str, issues))
        try:
            r = sc.CHECKS["K7"](c)
        finally:
            sc._summ = old_s
    finally:
        f.RING_DISK = old
    iss = [t for t in f.verd_issue_list(r["reason"]) if "ring|park_pin" in t] if r["result"] != "pass" else []
    return iss


def ringi_z():
    """RINGI Z: the S6 fixture draws the inset ring as the annulus to r_base (s6_ring_gear.py): no ring|park_pin K7 issue
    (the K7 of record: F at 27.449)."""
    return _res("RINGI", _ringi(False), "inset ring|park_pin clear (annulus to r_base)")


def ringi_b():
    """RINGI B: the pre-R4 fixture inset ring, a disk at the outer depth r 262 (RING_DISK True): the swept ring|park_pin
    overlap returns."""
    return _res("RINGI", _ringi(True), "")


# ---------------------------------------------------------------- PHC (phantom colour, S2)

def _phc(restyle=False):
    import builders
    from matplotlib.lines import Line2D
    c = builders._s2_ctx()
    out = []
    for pose, fig in c.figs.items():
        ax = fig.axes[0]
        if restyle:   # the r15 drawing: the two strips black dashed
            for fid in ("hanger_90_30", "hanger_90_150"):
                for a in sc.tagged(ax).get(fid, []):
                    if isinstance(a, Line2D):
                        a.set_color("k")
                    else:
                        a.set_edgecolor("k")
                    a.set_linestyle("--")
        rows = [r for r in c.spec["features"] if sc.applies(r, pose)]
        _n, iss = sc.cover_issues(c, ax, pose, rows)
        out += [i for i in iss if "(PHC)" in i]
    return out


def phc_z():
    """PHC Z: live S2 fixture: hanger_90_30 and hanger_90_150 (plan_style phantom) drawn in the legend phantom brown."""
    return _res("PHC", _phc(False), "phantom-style rows in the legend phantom brown")


def phc_b():
    """PHC B: the two strips restyled black dashed after the build (the r15 drawing)."""
    return _res("PHC", _phc(True), "")


# ---------------------------------------------------------------- SIDEHID (S1 side hidden lines by depth)

def _sidehid(render=True, pose_id="load"):
    import s1_side_poses as s1
    P = Params()
    sp = load_spec(SK / "s1_spec.yaml")
    st = check_stack.evaluate_spec(P, sp)
    pose = next(p for p in sp["poses"] if p["id"] == pose_id)
    old_r, old_l = sc.SIDE_HIDDEN, sc.place_plan_labels
    sc.SIDE_HIDDEN = render
    sc.place_plan_labels = lambda *a, **k: None   # labels play no part in the depth split (speed)
    try:
        fig = s1.draw_pose(P, sp, st, pose)
    finally:
        sc.SIDE_HIDDEN, sc.place_plan_labels = old_r, old_l
    c = sc.Ctx(P=P, spec=sp, figs={pose_id: fig}, stack=st, view=sp["view"], script_paths=[SK / "s1_side_poses.py"])   # a drawing of record
    return sc.side_hidden_issues(c, fig.axes[0], pose_id)


def sidehid_z():
    """SIDEHID Z: live S1 at load and capture_end drawn by s1_side_poses (labels off): every listed crossing by depth."""
    return _res("SIDEHID", _sidehid(True, "load") + _sidehid(True, "capture_end"), "listed crossings drawn by depth at load and capture_end")


def _sidehid_k8(check=True):
    """K8 (the entry point, sketch_common.k8 calls side_hidden_issues) on S1 at load drawn by s1_side_poses with the renderer
    off (SIDE_HIDDEN False), labels off, as a drawing of record (script_paths [s1_side_poses.py]); the SIDEHID issues of its
    reason. check False: SIDEHID_CHECK off (the pre-R4 code)."""
    import s1_side_poses as s1
    P = Params()
    sp = load_spec(SK / "s1_spec.yaml")
    st = check_stack.evaluate_spec(P, sp)
    pose = next(p for p in sp["poses"] if p["id"] == "load")
    old_r, old_l, old_c = sc.SIDE_HIDDEN, sc.place_plan_labels, sc.SIDEHID_CHECK
    sc.SIDE_HIDDEN = False
    sc.place_plan_labels = lambda *a, **k: None
    try:
        fig = s1.draw_pose(P, sp, st, pose)
        sc.SIDEHID_CHECK = check
        c = sc.Ctx(P=P, spec=sp, figs={"load": fig}, stack=st, view=sp["view"], script_paths=[SK / "s1_side_poses.py"])
        iss = _full_issues("K8", c)
    finally:
        sc.SIDE_HIDDEN, sc.place_plan_labels, sc.SIDEHID_CHECK = old_r, old_l, old_c
    return [i for i in iss if "hidden drawn solid" in i and "SIDEHID" in i]


def sidehid_b():
    """SIDEHID B: the renderer off (SIDE_HIDDEN False, the r15 drawing) at load, judged through K8: the far struts drawn solid
    behind the barrel (deleting the K8 call turns it red; Software Engineer R4 re-check NEW 2)."""
    return _res("SIDEHID", _sidehid_k8(True), "")


def sidehid_pre_z():
    """SIDEHID PRE-Z: the B plant through K8 with SIDEHID_CHECK False (the pre-R4 code): silent."""
    return _res("SIDEHID", _sidehid_k8(False), "SIDEHID_CHECK False: silent")
