"""Plan row Y-09: each value of the Echo Site Registry (research/sean/gameplan.md) equals its authority leaf in params.yaml (within the printed decimals),
and each params key the registry names exists. RETIRED rows are skipped. The pin list maps a registry text (bold value with its label) to a params key;
reducer 'first' reads element 0 of a list leaf, 'len' its length, 'all' requires every element to equal the value.
Controls: the live registry is the zero (it includes the g_min 10, sf_min 2.0 and datum A 81.05 rows); known-bad: the stale values of the Corrections table
substituted back into a copy, and a copy with one more value changed, each fire."""
import pathlib
import re

import pytest

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
GAMEPLAN = ROOT / "research" / "sean" / "gameplan.md"

PINS = [
    ("jig.datum_a_above_floor", "Datum A **81.05**", None), ("layout.g_min", "g_min **10**", None), ("rating.sf_min", "sf_min **2.0**", None),
    ("frame_upper.radius", "Columns **R 311**", None), ("frame_upper.column_length", "whole 30-6060 **1540**", None),
    ("tower.height_total", "tower total **299.0**", None), ("tower.skirt", "skirt **17.5**", "first"),
    ("frame_upper.tie_plate_r_in", "Tie ring **r 290 to 347**", None),
    ("jackscrew.pitch_radius", "Jack screws **r 205**", None), ("jackscrew.bar_length", "bar **841.72**", None),
    ("jackscrew.anchor_z", "`anchor_z` **1037.94**", None), ("guide.stroke", "Travel **630.16**", None), ("upper.park_stroke", "Travel **630.16**", None),
    ("core.length_capture", "capture **500**", None), ("link.radius", "at **r 150**", None), ("link.length", "gap **742**", None),
    ("link.pipe_cut_length", "pipe cut **722.0**", None), ("w.moving_mass", "W **63.668 kg**", None), ("stop.rated_load", "N5 **1832.41 N**", None),
    ("liftload.f_stall_up", "stall up **402.61 N**", None), ("icd.column_foot_moment", "moment **282.5 N m**", None),
    ("base.t_crossbar", "crossbar **952**", "first"), ("base.t_stem", "stem **644**", "first"), ("base.plywood_bolts", "**42** x M6 x 25", "len"),
    ("base.plywood_rot", "(`base.plywood_rot` 0.0)", None), ("thread.major", "thread major **178.4976**", None), ("collet.length", "Collet **L 112**", "all"),
    ("upper.park_z", "Park **953.00**", None), ("install.hook_height_min", "Hook height >= **3154.96**", None),
    ("guide.ring_bracket_offset", "ring offset **55.7**", None), ("guide.stab_stand_offset", "stand offset **200**", None),
    ("liftmotor.holding_torque", "holding **0.59 N m**", None), ("liftmotor.rear_keepout", "rear keep-out **95**", None),
    ("printed.envelope_max", "**300** per axis", None), ("guide.capture_margin", "room **505.00**", "margin"),
]


def registry_rows(text):
    sec = text.split("## Echo Site Registry")[1].split("\n---")[0]
    rows = [ln for ln in sec.split("\n") if ln.startswith("| ") and not ln.startswith("| Value") and not ln.startswith("|---")]
    return [r for r in rows if not r.rstrip().endswith("RETIRED |") and "RETIRED:" not in r]


def leaf(params, key):
    a, b = key.split(".")
    return params[a][b]["value"]


def decimals(txt):
    num = re.search(r"-?\d+(?:\.(\d+))?", txt)
    return float(num.group(0)), len(num.group(1) or "")


def y09_problems(text, params):
    rows = registry_rows(text)
    probs = []
    for key, snippet, red in PINS:
        hit = [r for r in rows if snippet in r]
        if not hit:
            probs.append(f"{key}: registry text '{snippet}' absent")
            continue
        try:
            v = leaf(params, key)
        except KeyError:
            probs.append(f"{key}: no such leaf in params.yaml")
            continue
        if red == "margin":
            v = v + params["core"]["length_capture"]["value"]
        elif red == "first":
            v = v[0]
        elif red == "len":
            v = len(v)
        vals = v if red == "all" else [v]
        b = re.search(r"\*\*([^*]*)\*\*", snippet)
        shown, nd = decimals(b.group(1).replace("R ", "").replace("r ", "").replace("L ", "") if b else snippet.split("`")[-1])
        if any(abs(x - shown) > 0.5 * 10 ** -nd for x in vals):
            probs.append(f"{key}: registry {shown}, params {vals}")
    for r in rows:
        auth = r.split("|")[2] if r.count("|") >= 4 else ""
        for k in re.findall(r"(?<!no )`([a-z_0-9]+\.[a-z_0-9]+)`", auth):
            sec, name = k.split(".")
            if sec in params and isinstance(params[sec], dict) and name not in params[sec]:
                probs.append(f"{k}: named in the registry, absent from params.yaml")
    return probs


def _text():
    return GAMEPLAN.read_text(encoding="utf-8")


@H.label("discriminator", 8)
def test_Y09_registry_rows_equal_their_params_authority():
    assert y09_problems(_text(), common.load_params()) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_Y09_zero_rows_match():
    t = _text()
    rows = registry_rows(t)
    for snip in ("g_min **10**", "sf_min **2.0**", "Datum A **81.05**"):
        assert any(snip in r for r in rows)
    assert y09_problems(t, common.load_params()) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("old,new,key", [
    ("bar **841.72**", "bar **831.56**", "jackscrew.bar_length"),
    ("Columns **R 311**", "Columns **R 290**", "frame_upper.radius"),
    ("N5 **1832.41 N**", "N5 **1852.90 N**", "stop.rated_load"),
    ("moment **282.5 N m**", "moment **255.3 N m**", "icd.column_foot_moment"),
    ("Collet **L 112**", "Collet **L 96**", "collet.length"),
    ("Hook height >= **3154.96**", "Hook height >= **3316.86**", "install.hook_height_min"),
    ("g_min **10**", "g_min **11**", "layout.g_min"),
])
def test_control_Y09_stale_or_changed_value_fires(old, new, key):
    t = _text()
    assert old in t
    p = y09_problems(t.replace(old, new, 1), common.load_params())
    assert any(x.startswith(key + ":") for x in p), p


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_Y09_named_key_missing_from_params_fires():
    t = _text().replace("`guide.stroke`, `upper.park_stroke` 630.16", "`guide.stroke`, `" + "upper." + "no_such_key` 630.16", 1)
    assert any(("upper." + "no_such_key") in x for x in y09_problems(t, common.load_params()))
