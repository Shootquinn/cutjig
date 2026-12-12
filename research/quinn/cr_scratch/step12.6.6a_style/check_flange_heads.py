"""12.6.6a style: local check of the 12 te_head_flange_* proxies (ISO 7380 M6 on the radial flange joint) against te_drill_flange and te_backcap.
Overlap = Part.common volume; gap = distToShape. Seated head: gap 0 to its seat face, overlap <= 0.01 mm3. Writes check_flange_heads.json. Sentinel FLANGE_HEADS_OK / FAIL.
Run: freecadcmd research/quinn/cr_scratch/step12.6.6a_style/check_flange_heads.py"""
import json
import pathlib

import FreeCAD as App

ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
TE = ROOT / "parts_cache" / "topend"


def shapes(part, pick):
    d = App.openDocument(str(TE / f"{part}.FCStd"))
    try:
        return {o.Label: o.Shape.copy() for o in d.Objects if pick(o)}
    finally:
        App.closeDocument(d.Name)


heads = shapes("te_fastener_heads", lambda o: o.TypeId == "Part::Feature" and o.Label.startswith("te_head_flange_"))
nb = {}
for p in ("te_drill_flange", "te_backcap"):
    nb.update(shapes(p, lambda o, p=p: o.TypeId == "PartDesign::Body" and o.Label == p))
rows, ok = [], len(heads) == 12
for h, hs in sorted(heads.items()):
    for n, ns in nb.items():
        ov = hs.common(ns).Volume
        gap = hs.distToShape(ns)[0]
        rows.append({"head": h, "neighbour": n, "overlap_mm3": round(ov, 4), "gap": round(gap, 4)})
        ok &= ov <= 0.01
out = pathlib.Path(__file__).with_suffix(".json")
out.write_text(json.dumps({"heads": len(heads), "ok": ok, "pairs": rows}, indent=1))
print(("FLANGE_HEADS_OK" if ok else "FLANGE_HEADS_FAIL"), len(heads), "heads", max(r["overlap_mm3"] for r in rows) if rows else None, flush=True)
