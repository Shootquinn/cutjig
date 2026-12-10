# Flat, self-contained top-end assembly for the human: one Part::Feature per instance
# (global shape in z_F), grouped per part; no links to other files.
# Run: freecadcmd research/quinn/cr_scratch/step12.6.4_flat_assembly.py
import json, pathlib, sys
import FreeCAD as App
import Part

ROOT = pathlib.Path(__file__).resolve().parents[3]
PARTS = ROOT / "parts_cache" / "topend"
OUT = ROOT / "drill_topend_assembly.FCStd"

doc = App.newDocument("drill_topend_assembly")
proxies = doc.addObject("App::DocumentObjectGroup", "Proxies")
proxies.Label = "Proxies (motor envelopes, fastener heads)"
n = 0
for rec_path in sorted(PARTS.glob("*.json")):
    part = rec_path.stem
    fc = PARTS / f"{part}.FCStd"
    if not fc.is_file():
        continue
    rec = json.loads(rec_path.read_text(encoding="utf-8"))
    src = App.openDocument(str(fc))
    shapes = []
    for o in src.Objects:
        if o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup()):
            sh = Part.getShape(o).copy()
            if sh.isNull():
                continue
            shapes.append((o.Label, sh))
    App.closeDocument(src.Name)
    grp = doc.addObject("App::DocumentObjectGroup", part)
    grp.Label = f"{part} ({rec.get('material')}, {rec.get('make')})"
    if rec.get("material") in (None, "none"):
        proxies.addObject(grp)
    for label, sh in shapes:
        f = doc.addObject("Part::Feature", "f")
        f.Shape = sh
        f.Label = label
        grp.addObject(f)
        n += 1
    print(f"FLAT part={part} instances={len(shapes)}", flush=True)
doc.recompute()
doc.saveAs(str(OUT))
print(f"FLAT_ASSEMBLY_OK features={n} out={OUT}", flush=True)
