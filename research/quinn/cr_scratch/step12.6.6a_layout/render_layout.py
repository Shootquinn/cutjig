"""FreeCAD GUI renders of layout_stack.FCStd (12.6.6a layout). Run with the GUI build:
    freecad.exe research/quinn/cr_scratch/step12.6.6a_layout/render_layout.py
Writes renders/*.png (1600 x 1000, white). Sentinel: L6A_RENDER_OK."""
import os
import traceback

import FreeCAD as App
import FreeCADGui as Gui

OUT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/research/quinn/cr_scratch/step12.6.6a_layout/"
RD = OUT + "renders/"
os.makedirs(RD, exist_ok=True)
LOG = open(RD + "render_log.txt", "w")


def log(s):
    LOG.write(s + "\n")
    LOG.flush()


COL = {
    "B1_psru_housing": (0.25, 0.25, 0.28),      # CF-PC dark
    "B2_drill_flange_lid": (0.18, 0.18, 0.20),  # CF-PC dark
    "B2_backcap_cup": (0.93, 0.62, 0.20),       # PLA orange
    "C2_spider_out_spigot": (0.35, 0.62, 0.90), # PLA blue
    "ctx_spider_in": (0.70, 0.80, 0.90),
    "ctx_sun_shaft": (0.85, 0.30, 0.30),
    "ctx_planets_in": (0.55, 0.75, 0.45),
    "ctx_planets_out": (0.40, 0.65, 0.35),
    "ctx_carrier_out_top": (0.70, 0.80, 0.90),
    "inner_barrel": (0.72, 0.72, 0.75),
    "outer_barrel": (0.60, 0.60, 0.64),
    "ptfe_sleeve": (0.97, 0.97, 0.92),
    "ptfe_bottom": (0.97, 0.97, 0.80),
    "ptfe_aft": (0.97, 0.97, 0.80),
    "screws_c1": (0.80, 0.10, 0.10),
    "screws_c2": (0.95, 0.10, 0.60),
    "screws_housing": (0.10, 0.60, 0.20),
    "screws_flange": (0.55, 0.20, 0.80),
}


def base(name):
    return name.split("__", 1)[-1]


def show(doc, pred):
    for o in doc.Objects:
        if o.TypeId != "Part::Feature":
            continue
        v = o.ViewObject
        v.Visibility = bool(pred(o.Name))
        c = COL.get(base(o.Name))
        if c:
            v.ShapeColor = c
        v.DisplayMode = "Flat Lines" if "section" in o.Name or "detail" in o.Name else "Shaded"
        v.LineWidth = 1.0


def snap(view, fn, setview, zoom=1.0):
    setview()
    Gui.updateGui()
    view.fitAll()
    if zoom != 1.0:
        cam = view.getCameraNode()
        try:
            h = cam.height.getValue()
            cam.height.setValue(h / zoom)
        except Exception:  # noqa: BLE001
            pass
    Gui.updateGui()
    view.saveImage(RD + fn, 1600, 1000, "White")
    log(f"saved {fn}")


try:
    doc = App.openDocument(OUT + "layout_stack.FCStd")
    Gui.ActiveDocument = Gui.getDocument(doc.Name)
    view = Gui.ActiveDocument.ActiveView
    stack = lambda n: "__" not in n
    sec = lambda n: n.startswith("section__")
    no_ctx_tubes = lambda n: stack(n) and not n.startswith(("inner_barrel", "outer_barrel", "ptfe_sleeve"))

    show(doc, stack)
    snap(view, "01_stack_iso.png", view.viewIsometric)
    snap(view, "02_stack_front.png", view.viewFront)
    snap(view, "03_stack_bottom_iso.png", lambda: (view.viewIsometric(), view.viewRotateLeft(), view.viewBottom(), view.viewIsometric()) and None)
    show(doc, lambda n: n == "B2_backcap_cup")
    snap(view, "04_cup_iso.png", view.viewIsometric)
    show(doc, lambda n: n == "B2_backcap_cup")
    snap(view, "05_cup_rear.png", view.viewRear)
    show(doc, lambda n: n == "B1_psru_housing")
    snap(view, "06_housing_iso.png", view.viewIsometric)
    show(doc, lambda n: n == "C2_spider_out_spigot")
    snap(view, "07_spider_spigot_iso.png", view.viewIsometric)
    snap(view, "08_spider_spigot_front.png", view.viewFront)
    show(doc, lambda n: n == "B2_drill_flange_lid")
    snap(view, "09_flange_lid_front.png", view.viewFront)
    show(doc, sec)
    snap(view, "10_section_front.png", view.viewFront)
    snap(view, "11_section_iso.png", view.viewIsometric)
    show(doc, lambda n: n.startswith("detail_c2__"))
    snap(view, "12_detail_c2_front.png", view.viewFront)
    show(doc, lambda n: n.startswith("detail_c1__"))
    snap(view, "13_detail_c1_front.png", view.viewFront)
    show(doc, lambda n: n.startswith("exploded__"))
    snap(view, "14_loading_order_front.png", view.viewFront)
    snap(view, "15_loading_order_iso.png", view.viewIsometric)
    log("L6A_RENDER_OK")
    print("L6A_RENDER_OK", flush=True)
except Exception:
    log(traceback.format_exc())
    log("L6A_RENDER_FAIL")
LOG.close()
os._exit(0)
