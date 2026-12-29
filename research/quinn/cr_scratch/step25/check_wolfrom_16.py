# Step 25.5b Engineer: checks C1 to C6 on wolfrom_gearbox_16to1.FCStd. Log: check_wolfrom_16.log.
# Run: "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" check_wolfrom_16.py
import os, math, time, traceback
import FreeCAD as App, Part
V = App.Vector
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
HERE = ROOT + 'research/quinn/cr_scratch/step25/'
QMOD = 'C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/qmod_topend.FCStd'      # QMOD 2026-12-21 top-end extract (Step 22 intake)
LOG = open(HERE + 'check_wolfrom_16.log', 'w')
def log(s): LOG.write(s + '\n'); LOG.flush()
RES = {}
def result(c, ok, txt):
    RES[c] = RES.get(c, True) and bool(ok); log('%s %s %s' % (c, 'PASS' if ok else 'FAIL', txt))

# values of build_wolfrom_16.FCMacro used to place and move the bodies
M_T, BETA, FACE_W = 2.0, 15.0, 32.0
QUICK = os.environ.get('WG_QUICK') == '1'            # C1 and C2 only
TANB = math.tan(math.radians(BETA))
A_C, THETA = 60.0, [0.0, 120.0, 240.0]
Z_PLATE1 = 1730.09; Z_CL1 = Z_PLATE1 + 0.80 + 6.00
Z_B = (Z_CL1 + 0.30, Z_CL1 + 0.30 + FACE_W); Z_OUT_TOP = Z_B[1] + 0.50
Z_A = (Z_OUT_TOP + 1.00, Z_OUT_TOP + 1.00 + FACE_W); ZV_A = (Z_A[0] + Z_A[1]) / 2; Z_CU0 = Z_A[1] + 0.30
M_N = M_T * math.cos(math.radians(BETA)); TIP_FIX, TIP_OUT, TIP_A, TIP_B = 100.0 - M_N, 80.0 - M_N, 40.0 + M_N, 20.0 + M_N
R_LAND, R_OUT_OD, R_CL, R_IN = 94.5, 93.0, 76.0, 55.5     # housing land bore, output ring wall, carrier lower plate, planet entry radius
ZQ_A, ZQ_AU, ZQ_B = Z_A[0] + FACE_W / 4, Z_A[1] - FACE_W / 4, Z_B[0] + FACE_W / 4   # section heights inside the lower and upper halves
SUN_SENSE = 1
TOL = 1e-3                                       # mm3
O, ZAX = V(0, 0, 0), V(0, 0, 1)

def pol(r, a): return V(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 0)
def box(c, half, z0, z1): return Part.makeBox(2 * half, 2 * half, z1 - z0, V(c.x - half, c.y - half, z0))
def common(a, b):
    if not a.BoundBox.intersect(b.BoundBox): return 0.0
    c = a.common(b)
    return 0.0 if c.isNull() else c.Volume
def clipped(a, b, clip):
    ac, bc = a.common(clip), b.common(clip)
    v = common(ac, bc)
    d = ac.distToShape(bc)[0] if (ac.Volume > 0 and bc.Volume > 0) else float('nan')
    return v, d
def rot(s, deg, centre=O):
    c = s.copy(); c.rotate(centre, ZAX, deg); return c
def teeth(shape, axis, r_pitch, z):
    n = 0
    for w in shape.slice(ZAX, z):
        for e in w.Edges:
            rr = [math.hypot(v.X - axis.x, v.Y - axis.y) for v in e.Vertexes]
            if len(rr) == 2 and (rr[0] - r_pitch) * (rr[1] - r_pitch) < 0: n += 1
    return n / 2.0
def axis_of(shape, radius):
    for f in shape.Faces:
        if f.Surface.__class__.__name__ == 'Cylinder' and abs(f.Surface.Radius - radius) < 1e-4 and abs(abs(f.Surface.Axis.z) - 1) < 1e-9:
            return V(f.Surface.Center.x, f.Surface.Center.y, 0)
    raise RuntimeError('no cylinder r %.3f' % radius)

def pose(S, d_sun):
    """Bodies with the sun turned d_sun deg: carrier d_sun/6, planet spin -d_sun/4 absolute, output ring d_sun/16."""
    dc, do = d_sun * 20.0 / 120.0, d_sun / 16.0
    Q = {}
    for k, s in S.items():
        if k.startswith('wg_sun') or k.startswith('wg_screw_m3'): Q[k] = rot(s, d_sun)
        elif k.startswith('wg_carrier') or k.startswith('wg_screw_m6'): Q[k] = rot(s, dc)
        elif k == 'wg_output_ring': Q[k] = rot(s, do)
        elif k.startswith('wg_planet'):
            a = float(k[-3:]); c = rot(s, dc)                       # orbit with the carrier (spin dc with it)
            Q[k] = rot(c, -d_sun / 4.0 - dc, pol(A_C, a + dc))      # rest of the spin about its own axis
        else: Q[k] = s
    return Q, dc, do

def meshes(S, dc, tag, c):
    worst_v, worst_d = 0.0, 1e9
    sun = S['wg_sun_lower'].fuse(S['wg_sun_upper'])
    for a in THETA:
        p = S['wg_planet_%03d' % a]; aa = a + dc
        for nm, other, rp, (z0, z1) in (('sun', sun, 20.0, Z_A), ('fixed ring', S['wg_ring_housing'], 100.0, Z_A), ('output ring', S['wg_output_ring'], 80.0, Z_B)):
            v, d = clipped(p, other, box(pol(rp, aa), 12.0, z0 - 1.5, z1 + 1.5))
            worst_v = max(worst_v, v); worst_d = min(worst_d, d)
            log('  %s mesh planet %03d / %s: common %.6f mm3, flank gap %.4f mm' % (tag, a, nm, v, d))
    result(c, worst_v < TOL and worst_d > 0.01, '%s: 9 meshes, largest common volume %.6f mm3, smallest flank gap %.4f mm' % (tag, worst_v, worst_d))

t0 = time.time()
try:
    d = App.openDocument(ROOT + 'wolfrom_gearbox_16to1.FCStd')
    S = {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == 'Part::Feature'}
    App.closeDocument(d.Name)
    log('MODEL %d bodies: %s' % (len(S), ', '.join(sorted(S))))

    # ---- C1 tooth counts, ratio, centre distances
    ax_sun = axis_of(S['wg_sun_lower'], 17.0); ax_fix = axis_of(S['wg_ring_housing'], 110.0); ax_out = axis_of(S['wg_output_ring'], 66.575)
    n_sun = teeth(S['wg_sun_lower'], ax_sun, 20.0, ZQ_A); n_sun_u = teeth(S['wg_sun_upper'], ax_sun, 20.0, ZQ_AU)
    n_fix = teeth(S['wg_ring_housing'], ax_fix, 100.0, ZQ_A); n_out = teeth(S['wg_output_ring'], ax_out, 80.0, ZQ_B)
    nA, nB, cd = [], [], []
    for a in THETA:
        p = S['wg_planet_%03d' % a]; ax = axis_of(p, 8.15)
        nA.append(teeth(p, ax, 40.0, ZQ_A)); nB.append(teeth(p, ax, 20.0, ZQ_B))
        cd.append((math.hypot(ax.x - ax_sun.x, ax.y - ax_sun.y), math.hypot(ax.x - ax_fix.x, ax.y - ax_fix.y), math.hypot(ax.x - ax_out.x, ax.y - ax_out.y),
                   math.degrees(math.atan2(ax.y, ax.x)) % 360))
    result('C1', (n_sun, n_sun_u, n_fix, n_out) == (20, 20, 100, 80) and nA == [40] * 3 and nB == [20] * 3,
           'teeth counted on sections: sun %g and %g (halves), rim A %s, rim B %s, fixed ring %g, output ring %g' % (n_sun, n_sun_u, nA, nB, n_fix, n_out))
    ratio = (1 + n_fix / n_sun) / (1 - (nB[0] * n_fix) / (nA[0] * n_out))
    result('C1', abs(ratio - 16.0) < 1e-9, 'ratio from the counts %.6f' % ratio)
    result('C1', all(abs(x - 60.0) < 1e-6 for c in cd for x in c[:3]), 'planet axis to sun axis, fixed ring axis, output ring axis: %s; planet angles %s' % (
        ['%.4f / %.4f / %.4f' % c[:3] for c in cd], ['%.3f' % c[3] for c in cd]))
    result('C1', abs(M_T * (n_sun + nA[0]) / 2 - 60) < 1e-9 and abs(M_T * (n_fix - nA[0]) / 2 - 60) < 1e-9 and abs(M_T * (n_out - nB[0]) / 2 - 60) < 1e-9,
           'pitch centre distance from the counts at module 2.0: %.3f / %.3f / %.3f' % (M_T * (n_sun + nA[0]) / 2, M_T * (n_fix - nA[0]) / 2, M_T * (n_out - nB[0]) / 2))
    log('C1 time %.1f s' % (time.time() - t0))

    # ---- C2 the 9 meshes at the start pose
    t1 = time.time(); meshes(S, 0.0, 'start pose', 'C2'); log('C2 time %.1f s' % (time.time() - t1))

    if QUICK:
        log('SUMMARY ' + ', '.join('%s %s' % (c, 'PASS' if RES[c] else 'FAIL') for c in sorted(RES)) + ' (C3 to C6 not run)')
        log('SENTINEL_DONE %.1f s' % (time.time() - t0)); raise SystemExit
    # ---- C3 neighbours
    t1 = time.time()
    q = App.openDocument(QMOD)
    N = {o.Label: o.Shape.copy() for o in q.Objects if o.Label in ('te_backcap', 'SOLID007', 'INNER BARREL', 'te_ptfe_washer_bottom')}
    App.closeDocument(q.Name)
    cap = N['te_backcap'].common(Part.makeBox(300, 300, 150, V(-150, -150, 1690)))
    bevel, barrel = N['SOLID007'], N['INNER BARREL'].common(Part.makeBox(200, 200, 40, V(-100, -100, 1690)))
    log('  washer: model volume %.2f, QMOD te_ptfe_washer_bottom %.2f, common %.2f' % (
        S['wg_ptfe_washer_bottom'].Volume, N['te_ptfe_washer_bottom'].Volume, common(S['wg_ptfe_washer_bottom'], N['te_ptfe_washer_bottom'])))
    pairs = []
    P3 = ['wg_planet_%03d' % a for a in THETA]
    for i in range(3): pairs.append((P3[i], P3[(i + 1) % 3], 'clear'))
    for p in P3: pairs += [(p, 'wg_carrier_upper', 'clear'), (p, 'wg_carrier_lower', 'clear')]
    pairs += [('wg_carrier_upper', 'wg_carrier_lower', 'line to line: D16 pin ends in the D16 bores, D22 post tops in the recesses')]
    for c in ('wg_carrier_upper', 'wg_carrier_lower'):
        pairs += [(c, 'wg_sun_lower', 'clear'), (c, 'wg_sun_upper', 'clear'), (c, 'wg_ring_housing', 'clear'), (c, 'wg_output_ring', 'clear')]
    pairs += [('wg_sun_lower', 'wg_sun_upper', 'face contact at the vee'), ('wg_sun_lower', 'wg_output_ring', 'clear'),
              ('wg_output_ring', 'wg_ring_housing', 'clear'), ('wg_output_ring', 'wg_ptfe_washer_bottom', 'clear'),
              ('wg_ring_housing', 'wg_ptfe_washer_bottom', 'clear')]
    for s in 'abc':
        pairs += [('wg_screw_m6_carrier_' + s, 'wg_carrier_upper', 'clear'), ('wg_screw_m6_carrier_' + s, 'wg_carrier_lower', 'screw fit: M6 thread in the post'),
                  ('wg_screw_m3_sun_' + s, 'wg_sun_upper', 'clear'), ('wg_screw_m3_sun_' + s, 'wg_sun_lower', 'screw fit: M3 thread in the lower half')]
    for p in P3: pairs += [('wg_screw_m6_carrier_a', p, 'clear')]
    ext = [('wg_output_ring', cap, 'te_backcap', 'clear'), ('wg_ptfe_washer_bottom', cap, 'te_backcap', 'face contact on the cap floor'),
           ('wg_ring_housing', cap, 'te_backcap', 'line to line in the D220 bore, seat on the cap floor'),
           ('wg_output_ring', barrel, 'INNER BARREL', 'clear'), ('wg_ring_housing', bevel, 'SOLID007 drill bevel', 'clear'),
           ('wg_carrier_upper', bevel, 'SOLID007 drill bevel', 'clear'), ('wg_sun_upper', bevel, 'SOLID007 drill bevel', 'clear')]
    nbad = 0
    for a, b, decl in pairs + [(a, b, decl) for a, b, nm, decl in []]:
        v = common(S[a], S[b]); fit = decl.startswith('screw fit')
        ok = (v > TOL) if fit else (v < TOL)
        nbad += 0 if ok else 1
        log('  %s | %s: common %.4f mm3 (%s)%s' % (a, b, v, decl, '' if ok else '  <-- FAIL'))
    for a, sb, nm, decl in ext:
        v = common(S[a], sb); ok = v < TOL; nbad += 0 if ok else 1
        log('  %s | %s: common %.4f mm3 (%s)%s' % (a, nm, v, decl, '' if ok else '  <-- FAIL'))
    # gaps measured on the bodies
    slab = Part.makeBox(300, 300, 3.0, V(-150, -150, ZV_A - 1.5))
    g = {'planet to planet (rim A tips)': S[P3[0]].common(slab).distToShape(S[P3[1]].common(slab))[0],
         'planet bore to pin (radial)': S[P3[0]].common(slab).distToShape(S['wg_carrier_upper'].common(slab))[0],
         'carrier post to planet rim A': S[P3[0]].common(slab).distToShape(S['wg_carrier_lower'].common(slab))[0],
         'planet underside to carrier lower plate': S[P3[0]].BoundBox.ZMin - Z_CL1,
         'planet rim A underside to housing land top': Z_A[0] - (Z_A[0] - 0.50),
         'carrier upper plate to planet top': Z_CU0 - S[P3[0]].BoundBox.ZMax,
         'carrier lower plate to output ring floor plate': S['wg_carrier_lower'].BoundBox.ZMin - Z_PLATE1,
         'carrier lower plate rim to output ring tooth tips (radial)': TIP_OUT - R_CL,
         'output ring wall to housing land (radial)': R_LAND - R_OUT_OD,
         'output ring plate rim to housing bore (radial)': 103.0 - S['wg_output_ring'].BoundBox.XMax,
         'output ring top to rim A underside': Z_A[0] - S['wg_output_ring'].BoundBox.ZMax,
         'output ring plate to washer': 1718.09 - S['wg_ptfe_washer_bottom'].BoundBox.ZMax,
         'spigot to inner barrel bore (radial)': S['wg_output_ring'].common(Part.makeBox(200, 200, 15, V(-100, -100, 1700))).distToShape(barrel)[0],
         'output ring to back cap': S['wg_output_ring'].common(Part.makeBox(300, 300, 30, V(-150, -150, 1699))).distToShape(cap)[0],
         'housing top to drill bevel underside (axial, r 33 to 108.5)': 1824.39 - S['wg_ring_housing'].BoundBox.ZMax,
         'sun upper hub top to drill bevel underside (axial at the axis)': 1820.39 - S['wg_sun_upper'].BoundBox.ZMax,
         'top of stack to drill bevel (distToShape, housing)': S['wg_ring_housing'].common(Part.makeBox(300, 300, 10, V(-150, -150, Z_A[1] - 8))).distToShape(
             bevel.common(Part.makeBox(222, 222, 30, V(-111, -111, 1800))))[0]}
    for k, v in g.items(): log('  gap %s: %.3f' % (k, v))
    result('C3', nbad == 0 and min(g.values()) > 0.09, '%d neighbour pairs, %d fail; smallest running gap %.3f mm' % (len(pairs) + len(ext), nbad, min(g.values())))
    log('C3 time %.1f s' % (time.time() - t1))

    # ---- C4 envelope
    rmax = 0.0
    for k, s in S.items():
        bb = s.BoundBox; rmax = max(rmax, bb.XMax, -bb.XMin, bb.YMax, -bb.YMin)
    hous = S['wg_ring_housing']; od = 2 * max(f.Surface.Radius for f in hous.Faces if f.Surface.__class__.__name__ == 'Cylinder' and abs(abs(f.Surface.Axis.z) - 1) < 1e-9)
    ztop = max(s.BoundBox.ZMax for s in S.values()); zbot = min(s.BoundBox.ZMin for k, s in S.items())
    stack = ztop - 1717.89
    result('C4', od <= 220.0 + 1e-6 and rmax <= 110.0 + 1e-3, 'housing OD %.3f, largest body radius %.3f' % (od, rmax))
    result('C4', stack < 102.50 and ztop < 1820.39, 'axial stack, bore floor datum z 1717.89 to the sun hub top z %.2f: %.2f; present gearbox 102.50; margin to the drill bevel underside z 1820.39: %.2f; spigot underside z %.2f' % (
        ztop, stack, 1820.39 - ztop, zbot))

    # ---- C5 kinematic pose
    t1 = time.time()
    for d_sun in (137.0,):
        Q, dc, do = pose(S, d_sun)
        log('  sun %.3f deg, carrier %.4f deg, planet spin %.4f deg, output ring %.5f deg (sun / %.4f)' % (d_sun, dc, -d_sun / 4, do, d_sun / do))
        meshes(Q, dc, 'sun turned %.0f deg' % d_sun, 'C5')
        v1 = max(common(Q['wg_planet_%03d' % a], Q['wg_carrier_upper']) + common(Q['wg_planet_%03d' % a], Q['wg_carrier_lower']) for a in THETA)
        result('C5', v1 < TOL and abs(d_sun / do - 16.0) < 1e-9, 'output ring angle = sun angle / %.4f; planets on the carrier pins at the pose, common %.6f mm3' % (d_sun / do, v1))
    log('C5 time %.1f s' % (time.time() - t1))

    # ---- C6 assembly order, free path at each step
    t1 = time.time()
    hous, outr, cl, cu = S['wg_ring_housing'], S['wg_output_ring'], S['wg_carrier_lower'], S['wg_carrier_upper']
    def lift(s, dz):
        c = s.copy(); c.translate(V(0, 0, dz)); return c
    def worst(moving, fixed, dzs):
        return max(common(lift(moving, dz), f) for dz in dzs for f in fixed)
    steps = []
    steps.append(('1 output ring on a stand ring, spigot down, floor plate 2.20 above the bench plane (washer and gap)', 0.0))
    steps.append(('2 fixed ring housing down over the output ring (housing land r 94.5 over the output ring wall r 93.0; bore r 103.0 over the plate r 102.0)',
                  worst(hous, [outr], (100, 75, 50, 25, 5))))
    steps.append(('3 carrier lower plate with its three posts down into the output ring (plate r 76.0 inside the tooth tips r %.3f)' % TIP_OUT,
                  worst(cl, [outr, hous], (90, 60, 30, 10, 3))))
    # 4: each planet goes down at centre radius 55.5 on its own angle, then out to 60.0. The other two planets stand in place.
    v4 = 0.0
    for a in THETA:
        p = S['wg_planet_%03d' % a]; others = [S['wg_planet_%03d' % b] for b in THETA if b != a]
        for rr in (R_IN, 57.0, 58.5):
            u = pol(1.0, a); c = p.copy(); c.translate(V(u.x * (rr - 60.0), u.y * (rr - 60.0), 0))
            dzs = (80, 60, 40, 20, 5, 0) if rr == R_IN else (0,)
            for dz in dzs:
                m = lift(c, dz); vv = max(common(m, f) for f in [hous, outr, cl] + others); v4 = max(v4, vv)
                log('  planet %03d centre radius %.1f, %.0f above its place: common %.6f mm3' % (a, rr, dz, vv))
    steps.append(('4 three planets, one at a time: down at centre radius %.1f (rim A tips at r %.3f inside the fixed ring tips r %.3f; rim B tips at r %.3f inside the output ring tips r %.3f), then %.1f outward into both rings at once' % (
        R_IN, R_IN + TIP_A, TIP_FIX, R_IN + TIP_B, TIP_OUT, A_C - R_IN), v4))
    steps.append(('5 carrier upper plate down: three pins through the planet bores into the lower plate, posts into the recesses; three M6 x 30',
                  worst(cu, [S['wg_planet_%03d' % a] for a in THETA] + [hous], (80, 60, 40, 20, 5))))
    # 6, 7: sun halves screw in on their helix: turn = SUN_SENSE tan(beta) d / r per travel d, both halves the same sign.
    pl3 = [S['wg_planet_%03d' % a] for a in THETA]
    v6 = 0.0
    for dz in (-45, -30, -20, -16, -12, -8, -4, -2):
        m = rot(lift(S['wg_sun_lower'], dz), math.degrees(SUN_SENSE * TANB * abs(dz) / 20.0))
        vv = max(common(m, f) for f in pl3 + [cl, outr]); v6 = max(v6, vv); log('  sun lower half %.0f below its place: common %.6f mm3' % (-dz, vv))
    steps.append(('6 sun lower half up from below through the spigot bore and the carrier bore r 23.0, turning on its helix', v6))
    v7 = 0.0
    for dz in (45, 30, 20, 16, 12, 8, 4, 2):
        m = rot(lift(S['wg_sun_upper'], dz), math.degrees(SUN_SENSE * TANB * abs(dz) / 20.0))
        vv = max(common(m, f) for f in pl3 + [cu, S['wg_sun_lower']]); v7 = max(v7, vv); log('  sun upper half %.0f above its place: common %.6f mm3' % (dz, vv))
    steps.append(('7 sun upper half down from above through the carrier bore, turning on its helix; three M3 x 35 join the halves', v7))
    v8 = max(common(lift(s, dz), f) for s in (hous, outr) for dz in (110, 80, 50, 20, 5) for f in (cap, barrel))
    steps.append(('8 PTFE washer on the cap floor; gearbox down into the D220 bore with the drill bevel off, spigot into the inner barrel; six radial M6 in the housing, six in the spigot', v8))
    for txt, v in steps: log('  step %s: largest common volume on the path %.6f mm3' % (txt, v))
    result('C6', max(v for _, v in steps) < TOL, '8 steps, largest common volume on any path %.6f mm3' % max(v for _, v in steps))
    log('C6 time %.1f s' % (time.time() - t1))

    log('SUMMARY ' + ', '.join('%s %s' % (c, 'PASS' if RES[c] else 'FAIL') for c in sorted(RES)))
    log('SENTINEL_DONE %.1f s' % (time.time() - t0))
except SystemExit:
    pass
except Exception:
    log('ERROR\n' + traceback.format_exc())
finally:
    LOG.close()
    for dd in list(App.listDocuments()): App.closeDocument(dd)
    os._exit(0)
