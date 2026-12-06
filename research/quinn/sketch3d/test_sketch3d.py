"""Step 12.2 3D sketch assembly: T3D-0 to T3D-5 and the five controls.

Contract: research/quinn/cr_scratch/step12.2_test_plan.md (interface table). Plain pytest, no FreeCAD import.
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
ECHO = {"tie_underside_z_A": 1987.40, "tie_underside_z_S": 2047.40, "frame_top_z_S": 2097.40,
        "moving_top_z_S": {"load": 2041.25, "park": 2041.25, "top_stop": 2046.25}}
CONTROLS = ("move_part", "push_c", "drop_row", "shift_band", "keys_read")
CONTROL_POSE = "capture_end"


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
def raw_specs():
    return {s: L.load_spec(SK / f"{s}_spec.yaml") for s in ORDER}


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
    s1_stack = C.evaluate_spec(params(), raw_specs()["s1"])
    for s, spec in raw_specs().items():
        sp = copy.deepcopy(spec)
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
    return {s: C.evaluate_spec(params(), sp) for s, sp in jig_specs().items()}


def usable_form(row):
    if row.get("kind") in ANNOT or not row.get("z_rule"):
        return None
    if any(row.get(k) is not None for k in SEC):
        return "section"
    if row.get("plan_poly"):
        return "plan_poly"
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
        if i in EXCLUDE:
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
    return sorted({r["id"] for sp in raw_specs().values() for r in sp["features"]})


def expected_form(i, pose):
    return "base_part" if i in BASE_PARTS else source_at(i, pose)[1]


def exp_rec(i, pose, sketch=None):
    s = sketch or source_at(i, pose)[0]
    return stacks()[s]["poses"][pose]["features"].get(i)


def exp_box(rec, form):
    """Expected (x, y, z) intervals of a solid from its row's evaluate_spec record."""
    z = [rec["z_min"], rec["z_max"]]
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
    assert m["unique_id_count"] == len(all_ids()) == 218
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
        if at:
            return [f"{i}: not modelled by rule 3 but a solid at {at}"]
        if not str(nm.get(i, {}).get("reason", "")).strip():
            return [f"{i}: no not_modelled row with a reason"]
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
        return [f"{i}: solid at {pose}, rule 6 says absent"] if sol else []
    if sol is None:
        return [f"{i}: no solid at {pose}"]
    s, f, row = src
    bad = []
    form = expected_form(i, pose)
    lab = ("step7", None) if form == "base_part" else (s, REV[s])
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
                if s == src[0] or row.get("kind") in ANNOT:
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
    for s in ORDER:
        for row in jig_specs()[s]["features"]:
            if not C.applies(row, pose):
                continue
            for nb in row.get("neighbours") or []:
                if not C.applies(nb, pose) or nb.get("id") == row["id"]:
                    continue
                pair = tuple(sorted((row["id"], nb["id"])))
                g = nb.get("g_min")
                g = float(g) if isinstance(g, (int, float)) else (C.eval_expr(g, params(), {}) if g is not None else None)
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
    return set(c["pinions"]), C.eval_expr(c["pitch_r"], params(), {})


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
    return {k: C.eval_expr(v, params(), {}) for k, v in VIEW_DISAGREE.items()}


def _gap(b1, b2):
    return max(max(b1[k] - b2[k + 3], b2[k] - b1[k + 3]) for k in range(3))


def t3d3_failures(d, pose):
    by_id = solids(d, pose)
    sols = list(by_id.values())
    cl = jload(d / f"clash_{pose}.json")
    rows = {tuple(sorted(r["pair"])): r for r in cl["rows"]}
    bad, n = [], 0
    for x in range(len(sols)):
        for y in range(x + 1, len(sols)):
            a, b = sols[x], sols[y]
            n += 1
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
    P, bad = params(), []
    if abs(P.get("frame_upper.top_tie_z") - ECHO["tie_underside_z_A"]) > TOL or             abs(C.to_shop_floor(ECHO["tie_underside_z_A"], P) - ECHO["tie_underside_z_S"]) > TOL:
        bad.append("params frame_upper.top_tie_z / datum offset no longer echo 1987.40 z_A = 2047.40 z_S")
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
    assert not t3d3_failures(d, pose), "control clash matrix inconsistent"


def test_control_push_c():
    d, t = control("push_c")
    pose, pair = t["pose"], t["pair"]
    sols = solids(OUT, pose)
    assert pose == CONTROL_POSE and expected_class(pose, sols[pair[0]], sols[pair[1]])[0] == "C", t
    base, ctl = _pair_row(OUT, pose, pair), _pair_row(d, pose, pair)
    assert base is not None and base["verdict"] == "ok", f"baseline C pair not ok: {base}"
    assert ctl is not None and ctl["verdict"] == "finding" and ctl["volume"] > V_MIN, f"T3D-3 did not fire on {pair}: {ctl}"
