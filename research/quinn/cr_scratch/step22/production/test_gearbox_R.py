"""Step 22.5a tests T1 to T9 for the concept R production gearbox (proposal).
Run:  set QMODEL, QLOG (optional), then
      "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" test_gearbox_R.py
QMODEL  model under test (default production/gearbox_R_production.FCStd)
QREF    QMOD top-end extract, the authority for every existing part
QLOG    log file (default production/test_gearbox_R_log.txt)
QPLANT  set to 1 to add a planted bar (known-bad control: T7 and T8 must FAIL)
QONLY   optional subset, e.g. T4,T5 (a subset run never ends with exit code 0; T9 tooth numbers need T1)
Each test writes one line: Tn PASS|FAIL with the measured numbers. Last line: SENTINEL_DONE.
Global z, mm. Drill axis = global Z through x 0, y 0. Plan: step22_5a_software_engineer_tests.md."""
import os, math, time, traceback
import FreeCAD as App, Part
V = App.Vector
HERE = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/production/'
MODEL = os.environ.get('QMODEL', HERE + 'gearbox_R_production.FCStd')
REF = os.environ.get('QREF', 'C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd')
LOGF = os.environ.get('QLOG', HERE + 'test_gearbox_R_log.txt')
LOG = open(LOGF, 'w', buffering=1)
def log(s): LOG.write(s + '\n')

# ---- declared values (source: step22_5_common.md unless noted)
SPLIT = 1776.19                 # te_sun_shaft split plane
Z_IN, Z_OUT = 1784.19, 1752.09  # mid planes of the input and output tooth bands (intake member table)
RATIO, RATIO_TOL = 16.00, 0.005
HEX_DIFF, HEX_TOL = 0.60, 0.02  # bore A/F minus boss A/F (0.30 per flat)
FLOAT_SUN, PLATE_GAP, FIT_TOL = 0.20, 1.00, 0.01
HEAD_D, HEAD_K = 10.5, 3.3      # ISO 7380 M6 head envelope at the r 60 output carrier holes
ENVELOPE = 360.0
OV_TOL = 1e-3                   # mm3
THREAD_CAP = 200.0              # mm3, the most one screw may overlap one tapped part
THREAD = (('te_screw_m6', 'te_carrier_in_low'), ('te_screw_m6', 'te_sun_out'))
FIXED = ['te_backcap', 'SOLID010', 'te_rod', 'te_iris_flange', 'SOLID004', 'SOLID007',
         'te_planet_in_018', 'te_planet_in_090', 'te_planet_in_162', 'te_planet_in_234', 'te_planet_in_306',
         'te_planet_out_030', 'te_planet_out_150', 'te_planet_out_270', 'te_spider_out', 'te_carrier_out_top']
BARREL, BARREL_Z = 'INNER BARREL', (1700.0, 1720.0)
# connection table: (solid or node, solid or node, joint). SUN_IN and SUN_OUT are the solids that carry the
# 60T and 20T teeth, found by section. CARRIER_IN and CARRIER_OUT are the planet orbits. A row applies
# when both solids are in the model and their boxes touch.
CONNECT = [('te_rod', 'SUN_IN', '16 A/F hex socket'),
           ('SUN_OUT', 'te_carrier_in_low', '40 A/F hex'),
           ('te_carrier_in_low', 'CARRIER_IN', 'printed posts in the input planet bores'),
           ('te_carrier_in_low', 'te_spider_in', '5 x M6 into the posts'),
           ('te_spider_in', 'CARRIER_IN', 'post recesses (pins as exported)'),
           ('te_spider_out', 'CARRIER_OUT', 'printed posts in the output planet bores'),
           ('te_spider_out', 'te_carrier_out_top', 'M6 into the posts'),
           ('te_spider_out', BARREL, 'spigot and 3 radial M6'),
           ('SOLID010', 'te_backcap', 'bore fit and 3 radial M6 (fixed)')]

# ---- helpers
def load(fn):
    d = App.openDocument(fn); S = {}; bad = []
    for o in d.Objects:
        if not o.isDerivedFrom('Part::Feature'): continue
        s = o.Shape
        if s.isNull() or s.Volume < 1e-3: bad.append(o.Label); continue
        S[o.Label] = s.copy()
    App.closeDocument(d.Name)
    return S, bad
def find(S, pre): return sorted(k for k in S if k.startswith(pre))
def one(S, pre):
    k = find(S, pre)
    if not k: raise KeyError('MISSING ' + pre)
    return S[k[0]]
def bbt(s):
    b = s.BoundBox; return (b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax)
def same(a, b):
    dv = abs(a.Volume - b.Volume); db = max(abs(p - q) for p, q in zip(bbt(a), bbt(b)))
    return dv <= max(0.01, 1e-7 * b.Volume) and db <= 1e-3, dv, db
def vz(s):
    zs = [v.Z for v in s.Vertexes]
    return (min(zs), max(zs)) if zs else (s.BoundBox.ZMin, s.BoundBox.ZMax)
def cyl(r, z0, z1, x=0.0, y=0.0): return Part.makeCylinder(r, z1 - z0, V(x, y, z0))
def tube(r0, r1, z0, z1, x=0.0, y=0.0): return cyl(r1, z0, z1, x, y).cut(cyl(r0, z0, z1, x, y))
def zbox(z0, z1): return Part.makeBox(600, 600, z1 - z0, V(-300, -300, z0))
def coax(s, x, y, tol=0.02):
    """Vertical cylinder faces on the axis (x, y): (radius, zmin, zmax, 'post' or 'hole')."""
    out = []
    for fc in s.Faces:
        su = fc.Surface
        if not isinstance(su, Part.Cylinder) or abs(abs(su.Axis.z) - 1) > 1e-4: continue
        if math.hypot(su.Center.x - x, su.Center.y - y) > tol: continue
        u0, u1, v0, v1 = fc.ParameterRange
        p = fc.valueAt((u0 + u1) / 2, (v0 + v1) / 2); n = fc.normalAt((u0 + u1) / 2, (v0 + v1) / 2)
        kind = 'post' if (p.x - su.Center.x) * n.x + (p.y - su.Center.y) * n.y > 0 else 'hole'
        out.append((su.Radius, fc.BoundBox.ZMin, fc.BoundBox.ZMax, kind))
    return out
def tapped(s, x, y, z0, z1):
    """M6 thread on the axis (x, y) over z0..z1, from faces (no boolean: OCCT gives wrong common volumes for a
    tube against a modelled thread). Tapped = coaxial hole cylinder faces of minor diameter 4.80 to 5.16 cover
    95 % or more of the window, and no coaxial hole face in the window is wider than D6.2.
    Returns (ok, minor D, covered fraction, widest hole D)."""
    hs = [c for c in coax(s, x, y) if c[3] == 'hole' and c[2] > z0 and c[1] < z1 and c[0] < 7.9]
    mn = sorted((max(c[1], z0), min(c[2], z1)) for c in hs if 2.40 <= c[0] <= 2.58)
    cov = 0.0; at = z0
    for a, b in mn:
        if b > at: cov += b - max(a, at); at = b
    frac = cov / (z1 - z0)
    dmin = 2 * min([c[0] for c in hs if 2.40 <= c[0] <= 2.58] or [0.0]); dmax = 2 * max([c[0] for c in hs] or [0.0])
    return frac >= 0.95 and dmax <= 6.2, dmin, frac, dmax
def tapped_old(s, x, y, z0, z1):
    """The first T4 measure (tube boolean), kept for the control line only."""
    core = cyl(2.45, z0, z1, x, y).common(s).Volume; ring = tube(2.6, 3.0, z0, z1, x, y)
    frac = ring.common(s).Volume / ring.Volume
    return core <= OV_TOL and frac >= 0.25, core, frac
def bore_axis(s):
    """Planet bore: the longest vertical hole cylinder. Returns (x, y, radius)."""
    best = None
    for fc in s.Faces:
        su = fc.Surface
        if not isinstance(su, Part.Cylinder) or abs(abs(su.Axis.z) - 1) > 1e-4: continue
        u0, u1, v0, v1 = fc.ParameterRange
        p = fc.valueAt((u0 + u1) / 2, (v0 + v1) / 2); n = fc.normalAt((u0 + u1) / 2, (v0 + v1) / 2)
        if (p.x - su.Center.x) * n.x + (p.y - su.Center.y) * n.y > 0: continue
        L = fc.BoundBox.ZLength
        if best is None or L > best[0]: best = (L, su.Center.x, su.Center.y, su.Radius)
    return best[1], best[2], best[3]
def teeth(s, z, x=0.0, y=0.0):
    """Section at z about the axis (x, y): (tooth count, tip or inner radius, root or outer radius) of the toothed wire."""
    best = None
    for wi in s.slice(V(0, 0, 1), z):
        c = wi.BoundBox.Center
        if math.hypot(c.x - x, c.y - y) > 1.0: continue
        rs = [math.hypot(p.x - x, p.y - y) for p in wi.discretize(Distance=0.05)]
        lo, hi = min(rs), max(rs); mid = 0.5 * (lo + hi)
        if hi - lo < 1.0: continue
        n = sum(1 for i in range(len(rs)) if (rs[i] - mid) * (rs[i - 1] - mid) < 0) // 2
        if n >= 10 and (best is None or n > best[0]): best = (n, lo, hi)
    return best
def flats(s, outward, dlo=18.0, dhi=23.0):
    """Vertical planar faces at distance dlo..dhi from the drill axis. outward True = boss, False = bore."""
    out = []
    for fc in s.Faces:
        su = fc.Surface
        if not isinstance(su, Part.Plane): continue
        u0, u1, v0, v1 = fc.ParameterRange
        n = fc.normalAt((u0 + u1) / 2, (v0 + v1) / 2)
        if abs(n.z) > 1e-4: continue
        c = fc.CenterOfMass; d = c.x * n.x + c.y * n.y
        if (d > 0) != outward or not dlo <= abs(d) <= dhi: continue
        out.append((abs(d), math.degrees(math.atan2(n.y, n.x)) % 360.0, fc.BoundBox.ZMin, fc.BoundBox.ZMax))
    return out
def af(fl):
    ds = [f[0] for f in fl]; dirs = sorted(set(int(round(f[1] / 60.0 * 6)) % 36 for f in fl))
    return 2 * sum(ds) / len(ds), max(ds) - min(ds), len(dirs), min(f[2] for f in fl), max(f[3] for f in fl)
def sig(s, zlo, zhi, skip_plane_z=None, rmin=0.0):
    """Face signature: (surface type, z start, z end) -> total area, for faces inside zlo..zhi (vertex z).
    Faces whose box lies inside radius rmin of the drill axis are left out (M6 tie bore thread faces)."""
    d = {}
    for fc in s.Faces:
        fb = fc.BoundBox
        if max(abs(fb.XMin), abs(fb.XMax), abs(fb.YMin), abs(fb.YMax)) < rmin: continue
        zs = [v.Z for v in fc.Vertexes]
        a, b = (min(zs), max(zs)) if zs else (fc.BoundBox.ZMin, fc.BoundBox.ZMax)
        if a < zlo - 1e-3 or b > zhi + 1e-3: continue
        if skip_plane_z is not None and abs(a - skip_plane_z) < 0.01 and abs(b - skip_plane_z) < 0.01: continue
        k = (type(fc.Surface).__name__, round(a, 2), round(b, 2))
        d[k] = d.get(k, 0.0) + fc.Area
    return d
def sigdiff(m, r):
    bad = [k for k in set(m) | set(r) if abs(m.get(k, 0.0) - r.get(k, 0.0)) > 0.01 + 1e-6 * r.get(k, 0.0)]
    return len(bad), len(r), sorted(bad)[:4]
def ov(a, b):
    bb = App.BoundBox(a.BoundBox); bb.enlarge(0.5)
    if not bb.intersect(b.BoundBox): return None
    bc = b.common(Part.makeBox(bb.XLength, bb.YLength, bb.ZLength, V(bb.XMin, bb.YMin, bb.ZMin)))
    if bc.isNull() or bc.Volume < 1e-6: return 0.0
    return a.common(bc).Volume

RES = []
ONLY = [t for t in os.environ.get('QONLY', '').replace(' ', '').split(',') if t]   # e.g. QONLY=T4,T5 while iterating
def run(tid, title, fn):
    if ONLY and tid not in ONLY: return
    t1 = time.time()
    try: ok, msg = fn()
    except KeyError as e: ok, msg = False, str(e).strip("'\"")
    except Exception: ok, msg = False, 'ERROR ' + traceback.format_exc().replace('\n', ' / ')
    RES.append((tid, ok))
    log('%s %s | %s | %s | %.1f s' % (tid, 'PASS' if ok else 'FAIL', title, msg, time.time() - t1))

t0 = time.time()
try:
    R, rbad = load(REF)
    M, mbad = load(MODEL)
    log('MODEL %s: %d solids, degenerate %s' % (MODEL, len(M), mbad))
    log('REF %s: %d solids, degenerate %s' % (REF, len(R), rbad))
    if os.environ.get('QPLANT'):      # known-bad control for T7 and T8: a 400 x 10 x 2 bar through the lower plate band
        M['ctl_planted_bar'] = Part.makeBox(400, 10, 2, V(-200, -5, 1771.5)); log('PLANTED ctl_planted_bar')
    NEW = sorted(k for k in M if not k.startswith(BARREL) and not (k in R and same(M[k], R[k])[0]))
    log('NEW (not identical to an extract solid): %d: %s' % (len(NEW), NEW))
    PL_IN = [(k, bore_axis(M[k])) for k in find(M, 'te_planet_in_')]
    PL_OUT = [(k, bore_axis(M[k])) for k in find(M, 'te_planet_out_')]
    G = {}

    def t1():
        suns = [k for k in find(M, 'te_sun') if not k.startswith('te_sun_bushing')]
        def sun_at(z):
            for k in suns:
                a, b = vz(M[k])
                if a < z < b:
                    t = teeth(M[k], z)
                    if t: return k, t
            raise KeyError('MISSING sun teeth at z %.2f' % z)
        k_in, s_in = sun_at(Z_IN); k_out, s_out = sun_at(Z_OUT)
        G['sun_in'], G['sun_out'] = (k_in, s_in), (k_out, s_out)
        ring = one(M, 'SOLID010'); r_in = teeth(ring, Z_IN); r_out = teeth(ring, Z_OUT)
        (kpi, (xi, yi, _)), (kpo, (xo, yo, _)) = PL_IN[0], PL_OUT[0]
        p_in = teeth(M[kpi], M[kpi].BoundBox.Center.z, xi, yi); p_out = teeth(M[kpo], M[kpo].BoundBox.Center.z, xo, yo)
        zsi, zri, zpi, zso, zro, zpo = s_in[0], r_in[0], p_in[0], s_out[0], r_out[0], p_out[0]
        # rigid groups from the connection table
        par = {}
        def root(a):
            par.setdefault(a, a)
            while par[a] != a: a = par[a]
            return a
        def res(n):
            if n == 'SUN_IN': return k_in
            if n == 'SUN_OUT': return k_out
            if n in ('CARRIER_IN', 'CARRIER_OUT'): return n
            k = find(M, n); return k[0] if k else None
        used = []
        for a, b, j in CONNECT:
            ka, kb = res(a), res(b)
            if ka is None or kb is None: continue
            if ka in M and kb in M:
                ba = App.BoundBox(M[ka].BoundBox); ba.enlarge(0.5)
                if not ba.intersect(M[kb].BoundBox): continue
            par[root(ka)] = root(kb); used.append('%s=%s' % (ka, kb))
        w_rod = 1.0
        if root(k_in) != root(res('te_rod') or 'te_rod'): return False, 'input sun %s is not driven by the rod' % k_in
        w_cin = w_rod * zsi / float(zsi + zri)
        if root(k_out) == root(k_in): w_so, drv = w_rod, 'rod (one body with the input sun)'
        elif root(k_out) == root('CARRIER_IN'): w_so, drv = w_cin, 'input carrier'
        else: return False, 'output sun %s has no driver in the table' % k_out
        w_out = w_so * zso / float(zso + zro)
        if root(res(BARREL) or BARREL) != root('CARRIER_OUT'): return False, 'inner barrel is not on the output carrier'
        ratio = w_rod / w_out
        mesh = (zri == zsi + 2 * zpi) and (zro == zso + 2 * zpo)
        ok = abs(ratio - RATIO) <= RATIO_TOL and abs(w_cin - w_so) < 1e-9 and mesh
        return ok, ('rod to inner barrel %.2f (want %.2f); teeth in %d/%d/%d out %d/%d/%d; input sun %s, output sun %s driven by %s; '
                    'input carrier speed %.4f, output sun speed %.4f of rod; rows used %d'
                    % (ratio, RATIO, zsi, zpi, zri, zso, zpo, zro, k_in, k_out, drv, w_cin, w_so, len(used)))
    run('T1', 'kinematics', t1)

    def t2():
        bad = []; n = 0; worst_v = worst_b = 0.0
        for k in FIXED:
            n += 1; mk = find(M, k)
            if not mk: bad.append(k + ' MISSING'); continue
            ok, dv, db = same(M[mk[0]], R[k]); worst_v = max(worst_v, dv); worst_b = max(worst_b, db)
            if not ok: bad.append('%s dV %.3f dbox %.4f' % (k, dv, db))
        n += 1; mk = find(M, BARREL)
        if not mk: bad.append(BARREL + ' MISSING')
        else:
            a = M[mk[0]].common(zbox(*BARREL_Z)); b = R[BARREL].common(zbox(*BARREL_Z))
            ok, dv, db = same(a, b); worst_v = max(worst_v, dv); worst_b = max(worst_b, db)
            if not ok: bad.append('%s top dV %.3f dbox %.4f' % (BARREL, dv, db))
        return not bad, '%d of %d identical to the extract; largest dV %.4f mm3, dbox %.5f mm; not identical: %s' % (n - len(bad), n, worst_v, worst_b, bad)
    run('T2', 'fixed parts', t2)

    def t3():
        pins = find(M, 'te_planet_pin_in'); rets = find(M, 'te_retainer_in'); d16 = []
        for k, s in M.items():
            b = s.BoundBox
            if abs(b.XLength - 16.0) < 0.05 and abs(b.YLength - 16.0) < 0.05 and b.ZLength >= 5.0 \
               and s.Volume >= 0.8 * math.pi * 64.0 * b.ZLength: d16.append(k)
        return not (pins or rets or d16), 'te_planet_pin_in %d, te_retainer_in %d, separate D16 cylinder solids %d %s' % (len(pins), len(rets), len(d16), sorted(d16))
    run('T3', 'no dowel pins', t3)

    def t4():
        car = one(M, 'te_carrier_in_low'); spi = one(M, 'te_spider_in')
        top = car.BoundBox.ZMax; z0, z1 = top - 8.0, top - 2.0
        sb = spi.BoundBox; n_post = n_tap = n_clr = 0; rows = []
        for k, (x, y, rb) in PL_IN:
            r = math.hypot(x, y); ang = math.degrees(math.atan2(y, x)) % 360.0
            zc = M[k].BoundBox.Center.z
            post = [c for c in coax(car, x, y) if c[3] == 'post' and c[1] < zc < c[2]]
            pd = 2 * post[0][0] if post else 0.0
            p_ok = abs(r - 80.0) <= 0.01 and abs(pd - 16.0) <= 0.02
            tk, dmin, frac, dmax = tapped(car, x, y, z0, z1)
            t_ok = p_ok and tk
            pin = cyl(3.0, sb.ZMin - 1, sb.ZMax + 1, x, y).common(spi).Volume
            holes = sorted(2 * c[0] for c in coax(spi, x, y) if c[3] == 'hole' and 3.0 <= c[0] <= 3.5)
            c_ok = pin <= OV_TOL and bool(holes)
            n_post += p_ok; n_tap += t_ok; n_clr += c_ok
            rows.append('%.1f deg r %.3f post D %.2f thread minor D %.3f over %.2f of window, widest hole D %.2f, spider D6 pin %.1f mm3 hole D %s'
                        % (ang, r, pd, dmin, frac, dmax, pin, ('%.2f' % holes[0]) if holes else 'none'))
        n = len(PL_IN)
        return n == 5 and n_post == 5 and n_tap == 5 and n_clr == 5, \
            'posts D16 at r 80 on planet axes %d of 5, tapped M6 %d of 5 (window z %.2f to %.2f), spider clearance holes %d of 5; %s' % (n_post, n_tap, z0, z1, n_clr, ' ; '.join(rows))
    def t4ctl():
        # controls for the T4 thread measure: Quinn's own tapped D20 posts on te_spider_out in the extract must read
        # tapped; a plain D16 post must not. The old tube measure is printed on the same posts.
        so = R['te_spider_out']; out = []; good = 0; n = 0
        for k in find(R, 'te_planet_out_'):
            x, y, _ = bore_axis(R[k]); zc = R[k].BoundBox.Center.z
            top = max(c[2] for c in coax(so, x, y) if c[3] == 'post' and c[1] < zc < c[2])
            ok, dmin, frac, dmax = tapped(so, x, y, top - 8.0, top - 2.0); o_ok, core, ofr = tapped_old(so, x, y, top - 8.0, top - 2.0)
            n += 1; good += ok
            out.append('%s post top z %.2f: new %s (minor D %.3f over %.2f, widest D %.2f), old %s (core %.3f mm3, band %.3f)' % (
                k, top, 'PASS' if ok else 'FAIL', dmin, frac, dmax, 'PASS' if o_ok else 'FAIL', core, ofr))
        plain = cyl(8.0, 1775.0, 1808.0, 80.0, 0.0); p_ok = tapped(plain, 80.0, 0.0, 1800.0, 1806.0)
        drill = plain.cut(cyl(3.1, 1775.0, 1808.0, 80.0, 0.0)); d_ok = tapped(drill, 80.0, 0.0, 1800.0, 1806.0)
        out.append('plain D16 post: %s; D16 post with a D6.2 clearance hole: %s' % ('PASS' if p_ok[0] else 'FAIL', 'PASS' if d_ok[0] else 'FAIL'))
        ok = good == n and n == 3 and not p_ok[0] and not d_ok[0]
        log('T4CTL %s | thread measure controls (QMOD posts must PASS, plain and clearance posts must FAIL) | %s' % ('OK' if ok else 'BROKEN', ' ; '.join(out)))
        return ok
    if not ONLY or 'T4' in ONLY:
        try: CTL_OK = t4ctl()
        except Exception: CTL_OK = False; log('T4CTL BROKEN | ' + traceback.format_exc().replace('\n', ' / '))
        if not CTL_OK: RES.append(('T4CTL', False))
    run('T4', 'M6 pattern', t4)

    def t5():
        bo = flats(one(M, 'te_carrier_in_low'), False); bs = flats(one(M, 'te_sun_out'), True)
        if not bo or not bs: return False, 'hex flats found: bore %d, boss %d' % (len(bo), len(bs))
        a_bo, s_bo, n_bo, z0o, z1o = af(bo); a_bs, s_bs, n_bs, z0s, z1s = af(bs)
        diff = a_bo - a_bs; eng = min(z1o, z1s) - max(z0o, z0s)
        ok = n_bo == 6 and n_bs == 6 and s_bo <= 0.005 and s_bs <= 0.005 and abs(diff - HEX_DIFF) <= HEX_TOL and eng > 0
        return ok, 'bore A/F %.3f (%d flat directions), boss A/F %.3f (%d), difference %.3f (want %.2f +/- %.2f), %.3f per flat, flats engaged over %.2f' % (
            a_bo, n_bo, a_bs, n_bs, diff, HEX_DIFF, HEX_TOL, diff / 2, eng)
    run('T5', 'hex backlash', t5)

    def t6():
        msg = []; ok = True
        # a: planet bore on post, radial; reference from the output planets on te_spider_out in the extract
        refc = []
        for k in find(R, 'te_planet_out_'):
            x, y, rb = bore_axis(R[k]); zc = R[k].BoundBox.Center.z
            refc.append(rb - [c for c in coax(R['te_spider_out'], x, y) if c[3] == 'post' and c[1] < zc < c[2]][0][0])
        ref = sum(refc) / len(refc)
        car = find(M, 'te_carrier_in_low'); got = []
        for k, (x, y, rb) in PL_IN:
            post = [c for c in coax(M[car[0]], x, y) if c[3] == 'post' and c[1] < M[k].BoundBox.Center.z < c[2]] if car else []
            got.append(rb - post[0][0] if post else None)
        a_ok = len(got) == 5 and all(g is not None and abs(g - ref) <= 0.005 for g in got)
        msg.append('a planet bore on post radial %s (QMOD output value %.3f): %s' % (['none' if g is None else '%.3f' % g for g in got], ref, 'PASS' if a_ok else 'FAIL'))
        ok &= a_ok
        # b: axial float under the input sun
        try:
            sin = one(M, 'te_sun_in'); zb = vz(sin)[0]
            pt = [k for k, s in M.items() if abs(s.BoundBox.XLength - 60.0) < 0.1 and abs(s.BoundBox.ZLength - 1.0) < 0.01
                  and SPLIT - 3.0 < s.BoundBox.ZMin and s.BoundBox.ZMax <= zb + 1e-6]
            if not pt: raise KeyError('MISSING PTFE D60 x 1.0 under the input sun')
            fl = zb - M[pt[0]].BoundBox.ZMax; b_ok = abs(fl - FLOAT_SUN) <= FIT_TOL
            msg.append('b float under input sun %.3f (sun bottom z %.3f, %s top z %.3f; want %.2f): %s' % (fl, zb, pt[0], M[pt[0]].BoundBox.ZMax, FLOAT_SUN, 'PASS' if b_ok else 'FAIL'))
        except KeyError as e: b_ok = False; msg.append('b %s: FAIL' % str(e).strip("'\""))
        ok &= b_ok
        # c: plate above te_carrier_out_top
        cot = one(M, 'te_carrier_out_top')
        try:
            gap = one(M, 'te_carrier_in_low').BoundBox.ZMin - cot.BoundBox.ZMax; c_ok = abs(gap - PLATE_GAP) <= FIT_TOL
            msg.append('c plate above te_carrier_out_top %.3f (want %.2f): %s' % (gap, PLATE_GAP, 'PASS' if c_ok else 'FAIL'))
        except KeyError as e: c_ok = False; msg.append('c %s: FAIL' % str(e).strip("'\""))
        ok &= c_ok
        # d: head sweep at the output planet radius against the plate
        try:
            car1 = one(M, 'te_carrier_in_low'); ro = math.hypot(PL_OUT[0][1][0], PL_OUT[0][1][1])
            sweep = tube(ro - HEAD_D / 2, ro + HEAD_D / 2, cot.BoundBox.ZMax, cot.BoundBox.ZMax + HEAD_K)
            v = sweep.common(car1).Volume; dist = sweep.distToShape(car1)[0] if v <= OV_TOL else 0.0
            d_ok = v <= OV_TOL and dist > 0.0
            msg.append('d head sweep r %.2f to %.2f x %.1f high: overlap %.3f mm3, clearance %.3f: %s' % (ro - HEAD_D / 2, ro + HEAD_D / 2, HEAD_K, v, dist, 'PASS' if d_ok else 'FAIL'))
        except KeyError as e: d_ok = False; msg.append('d %s: FAIL' % str(e).strip("'\""))
        ok &= d_ok
        return ok, ' ; '.join(msg)
    run('T6', 'running fits', t6)

    def t7():
        if not NEW: return False, 'no new part in the model'
        fails = []; threads = []; pairs = 0; done = set()
        for a in NEW:
            for b in sorted(M):
                if b == a or (b, a) in done: continue
                done.add((a, b))
                v = ov(M[a], M[b])
                if v is None: continue
                pairs += 1
                if v > OV_TOL:
                    th = any((a.startswith(p) and b.startswith(q)) or (b.startswith(p) and a.startswith(q)) for p, q in THREAD)
                    (threads if th and v <= THREAD_CAP else fails).append('%s | %s %.3f' % (a, b, v))
        for s in threads: log('T7 THREAD ' + s)
        for s in fails: log('T7 OVERLAP ' + s)
        return not fails, '%d new parts, %d neighbour pairs, %d overlaps outside threads (largest listed above), %d thread pairs' % (len(NEW), pairs, len(fails), len(threads))
    run('T7', 'overlap', t7)

    def t8():
        if not NEW: return False, 'no new part in the model'
        big = []; mx = 0.0
        for k in NEW:
            b = M[k].BoundBox; d = max(b.XLength, b.YLength, b.ZLength); mx = max(mx, d)
            if d > ENVELOPE: big.append('%s %.1f' % (k, d))
        bad = [k for k, s in M.items() if not (len(s.Solids) == 1 and len(s.Shells) == 1 and s.Shells[0].isClosed() and s.isValid())]
        return not big and not bad and not mbad, 'new parts %d, largest box side %.2f (limit %.0f), over %s; solids %d, not one valid closed shell %s, degenerate %s' % (
            len(NEW), mx, ENVELOPE, big, len(M), sorted(bad), mbad)
    run('T8', 'print envelope and validity', t8)

    def t9():
        ref = R['te_sun_shaft']; msg = []; ok = True
        try:
            si = one(M, 'te_sun_in'); zb = vz(si)[0]
            nb, nr, ex = sigdiff(sig(si, SPLIT, 1e9, SPLIT), sig(ref, SPLIT, 1e9, SPLIT))
            dv = si.Volume - ref.common(zbox(SPLIT, 1830.0)).Volume
            t = G.get('sun_in', (None, None))[1]
            i_ok = nb == 0 and abs(dv) <= 1.0 and abs(zb - SPLIT) <= 0.005
            msg.append('te_sun_in: bottom z %.3f (split %.2f), face groups differing %d of %d %s, volume minus QMOD above split %.3f mm3, teeth %s: %s' % (
                zb, SPLIT, nb, nr, ex, dv, t and '%d tip r %.3f root r %.3f' % (t[0], t[2], t[1]), 'PASS' if i_ok else 'FAIL'))
        except KeyError as e: i_ok = False; msg.append('%s: FAIL' % str(e).strip("'\""))
        ok &= i_ok
        try:
            so = one(M, 'te_sun_out'); ZT = 1760.39; ZC = 1760.24     # top of the step over the 20T teeth; cut plane inside the step
            nb, nr, ex = sigdiff(sig(so, -1e9, ZT, None, 4.0), sig(ref, -1e9, ZT, None, 4.0))   # tie bore is in the volume term
            dv = so.common(zbox(1700.0, ZC)).Volume - ref.common(zbox(1700.0, ZC)).Volume
            dz = vz(so)[0] - vz(ref)[0]
            t = G.get('sun_out', (None, None))[1]
            o_ok = nb == 0 and abs(dv) <= 1.0 and abs(dz) <= 0.005
            msg.append('te_sun_out: nose z minus QMOD %.3f, face groups differing below z %.2f %d of %d %s, volume below z %.2f minus QMOD %.3f mm3, teeth %s: %s' % (
                dz, ZT, nb, nr, ex, ZC, dv, t and '%d tip r %.3f root r %.3f' % (t[0], t[2], t[1]), 'PASS' if o_ok else 'FAIL'))
        except KeyError as e: o_ok = False; msg.append('%s: FAIL' % str(e).strip("'\""))
        ok &= o_ok
        return ok, ' ; '.join(msg)
    run('T9', 'sun split', t9)
except Exception:
    log('ERROR\n' + traceback.format_exc())
npass = sum(1 for _, ok in RES if ok); nfail = sum(1 for _, ok in RES if not ok)
log('SUMMARY pass %s | fail %s' % ([t for t, ok in RES if ok], [t for t, ok in RES if not ok]))
nrun = sum(1 for t, _ in RES if t != 'T4CTL')
log('SENTINEL_DONE test_gearbox_R: %d tests run of 9, %d PASS, %d FAIL, %.1f s' % (nrun, npass, nfail, time.time() - t0))
LOG.close()
os._exit(0 if (nrun == 9 and nfail == 0) else 1)
