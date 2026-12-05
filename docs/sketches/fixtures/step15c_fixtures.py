"""Harness controls registered at 1.5 (c) (research/sean/cr_scratch/step1.5_engineer_redfirst.md section 0, the conditional
signatures): the chain continuity lint (LINT-Z, LINT-B1 to B4, Systems Engineer P2f2 sign-off; replica of the P2f2
scratch fixture p2f2/work/lint_zb.py on the live spec), the overlay duplicate-key lint (DUPKEY-Z, DUPKEY-B, Loftsman P2f2
N1) and the K7 swept plan case on the S6 inset struts (N1-Z, N1-B, Designer P2f2 sign-off, N1 rule). Each fixture returns
a check result (harness control form, as H1 / H5)."""
import copy
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SK = HERE.parent
for p in (str(SK), str(HERE)):
    if p not in sys.path:
        sys.path.insert(0, p)
import sketch_common as sc  # noqa: E402
from sketch_loader import Params, load_spec  # noqa: E402

S6_SPEC = SK / "s6_spec.yaml"


def _res(cid, issues, ok_text):
    return {"id": cid, "result": "pass" if not issues else "fail", "reason": sc._summ(issues) if issues else ok_text,
            "measured": len(issues), "threshold": 0, "n_issues": len(issues)}


def _checks_s6():
    import importlib
    return importlib.import_module("checks_s6")


# ---------------------------------------------------------------- continuity lint

def _drop(spec, ch, pred):
    """Copy of spec with the links of chain ch matching pred removed; a predicate that matches no link raises (2.L L9,
    Software Engineer 2.L FIX 7 (b): a dead plant errors and cannot pass silently)."""
    s = copy.deepcopy(spec)
    keep = [l for l in s["chains"][ch] if not pred(l)]
    if len(keep) == len(s["chains"][ch]):
        raise ValueError(f"_drop: no link of chain {ch} matches the plant predicate")
    s["chains"][ch] = keep
    return s


def _lint(spec):
    return _res("LINT", _checks_s6().chain_spec_issues(spec), "chain lint: 0 issues")


def lint_z():
    """LINT-Z: the live S6 spec: chain_spec_issues (with chain_continuity_issues) reads 0."""
    return _lint(load_spec(S6_SPEC))


def lint_b1():
    """LINT-B1: weight parallel screw_a starts at nut_housing_a (ring|nut_housing_a removed)."""
    return _lint(_drop(load_spec(S6_SPEC), "weight", lambda l: l["pair"] == ["ring", "nut_housing_a"]))


def lint_b2():
    """LINT-B2: lateral core routes stop at the core (core_750|drill_head, core_100|drill_head removed)."""
    return _lint(_drop(load_spec(S6_SPEC), "lateral", lambda l: l["pair"] in (["core_750", "drill_head"], ["core_100", "drill_head"])))


def lint_b3():
    """LINT-B3: lateral moment branch stops one link short of ground (its to-ground link and closes_on removed; the anchor
    segment is four S3 record links since the 1.5 (c) fix pass, Systems Engineer FIX 4). 2.L L9 (Software Engineer 2.L
    FIX 7 (a)): the to-ground link is read from the spec, the moment-branch link whose pair[1] is the branch's closes_on
    (foot_bolt_c|base_frame since the 2.R R1 foot chain)."""
    sp = load_spec(S6_SPEC)
    ground = next(l.get("closes_on") for l in sp["chains"]["lateral"] if l.get("branch") == "moment" and l.get("closes_on"))
    s = _drop(sp, "lateral", lambda l: l.get("branch") == "moment" and l["pair"][1] == ground)
    for l in s["chains"]["lateral"]:
        if l.get("branch") == "moment":
            l.pop("closes_on", None)
    return _lint(s)


def lint_b4():
    """LINT-B4: lateral force branch without closes_on (the chain does not return to its first member)."""
    s = copy.deepcopy(load_spec(S6_SPEC))
    for l in s["chains"]["lateral"]:
        if l.get("branch") == "force":
            l.pop("closes_on", None)
    return _lint(s)


# ---------------------------------------------------------------- duplicate-key lint (K2)

TRIPLE = ('  member_E: {value: 69000, unit: "N/mm2", source: "restored duplicate (DUPKEY-B)", status: ASSUMED}\n'
          '  member_I_designer: {value: 260000, unit: "mm4", source: "restored duplicate (DUPKEY-B)", status: ASSUMED}\n'
          '  member_I: {value: 300000, unit: "mm4", source: "restored duplicate (DUPKEY-B)", status: ASSUMED}\n')


def _k2_text(text):
    import builders
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "proposed_params.yaml"
        p.write_bytes(text.encode("utf-8"))
        P = Params(overlay_path=p)
    ctx = sc.Ctx(P=P, spec=load_spec(SK / "s6_spec.yaml"), overlay_path=p)
    return ctx


def dupkey_z():
    """DUPKEY-Z: K2 on a byte copy of the live overlay (no key written twice in one mapping) and the live S6 spec."""
    return _k2_text((SK / "proposed_params.yaml").read_text(encoding="utf-8"))


def dupkey_b():
    """DUPKEY-B: the frame_upper triple deleted at P2f2 restored after frame_upper.top_tie_clear (member_E 69000,
    member_I_designer, member_I 300000 written twice): K2 names the three duplicates."""
    t = (SK / "proposed_params.yaml").read_text(encoding="utf-8")
    m = re.search(r"\n  top_tie_clear: \{.*\n", t)
    return _k2_text(t[:m.end()] + TRIPLE + t[m.end():])


# ---------------------------------------------------------------- K7 swept plan case on the S6 inset struts (N1)

FIXED = ("liftmotor_a", "liftmotor_b", "liftmotor_c", "anchor_a", "anchor_b", "anchor_c", "descent_arm", "descent_stop_post", "descent_stop")


def _n1(ctx):
    ic = sc.axes_context(ctx, "inset_plan")
    r = sc.k7(ic)
    f = r.get("test_fields") or sc.K7_TEST_FIELDS
    tests = [dict(zip(f, t)) for t in r.get("tests") or []]
    mine = [d for d in tests if d["pair"].startswith("hanger_") and d["pair"].split("|")[1] in FIXED]
    bad = [f"{d['pose']}/{d['pair']} {d['state']} {d['distance']:.2f} against g_min 10" for d in mine
           if d["class"] == "G" and "short" in str(d["state"])]
    sw = [d for d in mine if str(d["pose"]).startswith("swept")]
    least = min((d["distance"] for d in sw), default=None)
    return _res("N1", bad, f"K7 inset: {len(mine)} strut / fixed-row tests ({len(sw)} swept), least swept {least:.2f} against g_min 10")


def n1_z():
    """N1-Z: the S6 inset drawn faithfully (bottom nodes r 140): every strut / fixed-row G test of K7, single poses and
    the swept capture_end..park entries, at least 10 (least 14.23 swept)."""
    import s6_fixtures as F
    return _n1(F.s6_live())


def n1_b():
    """N1-B: bottom nodes at r 145 (hanger.bottom_node_r): K7 reads the six strut / lift-motor pairs short (9.39 to
    9.40) at capture_end and in the swept entries."""
    import s6_fixtures as F
    return _n1(F.s6_ctx(values={"hanger.bottom_node_r": 145.0}, records=False))


# ---------------------------------------------------------------- K8 azimuth with an arithmetic expr (S3 home switches)

def _k8_inset(ctx):
    r = sc.CHECKS["K8"](sc.axes_context(ctx, "inset_plan"))
    return {"id": "K8AZ", "result": r["result"], "reason": r["reason"], "measured": r.get("measured"), "threshold": r.get("threshold"),
            "n_issues": r.get("n_issues")}


def k8az_z():
    """K8AZ-Z: the S3 inset drawn faithfully; the home-switch azimuth senses read the expression
    'jackscrew.angle[k] + liftsync.switch_theta_offset' (Designer P2 re-check R2; sketch_common._key_index, 1.5 (c)):
    every inset predicate holds (the pre-change K8 raised AttributeError on the expression)."""
    import s3_fixtures as F
    return _k8_inset(F.s3_fixed())


def k8az_b():
    """K8AZ-B: home_switch_c placed at the screw azimuth (jackscrew.angle[2], offset dropped) against the sense
    expression with the offset: K8 reads the azimuth off by 11 deg."""
    import s3_fixtures as F

    def mut(sp):
        r = next(r for r in sp["features"] if r["id"] == "home_switch_c")
        r["place"]["theta"] = "jackscrew.angle[2]"
    return _k8_inset(F.s3_ctx(spec_mut=mut))


# ---------------------------------------------------------------- 1.5 (c) fix pass (step1.5_engineer_redfirst_fixes.md)

def lint_b5():
    """LINT-B5 (Systems Engineer 1.5 (c) FIX 5): torque core_750|collet kind declared with an S3 record certifier."""
    s = copy.deepcopy(load_spec(S6_SPEC))
    lk = next(l for l in s["chains"]["torque"] if l["pair"] == ["core_750", "collet"])
    lk["certifiers"] = ["S3 record core_750|collet"]
    return _lint(s)


def lint_b6():
    """LINT-B6 (Topologist 1.5 (c) TP1.5c-6, -7): the pre-fix weight link back_cap|drill_flange (face, upper drill_flange)
    in place of back_cap|flange_bolts + flange_bolts|drill_flange: the upper is not the load-side member."""
    s = copy.deepcopy(load_spec(S6_SPEC))
    w = s["chains"]["weight"]
    i = next(k for k, l in enumerate(w) if l["pair"] == ["back_cap", "flange_bolts"])
    w[i:i + 2] = [{"pair": ["back_cap", "drill_flange"], "kind": "face", "face": {"z": "tip + drill.cap_top_above_tip", "upper": "drill_flange"},
                   "certifiers": ["S6 back_cap|drill_flange"]}]
    return _lint(s)


def lint_b7():
    """LINT-B7 (TP1.5c-6): the weight face link support_box_c|ring_lobe_c without face.upper."""
    s = copy.deepcopy(load_spec(S6_SPEC))
    next(l for l in s["chains"]["weight"] if l["pair"] == ["support_box_c", "ring_lobe_c"])["face"].pop("upper")
    return _lint(s)


def dupkey_b2():
    """DUPKEY-B2 (Software Engineer FIX 3): a byte copy of s6_spec.yaml with a second `section:` key on the v_insert row:
    K2 names it as an s6_spec.yaml duplicate key."""
    t = S6_SPEC.read_text(encoding="utf-8")
    i = t.index("  - id: v_insert")
    j = t.index("    section_poly:", i)
    t = t[:j] + "    section: [race.v_insert_r_in, race.v_insert_r_out]\n" + t[j:]
    d = Path(tempfile.mkdtemp(prefix="dupkey_"))
    try:
        q = d / "s6_spec.yaml"
        q.write_text(t, encoding="utf-8")
        sp = load_spec(q)
    finally:
        import shutil
        shutil.rmtree(d, ignore_errors=True)
    return sc.Ctx(P=Params(), spec=sp)


def dupkey_b3():
    """DUPKEY-B3 (Software Engineer FIX 3): a byte copy of params.yaml with its first top-level key's first leaf written
    twice: K2 names it as a params.yaml duplicate key."""
    from sketch_loader import default_params_path
    src = default_params_path()
    lines = src.read_text(encoding="utf-8").split("\n")
    k = next(i for i, l in enumerate(lines) if l.startswith("  ") and not l.startswith("   ") and ":" in l and not l.strip().startswith("#"))
    lines.insert(k + 1, lines[k])
    d = Path(tempfile.mkdtemp(prefix="dupkey_"))
    try:
        q = d / "params.yaml"
        q.write_text("\n".join(lines), encoding="utf-8")
        P = Params(params_path=q)
    finally:
        import shutil
        shutil.rmtree(d, ignore_errors=True)
    return sc.Ctx(P=P, spec=load_spec(S6_SPEC))
