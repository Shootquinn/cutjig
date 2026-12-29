"""Step 25.3 candidate tooth sets for the iris gearbox redesign.

Layout A: stepped planet, single stage. Zs sun, Zpa planet rim on the sun,
          Zpb planet rim on the ring, Zr fixed ring, N planets. Output: carrier.
Layout B: Wolfrom. Z1 sun, Z2a planet rim on the sun and on Z3, Z2b rim on Z4,
          Z3 fixed ring, Z4 output ring, N planets. One-rim planet: Z2b = Z2a.

Checks A1 to A12 are those of step25_2_software_engineer_test_plan.md.
S1 is the sun-bore check of the 2026-12-28 ruling.
Standard library only. Run: python step25_3_candidates.py > step25_3_candidates.log
"""
import csv
import math
import os
import sys
from fractions import Fraction as F
from math import gcd

# ---- Thresholds Quinn sets -------------------------------------------------
PRINT_FLOORS = [("as-printed", 20, 2.0), ("literature", 9, 1.5)]  # name, Zmin, m_min
E_MIN, E_MAX = 0, 2          # Wolfrom profile-shift allowance, teeth: E = Z1 + 2*Z2a - Z3
D_MIN, D_MAX = 1, 4          # one-rim: D = abs(Z4 - Z3)
ROWS_PER_BAND = 3            # T6
SUN_ROOT_MIN = 24.5          # S1: 18.476 hex corners + 2 x 3.0 wall (Orchestrator)

# ---- Fixed values ----------------------------------------------------------
I_MIN, I_MAX = 15, 100       # ratio window
Z_RING, M_RING = 100, 2.0    # fixed ring
R_LIP, R_BORE = 97.0, 110.0  # ring housing lip radius, D220 bore radius
RING_ROOT_DIA = 203.992      # 100-tooth ring root diameter
FACE = 16.0                  # tooth width
AXIAL_MAX = 102.50
ABOVE_HOUSING = 27.20        # 1820.39 - 1793.19
BASELINE_PARTS = 13
BANDS = [(15, 20), (20, 30), (30, 50), (50, 75), (75, 100)]

# ---- Generator bounds ------------------------------------------------------
SUN_MAX = 80                 # Zs or Z1 from Zmin to 80
RIM_MAX = 120                # planet rims from Zmin to 120 (layout A rim b: below Zr)
Z4_MIN, Z4_MAX = 60, 130
N_A = (3, 4)                 # layout A enumeration
N_B = (3, 4, 5)              # layout B enumeration (test plan A3)
A2_RING = range(60, 101)     # Table A2: ring tooth count freed
A2_MA_MAX = 2.0              # Table A2: sun-mesh module ceiling

EPS = 1e-9
A_ORDER = ["A1", "A2", "A3", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A11", "A12", "S1"]


# ---- Layout A --------------------------------------------------------------
def eval_a(zs, zpa, zpb, zr, n, m_r, zmin, mmin, ring_must_be_fixed=True, n_allowed=(3, 4)):
    """Returns (list of failed check IDs, values dict)."""
    fails = []
    num, den = zr * zpa, zs * zpb
    if not (14 * den <= num <= 99 * den):
        fails.append("A1")
    if n not in n_allowed:
        fails.append("A3")
    aw = m_r * (zr - zpb) / 2.0
    if aw <= 0:
        fails.append("A4")
        return fails, None
    m_a = 2.0 * aw / (zs + zpa)
    if abs(m_a * (zs + zpa) / 2.0 - aw) > 0.001:
        fails.append("A4")
    if (zs * zpb + zr * zpa) % (n * gcd(zpa, zpb)) != 0:
        fails.append("A5")
    tip = max(m_a * (zpa + 2), m_r * (zpb + 2))
    gap = 2.0 * aw * math.sin(math.pi / n) - tip
    if gap <= 0:
        fails.append("A6")
    zsmall = min(zs, zpa, zpb)
    if zsmall < zmin:
        fails.append("A7")
    if 2.0 * aw < mmin * (zs + zpa) or m_r < mmin:
        fails.append("A8")
    reach = aw + m_a * (zpa + 2) / 2.0
    above = reach > R_LIP + EPS
    if reach > R_BORE + EPS:
        fails.append("A9")
    if 2 * FACE > AXIAL_MAX or (above and FACE > ABOVE_HOUSING):
        fails.append("A10")
    if n + 3 >= BASELINE_PARTS:
        fails.append("A11")
    if ring_must_be_fixed and not (zr == Z_RING and m_r == M_RING):
        fails.append("A12")
    sun_root = m_a * (zs - 2.5)
    if sun_root < SUN_ROOT_MIN - EPS:
        fails.append("S1")
    vals = dict(layout="A stepped", n=n, teeth=(zs, zpa, zpb, zr), ratio=1 + F(num, den),
                modules=(m_a, m_r), aw=aw, zsmall=zsmall, gap=gap, margin=R_BORE - reach,
                parts=n + 3, inphase=all(z % n == 0 for z in (zs, zpa, zpb, zr)),
                reach=reach, above=above, sun_root=sun_root)
    return fails, vals


def note_a(v):
    out = []
    if abs(v["modules"][0] - 2.0) > 1e-9:
        out.append("sun-mesh module %.3f" % v["modules"][0])
    if v["above"]:
        out.append("rim a above the ring housing (z above 1793.19)")
    return "; ".join(out)


# ---- Layout B --------------------------------------------------------------
def eval_b(z1, z2a, z2b, z3, z4, n, m_r, zmin, mmin, n_allowed=(3, 4, 5)):
    fails = []
    one_rim = (z2b == z2a)
    num = (z1 + z3) * z2a * z4
    den = z1 * (z2a * z4 - z2b * z3)
    if den == 0 or not (I_MIN * abs(den) <= num <= I_MAX * abs(den)):
        fails.append("A1")
    if n not in n_allowed:
        fails.append("A3")
    aw = m_r * (z1 + z3) / 4.0
    e = z1 + 2 * z2a - z3
    a4 = E_MIN <= e <= E_MAX
    if one_rim:
        m_4 = m_r
        a4 = a4 and (D_MIN <= abs(z4 - z3) <= D_MAX)
    else:
        if z4 > z2b:
            m_4 = 2.0 * aw / (z4 - z2b)
        else:
            m_4 = None
            a4 = False
    if not a4:
        fails.append("A4")
    if m_4 is None:
        return fails, None
    # A5. Sun and fixed ring: (Z1 + Z3)/N. Output ring, placement of one planet body at
    # every k x 360/N: (Z2a*Z4 - Z2b*Z3)/(N*gcd(Z2a, Z2b)). One-rim: equals (Z4 - Z3)/N.
    a5_place = (z1 + z3) % n == 0 and (z2a * z4 - z2b * z3) % (n * gcd(z2a, z2b)) == 0
    a5_plan = (z1 + z3) % n == 0 and (z3 - z4) % n == 0
    if not a5_place:
        fails.append("A5")
    tip = max(m_r * (z2a + 2), m_4 * (z2b + 2))
    gap = 2.0 * aw * math.sin(math.pi / n) - tip
    if gap <= 0:
        fails.append("A6")
    zsmall = min(z1, z2a, z2b)
    if zsmall < zmin:
        fails.append("A7")
    if (not one_rim and 2.0 * aw < mmin * (z4 - z2b)) or m_r < mmin:
        fails.append("A8")
    root4 = m_4 * (z4 + 2.5)
    if root4 > RING_ROOT_DIA + EPS:
        fails.append("A9")
    if 2 * FACE > AXIAL_MAX:
        fails.append("A10")
    if n + 4 >= BASELINE_PARTS:
        fails.append("A11")
    if not (z3 == Z_RING and m_r == M_RING):
        fails.append("A12")
    sun_root = m_r * (z1 - 2.5)
    if sun_root < SUN_ROOT_MIN - EPS:
        fails.append("S1")
    ratio = F(num, den) if den != 0 else None
    vals = dict(layout="B one-rim" if one_rim else "B two-rim", n=n, teeth=(z1, z2a, z2b, z3, z4),
                ratio=ratio, modules=(m_r, m_4), aw=aw, zsmall=zsmall, gap=gap,
                margin=RING_ROOT_DIA - root4, parts=n + 4,
                inphase=all(z % n == 0 for z in (z1, z2a, z2b, z3, z4)),
                root4=root4, one_rim=one_rim, e=e, a5_plan=a5_plan, a5_place=a5_place,
                sun_root=sun_root)
    return fails, vals


def note_b(v):
    out = ["E %d" % v["e"]]
    if v["one_rim"]:
        out.append("D %d" % abs(v["teeth"][4] - v["teeth"][3]))
    else:
        out.append("output-ring module %.3f" % v["modules"][1])
    out.append("output reversed" if v["ratio"] < 0 else "output same direction")
    return "; ".join(out)


# ---- Output helpers --------------------------------------------------------
COLS = ["row ID", "layout and planet type", "N", "tooth counts", "ratio", "module of each mesh",
        "aw", "smallest tooth count", "planet gap", "radial margin", "part count", "in-phase", "notes"]


def cells(rid, v, note):
    return [rid, v["layout"], str(v["n"]), "/".join(str(z) for z in v["teeth"]),
            "%+.4f" % float(v["ratio"]), "%.3f / %.3f" % v["modules"], "%.3f" % v["aw"],
            str(v["zsmall"]), "%.3f" % v["gap"], "%.3f" % v["margin"], str(v["parts"]),
            "yes" if v["inphase"] else "no", note]


def md_header():
    print("| " + " | ".join(COLS) + " |")
    print("|" + "---|" * len(COLS))


def md_row(c):
    print("| " + " | ".join(c) + " |")


def t6_key(v):
    return (0 if v.get("one_rim") else 1, v["n"], -v["zsmall"], -min(v["modules"]), v["teeth"])


def band_of(r):
    a = abs(r)
    for lo, hi in BANDS:
        if lo <= a < hi or (hi == I_MAX and a == hi):
            return (lo, hi)
    return None


def short_list(rows, n_exact=4):
    """Exact 16 to 1 rows first (up to n_exact, T6 order). Then T6: per band, the first
    ROWS_PER_BAND rows in T6 order. A row whose abs(ratio) repeats one already shown in
    the band is skipped."""
    exact = sorted([v for v in rows if abs(v["ratio"]) == 16], key=t6_key)[:n_exact]
    out = list(exact)
    for band in BANDS:
        inband = sorted([v for v in rows if band_of(v["ratio"]) == band and abs(v["ratio"]) != 16],
                        key=t6_key)
        seen = set()
        for v in inband:
            if abs(v["ratio"]) in seen:
                continue
            seen.add(abs(v["ratio"]))
            out.append(v)
            if len(seen) == ROWS_PER_BAND:
                break
    return out


def print_counts(first, order):
    print("  rejected, first failing check in the order " + " ".join(order) + ":")
    print("  " + "  ".join("%s %d" % (k, first.get(k, 0)) for k in order))


# ---- Controls --------------------------------------------------------------
def control(name, ok, detail):
    print(("PASS  " if ok else "FAIL  ") + name + "  " + detail)
    if not ok:
        print("Control failed. Run stopped.")
        sys.exit(1)


def run_controls():
    print("== Controls ==")
    zmin, mmin = PRINT_FLOORS[0][1], PRINT_FLOORS[0][2]
    f1, v1 = eval_a(60, 20, 20, 100, 5, 2.0, zmin, mmin, n_allowed=(3, 4, 5))
    f2, v2 = eval_a(20, 40, 40, 100, 3, 2.0, zmin, mmin)
    control("C1", abs(float(v1["ratio"]) - 2.6667) < 5e-5 and v2["ratio"] == 6 and "A1" in f1
            and "A1" in f2 and "A5" not in f1 and "A5" not in f2
            and (60 + 100) // 5 == 32 and (20 + 100) // 3 == 40,
            "ratios %.4f %.4f; A1 fails both; A5 passes both" % (float(v1["ratio"]), float(v2["ratio"])))
    g1 = v1["gap"] + 44.0
    g2 = v2["gap"] + 84.0
    control("C2", "A6" not in f1 and "A6" not in f2 and abs(g1 - 94.05) < 0.01 and abs(g2 - 103.92) < 0.01,
            "%.2f against tip 44.0; %.2f against tip 84.0" % (g1, g2))
    f3, _ = eval_a(60, 20, 20, 100, 7, 2.0, zmin, mmin, n_allowed=(7,))
    f4, v4 = eval_a(20, 40, 40, 100, 5, 2.0, zmin, mmin, n_allowed=(5,))
    control("C3", "A5" in f3 and "A6" in f4 and abs(v4["gap"] + 84.0 - 70.53) < 0.01,
            "60/20/100 N 7 fails A5; 20/40/100 N 5 fails A6: %.2f against tip 84.0" % (v4["gap"] + 84.0))
    f5, v5 = eval_b(18, 22, 22, 60, 63, 3, 2.0, 9, 1.5)
    f6, v6 = eval_b(20, 29, 29, 76, 80, 4, 2.0, 9, 1.5)
    control("C4", v5["ratio"] == 91 and v6["ratio"] == 96 and "A5" not in f5 and "A5" not in f6
            and "A12" in f5 and "A12" in f6,
            "ratios %.3f %.3f; A5 passes both; A12 fails both" % (float(v5["ratio"]), float(v6["ratio"])))
    f7, v7 = eval_a(9, 27, 27, 63, 3, 1.5, zmin, mmin, ring_must_be_fixed=False)
    control("C5", v7["ratio"] == 8 and "A7" in f7 and "A8" in f7,
            "9/27/63 module 1.5: ratio %.3f; fails A7 and A8 at Zmin %d, m_min %.1f" % (float(v7["ratio"]), zmin, mmin))
    layout, stages, parts = "two simple stages in series", 2, 13
    a2_fail = layout not in ("A", "B")
    a11_fail = parts >= BASELINE_PARTS
    control("C6", a2_fail and a11_fail, "current gearbox: fails A2 (layout) and A11 (13 parts)")
    print()


# ---- Layout A, fixed ring --------------------------------------------------
def run_a_fixed(name, zmin, mmin):
    print("== Layout A, fixed %d-tooth ring, module %.1f. Print floor %s: Zmin %d, m_min %.1f =="
          % (Z_RING, M_RING, name, zmin, mmin))
    first, indep_ge15 = {}, {}
    gen = passing = n_ge15 = n_a6_or_a9 = 0
    below = []   # rows that fail A1 only
    below_no_s1 = []
    for zs in range(zmin, SUN_MAX + 1):
        for zpa in range(zmin, RIM_MAX + 1):
            for zpb in range(zmin, min(RIM_MAX, Z_RING - 1) + 1):
                for n in N_A:
                    gen += 1
                    fails, v = eval_a(zs, zpa, zpb, Z_RING, n, M_RING, zmin, mmin)
                    if not fails:
                        passing += 1
                        continue
                    first[fails[0]] = first.get(fails[0], 0) + 1
                    if "A1" not in fails:
                        n_ge15 += 1
                        for k in fails:
                            indep_ge15[k] = indep_ge15.get(k, 0) + 1
                        if "A6" in fails or "A9" in fails:
                            n_a6_or_a9 += 1
                    elif fails == ["A1"]:
                        below.append(v)
                    elif fails == ["A1", "S1"]:
                        below_no_s1.append(v)
    print("  rows generated %d, rows passing %d" % (gen, passing))
    print_counts(first, A_ORDER)
    print("  rows inside the ratio window (pass A1): %d. Of these, failing each other check (a row can fail several):" % n_ge15)
    print("  " + "  ".join("%s %d" % (k, indep_ge15.get(k, 0)) for k in A_ORDER[1:]))
    print("  rows inside the ratio window failing A6 or A9: %d of %d" % (n_a6_or_a9, n_ge15))
    below.sort(key=lambda v: (-v["ratio"], v["n"], -v["zsmall"]))
    both = sorted(below + below_no_s1, key=lambda v: (-v["ratio"], v["n"]))
    if both:
        b = both[0]
        print("  highest ratio passing A2 to A12, S1 not applied: %.4f  %s N %d, sun-mesh module %.3f, reach %.1f, sun root %.2f"
              % (float(b["ratio"]), "/".join(map(str, b["teeth"])), b["n"], b["modules"][0], b["reach"], b["sun_root"]))
    print("  highest-ratio rows passing A2 to A12 and S1 (all fail A1):")
    md_header()
    shown, seen = [], set()
    for v in below:
        if v["ratio"] in seen:
            continue
        seen.add(v["ratio"])
        shown.append(v)
        if len(shown) == 4:
            break
    tag = "A20" if zmin == 20 else "A9"
    for k, v in enumerate(shown, 1):
        md_row(cells("%s-%d" % (tag, k), v, note_a(v)))
    print()
    return shown


# ---- Layout A, ring tooth count freed (Table A2) ---------------------------
def run_a_freed(name, zmin, mmin):
    print("== Layout A2, ring tooth count freed: ring %d to %d teeth at module %.1f, sun-mesh module %.1f to %.1f. Print floor %s: Zmin %d, m_min %.1f =="
          % (A2_RING[0], A2_RING[-1], M_RING, max(1.5, mmin), A2_MA_MAX, name, zmin, mmin))
    order = ["MA"] + [k for k in A_ORDER if k != "A12"]
    first = {}
    gen = passing_n = 0
    passing, below = [], []
    mlo = max(1.5, mmin)
    n_sun = SUN_MAX - zmin + 1
    n_rim = RIM_MAX - zmin + 1
    for zr in A2_RING:
        for zpb in range(zmin, min(RIM_MAX, zr - 1) + 1):
            aw = M_RING * (zr - zpb) / 2.0
            total = n_sun * n_rim * len(N_A)
            gen += total
            done = 0
            for zs in range(zmin, SUN_MAX + 1):
                lo = max(zmin, int(math.ceil(2.0 * aw / A2_MA_MAX - EPS)) - zs)
                hi = min(RIM_MAX, int(math.floor(2.0 * aw / mlo + EPS)) - zs)
                for zpa in range(lo, hi + 1):
                    for n in N_A:
                        done += 1
                        fails, v = eval_a(zs, zpa, zpb, zr, n, M_RING, zmin, mmin, ring_must_be_fixed=False)
                        if not fails:
                            passing_n += 1
                            passing.append(v)
                        else:
                            first[fails[0]] = first.get(fails[0], 0) + 1
                            if fails == ["A1"]:
                                below.append(v)
            first["MA"] = first.get("MA", 0) + total - done
    print("  rows generated %d, rows passing %d" % (gen, passing_n))
    print("  MA = sun-mesh module outside %.1f to %.1f" % (mlo, A2_MA_MAX))
    print_counts(first, order)
    tag = "A2-20" if zmin == 20 else "A2-9"
    if passing:
        rs = [v["ratio"] for v in passing]
        print("  ratio range of passing rows: %.4f to %.4f" % (float(min(rs)), float(max(rs))))
        ex = [v for v in passing if v["ratio"] == 16]
        print("  rows at 16 to 1 exactly: %d" % len(ex))
        print("  largest smallest-tooth count: %d over all passing rows, %d over the 16 to 1 rows"
              % (max(v["zsmall"] for v in passing), max(v["zsmall"] for v in ex) if ex else 0))
        print("  ring tooth counts in the passing set: %d to %d; rows with sun-mesh module 2.000: %d; by N: %s"
              % (min(v["teeth"][3] for v in passing), max(v["teeth"][3] for v in passing),
                 sum(1 for v in passing if abs(v["modules"][0] - 2.0) < 1e-9),
                 "  ".join("N %d: %d" % (n, sum(1 for v in passing if v["n"] == n)) for n in N_A)))
        big = max(passing, key=lambda v: v["reach"])
        print("  largest swept diameter in the passing set: %.3f (%s N %d); axial stack %.1f of %.2f, rim a %.1f inside %.2f"
              % (2 * big["reach"], "/".join(map(str, big["teeth"])), big["n"], 2 * FACE, AXIAL_MAX, FACE, ABOVE_HOUSING))
        shown = short_list(passing)
    else:
        below.sort(key=lambda v: (-v["ratio"], v["n"], -v["zsmall"]))
        print("  no row passes. Highest-ratio rows passing every check except A1:")
        shown, seen = [], set()
        for v in below:
            if v["ratio"] in seen:
                continue
            seen.add(v["ratio"])
            shown.append(v)
            if len(shown) == 4:
                break
    md_header()
    for k, v in enumerate(shown, 1):
        md_row(cells("%s-%d" % (tag, k), v, note_a(v)))
    print()
    return passing, shown


# ---- Layout B --------------------------------------------------------------
def run_b(name, zmin, mmin):
    print("== Layout B, Wolfrom, fixed ring Z3 %d at module %.1f. Print floor %s: Zmin %d, m_min %.1f =="
          % (Z_RING, M_RING, name, zmin, mmin))
    order = ["A4E"] + A_ORDER
    first = {}
    gen = 0
    passing = []
    plan_differs_pass = plan_differs_fail = 0
    n_rim = RIM_MAX - zmin + 1
    n_z4 = Z4_MAX - Z4_MIN + 1
    for z1 in range(zmin, SUN_MAX + 1):
        for z2a in range(zmin, RIM_MAX + 1):
            block = n_rim * n_z4 * len(N_B)
            gen += block
            e = z1 + 2 * z2a - Z_RING
            if not (E_MIN <= e <= E_MAX):
                first["A4E"] = first.get("A4E", 0) + block
                continue
            for z2b in range(zmin, RIM_MAX + 1):
                for z4 in range(Z4_MIN, Z4_MAX + 1):
                    for n in N_B:
                        fails, v = eval_b(z1, z2a, z2b, Z_RING, z4, n, M_RING, zmin, mmin)
                        if not fails:
                            passing.append(v)
                            if not v["a5_plan"]:
                                plan_differs_pass += 1
                        else:
                            first[fails[0]] = first.get(fails[0], 0) + 1
                            if fails == ["A5"] and v["a5_plan"]:
                                plan_differs_fail += 1
    print("  rows generated %d, rows passing %d" % (gen, len(passing)))
    print("  A4E = A4, E outside %d to %d (counted by block before the other checks)" % (E_MIN, E_MAX))
    print_counts(first, order)
    one = [v for v in passing if v["one_rim"]]
    two = [v for v in passing if not v["one_rim"]]
    print("  one-rim rows %d, two-rim rows %d" % (len(one), len(two)))
    for label, rows in (("one-rim", one), ("two-rim", two)):
        if rows:
            a = sorted(abs(v["ratio"]) for v in rows)
            print("  %s abs(ratio) %.4f to %.4f; output reversed %d, same direction %d; Z4 values %s"
                  % (label, float(a[0]), float(a[-1]), sum(1 for v in rows if v["ratio"] < 0),
                     sum(1 for v in rows if v["ratio"] > 0),
                     (sorted(set(v["teeth"][4] for v in rows)) if label == "one-rim" else
                      "%d to %d" % (min(v["teeth"][4] for v in rows), max(v["teeth"][4] for v in rows)))))
    print("  by N: " + "  ".join("N %d: %d" % (n, sum(1 for v in passing if v["n"] == n)) for n in N_B))
    print("  A5, two-rim rows: passing rows that the test-plan form (Z3 - Z4)/N rejects: %d; rows failing A5 alone that the test-plan form passes: %d"
          % (plan_differs_pass, plan_differs_fail))
    ex = sorted([v for v in passing if abs(v["ratio"]) == 16], key=t6_key)
    print("  rows at 16 to 1 exactly: %d (same direction %d, reversed %d)"
          % (len(ex), sum(1 for v in ex if v["ratio"] > 0), sum(1 for v in ex if v["ratio"] < 0)))
    print()
    return passing


def main():
    print("Step 25.3 candidate tooth sets")
    print("Thresholds: print floors %s; E %d to %d; D %d to %d; rows per band %d; sun root diameter at least %.1f"
          % (", ".join("%s Zmin %d m_min %.1f" % f for f in PRINT_FLOORS), E_MIN, E_MAX, D_MIN, D_MAX,
             ROWS_PER_BAND, SUN_ROOT_MIN))
    print("Generator bounds: Zs or Z1 from Zmin to %d; planet rims from Zmin to %d (layout A rim b below Zr); Z4 from %d to %d; N %s in layout A, %s in layout B"
          % (SUN_MAX, RIM_MAX, Z4_MIN, Z4_MAX, list(N_A), list(N_B)))
    print("Tip diameter m(Z + 2); root diameter m(Z - 2.5) external, m(Z + 2.5) ring; zero profile shift.")
    print()
    run_controls()

    for name, zmin, mmin in PRINT_FLOORS:
        run_a_fixed(name, zmin, mmin)
    for name, zmin, mmin in PRINT_FLOORS:
        run_a_freed(name, zmin, mmin)

    b_sets = {}
    for name, zmin, mmin in PRINT_FLOORS:
        b_sets[name] = run_b(name, zmin, mmin)

    # CSV: full passing set at the literature floor; the as-printed set is a subset of it.
    full = sorted(b_sets["literature"], key=t6_key)
    strict = set((v["teeth"], v["n"]) for v in b_sets["as-printed"])
    assert all(k in set((v["teeth"], v["n"]) for v in full) for k in strict)
    ids = {}
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "step25_3_candidates_layout_b.csv")
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(COLS)
        for k, v in enumerate(full, 1):
            rid = "B%05d" % k
            ids[(v["teeth"], v["n"])] = rid
            floor = "passes floor 20 / 2.0" if (v["teeth"], v["n"]) in strict else "passes floor 9 / 1.5 only"
            w.writerow(cells(rid, v, note_b(v) + "; " + floor))
    print("CSV: step25_3_candidates_layout_b.csv, %d rows (%d pass the as-printed floor)" % (len(full), len(strict)))
    print()

    for name, zmin, mmin in PRINT_FLOORS:
        rows = b_sets[name]
        print("== Layout B short list (T6), print floor %s: Zmin %d, m_min %.1f ==" % (name, zmin, mmin))
        md_header()
        sl = short_list(rows)
        for v in sl:
            md_row(cells(ids[(v["teeth"], v["n"])], v, note_b(v)))
        if rows:
            big = max(rows, key=lambda v: v["root4"])
            print("  largest output-ring root diameter in the passing set: %.3f (%s N %d); axial stack %.1f of %.2f"
                  % (big["root4"], "/".join(map(str, big["teeth"])), big["n"], 2 * FACE, AXIAL_MAX))
            bigs = max(sl, key=lambda v: v["root4"])
            print("  largest output-ring root diameter in the short list: %.3f (%s)" % (bigs["root4"], ids[(bigs["teeth"], bigs["n"])]))
        print()


if __name__ == "__main__":
    main()
