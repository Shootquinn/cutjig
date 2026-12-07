"""Step 12.3 visual gate r2 X2 (freecadcmd): receiver-seat plan dimensions read off the built solids in out/jig3d_load.FCStd.
Writes out/seat_plan.json: seat-hole and spigot radii (circle edges), each seat angle's horizontal-leg and vertical-leg plan
boxes (sections of the solid just under its top and at mid-height), and the spigot-bottom / horizontal-leg overlap
(common of the z 48 sections) with its area and |y| extent. Usage: freecadcmd s3d_seat_plan.py (the file is opened, not saved).
"""
import json
import math
import os

import FreeCAD as App
import Part

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.environ["USERPROFILE"], "OneDrive", "PROJECTS", "CC", "cutjig", "research", "quinn", "sketch3d")
OUT = os.path.join(HERE, "out")
doc = App.openDocument(os.path.join(OUT, "jig3d_load.FCStd"))
S = {o.Name: o.Shape for o in doc.Objects if hasattr(o, "Shape")}


def circles(sh, z):
    return sorted({round(e.Curve.Radius, 4) for e in sh.Edges if isinstance(e.Curve, Part.Circle) and abs(e.Curve.Center.z - z) < 1e-6})


def cut_face(sh, z):
    """Section of sh at z as one face (holes kept), moved to z = 0 so sections at different heights can be combined."""
    w = [x for x in sh.slice(App.Vector(0, 0, 1), z) if x.isClosed()]
    f = Part.makeFace(w, "Part::FaceMakerBullseye")
    f.translate(App.Vector(0, 0, -z))
    return f


def bb(s):
    b = s.BoundBox
    return [round(v, 4) for v in (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax)]


seat, spig = S["receiver_seat"], S["receiver_spigot"]
z_bot = seat.BoundBox.ZMin
res = {"source": "out/jig3d_load.FCStd", "seat_bbox": bb(seat), "spigot_bbox": bb(spig),
       "spigot_r": max(circles(spig, spig.BoundBox.ZMin)), "angles": {}}
# the seat hole is a plan_poly polygon: inner wire of the bottom section; inradius = least distance from the axis to its edges
sw = min(cut_face(seat, z_bot + 0.01).Wires, key=lambda w: w.BoundBox.DiagonalLength)
zc = 0.0
res["seat_hole"] = {"sides": len(sw.Edges), "circumradius": round(max(math.hypot(v.X, v.Y) for v in sw.Vertexes), 4),
                    "inradius": round(min(e.distToShape(Part.Vertex(App.Vector(0, 0, zc)))[0] for e in sw.Edges), 4),
                    "outline": [[round(v.X, 3), round(v.Y, 3)] for v in sw.OrderedVertexes]}
sp_face = cut_face(spig, spig.BoundBox.ZMin + 0.01)
for aid in ("receiver_seat_angle_px", "receiver_seat_angle_nx"):
    a = S[aid]
    b = a.BoundBox
    hz = b.ZMax - 0.01
    h = cut_face(a, hz)
    v = cut_face(a, (b.ZMin + b.ZMax) / 2)
    # z_levels: the leg top, the underside of the horizontal leg and the vertical-leg foot
    zs = sorted({round(p.Point.z, 4) for p in a.Vertexes})
    ov = h.common(sp_face)
    oh = h.common(Part.Face(sw))   # leg under the seat hole: its |y| extent at the hole edge
    res["angles"][aid] = {"bbox": bb(a), "z_levels": zs, "horizontal_leg": bb(h)[:2] + bb(h)[3:5], "vertical_leg": bb(v)[:2] + bb(v)[3:5],
                          "overlap_area": round(ov.Area, 2), "overlap_bbox": bb(ov)[:2] + bb(ov)[3:5] if ov.Area > 0 else None,
                          "overlap_pts": [[round(p.Point.x, 3), round(p.Point.y, 3)] for p in ov.Vertexes] if ov.Area > 0 else [],
                          "under_hole_bbox": bb(oh)[:2] + bb(oh)[3:5] if oh.Area > 0 else None}
    # overlap outline, arc edge discretised, for drawing outline (arc edge discretised) for drawing
    if ov.Area > 0:
        res["angles"][aid]["overlap_outline"] = [[round(p.x, 3), round(p.y, 3)] for w in ov.Wires for p in w.discretize(Deflection=0.05)]
App.closeDocument(doc.Name)
with open(os.path.join(OUT, "seat_plan.json"), "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
print("SEAT_PLAN DONE")
