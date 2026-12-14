"""GUI render of the jig base with Quinn's foot saddles. Run: freecad.exe research/quinn/cr_scratch/foot_saddle/render.py
Opens output/step8/jig_assembly.FCStd read-only (never saves), copies the base links (below z 300) into a scratch document, cuts the columns at z 300.
Sentinel FS_RENDER_OK / FS_RENDER_FAIL in render_log.txt."""
import os, traceback
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
OUT = ROOT + "output/step8/renders/foot_saddle/"
os.makedirs(OUT, exist_ok=True)
LOG = open(ROOT + "research/quinn/cr_scratch/foot_saddle/render_log.txt", "w")
def log(s): LOG.write(s + "\n"); LOG.flush()
try:
    import FreeCAD as App, FreeCADGui as Gui, Part
    d = App.openDocument(ROOT + "output/step8/jig_assembly.FCStd")
    clip = Part.makeBox(2000, 2000, 320, App.Vector(-1000, -1000, -20))
    shapes = []
    for o in d.Objects:
        if o.TypeId != "App::Link" or o.Name.startswith(("collet_", "head_")) or o.Name == "motor_keepout":
            continue
        try:
            sh = o.Shape
        except Exception:
            continue
        if sh.isNull() or sh.BoundBox.ZMin > 300:
            continue
        if sh.BoundBox.ZMax > 300:
            sh = sh.common(clip)
        shapes.append((o.Name, sh.copy()))
    App.closeDocument(d.Name)
    r = App.newDocument("foot_saddle_render")
    gd = Gui.getDocument(r.Name)
    def colfor(n):
        if n.startswith("foot_saddle"): return (0.95, 0.45, 0.05)
        if n.startswith(("t_crossbar", "t_stem", "column")): return (0.62, 0.64, 0.68)
        if n.startswith(("plywood", "floor")): return (0.80, 0.68, 0.48)
        return (0.78, 0.78, 0.80)
    for n, sh in shapes:
        f = r.addObject("Part::Feature", n); f.Shape = sh
        f.ViewObject.ShapeColor = colfor(n)
    r.recompute(); Gui.updateGui()
    log("shown %d base shapes: %s" % (len(shapes), ",".join(n for n, _ in shapes)))
    v = gd.ActiveView
    v.viewIsometric(); Gui.updateGui(); v.fitAll(); Gui.updateGui()
    tmp = OUT + "_full.png"
    v.saveImage(tmp, 3200, 2080, "White")
    from PySide import QtGui
    img = QtGui.QImage(tmp)
    # tight crop: bounding box of non-white pixels plus a 40 px margin
    w, h = img.width(), img.height()
    xs, ys = [], []
    for y in range(0, h, 4):
        for x in range(0, w, 4):
            c = img.pixel(x, y) & 0xFFFFFF
            if c != 0xFFFFFF:
                xs.append(x); ys.append(y)
    x0, x1, y0, y1 = max(min(xs) - 40, 0), min(max(xs) + 40, w), max(min(ys) - 40, 0), min(max(ys) + 40, h)
    img.copy(x0, y0, x1 - x0, y1 - y0).save(OUT + "base_foot_saddles_iso.png")
    os.remove(tmp)
    log("saved iso crop %d x %d" % (x1 - x0, y1 - y0))
    App.closeDocument(r.Name)
    log("FS_RENDER_OK")
except Exception:
    log(traceback.format_exc()); log("FS_RENDER_FAIL")
LOG.close()
os._exit(0)
