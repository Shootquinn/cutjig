"""Step 25.4 Systems Engineer recompute of gearbox_redesign_candidates.md.
Standard library only. Written from step25_2_software_engineer_test_plan.md (A1 to A12, T1 to T8),
the S1 sun-wall value in the deliverable header, and the Willis ratio forms.
Equal spacing (A5) is decided by direct placement of N identical planets by angle."""
import csv
import os
import re
import sys
from fractions import Fraction as F
from math import gcd, sin, pi

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
DELIV = os.path.join(ROOT, "gearbox_redesign_candidates.md")
CSVF = os.path.join(HERE, "step25_3_candidates_layout_b.csv")

MR = 2                       # ring mesh module
BORE_R = 110                 # D220 bore radius
RING_ROOT = F(203992, 1000)  # fixed ring root diameter
SUN_ROOT_MIN = F(49, 2)      # 24.5
FLOORS = {"as-printed": (20, F(2)), "literature": (9, F(3, 2))}
BANDS = [(15, 20), (20, 30), (30, 50), (50, 75), (75, 100)]
SIN = {n: sin(pi / n) for n in (3, 4, 5)}
diffs = []      # every difference found
nchecked = {}


def out(s=""):
    print(s)


def claim(name, mine, theirs):
    ok = mine == theirs
    if not ok:
        diffs.append(f"{name}: deliverable/log {theirs}, recompute {mine}")
    out(f"{'OK   ' if ok else 'DIFF '} {name}: recompute {mine}; deliverable/log {theirs}")
    return ok


# ---------------------------------------------------------------- placement
def fold(x):
    f = x - (x.numerator // x.denominator)
    return min(f, 1 - f)


def place_exact(N, za, zb, rim_a, rim_b):
    """Direct placement, angles in turns, exact fractions.
    rim_a, rim_b: members on each rim as (Z, sign); sign +1 external gear (sun), -1 internal ring.
    With a member held and the carrier at theta, a planet rim of zp teeth in mesh with it has
    absolute orientation phi = theta * (1 + sign * Z / zp), modulo one pitch 1/zp.
    Planet 0 at theta 0, phi 0 sets every member phase and the rim-a to rim-b relation.
    Planet k is the same body at theta k/N; it may be turned by whole rim-a pitches (index j)
    on the first rim-a member. Residuals to the other members are in tooth pitches, 0 = in mesh."""
    rz, rs = rim_a[0]
    res_all = []
    for k in range(N):
        th = F(k, N)
        best = None
        for j in range(za):
            phi = th * (1 + F(rs * rz, za)) + F(j, za)
            res = [fold((phi - th * (1 + F(s * Z, za))) * za) for Z, s in rim_a[1:]]
            res += [fold((phi - th * (1 + F(s * Z, zb))) * zb) for Z, s in rim_b]
            w = max(res)
            if best is None or w < best[0]:
                best = (w, j, res)
        res_all.append(best)
    return all(b[0] == 0 for b in res_all), res_all


_pc = {}


def place_fast(N, za, zb, rim_a, rim_b):
    """Same test in integers. Residual on a rim-b member, in rim-b pitches:
    k * (zb*rs*rz - za*s*Z) / (N*za) + j*zb/za. On a rim-a member: k * (rs*rz - s*Z) / N."""
    rz, rs = rim_a[0]
    for Z, s in rim_a[1:]:
        if (rs * rz - s * Z) % N:
            return False
    for Z, s in rim_b:
        mod = N * za
        M = (zb * rs * rz - za * s * Z) % mod
        key = (N, za, zb, M)
        r = _pc.get(key)
        if r is None:
            r = True
            step = (zb * N) % mod
            for k in range(1, N):
                v = (k * M) % mod
                hit = False
                for _ in range(za):
                    if v == 0:
                        hit = True
                        break
                    v = (v + step) % mod
                if not hit:
                    r = False
                    break
            _pc[key] = r
        if not r:
            return False
    return True


def place_A(zs, zpa, zpb, zr, N, exact=False):
    f = place_exact if exact else place_fast
    return f(N, zpa, zpb, [(zs, +1)], [(zr, -1)])


def place_B(z1, z2a, z2b, z3, z4, N, exact=False):
    f = place_exact if exact else place_fast
    return f(N, z2a, z2b, [(z3, -1), (z1, +1)], [(z4, -1)])


# ---------------------------------------------------------------- ratios by superposition
def ratio_A(zs, zpa, zpb, zr):
    wp = -F(zs, zpa)            # carrier locked, sun +1
    wr = wp * F(zpb, zr)
    wc = -wr
    return (1 + wc) / wc


def ratio_B(z1, z2a, z2b, z3, z4):
    wp = -F(z1, z2a)
    wa = wp * F(z2a, z3)
    wb = wp * F(z2b, z4)
    wc = -wa
    if wb + wc == 0:
        return None
    return (1 + wc) / (wb + wc)


# ---------------------------------------------------------------- row values
def row_A(zs, zpa, zpb, zr, N):
    aw = F(MR * (zr - zpb), 2)
    ma = 2 * aw / (zs + zpa)
    reach = aw + ma * (zpa + 2) / 2
    gap = 2 * float(aw) * SIN[N] - max(float(ma) * (zpa + 2), MR * (zpb + 2))
    return dict(tc=f"{zs}/{zpa}/{zpb}/{zr}", N=N, ratio=ratio_A(zs, zpa, zpb, zr), m1=ma, m2=F(MR), aw=aw,
                small=min(zs, zpa, zpb), gap=gap, margin=BORE_R - reach, parts=N + 3,
                phase=all(z % N == 0 for z in (zs, zpa, zpb, zr)), reach=reach,
                sunroot=ma * (zs - F(5, 2)), key=(zs, zpa, zpb, zr, N))


def row_B(z1, z2a, z2b, z3, z4, N):
    aw = F(MR * (z1 + z3), 4)
    one = z2a == z2b
    m4 = F(MR) if one else 2 * aw / (z4 - z2b)
    gap = 2 * float(aw) * SIN[N] - max(MR * (z2a + 2), float(m4) * (z2b + 2))
    return dict(tc=f"{z1}/{z2a}/{z2b}/{z3}/{z4}", N=N, ratio=ratio_B(z1, z2a, z2b, z3, z4), m1=F(MR), m2=m4, aw=aw,
                small=min(z1, z2a, z2b), gap=gap, margin=RING_ROOT - m4 * (z4 + F(5, 2)), parts=N + 4,
                phase=all(z % N == 0 for z in (z1, z2a, z2b, z3, z4)), one=one,
                E=z1 + 2 * z2a - z3, D=abs(z4 - z3), root=m4 * (z4 + F(5, 2)), key=(z1, z2a, z2b, z3, z4, N))


# ---------------------------------------------------------------- Layout A enumeration
def eval_A(zs, zpa, zpb, zr, N, mnum, mden):
    aw = zr - zpb                      # module 2.0 ring mesh
    S = zs + zpa
    a1 = not (14 * zs * zpb <= zr * zpa <= 99 * zs * zpb)
    a5 = not place_A(zs, zpa, zpb, zr, N)
    a6 = 2 * aw * SIN[N] - max(2 * aw * (zpa + 2) / S, 2 * (zpb + 2)) <= 1e-12
    a8 = 2 * aw * mden < mnum * S
    a9 = aw * (S + zpa + 2) > BORE_R * S
    s1 = 2 * aw * (2 * zs - 5) < 49 * S
    return a1, a5, a6, a8, a9, s1


NAMES_A = ("A1", "A5", "A6", "A8", "A9", "S1")


def run_A(floor, rings, window):
    """window: True applies the Table A2 sun-mesh module window m_min to 2.0 before the other checks."""
    zmin, mmin = FLOORS[floor]
    mnum, mden = mmin.numerator, mmin.denominator
    gen = 0
    first = dict.fromkeys(("MA",) + NAMES_A, 0)
    inwin = 0
    inwin_fail = dict.fromkeys(NAMES_A, 0)
    inwin_a6a9 = 0
    passing, not_a1, not_a1_nos1 = [], [], []
    a5_disagree = 0
    for zr in rings:
        zpb_hi = min(120, zr - 1)
        nb = zpb_hi - zmin + 1
        gen += (80 - zmin + 1) * (120 - zmin + 1) * nb * 2
        for zs in range(zmin, 81):
            for zpa in range(zmin, 121):
                S = zs + zpa
                if window:
                    # mmin <= 2*aw/S <= 2  ->  aw from ceil(mmin*S/2) to S
                    lo = -((-mnum * S) // (2 * mden))
                    zpbs = range(max(zmin, zr - S), min(zpb_hi, zr - lo) + 1)
                else:
                    zpbs = range(zmin, zpb_hi + 1)
                for zpb in zpbs:
                    for N in (3, 4):
                        f = eval_A(zs, zpa, zpb, zr, N, mnum, mden)
                        form = (zs * zpb + zr * zpa) % (N * gcd(zpa, zpb)) == 0
                        if form == f[1]:
                            a5_disagree += 1
                        if window:
                            first["MA"] -= 1    # counted below as gen minus rows inside the window
                        for nm, bad in zip(NAMES_A, f):
                            if bad:
                                first[nm] += 1
                                break
                        else:
                            passing.append(row_A(zs, zpa, zpb, zr, N))
                        if not f[0]:
                            inwin += 1
                            for nm, bad in zip(NAMES_A, f):
                                if bad:
                                    inwin_fail[nm] += 1
                            if f[2] or f[4]:
                                inwin_a6a9 += 1
                        else:
                            if not any(f[1:5]):
                                not_a1_nos1.append((zs, zpa, zpb, zr, N))
                                if not f[5]:
                                    not_a1.append((zs, zpa, zpb, zr, N))
    first["MA"] = gen + first["MA"] if window else 0
    return dict(gen=gen, first=first, inwin=inwin, inwin_fail=inwin_fail, inwin_a6a9=inwin_a6a9,
                passing=passing, not_a1=not_a1, not_a1_nos1=not_a1_nos1, a5_disagree=a5_disagree)


# ---------------------------------------------------------------- Layout B enumeration
NAMES_B = ("A1", "A4", "A5", "A6", "A8", "A9", "S1")


def run_B(floor):
    zmin, mmin = FLOORS[floor]
    z3 = 100
    n1, n2 = 80 - zmin + 1, 120 - zmin + 1
    gen = n1 * n2 * n2 * 71 * 3
    first = dict.fromkeys(("A4E",) + NAMES_B, 0)
    passing = []
    tp_rejects_pass = []     # pass every check by placement; test-plan form (Z3 - Z4)/N not integer
    tp_passes_fail = []      # fail A5 alone by placement; test-plan form integer
    eng_vs_place = 0
    blocks = 0
    for z1 in range(zmin, 81):
        for z2a in range(zmin, 121):
            E = z1 + 2 * z2a - z3
            if not 0 <= E <= 2:
                continue
            blocks += 1
            aw2 = z1 + z3                # 2 * aw
            for z2b in range(zmin, 121):
                one = z2b == z2a
                for z4 in range(60, 131):
                    den = z2a * z4 - z2b * z3
                    num = (z1 + z3) * z2a * z4
                    a1 = den == 0 or not (15 * z1 * abs(den) <= num <= 100 * z1 * abs(den))
                    if one:
                        a4 = not 1 <= abs(z4 - z3) <= 4
                        m4 = F(MR)
                    else:
                        a4 = z4 <= z2b
                        m4 = None if a4 else F(aw2, z4 - z2b)
                    if m4 is None:
                        a8 = a9 = False
                    else:
                        a8 = m4 < mmin
                        a9 = m4 * (2 * z4 + 5) > 2 * RING_ROOT
                    s1 = MR * (2 * z1 - 5) < 2 * SUN_ROOT_MIN
                    for N in (3, 4, 5):
                        if a1:
                            first["A1"] += 1
                            continue
                        if a4:
                            first["A4"] += 1
                            continue
                        a5 = not place_B(z1, z2a, z2b, z3, z4, N)
                        sun = (z1 + z3) % N == 0
                        eng = sun and (z2a * z4 - z2b * z3) % (N * gcd(z2a, z2b)) == 0
                        tp = sun and (z3 - z4) % N == 0
                        if eng == a5:
                            eng_vs_place += 1
                        a6 = aw2 * SIN[N] - max(MR * (z2a + 2), float(m4) * (z2b + 2)) <= 1e-12
                        rest = a6 or a8 or a9 or s1
                        if not rest:
                            if not a5 and not tp:
                                tp_rejects_pass.append((z1, z2a, z2b, z3, z4, N))
                            if a5 and tp:
                                tp_passes_fail.append((z1, z2a, z2b, z3, z4, N))
                        for nm, bad in zip(NAMES_B[2:], (a5, a6, a8, a9, s1)):
                            if bad:
                                first[nm] += 1
                                break
                        else:
                            passing.append(row_B(z1, z2a, z2b, z3, z4, N))
    first["A4E"] = gen - blocks * n2 * 71 * 3
    return dict(gen=gen, first=first, passing=passing, tp_rejects_pass=tp_rejects_pass,
                tp_passes_fail=tp_passes_fail, eng_vs_place=eng_vs_place)


# ---------------------------------------------------------------- short lists
def band_of(r):
    a = abs(r)
    for i, (lo, hi) in enumerate(BANDS):
        if lo <= a < hi or (i == len(BANDS) - 1 and a == hi):
            return i
    return None


def sort_key(r):
    return (0 if r.get("one") else 1, r["N"], -r["small"], -min(r["m1"], r["m2"]), r["key"][:-1])


def short_list(rows, per=3, n16=4):
    rows = sorted(rows, key=sort_key)
    shown = [r for r in rows if abs(r["ratio"]) == 16][:n16]
    ids = {r["key"] for r in shown}
    for b in range(len(BANDS)):
        seen = {abs(r["ratio"]) for r in shown if band_of(r["ratio"]) == b}
        n = 0
        for r in rows:
            if n == per:
                break
            if band_of(r["ratio"]) != b or r["key"] in ids or abs(r["ratio"]) in seen:
                continue
            shown.append(r)
            ids.add(r["key"])
            seen.add(abs(r["ratio"]))
            n += 1
    return shown


# ---------------------------------------------------------------- deliverable parsing and row compare
COLS = ["row ID", "layout and planet type", "N", "tooth counts", "ratio", "module of each mesh", "aw",
        "smallest tooth count", "planet gap", "radial margin", "part count", "in-phase", "notes"]


def parse_deliverable():
    tables, cur, lines = {}, None, open(DELIV, encoding="utf-8").read().splitlines()
    for i, ln in enumerate(lines):
        m = re.match(r"## (Table \w+)", ln)
        if m:
            cur = m.group(1)
            tables[cur] = dict(header=None, sep=False, rows=[])
        elif ln.startswith("## "):
            cur = None
        if cur and ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if cells[0] == "row ID":
                tables[cur]["header"] = cells
            elif set(cells[0]) <= set("-: "):
                tables[cur]["sep"] = True
            else:
                tables[cur]["rows"].append(cells)
    return tables, lines


def compare_row(label, cells, layout):
    """Recompute every column of one printed row from its tooth counts and N. Returns list of differences."""
    d = dict(zip(COLS, cells))
    z = [int(x) for x in d["tooth counts"].split("/")]
    N = int(d["N"])
    r = row_A(*z, N) if layout == "A" else row_B(*z, N)
    bad = []

    def num(col, mine, tol=0.001):
        t = float(d[col])
        if abs(t - float(mine)) > tol + 1e-9:
            bad.append(f"{label} {d['row ID']} {col}: table {d[col]}, recompute {float(mine):.4f}")

    def same(col, mine):
        if d[col] != mine:
            bad.append(f"{label} {d['row ID']} {col}: table {d[col]}, recompute {mine}")

    if f"{float(r['ratio']):+.4f}" != d["ratio"]:
        bad.append(f"{label} {d['row ID']} ratio: table {d['ratio']}, recompute {float(r['ratio']):+.4f}")
    ma, mb = d["module of each mesh"].split("/")
    if abs(float(ma) - float(r["m1"])) > 0.001 + 1e-9 or abs(float(mb) - float(r["m2"])) > 0.001 + 1e-9:
        bad.append(f"{label} {d['row ID']} modules: table {d['module of each mesh']}, "
                   f"recompute {float(r['m1']):.3f} / {float(r['m2']):.3f}")
    num("aw", r["aw"])
    same("smallest tooth count", str(r["small"]))
    num("planet gap", r["gap"])
    num("radial margin", r["margin"])
    same("part count", str(r["parts"]))
    same("in-phase", "yes" if r["phase"] else "no")
    notes = d["notes"]
    if layout == "A":
        same("layout and planet type", "A stepped")
        want = [] if r["m1"] == 2 else [f"sun-mesh module {float(r['m1']):.3f}"]
        if r["reach"] > 97:
            want.append("rim a above the ring housing (z above 1793.19)")
    else:
        same("layout and planet type", "B one-rim" if r["one"] else "B two-rim")
        want = [f"E {r['E']}"]
        want.append(f"D {r['D']}" if r["one"] else f"output-ring module {float(r['m2']):.3f}")
        want.append("output reversed" if r["ratio"] < 0 else "output same direction")
    got = [x.strip() for x in notes.split(";") if not x.strip().startswith("passes floor")]
    if got != want:
        bad.append(f"{label} {d['row ID']} notes: table '{notes}', recompute '{'; '.join(want)}'")
    return r, bad


def fmt(r):
    return f"{r['tc']} N {r['N']} ratio {float(r['ratio']):+.4f}"


# ================================================================= run
def main():
    out("Step 25.4 recompute")
    out()
    out("== Controls (test plan C1 to C5) ==")
    claim("C1 ratio 60/20/100", ratio_A(60, 20, 20, 100), F(8, 3))
    claim("C1 ratio 20/40/100", ratio_A(20, 40, 40, 100), F(6))
    claim("C1 placement 60/20/100 N 5, 20/40/100 N 3", (place_A(60, 20, 20, 100, 5, True)[0], place_A(20, 40, 40, 100, 3, True)[0]), (True, True))
    claim("C2 gaps", (round(2 * 80 * SIN[5] - 44, 2), round(2 * 60 * SIN[3] - 84, 2)), (50.05, 19.92))
    claim("C3 placement 60/20/100 N 7", place_exact(7, 20, 20, [(60, 1)], [(100, -1)])[0], False)
    claim("C3 gap 20/40/100 N 5 negative", 2 * 60 * SIN[5] - 84 < 0, True)
    claim("C4 ratios", (ratio_B(18, 22, 22, 60, 63), ratio_B(20, 29, 29, 76, 80)), (F(91), F(96)))
    claim("C4 placement 18/22/60/63 N 3, 20/29/76/80 N 4", (place_B(18, 22, 22, 60, 63, 3, True)[0], place_B(20, 29, 29, 76, 80, 4, True)[0]), (True, True))
    claim("C4 placement known-bad 18/22/60/63 N 4, 20/29/76/80 N 3", (place_B(18, 22, 22, 60, 63, 4, True)[0], place_B(20, 29, 29, 76, 80, 3, True)[0]), (False, False))
    claim("C5 ratio 9/27/63", ratio_A(9, 27, 27, 63), F(8))

    tables, lines = parse_deliverable()
    text = "\n".join(lines)

    # ------------------------------------------------------------ Layout A fixed ring
    A = {}
    for floor in FLOORS:
        out()
        out(f"== Layout A, fixed 100-tooth ring, floor {floor} ==")
        a = A[floor] = run_A(floor, [100], False)
        out(f"  generated {a['gen']}, passing {len(a['passing'])}")
        out("  first failing check: " + "  ".join(f"{k} {v}" for k, v in a["first"].items() if k != "MA"))
        out(f"  inside the ratio window {a['inwin']}; failing each: " + "  ".join(f"{k} {v}" for k, v in a["inwin_fail"].items() if k != "A1"))
        out(f"  inside the ratio window failing A6 or A9: {a['inwin_a6a9']}")
        out(f"  A5 formula against placement, rows that disagree: {a['a5_disagree']}")
        top = sorted((row_A(*k) for k in a["not_a1"]), key=lambda r: -r["ratio"])[:4]
        top0 = sorted((row_A(*k) for k in a["not_a1_nos1"]), key=lambda r: -r["ratio"])[:1]
        a["top"], a["top0"] = top, top0
        for r in top:
            out(f"  passes A2 to A12 and S1: {fmt(r)} m_a {float(r['m1']):.3f} gap {r['gap']:.3f} margin {float(r['margin']):.3f}")
        out(f"  highest, S1 not applied: {fmt(top0[0])} m_a {float(top0[0]['m1']):.3f} reach {float(top0[0]['reach']):.1f} sun root {float(top0[0]['sunroot']):.2f}")
    exp = {"as-printed": (985760, 0, dict(A1=975080, A5=6763, A6=2584, A8=1331, A9=2, S1=0), 10680, "20/43/37/100", "6.8108", "20/43/37/100", "6.8108"),
           "literature": (1467648, 0, dict(A1=1350042, A5=81372, A6=24991, A8=6568, A9=4675, S1=0), 117606, "16/51/39/100", "9.1731", "12/60/41/100", "13.1951")}
    out()
    for floor, (g, p, ff, iw, t1, r1, t0, r0) in exp.items():
        a = A[floor]
        claim(f"A {floor} generated", a["gen"], g)
        claim(f"A {floor} passing", len(a["passing"]), p)
        claim(f"A {floor} first-fail counts", {k: v for k, v in a["first"].items() if k != "MA"}, ff)
        claim(f"A {floor} in-window rows, and of these failing A6 or A9", (a["inwin"], a["inwin_a6a9"]), (iw, iw))
        claim(f"A {floor} highest ratio with S1", (a["top"][0]["tc"], f"{float(a['top'][0]['ratio']):.4f}"), (t1, r1))
        claim(f"A {floor} highest ratio without S1", (a["top0"][0]["tc"], f"{float(a['top0'][0]['ratio']):.4f}"), (t0, r0))

    # ------------------------------------------------------------ Table A2
    A2 = {}
    for floor in FLOORS:
        out()
        out(f"== Table A2, ring 60 to 100, sun-mesh module window, floor {floor} ==")
        a = A2[floor] = run_A(floor, range(60, 101), True)
        p = a["passing"]
        out(f"  generated {a['gen']}, passing {len(p)}")
        out("  first failing check: " + "  ".join(f"{k} {v}" for k, v in a["first"].items()))
        out(f"  A5 formula against placement, rows that disagree: {a['a5_disagree']}")
        if p:
            rr = sorted(r["ratio"] for r in p)
            p16 = [r for r in p if r["ratio"] == 16]
            big = max(p, key=lambda r: r["reach"])
            a["stats"] = dict(rmin=f"{float(rr[0]):.2f}", rmax=f"{float(rr[-1]):.2f}", n16=len(p16),
                              rings=(min(r["key"][3] for r in p), max(r["key"][3] for r in p)),
                              small=max(r["small"] for r in p), small16=max(r["small"] for r in p16),
                              n3=sum(r["N"] == 3 for r in p), n4=sum(r["N"] == 4 for r in p),
                              m2=sum(r["m1"] == 2 for r in p), swept=f"{float(2 * big['reach']):.3f}")
            out(f"  {a['stats']}  largest swept: {fmt(big)}")
        else:
            top = sorted((row_A(*k) for k in a["not_a1"]), key=lambda r: -r["ratio"])[:4]
            a["top"] = top
            for r in top:
                out(f"  passes all but A1: {fmt(r)}")
    out()
    a = A2["as-printed"]
    claim("A2 as-printed generated, passing", (a["gen"], len(a["passing"])), (30312120, 0))
    claim("A2 as-printed first-fail counts", a["first"], dict(MA=30287438, A1=24672, A5=6, A6=3, A8=0, A9=1, S1=0))
    claim("A2 as-printed highest ratio", (a["top"][0]["tc"], a["top"][0]["N"], f"{float(a['top'][0]['ratio']):.2f}"), ("20/43/20/83", 3, "9.92"))
    a = A2["literature"]
    claim("A2 literature generated, passing", (a["gen"], len(a["passing"])), (46948608, 1999))
    claim("A2 literature first-fail counts", a["first"], dict(MA=43912776, A1=2602032, A5=304449, A6=75124, A8=0, A9=46455, S1=5773))
    claim("A2 literature lead and common-line values", a["stats"],
          dict(rmin="15.00", rmax="25.61", n16=23, rings=(60, 78), small=17, small16=15, n3=1798, n4=201, m2=119, swept="220.000"))

    # ------------------------------------------------------------ Layout B
    B = {}
    for floor in FLOORS:
        out()
        out(f"== Layout B, Wolfrom, fixed ring 100, floor {floor} ==")
        b = B[floor] = run_B(floor)
        p = b["passing"]
        one = [r for r in p if r["one"]]
        two = [r for r in p if not r["one"]]
        big = max(p, key=lambda r: r["root"])
        b["stats"] = dict(one=len(one), two=len(two),
                          one_r=(f"{float(max(r['ratio'] for r in one)):.2f}", f"{float(min(r['ratio'] for r in one)):.2f}"),
                          two_r=(f"{float(min(r['ratio'] for r in two)):+.2f}", f"{float(max(r['ratio'] for r in two)):+.2f}"),
                          byN=tuple(sum(r["N"] == n for r in p) for n in (3, 4, 5)),
                          n16=sum(abs(r["ratio"]) == 16 for r in p), root=f"{float(big['root']):.3f}", root_tc=(big["tc"], big["N"]))
        out(f"  generated {b['gen']}, passing {len(p)}")
        out("  first failing check: " + "  ".join(f"{k} {v}" for k, v in b["first"].items()))
        out(f"  {b['stats']}")
        out(f"  one-rim Z4 {sorted({r['key'][4] for r in one})}; two-rim Z4 {min(r['key'][4] for r in two)} to {max(r['key'][4] for r in two)}; two-rim ratio signs {sorted({r['ratio'] > 0 for r in two})}")
        out(f"  A5, 25.3 form (Z2a*Z4 - Z2b*Z3)/(N*gcd) against placement, rows that disagree: {b['eng_vs_place']}")
        out(f"  A5, test-plan form (Z3 - Z4)/N: passing rows it rejects {len(b['tp_rejects_pass'])}; rows failing A5 alone that it passes {len(b['tp_passes_fail'])}")
    out()
    b = B["as-printed"]
    claim("B as-printed generated, passing", (b["gen"], len(b["passing"])), (132541593, 1989))
    claim("B as-printed first-fail counts", b["first"], dict(A4E=131164761, A1=1219653, A4=7302, A5=132324, A6=6021, A8=6978, A9=2565, S1=0))
    claim("B as-printed lead and common-line values", b["stats"],
          dict(one=23, two=1966, one_r=("-64.00", "-99.00"), two_r=("+15.09", "+99.97"), byN=(655, 968, 366), n16=4, root="203.947", root_tc=("24/39/22/100/60", 4)))
    claim("B as-printed test-plan A5 form disagreements", (len(b["tp_rejects_pass"]), len(b["tp_passes_fail"])), (1032, 582))
    b = B["literature"]
    claim("B literature generated, passing", (b["gen"], len(b["passing"])), (192374784, 7945))
    claim("B literature first-fail counts", b["first"], dict(A4E=189798336, A1=2244165, A4=11661, A5=288058, A6=16070, A8=1318, A9=6632, S1=599))
    claim("B literature one-rim, two-rim, 16 to 1", (b["stats"]["one"], b["stats"]["two"], b["stats"]["n16"]), (43, 7902, 58))
    claim("B literature test-plan A5 form disagreements", (len(b["tp_rejects_pass"]), len(b["tp_passes_fail"])), (4357, 2619))

    # ------------------------------------------------------------ disputed A5
    out()
    out("== Disputed A5, Layout B two-rim: direct placement ==")
    out("  residuals in tooth pitches per planet: [sun on rim a, output ring on rim b]; 0 = in mesh")

    def show(z, N):
        ok, res = place_B(*z, N, exact=True)
        z1, z2a, z2b, z3, z4 = z
        sun = (z1 + z3) % N == 0
        eng = sun and (z2a * z4 - z2b * z3) % (N * gcd(z2a, z2b)) == 0
        tp = sun and (z3 - z4) % N == 0
        rs = "  ".join(f"k{k} j{b[1]} [{', '.join(str(x) for x in b[2])}]" for k, b in enumerate(res))
        out(f"  {'/'.join(map(str, z))} N {N}: placement {'MESHES' if ok else 'DOES NOT MESH'}; sun (Z1+Z3)/N {'integer' if sun else 'not integer'}; "
            f"25.3 form {'pass' if eng else 'fail'}; test-plan form {'pass' if tp else 'fail'}")
        out(f"      {rs}")
        return ok, eng, tp

    r3 = show((20, 40, 20, 100, 80), 3)
    r4 = show((20, 40, 20, 100, 80), 4)
    r5 = show((30, 36, 21, 100, 80), 5)
    ba = B["as-printed"]
    x1 = sorted(k for k in ba["tp_rejects_pass"] if k[:5] != (20, 40, 20, 100, 80))[0]
    x2 = sorted(ba["tp_passes_fail"])[0]
    out("  row the test-plan form rejects alone:")
    s1 = show(x1[:5], x1[5])
    out("  row the 25.3 form rejects alone:")
    s2 = show(x2[:5], x2[5])
    claim("placement 20/40/20/100/80 N 3, N 4; 30/36/21/100/80 N 5", (r3[0], r4[0], r5[0]), (True, True, True))
    claim("placement agrees with 25.3 form on all five; with test-plan form on (of five)", (all(r[0] == r[1] for r in (r3, r4, r5, s1, s2)), sum(r[0] == r[2] for r in (r3, r4, r5, s1, s2))), (True, 2))
    claim("25.3 form against placement over both floors, rows that disagree", B["as-printed"]["eng_vs_place"] + B["literature"]["eng_vs_place"], 0)
    # fast placement against exact placement on a sample
    import random
    random.seed(25)
    bad = 0
    for _ in range(3000):
        z = (random.randint(9, 80), random.randint(9, 60), random.randint(9, 60), 100, random.randint(60, 130))
        N = random.choice((3, 4, 5))
        if place_B(*z, N) != place_B(*z, N, exact=True)[0]:
            bad += 1
        za = (random.randint(9, 80), random.randint(9, 60), random.randint(9, 60), random.randint(60, 100))
        if place_A(*za, N) != place_A(*za, N, exact=True)[0]:
            bad += 1
    claim("integer placement against exact-angle placement, 6000 random sets, mismatches", bad, 0)

    # ------------------------------------------------------------ table rows
    out()
    out("== Deliverable rows, every column recomputed ==")
    summary = []
    # Table A
    t = tables["Table A"]
    bad = []
    exp_rows = {r["key"] for f in FLOORS for r in A[f]["top"][:2]}
    for cells in t["rows"]:
        r, b_ = compare_row("Table A", cells, "A")
        bad += b_
        if r["key"] not in exp_rows:
            bad.append(f"Table A {cells[0]}: not one of the two highest-ratio rows of its floor")
    summary.append(("Table A", len(t["rows"]), bad))
    # Table A2
    t = tables["Table A2"]
    bad = []
    pset = {r["key"] for r in A2["literature"]["passing"]}
    sl = short_list(A2["literature"]["passing"])
    for i, cells in enumerate(t["rows"]):
        r, b_ = compare_row("Table A2", cells, "A")
        bad += b_
        if r["key"] not in pset:
            bad.append(f"Table A2 {cells[0]}: not in the recomputed passing set")
        if i >= len(sl) or sl[i]["key"] != r["key"]:
            bad.append(f"Table A2 {cells[0]}: short-list position {i + 1} is {r['tc']} N {r['N']}, recompute "
                       + (f"{sl[i]['tc']} N {sl[i]['N']}" if i < len(sl) else "none"))
    if len(sl) != len(t["rows"]):
        bad.append(f"Table A2 short list: table {len(t['rows'])} rows, recompute {len(sl)}")
    summary.append(("Table A2", len(t["rows"]), bad))
    out("  A2 short list recomputed: " + "; ".join(f"{r['tc']} {float(r['ratio']):.4f}" for r in sl))
    # CSV
    lit = sorted(B["literature"]["passing"], key=sort_key)
    ap_keys = {r["key"] for r in B["as-printed"]["passing"]}
    rank = {r["key"]: f"B{i + 1:05d}" for i, r in enumerate(lit)}
    bad = []
    with open(CSVF, encoding="utf-8", newline="") as fh:
        rd = list(csv.reader(fh))
    if rd[0] != COLS:
        bad.append(f"CSV header: {rd[0]}")
    ckeys, cflag, cid = set(), set(), {}
    for cells in rd[1:]:
        r, b_ = compare_row("CSV", cells, "B")
        bad += b_
        ckeys.add(r["key"])
        cid[r["key"]] = cells[0]
        if "passes floor 20 / 2.0" in cells[12]:
            cflag.add(r["key"])
        if rank.get(r["key"]) != cells[0]:
            bad.append(f"CSV {cells[0]}: T6 rank recompute {rank.get(r['key'])}")
    if ckeys != set(rank):
        bad.append(f"CSV row set: {len(ckeys - set(rank))} rows not in recompute, {len(set(rank) - ckeys)} recompute rows missing")
    if cflag != ap_keys:
        bad.append(f"CSV as-printed flag: {len(cflag - ap_keys)} extra, {len(ap_keys - cflag)} missing")
    summary.append(("CSV (Layout B full set)", len(rd) - 1, bad))
    # Table B
    t = tables["Table B"]
    bad = []
    sl = short_list(B["as-printed"]["passing"])
    for i, cells in enumerate(t["rows"]):
        r, b_ = compare_row("Table B", cells, "B")
        bad += b_
        if r["key"] not in ap_keys:
            bad.append(f"Table B {cells[0]}: not in the recomputed passing set")
        if rank.get(r["key"]) != cells[0]:
            bad.append(f"Table B {cells[0]}: row ID recompute {rank.get(r['key'])}")
        if i >= len(sl) or sl[i]["key"] != r["key"]:
            bad.append(f"Table B {cells[0]}: short-list position {i + 1} recompute "
                       + (f"{rank[sl[i]['key']]} {sl[i]['tc']} N {sl[i]['N']}" if i < len(sl) else "none"))
    if len(sl) != len(t["rows"]):
        bad.append(f"Table B short list: table {len(t['rows'])} rows, recompute {len(sl)}")
    summary.append(("Table B", len(t["rows"]), bad))
    sll = short_list(B["literature"]["passing"])
    out("  B literature short list recomputed: " + " ".join(rank[r["key"]] for r in sll))
    for name, n, bad in summary:
        out(f"  {name}: rows checked {n}, rows that differ {len({b.split(':')[0] for b in bad})}")
        for b_ in bad[:40]:
            out(f"    DIFF {b_}")
            diffs.append(b_)
    # envelope lines
    out()
    out("== Envelope and lead arithmetic ==")
    r = row_A(16, 51, 12, 73, 3)
    claim("A2-9-8 swept diameter", f"{float(2 * r['reach']):.2f}", "218.51")
    claim("B00264 output ring root diameter", f"{float(row_B(32, 35, 29, 100, 91, 3)['root']):.3f}", "199.065")
    claim("sun root and wall, 20 teeth", (2 * 17.5, round((35 - 18.476) / 2, 2)), (35.0, 8.26))
    claim("sun root and wall, 15 teeth", (2 * 12.5, round((25 - 18.476) / 2, 2)), (25.0, 3.26))
    claim("axial stack", (32.0, 102.5 - 32.0, round(1820.39 - 1793.19, 2)), (32.0, 70.5, 27.2))
    claim("B01311 parts, planets", (row_B(20, 40, 20, 100, 80, 3)["parts"], 3), (7, 3))

    # ------------------------------------------------------------ group B machine checks
    out()
    out("== Group B, machine-checkable parts ==")
    for name, t in tables.items():
        out(f"  T1 {name}: header {'matches' if t['header'] == COLS else 'DIFFERS'}; separator row {'present' if t['sep'] else 'MISSING'}")
    out(f"  T3 provenance tags found: {re.findall(r'DERIVED|MEASURED|SOURCED|ASSUMED|ESTIMATED', text)}")
    out(f"  T3 capitalised name followed by a year: {re.findall(r'[A-Z][a-zö]+(?: and [A-Z][a-z]+)? (?:19|20)[0-9][0-9]', text)}")
    out(f"  T4 columns named efficiency/stress/torque/life: {[c for t in tables.values() for c in (t['header'] or []) if re.search('effic|stress|torque|life', c)]}")
    out(f"  T5 CSV files beside the script: {sorted(f for f in os.listdir(HERE) if f.endswith('.csv'))}")
    out()
    out(f"== Summary: {len(diffs)} differences ==")
    for d in diffs:
        out(f"  {d}")


if __name__ == "__main__":
    main()
