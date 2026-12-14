"""List convex sharp edges (>= 3.0, below the bed chamfer, outside hole mouths) per design in the body frame. freecadcmd, repo root."""
import math, sys, json
sys.path.insert(0, "build_parts")
import FreeCAD as App, Part
OUT = open("research/quinn/cr_scratch/top_tie_build/sharp.txt", "w")
HOLES = {"cap": [(255,-15),(255,15),(276,-15),(276,15),(326,-15),(326,15)], "bridge": [], "spacer": [(326,-15),(326,15)]}
LAP = [(r*math.cos(math.radians(s*30)), r*math.sin(math.radians(s*30))) for s in (-1,1) for r in (245.0,280.0)]
def conc(sh, e):
    fs = []
    for f in sh.ancestorsOfType(e, Part.Face):
        if not any(f.isSame(g) for g in fs): fs.append(f)
    if len(fs) != 2: return None, fs
    m = e.valueAt(0.5*(e.FirstParameter+e.LastParameter))
    n = [f.normalAt(*f.Surface.parameter(m)) for f in fs]
    if n[0].dot(n[1]) > math.cos(math.radians(8)): return "tangent", fs
    q = m + n[0]*0.05 - n[1]*0.05
    return ("concave" if sh.isInside(q, 1e-5, False) else "convex"), fs
for part, d, az in (("top_tie_cap", "cap", 30.0), ("top_tie_bridge", "bridge", 90.0), ("top_tie_spacer", "spacer", 30.0)):
    doc = App.openDocument(f"parts_cache/step8/{part}.FCStd")
    b = [o for o in doc.Objects if o.TypeId == "PartDesign::Body"][0]
    sh = b.Shape.copy(); sh.Placement = App.Placement()
    sh = b.Tip.Shape.copy(); sh.Placement = App.Placement()
    holes = HOLES[d] + (LAP if d != "spacer" else [])
    ztop = sh.BoundBox.ZMax
    OUT.write(f"== {part} {b.Label} ztop {ztop:.2f} feats {[o.Label for o in b.Group if o.isDerivedFrom('PartDesign::Feature')]}\n")
    for i, e in enumerate(sh.Edges):
        k, fs = conc(sh, e)
        if k != "convex" or e.Length < 3.0: continue
        m = e.valueAt(0.5*(e.FirstParameter+e.LastParameter))
        if m.z > ztop - 0.7 and d != "spacer": continue
        bb = e.BoundBox; cx, cy = (bb.XMin+bb.XMax)/2, (bb.YMin+bb.YMax)/2
        if any(math.hypot(cx-a, cy-c) < 9 for a, c in holes): continue
        OUT.write(f"  Edge{i+1} {type(e.Curve).__name__} L {e.Length:.2f} mid ({m.x:.2f},{m.y:.2f},{m.z:.2f}) r {math.hypot(m.x,m.y):.2f} az {math.degrees(math.atan2(m.y,m.x)):.2f} faces {[type(f.Surface).__name__ for f in fs]} widths {[round(2*f.Area/sum(x.Length for x in f.OuterWire.Edges),2) for f in fs]}\n")
    App.closeDocument(doc.Name)
OUT.write("SHARP_OK\n"); OUT.close()
