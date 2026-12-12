"""FreeCAD GUI renders of one 12.6.6a part: iso, under (iso from below), section (half kept at y >= 0, viewed from the front).
Run with the GUI build:  set TE6A_PART=<part>;  freecad.exe tests/probes/render_te_6a.py
Section plane azimuth TE6A_SECTION_DEG (default 22.5), rotated into the front view.
Reads parts_cache/topend/<part>.FCStd (not saved back). Writes output/topend/renders/12.6.6a/<part>_{iso,under,section}.png (1600 x 1000, white).
Sentinel in output/topend/renders/12.6.6a/<part>_render_log.txt: TE6A_RENDER_OK <part>."""
import os
import traceback

import FreeCAD as App
import FreeCADGui as Gui
import Part

ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
PART = os.environ.get("TE6A_PART", "te_backcap")
RD = ROOT + "output/topend/renders/12.6.6a/"
os.makedirs(RD, exist_ok=True)
LOG = open(RD + f"{PART}_render_log.txt", "w")
COL = {"PLA": (0.93, 0.62, 0.20), "CF-PC": (0.25, 0.25, 0.28)}
MAT = {"te_backcap": "PLA", "te_spider_out": "PLA", "te_psru_housing": "CF-PC", "te_drill_flange": "CF-PC"}


def snap(view, fn, orient=None, preset=None):
    if preset:
        getattr(view, preset)()
    if orient is not None:
        view.setCameraOrientation(orient)
    Gui.updateGui()
    view.fitAll()
    Gui.updateGui()
    view.saveImage(RD + fn, 1600, 1000, "White")
    LOG.write(f"saved {fn}\n")


try:
    doc = App.openDocument(ROOT + f"parts_cache/topend/{PART}.FCStd")
    App.setActiveDocument(doc.Name)
    gdoc = Gui.getDocument(doc.Name)
    Gui.ActiveDocument = gdoc
    view = gdoc.ActiveView
    body = [o for o in doc.Objects if o.TypeId == "PartDesign::Body" and o.Label == PART][0]
    for o in doc.Objects:
        if o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup():
            o.ViewObject.Visibility = False      # Boolean tool shapes
    body.ViewObject.Visibility = True
    body.Tip.ViewObject.Visibility = True
    body.ViewObject.ShapeColor = COL[MAT.get(PART, "PLA")]
    snap(view, f"{PART}_iso.png", preset="viewIsometric")
    iso = view.getCameraOrientation()
    under = App.Rotation(App.Vector(1, 0, 0), 180).multiply(iso)
    snap(view, f"{PART}_under.png", orient=under)
    body.ViewObject.Visibility = False
    sh = body.Shape.copy()
    ang = float(os.environ.get("TE6A_SECTION_DEG", "22.5"))   # section plane azimuth, kept off the hole rows (a plane through a helical thread fails)
    sh.rotate(App.Vector(), App.Vector(0, 0, 1), -ang)
    LOG.write(f"section plane at azimuth {ang} deg, shown in the front view\n")
    bb = sh.BoundBox
    box = Part.makeBox(bb.XLength + 20, bb.YMax + 10, bb.ZLength + 20, App.Vector(bb.XMin - 10, 0, bb.ZMin - 10))
    sec = doc.addObject("Part::Feature", "section_view")
    cs = sh.common(box)
    LOG.write(f"section volume {cs.Volume:.1f}\n")
    sec.Shape = cs
    doc.recompute()
    sec.ViewObject.Visibility = True
    sec.ViewObject.ShapeColor = COL[MAT.get(PART, "PLA")]
    sec.ViewObject.DisplayMode = "Flat Lines"
    snap(view, f"{PART}_section.png", preset="viewFront")
    snap(view, f"{PART}_section_iso.png", preset="viewIsometric")
    LOG.write(f"TE6A_RENDER_OK {PART}\n")
except Exception:
    LOG.write(traceback.format_exc() + f"TE6A_RENDER_FAIL {PART}\n")
LOG.close()
os._exit(0)
