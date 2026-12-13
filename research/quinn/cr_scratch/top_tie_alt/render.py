"""GUI render of the top tie alt concept in the joined model at top_stop. Run: freecad.exe research/quinn/cr_scratch/top_tie_alt/render.py
Opens output/topend/jig_with_topend.FCStd, sets Poses.B1 = 4 in memory, never saves. Sentinel TOPTIE_RENDER_OK / TOPTIE_RENDER_FAIL in render_log.txt."""
import os, sys, time, traceback
OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_tie_alt/"
sys.path.insert(0, OUT)
LOG = open(OUT + "render_log.txt", "w")
def log(s): LOG.write(s + "\n"); LOG.flush()
try:
    import FreeCAD as App, FreeCADGui as Gui, Part
    import concept as C
    d = App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/output/topend/jig_with_topend.FCStd")
    P = d.getObject("Poses"); P.set("B1", "4"); d.recompute()
    log("dz %s drill_ring z %.2f" % (P.get("B2"), d.getObject("drill_ring").Shape.BoundBox.ZMax))
    shapes = []
    for o in d.Objects:
        if o.TypeId != "App::Link" or o.Name.startswith(("head_topguide", "tie_seg")):
            continue
        try:
            sh = o.Shape
        except Exception:
            continue
        if sh.isNull() or sh.BoundBox.ZMax < 1560:
            continue
        shapes.append((o.Name, sh.copy()))
    App.closeDocument(d.Name)
    r = App.newDocument("toptie_render")
    gd = Gui.getDocument(r.Name)
    def colfor(n):
        if n.startswith("te_motor"): return (0.55, 0.20, 0.20)
        if n.startswith("te_"): return (0.60, 0.62, 0.66)
        if n.startswith(("tower", "top_guide")): return (0.30, 0.65, 0.35)
        if n.startswith(("rail", "jackscrew")): return (0.35, 0.35, 0.38)
        return (0.80, 0.80, 0.82)
    for n, sh in shapes:
        f = r.addObject("Part::Feature", n); f.Shape = sh
        f.ViewObject.ShapeColor = colfor(n)
    ring, segs, pl = C.build()
    cols = {"cap": (0.10, 0.45, 0.90), "bridge": (0.98, 0.72, 0.05)}
    for k, s in segs.items():
        o = r.addObject("Part::Feature", k); o.Shape = s
        o.ViewObject.ShapeColor = cols["cap" if "cap" in k else "bridge"]
    r.recompute(); Gui.updateGui()
    log("shown %d jig shapes + %d ring pieces" % (len(shapes), len(segs)))
    v = gd.ActiveView
    v.viewIsometric(); Gui.updateGui(); v.fitAll(); Gui.updateGui()
    v.saveImage(OUT + "top_tie_alt_iso_top_stop.png", 1800, 1200, "White"); log("saved iso")
    v.viewTop(); Gui.updateGui(); v.fitAll(); Gui.updateGui()
    v.saveImage(OUT + "top_tie_alt_top_top_stop.png", 1800, 1200, "White"); log("saved top")
    App.closeDocument(r.Name)
    log("TOPTIE_RENDER_OK")
except Exception:
    log(traceback.format_exc()); log("TOPTIE_RENDER_FAIL")
LOG.close()
os._exit(0)
