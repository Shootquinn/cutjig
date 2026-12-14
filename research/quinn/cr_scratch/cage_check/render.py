"""GUI render of the 12.7 cage at the start pose (stabilizer ring, brackets, HGH15CA blocks, EBFM nuts, drill ring) with the columns, rail line and
screws as plain boxes and the link pipes from output/step8/jig_assembly.FCStd. Run: freecad.exe render.py. Sentinel CAGE_RENDER_OK in render_log.txt."""
import os, sys, traceback
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
OUT = ROOT + "/research/quinn/cr_scratch/cage_check/"
PNG = ROOT + "/output/step8/renders/cage/cage_iso_start.png"
sys.path.insert(0, ROOT + "/build_parts")
LOG = open(OUT + "render_log.txt", "w")
def log(s): LOG.write(s + "\n"); LOG.flush()
try:
    import FreeCAD as App, FreeCADGui as Gui, Part
    import step8col as C
    V = App.Vector
    Z0, Z1 = 640.0, 1800.0
    shapes = []
    for p in ("stabilizer_ring", "cage_bracket", "cage_block", "lift_nut", "drill_ring"):
        d = App.openDocument(f"{ROOT}/parts_cache/step8/{p}.FCStd")
        for o in d.Objects:
            if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and o.getParentGeoFeatureGroup() is None):
                shapes.append((p, o.Label, o.Shape.copy()))
        App.closeDocument(d.Name)
    d = App.openDocument(f"{ROOT}/output/step8/jig_assembly.FCStd")
    for o in d.Objects:
        if o.TypeId == "App::Link" and o.Label.startswith(("link_pipe", "link_socket")):
            shapes.append(("link", o.Label, o.Shape.copy()))
    App.closeDocument(d.Name)
    def colbox(x, s0, s1, t0, t1):
        b = Part.makeBox(s1 - s0, t1 - t0, Z1 - Z0, V(s0, t0, Z0)); b.rotate(V(), V(0, 0, 1), C.COL[x]); return b
    for x in "abc":
        shapes.append(("column", f"column_{x}", colbox(x, 281, 341, -30, 30)))
        shapes.append(("rail", f"rail_{x}", colbox(x, 266, 281, -22.5, -7.5)))
        shapes.append(("screw", f"screw_{x}", Part.makeCylinder(7.0, Z1 - Z0, V(*C.to_world(x, 311, 70), Z0))))
    cols = {"stabilizer_ring": (0.55, 0.62, 0.72), "cage_bracket": (0.98, 0.72, 0.05), "cage_block": (0.20, 0.20, 0.22), "lift_nut": (0.80, 0.55, 0.20),
            "drill_ring": (0.55, 0.62, 0.72), "link": (0.85, 0.85, 0.87), "column": (0.78, 0.78, 0.80), "rail": (0.10, 0.10, 0.10), "screw": (0.70, 0.30, 0.10)}
    r = App.newDocument("cage_render"); gd = Gui.getDocument(r.Name)
    for g, n, sh in shapes:
        f = r.addObject("Part::Feature", n); f.Shape = sh; f.ViewObject.ShapeColor = cols[g]
        if g in ("column", "link"): f.ViewObject.Transparency = 60
    r.recompute(); Gui.updateGui()
    v = gd.ActiveView
    v.viewIsometric(); Gui.updateGui(); v.fitAll(); Gui.updateGui()
    v.saveImage(PNG, 1800, 1400, "White"); log("saved " + PNG)
    App.closeDocument(r.Name)
    log("CAGE_RENDER_OK")
except Exception:
    log(traceback.format_exc()); log("CAGE_RENDER_FAIL")
LOG.close(); os._exit(0)
