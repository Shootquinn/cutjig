"""GUI render of the 1540 build layout at the new top_stop (Poses.B8 = 414.02, B1 = 4 in memory, never saved).
Run: freecad.exe render.py. Sentinel TOPFRAME_RENDER_OK / _FAIL in render_log.txt."""
import os, sys, traceback
OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/top_frame_alt/"
sys.path.insert(0, OUT)
LOG = open(OUT + "render_log.txt", "w")
def log(s): LOG.write(s + "\n"); LOG.flush()
SKIP = ("tower", "tie_seg", "head_", "top_guide", "top_bracket", "jackscrew", "rail_", "anchor", "liftmotor", "motor_keepout", "loadcell", "cleat", "nut_", "descent")
try:
    import FreeCAD as App, FreeCADGui as Gui, Part
    import concept as C
    ZC = 900.0
    clip = Part.makeBox(4000, 4000, 3000, App.Vector(-2000, -2000, ZC))
    d = App.openDocument("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/output/topend/jig_with_topend.FCStd")
    P = d.getObject("Poses"); P.set("B8", str(C.DZ_TOP)); P.set("B1", "4"); d.recompute()
    log("dz %s" % P.get("B2"))
    shapes = []
    for o in d.Objects:
        if o.TypeId != "App::Link" or o.Name.startswith(SKIP): continue
        try: sh = o.Shape
        except Exception: continue
        if sh.isNull() or sh.BoundBox.ZMax < ZC: continue
        if sh.BoundBox.ZMin < ZC: sh = sh.common(clip)
        shapes.append((o.Name, sh.copy()))
    App.closeDocument(d.Name)
    r = App.newDocument("topframe_render"); gd = Gui.getDocument(r.Name)
    def col(n):
        if n.startswith("te_motor"): return (0.55, 0.20, 0.20)
        if n.startswith("te_"): return (0.60, 0.62, 0.66)
        if n.startswith("column"): return (0.75, 0.75, 0.78)
        return (0.85, 0.85, 0.87)
    for n, sh in shapes:
        f = r.addObject("Part::Feature", n); f.Shape = sh; f.ViewObject.ShapeColor = col(n)
    cols = {"bar": (0.10, 0.45, 0.90), "brk": (0.98, 0.72, 0.05), "gusset": (0.98, 0.72, 0.05), "rail": (0.15, 0.15, 0.15),
            "screw": (0.70, 0.30, 0.10), "guide": (0.20, 0.65, 0.30), "anchor": (0.20, 0.65, 0.30)}
    for k, s in C.build().items():
        if s.BoundBox.ZMax < ZC: continue
        if s.BoundBox.ZMin < ZC: s = s.common(clip)
        o = r.addObject("Part::Feature", k); o.Shape = s
        o.ViewObject.ShapeColor = cols[[c for c in cols if k.startswith(c)][0]]
    r.recompute(); Gui.updateGui()
    v = gd.ActiveView
    v.viewIsometric(); Gui.updateGui(); v.fitAll(); Gui.updateGui()
    v.saveImage(OUT + "top_frame_iso_top_stop.png", 1800, 1400, "White"); log("saved iso")
    App.closeDocument(r.Name)
    log("TOPFRAME_RENDER_OK")
except Exception:
    log(traceback.format_exc()); log("TOPFRAME_RENDER_FAIL")
LOG.close(); os._exit(0)
