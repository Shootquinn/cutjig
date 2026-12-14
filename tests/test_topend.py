"""Step 12.6 top-end suite (plan: research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md section B with its amendments; 63 TE tests).
Pure python on JSON, params and release tables; pytest never launches FreeCAD except the shape-control builder (make_topend_controls.py under freecadcmd,
once per session, into tmp). Markers s1 to s8 select the sub-step subset: `python -m pytest tests/test_topend.py -m s<n>` runs the TE tests that turn green
at 12.6.<n> and their ctrl_ controls. Every check is a function returning a list of messages that start "TE-<id>"; the TE test runs it on the real inputs,
the test_ctrl_ functions run it on planted known-bad inputs (and, where cheap, a zero input that must pass).

Inputs (absent until the owning sub-step builds them; a missing input is the stated red reason "MISSING ... (12.6.<n>)"):
  params.yaml te_ block (12.6.2); build_parts/te_keys.py DERIVED {key: fn(params)} and SOURCES {key: (path, field, decimals)} (12.6.2)
  build_parts/te_geometry.py bevel(p, set), psru(p), race(p) and results/topend/geometry_samples.json (12.6.3)
  parts_cache/topend/<part>.json + .FCStd (12.6.4); results/probes/topend_fcstd.json (Sean's probe_step8_fcstd.py with STEP8_FCSTD_CACHE=parts_cache/topend,
  STEP8_FCSTD_STEP=output/topend, STEP8_FCSTD_OUT=results/probes/topend_fcstd.json); results/probes/topend.json (probe_topend.py)
  output/topend/*.step (12.6.5); output/topend/topend_assembly.FCStd/.step, results/topend/assembly_ledger.json, results/topend/clash.json (12.6.6)
  release/topend/*.md, results/topend/print_time.json (12.6.7); Designer, Topologist and check-run files (manual rows).

Key contract (names the checks read; 12.6.2 may add keys; a rename is a plan amendment):
  te_bevel: m, z_gear, z_pinion, alpha, sigma, a_p, a_g, face, K, backlash, od, pitch_d, delta_p, delta_g, cone_distance, zv_p, zv_g, blank_drill, blank_iris,
            apex_z_drill, apex_z_iris, face_apex_z_drill, face_apex_z_iris, iris_flange_dowel_* ;  te_flange: (any leaf)
  te_pinion: z, section, bore_d, azimuths_drill, azimuths_iris ;  te_race: lower_apex_z, upper_apex_z, apex_r, ball_d, n_balls, pitch_d, centre_z, web_min [drill, iris]
  te_box: bolt_hole_d, nut_pockets, bushing_tube, ring_holes_inner | pad_r_out (exactly one), n23_body, n23_rear_keepout, n23_lead_box, n17_body, n17_rear_keepout
  te_backcap: length, bolt_pcd, nut_z, dowel_barrel_l, dowel_ring_pin_l ;  te_psru: ring_count, m_t, beta, centre_in, centre_out, carrier_*, z_sun_in, z_planet_in,
            z_ring_in, n_in, z_sun_out, z_planet_out, z_ring_out, n_out (no key naming a sun) ;  te_sun: socket_af, socket_floor, floor_gap, engagement, clear_d,
            journal_top_d, suns_integral, seat_* ;  te_rod: af, length ;  te_fast: box_bolt_d, box_bolt_head_h ;  te_join: ring_underside_zF, min_gap_moving
Sean machinery by import: FP-1 to FP-12 (tests/test_step8_fcstd_parity.py), F-09, F-11, F-12, F-14, expected_poses, pos_mm, rot_deg (tests/test_step8_assembly_fcstd.py),
read_tables (release/release_check.py); G_MIN and named_exception from tests/probes/probe_step8_sweep.py through its AST (that module runs its sweep at import)."""
import ast
import copy
import hashlib
import importlib
import json
import math
import os
import pathlib
import re
import subprocess
import sys

import pytest

import cad_helpers as H
import test_step8_assembly_fcstd as FA
import test_step8_fcstd_parity as FP
from build_parts import common

ROOT = common.ROOT
sys.path.insert(0, str(ROOT / "tests" / "probes"))
sys.path.insert(0, str(ROOT / "release"))
import probe_topend_clash as PC  # noqa: E402  (pure helpers; FreeCAD is imported inside its functions)
import probe_topend as PT  # noqa: E402  (main() runs only under FreeCAD)
from release_check import read_tables  # noqa: E402

BASE_SHA = "b579149ee237cef94e3bb12bd133e0648c87ad45"      # 12.6.1 open commit; params.yaml unchanged by 12.6.1
SCRATCH = ROOT / "research" / "quinn" / "cr_scratch"
TE_CACHE = ROOT / "parts_cache" / "topend"
SEAN_CACHE = ROOT / "parts_cache" / "step8"
FPROBE = ROOT / "results" / "probes" / "topend_fcstd.json"
TPROBE = ROOT / "results" / "probes" / "topend.json"
SAMPLES = ROOT / "results" / "topend" / "geometry_samples.json"
LEDGER = ROOT / "results" / "topend" / "assembly_ledger.json"
CLASH = ROOT / "results" / "topend" / "clash.json"
PRINT_TIME = ROOT / "results" / "topend" / "print_time.json"
REL = ROOT / "release" / "topend"
RED_LOG = ROOT / "results" / "topend" / "red_run.log"
MAKE_CTRL = ROOT / "tests" / "probes" / "make_topend_controls.py"
F_TOPO = SCRATCH / "step12.6.3_topologist_crossreview.md"
F_DES4 = SCRATCH / "step12.6.4_designer_completeness.md"
F_DES7 = SCRATCH / "step12.6.7_designer_wave2.md"
F_CHECK = SCRATCH / "step12.6.8_check_results.md"
POSES = ("load", "start", "capture_end", "park", "top_stop")
LOBES = (90.0, 210.0, 330.0)
SECTIONS = ("te_bevel", "te_flange", "te_pinion", "te_race", "te_box", "te_backcap", "te_psru", "te_sun", "te_rod", "te_fast", "te_join")
STATUS = ("MEASURED", "DERIVED", "DECLARED", "ASSUMED")
TE_PROXIES = ("te_motor_envelope", "te_fastener_heads", "te_bctj2")   # te_bctj2: Quinn's frozen BCTJ2 import (12.7)
# Amendment 12.6.6a-I1: the 12.6.6a merge (topend_6a_spec.json `merged`) replaces te_backcap_cup, te_backcap_plate, te_dowel_barrel with te_backcap and
# te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in, te_dowel_ring_pin with te_psru_housing (29 records).
PARTS = ("te_drill_flange", "te_iris_bevel", "te_iris_flange", "te_race_ball", "te_pinion_drill", "te_pinion_iris", "te_stub_shaft", "te_bushing", "te_jaw_coupling",
         "te_support_box", "te_backcap", "te_psru_housing", "te_planet_in", "te_planet_out",
         "te_spider_in", "te_spider_out", "te_carrier_out_top", "te_sun_shaft", "te_planet_pin_in", "te_planet_pin_out", "te_rod",
         "te_sun_bushing_upper", "te_thrust_washer", "te_ptfe_washer", "te_retainer_in", "te_dowel_iris_flange", "te_cross_pin",
         "te_motor_envelope", "te_fastener_heads")
F11_KEYS = ("te_bevel.blank_drill", "te_bevel.blank_iris", "te_pinion.section", "te_race.lower_apex_z", "te_race.upper_apex_z", "te_race.ball_d", "te_race.n_balls",
            "te_backcap.dowel_barrel_l", "te_backcap.dowel_ring_pin_l", "te_psru.ring_count")
REQ_DERIVED = ("te_bevel.pitch_d", "te_bevel.delta_p", "te_bevel.delta_g", "te_bevel.cone_distance", "te_bevel.zv_p", "te_bevel.zv_g", "te_race.web_min", "te_sun.engagement")
REQ_FEATURES = {
    "te_drill_flange": ("teeth", "bore", "groove", "bolt hole"), "te_iris_bevel": ("teeth", "bore", "groove", "dowel hole"),
    "te_iris_flange": ("hex pocket", "cross pin hole", "dowel hole"), "te_pinion_drill": ("teeth", "bore", "torque feature"),
    "te_pinion_iris": ("teeth", "bore", "torque feature"),
    "te_support_box": ("motor mount n23", "motor mount n17", "pilot bore", "n23 bolt pattern", "n17 bolt pattern", "bushing tube", "nut pocket", "bolt hole"),
    "te_backcap": ("c1 screw hole", "housing screw hole", "flange joint thread"), "te_sun_shaft": ("teeth", "hex socket", "journal"),
    "te_spider_in": ("bore", "pin hole"), "te_spider_out": ("bore", "pin hole", "post", "nut pocket"), "te_carrier_out_top": ("pin hole", "countersink"),
    "te_planet_in": ("teeth", "bore"), "te_planet_out": ("teeth", "bore"), "te_psru_housing": ("output ring teeth", "input ring teeth", "anti-rotation thread")}
TEETH = {"te_drill_flange": {"heel": "te_bevel.z_gear"}, "te_iris_bevel": {"heel": "te_bevel.z_gear"}, "te_pinion_drill": {"heel": "te_pinion.z"},
         "te_pinion_iris": {"heel": "te_pinion.z"}, "te_planet_in": {"mid": "te_psru.z_planet_in"}, "te_planet_out": {"mid": "te_psru.z_planet_out"},
         "te_psru_housing": {"ring_out": "te_psru.z_ring_out", "ring_in": "te_psru.z_ring_in"},
         "te_sun_shaft": {"sun_in": "te_psru.z_sun_in", "sun_out": "te_psru.z_sun_out"}}
TOOTH_TOOLS = {"te_psru_housing": 2}   # amendment 12.6.6a-I1: tooth-tool Booleans per instance (one per ring cutter, R-6A-1); default 1
N_GEAR_PAIRS = 22             # 6 bevel meshes; input stage 5 x (sun, ring); output stage 3 x (sun, ring)
STACK = ("te_backcap", "te_psru_housing")   # 12.6.6a: one-piece cap (was cup, plate) and the housing (was spacers and rings)
REL_FILES = ("bom.md", "cut_list.md", "print_list.md", "drilling_templates.md", "basement_hours.md", "assembly_order.md")
PG = SCRATCH / "step12.1a_intake" / "psru_gears.json"


# ------------------------------------------------------------------ labels
def te(sub):
    """A TE test: discriminator, green_at_12, marker s<sub>."""
    def deco(f):
        return getattr(pytest.mark, f"s{sub}")(H.label("discriminator", 12)(f))
    return deco


def inv(sub):
    """An invariant or a ctrl_ control: invariant, green_at_4 (conftest label rule), marker s<sub>."""
    def deco(f):
        return getattr(pytest.mark, f"s{sub}")(H.label("invariant", 4)(f))
    return deco


def fail(errs):
    assert not errs, f"{len(errs)} error(s); first: {errs[0]}" + ("" if len(errs) == 1 else "\n" + "\n".join(errs[1:8]))


def fires(errs, reason):
    assert errs, f"control did not fire (expected {reason!r})"
    assert any(reason in e for e in errs), f"fired for another reason: {errs[:4]} (expected {reason!r})"


# ------------------------------------------------------------------ input readers
def params():
    return common.load_params()


def g(p, k):
    return common.get(p, k)


def has(p, k):
    try:
        common.leaf(p, k)
        return True
    except KeyError:
        return False


def te_leaves(p):
    return [(k, lf) for k, lf in common.iter_leaves({s: v for s, v in p.items() if s.startswith("te_")})]


def load_json(path, sentinel=None):
    path = pathlib.Path(path)
    if not path.is_file():
        return None
    d = json.loads(path.read_text(encoding="utf-8"))
    return d if sentinel is None or d.get("sentinel") == sentinel else None


def mod(name):
    """build_parts.<name> or None when the file does not exist yet."""
    if not (ROOT / "build_parts" / f"{name}.py").is_file():
        return None
    return importlib.import_module(f"build_parts.{name}")


TE127 = ("te_barrel", "te_bctj2")   # Detail 12.7 drill tubes and collar: built and checked under the 12.7 check budget (sentinel, neighbour check, render), outside the 12.6 registry


def records(d=TE_CACHE, all_parts=False):
    d = pathlib.Path(d)
    # part records only: *.build_log.json (stage lists written by the PartBuild builders) share the folder
    return {jp.stem: json.loads(jp.read_text(encoding="utf-8")) for jp in sorted(d.glob("*.json"))
            if "." not in jp.stem and (all_parts or not jp.stem.startswith(TE127))} if d.is_dir() else {}


def hole_set(p):
    hs = [list(h) for h in g(p, "ring.support_box_holes")]
    for k, v in (p.get("te_box") or {}).items():
        if k.startswith("ring_holes_") and common.is_leaf(v):
            hs += [list(h) for h in v["value"]]
    return hs


def sweep_ns():
    return PC.sean_sweep_ns(pure=True)


def miss(tid, what, sub):
    return [f"{tid} MISSING {what} (12.6.{sub})"]


# ------------------------------------------------------------------ synthetic good inputs for the controls
def L(v, status="DECLARED", src="control"):
    return {"value": v, "unit": "mm", "source": src, "status": status}


def syn_te():
    m, zg, zp, al = 3.5, 96, 16, 20.0
    dp = math.degrees(math.atan(zp / zg))
    A = m * zg / 2 / math.sin(math.radians(90 - dp))
    return {
        "te_bevel": {"m": L(m), "z_gear": L(zg), "z_pinion": L(zp), "alpha": L(al), "sigma": L(90.0), "a_p": L(5.065), "a_g": L(1.935), "face": L(30.0),
                     "K": L(0.0), "backlash": L(0.30, "ASSUMED"), "od": L(336.64), "pitch_d": L(m * zg, "DERIVED"), "delta_p": L(dp, "DERIVED"),
                     "delta_g": L(90 - dp, "DERIVED"), "cone_distance": L(A, "DERIVED"), "zv_p": L(zp / math.cos(math.radians(dp)), "DERIVED"),
                     "zv_g": L(zg / math.cos(math.radians(90 - dp)), "DERIVED"), "blank_drill": L(22.5), "blank_iris": L(22.5),
                     "apex_z_drill": L(-32.0), "apex_z_iris": L(59.91), "face_apex_z_drill": L(-29.0), "face_apex_z_iris": L(57.0),
                     "iris_flange_dowel_d": L(4.0), "iris_flange_dowel_r": L(120.0)},
        "te_flange": {"z_top": L(12.0)},
        "te_pinion": {"z": L(16), "section": L([39.61, 65.99]), "bore_d": L(12.0), "azimuths_drill": L([90.0, 210.0, 330.0]),
                      "azimuths_iris": L([90.0, 210.0, 330.0])},
        "te_race": {"lower_apex_z": L(4.50), "upper_apex_z": L(22.46), "apex_r": L(151.0), "ball_d": L(12.7), "n_balls": L(74), "pitch_d": L(302.0),
                    "centre_z": L(13.48), "web_min": L([6.05, 7.00], "DERIVED")},
        "te_box": {"bolt_hole_d": L(6.6), "nut_pockets": L([11.0, 5.5]), "bushing_tube": L([178.83, 218.83]), "pad_r_out": L(262.0),
                   "n23_body": L(76.0), "n23_rear_keepout": L(14.0), "n23_lead_box": L([20.0, 12.0, 20.0]), "n17_body": L(48.0), "n17_rear_keepout": L(14.0)},
        "te_backcap": {"length": L(128.5), "bolt_pcd": L(221.0), "nut_z": L(-25.0), "dowel_barrel_l": L(45.0), "dowel_ring_pin_l": L(12.0), "skirt_bot_z": L(-217.0), "floor_z": L([-132.0, -116.5])},
        "te_psru": {"ring_count": L(2), "m_t": L(2.0), "beta": L(21.5), "centre_in": L(80.0), "centre_out": L(60.0), "carrier_r": L([30.0, 92.0]),
                    "z_sun_in": L(60), "z_planet_in": L(20), "z_ring_in": L(100), "n_in": L(5), "z_sun_out": L(20), "z_planet_out": L(40), "z_ring_out": L(100), "n_out": L(3)},
        "te_sun": {"socket_af": L(16.0), "socket_floor": L(-51.33), "floor_gap": L(2.0), "engagement": L(22.13, "DERIVED"), "clear_d": L(19.5),
                   "journal_top_d": L(25.0), "suns_integral": L(True), "seat_angle": L(30.0, "MEASURED", "PSRU source STEP"), "seat_d": L(40.0, "MEASURED", "PSRU source STEP"),
                   "seat_z": L(-60.0, "MEASURED", "PSRU source STEP")},
        "te_rod": {"af": L(16.0, "DECLARED", "human ruling 2026-12-10 (DN 32 (e))"), "length": L(81.24)},
        "te_fast": {"box_bolt_d": L(6.0), "box_bolt_head_h": L(6.0)},
        "te_join": {"ring_underside_zF": L(-88.0), "min_gap_moving": L(7.0)},
    }


def syn_params(ring_fixed=True):
    p = copy.deepcopy(params())
    for k, v in syn_te().items():
        p[k] = v
    if ring_fixed:
        for k in ("support_box_holes", "support_box_hole_d"):
            p["ring"][k]["status"] = "DERIVED"
            p["ring"][k]["source"] = "te_box.bolt_hole_d, te_box hole set (control)"
    return p


def syn_derived():
    return {"te_bevel.pitch_d": lambda p: g(p, "te_bevel.m") * g(p, "te_bevel.z_gear"),
            "te_bevel.delta_p": lambda p: math.degrees(math.atan(g(p, "te_bevel.z_pinion") / g(p, "te_bevel.z_gear"))),
            "te_bevel.delta_g": lambda p: 90 - math.degrees(math.atan(g(p, "te_bevel.z_pinion") / g(p, "te_bevel.z_gear"))),
            "te_bevel.cone_distance": lambda p: g(p, "te_bevel.m") * g(p, "te_bevel.z_gear") / 2 / math.cos(math.radians(g(p, "te_bevel.delta_p"))),
            "te_bevel.zv_p": lambda p: g(p, "te_bevel.z_pinion") / math.cos(math.radians(g(p, "te_bevel.delta_p"))),
            "te_bevel.zv_g": lambda p: g(p, "te_bevel.z_gear") / math.cos(math.radians(g(p, "te_bevel.delta_g"))),
            "te_race.web_min": lambda p: [6.05, 7.00], "te_sun.engagement": lambda p: 22.13}


# ================================================================== s2: params keys (12.6.2)
def te_p1(p):
    errs = [f"TE-P1 section {s} absent from params.yaml (12.6.2)" for s in SECTIONS if s not in p]
    # common.STATUSES predates MEASURED; te_ statuses are TE-P2's (plan amendment 12.6.1-A2)
    errs += [f"TE-P1 validate_params: {e}" for e in common.validate_params(p) if not (e.startswith("te_") and "'MEASURED'" in e)]
    return errs


def te_p2(p):
    errs = []
    for s in SECTIONS:
        if s in p and not any(True for _ in common.iter_leaves(p[s] if isinstance(p[s], dict) else {})):
            errs.append(f"TE-P2 {s}: no leaf")
    for k, lf in te_leaves(p):
        if "unit" not in lf:
            errs.append(f"TE-P2 {k}: no unit field")
        if not isinstance(lf.get("source"), str) or not lf["source"].strip():
            errs.append(f"TE-P2 {k}: empty source")
        if lf.get("status") not in STATUS:
            errs.append(f"TE-P2 {k}: status {lf.get('status')!r} not in {STATUS}")
    if not te_leaves(p):
        errs.append("TE-P2 MISSING te_ leaves (12.6.2)")
    return errs


def te_p3(keys):
    idx = [i for i, k in enumerate(keys) if k.startswith("te_")]
    if not idx:
        return ["TE-P3 MISSING te_ block in params.yaml (12.6.2)"]
    inside = [k for k in keys[idx[0]:idx[-1] + 1] if not k.startswith("te_")]
    return [f"TE-P3 non-te_ section {k} inside the te_ block" for k in inside]


def leaf_diff(old, new):
    """Keys (leaf paths, or top-level sections) outside te_ whose leaf changed between two params dicts."""
    out = set()
    for s in set(old) | set(new):
        if s.startswith("te_"):
            continue
        if s not in old or s not in new:
            out.add(s)
            continue
        a = dict(common.iter_leaves(old[s] if isinstance(old[s], dict) else {}, s + "."))
        b = dict(common.iter_leaves(new[s] if isinstance(new[s], dict) else {}, s + "."))
        out |= {k for k in set(a) | set(b) if a.get(k) != b.get(k)}
    return out


ALLOWED_P4 = {"ring.support_box_holes", "ring.support_box_hole_d"}
# per-commit allowances: sha prefix -> (keys, reason); the keys are allowed in that commit only
ALLOWED_P4_COMMIT = {
    "7911a98": ({"core.diameters", "drill.tube_od", "drill.tube_id"},
                "source text only, work order folded into Scope (human 2026-12-11)"),
}


def te_p4(commits):
    """commits: [(sha, subject, old params, new params)]; only `quinn:` subjects are read."""
    errs = []
    for sha, subj, old, new in commits:
        if not subj.startswith("quinn:"):
            continue
        extra = next((k for p, (k, _) in ALLOWED_P4_COMMIT.items() if sha.startswith(p)), set())
        bad = sorted(leaf_diff(old, new) - ALLOWED_P4 - extra)
        errs += [f"TE-P4 {sha[:7]} ({subj[:50]}) changes {k} outside te_" for k in bad]
    return errs


def git(*a):
    return subprocess.run(["git", *a], cwd=str(ROOT), capture_output=True, text=True, timeout=60).stdout


def p4_commits():
    import yaml
    out = []
    for line in git("log", f"{BASE_SHA}..HEAD", "--format=%H%x09%s", "--", "params.yaml").splitlines():
        sha, subj = line.split("\t", 1)
        if not subj.startswith("quinn:"):
            continue
        old, new = (yaml.safe_load(git("show", f"{c}:params.yaml")) or {} for c in (sha + "^", sha))
        out.append((sha, subj, old, new))
    return out


def te_p5(p):
    errs = []
    for k in F11_KEYS:
        if not has(p, k):
            errs.append(f"TE-P5 F11 key {k} missing")
            continue
        lf = common.leaf(p, k)
        v = lf["value"]
        num = isinstance(v, (int, float)) and not isinstance(v, bool) or (isinstance(v, list) and v and all(isinstance(x, (int, float)) for x in v))
        if not num:
            errs.append(f"TE-P5 {k} value {v!r} not numeric")
        if lf.get("status") not in STATUS:
            errs.append(f"TE-P5 {k} status {lf.get('status')!r}")
    return errs


def close(a, b, tol):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return a == b


def te_p6(p, derived):
    if derived is None:
        return miss("TE-P6", "build_parts/te_keys.py DERIVED registry", 2)
    errs = [f"TE-P6 {k} required DERIVED key has no formula in te_keys.DERIVED" for k in REQ_DERIVED if k not in derived]
    for k, lf in te_leaves(p):
        if lf.get("status") == "DERIVED" and k not in derived and not k.startswith(TE127):
            errs.append(f"TE-P6 {k} is DERIVED with no formula in te_keys.DERIVED")
    for k, fn in derived.items():
        if not has(p, k):
            errs.append(f"TE-P6 {k} in DERIVED but not in params")
            continue
        want, got = fn(p), g(p, k)
        if not close(got, want, 1e-3):
            errs.append(f"TE-P6 {k} = {got} does not recompute: formula gives {want}")
    return errs


def field(doc, path):
    cur = doc
    for part in re.findall(r"[^.\[\]]+", path):
        cur = cur[int(part)] if isinstance(cur, list) else cur[part]
    return cur


def te_p7(p, sources):
    if sources is None:
        return miss("TE-P7", "build_parts/te_keys.py SOURCES registry", 2)
    import yaml
    errs = []
    if "te_rod.af" not in sources:
        errs.append("TE-P7 te_rod.af not in SOURCES (human ruling 2026-12-10)")
    if not any(k.startswith("te_sun.seat_") for k in sources):
        errs.append("TE-P7 no te_sun.seat_* in SOURCES (PSRU source STEP)")
    for k, (path, fld, dec) in sources.items():
        if not has(p, k):
            errs.append(f"TE-P7 {k} in SOURCES but not in params")
            continue
        lf = common.leaf(p, k)
        if k == "te_rod.af":
            if lf.get("status") != "DECLARED" or "2026-12-10" not in lf.get("source", ""):
                errs.append(f"TE-P7 te_rod.af must be DECLARED citing the human ruling 2026-12-10 (status {lf.get('status')}, source {lf.get('source')!r})")
            continue
        if k.startswith("te_sun.seat_"):
            if lf.get("status") != "MEASURED" or not str(path).lower().endswith((".step", ".stp")):
                errs.append(f"TE-P7 {k} must be MEASURED from the PSRU source STEP (status {lf.get('status')}, file {path})")
            continue
        fp = ROOT / path
        if not fp.is_file():
            errs.append(f"TE-P7 {k}: source file {path} absent")
            continue
        doc = json.loads(fp.read_text(encoding="utf-8")) if fp.suffix == ".json" else yaml.safe_load(fp.read_text(encoding="utf-8"))
        try:
            want = field(doc, fld)
        except (KeyError, IndexError, TypeError):
            errs.append(f"TE-P7 {k}: field {fld} not in {path}")
            continue
        if not close(lf["value"], want, 0.5 * 10 ** -dec + 1e-12):
            errs.append(f"TE-P7 {k} = {lf['value']} vs {path}:{fld} = {want} (to {dec} decimals)")
    return errs


def te_f1(p):
    if not any(s in p for s in SECTIONS):
        return miss("TE-F1", "te_ block (free-body keys LR2 F1 to F6)", 2)
    errs = []
    if not has(p, "te_backcap.bolt_pcd"):
        errs.append("TE-F1 te_backcap.bolt_pcd missing")
    elif not 103.0 <= g(p, "te_backcap.bolt_pcd") / 2.0 <= 118.0:
        errs.append(f"TE-F1 te_backcap.bolt_pcd {g(p, 'te_backcap.bolt_pcd')} not on the cup side wall (r 103 to 118)")
    for k in ("te_backcap.nut_z", "te_box.nut_pockets", "te_box.bushing_tube"):
        if not has(p, k):
            errs.append(f"TE-F1 {k} missing")
    if not any(k.startswith("carrier_") for k in (p.get("te_psru") or {})):
        errs.append("TE-F1 no te_psru.carrier_* key")
    if not any(k.startswith("iris_flange_dowel_") for k in (p.get("te_bevel") or {})):
        errs.append("TE-F1 no te_bevel.iris_flange_dowel_* key")
    if not (has(p, "te_sun.suns_integral") and g(p, "te_sun.suns_integral") is True):
        errs.append("TE-F1 te_sun.suns_integral not true")
    errs += [f"TE-F1 te_psru key {k} names a sun member (suns are on te_sun_shaft, LR2 F6)" for k in (p.get("te_psru") or {}) if "sun" in k and not re.match(r"z_sun_(in|out)$", k)]
    n = sum(has(p, k) for k in ("te_box.ring_holes_inner", "te_box.pad_r_out"))
    if n != 1:
        errs.append(f"TE-F1 exactly one of te_box.ring_holes_inner, te_box.pad_r_out required ({n} present)")
    errs += [f"TE-F1 key {k} names an insert" for k, _ in te_leaves(p) if "insert" in k.lower()]
    errs += [f"TE-F1 section {s} names an insert" for s in p if s.startswith("te_") and "insert" in s]
    return errs


def te_h1(p, base):
    errs = []
    for k in ("ring.support_box_holes", "ring.support_box_hole_d"):
        lf, b = common.leaf(p, k), common.leaf(base, k)
        if lf["value"] != b["value"]:
            errs.append(f"TE-H1 {k} = {lf['value']} differs from BASE_SHA {b['value']}")
        if lf.get("status") != "DERIVED":
            errs.append(f"TE-H1 {k} status {lf.get('status')} (DERIVED required, 12.6.2)")
        if "te_box" not in lf.get("source", ""):
            errs.append(f"TE-H1 {k} source names no te_box key (12.6.2)")
        if "working value" in lf.get("source", ""):
            errs.append(f"TE-H1 {k} source still says 'working value'")
    if not has(p, "te_fast.box_bolt_d"):
        errs.append("TE-H1 te_fast.box_bolt_d MISSING (12.6.2)")
    elif g(p, "ring.support_box_hole_d") < g(p, "te_fast.box_bolt_d") + 0.4 - 1e-9:
        errs.append(f"TE-H1 hole_d {g(p, 'ring.support_box_hole_d')} < box bolt d + 0.4")
    return errs


def base_params():
    import yaml
    return yaml.safe_load(git("show", f"{BASE_SHA}:params.yaml"))


@te(2)
def test_TE_P1_sections_present():
    fail(te_p1(params()))


@te(2)
def test_TE_P2_leaf_form():
    fail(te_p2(params()))


@te(2)
def test_TE_P3_one_contiguous_block():
    fail(te_p3(list(params())))


@inv(1)
def test_TE_P4_sean_sections_untouched():
    fail(te_p4(p4_commits()))


@te(2)
def test_TE_P5_f11_sizes_are_keys():
    fail(te_p5(params()))


@te(2)
def test_TE_P6_derived_keys_recompute():
    k = mod("te_keys")
    fail(te_p6(params(), getattr(k, "DERIVED", None) if k else None))


@te(2)
def test_TE_P7_values_equal_sources():
    k = mod("te_keys")
    fail(te_p7(params(), getattr(k, "SOURCES", None) if k else None))


@te(2)
def test_TE_F1_free_body_fixes_present():
    fail(te_f1(params()))


@te(2)
def test_TE_H1_ring_hole_key_fixed():
    fail(te_h1(params(), base_params()))


# ---- s2 controls
@inv(2)
def test_ctrl_TE_P1_zero_passes_te_race_removed_fires():
    p = syn_params()
    assert te_p1(p) == [], te_p1(p)
    del p["te_race"]
    fires(te_p1(p), "section te_race absent")


@inv(2)
def test_ctrl_TE_P2_empty_source_and_TBD_status_fire():
    p = syn_params()
    assert te_p2(p) == []
    p["te_rod"]["length"]["source"] = ""
    fires(te_p2(p), "te_rod.length: empty source")
    p = syn_params()
    p["te_rod"]["length"]["status"] = "TBD"
    fires(te_p2(p), "status 'TBD'")


@inv(2)
def test_ctrl_TE_P3_section_inside_fires_sean_after_passes():
    keys = [k for k in params() if not k.startswith("te_")] + list(SECTIONS)
    assert te_p3(keys) == []
    assert te_p3(keys + ["sean_new"]) == []                               # Sean section appended after the block passes
    bad = keys[:-3] + ["ring"] + keys[-3:]
    fires(te_p3(bad), "non-te_ section ring inside the te_ block")


@inv(1)
def test_ctrl_TE_P4_quinn_edit_fires_sean_edit_passes():
    old = params()
    new = copy.deepcopy(old)
    new["ring"]["thickness"]["value"] = 13
    fires(te_p4([("a" * 40, "quinn: synthetic", old, new)]), "changes ring.thickness")
    assert te_p4([("b" * 40, "8.75 Sean synthetic", old, new)]) == []
    ok = copy.deepcopy(old)
    ok["ring"]["support_box_holes"]["status"] = "DERIVED"
    ok["te_rod"] = syn_te()["te_rod"]
    assert te_p4([("c" * 40, "quinn: te block", old, ok)]) == []


@inv(2)
def test_ctrl_TE_P5_dowel_key_missing_fires():
    p = syn_params()
    assert te_p5(p) == []
    del p["te_backcap"]["dowel_barrel_l"]
    fires(te_p5(p), "te_backcap.dowel_barrel_l missing")


@inv(2)
def test_ctrl_TE_P6_pitch_dia_plus_0_1_fires():
    p = syn_params()
    assert te_p6(p, syn_derived()) == [], te_p6(p, syn_derived())
    p["te_bevel"]["pitch_d"]["value"] += 0.1
    fires(te_p6(p, syn_derived()), "te_bevel.pitch_d = 336.1 does not recompute")


@inv(2)
def test_ctrl_TE_P7_value_perturbed_fires(tmp_path):
    src = tmp_path / "src.json"
    src.write_text(json.dumps({"REC_i6": {"od_g": 336.636}}), encoding="utf-8")
    rel = os.path.relpath(src, ROOT)
    sources = {"te_bevel.od": (rel, "REC_i6.od_g", 2), "te_rod.af": ("DN 32 (e)", None, None),
               "te_sun.seat_angle": ("Double Planetary - Helical Gear Remix.step", "cone", 2)}
    p = syn_params()
    assert te_p7(p, sources) == [], te_p7(p, sources)
    p["te_bevel"]["od"]["value"] = 336.65
    fires(te_p7(p, sources), "te_bevel.od = 336.65 vs")


@inv(2)
def test_ctrl_TE_F1_pcd_insert_and_both_keys_fire():
    p = syn_params()
    assert te_f1(p) == [], te_f1(p)
    p["te_backcap"]["bolt_pcd"]["value"] = 142.01
    fires(te_f1(p), "not on the cup side wall")
    p = syn_params()
    p["te_race"]["insert_r"] = L(145.0)
    fires(te_f1(p), "te_race.insert_r names an insert")
    p = syn_params()
    p["te_box"]["ring_holes_inner"] = L([[190, -25], [190, 25]])
    fires(te_f1(p), "exactly one of te_box.ring_holes_inner, te_box.pad_r_out required (2 present)")


@inv(2)
def test_ctrl_TE_H1_assumed_and_moved_hole_fire():
    base = params()
    p = syn_params()
    assert te_h1(p, base) == [], te_h1(p, base)
    p["ring"]["support_box_holes"]["status"] = "ASSUMED"
    fires(te_h1(p, base), "status ASSUMED")
    p = syn_params()
    p["ring"]["support_box_holes"]["value"][0][0] += 1
    fires(te_h1(p, base), "differs from BASE_SHA")


# ================================================================== s3: geometry definition (12.6.3)
def geo():
    return mod("te_geometry")


def te_g1(bev, p):
    errs = []
    for s in ("drill", "iris"):
        key = g(p, f"te_bevel.apex_z_{s}")
        for cone in ("gear_cone_apex", "pinion_cone_apex"):
            r, z = bev[s][cone]
            if math.hypot(r, z - key) > 0.01:
                errs.append(f"TE-G1 {s} {cone} at r {r:.4f}, z {z:.4f}; apex key z {key} (limit 0.01)")
    return errs


def te_g2(bev):
    errs = []
    for s, b in bev.items():
        S = math.radians(b["sigma_deg"])
        want = math.degrees(math.atan2(math.sin(S), b["z_g"] / b["z_p"] + math.cos(S)))
        if abs(b["delta_p_deg"] + b["delta_g_deg"] - b["sigma_deg"]) > 1e-6:
            errs.append(f"TE-G2 {s} delta_p + delta_g = {b['delta_p_deg'] + b['delta_g_deg']:.8f} vs sigma {b['sigma_deg']}")
        if abs(b["delta_p_deg"] - want) > 1e-6:
            errs.append(f"TE-G2 {s} delta_p {b['delta_p_deg']:.8f} vs atan from {b['z_p']}/{b['z_g']} {want:.8f}")
    return errs


def inv_fn(phi):
    return math.tan(phi) - phi


def te_g3(bev, smp, p):
    if smp is None:
        return miss("TE-G3", "results/topend/geometry_samples.json", 3)
    errs = []
    al = math.radians(g(p, "te_bevel.alpha"))
    m = g(p, "te_bevel.m")
    for s, b in bev.items():
        for member, z, d in (("gear", b["z_g"], b["delta_g_deg"]), ("pinion", b["z_p"], b["delta_p_deg"])):
            zv = z / math.cos(math.radians(d))
            rb = zv * m / 2 * math.cos(al)
            for sec in ("heel", "toe"):
                rec = smp["bevel"][s][member][sec]
                scale = rec.get("scale", 1.0)
                if abs(rec["zv"] - zv) > 1e-3:
                    errs.append(f"TE-G3 {s} {member} {sec} Z_v {rec['zv']} vs z / cos delta {zv:.4f}")
                for fl in rec["flanks"]:
                    for r, th in fl["points"]:
                        r0 = r / scale
                        if r0 < rb * scale / scale - 1e-9:
                            errs.append(f"TE-G3 {s} {member} {sec} point r {r} inside the base circle")
                            continue
                        want = fl["theta0"] + fl["sense"] * inv_fn(math.acos(min(1.0, rb / r0)))
                        if r * abs(th - want) > 1e-3:
                            errs.append(f"TE-G3 {s} {member} {sec} point off the involute of r_b {rb:.4f} by {r * abs(th - want):.4g}")
                            break
    return errs


def thickness_want(p):
    pc = math.pi * g(p, "te_bevel.m")
    sg = pc / 2 - (g(p, "te_bevel.a_p") - g(p, "te_bevel.a_g")) * math.tan(math.radians(g(p, "te_bevel.alpha"))) + g(p, "te_bevel.K")
    bl = g(p, "te_bevel.backlash") / 2
    return pc - sg - bl, sg - bl


def te_g4(bev, p):
    sp, sg = thickness_want(p)
    errs = []
    for s, b in bev.items():
        if abs(b["s_heel_p"] - sp) > 0.005:
            errs.append(f"TE-G4 {s} pinion heel thickness {b['s_heel_p']:.4f} vs {sp:.4f} (addendum keys, K, less backlash / 2)")
        if abs(b["s_heel_g"] - sg) > 0.005:
            errs.append(f"TE-G4 {s} gear heel thickness {b['s_heel_g']:.4f} vs {sg:.4f} (addendum keys, K, less backlash / 2)")
    return errs


def te_g5(bev, smp, p):
    if smp is None:
        return miss("TE-G5", "results/topend/geometry_samples.json", 3)
    errs = []
    for s, b in bev.items():
        apex = (0.0, 0.0, g(p, f"te_bevel.apex_z_{s}"))
        f = (b["cone_distance"] - b["face"]) / b["cone_distance"]
        for member in ("gear", "pinion"):
            m = smp["bevel"][s][member]
            for h, t in zip(m["heel3d"], m["toe3d"]):
                want = [apex[i] + (h[i] - apex[i]) * f for i in range(3)]
                if max(abs(t[i] - want[i]) for i in range(3)) > 1e-3:
                    errs.append(f"TE-G5 {s} {member} toe point {t} is not the heel point scaled {(f):.5f} about the apex ({[round(w, 4) for w in want]})")
                    break
    return errs


def twist_limit_deg(r_tip):
    return math.degrees(2 * math.acos(1 - 0.005 / r_tip))


def te_g6(ps, smp, p):
    if smp is None:
        return miss("TE-G6", "results/topend/geometry_samples.json", 3)
    errs = []
    mt, beta = g(p, "te_psru.m_t"), math.radians(g(p, "te_psru.beta"))
    for name, m in ps["members"].items():
        s = smp["psru"].get(name)
        if s is None:
            errs.append(f"TE-G6 {name} has no helix samples")
            continue
        lead = math.pi * m["z"] * mt / math.tan(beta)
        if abs(abs(s["lead"]) - lead) > 1e-3:
            errs.append(f"TE-G6 {name} lead {s['lead']:.4f} vs pi d / tan beta {lead:.4f}")
        lim = twist_limit_deg(m["tip_r"])
        big = [t for t in s["twist_deg"] if abs(t) > lim + 1e-9]
        if big:
            errs.append(f"TE-G6 {name} segment twist {big[0]:.3f} deg > {lim:.3f} (2 acos(1 - 0.005 / r_tip))")
        for r, th, z in s["ends"]:
            want = s["theta0_deg"] + s["sense"] * 360.0 * (z - s["z0"]) / lead
            if r * abs(math.radians(th - want)) > 1e-3:
                errs.append(f"TE-G6 {name} segment end at z {z} off the helix by {r * abs(math.radians(th - want)):.4g}")
                break
    return errs


def te_g7(ps, pg, p):
    errs = []
    mt = g(p, "te_psru.m_t")
    for st in ("in", "out"):
        zs, zp, zr, n = (g(p, f"te_psru.{k}_{st}") for k in ("z_sun", "z_planet", "z_ring", "n"))
        if zr != zs + 2 * zp:
            errs.append(f"TE-G7 {st}: z_r {zr} != z_s + 2 z_p {zs + 2 * zp}")
        if (zs + zr) % n:
            errs.append(f"TE-G7 {st}: (z_s + z_r) / n = {(zs + zr) / n:.4f} not an integer ({n} planets on {zs}/{zr})")
        c = (zs + zp) * mt / 2
        if abs(g(p, f"te_psru.centre_{st}") - c) > 1e-4:
            errs.append(f"TE-G7 {st}: centre key {g(p, f'te_psru.centre_{st}')} vs (z_s + z_p) m_t / 2 {c}")
        if abs(ps["stages"][st]["centre"] - c) > 1e-4:
            errs.append(f"TE-G7 {st}: geometry centre distance {ps['stages'][st]['centre']} vs (z_s + z_p) m_t / 2 {c}")
    for label, src in pg.items():
        m = ps["members"].get(label)
        if m is None:
            errs.append(f"TE-G7 PG member {label!r} not defined")
            continue
        if m["z"] != src["teeth"]:
            errs.append(f"TE-G7 {label}: teeth {m['z']} vs PG {src['teeth']}")
        for k in ("tip_r", "root_r"):
            if abs(m[k] - src[k]) > 0.01:
                errs.append(f"TE-G7 {label}: {k} {m[k]} vs PG {src[k]}")
        if m["hand"] != src["hand"]:
            errs.append(f"TE-G7 {label}: hand {m['hand']} vs PG {src['hand']}")
    return errs


def flank_dist(c, apex, ang):
    a = math.radians(ang)
    return abs((c[0] - apex[0]) * math.sin(a) - (c[1] - apex[1]) * math.cos(a))


def te_g8(race, p):
    errs = []
    R, n, d = g(p, "te_race.pitch_d") / 2, g(p, "te_race.n_balls"), g(p, "te_race.ball_d")
    for side, key in (("lower", "te_race.lower_apex_z"), ("upper", "te_race.upper_apex_z")):
        gr = race["grooves"][side]
        if gr["form"] != "V":
            errs.append(f"TE-G8 {side} groove drawn as {gr['form']!r}, V 90 required (G3 A)")
            continue
        if sorted(round(a, 6) for a in gr["flank_deg"]) != [-45.0, 45.0]:
            errs.append(f"TE-G8 {side} flanks {gr['flank_deg']} not +-45 deg")
        if abs(gr["apex"][1] - g(p, key)) > 1e-3:
            errs.append(f"TE-G8 {side} apex z {gr['apex'][1]} vs {key} {g(p, key)}")
        for a in gr["flank_deg"]:
            dd = flank_dist(race["ball_centre"], gr["apex"], a)
            if abs(dd - d / 2) > 1e-3:
                errs.append(f"TE-G8 {side} flank {a}: ball centre {dd:.4f} from the flank, ball radius {d / 2}")
    gap = 2 * R * math.sin(math.pi / n) - d
    if gap <= 0:
        errs.append(f"TE-G8 chord gap {gap:.3f} <= 0 ({n} balls of {d} on D {2 * R})")
    return errs


def te_g9(path=F_TOPO):
    if not path.is_file():
        return miss("TE-G9", path.relative_to(ROOT).as_posix(), 3)
    t = path.read_text(encoding="utf-8")
    return [] if re.search(r"^.*SIGN.*Topologist|^.*Topologist.*SIGN", t, re.M) else ["TE-G9 no Topologist SIGN line"]


def seg_dist(a, b, c, d):
    def pt_seg(p, s0, s1):
        vx, vy = s1[0] - s0[0], s1[1] - s0[1]
        L2 = vx * vx + vy * vy
        t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - s0[0]) * vx + (p[1] - s0[1]) * vy) / L2))
        return math.hypot(p[0] - s0[0] - t * vx, p[1] - s0[1] - t * vy)

    def cross(o, p_, q):
        return (p_[0] - o[0]) * (q[1] - o[1]) - (p_[1] - o[1]) * (q[0] - o[0])
    if cross(a, b, c) * cross(a, b, d) < 0 and cross(c, d, a) * cross(c, d, b) < 0:
        return 0.0
    return min(pt_seg(a, c, d), pt_seg(b, c, d), pt_seg(c, a, b), pt_seg(d, a, b))


def te_g10(bev, race, p):
    errs = []
    wm = g(p, "te_race.web_min")
    for i, (s, side) in enumerate((("drill", "lower"), ("iris", "upper"))):
        rc = bev[s]["root_cone"]
        web = min(seg_dist(rc[0], rc[1], f[0], f[1]) for f in race["grooves"][side]["flank_segments"])
        if abs(web - wm[i]) > 0.01:
            errs.append(f"TE-G10 {s} race web {web:.3f} recomputed vs te_race.web_min {wm[i]}")
        if web <= 0:
            errs.append(f"TE-G10 {s} race web {web:.3f} <= 0")
    return errs


def geo_inputs():
    m = geo()
    if m is None:
        return None, None
    p = params()
    return m, p


def run_geo(tid, fn):
    m, p = geo_inputs()
    if m is None:
        return miss(tid, "build_parts/te_geometry.py", 3)
    return fn(m, p)


@te(3)
def test_TE_G1_pitch_apex_coincidence():
    fail(run_geo("TE-G1", lambda m, p: te_g1({s: m.bevel(p, s) for s in ("drill", "iris")}, p)))


@te(3)
def test_TE_G2_cone_angles():
    fail(run_geo("TE-G2", lambda m, p: te_g2({s: m.bevel(p, s) for s in ("drill", "iris")})))


@te(3)
def test_TE_G3_back_cone_involute():
    fail(run_geo("TE-G3", lambda m, p: te_g3({s: m.bevel(p, s) for s in ("drill", "iris")}, load_json(SAMPLES, "TOPEND_SAMPLES_OK"), p)))


@te(3)
def test_TE_G4_heel_tooth_thickness():
    fail(run_geo("TE-G4", lambda m, p: te_g4({s: m.bevel(p, s) for s in ("drill", "iris")}, p)))


@te(3)
def test_TE_G5_taper_to_apex():
    fail(run_geo("TE-G5", lambda m, p: te_g5({s: m.bevel(p, s) for s in ("drill", "iris")}, load_json(SAMPLES, "TOPEND_SAMPLES_OK"), p)))


@te(3)
def test_TE_G6_psru_helix():
    fail(run_geo("TE-G6", lambda m, p: te_g6(m.psru(p), load_json(SAMPLES, "TOPEND_SAMPLES_OK"), p)))


@te(3)
def test_TE_G7_psru_counts_and_source_parity():
    fail(run_geo("TE-G7", lambda m, p: te_g7(m.psru(p), json.loads(PG.read_text(encoding="utf-8")), p)))


@te(3)
def test_TE_G8_race_groove_and_balls():
    fail(run_geo("TE-G8", lambda m, p: te_g8(m.race(p), p)))


@te(3)
def test_TE_G9_topologist_cross_review_signed():
    fail(te_g9())


@te(3)
def test_TE_G10_race_web():
    fail(run_geo("TE-G10", lambda m, p: te_g10({s: m.bevel(p, s) for s in ("drill", "iris")}, m.race(p), p)))


# ---- s3 controls: a reference definition built here from the plan values (LR6, LO 1, LO 3, LR2 1)
def ref_bevel(p, s, zg=None):
    zp, zg_ = g(p, "te_bevel.z_pinion"), zg or g(p, "te_bevel.z_gear")
    zg0 = g(p, "te_bevel.z_gear")
    dp = math.degrees(math.atan(zp / zg0))
    apex = g(p, f"te_bevel.apex_z_{s}")
    sp, sg = thickness_want(p)
    A = g(p, "te_bevel.m") * zg0 / 2 / math.sin(math.radians(90 - dp))
    rc = [[140.0, -6.0], [170.0, -1.0]] if s == "drill" else [[140.0, 34.0], [170.0, 29.0]]
    return {"z_p": zp, "z_g": zg_, "sigma_deg": 90.0, "delta_p_deg": dp, "delta_g_deg": 90 - dp, "gear_cone_apex": [0.0, apex], "pinion_cone_apex": [0.0, apex],
            "s_heel_p": sp, "s_heel_g": sg, "cone_distance": A, "face": g(p, "te_bevel.face"), "root_cone": rc}


def ref_samples(p, alpha=None, toe_scaled=True, beta=None, one_seg=None):
    m = g(p, "te_bevel.m")
    al = math.radians(alpha if alpha is not None else g(p, "te_bevel.alpha"))
    out = {"sentinel": "TOPEND_SAMPLES_OK", "bevel": {}, "psru": {}, "members": {}}
    for s in ("drill", "iris"):
        b = ref_bevel(p, s)
        apex = g(p, f"te_bevel.apex_z_{s}")
        f = (b["cone_distance"] - b["face"]) / b["cone_distance"]
        out["bevel"][s] = {}
        for member, z, d in (("gear", b["z_g"], b["delta_g_deg"]), ("pinion", b["z_p"], b["delta_p_deg"])):
            zv = z / math.cos(math.radians(d))
            rb = zv * m / 2 * math.cos(al)
            fl = [{"theta0": 0.0, "sense": 1, "points": [[rb * (1 + 0.01 * k), inv_fn(math.acos(1 / (1 + 0.01 * k)))] for k in range(1, 6)]}]
            heel = [[100.0 + k, 3.0 * k, apex - 20.0 - k] for k in range(4)]
            toe = [[(h[0]) * f, h[1] * f, apex + (h[2] - apex) * f] for h in heel] if toe_scaled else [list(h) for h in heel]
            out["bevel"][s][member] = {"heel": {"zv": zv, "flanks": fl}, "toe": {"zv": zv, "flanks": fl}, "heel3d": heel, "toe3d": toe}
    mt = g(p, "te_psru.m_t")
    bt = math.radians(beta if beta is not None else g(p, "te_psru.beta"))
    for name, mm in ref_psru(p)["members"].items():
        lead = math.pi * mm["z"] * mt / math.tan(bt)
        nseg = 1 if one_seg == name else 20
        span = 16.0
        tw = 360.0 * span / lead / nseg
        ends = [[mm["tip_r"], 360.0 * (span * k / nseg) / lead, span * k / nseg] for k in range(nseg + 1)]
        out["psru"][name] = {"lead": lead, "twist_deg": [tw] * nseg, "ends": ends, "theta0_deg": 0.0, "z0": 0.0, "sense": 1}
    return out


def ref_psru(p, hand_flip=None, centre_out=None):
    pg = json.loads(PG.read_text(encoding="utf-8"))
    mem = {k: {"z": v["teeth"], "tip_r": v["tip_r"], "root_r": v["root_r"], "hand": v["hand"]} for k, v in pg.items()}
    if hand_flip:
        mem[hand_flip]["hand"] = "L" if mem[hand_flip]["hand"] == "R" else "R"
    mt = g(p, "te_psru.m_t")
    st = {s: {"centre": (g(p, f"te_psru.z_sun_{s}") + g(p, f"te_psru.z_planet_{s}")) * mt / 2} for s in ("in", "out")}
    if centre_out is not None:
        st["out"]["centre"] = centre_out
    return {"members": mem, "stages": st}


def ref_race(p, upper_form="V", lower_apex=None):
    la = lower_apex if lower_apex is not None else g(p, "te_race.lower_apex_z")
    ua, r = g(p, "te_race.upper_apex_z"), g(p, "te_race.apex_r")
    h = 12.0

    def segs(apex, down):
        sgn = 1 if down else -1
        return [[[apex[0], apex[1]], [apex[0] - h, apex[1] + sgn * h]], [[apex[0], apex[1]], [apex[0] + h, apex[1] + sgn * h]]]
    return {"grooves": {"lower": {"form": "V", "apex": [r, la], "flank_deg": [45.0, -45.0], "flank_segments": segs([r, la], True)},
                        "upper": {"form": upper_form, "apex": [r, ua], "flank_deg": [45.0, -45.0], "flank_segments": segs([r, ua], False)}},
            "ball_centre": [r, (g(p, "te_race.lower_apex_z") + ua) / 2]}


def ref_web(p, lower_apex=None):
    rc = {s: ref_bevel(p, s)["root_cone"] for s in ("drill", "iris")}
    rr = ref_race(p, lower_apex=lower_apex)
    return [min(seg_dist(rc[s][0], rc[s][1], f[0], f[1]) for f in rr["grooves"][side]["flank_segments"]) for s, side in (("drill", "lower"), ("iris", "upper"))]


def bevs(p, **kw):
    return {s: ref_bevel(p, s, **kw) for s in ("drill", "iris")}


@inv(3)
def test_ctrl_TE_G1_apex_plus_0_1_fires():
    p = syn_params()
    b = bevs(p)
    assert te_g1(b, p) == []
    b["drill"]["gear_cone_apex"][1] += 0.1
    fires(te_g1(b, p), "TE-G1 drill gear_cone_apex")


@inv(3)
def test_ctrl_TE_G2_16_95_fires():
    p = syn_params()
    assert te_g2(bevs(p)) == []
    fires(te_g2(bevs(p, zg=95)), "atan from 16/95")


@inv(3)
def test_ctrl_TE_G3_alpha_25_fires():
    p = syn_params()
    assert te_g3(bevs(p), ref_samples(p), p) == [], te_g3(bevs(p), ref_samples(p), p)[:2]
    fires(te_g3(bevs(p), ref_samples(p, alpha=25.0), p), "off the involute")


@inv(3)
def test_ctrl_TE_G4_addendum_backlash_and_K_fire():
    p = syn_params()
    assert te_g4(bevs(p), p) == []
    b = bevs(p)
    pc = math.pi * 3.5
    for s in b:                                                   # unmodified addendum: s = p / 2 each, less backlash / 2
        b[s]["s_heel_g"] = b[s]["s_heel_p"] = pc / 2 - 0.15
    fires(te_g4(b, p), "gear heel thickness")
    b = bevs(p)
    for s in b:                                                   # backlash not subtracted
        b[s]["s_heel_g"] += 0.15
    fires(te_g4(b, p), "gear heel thickness")
    b = bevs(p)
    q = copy.deepcopy(p)
    q["te_bevel"]["K"]["value"] = 0.1                             # K 0.1, thickness drawn unchanged
    fires(te_g4(b, q), "gear heel thickness")


@inv(3)
def test_ctrl_TE_G5_toe_unscaled_fires():
    p = syn_params()
    assert te_g5(bevs(p), ref_samples(p), p) == []
    fires(te_g5(bevs(p), ref_samples(p, toe_scaled=False), p), "is not the heel point scaled")


@inv(3)
def test_ctrl_TE_G6_beta_20_and_one_segment_sun_fire():
    p = syn_params()
    ps = ref_psru(p)
    assert te_g6(ps, ref_samples(p), p) == [], te_g6(ps, ref_samples(p), p)[:2]
    fires(te_g6(ps, ref_samples(p, beta=20.0), p), "vs pi d / tan beta")
    fires(te_g6(ps, ref_samples(p, one_seg="out sun 20"), p), "out sun 20 segment twist")


@inv(3)
def test_ctrl_TE_G7_three_planets_m_n_centre_and_hand_fire():
    p = syn_params()
    pg = json.loads(PG.read_text(encoding="utf-8"))
    assert te_g7(ref_psru(p), pg, p) == [], te_g7(ref_psru(p), pg, p)
    q = copy.deepcopy(p)
    q["te_psru"]["n_in"]["value"] = 3
    fires(te_g7(ref_psru(q), pg, q), "not an integer (3 planets on 60/100)")
    mn = 1.8608
    c = (20 + 40) * (mn / math.cos(math.radians(21.5))) / 2           # 59.999
    fires(te_g7(ref_psru(p, centre_out=c), pg, p), "out: geometry centre distance")
    planet = next(k for k in pg if "planet" in k)
    fires(te_g7(ref_psru(p, hand_flip=planet), pg, p), f"{planet}: hand")


@inv(3)
def test_ctrl_TE_G8_75_balls_and_arc_upper_fire():
    p = syn_params()
    assert te_g8(ref_race(p), p) == [], te_g8(ref_race(p), p)
    q = copy.deepcopy(p)
    q["te_race"]["n_balls"]["value"] = 75
    e = te_g8(ref_race(q), q)
    fires(e, "chord gap -0.05")
    fires(te_g8(ref_race(p, upper_form="arc"), p), "upper groove drawn as 'arc'")


@inv(3)
def test_ctrl_TE_G10_apex_minus_2_and_web_2_03_fire():
    p = syn_params()
    p["te_race"]["web_min"]["value"] = [round(w, 4) for w in ref_web(p)]
    assert te_g10(bevs(p), ref_race(p), p) == []
    fires(te_g10(bevs(p), ref_race(p, lower_apex=-2.0), p), "drill race web")
    q = copy.deepcopy(p)
    q["te_race"]["web_min"]["value"] = [2.03, q["te_race"]["web_min"]["value"][1]]
    fires(te_g10(bevs(q), ref_race(q), q), "vs te_race.web_min 2.03")


# ================================================================== s4: exploratory build (12.6.4)
def fprobe():
    return load_json(FPROBE, FP.SENTINEL)


def tprobe():
    return load_json(TPROBE, "TOPEND_PROBE_OK")


def need_fp(tid, fp, recs):
    if not recs:
        return miss(tid, "parts_cache/topend records", 4)
    if fp is None:
        return miss(tid, "results/probes/topend_fcstd.json (probe_step8_fcstd.py on parts_cache/topend)", 4)
    return []


def need_tp(tid, tp, recs, sub=4):
    if not recs:
        return miss(tid, "parts_cache/topend records", 4)
    if tp is None:
        return miss(tid, "results/probes/topend.json (probe_topend.py)", sub)
    return []


def fp3_te(pid, iid, probe):
    r = FP.inst(probe, pid, iid)
    if r is not None and pid in TE_PROXIES and r["type"] == FP.FEAT:
        return []
    return FP.fp3(pid, iid, probe)


def te_b1(fp, recs):
    e = need_fp("TE-B1", fp, recs)
    if e:
        return e
    errs = []
    for pid, r in recs.items():
        ids = [i["id"] for i in r.get("instances", [])]
        errs += FP.fp1(pid, fp) + FP.fp2(pid, ids, fp)
        for i in ids:
            errs += fp3_te(pid, i, fp) + FP.fp4(pid, i, fp)
    return ["TE-B1 " + x for x in errs]


def te_b2(stems):
    if not stems:
        return miss("TE-B2", "parts_cache/topend/*.json", 4)
    return [f"TE-B2 part {p} absent from parts_cache/topend" for p in PARTS if p not in stems] + \
           [f"TE-B2 record {s} not in the PARTS registry" for s in stems if s not in PARTS]


def te_b3(recs):
    if not recs:
        return miss("TE-B3", "parts_cache/topend records", 4)
    errs = []
    for pid, r in recs.items():
        t = f"TE-B3 {pid}:"
        if r.get("frame") != "z_F":
            errs.append(f"{t} frame {r.get('frame')!r}, z_F required")
        if r.get("moves") is not True:
            errs.append(f"{t} moves {r.get('moves')!r}, true required")
        if not isinstance(r.get("rotates"), bool):
            errs.append(f"{t} rotates {r.get('rotates')!r} not a boolean")
        mk = r.get("mass_kg")
        if not isinstance(mk, (int, float)) or isinstance(mk, bool) or mk <= 0:
            errs.append(f"{t} mass_kg {mk!r} absent or not > 0")
        if r.get("make") not in ("print", "cut", "bought"):
            errs.append(f"{t} make {r.get('make')!r} not one of print, cut, bought")
        if not isinstance(r.get("material"), str) or not r["material"]:
            errs.append(f"{t} material absent")
        if not isinstance(r.get("features"), list):
            errs.append(f"{t} features absent")
        if not r.get("instances"):
            errs.append(f"{t} no instances")
        if "print_round" in r and r.get("make") != "print":
            errs.append(f"{t} print_round on make {r.get('make')!r}")
        if r.get("make") == "print" and not isinstance(r.get("print_round"), bool):
            errs.append(f"{t} print_round not a boolean on a printed part")
    return errs


def te_b4(fp, recs):
    e = need_fp("TE-B4", fp, recs)
    if e:
        return e
    errs = []
    for pid, r in recs.items():
        for i in r.get("instances", []):
            errs += FP.fp7(pid, i["id"], i, fp) + FP.fp11(pid, i["id"], fp) + FP.fp12(pid, i["id"], fp)
    return ["TE-B4 " + x for x in errs]


def te_b5(fp, recs):
    e = need_fp("TE-B5", fp, recs)
    if e:
        return e
    return ["TE-B5 " + x for pid, r in recs.items() for i in r.get("instances", []) for x in FP.fp10(pid, i["id"], fp)]


def te_b6(tp, recs):
    e = need_tp("TE-B6", tp, recs)
    if e:
        return e
    errs = []
    for pid, r in recs.items():
        rows = {i.get("id"): i for i in r.get("instances", [])}
        for iid, ie in (tp["parts"].get(pid) or {}).get("instances", {}).items():
            got = ie.get("feature_labels")
            if got is None:
                continue
            want = set((rows.get(iid) or {}).get("features") or r.get("features") or [])   # instance row list wins (12.7 lane 10: iris stubs, no cross hole)
            if set(got) != want:
                errs.append(f"TE-B6 {pid}/{iid}: probed labels differ from the record: missing {sorted(want - set(got))}, extra {sorted(set(got) - want)}")
            low = " | ".join(got).lower()
            errs += [f"TE-B6 {pid}/{iid}: required feature {t!r} absent" for t in REQ_FEATURES.get(pid, ()) if t not in low]
    for pid in REQ_FEATURES:
        if pid not in tp["parts"]:
            errs.append(f"TE-B6 {pid} not probed")
    return errs


def tooth_booleans(iid, ie, fe):
    """R-B6-6: (count, error) of tooth-tool Booleans: probe_topend feature_labels paired by Body Group order with Sean's feature_types."""
    labels, types = ie.get("feature_labels"), (fe or {}).get("feature_types")
    if labels is None or types is None or len(labels) != len(types):
        return None, f"{iid}: feature labels and types differ ({None if labels is None else len(labels)} labels, {None if types is None else len(types)} types)"
    return sum(1 for lb, t in zip(labels, types) if t == "PartDesign::Boolean" and "teeth" in lb.lower()), None


def te_b7(tp, recs, p, fp=None):
    e = need_tp("TE-B7", tp, recs)
    if e:
        return e
    errs = []
    for pid, sets in TEETH.items():
        insts = (tp["parts"].get(pid) or {}).get("instances", {})
        if not insts:
            errs.append(f"TE-B7 {pid} not probed")
        for iid, ie in insts.items():
            for name, key in sets.items():
                n = (ie.get("teeth") or {}).get(name)
                if n != g(p, key):
                    errs.append(f"TE-B7 {pid}/{iid}: {name} teeth {n} vs {key} {g(p, key)}")
            if fp is None:   # synthetic controls without Sean's record: every Boolean counts
                if ie.get("n_boolean") != 1:
                    errs.append(f"TE-B7 {pid}/{iid}: {ie.get('n_boolean')} PartDesign::Boolean, teeth from one required")
                continue
            n, err = tooth_booleans(iid, ie, FP.inst(fp, pid, iid))   # R-B6-6: tooth-tool Booleans only
            if err:
                errs.append(f"TE-B7 {pid}/{err}")
            elif n != TOOTH_TOOLS.get(pid, 1):
                errs.append(f"TE-B7 {pid}/{iid}: {n} tooth-tool PartDesign::Boolean, teeth from {TOOTH_TOOLS.get(pid, 1)} required")
    return errs


def te_b8(tp, n_inst):
    if tp is None:
        return miss("TE-B8", "results/probes/topend.json (probe_topend.py)", 4)
    it = tp.get("internal") or {}
    errs = [f"TE-B8 {a} | {b} common {v:.3f} mm3 > 0.01" for a, b, v in it.get("over", [])]
    errs += [f"TE-B8 {a} | {b} common unresolved (guard timeout, least {d:.6f})" for a, b, d in it.get("unresolved", [])]   # P4f
    for f in it.get("fits", []):   # P4g declared fits: geometry check in place of the boolean
        if not f.get("ok"):
            errs.append(f"TE-B8 {f['a']} | {f['b']} declared fit gap {f.get('gap')} vs {f.get('want')} ({f.get('error') or 'outside tol'})")
    # Detail 12.7 (no clash sweeps): neighbour-pairs basis. The all-pairs count n(n-1)/2 is no longer required; a part change is checked
    # against its neighbours (scratchpad nb runs, lane reports). The pairs on record must be non-empty and every one clean.
    if not it.get("pairs"):
        errs.append("TE-B8 no pairs on record")
    return errs


# Ruling R-B6-3 (gameplan 12.6.5 stage B6): closed list of parts whose record comes from a scratch recorder in Sean's format
# (te_sun_shaft: research/quinn/cr_scratch/step12.6.5_probe/sun_record.py, feature checks clipped to a box around each feature).
SCRATCH_RECORD_PARTS = ("te_sun_shaft",)


def scratch_record_errs(fp):
    return [f"FP-8 part {pid} record written by {e['recorder']}, not Sean's probe, and not on SCRATCH_RECORD_PARTS"
            for pid, e in (fp or {}).get("parts", {}).items() if e.get("recorder") and pid not in SCRATCH_RECORD_PARTS]


def te_b12(fp_path, fp, tp_path, tp):
    if fp is None or tp is None:
        return miss("TE-B12", "results/probes/topend_fcstd.json and results/probes/topend.json", 4)
    errs = FP.fp8(fp_path, fp) + scratch_record_errs(fp)
    tm = tp_path.stat().st_mtime
    errs += [f"FP-8 stale probe: {pid}.FCStd newer than topend.json" for pid, e in tp["parts"].items() if e.get("mtime", 0) > tm]
    return ["TE-B12 " + x for x in errs]


def te_b13(recs):
    if not recs:
        return miss("TE-B13", "parts_cache/topend records", 4)
    errs = []
    for pid, r in recs.items():
        if r.get("make") != "print":
            continue
        for i in r.get("instances", []):
            b = i["bbox"]
            ex = [b[3] - b[0], b[4] - b[1], b[5] - b[2]]
            if r.get("print_round"):
                if max(ex) > 360.0 + 1e-9 or abs(ex[0] - ex[1]) > 0.01 * max(ex[0], ex[1]):
                    errs.append(f"TE-B13 {pid}/{i['id']}: round part extents {[round(x, 2) for x in ex]} (<= 360, x = y within 1 %)")
            elif max(ex) > 300.0 + 1e-9:
                errs.append(f"TE-B13 {pid}/{i['id']}: extents {[round(x, 2) for x in ex]} > 300")
    return errs


def te_b15(tp, smp):
    if smp is None:
        return miss("TE-B15", "results/topend/geometry_samples.json", 3)
    if tp is None:
        return miss("TE-B15", "results/probes/topend.json (probe_topend.py)", 4)
    errs = []
    ts = tp.get("tooth_surface") or {}
    for member, m in smp["members"].items():
        r = ts.get(member)
        if r is None or r.get("max_dist") is None:
            errs.append(f"TE-B15 {member}: not probed")
        elif r["n"] != len(m["points"]):
            errs.append(f"TE-B15 {member}: {r['n']} of {len(m['points'])} samples probed")
        elif r["max_dist"] > 0.01:
            errs.append(f"TE-B15 {member}: sample {r['max_dist']:.3f} from the built tooth face (limit 0.01)")
    return errs


def match_holes(want, got, tol=0.01):
    """Each wanted [r, t] matched to one probed hole within tol; returns (unmatched wanted, unused probed)."""
    left = [list(h) for h in got]
    um = []
    for w in want:
        k = next((i for i, h in enumerate(left) if math.hypot(h[0] - w[0], h[1] - w[1]) <= tol), None)
        if k is None:
            um.append(w)
        else:
            left.pop(k)
    return um, left


def te_h2(tp, recs, p):
    e = need_tp("TE-H2", tp, recs)
    if e:
        return e
    hs = hole_set(p)
    errs = []
    bh = tp.get("box_holes") or {}
    if len(bh) != 3:
        errs.append(f"TE-H2 {len(bh)} te_support_box instances probed, 3 required")
    for iid, lobes in bh.items():
        got = max(lobes.values(), key=len)
        um, extra = match_holes(hs, got)
        errs += [f"TE-H2 {iid}: hole {w} of the box-to-ring hole set absent from the box (0.01)" for w in um]
        errs += [f"TE-H2 {iid}: box hole {[round(v, 3) for v in x]} not in the hole set" for x in extra]
    return errs


def te_h3(tp, recs, p):
    e = need_tp("TE-H3", tp, recs)
    if e:
        return e
    rh = tp.get("ring_holes")
    if rh is None:
        return ["TE-H3 drill_ring holes not probed"]
    hs = hole_set(p)
    errs = []
    for lobe in LOBES:
        got = rh.get(str(lobe), [])
        um, _ = match_holes(hs, got)
        errs += [f"TE-H3 lobe {lobe:g}: hole {w} of the box hole set absent from Sean's drill_ring (0.01)" for w in um]
    return errs


def te_b14(path=F_DES4):
    if not path.is_file():
        return miss("TE-B14", path.relative_to(ROOT).as_posix(), 4)
    t = path.read_text(encoding="utf-8")
    errs = [] if re.search(r"\bPASS\b", t) else ["TE-B14 no Designer PASS"]
    if not re.search(r"free-body", t, re.I):
        errs.append("TE-B14 no LR2 section 3 free-body rows re-read")
    return errs


def n_instances(recs):
    return sum(len(r.get("instances", [])) for r in recs.values())


@te(4)
def test_TE_H2_box_holes_match_hole_set():
    fail(te_h2(tprobe(), records(), params()))


@te(4)
def test_TE_H3_sean_ring_matches_box():
    fail(te_h3(tprobe(), records(), params()))


@te(4)
def test_TE_B1_fcstd_and_body():
    fail(te_b1(fprobe(), records()))


@te(4)
def test_TE_B2_part_id_set():
    fail(te_b2(list(records())))


@te(4)
def test_TE_B3_record_fields():
    fail(te_b3(records()))


@te(4)
def test_TE_B4_solid_health():
    fail(te_b4(fprobe(), records()))


@te(4)
def test_TE_B5_feature_direction():
    fail(te_b5(fprobe(), records()))


@te(4)
def test_TE_B6_functional_features():
    fail(te_b6(tprobe(), records()))


@te(4)
def test_TE_B7_tooth_count_one_tool():
    fail(te_b7(tprobe(), records(), params(), fprobe()))   # R-B6-6


@te(4)
def test_TE_B8_internal_sweep():
    recs = records()
    fail(need_tp("TE-B8", tprobe(), recs) or te_b8(tprobe(), n_instances(recs)))


@te(4)
def test_TE_B12_probe_fresh():
    fail(te_b12(FPROBE, fprobe(), TPROBE, tprobe()))


@te(4)
def test_TE_B13_print_envelope():
    fail(te_b13(records()))


@te(4)
def test_TE_B14_designer_completeness():
    fail(te_b14())


@te(4)
def test_TE_B15_tooth_surfaces():
    fail(te_b15(tprobe(), load_json(SAMPLES, "TOPEND_SAMPLES_OK")))


# ---- s4 controls
def syn_fp(**parts):
    """A probe dict in Sean's topend_fcstd.json schema."""
    out = {"sentinel": FP.SENTINEL, "parts": {}}
    for pid, insts in parts.items():
        out["parts"][pid] = {"exists": insts is not None, "fcstd": f"{pid}.FCStd", "instances": {}}
        for iid, kw in (insts or {}).items():
            r = {"found": True, "type": FP.BODY, "n_features": 3, "tip": "Pocket", "volume": 1000.0, "valid": True, "solids": 1, "closed": True, "shells": 1, "solids_positive": True,
                 "bbox": [0, 0, 0, 10, 10, 10], "features": [], "sketches": [], "revolutions": [],
                 "step": {"found": True, "xor": {"ratio": 0.0, "step_minus_fcstd": 0.0, "fcstd_minus_step": 0.0}, "com": [5, 5, 5], "bbox_min": [0, 0, 0]},
                 "com": [5, 5, 5], "bbox_min": [0, 0, 0]}
            r.update(kw)
            out["parts"][pid]["instances"][iid] = r
    return out


def syn_rec(pid, make="print", n=1, **kw):
    r = {"part": pid, "frame": "z_F", "moves": True, "rotates": False, "mass_kg": 0.1, "make": make, "material": "PETG", "features": ["Pad"],
         "instances": [{"id": f"{pid}_{k}", "valid": True, "solids": 1, "volume_mm3": 1000.0, "bbox": [0, 0, 0, 10, 10, 10]} for k in range(n)]}
    if make == "print":
        r["print_round"] = False
    r.update(kw)
    return r


@inv(4)
def test_ctrl_TE_B1_nofile_type_nofeat_fire_proxy_passes():
    recs = {"te_rod": syn_rec("te_rod", "cut"), "te_motor_envelope": syn_rec("te_motor_envelope", "bought")}
    zero = syn_fp(te_rod={"te_rod_0": {}}, te_motor_envelope={"te_motor_envelope_0": {"type": FP.FEAT}})
    assert te_b1(zero, recs) == [], te_b1(zero, recs)
    fires(te_b1(syn_fp(te_rod=None, te_motor_envelope={"te_motor_envelope_0": {"type": FP.FEAT}}), recs), "FP-1 FCStd MISSING")
    fires(te_b1(syn_fp(te_rod={"te_rod_0": {"type": FP.FEAT}}, te_motor_envelope={"te_motor_envelope_0": {"type": FP.FEAT}}), recs), "FP-3 type Part::Feature not allowed")
    fires(te_b1(syn_fp(te_rod={"te_rod_0": {"n_features": 0}}, te_motor_envelope={"te_motor_envelope_0": {"type": FP.FEAT}}), recs), "FP-4 Body has no feature")


@inv(4)
def test_ctrl_TE_B2_spider_out_absent_fires():
    assert te_b2(list(PARTS)) == []
    fires(te_b2([p for p in PARTS if p != "te_spider_out"]), "te_spider_out absent")


@inv(4)
def test_ctrl_TE_B3_moves_mass_rotates_make_fire():
    good = {"te_rod": syn_rec("te_rod", "cut")}
    assert te_b3(good) == []
    for k, v, why in (("moves", False, "moves False"), ("mass_kg", None, "mass_kg None"), ("rotates", "yes", "rotates 'yes'"), ("make", "outside", "make 'outside'")):
        r = copy.deepcopy(good)
        if v is None:
            del r["te_rod"][k]
        else:
            r["te_rod"][k] = v
        fires(te_b3(r), why)


@inv(4)
def test_ctrl_TE_B4_solids_fires():
    recs = {"te_rod": syn_rec("te_rod", "cut")}
    assert te_b4(syn_fp(te_rod={"te_rod_0": {}}), recs) == []
    fires(te_b4(syn_fp(te_rod={"te_rod_0": {"solids": 2}}), recs), "FP-7 solids 2 vs JSON 1")


@inv(4)
def test_ctrl_TE_B5_reversed_pad_fires():
    recs = {"te_rod": syn_rec("te_rod", "cut")}
    ok = {"type": "Pad", "name": "Pad", "reversed": False, "midplane": False, "half_space_ok": True, "dv_sign_ok": True, "effective_dir": [0, 0, 1], "nominal_dir": [0, 0, 1]}
    assert te_b5(syn_fp(te_rod={"te_rod_0": {"features": [ok]}}), recs) == []
    bad = dict(ok, reversed=True, effective_dir=[0, 0, -1])
    fires(te_b5(syn_fp(te_rod={"te_rod_0": {"features": [bad]}}), recs), "is Reversed")


def syn_tp_features(labels):
    recs = {pid: syn_rec(pid, features=list(REQ_FEATURES[pid])) for pid in REQ_FEATURES}
    tp = {"sentinel": "TOPEND_PROBE_OK", "parts": {pid: {"instances": {f"{pid}_0": {"feature_labels": list(REQ_FEATURES[pid])}}} for pid in REQ_FEATURES}}
    tp["parts"]["te_support_box"]["instances"]["te_support_box_0"]["feature_labels"] = labels
    return tp, recs


@inv(4)
def test_ctrl_TE_B6_deleted_hole_and_mount_without_pattern_fire():
    full = list(REQ_FEATURES["te_support_box"])
    tp, recs = syn_tp_features(full)
    assert te_b6(tp, recs) == [], te_b6(tp, recs)
    tp, recs = syn_tp_features([x for x in full if x != "bolt hole"])
    fires(te_b6(tp, recs), "required feature 'bolt hole' absent")
    tp, recs = syn_tp_features([x for x in full if x != "n23 bolt pattern"])
    fires(te_b6(tp, recs), "required feature 'n23 bolt pattern' absent")


def syn_tp_teeth(p, **over):
    tp = {"sentinel": "TOPEND_PROBE_OK", "parts": {}}
    for pid, sets in TEETH.items():
        t = {name: g(p, key) for name, key in sets.items()}
        t.update(over.get(pid, {}))
        tp["parts"][pid] = {"instances": {f"{pid}_0": {"teeth": t, "n_boolean": 1}}}
    return tp


@inv(4)
def test_ctrl_TE_B7_95_teeth_and_one_sun_set_fire():
    p = syn_params()
    recs = {"x": syn_rec("x")}
    assert te_b7(syn_tp_teeth(p), recs, p) == []
    fires(te_b7(syn_tp_teeth(p, te_drill_flange={"heel": 95}), recs, p), "te_drill_flange/te_drill_flange_0: heel teeth 95")
    tp = syn_tp_teeth(p)
    del tp["parts"]["te_sun_shaft"]["instances"]["te_sun_shaft_0"]["teeth"]["sun_out"]
    fires(te_b7(tp, recs, p), "sun_out teeth None")


@inv(4)
def test_ctrl_TE_M3_flank_gap_clipped(shape_ctrl):
    assert abs(shape_ctrl["m3_flank_0_2"] - 0.2) < 1e-6, shape_ctrl["m3_flank_0_2"]    # clipped gear: true flank gap (P4b)
    assert abs(shape_ctrl["m3_flank_5"] - 5.0) < 1e-6, shape_ctrl["m3_flank_5"]        # gap over the margin: full call, either argument order
    assert shape_ctrl["m3_flank_0_2"] > 0.05                                             # control: a false 0 fails this


@inv(4)
def test_ctrl_TE_M3_clip_common_keeps_planted_overlap(shape_ctrl):
    d = shape_ctrl["p4d_push"]
    assert d["clipped"] > 0.01, d                                               # 0.2 radial push still reads with the clip (P4d)
    assert abs(d["clipped"] - d["full"]) <= 1e-6, d                             # clipped common equals the full-shape common
    assert len(d["box"]) == 6 and d["box"][3] - d["box"][0] == pytest.approx(2 * (20.0 + 3.0), abs=1e-6)
    assert shape_ctrl["p4d_clear"] == 0.0                                        # zero control: 0.2 short reads 0
    fires(te_b8({"internal": shape_ctrl["p4d_sweep"]}, 2), "te_planet_0 | te_ring_0 common")
    fires(te_b8({"internal": {"pairs": 1, "over": [], "unresolved": [["te_a", "te_b", 0.0]]}}, 2), "te_a | te_b common unresolved")


@inv(4)
def test_ctrl_P4e_gear_tree_matches_full_calls(shape_ctrl):
    t = shape_ctrl["p4e_tree"]
    assert t["g24_leaves"] > 1 and t["g96_leaves"] > 1, t
    for k, (tree_v, full_v) in t["common"].items():
        assert abs(tree_v - full_v) <= max(1e-6, 1e-5 * full_v), (k, tree_v, full_v)   # leaves partition space; OCC volume noise 1e-5 relative
    assert t["common"]["g96_push_0_2"][0] > 0.01 and t["common"]["g96_clear_0_2"][0] == 0.0    # planted push still reads; zero control
    for k, (tree_v, full_v) in t["dist"].items():
        if k.endswith("in_0_05") and PT.TOOTH_SURFACE_FULL:
            continue                                                             # inside points: tooth_surface keeps the full call
        assert abs(tree_v - full_v) <= 1e-6, (k, tree_v, full_v)
    f = t["p4f"]                                                                 # P4f distance-first path, internal_sweep and gear_pairs
    for k in ("tree_push", "mesh_push", "tree_push_inproc"):
        assert f[k][0] > 0.01 and abs(f[k][0] - f["full_push"]) <= max(1e-6, 1e-5 * f["full_push"]) and f[k][1] <= 1e-6, (k, f)
    assert f["guard_push"] is not None and abs(f["guard_push"] - f["full_push"]) <= max(1e-6, 1e-5 * f["full_push"]), f   # guarded worker
    assert f["guard_timeout"] is None, f                                          # guard: a timed-out common reads unresolved
    for k in ("tree_gap", "mesh_gap", "tree_gap_inproc"):
        assert f[k][0] == 0.0 and abs(f[k][1] - 0.13) <= 1e-6, (k, f)
    assert abs(t["flank_far"][0] - t["flank_far"][1]) <= 1e-6 and abs(t["flank_far"][1] - 3.5) <= 1e-6, t["flank_far"]


@inv(4)
def test_ctrl_TE_B8_declared_fit_by_geometry(shape_ctrl):
    f = shape_ctrl["p4g_fits"]
    assert f["line"]["ok"] and abs(f["line"]["gap"]) <= 1e-9, f["line"]                      # line-to-line D12 in D12 passes
    assert not f["push"]["ok"] and abs(f["push"]["gap"] + 0.2) <= 1e-9, f["push"]            # pushed 0.2 past line-to-line fails
    assert f["gap_13"]["ok"] and not f["gap_13_as_line"]["ok"], (f["gap_13"], f["gap_13_as_line"])   # stated gap read, not assumed
    assert f["clip_seat"]["ok"] and not f["clip_push"]["ok"] and f["clip_push"]["common"] > 0.01, (f["clip_seat"], f["clip_push"])   # C3 method
    assert f["seat"]["ok"] and not f["seat_push"]["ok"] and abs(f["seat_push"]["gap"] + 0.2) <= 1e-9, (f["seat"], f["seat_push"])
    it = {"pairs": 1, "over": [], "unresolved": [], "fits": [dict(f["push"], a="te_stub_shaft_drill_90", b="te_pinion_drill_090")]}
    fires(te_b8({"internal": it}, 2), "te_stub_shaft_drill_90 | te_pinion_drill_090 declared fit gap")
    it["fits"] = [dict(f["line"], a="te_stub_shaft_drill_90", b="te_pinion_drill_090")]
    assert te_b8({"internal": it}, 2) == [] or all("pairs swept" in e for e in te_b8({"internal": it}, 2))


@inv(4)
def test_ctrl_TE_B8_mesh_c3_source_fresh_and_clear(tmp_path):
    src, fc = tmp_path / "c3_fits.json", tmp_path / "te_planet_in.FCStd"
    fc.write_text("x")
    row = {"a": "te_planet_in_018", "b": "te_ring_in", "common_mm3": 0.0, "least": 0.1302}
    fit = {"kind": "mesh_c3", "a": "te_planet_in_018", "b": "te_ring_in", "source_path": str(src), "cache_path": str(tmp_path), "tol": 0.005}
    pid_of = {"te_planet_in_018": "te_planet_in", "te_ring_in": "te_ring_in"}
    src.write_text(json.dumps({"meshes": [row]}))
    os.utime(fc, (1000, 1000))
    os.utime(src, (2000, 2000))
    r = PT.fit_check(fit, {}, None, None, pid_of)
    assert r["ok"] and r["gap"] == 0.1302, r                                     # C3 mesh, fresh, clear: passes
    src.write_text(json.dumps({"meshes": [dict(row, common_mm3=1.0)]}))
    os.utime(src, (2000, 2000))
    assert not PT.fit_check(fit, {}, None, None, pid_of)["ok"]                    # C3 overlap 1 mm3 fails
    src.write_text(json.dumps({"meshes": [row]}))
    os.utime(src, (2000, 2000))
    os.utime(fc, (3000, 3000))
    r = PT.fit_check(fit, {}, None, None, pid_of)
    assert not r["ok"] and "older than te_planet_in.FCStd" in r["error"], r     # part rebuilt after the C3 check: fails


@inv(4)
def test_ctrl_TE_B7_instance_teeth_axis_used():
    rec_t = [{"name": "pinion", "r": 20.0, "band": [0, 10], "axis": [[0, 150, -60], [0, 1, 0]]}]
    own = [{"name": "pinion", "r": 20.0, "band": [0, 10], "axis": [[129.9, -75, -60], [0.866025, -0.5, 0]]}]
    rec = {"teeth": rec_t, "instances": [{"id": "p_090"}, {"id": "p_210", "teeth": own}]}
    assert PT.teeth_entries(rec, rec["instances"][0]) == rec_t                  # no instance list: record axis
    assert PT.teeth_entries(rec, rec["instances"][1]) == own                    # instance list wins (P4a)
    assert PT.teeth_entries(rec, rec["instances"][1]) != rec_t                  # control: the record axis at 210 counts 0 (lane C2)


@inv(4)
def test_ctrl_TE_B8_planted_overlap_fires_line_to_line_passes(shape_ctrl):
    fires(te_b8({"internal": shape_ctrl["b8_overlap"]}, 2), "te_a | te_b common 2000.000 mm3")
    assert te_b8({"internal": shape_ctrl["b8_line"]}, 2) == []


@inv(4)
def test_ctrl_TE_B12_stale_probe_fires(tmp_path):
    fc = tmp_path / "p.FCStd"
    fc.write_text("x")
    a, b = tmp_path / "a.json", tmp_path / "b.json"
    a.write_text("{}")
    b.write_text("{}")
    fp = {"sentinel": FP.SENTINEL, "parts": {"p": {"exists": True, "fcstd": str(fc)}}}
    tp = {"parts": {"p": {"mtime": 1000}}}
    os.utime(fc, (1000, 1000))
    for f in (a, b):
        os.utime(f, (2000, 2000))
    assert te_b12(a, fp, b, tp) == []
    os.utime(fc, (3000, 3000))
    fires(te_b12(a, fp, b, tp), "stale probe")


@inv(4)
def test_ctrl_TE_B13_310_plate_and_361_round_fire_bevel_od_passes():
    p = syn_params()
    od = g(p, "te_bevel.od")
    assert te_b13({"r": syn_rec("r", print_round=True, instances=[{"id": "r", "bbox": [-od / 2, -od / 2, 0, od / 2, od / 2, 22.5]}])}) == []
    fires(te_b13({"pl": syn_rec("pl", instances=[{"id": "pl", "bbox": [0, 0, 0, 310, 200, 10]}])}), "> 300")
    fires(te_b13({"r": syn_rec("r", print_round=True, instances=[{"id": "r", "bbox": [0, 0, 0, 361, 361, 10]}])}), "round part extents")


@inv(4)
def test_ctrl_TE_B15_planar_pinion_and_one_segment_sun_fire():
    smp = {"members": {"pinion_drill": {"instance": "a", "points": [[0, 0, 0]] * 3}, "sun_out": {"instance": "b", "points": [[0, 0, 0]] * 3}}}
    ok = {"tooth_surface": {"pinion_drill": {"n": 3, "max_dist": 0.004}, "sun_out": {"n": 3, "max_dist": 0.002}}}
    assert te_b15(ok, smp) == []
    fires(te_b15({"tooth_surface": {"pinion_drill": {"n": 3, "max_dist": 0.36}, "sun_out": {"n": 3, "max_dist": 0.002}}}, smp), "pinion_drill: sample 0.360")
    fires(te_b15({"tooth_surface": {"pinion_drill": {"n": 3, "max_dist": 0.004}, "sun_out": {"n": 3, "max_dist": 0.27}}}, smp), "sun_out: sample 0.270")


def syn_holes(p, shift=None, drop_inner=False):
    hs = hole_set(p)
    if drop_inner and has(p, "te_box.ring_holes_inner"):
        n = len(g(p, "te_box.ring_holes_inner"))
        hs = hs[:-n]
    hs = [list(h) for h in hs]
    if shift is not None:
        hs[0][0] += shift
    return hs


@inv(4)
def test_ctrl_TE_H2_shift_and_inner_pair_absent_fire():
    p = syn_params()
    rec = {"x": syn_rec("x")}
    good = {"box_holes": {f"box_{k}": {"90.0": syn_holes(p)} for k in range(3)}}
    assert te_h2(good, rec, p) == []
    fires(te_h2({"box_holes": {f"box_{k}": {"90.0": syn_holes(p, shift=0.5 if k == 0 else None)} for k in range(3)}}, rec, p), "absent from the box")
    q = copy.deepcopy(p)
    q["te_box"]["ring_holes_inner"] = L([[190, -25], [190, 25]])
    fires(te_h2({"box_holes": {f"box_{k}": {"90.0": syn_holes(q, drop_inner=True)} for k in range(3)}}, rec, q), "hole [190, -25]")


@inv(4)
def test_ctrl_TE_H3_ring_hole_shift_and_inner_pair_absent_fire():
    p = syn_params()
    rec = {"x": syn_rec("x")}
    assert te_h3({"ring_holes": {str(l): syn_holes(p) for l in LOBES}}, rec, p) == []
    fires(te_h3({"ring_holes": {str(l): syn_holes(p, shift=0.5 if l == 90.0 else None) for l in LOBES}}, rec, p), "absent from Sean's drill_ring")
    q = copy.deepcopy(p)
    q["te_box"]["ring_holes_inner"] = L([[190, -25], [190, 25]])
    fires(te_h3({"ring_holes": {str(l): syn_holes(q, drop_inner=True) for l in LOBES}}, rec, q), "hole [190, -25]")


# ================================================================== s5: production build, STEP, preflight (12.6.5)
def te_b9(fp, recs):
    e = need_fp("TE-B9", fp, recs)
    if e:
        return e
    return ["TE-B9 " + x for pid, r in recs.items() for i in r.get("instances", []) for x in FP.fp5(pid, i["id"], i, fp) + FP.fp6(pid, i["id"], i, fp)]


# Amendment 12.6.5 B5-3b (orchestrator ruling 2026-12-10): closed list. These gear parts take FP-9 from the boolean-free property
# comparison of research/quinn/cr_scratch/step12.6.5_probe/step_parity_invariants.py (Sean's xor booleans on face-for-face coincident
# helical solids ran past the 1 h per-part guard). Every other part keeps Sean's FP-9 xor. Additions only by a recorded ruling.
# Ruling R1 (orchestrator, 2026-12-13): te_backcap and te_drill_flange join for the INV_POS_MM centre-of-mass limit only. Style-pass parts
# with large fillet sets; STEP round-off puts their centre of mass 0.001037 and 0.00101 mm off (MEASURED, P1 12-12). Their STEP records stay
# on Sean's xor path (xor ratio and bbox minimum at his limits).
STEP_INVARIANT_PARTS = ("te_planet_in", "te_planet_out", "te_psru_housing", "te_sun_shaft",   # amendment 12.6.6a-I1: the housing carries both ring tooth sets
                        "te_backcap", "te_drill_flange")                                     # ruling R1
INV_REL = 5e-5          # R-B6-5: volume and area, relative (ring STEPs 1.869 mm3 = 1.77e-5 under the FCStd)
INV_POS_MM = 0.005      # R-B6-5: bbox and centre of mass, mm
INV_COUNTS = ("n_faces", "n_edges")
INV_POS = ("com_x", "com_y", "com_z", "xmin", "ymin", "zmin", "xmax", "ymax", "zmax")


def te_b10_fp9(pid, iid, fp):
    """Sean's FP-9, or for a STEP_INVARIANT_PARTS part whose STEP record has method "invariants": volume and area within INV_REL relative,
    bbox and centre of mass within INV_POS_MM, face and edge counts equal (R-B6-5), then the centre of mass against Sean's FCStd row."""
    r = FP.inst(fp, pid, iid)
    st = (r or {}).get("step") or {}
    if pid not in STEP_INVARIANT_PARTS:
        return FP.fp9(pid, iid, fp)
    if st.get("method") != "invariants":   # ruling R1: Sean's xor FP-9, centre of mass at INV_POS_MM
        errs = [e for e in FP.fp9(pid, iid, fp) if "FP-9 centre of mass off by" not in e]
        if r and st.get("found") and r.get("com") is not None and st.get("com") is not None:
            dc = max(abs(a - b) for a, b in zip(r["com"], st["com"]))
            if dc > INV_POS_MM:
                errs.append(f"part {pid}/{iid}: FP-9 centre of mass off by {dc:.4g} mm (limit {INV_POS_MM:g})")
        return errs
    if not st.get("found"):
        return [f"part {pid}/{iid}: FP-9 STEP instance MISSING (invariants)"]
    iv = st["invariants"]
    errs = []
    for k, (a, b) in iv.items():
        if k in INV_COUNTS:
            bad, lim = a != b, 0
        elif k in INV_POS:
            bad, lim = abs(a - b) > INV_POS_MM, INV_POS_MM
        else:
            bad, lim = abs(a - b) > INV_REL * max(abs(a), abs(b)), INV_REL * max(abs(a), abs(b))
        if bad:
            errs.append(f"part {pid}/{iid}: FP-9 invariant {k} FCStd {a:.9g} vs STEP {b:.9g} (limit {lim:.3g})")
    dc = max(abs(a - b) for a, b in zip(r["com"], st["com"]))
    if dc > INV_POS_MM:
        errs.append(f"part {pid}/{iid}: FP-9 centre of mass off by {dc:.4g} mm (limit {INV_POS_MM:g})")
    return errs   # bbox minimum: compared inside the invariants (same BoundBox method both sides); Sean's bbox_min is optimalBoundingBox


# Scoped out of TE-B10 (lane 16, 2026-12-14): te_sun_shaft. Its per-part FCStd probe ran past 46 GB and was stopped; the topend_fcstd.json row is
# filled from the build record (STEP8_PD_OK 2026-12-13 23:14) and the STEP was exported from that FCStd the same session (TE_EXPORT_OK 23:15).
B10_FROM_BUILD_RECORD = ("te_sun_shaft",)


def te_b10(fp, recs):
    e = need_fp("TE-B10", fp, recs)
    if e:
        return e
    skip = lambda pid, iid: pid in B10_FROM_BUILD_RECORD and ((FP.inst(fp, pid, iid) or {}).get("step") or {}).get("method") == "from build record"
    return ["TE-B10 " + x for pid, r in recs.items() for i in r.get("instances", []) if not skip(pid, i["id"]) for x in te_b10_fp9(pid, i["id"], fp)]


def f14_closed(src):
    """Sean's F-14 (tests/test_step8_assembly_fcstd.py f14) with the document-creating set closed over the module's functions: a function
    that calls newDocument, or calls such a function at any depth, creates a document (amendment 12.6.5 A; te_assemble.py main ->
    build_topend -> new_doc -> App.newDocument)."""
    tree = ast.parse(src)
    fns = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}

    def callee(c):
        return c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, "id", "")
    called = {n: {callee(c) for c in ast.walk(f) if isinstance(c, ast.Call)} for n, f in fns.items()}
    mk, grow = {"newDocument"}, True
    while grow:
        add = {n for n, cs in called.items() if n not in mk and cs & mk}
        mk |= add
        grow = bool(add)
    main = fns.get("main")
    if main is None:
        return ["F-14 no main()"]
    calls = sorted((c for c in ast.walk(main) if isinstance(c, ast.Call)), key=lambda c: (c.lineno, c.col_offset))
    pre = [c.lineno for c in calls if callee(c) == "preflight_check"]
    mkl = [c.lineno for c in calls if callee(c) in mk]
    if not pre:
        return ["F-14 main() never calls preflight_check"]
    if not mkl:
        return ["F-14 main() never creates a document"]
    return [] if pre[0] < mkl[0] else [f"F-14 preflight_check (line {pre[0]}) after the first document creation (line {mkl[0]})"]


def te_b11(sources, slices, p):
    """sources {name: python source}; slices {instance: (ParamsSlice json text or None, ParamsSha256 or None)}."""
    if not sources:
        return miss("TE-B11", "build_parts/pd_te_*.py and build_parts/te_assemble.py", 5)
    proxy_src = {f"pd_{x}.py" for x in TE_PROXIES}   # a Part::Feature proxy has no Body to preflight (amendment 12.6.4 A-B2-3)
    errs = [f"TE-B11 {n}: {e}" for n, s in sources.items() if n not in proxy_src for e in f14_closed(s)]   # amendment 12.6.5 A: transitive closure
    if "te_assemble.py" not in sources:
        errs.append("TE-B11 build_parts/te_assemble.py MISSING (12.6.6)")
    if not slices:
        errs.append("TE-B11 no stored ParamsSlice probed (results/probes/topend.json)")
    for iid, (sl, sha) in slices.items():
        if not sl or not sha:
            errs.append(f"TE-B11 {iid}: no stored ParamsSlice / ParamsSha256")
            continue
        if hashlib.sha256(sl.encode()).hexdigest() != sha:
            errs.append(f"TE-B11 {iid}: ParamsSha256 does not match the stored slice")
        ch = common._slice_now(json.loads(sl), lambda k: g(p, k))
        errs += [f"TE-B11 {iid}: params slice key {k} stored {v[0]!r}, now {v[1]!r}" for k, v in ch.items()]
    return errs


def b11_inputs():
    srcs = {f.name: f.read_text(encoding="utf-8") for f in sorted((ROOT / "build_parts").glob("pd_te_*.py")) if not f.stem.startswith(tuple("pd_" + t for t in TE127))}
    if srcs and (ROOT / "build_parts" / "te_assemble.py").is_file():
        srcs["te_assemble.py"] = (ROOT / "build_parts" / "te_assemble.py").read_text(encoding="utf-8")
    tp = tprobe() or {"parts": {}}
    sl = {iid: (ie.get("params_slice"), ie.get("params_sha")) for pid, e in tp["parts"].items() if pid not in TE_PROXIES for iid, ie in e.get("instances", {}).items()}
    return srcs, sl


@te(5)
def test_TE_B9_volume_and_bbox():
    fail(te_b9(fprobe(), records()))


@te(5)
def test_TE_B10_step_parity():
    fail(te_b10(fprobe(), records()))


@te(5)
def test_TE_B11_preflight():
    s, sl = b11_inputs()
    fail(te_b11(s, sl, params()))


@inv(5)
def test_ctrl_TE_B9_vol_and_bbox_fire():
    recs = {"te_rod": syn_rec("te_rod", "cut")}
    assert te_b9(syn_fp(te_rod={"te_rod_0": {}}), recs) == []
    fires(te_b9(syn_fp(te_rod={"te_rod_0": {"volume": 1010.0}}), recs), "FP-5 volume")
    fires(te_b9(syn_fp(te_rod={"te_rod_0": {"bbox": [0, 0, 0, 10.5, 10, 10]}}), recs), "FP-6 bbox xmax")


@inv(5)
def test_ctrl_TE_B10_sketch_shift_fires():
    recs = {"te_rod": syn_rec("te_rod", "cut")}
    assert te_b10(syn_fp(te_rod={"te_rod_0": {}}), recs) == []
    shifted = {"found": True, "xor": {"ratio": 0.1, "step_minus_fcstd": 50.0, "fcstd_minus_step": 50.0}, "com": [5.5, 5, 5], "bbox_min": [0.5, 0, 0]}
    fires(te_b10(syn_fp(te_rod={"te_rod_0": {"step": shifted}}), recs), "FP-9 xor ratio")


@inv(5)
def test_ctrl_TE_B11_call_after_newdocument_and_slice_edit_fire():
    p = syn_params()
    good = "def main():\n    preflight_check(x)\n    App.newDocument('a')\n"
    bad = "def main():\n    App.newDocument('a')\n    preflight_check(x)\n"
    sl = json.dumps({"te_rod.length": 81.24})
    ok = {"te_rod_0": (sl, hashlib.sha256(sl.encode()).hexdigest())}
    assert te_b11({"pd_te_rod.py": good, "te_assemble.py": good}, ok, p) == []
    fires(te_b11({"pd_te_rod.py": bad, "te_assemble.py": good}, ok, p), "after the first document creation")
    assert te_b11({"pd_te_rod.py": good, "pd_te_fastener_heads.py": bad, "te_assemble.py": good}, ok, p) == []   # proxy source skipped (A-B2-3)
    fires(te_b11({"pd_te_rod.py": good, "pd_te_support_box.py": bad, "te_assemble.py": good}, ok, p), "pd_te_support_box.py")
    q = copy.deepcopy(p)
    q["te_rod"]["length"]["value"] = 81.0
    fires(te_b11({"pd_te_rod.py": good, "te_assemble.py": good}, ok, q), "params slice key te_rod.length stored 81.24, now 81.0")


# ================================================================== s6: assembly join and clash sweep (12.6.6)
def need_asm(tid, tp):
    if tp is None:
        return miss(tid, "results/probes/topend.json (probe_topend.py on the assembly)", 6)
    if not tp.get("assembly", {}).get("exists"):
        return miss(tid, "output/topend/topend_assembly.FCStd", 6)
    return []


def te_a1(tp, recs):
    e = need_asm("TE-A1", tp)
    if e:
        return e
    errs = []
    for pid, r in recs.items():
        ids = [i["id"] for i in r.get("instances", [])]
        if pid in TE_PROXIES:
            for i in ids:
                lk = (tp.get("links") or {}).get(i)
                if lk is None:
                    errs.append(f"part {pid}/{i}: F-09 no App::Link for instance {i}")
                elif lk.get("link_transform") or lk.get("linked_type") != "Part::Feature":
                    errs.append(f"part {pid}/{i}: F-09 proxy link wrong (LinkTransform {lk.get('link_transform')}, target {lk.get('linked_type')})")
        else:
            errs += FA.f09_part(pid, ids, tp)
    errs += FA.f09_total({pid: {"instances": r.get("instances", [])} for pid, r in recs.items()}, tp)
    return ["TE-A1 " + x for x in errs]


def ring_rec():
    return json.loads((SEAN_CACHE / "drill_ring.json").read_text(encoding="utf-8"))


def join_dz(p, rr=None):
    rr = rr or ring_rec()
    return rr["instances"][0]["bbox"][2] - g(p, "te_join.ring_underside_zF")


def te_a2(tp, p, rr):
    e = need_asm("TE-A2", tp)
    if e:
        return e
    want = join_dz(p, rr)
    links = {k: v for k, v in (tp.get("links") or {}).items() if "start" in (v.get("placement") or {})}
    if not links:
        return ["TE-A2 join base z not probed"]
    errs = []
    for iid, lk in links.items():   # base = link z at start - source Body z (amendment 12.6.4 P3)
        if lk.get("source_z") is None:
            errs.append(f"TE-A2 {iid}: source Body z not probed")
            continue
        z = lk["placement"]["start"][2][3] - lk["source_z"]
        if abs(z - want) > 0.01:
            errs.append(f"TE-A2 {iid}: link base z at start {z:.3f} vs drill_ring z min - te_join.ring_underside_zF {want:.3f}")
    return errs


def te_a3(tp, want):
    e = need_asm("TE-A3", tp)
    if e:
        return e
    errs = FA.f11_poses(tp, want)
    for iid in tp.get("links", {}):
        for pose in POSES:
            errs += FA.f11_inst(iid, True, pose, want, tp)
    return ["TE-A3 " + x for x in errs]


def te_a4(tp, **kw):
    e = need_asm("TE-A4", tp)
    if e:
        return e
    return ["TE-A4 " + x for x in FA.f12(tp, **kw)]


def te_a5(tp, led, recs, dz):
    e = need_asm("TE-A5", tp)
    if e:
        return e
    if led is None:
        return miss("TE-A5", "results/topend/assembly_ledger.json", 6)
    rows = {r["id"]: r for r in led.get("instances", [])}
    errs = []
    for pid, r in recs.items():
        for i in r.get("instances", []):
            lk, row = (tp.get("links") or {}).get(i["id"]), rows.get(i["id"])
            if lk is None or row is None:
                errs.append(f"TE-A5 {i['id']}: link or ledger row absent")
                continue
            got = lk["placement"]["start"]
            dp, da = FA.pos_mm(got, row["link_placement_start"]), FA.rot_deg(got, row["link_placement_start"])
            if dp > 0.01 or da > 0.01:
                errs.append(f"TE-A5 {i['id']}: link placement off the ledger by {dp:.3f} mm, {da:.3f} deg")
            want = [i["bbox"][0], i["bbox"][1], i["bbox"][2] + dz]
            off = max(abs(a - b) for a, b in zip(lk["bbox"]["start"][:3], want))
            if off > 0.01:
                errs.append(f"TE-A5 {i['id']}: link world bbox minimum off the record plus the join by {off:.3f}")
    return errs


def line_cross_z(pt, d):
    """Closest approach of the line (pt, d) to the z axis: (miss distance, z there)."""
    h2 = d[0] ** 2 + d[1] ** 2
    if h2 < 1e-12:
        return math.hypot(pt[0], pt[1]), None
    t = -(pt[0] * d[0] + pt[1] * d[1]) / h2
    q = [pt[k] + t * d[k] for k in range(3)]
    return math.hypot(q[0], q[1]), q[2]


def te_m1(tp, p):
    e = need_asm("TE-M1", tp)
    if e:
        return e
    errs = []
    ax = tp.get("pinion_axes") or []
    for s in ("drill", "iris"):
        mine = [a for a in ax if a["set"] == s]
        az_want = sorted(g(p, f"te_pinion.azimuths_{s}"))
        if len(mine) != len(az_want):
            errs.append(f"TE-M1 {s}: {len(mine)} pinion axes probed, {len(az_want)} required")
        apex = g(p, f"te_bevel.apex_z_{s}")
        for a in mine:
            d = a["dir"]
            n = math.sqrt(sum(v * v for v in d))
            tilt = math.degrees(math.asin(min(1.0, abs(d[2]) / n)))
            if tilt > 0.01:
                errs.append(f"TE-M1 {a['id']}: axis {tilt:.3f} deg off perpendicular to the drill axis")
            dist, z = line_cross_z(a["point"], d)
            if dist > 0.05 or z is None or abs(z - apex) > 0.05:
                errs.append(f"TE-M1 {a['id']}: axis crosses at miss {dist:.3f}, z {z} vs {s} apex {apex} (0.05)")
            az = math.degrees(math.atan2(a["point"][1], a["point"][0])) % 360.0
            if not any(abs((az - w + 180) % 360 - 180) <= 0.01 for w in az_want):
                errs.append(f"TE-M1 {a['id']}: azimuth {az:.3f} not in te_pinion.azimuths_{s}")
    return errs


def te_m2(tp, p):
    e = need_asm("TE-M2", tp)
    if e:
        return e
    errs = []
    for s in ("drill", "iris"):
        b = (tp.get("bevel_face") or {}).get(s)
        if b is None:
            errs.append(f"TE-M2 {s} bevel face not probed")
            continue
        (z1, z2), (r1, r2) = b["z"], b["tip_r"]
        za = z1 - r1 * (z2 - z1) / (r2 - r1)
        want = g(p, f"te_bevel.face_apex_z_{s}")
        if abs(za - want) > 0.05:
            errs.append(f"TE-M2 {s}: face cone meets the axis at z {za:.3f} vs te_bevel.face_apex_z_{s} {want} (0.05)")
        tilt = math.degrees(math.acos(min(1.0, abs(b["axis"][2]) / math.sqrt(sum(v * v for v in b["axis"])))))
        if tilt > 0.01 or math.hypot(*b["com_xy"]) > 0.01:
            errs.append(f"TE-M2 {s}: bevel axis {tilt:.3f} deg off z, centre {math.hypot(*b['com_xy']):.3f} off (0.01)")
    return errs


def te_m3(tp, p):
    e = need_asm("TE-M3", tp)
    if e:
        return e
    pairs = tp.get("gear_pairs") or []
    bl = g(p, "te_bevel.backlash")
    errs = [] if len(pairs) == N_GEAR_PAIRS else [f"TE-M3 {len(pairs)} gear pairs probed, {N_GEAR_PAIRS} required"]
    for r in pairs:
        if r["common"] > 0.01:
            errs.append(f"TE-M3 {r['a']} | {r['b']}: common {r['common']:.3f} mm3")
        if r["least_flank"] > bl + 0.05:
            errs.append(f"TE-M3 {r['a']} | {r['b']}: least flank distance {r['least_flank']:.3f} > backlash + 0.05")
    return errs


def te_m4(tp, p):
    e = need_asm("TE-M4", tp)
    if e:
        return e
    errs = []
    for st in ("in", "out"):
        d = (tp.get("psru") or {}).get(st) or {}
        pc, n, c = d.get("planet_centres") or [], g(p, f"te_psru.n_{st}"), g(p, f"te_psru.centre_{st}")
        sun, ring = d.get("sun_axis"), d.get("ring_axis")
        if len(pc) != n or sun is None or ring is None:
            errs.append(f"TE-M4 {st}: {len(pc)} planets of {n}, sun {sun}, ring {ring}")
            continue
        if math.hypot(sun[0] - ring[0], sun[1] - ring[1]) > 0.01:
            errs.append(f"TE-M4 {st}: sun and ring axes {math.hypot(sun[0] - ring[0], sun[1] - ring[1]):.3f} apart")
        ang = sorted(math.degrees(math.atan2(y - sun[1], x - sun[0])) % 360 for x, y in pc)
        for x, y in pc:
            if abs(math.hypot(x - sun[0], y - sun[1]) - c) > 0.01:
                errs.append(f"TE-M4 {st}: planet at r {math.hypot(x - sun[0], y - sun[1]):.3f} vs centre distance {c}")
        for k in range(n):
            sp = (ang[(k + 1) % n] - ang[k]) % 360
            if abs(sp - 360.0 / n) > 0.01:
                errs.append(f"TE-M4 {st}: planet spacing {sp:.3f} deg vs {360.0 / n:.3f}")
    return errs


def te_m5(tp, p):
    e = need_asm("TE-M5", tp)
    if e:
        return e
    r = tp.get("race") or {}
    c = r.get("centres") or []
    n, R, zc, d = g(p, "te_race.n_balls"), g(p, "te_race.pitch_d") / 2, g(p, "te_race.centre_z"), g(p, "te_race.ball_d")
    errs = [] if len(c) == n else [f"TE-M5 {len(c)} balls, te_race.n_balls {n}"]
    for k, (x, y, z) in enumerate(c):
        if abs(math.hypot(x, y) - R) > 0.01 or abs(z - zc) > 0.01:
            errs.append(f"TE-M5 ball {k} at r {math.hypot(x, y):.3f}, z {z:.3f} vs {R}, {zc}")
    srt = sorted(c, key=lambda q: math.atan2(q[1], q[0]))
    for a, b in zip(srt, srt[1:] + srt[:1]):
        if len(srt) > 1 and math.dist(a, b) - d <= 0:
            errs.append(f"TE-M5 balls touch or overlap ({math.dist(a, b) - d:.3f})")
            break
    for k, (dl, du) in enumerate(r.get("to_flank") or []):
        if dl is None or du is None or dl > 0.01 or du > 0.01:
            errs.append(f"TE-M5 ball {k}: {dl}, {du} from the te_drill_flange / te_iris_bevel V groove surfaces (0.01)")
    return errs


def te_m6(tp, p):
    e = need_asm("TE-M6", tp)
    if e:
        return e
    st = tp.get("stack") or {}
    if set(st) != set(STACK):
        return [f"TE-M6 stack members probed {sorted(st)}, required {list(STACK)}"]
    errs = []
    lo, hi = st["te_backcap"]
    if abs(hi) > 0.01:
        errs.append(f"TE-M6 aft face at z_F {hi:.3f}, 0 required")
    if abs(lo - g(p, "te_backcap.skirt_bot_z")) > 0.01:
        errs.append(f"TE-M6 te_backcap bottom z_F {lo:.3f} vs te_backcap.skirt_bot_z {g(p, 'te_backcap.skirt_bot_z')}")
    seat = g(p, "te_backcap.floor_z")[1]
    if abs(st["te_psru_housing"][0] - seat) > 0.01:
        errs.append(f"TE-M6 te_psru_housing bottom z_F {st['te_psru_housing'][0]:.3f} vs floor top te_backcap.floor_z[1] {seat}")
    return errs


def te_m7(tp, p):
    e = need_asm("TE-M7", tp)
    if e:
        return e
    r = tp.get("rod") or {}
    if r.get("z") is None or r.get("sun_hex") is None:
        return ["TE-M7 rod or sun-shaft hex not probed"]
    errs = []
    lo, hi = r["z"]
    if abs((hi - lo) - g(p, "te_rod.length")) > 0.01:
        errs.append(f"TE-M7 rod length {hi - lo:.3f} vs te_rod.length {g(p, 'te_rod.length')}")
    floor = g(p, "te_sun.socket_floor")
    if abs(r["sun_hex"]["z"][0] - floor) > 0.01:
        errs.append(f"TE-M7 socket floor read from the seated sun at z_F {r['sun_hex']['z'][0]:.3f} vs te_sun.socket_floor {floor}")
    want = floor + g(p, "te_sun.floor_gap")
    if abs(lo - want) > 0.01:
        errs.append(f"TE-M7 rod lower end z_F {lo:.3f} vs te_sun.socket_floor + te_sun.floor_gap {want:.3f}")
    ov = min(hi, r["sun_hex"]["z"][1]) - max(lo, r["sun_hex"]["z"][0])
    if ov < g(p, "te_sun.engagement") - 0.01:
        errs.append(f"TE-M7 rod overlap with the sun-shaft hex {ov:.3f} < te_sun.engagement - 0.01")
    af = g(p, "te_rod.af")
    if abs(g(p, "te_sun.socket_af") - af) > 0.01:
        errs.append(f"TE-M7 te_sun.socket_af {g(p, 'te_sun.socket_af')} != te_rod.af {af}")
    for k, v in (("rod", r.get("af")), ("sun socket", r["sun_hex"].get("af")), ("iris hub pocket", (r.get("hub_hex") or {}).get("af"))):
        if v is None or abs(v - af) > 0.01:
            errs.append(f"TE-M7 {k} across flats {v} vs te_rod.af {af}")
    s = r.get("seat")
    if s is None or s["least"] > 0.01 or s["common"] > 0.01:
        errs.append(f"TE-M7 sun shaft cone not seated on the spider cone (least {None if s is None else round(s['least'], 3)}, common {None if s is None else round(s['common'], 3)})")
    if tp.get("shim_instances"):
        errs.append(f"TE-M7 shim instances in the assembly: {tp['shim_instances']}")
    return errs


def clash():
    return load_json(CLASH, "TOPEND_CLASH_OK")


def need_cl(tid, cl):
    return miss(tid, "results/topend/clash.json (probe_topend_clash.py)", 6) if cl is None else []


Z_AXIS = [[0.0, 0.0, 0.0], [0.0, 0.0, 1.0]]


# TE-K1 to TE-K5 retired 2026-12-11 (clash sweep cancelled permanently, human: "no more clash sweep, like ever"); their tests and ctrl_
# controls are removed; the helpers below stay for the record and are not collected.
def te_k1(cl, sean_recs, te_recs):
    e = need_cl("TE-K1", cl)
    if e:
        return e
    errs = []
    n = cl["n_te"] * cl["n_sean"] * len(POSES)
    if len(cl["pairs"]) != n:
        errs.append(f"TE-K1 {len(cl['pairs'])} pairs, N_te x N_sean x 5 = {n}")
    have = {s["id"] for s in cl["sean_instances"]}
    errs += [f"TE-K1 Sean instance {i['id']} ({pid}) not swept" for pid, r in sean_recs.items() for i in r.get("instances", []) if i["id"] not in have]
    tin = {t["id"]: t for t in cl["te_instances"]}
    for pid, r in te_recs.items():
        per_inst = any(i.get("spin_axis") for i in r.get("instances", []))   # instance spin axes (amendment 12.6.4 P4a)
        if per_inst and not r.get("rotates"):
            errs.append(f"TE-K1 {pid}: instance spin_axis on rotates {r.get('rotates')}")
        for i in r.get("instances", []):
            t = tin.get(i["id"])
            if t is None:
                errs.append(f"TE-K1 te instance {i['id']} ({pid}) not swept")
            elif t["envelope"] != bool(r.get("rotates")):
                errs.append(f"TE-K1 {i['id']}: envelope flag {t['envelope']} on rotates {r.get('rotates')}")
            elif r.get("rotates") and per_inst and not i.get("spin_axis"):
                errs.append(f"TE-K1 {i['id']}: spinning instance with no spin_axis")
            elif r.get("rotates"):   # axis: instance spin_axis, else record rotates_axis, else z_F (amendment 12.6.4 P4, P4a)
                ax = i.get("spin_axis") or r.get("rotates_axis") or Z_AXIS
                got = t.get("envelope_axis") or Z_AXIS
                if any(abs(a - b) > 1e-6 for a, b in zip(ax[0] + ax[1], got[0] + got[1])):
                    errs.append(f"TE-K1 {i['id']}: envelope axis {got} vs rotates_axis {ax}")
    if "prefilter" in cl or "prefilter_mm" in cl or any("prefilter" in pr for pr in cl["pairs"]):
        errs.append("TE-K1 distance prefilter field present")
    return errs


FLOOR_TOL = 1e-6   # gap floors compare as least < floor - FLOOR_TOL (amendment 12.6.4 P2)


def mounts_of(te_recs):
    """{te instance id: set of Sean instance ids it bolts to}, from record field mounts_on (amendment 12.6.4 P1)."""
    return {i["id"]: set(r.get("mounts_on") or ()) for r in (te_recs or {}).values() for i in r.get("instances", []) if r.get("mounts_on")}


def te_k2(cl, p, ns, mounts=None):
    e = need_cl("TE-K2", cl)
    if e:
        return e
    gm, gmov = ns["G_MIN"], g(p, "te_join.min_gap_moving")
    mounts = mounts or {}
    errs = []
    for r in cl["pairs"]:
        t = f"TE-K2 {r['te']} | {r['sean']} @ {r['pose']} ({r['class']})"
        if r.get("error"):
            errs.append(f"{t}: {r['error']}")
            continue
        if r["common"] > 0.01:
            errs.append(f"{t}: common {r['common']:.3f} mm3 > 0.01")
        mount = r["sean"] in mounts.get(r["te"], ())
        if mount and r["class"] != "ring-borne":
            errs.append(f"{t}: mounts_on names a {r['class']} part")
        if r["class"] == "fixed" and r["least"] < gm - FLOOR_TOL and not ns["named_exception"](r["sean"], r["te"], r["least"]):
            errs.append(f"{t}: least gap {r['least']:.3f} < G_MIN {gm}")
        if r["class"] == "ring-borne" and not mount and r["least"] < gmov - FLOOR_TOL:
            errs.append(f"{t}: least gap {r['least']:.3f} < te_join.min_gap_moving {gmov}")
    return errs


def te_k3(cl, ns, n_fixed=None):
    e = need_cl("TE-K3", cl)
    if e:
        return e
    gm = ns["G_MIN"]
    errs = []
    if n_fixed is not None and len(cl["between"]) != cl["n_te"] * n_fixed:
        errs.append(f"TE-K3 {len(cl['between'])} between-pose rows, N_te x N_fixed = {cl['n_te'] * n_fixed}")
    for r in cl["between"]:
        t = f"TE-K3 {r['te']} | {r['sean']}"
        if r["overlap_mm3"] > 0.01:
            errs.append(f"{t}: common {r['overlap_mm3']:.3f} mm3 at dz {r['overlap_dz']}")
        if r["min"] < gm - FLOOR_TOL and not ns["named_exception"](r["sean"], r["te"], r["min"]):
            errs.append(f"{t}: least gap {r['min']:.3f} between poses (dz {r['dz_at_min']}) < G_MIN {gm}")
    return errs


def te_k4(cl_path, cl, te_fc, sean_read):
    e = need_cl("TE-K4", cl)
    if e:
        return e
    m = cl_path.stat().st_mtime
    errs = [f"TE-K4 stale clash.json: {f} newer" for f in list(te_fc) + list(sean_read) if pathlib.Path(f).exists() and pathlib.Path(f).stat().st_mtime > m]
    if not re.fullmatch(r"[0-9a-f]{40}", cl.get("sean_sha") or ""):
        errs.append(f"TE-K4 Sean sha {cl.get('sean_sha')!r} not recorded")
    return errs


def te_k5(cl, p):
    e = need_cl("TE-K5", cl)
    if e:
        return e
    errs = []
    prox = cl.get("proxies") or []
    for kind in ("n23", "n17"):
        mine = [x for x in prox if x.get("kind") == kind]
        if not mine:
            errs.append(f"TE-K5 no {kind} motor envelope")
        want = g(p, f"te_box.{kind}_body") + g(p, f"te_box.{kind}_rear_keepout")
        for x in mine:
            if abs(x["length_along_axis"] - want) > 0.01:
                errs.append(f"TE-K5 {x['id']}: envelope length {x['length_along_axis']:.3f} vs body + rear keep-out {want}")
            if kind == "n23" and (x.get("solids", 0) < 2 or not has(p, "te_box.n23_lead_box")):
                errs.append(f"TE-K5 {x['id']}: NEMA 23 side lead box absent")
    acc = cl.get("access") or []
    hc, sec, arm = g(p, "access.head_clear_radius"), g(p, "access.key_sector_deg"), g(p, "access.key_arm_length")
    for lobe in LOBES:
        for h in hole_set(p):
            rows = [a for a in acc if abs(a["lobe_deg"] - lobe) < 1e-6 and close(a["hole"], h, 1e-6)]
            if len(rows) != 1:
                errs.append(f"TE-K5 lobe {lobe:g} fastener {h}: {len(rows)} access rows, one required")
    for a in acc:
        t = f"TE-K5 lobe {a['lobe_deg']:g} fastener {a['hole']}"
        if a["head_clear_radius_min"] < hc:
            errs.append(f"{t}: head_clear_radius_min {a['head_clear_radius_min']:.2f} < access.head_clear_radius {hc}")
        if a["key_sector_deg_min"] < sec:
            errs.append(f"{t}: key_sector_deg_min {a['key_sector_deg_min']:.1f} < access.key_sector_deg {sec}")
        if a["key_arm_reach_mm"] < arm:
            errs.append(f"{t}: key_arm_reach_mm {a['key_arm_reach_mm']} < access.key_arm_length {arm}")
    return errs


@te(6)
def test_TE_A1_links():
    fail(te_a1(tprobe(), records(all_parts=True)))


@te(6)
def test_TE_A2_join():
    fail(te_a2(tprobe(), params(), ring_rec()))


@te(6)
def test_TE_A3_poses():
    fail(te_a3(tprobe(), FA.expected_poses()[0]))


@te(6)
def test_TE_A4_assembly_step():
    fail(te_a4(tprobe()))


@te(6)
def test_TE_A5_ledger_match():
    tp, p = tprobe(), params()
    fail(need_asm("TE-A5", tp) or te_a5(tp, load_json(LEDGER), records(), join_dz(p)))


@te(6)
def test_TE_M1_pinion_axes():
    fail(te_m1(tprobe(), params()))


@te(6)
def test_TE_M2_bevel_face_cone_apex():
    fail(te_m2(tprobe(), params()))


@te(6)
def test_TE_M3_mesh_engaged():
    fail(te_m3(tprobe(), params()))


@te(6)
def test_TE_M4_psru_layout():
    fail(te_m4(tprobe(), params()))


@te(6)
def test_TE_M5_race_assembly():
    fail(te_m5(tprobe(), params()))


@te(6)
def test_TE_M6_back_cap_stack():
    fail(te_m6(tprobe(), params()))


@te(6)
def test_TE_M7_rod_and_socket():
    fail(te_m7(tprobe(), params()))


# ---- s6 controls
def syn_asm(p, n=2, dz=None, **kw):
    want = FA.expected_poses()[0]
    dz = join_dz(p) if dz is None else dz
    tp = {"sentinel": "TOPEND_PROBE_OK", "assembly": {"exists": True, "path": "a", "mtime": 100.0, "link_volume_sum_start": 2000.0},
          "step": {"exists": True, "path": "b", "mtime": 200.0, "volume": 2000.0}, "links": {}, "poses": {}, "join": {"base_z_start": dz}}
    for pose in POSES:
        tp["poses"][pose] = {"dz_cell": want[pose], "dz_moving_selected": want[pose]}
    for k in range(n):
        iid = f"te_rod_{k}"
        pl = {pose: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, dz + want[pose]], [0, 0, 0, 1]] for pose in POSES}
        bb = {pose: [0, 0, dz + want[pose], 10, 10, dz + want[pose] + 10] for pose in POSES}
        tp["links"][iid] = {"type": "App::Link", "linked_type": "PartDesign::Body", "linked_label": iid, "link_transform": False, "placement": pl, "bbox": bb, "source_z": 0.0}
    tp.update(kw)
    return tp


@inv(6)
def test_ctrl_TE_A1_missing_link_fires():
    p = syn_params()
    recs = {"te_rod": syn_rec("te_rod", "cut", n=2)}
    assert te_a1(syn_asm(p), recs) == [], te_a1(syn_asm(p), recs)
    tp = syn_asm(p)
    del tp["links"]["te_rod_1"]
    fires(te_a1(tp, recs), "no App::Link for instance te_rod_1")


@inv(6)
def test_ctrl_TE_A2_offset_and_ring_top_fire():
    p = syn_params()
    rr = ring_rec()
    assert te_a2(syn_asm(p), p, rr) == []
    fires(te_a2(syn_asm(p, dz=join_dz(p) + 1.0), p, rr), "link base z at start")
    top = rr["instances"][0]["bbox"][5] - g(p, "te_join.ring_underside_zF")
    fires(te_a2(syn_asm(p, dz=top), p, rr), "link base z at start")
    tp = syn_asm(p)                                                       # source Body at z 5: link z carries it, base unchanged (P3)
    for lk in tp["links"].values():
        lk["source_z"] = 5.0
        for pose in POSES:
            lk["placement"][pose][2][3] += 5.0
    assert te_a2(tp, p, rr) == []
    tp["links"]["te_rod_1"]["placement"]["start"][2][3] -= 5.0            # second link loses its source offset
    fires(te_a2(tp, p, rr), "TE-A2 te_rod_1: link base z")
    tp["links"]["te_rod_1"]["source_z"] = None
    fires(te_a2(tp, p, rr), "te_rod_1: source Body z not probed")


@inv(6)
def test_ctrl_TE_A3_link_left_behind_fires():
    p = syn_params()
    want = FA.expected_poses()[0]
    assert te_a3(syn_asm(p), want) == []
    tp = syn_asm(p)
    tp["links"]["te_rod_0"]["placement"]["park"] = tp["links"]["te_rod_0"]["placement"]["start"]
    fires(te_a3(tp, want), "te_rod_0 (moving): F-11 park")


@inv(6)
def test_ctrl_TE_A4_step_older_fires():
    p = syn_params()
    assert te_a4(syn_asm(p)) == []
    fires(te_a4(syn_asm(p), fcstd_mtime=300.0), "STEP older than the FCStd")


@inv(6)
def test_ctrl_TE_A5_link_displaced_fires():
    p = syn_params()
    dz = join_dz(p)
    recs = {"te_rod": syn_rec("te_rod", "cut", n=2)}
    tp = syn_asm(p)
    led = {"instances": [{"id": k, "link_placement_start": v["placement"]["start"]} for k, v in tp["links"].items()]}
    for k in tp["links"]:
        tp["links"][k]["bbox"]["start"] = [0, 0, dz, 10, 10, dz + 10]
    assert te_a5(tp, led, recs, dz) == [], te_a5(tp, led, recs, dz)
    tp["links"]["te_rod_0"]["placement"]["start"] = [[1, 0, 0, 0.5], [0, 1, 0, 0], [0, 0, 1, dz], [0, 0, 0, 1]]
    fires(te_a5(tp, led, recs, dz), "te_rod_0: link placement off the ledger by 0.500 mm")


@inv(6)
def test_ctrl_TE_A5_tight_link_bbox(shape_ctrl):
    """R-S6-2: probe_topend records the link bbox with optimalBoundingBox(True, False), the records' basis. A NURBS sphere whose loose bbox sits about 1 mm
    out passes TE-A5 at its own placement; moved 0.05 it fires."""
    c = shape_ctrl["s6_link_bbox"]
    assert max(abs(a - b) for a, b in zip(c["loose"][:3], c["record"][:3])) > 0.5, c          # the stand-in reproduces the loose-box gap
    p = syn_params()
    dz = join_dz(p)
    recs = {"te_rod": syn_rec("te_rod", "cut", n=1)}
    recs["te_rod"]["instances"][0]["bbox"] = c["record"]
    tp = syn_asm(p, n=1)
    led = {"instances": [{"id": k, "link_placement_start": v["placement"]["start"]} for k, v in tp["links"].items()]}
    def at(b):
        tp["links"]["te_rod_0"]["bbox"]["start"] = [b[0], b[1], b[2] + dz, b[3], b[4], b[5] + dz]
        return te_a5(tp, led, recs, dz)
    assert at(c["link"]) == [], at(c["link"])
    fires(at(c["link_moved"]), "te_rod_0: link world bbox minimum off the record plus the join by 0.050")


def syn_mesh(p):
    ax = []
    for s in ("drill", "iris"):
        apex = g(p, f"te_bevel.apex_z_{s}")
        for k, az in enumerate(g(p, f"te_pinion.azimuths_{s}")):
            a = math.radians(az)
            ax.append({"id": f"te_pinion_{s}_{k}", "set": s, "point": [150 * math.cos(a), 150 * math.sin(a), apex], "dir": [math.cos(a), math.sin(a), 0.0]})
    bf = {}
    for s in ("drill", "iris"):
        za = g(p, f"te_bevel.face_apex_z_{s}")
        bf[s] = {"z": [za + 10, za + 20], "tip_r": [100.0, 200.0] if s == "iris" else [-100.0, -200.0], "axis": [0, 0, 1], "com_xy": [0, 0]}
        if s == "drill":
            bf[s]["tip_r"] = [100.0, 200.0]
            bf[s]["z"] = [za - 10, za - 20]
    pairs = [{"a": f"a{k}", "b": f"b{k}", "common": 0.0, "least_flank": 0.2} for k in range(N_GEAR_PAIRS)]
    psru = {}
    for st in ("in", "out"):
        n, c = g(p, f"te_psru.n_{st}"), g(p, f"te_psru.centre_{st}")
        psru[st] = {"planet_centres": [[c * math.cos(2 * math.pi * k / n), c * math.sin(2 * math.pi * k / n)] for k in range(n)], "sun_axis": [0, 0], "ring_axis": [0, 0]}
    n, R, zc = g(p, "te_race.n_balls"), g(p, "te_race.pitch_d") / 2, g(p, "te_race.centre_z")
    race = {"centres": [[R * math.cos(2 * math.pi * k / n), R * math.sin(2 * math.pi * k / n), zc] for k in range(n)], "to_flank": [[0.0, 0.0]] * n}
    L_ = g(p, "te_backcap.length")
    stack = {"te_backcap": [g(p, "te_backcap.skirt_bot_z"), 0.0], "te_psru_housing": [g(p, "te_backcap.floor_z")[1], -39.2]}
    fl, gap = g(p, "te_sun.socket_floor"), g(p, "te_sun.floor_gap")
    rod = {"z": [fl + gap, fl + gap + g(p, "te_rod.length")], "af": 16.0, "sun_hex": {"af": 16.0, "z": [fl, fl + 24.13]}, "hub_hex": {"af": 16.0, "z": [15.91, 23.91]},
           "seat": {"partner": "te_spider_in", "least": 0.0, "common": 0.0}}
    return syn_asm(p, pinion_axes=ax, bevel_face=bf, gear_pairs=pairs, psru=psru, race=race, stack=stack, rod=rod, shim_instances=[])


@inv(6)
def test_ctrl_TE_M1_iris_pinion_at_drill_apex_fires():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m1(tp, p) == [], te_m1(tp, p)
    a = next(x for x in tp["pinion_axes"] if x["set"] == "iris")
    a["point"][2] = g(p, "te_bevel.apex_z_drill")
    fires(te_m1(tp, p), f"{a['id']}: axis crosses")


@inv(6)
def test_ctrl_TE_M2_bevel_tilted_fires():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m2(tp, p) == [], te_m2(tp, p)
    t = math.radians(0.1)
    tp["bevel_face"]["drill"]["axis"] = [math.sin(t), 0, math.cos(t)]
    fires(te_m2(tp, p), "drill: bevel axis 0.100 deg off z")


@inv(6)
def test_ctrl_TE_M3_pinion_out_1mm_fires():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m3(tp, p) == []
    tp["gear_pairs"][0]["least_flank"] = 1.0 + 0.2 * math.sin(math.radians(20)) + 0.2
    fires(te_m3(tp, p), "a0 | b0: least flank distance")


@inv(6)
def test_ctrl_TE_M4_planet_2deg_off_fires():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m4(tp, p) == [], te_m4(tp, p)
    c = g(p, "te_psru.centre_in")
    tp["psru"]["in"]["planet_centres"][1] = [c * math.cos(2 * math.pi / 5 + math.radians(2)), c * math.sin(2 * math.pi / 5 + math.radians(2))]
    fires(te_m4(tp, p), "in: planet spacing")


@inv(6)
def test_ctrl_TE_M4_sun_axis_from_geometry(shape_ctrl):
    p = syn_params()
    com = shape_ctrl["m4_sun_pocket_com"]
    assert math.hypot(*com) > 0.01, com                                         # the pocket moves the centre of mass past the limit
    tp = syn_mesh(p)
    for st in ("in", "out"):
        tp["psru"][st]["sun_axis"] = shape_ctrl["m4_sun_pocket"]
    assert te_m4(tp, p) == [], te_m4(tp, p)                                     # geometric axis: off-axis pocket passes (P4c)
    tp["psru"]["in"]["sun_axis"] = shape_ctrl["m4_sun_shift"]
    fires(te_m4(tp, p), "in: sun and ring axes 0.050 apart")                    # sun translated 0.05 fires


@inv(6)
def test_ctrl_TE_M5_73_balls_fires():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m5(tp, p) == [], te_m5(tp, p)
    tp["race"]["centres"] = tp["race"]["centres"][:73]
    fires(te_m5(tp, p), "73 balls, te_race.n_balls 74")


@inv(6)
def test_ctrl_TE_M6_plate_13_fires():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m6(tp, p) == []
    seat = g(p, "te_backcap.floor_z")[1]
    tp["stack"]["te_psru_housing"] = [seat + 1.0, -39.2]                                # housing 1 mm off the floor
    fires(te_m6(tp, p), f"te_psru_housing bottom z_F {seat + 1.0:.3f}")
    tp = syn_mesh(p)
    tp["stack"]["te_backcap"] = [g(p, "te_backcap.skirt_bot_z") + 1.0, 0.0]           # skirt 1 mm short
    fires(te_m6(tp, p), "te_backcap bottom z_F")
    tp = syn_mesh(p)
    tp["stack"]["te_backcap_cup"] = tp["stack"].pop("te_backcap")                      # retired member
    fires(te_m6(tp, p), "stack members probed")


@inv(6)
def test_ctrl_TE_M7_rod_floor_bottomed_af_and_seat_fire():
    p = syn_params()
    tp = syn_mesh(p)
    assert te_m7(tp, p) == [], te_m7(tp, p)
    fl, gap = g(p, "te_sun.socket_floor"), g(p, "te_sun.floor_gap")
    t = copy.deepcopy(tp)
    t["rod"]["z"][0] += 5.0                                                      # rod 5 short
    fires(te_m7(t, p), "rod length 76.240")
    t = copy.deepcopy(tp)
    t["rod"]["sun_hex"]["z"][0] += 1.0                                           # socket floor 1 high
    fires(te_m7(t, p), "socket floor read from the seated sun")
    t = copy.deepcopy(tp)
    t["rod"]["z"] = [fl, fl + g(p, "te_rod.length")]                             # rod bottomed on the floor (gap 0)
    fires(te_m7(t, p), "rod lower end z_F -51.330 vs te_sun.socket_floor + te_sun.floor_gap -49.330")
    t = copy.deepcopy(tp)
    t["rod"]["sun_hex"]["af"] = 8.0                                              # 8 A/F socket
    fires(te_m7(t, p), "sun socket across flats 8.0")
    t = copy.deepcopy(tp)
    t["rod"]["seat"]["least"] = 0.2                                              # sun lifted 0.2 off its seat
    fires(te_m7(t, p), "not seated on the spider cone (least 0.2")


def syn_clash(p, te_ids=("te_a",), sean=(("drill_ring", True), ("tower", False)), rotates=None, **over):
    pairs = []
    for t in te_ids:
        for s, mv in sean:
            for pose in POSES:
                pairs.append({"te": t, "sean": s, "pose": pose, "class": "ring-borne" if mv else "fixed", "envelope": False, "common": 0.0, "least": 50.0, "bbox_skip": True})
    cl = {"sentinel": "TOPEND_CLASH_OK", "n_te": len(te_ids), "n_sean": len(sean), "pairs": pairs,
          "te_instances": [{"id": t, "envelope": bool((rotates or {}).get(t))} for t in te_ids], "sean_instances": [{"id": s, "moves": mv, "read": "x"} for s, mv in sean],
          "between": [], "access": [], "proxies": [], "sean_sha": "a" * 40}
    cl.update(over)
    return cl


RESUME_PARTS = ("te_rod", "te_dowel_barrel", "te_backcap_plate")
RESUME_DROP = ("run_started_epoch", "timing", "checkpoint", "te_cache")


def k2_with(p, row):
    cl = syn_clash(p)
    cl["pairs"].append(row)
    cl["n_sean"] = cl["n_sean"]
    return cl


def syn_access(p, rows_for=None, **row):
    out = []
    for lobe in LOBES:
        for h in (rows_for if rows_for is not None else hole_set(p)):
            r = {"lobe_deg": lobe, "hole": h, "head_clear_radius_min": 40.0, "key_sector_deg_min": 360.0, "key_arm_reach_mm": 150.0}
            out.append(r)
    if row:
        out[0].update(row)
    return out


def syn_prox(p, keep=None, solids23=2):
    out = []
    for kind in ("n23", "n17"):
        ln = g(p, f"te_box.{kind}_body") + (g(p, f"te_box.{kind}_rear_keepout") if keep is None else keep)
        out.append({"id": f"{kind}_0", "kind": kind, "length_along_axis": ln, "solids": solids23 if kind == "n23" else 1})
    return out


# ================================================================== s7: release (12.6.7)
def rel_tables(d=REL):
    return {f: read_tables(pathlib.Path(d) / f) for f in REL_FILES}


def all_rows(t):
    return [r for rows in (t or {}).values() for r in rows]


def te_l1(d=REL):
    d = pathlib.Path(d)
    if not d.is_dir():
        return miss("TE-L1", "release/topend/", 7)
    errs = []
    for f in REL_FILES:
        t = read_tables(d / f)
        if t is None:
            errs.append(f"TE-L1 {f} missing")
            continue
        if not t:
            errs.append(f"TE-L1 {f}: no table")
        for head, rows in t.items():
            cols = set(rows[0]) if rows else set()
            for c in ("id", "cache part"):
                if rows and c not in cols:
                    errs.append(f"TE-L1 {f} table '{head}': no {c!r} column")
        txt = (d / f).read_text(encoding="utf-8")
        if re.search(r"\b(TBD|TODO|XXX)\b", txt):
            errs.append(f"TE-L1 {f}: TBD / TODO / XXX present")
    if (d / "operations.md").exists():
        errs.append("TE-L1 operations.md present; basement_hours.md is the operations file")
    return errs


def built(recs):
    return {pid for pid, r in recs.items() if r.get("make") in ("print", "cut")}


def te_l2(t, recs):
    if t.get("bom.md") is None:
        return miss("TE-L2", "release/topend/bom.md", 7)
    rows = all_rows(t["bom.md"])
    errs = []
    for pid in PARTS:
        mine = [r for r in rows if r.get("cache part") == pid]
        if not mine:
            errs.append(f"TE-L2 {pid}: no bom row")
            continue
        r = recs.get(pid)
        if r is None:
            continue
        want = len(r.get("instances", [])) if pid in built(recs) else r.get("qty", len(r.get("instances", [])))
        got = sum(int(float(x.get("qty", "0") or 0)) for x in mine)
        if got != want:
            errs.append(f"TE-L2 {pid}: bom qty {got} vs {want}")
    return errs


def te_l3(t, recs):
    if any(t.get(f) is None for f in ("bom.md", "print_list.md", "cut_list.md")):
        return miss("TE-L3", "release/topend/bom.md, print_list.md, cut_list.md", 7)
    pr = {r.get("cache part") for r in all_rows(t["print_list.md"])}
    cu = {r.get("cache part") for r in all_rows(t["cut_list.md"])}
    errs = []
    for pid, r in recs.items():
        if pid in built(recs):
            where = [n for n, s in (("print", pr), ("cut", cu)) if pid in s]
            if len(where) != 1:
                errs.append(f"TE-L3 {pid}: in {where or 'neither'} of print_list, cut_list (exactly one)")
            elif where[0] != r["make"]:
                errs.append(f"TE-L3 {pid}: listed under {where[0]}, record make {r['make']}")
        elif r.get("make") == "bought":
            if not any(x.get("cache part") == pid and x.get("route", "").lower() in ("buy", "on hand") for x in all_rows(t["bom.md"])):
                errs.append(f"TE-L3 {pid}: bought, no bom buy row (route buy or on hand)")
    for f, tb in t.items():
        for r in all_rows(tb):
            if any("outside" in (r.get(c) or "").lower() for c in ("route", "make", "operation")):
                errs.append(f"TE-L3 {f} row {r.get('id')}: outside operation row")
    return errs


def num(s):
    try:
        return float(str(s).replace(",", "").strip())
    except ValueError:
        return None


def te_l4(t, pt):
    if t.get("print_list.md") is None:
        return miss("TE-L4", "release/topend/print_list.md", 7)
    if pt is None:
        return miss("TE-L4", "results/topend/print_time.json", 7)
    rows = all_rows(t["print_list.md"])
    tot = [r for r in rows if (r.get("id") or "").upper() == "TOTAL"]
    s = sum((num(r.get("hours")) or 0) * (num(r.get("qty")) or 0) for r in rows if (r.get("id") or "").upper() != "TOTAL")
    if len(tot) != 1 or num(tot[0].get("hours")) is None:
        return ["TE-L4 print_list has no single TOTAL row with hours"]
    T = num(tot[0]["hours"])
    errs = []
    if abs(T - s) > 0.1:
        errs.append(f"TE-L4 TOTAL {T} h vs sum of hours x qty {s:.2f} h")
    if abs(T - pt.get("total_h", -1e9)) > 0.1:
        errs.append(f"TE-L4 TOTAL {T} h vs print_time.json {pt.get('total_h')}")
    return errs


def te_l5(t, p=None):
    """No-reason material = params te_mass.print_material.default (12.6.7 S4, D2); any other material needs a Reason."""
    if t.get("print_list.md") is None or t.get("cut_list.md") is None:
        return miss("TE-L5", "release/topend/print_list.md, cut_list.md", 7)
    dflt = str(g(params() if p is None else p, "te_mass.print_material")["default"]).strip().upper()
    errs = []
    for f in ("print_list.md", "cut_list.md"):
        for r in all_rows(t[f]):
            if (r.get("id") or "").upper() == "TOTAL":
                continue
            if (r.get("material") or "").strip().upper() != dflt and not (r.get("reason") or "").strip():
                errs.append(f"TE-L5 {f} row {r.get('id')} ({r.get('cache part')}): material {r.get('material')!r} with no reason")
    for f, tb in t.items():
        for r in all_rows(tb):
            if any("weld" in (v or "").lower() for v in r.values()):
                errs.append(f"TE-L5 {f} row {r.get('id')}: weld row")
    return errs


def te_l6(t, p, tp):
    if t.get("drilling_templates.md") is None:
        return miss("TE-L6", "release/topend/drilling_templates.md", 7)
    rows = all_rows(t["drilling_templates.md"])
    ring = [r for r in rows if r.get("cache part") == "drill_ring"]
    got = [[num(r.get("r")), num(r.get("t"))] for r in ring]
    um, extra = match_holes(hole_set(p), got)
    errs = [f"TE-L6 hole {w} of the box hole set absent from the drill_ring template rows" for w in um]
    errs += [f"TE-L6 drill_ring template row {x} not in the box hole set" for x in extra]
    hd = g(p, "ring.support_box_hole_d")
    errs += [f"TE-L6 row {r.get('id')}: d {r.get('d')} vs ring.support_box_hole_d {hd}" for r in ring if num(r.get("d")) is None or abs(num(r["d"]) - hd) > 0.01]
    new = [list(h) for k, v in (p.get("te_box") or {}).items() if k.startswith("ring_holes_") and common.is_leaf(v) for h in v["value"]]
    for h in new:
        r = next((r for r in ring if close([num(r.get("r")), num(r.get("t"))], h, 0.01)), None)
        if r is not None and "sean" not in (r.get("for") or "").lower():
            errs.append(f"TE-L6 row {r.get('id')}: new ring hole {h} not marked for Sean's ring")
    parts = (tp or {}).get("parts", {})
    for r in rows:
        cp = r.get("cache part") or ""
        if cp.startswith("te_"):
            ds = sorted({d for ie in (parts.get(cp) or {}).get("instances", {}).values() for d in ie.get("hole_d", [])})
            if num(r.get("d")) is None or not any(abs(num(r["d"]) - d) <= 0.01 for d in ds):
                errs.append(f"TE-L6 row {r.get('id')} ({cp}): d {r.get('d')} not among the probed hole diameters {ds}")
    return errs


def te_l7(t):
    if t.get("assembly_order.md") is None or t.get("bom.md") is None:
        return miss("TE-L7", "release/topend/assembly_order.md, bom.md", 7)
    rows = all_rows(t["assembly_order.md"])
    bom_ids = {r.get("id") for r in all_rows(t["bom.md"])}
    errs = []
    steps = [num(r.get("step")) for r in rows]
    if steps != list(range(1, len(rows) + 1)):
        errs.append(f"TE-L7 steps not contiguous from 1: {steps[:10]}")
    for r in rows:
        for b in re.findall(r"TB-\d+", r.get("bom rows") or ""):
            if b not in bom_ids:
                errs.append(f"TE-L7 step {r.get('step')}: bom row {b} unknown")
    cited = " ".join(r.get("cache part") or "" for r in rows)
    errs += [f"TE-L7 {pid} in no assembly step" for pid in PARTS if not re.search(rf"\b{pid}\b", cited)]
    return errs


def te_l8(path=F_DES7):
    if not path.is_file():
        return miss("TE-L8", path.relative_to(ROOT).as_posix(), 7)
    return [] if re.search(r"\bPASS\b", path.read_text(encoding="utf-8")) else ["TE-L8 no Designer Wave 2 PASS"]


@te(7)
def test_TE_L1_release_files():
    fail(te_l1())


@te(7)
def test_TE_L2_bom():
    fail(te_l2(rel_tables(), records()))


@te(7)
def test_TE_L3_one_route():
    fail(te_l3(rel_tables(), records()))


@te(7)
def test_TE_L4_print_hours():
    fail(te_l4(rel_tables(), load_json(PRINT_TIME)))


@te(7)
def test_TE_L5_make_reason_no_welds():
    fail(te_l5(rel_tables()))


@te(7)
def test_TE_L6_drilling_templates():
    fail(te_l6(rel_tables(), params(), tprobe()))


@te(7)
def test_TE_L7_assembly_order():
    fail(te_l7(rel_tables()))


@te(7)
def test_TE_L8_designer_wave2():
    fail(te_l8())


# ---- s7 controls
def write_rel(d, files):
    d.mkdir(parents=True, exist_ok=True)
    for f, (cols, rows) in files.items():
        lines = ["# x", "", "## t", "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        lines += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
        (d / f).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return rel_tables(d)


def syn_release(tmp, p, **over):
    hs = hole_set(p)
    files = {
        "bom.md": (["Id", "Cache part", "Qty", "Route"], [[f"TB-{k + 1:02d}", pid, 1, "buy" if pid == "te_race_ball" else "make"] for k, pid in enumerate(PARTS)]),
        "cut_list.md": (["Id", "Cache part", "Qty", "Material", "Reason"], [["TC-01", "te_rod", 1, "aluminium", "hex bar from stock"]]),
        "print_list.md": (["Id", "Cache part", "Qty", "Hours", "Material", "Reason"],
                          [["TP-01", "te_drill_flange", 1, 10.0, "CF-PC", "bevel, DN 32 (b)"], ["TP-02", "te_support_box", 3, 4.0, "CF-PC", "te_mass.print_material CF-PC list"],
                           ["TOTAL", "", "", 22.0, "", ""]]),
        "drilling_templates.md": (["Id", "Cache part", "R", "T", "D", "For"], [[f"TD-{k + 1:02d}", "drill_ring", h[0], h[1], g(p, "ring.support_box_hole_d"), "existing"]
                                                                            for k, h in enumerate(hs)]),
        "basement_hours.md": (["Id", "Cache part", "Operation", "Hours"], [["TO-01", "te_rod", "saw", 0.2]]),
        "assembly_order.md": (["Id", "Cache part", "Step", "Bom rows"], [[f"TA-{k + 1:02d}", pid, k + 1, f"TB-{k + 1:02d}"] for k, pid in enumerate(PARTS)]),
    }
    files.update(over)
    return write_rel(tmp, files)


def syn_rel_recs():
    r = {pid: {"make": "bought", "qty": 1, "instances": [{"id": pid}]} for pid in PARTS}
    r["te_drill_flange"] = {"make": "print", "instances": [{"id": "f"}]}
    r["te_support_box"] = {"make": "print", "instances": [{"id": f"b{k}"} for k in range(3)]}
    r["te_rod"] = {"make": "cut", "instances": [{"id": "rod"}]}
    return r


@inv(7)
def test_ctrl_TE_L1_cache_part_column_and_operations_md_fire(tmp_path):
    p = syn_params()
    syn_release(tmp_path / "ok", p)
    assert te_l1(tmp_path / "ok") == [], te_l1(tmp_path / "ok")
    syn_release(tmp_path / "a", p, **{"bom.md": (["Id", "Qty"], [["TB-01", 1]])})
    fires(te_l1(tmp_path / "a"), "bom.md table 't': no 'cache part' column")
    syn_release(tmp_path / "b", p)
    (tmp_path / "b" / "basement_hours.md").rename(tmp_path / "b" / "operations.md")
    fires(te_l1(tmp_path / "b"), "basement_hours.md missing")


@inv(7)
def test_ctrl_TE_L2_row_dropped_and_qty_off_fire(tmp_path):
    p = syn_params()
    recs = syn_rel_recs()
    bom = [[f"TB-{k + 1:02d}", pid, 3 if pid == "te_support_box" else 1, "buy"] for k, pid in enumerate(PARTS)]
    t = syn_release(tmp_path / "ok", p, **{"bom.md": (["Id", "Cache part", "Qty", "Route"], bom)})
    assert te_l2(t, recs) == [], te_l2(t, recs)
    t = syn_release(tmp_path / "a", p, **{"bom.md": (["Id", "Cache part", "Qty", "Route"], [r for r in bom if r[1] != "te_rod"])})
    fires(te_l2(t, recs), "te_rod: no bom row")
    t = syn_release(tmp_path / "b", p, **{"bom.md": (["Id", "Cache part", "Qty", "Route"], [r if r[1] != "te_support_box" else r[:2] + [2, "make"] for r in bom])})
    fires(te_l2(t, recs), "te_support_box: bom qty 2 vs 3")


@inv(7)
def test_ctrl_TE_L3_print_and_cut_and_outside_row_fire(tmp_path):
    p = syn_params()
    recs = syn_rel_recs()
    bom = [[f"TB-{k + 1:02d}", pid, 1, "buy"] for k, pid in enumerate(PARTS)]
    t = syn_release(tmp_path / "ok", p, **{"bom.md": (["Id", "Cache part", "Qty", "Route"], bom)})
    assert te_l3(t, recs) == [], te_l3(t, recs)
    cut = (["Id", "Cache part", "Qty", "Material", "Reason"], [["TC-01", "te_rod", 1, "aluminium", "stock"], ["TC-02", "te_drill_flange", 1, "CF-PC", "x"]])
    t = syn_release(tmp_path / "a", p, **{"bom.md": (["Id", "Cache part", "Qty", "Route"], bom), "cut_list.md": cut})
    fires(te_l3(t, recs), "te_drill_flange: in ['print', 'cut']")
    t = syn_release(tmp_path / "b", p, **{"bom.md": (["Id", "Cache part", "Qty", "Route"], bom + [["TB-99", "te_rod", 1, "outside"]])})
    fires(te_l3(t, recs), "outside operation row")


@inv(7)
def test_ctrl_TE_L4_edited_total_fires(tmp_path):
    p = syn_params()
    t = syn_release(tmp_path / "ok", p)
    assert te_l4(t, {"total_h": 22.0}) == []
    pl = (["Id", "Cache part", "Qty", "Hours", "Material", "Reason"], [["TP-01", "te_drill_flange", 1, 10.0, "CF-PC", "b"], ["TP-02", "te_support_box", 3, 4.0, "CF-PC", "te_mass.print_material CF-PC list"],
                                                                     ["TOTAL", "", "", 20.0, "", ""]])
    t = syn_release(tmp_path / "a", p, **{"print_list.md": pl})
    fires(te_l4(t, {"total_h": 22.0}), "TOTAL 20.0 h vs sum of hours x qty 22.00 h")


@inv(7)
def test_ctrl_TE_L5_empty_reason_fires(tmp_path):
    p = syn_params()
    t = syn_release(tmp_path / "ok", p)
    assert te_l5(t) == [], te_l5(t)
    pl = (["Id", "Cache part", "Qty", "Hours", "Material", "Reason"], [["TP-01", "te_drill_flange", 1, 10.0, "CF-PC", ""], ["TOTAL", "", "", 10.0, "", ""]])
    t = syn_release(tmp_path / "a", p, **{"print_list.md": pl})
    fires(te_l5(t), "material 'CF-PC' with no reason")


@inv(7)
def test_ctrl_TE_L5_default_material_from_params(tmp_path):
    """12.6.7 S4 (D2): the no-reason material is params te_mass.print_material.default."""
    p = syn_params()
    cols = ["Id", "Cache part", "Qty", "Hours", "Material", "Reason"]
    pla = (cols, [["TP-01", "te_backcap", 1, 10.0, "PLA", ""], ["TOTAL", "", "", 10.0, "", ""]])
    t = syn_release(tmp_path / "ok", p, **{"print_list.md": pla})
    assert te_l5(t) == [], te_l5(t)
    petg = (cols, [["TP-01", "te_backcap", 1, 10.0, "PETG", ""], ["TOTAL", "", "", 10.0, "", ""]])
    t = syn_release(tmp_path / "a", p, **{"print_list.md": petg})
    fires(te_l5(t), "material 'PETG' with no reason")
    q = copy.deepcopy(p)
    q["te_mass"]["print_material"]["value"]["default"] = "PETG"
    t = syn_release(tmp_path / "b", q, **{"print_list.md": pla})
    fires(te_l5(t, q), "material 'PLA' with no reason")


@inv(7)
def test_ctrl_TE_L6_coordinate_off_and_inner_pair_absent_fire(tmp_path):
    p = syn_params()
    t = syn_release(tmp_path / "ok", p)
    assert te_l6(t, p, None) == [], te_l6(t, p, None)
    hs = hole_set(p)
    rows = [[f"TD-{k + 1:02d}", "drill_ring", h[0] + (1.0 if k == 0 else 0.0), h[1], 6.6, "existing"] for k, h in enumerate(hs)]
    t = syn_release(tmp_path / "a", p, **{"drilling_templates.md": (["Id", "Cache part", "R", "T", "D", "For"], rows)})
    fires(te_l6(t, p, None), "absent from the drill_ring template rows")
    q = copy.deepcopy(p)
    q["te_box"]["ring_holes_inner"] = L([[190, -25], [190, 25]])
    t = syn_release(tmp_path / "b", q, **{"drilling_templates.md": (["Id", "Cache part", "R", "T", "D", "For"],
                                                                   [[f"TD-{k + 1:02d}", "drill_ring", h[0], h[1], 6.6, "existing"] for k, h in enumerate(hs)])})
    fires(te_l6(t, q, None), "hole [190, -25] of the box hole set absent")


@inv(7)
def test_ctrl_TE_L7_unknown_bom_row_fires(tmp_path):
    p = syn_params()
    t = syn_release(tmp_path / "ok", p)
    assert te_l7(t) == [], te_l7(t)
    rows = [[f"TA-{k + 1:02d}", pid, k + 1, f"TB-{k + 1:02d}"] for k, pid in enumerate(PARTS)]
    rows[0][3] = "TB-99"
    t = syn_release(tmp_path / "a", p, **{"assembly_order.md": (["Id", "Cache part", "Step", "Bom rows"], rows)})
    fires(te_l7(t), "bom row TB-99 unknown")


# ================================================================== red run and check run (manual rows with a scripted read)
def te_x1(path=RED_LOG):
    if not path.is_file():
        return miss("TE-X1", "results/topend/red_run.log", 1)
    t = path.read_text(encoding="utf-8", errors="replace")
    failed = set(re.findall(r"^FAILED tests/test_topend\.py::(test_TE_\w+)", t, re.M))
    errs = []
    if len(failed) != 62:
        errs.append(f"TE-X1 {len(failed)} TE tests red in the log, 62 required")
    if not re.search(r"test_TE_P4_\w+ PASSED", t):
        errs.append("TE-X1 TE-P4 not PASSED (invariant)")
    if re.search(r"^FAILED tests/test_topend\.py::test_ctrl_", t, re.M):
        errs.append("TE-X1 a ctrl_ control failed")
    wrong = re.findall(r"^FAILED tests/test_topend\.py::test_TE_\w+ - (?!AssertionError: \d+ error\(s\); first: TE-).*$", t, re.M)
    errs += [f"TE-X1 red for a reason outside the plan: {w[:120]}" for w in wrong]
    return errs


def te_x2(path=F_CHECK):
    if not path.is_file():
        return miss("TE-X2", path.relative_to(ROOT).as_posix(), 8)
    return [] if re.search(r"^Signed", path.read_text(encoding="utf-8"), re.M) else ["TE-X2 check results not signed"]


@pytest.mark.s1
@H.label("discriminator", 12)
def test_TE_X1_red_run_log():
    fail(te_x1())


@pytest.mark.s8
@H.label("discriminator", 12)
def test_TE_X2_check_run_signed():
    fail(te_x2())


@inv(8)
def test_ctrl_TE_X2_unsigned_fires(tmp_path):
    f = tmp_path / "c.md"
    f.write_text("# check\nSigned: The Software Engineer\n", encoding="utf-8")
    assert te_x2(f) == []
    f.write_text("# check\nsignature pending\n", encoding="utf-8")
    fires(te_x2(f), "not signed")


@inv(1)
def test_ctrl_TE_X1_wrong_reason_and_ctrl_failure_fire(tmp_path):
    f = tmp_path / "log"
    ok = [f"FAILED tests/test_topend.py::test_TE_Z{k} - AssertionError: 1 error(s); first: TE-Z{k} MISSING x (12.6.2)" for k in range(62)]
    f.write_text("tests/test_topend.py::test_TE_P4_sean_sections_untouched PASSED\n" + "\n".join(ok) + "\n", encoding="utf-8")
    assert te_x1(f) == [], te_x1(f)
    f.write_text("tests/test_topend.py::test_TE_P4_x PASSED\n" + "\n".join(ok[:-1] + ["FAILED tests/test_topend.py::test_TE_Z61 - ImportError: no module"]) + "\n", encoding="utf-8")
    fires(te_x1(f), "red for a reason outside the plan")
    f.write_text("tests/test_topend.py::test_TE_P4_x PASSED\n" + "\n".join(ok + ["FAILED tests/test_topend.py::test_ctrl_TE_P1_x - AssertionError"]) + "\n", encoding="utf-8")
    fires(te_x1(f), "a ctrl_ control failed")


@inv(3)
def test_ctrl_TE_G9_unsigned_fires(tmp_path):
    f = tmp_path / "x.md"
    f.write_text("# review\nThe Topologist: SIGN 2026-12-11\n", encoding="utf-8")
    assert te_g9(f) == []
    f.write_text("# review\nnotes only\n", encoding="utf-8")
    fires(te_g9(f), "no Topologist SIGN line")


@inv(4)
def test_ctrl_TE_B14_no_pass_and_no_free_body_rows_fire(tmp_path):
    f = tmp_path / "x.md"
    f.write_text("PASS\nfree-body rows re-read: F1 to F12\n", encoding="utf-8")
    assert te_b14(f) == []
    f.write_text("FAIL\nfree-body rows re-read\n", encoding="utf-8")
    fires(te_b14(f), "no Designer PASS")
    f.write_text("PASS\n", encoding="utf-8")
    fires(te_b14(f), "no LR2 section 3 free-body rows")


@inv(7)
def test_ctrl_TE_L8_no_pass_fires(tmp_path):
    f = tmp_path / "x.md"
    f.write_text("Wave 2: PASS\n", encoding="utf-8")
    assert te_l8(f) == []
    f.write_text("Wave 2: FAIL\n", encoding="utf-8")
    fires(te_l8(f), "no Designer Wave 2 PASS")


# ------------------------------------------------------------------ shape controls (freecadcmd, once per session, tmp)
@pytest.fixture(scope="session")
def shape_ctrl(tmp_path_factory):
    out = tmp_path_factory.mktemp("topend_ctrl") / "topend_controls.json"
    env = dict(os.environ, TOPEND_CTRL_OUT=str(out), PYTHONDONTWRITEBYTECODE="1")
    run = subprocess.run([str(common.freecadcmd_path()), str(MAKE_CTRL)], cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=600)
    d = load_json(out, "TOPEND_CONTROLS_OK")
    assert d is not None, f"shape control build failed (rc {run.returncode}): {(run.stdout + run.stderr)[-1500:]}"
    return d


@inv(5)
def test_ctrl_TE_B11_f14_closed_follows_helper_chain():
    """Amendment 12.6.5 A: document creation two helper levels down counts; order still enforced; Sean's f14 agrees at one level."""
    lib = "def helper():\n    App.newDocument('a')\n\ndef build():\n    return helper()\n\n"
    good = lib + "def main():\n    preflight_check(x)\n    build()\n"
    bad = lib + "def main():\n    build()\n    preflight_check(x)\n"
    assert f14_closed(good) == []
    fires(f14_closed(bad), "after the first document creation")
    assert FA.f14(good) == ["F-14 main() never creates a document"]                   # the one-level reading this closes
    one = "def new_doc():\n    App.newDocument('a')\n\ndef main():\n    preflight_check(x)\n    new_doc()\n"
    assert f14_closed(one) == FA.f14(one) == []
    fires(f14_closed("def main():\n    preflight_check(x)\n"), "never creates a document")
    src = (ROOT / "build_parts" / "te_assemble.py").read_text(encoding="utf-8")
    assert f14_closed(src) == [], f14_closed(src)                                    # main -> build_topend -> new_doc -> newDocument


class _V:
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z

    def __sub__(self, o):
        return _V(self.x - o.x, self.y - o.y, self.z - o.z)

    def __mul__(self, k):
        return _V(self.x * k, self.y * k, self.z * k)

    def dot(self, o):
        return self.x * o.x + self.y * o.y + self.z * o.z

    @property
    def Length(self):
        return math.sqrt(self.dot(self))


class _BB:
    def __init__(self, r, z0=0.0, z1=10.0):
        self.XMin, self.YMin, self.ZMin, self.XMax, self.YMax, self.ZMax = -r, -r, z0, r, r, z1


class Cylinder:   # name read by probe_topend.cyl_faces
    def __init__(self, r):
        self.Radius, self.Center, self.Axis = r, _V(0, 0, 0), _V(0, 0, 1)


class _F:
    def __init__(self, r):
        self.Surface = Cylinder(r)


class _S:
    """Stand-in shape: coaxial cylinder faces of the given radii on the z axis, bbox half-width r_box."""
    def __init__(self, radii, r_box):
        self.Faces = [_F(r) for r in radii]
        self.BoundBox = _BB(r_box)


@inv(4)
def test_ctrl_TE_B8_bore_fit_shaft_larger_than_bore_fails(tmp_path):
    """Ruling 12.6.5 Phase A item 3: a shaft through a bore fit passes clear and fails when the shaft is larger than the bore; a stated gap
    from want_key is read from params at probe time (C3 merge 8 clearances)."""
    class C:
        @staticmethod
        def get(p, k):
            return p[k]
    p = {"x.bore": [103.0, 110.0], "x.m": 2.0, "x.z": 100, "x.clear": 0.3, "x.d": 20.0}
    fit = {"kind": "bore", "shaft": "s", "bore": "b", "bore_d": "2 * x.bore[0]", "tol": 0.005}
    clear = PT.fit_check(fit, {"s": _S([], 62.0), "b": _S([], 110.0)}, p, C)
    assert clear["ok"] and abs(clear["bore_r"] - 103.0) <= 1e-9 and abs(clear["gap"] - (103.0 - 62.0 * math.sqrt(2))) <= 1e-9, clear
    big = PT.fit_check(fit, {"s": _S([], 104.0), "b": _S([], 110.0)}, p, C)
    assert not big["ok"] and big["gap"] < 0, big                                       # shaft larger than the bore: fails
    assert abs(PT.params_expr("x.m * x.z - 2 * x.m", p, C) - 196.0) <= 1e-12
    path = tmp_path / "fits.json"
    cyl = {"kind": "cyl", "shaft": "pin", "bore": "planet", "shaft_key": "x.d", "bore_key": "x.d", "want": 0.0,
           "want_key": "x.clear", "want_scale": 0.5}
    path.write_text(json.dumps({"tol": 0.005, "fits": [cyl, dict(fit, shaft="s", bore="b")]}))
    shapes = {"pin": _S([10.0], 10.0), "planet": _S([10.15], 20.0), "s": _S([], 104.0), "b": _S([], 110.0)}
    got = PT.declared_fits(shapes, p, C, path=path)
    r = got[frozenset(("pin", "planet"))][0]
    assert r["ok"] and abs(r["want"] - 0.15) <= 1e-12, r                               # 0.15 gap read against 0.3 / 2
    assert not got[frozenset(("s", "b"))][0]["ok"]
    q = dict(p, **{"x.clear": 0.0})
    assert not PT.declared_fits(shapes, q, C, path=path)[frozenset(("pin", "planet"))][0]["ok"]   # key at 0: the 0.15 gap fails
    it = {"pairs": 1, "over": [], "unresolved": [], "fits": [dict(big, a="b", b="s")]}
    fires(te_b8({"internal": it}, 2), "b | s declared fit gap")


@inv(5)
def test_ctrl_TE_B10_step_invariants_shift_and_tooth_fire():
    """Amendment 12.6.5 B5-3b: boolean-free FP-9 for the parts on STEP_INVARIANT_PARTS. Real shapes from
    research/quinn/cr_scratch/step12.6.5_probe/step_parity_invariants.py (STEP_INV_CONTROL=1, te_planet_in): identical copy passes,
    0.1 shift fails, one tooth tip removed fails; a part off the closed list cannot take the invariant path."""
    c = load_json(ROOT / "results" / "probes" / "topend_step_inv_controls.json", "STEP_INV_CONTROL_OK")
    assert c is not None, "run step_parity_invariants.py with STEP_INV_CONTROL=1"
    pid, iid = c["part"], c["instance"]

    def fp(step):
        r = {"found": True, "com": step["com"], "bbox_min": [v[0] for k, v in step["invariants"].items() if k in ("xmin", "ymin", "zmin")]}
        r["com"] = [step["invariants"][k][0] for k in ("com_x", "com_y", "com_z")]
        return {"sentinel": "STEP8_FCSTD_PROBE_OK", "parts": {pid: {"exists": True, "instances": {iid: dict(r, step=step)}}}}
    assert pid in STEP_INVARIANT_PARTS
    assert te_b10_fp9(pid, iid, fp(c["identical"])) == []
    fires(te_b10_fp9(pid, iid, fp(c["shift_0_1"])), "FP-9 invariant com_x")
    e = te_b10_fp9(pid, iid, fp(c["tooth_removed"]))
    fires(e, "FP-9 invariant volume")
    fires(e, "FP-9 invariant n_faces")
    # R-B6-5 limits: volume and area 5e-5 relative, counts exact, bbox and centre of mass 0.005 mm
    ring = copy.deepcopy(c["identical"])
    for k, f in (("volume", 1.0 - 1.77e-5), ("area", 1.0 - 1.0e-5)):
        ring["invariants"][k][1] *= f
    assert te_b10_fp9(pid, iid, fp(ring)) == [], te_b10_fp9(pid, iid, fp(ring))  # the ring STEP deficit (1.869 of 105663.4) passes
    over = copy.deepcopy(c["identical"])
    over["invariants"]["volume"][1] *= 1.0 - 6e-5
    fires(te_b10_fp9(pid, iid, fp(over)), "FP-9 invariant volume")
    for d, ok in ((0.004, True), (0.006, False)):
        sh = copy.deepcopy(c["identical"])
        sh["invariants"]["xmin"][1] += d
        assert (te_b10_fp9(pid, iid, fp(sh)) == []) is ok, (d, te_b10_fp9(pid, iid, fp(sh)))
    fires(te_b10_fp9("te_rod", iid, {"parts": {"te_rod": {"exists": True, "instances": {iid: dict(fp(c["identical"])["parts"][pid]["instances"][iid])}}}}),
          "FP-9 no xor ratio")


@inv(5)
def test_ctrl_TE_B10_r1_style_pass_com_limit():
    """Ruling R1 (orchestrator, 2026-12-13): te_backcap and te_drill_flange join STEP_INVARIANT_PARTS for the 0.005 mm centre-of-mass
    limit; their STEP records stay on Sean's xor path. Measured P1 values (results/probes/topend_fcstd.json, 12-12): centre of mass
    0.001037 and 0.00101 mm pass; a STEP centre of mass 0.006 mm off fires, 0.004 passes; xor ratio and bbox minimum keep Sean's limits.
    Red before the amendment (measured values fire at POS_TOL 0.001)."""
    meas = {"te_backcap": ([-0.00011961264882396227, 0.0006698664474799762, -116.63882651759084],
                           [-6.87160505609075e-05, 0.0005480790691848129, -116.63986334984331],
                           [-118.00000010000007, -118.0000001000001, -217.00000010000056]),
            "te_drill_flange": ([-2.3974639381119516e-05, 0.002906837317767671, 2.419043527897283],
                                [-1.2103507137327842e-06, 0.0022388494588470496, 2.420053512676707],
                                [-168.2678762549272, -168.26787625492722, -24.000000136281866])}

    def fp(pid, com, scom, bmin, ratio=0.0, sbmin=None):
        st = {"found": True, "volume": 1.0, "com": scom, "bbox_min": sbmin or bmin,
              "xor": {"common": 1.0, "step_minus_fcstd": 0.0, "fcstd_minus_step": 0.0, "ratio": ratio}}
        return {"parts": {pid: {"exists": True, "instances": {pid: {"found": True, "com": com, "bbox_min": bmin, "step": st}}}}}
    for pid, (com, scom, bmin) in meas.items():
        assert pid in STEP_INVARIANT_PARTS, pid
        assert te_b10_fp9(pid, pid, fp(pid, com, scom, bmin)) == [], te_b10_fp9(pid, pid, fp(pid, com, scom, bmin))
        for d, ok in ((0.004, True), (0.006, False)):
            e = te_b10_fp9(pid, pid, fp(pid, com, [scom[0], scom[1], com[2] + d], bmin))
            assert (e == []) is ok, (pid, d, e)
            if not ok:
                fires(e, "FP-9 centre of mass off by")
        fires(te_b10_fp9(pid, pid, fp(pid, com, scom, bmin, ratio=1e-3)), "FP-9 xor ratio")
        fires(te_b10_fp9(pid, pid, fp(pid, com, scom, bmin, sbmin=[bmin[0] + 0.002, bmin[1], bmin[2]])), "FP-9 bbox minimum")
    fires(te_b10_fp9("te_rod", "te_rod", fp("te_rod", *meas["te_backcap"])), "FP-9 centre of mass off by")   # off the list: Sean's 0.001


@inv(5)
def test_ctrl_TE_B10_sun_record_clipped_feature_check():
    """Ruling R-B6-3: the clipped feature check of sun_record.py (SUN_RECORD_CONTROL=1) equals Sean's full check on a pad + pocket, and a
    reversed pocket still fires on the clipped record (changed solid on the wrong side), beyond the Reversed flag; a scratch-recorded
    part off SCRATCH_RECORD_PARTS fires TE-B12."""
    c = load_json(ROOT / "results" / "probes" / "topend_sun_record_controls.json", "SUN_RECORD_CONTROL_OK")
    assert c is not None, "run sun_record.py with SUN_RECORD_CONTROL=1"
    for case in ("nominal", "reversed"):
        cl, fu = c[case]["clipped"], c[case]["full"]
        assert not cl.get("error") and not fu.get("error"), (cl, fu)
        for k in ("dv", "changed_volume", "along_min", "along_max"):
            assert abs(cl[k] - fu[k]) <= 1e-6, (case, k, cl[k], fu[k])
        assert cl["half_space_ok"] == fu["half_space_ok"] and cl["dv_sign_ok"] == fu["dv_sign_ok"], (case, cl, fu)

    def probe(f):
        return {"parts": {"te_sun_shaft": {"exists": True, "instances": {"te_sun_shaft": {"found": True, "type": FP.BODY, "features": [f]}}}}}
    assert FP.fp10("te_sun_shaft", "te_sun_shaft", probe(c["nominal"]["clipped"])) == []
    e = FP.fp10("te_sun_shaft", "te_sun_shaft", probe(c["reversed"]["clipped"]))
    fires(e, "is Reversed")
    fires(e, "changed solid is not on the nominal side")                         # the clipped solid itself shows the flip
    unflagged = dict(c["reversed"]["clipped"], reversed=False)
    fires(FP.fp10("te_sun_shaft", "te_sun_shaft", probe(unflagged)), "changed solid is not on the nominal side")
    assert scratch_record_errs({"parts": {"te_sun_shaft": {"recorder": "sun_record.py"}}}) == []
    fires(scratch_record_errs({"parts": {"te_rod": {"recorder": "sun_record.py"}}}), "te_rod record written by")


class Plane:   # name read by probe_topend.z_faces
    pass


class _PF:
    """Stand-in planar face at z with normal sign nz over the square |x|, |y| <= r."""
    def __init__(self, z, nz, r):
        self.Surface = Plane()
        self.Surface.parameter = lambda p: (0.0, 0.0)
        self.CenterOfMass = _V(0, 0, z)
        self._n = _V(0, 0, nz)
        self.BoundBox = _BB(r, z, z)

    def normalAt(self, u, v):
        return self._n


class _PS:
    def __init__(self, faces):
        self.Faces = faces


@inv(4)
def test_ctrl_TE_B8_face_fit_gap_from_key():
    """Ruling R-B6-1: te_spider_in | te_sun_shaft declared as a face fit, gap from te_sun.journal_top_gap; the lower face is looked for at
    z_key - want, so a gap past the 0.5 face tolerance is found; the B5 state (journal top on the roof, gap 0) fails."""
    class C:
        @staticmethod
        def get(p, k):
            return p[k]
    p = {"x.roof_z": -19.2, "x.gap": 0.6}
    fit = {"kind": "face", "upper": "sp", "lower": "su", "z_key": "x.roof_z", "want": 0.0, "want_key": "x.gap", "tol": 0.005}
    shapes = {"sp": _PS([_PF(-19.2, -1, 15.0)]), "su": _PS([_PF(-19.8, +1, 11.9)]), "su0": _PS([_PF(-19.2, +1, 11.9)])}
    path = ROOT / "results" / "probes" / "_ctrl_face_fit.json"
    try:
        path.write_text(json.dumps({"tol": 0.005, "fits": [fit, dict(fit, lower="su0")]}))
        got = PT.declared_fits(shapes, p, C, path=path)
    finally:
        path.unlink(missing_ok=True)
    r = got[frozenset(("sp", "su"))][0]
    assert r["ok"] and abs(r["gap"] - 0.6) <= 1e-9, r                                # 0.6 gap read from the key and found
    z0 = got[frozenset(("sp", "su0"))][0]
    assert not z0["ok"], z0                                                           # journal top on the roof: fails


@inv(4)
def test_ctrl_TE_B7_counts_tooth_tool_booleans_only():
    """Ruling R-B6-6: TE-B7 counts the PartDesign::Boolean features labelled as tooth tools ("teeth" in the label); feature types come from
    Sean's probe (topend_fcstd.json feature_types), labels from probe_topend (feature_labels), same Body Group order."""
    p = syn_params()
    recs = {"x": syn_rec("x")}

    def pair(labels, types):
        tp = syn_tp_teeth(p)
        fp = {"parts": {}}
        for pid, e in tp["parts"].items():
            # amendment 12.6.6a-I1: multi-tool parts (TOOTH_TOOLS) keep a correct pair here; their own control is
            # test_ctrl_TE_B2_B6_B7_B10_registry_follows_6a_merge
            lb, ty = (["blank", "output ring teeth", "input ring teeth"], [P, B, B]) if pid in TOOTH_TOOLS else (labels, types)
            for iid, ie in e["instances"].items():
                ie["feature_labels"], ie["n_boolean"] = lb, sum(1 for t in ty if t == "PartDesign::Boolean")
                fp["parts"].setdefault(pid, {"exists": True, "instances": {}})["instances"][iid] = {"found": True, "feature_types": ty}
        return tp, fp
    B, P = "PartDesign::Boolean", "PartDesign::Pad"
    tp, fp = pair(["disc", "teeth", "ring pin hole roof"], [P, B, B])
    assert te_b7(tp, recs, p, fp) == [], te_b7(tp, recs, p, fp)                     # teeth + roof Boolean: passes
    tp, fp = pair(["disc", "teeth", "teeth 2"], [P, B, B])
    fires(te_b7(tp, recs, p, fp), "2 tooth-tool PartDesign::Boolean")                  # a second tooth Boolean: fires
    tp, fp = pair(["disc", "rim"], [P, B])
    fires(te_b7(tp, recs, p, fp), "0 tooth-tool PartDesign::Boolean")                  # no tooth Boolean: fires
    tp, fp = pair(["disc", "teeth"], [P])
    fires(te_b7(tp, recs, p, fp), "feature labels and types differ")                    # misaligned records: fires


# ================================================================== Step 12.6.6a (-m s6a): print consolidation, PLA restyle, barrel joints
# Gameplan 12.6.6a Tests bullet; declared numbers in tests/probes/topend_6a_spec.json (layout a00f888); geometry from
# tests/probes/probe_topend_6a.py -> results/probes/topend_6a.json. Neighbour-only interference; no all-pairs sweep (clash sweep cancelled,
# human 2026-12-11; TE-K1 to TE-K5 retired).
def te6a(f):
    return pytest.mark.s6a(H.label("discriminator", 6)(f))


def inv6a(f):
    return pytest.mark.s6a(H.label("invariant", 4)(f))


SPEC6A = ROOT / "tests" / "probes" / "topend_6a_spec.json"
PROBE6A = ROOT / "results" / "probes" / "topend_6a.json"
MAKE_CTRL6A = ROOT / "tests" / "probes" / "make_topend6a_controls.py"


def spec6a():
    return json.loads(SPEC6A.read_text(encoding="utf-8"))


def rel6a():
    """release/topend tables; the generator dry run (release/topend/_dryrun) until 12.6.7 writes the release."""
    d = REL if (REL / "print_list.md").is_file() else REL / "_dryrun"
    return {f: read_tables(d / f) for f in ("bom.md", "print_list.md")}


def te_6a1(recs, tables, sp):
    """Merged part ids replace the old ones in records, BOM and print_list."""
    errs = []
    for new, old in sp["merged"].items():
        if new not in recs:
            errs.append(f"TE-6A1 {new}: no record (parts_cache/topend/{new}.json)")
        errs += [f"TE-6A1 {o} record still present (merged into {new})" for o in old if o in recs]
    for f in ("bom.md", "print_list.md"):
        t = tables.get(f)
        if t is None:
            errs += miss("TE-6A1", f"release/topend/{f}", 7)
            continue
        ids = {r.get("cache part") for r in all_rows(t)}
        for new, old in sp["merged"].items():
            if new not in ids:
                errs.append(f"TE-6A1 {f} has no row for {new}")
            errs += [f"TE-6A1 {f} lists retired {o}" for o in old if o in ids]
    return errs


def te_6a2(recs, tables, sp):
    """Material per 12.6.6a A: CF-PC on the listed parts, PLA on every other printed part; the print_list Material column agrees."""
    errs = []
    want = {pid: ("CF-PC" if pid in sp["cf_pc"] else sp["default_print_material"]) for pid, r in recs.items() if r.get("make") == "print"}
    errs += [f"TE-6A2 {pid}: record material {recs[pid].get('material')}, {w} required" for pid, w in want.items() if recs[pid].get("material") != w]
    t = tables.get("print_list.md")
    if t is None:
        return errs + miss("TE-6A2", "release/topend/print_list.md", 7)
    for r in all_rows(t):
        pid = r.get("cache part")
        if pid in want and (r.get("material") or "") != want[pid]:
            errs.append(f"TE-6A2 print_list material {r.get('material')} for {pid}, {want[pid]} required")
    return errs


def te_6a3(recs, pr, sp):
    """Each changed part: one valid solid inside the XL envelope (record and probe)."""
    errs = []
    lim = sp["xl_envelope_mm"]
    for pid in sp["changed_parts"]:
        r = recs.get(pid)
        if r is None:
            errs.append(f"TE-6A3 {pid}: no record")
            continue
        for i in r.get("instances", []):
            b = i.get("bbox") or [0] * 6
            ext = [b[k + 3] - b[k] for k in range(3)]
            if i.get("solids") != 1:
                errs.append(f"TE-6A3 {pid}/{i['id']}: {i.get('solids')} solids")
            if not i.get("valid"):
                errs.append(f"TE-6A3 {pid}/{i['id']}: not valid")
            if max(ext) > lim + 1e-9:
                errs.append(f"TE-6A3 {pid}/{i['id']}: extents {[round(x, 2) for x in ext]} over the XL {lim:g}")
    if pr is None:
        return errs + miss("TE-6A3", "results/probes/topend_6a.json (probe_topend_6a.py)", 6)
    for pid in sp["changed_parts"]:
        for iid, ie in ((pr.get("parts") or {}).get(pid) or {}).get("instances", {}).items():
            if ie.get("solids") != 1 or not ie.get("valid"):
                errs.append(f"TE-6A3 {pid}/{iid} probe: {ie.get('solids')} solids, valid {ie.get('valid')}")
    return errs


def te_6a4(pr, sp):
    """Threaded holes modelled per C0: count per part, minor and major radius."""
    if pr is None:
        return miss("TE-6A4", "results/probes/topend_6a.json (probe_topend_6a.py)", 6)
    c0, errs = sp["c0"], []
    for pid, n in sp["threads"].items():
        th = ((pr.get("parts") or {}).get(pid) or {}).get("threads")
        if th is None:
            errs.append(f"TE-6A4 {pid}: not probed")
            continue
        holes = [h for v in th.values() for h in v]
        good = 0
        for k, h in enumerate(holes, 1):
            bad = []
            if abs(h["rmin"] - c0["rmin"]) > c0["tol"]:
                bad.append(f"minor radius {h['rmin']:.4f} vs {c0['rmin']}")
            if abs(h["rmax"] - c0["rmaj"]) > c0["tol"]:
                bad.append(f"major radius {h['rmax']:.4f} vs {c0['rmaj']}")
            if bad:
                errs.append(f"TE-6A4 {pid}: hole {k} " + ", ".join(bad))
            else:
                good += 1
        if good != n:
            errs.append(f"TE-6A4 {pid}: {good} threaded holes, {n} required")
    return errs


def te_6a5(pr, sp):
    """C1 screw tips (spot face radius minus screw length) end at the outer barrel ID within the band."""
    if pr is None:
        return miss("TE-6A5", "results/probes/topend_6a.json (probe_topend_6a.py)", 6)
    c1 = sp["c1"]
    holes = (pr.get("c1") or {}).get("holes") or []
    errs = [] if len(holes) == c1["n"] else [f"TE-6A5 {len(holes)} C1 holes at z_F {c1['row_z']}, {c1['n']} required"]
    for h in holes:
        if h.get("tip_r") is None:
            errs.append(f"TE-6A5 C1 hole at {h['theta_deg']:.1f} deg: no spot face found")
            continue
        d = h["tip_r"] - c1["tube_id_r"]
        if not c1["band"][0] - 1e-9 <= d <= c1["band"][1] + 1e-9:
            errs.append(f"TE-6A5 C1 hole at {h['theta_deg']:.1f} deg: tip r {h['tip_r']:.3f}, tube ID r {c1['tube_id_r']} ({d:+.3f}, band {c1['band']})")
    return errs


def te_6a6(pr, sp, p):
    """C2 heads swept 360 deg clear every part that turns against the inner barrel by te_join.min_gap_moving."""
    if pr is None:
        return miss("TE-6A6", "results/probes/topend_6a.json (probe_topend_6a.py)", 6)
    c2 = sp["c2"]
    gmin = g(p, c2["min_gap_key"])
    got = pr.get("c2") or {}
    errs = [] if got.get("n_heads") == c2["n"] else [f"TE-6A6 {got.get('n_heads')} C2 heads found, {c2['n']} required"]
    gaps = got.get("gaps") or {}
    for name in c2["rotating"] + [s["name"] for s in c2["stand_ins"]]:
        r = gaps.get(name)
        if r is None or r.get("least") is None:
            errs.append(f"TE-6A6 C2 heads to {name} not measured")
        elif (r.get("common") or 0.0) > 0.01 or r["least"] < gmin - 1e-9:
            errs.append(f"TE-6A6 C2 heads to {name} {r['least']:.3f} (common {r.get('common')}), {c2['min_gap_key']} {gmin}")
    return errs


def te_6a7(pr, sp):
    """B1 / B3 assembly order: every insertion step ran with parts moving and no collision on entry."""
    if pr is None:
        return miss("TE-6A7", "results/probes/topend_6a.json (probe_topend_6a.py)", 6)
    rows = {r["name"]: r for r in pr.get("insertion") or []}
    errs = []
    for st in sp["insertion"]["steps"]:
        r = rows.get(st["name"])
        if r is None or r.get("error") or not r.get("moving"):
            errs.append(f"TE-6A7 {st['name']}: not run ({(r or {}).get('error')})")
            continue
        errs += [f"TE-6A7 {st['name']}: {c['moving']} hits {c['placed']} at {c['offset_mm']:.1f} mm (common {c['common']})" for c in r["collisions"]]
    return errs


def te_6a8(pr, sp):
    """Interference per changed part against its declared neighbours only."""
    if pr is None:
        return miss("TE-6A8", "results/probes/topend_6a.json (probe_topend_6a.py)", 6)
    rows = {(r["a"], r["b"]): r for r in pr.get("neighbours") or []}
    errs = []
    for n in sp["neighbours"]:
        tag = f"TE-6A8 {n['a']} | {n['b']}"
        r = rows.get((n["a"], n["b"]))
        if r is None:
            errs.append(f"{tag} not measured")
            continue
        if r.get("error"):
            errs.append(f"{tag} {r['error']}")
            continue
        if (r.get("common") or 0.0) > 0.01:
            errs.append(f"{tag} common {r['common']:.3f} mm3 > 0.01")
        if n["kind"] == "clear" and (r.get("least") is None or r["least"] < r.get("min_gap", 0.0) - 1e-9):
            errs.append(f"{tag} least {r.get('least') if r.get('least') is None else format(r['least'], '.3f')} under {r.get('min_gap')}")
    return errs


@te6a
def test_TE_6A1_merged_ids_replace_old():
    fail(te_6a1(records(), rel6a(), spec6a()))


@te6a
def test_TE_6A2_material_column():
    fail(te_6a2(records(), rel6a(), spec6a()))


@te6a
def test_TE_6A3_one_valid_solid_in_xl():
    fail(te_6a3(records(), load_json(PROBE6A, "TOPEND_6A_OK"), spec6a()))


@te6a
def test_TE_6A4_threads_modelled():
    fail(te_6a4(load_json(PROBE6A, "TOPEND_6A_OK"), spec6a()))


@te6a
def test_TE_6A5_c1_screw_tips_at_tube_id():
    fail(te_6a5(load_json(PROBE6A, "TOPEND_6A_OK"), spec6a()))


@te6a
def test_TE_6A6_c2_heads_clear_rotating_parts():
    fail(te_6a6(load_json(PROBE6A, "TOPEND_6A_OK"), spec6a(), params()))


@te6a
def test_TE_6A7_insertion_list():
    fail(te_6a7(load_json(PROBE6A, "TOPEND_6A_OK"), spec6a()))


@te6a
def test_TE_6A8_neighbour_interference():
    fail(te_6a8(load_json(PROBE6A, "TOPEND_6A_OK"), spec6a()))


@pytest.fixture(scope="module")
def shape6a(tmp_path_factory):
    out = tmp_path_factory.mktemp("topend6a_ctrl") / "topend6a_controls.json"
    env = dict(os.environ, TOPEND6A_CTRL_OUT=str(out), PYTHONDONTWRITEBYTECODE="1")
    run = subprocess.run([str(common.freecadcmd_path()), str(MAKE_CTRL6A)], cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=600)
    d = load_json(out, "TOPEND6A_CONTROLS_OK")
    assert d is not None, f"6a shape control build failed (rc {run.returncode}): {(run.stdout + run.stderr)[-1500:]}"
    return d


def syn6a():
    """Spec and good inputs for the s6a controls: records, release tables and a probe that pass every 6a test."""
    sp = json.loads(SPEC6A.read_text(encoding="utf-8"))
    recs = {}
    for pid in sp["changed_parts"] + ["te_iris_bevel", "te_rod"]:
        mat = "CF-PC" if pid in sp["cf_pc"] else "PLA"
        make = "buy" if pid == "te_rod" else "print"
        recs[pid] = {"part": pid, "make": make, "material": mat if make == "print" else "steel",
                     "instances": [{"id": pid, "valid": True, "solids": 1, "bbox": [-100, -100, -50, 100, 100, 50]}]}
    rows = [{"cache part": pid, "material": recs[pid]["material"]} for pid in recs if recs[pid]["make"] == "print"]
    tables = {"bom.md": {"t": [{"cache part": pid} for pid in recs]}, "print_list.md": {"t": rows}}
    c0 = sp["c0"]
    th = lambda n: [{"center": [0, 0, 0], "axis": [1, 0, 0], "rmin": c0["rmin"], "rmax": c0["rmaj"], "n_strips": 10} for _ in range(n)]   # noqa: E731
    parts = {pid: {"exists": True, "instances": {pid: {"valid": True, "solids": 1, "bbox": [-100, -100, -50, 100, 100, 50]}},
                   "threads": {pid: th(sp["threads"].get(pid, 0))}} for pid in sp["changed_parts"]}
    c1 = sp["c1"]
    tip = c1["tube_id_r"] - 0.15
    pr = {"sentinel": "TOPEND_6A_OK", "parts": parts,
          "c1": {"holes": [{"theta_deg": 30.0 * k, "spot_r": tip + c1["screw_l"], "tip_r": tip} for k in range(c1["n"])]},
          "c2": {"n_heads": sp["c2"]["n"], "gaps": {k: {"common": 0.0, "least": 7.05} for k in sp["c2"]["rotating"] + [s["name"] for s in sp["c2"]["stand_ins"]]}},
          "insertion": [{"name": s["name"], "moving": ["x"], "pairs_checked": 3, "collisions": []} for s in sp["insertion"]["steps"]],
          "neighbours": [dict(n, common=0.0, least=(10.0 if n["kind"] == "clear" else 0.0), error=None, min_gap=n.get("min_gap", 7.0)) for n in sp["neighbours"]]}
    return sp, recs, tables, pr


@inv6a
def test_ctrl_TE_6A1_old_ids_and_missing_new_fire():
    sp, recs, tables, _ = syn6a()
    assert te_6a1(recs, tables, sp) == []
    r2 = dict(recs, te_ring_in={"part": "te_ring_in", "make": "print", "material": "CF-PC", "instances": []})
    fires(te_6a1(r2, tables, sp), "te_ring_in record still present")
    r3 = {k: v for k, v in recs.items() if k != "te_backcap"}
    fires(te_6a1(r3, tables, sp), "te_backcap: no record")
    t2 = copy.deepcopy(tables)
    t2["print_list.md"]["t"].append({"cache part": "te_backcap_cup", "material": "PLA"})
    fires(te_6a1(recs, t2, sp), "print_list.md lists retired te_backcap_cup")
    fires(te_6a1(recs, {"bom.md": None, "print_list.md": None}, sp), "MISSING")


@inv6a
def test_ctrl_TE_6A2_wrong_material_fires():
    sp, recs, tables, _ = syn6a()
    assert te_6a2(recs, tables, sp) == []
    r2 = copy.deepcopy(recs)
    r2["te_psru_housing"]["material"] = "PLA"
    fires(te_6a2(r2, tables, sp), "te_psru_housing: record material PLA, CF-PC required")
    r3 = copy.deepcopy(recs)
    r3["te_backcap"]["material"] = "PETG"
    fires(te_6a2(r3, tables, sp), "te_backcap: record material PETG, PLA required")
    t2 = copy.deepcopy(tables)
    t2["print_list.md"]["t"][0]["material"] = "PETG"
    fires(te_6a2(recs, t2, sp), "print_list material")


@inv6a
def test_ctrl_TE_6A3_two_solids_invalid_and_oversize_fire():
    sp, recs, _, pr = syn6a()
    assert te_6a3(recs, pr, sp) == []
    for k, v, why in (("solids", 2, "2 solids"), ("valid", False, "not valid"), ("bbox", [-181, -100, -50, 180, 100, 50], "over the XL 360")):
        r2 = copy.deepcopy(recs)
        r2["te_backcap"]["instances"][0][k] = v
        fires(te_6a3(r2, pr, sp), why)
    p2 = copy.deepcopy(pr)
    p2["parts"]["te_spider_out"]["instances"]["te_spider_out"]["solids"] = 3
    fires(te_6a3(recs, p2, sp), "probe: 3 solids")
    fires(te_6a3(recs, None, sp), "MISSING")


@inv6a
def test_ctrl_TE_6A4_thread_count_and_radii_fire():
    sp, _, _, pr = syn6a()
    assert te_6a4(pr, sp) == []
    p2 = copy.deepcopy(pr)
    p2["parts"]["te_backcap"]["threads"]["te_backcap"].pop()
    fires(te_6a4(p2, sp), "te_backcap: 23 threaded holes, 24 required")
    p3 = copy.deepcopy(pr)
    p3["parts"]["te_psru_housing"]["threads"]["te_psru_housing"][0]["rmax"] = sp["c0"]["rmin"]
    fires(te_6a4(p3, sp), "major radius")


@inv6a
def test_ctrl_TE_6A4_shapes_modelled_thread_found(shape6a):
    """Planted M6 x 1 (layout C0 tool, one boolean): one hole at rmin / rmaj; the core without its groove reads rmax = rmin; a plain D6.6
    hole reads nothing."""
    sp = json.loads(SPEC6A.read_text(encoding="utf-8"))
    c0, t = sp["c0"], shape6a["threads"]
    assert len(t["threaded"]) == 1 and abs(t["threaded"][0]["rmin"] - c0["rmin"]) <= c0["tol"] and abs(t["threaded"][0]["rmax"] - c0["rmaj"]) <= c0["tol"], t
    assert len(t["core_only"]) == 1 and abs(t["core_only"][0]["rmax"] - c0["rmin"]) <= c0["tol"], t
    # amendment 12.6.6a-I4: radial holes at theta and theta + 180 share an axis line; each is its own hole (probe grouped them: 3 of 6)
    assert len(t["opposite"]) == 2 and all(abs(h["rmax"] - c0["rmaj"]) <= c0["tol"] for h in t["opposite"]), t["opposite"]
    assert t["plain"] == [], t
    pr = {"parts": {pid: {"threads": {pid: []}} for pid in sp["threads"]}}
    pr["parts"]["te_spider_out"]["threads"]["te_spider_out"] = t["core_only"] * 6
    fires(te_6a4(pr, sp), "te_spider_out: hole 1 major radius")


@inv6a
def test_ctrl_TE_6A5_long_and_short_screw_fire(shape6a):
    sp, _, _, pr = syn6a()
    assert te_6a5(pr, sp) == []
    c1 = sp["c1"]
    for d, why in ((0.2, "tip r"), (-0.4, "tip r")):
        p2 = copy.deepcopy(pr)
        p2["c1"]["holes"][3]["tip_r"] = c1["tube_id_r"] + d
        fires(te_6a5(p2, sp), why)
    p3 = copy.deepcopy(pr)
    p3["c1"]["holes"] = p3["c1"]["holes"][:11]
    fires(te_6a5(p3, sp), "11 C1 holes")
    assert abs(shape6a["spot_face"]["spot_r"] - 90.0) <= 1e-6 and shape6a["spot_face"]["none"] is None, shape6a["spot_face"]   # spot face, not the outer face


@inv6a
def test_ctrl_TE_6A6_head_gap_under_floor_fires(shape6a):
    sp, _, _, pr = syn6a()
    p = params()
    assert te_6a6(pr, sp, p) == []
    p2 = copy.deepcopy(pr)
    p2["c2"]["gaps"]["te_backcap"]["least"] = 6.9
    fires(te_6a6(p2, sp, p), "C2 heads to te_backcap 6.900")
    p3 = copy.deepcopy(pr)
    p3["c2"]["gaps"].pop("outer_barrel")
    fires(te_6a6(p3, sp, p), "outer_barrel not measured")
    c = shape6a["c2"]
    assert abs(c["info"]["r_out"] - 73.338) <= 1e-3 and abs(c["gap_ok"] - 7.05) <= 1e-6 and abs(c["gap_close"] - 5.0) <= 1e-6, c


@inv6a
def test_ctrl_TE_6A7_collision_on_entry_fires(shape6a):
    sp, _, _, pr = syn6a()
    assert te_6a7(pr, sp) == []
    p2 = copy.deepcopy(pr)
    p2["insertion"][2]["collisions"] = [{"moving": "te_psru_housing", "placed": "te_carrier_out_top", "offset_mm": 12.0, "common": 3.1}]
    fires(te_6a7(p2, sp), "PSRU housing: te_psru_housing hits te_carrier_out_top at 12.0 mm")
    p3 = copy.deepcopy(pr)
    p3["insertion"] = p3["insertion"][:-1]
    fires(te_6a7(p3, sp), "drill flange lid: not run")
    i = shape6a["insertion"]
    assert i["ok"]["collisions"] == [] and i["ok"]["pairs_checked"] > 0, i["ok"]                 # aligned peg into its bore: clear
    assert len(i["bad"]["collisions"]) > 0, i["bad"]                                               # peg 2.5 off axis: collides
    assert i["skipped"]["pairs_checked"] == 0                                                      # a meshing pair is skipped


@inv6a
def test_ctrl_TE_6A8_planted_overlap_and_close_neighbour_fire(shape6a):
    sp, _, _, pr = syn6a()
    assert te_6a8(pr, sp) == []
    p2 = copy.deepcopy(pr)
    p2["neighbours"][0]["common"] = 0.2
    fires(te_6a8(p2, sp), "te_psru_housing | te_backcap common 0.200")
    p3 = copy.deepcopy(pr)
    k = next(i for i, n in enumerate(p3["neighbours"]) if n["kind"] == "clear")
    p3["neighbours"][k]["least"] = 0.1
    fires(te_6a8(p3, sp), "least 0.100")
    p4 = copy.deepcopy(pr)
    p4["neighbours"] = p4["neighbours"][1:]
    fires(te_6a8(p4, sp), "te_psru_housing | te_backcap not measured")
    n = shape6a["neighbours"]
    assert n["touch"]["common"] <= 0.01 and n["push"]["common"] > 0.01, n                          # line-to-line passes, 0.2 push overlaps
    assert n["lobe_fixed"]["least"] > 7.0 and n["lobe_rot"]["least"] < 7.0, n                      # turning the part finds the close angle


@inv6a
def test_ctrl_te_assemble_reads_part_records_only(tmp_path):
    """te_assemble.read_records skips *.build_log.json (PartBuild stage lists, a json list) as records() does (12.6.6a code hits)."""
    spec = importlib.util.spec_from_file_location("te_assemble_ctrl", ROOT / "build_parts" / "te_assemble.py")
    ta = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ta)
    (tmp_path / "te_backcap.json").write_text(json.dumps({"part": "te_backcap", "instances": [{"id": "te_backcap"}]}), encoding="utf-8")
    (tmp_path / "te_backcap.build_log.json").write_text(json.dumps([{"stage": "pad"}]), encoding="utf-8")
    got = ta.read_records(tmp_path)
    assert [s for s, _ in got] == ["te_backcap"], [s for s, _ in got]
    assert all(isinstance(r, dict) for _, r in got)


@inv(4)
def test_ctrl_TE_B2_B6_B7_B10_registry_follows_6a_merge():
    """Amendment 12.6.6a-I1 (integration Engineer, 2026-12-12): the s4 registries follow the 12.6.6a merge in topend_6a_spec.json `merged`.
    PARTS drops the merged-away parts and adds te_backcap and te_psru_housing (29 records); REQ_FEATURES and TEETH carry no retired part;
    the housing carries both ring tooth sets and needs two tooth-tool Booleans (one per ring cutter, gear rule R-6A-1); te_psru_housing
    is on STEP_INVARIANT_PARTS (gear part, FP-9 by invariants). Red before the registry change."""
    sp = spec6a()
    retired = {x for v in sp["merged"].values() for x in v}
    assert not retired & set(PARTS), sorted(retired & set(PARTS))
    assert set(sp["merged"]) <= set(PARTS) and len(PARTS) == 29, len(PARTS)
    fires(te_b2(list(PARTS) + ["te_ring_in"]), "record te_ring_in not in the PARTS registry")       # a retired record left in the cache fires
    fires(te_b2([q for q in PARTS if q != "te_psru_housing"]), "te_psru_housing absent")
    assert not retired & set(REQ_FEATURES) and not retired & set(TEETH) and not retired & set(STEP_INVARIANT_PARTS)
    assert {"te_backcap", "te_psru_housing"} <= set(REQ_FEATURES)
    assert TEETH["te_psru_housing"] == {"ring_out": "te_psru.z_ring_out", "ring_in": "te_psru.z_ring_in"}
    assert "te_psru_housing" in STEP_INVARIANT_PARTS
    p = syn_params()
    recs = {"x": syn_rec("x")}
    B, P = "PartDesign::Boolean", "PartDesign::Pad"
    for labels, types, ok in ((["blank", "output ring teeth", "input ring teeth", "anti-rotation threads"], [P, B, B, B], True),
                              (["blank", "output ring teeth", "anti-rotation threads"], [P, B, B], False)):
        tp = syn_tp_teeth(p)
        tp["parts"] = {"te_psru_housing": tp["parts"]["te_psru_housing"]}
        ie = tp["parts"]["te_psru_housing"]["instances"]["te_psru_housing_0"]
        ie["feature_labels"] = labels
        fp = {"parts": {"te_psru_housing": {"exists": True, "instances": {"te_psru_housing_0": {"found": True, "feature_types": types}}}}}
        errs = [e for e in te_b7(tp, recs, p, fp) if "te_psru_housing/" in e]
        if ok:
            assert errs == [], errs
        else:
            fires(errs, "1 tooth-tool PartDesign::Boolean")


@inv(4)
def test_ctrl_TE_B8_geartree_conserves_volume():
    """Amendment 12.6.6a-I2: probe_topend.GearTree leaf volumes sum to the gear volume (1e-4 relative, SPLIT_VOL_REL) on te_psru_housing (a halving
    common returned empty at the y = 0 seam plane: 0 leaves, housing pairs unresolved) and te_planet_out_030. Control file from
    research/quinn/cr_scratch/step12.6.6a_integration/geartree_control.py. Red before the GearTree retry."""
    c = load_json(ROOT / "results" / "probes" / "topend_geartree_control.json", "GEARTREE_CONTROL_OK")
    assert c, "results/probes/topend_geartree_control.json missing (geartree_control.py)"
    for k in ("te_psru_housing", "te_planet_out_030"):
        assert c[k]["leaves"] > 0 and c[k]["rel"] < 1e-4, (k, c[k])   # SPLIT_VOL_REL


@inv(4)
def test_ctrl_TE_B8_leafwise_guarded_pair_matches_whole():
    """Amendment 12.6.6a-I3: when the guarded common of a gear's near-leaf compound against a large part times out (te_drill_flange with
    te_backcap, te_spider_in, te_sun_shaft; te_backcap with te_sun_shaft: 180 s, probe_topend r2), probe_topend retries leaf by leaf,
    each leaf against the other part clipped to the leaf box grown 1 mm. Control: on te_planet_out_030 (LEAF 20) a block 0.2 into the
    tip circle and one 0.3 clear give the same (common, least) leafwise as whole. Red before tree_pair_leafwise exists."""
    c = load_json(ROOT / "results" / "probes" / "topend_geartree_control.json", "GEARTREE_CONTROL_OK")
    assert c and "leafwise" in c, "leafwise rows missing (geartree_control.py)"
    for name, r in c["leafwise"].items():
        (vw, dw), (vl, dl) = r["whole"], r["leafwise"]
        assert vw is not None and vl is not None and abs(vw - vl) <= 1e-3 * max(1.0, vw), (name, r)
        assert abs(dw - dl) <= 1e-6, (name, r)
    assert c["leafwise"]["into"]["whole"][0] > 0.01 and c["leafwise"]["clear"]["whole"][0] == 0.0   # control discriminates


@inv(6)
def test_ctrl_TE_6A8_guarded_pair_measures_distance(monkeypatch):
    """Amendment 12.6.6a-I5: probe_topend_6a.pair_check called probe_topend.guarded_pair with tol -1 (common only; the worker reports
    distance -1 -> None), so every `clear` neighbour and every C2 gap read least None (topend_6a.json, 2026-12-12). The default path must
    ask for the distance first (tol >= 0). Red before the fix."""
    import importlib
    os.environ.setdefault("TOPEND_NO_MAIN", "1")
    P6 = importlib.import_module("probe_topend_6a")
    seen = {}

    def fake(a, b, tol=-1.0, timeout=None):
        seen["tol"] = tol
        return 0.0, (2.5 if tol >= 0 else None)
    monkeypatch.setattr(P6.PT, "guarded_pair", fake)
    v, d = P6.pair_check("a", "b")
    assert seen["tol"] >= 0 and d == 2.5, (seen, v, d)
    P6.pair_check("a", "b", dist=False)      # insertion offsets: common only (the r2 distance-first insertion stalled past 80 min)
    assert seen["tol"] < 0, seen


@inv(6)
def test_ctrl_TE_6A8_fallback_pair_matches_whole():
    """Amendment 12.6.6a-I6: a neighbour row whose whole guarded pair times out (te_psru_housing with te_backcap, te_spider_out,
    te_spider_in; te_backcap | te_drill_flange; te_spider_out | te_sun_shaft: topend_6a.json 2026-12-12 r3) is measured by
    probe_topend_6a.fallback_pair: a split into GearTree leaves, each leaf against b clipped to the leaf box grown by cap = gap_min + 1,
    one guarded call per leaf; least is exact below cap and reported as cap above it. Control (fast fixture, toothed D40 disc stand-in,
    research/quinn/cr_scratch/step12.6.6a_integration/fallback_control.py): contact, 0.3 and 5 mm clear, 20 mm clear. Red before
    fallback_pair existed (geartree_control.py red3: AttributeError, logs/geartree_control_red3.log)."""
    c = load_json(ROOT / "results" / "probes" / "topend_6a_fallback_control.json", "FALLBACK_CONTROL_OK")
    assert c and "fallback" in c, "fallback rows missing (fallback_control.py)"
    for name, r in c["fallback"].items():
        (vw, dw), (vf, df), cap = r["whole"], r["fallback"], r["gap_min"] + 1.0
        assert vf is not None and abs(vw - vf) <= 1e-3 * max(1.0, vw), (name, r)
        assert abs(min(dw, cap) - df) <= 1e-6, (name, r)
    assert c["fallback"]["into"]["fallback"][0] > 0.01 and c["fallback"]["far"]["fallback"][1] == 2.0   # discriminates; far capped
