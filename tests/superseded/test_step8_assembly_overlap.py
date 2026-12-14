"""Step 8.75.18 assembly solid-overlap suite (Loftsman F-4). Pure python on results/probes/step8_assembly_overlap.json, written by
tests/probes/probe_step8_assembly_overlap.py under freecadcmd (read-only on output/step8/jig_assembly.FCStd): every App::Link at the start pose, bounding-box
prefilter, Shape.common volume of every pair whose boxes meet, every pair at 0.01 mm3 or more recorded.

Rows
AO-1 the probe holds every link of the assembly (the instance count of parts_cache/step8, 265) and no link without a shape
AO-2 no pair overlaps by overlap_rules.TOL (1 mm3) or more unless it is in EXPLAINED (tests/probes/assembly_overlap_rules.py): each explained pair names the expected
     volume and is held to +-0.5 % of it; a pair at TOL or more that is not listed, or listed and outside its band, fails; a failed boolean (None volume) fails
AO-3 every explained pair is still measured (a listed pair that no longer overlaps is a stale entry and fails)
AO-4 the probe file is not older than output/step8/jig_assembly.FCStd
Controls (Key Principle 9): the live record is the zero; one link moved 1 mm (the probe's `control` section, one entry set per link that takes part in a pair of TOL or
more) fires AO-2 or AO-3 for every such link; a planted unexplained pair of 5 mm3 fires AO-2; an explained pair at +1 % fires and at +0.4 % passes; a missing link fires AO-1;
a stale probe fires AO-4."""
import copy
import json
import os
import pathlib
import sys

import pytest

import cad_helpers as H
from build_parts import common

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "probes"))
from overlap_rules import TOL  # noqa: E402
from assembly_overlap_rules import BAND, EXPLAINED  # noqa: E402

ROOT = common.ROOT
PROBE = pathlib.Path(os.environ["STEP8_ASM_OVERLAP_PROBE"]) if os.environ.get("STEP8_ASM_OVERLAP_PROBE") else ROOT / "results" / "probes" / "step8_assembly_overlap.json"
FCSTD = ROOT / "output" / "step8" / "jig_assembly.FCStd"
META = ROOT / "parts_cache" / "step8"
SENTINEL = "ASM_OVERLAP_OK"


def load(path=PROBE):
    assert path.exists(), f"MISSING {path.name} (run freecadcmd tests/probes/probe_step8_assembly_overlap.py)"
    d = json.loads(path.read_text(encoding="utf-8"))
    assert d.get("sentinel") == SENTINEL, "assembly overlap probe did not finish"
    return d


def expected_links():
    return sum(len(json.loads(p.read_text(encoding="utf-8")).get("instances", [])) for p in META.glob("*.json"))


def key(a, b):
    return tuple(sorted((a, b)))


def link_errors(d, n_expected):
    out = []
    if d["links"] != n_expected:
        out.append(f"the probe holds {d['links']} links, the instance records hold {n_expected}")
    out += [f"link {k}: no shape behind the link" for k in d.get("empty_links", [])]
    return out


def overlap_errors(pairs):
    """AO-2: pairs is a list of {a, b, overlap_mm3}; returns one message per pair that is unexplained or outside its band."""
    out = []
    for r in pairs:
        v, k = r["overlap_mm3"], key(r["a"], r["b"])
        if v is None:
            out.append(f"{k[0]} | {k[1]}: boolean failed ({r.get('error', '')})")
        elif k in EXPLAINED:
            want = EXPLAINED[k][0]
            if abs(v - want) > BAND * want:
                out.append(f"{k[0]} | {k[1]}: {v:.3f} mm3 against the explained {want:.3f} (band +-{BAND * 100:.1f} %)")
        elif v >= TOL:
            out.append(f"{k[0]} | {k[1]}: {v:.3f} mm3 solid overlap, not an explained pair")
    return out


def stale_entry_errors(pairs):
    have = {key(r["a"], r["b"]) for r in pairs if r["overlap_mm3"] is not None}
    return [f"{a} | {b}: explained pair is not measured any more (remove it from EXPLAINED)" for (a, b) in sorted(EXPLAINED) if (a, b) not in have]


def stale_errors(path=PROBE):
    return [] if path.stat().st_mtime >= FCSTD.stat().st_mtime else [f"{path.name} older than jig_assembly.FCStd"]


def _fail(errs):
    assert not errs, f"{errs[0]} (+{len(errs) - 1} more)" if len(errs) > 1 else errs[0]


@H.label("discriminator", 8)
def test_AO1_every_link_has_a_shape():
    _fail(link_errors(load(), expected_links()))


@H.label("discriminator", 8)
def test_AO2_no_unexplained_assembly_overlap():
    d = load()
    errs = overlap_errors(d["pairs"])
    assert not errs, "; ".join(errs[:8]) + (f" (+{len(errs) - 8} more)" if len(errs) > 8 else "")


@H.label("discriminator", 8)
def test_AO3_explained_pairs_are_still_measured():
    _fail(stale_entry_errors(load()["pairs"]))


@H.label("discriminator", 8)
def test_AO4_probe_not_older_than_the_assembly():
    _fail(stale_errors())


def pad_overlap_errors(v, lo, hi):
    """Wing nut pad: the washer|wingnut common volume lies in [nut.pad_overlap_min, nut.pad_overlap_max] (class P, params nut.retention)."""
    if v is None:
        return ["washer|wingnut overlap not measured"]
    return [] if lo <= v <= hi else [f"washer|wingnut overlap {v} mm3 outside nut.pad_overlap_min {lo} to nut.pad_overlap_max {hi}"]


@H.label("discriminator", 8)
def test_AO5_wingnut_pad_overlap_within_params_min_and_max():
    nut = common.load_params()["nut"]
    v = next((p["overlap_mm3"] for p in load()["pairs"] if key(p["a"], p["b"]) == ("washer", "wingnut")), None)
    _fail(pad_overlap_errors(v, nut["pad_overlap_min"]["value"], nut["pad_overlap_max"]["value"]))


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO5_pad_overlap_predicate_zero_and_known_bad():
    assert not pad_overlap_errors(1.327, 1.3, 1.36)                                      # the built value passes (DN 63 (y) 2)
    assert not pad_overlap_errors(1.3, 1.3, 1.36) and not pad_overlap_errors(1.36, 1.3, 1.36)
    assert pad_overlap_errors(1.29, 1.3, 1.36) and pad_overlap_errors(1.37, 1.3, 1.36)   # a missing pad (2 of 3 = 0.885) or an extra interference fires
    assert pad_overlap_errors(0.885, 1.3, 1.36) and pad_overlap_errors(2.40, 1.3, 1.36) and pad_overlap_errors(None, 1.3, 1.36)


# ---------------------------------------------------------------- controls
def _moved_links():
    d = load()
    return sorted({c["moved"] for c in d.get("control", [])} | set(_involved(d)))


def _involved(d):
    return sorted({n for p in d["pairs"] if p["overlap_mm3"] is None or p["overlap_mm3"] >= TOL for n in (p["a"], p["b"])})


def _with_move(d, moved):
    """The pair list with the pairs of `moved` replaced by the probe's measurement after moving that link 1 mm."""
    keep = [p for p in d["pairs"] if moved not in (p["a"], p["b"])]
    return keep + [{"a": c["a"], "b": c["b"], "overlap_mm3": c["overlap_mm3"], "error": c.get("error")} for c in d.get("control", []) if c["moved"] == moved]


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO_zero_record_has_a_control_section_for_every_involved_link():
    d = load()
    have = {c["moved"] for c in d.get("control", [])}
    miss = [n for n in _involved(d) if n not in have]
    assert not miss or all(any(n in key(p["a"], p["b"]) and p["overlap_mm3"] is not None and p["overlap_mm3"] < TOL for p in d["pairs"]) for n in miss), miss


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO_one_link_moved_1mm_fires():
    """Every link of an explained pair, moved 1 mm, leaves its band (AO-2) or drops the pair (AO-3); every link of an unexplained pair is covered by the same check."""
    d = load()
    movers = sorted({n for k in EXPLAINED for n in k})
    if not movers:
        pytest.skip("no explained pair on this assembly: the planted-pair controls below carry the proof")
    unfired = []
    for n in movers:
        pairs = _with_move(d, n)
        if not (overlap_errors(pairs) or stale_entry_errors(pairs)):
            unfired.append(n)
    assert not unfired, f"moving {unfired[:5]} by 1 mm does not fire AO-2 or AO-3"


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO_planted_unexplained_pair_fires_and_zero_pair_passes():
    base = [{"a": "zz_a", "b": "zz_b", "overlap_mm3": 0.5}]
    assert not overlap_errors(base)
    assert overlap_errors(base + [{"a": "zz_a", "b": "zz_c", "overlap_mm3": 5.0}])
    assert overlap_errors([{"a": "zz_a", "b": "zz_c", "overlap_mm3": None, "error": "x"}])


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO_explained_pair_band(monkeypatch):
    monkeypatch.setitem(EXPLAINED, ("zz_a", "zz_b"), (100.0, "planted"))
    assert not overlap_errors([{"a": "zz_b", "b": "zz_a", "overlap_mm3": 100.4}])
    assert overlap_errors([{"a": "zz_a", "b": "zz_b", "overlap_mm3": 101.0}])
    assert overlap_errors([{"a": "zz_a", "b": "zz_b", "overlap_mm3": 99.0}])
    assert stale_entry_errors([]) and not stale_entry_errors([{"a": "zz_a", "b": "zz_b", "overlap_mm3": 100.0}] + [{"a": a, "b": b, "overlap_mm3": 1.0} for a, b in EXPLAINED if (a, b) != ("zz_a", "zz_b")])


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO_missing_link_and_empty_link_fire():
    d = copy.deepcopy(load())
    assert not link_errors(d, d["links"])
    assert link_errors(d, d["links"] + 1)
    d["empty_links"] = ["x_1"]
    assert link_errors(d, d["links"])


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_AO_stale_probe_fires(tmp_path):
    p = tmp_path / "p.json"
    p.write_text("{}")
    os.utime(p, (FCSTD.stat().st_mtime - 100, FCSTD.stat().st_mtime - 100))
    assert stale_errors(p)
    os.utime(p, (FCSTD.stat().st_mtime + 100, FCSTD.stat().st_mtime + 100))
    assert not stale_errors(p)
