"""Top tee at the 1540 column tops against the moving cage, 3 poses; bracket STEP bbox. Sentinel TEE_CHECK_OK / _FAIL in tee_check.txt."""
import os, traceback
OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_frame_alt/"
L = open(OUT + "tee_check.txt", "w")
def log(s): L.write(s + "\n"); L.flush()
try:
    import FreeCAD as App, Part
    V = App.Vector
    for f in ["8020_bracket_v2_good.step", "8020-14089 qmod.step"]:
        s = Part.read("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/" + f); b = s.BoundBox
        log("BRACKET %s solids %d bbox %.2f x %.2f x %.2f vol %.0f" % (f, len(s.Solids), b.XLength, b.YLength, b.ZLength, s.Volume))
    Z0 = 1621.05
    cross = Part.makeBox(980, 60, 60, V(-490, 125.5, Z0)); stem = Part.makeBox(60, 644, 60, V(-30, 125.5 - 644, Z0))
    d = App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/output/topend/jig_with_topend.FCStd")
    P = d.getObject("Poses")
    for pi, name in [(2, "capture_end"), (1, "start"), (4, "top_stop")]:
        P.set("B1", str(pi)); d.recompute()
        hits = []
        for o in d.Objects:
            if o.TypeId != "App::Link" or not any("Poses" in e[1] for e in o.ExpressionEngine): continue
            sh = o.Shape; b = sh.BoundBox
            if b.ZMax < Z0 - 5 or b.ZMin > Z0 + 65: continue
            for tag, m in (("crossbar", cross), ("stem", stem)):
                if not m.BoundBox.intersect(b): continue
                dd = m.distToShape(sh)[0]
                if dd < 10: hits.append("%s/%s %.2f" % (tag, o.Name, dd))
        log("POSE %s: %d hits: %s" % (name, len(hits), "; ".join(hits[:12])))
    log("TEE_CHECK_OK")
except Exception:
    log(traceback.format_exc()); log("TEE_CHECK_FAIL")
L.close(); os._exit(0)
