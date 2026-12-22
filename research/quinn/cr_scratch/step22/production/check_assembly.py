"""Step 22.6b Systems Engineer: check of the integrated assembly (tasks 1, 2, 3 and the gearbox extract for task 4).
Run: "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" check_assembly.py
Reads the QMOD STEP, the Target STEP and the production FCStd. Writes check_assembly_log.txt, two body lists (json)
and a gearbox-only FCStd made from the Target bodies. Edits no source. Last line: SENTINEL_DONE."""
import os, json, time, math, traceback
import FreeCAD as App, Part, Import
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
P = ROOT + 'research/quinn/cr_scratch/step22/production/'
QMOD = ROOT + 'CUT JIG - QMOD.step'
TARGET = P + 'CUT JIG - QMOD - gearbox R.step'
PROD = P + 'gearbox_R_production.FCStd'
GEARBOX = 'C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/check_gearbox_from_target.FCStd'
LOG = open(P + 'check_assembly_log.txt', 'w', buffering=1)
def log(s): LOG.write(s + '\n')

VOL_BRIEF, VOL_RULING, LEN_TOL = 1e-6, 5e-5, 1e-3
REMOVED = ['te_sun_shaft'] + ['te_planet_pin_in_' + c for c in 'abcde'] + ['te_retainer_in_' + c for c in 'abcde']
NEW = ['te_sun_in', 'te_sun_out', 'te_carrier_in_low', 'te_spider_in', 'te_ptfe_sun_mid']

def walk(doc):
    """Bodies (path, label, global shape, order index) and nodes (path -> ordered child labels, placement)."""
    bodies = []; nodes = {}; other = {}
    def rec(o, Pl, path):
        t = o.TypeId
        if t == 'App::Part':
            here = path + [o.Label]; G = Pl.multiply(o.Placement)
            kids = [k for k in o.Group if k.TypeId not in ('App::Origin',)]
            nodes['/'.join(here)] = {'children': [k.Label for k in kids], 'placement': pl(G)}
            for k in kids: rec(k, G, here)
        elif o.isDerivedFrom('Part::Feature'):
            s = o.Shape.copy(); s.Placement = Pl.multiply(o.Placement)
            bodies.append({'path': '/'.join(path), 'label': o.Label, 'shape': s})
        else:
            other[t] = other.get(t, 0) + 1
    for r in doc.RootObjects: rec(r, App.Placement(), [])
    return bodies, nodes, other
def pl(G):
    b = G.Base; q = G.Rotation.Q
    return [round(b.x, 6), round(b.y, 6), round(b.z, 6)] + [round(x, 9) for x in q]
def measure(s):
    sol = s.Solids; v = sum(x.Volume for x in sol)
    c = App.Vector()
    for x in sol: c = c + x.CenterOfMass * (x.Volume / v)
    try:
        b = s.optimalBoundingBox(False, False); tight = True
    except Exception:
        b = s.BoundBox; tight = False
    return {'vol': v, 'com': [c.x, c.y, c.z], 'box': [b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax], 'tight': tight,
            'faces': len(s.Faces), 'edges': len(s.Edges), 'verts': len(s.Vertexes), 'solids': len(sol), 'type': s.ShapeType}
def diff(a, b):
    dv = abs(a['vol'] - b['vol']) / b['vol']
    dc = math.sqrt(sum((p - q) ** 2 for p, q in zip(a['com'], b['com'])))
    db = max(abs(p - q) for p, q in zip(a['box'], b['box']))
    return dv, dc, db
def read_step(fn, tag):
    t = time.time(); d = App.newDocument(tag); Import.insert(fn, tag)
    log('%s IMPORT %s: %.1f s, %d objects' % (tag, fn, time.time() - t, len(d.Objects)))
    bodies, nodes, other = walk(d)
    t = time.time()
    for b in bodies: b.update(measure(b['shape']))
    log('%s bodies %d, tree nodes %d, other object types %s, measure %.1f s, loose boxes %d' % (
        tag, len(bodies), len(nodes), other, time.time() - t, sum(1 for b in bodies if not b['tight'])))
    json.dump({'bodies': [{k: v for k, v in b.items() if k != 'shape'} for b in bodies], 'nodes': nodes},
              open(P + 'check_%s_bodies.json' % tag.lower(), 'w'), indent=0)
    return d, bodies, nodes

t0 = time.time()
try:
    dq, QB, QN = read_step(QMOD, 'QMOD')
    for b in QB: b.pop('shape')
    App.closeDocument(dq.Name)
    dt, TB, TN = read_step(TARGET, 'TARGET')

    # ---- task 1: count, names, tree paths
    key = lambda b: (b['path'], b['label'])
    Q = {}; T = {}
    for b in QB: Q.setdefault(key(b), []).append(b)
    for b in TB: T.setdefault(key(b), []).append(b)
    log('TASK1 body count QMOD %d, Target %d, expected %d - 12 + 5 = %d' % (len(QB), len(TB), len(QB), len(QB) - 7))
    log('TASK1 repeated (path, label) keys: QMOD %d, Target %d' % (sum(1 for v in Q.values() if len(v) > 1), sum(1 for v in T.values() if len(v) > 1)))
    onlyq = sorted(k for k in Q if k not in T); onlyt = sorted(k for k in T if k not in Q)
    log('TASK1 in QMOD, not in Target: %d' % len(onlyq))
    for k in onlyq: log('  QMOD only: %s / %s  vol %.3f' % (k[0], k[1], Q[k][0]['vol']))
    log('TASK1 in Target, not in QMOD: %d' % len(onlyt))
    for k in onlyt: log('  Target only: %s / %s  vol %.3f' % (k[0], k[1], T[k][0]['vol']))
    exp_q = sorted(REMOVED); exp_t = sorted(n for n in NEW if n != 'te_spider_in')
    log('TASK1 names only in QMOD equal the removed list less te_spider_in: %s; names only in Target equal the added list less te_spider_in: %s' % (
        sorted(k[1] for k in onlyq) == exp_q, sorted(k[1] for k in onlyt) == exp_t))
    nq = sorted(QN); nt = sorted(TN)
    log('TASK1 tree nodes QMOD %d, Target %d; only in QMOD %s; only in Target %s' % (len(nq), len(nt), [n for n in nq if n not in TN], [n for n in nt if n not in QN]))
    for n in nq:
        if n not in TN: continue
        a = QN[n]['children']; b = TN[n]['children']
        dp = max(abs(x - y) for x, y in zip(QN[n]['placement'], TN[n]['placement']))
        if a == b and dp <= 1e-6: log('  node %s: %d children, same order, placement difference %.1e' % (n, len(a), dp)); continue
        a2 = [x for x in a if x not in REMOVED and x not in NEW]; b2 = [x for x in b if x not in NEW]
        log('  node %s: QMOD %d children, Target %d; order of the unchanged children equal: %s; placement difference %.1e' % (n, len(a), len(b), a2 == b2, dp))
        log('    QMOD order: ' + ', '.join(a)); log('    Target order: ' + ', '.join(b))

    # ---- task 2: unchanged bodies
    common = sorted(k for k in Q if k in T and k[1] != 'te_spider_in')
    rows = []; miss6 = []; miss5 = []; missc = []; missb = []; missf = []; misse = []
    for k in common:
        a = T[k][0]; b = Q[k][0]; dv, dc, db = diff(a, b)
        rows.append((k, dv, dc, db, a, b))
    # a pair that fails on position may be a numbering swap inside one node (IRIS WORKINGS): rematch by centre of mass
    bad = [r for r in rows if r[2] > LEN_TOL]
    if bad:
        log('TASK2 pairs off by centre of mass on the name match: %d; rematch inside the same node by nearest centre of mass' % len(bad))
        pool = [r[4] for r in bad]; fixed = []
        for r in bad:
            cand = [a for a in pool if a['path'] == r[5]['path']]
            best = min(cand, key=lambda a: diff(a, r[5])[1])
            dv, dc, db = diff(best, r[5]); fixed.append(((r[0][0], r[0][1] + ' <- ' + best['label']), dv, dc, db, best, r[5]))
        rows = [r for r in rows if r[2] <= LEN_TOL] + fixed
        used = [id(r[4]) for r in fixed]
        log('TASK2 rematch: %d pairs, distinct Target bodies used %d' % (len(fixed), len(set(used))))
    for k, dv, dc, db, a, b in rows:
        n = '%s / %s' % k
        if dv > VOL_BRIEF: miss6.append((dv, n, a['vol'], b['vol']))
        if dv > VOL_RULING: miss5.append((dv, n, a['vol'], b['vol']))
        if dc > LEN_TOL: missc.append((dc, n))
        if db > LEN_TOL: missb.append((db, n))
        if a['faces'] != b['faces'] or a['solids'] != b['solids']: missf.append((n, a['faces'], b['faces'], a['solids'], b['solids']))
        if a['edges'] != b['edges'] or a['verts'] != b['verts']: misse.append((n, a['edges'], b['edges'], a['verts'], b['verts']))
    wv = max(rows, key=lambda r: r[1]); wc = max(rows, key=lambda r: r[2]); wb = max(rows, key=lambda r: r[3])
    log('TASK2 unchanged bodies checked %d' % len(rows))
    log('TASK2 largest relative volume difference %.3e (%s / %s); largest centre of mass difference %.3e mm (%s / %s); largest box difference %.3e mm (%s / %s)' % (
        wv[1], wv[0][0], wv[0][1], wc[2], wc[0][0], wc[0][1], wb[3], wb[0][0], wb[0][1]))
    log('TASK2 misses: volume over 1e-6: %d; volume over 5e-5: %d; centre of mass over 1e-3 mm: %d; box over 1e-3 mm: %d; face or solid count: %d; edge or vertex count: %d' % (
        len(miss6), len(miss5), len(missc), len(missb), len(missf), len(misse)))
    for dv, n, va, vb in sorted(miss6, reverse=True): log('  volume over 1e-6: %s  %.3e  Target %.3f QMOD %.3f (%.3f mm3)' % (n, dv, va, vb, va - vb))
    for dc, n in missc: log('  centre of mass: %s  %.4e mm' % (n, dc))
    for db, n in missb: log('  box: %s  %.4e mm' % (n, db))
    for m in missf: log('  face or solid count: %s  faces Target %d QMOD %d, solids %d %d' % m)
    for m in misse: log('  edge or vertex count: %s  edges Target %d QMOD %d, vertices %d %d' % m)
    log('TASK2 sum of volumes of the unchanged bodies: Target %.3f, QMOD %.3f' % (sum(r[4]['vol'] for r in rows), sum(r[5]['vol'] for r in rows)))

    # ---- task 3: new bodies against the production model
    dp_ = App.openDocument(PROD); PR = {}
    for o in dp_.Objects:
        if o.isDerivedFrom('Part::Feature') and not o.Shape.isNull(): PR[o.Label] = o.Shape.copy()
    App.closeDocument(dp_.Name)
    log('TASK3 production model: %d bodies' % len(PR))
    TL = {}
    for b in TB: TL.setdefault(b['label'], []).append(b)
    n3 = 0
    for n in NEW:
        if n not in PR or n not in TL: log('TASK3 %s MISSING (production %s, Target %s)' % (n, n in PR, n in TL)); continue
        a = TL[n][0]; pm = measure(PR[n]); dv, dc, db = diff(a, pm); s = a['shape']
        ok6 = dv <= VOL_BRIEF and dc <= LEN_TOL and db <= LEN_TOL and a['faces'] == pm['faces']
        ok5 = dv <= VOL_RULING and dc <= LEN_TOL and db <= LEN_TOL and a['faces'] == pm['faces']
        n3 += ok5
        log('TASK3 %s | path %s, copies %d | volume Target %.3f production %.3f relative %.3e | centre of mass (%.4f, %.4f, %.4f) difference %.3e mm | box difference %.3e mm, z %.3f to %.3f | faces %d / %d, edges %d / %d, vertices %d / %d | valid %s, solids %d | at 1e-6 %s, at 5e-5 %s' % (
            n, a['path'], len(TL[n]), a['vol'], pm['vol'], dv, a['com'][0], a['com'][1], a['com'][2], dc, db, a['box'][4], a['box'][5],
            a['faces'], pm['faces'], a['edges'], pm['edges'], a['verts'], pm['verts'], s.isValid(), a['solids'], 'PASS' if ok6 else 'MISS', 'PASS' if ok5 else 'MISS'))
    log('TASK3 new bodies inside the ruling tolerances: %d of 5' % n3)
    old = Q.get(('CUT JIG - QMOD/DRILL/PSRU UNIT', 'te_spider_in'))
    if old: log('TASK3 te_spider_in in the QMOD (removed body): volume %.3f, faces %d' % (old[0]['vol'], old[0]['faces']))

    # ---- task 4 input: gearbox-only model from the Target bodies, labels of the production model
    dg = App.newDocument('G'); made = 0; absent = []; worst = (0.0, 0.0, 0.0, '')
    for n in sorted(PR):
        if n not in TL: absent.append(n); continue
        b = TL[n][0]; o = dg.addObject('Part::Feature', 'g'); o.Shape = b['shape']; o.Label = n; made += 1
        if n == 'INNER BARREL': continue      # the production model has the top band of the barrel only
        dv, dc, db = diff(b, measure(PR[n]))
        if dv > worst[0]: worst = (dv, dc, db, n)
        if dc > LEN_TOL or db > LEN_TOL or dv > VOL_RULING: log('TASK4 extract body %s differs from the production model: volume %.3e, centre of mass %.3e, box %.3e' % (n, dv, dc, db))
    dg.recompute(); dg.saveAs(GEARBOX)
    log('TASK4 gearbox model from the Target: %d of %d production labels found, absent %s; largest relative volume difference to the production model %.3e (%s); file %s' % (
        made, len(PR), absent, worst[0], worst[3], GEARBOX))
except Exception:
    log('ERROR ' + traceback.format_exc())
log('SENTINEL_DONE check_assembly, %.1f s' % (time.time() - t0))
LOG.close()
