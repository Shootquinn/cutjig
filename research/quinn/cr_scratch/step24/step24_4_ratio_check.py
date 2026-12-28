"""Step 24.4 ratio check.

Recomputes by the Willis equation every ratio formula and worked tooth set
stated in gearbox_stepped_planet_wolfrom_note.md. Prints PASS or FAIL per line.

Willis relations used (Z = tooth count, w = speed, c = carrier):
  external mesh a-b:  Za*(wa - wc) + Zb*(wb - wc) = 0
  internal mesh p-r:  Zp*(wp - wc) - Zr*(wr - wc) = 0   (p external, r ring)
All arithmetic uses exact fractions.
"""
from fractions import Fraction as F
import random

results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS  " if ok else "FAIL  ") + name + ("  " + detail if detail else ""))


def solve(eqs, unknowns):
    """Solve a linear system. eqs: list of (dict var->coef, const) meaning sum = const."""
    n = len(unknowns)
    m = [[F(0)] * (n + 1) for _ in eqs]
    for i, (coef, const) in enumerate(eqs):
        for k, v in coef.items():
            m[i][unknowns.index(k)] += F(v)
        m[i][n] = F(const)
    row = 0
    for col in range(n):
        piv = next(r for r in range(row, len(m)) if m[r][col] != 0)
        m[row], m[piv] = m[piv], m[row]
        pv = m[row][col]
        m[row] = [x / pv for x in m[row]]
        for r in range(len(m)):
            if r != row and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[row])]
        row += 1
    return {u: m[i][n] for i, u in enumerate(unknowns)}


def ext(a, za, b, zb):
    # za*(wa-wc) + zb*(wb-wc) = 0  ->  za*wa + zb*wb - (za+zb)*wc = 0
    return ({a: za, b: zb, "wc": -(za + zb)}, 0)


def internal(p, zp, r, zr):
    # zp*(wp-wc) - zr*(wr-wc) = 0
    return ({p: zp, r: -zr, "wc": -(zp - zr)}, 0)


def simple_stage(zs, zp, zr):
    """Sun input (w=1), ring fixed (w=0), carrier output. Returns input/output."""
    eqs = [ext("ws", zs, "wp", zp), internal("wp", zp, "wr", zr),
           ({"ws": 1}, 1), ({"wr": 1}, 0)]
    s = solve(eqs, ["ws", "wp", "wr", "wc"])
    return F(1) / s["wc"]


def stepped_stage(zs, zpa, zpb, zr):
    """Sun-meshing step zpa, ring-meshing step zpb on one body (same wp)."""
    eqs = [ext("ws", zs, "wp", zpa), internal("wp", zpb, "wr", zr),
           ({"ws": 1}, 1), ({"wr": 1}, 0)]
    s = solve(eqs, ["ws", "wp", "wr", "wc"])
    return F(1) / s["wc"]


def wolfrom(z1, z2, z2b, z3, z4):
    """Sun z1 meshes planet rim z2. Rim z2 meshes fixed ring z3.
    Rim z2b (same body, same speed) meshes output ring z4. Input sun, output ring 4.
    One-rim planet: z2b = z2."""
    eqs = [ext("ws", z1, "wp", z2), internal("wp", z2, "w3", z3),
           internal("wp", z2b, "w4", z4),
           ({"ws": 1}, 1), ({"w3": 1}, 0)]
    s = solve(eqs, ["ws", "wp", "w3", "w4", "wc"])
    return F(1) / s["w4"]


def near(a, b, tol):
    return abs(float(a) - float(b)) <= tol


print("== Controls ==")
r1 = simple_stage(60, 20, 100)
check("B1 control 60/20/100 ring fixed sun in carrier out = 2.6667", near(r1, F(8, 3), 5e-5), f"got {float(r1):.4f}")
r2 = simple_stage(20, 40, 100)
check("B2 control 20/40/100 = 6.0000", near(r2, 6, 5e-5), f"got {float(r2):.4f}")
check("B3 control B1 x B2 in series = 16.0000", near(r1 * r2, 16, 5e-5), f"got {float(r1 * r2):.4f}")
geom_ok = (60 + 2 * 25 == 100)
check("B4 known-bad control: sun 60, planet 25, ring 100 rejected by Zr = Zs + 2*Zp (110 != 100)", not geom_ok,
      f"Zs+2Zp = {60 + 2 * 25}")
check("Geometry Zr = Zs + 2*Zp, stage 1 (60 + 40 = 100)", 60 + 2 * 20 == 100)
check("Geometry Zr = Zs + 2*Zp, stage 2 (20 + 80 = 100)", 20 + 2 * 40 == 100)

print("== Assembly (Zs + Zr)/N integer, equal spacing ==")
check("C4 current stage 1: (60+100)/5 = 32", F(160, 5).denominator == 1, f"{F(160, 5)}")
check("C4 current stage 2: (20+100)/3 = 40", F(120, 3).denominator == 1, f"{F(120, 3)}")
check("C5 known-bad control: 60/20/100 with 7 planets: 160/7 is not an integer", F(160, 7).denominator != 1,
      f"{float(F(160, 7)):.4f}")

print("== Simple-stage formula i = 1 + Zr/Zs against the Willis solver ==")
random.seed(24)
ok = True
for _ in range(200):
    zs = random.randint(8, 80)
    zp = random.randint(8, 60)
    zr = zs + 2 * zp
    ok &= simple_stage(zs, zp, zr) == 1 + F(zr, zs)
check("200 random simple stages: Willis solver equals 1 + Zr/Zs", ok)

print("== Stepped-planet single stage: i = 1 + (Zr*Zpa)/(Zs*Zpb) ==")
ok = True
for _ in range(300):
    zs = random.randint(8, 60)
    zpa = random.randint(8, 60)
    zpb = random.randint(8, 60)
    zr = random.randint(40, 200)
    got = stepped_stage(zs, zpa, zpb, zr)
    ok &= got == 1 + F(zr * zpa, zs * zpb)
check("300 random tuples: Willis solver equals 1 + (Zr*Zpa)/(Zs*Zpb)", ok)
check("B9 paraphrase: 1 + Zr/Zs * Zpa/Zpb equals 1 + (Zr*Zpa)/(Zs*Zpb)",
      (1 + F(100, 20) * F(30, 24)) == (1 + F(100 * 30, 20 * 24)))
check("Control Zpa = Zpb reduces to simple-stage 1 + Zr/Zs (Zs=20, Zpa=Zpb=40, Zr=100 -> 6)",
      stepped_stage(20, 40, 40, 100) == 6)
check("16:1 needs (Zr*Zpa)/(Zs*Zpb) = 15 (16 - 1)", 1 + 15 == 16)

print("== Wolfrom formulas ==")
ok1 = ok2 = ok3 = ok4 = True
for _ in range(300):
    z1 = random.randint(10, 40)
    z2 = random.randint(10, 40)
    z2b = random.randint(10, 40)
    z3 = random.randint(40, 120)
    z4 = z3 + random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
    got = wolfrom(z1, z2, z2b, z3, z4)
    # SRC-4 p.128 Fig. 3 form (two-rim planet), z2' = z2b
    f_src4 = (1 + F(z3, z1)) / (1 - F(z2b, z4) * F(z3, z2))
    # SRC-1 p.62 Eq. 1: z2a = z2, z2b = z2b, z3a = z3, z3b = z4
    f_src1 = (1 + F(z3, z1)) / (1 - F(z2b * z3, z2 * z4))
    ok1 &= got == f_src4
    ok2 &= got == f_src1
    # SRC-3 p.3 Eq. 5 with i12 = -z3/z1 and i1''2'' = z4/z3, one common planet gear
    if z2 == z2b:
        i12 = -F(z3, z1)
        i1pp = F(z4, z3)
        ok3 &= got == (1 - i12) * (i1pp / (i1pp - 1))
    # SRC-4 Eq. 8a: 1 + tI + tII + tI*tII, tI = z3/z1, tII = 1/((z2/z3)(z4/z2') - 1)
    tI = F(z3, z1)
    tII = 1 / (F(z2, z3) * F(z4, z2b) - 1)
    ok4 &= got == 1 + tI + tII + tI * tII
check("SRC-4 p.128 Fig. 3 formula equals Willis solver (300 tuples)", ok1)
check("SRC-1 p.62 Eq. 1 equals Willis solver (300 tuples)", ok2)
check("SRC-3 p.3 Eq. 5 equals Willis solver (one common planet, tuples with z2 = z2')", ok3)
check("SRC-4 p.130-131 Eq. 8a 1 + tI + tII + tI*tII equals Willis solver (300 tuples)", ok4)
ok = True
for _ in range(100):
    z1, z2 = random.randint(10, 40), random.randint(10, 40)
    z3 = random.randint(40, 120)
    z4 = z3 + random.choice([-4, -3, 3, 4])
    ok &= wolfrom(z1, z2, z2, z3, z4) == (1 + F(z3, z1)) / (1 - F(z3, z4))
check("SRC-4 p.128 Fig. 4 and SRC-1 p.64 Eq. 15, one-rim planet: (1 + z3/z1)/(1 - z3/z4)", ok)

print("== Worked tooth sets from the sources ==")
k = wolfrom(18, 22, 22, 60, 63)
check("SRC-4 p.134 Wolfrom 18/22/60/63 exact ratio = 91.000 (source prints 90.933)", near(k, 91, 5e-4),
      f"got {float(k):.4f}; source arithmetic 1 + 3.333 + 20 + 66.66 = {1 + 3.333 + 20 + 66.66:.3f}")
check("SRC-4 p.134 Wolfrom ratio positive (output turns with input)", k > 0)
h = wolfrom(20, 29, 29, 76, 80)
check("SRC-3 p.4 Wolfrom sun 20, planet 29, rings 76 and 80 ratio = 96.000 (source: about 100)", near(h, 96, 5e-4),
      f"got {float(h):.4f}")
check("SRC-3 p.4 sub-transmission basic ratios: i12 = -76/20 = -3.8, i1''2'' = 80/76 = 1.0526 (source 1.053)",
      near(-F(76, 20), -3.8, 1e-9) and near(F(80, 76), 1.053, 5e-4))
check("SRC-10 p.2 single stage 9/27/63, ring fixed, carrier out = 8.000", simple_stage(9, 27, 63) == 8,
      f"got {float(simple_stage(9, 27, 63)):.4f}")
check("SRC-5 p.47 Table 3.1 65/43/151 ratio = 3.3231; inverse 0.3009 matches printed m_c1 = 0.301",
      near(simple_stage(65, 43, 151), F(216, 65), 1e-9) and near(1 / simple_stage(65, 43, 151), 0.301, 5e-4),
      f"got {float(simple_stage(65, 43, 151)):.4f}, inverse {float(1 / simple_stage(65, 43, 151)):.4f}")
check("SRC-5 p.12 Table 1.1 41/34/109 ratio = 3.6585", near(simple_stage(41, 34, 109), F(150, 41), 1e-9),
      f"got {float(simple_stage(41, 34, 109)):.4f}")

print("== Assembly of the sourced Wolfrom sets ==")
check("SRC-1 p.63 Eq. 11 (z3a - z3b)/nw, 60 and 63 ring teeth, 3 planets: -3/3 = -1",
      F(60 - 63, 3).denominator == 1)
check("SRC-1 Eq. 11 for 60/63 admits only 1 or 3 planets (divisors of 3)",
      [n for n in range(1, 13) if F(60 - 63, n).denominator == 1] == [1, 3])
check("(z1 + z3)/n for 18/60 with 3 planets: 78/3 = 26", F(78, 3).denominator == 1)
check("SRC-1 Eq. 11 for rings 76 and 80, 4 planets: -4/4 = -1", F(76 - 80, 4).denominator == 1)
check("SRC-1 Eq. 11 for 76/80 admits only 1, 2 or 4 planets",
      [n for n in range(1, 13) if F(76 - 80, n).denominator == 1] == [1, 2, 4])
check("(z1 + z3)/n for 20/76 with 4 planets: 96/4 = 24", F(96, 4).denominator == 1)
check("Yoshida 9/27/63 with 3 planets: (9+63)/3 = 24", F(72, 3).denominator == 1)
check("Litvin 65/43/151 with 3 planets: (65+151)/3 = 72", F(216, 3).denominator == 1)
check("Litvin 41/34/109 with 5 shafts: (41+109)/5 = 30", F(150, 5).denominator == 1)

print("== Efficiency recomputes ==")
eta12_std = F(9975, 10000) * F(9981, 10000)
eta12_opt = F(9995, 10000) * F(9994, 10000)
std = (F(95, 100) / eta12_std - 1) / (F(95, 100) - 1)
opt = (F(95, 100) / eta12_opt - 1) / (F(95, 100) - 1)
check("SRC-3 p.5 Fig. 14 plus-transmission III standard geometry = 0.916 (printed 0.916)", near(std, 0.916, 5e-4),
      f"got {float(std):.4f}")
check("SRC-3 p.5 Fig. 14 plus-transmission III low-loss geometry = 0.979 (printed 0.979)", near(opt, 0.979, 5e-4),
      f"got {float(opt):.4f}")
i12 = -F(38, 10)
e12 = F(9932, 10000)
i1pp = F(1053, 1000)
e1pp = F(9989, 10000)
eta_w = ((i12 * e12 - 1) / (i12 - 1)) * ((i1pp - 1) / (i1pp - e1pp))
check("SRC-3 p.3 Eq. 4 with Fig. 10 and Fig. 12 values = 0.974 (text: about 0.97)", near(eta_w, 0.974, 2e-3),
      f"got {float(eta_w):.4f}")

# SRC-4 p.131-135 worked example
z1, z2, z3, z4 = 18, 22, 60, 63
psi1 = F(15, 100) * (F(1, z1) + F(1, z2)) + F(2, 10) * (F(1, z2) - F(1, z3))
psi2 = F(2, 10) * (F(2, z2) - F(1, z3) - F(1, z4))
check("SRC-4 p.134 psi_zI = 0.02091", near(psi1, 0.02091, 5e-5), f"got {float(psi1):.5f}")
check("SRC-4 p.134 psi_zII = 0.0117", near(psi2, 0.0117, 5e-5), f"got {float(psi2):.5f}")
e0I_exact = 1 - F(12, 10) * psi1
e0s_exact = 1 - F(13, 10) * psi2
check("SRC-4 p.134 eta0I = 0.9749 and eta*0II = 0.9848", near(e0I_exact, 0.9749, 5e-4) and near(e0s_exact, 0.9848, 5e-4),
      f"got {float(e0I_exact):.4f} and {float(e0s_exact):.4f}")
r = F(z4, z3)
e0II_src = (r - 1) / (r - F(98, 100))
check("SRC-4 p.135 eta0II = (63/60 - 1)/(63/60 - 0.98) = 0.7143", near(e0II_src, 0.7143, 5e-4),
      f"got {float(e0II_src):.4f}")
tI = F(z3, z1)
tII = 1 / (r - 1)
ik = 1 + tI + tII + tI * tII


def eta_total(e1, e2):
    return (1 + e1 * tI + e2 * tII + e1 * e2 * tI * tII) / ik


src_round = eta_total(F(97, 100), F(71, 100))
check("SRC-4 p.135 eta with rounded 0.97 and 0.71, exact ratio 91.000 = 0.707 (printed 0.7076 / 0.70)",
      near(src_round, 0.707, 2e-3), f"got {float(src_round):.4f}")
unr = eta_total(e0I_exact, (r - 1) / (r - e0s_exact))
check("DERIVED SRC-4 eta with unrounded intermediates (eta0I 0.9749, eta*0II 0.9848) = 0.763; differs from printed 0.70",
      near(unr, 0.763, 2e-3), f"got {float(unr):.4f}; eta0II unrounded {float((r - 1) / (r - e0s_exact)):.4f}")

print("== Current gearbox efficiency (DERIVED) ==")
check("0.97 x 0.97 = 0.9409 (SRC-4 p.131 design value per simple stage)", near(F(97, 100) ** 2, 0.9409, 5e-5))
lo_a = 1 - F(13, 10) * (F(15, 100) * (F(1, 60) + F(1, 20)) + F(2, 10) * (F(1, 20) - F(1, 100)))
hi_a = 1 - F(115, 100) * (F(15, 100) * (F(1, 60) + F(1, 20)) + F(2, 10) * (F(1, 20) - F(1, 100)))
lo_b = 1 - F(13, 10) * (F(15, 100) * (F(1, 20) + F(1, 40)) + F(2, 10) * (F(1, 40) - F(1, 100)))
hi_b = 1 - F(115, 100) * (F(15, 100) * (F(1, 20) + F(1, 40)) + F(2, 10) * (F(1, 40) - F(1, 100)))
check("SRC-4 Eq. 11-13 stage 1 (60/20/100): eta0 between 0.9766 and 0.9793",
      near(lo_a, 0.9766, 5e-4) and near(hi_a, 0.9793, 5e-4), f"got {float(lo_a):.4f} to {float(hi_a):.4f}")
check("SRC-4 Eq. 11-13 stage 2 (20/40/100): eta0 between 0.9815 and 0.9836",
      near(lo_b, 0.9815, 5e-4) and near(hi_b, 0.9836, 5e-4), f"got {float(lo_b):.4f} to {float(hi_b):.4f}")
check("Two stages in series: product between 0.958 and 0.963",
      near(lo_a * lo_b, 0.958, 1e-3) and near(hi_a * hi_b, 0.963, 1e-3),
      f"got {float(lo_a * lo_b):.4f} to {float(hi_a * hi_b):.4f}")

print("== Summary ==")
print(f"{sum(results)} PASS, {len(results) - sum(results)} FAIL of {len(results)}")
