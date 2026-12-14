"""12.7 lane 3 neighbour check: cage parts (stabilizer_ring, cage_bracket, cage_block, lift_nut, drill_ring) against
fixed neighbours (analytic boxes from params jig2: columns, rail line, screw r 7, top guide, Quinn's corner brackets, triangle bars) at capture_end / start / top_stop,
and moving neighbours (link pipes, sockets, roller carriers from output/step8/jig_assembly.FCStd; te_ parts from jig_with_topend.FCStd) at start (same dz).
Prints CAGE_CHECK_OK with the overlap volume and smallest gap per neighbour group."""
import math, sys, os
import FreeCAD as App, Part
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
sys.path.insert(0, ROOT + "/build_parts")
import step8col as C
V = App.Vector
DZ = {"capture_end": -500.0, "start": 0.0, "top_stop": 414.02}

def shapes_of(fc, pred=lambda l: True):
    d = App.openDocument(fc)
    out = {}
    for o in d.Objects:
        if o.TypeId in ("App::Link", "Part::Feature", "PartDesign::Body") and pred(o.Label):
            if o.TypeId == "Part::Feature" and o.getParentGeoFeatureGroup() is not None:
                continue
            sh = o.Shape.copy()
            if not sh.isNull() and sh.Volume > 0:
                out[o.Label] = sh
    return d, out

cage = {}
for p in ("stabilizer_ring", "cage_bracket", "cage_block", "lift_nut", "drill_ring"):
    d, s = shapes_of(f"{ROOT}/parts_cache/step8/{p}.FCStd")
    cage.update(s)
    App.closeDocument(d.Name)

def colbox(x, s0, s1, t0, t1, z0, z1):
    b = Part.makeBox(s1 - s0, t1 - t0, z1 - z0, V(s0, t0, z0)); b.rotate(V(), V(0, 0, 1), C.COL[x]); return b
fixed = {}
for x in "abc":
    fixed[f"column_{x}"] = colbox(x, 281, 341, -30, 30, 81.05, 1621.05)
    fixed[f"rail_{x}"] = colbox(x, 266, 281, -22.5, -7.5, 221.05, 1621.05)
    sc = Part.makeCylinder(7.0, 1474.58 - 360.0, V(*C.to_world(x, 311, 70), 360.0)); fixed[f"screw_{x}"] = sc
    fixed[f"top_guide_{x}"] = colbox(x, 281, 341, 30, 110, 1427.42, 1474.58)
    fixed[f"top_guide_prompt_{x}"] = colbox(x, 281, 341, 30, 110, 1416.42, 1474.58)
    for sg in (-1, 1):
        lo, hi = sorted((sg * 30.0, sg * 90.62))
        fixed[f"corner_bracket_{x}{sg:+d}"] = colbox(x, 281, 341, lo, hi, 1484.64, 1621.05)
bars = Part.makeCylinder(900, 60.0, V(0, 0, 1621.05)).cut(Part.makeCylinder(281.0, 60.0, V(0, 0, 1621.05)))
fixed["triangle_bars_r281"] = bars

d1, mv1 = shapes_of(f"{ROOT}/output/step8/jig_assembly.FCStd", lambda l: l.startswith(("link_pipe", "link_socket", "roller_carrier")))
d2, mv2 = shapes_of(f"{ROOT}/jig_with_topend.FCStd", lambda l: l.startswith("te_"))
moving = dict(mv1); moving.update(mv2)

def grp(n):
    for k in ("top_guide_prompt", "top_guide", "corner_bracket", "triangle_bars", "column", "rail", "screw", "link_pipe", "link_socket", "roller_carrier"):
        if n.startswith(k): return k
    return "te_parts" if n.startswith("te_") else n

def check(a_shapes, b_shapes, dz, res, tag):
    for an, a in a_shapes.items():
        a2 = a.copy(); a2.translate(V(0, 0, dz))
        ab = a2.BoundBox
        for bn, b in b_shapes.items():
            bb = b.BoundBox
            g = max(ab.XMin - bb.XMax, bb.XMin - ab.XMax, ab.YMin - bb.YMax, bb.YMin - ab.YMax, ab.ZMin - bb.ZMax, bb.ZMin - ab.ZMax)
            if g > 40: continue
            ov = a2.common(b).Volume if g < 0.01 else 0.0
            dist = a2.distToShape(b)[0]
            k = (tag, grp(bn))
            r = res.setdefault(k, [0.0, 1e9, "", ""])
            r[0] += ov
            if ov > 1e-3: r[3] += f" {an}x{bn}:{ov:.1f}"
            if dist < r[1]: r[1], r[2] = dist, f"{an}/{bn}"
res = {}
for pose, dz in DZ.items():
    check(cage, fixed, dz, res, pose)
check(cage, moving, 0.0, res, "moving(all poses)")
for (tag, g), (ov, dist, who, ovs) in sorted(res.items()):
    print(f"CHK {tag:18s} {g:18s} overlap {ov:10.3f} mm3  min gap {dist:8.2f}  ({who}){ovs}")
mx = max(math.hypot(v.X, v.Y) for n, s in cage.items() if not n.startswith("drill_ring") for v in s.Vertexes)
zt = max(s.BoundBox.ZMax for n, s in cage.items() if not n.startswith("drill_ring")) + 414.02
print(f"CHK cage top at top_stop z {zt:.2f}; max plan r of stabilizer cage {mx:.2f}; cage below bar underside 1621.05 by {1621.05 - zt:.2f}")
print("CAGE_CHECK_OK", len(cage), "cage instances", len(fixed), "fixed", len(moving), "moving")
