"""Step 12.2 3D sketch assembly: T3D-0 to T3D-5 and the five controls; Step 12.3 checks T12.3-1 to T12.3-5.

Contract: research/quinn/cr_scratch/step12.2_test_plan.md (interface table) and
research/quinn/cr_scratch/step12.3_test_plan.md (12.3 interface: DELETE, design_12.3.yaml, the 12.3 overlay layer).
Plain pytest, no FreeCAD import.
The tests read the build JSON under out/ and the exported STEP text. Every expected value is computed here from the
specs, the accepted records and check_stack.evaluate_spec; nothing expected is read from the build's own JSON.
A missing artifact fails with a message starting MISSING.
"""
import copy
import functools
import json
import math
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SK = ROOT / "docs" / "sketches"
if str(SK) not in sys.path:
    sys.path.insert(0, str(SK))
import check_stack as C  # noqa: E402
import sketch_loader as L  # noqa: E402

pytestmark = [pytest.mark.discriminator, pytest.mark.green_at_12]   # root conftest label rule; red until sub-step 4

OUT = HERE / "out"
POSES = ("load", "start", "capture_end", "park", "top_stop")
ORDER = ("s4", "s3", "s6", "s2", "s1")                       # build rule 1 source order
REV = {"s4": "r8", "s3": "r14", "s6": "r7", "s2": "r16", "s1": "r16"}
RECORDS = {s: SK / f"{s}_checks_{REV[s]}.json" for s in ORDER}
ANNOT = ("line", "arrow", "callout")
SEC = ("section", "section_true", "section_poly", "section_arc")
BASE_PARTS = {"receiver": "receiver.FCStd", "holder": "holder.FCStd", "wingnut": "nut.FCStd", "collet": "collet_"}
EXTRA_FORMS = ("assumed_envelope", "rotated_copy")
# Amendment A2 (orchestrator ruling, 2026-12-05): not modelled regardless of form.
EXCLUDE = {
    "drill_tube_stub": "S4 figure crop (cut line at z_A 330), not a part extent",
    **{f"foot_bolt_{k}": "fastener (Detail 12.2 rule 4)" for k in "abc"},
    **{f"standoffs_{k}": "fastener, M3 hex standoffs (Detail 12.2 rule 4)" for k in "abc"},
    # Amendment A3-2 (orchestrator ruling A3, 2026-12-05)
    "core_100": "S4 figure configuration (Q10 core on the carrier), not a jig-pose part",
    "carrier": "S4 figure configuration (Q10 core on the carrier), not a jig-pose part",
    "flange_bolts": "fastener (Detail 12.2 rule 4)",
    **{f"nut_screws_{k}": "fastener (Detail 12.2 rule 4)" for k in "abc"},
    "race": "balls (Detail 12.2 rule 4)",
}
# A3-4: a build_artefact tag by nesting (bbox on xy, xz or yz) holds only when the outer solid is a full-fill stand-in
# form (no bore the real part has); a base_part or section outer is geometry unless it declares a simplification.
STANDIN_FORMS = ("place_round", "place_radial", "plan_poly", "depth", "assumed_envelope")
# A3-5: C pairs whose open gap is a designed clearance declared G 0 in other views: verdict ok, tag view_disagreement.
VIEW_DISAGREE = {("back_cap", "drill_tube"): "(drill.barrel_socket_d - drill.tube_od) / 2"}
XY_EXEMPT_KINDS = ("gear", "screw")
AXIS_IDS = [f"{p}_{k}" for p in ("screw", "pinion", "iris_pinion", "pinion_axis") for k in "abc"]
SENTINEL = "SKETCH3D BUILD COMPLETE"
TOL, TOL_BASE, FUZZ, V_MIN, T_MIN, GROW, PITCH_TOL = 0.01, 0.05, 0.05, 1.0, 0.05, 10.0, 0.05
ECHO_R7 = {"tie_underside_z_A": 1987.40, "tie_underside_z_S": 2047.40, "frame_top_z_S": 2097.40,
           "moving_top_z_S": {"load": 2041.25, "park": 2041.25, "top_stop": 2046.25}}   # run 7 (12.2 A1 to A4)
SEAT_DROP_KEY = "base.plate_thickness"   # 12.3 R1, R-a option B: the whole stack drops by the run-7 plate thickness


@functools.lru_cache(maxsize=None)
def echo():
    """12.3 R1 (option B): each run-7 fixed height minus the run-7 base.plate_thickness (12 -> 1975.40, 2035.40,
    2085.40, 2029.25, 2034.25)."""
    d = params().get(SEAT_DROP_KEY)
    return {k: ({p: z - d for p, z in v.items()} if isinstance(v, dict) else v - d) for k, v in ECHO_R7.items()}


CONTROLS = ("move_part", "push_c", "drop_row", "shift_band", "keys_read")
CONTROL_POSE = "capture_end"

# ---- Step 12.3 (step12.3_test_plan.md)
# (a) deleted ids: no solid at any pose; a not_modelled row with this reason, under its own heading in not_modelled.md
DELETE = {i: "deleted, Design Notes 26" for i in ("base_plate", "gear_guard_1", "gear_guard_2", "gear_guard_3")}
HANGER_R1 = ("hanger_210_150", "hanger_210_270", "hanger_330_270", "hanger_330_30", "hanger_90_150", "hanger_90_30")
DELETE.update({i: "superseded, Detail 12.3 R1" for i in HANGER_R1})   # R1: triangle hanger retired, vertical link added
DELETED_HEAD = "## Deleted (Design Notes 26)"
OUT7 = HERE / "out_run7"                       # run 7 copied by the Engineer before the rebuild
RUN7_COMMIT = "aa7614d"                        # run 7 tracked in git; out_run7 must equal it
OVL13 = HERE / "proposed_overlay_12.3.yaml"    # (c) layer after T3D-0, wins over params.yaml and proposed_params
DESIGN = HERE / "design_12.3.yaml"             # (b) new and replaced rows, spec-row schema, plus receiver_seat ruling
PLACEHOLDERS = HERE / "placeholders.md"
SE_MD = ROOT / "research" / "quinn" / "cr_scratch" / "step12.3_systems_engineer.md"
HD_MD = ROOT / "research" / "quinn" / "cr_scratch" / "step12.3_hanger_design.md"
DESIGN_REV = "12.3"                            # revision label of a solid built from a design row
ROLES = ("rail", "stab_carriage", "bracket", "link", "receiver_seat", "other")   # R1
RETIRED_ROLES = ("strut", "y_end", "node_bolt", "mid_ring")                     # R1: triangle hanger and PLA Y ends
STATUSES = ("MEASURED", "DERIVED", "DECLARED", "ASSUMED")
RAILS = {"rail_a": "carriage_a", "rail_b": "carriage_b", "rail_c": "carriage_c"}   # rail -> its lift ring carriage
RAIL_KIT = 1200.0                    # Detail 12.3 R1: iMetrx HGR15 kit rail length, DECLARED; a cut rail is shorter
RAIL_SECTION = (15.0, 15.0)          # Detail 12.3 R1 listing: rail 15 x 15 (guide.rail_width, guide.rail_height)
K_PATHS = {"ring-to-frame": "guide.stiffness_ring_frame", "stabilizer-to-frame": "guide.stiffness_stabilizer_frame"}
OVL_REQUIRED = ("guide.rail_length", *K_PATHS.values(), "link.form", "stabilizer.stiffness_min")
REL = 0.01
SEAT_OPTIONS = ("A", "B", "C")
SEAT_RULED = "B"                     # R-a ruled at the 12.3 gate (human, 2026-12-06)
B_KEY_PREFIX = ("base.", "icd.", "jig.", "frame_upper.")
FOOT_PLATES = ("foot_plate_a", "foot_plate_b", "foot_plate_c")
ACCEPT_RE = re.compile(r"^ACCEPTED \(human, (\d{4}-\d{2}-\d{2})\): ring-to-frame ([0-9.]+) N/um, stabilizer-to-frame "
                       r"([0-9.]+) N/um, drift ([0-9.]+) um at the roller plane; requirement ([0-9.]+) N/um", re.M)
TRAVEL_RE = re.compile(r"^TRAVEL ([0-9.]+) mm, limited by `([\w.-]+)`", re.M)


# ---------------------------------------------------------------- artifact access

def need(path):
    if not Path(path).is_file():
        pytest.fail(f"MISSING {Path(path).relative_to(ROOT).as_posix()}", pytrace=False)
    return Path(path)


@functools.lru_cache(maxsize=None)
def _json(path, mtime):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def jload(path):
    p = need(path)
    return _json(str(p), p.stat().st_mtime_ns)


def ctrl_dir(name):
    d = OUT / "controls" / name
    if not d.is_dir():
        pytest.fail(f"MISSING out/controls/{name}/", pytrace=False)
    return d


def solids(d, pose):
    return {s["id"]: s for s in jload(d / f"solids_{pose}.json")["solids"]}


# ---------------------------------------------------------------- expected values (specs, records, evaluate_spec)

@functools.lru_cache(maxsize=None)
def params():
    return L.Params()


@functools.lru_cache(maxsize=None)
def overlay13():
    """12.3 overlay leaves {dotted key: leaf}; {} until the file exists."""
    return L.flatten(L.load_yaml(OVL13)) if OVL13.is_file() else {}


def layered(ovl):
    """12.3 (c): params.yaml + proposed_params (12.2 Params) with the 12.3 overlay leaves applied last; they win."""
    P = L.Params()
    P.leaves = {**P.leaves, **ovl}
    return P


@functools.lru_cache(maxsize=None)
def params13():
    """Params for every expected value except T3D-0 (T3D-0 keeps params(): records gate against params + proposed)."""
    return layered(overlay13()) if overlay13() else params()


@functools.lru_cache(maxsize=None)
def design():
    return L.load_yaml(DESIGN) if DESIGN.is_file() else {}


def design_rows():
    return list(design().get("rows") or [])


@functools.lru_cache(maxsize=None)
def raw_specs():
    return {s: L.load_spec(SK / f"{s}_spec.yaml") for s in ORDER}


def _apply_design(s, feats):
    """12.3 (b): a design row replaces the geometry of its id in its host sketch (spec neighbours kept, design neighbours
    added and flagged _design); the id's rows in other sketches are _superseded (neighbours kept, geometry not used).
    A design row whose id is in no host-sketch row is appended to the host sketch."""
    dr = {d["id"]: d for d in design_rows()}
    out, have = [], set()
    for row in feats:
        d = dr.get(row["id"])
        if d is None:
            out.append(row)
            continue
        if d.get("sketch") == s:
            new = copy.deepcopy({k: v for k, v in d.items() if k != "neighbours"})
            new["neighbours"] = list(row.get("neighbours") or []) + [{**nb, "_design": True} for nb in d.get("neighbours") or []]
            new["_design"] = True
            out.append(new)
            have.add(row["id"])
        else:
            out.append({**row, "_superseded": True})
    for d in design_rows():
        if d.get("sketch") == s and d["id"] not in have:
            new = copy.deepcopy(d)
            new["neighbours"] = [{**nb, "_design": True} for nb in d.get("neighbours") or []]
            new["_design"] = True
            out.append(new)
    return out


def _remap(obj, table):
    """A3-3: a neighbour entry flagged stop_overtravel applies at top_stop only; other neighbour entries listing park
    are not carried to top_stop (the caller passes their table)."""
    if obj.get("stop_overtravel"):
        table = {**table, "park": ["top_stop"]}
    if obj.get("poses"):
        new = sorted({q for p in obj["poses"] for q in table.get(p, [p])})
        obj["poses"] = new or ["__absent__"]


@functools.lru_cache(maxsize=None)
def jig_specs():
    """The five specs with the five jig poses. top_stop = park tip + jackscrew.top_stop_overtravel (rule 6), and a row or
    neighbour listing park also lists top_stop. S4 (poses carrier, liner) takes the S1 tips and vars as numbers; its
    carrier rows apply at every jig pose, its liner rows at none. Rows listing park also list top_stop; neighbour
    entries do not (A3-3)."""
    out = {}
    s1_stack = C.evaluate_spec(params13(), raw_specs()["s1"])
    for s, spec in raw_specs().items():
        sp = copy.deepcopy(spec)
        sp["features"] = _apply_design(s, sp["features"])
        if s == "s4":
            base = []
            for p in raw_specs()["s1"]["poses"]:
                ps = s1_stack["poses"][p["id"]]
                base.append({"id": p["id"], "tip_z": ps["tip_z_A"],
                             "vars": {k: ps["vars_z_A"][k] for k in (p.get("vars") or {})}})
            table = {"carrier": list(POSES), "liner": []}
        else:
            base, table = [p for p in sp["poses"] if p["id"] in POSES], {"park": ["park", "top_stop"]}
        park = next(p for p in base if p["id"] == "park")
        ts = copy.deepcopy(park)
        ts["id"] = "top_stop"
        ts["tip_z"] = f"({park['tip_z']}) + jackscrew.top_stop_overtravel"
        sp["poses"] = base + [ts]
        nb_table = {**table, "park": ["park"]} if "park" in table else table
        for row in sp["features"]:
            _remap(row, table)
            for nb in row.get("neighbours") or []:
                _remap(nb, nb_table)
        out[s] = sp
    return out


@functools.lru_cache(maxsize=None)
def stacks():
    return {s: C.evaluate_spec(params13(), sp) for s, sp in jig_specs().items()}


def usable_form(row):
    if row.get("kind") in ANNOT or not row.get("z_rule") or row.get("_superseded"):
        return None
    if any(row.get(k) is not None for k in SEC):
        return "section"
    if row.get("plan_poly"):
        return "plan_poly"
    if row.get("_design") and row.get("ends"):   # 12.3 (b): design strut between its ends, no plan form
        return "ends"
    if row.get("place"):
        return "place_" + row["place"].get("footprint", "round")
    if row.get("depth") is not None and row.get("axis") in ("Z", None):
        return "depth"
    return None


@functools.lru_cache(maxsize=None)
def rows_by_id():
    out = {}
    for s in ORDER:
        for row in jig_specs()[s]["features"]:
            out.setdefault(row["id"], []).append((s, row))
    return out


@functools.lru_cache(maxsize=None)
def source():
    """id -> (sketch, form, row) of the first usable row in ORDER that applies at a jig pose; None -> not modelled."""
    out = {}
    for i, rows in rows_by_id().items():
        out[i] = None
        if i in EXCLUDE or i in DELETE:
            continue
        for s, row in rows:
            f = usable_form(row)
            if f and any(C.applies(row, p) for p in POSES):
                out[i] = (s, f, row)
                break
    return out


@functools.lru_cache(maxsize=None)
def source_at(i, pose):
    """A3-1: (sketch, form, row) of the first usable row in ORDER that applies at the pose; None -> no solid there.
    The id is present at every pose where any usable row applies (core_750: S1 load, start; S3 capture_end)."""
    if source().get(i) is None:
        return None
    return next(((s, usable_form(r), r) for s, r in rows_by_id()[i] if usable_form(r) and C.applies(r, pose)), None)


@functools.lru_cache(maxsize=None)
def all_ids():
    """Spec ids plus the ids that only design_12.3.yaml defines."""
    return sorted({r["id"] for sp in raw_specs().values() for r in sp["features"]} | set(design_new_ids()))


@functools.lru_cache(maxsize=None)
def design_new_ids():
    spec = {r["id"] for sp in raw_specs().values() for r in sp["features"]}
    return tuple(sorted(d["id"] for d in design_rows() if d["id"] not in spec))


def expected_form(i, pose):
    return "base_part" if i in BASE_PARTS else source_at(i, pose)[1]


def exp_rec(i, pose, sketch=None):
    s = sketch or source_at(i, pose)[0]
    return stacks()[s]["poses"][pose]["features"].get(i)


def exp_box(rec, form):
    """Expected (x, y, z) intervals of a solid from its row's evaluate_spec record."""
    z = [rec["z_min"], rec["z_max"]]
    if form == "ends":   # A4 / 12.3 (b): x and y exempt
        return None, None, z
    if form == "plan_poly":
        return rec["plan_x"], rec["plan_y"], z
    if "place" in rec:
        return rec["place"]["x"], rec["place"]["y"], z
    r = max(abs(v) for v in rec["depth"])
    return [-r, r], [-r, r], z


def box_of(sol):
    b = sol["bbox"]
    return [b[0], b[3]], [b[1], b[4]], [b[2], b[5]]


def worst(a, b):
    return max(abs(a[k] - b[k]) for k in (0, 1))


# ---------------------------------------------------------------- T3D-0 input gate

def t3d0_failures(d, sketch=None):
    gate = jload(d / "input_gate.json")
    got = {(r["sketch"], r["key"]): r for r in gate["rows"]}
    bad = []
    for s in ([sketch] if sketch else ORDER):
        for k, v in json.loads(RECORDS[s].read_text(encoding="utf-8"))["keys_read"].items():
            r = got.get((s, k))
            if r is None:
                bad.append(f"{s} {k}: no gate row")
                continue
            here = params().get(k)
            if here != v["value"]:
                bad.append(f"{s} {k}: params evaluate {here!r}, record {v['value']!r}")
            if r["recorded"] != v["value"] or r["evaluated"] != here or r["ok"] is not (r["evaluated"] == r["recorded"]):
                bad.append(f"{s} {k}: gate row {r} vs record {v['value']!r}, evaluated here {here!r}")
            elif not r["ok"]:
                bad.append(f"{s} {k}: gate ok false")
    if sketch is None and gate.get("ok") is not (not bad):
        bad.append(f"gate ok flag {gate.get('ok')} with {len(bad)} differences")
    return bad


@pytest.mark.parametrize("sketch", ORDER)
def test_t3d0_input_gate(sketch):
    bad = t3d0_failures(OUT, sketch)
    assert not bad, f"T3D-0 {sketch}: {len(bad)} differences: {bad[:10]}"


def test_t3d0_manifest():
    m = jload(OUT / "manifest.json")
    assert m["sentinel"] == SENTINEL, m.get("sentinel")
    assert re.fullmatch(r"[0-9a-f]{40}", m["head_sha"]), m["head_sha"]
    assert str(m["freecad_version"]).startswith("1.1"), m["freecad_version"]
    assert m["unique_id_count"] == len(all_ids()) == 218 + len(design_new_ids()), (m["unique_id_count"], len(all_ids()))
    assert list(m["poses"]) == list(POSES)
    want = {"params.yaml", "docs/sketches/proposed_params.yaml"} | {f"docs/sketches/{s}_spec.yaml" for s in ORDER} | \
           {RECORDS[s].relative_to(ROOT).as_posix() for s in ORDER}
    assert want <= set(m["inputs"]), sorted(want - set(m["inputs"]))
    assert all(re.fullmatch(r"[0-9a-f]{64}", h) for h in m["inputs"].values())
    assert set(m["base_parts"]) == set(BASE_PARTS), m["base_parts"]
    for i, bp in m["base_parts"].items():
        assert Path(bp["file"]).name.startswith(BASE_PARTS[i]) and (ROOT / bp["file"]).is_file(), bp
        assert len(bp["transform"]) == 4 and all(len(r) == 4 for r in bp["transform"]), bp


# ---------------------------------------------------------------- T3D-1 coverage

def t3d1_id(d, i, nm=None, present=None):
    nm = nm if nm is not None else {r["id"]: r for r in jload(d / "not_modelled.json")["rows"]}
    present = present if present is not None else {p: solids(d, p) for p in POSES}
    at = [p for p in POSES if i in present[p]]
    if source()[i] is None:
        if i in DELETE and at:
            return [f"{i}: {DELETE[i]} but a solid at {at}"]
        if at:
            return [f"{i}: not modelled by rule 3 but a solid at {at}"]
        if not str(nm.get(i, {}).get("reason", "")).strip():
            return [f"{i}: no not_modelled row with a reason"]
        if i in DELETE and nm[i]["reason"] != DELETE[i]:
            return [f"{i}: not_modelled reason {nm[i]['reason']!r}, want {DELETE[i]!r}"]
        if raw_kind(i) in ANNOT and not nm[i]["reason"].startswith("annotation"):
            return [f"{i}: annotation row reason {nm[i]['reason']!r}"]
        return []
    want = [p for p in POSES if source_at(i, p)]
    bad = [f"{i}: also a not_modelled row"] if i in nm else []
    if at != want:
        bad.append(f"{i}: solid at {at}, rule 6 poses {want}")
    return bad


def raw_kind(i):
    return rows_by_id()[i][0][1].get("kind")


def t3d1_failures(d):
    nm = {r["id"]: r for r in jload(d / "not_modelled.json")["rows"]}
    present = {p: solids(d, p) for p in POSES}
    bad = [b for i in all_ids() for b in t3d1_id(d, i, nm, present)]
    modelled = {i for p in POSES for i in present[p] if i in set(all_ids())}
    if len(modelled) + len(nm) != len(all_ids()):
        bad.append(f"count: {len(modelled)} solids + {len(nm)} rows != {len(all_ids())}")
    return bad


# T3D-1 per-id coverage runs inside test_t3d1_totals (t3d1_failures covers every id).


def test_t3d1_totals():
    bad = t3d1_failures(OUT)
    assert not bad, f"{len(bad)}: {bad[:10]}"
    md = need(OUT.parent / "not_modelled.md").read_text(encoding="utf-8")
    nm = jload(OUT / "not_modelled.json")["rows"]
    assert not [r["id"] for r in nm if r["id"] not in md], "not_modelled.md misses ids of not_modelled.json"
    ids = set(all_ids())
    for p in POSES:
        for s in solids(OUT, p).values():
            if s["id"] in ids:
                continue
            assert s["form"] in EXTRA_FORMS, f"{p} {s['id']}: id not in the specs and form {s['form']}"
            assert s["form"] != "assumed_envelope" or s.get("status") == "ASSUMED", s["id"]
            assert s["form"] != "rotated_copy" or (s.get("copy_of") in ids and s.get("screw") in ("a", "b")), s["id"]
            assert s["form"] != "rotated_copy" or source()[s["copy_of"]] is not None,                 f"{p} {s['id']}: rotated copy of {s['copy_of']}, which is not modelled (A3-2)"


# ---------------------------------------------------------------- T3D-2 fidelity

def t3d2_id(d, pose, i):
    sol = solids(d, pose).get(i)
    src = source_at(i, pose)
    if src is None:
        why = DELETE[i] if i in DELETE else "rule 6 says absent"
        return [f"{i}: solid at {pose}, {why}"] if sol else []
    if sol is None:
        return [f"{i}: no solid at {pose}"]
    s, f, row = src
    bad = []
    form = expected_form(i, pose)
    lab = ("step7", None) if form == "base_part" else (s, DESIGN_REV if row.get("_design") else REV[s])
    if sol["form"] != form or (sol["source_sketch"], sol["revision"]) != lab:
        bad.append(f"{i} {pose}: form/source {sol['form']} {sol['source_sketch']} {sol['revision']}, want {form} {lab}")
    if not sol["is_valid"] or not sol["volume"] > 0:
        bad.append(f"{i} {pose}: is_valid {sol['is_valid']} volume {sol['volume']}")
    if bool(sol["moves"]) != bool(row.get("moves")):
        bad.append(f"{i} {pose}: moves {sol['moves']}, row {row.get('moves')}")
    gx, gy, gz = box_of(sol)
    if form == "base_part":   # Step 7 model against its S1 row: > 0.05 is a cross-sketch finding row, not a failure
        rec = exp_rec(i, pose, "s1")
        ex, ey, ez = exp_box(rec, usable_form(_row(i, "s1")))
        off = max(worst(gx, ex), worst(gy, ey), worst(gz, ez))
        if off > TOL_BASE and not [r for r in jload(d / "cross_sketch.json")["rows"]
                                   if r["id"] == i and r["pose"] == pose and r["field"].startswith("step7")]:
            bad.append(f"{i} {pose}: Step 7 model off its S1 row by {off:.3f} and no step7 cross_sketch row")
        return bad
    ex, ey, ez = exp_box(exp_rec(i, pose), f)
    if row.get("_design") and row.get("xy_box"):   # 12.3 (b): x/y box of a design row, params and stack names
        nms = stacks()[s]["poses"][pose]["vars_z_A"]
        ex, ey = ([C.eval_expr(e, params13(), nms) for e in ax] for ax in row["xy_box"])
    if worst(gz, ez) > TOL:
        bad.append(f"{i} {pose}: z {gz} vs {ez}")
    exempt = sol.get("xy_exempt") and sol.get("simplification") and (row.get("kind") in XY_EXEMPT_KINDS or i.startswith("liftmotor_"))
    if sol.get("xy_exempt") and not exempt:
        bad.append(f"{i} {pose}: xy_exempt without a rule 4 simplification")
    if row.get("ends"):   # Amendment A4: inclined strut (B1) is a cylinder between `ends`; its x/y box is not the plan strip box. z is still checked.
        exempt = True
    if not exempt and max(worst(gx, ex), worst(gy, ey)) > TOL:
        bad.append(f"{i} {pose}: x {gx} y {gy} vs x {ex} y {ey}")
    if row.get("moves") and pose != "load" and i in solids(d, "load") and C.applies(row, "load"):
        st = stacks()[s]["poses"]
        dtip = st[pose]["tip_z_S"] - st["load"]["tip_z_S"]
        dz = gz[0] - box_of(solids(d, "load")[i])[2][0]
        if abs(dz - dtip) > TOL:
            bad.append(f"{i} {pose}: moving row shifted {dz:.3f} from load, tip moved {dtip:.3f}")
    return bad


def _row(i, sketch):
    return next(r for s, r in rows_by_id()[i] if s == sketch)


def t3d2_failures(d, pose):
    return [b for i in all_ids() for b in t3d2_id(d, pose, i)]


@pytest.mark.parametrize("pose", POSES)
def test_t3d2_fidelity(pose):
    """All ids at one pose; the message lists every failing id (test count capped at 500, human 2026-12-05)."""
    bad = t3d2_failures(OUT, pose)
    assert not bad, f"{len(bad)} failures: " + "; ".join(bad[:40])


FIELDS = (("z_min", lambda r: r.get("z_min")), ("z_max", lambda r: r.get("z_max")),
          ("place_x", lambda r: r.get("place", {}).get("x")), ("place_y", lambda r: r.get("place", {}).get("y")),
          ("plan_x", lambda r: r.get("plan_x")), ("plan_y", lambda r: r.get("plan_y")))


def _delta(a, b):
    if isinstance(a, list):
        return max((b[k] - a[k] for k in (0, 1)), key=abs)
    return b - a


@functools.lru_cache(maxsize=None)
def expected_cross():
    """(id, comparison sketch, pose, field) -> (delta (comparison - source), source sketch at the pose, A3-1)."""
    out = {}
    for i in all_ids():
        for p in POSES:
            src = source_at(i, p)
            if src is None:
                continue
            for s, row in rows_by_id()[i]:
                if s == src[0] or row.get("kind") in ANNOT or row.get("_superseded"):
                    continue
                a, b = exp_rec(i, p), exp_rec(i, p, s)
                if a is None or b is None:
                    continue
                for name, get in FIELDS:
                    va, vb = get(a), get(b)
                    if va is not None and vb is not None and abs(_delta(va, vb)) > TOL:
                        out[(i, s, p, name)] = (_delta(va, vb), src[0])
    return out


def test_t3d2_cross_sketch():
    rows = [r for r in jload(OUT / "cross_sketch.json")["rows"] if not r["field"].startswith("step7")]
    got = {(r["id"], r["specs"][1], r["pose"], r["field"]): r for r in rows}
    want = expected_cross()
    assert not sorted(set(want) - set(got))[:10], f"{len(set(want) - set(got))} cross-sketch differences not reported"
    assert not sorted(set(got) - set(want))[:10], f"{len(set(got) - set(want))} cross-sketch rows with no difference"
    off = [k for k in want if abs(got[k]["delta"] - want[k][0]) > TOL or got[k]["specs"][0] != want[k][1]]
    assert not off, f"cross-sketch delta or source wrong: {off[:10]}"


# ---------------------------------------------------------------- T3D-3 clash matrix

@functools.lru_cache(maxsize=None)
def views(pose):
    """sorted pair -> list of (view, class, g_min, source) from every spec neighbour entry at the pose.
    A3-3: at top_stop, entries flagged stop_overtravel govern their pair and its _a/_b counterparts (S6-6 by symmetry)."""
    idx, gov = {}, {}
    dpairs = {tuple(sorted((d["id"], nb["id"]))) for d in design_rows() for nb in d.get("neighbours") or []}
    for s in ORDER:
        for row in jig_specs()[s]["features"]:
            if not C.applies(row, pose) or row["id"] in DELETE:
                continue
            for nb in row.get("neighbours") or []:
                if not C.applies(nb, pose) or nb.get("id") == row["id"] or nb.get("id") in DELETE:
                    continue
                pair = tuple(sorted((row["id"], nb["id"])))
                if pair in dpairs and not nb.get("_design"):   # 12.3 (b): a design entry governs its pair
                    continue
                g = nb.get("g_min")
                g = float(g) if isinstance(g, (int, float)) else (C.eval_expr(g, params13(), {}) if g is not None else None)
                e = idx.setdefault(pair, [])
                e.append((s, nb["class"], g, str(nb.get("source", "")).lower()))
                if nb.get("stop_overtravel"):
                    gov.setdefault(pair, []).append(e[-1])
                for ax, cl in (nb.get("class_by_axes") or {}).items():
                    e.append((f"{s}:{ax}", cl, g, ""))
    ids = set(all_ids())
    for pair, ents in gov.items():
        idx[pair] = list(ents)
        for L_ in "ab":
            alt = tuple(sorted(x[:-1] + L_ if x.endswith("_c") else x for x in pair))
            if alt != pair and set(alt) <= ids:
                idx[alt] = list(ents)
    return idx


def class3d(entries):
    cls = {e[1] for e in entries}
    if "C" in cls:
        return "C", None
    if any(e[1] == "N" and "mesh" in e[3] for e in entries):
        return "M", None
    if "N" in cls:
        return "N", None
    if "G" in cls:
        return "G", max(e[2] for e in entries if e[1] == "G" and e[2] is not None)
    return "F", None


def class_key(a, b):
    """Spec pair for two solids: a rotated copy is keyed by its screw c row; its partner's _a/_b suffix maps to _c."""
    def k(x, y):
        if x.get("copy_of"):
            return x["copy_of"]
        L_ = y.get("screw") if y.get("copy_of") else None
        return x["id"][:-1] + "c" if L_ and x["id"].endswith("_" + L_) else x["id"]
    return tuple(sorted((k(a, b), k(b, a))))


def expected_class(pose, a, b):
    e = views(pose).get(class_key(a, b), [])
    return class3d(e) + (sorted({(v, c) for v, c, _, _ in e}),)


@functools.lru_cache(maxsize=None)
def pitch_want():
    c = raw_specs()["s2"]["s2_checks"]["S2-3"]
    return set(c["pinions"]), C.eval_expr(c["pitch_r"], params13(), {})


def verdict(cls, g, r):
    if r.get("boolean_error"):
        return "finding"
    over = r["volume"] > V_MIN and r["penetration_t"] > T_MIN
    if cls == "N":
        return "n_table"
    if cls == "M":
        pins, want = pitch_want()
        if set(r["pair"]) & pins:
            return "finding" if abs(r["pitch_r_3d"] - want) > PITCH_TOL else "ok"
        return "ok"
    if cls == "C":
        return "finding" if over or r["dist"] > FUZZ else "ok"
    if cls == "G":
        return "finding" if over or r["dist"] < g - FUZZ else "ok"
    return "finding" if over else "ok"


def _nests(o, i, tol=0.05):
    return any(all(o[k] - tol <= i[k] and i[k + 3] <= o[k + 3] + tol for k in ax) for ax in ((0, 1), (0, 2), (1, 2)))


def _resolve(s, by_id):
    """A rotated copy carries the form and simplification of its c row."""
    if s["form"] == "rotated_copy" and s.get("copy_of") in by_id:
        c = by_id[s["copy_of"]]
        return {**s, "form": c["form"], "simplification": s.get("simplification") or c.get("simplification")}
    return s


def artefact_ok(a, b, r, by_id):
    """A3-4: build_artefact needs a boolean error, a declared stand-in in the pair (simplification or ASSUMED
    envelope), or nesting whose outer solid is a full-fill form. A base_part or section outer without a declared
    simplification is geometry."""
    a, b = _resolve(a, by_id), _resolve(b, by_id)
    if r.get("boolean_error") or any(s.get("simplification") or s["form"] == "assumed_envelope" for s in (a, b)):
        return True
    return any(_nests(o["bbox"], x["bbox"]) and o["form"] in STANDIN_FORMS for o, x in ((a, b), (b, a)))


@functools.lru_cache(maxsize=None)
def vd_want():
    return {k: C.eval_expr(v, params13(), {}) for k, v in VIEW_DISAGREE.items()}


def _gap(b1, b2):
    return max(max(b1[k] - b2[k + 3], b2[k] - b1[k + 3]) for k in range(3))


def t3d3_failures(d, pose):
    by_id = solids(d, pose)
    sols = list(by_id.values())
    cl = jload(d / f"clash_{pose}.json")
    rows = {tuple(sorted(r["pair"])): r for r in cl["rows"]}
    bad, n = [f"{pose} {i}: {DELETE[i]}, solid present" for i in by_id if i in DELETE], 0
    for x in range(len(sols)):
        for y in range(x + 1, len(sols)):
            a, b = sols[x], sols[y]
            n += 1
            if a["id"] in DELETE or b["id"] in DELETE:
                continue
            cls, g, vw = expected_class(pose, a, b)
            pair = tuple(sorted((a["id"], b["id"])))
            r = rows.get(pair)
            if r is None:
                if _gap(a["bbox"], b["bbox"]) <= max(GROW, g or 0):
                    bad.append(f"{pose} {pair}: inside the grown-box prefilter, no clash row")
                continue
            if r["class"] != cls or sorted(map(tuple, r["views"])) != vw:
                bad.append(f"{pose} {pair}: class {r['class']} views {r['views']}, want {cls} {vw}")
                continue
            if not r.get("boolean_error") and r["area"] > 0 and abs(r["penetration_t"] - 2 * r["volume"] / r["area"]) > 1e-6:
                bad.append(f"{pose} {pair}: t != 2V/A")
            v, tag = verdict(cls, g, r), None
            vd = vd_want().get(pair)
            if vd is not None and cls == "C" and not r.get("boolean_error") and \
                    not (r["volume"] > V_MIN and r["penetration_t"] > T_MIN) and abs(r["dist"] - vd) <= FUZZ:
                v, tag = "ok", "view_disagreement"          # A3-5
            if r["verdict"] != v:
                bad.append(f"{pose} {pair}: verdict {r['verdict']}, want {v}" + (f" ({tag})" if tag else ""))
            if tag and r.get("tag") != tag:
                bad.append(f"{pose} {pair}: tag {r.get('tag')}, want {tag} (A3-5)")
            if not tag and r.get("tag") == "view_disagreement":
                bad.append(f"{pose} {pair}: view_disagreement tag on a pair outside the A3-5 ruling")
            if v == "finding" and r.get("tag") not in ("geometry", "build_artefact"):
                bad.append(f"{pose} {pair}: finding tag {r.get('tag')}")
            if r.get("tag") == "build_artefact" and not artefact_ok(a, b, r, by_id):
                bad.append(f"{pose} {pair}: build_artefact but no stand-in outer solid (A3-4), want geometry")
    if cl["separated_count"] != n - len(rows):
        bad.append(f"{pose}: separated_count {cl['separated_count']}, want {n - len(rows)}")
    return bad


@pytest.mark.parametrize("pose", POSES)
def test_t3d3_clash_matrix(pose):
    bad = t3d3_failures(OUT, pose)
    assert not bad, f"T3D-3 {pose}: {len(bad)}: {bad[:10]}"


def test_t3d3_report():
    txt = need(OUT.parent / "clash_report.md").read_text(encoding="utf-8")
    missing = [f"{p} {r['pair']}" for p in POSES for r in jload(OUT / f"clash_{p}.json")["rows"]
               if r["verdict"] in ("finding", "n_table") and not all(i in txt for i in r["pair"])]
    assert not missing, f"clash_report.md lacks {len(missing)} finding/N rows: {missing[:10]}"
    head = "## Pairs whose views disagree"
    assert head in txt, f"clash_report.md has no '{head}' section"
    table = txt.split(head, 1)[1].split("\n## ", 1)[0]
    vd = sorted({f"{r['pair'][0]} / {r['pair'][1]}" for p in POSES for r in jload(OUT / f"clash_{p}.json")["rows"]
                 if r.get("tag") == "view_disagreement"})
    assert {" / ".join(k) for k in VIEW_DISAGREE} <= set(vd), f"no view_disagreement row for {sorted(VIEW_DISAGREE)} (A3-5)"
    assert all(x in table for x in vd), f"view_disagreement pairs not in the per-view table: {vd}"


# ---------------------------------------------------------------- T3D-4 echo values

@pytest.mark.parametrize("pose", POSES)
def test_t3d4_echo(pose):
    sols = solids(OUT, pose)
    real = [s for s in sols.values() if s["form"] != "assumed_envelope"]
    P, bad, ECHO = params13(), [], echo()
    if abs(P.get("frame_upper.top_tie_z") - ECHO["tie_underside_z_A"]) > TOL or             abs(C.to_shop_floor(ECHO["tie_underside_z_A"], P) - ECHO["tie_underside_z_S"]) > TOL:
        bad.append(f"params frame_upper.top_tie_z {P.get('frame_upper.top_tie_z')} / datum offset no longer echo "
                   f"{ECHO['tie_underside_z_A']:.2f} z_A = {ECHO['tie_underside_z_S']:.2f} z_S (R1 option B)")
    tie = sols.get("top_tie_plate")
    if tie is None or abs(tie["bbox"][2] - ECHO["tie_underside_z_S"]) > TOL:
        bad.append(f"tie underside {tie and tie['bbox'][2]} vs {ECHO['tie_underside_z_S']}")
    top = max(s["bbox"][5] for s in real)
    if abs(top - ECHO["frame_top_z_S"]) > TOL:
        bad.append(f"highest point {top} vs {ECHO['frame_top_z_S']}")
    if pose in ECHO["moving_top_z_S"]:
        mt = max(s["bbox"][5] for s in real if s["moves"])
        if abs(mt - ECHO["moving_top_z_S"][pose]) > TOL:
            bad.append(f"highest moving point {mt} vs {ECHO['moving_top_z_S'][pose]}")
    for i, s in sols.items():
        src = source_at(i, pose) if i in source() else None
        if src is None or i in BASE_PARTS:
            continue
        rec = exp_rec(i, pose)
        on_axis = (src[1] in ("section", "depth") and "place" not in rec) or \
                  (src[1] == "place_round" and abs(rec["place"]["r_c"]) < 1e-9)
        if on_axis:
            cx, cy = (s["bbox"][0] + s["bbox"][3]) / 2, (s["bbox"][1] + s["bbox"][4]) / 2
            if max(abs(cx), abs(cy)) > TOL:
                bad.append(f"{i}: centre ({cx:.3f}, {cy:.3f}) off the drill axis")
    s2 = stacks()["s2"]["poses"][pose]["features"]
    for i in AXIS_IDS:
        if i in sols and "place" in s2.get(i, {}):
            th = sols[i].get("axis_theta")
            dth = None if th is None else (th - s2[i]["place"]["theta"] + 180) % 360 - 180
            if dth is None or abs(dth) > TOL:
                bad.append(f"{i}: axis_theta {th} vs S2 {s2[i]['place']['theta']}")
    assert not bad, f"T3D-4 {pose}: {bad}"


# ---------------------------------------------------------------- T3D-5 export

@pytest.mark.parametrize("pose", POSES)
def test_t3d5_export(pose):
    step = need(OUT / f"jig3d_{pose}.step")
    need(OUT / f"jig3d_{pose}.FCStd")
    rim = jload(OUT / f"reimport_{pose}.json")
    sols = solids(OUT, pose)
    vol = sum(s["volume"] for s in sols.values())
    assert rim["solid_count"] == len(sols), (rim["solid_count"], len(sols))
    assert abs(rim["total_volume"] - vol) <= 1e-6 * vol, (rim["total_volume"], vol)
    assert rim["all_valid"] is True
    assert (OUT / f"reimport_{pose}.json").stat().st_mtime_ns >= step.stat().st_mtime_ns, "re-import older than STEP"
    txt = step.read_text(encoding="utf-8", errors="replace")
    n = len(re.findall(r"=\s*(?:MANIFOLD_SOLID_BREP|BREP_WITH_VOIDS)\s*\(", txt))
    assert n == len(sols), f"STEP text holds {n} solids, build {len(sols)}"


# ---------------------------------------------------------------- controls (each must make its T3D check fire)

def control(name):
    d = ctrl_dir(name)
    c = jload(d / "control.json")
    assert c["control"] == name, c
    return d, c["target"]


def test_control_keys_read():
    d, t = control("keys_read")
    bad = t3d0_failures(d)
    assert any(t["key"] in b for b in bad), f"T3D-0 did not fire on {t['key']}: {bad[:5]}"
    assert not list(d.glob("solids_*.json")), "build went on past a failed input gate"


def test_control_drop_row():
    d, t = control("drop_row")
    assert any(b.startswith(t["id"] + ":") or f"{t['id']}:" in b for b in t3d1_failures(d)), f"T3D-1 did not fire on {t['id']}"


def test_control_shift_band():
    d, t = control("shift_band")
    assert t["pose"] == CONTROL_POSE and abs(t["dz"]) == 1.0, t
    assert any(b.startswith(f"{t['id']} {t['pose']}: z") for b in t3d2_failures(d, t["pose"])), f"T3D-2 did not fire on {t['id']}"


def _pair_row(d, pose, pair):
    rows = {tuple(sorted(r["pair"])): r for r in jload(d / f"clash_{pose}.json")["rows"]}
    return rows.get(tuple(sorted(pair)))


def test_control_move_part():
    d, t = control("move_part")
    pose, pair = t["pose"], t["pair"]
    assert pose == CONTROL_POSE, t
    base, ctl = _pair_row(OUT, pose, pair), _pair_row(d, pose, pair)
    assert base is None or base["verdict"] != "finding", f"baseline already a finding: {base}"
    assert ctl is not None and ctl["verdict"] == "finding", f"T3D-3 did not fire on {pair}: {ctl}"
    bad = t3d3_failures(d, pose)
    assert not bad, f"control clash matrix inconsistent: {bad[:5]}"


def test_control_push_c():
    d, t = control("push_c")
    pose, pair = t["pose"], t["pair"]
    sols = solids(OUT, pose)
    assert pose == CONTROL_POSE and expected_class(pose, sols[pair[0]], sols[pair[1]])[0] == "C", t
    base, ctl = _pair_row(OUT, pose, pair), _pair_row(d, pose, pair)
    assert base is not None and base["verdict"] == "ok", f"baseline C pair not ok: {base}"
    assert ctl is not None and ctl["verdict"] == "finding" and ctl["volume"] > V_MIN, f"T3D-3 did not fire on {pair}: {ctl}"


# ================================================================ Step 12.3: T12.3-1 to T12.3-5 (step12.3_test_plan.md)
# Each check is a failure function over loaded data plus one test; each has a control that perturbs the real data
# (in-test). Expected sets come from the specs, params and the 12.3 inputs here.

EFFECTS_HEAD = "## Deletion effects"              # step12.3_systems_engineer.md
STIFF_HEAD = "## Frame-path stiffness (R1)"       # step12.3_hanger_design.md
ACCEPT_HEAD = "## Requirement and acceptance"     # step12.3_hanger_design.md (orchestrator fills it at the gate)
TRAVEL_HEAD = "## Travel (R1)"                    # step12.3_hanger_design.md, one TRAVEL line, reported only
CHANGES_HEAD = "## Changes from run 7"            # clash_report.md
FINDING_HEADS = ("## Geometry findings", "## Build-artefact findings")
PLACE_HEAD = "## Placeholders"                    # placeholders.md
DEL_PATTERN = {"base_plate": r"\bbase_plate\b|(?<![\w.])base\.[a-z_]+", "gear_guard": r"\bgear_guard_[123]\b"}
GUARDS = ("gear_guard_1", "gear_guard_2", "gear_guard_3")


def md_section(txt, head):
    if head not in txt:
        return None
    return txt.split(head, 1)[1].split("\n## ", 1)[0]


def md_rows(section):
    """Data rows (cell lists) of the first table in a section; header and separator dropped."""
    rows, sep = [], False
    for line in (section or "").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if rows:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            sep = True
            continue
        if sep:
            rows.append(cells)
    return rows


def ticks(cell):
    return re.findall(r"`([^`]+)`", cell)


def text(path):
    return need(path).read_text(encoding="utf-8")


def close(a, b, rel=REL):
    return abs(a - b) <= rel * max(abs(b), 1e-12)


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


@functools.lru_cache(maxsize=None)
def effects_set(kind):
    """Refs a deletion touches, from the five specs: `s:row` (row body names the id or reads base.*),
    `s:row>deleted` (neighbour entry naming a deleted id), `s:@section` (non-feature section; status excluded)."""
    pat, dead = re.compile(DEL_PATTERN[kind]), {"base_plate"} if kind == "base_plate" else set(GUARDS)
    out = set()
    for s in ORDER:
        for k, v in raw_specs()[s].items():
            if k == "status":
                continue
            if k != "features":
                if pat.search(json.dumps(v, default=str)):
                    out.add(f"{s}:@{k}")
                continue
            for r in v:
                if pat.search(json.dumps({a: b for a, b in r.items() if a != "neighbours"}, default=str)):
                    out.add(f"{s}:{r['id']}")
                out |= {f"{s}:{r['id']}>{nb['id']}" for nb in r.get("neighbours") or [] if nb.get("id") in dead}
    return frozenset(out)


def effects_refs(txt):
    sec = md_section(txt, EFFECTS_HEAD)
    return None if sec is None else {t for r in md_rows(sec) for t in ticks(r[0])}


def keys_changed(ovl):
    P = params()
    return sorted(k for k, v in ovl.items() if not P.has(k) or P.get(k) != v.get("value"))


def build_state(d):
    return {"present": {p: dict(solids(d, p)) for p in POSES},
            "nm": {r["id"]: r for r in jload(d / "not_modelled.json")["rows"]},
            "nm_md": text(d.parent / "not_modelled.md") if d == OUT else "",
            "clash": {p: {tuple(sorted(r["pair"])): r for r in jload(d / f"clash_{p}.json")["rows"]} for p in POSES}}


# ---------------------------------------------------------------- T12.3-1 base plate, T12.3-2 gear guards

def deletion_failures(ids, st, refs, want_refs):
    bad = []
    for i in ids:
        at = [p for p in POSES if i in st["present"][p]]
        if at:
            bad.append(f"{i}: deleted (Design Notes 26), solid at {at}")
        r = st["nm"].get(i)
        if r is None or r.get("reason") != DELETE[i]:
            bad.append(f"{i}: not_modelled reason {r and r.get('reason')!r}, want {DELETE[i]!r}")
    sec = md_section(st["nm_md"], DELETED_HEAD)
    if sec is None:
        bad.append(f"not_modelled.md has no '{DELETED_HEAD}' section")
    else:
        bad += [f"{i}: not under '{DELETED_HEAD}' in not_modelled.md" for i in ids if not re.search(rf"\b{i}\b", sec)]
    if refs is None:
        bad.append(f"MISSING '{EFFECTS_HEAD}' table in {SE_MD.name}")
    else:
        miss = sorted(want_refs - refs)
        if miss:
            bad.append(f"effects table lacks {len(miss)} of {len(want_refs)} refs: {miss[:12]}")
    return bad


def seat_failures(seat, st, refs, changed):
    """R-a ruled B (R1): receiver_seat.option B recorded; seat_id a solid at every pose with receiver_shoulder C / ok on
    it; every moved base/icd/jig/frame_upper key as key:<k> in the effects table."""
    opt = (seat or {}).get("option")
    if opt != SEAT_RULED:
        return [f"design_12.3.yaml receiver_seat.option {opt!r}, want {SEAT_RULED!r} (R-a ruled at the 12.3 gate)"]
    bad = [f"receiver_seat.{k} empty" for k in ("seat_id", "ruled_by", "date", "source") if not seat.get(k)]
    sid = seat.get("seat_id")
    for p in POSES:
        if sid not in st["present"][p]:
            bad.append(f"{p}: seat {sid} not a solid")
            continue
        r = st["clash"][p].get(tuple(sorted(("receiver_shoulder", sid))))
        if r is None or r["class"] != "C" or r["verdict"] != "ok":
            bad.append(f"{p}: receiver_shoulder / {sid} not seated (row {r and (r['class'], r['verdict'])}), want C ok")
    if opt == "B":
        bad += [f"option B: moved key {k} has no key:{k} row in the effects table" for k in changed
                if k.startswith(B_KEY_PREFIX) and f"key:{k}" not in (refs or set())]
    return bad


def foot_failures(st):
    bad = []
    for p in POSES:
        bf = st["present"][p].get("base_frame")
        for f in FOOT_PLATES:
            fp = st["present"][p].get(f)
            if bf is None or fp is None or abs(fp["bbox"][2] - bf["bbox"][5]) > TOL:
                bad.append(f"{p} {f}: z_min {fp and fp['bbox'][2]} not on the base_frame top {bf and bf['bbox'][5]}")
    return bad


def t1231_failures(st, refs, seat, changed):
    return (deletion_failures(("base_plate",), st, refs, effects_set("base_plate"))
            + seat_failures(seat, st, refs, changed) + foot_failures(st))


def t1232_failures(st, refs):
    return deletion_failures(GUARDS, st, refs, effects_set("gear_guard"))


def t1231_inputs():
    refs = effects_refs(text(SE_MD))
    need(DESIGN)
    return build_state(OUT), refs, design().get("receiver_seat"), keys_changed(overlay13())


def test_t1231_base_plate():
    bad = t1231_failures(*t1231_inputs())
    assert not bad, f"T12.3-1: {len(bad)}: {bad[:10]}"


def test_t1232_gear_guards():
    bad = t1232_failures(build_state(OUT), effects_refs(text(SE_MD)))
    assert not bad, f"T12.3-2: {len(bad)}: {bad[:10]}"


def _restore(st, i):
    st = copy.deepcopy(st)
    any_sol = next(iter(st["present"][CONTROL_POSE].values()))
    st["present"][CONTROL_POSE][i] = {**any_sol, "id": i}
    return st


def test_control_restore_base_plate():
    st, refs, seat, changed = t1231_inputs()
    base = t1231_failures(st, refs, seat, changed)
    got = [b for b in t1231_failures(_restore(st, "base_plate"), refs, seat, changed) if b not in base]
    assert any(b.startswith("base_plate: deleted") for b in got), f"T12.3-1 did not fire on a restored base_plate: {got}"


def test_control_restore_gear_guard():
    st, refs = build_state(OUT), effects_refs(text(SE_MD))
    base = t1232_failures(st, refs)
    got = [b for b in t1232_failures(_restore(st, "gear_guard_2"), refs) if b not in base]
    assert any(b.startswith("gear_guard_2: deleted") for b in got), f"T12.3-2 did not fire on a restored gear_guard_2: {got}"


# ---------------------------------------------------------------- T12.3-3 frame-path stiffness, travel, gate (R1)

def stiffness_table(txt):
    """| Path | k (N/um) | ... | under STIFF_HEAD; Path ring-to-frame or stabilizer-to-frame; k cell number first."""
    sec = md_section(txt, STIFF_HEAD)
    if sec is None:
        return None
    out = {}
    for r in md_rows(sec):
        case = r[0].strip("` *").lower()
        if case in K_PATHS:
            m = re.match(r"\s*([-+]?\d+(?:\.\d+)?)", r[1]) if len(r) > 1 else None
            out[case] = float(m.group(1)) if m else None
    return out


def _refs_key(expr, key):
    return re.search(rf"(?<![\w.]){re.escape(key)}(?!\w)", str(expr)) is not None


def expr_keys(expr, P):
    """Numeric keys an expr reads, in order of appearance."""
    out = []
    for k in re.findall(r"(?<![\w.])[a-z][a-z0-9_]*\.[a-z][a-z0-9_]*(?![\w(])", str(expr)):
        if k not in out and P.has(k) and num(P.get(k)):
            out.append(k)
    return out


def t1233_failures(ovl, hd):
    bad = []
    for k, leaf in ovl.items():
        miss = [f for f in ("value", "unit", "source", "status") if f not in leaf]
        if miss:
            bad.append(f"{k}: leaf lacks {miss}")
        elif leaf["status"] not in STATUSES or not str(leaf["source"]).strip():
            bad.append(f"{k}: status {leaf['status']!r} or empty source")
    bad += [f"overlay lacks {k}" for k in OVL_REQUIRED if k not in ovl]
    if any(b.startswith("overlay lacks") for b in bad):
        return bad
    P = layered(ovl)

    def ev(expr, k):
        try:
            return C.eval_expr(expr, P, {})
        except Exception as e:  # noqa: BLE001
            bad.append(f"{k}: expr does not evaluate ({e})")
            return None
    for k, leaf in ovl.items():
        if leaf.get("expr") and num(leaf.get("value")):
            v = ev(leaf["expr"], k)
            if v is not None and not close(v, leaf["value"]):
                bad.append(f"{k}: value {leaf['value']} vs expr {v:.6g} under the 12.3 layer")
    for k, leaf in params().leaves.items():   # derived keys downstream of an overlay key: stale unless re-set
        if k in ovl or not isinstance(leaf, dict) or not leaf.get("expr") or not any(_refs_key(leaf["expr"], o) for o in ovl):
            continue
        v = ev(leaf["expr"], k)
        if v is not None and num(P.get(k)) and not close(v, P.get(k)):
            bad.append(f"{k}: stale under the 12.3 overlay (stored {P.get(k)}, expr {v:.6g}); set it in the overlay")
    tab, smin = stiffness_table(hd), ovl["stabilizer.stiffness_min"]["value"]
    if tab is None:
        bad.append(f"MISSING '{STIFF_HEAD}' table in {HD_MD.name}")
    for case, k in K_PATHS.items():
        if not expr_keys(ovl[k].get("expr", ""), P):
            bad.append(f"{k}: no expr over overlay or params keys")
            continue
        v = ev(ovl[k]["expr"], k)
        if tab is None:
            continue
        if tab.get(case) is None:
            bad.append(f"stiffness table has no '{case}' row with a number")
        elif v is not None and not close(v, tab[case]):
            bad.append(f"{k}: recomputed {v:.4g} N/um vs design file '{case}' {tab[case]} (1 %)")
        elif num(smin) and tab[case] < smin * (1 - 1e-9):
            bad.append(f"{case} {tab[case]} N/um < stabilizer.stiffness_min {smin}")
    t = TRAVEL_RE.search(md_section(hd, TRAVEL_HEAD) or "")
    if t is None:
        bad.append(f"no 'TRAVEL <mm> mm, limited by `<id>`' line under '{TRAVEL_HEAD}' in {HD_MD.name}")
    elif t.group(2) not in set(all_ids()):
        bad.append(f"travel limited by {t.group(2)!r}, not a part id")
    m = ACCEPT_RE.search(md_section(hd, ACCEPT_HEAD) or "")
    if m is None:
        bad.append(f"no human acceptance line under '{ACCEPT_HEAD}' in {HD_MD.name} (gate)")
    else:
        for case, g in (("ring-to-frame", 2), ("stabilizer-to-frame", 3)):
            if tab and tab.get(case) is not None and not close(float(m.group(g)), tab[case]):
                bad.append(f"accepted {case} {m.group(g)} vs stated {tab[case]}")
        if num(smin) and not close(float(m.group(5)), smin):
            bad.append(f"accepted requirement {m.group(5)} vs stabilizer.stiffness_min {smin}")
    return bad


def t1233_inputs():
    need(OVL13)
    return overlay13(), text(HD_MD)


def test_t1233_frame_stiffness():
    bad = t1233_failures(*t1233_inputs())
    assert not bad, f"T12.3-3: {len(bad)}: {bad[:10]}"


def test_control_overlay_stale():
    """The first key the stabilizer-to-frame expr reads, doubled with nothing else re-set: the recompute must fire."""
    ovl, hd = t1233_inputs()
    k = K_PATHS["stabilizer-to-frame"]
    keys = expr_keys((ovl.get(k) or {}).get("expr", ""), layered(ovl))
    assert keys, f"{k}: no expr keys to perturb"
    leaf = copy.deepcopy(ovl.get(keys[0]) or params().leaves[keys[0]])
    leaf["value"] = layered(ovl).get(keys[0]) * 2
    base = t1233_failures(ovl, hd)
    got = [b for b in t1233_failures({**ovl, keys[0]: leaf}, hd) if b not in base]
    assert any(b.startswith(k) for b in got), f"T12.3-3 did not fire on a stale {keys[0]}: {got}"


# ---------------------------------------------------------------- T12.3-4 rebuild (with T3D-0 to T3D-5 above)

@functools.lru_cache(maxsize=None)
def hanger_ids():
    return tuple(sorted({r["id"] for sp in raw_specs().values() for r in sp["features"] if re.fullmatch(r"hanger_\d+_\d+", r["id"])}))


def _git_show(rel):
    import subprocess
    r = subprocess.run(["git", "show", f"{RUN7_COMMIT}:{rel}"], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def test_t1234_layer_and_baseline():
    """Manifest names the 12.3 overlay (sha, keys changed, computed here) and design file; out_run7 is run 7."""
    need(OVL13), need(DESIGN)
    m = jload(OUT / "manifest.json")
    bad = []
    for fld, path in (("overlay_12_3", OVL13), ("design_12_3", DESIGN)):
        got = m.get(fld) or {}
        if got.get("path") != path.relative_to(ROOT).as_posix() or got.get("sha256") != L.sha256(path):
            bad.append(f"manifest {fld} {got.get('path')} {got.get('sha256')}, want {path.relative_to(ROOT).as_posix()} {L.sha256(path)}")
    if sorted((m.get("overlay_12_3") or {}).get("keys_changed") or []) != keys_changed(overlay13()):
        bad.append(f"manifest overlay_12_3.keys_changed != {keys_changed(overlay13())}")
    for p in POSES:
        for f in (f"clash_{p}.json", f"solids_{p}.json"):
            want = _git_show(f"research/quinn/sketch3d/out/{f}")
            got = (OUT7 / f).read_bytes() if (OUT7 / f).is_file() else None
            if got is None:
                bad.append(f"MISSING out_run7/{f}")
            elif want is None or got.replace(b"\r\n", b"\n") != want.replace(b"\r\n", b"\n"):
                bad.append(f"out_run7/{f} differs from {RUN7_COMMIT}")
    assert not bad, f"T12.3-4 layer: {bad[:10]}"


def stab_carriages():
    """rail id -> stabilizer carriage ids (design rows of role stab_carriage, field rail)."""
    out = {r: [] for r in RAILS}
    for d in design_rows():
        if d.get("role") == "stab_carriage":
            out.setdefault(d.get("rail"), []).append(d["id"])
    return out


def t1234_new_failures(present):
    """(e) R1 parts: roles from ROLES only; one stab_carriage per rail; at least one vertical link; every stab_carriage,
    bracket and link a valid solid at every pose; the six triangle struts absent at every pose."""
    bad, by = [], {}
    if set(hanger_ids()) != set(HANGER_R1):
        bad.append(f"spec hanger ids {hanger_ids()} != HANGER_R1 {HANGER_R1}")
    for d in design_rows():
        if d.get("role") in RETIRED_ROLES:
            bad.append(f"{d['id']}: role {d['role']} retired by R1")
        elif d.get("role") not in ROLES:
            bad.append(f"{d['id']}: role {d.get('role')!r}")
        by.setdefault(d.get("role"), []).append(d)
    bad += [f"{r}: stabilizer carriages {ids}, want one" for r, ids in stab_carriages().items() if len(ids) != 1]
    if not by.get("link"):
        bad.append("no design row of role link (R1 vertical link)")
    for d in by.get("stab_carriage", []) + by.get("bracket", []) + by.get("link", []):
        at = [p for p in POSES if d["id"] in present[p]]
        if at != list(POSES):
            bad.append(f"{d['id']}: solid at {at}, want every pose")
        bad += [f"{d['id']} {p}: is_valid {present[p][d['id']]['is_valid']} volume {present[p][d['id']]['volume']}"
                for p in at if not (present[p][d["id"]]["is_valid"] and present[p][d["id"]]["volume"] > 0)]
    bad += [f"{i}: triangle strut, solid at {at} (superseded, R1)" for i in HANGER_R1
            if (at := [p for p in POSES if i in present[p]])]
    return bad


def test_t1234_new_solids():
    need(DESIGN), need(OVL13)
    bad = t1234_new_failures({p: solids(OUT, p) for p in POSES})
    assert not bad, f"T12.3-4 new solids: {len(bad)}: {bad[:10]}"


def _span(s, k):
    return s["bbox"][k], s["bbox"][k + 3]


def t1234_rail_failures(present):
    """(a) three rails, z length guide.rail_length <= RAIL_KIT, section RAIL_SECTION (box area, xy extents);
    (b) at every pose the lift ring carriage and the stabilizer carriage of each rail lie on it in xy, inside its z span by
    guide.rail_end_margin, and do not overlap each other in z."""
    P, bad = params13(), []
    rl, mg = P.get("guide.rail_length") if P.has("guide.rail_length") else None, P.get("guide.rail_end_margin")
    if not num(rl) or rl > RAIL_KIT + TOL:
        bad.append(f"guide.rail_length {rl}, want a number <= {RAIL_KIT} (kit)")
    if (P.get("guide.rail_width"), P.get("guide.rail_height")) != RAIL_SECTION:
        bad.append(f"guide.rail_width, rail_height {P.get('guide.rail_width')}, {P.get('guide.rail_height')}, want {RAIL_SECTION}")
    w, h = RAIL_SECTION
    sc = stab_carriages()
    for p in POSES:
        sols = present[p]
        rails = sorted(i for i in sols if re.fullmatch(r"rail_[a-z]", i))
        if rails != sorted(RAILS):
            bad.append(f"{p}: rails {rails}, want {sorted(RAILS)}")
        for r, lift in RAILS.items():
            rs = sols.get(r)
            if rs is None:
                continue
            z0, z1 = _span(rs, 2)
            ln = z1 - z0
            if num(rl) and abs(ln - rl) > FUZZ:
                bad.append(f"{r} {p}: length {ln:.2f}, want guide.rail_length {rl}")
            ex, ey = rs["bbox"][3] - rs["bbox"][0], rs["bbox"][4] - rs["bbox"][1]
            if not close(rs["volume"] / ln, w * h) or min(ex, ey) < min(w, h) - FUZZ or max(ex, ey) > math.hypot(w, h) + FUZZ:
                bad.append(f"{r} {p}: section area {rs['volume'] / ln:.1f}, xy {ex:.1f} x {ey:.1f}, want {w:g} x {h:g}")
            car = [c for c in [lift] + sc.get(r, [])]
            spans = []
            for c in car:
                cs = sols.get(c)
                if cs is None:
                    bad.append(f"{c} {p}: no solid, carriage of {r}")
                    continue
                xy_on = all(_span(cs, k)[0] < _span(rs, k)[1] and _span(rs, k)[0] < _span(cs, k)[1] for k in (0, 1))
                c0, c1 = _span(cs, 2)
                if not xy_on or c0 < z0 + mg - TOL or c1 > z1 - mg + TOL:
                    bad.append(f"{c} {p}: off {r} (z {c0:.2f} to {c1:.2f}, rail {z0:.2f} to {z1:.2f}, margin {mg}, xy on {xy_on})")
                spans.append((c0, c1, c))
            spans.sort()
            bad += [f"{a[2]} / {b[2]} {p}: overlap on {r} ({a[1]:.2f} > {b[0]:.2f})"
                    for a, b in zip(spans, spans[1:]) if a[1] > b[0] + TOL]
    return bad


def test_t1234_rails_carriages():
    need(DESIGN), need(OVL13)
    bad = t1234_rail_failures({p: solids(OUT, p) for p in POSES})
    assert not bad, f"T12.3-4 rails: {len(bad)}: {bad[:10]}"


def test_control_carriage_off_rail():
    """In-test: rail_a's stabilizer carriage at capture_end moved below the rail bottom; (b) must fire on it alone."""
    need(DESIGN), need(OVL13)
    present = {p: solids(OUT, p) for p in POSES}
    ids = stab_carriages()["rail_a"]
    assert len(ids) == 1, f"rail_a stabilizer carriages {ids}"
    c, base = ids[0], t1234_rail_failures(present)
    assert not [b for b in base if b.startswith(f"{c} {CONTROL_POSE}")], "baseline carriage already fails"
    bad_p = copy.deepcopy(present)
    s, z0 = bad_p[CONTROL_POSE][c], present[CONTROL_POSE]["rail_a"]["bbox"][2]
    dz = s["bbox"][5] - (z0 - 1.0)
    s["bbox"] = s["bbox"][:2] + [s["bbox"][2] - dz] + s["bbox"][3:5] + [s["bbox"][5] - dz]
    got = [b for b in t1234_rail_failures(bad_p) if b not in base]
    assert any(b.startswith(f"{c} {CONTROL_POSE}: off rail_a") for b in got), f"T12.3-4 did not fire on {c}: {got}"
    assert not [b for b in got if not b.startswith(c)], f"control moved other parts: {got}"


NODE_BLOCKS = ("node_block_30", "node_block_150", "node_block_270")   # R1 gate item 4: deleted through design rows
BLOCK_N_VOL = 9854.7   # one HGH15CA block on its rail, clash N volume: (45 - 34.3) x 15 x 61.4 (cross-review T4, DERIVED)


def node_block_failures(rows, st):
    """Node blocks: design row carries `deleted` starting 'deleted'; no solid at any pose; not_modelled reason equals it;
    listed under DELETED_HEAD. Catches a lost `deleted` key (row falls to the 'no z_rule' not-modelled path)."""
    by, bad = {d.get("id"): d for d in rows}, []
    sec = md_section(st["nm_md"], DELETED_HEAD) or ""
    for i in NODE_BLOCKS:
        why = str((by.get(i) or {}).get("deleted") or "")
        if not why.startswith("deleted"):
            bad.append(f"{i}: design row deleted {why!r}, want 'deleted, ...'")
        at = [p for p in POSES if i in st["present"][p]]
        if at:
            bad.append(f"{i}: deleted (R1 gate item 4), solid at {at}")
        r = str((st["nm"].get(i) or {}).get("reason") or "")
        if not r.startswith("deleted") or (why and r != why):
            bad.append(f"{i}: not_modelled reason {r!r}, want the design row's 'deleted, ...'")
        if not re.search(rf"\b{i}\b", sec):
            bad.append(f"{i}: not under '{DELETED_HEAD}' in not_modelled.md")
    return bad


def test_t1234_node_blocks():
    need(DESIGN)
    bad = node_block_failures(design_rows(), build_state(OUT))
    assert not bad, f"T12.3-4 node blocks: {len(bad)}: {bad[:10]}"


def test_control_restore_node_block():
    """In-test: (1) node_block_150 solid restored at capture_end; (2) its `deleted` key dropped, reason on the no z_rule path."""
    need(DESIGN)
    rows, st = design_rows(), build_state(OUT)
    base = node_block_failures(rows, st)
    got = [b for b in node_block_failures(rows, _restore(st, "node_block_150")) if b not in base]
    assert any(b.startswith("node_block_150: deleted") for b in got), f"node-block check did not fire on a restored solid: {got}"
    lost = [{k: v for k, v in d.items() if k != "deleted"} if d.get("id") == "node_block_150" else d for d in rows]
    st2 = copy.deepcopy(st)
    st2["nm"]["node_block_150"] = {"id": "node_block_150", "reason": "s6: no z_rule"}
    got = [b for b in node_block_failures(lost, st2) if b not in base]
    assert any(b.startswith("node_block_150: design row deleted") for b in got) \
        and any(b.startswith("node_block_150: not_modelled reason") for b in got), f"node-block check did not fire on a lost key: {got}"
    assert not [b for b in got if not b.startswith("node_block_150")], f"control moved other ids: {got}"


def carriage_volume_failures(clash):
    """Per pose and rail: carriage_<x> / rail_<x> class N volume BLOCK_N_VOL; stab carriage / rail N volume
    guide.stab_block_count x BLOCK_N_VOL; both within 1 mm3. Fires on a block on the wrong side, off the rail or off the face."""
    n, sc, bad = params13().get("guide.stab_block_count"), stab_carriages(), []
    for p in POSES:
        for r, lift in RAILS.items():
            for c, want in [(lift, BLOCK_N_VOL)] + [(s, n * BLOCK_N_VOL) for s in sc.get(r, [])]:
                row = clash[p].get(tuple(sorted((c, r))))
                if row is None or row.get("class") != "N" or abs((row.get("volume") or 0) - want) > 1.0:
                    bad.append(f"{c} / {r} {p}: N volume {row and (row.get('class'), row.get('volume'))}, want {want:.1f}")
    return bad


def test_t1234_carriage_volume():
    need(DESIGN), need(OVL13)
    bad = carriage_volume_failures(build_state(OUT)["clash"])
    assert not bad, f"T12.3-4 carriage volume: {len(bad)}: {bad[:10]}"


def test_control_carriage_volume():
    """In-test: rail_a stabilizer carriage / rail_a N volume at capture_end set to one block; must fire on it alone."""
    need(DESIGN), need(OVL13)
    clash = build_state(OUT)["clash"]
    c, base = stab_carriages()["rail_a"][0], carriage_volume_failures(clash)
    bad_c = copy.deepcopy(clash)
    bad_c[CONTROL_POSE][tuple(sorted((c, "rail_a")))]["volume"] = BLOCK_N_VOL
    got = [b for b in carriage_volume_failures(bad_c) if b not in base]
    assert any(b.startswith(f"{c} / rail_a {CONTROL_POSE}") for b in got), f"carriage-volume check did not fire on {c}: {got}"
    assert len(got) == 1, f"control moved other rows: {got}"


def expected_changes():
    old = {p: {tuple(sorted(r["pair"])): r for r in jload(OUT7 / f"clash_{p}.json")["rows"]} for p in POSES}
    new = {p: {tuple(sorted(r["pair"])): r for r in jload(OUT / f"clash_{p}.json")["rows"]} for p in POSES}
    out = set()
    for p in POSES:
        out |= {(p, " / ".join(k), "removed") for k in old[p].keys() - new[p].keys()}
        out |= {(p, " / ".join(k), "added") for k in new[p].keys() - old[p].keys()}
        out |= {(p, " / ".join(k), "changed") for k in old[p].keys() & new[p].keys()
                if any(old[p][k].get(f) != new[p][k].get(f) for f in ("class", "verdict", "tag"))}
    return out


def changes_table(txt):
    """| Poses (all or a comma list) | Pair a / b | Change (added, removed, changed) | Run 7 | Rebuild | Note |"""
    got, bad = set(), []
    for r in md_rows(md_section(txt, CHANGES_HEAD)):
        if len(r) < 6 or not "|".join(r[5:]).strip():
            bad.append(f"change row without a note: {r[:3]}")
            continue
        poses = POSES if r[0].strip("` ") == "all" else [x.strip("` ") for x in r[0].split(",")]
        pair = " / ".join(sorted(x.strip("` ") for x in r[1].split("/")))
        got |= {(p, pair, r[2].strip("` ")) for p in poses}
    return got, bad


def test_t1234_changes_from_run7():
    txt = text(OUT.parent / "clash_report.md")
    assert CHANGES_HEAD in txt, f"clash_report.md has no '{CHANGES_HEAD}' table"
    got, bad = changes_table(txt)
    want = expected_changes()
    miss, extra = sorted(want - got), sorted(got - want)
    assert not (bad or miss or extra), f"T12.3-4 changes: {len(miss)} missing {miss[:8]}; {len(extra)} extra {extra[:8]}; {bad[:4]}"


def finding_note_failures(txt):
    """Notes rule (12.2 lesson): each finding row's Note says what it is and names its owner ('Owner: ...')."""
    bad = []
    for h in FINDING_HEADS:
        sec = md_section(txt, h)
        if sec is None:
            bad.append(f"clash_report.md has no '{h}' section")
            continue
        bad += [f"{r[0]} {r[1]}: note without 'Owner: '" for r in md_rows(sec)
                if len(r) < 10 or not re.search(r"Owner: \S", "|".join(r[9:]))]
    return bad


def test_t1234_report_notes():
    bad = finding_note_failures(text(OUT.parent / "clash_report.md"))
    assert not bad, f"T12.3-4 notes: {len(bad)}: {bad[:10]}"


# ---------------------------------------------------------------- T12.3-5 placeholders

def placeholder_want(present):
    """ids whose solid (any pose) has form assumed_envelope or base_part, or a simplification (copies through copy_of)."""
    want = {}
    for p in POSES:
        for i, s in present[p].items():
            r = _resolve(s, present[p])
            if r["form"] in ("assumed_envelope", "base_part") or r.get("simplification"):
                want[i] = {i, s.get("copy_of")} - {None}
    return want


def placeholder_rows(txt):
    """| Id | What it is | Owner | Proposed step |; Id cell holds one or more `id` tokens."""
    rows = {}
    for r in md_rows(md_section(txt, PLACE_HEAD)):
        for i in ticks(r[0]) or [r[0]]:
            rows[i] = r
    return rows


def t1235_failures(want, rows):
    bad = []
    for i, alias in sorted(want.items()):
        hit = [rows[a] for a in alias if a in rows]
        if not hit:
            bad.append(f"{i}: no placeholders.md row")
        elif not all(len(r) >= 4 and all(c.strip() for c in r[1:4]) for r in hit):
            bad.append(f"{i}: row lacks what / owner / step")
    return bad


def t1235_inputs():
    txt = text(PLACEHOLDERS)
    assert PLACE_HEAD in txt, f"placeholders.md has no '{PLACE_HEAD}' table"
    return placeholder_want({p: solids(OUT, p) for p in POSES}), placeholder_rows(txt)


def test_t1235_placeholders():
    bad = t1235_failures(*t1235_inputs())
    assert not bad, f"T12.3-5: {len(bad)}: {bad[:10]}"


def test_control_drop_placeholder():
    want, rows = t1235_inputs()
    i = sorted(want)[0]
    cut = {k: v for k, v in rows.items() if k not in want[i]}
    assert any(b.startswith(f"{i}:") for b in t1235_failures(want, cut)), f"T12.3-5 did not fire on a dropped {i}"
