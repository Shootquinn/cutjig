"""12.6.6a integration step 9: FreeCAD GUI renders of the joined model (root jig_with_topend.FCStd, saved start pose).
Run:  freecad.exe research/quinn/cr_scratch/step12.6.6a_integration/render_joined.py
Writes output/topend/renders/12.6.6a/joined_iso.png, joined_front.png, joined_topend_iso.png, joined_section.png, joined_section_iso.png.
Section: every top-end link shape plus Sean's links whose box reaches the top-end box, kept at y' >= 0 (plane through the jig axis at
azimuth JOINED_SECTION_DEG, default 22.5), front view. Sentinel in joined_render_log.txt: JOINED_RENDER_OK. Source files are not saved."""
import os
import traceback

import FreeCAD as App
import FreeCADGui as Gui
import Part

ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
RD = ROOT + "output/topend/renders/12.6.6a/"
os.makedirs(RD, exist_ok=True)
LOG = open(RD + "joined_render_log.txt", "w")
TOP = (0.93, 0.62, 0.20)
SEAN = (0.62, 0.66, 0.72)


def snap(view, fn, orient=None, preset=None, w=1600, h=1200):
    if preset:
        getattr(view, preset)()
    if orient is not None:
        view.setCameraOrientation(orient)
    Gui.updateGui()
    view.fitAll()
    Gui.updateGui()
    view.saveImage(RD + fn, w, h, "White")
    LOG.write(f"saved {fn}\n")
    LOG.flush()


try:
    doc = App.openDocument(ROOT + "jig_with_topend.FCStd")
    App.setActiveDocument(doc.Name)
    gdoc = Gui.getDocument(doc.Name)
    Gui.ActiveDocument = gdoc
    view = gdoc.ActiveView
    links = [o for o in doc.Objects if o.TypeId == "App::Link"]
    top, sean, bad = [], [], []
    for o in links:
        lo = o.getLinkedObject(True)
        if lo is None or lo is o:
            bad.append(o.Name)
            continue
        (top if o.LinkedObject.Document.FileName.replace("\\", "/").endswith("topend_assembly.FCStd") else sean).append(o)
    LOG.write(f"links {len(links)} top {len(top)} sean {len(sean)} unresolved {len(bad)}\n")
    # App::Link view providers of the externally linked documents do not draw in this session (blank first render, 01:05);
    # every view below shows Part::Feature copies of the placed link shapes (o.Shape at the saved start pose).
    for o in links:
        o.ViewObject.Visibility = False

    def show(name, sh, col, flat=False):
        f = doc.addObject("Part::Feature", name)
        f.Shape = sh
        f.ViewObject.ShapeColor = col
        if flat:
            f.ViewObject.DisplayMode = "Flat Lines"
        return f

    full = []
    for grp, col in ((top, TOP), (sean, SEAN)):
        for o in grp:
            sh = o.Shape
            if not sh.isNull():
                full.append(show("v_" + o.Name, sh, col))
    doc.recompute()
    snap(view, "joined_iso.png", preset="viewIsometric")
    snap(view, "joined_front.png", preset="viewFront")
    for f in full:
        f.ViewObject.Visibility = False
    tb = App.BoundBox()
    for o in top:
        tb.add(o.Shape.BoundBox)
    LOG.write(f"top-end box z {tb.ZMin:.1f} .. {tb.ZMax:.1f}, r {max(abs(tb.XMin), abs(tb.XMax), abs(tb.YMin), abs(tb.YMax)):.1f}\n")
    m = 60.0
    nb = Part.makeBox(tb.XLength + 2 * m, tb.YLength + 2 * m, tb.ZLength + 2 * m, App.Vector(tb.XMin - m, tb.YMin - m, tb.ZMin - m))
    near = nb.BoundBox
    keep = [o for o in sean if o.Shape.BoundBox.intersect(near)]
    LOG.write(f"Sean links near the top end {len(keep)}\n")
    zoom = []
    for o in top:
        zoom.append(show("z_" + o.Name, o.Shape, TOP))
    for o in keep:
        try:
            cs = o.Shape.common(nb)
            if not cs.isNull() and cs.Volume > 1e-6:
                zoom.append(show("z_" + o.Name, cs, SEAN))
        except Exception as e:
            LOG.write(f"clip skip {o.Name}: {e}\n")
    doc.recompute()
    snap(view, "joined_topend_iso.png", preset="viewIsometric")
    for f in zoom:
        f.ViewObject.Visibility = False
    # section: half kept at y' >= 0 (plane through the jig axis at azimuth ang), inside the near box, front view
    ang = float(os.environ.get("JOINED_SECTION_DEG", "22.5"))
    big = 2 * max(abs(near.XMin), abs(near.XMax), abs(near.YMin), abs(near.YMax)) + 20
    half = Part.makeBox(big, big / 2, near.ZLength, App.Vector(-big / 2, 0, near.ZMin))
    half.rotate(App.Vector(), App.Vector(0, 0, 1), ang)
    nsec = 0
    for grp, col in ((top, TOP), (keep, SEAN)):
        for o in grp:
            try:
                sh = o.Shape
                if sh.isNull() or not sh.BoundBox.intersect(half.BoundBox):
                    continue
                cs = sh.common(half)
                if col is SEAN and not cs.isNull():
                    cs = cs.common(nb)
                if cs.isNull() or cs.Volume < 1e-6:
                    continue
                cs.rotate(App.Vector(), App.Vector(0, 0, 1), -ang)
                show("sec_" + o.Name, cs, col, flat=True)
                nsec += 1
            except Exception as e:
                LOG.write(f"section skip {o.Name} {o.Label}: {e}\n")
    LOG.write(f"section pieces {nsec}, plane azimuth {ang} deg\n")
    doc.recompute()
    snap(view, "joined_section.png", preset="viewFront", w=2000, h=1500)
    snap(view, "joined_section_iso.png", preset="viewIsometric", w=2000, h=1500)
    LOG.write("JOINED_RENDER_OK\n")
except Exception:
    LOG.write(traceback.format_exc() + "JOINED_RENDER_FAIL\n")
LOG.close()
os._exit(0)
