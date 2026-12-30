# Step 25.10 Engineer: M6 thread measured on the built bodies against the reference CD Bearing Outer Race.step (root). Log: thread_check_wolfrom_16.log.
# Run: "C:/Users/Quinn Morley/AppData/Local/Programs/FreeCAD 1.1/bin/freecadcmd.exe" thread_check_wolfrom_16.py
import os, math, time, traceback
import FreeCAD as App, Part
V = App.Vector
ROOT = 'C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/'
HERE = ROOT + 'research/quinn/cr_scratch/step25/'
LOG = open(HERE + 'thread_check_wolfrom_16.log', 'w')
def log(s): LOG.write(s + '\n'); LOG.flush()

def profile(shape, c, ax, e, t0, t1):
    """Section in the plane of the axis (c, ax) and direction e; points on the +e side as (t along ax, r from the axis), t0 < t < t1."""
    n = ax.cross(e); n.normalize()
    pts = []
    for w in shape.slice(n, n.dot(c)):
        for ed in w.Edges:
            for p in ed.discretize(Distance=0.005):
                d = p - c; t = d.dot(ax); r = d.dot(e)
                if r > 0 and t0 < t < t1 and r < 4.5: pts.append((t, r))
    return pts
def flats(pts, r, tol=2e-3):
    ts = sorted(t for t, rr in pts if abs(rr - r) < tol)
    if not ts: return []
    g = [[ts[0]]]
    for t in ts[1:]: (g[-1].append(t) if t - g[-1][-1] < 0.03 else g.append([t]))
    return [(x[0], x[-1]) for x in g if x[-1] - x[0] > 0.05]
def measure(name, shape, c, ax, e, t0, t1):
    pts = profile(shape, c, ax, e, t0, t1)
    rmin, rmax = min(r for t, r in pts), max(r for t, r in pts)
    lo = sorted(r for t, r in pts if r < rmin + 0.01); hi = sorted(r for t, r in pts if r > rmax - 0.01)
    rmin, rmax = lo[len(lo) // 2], hi[len(hi) // 2]          # flat radii (median of the points near each extreme)
    cr, ro = flats(pts, rmin), flats(pts, rmax)
    if len(cr) < 3: log('  %s: %d points, r %.4f..%.4f, crest flats %d, root flats %d' % (name, len(pts), rmin, rmax, len(cr), len(ro)))
    cc = [(a + b) / 2 for a, b in cr]
    pitch = [cc[i + 1] - cc[i] for i in range(len(cc) - 1)]
    # hand: crest centre on the +90 deg (about ax) side, against the 0 deg side
    sh = float('nan')
    for ang in (90, -90):                                           # -90 when the +90 section misses (seam on the plane)
        cq = [(a + b) / 2 for a, b in flats(profile(shape, c, ax, App.Rotation(ax, ang).multVec(e), t0, t1), rmin)]
        if len(cq) > 2: sh = ((cq[1] - cc[1]) * (1 if ang > 0 else -1)) % 1.0; break
    pitch = pitch[1:-1]                                             # end flats cut by the measuring window
    log('%s: minor r %.4f, major r %.4f, pitch %.4f..%.4f over %d turns, crest flat %.3f, root flat %.3f, +90 deg crest shift %.3f (%s)' % (
        name, rmin, rmax, min(pitch), max(pitch), len(pitch), sum(b - a for a, b in cr[1:-1]) / max(1, len(cr) - 2),
        sum(b - a for a, b in ro[1:-1]) / max(1, len(ro) - 2), sh, 'right hand' if abs(sh - 0.25) < 0.02 else 'left hand' if abs(sh - 0.75) < 0.02 else '?'))
    return rmin, rmax, pitch

t0 = time.time()
try:
    ref = Part.read(ROOT + 'CD Bearing Outer Race.step')
    measure('REFERENCE CD Bearing Outer Race radial hole', ref, V(-31.9981472947346, -55.4224168625529, 918.569879690093),
            V(-0.5, -0.8660254037844385, 0), V(0, 0, 1), 4.5, 12.9)
    d = App.openDocument(ROOT + 'wolfrom_gearbox_16to1.FCStd')
    S = {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == 'Part::Feature'}
    App.closeDocument(d.Name)
    for k in ('wg_ring_housing', 'wg_output_ring', 'wg_output_flange', 'wg_cage_output_plate'):
        s = S[k]; log('BODY %s valid %s solids %d shells %d closed %s faces %d vol %.1f' % (k, s.isValid(), len(s.Solids), len(s.Shells), all(x.isClosed() for x in s.Shells), len(s.Faces), s.Volume))
    Z_PLATE1 = 1730.09; zpt = 1802.99 + 2.0
    measure('wg_output_ring hole at 0 deg (axis z, r 91.5)', S['wg_output_ring'], V(91.5, 0, Z_PLATE1), V(0, 0, 1), V(1, 0, 0), 1.0, 20.0)
    measure('wg_cage_output_plate post at 0 deg (axis z, r 60.0)', S['wg_cage_output_plate'], V(60.0, 0, zpt), V(0, 0, -1), V(1, 0, 0), 1.0, 33.0)
    measure('wg_ring_housing hole at 0 deg (axis x, z 1767.49)', S['wg_ring_housing'], V(0, 0, 1767.49), V(1, 0, 0), V(0, 0, -1), 103.6, 109.4)
    a = math.radians(30)
    measure('wg_output_flange hole at 30 deg (radial, z 1708.39)', S['wg_output_flange'], V(0, 0, 1708.39), V(math.cos(a), math.sin(a), 0), V(0, 0, -1), 56.6, 66.0)
    log('SENTINEL_DONE %.1f s' % (time.time() - t0))
except Exception:
    log('ERROR\n' + traceback.format_exc())
finally:
    LOG.close()
    for dd in list(App.listDocuments()): App.closeDocument(dd)
    os._exit(0)
