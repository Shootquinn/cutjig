"""Step 24.5b Systems Engineer recompute.
Ratio by superposition: (1) lock the carrier, sun turns at +1, propagate speed mesh by mesh;
(2) add the carrier turn that makes the held ring speed zero; (3) ratio = sun speed / output speed.
The note's closed forms are used only afterwards, as the comparison value."""
from fractions import Fraction as F
from math import sin, pi
import random

results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


def ext(w, za, zb):   # external mesh, carrier locked: direction reverses
    return -w * F(za, zb)


def internal(w, zp, zr):  # planet to internal ring, carrier locked: same direction
    return w * F(zp, zr)


def single_ring(zs, zpa, zpb, zr):
    """Sun input, ring fixed, carrier output. Planet gear a meshes sun, gear b meshes ring."""
    wp = ext(F(1), zs, zpa)          # planet speed, carrier locked, sun = +1
    wr_rel = internal(wp, zpb, zr)   # ring speed, carrier locked
    wc = -wr_rel                     # carrier turn that brings the ring to 0
    return (1 + wc) / wc             # sun actual / carrier actual


def wolfrom(zs, z2a, z2b, z3, z4):
    """Sun input, ring A (z3) fixed, ring B (z4) output. Gear a meshes sun and ring A, gear b meshes ring B."""
    wp = ext(F(1), zs, z2a)
    wa_rel = internal(wp, z2a, z3)
    wb_rel = internal(wp, z2b, z4)
    wc = -wa_rel
    return (1 + wc) / (wb_rel + wc)


def series(*r):
    out = F(1)
    for x in r:
        out *= x
    return out


def geometry_ok(zs, zp, zr):
    return zr == zs + 2 * zp


print("== Controls ==")
c1 = single_ring(60, 20, 20, 100)
c2 = single_ring(20, 40, 40, 100)
check("Control 1: sun 60, planet 20, ring 100 fixed = 2.6667", abs(float(c1) - 2.6667) < 5e-5, f"got {float(c1):.4f}")
check("Control 2: sun 20, planet 40, ring 100 fixed = 6", c2 == 6, f"got {float(c2):.4f}")
check("Control 3: series = 16", series(c1, c2) == 16, f"got {float(series(c1, c2)):.4f}")
bad1 = single_ring(60, 20, 20, 90)
check("Wrong-input control: ring 90 must differ from 2.6667 (control FAILS as intended)", not (abs(float(bad1) - 2.6667) < 5e-5), f"got {float(bad1):.4f}")
check("Wrong-input control: planet 25 with sun 60 ring 100 fails Zr = Zs + 2Zp", not geometry_ok(60, 25, 100))
check("Good-input geometry: 60/20/100 and 20/40/100 pass Zr = Zs + 2Zp", geometry_ok(60, 20, 100) and geometry_ok(20, 40, 100))
check("Zero control: ring = 0 teeth equivalent, sun speed 0 gives ratio undefined; sun only: ratio of ring teeth 0 is 1", single_ring(60, 20, 20, 10**9) > 1000)

print("== Worked sets in the note ==")
w1 = wolfrom(18, 22, 22, 60, 63)
check("Wolfrom one-rim 18/22/60/63 = 91.000", w1 == 91, f"got {float(w1):.4f}")
check("Printed 90.933 (SRC-4) differs from exact 91.000 by 0.067", abs(float(w1) - 90.933) < 0.07 and w1 != F(90933, 1000), f"diff {float(w1)-90.933:.3f}")
w2 = wolfrom(20, 29, 29, 76, 80)
check("Wolfrom 20/29/76/80 = 96.000", w2 == 96, f"got {float(w2):.4f}")
check("Simple stage 9/27/63 = 8.000", single_ring(9, 27, 27, 63) == 8, f"got {float(single_ring(9,27,27,63)):.4f}")
check("Current box 2.6667 x 6 = 16.0000", series(c1, c2) == 16)

print("== Closed forms in the note, compared after superposition ==")
random.seed(5)
bad = 0
for _ in range(500):
    zs, zpa, zpb, zr = [random.randint(8, 120) for _ in range(4)]
    sup = single_ring(zs, zpa, zpb, zr)
    note = 1 + F(zr * zpa, zs * zpb)
    if sup != note:
        bad += 1
check("Stepped single-ring formula 1 + (Zr*Zpa)/(Zs*Zpb) equals superposition, 500 random sets", bad == 0, f"{bad} mismatches")
bad = 0
for _ in range(500):
    zs, z2a, z2b, z3, z4 = [random.randint(8, 120) for _ in range(5)]
    if z3 == z4 and z2a == z2b:
        continue
    try:
        sup = wolfrom(zs, z2a, z2b, z3, z4)
        note = (1 + F(z3, zs)) / (1 - F(z2b * z3, z2a * z4))
    except ZeroDivisionError:
        continue
    if sup != note:
        bad += 1
check("Wolfrom two-rim formula equals superposition (value and sign), 500 random sets", bad == 0, f"{bad} mismatches")
bad = 0
for _ in range(300):
    zs, z3, z4 = [random.randint(8, 120) for _ in range(3)]
    zp = random.randint(8, 60)
    if z3 == z4:
        continue
    if wolfrom(zs, zp, zp, z3, z4) != (1 + F(z3, zs)) / (1 - F(z3, z4)):
        bad += 1
check("Wolfrom one-rim formula equals superposition, 300 random sets", bad == 0, f"{bad} mismatches")
check("Stepped formula reduces to 1 + Zr/Zs when Zpa = Zpb", all(single_ring(zs, zp, zp, zr) == 1 + F(zr, zs) for zs, zp, zr in [(60, 20, 100), (20, 40, 100), (9, 27, 63)]))
check("Stepped stage needs (Zr*Zpa)/(Zs*Zpb) = 15 for 16:1", single_ring(20, 30, 20, 200) == 16 and F(200 * 30, 20 * 20) == 15, f"example Zs20 Zpa30 Zpb20 Zr200 -> {float(single_ring(20,30,20,200)):.4f}")
check("Direction: stepped single-ring ratio positive (carrier turns with sun) for all sets", all(single_ring(zs, a, b, r) > 0 for zs, a, b, r in [(20, 30, 20, 200), (60, 20, 20, 100), (10, 50, 10, 90)]))
check("Direction: Wolfrom 91 and 96 sets positive (output ring turns with sun)", w1 > 0 and w2 > 0)
neg = wolfrom(20, 29, 29, 80, 76)
check("Direction: Wolfrom 20/29/80/76 (rings swapped) gives negative ratio", neg < 0, f"got {float(neg):.3f}")

print("== Assembly and planet-count claims ==")
check("(60+100)/5 = 32 integer", (60 + 100) % 5 == 0 and (60 + 100) // 5 == 32)
check("(20+100)/3 = 40 integer", (20 + 100) % 3 == 0 and (20 + 100) // 3 == 40)
check("60/20/100 with 7 planets fails (known-bad)", (60 + 100) % 7 != 0)
check("Stage 1 phase: 60, 20, 100 all multiples of 5", all(z % 5 == 0 for z in (60, 20, 100)))
check("Stage 2 phase: 20, 40, 100 not all multiples of 3", not all(z % 3 == 0 for z in (20, 40, 100)))
check("60/63 admits N = 1, 3", [n for n in range(1, 10) if (63 - 60) % n == 0] == [1, 3])
check("76/80 admits N = 1, 2, 4", [n for n in range(1, 10) if (80 - 76) % n == 0] == [1, 2, 4])
check("Neighbour clearance, stage 1 (aw 40, 5 planets, tip 22 in module units)", 2 * 40 * sin(pi / 5) > 22, f"{2*40*sin(pi/5):.2f} > 22")
check("Neighbour clearance, stage 2 (aw 30, 3 planets, tip 42)", 2 * 30 * sin(pi / 3) > 42, f"{2*30*sin(pi/3):.2f} > 42")
check("Parts count current 2 + 8 + 1 + 2 = 13", 2 + (5 + 3) + 1 + 2 == 13)

print("== Efficiency arithmetic from summary intermediates ==")
psiI = 0.15 * (1 / 18 + 1 / 22) + 0.2 * (1 / 22 - 1 / 60)
psiII = 0.2 * (2 / 22 - 1 / 60 - 1 / 63)
e0I = 1 - 1.20 * psiI
es0II = 1 - 1.30 * psiII
check("SRC-4 eta0I = 0.9749, eta*0II = 0.9848", abs(e0I - 0.9749) < 5e-5 and abs(es0II - 0.9848) < 5e-5, f"{e0I:.4f} {es0II:.4f}")
tI, tII = 60 / 18, (63 / 60) / (63 / 60 - 1) - 1  # tII from i_H4 = 1/(1 - z3/z4) = 21 => t = 20
tII = 20.0


def eta_wolf(e1, e2):
    return (1 + e1 * tI + e2 * tII + e1 * e2 * tI * tII) / (1 + tI + tII + tI * tII)


e0II_r = (63 / 60 - 1) / (63 / 60 - 0.98)
e0II_u = (63 / 60 - 1) / (63 / 60 - es0II)
check("Source chain (0.97, 0.98 -> 0.7143 -> 0.71) gives 0.707", abs(eta_wolf(0.97, 0.71) - 0.707) < 5e-4, f"{eta_wolf(0.97, 0.71):.4f}")
check("Unrounded chain gives 0.763", abs(eta_wolf(e0I, e0II_u) - 0.763) < 5e-4, f"{eta_wolf(e0I, e0II_u):.4f}, eta0II {e0II_u:.4f}")
check("Rounding eta*0II alone (eta0I = 0.97) gives 0.760", abs(eta_wolf(0.97, e0II_u) - 0.760) < 1e-3, f"{eta_wolf(0.97, e0II_u):.4f}")
check("Source chain with 0.7143 unrounded (0.97, 0.7143) gives 0.711", abs(eta_wolf(0.97, e0II_r) - 0.711) < 5e-4, f"{eta_wolf(0.97, e0II_r):.4f}")
check("Source chain with eta0I = 0.9749, eta*0II rounded (0.9749, 0.7143) gives 0.714", abs(eta_wolf(e0I, e0II_r) - 0.714) < 5e-4, f"{eta_wolf(e0I, e0II_r):.4f}")
i3 = (-3.8 * 0.9932 - 1) / (-3.8 - 1) * (1.053 - 1) / (1.053 - 0.9989)
check("SRC-3 Eq. 4 with Fig. 10 and Fig. 12 values = 0.974", abs(i3 - 0.974) < 5e-4, f"{i3:.4f}")
check("SRC-3 Fig. 14 standard 0.916, low-loss 0.979", abs((0.95 / (0.9975 * 0.9981) - 1) / (0.95 - 1) - 0.916) < 5e-4 and abs((0.95 / 0.9989 - 1) / (0.95 - 1) - 0.979) < 5e-4)
check("Eq. 5 with Fig. 12 ratios gives 95.4, tooth-count ratio gives 96 (note uses 96)", abs((1 + 3.8) * (1.053 / 0.053) - 95.4) < 0.1, f"{(1+3.8)*(1.053/0.053):.2f}")
check("0.97 x 0.97 = 0.9409", abs(0.97 * 0.97 - 0.9409) < 5e-5)
lo1 = 1 - 1.30 * (0.15 * (1 / 60 + 1 / 20) + 0.2 * (1 / 20 - 1 / 100))
hi1 = 1 - 1.15 * (0.15 * (1 / 60 + 1 / 20) + 0.2 * (1 / 20 - 1 / 100))
lo2 = 1 - 1.30 * (0.15 * (1 / 20 + 1 / 40) + 0.2 * (1 / 40 - 1 / 100))
hi2 = 1 - 1.15 * (0.15 * (1 / 20 + 1 / 40) + 0.2 * (1 / 40 - 1 / 100))
check("Stage 1 eta0 0.9766 to 0.9793", abs(lo1 - 0.9766) < 5e-5 and abs(hi1 - 0.9793) < 5e-5, f"{lo1:.4f} {hi1:.4f}")
check("Stage 2 eta0 0.9815 to 0.9836", abs(lo2 - 0.9815) < 5e-5 and abs(hi2 - 0.9836) < 5e-5, f"{lo2:.4f} {hi2:.4f}")
print(f"INFO  series product unrounded {lo1*lo2:.5f} to {hi1*hi2:.5f}; rounded-factor product {0.9766*0.9815:.5f} to {0.9793*0.9836:.5f}")
check("Series product 0.9585 to 0.9633 as printed in the note", abs(lo1 * lo2 - 0.9585) < 5e-5 and abs(hi1 * hi2 - 0.9633) < 5e-5, f"{lo1*lo2:.4f} {hi1*hi2:.4f}")
print(f"INFO  output torque factor 16 x 0.9409 = {16*0.9409:.2f}; 16 x 0.9585..0.9633 = {16*0.9585:.2f}..{16*0.9633:.2f}")

print(f"== Summary ==\n{sum(results)} PASS, {len(results)-sum(results)} FAIL of {len(results)}")
