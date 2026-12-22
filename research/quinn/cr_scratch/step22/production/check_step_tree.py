"""Step 22.6b Systems Engineer: product tree, body names and colours read from the STEP text of the QMOD and the Target
(task 5: the tree and the colours as Fusion will read them). No geometry kernel. Reads two files, writes
check_step_tree_log.txt. Run: python.exe check_step_tree.py   (FreeCAD's python). Last line: SENTINEL_DONE."""
import re, time, collections
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
P = ROOT + 'research/quinn/cr_scratch/step22/production/'
FILES = (('QMOD', ROOT + 'CUT JIG - QMOD.step'), ('TARGET', P + 'CUT JIG - QMOD - gearbox R.step'))
LOG = open(P + 'check_step_tree_log.txt', 'w', buffering=1)
def log(s): LOG.write(s + '\n')
KEYS = ['PRODUCT', 'PRODUCT_DEFINITION_FORMATION', 'PRODUCT_DEFINITION_FORMATION_WITH_SPECIFIED_SOURCE', 'PRODUCT_DEFINITION',
        'NEXT_ASSEMBLY_USAGE_OCCURRENCE', 'PRODUCT_DEFINITION_SHAPE', 'SHAPE_DEFINITION_REPRESENTATION', 'SHAPE_REPRESENTATION',
        'ADVANCED_BREP_SHAPE_REPRESENTATION', 'SHAPE_REPRESENTATION_RELATIONSHIP', 'MANIFOLD_SOLID_BREP', 'BREP_WITH_VOIDS',
        'STYLED_ITEM', 'OVER_RIDING_STYLED_ITEM', 'PRESENTATION_STYLE_ASSIGNMENT', 'SURFACE_STYLE_USAGE', 'SURFACE_SIDE_STYLE',
        'SURFACE_STYLE_FILL_AREA', 'FILL_AREA_STYLE', 'FILL_AREA_STYLE_COLOUR', 'COLOUR_RGB', 'DRAUGHTING_PRE_DEFINED_COLOUR',
        'MANIFOLD_SURFACE_SHAPE_REPRESENTATION', 'GEOMETRICALLY_BOUNDED_SURFACE_SHAPE_REPRESENTATION', 'SHELL_BASED_SURFACE_MODEL']
PAT = re.compile(r'#(\d+)\s*=\s*(' + '|'.join(sorted(KEYS, key=len, reverse=True)) + r')\s*\(')
REF = re.compile(r'#(\d+)'); STR = re.compile(r"'((?:[^']|'')*)'")
NUM = re.compile(r'[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?')

def read(fn):
    t = time.time(); data = open(fn, 'r', encoding='latin-1').read(); E = {}; byt = collections.defaultdict(list)
    for m in PAT.finditer(data):
        end = data.find(';', m.end()); i = int(m.group(1)); a = data[m.end():end].replace('\n', '').replace('\r', '')
        E[i] = (m.group(2), a); byt[m.group(2)].append(i)
    return E, byt, len(data), time.time() - t

def refs(a): return [int(x) for x in REF.findall(a)]
def strs(a): return [x.replace("''", "'") for x in STR.findall(a)]

def model(tag, fn):
    E, byt, size, dt = read(fn)
    log('%s %s: %d characters, read %.1f s' % (tag, fn, size, dt))
    log('%s entity counts: %s' % (tag, ', '.join('%s %d' % (k, len(byt[k])) for k in KEYS if byt[k])))
    pname = {}
    for i in byt['PRODUCT']:
        s = strs(E[i][1]); pname[i] = s[1] if len(s) > 1 and s[1] else s[0]
    pdf2p = {i: refs(E[i][1])[0] for k in ('PRODUCT_DEFINITION_FORMATION', 'PRODUCT_DEFINITION_FORMATION_WITH_SPECIFIED_SOURCE') for i in byt[k]}
    pd2p = {i: pdf2p[refs(E[i][1])[0]] for i in byt['PRODUCT_DEFINITION']}
    kids = collections.defaultdict(list); has_parent = set()
    for i in sorted(byt['NEXT_ASSEMBLY_USAGE_OCCURRENCE']):
        r = refs(E[i][1]); kids[pd2p[r[0]]].append(pd2p[r[1]]); has_parent.add(pd2p[r[1]])
    pds2p = {}
    for i in byt['PRODUCT_DEFINITION_SHAPE']:
        r = refs(E[i][1])
        if r and r[0] in pd2p: pds2p[i] = pd2p[r[0]]
    preps = collections.defaultdict(set)
    for i in byt['SHAPE_DEFINITION_REPRESENTATION']:
        r = refs(E[i][1])
        if r[0] in pds2p: preps[pds2p[r[0]]].add(r[1])
    link = collections.defaultdict(set)
    for i in byt['SHAPE_REPRESENTATION_RELATIONSHIP']:
        r = refs(E[i][1])
        if len(r) >= 2: link[r[0]].add(r[1]); link[r[1]].add(r[0])
    solid_ids = set(byt['MANIFOLD_SOLID_BREP']) | set(byt['BREP_WITH_VOIDS'])
    # surface colour of each styled item
    def colour(i, seen=None):
        t, a = E.get(i, (None, ''))
        if t == 'COLOUR_RGB':
            n = NUM.findall(STR.sub('', a)); return (strs(a)[0] if strs(a) else '', tuple(float(x) for x in n[:3]))
        if t == 'DRAUGHTING_PRE_DEFINED_COLOUR':
            n = strs(a)[0]; return ('predefined ' + n, {'black': (0.0, 0.0, 0.0), 'white': (1.0, 1.0, 1.0)}.get(n, (-2.0, -2.0, -2.0)))
        if t is None: return None
        for r in refs(a):
            c = colour(r)
            if c: return c
        return None
    scol = {}; styled_other = 0
    for k in ('STYLED_ITEM', 'OVER_RIDING_STYLED_ITEM'):
        for i in byt[k]:
            a = E[i][1]; r = refs(a); item = r[-1]
            if item not in solid_ids: styled_other += 1; continue
            c = None
            for x in r[:-1]:
                c = colour(x)
                if c: break
            scol[item] = c
    psolids = {}
    for p in pname:
        reps = set(preps[p])
        for r in list(reps): reps |= link[r]
        ss = []
        for r in sorted(reps):
            if r in E and E[r][0] in ('ADVANCED_BREP_SHAPE_REPRESENTATION', 'SHAPE_REPRESENTATION', 'MANIFOLD_SURFACE_SHAPE_REPRESENTATION'):
                ss += [x for x in refs(E[r][1]) if x in solid_ids]
        psolids[p] = ss
    roots = [p for p in pname if p not in has_parent]
    assigned = sum(len(v) for v in psolids.values())
    log('%s products %d, roots %s, solids %d, solids with a product %d, styled solids %d, styled items on other entities %d' % (
        tag, len(pname), [pname[r] for r in roots], len(solid_ids), assigned, len(scol), styled_other))
    cols = collections.Counter(scol.values())
    for c, n in sorted(cols.items(), key=lambda x: -x[1]): log('%s colour %s: %d solids' % (tag, c, n))
    bn = collections.Counter(strs(E[i][1])[0] if strs(E[i][1]) else '' for i in solid_ids)
    log('%s solid names: %d distinct; %s' % (tag, len(bn), ', '.join('%r x%d' % (k, v) for k, v in sorted(bn.items(), key=lambda x: -x[1])[:6])))
    nodes = []   # (path, direct solid count, sorted colour tuple list, child names in order)
    def rec(p, path):
        here = path + [pname[p]]
        nodes.append(('/'.join(here), len(psolids[p]), sorted((scol.get(s) or ('', (-1.0, -1.0, -1.0)))[1] for s in psolids[p]), [pname[k] for k in kids[p]]))
        for k in kids[p]: rec(k, here)
    for r in roots: rec(r, [])
    return nodes

def close(a, b): return len(a) == len(b) and all(max(abs(x - y) for x, y in zip(p, q)) <= 2e-3 for p, q in zip(a, b))
t0 = time.time()
QN = model(*FILES[0]); TN = model(*FILES[1])
for tag, N in (('QMOD', QN), ('TARGET', TN)):
    log('%s tree nodes (product occurrences) %d, solids in the tree %d, empty leaf nodes %s' % (
        tag, len(N), sum(n[1] for n in N), [n[0].split('/')[-1] for n in N if n[1] == 0 and not n[3]]))
    log('%s top-level nodes: %s' % (tag, ' | '.join('%s (%d children, %d loose solids)' % (c, len(x[3]), x[1])
        for c in N[0][3] for x in N if x[0] == N[0][0] + '/' + c)))
    log('%s nodes with loose solids and child nodes: %s' % (tag, ', '.join('%s (%d)' % (n[0].split('/', 1)[-1], n[1]) for n in N if n[1] and n[3]) or 'none'))
qc = collections.Counter(n[0] for n in QN); tc = collections.Counter(n[0] for n in TN)
log('PATHS in QMOD, not in Target: %d' % sum((qc - tc).values()))
for k, v in sorted((qc - tc).items()): log('  QMOD only x%d: %s' % (v, k))
log('PATHS in Target, not in QMOD: %d' % sum((tc - qc).values()))
for k, v in sorted((tc - qc).items()): log('  Target only x%d: %s' % (v, k))
qd = collections.defaultdict(list); td = collections.defaultdict(list)
for n in QN: qd[n[0]].append(n)
for n in TN: td[n[0]].append(n)
same = 0; dcount = []; dcol = []; dord = []
for k in sorted(qd):
    if k not in td: continue
    for a, b in zip(qd[k], td[k]):
        if a[1] != b[1]: dcount.append((k, a[1], b[1]))
        elif not close(a[2], b[2]): dcol.append((k, a[2], b[2]))
        else: same += 1
        if a[3] != b[3]: dord.append((k, a[3], b[3]))
log('COMMON paths %d: same solid count and same colours %d; solid count differs %d; colour differs %d; child list differs %d' % (
    sum(min(len(qd[k]), len(td[k])) for k in qd if k in td), same, len(dcount), len(dcol), len(dord)))
for k, a, b in dcount: log('  solid count: %s  QMOD %d, Target %d' % (k, a, b))
for k, a, b in dcol: log('  colour: %s  QMOD %s, Target %s' % (k, sorted(set(a)), sorted(set(b))))
for k, a, b in dord:
    log('  children: %s' % k); log('    QMOD: ' + ', '.join(a)); log('    Target: ' + ', '.join(b))
# colours of the Target-only nodes and of the QMOD loose solids they replace
for n in TN:
    if n[0] not in qd: log('TARGET-ONLY node %s: %d solids, colours %s' % (n[0], n[1], sorted(set(n[2]))))
for n in QN:
    if n[1] and n[3]: log('QMOD loose solids in %s: %d, colours %s' % (n[0], n[1], sorted(set(n[2]))))
log('SENTINEL_DONE check_step_tree, %.1f s' % (time.time() - t0))
LOG.close()
