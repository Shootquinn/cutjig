"""12.6.6a style: the restyled bridge pieces (gusset r 5 fillets widen each gusset under the plate) against the te_motor_envelope instances, the only
moving parts that pass through the ring band (step12.6_top_ring_engineer.md 2.1). Envelopes joined by join_dz 1832.39 and moved by the pose dz from 0 to
top_stop 135.16 in 5 mm steps (below dz 0 the envelope top is under the bridge skirt foot). Rule: distance >= g_min 10.0.
Writes check_top_ring_motors.json; sentinel TOP_RING_MOTORS_OK / FAIL.
Run: freecadcmd research/quinn/cr_scratch/step12.6.6a_style/check_top_ring_motors.py"""
import json
import pathlib

import FreeCAD as App

ROOT = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
J, G_MIN = 1832.39, 10.0
DZ = [float(d) for d in range(0, 136, 5)] + [135.16]


def shapes(path, pick):
    d = App.openDocument(str(path))
    try:
        return {o.Label: o.Shape.copy() for o in d.Objects if pick(o) and not o.Shape.isNull() and o.Shape.Solids}
    finally:
        App.closeDocument(d.Name)


br = shapes(ROOT / "parts_cache/step8/top_ring_bridge.FCStd", lambda o: o.TypeId == "PartDesign::Body")
env = shapes(ROOT / "parts_cache/topend/te_motor_envelope.FCStd",
             lambda o: o.Label.startswith("te_motor_envelope_") and (o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup())))
rows, ok = [], len(br) == 3 and len(env) == 6
for b, bs in br.items():
    for e, es in env.items():
        best = None
        for dz in DZ:
            s = es.copy()
            s.translate(App.Vector(0, 0, J + dz))
            if s.BoundBox.ZMin > bs.BoundBox.ZMax + 50 or s.BoundBox.ZMax < bs.BoundBox.ZMin - 50:
                continue
            d = bs.distToShape(s)[0]
            if best is None or d < best[0]:
                best = (d, dz)
        if best is None:
            continue
        rows.append({"bridge": b, "envelope": e, "min_dist": round(best[0], 3), "dz": best[1], "ok": best[0] >= G_MIN - 1e-6})
        ok &= best[0] >= G_MIN - 1e-6
out = pathlib.Path(__file__).with_suffix(".json")
out.write_text(json.dumps({"g_min": G_MIN, "ok": ok, "rows": sorted(rows, key=lambda r: r["min_dist"])}, indent=1))
print(("TOP_RING_MOTORS_OK" if ok else "TOP_RING_MOTORS_FAIL"), len(rows), "pairs", min(r["min_dist"] for r in rows) if rows else None, flush=True)
