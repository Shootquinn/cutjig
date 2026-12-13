"""12.6.7 build: tangent propagation test of an r 1 underside break on the tower plate slab. Sentinel EXP_PLATE_OK."""
import os, sys, math
sys.path.insert(0, "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/build_parts")
os.chdir("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
import step8pd as pd
pd.run = lambda m: None
import pd_top_ring as T
import Part, FreeCAD as App
P, hl = T.tower_plan()
slab = P.extrude(App.Vector(0, 0, 12))
under = [e for e in slab.Edges if abs(e.BoundBox.ZMax) < 1e-6]
print("under edges", len(under), [(type(e.Curve).__name__, round(e.Length, 1)) for e in under])
inner = [e for e in under if type(e.Curve).__name__ == "Circle" and abs(e.Curve.Radius - 293) < 1e-3]
s = slab.makeFillet(1.0, inner)
print("faces before", len(slab.Faces), "after", len(s.Faces), "valid", s.isValid())
print("EXP_PLATE_OK")
