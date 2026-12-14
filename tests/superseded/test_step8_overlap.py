"""Step 8.75 solid-overlap suite (Design Note 63 (r)). Pure python on results/probes/step8_overlap.json (tests/probes/probe_step8_overlap.py under
freecadcmd: Shape.common volume of every built instance against every Quinn solid whose box meets it, at the five poses) and on results/probes/step8_sweep.json.

Rows
OV-1 no built instance overlaps a Quinn solid by 1 mm3 or more, except the Quinn layout placeholders a built part replaces (PLACEHOLDER below, one family per
     built part; a new pair of families, or the same pair at a pose range it did not have, is a failure)            (one test per instance family)
OV-2 named pairs, every column, every pose (the pair is in the probe's `named` list at all 5 poses: a missing pair fails): loadcell_carrier_x against Quinn's
     loadcell_x (load cell, moved cell_shift outboard to where the build has it) reads a common volume under 1 mm3; against loadcell_foot_x the carrier foot FILLS
     Quinn's foot box (that box is the carrier foot's own layout footprint, W3 layout): common volume 90 % to 100 % of the box volume, so a carrier 5 mm off its
     z reads 50 % and fails                                                                                                (6 pairs)
OV-3 the probe file is newer than every output/step8 STEP
OV-4 the sweep (probe_step8_sweep.py) reports overlap_mm3 on every measured pair and fails on any overlap of 1 mm3 or more between our parts and Quinn's;
     the sweep covers the carrier / load cell and carrier / foot pairs (overlap_pairs) and its known-bad control (carrier copy 5 down) fires
Controls (Key Principle 9): a planted 5435 mm3 carrier / cell record fires OV-1 and OV-2; a record absent from the named list fires OV-2; the zero record passes;
a placeholder family passes; a stale file fires OV-3; the sweep checker fires on a planted overlap and on a missing field and passes the zero record."""
import json
import pathlib
import sys

import pytest

import cad_helpers as H
from build_parts import common

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "probes"))
from overlap_rules import NAMED, POSES, TOL, fam, named_ok, placeholder_pair, LUG_A_CLEAR, LUG_A_CAP  # noqa: E402

ROOT = common.ROOT
OVERLAP = ROOT / "results" / "probes" / "step8_overlap.json"
SWEEP = ROOT / "results" / "probes" / "step8_sweep.json"
STEPS = ROOT / "output" / "step8"


def load(path=OVERLAP):
    assert path.exists(), f"MISSING {path.name} (run freecadcmd tests/probes/probe_step8_overlap.py)"
    d = json.loads(path.read_text(encoding="utf-8"))
    assert d.get("sentinel") == "OVERLAP_OK", "overlap probe did not finish"
    return d


def lug_a_named(built, quinn, v):
    """DN 63 (z) named exception: Quinn's park_pin_lug is the layout placeholder of top_bracket_a; pad a, post a and the pad heads of leg a (azimuth 124) lie under it. Same rule as overlap_rules.named_ok."""
    return quinn == "park_pin_lug" and (built in LUG_A_CLEAR or built.startswith("head_pad_a_")) and v <= LUG_A_CAP


def overlap_errors(d):
    """OV-1: records of TOL or more whose (built family, Quinn family) is not a placeholder pair; a None volume (failed boolean) is an error."""
    out = []
    for r in d["overlaps"]:
        v = r["overlap_mm3"]
        if v is None:
            out.append(f"{r['built']} | {r['quinn']} at {r['pose']}: boolean failed")
        elif v >= TOL and not placeholder_pair(r["built"], r["quinn"]) and not lug_a_named(r["built"], r["quinn"], v):
            out.append(f"{r['built']} | {r['quinn']} at {r['pose']}: {v:.0f} mm3 solid overlap")
    return out


def named_errors(d):
    """OV-2: every named pair at every pose is present and reads under TOL."""
    have = {(r["built"], r["quinn"], r["pose"]): r for r in d.get("named", [])}
    out = []
    for b, q in NAMED:
        for ps in POSES:
            r = have.get((b, q, ps))
            if r is None or r["overlap_mm3"] is None:
                out.append(f"{b} | {q} at {ps}: pair not measured")
            elif not named_ok(b, q, r["overlap_mm3"], r.get("quinn_volume_mm3")):
                out.append(f"{b} | {q} at {ps}: {r['overlap_mm3']:.0f} mm3 solid overlap" + (" (the carrier foot must fill Quinn's foot box, 90 % or more)" if q.startswith("loadcell_foot_") else ""))
    return out


def stale_errors(path=OVERLAP):
    newest = max(p.stat().st_mtime for p in STEPS.glob("*.step") if p.stem != "jig_assembly")      # the probes read part STEPs; the assembly STEP is written after them
    return [] if path.stat().st_mtime >= newest else [f"{path.name} older than a STEP file in output/step8"]


def sweep_errors(d):
    """OV-4: every pair in `pairs` and every pair in `overlap_pairs` (our parts against Quinn's solids, kind quinn_static / quinn_moving_part / quinn_mover) carries
    overlap_mm3 under TOL; the six named carrier pairs are in overlap_pairs; the known-bad control (the carrier copy moved 5 down) fired."""
    out = []
    for key in ("pairs", "overlap_pairs"):
        for r in d.get(key, []):
            if "overlap_mm3" not in r:
                out.append(f"{r['static']} | {r['moving']}: no overlap_mm3 in the sweep record ({key})")
            elif key == "pairs" and r["overlap_mm3"] >= TOL:
                out.append(f"{r['static']} | {r['moving']}: {r['overlap_mm3']:.0f} mm3 solid overlap at dz {r.get('overlap_dz', r.get('dz_at_min'))}")
            elif key == "overlap_pairs" and not named_ok(*((r["moving"], r["static"]) if r["kind"] == "quinn_static" else (r["static"], r["moving"])), r["overlap_mm3"], r.get("quinn_volume_mm3")):
                out.append(f"{r['static']} | {r['moving']}: {r['overlap_mm3']:.0f} mm3 solid overlap at dz {r.get('overlap_dz', r.get('dz_at_min'))}")
    have = {(r["static"], r["moving"]) for r in d.get("overlap_pairs", [])}
    for b, q in NAMED:
        if (b, q) not in have and (q, b) not in have:
            out.append(f"{b} | {q}: not in the sweep overlap_pairs")
    ctl = d.get("coverage", {}).get("overlap_control")
    if not ctl or not ctl.get("fired") or ctl.get("overlap_mm3", 0) < TOL:
        out.append("known-bad control (carrier copy 5 down) missing or did not fire")
    return out


# ---------------------------------------------------------------- the probe rows
def _families():
    return sorted({fam(r["built"]) for r in load()["overlaps"]} | {"loadcell_carrier_X"})


@H.label("discriminator", 8)
@pytest.mark.parametrize("family", _families() if OVERLAP.exists() else ["loadcell_carrier_X"])
def test_OV1_no_solid_overlap_with_quinn(family):
    d = load()
    errs = [e for e in overlap_errors(d) if fam(e.split(" | ")[0]) == family]
    assert not errs, "; ".join(errs[:6])


@H.label("discriminator", 8)
@pytest.mark.parametrize("b,q", NAMED)
def test_OV2_carrier_cell_and_foot_named_pairs(b, q):
    errs = [e for e in named_errors(load()) if e.startswith(f"{b} | {q} ")]
    assert not errs, "; ".join(errs)


@H.label("discriminator", 8)
def test_OV3_probe_not_stale():
    load()
    assert not stale_errors()


@H.label("discriminator", 8)
def test_OV4_sweep_reports_and_fails_on_overlap():
    assert SWEEP.exists(), "MISSING sweep record (run tests/probes/probe_step8_sweep.py)"
    d = json.loads(SWEEP.read_text(encoding="utf-8"))
    assert d.get("sentinel") == "SWEEP_OK"
    errs = sweep_errors(d)
    assert not errs, "; ".join(errs[:6])


# ---------------------------------------------------------------- controls
def _rec(b, q, v, pose="start"):
    return {"built": b, "quinn": q, "pose": pose, "overlap_mm3": v}


def _named_clean():
    return [dict(_rec(b, q, 15000.0 if q.startswith("loadcell_foot_") else 0.0, ps), gap_mm=0.0, quinn_volume_mm3=15380.0) for b, q in NAMED for ps in POSES]


@H.label("invariant", 4)
def test_control_overlap_rows_fire_and_pass():
    bad = {"overlaps": [_rec("loadcell_carrier_a", "loadcell_a", 5435.0)], "named": _named_clean()}
    assert overlap_errors(bad), "OV-1 did not fire on a 5435 mm3 carrier / cell overlap"
    assert overlap_errors({"overlaps": [_rec("anchor_block_a", "loadcell_a", 12.0)], "named": []}), "an unlisted family pair must fire"
    assert overlap_errors({"overlaps": [_rec("anchor_block_a", "loadcell_a", None)], "named": []}), "a failed boolean must fire"
    assert not overlap_errors({"overlaps": [_rec("anchor_block_a", "anchor_a", 32478.0)], "named": []}), "a placeholder pair must pass"
    assert not overlap_errors({"overlaps": [_rec("loadcell_carrier_a", "loadcell_a", 0.4)], "named": []}), "under 1 mm3 passes"
    assert not named_errors({"named": _named_clean()})
    cell = _named_clean()
    cell[0]["overlap_mm3"] = 5435.0
    assert named_errors({"named": cell}), "OV-2 did not fire on a 5435 mm3 carrier / cell overlap"
    foot = _named_clean()
    foot[1]["overlap_mm3"] = 7690.0
    assert named_errors({"named": foot}), "OV-2 did not fire on a carrier foot half out of its box (7690 of 15380)"
    foot[1]["overlap_mm3"] = 15500.0
    assert named_errors({"named": foot}), "OV-2 did not fire on a foot overlap above the box volume"
    assert named_errors({"named": _named_clean()[:-1]}), "a missing named pair must fire"


@H.label("invariant", 4)
def test_control_stale_probe_fires(tmp_path):
    f = tmp_path / "old.json"
    f.write_text("{}")
    import os
    os.utime(f, (1.0, 1.0))
    assert stale_errors(f)


def _sweep_clean():
    return {"pairs": [{"kind": "bracket", "static": "a", "moving": "b", "min": 20.0, "dz_at_min": 0.0, "overlap_mm3": 0.0}],
            "overlap_pairs": [{"kind": "quinn_static", "static": q, "moving": b, "min": 0.0, "dz_at_min": 0.0, "overlap_dz": 0.0, "quinn_volume_mm3": 15380.0,
                               "overlap_mm3": 15000.0 if q.startswith("loadcell_foot_") else 0.0} for b, q in NAMED],
            "coverage": {"overlap_control": {"fired": True, "overlap_mm3": 5435.0}}}


@H.label("invariant", 4)
def test_control_sweep_checker():
    assert not sweep_errors(_sweep_clean())
    d = _sweep_clean()
    d["overlap_pairs"][0]["overlap_mm3"] = 5435.0
    assert sweep_errors(d), "sweep checker did not fire on a planted overlap"
    d = _sweep_clean()
    d["overlap_pairs"][1]["overlap_mm3"] = 7690.0
    assert sweep_errors(d), "sweep checker did not fire on a carrier foot half out of its box"
    d = _sweep_clean()
    d["pairs"][0]["overlap_mm3"] = 12.0
    assert sweep_errors(d), "sweep checker did not fire on an overlap in a swept pair"
    d = _sweep_clean()
    del d["overlap_pairs"][1]["overlap_mm3"]
    assert sweep_errors(d), "sweep checker did not fire on a missing field"
    d = _sweep_clean()
    d["overlap_pairs"] = d["overlap_pairs"][1:]
    assert sweep_errors(d), "sweep checker did not fire on a missing carrier / cell pair"
    d = _sweep_clean()
    d["coverage"]["overlap_control"]["fired"] = False
    assert sweep_errors(d), "sweep checker did not fire on a control that did not fire"


@H.label("invariant", 4)
def test_control_lug_a_named_exception_is_narrow():
    assert lug_a_named("descent_pad_a", "park_pin_lug", 701.9) and lug_a_named("head_pad_a_0", "park_pin_lug", 20.5)
    assert not lug_a_named("descent_pad_b", "park_pin_lug", 701.9) and not lug_a_named("descent_pad_a", "ring", 701.9)
    assert not lug_a_named("descent_pad_a", "park_pin_lug", 2000.0)
