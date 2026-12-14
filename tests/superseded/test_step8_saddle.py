"""DN 63 (aa) suite: the stand saddle (two printed halves with hand-slid bars) that replaces the stand floor bolts. Plan rows G-36 to G-39, R-17 to R-19, P-14, K-20, K-21, O-30
(research/sean/jig_test_plan.md); design: research/sean/cr_scratch/step8.75_designer_saddle2.md. Pure python on parts_cache/step8, results/probes/step8_parts.json,
results/step8_ratings.json, results/step8_print_time.json, release/*.md and params.yaml. Every check is a function of its inputs, so each control runs it on a good
value (zero) and on a planted bad value (known-bad). Red first: written before build_parts/stand_saddle.py existed."""
import copy
import json
import math
import re

import pytest

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
CACHE = ROOT / "parts_cache" / "step8"
PROBE = ROOT / "results" / "probes" / "step8_parts.json"
RATINGS = ROOT / "results" / "step8_ratings.json"
PRINT_TIME = ROOT / "results" / "step8_print_time.json"
REL = ROOT / "release"
SADDLE_PARTS = {"stand_saddle": ("stand_saddle_plus", "stand_saddle_minus"), "saddle_bar": ("saddle_bar_plus", "saddle_bar_minus")}
STEM_HALF = 30.0       # mm, half of the 60 mm 30-6060 stem section (DECLARED)


def P():
    return common.load_params()


def K(key, p=None):
    try:
        return common.get(p or P(), key)
    except KeyError:
        raise AssertionError(f"MISSING: params key {key}")


def meta(part):
    f = CACHE / f"{part}.json"
    assert f.exists(), f"part {part}: MISSING record {f.relative_to(ROOT)}"
    return json.loads(f.read_text(encoding="utf-8"))


def probe():
    assert PROBE.exists(), f"MISSING {PROBE.relative_to(ROOT)}"
    return json.loads(PROBE.read_text(encoding="utf-8"))


def fail_first(errs):
    assert not errs, errs[0] if len(errs) == 1 else f"{errs[0]} (+{len(errs) - 1} more)"


# ------------------------------------------------------------------ G-36 parts
def part_errors(m_half, m_bar, p, envelope=300.0, probe_inst=None):
    e = []
    for part, m in (("stand_saddle", m_half), ("saddle_bar", m_bar)):
        ids = tuple(i["id"] for i in m.get("instances", []))
        if ids != SADDLE_PARTS[part]:
            e.append(f"{part}: instances {ids} against {SADDLE_PARTS[part]}")
            continue
        if m.get("material") != "printed":
            e.append(f"{part}: material {m.get('material')!r}, printed expected")
        for i in m["instances"]:
            if not i["valid"] or i["solids"] != 1:
                e.append(f"{i['id']}: valid {i['valid']}, solids {i['solids']}")
    if e:
        return e
    hp, hn = m_half["instances"]
    bp, bn = m_bar["instances"]
    px, py, pdia, pz0, pz1 = K("saddle.peg", p)
    rib_top = K("saddle.rib_xz", p)[0][1]
    peg_v = math.pi * (pdia / 2.0) ** 2 * (pz1 - rib_top)
    if abs((hp["volume_mm3"] - hn["volume_mm3"]) - peg_v) > 1.0:
        e.append(f"stand_saddle: plus less minus volume {hp['volume_mm3'] - hn['volume_mm3']:.2f} mm3 against the key peg {peg_v:.2f} mm3")
    if abs(bp["volume_mm3"] - bn["volume_mm3"]) > 0.01:
        e.append(f"saddle_bar: the two bars differ in volume ({bp['volume_mm3']} and {bn['volume_mm3']})")
    mirrored = [-hp["bbox"][3], hp["bbox"][1], hp["bbox"][2], -hp["bbox"][0], hp["bbox"][4], hp["bbox"][5]]
    if max(abs(a - b) for a, b in zip(mirrored, hn["bbox"])) > 0.01:
        e.append(f"stand_saddle: minus bbox {hn['bbox']} is not the x mirror {mirrored} of the plus bbox")
    if not (50000.0 < hp["volume_mm3"] < 56000.0):
        e.append(f"stand_saddle: plus volume {hp['volume_mm3']} outside the designer's 53.4 cm3 band")
    for iid in SADDLE_PARTS["stand_saddle"] + SADDLE_PARTS["saddle_bar"]:
        pb = (probe_inst or {}).get(iid, {}).get("print_bbox")
        if pb is None:
            e.append(f"{iid}: ABSENT FEATURE print_bbox in the probe")
        elif max(pb) > envelope:
            e.append(f"{iid}: print bbox {pb} over printed.envelope_max {envelope:g}")
    for part in SADDLE_PARTS:
        for ext in ("step", "FCStd"):
            f = (ROOT / "output" / "step8" / f"{part}.step") if ext == "step" else (CACHE / f"{part}.FCStd")
            if not f.exists() or f.stat().st_size == 0:
                e.append(f"{part}: MISSING {f.relative_to(ROOT)}")
    return e


@H.label("discriminator", 8)
def test_G36_saddle_parts_are_built_valid_and_mirrored():
    fail_first(part_errors(meta("stand_saddle"), meta("saddle_bar"), P(), K("printed.envelope_max"), probe()["instances"]))


@H.label("invariant", 4)
def test_control_G36_zero_and_known_bad():
    p = P()
    mh, mb = copy.deepcopy(meta("stand_saddle")), copy.deepcopy(meta("saddle_bar"))
    inst = {i: {"print_bbox": [100.0, 100.0, 100.0]} for ids in SADDLE_PARTS.values() for i in ids}
    assert not [x for x in part_errors(mh, mb, p, 300.0, inst) if "MISSING" not in x], "zero"
    bad = copy.deepcopy(mh)
    bad["instances"][0]["volume_mm3"] = bad["instances"][1]["volume_mm3"]            # peg removed from the plus record
    assert any("key peg" in x for x in part_errors(bad, mb, p, 300.0, inst))
    bad = copy.deepcopy(mb)
    bad["instances"][1]["volume_mm3"] *= 1.05
    assert any("differ in volume" in x for x in part_errors(mh, bad, p, 300.0, inst))
    bad = copy.deepcopy(mh)
    bad["instances"][1]["bbox"][0] += 1.0
    assert any("x mirror" in x for x in part_errors(bad, mb, p, 300.0, inst))
    big = copy.deepcopy(inst)
    big["stand_saddle_plus"]["print_bbox"] = [301.0, 10.0, 10.0]
    assert any("over printed.envelope_max" in x for x in part_errors(mh, mb, p, 300.0, big))


# ------------------------------------------------------------------ G-37 fit gaps (probe, start pose)
FIT = {  # id: [(neighbour, low, high)]
    "stand_saddle_plus": [("stand_receiver", 0.25, 5.0), ("t_joint_0|t_joint_1", 0.4, 0.6), ("t_stem", 0.0, 0.5)],
    "stand_saddle_minus": [("stand_receiver", 0.25, 5.0), ("t_joint_0|t_joint_1", 0.4, 0.6), ("t_stem", 0.0, 0.5)],
    "saddle_bar_plus": [("stand_receiver", 0.1, 0.2)],
    "saddle_bar_minus": [("stand_receiver", 0.1, 0.2)],
}


def fit_errors(inst, pose="start"):
    e = []
    for iid, rows in FIT.items():
        md = (inst.get(iid) or {}).get("min_dist")
        if md is None:
            e.append(f"{iid}: MISSING from the probe")
            continue
        for other, lo, hi in rows:
            ds = [(md.get(o) or {}).get(pose) for o in other.split("|")]      # "a|b": the nearer of the two (a half faces one corner bracket; the other is across the stem)
            d = None if any(x is None for x in ds) else min(ds)
            if d is None:
                e.append(f"{iid}: no measured distance to {other}")
            elif not lo - 1e-6 <= d <= hi + 1e-6:
                e.append(f"{iid} to {other}: {d:.3f} mm outside {lo} to {hi}")
        for other, row in md.items():
            if row.get(pose) is not None and row[pose] < -1e-6:
                e.append(f"{iid} to {other}: negative distance {row[pose]}")
    return e


@H.label("discriminator", 8)
def test_G37_saddle_fit_gaps_hold():
    fail_first(fit_errors(probe()["instances"]))


@H.label("invariant", 4)
def test_control_G37_zero_and_known_bad():
    good = {"stand_saddle_plus": {"min_dist": {"stand_receiver": {"start": 0.3}, "t_joint_0": {"start": 0.5}, "t_joint_1": {"start": 0.5}, "t_stem": {"start": 0.005}}},
            "stand_saddle_minus": {"min_dist": {"stand_receiver": {"start": 0.3}, "t_joint_0": {"start": 0.5}, "t_joint_1": {"start": 0.5}, "t_stem": {"start": 0.005}}},
            "saddle_bar_plus": {"min_dist": {"stand_receiver": {"start": 0.15}}}, "saddle_bar_minus": {"min_dist": {"stand_receiver": {"start": 0.15}}}}
    assert not fit_errors(good)
    for iid, other, v in (("stand_saddle_plus", "stand_receiver", 0.1), ("stand_saddle_minus", "t_joint_0", 0.2), ("saddle_bar_plus", "stand_receiver", 0.4)):
        bad = copy.deepcopy(good)
        bad[iid]["min_dist"][other]["start"] = v
        assert fit_errors(bad), (iid, other)
    bad = copy.deepcopy(good)
    del bad["saddle_bar_minus"]["min_dist"]["stand_receiver"]
    assert any("no measured distance" in x for x in fit_errors(bad))


# ------------------------------------------------------------------ G-38 key peg and key hole
def key_errors(p, minus_has_peg=False):
    px, py, pdia, pz0, pz1 = K("saddle.peg", p)
    kx, ky, kd, kdep = K("stand.key_hole", p)
    z0 = K("jig.datum_a_above_floor", p)
    e = []
    if math.hypot(px - kx, py - ky) > 0.01:
        e.append(f"key peg at ({px:g}, {py:g}), key hole at ({kx:g}, {ky:g})")
    rad = (kd - pdia) / 2.0
    if not 0.5 <= rad <= 1.0:
        e.append(f"key peg radial clearance {rad:.2f} outside 0.5 to 1.0")
    if (z0 + kdep) - pz1 < 2.0:
        e.append(f"key peg top {pz1:g} is {(z0 + kdep) - pz1:.2f} under the hole top {z0 + kdep:g}, 2.0 needed")
    if pz0 > K("saddle.rib_xz", p)[0][1]:
        e.append("key peg starts above the rib top: it is not fused to the half")
    if minus_has_peg:
        e.append("the minus half carries a key peg: only the +x half has one")
    return e


@H.label("discriminator", 8)
def test_G38_key_peg_fits_the_key_hole():
    p = P()
    fail_first(key_errors(p))
    hp, hn = meta("stand_saddle")["instances"]
    assert hp["volume_mm3"] > hn["volume_mm3"], "only the +x half carries the peg"


@H.label("invariant", 4)
def test_control_G38_zero_and_known_bad():
    p = P()
    assert not key_errors(p)
    for key, val, word in (("saddle.peg", [70.3, 10.0, 5.0, 78.5, 84.6], "key peg at"), ("saddle.peg", [70.0, 10.0, 6.4, 78.5, 84.6], "radial clearance"),
                           ("saddle.peg", [70.0, 10.0, 5.0, 78.5, 86.5], "under the hole top")):
        q = copy.deepcopy(p)
        common.leaf(q, key)["value"] = val
        assert any(word in x for x in key_errors(q)), key
    assert any("minus half" in x for x in key_errors(p, minus_has_peg=True))


# ------------------------------------------------------------------ G-39 stand on and off by hand
def onoff_errors(p):
    e = []
    tip, back, hy, z0, z1, _ch = K("saddle.bar", p)
    travel = K("saddle.bar_travel", p)
    rp, arc = K("saddle.plinth_r", p), K("saddle.arc_r", p)
    if tip + travel - rp < 0.5:
        e.append(f"retracted bar tip x {tip + travel:g} clears the plinth r {rp:g} by {tip + travel - rp:.2f}, 0.5 needed")
    if rp - tip < K("saddle.contact_len", p) - 1e-9 or rp - tip < 6.0:
        e.append(f"engaged bar tip x {tip:g} lies {rp - tip:.2f} inside the plinth rim, contact length {K('saddle.contact_len', p):g}, 6 needed")
    if arc - rp < 0.25:
        e.append(f"tower arc r {arc:g} clears the plinth r {rp:g} by {arc - rp:.2f}, 0.25 needed")
    sx0, sx1, sy0, sy1, _sz0, _sz1 = K("saddle.slot", p)
    tx, _td, _th = K("saddle.bar_tap", p)
    d = K("saddle.screw", p)[3]
    if tx - d / 2.0 - sx0 < 0.25 or sx1 - (tx + travel + d / 2.0) < 0.25:
        e.append(f"M4 shank D{d:g} at x {tx:g} to {tx + travel:g} leaves {tx - d / 2.0 - sx0:.2f} and {sx1 - (tx + travel + d / 2.0):.2f} in the roof slot {sx0:g} to {sx1:g}, 0.25 needed")
    if (sy1 - sy0) - d < 0.2:
        e.append(f"roof slot {sy1 - sy0:g} wide against the shank D{d:g}")
    dx0, dx1, _dd, _dh = K("saddle.bar_dimples", p)
    bump = K("saddle.detent_bump", p)[0]
    if abs(dx0 - dx1 - travel) > 1e-9 or abs(bump - dx0) > 1e-9 or abs(bump - (dx1 + travel)) > 1e-9:
        e.append(f"detent: bump x {bump:g}, dimples x {dx0:g} and {dx1:g}, travel {travel:g}: the bump must meet the dimple at both ends")
    return e


@H.label("discriminator", 8)
def test_G39_bars_clear_the_plinth_when_retracted_and_the_screw_stays_in_its_slot():
    fail_first(onoff_errors(P()))


@H.label("invariant", 4)
def test_control_G39_zero_and_known_bad():
    p = P()
    assert not onoff_errors(p)
    for key, val, word in (("saddle.slot", [100.5, 113.0, -2.25, 2.25, 102.0, 109.5], "roof slot"), ("saddle.bar_travel", 5.0, "clears the plinth"),
                           ("saddle.bar_dimples", [108.0, 100.0, 3.4, 0.7], "detent")):
        q = copy.deepcopy(p)
        common.leaf(q, key)["value"] = val
        assert any(word in x for x in onoff_errors(q)), key


# ------------------------------------------------------------------ R-17 retired rating and R-18 saddle SF
RETIRED_KEYS = (("base", "stand_node_bolts", list), ("stand", "bolt_clear", (int, float)), ("stand", "bolt_length", (int, float)))      # DN 63 (aa): VOID text, never a number or a bolt list


def stand_gone_errors(rec, p):
    e = []
    if "stand_bolt_tipping" in rec:
        e.append("results/step8_ratings.json still carries stand_bolt_tipping (the floor bolts are gone, DN 63 (aa))")
    for sec, name, kind in RETIRED_KEYS:
        v = p.get(sec, {}).get(name, {}).get("value")
        if isinstance(v, kind):
            e.append(f"params {sec}.{name} is still live ({v!r}); it is VOID after DN 63 (aa)")
    return e


@H.label("discriminator", 8)
def test_R17_stand_bolt_tipping_and_its_exception_are_gone():
    fail_first(stand_gone_errors(json.loads(RATINGS.read_text(encoding="utf-8")), P()))


@H.label("invariant", 4)
def test_control_R17_zero_and_known_bad():
    p = P()
    rec = json.loads(RATINGS.read_text(encoding="utf-8"))
    assert "stand_bolt_tipping" not in rec or stand_gone_errors(rec, p)         # the live record is the zero once rebuilt; before it the same call is the known-bad
    clean = {k: v for k, v in rec.items() if k != "stand_bolt_tipping"}
    assert not stand_gone_errors(clean, p)
    assert stand_gone_errors(dict(clean, stand_bolt_tipping={"sf": 1.984}), p)
    q = copy.deepcopy(p)
    q["base"]["stand_node_bolts"] = {"value": [[15, 25]], "unit": "mm", "source": "x", "status": "ASSUMED"}
    assert stand_gone_errors(clean, q)
    q = copy.deepcopy(p)
    q["stand"]["bolt_length"] = {"value": 22, "unit": "mm", "source": "x", "status": "ASSUMED"}
    assert stand_gone_errors(clean, q)


def saddle_elements(p):
    """Independent recompute of the saddle element capacities (N of bar force) and the loads: method of the scratch sf2.py, written here from the params leaves."""
    yxy, yz = K("printed_pla.yield_xy", p), K("printed_pla.yield_z", p)
    d0 = K("jig.datum_a_above_floor", p)
    core_top = d0 + K("icd.floor_above_datum_a", p) + K("collet.core_seat_height", p) + max(K("core.length_capture", p), K("core.length_optional", p))
    m = K("stabilizer.lateral_tip_load", p) * (core_top - d0)
    xc, lc = K("saddle.contact_x", p), K("saddle.contact_len", p)
    tip, back, hy, z0, z1, _ = K("saddle.bar", p)
    bw, bt = 2 * hy, z1 - z0
    xg0, xg1 = K("saddle.arc_r", p), K("saddle.tower", p)[1]
    wall = K("saddle.wall_y", p)[1] - K("saddle.wall_y", p)[0]
    n = K("saddle.bolts_per_half", p)
    tn = K("saddle.tnut_pullout", p)
    vsh = 6.0 * K("tnut.neck", p)[2] * K("saddle.tnut_lip_bearing", p)
    k_t = (100.0 - STEM_HALF) / (K("saddle.cheek", p)[5] - K("saddle.bolt_z", p)) / n
    el = {"flange": yz * bw * lc, "bending": yxy * (bw * bt ** 2 / 6.0) / (xg0 - xc), "shear": yxy / math.sqrt(3.0) * bw * bt,
          "roof": yxy * bw * wall * (xg1 - xg0) / (xg1 - xc), "walls": yxy * 2 * wall * 21.0, "rib": yxy * (2 * wall * 34.0 ** 2 / 6.0) / (100.0 - K("saddle.cheek", p)[1]),
          "tnut": tn / k_t, "interaction": 1.0 / (k_t / tn + (1.0 / n) / vsh)}
    la, lb = STEM_HALF + xc, xc - STEM_HALF
    return el, m * la / (la * la + lb * lb), m / (2 * K("saddle.plinth_r", p))


def saddle_sf_errors(rec, p):
    e = []
    sfm = K("rating.sf_min", p)
    el, t_x, t_y = saddle_elements(p)
    cap = min(el.values())
    for rid, load in (("saddle_hold_x", t_x), ("saddle_hold_y", t_y)):
        r = rec.get(rid)
        if not r:
            e.append(f"rating {rid}: MISSING entry")
            continue
        if abs(r["load"] - load) > 0.1:
            e.append(f"rating {rid}: load {r['load']} against the recompute {load:.2f}")
        if abs(r["capacity"] - cap) > 1.0:
            e.append(f"rating {rid}: capacity {r['capacity']} against the recompute {cap:.1f}")
        if r["sf"] < sfm or cap < sfm * load:
            e.append(f"rating {rid}: sf {r['sf']} (recompute {cap / load:.3f}) under rating.sf_min {sfm}")
        if abs(r["sf"] - r["capacity"] / r["load"]) > 0.001:
            e.append(f"rating {rid}: stored sf {r['sf']} against capacity / load")
    tq = rec.get("saddle_torque")
    if not tq or tq["sf"] < sfm:
        e.append("rating saddle_torque: missing or under rating.sf_min")
    return e


@H.label("discriminator", 8)
def test_R18_saddle_sf_recomputes_from_params_and_reaches_sf_min_on_both_axes():
    fail_first(saddle_sf_errors(json.loads(RATINGS.read_text(encoding="utf-8")), P()))


@H.label("invariant", 4)
def test_control_R18_zero_and_known_bad():
    p = P()
    el, t_x, t_y = saddle_elements(p)
    rec = {"saddle_hold_x": {"load": t_x, "capacity": min(el.values()), "sf": min(el.values()) / t_x}, "saddle_hold_y": {"load": t_y, "capacity": min(el.values()), "sf": min(el.values()) / t_y},
           "saddle_torque": {"sf": 51.0}}
    assert not saddle_sf_errors(rec, p)
    assert min(el.values()) / t_x >= 2.0 and min(el.values()) / t_y >= 2.0
    q = copy.deepcopy(p)
    common.leaf(q, "saddle.bar")["value"] = [90.0, 117.5, 6.7, 95.2, 102.2, 1.5]            # 7.0 thick: bending SF drops under 2.0
    el2, tx2, _ = saddle_elements(q)
    assert min(el2.values()) / tx2 < 2.0
    assert saddle_sf_errors(rec, q)
    q = copy.deepcopy(p)
    common.leaf(q, "saddle.tnut_pullout")["value"] = 600.0
    el3, tx3, _ = saddle_elements(q)
    assert min(el3.values()) / tx3 < 2.0 and saddle_sf_errors(rec, q)
    bad = copy.deepcopy(rec)
    bad["saddle_hold_x"]["sf"] = 3.0
    assert any("stored sf" in x for x in saddle_sf_errors(bad, p))


# ------------------------------------------------------------------ R-19 tie lap at the reduced solid zone
def tie_zone_errors(rec, p, zone):
    sfm = K("rating.sf_min", p)
    lap_len, lap_t, _hole = K("frame_upper.tie_lap", p)
    pxy = K("printed_pla.yield_xy", p) * K("printed_pla.creep_factor", p)
    strip = min(lap_len, zone / 2.0 * 1000.0 / lap_t / 57.0)
    shear = 2.0 * (strip / 2.0) * lap_t * 0.6 * pxy
    r = rec.get("tie_segment_lap")
    e = []
    if not r:
        return ["rating tie_segment_lap: MISSING entry"]
    if shear < sfm * r["load"]:
        e.append(f"tie lap shear-out {shear:.0f} N at zone {zone:g} cm3 against {sfm} x {r['load']:.1f} N")
    if r["sf"] < sfm:
        e.append(f"tie_segment_lap sf {r['sf']} under {sfm}")
    m = re.search(r"toward the solid strip end \(2 planes, e ([\d.]+)", r["basis"])
    if not m:
        e.append("tie_segment_lap basis lists no shear-out element")
    elif abs(float(m.group(1)) - strip / 2.0) > 0.06:
        e.append(f"tie_segment_lap shear-out e {m.group(1)} against {strip / 2.0:.2f} at zone {zone:g}")
    return e


def plan_zone():
    t = (ROOT / "build_parts" / "print_plan.py").read_text(encoding="utf-8")
    m = re.search(r'"tie_seg":\s+dict\(walls=3, infill=0\.05, zone=([\d.]+)', t)
    assert m, "tie_seg row of print_plan.PLAN not found"
    return float(m.group(1))


@H.label("discriminator", 8)
def test_R19_tie_lap_holds_sf_min_at_the_reduced_solid_zone():
    assert plan_zone() == 10.0, f"print_plan tie_seg zone {plan_zone()} (DN 63 (aa): 10.0)"
    fail_first(tie_zone_errors(json.loads(RATINGS.read_text(encoding="utf-8")), P(), plan_zone()))


@H.label("invariant", 4)
def test_control_R19_zero_and_known_bad():
    p = P()
    rec = {"tie_segment_lap": {"load": 285.05, "sf": 4.168, "basis": "x; elements (N): {'a': 1, 'tongue shear-out toward the solid strip end (2 planes, e 7.3, 6 thick, 0.6 x yield_xy x creep)': 1894.7}"}}
    assert not tie_zone_errors(rec, p, 10.0)
    assert any("shear-out" in x for x in tie_zone_errors(rec, p, 2.0))                           # zone 2.0: shear-out under 2.0
    assert any("lists no shear-out" in x for x in tie_zone_errors({"tie_segment_lap": dict(rec["tie_segment_lap"], basis="x")}, p, 10.0))
    rec25 = {"tie_segment_lap": dict(rec["tie_segment_lap"], basis=rec["tie_segment_lap"]["basis"].replace("e 7.3", "e 15.0"))}
    assert not tie_zone_errors(rec25, p, 25.0)


# ------------------------------------------------------------------ P-14 print hours
def hours_errors(pt, plan_tie_zone, cap=300.0):
    e = []
    g = pt.get("groups", {})
    for grp in ("stand_saddle", "saddle_bar"):
        if grp not in g:
            e.append(f"print time: MISSING group {grp}")
    if plan_tie_zone != 10.0:
        e.append(f"print_plan tie_seg zone {plan_tie_zone}, 10.0 expected")
    for k, r in g.items():
        want = (r["extruded_cm3"] + r["support_cm3"] + r["brim_cm3"]) / 20.0
        if abs(r["machine_h"] - want) > 0.05:
            e.append(f"group {k}: machine_h {r['machine_h']} against {want:.2f}")
    tot = sum(r["machine_h"] for r in g.values())
    if tot > cap + 1e-9:
        e.append(f"total machine hours {tot:.1f} over {cap:g}")
    return e


@H.label("discriminator", 8)
def test_P14_print_hours_with_the_saddle_stay_within_300():
    pt = json.loads(PRINT_TIME.read_text(encoding="utf-8"))
    fail_first(hours_errors(pt, plan_zone()))


@H.label("invariant", 4)
def test_control_P14_zero_and_known_bad():
    pt = json.loads(PRINT_TIME.read_text(encoding="utf-8"))
    assert not hours_errors(pt, 10.0)
    assert any("zone" in x for x in hours_errors(pt, 25.0))
    bad = copy.deepcopy(pt)
    bad["groups"].pop("saddle_bar", None)
    assert any("MISSING group" in x for x in hours_errors(bad, 10.0))
    bad = copy.deepcopy(pt)
    bad["groups"]["tower"]["machine_h"] += 5.0
    assert any("machine_h" in x for x in hours_errors(bad, 10.0))
    bad = copy.deepcopy(pt)
    for r in bad["groups"].values():
        r["machine_h"] *= 1.2
        r["extruded_cm3"] *= 1.2
        r["support_cm3"] *= 1.2
        r["brim_cm3"] *= 1.2
    assert any("over 300" in x for x in hours_errors(bad, 10.0))


# ------------------------------------------------------------------ K-20 BOM and K-21 no floor bolts
def table_rows(text, header_start):
    rows, on = [], False
    for ln in text.splitlines():
        if ln.startswith(header_start):
            on = True
            continue
        if on and ln.startswith("|---"):
            continue
        if on and ln.startswith("|"):
            rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
        elif on and rows:
            break
    return rows


def bom_errors(bom_text, purchased_text, p):
    e = []
    rows = table_rows(bom_text, "| Item | Standard | Qty")
    n_half = 2 * int(K("saddle.bolts_per_half", p))
    saddles = 3 * K("base.t_foot_bolts", p)[0]
    ply = len(K("base.plywood_bolts", p))

    def qty(item, where_word):
        hit = [r for r in rows if r[0].startswith(item) and where_word in r[4]]
        return int(hit[0][2]) if hit else None

    want = {("M6 x 16 socket head cap screw", "stand saddle"): n_half, ("M6 washer 12 OD", "stand saddle"): n_half, ("M4 x 12 socket head cap screw", "saddle bar"): 2,
            ("M6 x 22 socket head cap screw", "foot saddles"): saddles, ("M6 fender washer", "saddle"): saddles + ply}
    for (item, w), q in want.items():
        got = qty(item, w)
        if got != q:
            e.append(f"bom.md {item} ({w}): qty {got} against {q}")
    tn = [r for r in rows if r[0].startswith("M6 roll-in T-nut")]
    if not tn or int(tn[0][2]) != saddles + ply + n_half + 16 + 6:
        e.append(f"bom.md roll-in T-nut qty {tn[0][2] if tn else None} against {saddles + ply + n_half + 16 + 6}")
    for item, q in (("M6 x 16", n_half), ("M4 x 12", 2)):
        if not re.search(rf"\| {item}[^|]*\| {q} \|", purchased_text):
            e.append(f"bom_purchased.md: no {item} row with qty {q}")
    if re.search(r"stand receiver \d+", purchased_text):
        e.append("bom_purchased.md still counts stand receiver bolts")
    return e


@H.label("discriminator", 8)
def test_K20_saddle_hardware_is_in_the_bom():
    fail_first(bom_errors((REL / "bom.md").read_text(encoding="utf-8"), (ROOT / "bom_purchased.md").read_text(encoding="utf-8"), P()))


@H.label("invariant", 4)
def test_control_K20_zero_and_known_bad():
    p = P()
    bom, pur = (REL / "bom.md").read_text(encoding="utf-8"), (ROOT / "bom_purchased.md").read_text(encoding="utf-8")
    assert not bom_errors(bom, pur, p)
    assert bom_errors(bom.replace("| M6 x 22 socket head cap screw | ISO 4762 | 36 |", "| M6 x 22 socket head cap screw | ISO 4762 | 40 |"), pur, p)
    assert bom_errors("\n".join(ln for ln in bom.splitlines() if not ln.startswith("| M6 washer 12 OD")), pur, p)
    assert bom_errors(re.sub(r"(\| M6 roll-in T-nut, spring ball \| PZRT 3030 M6 \| )\d+", r"\g<1>104", bom), pur, p)
    assert bom_errors(re.sub(r"(\| M4 x 12 socket head cap screw \| ISO 4762 \| )2 ", r"\g<1>4 ", bom), pur, p)


def floor_bolt_errors(heads_meta, order_text):
    ids = [i["id"] for i in heads_meta["instances"]]
    e = [f"{i}: a stand floor bolt head is left" for i in ids if i.startswith("head_stand_")]
    sad = [i for i in ids if i.startswith("head_saddle_") or i.startswith("head_saddlebar_")]
    if len(sad) != 8:
        e.append(f"{len(sad)} saddle head instances, 8 expected (6 bolt heads and 2 M4 heads)")
    if re.search(r"Bolt the stand receiver", order_text) or re.search(r"stand receiver[^.]*M6 x 22", order_text):
        e.append("assembly_order.md still bolts the stand receiver with M6 x 22")
    return e


@H.label("discriminator", 8)
def test_K21_no_stand_floor_bolt_is_left():
    fail_first(floor_bolt_errors(meta("fastener_heads"), (REL / "assembly_order.md").read_text(encoding="utf-8")))


@H.label("invariant", 4)
def test_control_K21_zero_and_known_bad():
    hm = meta("fastener_heads")
    txt = (REL / "assembly_order.md").read_text(encoding="utf-8")
    assert not floor_bolt_errors(hm, txt)
    bad = copy.deepcopy(hm)
    bad["instances"].append({"id": "head_stand_0"})
    assert floor_bolt_errors(bad, txt)
    assert floor_bolt_errors(hm, txt + "\nBolt the stand receiver to the stem top (4 M6 x 22)")
    bad = copy.deepcopy(hm)
    bad["instances"] = [i for i in bad["instances"] if i["id"] != "head_saddle_p_0"]
    assert any("7 saddle head" in x for x in floor_bolt_errors(bad, txt))


# ------------------------------------------------------------------ O-30 assembly order
def order_errors(text):
    steps = {}
    for ln in text.splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|", ln)
        if m:
            steps[int(m.group(1))] = ln
    e = []
    s8, s3, s21 = steps.get(8, ""), steps.get(3, ""), steps.get(21, "")
    for word in ("saddle halves", "0.5 mm", "M6 x 16", "bars", "M4 x 12", "no tool, no loose part", "lift it straight up"):
        if word not in s8:
            e.append(f"step 8 does not say {word!r}")
    if re.search(r"M6 x 22", s8):
        e.append("step 8 still names M6 x 22")
    if "stand saddle halves" not in s3 or " 4 (stand" in s3:
        e.append("step 3 does not place the 6 stand saddle T-nuts in the lower side slot")
    if "sits on the stem" not in s21:
        e.append("step 21 does not say the receiver sits under its bars")
    return e


@H.label("discriminator", 8)
def test_O30_assembly_step_8_sets_the_stand_with_bars_and_no_tool():
    fail_first(order_errors((REL / "assembly_order.md").read_text(encoding="utf-8")))


@H.label("invariant", 4)
def test_control_O30_zero_and_known_bad():
    txt = (REL / "assembly_order.md").read_text(encoding="utf-8")
    assert not order_errors(txt)
    s8 = [ln for ln in txt.splitlines() if re.match(r"\|\s*8\s*\|", ln)][0]
    assert order_errors(txt.replace(s8, "| 8 | Bolt the stand receiver to the stem top (4 M6 x 22) |"))
    assert order_errors(txt.replace("no tool, no loose part", "by hand"))
    assert order_errors(txt.replace("stand saddle halves, lower side slot", "stand receiver 4"))
