"""12.6.6a style: list the sharp (non-tangent) edges left on top_ring_tower_a and top_ring_bridge_90, in the Body frame, with length and the two face
types, so the count can be read by feature. Writes top_ring_sharp.json; sentinel TOP_RING_SHARP_OK.
Run: freecadcmd research/quinn/cr_scratch/step12.6.6a_style/top_ring_sharp.py"""
import json
import math
import pathlib
import sys

import FreeCAD as App

ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
sys.path.insert(0, str(ROOT / "build_parts"))
out = {}
for part, body in (("top_ring_tower", "top_ring_tower_a"), ("top_ring_bridge", "top_ring_bridge_90")):
    d = App.openDocument(str(ROOT / "parts_cache" / "step8" / f"{part}.FCStd"))
    try:
        b = [o for o in d.Objects if o.Label == body][0]
        sh = b.Shape.copy()
        sh.Placement = App.Placement()
    finally:
        App.closeDocument(d.Name)
    import Part
    rows = []
    for e in sh.Edges:
        fs = []
        for f in sh.ancestorsOfType(e, Part.Face):
            if not any(f.isSame(g) for g in fs):
                fs.append(f)
        if len(fs) != 2:
            continue
        m = e.valueAt(0.5 * (e.FirstParameter + e.LastParameter))
        n = []
        for f in fs:
            u, v = f.Surface.parameter(m)
            n.append(f.normalAt(u, v))
        if n[0].dot(n[1]) > math.cos(math.radians(8.0)):
            continue
        q = m + n[0] * 0.05 - n[1] * 0.05
        kind = "concave" if sh.isInside(q, 1e-5, False) else "convex"
        rows.append({"kind": kind, "mid": [round(m.x, 1), round(m.y, 1), round(m.z, 2)], "len": round(e.Length, 2),
                     "faces": sorted(type(f.Surface).__name__ for f in fs), "angle": round(math.degrees(math.acos(max(-1, min(1, n[0].dot(n[1]))))), 1)})
    out[body] = rows
(pathlib.Path(__file__).with_suffix(".json")).write_text(json.dumps(out, indent=0))
print("TOP_RING_SHARP_OK", {k: (sum(r["kind"] == "concave" for r in v), sum(r["kind"] == "convex" for r in v)) for k, v in out.items()}, flush=True)
