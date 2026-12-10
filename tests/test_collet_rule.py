"""Step 8.75.11 B6: the seven collets in output/step8/collet.step follow the params chamfer rule (Design Note 63 (m) D-2) with the 2.0 mm top-wall
floor (Design Note 63 (p)) and the 1.0 mm bore lip.

Rule (collet.chamfer_lead_in, collet.chamfer_cap, collet.chamfer_band_lo/hi, collet.min_wall, collet.bore_lip_radius):
  wall_top = r_top - r_bore                       (r_top: outer cone radius at the top face, step8lib.derived r_ctop; r_bore: (d + core.tol + collet.c_i) / 2)
  c_rule   = chamfer_band_lo when chamfer_band_lo < wall_top - min_wall < chamfer_band_hi, else min(wall_top - min_wall, chamfer_cap)
  c        = min(c_rule, wall_top - TOP_WALL_FLOOR)   -> top wall at the top face = max(wall_top - c_rule, 2.0): exactly 2.0 where the rule chamfer is reduced
  lip      = collet.bore_lip_radius fillet between bore and chamfer (45 deg)
Rows
CR-1 chamfer width c (inner radius at the top face minus the bore radius) equals the expected c, every size
CR-2 top wall at the top face (outer minus inner radius) >= 2.0 and equals 2.0 where c_rule was reduced, wall_top - c_rule elsewhere
CR-3 bore lip: inner radius at the chamfer corner height z_e exceeds the bore radius by R - sqrt(R^2 - t^2), t = R tan(22.5 deg) (a sharp corner reads 0)
CR-4 bore radius unchanged (d + core.tol + collet.c_i) / 2 at mid height
CR-5 record collet.json carries chamfer c, top wall and lip radius equal to the expected values
CR-6 controls: the 2.5 mm clamp, a sharp corner and a thin top wall each fire their row on a planted measurement
The measurement runs freecadcmd once per session on output/step8/collet.step (radial intervals at the 12 mid-slit azimuths, median) and caches it in the
pytest temp folder; pytest itself runs in plain python."""
import json
import math
import os
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "build_parts"))
import common  # noqa: E402
import step8lib as L  # noqa: E402

TOP_WALL_FLOOR = common.get(common.load_params(), "collet.top_wall_floor")      # DN 63 (p): five 0.4 mm perimeters, params key since the consolidation run
TOL_C = 0.01                  # mm
TOL_WALL = 0.01
TOL_LIP = 0.02
PART = "collet"
STEP = ROOT / "output" / "step8" / f"{PART}.step"
RECORD = ROOT / "parts_cache" / "step8" / f"{PART}.json"

PROBE = r'''
import json, math, os, sys
import FreeCAD as App, Part, Import
step, out, az_list = sys.argv[-3], sys.argv[-2], json.loads(sys.argv[-1])
doc = App.newDocument("m")
Import.insert(step, doc.Name)
res = {}
def radial(sh, az, z, rmax=140.0):
    a = math.radians(az)
    ln = Part.makeLine(App.Vector(0, 0, z), App.Vector(rmax * math.cos(a), rmax * math.sin(a), z))
    iv = []
    for e in sh.common(ln).Edges:
        p, q = e.Vertexes[0].Point, e.Vertexes[-1].Point
        r0, r1 = math.hypot(p.x, p.y), math.hypot(q.x, q.y)
        iv.append((min(r0, r1), max(r0, r1)))
    iv.sort()
    return iv
def med(v):
    v = sorted(v)
    return v[len(v) // 2]
for o in doc.Objects:
    if not o.isDerivedFrom("Part::Feature") or o.Shape.isNull():
        continue
    sh = o.Shape
    bb = sh.optimalBoundingBox(False, False)
    z0, z1 = bb.ZMin, bb.ZMax
    rec = {"z0": z0, "z1": z1, "volume": sh.Volume}
    for name, z in (("top", z1 - 1e-4), ("mid", z0 + 50.0)):
        ins, outs = [], []
        for az in az_list:
            iv = radial(sh, az, z)
            if iv:
                ins.append(iv[0][0]); outs.append(iv[-1][1])
        rec[name] = {"r_in": med(ins), "r_out": med(outs), "n": len(ins)}
    c = rec["top"]["r_in"] - rec["mid"]["r_in"]
    z_e = z1 - c
    prof = []
    for z in (z_e - 0.3, z_e, z_e + 0.3):
        ins = []
        for az in az_list:
            iv = radial(sh, az, z)
            if iv:
                ins.append(iv[0][0])
        prof.append((z, med(ins) if ins else None))
    rec["profile"] = prof
    res[o.Label] = rec
json.dump(res, open(out, "w"))
print("COLLET_PROBE_OK", len(res), flush=True)
'''


def expected(p, d):
    """Independent restatement of the rule from params (not from collet_family)."""
    g = lambda k: common.get(p, k)
    q = L.derived(p)
    r_top = q["r_ctop"]
    r_b = (d + g("core.tol") + g("collet.c_i")) / 2.0
    wall = r_top - r_b
    room = wall - g("collet.min_wall")
    lo, hi = g("collet.chamfer_band_lo"), g("collet.chamfer_band_hi")
    c_rule = lo if lo < room < hi else min(room, g("collet.chamfer_cap"))
    c = min(c_rule, wall - TOP_WALL_FLOOR)
    R = g("collet.bore_lip_radius")
    tl = R * math.tan(math.radians(g("collet.chamfer_angle_deg")) / 2.0)
    return {"r_top": r_top, "r_b": r_b, "wall": wall, "c_rule": c_rule, "c": c, "reduced": c < c_rule - 1e-9,
            "top_wall": wall - c, "lip_r": R, "lip_dev": R - math.sqrt(R * R - tl * tl), "z_e_off": c}


def tags():
    p = L.params()
    sys.path.insert(0, str(ROOT / "build_parts"))
    ds = list(common.get(p, "core.diameters"))
    out = []
    for d in ds:
        whole = int(math.floor(d + 1e-9))
        out.append(("collet_%03dp%d" % (whole, int(round((d - whole) * 10))), d))
    return out


TAGS = tags()


def _freecadcmd():
    return str(common.freecadcmd_path())


@pytest.fixture(scope="session")
def meas(tmp_path_factory):
    if not STEP.is_file():
        pytest.fail(f"{STEP} missing")
    tmp = tmp_path_factory.mktemp("collet_rule")
    script, out = tmp / "probe_collet_rule.py", tmp / "collet_rule.json"
    script.write_text(PROBE, encoding="utf-8")
    azs = [30.0, 150.0, 270.0]
    r = subprocess.run([_freecadcmd(), str(script), str(STEP), str(out), json.dumps(azs)], capture_output=True, text=True, timeout=900, cwd=str(tmp))
    if "COLLET_PROBE_OK" not in (r.stdout or "") or not out.is_file():
        pytest.fail("probe failed: " + (r.stdout or "")[-800:] + (r.stderr or "")[-800:])
    return json.loads(out.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ comparison functions (cases and controls share them)
def cr1(m, e):
    c = m["top"]["r_in"] - e["r_b"]
    return [] if abs(c - e["c"]) <= TOL_C else [f"CR-1 chamfer width {c:.4f} vs expected {e['c']:.4f}"]


def cr2(m, e):
    w = m["top"]["r_out"] - m["top"]["r_in"]
    errs = []
    if w < TOP_WALL_FLOOR - TOL_WALL:
        errs.append(f"CR-2 top wall {w:.4f} below {TOP_WALL_FLOOR}")
    if abs(w - e["top_wall"]) > TOL_WALL:
        errs.append(f"CR-2 top wall {w:.4f} vs expected {e['top_wall']:.4f}")
    if e["reduced"] and abs(w - TOP_WALL_FLOOR) > TOL_WALL:
        errs.append(f"CR-2 reduced chamfer must leave exactly {TOP_WALL_FLOOR}, read {w:.4f}")
    return errs


def cr3(m, e):
    z_e = m["z1"] - e["c"]
    z, r = min((abs(a - z_e), a, b) for a, b in m["profile"] if b is not None)[1:]
    dev = r - e["r_b"] - max(0.0, z - z_e)          # 45 deg: the chamfer rises one radial mm per axial mm above the corner
    return [] if abs(dev - e["lip_dev"]) <= TOL_LIP else [f"CR-3 lip deviation {dev:.4f} at z_e vs expected {e['lip_dev']:.4f}"]


def cr4(m, e):
    r = m["mid"]["r_in"]
    return [] if abs(r - e["r_b"]) <= 0.01 else [f"CR-4 bore radius {r:.4f} vs {e['r_b']:.4f}"]


# ------------------------------------------------------------------ cases
@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("tag,d", TAGS)
def test_CR1_chamfer_width_follows_rule_with_floor(meas, tag, d):
    e = expected(L.params(), d)
    assert cr1(meas[tag], e) == []


@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("tag,d", TAGS)
def test_CR2_top_wall_floor(meas, tag, d):
    e = expected(L.params(), d)
    assert cr2(meas[tag], e) == []


@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("tag,d", TAGS)
def test_CR3_bore_lip_present(meas, tag, d):
    e = expected(L.params(), d)
    assert cr3(meas[tag], e) == []


@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("tag,d", TAGS)
def test_CR4_bore_radius_unchanged(meas, tag, d):
    e = expected(L.params(), d)
    assert cr4(meas[tag], e) == []


@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("tag,d", TAGS)
def test_CR5_record_carries_rule_values(tag, d):
    rec = json.loads(RECORD.read_text(encoding="utf-8"))["records"][tag]
    e = expected(L.params(), d)
    errs = []
    for key, want in (("chamfer_c", e["c"]), ("top_wall", e["top_wall"]), ("lip_radius", e["lip_r"])):
        if key not in rec:
            errs.append(f"CR-5 record key {key} missing")
        elif abs(rec[key] - want) > 1e-3:
            errs.append(f"CR-5 {key} {rec[key]} vs expected {want:.4f}")
    assert errs == []


@pytest.mark.discriminator
@pytest.mark.green_at_8
def test_CR5_rule_spans_the_declared_range():
    es = [expected(L.params(), d) for _, d in TAGS]
    assert max(e["c_rule"] for e in es) == pytest.approx(10.5)
    assert min(e["c_rule"] for e in es) == pytest.approx(4.153, abs=1e-3)
    assert any(e["reduced"] for e in es) and any(not e["reduced"] for e in es)


# ------------------------------------------------------------------ controls (planted measurements)
def planted(e, c=None, wall=None, lip=0.0, r_b=None):
    c = e["c"] if c is None else c
    r_in_top = e["r_b"] + c
    r_out = r_in_top + (e["top_wall"] if wall is None else wall)
    z1 = 221.05
    z_e = z1 - c
    prof = []
    for z in (z_e - 0.3, z_e, z_e + 0.3):
        r = e["r_b"] + max(0.0, z - z_e)
        if lip and abs(z - z_e) < 1e-9:
            r += lip
        prof.append((z, r))
    return {"z1": z1, "top": {"r_in": r_in_top, "r_out": r_out}, "mid": {"r_in": e["r_b"] if r_b is None else r_b, "r_out": 78.0},
            "profile": prof}


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_correct_measurement_passes_every_row():
    for _, d in TAGS:
        e = expected(L.params(), d)
        m = planted(e, lip=e["lip_dev"])
        assert cr1(m, e) == [] and cr2(m, e) == [] and cr3(m, e) == [] and cr4(m, e) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_2p5_clamp_fires_CR1():
    for _, d in TAGS:
        e = expected(L.params(), d)
        if abs(e["c"] - 2.5) > 0.05:
            assert cr1(planted(e, c=2.5, wall=e["wall"] - 2.5, lip=e["lip_dev"]), e)


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_sharp_corner_fires_CR3():
    e = expected(L.params(), TAGS[0][1])
    assert cr3(planted(e, lip=0.0), e)


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_thin_top_wall_fires_CR2():
    e = expected(L.params(), TAGS[1][1])
    assert cr2(planted(e, wall=1.2), e)


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_unreduced_chamfer_fires_CR2():
    d = [d for _, d in TAGS if expected(L.params(), d)["reduced"]][0]
    e = expected(L.params(), d)
    m = planted(e, c=e["c_rule"], wall=e["wall"] - e["c_rule"])
    assert cr1(m, e) and cr2(m, e)
