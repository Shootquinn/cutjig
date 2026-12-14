"""Step 8.75 P-1c assembly suite: output/step8/jig_assembly.FCStd (App::Link per instance, ledger, five poses, STEP exported from it).
Pure python on JSON; pytest never launches FreeCAD. Inputs: parts_cache/step8/*.json (the instance records), the ledger results/step8_assembly_ledger.json
(build_parts/step8_assemble.py) and the probe results/probes/step8_assembly.json (tests/probes/probe_step8_assembly.py under freecadcmd, read-only on the FCStd).
Env overrides (scratch runs): STEP8_ASSEMBLY_PROBE, STEP8_ASM_LEDGER, STEP8_ASM_PARTS. Controls are built at test time from the records in this file (no folder outside tmp_path).

Rows (plan IDs at 3538030; every message starts "instance <id>", "part <id>" or "control <id>")
C-11  link placement at the start pose equals the ledger row within 0.01 mm and 0.01 deg; link world bbox minimum equals the JSON bbox minimum (0.01 mm); ledger row
      carries the JSON bbox minimum                                                             (per instance)
F-09  one App::Link per instance: every instance of a part has its link (per part design, names the missing instance); the link count equals the sum of the
      instances over parts_cache/step8 with no extra link; links use LinkTransform False and point at a Body, or a Part::Feature for the proxies  (per part, one total)
F-11  the five poses are present with dz from params (load 125, start 0, capture_end -500, park 125 + park_dz, top_stop 130 + park_dz); each moving instance (record
      `moves: true`) is translated by the pose dz, every fixed instance is unmoved       (per instance and pose)
F-12  jig_assembly.step exists, is not older than jig_assembly.FCStd, and its solid volume equals the link volume sum within 0.1 %
F-14  step8_assemble.py calls preflight_check before any call that creates a document (AST order)
F-08  the probe is not older than the assembly FCStd
Controls (Key Principle 9): ctrl_zero passes every row; one link displaced 1 mm (and 0.5 mm, and rotated 0.1 deg) fires C-11 by instance name; a missing link fires F-09 and
C-11; a pose with one moving part left behind fires F-11; a fixed part that moves fires F-11; park without park_dz fires F-11; a STEP older than the FCStd fires F-12;
a script with the call after newDocument fires F-14."""
import ast
import copy
import json
import math
import os
import pathlib

import pytest

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
META_DIR = pathlib.Path(os.environ["STEP8_ASM_PARTS"]) if os.environ.get("STEP8_ASM_PARTS") else ROOT / "parts_cache" / "step8"
PROBE = pathlib.Path(os.environ["STEP8_ASSEMBLY_PROBE"]) if os.environ.get("STEP8_ASSEMBLY_PROBE") else ROOT / "results" / "probes" / "step8_assembly.json"
LEDGER = pathlib.Path(os.environ["STEP8_ASM_LEDGER"]) if os.environ.get("STEP8_ASM_LEDGER") else ROOT / "results" / "step8_assembly_ledger.json"
SCRIPT = ROOT / "build_parts" / "step8_assemble.py"
SENTINEL = "STEP8_ASSEMBLY_PROBE_OK"
POSES = ("load", "start", "capture_end", "park", "top_stop")
import build_parts.step8col as _C8  # noqa: E402
POSE_DZ_Q = {k: v for k, v in _C8.POSE_DZ.items()}   # moving-group offsets before park_dz (step8col, 12.7 layout: park 403.86, top_stop 408.86)
QUINN_PARK_Z = 947.84                                                                              # Quinn's upper.park_z, z_A (DECLARED, step8lib.QUINN_PARK_Z)
TOL_MM, TOL_DEG, STEP_VOL_TOL = 0.01, 0.01, 1e-3
PROXIES = ("cage_block", "lift_nut", "foot_saddle", "vwheel", "t_joint", "motor_bracket")   # Part::Feature: head compounds, bought-part proxies, Quinn's imported STEPs (12.7)


def load_meta(path):
    out = {}
    for jp in sorted(path.glob("*.json")):
        j = json.loads(jp.read_text(encoding="utf-8"))
        out[jp.stem] = {"moves": bool(j.get("moves", False)), "instances": j.get("instances", [])}
    return out


def load_json(path, sentinel=None):
    if not path.is_file():
        return None
    d = json.loads(path.read_text(encoding="utf-8"))
    return d if sentinel is None or d.get("sentinel") == sentinel else None


def expected_poses():
    """{pose: dz} from params: Quinn's offsets plus park_dz = upper.park_z - 947.84 on park and top_stop (DN 63 (h))."""
    from build_parts import step8lib as L
    pdz = common.get(L.params(), "upper.park_z") - QUINN_PARK_Z
    d = dict(POSE_DZ_Q)
    d["park"] += pdz
    d["top_stop"] += pdz
    return d, pdz


# ------------------------------------------------------------------ matrices (4x4 row lists)
def pos_mm(a, b):
    return max(abs(a[i][3] - b[i][3]) for i in range(3))


def rot_deg(a, b):
    r = [[sum(a[i][k] * b[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    return math.degrees(math.acos(max(-1.0, min(1.0, (r[0][0] + r[1][1] + r[2][2] - 1.0) / 2.0))))


def link(probe, iid):
    return ((probe or {}).get("links") or {}).get(iid)


# ------------------------------------------------------------------ comparison functions (shared by the cases and the controls)
def probe_ok(probe):
    if probe is None:
        return [f"probe {PROBE} missing or without sentinel {SENTINEL}"]
    if not probe["assembly"].get("exists"):
        return [f"assembly FCStd MISSING ({probe['assembly']['path']})"]
    return []


def f09_part(pid, ids, probe):
    e = probe_ok(probe)
    if e:
        return [f"part {pid}: F-09 {e[0]}"]
    errs = []
    for i in ids:
        l = link(probe, i)
        if l is None:
            errs.append(f"part {pid}/{i}: F-09 no App::Link for instance {i}")
        elif l["type"] != "App::Link":
            errs.append(f"part {pid}/{i}: F-09 object is {l['type']}, not App::Link")
        elif l.get("link_transform"):
            errs.append(f"part {pid}/{i}: F-09 LinkTransform True (Link.Placement must be the only transform, LLM-PLM 2.7)")
        elif l.get("linked_label") != i:
            errs.append(f"part {pid}/{i}: F-09 link points at {l.get('linked_label')!r}")
        else:
            want = "Part::Feature" if pid in PROXIES else "PartDesign::Body"
            if l.get("linked_type") != want:
                errs.append(f"part {pid}/{i}: F-09 linked object is {l.get('linked_type')}, expected {want}")
    return errs


def f09_total(meta, probe):
    e = probe_ok(probe)
    if e:
        return [f"F-09 {e[0]}"]
    ids = {r["id"] for m in meta.values() for r in m["instances"]}
    n = sum(len(m["instances"]) for m in meta.values())
    errs = []
    if len(probe["links"]) != n:
        errs.append(f"F-09 {len(probe['links'])} links vs {n} instances ({n - len(probe['links'])} short)")
    errs += [f"F-09 link {k} has no instance record" for k in probe["links"] if k not in ids]
    return errs


def c11(iid, rec, row, probe):
    e = probe_ok(probe)
    if e:
        return [f"instance {iid}: C-11 {e[0]}"]
    l = link(probe, iid)
    if l is None:
        return [f"instance {iid}: C-11 link ABSENT"]
    if row is None:
        return [f"instance {iid}: C-11 no ledger row"]
    errs = []
    if max(abs(a - b) for a, b in zip(row["json_bbox_min"], rec["bbox"][:3])) > 1e-6:
        errs.append(f"instance {iid}: C-11 ledger bbox minimum {row['json_bbox_min']} vs JSON {rec['bbox'][:3]}")
    got = l["placement"]["start"]
    dp, da = pos_mm(got, row["link_placement_start"]), rot_deg(got, row["link_placement_start"])
    if dp > TOL_MM or da > TOL_DEG:
        errs.append(f"instance {iid}: C-11 link placement off the ledger by {dp:.3f} mm, {da:.3f} deg (limits {TOL_MM} mm, {TOL_DEG} deg)")
    bb = l["bbox"]["start"][:3]
    park = [0.0, 0.0, 0.0]
    if row.get("role") == "alternate":     # an unused collet size sits on the park row (step8_assemble.py): the link bbox minimum is the JSON minimum plus park_offset
        park = list(row.get("park_offset") or [])
        want = [row["link_placement_start"][i][3] - row["source_placement"][i][3] for i in range(3)]
        if len(park) != 3 or max(abs(a - b) for a, b in zip(park, want)) > 1e-6:
            errs.append(f"instance {iid}: C-11 ledger park_offset {park} vs link minus source placement {[round(v, 6) for v in want]}")
            park = want
    off = max(abs(a - (b + o)) for a, b, o in zip(bb, rec["bbox"][:3], park))
    if off > TOL_MM:
        errs.append(f"instance {iid}: C-11 link world bbox minimum {[round(v, 3) for v in bb]} vs JSON {[round(a + o, 3) for a, o in zip(rec['bbox'][:3], park)]} (off {off:.3f} mm, limit {TOL_MM})")
    return errs


def f11_poses(probe, want):
    e = probe_ok(probe)
    if e:
        return [f"F-11 {e[0]}"]
    errs = []
    for n in POSES:
        e = probe["poses"].get(n)
        if e is None:
            errs.append(f"F-11 pose {n} absent")
        elif abs(e["dz_cell"] - want[n]) > 1e-6 or abs(e["dz_moving_selected"] - want[n]) > 1e-6:
            errs.append(f"F-11 pose {n}: dz cell {e['dz_cell']}, selected {e['dz_moving_selected']} vs params {want[n]:.4f}")
    return errs


def f11_inst(iid, moving, pose, want, probe):
    e = probe_ok(probe)
    if e:
        return [f"instance {iid}: F-11 {pose}: {e[0]}"]
    l = link(probe, iid)
    if l is None:
        return [f"instance {iid}: F-11 {pose}: link ABSENT"]
    if pose not in l["placement"] or "start" not in l["placement"]:
        return [f"instance {iid}: F-11 pose {pose} not probed"]
    a, b = l["placement"]["start"], l["placement"][pose]
    dz = want[pose] if moving else 0.0
    errs = []
    if abs(b[0][3] - a[0][3]) > TOL_MM or abs(b[1][3] - a[1][3]) > TOL_MM or abs(b[2][3] - a[2][3] - dz) > TOL_MM or rot_deg(a, b) > TOL_DEG:
        errs.append(f"instance {iid} ({'moving' if moving else 'fixed'}): F-11 {pose}: placement z moved {b[2][3] - a[2][3]:+.3f} mm, expected {dz:+.3f}")
    bz = l["bbox"][pose][2] - l["bbox"]["start"][2]
    if abs(bz - dz) > TOL_MM:
        errs.append(f"instance {iid}: F-11 {pose}: world bbox z moved {bz:+.3f} mm, expected {dz:+.3f}")
    return errs


def f12(probe, fcstd_mtime=None, step_mtime=None):
    e = probe_ok(probe)
    if e:
        return [f"F-12 {e[0]}"]
    st = probe["step"]
    fm = probe["assembly"]["mtime"] if fcstd_mtime is None else fcstd_mtime
    if not st.get("exists"):
        return [f"F-12 STEP {st['path']} missing"]
    sm = st["mtime"] if step_mtime is None else step_mtime
    errs = []
    if sm < fm:
        errs.append(f"F-12 STEP older than the FCStd ({sm:.0f} < {fm:.0f}); a STEP not exported from the current FCStd is a defect")
    v, w = st.get("volume"), probe["assembly"].get("link_volume_sum_start")
    if v is None:
        errs.append("F-12 STEP volume not probed")
    elif w and abs(v - w) > STEP_VOL_TOL * w:
        errs.append(f"F-12 STEP solid volume {v:.1f} vs link volume sum {w:.1f} ({100 * (v - w) / w:+.3f} %, limit 0.1 %)")
    return errs


def f08(probe, probe_path):
    if probe_ok(probe):
        return [f"F-08 {probe_ok(probe)[0]}"]
    if probe_path.stat().st_mtime < probe["assembly"]["mtime"]:
        return ["F-08 stale probe: assembly FCStd newer than the probe file"]
    return []


def f14(src):
    """AST order: in main(), the first call of preflight_check precedes the first call of newDocument or of any function that creates a document."""
    tree = ast.parse(src)
    fns = {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}

    def callee(c):
        return c.func.attr if isinstance(c.func, ast.Attribute) else getattr(c.func, "id", "")
    mk = {"newDocument"} | {n for n, f in fns.items() if any(isinstance(c, ast.Call) and callee(c) == "newDocument" for c in ast.walk(f))}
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


def fail_first(errs):
    assert not errs, f"{len(errs)} error(s); first: {errs[0]}" + ("" if len(errs) == 1 else "\n" + "\n".join(errs[1:6]))


# ------------------------------------------------------------------ cases
META = load_meta(META_DIR)
PROBED = load_json(PROBE, SENTINEL)
LED = load_json(LEDGER)
LROWS = {r["id"]: r for r in (LED or {}).get("instances", [])}
WANT, PARK_DZ = expected_poses()
PARTS = list(META)
INST = [(p, r) for p in PARTS for r in META[p]["instances"]]
INST_IDS = [f"{p}/{r['id']}" for p, r in INST]
CASES = [(p, r, pose) for p, r in INST for pose in POSES]
CASE_IDS = [f"{p}/{r['id']}@{pose}" for p, r, pose in CASES]


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid", PARTS)
def test_F09_link_per_instance(pid):
    fail_first(f09_part(pid, [r["id"] for r in META[pid]["instances"]], PROBED))


@H.label("discriminator", 8)
def test_F09_link_count():
    fail_first(f09_total(META, PROBED))


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec", INST, ids=INST_IDS)
def test_C11_link_equals_ledger(pid, rec):
    fail_first(c11(rec["id"], rec, LROWS.get(rec["id"]), PROBED))


@H.label("invariant", 4)
def test_C11_ledger_present():
    assert LED is not None and LED.get("sentinel") == "STEP8_ASM_LEDGER_OK", f"ledger {LEDGER} missing"
    assert not LED.get("partial"), f"ledger is partial: {len(LED['missing_instances'])} instances of {len(LED['missing_designs'])} designs missing"


@H.label("discriminator", 8)
def test_F11_five_poses_from_params():
    fail_first(f11_poses(PROBED, WANT))


@H.label("invariant", 4)
def test_F11_park_dz_is_params_value():
    assert abs(WANT["park"] - POSE_DZ_Q["park"] - PARK_DZ) < 1e-9 and abs(WANT["top_stop"] - POSE_DZ_Q["top_stop"] - PARK_DZ) < 1e-9


@H.label("discriminator", 8)
@pytest.mark.parametrize("pid,rec,pose", CASES, ids=CASE_IDS)
def test_F11_pose_translation(pid, rec, pose):
    fail_first(f11_inst(rec["id"], META[pid]["moves"], pose, WANT, PROBED))


@H.label("discriminator", 8)
def test_F11_some_instance_moves():
    assert any(m["moves"] for m in META.values()), "no record marks `moves: true`: the pose test has no moving instance"


@H.label("discriminator", 8)
def test_F12_step_exported_from_fcstd():
    fail_first(f12(PROBED))


@H.label("invariant", 4)
def test_F08_probe_not_stale():
    fail_first(f08(PROBED, PROBE))


@H.label("invariant", 4)
def test_F14_preflight_before_newdocument():
    assert SCRIPT.is_file(), f"{SCRIPT} MISSING"
    fail_first(f14(SCRIPT.read_text(encoding="utf-8")))


# ------------------------------------------------------------------ controls: a synthetic assembly built from the records
def rz(deg, dz=0.0):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [[c, -s, 0.0, 0.0], [s, c, 0.0, 0.0], [0.0, 0.0, 1.0, dz], [0.0, 0.0, 0.0, 1.0]]


def synth(meta, want, rotated=()):
    """(probe, ledger) of an untouched assembly: link i at the start pose = Rz(azimuth) with base z 0; bbox minimum = JSON minimum; moving links move by the pose dz."""
    links, rows = {}, []
    for pid, m in meta.items():
        for r in m["instances"]:
            iid = r["id"]
            az = 150.0 if iid in rotated else 0.0
            pl, bb = {}, {}
            for pose in POSES:
                dz = want[pose] if m["moves"] else 0.0
                pl[pose] = rz(az, dz)
                bb[pose] = [r["bbox"][0], r["bbox"][1], r["bbox"][2] + dz, r["bbox"][3], r["bbox"][4], r["bbox"][5] + dz]
            links[iid] = {"type": "App::Link", "linked_type": "Part::Feature" if pid in PROXIES else "PartDesign::Body", "linked_label": iid,
                          "link_transform": False, "placement": pl, "bbox": bb}
            rows.append({"id": iid, "part": pid, "group": "moving" if m["moves"] else "fixed", "json_bbox_min": r["bbox"][:3], "link_placement_start": rz(az)})
    poses = {n: {"index": i, "dz_cell": want[n], "dz_moving_selected": want[n]} for i, n in enumerate(POSES)}
    probe = {"sentinel": SENTINEL, "assembly": {"path": "ctrl", "exists": True, "mtime": 1000.0, "link_volume_sum_start": 1.0e6},
             "step": {"path": "ctrl.step", "exists": True, "mtime": 1001.0, "volume": 1.0e6}, "links": links, "poses": poses}
    return probe, {r["id"]: r for r in rows}


CMETA = load_meta(ROOT / "parts_cache" / "step8") if (ROOT / "parts_cache" / "step8").is_dir() else META
MOVER = next((r["id"] for p, m in CMETA.items() if m["moves"] for r in m["instances"]), None)
FIXED = next((r["id"] for p, m in CMETA.items() if not m["moves"] and p not in PROXIES for r in m["instances"]), None)
RECS = {r["id"]: (p, r) for p, m in CMETA.items() for r in m["instances"]}
ROT = next((r["id"] for p, m in CMETA.items() for r in m["instances"] if p == "descent_pad"), FIXED)


def all_errs(probe, rows, meta=CMETA):
    errs = f09_total(meta, probe) + f11_poses(probe, WANT) + f12(probe)
    for p, m in meta.items():
        errs += f09_part(p, [r["id"] for r in m["instances"]], probe)
        for r in m["instances"]:
            errs += c11(r["id"], r, rows.get(r["id"]), probe)
            errs += [x for pose in POSES for x in f11_inst(r["id"], m["moves"], pose, WANT, probe)]
    return errs


def fresh():
    return synth(CMETA, WANT, rotated=(ROT,))


@H.label("invariant", 4)
def test_ctrl_zero_untouched_assembly_passes():
    probe, rows = fresh()
    assert all_errs(probe, rows) == []
    assert MOVER and FIXED, "controls need one moving and one fixed instance in the records"


@H.label("invariant", 4)
@pytest.mark.parametrize("mm", [1.0, 0.5])
def test_ctrl_link_displaced_fires_C11(mm):
    probe, rows = fresh()
    probe["links"][FIXED]["placement"]["start"][0][3] += mm
    errs = c11(FIXED, RECS[FIXED][1], rows[FIXED], probe)
    assert errs and FIXED in errs[0] and "C-11" in errs[0], errs


@H.label("invariant", 4)
def test_ctrl_link_inside_tolerance_passes_C11():
    probe, rows = fresh()
    probe["links"][FIXED]["placement"]["start"][0][3] += 0.005
    probe["links"][FIXED]["bbox"]["start"][0] += 0.005
    assert c11(FIXED, RECS[FIXED][1], rows[FIXED], probe) == []


@H.label("invariant", 4)
def test_ctrl_link_rotated_fires_C11():
    probe, rows = fresh()
    probe["links"][ROT]["placement"]["start"] = rz(150.1)
    errs = c11(ROT, RECS[ROT][1], rows[ROT], probe)
    assert errs and "deg" in errs[0] and ROT in errs[0], errs


@H.label("invariant", 4)
def test_ctrl_bbox_displaced_fires_C11():
    probe, rows = fresh()
    probe["links"][FIXED]["bbox"]["start"][2] += 1.0
    assert any("world bbox" in e for e in c11(FIXED, RECS[FIXED][1], rows[FIXED], probe))


@H.label("invariant", 4)
def test_ctrl_ledger_edited_fires_C11():
    probe, rows = fresh()
    rows[FIXED]["json_bbox_min"] = [v + 1.0 for v in rows[FIXED]["json_bbox_min"]]
    assert any("ledger bbox minimum" in e for e in c11(FIXED, RECS[FIXED][1], rows[FIXED], probe))


@H.label("invariant", 4)
def test_ctrl_missing_link_fires_F09_and_C11():
    probe, rows = fresh()
    del probe["links"][FIXED]
    pid = RECS[FIXED][0]
    e9 = f09_part(pid, [r["id"] for r in CMETA[pid]["instances"]], probe)
    assert e9 and FIXED in e9[0], e9
    assert f09_total(CMETA, probe) and "short" in f09_total(CMETA, probe)[0]
    assert "ABSENT" in c11(FIXED, RECS[FIXED][1], rows[FIXED], probe)[0]


@H.label("invariant", 4)
def test_ctrl_extra_link_fires_F09():
    probe, _ = fresh()
    probe["links"]["stray"] = copy.deepcopy(probe["links"][FIXED])
    assert any("stray" in e for e in f09_total(CMETA, probe))


@H.label("invariant", 4)
def test_ctrl_link_transform_true_fires_F09():
    probe, _ = fresh()
    probe["links"][FIXED]["link_transform"] = True
    pid = RECS[FIXED][0]
    assert any("LinkTransform" in e for e in f09_part(pid, [FIXED], probe))


@H.label("invariant", 4)
def test_ctrl_wrong_link_target_fires_F09():
    probe, _ = fresh()
    probe["links"][FIXED]["linked_type"] = "Part::Feature"
    pid = RECS[FIXED][0]
    assert f09_part(pid, [FIXED], probe)


@H.label("invariant", 4)
def test_ctrl_mover_left_behind_fires_F11():
    probe, _ = fresh()
    m = probe["links"][MOVER]
    m["placement"]["top_stop"] = copy.deepcopy(m["placement"]["start"])
    m["bbox"]["top_stop"] = list(m["bbox"]["start"])
    pid = RECS[MOVER][0]
    errs = f11_inst(MOVER, True, "top_stop", WANT, probe)
    assert errs and MOVER in errs[0], errs
    assert f11_inst(MOVER, True, "park", WANT, probe) == []        # the other poses stay clean


@H.label("invariant", 4)
def test_ctrl_fixed_instance_moved_fires_F11():
    probe, _ = fresh()
    probe["links"][FIXED]["placement"]["load"][2][3] += 125.0
    probe["links"][FIXED]["bbox"]["load"][2] += 125.0
    errs = f11_inst(FIXED, False, "load", WANT, probe)
    assert errs and FIXED in errs[0], errs


@H.label("invariant", 4)
def test_ctrl_mover_skips_park_dz_fires_F11():
    probe, _ = fresh()
    m = probe["links"][MOVER]
    m["placement"]["park"][2][3] -= PARK_DZ
    m["bbox"]["park"][2] -= PARK_DZ
    assert f11_inst(MOVER, True, "park", WANT, probe), "park at 125 (park_dz omitted) must fire"


@H.label("invariant", 4)
def test_ctrl_pose_table_without_park_dz_fires_F11():
    probe, _ = fresh()
    probe["poses"]["park"]["dz_cell"] = 125.0
    probe["poses"]["park"]["dz_moving_selected"] = 125.0
    assert any("park" in e for e in f11_poses(probe, WANT))


@H.label("invariant", 4)
def test_ctrl_missing_pose_fires_F11():
    probe, _ = fresh()
    del probe["poses"]["capture_end"]
    assert any("capture_end absent" in e for e in f11_poses(probe, WANT))


@H.label("invariant", 4)
def test_ctrl_step_older_than_fcstd_fires_F12(tmp_path):
    fc, st = tmp_path / "a.FCStd", tmp_path / "a.step"
    fc.write_text("x")
    st.write_text("x")
    os.utime(fc, (2000, 2000))
    os.utime(st, (1000, 1000))
    probe, _ = fresh()
    errs = f12(probe, fcstd_mtime=fc.stat().st_mtime, step_mtime=st.stat().st_mtime)
    assert errs and "older" in errs[0]
    os.utime(st, (2000, 2000))                                       # equal mtime passes
    assert f12(probe, fcstd_mtime=fc.stat().st_mtime, step_mtime=st.stat().st_mtime) == []


@H.label("invariant", 4)
def test_ctrl_step_missing_and_wrong_volume_fire_F12():
    probe, _ = fresh()
    probe["step"]["exists"] = False
    assert "missing" in f12(probe)[0]
    probe, _ = fresh()
    probe["step"]["volume"] = 0.5e6
    assert any("volume" in e for e in f12(probe))


@H.label("invariant", 4)
def test_ctrl_stale_probe_fires_F08(tmp_path):
    p = tmp_path / "probe.json"
    p.write_text("{}")
    os.utime(p, (500, 500))
    probe, _ = fresh()
    assert f08(probe, p) and f08(probe, p)[0].startswith("F-08 stale")
    os.utime(p, (1500, 1500))
    assert f08(probe, p) == []


@H.label("invariant", 4)
def test_ctrl_missing_assembly_reads_red():
    assert "MISSING" in probe_ok({"sentinel": SENTINEL, "assembly": {"path": "x", "exists": False}})[0]
    assert "missing" in probe_ok(None)[0]


GOOD = "def main():\n    rep = preflight_check(led)\n    doc = App.newDocument('x')\n"
GOOD_HELPER = "def build_document():\n    return App.newDocument('x')\n\ndef main():\n    preflight_check(led)\n    build_document()\n"
BAD_NONE = "def main():\n    doc = App.newDocument('x')\n"
BAD_ORDER = "def main():\n    doc = App.newDocument('x')\n    preflight_check(led)\n"
BAD_HELPER = "def build_document():\n    return App.newDocument('x')\n\ndef main():\n    build_document()\n    preflight_check(led)\n"


@H.label("invariant", 4)
def test_ctrl_f14_zero_and_known_bad():
    assert f14(GOOD) == [] and f14(GOOD_HELPER) == []
    assert "never calls" in f14(BAD_NONE)[0]
    assert "after the first document creation" in f14(BAD_ORDER)[0]
    assert "after the first document creation" in f14(BAD_HELPER)[0]


# ------------------------------------------------------------------ controls: alternate collet sizes on the park row (8.75.18c, C-11 park_offset)
PARK = [100.0, -50.0, 0.0]


def parked():
    probe, rows = fresh()
    r = rows[FIXED]
    r["role"], r["park_offset"] = "alternate", list(PARK)
    r["source_placement"] = rz(0.0)
    r["link_placement_start"] = rz(0.0)
    for i in range(3):
        r["link_placement_start"][i][3] = PARK[i]
    probe["links"][FIXED]["placement"]["start"] = [row[:] for row in r["link_placement_start"]]
    for i in range(3):
        probe["links"][FIXED]["bbox"]["start"][i] += PARK[i]
    return probe, rows


@H.label("invariant", 4)
def test_ctrl_alternate_on_park_row_passes_C11():
    probe, rows = parked()
    assert c11(FIXED, RECS[FIXED][1], rows[FIXED], probe) == []


@H.label("invariant", 4)
def test_ctrl_alternate_bbox_left_at_the_seat_fires_C11():
    probe, rows = parked()
    for i in range(3):
        probe["links"][FIXED]["bbox"]["start"][i] -= PARK[i]
    errs = c11(FIXED, RECS[FIXED][1], rows[FIXED], probe)
    assert errs and FIXED in errs[0] and "world bbox" in errs[0], errs


@H.label("invariant", 4)
def test_ctrl_alternate_park_offset_not_the_placement_fires_C11():
    probe, rows = parked()
    rows[FIXED]["park_offset"] = [PARK[0] + 5.0, PARK[1], PARK[2]]
    errs = c11(FIXED, RECS[FIXED][1], rows[FIXED], probe)
    assert errs and "park_offset" in errs[0], errs


@H.label("invariant", 4)
def test_ctrl_plain_row_with_a_bbox_shift_still_fires_C11():
    probe, rows = fresh()
    for i in range(3):
        probe["links"][FIXED]["bbox"]["start"][i] += PARK[i]
    assert any("world bbox" in e for e in c11(FIXED, RECS[FIXED][1], rows[FIXED], probe))
