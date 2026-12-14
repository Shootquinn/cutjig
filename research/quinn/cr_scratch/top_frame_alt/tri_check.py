"""Top triangle (3 x 980 on the 1540 column tops) as full-height prisms against the moving cage: plan gap valid at any stroke. Sentinel TRI_CHECK_OK / _FAIL."""
import os, traceback
OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_frame_alt/"
L = open(OUT + "tri_check.txt", "w")
def log(s): L.write(s + "\n"); L.flush()
try:
    import FreeCAD as App, Part
    V = App.Vector
    bars = {}
    for k, az in (("a", 150.0), ("b", 30.0), ("c", 270.0)):
        b = Part.makeBox(60, 980, 3000, V(281, -490, 0)); b.rotate(V(0, 0, 0), V(0, 0, 1), az); bars[k] = b
    d = App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/output/topend/jig_with_topend.FCStd")
    P = d.getObject("Poses"); best = {}
    for pi, name in [(2, "capture_end"), (4, "top_stop")]:
        P.set("B1", str(pi)); d.recompute()
        for o in d.Objects:
            if o.TypeId != "App::Link" or not any("Poses" in e[1] for e in o.ExpressionEngine): continue
            sh = o.Shape
            for k, b in bars.items():
                dd = b.distToShape(sh)[0]
                if (k, o.Name) not in best or dd < best[(k, o.Name)]: best[(k, o.Name)] = dd
    for (k, n), dd in sorted(best.items(), key=lambda kv: kv[1])[:8]: log("bar_%s | %s | %.2f" % (k, n, dd))
    log("TRI_CHECK_OK")
except Exception:
    log(traceback.format_exc()); log("TRI_CHECK_FAIL")
L.close(); os._exit(0)
