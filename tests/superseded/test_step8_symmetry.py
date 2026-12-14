"""Step 8.75 leg-symmetry suite (Design Note 63 (z)): all three legs are copies of leg b (column azimuth 30). Pure python on results/probes/step8_symmetry.json
(tests/probes/probe_step8_symmetry.py under freecadcmd: each instance of legs a and c rotated onto its leg-b twin, Shape.common volume).

Rows
SY-1 every built instance with a leg token a or c, rotated about the jig axis by (30 - azimuth) onto its leg-b twin, shares 0.999 or more of the larger volume with it;
     exempt by name: foot_saddle (T base, DN 63 (c), (v))                                                       (one test per instance family and leg)
SY-2 the three landing pads (centre of mass azimuths of descent_pad_a, _b, _c) sit 120 +- 0.1 degrees apart
SY-3 the probe file is newer than every output/step8 STEP; the probe covers at least one pair of every handed family and both legs
SY-4 step8col sign tables: SIDE_SEAT, SIDE_CARRIER, SIDE_ARM and ARM_SIDE are one value on a, b, c (the cause of the 176 / 4 / 296 pads)
Controls (Key Principle 9): the known-bad control file results/probes/step8_symmetry_control.json is the layout before DN 63 (z) (pads 176 / 4 / 296, 30 families
fail SY-1) and fires SY-1 and SY-2; a planted 0.99 ratio fires; a planted exempt record, a ratio 1.0 and pads 124 / 4 / 244 pass; a stale file fires SY-3."""
import json
import pathlib

import pytest

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
LIVE = ROOT / "results" / "probes" / "step8_symmetry.json"
CONTROL = ROOT / "results" / "probes" / "step8_symmetry_control.json"
STEPS = ROOT / "output" / "step8"
MIN_RATIO = 0.999
PAD_STEP, PAD_TOL = 120.0, 0.1


def load(path=LIVE):
    assert path.exists(), f"MISSING {path.name} (run freecadcmd tests/probes/probe_step8_symmetry.py)"
    d = json.loads(path.read_text(encoding="utf-8"))
    assert d.get("sentinel") == "SYM_OK", "symmetry probe did not finish"
    return d


def pair_errors(d):
    """SY-1: non-exempt pairs whose common volume share is under MIN_RATIO, or that have no twin or no measurement."""
    out = []
    for r in d["pairs"]:
        if r["exempt"]:
            continue
        if r["ratio"] is None:
            out.append(f"{r['id']}: no measurement against {r['twin']} ({r.get('error', 'twin missing')})")
        elif r["ratio"] < MIN_RATIO:
            out.append(f"{r['id']}: rotated onto {r['twin']} shares {r['ratio']:.4f} of the volume")
    return out


def pad_errors(d):
    """SY-2: pad azimuths 120 +- 0.1 apart (cyclic)."""
    az = d["pad_azimuths"]
    if sorted(az) != ["a", "b", "c"]:
        return ["a descent pad is missing"]
    v = sorted(az.values())
    gaps = [v[1] - v[0], v[2] - v[1], 360.0 - v[2] + v[0]]
    return [f"pad azimuths {az}: gap {g:.3f}" for g in gaps if abs(g - PAD_STEP) > PAD_TOL]


def stale_errors(d, step_dir=STEPS):
    newest = max((p.stat().st_mtime for p in step_dir.glob("*.step") if p.stem != "jig_assembly"), default=0.0)
    return [] if d["run_started_epoch"] >= newest else ["probe older than a STEP"]


def _row(i, x, ratio, exempt=None):
    return {"id": i, "leg": x, "twin": i, "family": i, "exempt": exempt, "ratio": ratio}


# ------------------------------------------------------------------ live rows
def _families():
    return sorted({(r["family"], r["leg"]) for r in load()["pairs"] if not r["exempt"]})


@H.label("discriminator", 8)
@pytest.mark.parametrize("fam,leg", _families() if LIVE.exists() else [("MISSING", "a")])
def test_SY1_leg_is_a_rotated_copy_of_leg_b(fam, leg):
    d = load()
    errs = [e for e, r in ((e, r) for r in d["pairs"] for e in pair_errors({"pairs": [r]})) if r["family"] == fam and r["leg"] == leg]
    assert not errs, "; ".join(errs)


@H.label("discriminator", 8)
def test_SY1_all_pairs():
    assert not pair_errors(load())


@H.label("discriminator", 8)
def test_SY2_pads_120_apart():
    assert not pad_errors(load())


@H.label("discriminator", 8)
def test_SY3_probe_fresh_and_covering():
    d = load()
    assert not stale_errors(d)
    legs = {(r["family"], r["leg"]) for r in d["pairs"]}
    for fam in ("descent_arm_X", "descent_pad_X", "descent_post_X", "cleat_block_X", "loadcell_seat_X", "loadcell_carrier_X", "anchor_block_X", "bottom_bracket_X",
                "top_guide_X", "column_X", "head_cleat_X_0", "foot_saddle_X"):
        assert (fam, "a") in legs and (fam, "c") in legs, f"probe has no a and c pair of {fam}"
    assert all(r["exempt"] for r in d["pairs"] if r["id"].startswith("foot_saddle_"))


@H.label("discriminator", 8)
def test_SY4_side_tables_equal_on_every_leg():
    from build_parts import step8col as C
    for name in ("SIDE_SEAT", "SIDE_CARRIER", "SIDE_ARM", "ARM_SIDE", "SIDE_SWITCH"):
        t = getattr(C, name)
        assert len(set(t.values())) == 1, f"{name} differs between legs: {t}"


# ------------------------------------------------------------------ controls
@H.label("invariant", 4)
def test_SY1_control_today_layout_fires():
    d = load(CONTROL)
    errs = pair_errors(d)
    assert len(errs) >= 30, f"the layout before DN 63 (z) must fail on 30 or more instances, got {len(errs)}"
    assert any(e.startswith("descent_arm_a") for e in errs) and any(e.startswith("top_guide_c") for e in errs)


@H.label("invariant", 4)
def test_SY2_control_today_pads_fire():
    d = load(CONTROL)
    assert d["pad_azimuths"]["a"] == pytest.approx(176.0, abs=0.01) and pad_errors(d)


@H.label("invariant", 4)
def test_SY1_control_planted_values():
    assert pair_errors({"pairs": [_row("p_a", "a", 0.99)]})
    assert pair_errors({"pairs": [_row("p_a", "a", None)]})
    assert not pair_errors({"pairs": [_row("p_a", "a", 1.0)]})
    assert not pair_errors({"pairs": [_row("foot_saddle_a", "a", 0.2, exempt="T base")]})


@H.label("invariant", 4)
def test_SY2_control_planted_pads():
    assert not pad_errors({"pad_azimuths": {"a": 124.0, "b": 4.0, "c": 244.0}})
    assert pad_errors({"pad_azimuths": {"a": 176.0, "b": 4.0, "c": 296.0}})
    assert pad_errors({"pad_azimuths": {"a": 124.0, "b": 4.0}})


@H.label("invariant", 4)
def test_SY3_control_stale_fires(tmp_path):
    (tmp_path / "x.step").write_text("x")
    assert stale_errors({"run_started_epoch": 0.0}, tmp_path)
    assert not stale_errors({"run_started_epoch": 1e12}, tmp_path)
