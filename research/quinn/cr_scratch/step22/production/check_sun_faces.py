"""Step 22.6b Systems Engineer: te_sun_in and te_sun_out, Target extract against the production model.
Face-group areas (the T9 signature), summed edge length, vertex positions. Log check_sun_faces_log.txt."""
import FreeCAD as App, Part, time
P = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step22/production/'
LOG = open(P + 'check_sun_faces_log.txt', 'w', buffering=1)
def load(fn):
    d = App.openDocument(fn); S = {o.Label: o.Shape.copy() for o in d.Objects if o.isDerivedFrom('Part::Feature')}
    App.closeDocument(d.Name); return S
def sig(s):
    d = {}
    for fc in s.Faces:
        zs = [v.Z for v in fc.Vertexes]
        a, b = (min(zs), max(zs)) if zs else (fc.BoundBox.ZMin, fc.BoundBox.ZMax)
        k = (type(fc.Surface).__name__, round(a, 2), round(b, 2)); e = d.setdefault(k, [0.0, 0])
        e[0] += fc.Area; e[1] += 1
    return d
t0 = time.time()
T = load('C:/Users/Quinn Morley/AppData/Local/Temp/qmod22/check_gearbox_from_target.FCStd'); R = load(P + 'gearbox_R_production.FCStd')
for n in ('te_sun_in', 'te_sun_out'):
    a, b = T[n], R[n]; sa, sb = sig(a), sig(b)
    LOG.write('%s face groups Target %d production %d, keys equal %s\n' % (n, len(sa), len(sb), set(sa) == set(sb)))
    for k in sorted(set(sa) | set(sb), key=str):
        x = sa.get(k, [0, 0]); y = sb.get(k, [0, 0]); dd = x[0] - y[0]
        if abs(dd) > 0.01 + 1e-6 * y[0] or x[1] != y[1]:
            LOG.write('  %s group %s: faces %d / %d, area Target %.4f production %.4f, difference %.4f mm2 (%.2e relative)\n' % (n, k, x[1], y[1], x[0], y[0], dd, abs(dd) / y[0] if y[0] else 0))
    la = sum(e.Length for e in a.Edges); lb = sum(e.Length for e in b.Edges)
    va = sorted((round(v.X, 4), round(v.Y, 4), round(v.Z, 4)) for v in a.Vertexes); vb = sorted((round(v.X, 4), round(v.Y, 4), round(v.Z, 4)) for v in b.Vertexes)
    dmax = max(max(abs(p - q) for p, q in zip(u, w)) for u, w in zip(va, vb)) if len(va) == len(vb) else -1
    LOG.write('%s area Target %.4f production %.4f (%.2e relative); edge length sum %.6f / %.6f (%.2e relative); vertices %d / %d, largest sorted-coordinate difference %.1e mm\n' % (
        n, a.Area, b.Area, abs(a.Area - b.Area) / b.Area, la, lb, abs(la - lb) / lb, len(va), len(vb), dmax))
LOG.write('SENTINEL_DONE check_sun_faces, %.1f s\n' % (time.time() - t0)); LOG.close()
