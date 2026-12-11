"""Step 8.75 P-1 parity suite: each converted PartDesign FCStd matches its parts_cache/step8/<part>.json record within 0.1 %.
Pure python on JSON; pytest never launches FreeCAD. Inputs: parts_cache/step8/*.json (the record) and results/probes/step8_fcstd.json
(tests/probes/probe_step8_fcstd.py under freecadcmd, read-only on every FCStd). Controls read step8_fcstd_controls.json (in the controls folder)
(tests/probes/make_step8_fcstd_controls.py, built under freecadcmd at test time into STEP8_FCSTD_CTRL or a fresh folder under the temp root; the controls JSON is written there too, the tree stays clean).

Rows (every message starts "part <id>" or "control <id>")
FP-1 parts_cache/step8/<part>.FCStd exists                                          (per part design)
FP-2 every JSON instance id has an object with that Label                           (per part design)
FP-3 object is a PartDesign::Body or an App::Link to one; a proxy part (PROXY_PARTS) must be a Part::Feature   (per instance)
FP-4 a Body (or the linked Body) has at least one feature and a Tip                 (per instance)
FP-5 volume within 0.1 % of the JSON volume_mm3                                      (per instance)
FP-6 each bbox value within 0.1 % of the JSON extent on its axis plus 0.01 mm       (per instance)
FP-7 isValid, solid count equals the JSON solids, every shell closed, one shell per solid, every solid volume positive (outward faces) (per instance)
FP-8 the probe file is newer than every FCStd it reports                             (one test)
FP-9 symmetric difference |STEP xor FCStd| / |STEP| <= 1e-5; centre of mass and bbox minimum within 1e-3 mm of the STEP instance (per instance)
FP-10 feature direction: every Pad, Pocket, Hole has Reversed False, Midplane False, its changed solid on the nominal side of the sketch plane
      (Pad +n, Pocket and Hole -n for the global sketch normal n) and dV of the nominal sign                                  (per instance)
FP-12 every Revolution ReferenceAxis, read from the saved file, is a named axis (V_Axis, H_Axis, N_Axis): a bare "Axis" lost its ordinal on save (per instance)
FP-11 every sketch has DoF 0 after solve()                                                                                    (per instance)
Probe path: env STEP8_FCSTD_PROBE (default results/probes/step8_fcstd.json), so parallel batch agents probe into their own files
(freecadcmd tests/probes/probe_step8_fcstd.py with STEP8_FCSTD_OUT=<file>; STEP8_FCSTD_STEP names the STEP folder, default output/step8).
Controls built at test time (ctrl_pf_*: known-bad planted shapes; no D: path): reversed pad of equal volume, body rotated 180 deg about the z axis,
flipped notch, deleted hole, 0.5 mm sketch-offset shift; the xor fires on each (probe row FP-9 and common.preflight_check); the unedited body reads xor 0;
FP-10 fires on a Reversed Pad; preflight causes: params changed / FCStd edited / both (params edit cancelled by an FCStd edit).
Controls (Key Principle 9): ctrl_zero passes FP-1..FP-7; ctrl_nofile fires FP-1, ctrl_missing FP-2, ctrl_type and ctrl_badlink FP-3,
ctrl_nofeat FP-4, ctrl_vol FP-5, ctrl_bbox FP-6, ctrl_solids FP-7; ctrl_link and the allowlist pass FP-3; a stale probe file fires FP-8."""
import json
import os
import pathlib

import pytest

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
META_DIR = ROOT / "parts_cache" / "step8"
PROBE = pathlib.Path(os.environ.get("STEP8_FCSTD_PROBE") or ROOT / "results" / "probes" / "step8_fcstd.json")
CTRL = None             # set by build_controls(): <controls folder>/step8_fcstd_controls.json
SENTINEL = "STEP8_FCSTD_PROBE_OK"
REL_TOL = 1e-3          # 0.1 %
BBOX_ABS = 0.01         # mm
XOR_TOL = 1e-5          # FP-9: (|STEP minus FCStd| + |FCStd minus STEP|) / |STEP|
POS_TOL = 1e-3          # FP-9: centre of mass and bbox minimum, mm
# Proxy rule (Step 8.75 B7, supplements/llm_plm_cad.md 2.5 case 1, manager table B7): the two fastener-head parts are frozen proxy solids, stored as one
# Part::Feature per instance and no PartDesign::Body. Rows that read a Body (FP-4 feature tree and Tip, FP-10 feature direction, FP-11 sketch DoF,
# FP-12 revolution axis) have nothing to read there and are skipped by rule for a proxy part. Rows that read the shape (FP-1, 2, 5, 6, 7, 9) apply in full,
# FP-3 requires Part::Feature, and a head missing from the FCStd fails FP-2. is_proxy() also accepts the control parts named ctrl_proxy_*.
PROXY_PARTS = ("fastener_heads", "fastener_heads_mov")
ALLOW_FEATURE = PROXY_PARTS
BODY_ROWS_SKIPPED_FOR_PROXY = ("FP-4", "FP-10", "FP-11", "FP-12")


def is_proxy(pid):
    return pid in PROXY_PARTS or pid.startswith("ctrl_proxy")
BODY, LINK, FEAT = "PartDesign::Body", "App::Link", "Part::Feature"


def meta(path=META_DIR):
    out = {}
    for jp in sorted(path.glob("*.json")):
        out[jp.stem] = json.loads(jp.read_text(encoding="utf-8")).get("instances", [])
    return out


def load_probe(path):
    if not path.is_file():
        return None
    d = json.loads(path.read_text(encoding="utf-8"))
    return d if d.get("sentinel") == SENTINEL else None


def pent(probe, pid):
    return (probe or {}).get("parts", {}).get(pid)


# ------------------------------------------------------------------ comparison functions (shared by the cases and the controls)
def fp1(pid, probe):
    if probe is None:
        return [f"part {pid}: FP-1 probe results/probes/step8_fcstd.json missing or without sentinel {SENTINEL}"]
    e = pent(probe, pid)
    if e is None or not e.get("exists"):
        return [f"part {pid}: FP-1 FCStd MISSING (parts_cache/step8/{pid}.FCStd)"]
    return []


def inst(probe, pid, iid):
    e = pent(probe, pid)
    if e is None or not e.get("exists"):
        return None
    r = e["instances"].get(iid)
    return r if r and r.get("found") else None


def fp2(pid, ids, probe):
    if fp1(pid, probe):
        return [f"part {pid}: FP-2 FCStd MISSING"]
    return [f"part {pid}/{i}: FP-2 no object with Label {i!r}" for i in ids if inst(probe, pid, i) is None]


def fp3(pid, iid, probe):
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-3 object ABSENT"]
    t = r["type"]
    if is_proxy(pid):
        return [] if t == FEAT else [f"part {pid}/{iid}: FP-3 proxy part must be a Part::Feature compound (no Body), found {t}"]
    if t == BODY:
        return []
    if t == LINK:
        return [] if r.get("linked_type") == BODY else [f"part {pid}/{iid}: FP-3 App::Link to {r.get('linked_type')}, not a PartDesign::Body"]
    if t == FEAT and pid in ALLOW_FEATURE:
        return []
    return [f"part {pid}/{iid}: FP-3 type {t} not allowed (Body, Link to Body" + (", or Part::Feature for " + "/".join(ALLOW_FEATURE) if t == FEAT else "") + ")"]


def fp4(pid, iid, probe):
    if is_proxy(pid):
        return []                      # skipped by the proxy rule (module header)
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-4 object ABSENT"]
    if r["type"] == FEAT:
        return []                      # allowlisted proxies have no feature tree; FP-3 decides whether the type is allowed
    if r.get("n_features") is None:
        return [f"part {pid}/{iid}: FP-4 no Body to read a feature tree from"]
    errs = []
    if r["n_features"] < 1:
        errs.append(f"part {pid}/{iid}: FP-4 Body has no feature")
    if not r.get("tip"):
        errs.append(f"part {pid}/{iid}: FP-4 Body has no Tip")
    return errs


def fp5(pid, iid, rec, probe):
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-5 object ABSENT"]
    v, j = r.get("volume"), rec["volume_mm3"]
    if v is None:
        return [f"part {pid}/{iid}: FP-5 no shape"]
    if abs(v - j) > REL_TOL * abs(j):
        return [f"part {pid}/{iid}: FP-5 volume {v:.3f} vs JSON {j:.3f} ({100 * (v - j) / j:+.3f} %, limit 0.1 %)"]
    return []


def fp6(pid, iid, rec, probe):
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-6 object ABSENT"]
    b, j = r.get("bbox"), rec["bbox"]
    if b is None:
        return [f"part {pid}/{iid}: FP-6 no shape"]
    errs = []
    for k, nm in enumerate(("xmin", "ymin", "zmin", "xmax", "ymax", "zmax")):
        ext = j[k % 3 + 3] - j[k % 3]
        lim = REL_TOL * abs(ext) + BBOX_ABS
        if abs(b[k] - j[k]) > lim:
            errs.append(f"part {pid}/{iid}: FP-6 bbox {nm} {b[k]:.3f} vs JSON {j[k]:.3f} (off {b[k] - j[k]:+.3f}, limit {lim:.3f})")
    return errs


def fp7(pid, iid, rec, probe):
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-7 object ABSENT"]
    errs = []
    if not r.get("valid"):
        errs.append(f"part {pid}/{iid}: FP-7 shape not valid")
    if r.get("solids") != rec["solids"]:
        errs.append(f"part {pid}/{iid}: FP-7 solids {r.get('solids')} vs JSON {rec['solids']}")
    if not r.get("closed"):
        errs.append(f"part {pid}/{iid}: FP-7 open shell")
    if r.get("shells") != r.get("solids"):
        errs.append(f"part {pid}/{iid}: FP-7 shells {r.get('shells')} vs solids {r.get('solids')}")
    if not r.get("solids_positive"):
        errs.append(f"part {pid}/{iid}: FP-7 solid volume not positive (inward faces)")
    return errs


def fp8(probe_path, probe):
    if probe is None:
        return [f"FP-8 probe {probe_path} missing or without sentinel"]
    pm = probe_path.stat().st_mtime
    return [f"FP-8 stale probe: {pid}.FCStd mtime {os.path.getmtime(e['fcstd']):.0f} newer than probe {pm:.0f}"
            for pid, e in probe["parts"].items() if e.get("exists") and os.path.exists(e["fcstd"]) and os.path.getmtime(e["fcstd"]) > pm]


def fp9(pid, iid, probe):
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-9 object ABSENT"]
    st = r.get("step") or {}
    if not st.get("found"):
        return [f"part {pid}/{iid}: FP-9 STEP instance MISSING (output/step8/{pid}.step has no solid labelled {iid})"]
    x = st.get("xor") or {}
    if x.get("ratio") is None:
        return [f"part {pid}/{iid}: FP-9 no xor ratio ({st.get('xor_error')})"]
    errs = []
    if x["ratio"] > XOR_TOL:
        errs.append(f"part {pid}/{iid}: FP-9 xor ratio {x['ratio']:.3e} > {XOR_TOL:g} (STEP minus FCStd {x['step_minus_fcstd']:.4g} mm3, FCStd minus STEP {x['fcstd_minus_step']:.4g} mm3)")
    if r.get("com") is None or r.get("bbox_min") is None:
        return errs + [f"part {pid}/{iid}: FP-9 no centre of mass or bbox minimum"]
    dc = max(abs(a - b) for a, b in zip(r["com"], st["com"]))
    if dc > POS_TOL:
        errs.append(f"part {pid}/{iid}: FP-9 centre of mass off by {dc:.4g} mm (limit {POS_TOL:g})")
    dm = max(abs(a - b) for a, b in zip(r["bbox_min"], st["bbox_min"]))
    if dm > POS_TOL:
        errs.append(f"part {pid}/{iid}: FP-9 bbox minimum off by {dm:.4g} mm (limit {POS_TOL:g})")
    return errs


def fp10(pid, iid, probe):
    if is_proxy(pid):
        return []                      # skipped by the proxy rule (module header)
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-10 object ABSENT"]
    if r["type"] != BODY and not (r["type"] == LINK and r.get("linked_type") == BODY):
        return []
    if "features" not in r:
        return [f"part {pid}/{iid}: FP-10 probe has no feature direction record (probe predates 8.75.8c)"]
    errs = []
    for f in r["features"]:
        tag = f"part {pid}/{iid}: FP-10 {f['type']} {f['name']}"
        if f.get("error"):
            errs.append(f"{tag} not evaluated ({f['error']})")
            continue
        if f["reversed"]:
            errs.append(f"{tag} is Reversed (effective direction {[round(v, 3) for v in f['effective_dir']]} against nominal {[round(v, 3) for v in f['nominal_dir']]})")
        if f["midplane"]:
            errs.append(f"{tag} is Midplane")
        if not f["half_space_ok"]:
            errs.append(f"{tag} changed solid is not on the nominal side of its sketch plane (along {f.get('along_min')} to {f.get('along_max')})")
        if not f["dv_sign_ok"]:
            errs.append(f"{tag} volume change {f.get('dv')} has the wrong sign")
    return errs


def fp11(pid, iid, probe):
    if is_proxy(pid):
        return []                      # skipped by the proxy rule (module header)
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-11 object ABSENT"]
    if "sketches" not in r and (r["type"] == BODY or r.get("linked_type") == BODY):
        return [f"part {pid}/{iid}: FP-11 probe has no sketch DoF record"]
    return [f"part {pid}/{iid}: FP-11 sketch {s['name']} has DoF {s['dof']} ({s['geometry']} geometry, {s['constraints']} constraints)"
            for s in r.get("sketches") or [] if s["dof"] != 0]


NAMED_AXES = ("V_Axis", "H_Axis", "N_Axis")


def fp12(pid, iid, probe):
    if is_proxy(pid):
        return []                      # skipped by the proxy rule (module header)
    r = inst(probe, pid, iid)
    if r is None:
        return [f"part {pid}/{iid}: FP-12 object ABSENT"]
    return [f"part {pid}/{iid}: FP-12 Revolution {v['name']} ReferenceAxis {v['axis_subs']} is not a named axis {NAMED_AXES} (the stored token does not survive reload)"
            for v in r.get("revolutions") or [] if not v["axis_subs"] or v["axis_subs"][0] not in NAMED_AXES]


def all_rows(pid, rec, probe):
    iid = rec["id"]
    return fp3(pid, iid, probe) + fp4(pid, iid, probe) + fp5(pid, iid, rec, probe) + fp6(pid, iid, rec, probe) + fp7(pid, iid, rec, probe)


def fail_first(errs):
    assert not errs, f"{len(errs)} error(s); first: {errs[0]}" + ("" if len(errs) == 1 else "\n" + "\n".join(errs[1:6]))


# ------------------------------------------------------------------ cases
META = meta()
PROBED = load_probe(PROBE)
PARTS = list(META)
INST = [(p, r) for p in PARTS for r in META[p]]
INST_IDS = [f"{p}/{r['id']}" for p, r in INST]


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", PARTS)
def test_FP1_fcstd_exists(pid):
    fail_first(fp1(pid, PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", PARTS)
def test_FP2_instance_ids_have_objects(pid):
    fail_first(fp2(pid, [r["id"] for r in META[pid]], PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP3_object_type(pid, rec):
    fail_first(fp3(pid, rec["id"], PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP4_feature_tree_and_tip(pid, rec):
    fail_first(fp4(pid, rec["id"], PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP5_volume(pid, rec):
    fail_first(fp5(pid, rec["id"], rec, PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP6_bbox(pid, rec):
    fail_first(fp6(pid, rec["id"], rec, PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP7_valid_and_solids(pid, rec):
    fail_first(fp7(pid, rec["id"], rec, PROBED))


@H.label("invariant", 4)
def test_FP8_probe_not_stale():
    fail_first(fp8(PROBE, PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP9_symmetric_difference_and_position(pid, rec):
    fail_first(fp9(pid, rec["id"], PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP10_feature_direction(pid, rec):
    fail_first(fp10(pid, rec["id"], PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP11_sketches_fully_constrained(pid, rec):
    fail_first(fp11(pid, rec["id"], PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_FP12_revolution_axis_survives_reload(pid, rec):
    fail_first(fp12(pid, rec["id"], PROBED))


# ------------------------------------------------------------------ controls
CP = None
CTRL_DIR = None
MAKE = ROOT / "tests" / "probes" / "make_step8_fcstd_controls.py"
_BUILT = {}


def build_controls():
    """Build the planted controls under freecadcmd once per session: into STEP8_FCSTD_CTRL if set, else a fresh folder under the temp root (TMP / TEMP,
    removed by ctrl_cleanup). Writes <folder>/step8_fcstd_controls.json and returns (probe, folder); nothing is written under the repo tree."""
    import shutil
    import subprocess
    import tempfile
    global CTRL
    if _BUILT:
        return _BUILT["cp"], _BUILT["dir"]
    named = os.environ.get("STEP8_FCSTD_CTRL")
    if named:
        d = pathlib.Path(named)
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
    else:
        d = pathlib.Path(tempfile.mkdtemp(prefix="step8_fcstd_ctrl_"))
    CTRL = d / "step8_fcstd_controls.json"
    env = dict(os.environ, STEP8_FCSTD_CACHE=str(d), STEP8_FCSTD_STEP=str(d), STEP8_FCSTD_OUT=str(CTRL), PYTHONDONTWRITEBYTECODE="1")
    run = subprocess.run([str(common.freecadcmd_path()), str(MAKE)], cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=900)
    cp = load_probe(CTRL)
    assert cp is not None, f"control build failed (rc {run.returncode}): {(run.stdout + run.stderr)[-1500:]}"
    _BUILT.update(cp=cp, dir=d, remove=not named)
    return cp, d


@pytest.fixture(scope="session", autouse=True)
def ctrl_cleanup():
    yield
    import shutil
    if _BUILT.get("remove") and _BUILT["dir"].exists():
        shutil.rmtree(_BUILT["dir"], ignore_errors=True)


def pfc():
    """Preflight results of the planted controls (written by the controls builder next to the controls)."""
    return json.loads((CTRL_DIR / "preflight_controls.json").read_text(encoding="utf-8"))


def crec(name):
    return json.loads((CTRL_DIR / f"{name}.json").read_text(encoding="utf-8"))["instances"]


def need_ctrl():
    global CP, CTRL_DIR
    CP, CTRL_DIR = build_controls()


@H.label("invariant", 4)
def test_control_zero_passes_FP1_to_FP7():
    need_ctrl()
    errs = fp1("ctrl_zero", CP) + fp2("ctrl_zero", [r["id"] for r in crec("ctrl_zero")], CP)
    for r in crec("ctrl_zero"):
        errs += all_rows("ctrl_zero", r, CP)
    assert errs == []


@H.label("invariant", 4)
def test_control_link_to_body_passes_FP1_to_FP7():
    need_ctrl()
    errs = []
    for r in crec("ctrl_link"):
        errs += all_rows("ctrl_link", r, CP)
    assert errs == []


@H.label("invariant", 4)
def test_control_allowlist_accepts_part_feature():
    need_ctrl()
    assert fp3("ctrl_type", "c_type", CP) != []                     # not allowlisted: fires
    for name in ALLOW_FEATURE:                                      # allowlisted part name: passes
        cp = json.loads(json.dumps(CP))
        cp["parts"][name] = cp["parts"]["ctrl_type"]
        assert fp3(name, "c_type", cp) == [], name


@H.label("invariant", 4)
def test_control_proxy_zero_passes_rows_that_apply_and_skips_body_rows():
    """Zero control: a proxy FCStd with every head present (Part::Feature, no Body) passes FP-1 to FP-7 and the skipped rows return nothing."""
    need_ctrl()
    ids = [r["id"] for r in crec("ctrl_proxy_zero")]
    errs = fp1("ctrl_proxy_zero", CP) + fp2("ctrl_proxy_zero", ids, CP)
    for r in crec("ctrl_proxy_zero"):
        errs += all_rows("ctrl_proxy_zero", r, CP) + fp4("ctrl_proxy_zero", r["id"], CP) + fp10("ctrl_proxy_zero", r["id"], CP)             + fp11("ctrl_proxy_zero", r["id"], CP) + fp12("ctrl_proxy_zero", r["id"], CP)
    assert errs == [] and len(ids) == 3


@H.label("invariant", 4)
def test_control_proxy_missing_head_fires_FP2():
    """Known-bad control: the proxy FCStd lacks one head the JSON lists; FP-2 names it. The present heads still pass."""
    need_ctrl()
    recs = crec("ctrl_proxy_missing")
    errs = fp2("ctrl_proxy_missing", [r["id"] for r in recs], CP)
    assert len(errs) == 1 and "no object with Label 'h_3'" in errs[0], errs
    for r in recs[:3]:
        assert all_rows("ctrl_proxy_missing", r, CP) == [], r["id"]


@H.label("invariant", 4)
def test_control_proxy_rule_skips_body_rows_only_for_proxy_parts():
    """The skip is by part, not by row content: a Body record with no feature data fires FP-4/FP-11 for a normal part and returns nothing for a proxy part;
    a proxy part that is a Body fires FP-3."""
    rec_body = {"type": BODY, "found": True, "n_features": 0, "tip": None, "sketches": [{"name": "S", "dof": 2, "geometry": 1, "constraints": 0}],
                "features": [{"type": "PartDesign::Pad", "name": "P", "reversed": True, "midplane": False, "half_space_ok": True, "dv_sign_ok": True,
                              "effective_dir": [0, 0, 1], "nominal_dir": [0, 0, 1]}]}
    probe = {"sentinel": SENTINEL, "parts": {pid: {"exists": True, "instances": {"i": rec_body}} for pid in ("plain", "fastener_heads", "ctrl_proxy_x")}}
    for row in (fp4, fp10, fp11):
        assert row("plain", "i", probe) != [], row.__name__
        for pid in ("fastener_heads", "ctrl_proxy_x"):
            assert row(pid, "i", probe) == [], (row.__name__, pid)
    assert fp3("fastener_heads", "i", probe) and "Part::Feature compound" in fp3("fastener_heads", "i", probe)[0]
    assert set(PROXY_PARTS) == {"fastener_heads", "fastener_heads_mov"} and len(BODY_ROWS_SKIPPED_FOR_PROXY) == 4


KNOWN_BAD = [
    ("FP-1", "ctrl_nofile", lambda: fp1("ctrl_nofile", CP), "FCStd MISSING"),
    ("FP-2", "ctrl_missing", lambda: fp2("ctrl_missing", [r["id"] for r in crec("ctrl_missing")], CP), "no object with Label 'c_absent'"),
    ("FP-3", "ctrl_type", lambda: fp3("ctrl_type", "c_type", CP), "type Part::Feature not allowed"),
    ("FP-3b", "ctrl_badlink", lambda: fp3("ctrl_badlink", "c_badlink", CP), "App::Link to Part::Feature"),
    ("FP-4", "ctrl_nofeat", lambda: fp4("ctrl_nofeat", "c_nofeat", CP), "Body has no feature"),
    ("FP-5", "ctrl_vol", lambda: fp5("ctrl_vol", "c_vol", crec("ctrl_vol")[0], CP), "volume"),
    ("FP-6", "ctrl_bbox", lambda: fp6("ctrl_bbox", "c_bbox", crec("ctrl_bbox")[0], CP), "bbox xmax"),
    ("FP-7", "ctrl_solids", lambda: fp7("ctrl_solids", "c_solids", crec("ctrl_solids")[0], CP), "solids 1 vs JSON 2"),
]


@H.label("invariant", 4)
@pytest.mark.parametrize("row,name,fn,reason", KNOWN_BAD, ids=[k[0] for k in KNOWN_BAD])
def test_control_known_bad_fires(row, name, fn, reason):
    need_ctrl()
    errs = fn()
    assert errs, f"{row} did not fire on {name}"
    assert reason in errs[0], errs


@H.label("invariant", 4)
@pytest.mark.parametrize("key,bad,reason", [("closed", False, "open shell"), ("shells", 2, "shells 2 vs solids 1"), ("solids_positive", False, "inward faces")])
def test_control_FP7_shell_and_orientation_fire(key, bad, reason):
    good = {"valid": True, "solids": 1, "shells": 1, "closed": True, "solids_positive": True}
    import sys
    mod = sys.modules[__name__]
    keep = mod.inst
    try:
        mod.inst = lambda pr, pid, iid: pr
        assert fp7("p", "i", {"solids": 1}, good) == []
        errs = fp7("p", "i", {"solids": 1}, dict(good, **{key: bad}))
    finally:
        mod.inst = keep
    assert len(errs) == 1 and reason in errs[0], errs


@H.label("invariant", 4)
def test_control_known_bad_fires_only_its_own_row():
    need_ctrl()
    r = crec("ctrl_vol")[0]
    assert fp5("ctrl_vol", "c_vol", r, CP) and not fp6("ctrl_vol", "c_vol", r, CP) and not fp7("ctrl_vol", "c_vol", r, CP)
    r = crec("ctrl_bbox")[0]
    assert fp6("ctrl_bbox", "c_bbox", r, CP) and not fp5("ctrl_bbox", "c_bbox", r, CP)


@H.label("invariant", 4)
def test_control_FP8_fresh_passes_stale_fires(tmp_path):
    fc = tmp_path / "p.FCStd"
    fc.write_text("x")
    pr = tmp_path / "probe.json"
    pr.write_text("{}")
    probe = {"sentinel": SENTINEL, "parts": {"p": {"exists": True, "fcstd": str(fc)}}}
    os.utime(fc, (1000, 1000))
    os.utime(pr, (2000, 2000))
    assert fp8(pr, probe) == []                                      # zero: probe newer
    os.utime(fc, (3000, 3000))
    errs = fp8(pr, probe)                                            # bad: FCStd newer than the probe
    assert errs and "stale probe" in errs[0]
    assert fp8(pr, None) != []                                       # no probe at all fires


PLANTED = [("rev", "reversed pad of equal volume"), ("rot", "body rotated 180 deg about its axis"), ("notch", "flipped notch"),
           ("hole", "deleted hole"), ("shift", "0.5 mm sketch-offset shift")]


@H.label("invariant", 4)
def test_control_planted_zero_reads_xor_zero():
    need_ctrl()
    for z in ("ctrl_pf_zero", "ctrl_pf_pzero"):
        r = crec(z)[0]
        assert fp9(z, r["id"], CP) == [] and fp10(z, r["id"], CP) == [] and fp11(z, r["id"], CP) == [], z
        assert inst(CP, z, r["id"])["step"]["xor"]["ratio"] == 0.0, z
        pf = pfc()[z]
        assert pf.get("raised") is False and pf["xor_ratio"] < 1e-9, pf


@H.label("invariant", 4)
@pytest.mark.parametrize("tag,what", PLANTED, ids=[t for t, _ in PLANTED])
def test_control_planted_fault_fires_FP9(tag, what):
    need_ctrl()
    name = f"ctrl_pf_{tag}"
    errs = fp9(name, crec(name)[0]["id"], CP)
    assert errs and "FP-9 xor ratio" in errs[0], (what, errs)


@H.label("invariant", 4)
@pytest.mark.parametrize("tag,what", PLANTED, ids=[t for t, _ in PLANTED])
def test_control_planted_fault_fires_preflight(tag, what):
    need_ctrl()
    pf = pfc()[f"ctrl_pf_{tag}"]
    assert "error" not in pf, pf
    assert pf["raised"] is True, (what, pf)
    assert any("xor" in d for d in pf["divergences"]), (what, pf["divergences"])


@H.label("invariant", 4)
def test_control_reversed_pad_fires_FP10_only_where_planted():
    need_ctrl()
    errs = fp10("ctrl_pf_rev", crec("ctrl_pf_rev")[0]["id"], CP)
    assert errs and "Reversed" in errs[0], errs
    for z in ("ctrl_pf_zero", "ctrl_pf_shift", "ctrl_pf_notch"):
        assert fp10(z, crec(z)[0]["id"], CP) == [], z


@H.label("invariant", 4)
def test_control_params_changed_equal_shape_reports_params_changed():
    need_ctrl()
    pf = pfc()["sha_params"]
    assert "error" not in pf and pf["raised"] is True, pf
    assert any("params changed" in d for d in pf["divergences"]), pf
    assert not any("FCStd edited" in d for d in pf["divergences"]), pf


@H.label("invariant", 4)
def test_control_fcstd_edit_reports_fcstd_edited():
    need_ctrl()
    pf = pfc()["sha_fcstd"]
    assert "error" not in pf and pf["raised"] is True, pf
    assert any("FCStd edited" in d for d in pf["divergences"]), pf
    assert not any("params changed" in d for d in pf["divergences"]), pf


@H.label("invariant", 4)
def test_control_cancelling_params_and_fcstd_edits_are_reported():
    need_ctrl()
    pf = pfc()["sha_cancel"]
    assert "error" not in pf and pf["raised"] is True, pf
    assert any("params changed" in d for d in pf["divergences"]) and any("FCStd edited" in d for d in pf["divergences"]), pf


@H.label("invariant", 4)
def test_control_revolution_axis_token_Axis_fires_FP12():
    need_ctrl()
    r = crec("ctrl_pf_rev_axis")[0]
    errs = fp12("ctrl_pf_rev_axis", r["id"], CP)
    assert errs and "['Axis']" in errs[0], errs
    z = crec("ctrl_pf_rev_vaxis")[0]
    assert fp12("ctrl_pf_rev_vaxis", z["id"], CP) == []


@H.label("invariant", 4)
def test_control_build_time_direction_invariant():
    need_ctrl()
    d = pfc()["direction"]
    assert "error" not in d, d
    assert d["zero"] == [] and d["reversed"] and any("Reversed" in m for m in d["reversed"]), d
    assert d["pad_reverse_arg_removed"] is True, d


@H.label("invariant", 4)
def test_control_column_azimuth_yz_pad_correct_side_passes_FP10():
    """A Body with Placement Rz(37) and a Pad on a YZ sketch, on the nominal side: the probe row and the build-time check both read it as correct."""
    need_ctrl()
    c = pfc()
    assert fp10("ctrl_az_yz", crec("ctrl_az_yz")[0]["id"], CP) == []
    assert c["ctrl_az_yz_build"] == [], c["ctrl_az_yz_build"]


@H.label("invariant", 4)
def test_control_column_azimuth_yz_reversed_pad_fires_FP10():
    need_ctrl()
    errs = fp10("ctrl_az_yz_rev", crec("ctrl_az_yz_rev")[0]["id"], CP)
    assert errs and "Reversed" in errs[0] and any("nominal side" in e for e in errs), errs
    assert any("Reversed" in m for m in pfc()["ctrl_az_yz_rev_build"]), pfc()["ctrl_az_yz_rev_build"]


@H.label("invariant", 4)
def test_control_threaded_part_json_bbox_equals_optimal_bbox():
    """export_part writes the tight bbox: a NURBS solid's JSON bbox equals its optimalBoundingBox within 1e-3 mm (the loose BoundBox is wider)."""
    need_ctrl()
    t = pfc()["thread_bbox"]
    assert "error" not in t, t
    assert max(abs(a - b) for a, b in zip(t["json"], t["optimal"])) <= 1e-3, t
    assert max(abs(a - b) for a, b in zip(t["loose"], t["optimal"])) > 0.1, t          # the control is a solid whose loose bbox is off


@H.label("invariant", 4)
def test_control_stored_hash_matches_passes():
    need_ctrl()
    pf = pfc()["sha_ok"]
    assert "error" not in pf and pf["raised"] is False and len(pf["params_sha"]) == 64, pf


SCOPE_875 = ("tests/test_freecad_finder.py", "tests/*fcstd*.py", "tests/probes/*fcstd*.py", "tests/test_jig_*.py", "build_parts/common.py",
             "build_parts/*fcstd*.py", "build_parts/*partdesign*.py", "build_parts/convert_*.py")


@H.label("invariant", 4)
def test_no_tmp_folder_path_in_875_files():
    """No file written in 8.75 under tests/ or build_parts/ names the scratch folder, so the controls cannot depend on a D: path.
    Files from earlier steps (cad_helpers.py, step6lib.py, step8lib.py, ...) predate 8.75 and are outside SCOPE_875."""
    needle = "_" + "scratch"
    files = sorted({f for pat in SCOPE_875 for f in ROOT.glob(pat) if f.is_file()})
    assert len(files) >= 4, files
    hits = [str(f.relative_to(ROOT)) for f in files if needle in f.read_text(encoding="utf-8", errors="replace")]
    assert hits == [], f"scratch path in: {hits}"
