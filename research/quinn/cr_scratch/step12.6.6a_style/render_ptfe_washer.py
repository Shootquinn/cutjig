"""12.6.6a style: GUI renders of te_ptfe_washer (render_te_6a.py reads one Body labelled as the part; the washer file has three).
Writes output/topend/renders/12.6.6a/te_ptfe_washer_iso.png (the three washers) and te_ptfe_washer_on_backcap.png (bottom washer on a half section of
te_backcap with te_spider_out, start pose z_F). Sentinel line TE6A_RENDER_OK te_ptfe_washer in te_ptfe_washer_render_log.txt.
Run: freecad.exe research/quinn/cr_scratch/step12.6.6a_style/render_ptfe_washer.py"""
import os
import traceback

import FreeCAD as App
import FreeCADGui as Gui
import Part

ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
RD = ROOT + "output/topend/renders/12.6.6a/"
LOG = open(RD + "te_ptfe_washer_render_log.txt", "w")


def bodies(part):
    d = App.openDocument(ROOT + f"parts_cache/topend/{part}.FCStd")
    try:
        return {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == "PartDesign::Body"}
    finally:
        App.closeDocument(d.Name)


def snap(view, fn, preset="viewIsometric"):
    getattr(view, preset)()
    Gui.updateGui()
    view.fitAll()
    Gui.updateGui()
    view.saveImage(RD + fn, 1600, 1000, "White")
    LOG.write(f"saved {fn}\n")


try:
    w = bodies("te_ptfe_washer")
    bc = bodies("te_backcap")["te_backcap"]
    so = bodies("te_spider_out")["te_spider_out"]
    doc = App.newDocument("ptfe_render")
    gdoc = Gui.getDocument(doc.Name)
    view = gdoc.ActiveView
    objs = []
    for k, s in w.items():
        o = doc.addObject("Part::Feature", k)
        o.Shape = s
        o.ViewObject.ShapeColor = (0.95, 0.95, 0.92)
        objs.append(o)
    doc.recompute()
    snap(view, "te_ptfe_washer_iso.png")
    for o in objs:
        o.ViewObject.Visibility = o.Label == "te_ptfe_washer_bottom"
    half = Part.makeBox(400, 200, 400, App.Vector(-200, 0, -300))
    for nm, s, c in (("backcap_half", bc, (0.93, 0.62, 0.20)), ("spider_out_half", so, (0.55, 0.70, 0.85))):
        o = doc.addObject("Part::Feature", nm)
        o.Shape = s.common(half)
        o.ViewObject.ShapeColor = c
    doc.recompute()
    snap(view, "te_ptfe_washer_on_backcap.png", preset="viewFront")
    LOG.write("TE6A_RENDER_OK te_ptfe_washer\n")
except Exception:
    LOG.write(traceback.format_exc())
    LOG.write("TE6A_RENDER_FAIL te_ptfe_washer\n")
LOG.close()
os._exit(0)
