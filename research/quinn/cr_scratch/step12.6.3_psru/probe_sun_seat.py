"""Step 12.6.3 PSRU lane: sun and spider cone survey of the PSRU source STEP (The Loftsman).
Run from the repo root:  freecadcmd research/quinn/cr_scratch/step12.6.3_psru/probe_sun_seat.py
Loads `Double Planetary - Helical Gear Remix.step` with Import.insert, applies each Part::Feature's global placement (as
step12.1a_intake/psru_dump.py), and for the sun-assembly and spider solids records every conical face, every axial plane face,
every coaxial cylinder and any inclined planar facet (a meshed cone). Writes sun_seat_probe.json next to this file.
Frame: STEP z; z_F = z_STEP + ZF_OFFSET (BC stack: output sun hub bottom STEP -0.765 at z_F -101.30)."""
import json, math, os, time
import FreeCAD as App
import Import, Part

ROOT = os.getcwd()
SRC = os.path.join(ROOT, "Double Planetary - Helical Gear Remix.step")
OUT = os.path.join(ROOT, "research", "quinn", "cr_scratch", "step12.6.3_psru", "sun_seat_probe.json")
ZF_OFFSET = -100.535
WANT = {"COMPOUND001": "sun shaft", "SOLID": "output spider", "COMPOUND": "input spider",
        "KHG2-20R_On v1 (1)": "output sun 20T", "60t pinion khk": "input sun 60T"}

t0 = time.time()
doc = App.newDocument("psru_seat")
Import.insert(SRC, doc.Name)
res = {"source": os.path.basename(SRC), "zF_offset": ZF_OFFSET, "parts": {}}
for o in doc.Objects:
    if o.TypeId != "Part::Feature" or o.Label not in WANT or o.Shape.isNull() or not o.Shape.Solids:
        continue
    g = o.Shape.copy()
    g.Placement = o.getGlobalPlacement()
    s = g.Solids[0]
    cones, planes, cyls, tilted = [], [], [], 0
    seen = set()
    for f in s.Faces:
        su = f.Surface
        bb = f.BoundBox
        if isinstance(su, Part.Cone):
            rr = [math.hypot(v.X, v.Y) for v in f.Vertexes] or [math.hypot(bb.XMax, bb.YMax)]
            key = (round(su.Apex.z, 3), round(su.Axis.z, 3), round(bb.ZMin, 3), round(bb.ZMax, 3))
            if key in seen:
                continue
            seen.add(key)
            cones.append({"apex_z": round(su.Apex.z, 4), "apex_xy": [round(su.Apex.x, 4), round(su.Apex.y, 4)], "axis": [round(c, 5) for c in su.Axis],
                          "semi_deg": round(math.degrees(su.SemiAngle), 4), "z": [round(bb.ZMin, 4), round(bb.ZMax, 4)],
                          "r": [round(min(rr), 4), round(max(rr), 4)], "faces_alike": 1})
        elif isinstance(su, Part.Cylinder) and math.hypot(su.Center.x, su.Center.y) < 1e-3 and abs(abs(su.Axis.z) - 1) < 1e-6:
            key = ("cyl", round(su.Radius, 3), round(bb.ZMin, 3), round(bb.ZMax, 3))
            if key in seen:
                continue
            seen.add(key)
            cyls.append({"r": round(su.Radius, 4), "z": [round(bb.ZMin, 4), round(bb.ZMax, 4)]})
        elif isinstance(su, Part.Plane):
            u0, u1, v0, v1 = f.ParameterRange
            nz = f.normalAt((u0 + u1) / 2, (v0 + v1) / 2).z
            if abs(abs(nz) - 1) < 1e-6:
                rr = [math.hypot(v.X, v.Y) for v in f.Vertexes]
                key = ("pl", round(bb.ZMin, 3))
                if key in seen:
                    continue
                seen.add(key)
                planes.append({"z": round(bb.ZMin, 4), "normal_z": round(nz, 3), "r_min_vertex": round(min(rr), 4) if rr else None,
                               "r_max_vertex": round(max(rr), 4) if rr else None})
            elif abs(nz) > 1e-6:
                tilted += 1
    res["parts"][WANT[o.Label]] = {"label": o.Label, "bbox_z": [round(s.BoundBox.ZMin, 4), round(s.BoundBox.ZMax, 4)],
                                   "cones": cones, "axial_cylinders": cyls, "axial_planes": planes, "inclined_planar_facets": tilted}

# seat read: the one seat-class cone on the sun assembly and the spider edge under the sun hub
P = res["parts"]
shaft_cone = [c for c in P["sun shaft"]["cones"] if c["r"][1] - c["r"][0] > 2.0]
semis = sorted({c["semi_deg"] for n in ("sun shaft", "output sun 20T", "input sun 60T") for c in P[n]["cones"]})
spider_top = max(pl["z"] for pl in P["output spider"]["axial_planes"])
spider_bore = [c for c in P["output spider"]["axial_cylinders"] if c["z"][1] == spider_top]
sun_hub_bottom = min(pl["z"] for pl in P["output sun 20T"]["axial_planes"])
res["seat"] = {
    "spider_cone_faces": {n: len(P[n]["cones"]) + P[n]["inclined_planar_facets"] for n in ("output spider", "input spider")},
    "sun_assembly_cone_semi_deg": semis,
    "shaft_shoulder_cone": shaft_cone,
    "output_spider_top_z_step": spider_top,
    "output_spider_bore_at_top": spider_bore,
    "output_sun_hub_bottom_z_step": sun_hub_bottom,
    "seat_angle_included_deg": round(2 * shaft_cone[0]["semi_deg"], 3) if shaft_cone else None,
    "seat_d": round(2 * spider_bore[0]["r"], 3) if spider_bore else None,
    "seat_z_F": round(spider_top + ZF_OFFSET, 3),
}
res["run_s"] = round(time.time() - t0, 1)
with open(OUT, "w") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res["seat"], indent=1))
print("SENTINEL sun_seat_probe done %.1f s" % res["run_s"])
