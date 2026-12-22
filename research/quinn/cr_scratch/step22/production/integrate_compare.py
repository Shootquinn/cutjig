# Step 22.6a Engineer: done tests D1 to D4 and D6 from integrate_qmod_bodies.json (QMOD import) and integrate_target_bodies.json
# (fresh Target re-import). D5 is read from integrate_d5.json. Run: python integrate_compare.py > integrate_compare_log.txt
import json, os
H = os.path.dirname(os.path.abspath(__file__))
q = json.load(open(os.path.join(H, 'integrate_qmod_bodies.json'))); t = json.load(open(os.path.join(H, 'integrate_target_bodies.json')))
d5 = json.load(open(os.path.join(H, 'integrate_d5.json')))
REMOVED = ['te_sun_shaft', 'te_spider_in'] + ['te_planet_pin_in_' + c for c in 'abcde'] + ['te_retainer_in_' + c for c in 'abcde']
COL = {'te_sun_in': (0.95, 0.55, 0.10), 'te_sun_out': (0.95, 0.85, 0.15), 'te_carrier_in_low': (0.85, 0.20, 0.55),
       'te_spider_in': (0.55, 0.30, 0.85), 'te_ptfe_sun_mid': (0.45, 0.90, 0.45)}
PS = 'CUT JIG - QMOD/DRILL/PSRU UNIT'
key = lambda b: (b['path'], b['label'])
Q = {}; T = {}
for b in q['bodies']: assert key(b) not in Q, key(b); Q[key(b)] = b
for b in t['bodies']: assert key(b) not in T, key(b); T[key(b)] = b
gone = {(PS, n) for n in REMOVED}; new = {(PS, n) for n in COL}
def cmp(a, b):
    dv = abs(a['vol'] - b['vol']) / max(abs(a['vol']), 1e-12)
    dc = max(abs(x - y) for x, y in zip(a['com'], b['com'])); db = max(abs(x - y) for x, y in zip(a['bbox'], b['bbox']))
    return dv, dc, db
def topo(a, b):   # vertex count, edge count, summed 3D edge length (relative), vertex coordinate sums (mm): measures that do not use face integration
    de = abs(a['elen'] - b['elen']) / max(a['elen'], 1e-12); ds = max(abs(x - y) for x, y in zip(a['vsum'], b['vsum']))
    return a['nv'] == b['nv'] and a['ne'] == b['ne'], de, ds
res = {}
# D1
n_q, n_t = len(q['bodies']), len(t['bodies'])
res['D1'] = n_t == n_q - 12 + 5
print('D1 %s | body count | QMOD %d, Target %d, expected %d' % ('PASS' if res['D1'] else 'FAIL', n_q, n_t, n_q - 12 + 5))
# D2
keep = [k for k in Q if k not in gone]
miss = [k for k in keep if k not in T]; extra = [k for k in T if k not in Q and k not in new]
bad = []; mv = mc = mb = 0.0
for k in keep:
    if k not in T: continue
    dv, dc, db = cmp(Q[k], T[k]); mv = max(mv, dv); mc = max(mc, dc); mb = max(mb, db)
    if dv > 1e-6 or dc > 1e-3 or db > 1e-3 or Q[k]['solids'] != T[k]['solids'] or Q[k]['faces'] != T[k]['faces']:
        bad.append((k, dv, dc, db, Q[k]['faces'], T[k]['faces']))
res['D2'] = not miss and not extra and not bad and len(keep) == n_q - 12
print('D2 %s | unchanged bodies | %d checked, %d absent from the Target, %d extra in the Target, %d out of tolerance; largest: volume %.2e relative, centre of mass %.2e mm, box %.2e mm' % ('PASS' if res['D2'] else 'FAIL', len(keep), len(miss), len(extra), len(bad), mv, mc, mb))
for x in miss: print('  D2 ABSENT %s' % (x,))
for x in extra: print('  D2 EXTRA %s' % (x,))
for x in bad:
    same, de, ds = topo(Q[x[0]], T[x[0]])
    print('  D2 MISS %s | volume %.2e relative (%.3f mm3), centre of mass %.2e mm, box %.2e mm, faces %d/%d | vertex and edge counts equal %s, edge length sum %.2e relative, vertex coordinate sum %.2e mm' % (x[0], x[1], x[1] * Q[x[0]]['vol'], x[2], x[3], x[4], x[5], same, de, ds))
ts = [topo(Q[k], T[k]) for k in keep if k in T]
print('D2 SUPPORT | all %d unchanged bodies: vertex and edge counts equal %d of %d; largest edge length sum difference %.2e relative; largest vertex coordinate sum difference %.2e mm' % (len(ts), sum(1 for x in ts if x[0]), len(ts), max(x[1] for x in ts), max(x[2] for x in ts)))
vol_only = [x for x in bad if x[2] <= 1e-3 and x[3] <= 1e-3 and x[4] == x[5]]
print('D2 NOTE | %d of the %d misses are on the volume number alone (centre of mass, box and face count inside tolerance); largest volume difference %.2e relative' % (len(vol_only), len(bad), mv))
# D3
tl = [b['label'] for b in t['bodies']]
rem_present = [n for n in REMOVED if n != 'te_spider_in' and n in tl]
cnt = {n: tl.count(n) for n in COL}
old_sp = Q[(PS, 'te_spider_in')]; new_sp = T.get((PS, 'te_spider_in'))
sp_new = new_sp is not None and abs(new_sp['vol'] - old_sp['vol']) > 1.0
res['D3'] = not rem_present and all(v == 1 for v in cnt.values()) and sp_new and all(k in T for k in new)
print('D3 %s | names | removed names present %s; new name counts %s; te_spider_in volume %.3f (QMOD PLA body %.3f)' % ('PASS' if res['D3'] else 'FAIL', rem_present, cnt, new_sp['vol'] if new_sp else -1, old_sp['vol']))
# D4
ok4 = True
for p in t['production']:
    b = T.get((PS, p['label']))
    if b is None: ok4 = False; print('  D4 ABSENT ' + p['label']); continue
    dv, dc, db = cmp(p, b); good = dv <= 1e-6 and dc <= 1e-3 and db <= 1e-3 and p['faces'] == b['faces'] and b['solids'] == 1 and b['valid']
    ok4 &= good
    same, de, ds = topo(p, b)
    print('  D4 SUPPORT %s | vertex and edge counts equal %s, edge length sum %.2e relative, vertex coordinate sum %.2e mm' % (p['label'], same, de, ds))
    print('  D4 %s %s | volume %.3f (production %.3f, %.2e relative), centre of mass %.2e mm, box %.2e mm, faces %d/%d, z %.3f to %.3f, valid %s' % ('OK' if good else 'MISS', p['label'], b['vol'], p['vol'], dv, dc, db, b['faces'], p['faces'], b['bbox'][2], b['bbox'][5], b['valid']))
res['D4'] = ok4
print('D4 %s | new bodies equal the production bodies | %d of %d' % ('PASS' if ok4 else 'FAIL', sum(1 for p in t['production'] if (PS, p['label']) in T), len(t['production'])))
# D5
res['D5'] = d5['new'] == 5 and not d5['over']
print('D5 %s | overlap, new bodies against PSRU UNIT bodies and te_backcap | %d new bodies, %d pairs, %d overlaps over 0.001 mm3 %s, 0 thread pairs (no screw bodies in the QMOD or the Target)' % ('PASS' if res['D5'] else 'FAIL', d5['new'], d5['pairs'], len(d5['over']), d5['over']))
# D6
qn = [tuple(n) for n in q['nodes']]; tn = [tuple(n) for n in t['nodes']]
node_diff = [(a, b) for a, b in zip(qn, tn) if a[0] != b[0]] + ([('count', len(qn), len(tn))] if len(qn) != len(tn) else [])
kids = [(a[0], a[2], b[2]) for a, b in zip(qn, tn) if a[0] == b[0] and a[2] != b[2]]
cbad = []
for k in keep:
    if k in T:
        a, b = Q[k]['colour'], T[k]['colour']
        if a.get('unique') != b.get('unique') or a.get('transparency') != b.get('transparency') or a.get('visible') != b.get('visible'): cbad.append((k, a, b))
nbad = []
for n, c in COL.items():
    b = T.get((PS, n)); u = b['colour'].get('unique') if b else None
    if not u or len(u) != 1 or max(abs(x - y) for x, y in zip(u[0], c)) > 0.003: nbad.append((n, u, c))
ncol = sorted({str(T[k]['colour'].get('unique')) for k in T})
res['D6'] = not node_diff and not cbad and not nbad and not miss and not extra
print('D6 %s | colours and names after the round trip | tree nodes %d/%d, node names that differ %s, child counts that differ %s; unchanged bodies with a colour change %d of %d; new bodies off their set colour %d of 5; distinct colours in the Target %d' % ('PASS' if res['D6'] else 'FAIL', len(tn), len(qn), node_diff, kids, len(cbad), len(keep), len(nbad), len(ncol)))
for x in cbad[:20]: print('  D6 COLOUR %s %s -> %s' % x)
for x in nbad: print('  D6 NEW COLOUR %s got %s set %s' % x)
for n in COL: print('  D6 NEW %s colour %s' % (n, T[(PS, n)]['colour'].get('unique') if (PS, n) in T else None))
print('SENTINEL integrate_compare: %d PASS of 6, FAIL %s' % (sum(res.values()), [k for k, v in res.items() if not v]))
