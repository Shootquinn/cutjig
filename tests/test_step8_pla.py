"""DN 63 (ab) suite: every printed part on Sean's side is Prusament PLA (Quinn's PLA-default direction, research/quinn/gameplan.md current-step line, 2026-12-11; Sean
2026-12-11 "Ours too"). Plan rows R-20, K-22, Y-30 (research/sean/jig_test_plan.md). Pure python on params.yaml, parts_cache/step8, results/step8_ratings.json, release/*.md and
the source text of the rating and release modules. Each check is a function of its inputs, so the controls run it on a good value (zero) and on a planted bad value
(known-bad). Red first: written against the CF-PC build; it fails there on the missing printed_pla block, the CF-PC make texts, the CF-PC rating keys and the CF-PC BOM cells.
Quinn's te_ parts (CF-PC gears and support boxes) are out of scope and untouched."""
import json

import pytest
import re

from build_parts import common

pytestmark = [pytest.mark.discriminator, pytest.mark.green_at_8]

ROOT = common.ROOT
CACHE = ROOT / "parts_cache" / "step8"
RATINGS = ROOT / "results" / "step8_ratings.json"
REL = ROOT / "release"
SHEET = "https://www.prusa3d.com/file/808277/prusament-pla-technical-data-sheet.pdf"
QUINN_TOP_RING = ("top_ring_bridge", "top_ring_tower", "top_ring_check")     # Quinn's ruling 22 parts, PLA already, not yet on Sean's release
READERS = ("build_parts/step8_ratings.py", "release/gen_release.py", "release/release_check.py", "tests/probes/probe_step8_parts.py", "tests/release_rows_lib.py")
CF_KEYS = re.compile(r"printed\.(yield_xy|yield_z|creep_factor|density|E_xy|E_z|hdt|load_duration_factor|material_grade|k_rot_\w+)")


def P():
    return common.load_params()


def K(key, p=None):
    return common.get(p or P(), key)


def sean_printed_parts():
    out = {}
    for f in sorted(CACHE.glob("*.json")):
        if f.stem.startswith("te_") or f.stem in QUINN_TOP_RING:
            continue
        m = json.loads(f.read_text(encoding="utf-8"))
        if m.get("material") == "printed":
            out[f.stem] = m
    return out


# ------------------------------------------------------------------ Y-30 the PLA keys
def key_errors(p):
    e = []
    try:
        pla = {k: K("printed_pla." + k, p) for k in ("E_xy", "E_z", "yield_xy", "yield_z", "density", "hdt", "creep_factor", "load_duration_factor", "material_grade")}
    except (KeyError, TypeError):
        return ["printed_pla block missing"]
    want = {"E_xy": 2300.0, "yield_xy": 51.0, "yield_z": 17.0, "density": 1240, "hdt": 55.0}
    for k, v in want.items():
        if abs(pla[k] - v) > 1e-9:
            e.append(f"printed_pla.{k} {pla[k]} against the sheet row {v}")
    ratio = K("printed.E_z", p) / K("printed.E_xy", p)
    if abs(pla["E_z"] / pla["E_xy"] - ratio) > 0.001:
        e.append(f"printed_pla.E_z / E_xy {pla['E_z'] / pla['E_xy']:.4f} against the CF-PC key ratio {ratio:.4f}")
    if pla["creep_factor"] != 1.0 or pla["load_duration_factor"] != 1.0:
        e.append("PLA creep and load duration factors must be 1.0 (Sean, DN 63 (aa): no long-term creep factor)")
    if "PLA" not in str(pla["material_grade"]):
        e.append(f"material_grade {pla['material_grade']!r} is not a PLA grade")
    lf = p["printed_pla"]
    for k in ("E_xy", "yield_xy", "yield_z", "density", "hdt"):
        if lf[k]["status"] != "DECLARED" or SHEET not in lf[k]["source"]:
            e.append(f"printed_pla.{k}: DECLARED with the sheet URL expected")
    if lf["E_z"]["status"] != "ASSUMED":
        e.append("printed_pla.E_z has no Z row on the sheet and must be ASSUMED")
    if K("printed.design_temperature", p) > pla["hdt"] - 20.0:
        e.append(f"design temperature {K('printed.design_temperature', p)} C is within 20 C of the PLA HDT {pla['hdt']} C")
    return e


def test_Y30_pla_keys_come_from_the_sheet():
    e = key_errors(P())
    assert not e, e


def test_control_Y30_zero_and_known_bad():
    p = P()
    assert key_errors(p) == []
    import copy
    q = copy.deepcopy(p)
    del q["printed_pla"]
    assert key_errors(q) == ["printed_pla block missing"]
    q = copy.deepcopy(p)
    q["printed_pla"]["yield_xy"]["value"] = 45.0                     # the CF-PC number
    assert any("yield_xy" in x for x in key_errors(q))
    q = copy.deepcopy(p)
    q["printed_pla"]["E_z"]["status"] = "DECLARED"
    assert any("E_z" in x for x in key_errors(q))
    q = copy.deepcopy(p)
    q["printed"]["design_temperature"]["value"] = 40.0
    assert any("design temperature" in x for x in key_errors(q))


def test_Y30_cfpc_keys_stay_for_quinns_gears():
    p = P()
    assert K("printed.density", p) == 1250 and "PC Blend" in K("printed.material_grade", p)
    assert K("printed.yield_xy", p) == 45.0 and K("printed.creep_factor", p) == 0.8


# ------------------------------------------------------------------ R-20 ratings read PLA
def reader_errors(texts):
    e = []
    for name, t in texts.items():
        for m in CF_KEYS.finditer(t):
            e.append(f"{name}: reads CF-PC key {m.group(0)}")
    return e


def test_R20_ratings_and_release_read_the_pla_keys():
    texts = {n: (ROOT / n).read_text(encoding="utf-8") for n in READERS}
    assert not reader_errors(texts), reader_errors(texts)[:3]


def test_control_R20_zero_and_known_bad():
    texts = {n: (ROOT / n).read_text(encoding="utf-8") for n in READERS}
    assert reader_errors(texts) == []
    assert reader_errors({"x.py": 'yxy = g("printed.yield_xy")'}) == ['x.py: reads CF-PC key printed.yield_xy']
    assert reader_errors({"x.py": 'g("printed_pla.yield_xy")'}) == []


def rating_errors(r, p):
    e = []
    sf_min = K("rating.sf_min", p)
    for rid, v in r.items():
        if rid.startswith("_") or v.get("sf") is None or v.get("status") == "NAMED_EXCEPTION":
            continue
        if v["sf"] < sf_min:
            e.append(f"{rid}: SF {v['sf']} under {sf_min}")
    for rid in ("saddle_hold_x", "saddle_hold_y"):
        b = r.get(rid, {}).get("basis", "")
        want = "printed_pla.yield_xy %.0f, yield_z %.0f" % (K("printed_pla.yield_xy", p), K("printed_pla.yield_z", p))
        if want not in b:
            e.append(f"{rid}: basis does not name '{want}'")
    return e


def test_R20_ratings_rerun_on_pla_all_reach_sf_min():
    r = json.loads(RATINGS.read_text(encoding="utf-8"))
    e = rating_errors(r, P())
    assert not e, e


def test_control_R20_rating_zero_and_known_bad():
    p = P()
    r = json.loads(RATINGS.read_text(encoding="utf-8"))
    assert rating_errors(r, p) == []
    bad = json.loads(json.dumps(r))
    bad["column_foot"]["sf"] = 1.9
    assert any("column_foot" in x for x in rating_errors(bad, p))
    bad = json.loads(json.dumps(r))
    bad["saddle_hold_x"]["basis"] = bad["saddle_hold_x"]["basis"].replace("printed_pla.yield_xy 51", "printed.yield_xy 45")
    assert any("saddle_hold_x" in x for x in rating_errors(bad, p))


# ------------------------------------------------------------------ K-22 material of each printed part and the BOM
def part_errors(parts):
    e = []
    if len(parts) < 12:
        e.append(f"only {len(parts)} Sean-side printed parts found")
    for stem, m in parts.items():
        mk = str(m.get("make", ""))
        if "PLA" not in mk or "CF-PC" in mk:
            e.append(f"{stem}: make {mk!r} is not PLA")
    return e


def test_K22_every_sean_side_printed_part_is_pla():
    e = part_errors(sean_printed_parts())
    assert not e, e[:3]


def test_control_K22_parts_zero_and_known_bad():
    parts = sean_printed_parts()
    assert part_errors(parts) == []
    bad = dict(parts, tower=dict(parts["tower"], make="printed CF-PC, one per column"))
    assert any("tower" in x for x in part_errors(bad))
    assert any("only" in x for x in part_errors({"tower": parts["tower"]}))


def bom_errors(bom, plist, p):
    e = []
    rows = [ln for ln in bom.split("\n") if re.match(r"\|\s*\w+\s*\|\s*\w+\s*\|\s*printed\s*\|", ln)]
    if len(rows) < 12:
        e.append(f"bom.md has {len(rows)} printed rows")
    for ln in rows:
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if c[4] != K("printed_pla.material_grade", p):
            e.append(f"bom.md {c[0]}: filament cell {c[4]!r}")
    fil = [ln for ln in bom.split("\n") if ln.startswith("| Filament ")]
    if len(fil) != 1 or "Prusament PLA" not in fil[0] or "PC Blend" in fil[0]:
        e.append("bom.md Filament line is not Prusament PLA")
    if "solid PLA mass at %g kg/m3" % K("printed_pla.density", p) not in plist:
        e.append("print_list.md mass line does not name the PLA density")
    if "CF-PC" in plist:
        e.append("print_list.md names CF-PC")
    return e


def test_K22_bom_filament_line_and_print_list_are_pla():
    e = bom_errors((REL / "bom.md").read_text(encoding="utf-8"), (REL / "print_list.md").read_text(encoding="utf-8"), P())
    assert not e, e[:3]


def test_control_K22_bom_zero_and_known_bad():
    p = P()
    bom = (REL / "bom.md").read_text(encoding="utf-8")
    pl = (REL / "print_list.md").read_text(encoding="utf-8")
    assert bom_errors(bom, pl, p) == []
    assert bom_errors(bom.replace("| Filament | Prusament PLA", "| Filament | Prusament PC Blend Carbon Fiber"), pl, p)
    assert bom_errors(bom, pl.replace("solid PLA mass at 1240", "solid CF-PC mass at 1250"), p)
    assert bom_errors(bom.replace("| tower | tower | printed | 3 | Prusament PLA", "| tower | tower | printed | 3 | CF-PC"), pl, p)
