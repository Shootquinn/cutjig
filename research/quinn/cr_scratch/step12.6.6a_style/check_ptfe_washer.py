"""12.6.6a style: local check of the te_ptfe_washer instances against their neighbours (probe_te_6a_local reads one Body per part; the washer has three).
Neighbours: te_backcap, te_spider_out, te_spider_in, te_drill_flange, te_psru_housing, te_sun_shaft, te_sun_bushing_upper (if cached), all at the start pose z_F.
Overlap = Part.common volume (<= 0.01 mm3); gap = distToShape. Writes check_ptfe_washer.json. Sentinel PTFE_LOCAL_OK / PTFE_LOCAL_FAIL.
Run: freecadcmd research/quinn/cr_scratch/step12.6.6a_style/check_ptfe_washer.py"""
import json
import pathlib

import FreeCAD as App

TE = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/parts_cache/topend")
NB = ["te_backcap", "te_spider_out", "te_spider_in", "te_drill_flange", "te_psru_housing", "te_sun_shaft", "te_sun_bushing_upper"]


def bodies(part):
    d = App.openDocument(str(TE / f"{part}.FCStd"))
    try:
        return {o.Label: o.Shape.copy() for o in d.Objects if o.TypeId == "PartDesign::Body" and not o.Shape.isNull() and o.Shape.Solids}
    finally:
        App.closeDocument(d.Name)


me = bodies("te_ptfe_washer")
rows, ok = [], True
for p in NB:
    if not (TE / f"{p}.FCStd").is_file():
        rows.append({"neighbour": p, "missing": True})
        continue
    for nid, ns in bodies(p).items():
        for wid, ws in me.items():
            if ws.distToShape(ns)[0] > 20.0:
                continue
            ov = ws.common(ns).Volume if ws.BoundBox.intersect(ns.BoundBox) else 0.0
            rows.append({"washer": wid, "neighbour": nid, "overlap_mm3": round(ov, 4), "gap": round(ws.distToShape(ns)[0], 4)})
            ok &= ov <= 0.01
out = pathlib.Path(__file__).with_suffix(".json")
out.write_text(json.dumps({"washers": {k: round(v.Volume, 3) for k, v in me.items()}, "ok": ok, "pairs": rows}, indent=1))
print(("PTFE_LOCAL_OK" if ok else "PTFE_LOCAL_FAIL"), len(rows), "pairs", flush=True)
