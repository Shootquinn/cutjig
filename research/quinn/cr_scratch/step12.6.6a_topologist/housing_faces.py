# Topologist face sign, te_psru_housing (12.6.6a REMAINING step 2). Read-only. No booleans of the toothed body except with simple primitives.
import FreeCAD as App, Part, math, json, time, traceback
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
OUT = ROOT + "research/quinn/cr_scratch/step12.6.6a_topologist/housing_faces.json"
R = {}
V = App.Vector
T0 = time.time()

def body_shape(path, label):
    d = App.openDocument(path)
    b = [o for o in d.Objects if o.TypeId == "PartDesign::Body" and o.Label == label]
    b = b[0] if b else [o for o in d.Objects if o.TypeId == "PartDesign::Body"][0]
    s = b.Shape.copy()
    pl = b.getGlobalPlacement() if hasattr(b, "getGlobalPlacement") else b.Placement
    feats = [o.Label for o in b.Group if o.isDerivedFrom("PartDesign::Feature")]
    tip = b.Tip.Label if b.Tip else None
    App.closeDocument(d.Name)
    return s, str(pl), feats, tip

try:
    H, pl, feats, tip = body_shape(ROOT + "parts_cache/topend/te_psru_housing.FCStd", "te_psru_housing")
    so = H.Solids[0]
    R["topology"] = dict(placement=pl, features=feats, tip=tip, isValid=H.isValid(), isClosed=H.isClosed(), shells=len(H.Shells), solids=len(H.Solids),
                         faces=len(H.Faces), edges=len(H.Edges), volume=round(H.Volume, 3), solid_volume=round(so.Volume, 3),
                         com=[round(c, 5) for c in so.CenterOfMass], shell_closed=[s.isClosed() for s in H.Shells],
                         orientation=str(so.Orientation))
    bb = H.BoundBox
    ob = H.optimalBoundingBox(True, False)
    R["bbox"] = dict(loose=[bb.XMin, bb.YMin, bb.ZMin, bb.XMax, bb.YMax, bb.ZMax], optimal=[round(x, 4) for x in (ob.XMin, ob.YMin, ob.ZMin, ob.XMax, ob.YMax, ob.ZMax)])
    print("T1", time.time() - T0, flush=True)

    # face census and radius envelope
    kinds = {}
    cyl = []; pln = []; other = []
    rmax_v = max(math.hypot(v.X, v.Y) for v in H.Vertexes)
    for i, f in enumerate(H.Faces):
        k = type(f.Surface).__name__
        kinds[k] = kinds.get(k, 0) + 1
        if k == "Cylinder":
            s = f.Surface
            cyl.append((i, s.Radius, s.Center, s.Axis, f))
        elif k == "Plane":
            pln.append((i, f))
        else:
            other.append((i, f))
    R["faces"] = dict(kinds=kinds, vertex_rmax=round(rmax_v, 4))
    # cylinder faces coaxial with z: radii and z spans
    zc = {}
    for i, r, c, a, f in cyl:
        if abs(abs(a.z) - 1) < 1e-9 and math.hypot(c.x, c.y) < 1e-6:
            fb = f.BoundBox
            zc.setdefault(round(r, 4), []).append([round(fb.ZMin, 4), round(fb.ZMax, 4), round(f.Area, 2)])
    R["z_cylinders"] = {str(k): v for k, v in sorted(zc.items())}
    # planes normal to z: z levels and radial spans
    zp = {}
    for i, f in pln:
        n = f.Surface.Axis
        if abs(abs(n.z) - 1) < 1e-9:
            fb = f.BoundBox
            rr = [math.hypot(v.X, v.Y) for v in f.Vertexes] or [0]
            zp.setdefault(round(fb.ZMin, 4), []).append([round(min(rr), 3), round(max(rr), 3), round(f.Area, 2)])
    R["z_planes"] = {str(k): v for k, v in sorted(zp.items())}
    print("T2", time.time() - T0, flush=True)

    # tooth faces (non plane/cylinder, excluding thread grooves near z -64.9 radial): z and r extents per band, area-weighted xy centroid
    bands = {"out": (-88.3, -72.3), "in": (-56.2, -40.2)}
    tb = {k: dict(n=0, zmin=1e9, zmax=-1e9, rmin=1e9, rmax=-1e9, ax=0.0, ay=0.0, A=0.0) for k in bands}
    thr_faces = 0
    for i, f in other:
        fb = f.BoundBox
        zm = 0.5 * (fb.ZMin + fb.ZMax)
        key = None
        for k, (a, b2) in bands.items():
            if a - 1.5 <= zm <= b2 + 1.5:
                key = k
        if key is None:
            thr_faces += 1
            continue
        t = tb[key]
        t["n"] += 1
        t["zmin"] = min(t["zmin"], fb.ZMin); t["zmax"] = max(t["zmax"], fb.ZMax)
        for v in f.Vertexes:
            rr = math.hypot(v.X, v.Y)
            t["rmin"] = min(t["rmin"], rr); t["rmax"] = max(t["rmax"], rr)
        cm = f.CenterOfMass
        t["ax"] += cm.x * f.Area; t["ay"] += cm.y * f.Area; t["A"] += f.Area
    for k, t in tb.items():
        t["xy_centroid"] = [t["ax"] / t["A"], t["ay"] / t["A"]] if t["A"] else None
        for q in ("ax", "ay"):
            t.pop(q)
    R["tooth_faces"] = tb
    R["other_faces_outside_bands"] = thr_faces
    print("T3", time.time() - T0, flush=True)

    # ring parts' tooth faces for comparison (same filter)
    for p in ("te_ring_out", "te_ring_in"):
        S, _, _, _ = body_shape(ROOT + f"parts_cache/topend/{p}.FCStd", p)
        n = 0; zmin = 1e9; zmax = -1e9; rmin = 1e9; rmax = -1e9
        for f in S.Faces:
            if type(f.Surface).__name__ in ("Plane", "Cylinder"):
                continue
            fb = f.BoundBox
            rr = [math.hypot(v.X, v.Y) for v in f.Vertexes]
            if not rr or max(rr) > 104.5:
                continue
            n += 1; zmin = min(zmin, fb.ZMin); zmax = max(zmax, fb.ZMax); rmin = min(rmin, min(rr)); rmax = max(rmax, max(rr))
        R[p + "_tooth_faces"] = dict(n=n, zmin=zmin, zmax=zmax, rmin=rmin, rmax=rmax)
    print("T4", time.time() - T0, flush=True)

    # wall under the bands: housing common annulus r 103..110.5 over each band (+-1 mm) vs analytic (primitive tool)
    wall = {}
    for k, (a, b2) in bands.items():
        z0, z1 = a - 1.0, b2 + (1.0 if k == "out" else 0.0)
        ann = Part.makeCylinder(110.5, z1 - z0, V(0, 0, z0)).cut(Part.makeCylinder(103.0, z1 - z0, V(0, 0, z0)))
        got = H.common(ann).Volume
        ana = math.pi * (110.0 ** 2 - 103.0 ** 2) * (z1 - z0)
        wall[k] = dict(z=[z0, z1], vol=round(got, 4), analytic=round(ana, 4), missing=round(ana - got, 4))
        print("wall", k, wall[k], time.time() - T0, flush=True)
    R["band_wall_r103_110"] = wall

    # outward orientation: sample faces, step +-0.05 along the face normal
    import random
    random.seed(1)
    idx = [i for i, _ in pln[:40]] + [c[0] for c in cyl[:40]] + random.sample([i for i, _ in other], min(40, len(other)))
    bad = []; good = 0
    for i in idx:
        f = H.Faces[i]
        u0, u1, v0, v1 = f.ParameterRange
        p = None
        for (fu, fv) in ((0.5, 0.5), (0.37, 0.61), (0.21, 0.29), (0.73, 0.83)):
            u = u0 + fu * (u1 - u0); v = v0 + fv * (v1 - v0)
            if f.isInside(f.Surface.value(u, v), 1e-6, True):
                p = (u, v); break
        if p is None:
            continue
        q = f.valueAt(*p); n = f.normalAt(*p)
        out_ = so.isInside(q + n * 0.05, 1e-6, False)
        in_ = so.isInside(q - n * 0.05, 1e-6, False)
        if (not out_) and in_:
            good += 1
        else:
            bad.append(dict(face=i, kind=type(f.Surface).__name__, pt=[round(x, 3) for x in q], out_inside=out_, in_inside=in_))
    R["normals"] = dict(sampled=len(idx), good=good, bad=bad)
    print("T5", time.time() - T0, flush=True)

    # threads: core cylinders radius rmin with radial axes
    rmin = 2.46662
    th = []
    for i, r, c, a, f in cyl:
        if abs(r - rmin) < 1e-3:
            fb = f.BoundBox
            theta = math.degrees(math.atan2(a.y, a.x)) % 180.0
            pts = [math.hypot(v.X, v.Y) for v in f.Vertexes]
            th.append(dict(face=i, axis=[round(a.x, 6), round(a.y, 6), round(a.z, 6)], centre_z=round(c.z, 4),
                           theta_mod180=round(theta, 4), line_offset=round(c.cross(a).Length if abs(a.z) < 1e-9 else -1, 6),
                           r_span=[round(min(pts), 3), round(max(pts), 3)] if pts else None, zspan=[round(fb.ZMin, 3), round(fb.ZMax, 3)]))
    R["thread_cores"] = th
    # thread hole bottoms: planes with radial normal at r ~ 98
    hb = []
    for i, f in pln:
        n = f.Surface.Axis
        if abs(n.z) < 1e-9:
            cm = f.CenterOfMass
            rr = math.hypot(cm.x, cm.y)
            if 95 < rr < 112:
                hb.append(dict(face=i, r=round(rr, 4), z=round(cm.z, 4), theta=round(math.degrees(math.atan2(cm.y, cm.x)) % 360, 3), area=round(f.Area, 3)))
    R["radial_planes"] = hb
    print("T6", time.time() - T0, flush=True)

    # back cap mating faces
    Bc, _, bfe, _ = body_shape(ROOT + "parts_cache/topend/te_backcap.FCStd", "te_backcap")
    R["backcap_topology"] = dict(isValid=Bc.isValid(), solids=len(Bc.Solids), volume=round(Bc.Volume, 3))
    bcyl = []; bpl = []; bscrew = []
    for i, f in enumerate(Bc.Faces):
        s = f.Surface; k = type(s).__name__; fb = f.BoundBox
        if k == "Cylinder" and abs(abs(s.Axis.z) - 1) < 1e-9 and math.hypot(s.Center.x, s.Center.y) < 1e-6 and abs(s.Radius - 110.0) < 0.01:
            bcyl.append(dict(face=i, r=s.Radius, z=[round(fb.ZMin, 4), round(fb.ZMax, 4)], area=round(f.Area, 2)))
        if k == "Plane" and abs(abs(s.Axis.z) - 1) < 1e-9 and abs(fb.ZMin + 116.5) < 0.01 and abs(fb.ZMax + 116.5) < 0.01:
            rr = [math.hypot(v.X, v.Y) for v in f.Vertexes]
            bpl.append(dict(face=i, z=fb.ZMin, r=[round(min(rr), 3), round(max(rr), 3)], area=round(f.Area, 2)))
        if k == "Cylinder" and abs(s.Axis.z) < 1e-9 and abs(fb.ZMin + fb.ZMax + 2 * 64.9) < 0.05:
            pts = [math.hypot(v.X, v.Y) for v in f.Vertexes]
            bscrew.append(dict(face=i, d=round(2 * s.Radius, 3), theta_mod180=round(math.degrees(math.atan2(s.Axis.y, s.Axis.x)) % 180, 4),
                               centre_z=round(s.Center.z, 4), line_offset=round(s.Center.cross(s.Axis).Length, 6), r_span=[round(min(pts), 3), round(max(pts), 3)]))
        if k == "Plane" and abs(s.Axis.z) < 1e-9:
            cm = f.CenterOfMass
            if abs(cm.z + 64.9) < 0.1:
                bscrew.append(dict(face=i, plane_r=round(math.hypot(cm.x, cm.y), 4), theta=round(math.degrees(math.atan2(cm.y, cm.x)) % 360, 3), area=round(f.Area, 3)))
    R["backcap_bore_r110"] = bcyl
    R["backcap_floor_z-116.5"] = bpl
    R["backcap_screw_faces"] = bscrew
    # overlap: back cap material inside the housing envelope cylinder r110, z -116.5..-40.2 (primitive tool, no toothed body)
    env = Part.makeCylinder(110.0, 76.3, V(0, 0, -116.5))
    R["backcap_in_envelope_vol"] = round(Bc.common(env).Volume, 6)
    dts = H.distToShape(Bc)
    R["dist_housing_backcap"] = round(dts[0], 6)
    print("T7", time.time() - T0, flush=True)
    R["ok_script"] = True
    print("TOPO_HOUSING_SCRIPT_OK", flush=True)
except Exception:
    R["error"] = traceback.format_exc()
    print("TOPO_HOUSING_SCRIPT_FAIL", R["error"], flush=True)
open(OUT, "w").write(json.dumps(R, indent=1, default=str))
