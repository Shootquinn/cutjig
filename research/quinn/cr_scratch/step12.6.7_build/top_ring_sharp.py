"""12.6.7 build: sharp (non-tangent) edges left on top_ring_tower_a and top_ring_bridge_90, Body frame, z from zt, with length, face types and a
narrow flag (an adjacent face under 2.5 wide: chamfer faces, the TR-2 rule). Default input parts_cache/step8/<part>.FCStd; SHARP_SRC=trial reads
trial_<design>.FCStd beside this file. Writes top_ring_sharp.json (or top_ring_sharp_trial.json); sentinel TOP_RING_SHARP_OK.
Run: freecadcmd research/quinn/cr_scratch/step12.6.7_build/top_ring_sharp.py"""
import json, math, os, pathlib, sys
import FreeCAD as App
ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
HERE = ROOT / "research/quinn/cr_scratch/step12.6.7_build"
sys.path.insert(0, str(ROOT / "build_parts"))
import Part
trial = os.environ.get("SHARP_SRC") == "trial"
out = {}
try:
    import step8lib as L
    sys.path.insert(0, str(ROOT / "build_parts"))
    import step8pd as pd
    zt = pd.load_module("tower").dims(L.params())["zt"]
    for part, body, des in (("top_ring_tower", "top_ring_tower_a", "tower"), ("top_ring_bridge", "top_ring_bridge_90", "bridge")):
        path = HERE / f"trial_{des}.FCStd" if trial else ROOT / "parts_cache" / "step8" / f"{part}.FCStd"
        d = App.openDocument(str(path))
        try:
            b = [o for o in d.Objects if o.Label == body][0]
            sh = b.Shape.copy(); sh.Placement = App.Placement()
        finally:
            App.closeDocument(d.Name)
        rows = []
        def width(f):
            p = sum(e.Length for e in f.OuterWire.Edges)
            return 2.0 * f.Area / p if p > 0 else 0.0
        for e in sh.Edges:
            fs = []
            for f in sh.ancestorsOfType(e, Part.Face):
                if not any(f.isSame(g) for g in fs):
                    fs.append(f)
            if len(fs) != 2:
                continue
            m = e.valueAt(0.5 * (e.FirstParameter + e.LastParameter))
            n = [f.normalAt(*f.Surface.parameter(m)) for f in fs]
            if n[0].dot(n[1]) > math.cos(math.radians(8.0)):
                continue
            q = m + n[0] * 0.05 - n[1] * 0.05
            kind = "concave" if sh.isInside(q, 1e-5, False) else "convex"
            rows.append({"kind": kind, "mid": [round(m.x, 1), round(m.y, 1), round(m.z - zt, 2)], "len": round(e.Length, 2),
                         "faces": sorted(type(f.Surface).__name__ for f in fs), "narrow": any(width(f) < 2.5 for f in fs),
                         "angle": round(math.degrees(math.acos(max(-1, min(1, n[0].dot(n[1]))))), 1)})
        out[des] = {"zt": zt, "volume": round(sh.Volume, 1), "rows": rows}
    (HERE / ("top_ring_sharp_trial.json" if trial else "top_ring_sharp.json")).write_text(json.dumps(out, indent=0))
    print("TOP_RING_SHARP_OK", {k: (sum(r["kind"] == "concave" for r in v["rows"]), sum(r["kind"] == "convex" for r in v["rows"])) for k, v in out.items()}, flush=True)
except BaseException:
    import traceback; traceback.print_exc(); print("TOP_RING_SHARP_FAIL", flush=True)
