"""12.6.7 render fixes (Designer note to sub-step 4). GUI only, no geometry edits.
(a) te_drill_flange, te_spider_out, te_psru_housing: same four views as tests/probes/render_te_6a.py (iso, under, section, section_iso), drawn from a
    Part::Feature copy of the Body shape with the revolve seam edges (edges owned by one face) painted in the face colour, so no seam line shows.
(b) te_ptfe_washer_on_backcap.png: bottom washer, te_spider_out and te_backcap, each cut to the half y >= 0 after a 22.5 deg turn (the y = 0 plane runs
    through the theta 0 screw rows and the back cap common came back empty in 12.6.6a), front view.
Run: freecad.exe research/quinn/cr_scratch/step12.6.7_release/render_seamless.py
Sentinels in research/quinn/cr_scratch/step12.6.7_release/logs/render_seamless_log.txt: SEAMLESS_RENDER_OK <part> per part, SEAMLESS_RENDER_DONE at the end."""
import os
import time
import traceback

import FreeCAD as App
import FreeCADGui as Gui
import Part

ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
RD = ROOT + "output/topend/renders/12.6.6a/"
LD = ROOT + "research/quinn/cr_scratch/step12.6.7_release/logs/"
os.makedirs(LD, exist_ok=True)
LOG = open(LD + "render_seamless_log.txt", "w")
COL = {"PLA": (0.93, 0.62, 0.20), "CF-PC": (0.25, 0.25, 0.28)}
MAT = {"te_backcap": "PLA", "te_spider_out": "PLA", "te_psru_housing": "CF-PC", "te_drill_flange": "CF-PC"}
SEC_DEG = 22.5
T0 = time.time()


def log(s):
    LOG.write(f"{time.time() - T0:8.1f} s  {s}\n")
    LOG.flush()


def body_shapes(part):
    d = App.openDocument(ROOT + f"parts_cache/topend/{part}.FCStd")
    try:
        return {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == "PartDesign::Body"}
    finally:
        App.closeDocument(d.Name)


def seam_mask(sh):
    """True per sh.Edges index for an edge that belongs to one face only (a seam of a closed surface)."""
    def key(e):
        try:
            return e.hashCode()
        except Exception:
            return hash(e)
    owners = {}
    for fi, f in enumerate(sh.Faces):
        for e in f.Edges:
            owners.setdefault(key(e), set()).add(fi)
    return [len(owners.get(key(e), ())) == 1 for e in sh.Edges]


def show(doc, name, sh, col, mode="Flat Lines"):
    o = doc.addObject("Part::Feature", name)
    o.Shape = sh
    doc.recompute()
    v = o.ViewObject
    v.ShapeColor = col
    v.DisplayMode = mode
    v.Deviation = 0.1
    mask = seam_mask(sh)
    v.LineColorArray = [col if s else (0.0, 0.0, 0.0) for s in mask]
    log(f"{name}: {len(mask)} edges, {sum(mask)} seam edges painted")
    return o


def snap(view, fn, orient=None, preset=None):
    if preset:
        getattr(view, preset)()
    if orient is not None:
        view.setCameraOrientation(orient)
    Gui.updateGui()
    view.fitAll()
    Gui.updateGui()
    view.saveImage(RD + fn, 1600, 1000, "White")
    log(f"saved {fn}")


def half(sh, deg=SEC_DEG):
    s = sh.copy()
    s.rotate(App.Vector(), App.Vector(0, 0, 1), -deg)
    bb = s.BoundBox
    box = Part.makeBox(bb.XLength + 20, max(bb.YMax, 1.0) + 10, bb.ZLength + 20, App.Vector(bb.XMin - 10, 0, bb.ZMin - 10))
    return s.common(box)


def part_views(part):
    sh = body_shapes(part)[part]
    col = COL[MAT[part]]
    doc = App.newDocument(f"r_{part}")
    view = Gui.getDocument(doc.Name).ActiveView
    o = show(doc, part, sh, col)
    snap(view, f"{part}_iso.png", preset="viewIsometric")
    iso = view.getCameraOrientation()
    snap(view, f"{part}_under.png", orient=App.Rotation(App.Vector(1, 0, 0), 180).multiply(iso))
    o.ViewObject.Visibility = False
    cs = half(sh)
    log(f"{part}: section plane at azimuth {SEC_DEG} deg, section volume {cs.Volume:.1f}")
    show(doc, "section_view", cs, col)
    snap(view, f"{part}_section.png", preset="viewFront")
    snap(view, f"{part}_section_iso.png", preset="viewIsometric")
    App.closeDocument(doc.Name)
    log(f"SEAMLESS_RENDER_OK {part}")


def ptfe_on_backcap():
    w = body_shapes("te_ptfe_washer")["te_ptfe_washer_bottom"]
    bc = body_shapes("te_backcap")["te_backcap"]
    so = body_shapes("te_spider_out")["te_spider_out"]
    doc = App.newDocument("r_ptfe")
    view = Gui.getDocument(doc.Name).ActiveView
    for nm, s, c in (("backcap_half", bc, COL["PLA"]), ("spider_out_half", so, (0.55, 0.70, 0.85)), ("ptfe_bottom_half", w, (0.85, 0.12, 0.12))):
        h = half(s)
        log(f"{nm}: volume {h.Volume:.1f} (whole {s.Volume:.1f})")
        if h.Volume < 1.0:
            raise RuntimeError(f"{nm} half is empty")
        show(doc, nm, h, c)
    snap(view, "te_ptfe_washer_on_backcap.png", preset="viewFront")
    App.closeDocument(doc.Name)
    log("SEAMLESS_RENDER_OK te_ptfe_washer_on_backcap")


ONLY = os.environ.get("SEAMLESS_ONLY", "te_drill_flange te_spider_out te_psru_housing te_ptfe_washer_on_backcap").split()
for p in [x for x in ("te_drill_flange", "te_spider_out", "te_psru_housing") if x in ONLY]:
    try:
        part_views(p)
    except Exception:
        log(traceback.format_exc() + f"SEAMLESS_RENDER_FAIL {p}")
if "te_ptfe_washer_on_backcap" in ONLY:
    try:
        ptfe_on_backcap()
    except Exception:
        log(traceback.format_exc() + "SEAMLESS_RENDER_FAIL te_ptfe_washer_on_backcap")
log("SEAMLESS_RENDER_DONE")
LOG.close()
os._exit(0)
