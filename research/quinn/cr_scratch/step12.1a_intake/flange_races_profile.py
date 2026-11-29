# Step 12.1a intake: flange STEP/FCStd vs STL comparison, flange and race half-profiles.
import os, json, math
import FreeCAD as App
import Part, Mesh, Import

OUT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig\research\quinn\cr_scratch\step12.1a_intake"
ROOT = r"C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig"
res = {}

def half_profile(s, theta_deg):
    """Section with the half-plane at theta (contains Z). Returns edge list in (r, z)."""
    t = math.radians(theta_deg)
    u = App.Vector(math.cos(t), math.sin(t), 0)
    n = App.Vector(-math.sin(t), math.cos(t), 0)
    bb = s.BoundBox
    L = 400
    z0, z1 = bb.ZMin - 5, bb.ZMax + 5
    pl = Part.Face(Part.makePolygon([App.Vector(0, 0, z0), u * L + App.Vector(0, 0, z0), u * L + App.Vector(0, 0, z1), App.Vector(0, 0, z1), App.Vector(0, 0, z0)]))
    sec = s.section(pl)
    out = []
    for e in sec.Edges:
        p0, p1 = e.Vertexes[0].Point, e.Vertexes[-1].Point
        if p0.dot(u) < -1e-6 and p1.dot(u) < -1e-6:
            continue
        kind = e.Curve.__class__.__name__
        d = dict(kind=kind, a=[round(p0.dot(u), 3), round(p0.z, 3)], b=[round(p1.dot(u), 3), round(p1.z, 3)], len=round(e.Length, 3))
        if kind == "Circle":
            c = e.Curve.Center
            d["circle"] = dict(R=round(e.Curve.Radius, 4), rc=round(c.dot(u), 4), zc=round(c.z, 4))
        out.append(d)
    return out

# --- flange
n42 = Part.read(os.path.join(OUT, "n42_step.brep"))
ob = n42.optimalBoundingBox()
res["n42_optbbox"] = [round(v, 3) for v in (ob.XMin, ob.YMin, ob.ZMin, ob.XMax, ob.YMax, ob.ZMax)]
res["n42_vol"] = n42.Volume
res["n42_area"] = n42.Area
mesh = Mesh.Mesh(os.path.join(OUT, "bctj_copy", "Flange.stl"))
pts = mesh.Points
rmax = max(math.hypot(p.x, p.y) for p in pts)
res["stl_rmax"] = rmax
res["stl_vol"] = mesh.Volume
res["stl_area"] = mesh.Area
# radial max per z band
bands = {}
for p in pts:
    zb = round(p.z)
    r = math.hypot(p.x, p.y)
    bands[zb] = max(bands.get(zb, 0), r)
res["stl_rmax_by_z"] = dict(sorted(bands.items()))
# compare: STEP section areas at several z vs STL cross-section polygon areas
cmp = []
for z in (-19.0, -15.0, -12.0, -5.0, 0.0, 10.0, 18.0, 24.0, 26.5):
    pl = Part.makePlane(400, 400, App.Vector(-200, -200, z), App.Vector(0, 0, 1))
    sec = n42.common(Part.makeBox(400, 400, 0.2, App.Vector(-200, -200, z - 0.1)))
    a_step = sec.Volume / 0.2
    cs = mesh.crossSections([(App.Vector(0, 0, z), App.Vector(0, 0, 1))], 1e-4)
    # polygon areas with sign by orientation; sum absolute of outer minus holes using even-odd via shapely-free approach
    polys = []
    for wire_list in cs:
        for w in wire_list:
            if len(w) < 3: continue
            A = 0.0
            for i in range(len(w) - 1):
                A += w[i].x * w[i + 1].y - w[i + 1].x * w[i].y
            polys.append(abs(A) / 2)
    # build faces from STL section to get net area
    try:
        wires = []
        for wire_list in cs:
            for w in wire_list:
                if len(w) >= 4:
                    wires.append(Part.makePolygon(w))
        f = Part.Face(wires, "Part::FaceMakerBullseye")
        a_stl = f.Area
    except Exception as ex:
        a_stl = None
    cmp.append(dict(z=z, step_area=round(a_step, 2), stl_area=(round(a_stl, 2) if a_stl else None), n_polys=len(polys)))
res["section_compare"] = cmp
res["n42_profile_15deg"] = half_profile(n42, 15.0)
res["n42_profile_0deg"] = half_profile(n42, 0.0)
res["n42_profile_90deg"] = half_profile(n42, 90.0)
print("flange done", flush=True)

# --- races
for fn in ("CD Bearing Inner Race (Fore).step", "CD Bearing Outer Race (Aft).step", "CD Bearing Outer Race.step"):
    doc = App.newDocument("r%d" % len(App.listDocuments()))
    Import.insert(os.path.join(ROOT, fn), doc.Name)
    sols = []
    for o in doc.Objects:
        if o.TypeId == "Part::Feature" and not o.Shape.isNull():
            g = o.Shape.copy(); g.Placement = o.getGlobalPlacement()
            sols += g.Solids
    s = sols[0]
    ob = s.optimalBoundingBox()
    hole = {}
    for f in s.Faces:
        su = f.Surface
        if su.__class__.__name__ == "Cylinder" and abs(su.Axis.z) > 0.999:
            off = math.hypot(su.Center.x, su.Center.y)
            if off > 1:
                key = (round(su.Radius, 3), round(off, 2))
                hole.setdefault(key, set()).add(round(math.degrees(math.atan2(su.Center.y, su.Center.x)), 1))
    rad = {}
    for f in s.Faces:
        su = f.Surface
        if su.__class__.__name__ == "Cylinder" and abs(su.Axis.z) < 0.01:
            key = (round(su.Radius, 3))
            rad.setdefault(key, set()).add((round(math.degrees(math.atan2(su.Axis.y, su.Axis.x)), 1), round(su.Center.z, 2)))
    res[fn] = dict(optbbox=[round(v, 3) for v in (ob.XMin, ob.YMin, ob.ZMin, ob.XMax, ob.YMax, ob.ZMax)],
                   vol=s.Volume,
                   axial_holes={"r%s@R%s" % k: sorted(v) for k, v in hole.items()},
                   radial_holes={"r%s" % k: sorted(v) for k, v in rad.items()},
                   profile_15deg=half_profile(s, 15.0))
    print(fn, "done", flush=True)

json.dump(res, open(os.path.join(OUT, "flange_races_profile.json"), "w"), indent=1)
print("SENTINEL flange_races_profile done")
