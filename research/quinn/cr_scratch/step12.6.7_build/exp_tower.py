"""12.6.7 build: Part-level topology trial for the TR-4/5/7 tower order (zt = 0). Sentinel EXP_TOWER_OK."""
import os, sys, math
sys.path.insert(0, "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/build_parts")
os.chdir("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
import step8pd as pd
pd.run = lambda m: None
import pd_top_ring as T
import Part, FreeCAD as App
Vv = App.Vector
REFILL = float(os.environ.get("REFILL", "1.0"))
SK0 = float(os.environ.get("SK0", "300"))
T.BUMP = (320.0, 382.0, 42.4)
P, hl = T.tower_plan()
def ext(f, z0, h):
    s = f.copy(); s.translate(Vv(0, 0, z0)); return s.extrude(Vv(0, 0, h))
def tryf(sh, r, edges, tag):
    try:
        s = sh.makeFillet(r, edges); ok = s.isValid() and len(s.Solids) == 1
    except Exception as ex:
        s, ok = None, False; print("  exc", str(ex)[:120])
    print(f"{tag}: r {r} {len(edges)} edges {'ok' if ok else 'FAIL'}", flush=True)
    return s if ok else None
sh = ext(P, 0, 12)
under = [e for e in sh.Edges if abs(e.BoundBox.ZMax) < 1e-6]
sh = tryf(sh, 1.0, under, "PlateBreak")
tw, two = 30.4, 36.4
so = math.sqrt(350 ** 2 - two ** 2); si = 341.4
cupf = T.poly([(295, -two), (so, -two), (so, two), (295, two), (295, tw), (si, tw), (si, -tw), (295, -tw)])
cup = ext(cupf, -40, 40)
A = P.cut(T.disc(344.0)); Bq = T.poly([(SK0, -two), (so, -two), (so, two), (SK0, two)]); print("normals", [f.normalAt(0,0) for f in A.Faces], Bq.normalAt(0,0), len(A.Faces))
def u2(a, b):
    so_ = a.extrude(Vv(0, 0, 1)).fuse(b.extrude(Vv(0, 0, 1))).removeSplitter()
    fs = [f for f in so_.Faces if abs(f.BoundBox.ZMax) < 1e-7]
    print("u2 faces at z0", len(fs)); return fs[0]
U = u2(P.cut(T.disc(344.0)), T.poly([(SK0, -two), (so, -two), (so, two), (SK0, two)]))
Uq = U.removeSplitter(); print("U faces", len(Uq.Faces), [round(f.Area) for f in Uq.Faces])
U1 = T.one_face(U); print("U1 ok"); O5 = U1.makeOffset2D(5.0, 0, False, False, False).removeSplitter(); print("O5", len(O5.Faces), [round(f.Area) for f in O5.Faces])
S = T.closing(U1, 5.0).cut(T.poly([(SK0 - 1, -tw), (si, -tw), (si, tw), (SK0 - 1, tw)])).removeSplitter()
print("skirt faces", len(S.Faces))
sk = ext(S.Faces[0], -30, 30 + REFILL)
sh = sh.fuse([cup, sk]).removeSplitter()
print("after pads valid", sh.isValid(), len(sh.Solids), "faces", len(sh.Faces))
box = T.opening(T.poly([(so, -two), (376, -two), (376, two), (so, two)]), 8.0)
sh = sh.cut(ext(box, -30, 30)).removeSplitter()
print("after box valid", sh.isValid(), len(sh.Faces))
bl = [e for e in sh.Edges if abs(e.BoundBox.ZMax) < 1e-6 and abs(e.BoundBox.ZMin) < 1e-6 and e.BoundBox.XMin >= so - 0.05 and e.BoundBox.XMax <= 376.05 and abs(e.BoundBox.YMax) <= two + 0.05 and abs(e.BoundBox.YMin) <= two + 0.05 and T.is_concave(sh, e) == "concave"]
s2 = tryf(sh, 5.0, bl, "BoxFloor")
if s2: sh = s2
def excl(e):
    bb = e.BoundBox; cy = (bb.YMin + bb.YMax) / 2
    if bb.XMax <= si + 0.05 and abs(cy) <= tw + 0.05 and bb.XMin >= 294.95 and bb.ZMax <= 0.05: return True
    if bb.XMax < 296.0 and tw - 0.05 <= abs(cy) <= two + 0.05: return True
    return False
cand = [e for e in sh.Edges if T.is_concave(sh, e) == "concave" and not excl(e)]
for e in cand:
    m = T.emid(e); print("   cand", round(m.x, 1), round(m.y, 1), round(m.z, 2), round(e.Length, 1), type(e.Curve).__name__)
za = [e for e in cand if abs(T.emid(e).z) < 0.05]
s3 = tryf(sh, 5.0, za, "FilletJoinA z=zt")
print("EXP_TOWER_OK")
