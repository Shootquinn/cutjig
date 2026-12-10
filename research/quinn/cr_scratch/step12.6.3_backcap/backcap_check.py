"""Step 12.6.3 back-cap lane self-check (The Loftsman). Reads build_parts/te_geo_backcap.backcap(params) and prints:
K1 profiles closed, simple (no self-intersection), counter-clockwise; K2 stack faces mate line-to-line (declared running gaps 0.2 where the
shims were) and no two members overlap; K3 every hole and pocket leaves at least the printed minimum wall; K4 rod bore D20.5 clears the 16 A/F
corners; K5 flange bolt thread past the nut and tip inside its hole. Each check has a planted control that must fire.
Run: python research/quinn/cr_scratch/step12.6.3_backcap/backcap_check.py
"""
import copy
import math
import pathlib
import sys

from shapely.geometry import LineString, Polygon, box

ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from build_parts import common  # noqa: E402
from build_parts import te_geo_backcap as B  # noqa: E402

TOL = 0.01
PRINTED = ("te_backcap_cup", "te_backcap_plate", "te_ring_spacer_lower", "te_ring_spacer_mid")


def segs_cross(poly):
    """Pure-python: any two non-adjacent edges that touch or cross."""
    n = len(poly)
    E = [(poly[i], poly[(i + 1) % n]) for i in range(n)]

    def orient(a, b, c):
        v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return 0 if abs(v) < 1e-12 else (1 if v > 0 else -1)

    def onseg(a, b, c):
        return min(a[0], b[0]) - 1e-12 <= c[0] <= max(a[0], b[0]) + 1e-12 and min(a[1], b[1]) - 1e-12 <= c[1] <= max(a[1], b[1]) + 1e-12

    bad = []
    for i in range(n):
        for j in range(i + 1, n):
            if j == i + 1 or (i == 0 and j == n - 1):
                continue
            (p1, p2), (p3, p4) = E[i], E[j]
            o1, o2, o3, o4 = orient(p1, p2, p3), orient(p1, p2, p4), orient(p3, p4, p1), orient(p3, p4, p2)
            if (o1 != o2 and o3 != o4) or (o1 == 0 and onseg(p1, p2, p3)) or (o2 == 0 and onseg(p1, p2, p4)) \
                    or (o3 == 0 and onseg(p3, p4, p1)) or (o4 == 0 and onseg(p3, p4, p2)):
                bad.append((i, j))
    return bad


def k1(geo):
    errs, rows = [], []
    for pid, part in geo["parts"].items():
        poly = part["profile"]
        zero = [i for i in range(len(poly)) if poly[i] == poly[(i + 1) % len(poly)]]
        cross = segs_cross(poly)
        sp = Polygon(poly)
        a = B.area(poly)
        ok = len(poly) >= 3 and not zero and not cross and sp.is_valid and sp.is_simple and a > 0 and not part["arcs"]
        rows.append(f"  {pid:24s} n {len(poly)} area {a:9.3f} ccw {a > 0} simple {not cross and sp.is_simple} valid {sp.is_valid}")
        if not ok:
            errs.append(f"K1 {pid}: zero edges {zero}, crossing edge pairs {cross}, valid {sp.is_valid}, area {a:.3f}")
    return errs, rows


def k2(geo, p):
    errs, rows = [], []
    for m in geo["mates"]:
        d = m["gap"] - m["gap_declared"]
        rows.append(f"  {m['pair']:70s} {m['a']:9.3f} {m['b']:9.3f} gap {m['gap']:.3f} (declared {m['gap_declared']:.2f})")
        if abs(d) > TOL:
            errs.append(f"K2 {m['pair']}: gap {m['gap']:.3f} vs declared {m['gap_declared']}")
    lo, hi = geo["stack_extent"]
    if abs((hi - lo) - geo["length"]) > TOL or abs(hi) > TOL:
        errs.append(f"K2 stack extent {lo}..{hi} vs te_backcap.length {geo['length']} with the aft face at 0")
    rows.append(f"  stack extent z_F {lo} to {hi} = {hi - lo:.3f} (te_backcap.length {geo['length']})")
    # overlap: back-cap members against each other and against the PSRU bands (rings r 97.5 to 110, spiders, from BC)
    polys = {pid: Polygon(v["profile"]) for pid, v in geo["parts"].items()}
    so, si = common.get(p, "te_psru.spider_out_z"), common.get(p, "te_psru.spider_in_z")
    polys["te_ring_out (BC band)"] = box(97.5, B.PSRU_HELD["ring_out_z"][0], 110.0, B.PSRU_HELD["ring_out_z"][1])
    polys["te_ring_in (BC band)"] = box(97.5, B.PSRU_HELD["ring_in_z"][0], 110.0, B.PSRU_HELD["ring_in_z"][1])
    polys["te_spider_out (band)"] = box(0.0, so[0], common.get(p, "te_psru.spider_out")[0] / 2, so[1])
    polys["te_spider_in (band)"] = box(0.0, si[0], common.get(p, "te_psru.spider_in")[0] / 2, si[1])
    ks = sorted(polys)
    worst = 0.0
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            ar = polys[a].intersection(polys[b]).area
            worst = max(worst, ar)
            if ar > 1e-6:
                errs.append(f"K2 overlap {a} / {b}: {ar:.4f} mm2 in section")
    rows.append(f"  section overlap, {len(ks)} members pairwise: largest {worst:.6f} mm2")
    return errs, rows


def solid_run(poly, r=None, z=None):
    """Solid intervals of the revolve section along r = const (vertical) or z = const (horizontal)."""
    sp = Polygon(poly)
    line = LineString([(r, -1e3), (r, 1e3)]) if r is not None else LineString([(-1e3, z), (1e3, z)])
    g = sp.intersection(line)
    parts = [g] if g.geom_type == "LineString" else list(getattr(g, "geoms", []))
    out = []
    for s in parts:
        if s.geom_type != "LineString" or s.length == 0:
            continue
        cs = list(s.coords)
        k = 1 if r is not None else 0
        out.append((min(c[k] for c in cs), max(c[k] for c in cs)))
    return sorted(out)


def containing(runs, x):
    for lo, hi in runs:
        if lo - 1e-9 <= x <= hi + 1e-9:
            return lo, hi
    return None


def k3(geo):
    errs, rows = [], []
    wmin = geo["wall_min"]
    cup = geo["parts"]["te_backcap_cup"]["profile"]
    plate = geo["parts"]["te_backcap_plate"]["profile"]
    fc = {f.get("name", f["feature"]): f for f in geo["parts"]["te_backcap_cup"]["features"]}
    bh = fc["bolt hole"]
    rb, a = bh["pcd"] / 2, bh["d"] / 2
    z_lo, z_hi = bh["z_F"]
    walls = []
    # bolt hole: radial walls along its length, floor under it
    for i in range(41):
        z = z_lo + (z_hi - z_lo) * i / 40
        z = min(max(z, z_lo + 1e-6), z_hi - 1e-6)
        run = containing(solid_run(cup, z=z), rb)
        if run is None:
            errs.append(f"K3 bolt hole axis r {rb} not in solid at z_F {z:.2f}")
            continue
        walls.append(("bolt hole radial wall", rb - a - run[0], z))
        walls.append(("bolt hole radial wall (OD)", run[1] - rb - a, z))
    for k in range(21):
        r = rb - a + 2 * a * k / 20
        run = containing(solid_run(cup, r=r), z_lo - 1e-6)
        walls.append(("bolt hole floor", z_lo - run[0] if run else -1.0, r))
    # nut pocket: inner web to the bore, floor and roof webs, ligament between pockets
    pk = fc["nut pocket"]
    r_in = pk["r"][0]
    pz_lo, pz_hi = pk["z_F"]
    for i in range(11):
        z = pz_lo + (pz_hi - pz_lo) * i / 10
        run = containing(solid_run(cup, z=z), r_in + 1e-6)
        walls.append(("nut pocket inner web", r_in - run[0] if run else -1.0, z))
    for k in range(21):
        r = r_in + (geo["parts"]["te_backcap_cup"]["r"][1] - r_in) * k / 20
        run = containing(solid_run(cup, r=r), pz_lo - 1e-6)
        walls.append(("nut pocket floor web", pz_lo - run[0] if run else -1.0, r))
        run = containing(solid_run(cup, r=r), pz_hi + 1e-6)
        walls.append(("nut pocket roof web", run[1] - pz_hi if run else -1.0, r))
    n = pk["count"]
    lig = 2 * r_in * math.sin(math.pi / n) - pk["af"]
    walls.append(("nut pocket ligament (inner end, chord)", lig, r_in))
    # radial holes: walls above and below along the hole, in each part
    for nm, part, poly in (("ring pin hole", "cup", cup), ("barrel dowel hole", "cup", cup), ("barrel dowel hole", "plate", plate)):
        f = fc[nm] if part == "cup" else [x for x in geo["parts"]["te_backcap_plate"]["features"] if x.get("name") == nm][0]
        zz = f["z_F"] if isinstance(f["z_F"], list) else [f["z_F"]]
        rr = f["r"]
        pr = Polygon(poly).bounds
        r0, r1 = max(rr[0], pr[0]), min(rr[1], pr[2])
        for zc in zz:
            for k in range(21):
                r = r0 + (r1 - r0) * k / 20
                r = min(max(r, r0 + 1e-6), r1 - 1e-6)
                run = containing(solid_run(poly, r=r), zc)
                if run is None:
                    continue
                walls.append((f"{nm} ({part}) z wall", min(zc - f["d"] / 2 - run[0], run[1] - zc - f["d"] / 2), r))
    # hole to hole on the same azimuth: ring pin at theta 90/210/330 below the bolt hole and pocket
    rp = fc["ring pin hole"]
    gap = min(z_lo - (z + rp["d"] / 2) for z in rp["z_F"] if z < z_lo)
    walls.append(("ring pin hole to bolt hole bottom (same theta)", gap, 0))
    by = {}
    for nm, w, at in walls:
        if nm not in by or w < by[nm][0]:
            by[nm] = (w, at)
    for nm, (w, at) in sorted(by.items()):
        flag = "OK" if w >= wmin - 1e-9 else "BELOW"
        rows.append(f"  {nm:48s} min {w:7.3f} at {at:9.3f}  (floor {wmin}) {flag}")
        if w < wmin - 1e-9:
            errs.append(f"K3 {nm} wall {w:.3f} < printed minimum {wmin}")
    return errs, rows


def k4(geo):
    rod = geo["rod"]
    rc = rod["clear_bore_d"] / 2 - rod["af"] / math.cos(math.radians(30)) / 2
    rows = [f"  rod 16 A/F corners D{rod['af'] / math.cos(math.radians(30)):.4f}, bore D{rod['clear_bore_d']}: radial clearance {rc:.4f}"]
    for pid in ("te_backcap_cup", "te_ptfe_washer#aft"):
        rmin = geo["parts"][pid]["r"][0]
        rows.append(f"  {pid} inner r {rmin} (bore D{2 * rmin})")
        if abs(2 * rmin - rod["clear_bore_d"]) > TOL:
            return [f"K4 {pid} bore D{2 * rmin} != rod clearance bore D{rod['clear_bore_d']}"], rows
    return ([] if rc > 0 else [f"K4 rod corners foul the bore: radial {rc:.4f}"]), rows


def k5(geo):
    b = geo["bolts"]["flange_bolt"]
    rows = [f"  M6 x {b['l']}: head underside z_F {b['head_underside_z_F']}, nut z_F {b['nut_z_F']}, thread past nut {b['thread_past_nut']}, "
            f"tip z_F {b['tip_z_F']}, tip to hole bottom {b['tip_to_hole_bottom']}"]
    errs = []
    if b["thread_past_nut"] < B.M6_PITCH - 1e-9:
        errs.append(f"K5 thread past the nut {b['thread_past_nut']} < 1 pitch")
    if b["tip_to_hole_bottom"] <= 0:
        errs.append(f"K5 bolt tip below the hole bottom by {-b['tip_to_hole_bottom']}")
    return errs, rows


def run_all(geo, p):
    return {"K1": k1(geo), "K2": k2(geo, p), "K3": k3(geo), "K4": k4(geo), "K5": k5(geo)}


def main():
    p = common.load_params()
    geo = B.backcap(p)
    print(f"keys read {len(geo['keys_read'])}; fallbacks {geo['fallbacks'] or 'none'}")
    res = run_all(geo, p)
    for k, (errs, rows) in res.items():
        print(f"{k} {'PASS' if not errs else 'FAIL'}")
        for r in rows:
            print(r)
        for e in errs:
            print("  " + e)
    # controls: each must fire
    ctrl = []
    g = copy.deepcopy(geo)
    pr = g["parts"]["te_ring_spacer_mid"]["profile"]
    pr[1], pr[2] = pr[2], pr[1]
    ctrl.append(("K1 bow-tie spacer profile", bool(k1(g)[0])))
    g = copy.deepcopy(geo)
    g["mates"][9]["gap"] += 0.5
    ctrl.append(("K2 mid spacer top 0.5 off the input ring", bool(k2(g, p)[0])))
    g = copy.deepcopy(geo)
    g["parts"]["te_ring_spacer_lower"]["profile"][2][1] += 1.0
    g["parts"]["te_ring_spacer_lower"]["profile"][3][1] += 1.0
    ctrl.append(("K2 lower spacer 1.0 into the output ring (overlap)", bool(k2(g, p)[0])))
    q = copy.deepcopy(p)
    q["te_backcap"]["bolt_pcd"]["value"] = 212.0
    ctrl.append(("K3 bolt PCD 212 (hole breaks toward the D206 bore)", bool(k3(B.backcap(q))[0])))
    g = copy.deepcopy(geo)
    g["rod"]["clear_bore_d"] = 18.0
    ctrl.append(("K4 rod bore D18", bool(k4(g)[0])))
    g = copy.deepcopy(geo)
    g["bolts"]["flange_bolt"]["tip_to_hole_bottom"] = -0.6
    ctrl.append(("K5 M6 x 41 tip past the hole bottom", bool(k5(g)[0])))
    print("controls")
    for nm, fired in ctrl:
        print(f"  {nm:55s} {'fired' if fired else 'DID NOT FIRE'}")
    bad = [k for k, (e, _) in res.items() if e] + [n for n, f in ctrl if not f]
    print("RESULT", "PASS" if not bad else f"FAIL {bad}")
    print("SENTINEL backcap_check done")


if __name__ == "__main__":
    main()
