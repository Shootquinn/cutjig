"""12.6.6a style: refresh output/step8/top_ring_check.step for the GUI render (ring + towers + top guides, start pose). The towers and guides are
copied from the existing check STEP (written by tests/probes/probe_top_ring.py); the six ring segments are replaced by the rebuilt Bodies.
Sentinel TOP_RING_CHECK_STEP_OK. Run: freecadcmd research/quinn/cr_scratch/step12.6.6a_style/refresh_top_ring_check_step.py"""
import pathlib

import FreeCAD as App
import Import

ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
STEP = ROOT / "output" / "step8" / "top_ring_check.step"
old = App.newDocument("old")
Import.insert(str(STEP), old.Name)
keep = {o.Label: o.Shape.copy() for o in old.Objects if hasattr(o, "Shape") and o.Shape.Solids and not o.Label.startswith("top_ring_")
        and (o.Label.startswith("tower_") or o.Label.startswith("top_guide_"))}
App.closeDocument(old.Name)
ring = {}
for part in ("top_ring_tower", "top_ring_bridge"):
    d = App.openDocument(str(ROOT / "parts_cache" / "step8" / f"{part}.FCStd"))
    ring.update({o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == "PartDesign::Body"})
    App.closeDocument(d.Name)
doc = App.newDocument("top_ring_check")
objs = []
for k, v in sorted(ring.items()) + sorted(keep.items()):
    o = doc.addObject("Part::Feature", k)
    o.Label = k
    o.Shape = v
    objs.append(o)
doc.recompute()
Import.export(objs, str(STEP))
print("TOP_RING_CHECK_STEP_OK", len(ring), "ring segments", len(keep), "towers and guides", flush=True)
