"""12.6.6a style: the te_psru_housing radial M6 holes run through to the r 97 bore at z_F -64.9. Every part that turns inside the housing is measured
for its largest radius (about z_F) inside the slab of the hole exit, z_F -64.9 +- 3.06 (thread major radius), widened 0.5 each way. Radius about the
z axis is the measure because the carriers and planets orbit about it (revolved envelope). Rule: max r <= 97.0 - 0.5 = 96.5.
Writes check_housing_exit.json. Sentinel HOUSING_EXIT_OK / FAIL.
Run: freecadcmd research/quinn/cr_scratch/step12.6.6a_style/check_housing_exit.py"""
import json
import math
import pathlib

import FreeCAD as App
import Part

TE = pathlib.Path("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/parts_cache/topend")
NB = ["te_planet_in", "te_planet_out", "te_carrier_out_top", "te_spider_in", "te_spider_out", "te_sun_shaft", "te_retainer_in", "te_fastener_heads"]
Z, HALF, MARGIN, BORE = -64.9, 3.05968, 0.5, 97.0
z0, z1 = Z - HALF - MARGIN, Z + HALF + MARGIN
slab = Part.makeCylinder(150.0, z1 - z0, App.Vector(0, 0, z0))
rows, ok = [], True
for p in NB:
    f = TE / f"{p}.FCStd"
    if not f.is_file():
        rows.append({"part": p, "missing": True})
        continue
    d = App.openDocument(str(f))
    try:
        objs = [o for o in d.Objects if (o.TypeId == "PartDesign::Body" or (o.TypeId == "Part::Feature" and not o.getParentGeoFeatureGroup()
                                                                            and not o.Name.endswith("Tool") and o.InList == []))
                and not o.Shape.isNull() and o.Shape.Solids]
        for o in objs:
            sh = o.Shape.copy()
            if not sh.BoundBox.intersect(slab.BoundBox):
                continue
            c = sh.common(slab)
            if c.isNull() or c.Volume < 1e-6:
                continue
            pts, _ = c.tessellate(0.05)
            rmax = max(math.hypot(q.x, q.y) for q in pts + [v.Point for v in c.Vertexes])
            good = rmax <= BORE - MARGIN
            ok &= good
            rows.append({"part": p, "id": o.Label, "r_max_in_slab": round(rmax, 3), "clear_to_bore": round(BORE - rmax, 3), "ok": good})
    finally:
        App.closeDocument(d.Name)
out = pathlib.Path(__file__).with_suffix(".json")
out.write_text(json.dumps({"slab_z": [round(z0, 3), round(z1, 3)], "rule_r_max": BORE - MARGIN, "ok": ok, "rows": rows}, indent=1))
print(("HOUSING_EXIT_OK" if ok else "HOUSING_EXIT_FAIL"), len(rows), "rows", flush=True)
