"""Controls registered at the 1.5 (c) residual pass P5f2 (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes2.md):
Software Engineer re-check NEW 1 (script imports by path, run_control restores sys.path: RUN-Z4, RUN-Z5), NEW 2
(groove rows passed per call, no module state: DRAW-Z2), NEW 3 (a partial results file per run, a lock on the record
path: SEL-Z3, ACC-B4), FIX 2 (b) (the K7 groove measure branch: GROOVE-B3) and FIX 2 (c) (S6-VERD issue identity:
S6-VERD-B2)."""
import argparse
import contextlib
import io
import os
import sys
import tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import check_sketch as cs  # noqa: E402
import sketch_common as sc  # noqa: E402
from sketch_loader import load_yaml  # noqa: E402

DEPS_TREE = HERE / "deps_tree"


def _res(cid, fired, reason, n_issues):
    return {"id": cid, "result": "fail" if fired else "pass", "reason": reason, "n_issues": n_issues}


def _b():
    return cs.builders_module() if hasattr(cs, "builders_module") else __import__("builders")


def _man():
    return {e["id"]: e for e in load_yaml(cs.MANIFEST)["controls"]}


def _tmp(prefix="f3_"):
    return Path(tempfile.mkdtemp(prefix=prefix))


def _bound(name):
    """Where sys.modules[name] was loaded from: 'live', 'deps_tree', 'absent' or the path."""
    m = sys.modules.get(name)
    f = getattr(m, "__file__", None) if m is not None else None
    if not f:
        return "absent"
    f = Path(f).resolve()
    if f == (SK / f"{name}.py").resolve():
        return "live"
    if DEPS_TREE.resolve() in f.parents:
        return "deps_tree"
    return str(f)


def _polluted(fn):
    """fn() run with fixtures/deps_tree at sys.path[0] and the script modules dropped from sys.modules (the state DEPS-Z4
    left on the pre-P5f2 code); sys.path and sys.modules are restored before return."""
    names = ("s1_side_poses", "s2_plan", "s3_jackscrew_section", "s4_base_section")
    saved_path, saved = list(sys.path), {n: sys.modules.get(n) for n in names}
    sys.path.insert(0, str(DEPS_TREE))
    for n in names:
        sys.modules.pop(n, None)
    try:
        return fn()
    finally:
        sys.path[:] = saved_path
        for n, m in saved.items():
            if m is None:
                sys.modules.pop(n, None)
            else:
                sys.modules[n] = m


# ---------------------------------------------------------------- NEW 1: script imports and sys.path

def run_z4_deps_then_k4():
    """RUN-Z4 (Software Engineer NEW 1): DEPS-Z4, then K4-Z9, K4-Z27, K4-B62 and K4-B35, in this one process through
    check_sketch.run_control and compare: every one matches, and after the sequence fixtures/deps_tree is not on
    sys.path and s1_side_poses / s2_plan are not bound to the frozen copies. On the pre-P5f2 code K4-Z9, Z27 and B62 read
    "draw_gear_section() missing 1 required positional argument" and B35 15 issues (p5rs work/seq_deps_first.log)."""
    man = _man()
    iss = []
    for cid in ("DEPS-Z4", "K4-Z9", "K4-Z27", "K4-B62", "K4-B35"):
        e = man[cid]
        res = cs.safe(cs.run_control, e["check"], e)
        ok, observed = cs.compare(e, res)
        if not ok:
            iss.append(f"{cid}: {observed} ({str(res.get('reason'))[:120]})")
    if any(Path(p).resolve() == DEPS_TREE.resolve() for p in sys.path if p):
        iss.append("fixtures/deps_tree on sys.path after the sequence")
    for n in ("s1_side_poses", "s2_plan"):
        if _bound(n) == "deps_tree":
            iss.append(f"{n} bound to fixtures/deps_tree")
    return _res("RUN", bool(iss), sc._summ(iss) if iss else "DEPS-Z4 then K4-Z9, Z27, B62, B35 match in one process", len(iss))


def run_z5_script_by_path():
    """RUN-Z5 (NEW 1): with fixtures/deps_tree at sys.path[0] and the script modules dropped, the next
    builders._script_ctx("s3") draws with the live s3_jackscrew_section.py (sys.modules entry read after the call).
    1.5 (d) P6b: re-targeted from s1 to s3; s1 and s2 draw with their RECORD_SCRIPTS frozen copies while those entries
    stand, so no live S1 module is bound by design."""
    b = _b()

    def go():
        err = None
        try:
            b._script_ctx("s3")
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {e}"
        return _bound("s3_jackscrew_section"), err
    where, err = _polluted(go)
    iss = [] if where == "live" else [f"s3_jackscrew_section bound to {where}" + (f" ({err[:100]})" if err else "")]
    return _res("RUN", bool(iss), iss[0] if iss else "_script_ctx('s3') reads the live s3_jackscrew_section.py", len(iss))


# ---------------------------------------------------------------- NEW 2: no K7 process state

def draw_z2_groove_state():
    """DRAW-Z2 (Software Engineer NEW 2): K7 on the faithful S6 section Axes leaves no module constant changed: the patch guard
    (builders.patched_callables over sketch_common, check_stack, builders and s1_side_poses) reads the same before and
    after, and disk_status("script s1") reads no bypass. On the pre-P5f2 code K7 sets sketch_common.GROOVE_ROWS and every
    later draw_cache call in the worker bypasses the cache."""
    import check_stack
    import s6_fixtures
    b = _b()
    mod = b.script_module("s1_side_poses") if hasattr(b, "script_module") else __import__("s1_side_poses")
    t = _tmp("draw_")
    old_env = os.environ.get("CUTJIG_DRAW_CACHE")
    os.environ["CUTJIG_DRAW_CACHE"] = str(t)
    spec_path, overlay = b.RECORD_SPECS.get("s1", (SK / "s1_spec.yaml", None))
    files = [spec_path, SK / "s1_side_poses.py"] + ([overlay] if overlay else [])
    mods = (sc, check_stack, vars(b), mod)
    try:
        before = b.patched_callables(mods)
        c = s6_fixtures.s6_live()
        sc.k7(sc.axes_context(c, "section"))   # the Axes holding the groove rows (as GROOVE-Z2 runs it)
        after = b.patched_callables(mods)
        st = b.disk_status("script s1", files, mods=(mod,))
    finally:
        if old_env is None:
            os.environ.pop("CUTJIG_DRAW_CACHE", None)
        else:
            os.environ["CUTJIG_DRAW_CACHE"] = old_env
    new = sorted(set(after) - set(before))
    iss = ([f"K7 left patched {new}"] if new else []) + ([f"disk_status script s1: {st}"] if st.startswith("bypass") else [])
    return _res("DRAW", bool(iss), sc._summ(iss) if iss else f"K7 leaves no module state; disk_status script s1 {st}", len(iss))


# ---------------------------------------------------------------- NEW 3: partial results per run, record lock

def _mini(t, cid="K1-Z"):
    mp = t / "manifest.yaml"
    mp.write_text(yaml.safe_dump({"controls": [dict(_man()[cid])]}, sort_keys=False), encoding="utf-8")

    def out_path(name, wip=True):
        q = t / "wip" / name
        q.parent.mkdir(parents=True, exist_ok=True)
        return q
    return mp, out_path


def sel_z3_partial_per_run():
    """SEL-Z3 (Software Engineer NEW 3): two --only runs in one process, back to back (same second, same pid), write two
    partial results files, each named in its console line; check_sketch.run_id gives two ids."""
    t = _tmp("sel_")
    mp, out_path = _mini(t)
    saved = (cs.MANIFEST, cs.output_path)
    outs = []
    try:
        cs.MANIFEST, cs.output_path = mp, out_path
        for _ in range(2):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                cs.controls(argparse.Namespace(only="K1-Z", manifest=None, jobs=1))
            outs.append(buf.getvalue())
    finally:
        cs.MANIFEST, cs.output_path = saved
    d = t / "wip" / Path(cs.CONTROLS_PARTIAL).parent
    files = sorted(q.name for q in d.glob(Path(cs.CONTROLS_PARTIAL).stem + "*.json")) if d.is_dir() else []
    named = sum(any(f in o for f in files) for o in outs)
    iss = []
    if len(files) != 2:
        iss.append(f"{len(files)} partial file(s) for two runs: {files}")
    if named != 2:
        iss.append(f"{named} of 2 console lines name their file")
    return _res("SEL", bool(iss), sc._summ(iss) if iss else f"two runs, two partial files {files}", len(iss))


def acc_b4_record_lock():
    """ACC-B4 (Software Engineer NEW 3): a record run (the live-manifest route, no --only) with the record lock held by a
    live process (this one) is refused: exit 1, "locked by pid", no results file written."""
    t = _tmp("lock_")
    mp, out_path = _mini(t)
    rec = t / "wip" / cs.CONTROLS_RESULTS
    rec.parent.mkdir(parents=True, exist_ok=True)
    lock = Path(str(rec) + ".lock")
    lock.write_text(str(os.getpid()), encoding="utf-8")
    saved = (cs.MANIFEST, cs.output_path)
    buf = io.StringIO()
    try:
        cs.MANIFEST, cs.output_path = mp, out_path
        with contextlib.redirect_stdout(buf):
            rc = cs.controls(argparse.Namespace(only=None, manifest=None, jobs=1))
    finally:
        cs.MANIFEST, cs.output_path = saved
        lock.unlink(missing_ok=True)
    out = buf.getvalue().strip().splitlines()
    fired = rc == 1 and not rec.is_file() and any("locked by pid" in ln for ln in out)
    return _res("ACC", fired, f"record run with the lock held: exit {rc}; {out[-1] if out else ''}; results written {rec.is_file()}",
                1 if fired else 0)


# ---------------------------------------------------------------- FIX 2 (b): the K7 groove measure branch

def groove_b3():
    """GROOVE-B3 (Software Engineer FIX 2 (b)): v_insert drawn 8.0 low on both sides (its V pieces kept non-convex): K7
    measures v_insert|race as the simple polygon it is (pair_measure_nonconvex) and reads the pair open at 3.130 mm, both
    directions. With the groove branch deleted K7 refuses the piece ("non-convex piece in ... split it in the spec")."""
    import s6_fixtures as f6

    def m(fig, ax, P, spec, stack, pid):
        for a in list(sc.tagged(ax[f6.MAIN])["v_insert"]):
            a.set_xy([(x, z - 8.0) for x, z in a.get_xy()])
    c = f6.s6_ctx(mutate=m)
    iss = f6._k_section("K7", c, pick=lambda t: "v_insert|race" in t or "race|v_insert" in t)
    return f6._hres("GROOVE", iss, "v_insert|race clean")


# ---------------------------------------------------------------- FIX 2 (c): S6-VERD issue identity

def s6_verd_b2():
    """S6-VERD-B2 (Software Engineer FIX 2 (c)): drill_bevel|support_box_c g_min 10 raised to 20 in the spec (heel to the
    inner plate reads 10.51): one new K7 issue inside K7, whose verdict stays "fail"; S6-VERD names it."""
    import s6_fixtures as f6

    def mut(sp):
        r = next(r for r in sp["features"] if r["id"] == "drill_bevel")
        next(n for n in r["neighbours"] if n["id"] == "support_box_c")["g_min"] = 20
    return f6.s6_verdicts(f6.s6_ctx(spec_mut=mut))


# ---------------------------------------------------------------- shared helpers (S3, S6 K issues per Axes)

def _issues(cid, ctx, aid=None):
    """Every issue of K check cid on ctx, per Axes (unshortened), as S6-VERD lists them."""
    import s6_fixtures as f6
    old = sc._summ
    sc._summ = lambda issues, n=6: " ;; ".join(map(str, issues))
    try:
        r = (sc.CHECKS[cid] if aid is None else {"K5": sc.k5, "K7": sc.k7, "K8": sc.k8, "K9": sc.k9}[cid])(
            ctx if aid is None else sc.axes_context(ctx, aid))
    finally:
        sc._summ = old
    return [] if r["result"] == "pass" else f6.verd_issue_list(r["reason"])


def _pick(iss, *subs):
    return [t for t in iss if any(s in t for s in subs)]


# ---------------------------------------------------------------- Designer N1 / V4: body_axes (S3 home switch c)

def _s3():
    import s3_fixtures
    return s3_fixtures


HS = ("home_switch_c", "home switch c")


def bodyax_z():
    """BODYAX-Z (Designer 1.5 (c) re-check N1): the S3 fixture from the live spec: home_switch_c draws its lever in the
    section and its body in the inset only (body_axes [inset_plan]); the body is listed not_drawn omit: hidden (body_of)
    and every sample of the entry is hidden; K5 to K9 read no issue on home_switch_c, its lever or its entries."""
    c = _s3().s3_ctx()
    fig = next(iter(c.figs.values()))
    main, ins = _s3()._axes(fig, "section"), _s3()._axes(fig, "inset_plan")
    iss = [t for k in ("K5", "K6", "K7", "K8", "K9") for t in _pick(_issues(k, c), *HS)]
    if "home_switch_c" in sc.tagged(main):
        iss.append("home_switch_c body drawn in the section")
    if "home_switch_c:lever" not in sc.tagged(main):
        iss.append("home_switch_c lever not drawn in the section")
    if "home_switch_c" not in sc.tagged(ins):
        iss.append("home_switch_c body not drawn in the inset")
    return _res("BODYAX", bool(iss), sc._summ(iss) if iss else "lever in the section, body in the inset, body entry hidden", len(iss))


def _body_entry(sp):
    return next(e for e in sp["not_drawn"] if e.get("body_of") == "home_switch_c")


def bodyax_b1():
    """BODYAX-B1 (N1 premise): the body_of entry removed from not_drawn: K9 names the body_axes premise."""
    c = _s3().s3_ctx(spec_mut=lambda sp: sp["not_drawn"].remove(_body_entry(sp)))
    iss = _pick(_issues("K9", c), "body_axes premise")
    return _res("BODYAX", bool(iss), sc._summ(iss) if iss else "no body_axes premise issue", len(iss))


def bodyax_b2():
    """BODYAX-B2 (N1, V4: the hidden entry is judged): the body entry stretched over the lever span (r out to
    liftsync.lever_r_tip, z down to the ring top at park + the lever free gap): the samples below the sleeve bottom are
    in the open, and K8 fires (h3)."""
    def m(sp):
        e = _body_entry(sp)
        e["r"][1] = "liftsync.lever_r_tip"
        e["z"][0] = "park_tip + ring.position_above_tip + ring.thickness + liftsync.lever_free_gap"
    c = _s3().s3_ctx(spec_mut=m)
    iss = _pick(_issues("K8", c), "not_drawn 'home switch c body' hidden")
    return _res("BODYAX", bool(iss), sc._summ(iss) if iss else "no K8 issue on the body entry", len(iss))


def bodyax_b3():
    """BODYAX-B3 (N1): body_axes kept, the body drawn in the section anyway (the plant draws a 6 x 13 rectangle under
    home_switch_c at its spec place): K9 names the body drawn in an Axes its body_axes leave out."""
    from matplotlib.patches import Rectangle

    def m(fig, ax, axi, *a):
        sc.draw("home_switch_c", Rectangle((-210.0, 1892.5), 20.0, 13.0, fill=False), ax)
    c = _s3().s3_ctx(mutate=m)
    iss = _pick(_issues("K9", c), "body drawn in an Axes its body_axes leave out")
    return _res("BODYAX", bool(iss), sc._summ(iss) if iss else "no K9 issue", len(iss))


# ---------------------------------------------------------------- Designer V7 / R1: stand-in strut admission (pending co-sign)

STRUTS = ("hanger_90_30", "hanger_90_150", "hanger_210_150", "hanger_210_270", "hanger_330_270", "hanger_330_30")


def _k5_full(c):
    return _pick(_issues("K5", c, "section_full"), *STRUTS)


def k5si_z():
    """K5SI-Z (Designer 1.5 (c) re-check R1, pending the Topologist's co-sign): the six stand-in struts drawn as their
    node-to-node centrelines in section_full under stand_in {callout_hanger}: K5 reads no strut issue."""
    import s6_fixtures as f6
    iss = _k5_full(f6.s6_live())
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "stand-in centrelines admitted (callout_hanger)", len(iss))


def k5si_b1():
    """K5SI-B1 (R1): stand_in dropped on hanger_210_270: its Line2D is a part row without area (TP1.1-9). 1.5 (d) P6c:
    re-planted from hanger_90_150, the callout_hanger target (dropping it there also leaves the callout leading to no
    stand-in, a second firing)."""
    import s6_fixtures as f6
    c = f6.s6_ctx(spec_mut=lambda sp: next(r for r in sp["features"] if r["id"] == "hanger_210_270").pop("stand_in"))
    iss = _k5_full(c)
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "no strut issue", len(iss))


def k5si_b2():
    """K5SI-B2 (R1 premise): callout_hanger removed from the spec: no callout in section_full leads to a stand-in strut;
    all six centrelines fail."""
    import s6_fixtures as f6
    c = f6.s6_ctx(spec_mut=lambda sp: sp.__setitem__("features", [r for r in sp["features"] if r["id"] != "callout_hanger"]))
    iss = _k5_full(c)
    return _res("K5SI", bool(iss), sc._summ(iss) if iss else "no strut issue", len(iss))


# ---------------------------------------------------------------- Topologist N1: K5 reflected-frame guard

def k5ref_z():
    """K5REF-Z (Topologist 1.5 (c) re-check N1): CHECKS["K5"] (per Axes) on the faithful S6 reads no 'not reflected' issue."""
    import s6_fixtures as f6
    iss = _pick(_issues("K5", f6.s6_live()), "not reflected")
    return _res("K5REF", bool(iss), sc._summ(iss) if iss else "every section sub-context reflected", len(iss))


def k5ref_b():
    """K5REF-B (N1): sketch_common.k5 called unsplit on the S6 context (stack not reflected): one issue, 'section record
    not reflected' (48 axis issues on the pre-P5f2 code, Topologist p5rt k5a.py)."""
    import s6_fixtures as f6
    r = sc.k5(f6.s6_live())
    return _res("K5REF", r["result"] != "pass", r["reason"], r.get("n_issues") or 0)


# ---------------------------------------------------------------- Systems Engineer FIX 4 (a, b paths) and FIX 1 (F2 stud, Designer V1)

def s6_4_b6():
    """S6-4-B6 (Systems Engineer 1.5 (c) re-check FIX 4, class repeat on the a, b paths): the S3 record without the K7 pair
    anchor_bearing_c|screw_c: the weight chain's c link and both SYM parallels (screw_a|anchor_bearing_a,
    screw_b|anchor_bearing_b) are uncertified. On the pre-P5f2 spec the a, b links read the cover face and stay closed."""
    import s6_fixtures as f6
    return f6.fx_s6_6_b4()


def s6_7_b6():
    """S6-7-B6 (Designer V1, Systems Engineer FIX 1): roller_stud_c not drawn: the lateral chain's roller_c|roller_stud_c
    and roller_stud_c|roller_carrier_c links are uncertified."""
    import s6_fixtures as f6
    return f6.s6_ctx(skip=("roller_stud_c",))


# ---------------------------------------------------------------- Software Engineer re-check FIX 7: S3 leader plants
# re-planted by construction on the drawing of record (K4-B68, B69, B83 read r9 drawing defects on the retired rows
# drill_top_block, motor23_c / pinion_c as drawn at r9; on the 1.5 spec those parts moved and the defects are gone)

def _s15():
    import step15_fixtures
    return step15_fixtures


def _leader(ax, rid):
    """(anchor, text) of the label:<rid> annotation in data coordinates."""
    t = next(x for x in ax.texts if x.get_gid() == f"label:{rid}")
    return tuple(t.xy), tuple(t.get_position())


def _move_to(art, cx, cy, w=None, h=None):
    """Rectangle art re-centred on (cx, cy), optionally resized."""
    w = art.get_width() if w is None else w
    h = art.get_height() if h is None else h
    art.set_xy((cx - w / 2, cy - h / 2))
    art.set_width(w)
    art.set_height(h)


def _np_s3(mut, clause, row):
    s15 = _s15()
    c = s15._live_draw("s3")
    ax = sc.real_figure(next(iter(c.figs.values()))).axes[0]
    mut(ax)
    sel = s15._np_select(s15._np_issues(c, "section"), clause, row)
    return _res("K4", bool(sel), sc._summ(sel) if sel else f"no K4 {clause} firing on {row}", len(sel))


def k4_b68_n3_back_cap():
    """K4-B68 (re-planted, successor of drill_top_block): one back_cap cut piece moved so the "S3-2 span" (span_lt) leader
    runs inside it, 1.0 below its top face, along 40 % of the leader's length (K4 n3)."""
    def mut(ax):
        (x0, y0), (x1, y1) = _leader(ax, "span_lt")
        piece = sc.tagged(ax)["back_cap"][4]
        L = abs(x1 - x0) * 0.4
        _move_to(piece, (x0 + x1) / 2, (y0 + y1) / 2 + 1.0 - 6.0, w=L, h=12.0)
    return _np_s3(mut, "n3", "span_lt")


def k4_b69_o_motor23():
    """K4-B69 (re-planted): motor23_c moved onto the middle of the "compression per screw" (load_comp_c) leader and raised
    to zorder 200: the leader runs under it (K4 o)."""
    def mut(ax):
        (x0, y0), (x1, y1) = _leader(ax, "load_comp_c")
        for a in sc.tagged(ax).get("motor23_c", []):
            _move_to(a, (x0 + x1) / 2, (y0 + y1) / 2)
            a.set_zorder(200)
    return _np_s3(mut, "o", "load_comp_c")


def k4_b83_o2_motor23_pinion():
    """K4-B83 (re-planted): motor23_c (grey fill) moved onto the load_comp_c leader at 1/3 of its length and pinion_c
    ('++' hatch) at 2/3, both below the leader: it runs over the fill and along the hatch (K4 o2, 2 issues)."""
    def mut(ax):
        (x0, y0), (x1, y1) = _leader(ax, "load_comp_c")
        for rid, f in (("motor23_c", 1 / 3), ("pinion_c", 2 / 3)):
            for a in sc.tagged(ax).get(rid, [])[:1]:
                if hasattr(a, "set_width"):
                    _move_to(a, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)
                else:
                    xy = a.get_xy()
                    cx, cy = sum(p[0] for p in xy) / len(xy), sum(p[1] for p in xy) / len(xy)
                    a.set_xy([(p[0] - cx + x0 + (x1 - x0) * f, p[1] - cy + y0 + (y1 - y0) * f) for p in xy])
    return _np_s3(mut, "o2", "load_comp_c")
