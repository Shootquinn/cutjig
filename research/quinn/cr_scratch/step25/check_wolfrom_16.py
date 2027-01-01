# Step 25.5e Engineer: checks C1 to C7 on wolfrom_gearbox_16to1.FCStd (Quinn's fabrication method). Log: check_wolfrom_16.log.
# Run: "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" check_wolfrom_16.py     (WG_QUICK=1: C1 and C2 only)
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
QUICK = os.environ.get('WG_QUICK') == '1'
A_C, THETA = 60.0, [0.0, 120.0, 240.0]
Z_PLATE0, Z_PLATE1 = 1718.09, 1730.09; Z_CL1 = Z_PLATE1 + 0.80 + 6.00
Z_B = (Z_CL1 + 0.30, Z_CL1 + 0.30 + FACE_W); Z_OUT_TOP = Z_B[1] + 0.50
Z_A = (Z_OUT_TOP + 1.00, Z_OUT_TOP + 1.00 + FACE_W); ZV_A = (Z_A[0] + Z_A[1]) / 2; Z_TOP = Z_A[1]; Z_CU0 = Z_TOP + 0.30
M_N = M_T * math.cos(math.radians(BETA)); TIP_FIX, TIP_OUT, TIP_A, TIP_B = 100.0 - M_N, 80.0 - M_N, 40.0 + M_N, 20.0 + M_N
R_POST, R_BORE, R_PRONG, R_SLOT, R_IN = 9.0, 9.15, 13.9, 14.0, 55.5
ZQ_A, ZQ_AU, ZQ_B = Z_A[0] + FACE_W / 4, Z_A[1] - FACE_W / 4, Z_B[0] + FACE_W / 4   # section heights inside the lower and upper halves
TOL = 1e-3                                       # mm3
O, ZAX = V(0, 0, 0), V(0, 0, 1)
PA = ['wg_planet_a_%03d' % a for a in THETA]; PB = ['wg_planet_b_%03d' % a for a in THETA]
PRINTED = ['wg_ring_housing', 'wg_sun'] + PA      # the print-in-place input stage

def pol(r, a): return V(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 0)
def box(c, half, z0, z1): return Part.makeBox(2 * half, 2 * half, z1 - z0, V(c.x - half, c.y - half, z0))
def slab(z0, z1): return Part.makeBox(300, 300, z1 - z0, V(-150, -150, z0))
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
def lift(s, dz):
    c = s.copy(); c.translate(V(0, 0, dz)); return c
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

def axial_r(shape, rmax, z0=None, z1=None):
    """Largest radius under rmax of a cylinder face on the z axis (optionally inside z0..z1)."""
    if z0 is not None: shape = shape.common(Part.makeBox(300, 300, z1 - z0, V(-150, -150, z0)))
    rr = [f.Surface.Radius for f in shape.Faces if f.Surface.__class__.__name__ == 'Cylinder' and abs(f.Surface.Center.x) < 1e-6
          and abs(f.Surface.Center.y) < 1e-6 and abs(abs(f.Surface.Axis.z) - 1) < 1e-9 and f.Surface.Radius < rmax]
    return max(rr)

def pose(S, d_sun):
    """Bodies with the sun turned d_sun deg: cage d_sun/6, planet spin -d_sun/4 absolute, output ring and flange d_sun/16."""
    dc, do = d_sun * 20.0 / 120.0, d_sun / 16.0
    Q = {}
    for k, s in S.items():
        if k == 'wg_sun': Q[k] = rot(s, d_sun)
        elif k.startswith('wg_cage') or k.startswith('wg_screw_m6_cage'): Q[k] = rot(s, dc)
        elif k.startswith('wg_output') or k.startswith('wg_screw_m6_flange'): Q[k] = rot(s, do)
        elif k.startswith('wg_planet'):
            a = float(k[-3:]); c = rot(s, dc)                       # orbit with the cage (spin dc with it)
            Q[k] = rot(c, -d_sun / 4.0 - dc, pol(A_C, a + dc))      # rest of the spin about its own axis
        else: Q[k] = s
    return Q, dc, do

def meshes(S, dc, tag, c):
    worst_v, worst_d = 0.0, 1e9
    for a in THETA:
        pa, pb = S['wg_planet_a_%03d' % a], S['wg_planet_b_%03d' % a]; aa = a + dc
        for nm, p, other, rp, (z0, z1) in (('rim A / sun', pa, S['wg_sun'], 20.0, Z_A), ('rim A / fixed ring', pa, S['wg_ring_housing'], 100.0, Z_A),
                                          ('rim B / output ring', pb, S['wg_output_ring'], 80.0, Z_B)):
            v, d = clipped(p, other, box(pol(rp, aa), 12.0, z0 - 1.5, z1 + 1.5))
            worst_v = max(worst_v, v); worst_d = min(worst_d, d)
            log('  %s mesh planet %03d %s: common %.6f mm3, flank gap %.4f mm' % (tag, a, nm, v, d))
    result(c, worst_v < TOL and worst_d > 0.01, '%s: 9 meshes, largest common volume %.6f mm3, smallest flank gap %.4f mm' % (tag, worst_v, worst_d))
    return worst_d

t0 = time.time()
try:
    d = App.openDocument(ROOT + 'wolfrom_gearbox_16to1.FCStd')
    S = {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == 'Part::Feature'}
    App.closeDocument(d.Name)
    log('MODEL %d bodies: %s' % (len(S), ', '.join(sorted(S))))
    sun, hous, outr, flange, cgo, cgt = (S[k] for k in ('wg_sun', 'wg_ring_housing', 'wg_output_ring', 'wg_output_flange', 'wg_cage_output_plate', 'wg_cage_top_plate'))

    # ---- C1 tooth counts, ratio, centre distances
    ax_sun = axis_of(sun, 17.0); ax_fix = axis_of(hous, 110.0); ax_out = axis_of(outr, 100.0)
    n_sun = teeth(sun, ax_sun, 20.0, ZQ_A); n_sun_u = teeth(sun, ax_sun, 20.0, ZQ_AU)
    n_fix = teeth(hous, ax_fix, 100.0, ZQ_A); n_out = teeth(outr, ax_out, 80.0, ZQ_B)
    nA, nB, cd = [], [], []
    for ka, kb in zip(PA, PB):
        ax = axis_of(S[ka], R_BORE); axb = axis_of(S[kb], R_BORE)
        nA.append(teeth(S[ka], ax, 40.0, ZQ_A)); nB.append(teeth(S[kb], axb, 20.0, ZQ_B))
        cd.append((math.hypot(ax.x - ax_sun.x, ax.y - ax_sun.y), math.hypot(ax.x - ax_fix.x, ax.y - ax_fix.y), math.hypot(axb.x - ax_out.x, axb.y - ax_out.y),
                   math.degrees(math.atan2(ax.y, ax.x)) % 360, math.hypot(ax.x - axb.x, ax.y - axb.y)))
    result('C1', (n_sun, n_sun_u, n_fix, n_out) == (20, 20, 100, 80) and nA == [40] * 3 and nB == [20] * 3,
           'teeth counted on sections: sun %g (both halves of the vee), rim A %s, rim B %s, fixed ring %g, output ring %g' % (n_sun, nA, nB, n_fix, n_out))
    ratio = (1 + n_fix / n_sun) / (1 - (nB[0] * n_fix) / (nA[0] * n_out))
    result('C1', abs(ratio - 16.0) < 1e-9, 'ratio from the counts %.6f' % ratio)
    result('C1', all(abs(x - 60.0) < 1e-6 for c in cd for x in c[:3]) and all(c[4] < 1e-6 for c in cd),
           'rim A axis to sun axis and to fixed ring axis, rim B axis to output ring axis: %s; planet angles %s; rim A to rim B axis offset %.6f' % (
               ['%.4f / %.4f / %.4f' % c[:3] for c in cd], ['%.3f' % c[3] for c in cd], max(c[4] for c in cd)))
    log('C1 time %.1f s' % (time.time() - t0))

    # ---- C2 the 9 meshes at the start pose
    t1 = time.time(); flank = meshes(S, 0.0, 'start pose', 'C2'); log('C2 time %.1f s' % (time.time() - t1))
    if QUICK:
        log('SUMMARY ' + ', '.join('%s %s' % (c, 'PASS' if RES[c] else 'FAIL') for c in sorted(RES)) + ' (C3 to C7 not run)')
        log('SENTINEL_DONE %.1f s' % (time.time() - t0)); raise SystemExit

    # ---- C3 changed parts against their neighbours
    t1 = time.time()
    q = App.openDocument(QMOD)
    N = {o.Label: o.Shape.copy() for o in q.Objects if o.Label in ('te_backcap', 'SOLID007', 'INNER BARREL')}
    App.closeDocument(q.Name)
    cap = N['te_backcap'].common(Part.makeBox(300, 300, 150, V(-150, -150, 1690)))
    bevel, barrel = N['SOLID007'], N['INNER BARREL'].common(Part.makeBox(200, 200, 40, V(-100, -100, 1690)))
    L2L = 'line to line'
    pairs = []
    for ka, kb in zip(PA, PB):
        pairs += [(ka, kb, L2L + ': fork flanks'), (ka, 'wg_cage_output_plate', 'clear'), (kb, 'wg_cage_output_plate', 'clear'),
                  (ka, 'wg_cage_top_plate', 'clear'), (kb, 'wg_cage_top_plate', 'clear'), (ka, 'wg_output_ring', 'clear'),
                  (kb, 'wg_output_flange', 'clear'), (kb, 'wg_sun', 'clear'), (kb, 'wg_ring_housing', 'clear')]
    pairs += [(PA[0], PA[1], 'clear'), (PB[0], PB[1], 'clear'),
              ('wg_sun', 'wg_cage_output_plate', 'clear'), ('wg_sun', 'wg_cage_top_plate', 'clear'), ('wg_sun', 'wg_output_flange', 'clear'),
              ('wg_cage_output_plate', 'wg_cage_top_plate', L2L + ': D18 post ends in the recesses'), ('wg_cage_output_plate', 'wg_output_ring', 'clear'),
              ('wg_cage_output_plate', 'wg_output_flange', 'clear'), ('wg_cage_top_plate', 'wg_ring_housing', 'clear'),
              ('wg_output_ring', 'wg_output_flange', L2L + ': seat and register lip'), ('wg_output_ring', 'wg_ring_housing', 'clear'),
              ('wg_output_flange', 'wg_ring_housing', 'clear'), ('wg_output_flange', 'wg_ptfe_washer_bottom', 'clear'), ('wg_ring_housing', 'wg_ptfe_washer_bottom', 'clear')]
    for s in 'abc':
        pairs += [('wg_screw_m6_cage_' + s, 'wg_cage_top_plate', 'clear'), ('wg_screw_m6_cage_' + s, 'wg_cage_output_plate', 'screw fit: M6 thread in the post')]
    for s in 'abcdef':
        pairs += [('wg_screw_m6_flange_' + s, 'wg_output_flange', 'clear'), ('wg_screw_m6_flange_' + s, 'wg_output_ring', 'screw fit: M6 thread in the ring'),
                  ('wg_screw_m6_flange_' + s, 'wg_ptfe_washer_bottom', 'clear')]
    ext = [('wg_output_flange', cap, 'te_backcap', 'clear'), ('wg_ring_housing', cap, 'te_backcap', 'line to line in the D220 bore, seat on the cap floor'),
           ('wg_output_flange', barrel, 'INNER BARREL', 'clear'), ('wg_ring_housing', bevel, 'SOLID007 drill bevel', 'clear'),
           ('wg_cage_top_plate', bevel, 'SOLID007 drill bevel', 'clear')]
    nbad = 0
    for a, b, decl in pairs:
        v = common(S[a], S[b]); fit = decl.startswith('screw fit')
        ok = (v > TOL) if fit else (v < TOL)
        nbad += 0 if ok else 1
        log('  %s | %s: common %.4f mm3 (%s)%s' % (a, b, v, decl, '' if ok else '  <-- FAIL'))
    for a, sb, nm, decl in ext:
        v = common(S[a], sb); ok = v < TOL; nbad += 0 if ok else 1
        log('  %s | %s: common %.4f mm3 (%s)%s' % (a, nm, v, decl, '' if ok else '  <-- FAIL'))
    sA, sB = slab(ZV_A - 1.5, ZV_A + 1.5), slab(Z_B[0] + 6, Z_B[0] + 9)
    g = {'post in rim A prong bore (radial)': S[PA[0]].common(sA).distToShape(cgo.common(sA))[0],
         'post in rim B prong bore (radial)': S[PB[0]].common(sB).distToShape(cgo.common(sB))[0],
         'prong outer face to slot wall (radial)': R_SLOT - R_PRONG,
         'planet to planet (rim A tips)': S[PA[0]].common(sA).distToShape(S[PA[1]].common(sA))[0],
         'planet underside to cage output plate': S[PB[0]].BoundBox.ZMin - Z_CL1,
         'cage top plate to the flush face': Z_CU0 - max(S[PA[0]].BoundBox.ZMax, sun.BoundBox.ZMax, hous.BoundBox.ZMax),
         'cage output plate to flange plate': cgo.BoundBox.ZMin - Z_PLATE1,
         'cage output plate rim to output ring tooth tips (radial)': TIP_OUT - cgo.BoundBox.XMax,
         'sun hub in cage output plate hole (radial)': axial_r(cgo, 17.6) - axial_r(sun, 17.6, 1729.0, 1737.0),    # 25.15: counterbore radius minus hub radius, from the shapes
         'sun hub underside to flange plate top': sun.BoundBox.ZMin - Z_PLATE1,
         'output ring wall to housing bore (radial)': 103.0 - outr.BoundBox.XMax,
         'flange rim to housing bore (radial)': 103.0 - flange.BoundBox.XMax,
         'output ring top to rim A underside': Z_A[0] - outr.BoundBox.ZMax,
         'flange plate to washer': Z_PLATE0 - S['wg_ptfe_washer_bottom'].BoundBox.ZMax,
         'flange screw head below the thrust face': S['wg_screw_m6_flange_a'].BoundBox.ZMin - Z_PLATE0,
         'spigot to inner barrel bore (radial)': flange.common(slab(1700, 1715)).distToShape(barrel)[0],
         'cage top plate to drill bevel underside (axial at the axis, z 1820.39)': 1820.39 - cgt.BoundBox.ZMax}
    for k, v in g.items(): log('  gap %s: %.3f' % (k, v))
    log('  housing M6 thread: major r 3.0597 top at z %.3f, %.3f above the 100-tooth band start z %.2f; thread starts at r 102.6, outside the tooth root r 102.415' % (1767.49 + 3.0597, 1767.49 + 3.0597 - (Z_A[0] - 0.50), Z_A[0] - 0.50))
    # fork: lash at the seated position and the flank gap with the halves 1.0 apart
    a0, b0 = S[PA[0]], S[PB[0]]; c0 = pol(A_C, 0.0)
    lash = [common(a0, rot(b0, dd, c0)) for dd in (-0.2, 0.2)]
    open1 = a0.common(slab(Z_B[1] + 0.2, Z_A[0] - 0.2)).distToShape(lift(b0, -1.0).common(slab(Z_B[1] + 0.2, Z_A[0] - 0.2)))[0]
    wall = min(f.Surface.Radius for f in S[PB[0]].Faces if f.Surface.__class__.__name__ == 'Cylinder' and f.Surface.Radius > R_PRONG + 0.05)   # pocket radius for the rim A prongs inside the rim B band
    log('  fork: rim B turned -0.2 / +0.2 deg on its axis against rim A: common %.3f / %.3f mm3 (0 lash at the seated position when both are over 0)' % tuple(lash))
    log('  fork: flank gap with rim B 1.0 short of its seat: %.4f mm; rim A prong pocket radius in rim B %.3f, wall under the tooth root %.3f' % (open1, wall, 20.0 - 1.25 * M_N - wall))
    result('C3', nbad == 0 and min(g.values()) > 0.09 and min(lash) > 0.01 and 20.0 - 1.25 * M_N - wall >= 3.5,
           '%d neighbour pairs, %d fail; smallest running gap %.3f mm; fork lash 0 at the seat' % (len(pairs) + len(ext), nbad, min(g.values())))
    log('C3 time %.1f s' % (time.time() - t1))

    # ---- C4 envelope
    rmax = max(max(b.XMax, -b.XMin, b.YMax, -b.YMin) for b in (s.optimalBoundingBox(False, False) for s in S.values()))   # tight box (thread faces)
    od = 2 * max(f.Surface.Radius for f in hous.Faces if f.Surface.__class__.__name__ == 'Cylinder' and abs(abs(f.Surface.Axis.z) - 1) < 1e-9)
    ztop = max(s.BoundBox.ZMax for s in S.values()); zbot = min(s.BoundBox.ZMin for s in S.values())
    stack = ztop - 1717.89
    result('C4', od <= 220.0 + 1e-6 and rmax <= 110.0 + 1e-3, 'housing OD %.3f, largest body radius %.3f' % (od, rmax))
    result('C4', stack < 102.50 and ztop < 1820.39, 'axial stack, bore floor datum z 1717.89 to the cage top plate z %.2f: %.2f; present gearbox 102.50; margin to the drill bevel underside z 1820.39: %.2f; spigot underside z %.2f' % (
        ztop, stack, 1820.39 - ztop, zbot))
    flush = [S[k].BoundBox.ZMax for k in PRINTED]
    result('C4', max(flush) - min(flush) < 1e-6, 'flush plane: housing, sun and three rim A tops at z %.3f (spread %.6f)' % (max(flush), max(flush) - min(flush)))

    # ---- C5 kinematic pose
    t1 = time.time()
    d_sun = 137.0
    Q, dc, do = pose(S, d_sun)
    log('  sun %.3f deg, cage %.4f deg, planet spin %.4f deg, output ring %.5f deg (sun / %.4f)' % (d_sun, dc, -d_sun / 4, do, d_sun / do))
    meshes(Q, dc, 'sun turned %.0f deg' % d_sun, 'C5')
    v1 = max(common(Q[k], Q['wg_cage_output_plate']) + common(Q[k], Q['wg_cage_top_plate']) for k in PA + PB)
    v2 = max(common(Q[ka], Q[kb]) for ka, kb in zip(PA, PB))
    result('C5', v1 < TOL and v2 < TOL and abs(d_sun / do - 16.0) < 1e-9, 'output ring angle = sun angle / %.4f; planet halves on the cage posts at the pose, common %.6f mm3; rim A against rim B %.6f mm3' % (d_sun / do, v1, v2))
    log('C5 time %.1f s' % (time.time() - t1))

    # ---- C6 assembly order (Quinn's method). Model z up; the bench work is done flush face down, so "onto the input stage" is a move in +z here.
    t1 = time.time()
    steps = [('1 input stage off the printer, flush face down: housing, sun, three rim A halves, meshed as printed (C7)', 0.0)]
    v2 = 0.0
    for a, kb in zip(THETA, PB):                                    # rim B halves into the bare ring from the centre outward
        others = [S[k] for k in PB if k != kb]
        for rr in (R_IN, 57.0, 58.5):
            u = pol(1.0, a); c = S[kb].copy(); c.translate(V(u.x * (rr - A_C), u.y * (rr - A_C), 0))
            vv = max(common(c, f) for f in [outr] + others); v2 = max(v2, vv)
            log('  rim B %03d at centre radius %.1f in the output ring: common %.6f mm3' % (a, rr, vv))
    steps.append(('2 three rim B halves into the 80-tooth ring, one at a time: in at centre radius %.1f (tips r %.3f inside the ring tips r %.3f), then %.1f outward into mesh' % (
        R_IN, R_IN + TIP_B, TIP_OUT, A_C - R_IN), v2))
    v3 = 0.0
    for dz in (-70, -50, -30, -15, -5, -1):                         # ring with its three rim B halves, moved along the axis onto the input stage
        vv = max([common(lift(S[kb], dz), S[ka]) for ka, kb in zip(PA, PB)] + [common(lift(S[kb], dz), sun) for kb in PB] +
                 [common(lift(outr, dz), hous), common(lift(outr, dz), sun)] + [common(lift(outr, dz), S[ka]) for ka in PA])
        v3 = max(v3, vv); log('  ring and rim B halves %.0f short of their seat: common %.6f mm3' % (-dz, vv))
    steps.append(('3 ring with the three rim B halves onto the input stage along the axis: rim B prongs into the rim A halves, ring inside the housing bore (r 100.0 in r 103.0)', v3))
    v4 = max(common(lift(cgo, dz), f) for dz in (-85, -60, -40, -20, -5) for f in [S[k] for k in PA + PB] + [outr, sun])
    steps.append(('4 cage output plate in from the output side: three D18 posts through rim B and rim A, plate r 76.0 inside the ring tips r %.3f, hole over the sun hub' % TIP_OUT, v4))
    v5 = max(common(lift(c, dz), f) for c in (cgt, S['wg_screw_m6_cage_a']) for dz in (40, 20, 5) for f in [S[k] for k in PA + PB] + [hous, sun, cgo] if not (c is not cgt and f is cgo))
    steps.append(('5 flip; cage top plate onto the three post ends, three countersunk M6 x 30', v5))
    v6 = max(common(lift(flange, dz), f) for dz in (-60, -30, -10, -3) for f in (outr, cgo, hous, sun))
    v6 = max(v6, max(common(lift(S['wg_screw_m6_flange_a'], dz), flange) for dz in (-30, -10, -3)))
    steps.append(('6 output flange onto the ring (register lip r 100.0), six countersunk M6 x 30 from the underside', v6))
    v7 = max(common(lift(s, dz), f) for s in (hous, flange) for dz in (110, 80, 50, 20, 5) for f in (cap, barrel))
    steps.append(('7 washer on the cap floor; gearbox into the D220 bore, spigot into the inner barrel; six radial M6 in the housing, six in the spigot', v7))
    for txt, v in steps: log('  step %s: largest common volume on the path %.6f mm3' % (txt, v))
    result('C6', max(v for _, v in steps) < TOL, '%d steps, largest common volume on any path %.6f mm3' % (len(steps), max(v for _, v in steps)))
    log('C6 time %.1f s' % (time.time() - t1))

    # ---- C7 print-in-place input stage, flush face on the bed (print up = model -z)
    t1 = time.time()
    gaps = {'sun to rim A (flank)': flank}
    cl_s = slab(ZV_A - 3, ZV_A + 3)
    gaps['rim A tooth tip to fixed ring tooth root (radial)'] = (100.0 + 1.25 * M_N) - (A_C + TIP_A)
    gaps['sun tooth tip to rim A tooth root (radial)'] = A_C - (20.0 + M_N) - (40.0 - 1.25 * M_N)
    gaps['rim A to rim A'] = S[PA[0]].common(cl_s).distToShape(S[PA[1]].common(cl_s))[0]
    gaps['sun hub to rim A prong tube'] = sun.common(slab(Z_B[0], Z_A[0] - 0.5)).distToShape(S[PA[0]].common(slab(Z_B[0], Z_A[0] - 0.5)))[0]
    gaps['rim A prong tube to housing bore'] = hous.common(slab(Z_B[0], Z_A[0] - 1.0)).distToShape(S[PA[0]].common(slab(Z_B[0], Z_A[0] - 1.0)))[0]
    for k, v in gaps.items(): log('  printed-together gap %s: %.4f' % (k, v))
    flagged = []
    for k in PRINTED:
        for i, f in enumerate(S[k].Faces):
            u0, u1, v0, v1 = f.ParameterRange
            try: n = f.normalAt((u0 + u1) / 2, (v0 + v1) / 2)
            except Exception: continue
            if n.z > 0.7072 and f.BoundBox.ZMin < Z_TOP - 0.01:      # faces the bed at under 45 deg from the bed plane, and is not the bed face
                cm = f.BoundBox.Center; ang = math.degrees(math.atan2(cm.y, cm.x))
                bb = rot(f, -ang).BoundBox                               # box in the face's own radial frame
                prism = rot(Part.makeBox(max(bb.XLength, 0.2), max(bb.YLength, 0.2), Z_TOP - bb.ZMin, V(bb.XMin, bb.YMin, bb.ZMin)), ang)
                under = [o for o in PRINTED if o != k and common(S[o], prism) > TOL]
                kind = 'roof of a radial D%.2f hole' % (2 * f.Surface.Radius) if f.Surface.__class__.__name__ == 'Cylinder' else ('flat' if f.Surface.__class__.__name__ == 'Plane' else 'thread flank (%s)' % f.Surface.__class__.__name__)
                flagged.append((k, i, bb.ZMin, bb.ZMax, f.Area, kind, math.hypot(cm.x, cm.y) - bb.XLength / 2, under))
    for fl in flagged: log('  face under 45 deg: %s face %d z %.2f..%.2f area %.1f, %s, from r %.2f outward, printed bodies between it and the bed %s' % fl)
    over = [fl for fl in flagged if fl[7]]
    result('C7', min(gaps.values()) > 0.1 and not over, 'smallest gap between bodies printed together %.3f mm (tooth flanks); faces under 45 deg off the bed face (normal at the face centre): %d; of these over another printed body: %d; tooth flanks stand %.0f deg from the bed plane' % (
        min(gaps.values()), len(flagged), len(over), 90 - BETA))
    log('C7 time %.1f s' % (time.time() - t1))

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
