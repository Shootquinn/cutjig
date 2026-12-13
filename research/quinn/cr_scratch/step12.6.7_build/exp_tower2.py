"""12.6.7 build: Part-level topology trial for the TR-4/5/7 tower order (zt = 0). Sentinel EXP_TOWER_OK."""
import os, sys, math
sys.path.insert(0, "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/build_parts")
os.chdir("C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig")
import step8pd as pd
pd.run = lambda m: None
import pd_top_ring as T
import Part, FreeCAD as App
Vv = App.Vector
REFILL = float(os.environ.get("REFILL", "0.0"))
SK0 = float(os.environ.get("SK0", "300"))
T.BUMP = (320.0, 382.0, 42.4)
P, hl = T.tower_plan()
def rpoly(pts, rr):
    import Part
    n = len(pts); P_ = [Vv(*p, 0) for p in pts]; segs = []; ends = []
    for i in range(n):
        a, b, c = P_[i - 1], P_[i], P_[(i + 1) % n]
        r = rr[i]
        if r <= 0:
            ends.append((b, b, None)); continue
        u1 = (a - b); u1.normalize(); u2 = (c - b); u2.normalize()
        th = math.acos(max(-1, min(1, u1.dot(u2)))); d = r / math.tan(th / 2)
        p1, p2 = b + u1 * d, b + u2 * d
        bis = (u1 + u2); bis.normalize(); ctr = b + bis * (r / math.sin(th / 2))
        mid = ctr + (b - ctr).normalize() * r
        ends.append((p1, p2, Part.Arc(p1, mid, p2)))
    es = []
    for i in range(n):
        p1, p2, arc = ends[i]
        if arc is not None: es.append(arc.toShape())
        q1 = ends[(i + 1) % n][0]
        es.append(Part.LineSegment(p2, q1).toShape())
    return Part.Face(Part.Wire(es))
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

tw, two = 30.4, 36.4
so = math.sqrt(350 ** 2 - two ** 2); si = 341.4
cupf = T.poly([(295, -two), (so, -two), (so, two), (295, two), (295, tw), (si, tw), (si, -tw), (295, -tw)])
if os.environ.get("CUPCH") == "1":
    c = 0.8
    pts = [(295, -two), (so, -two), (so, two), (295 + c, two), (295, two - c), (295, tw + c), (295 + c, tw), (si, tw), (si, -tw), (295 + c, -tw), (295, -tw - c), (295, -two + c)]
    pts = [(295 + c, -two)] + pts[1:]
    cupf = T.poly(pts)
    print("cup chamfer corners", len(cupf.Edges))
if os.environ.get("CUPR1") == "1":
    pts = [(295, -two), (so, -two), (so, two), (295, two), (295, tw), (si, tw), (si, -tw), (295, -tw)]
    cupf = rpoly(pts, [1.0 if p[0] == 295 else 0.0 for p in pts])
    print("cup r1 corners", len(cupf.Edges))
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
    if bb.XMax < 296.0 and tw - 0.05 <= abs(cy) <= two + 5.05: return True
    return False
cand = [e for e in sh.Edges if T.is_concave(sh, e) == "concave" and not excl(e)]
for e in cand:
    m = T.emid(e); print("   cand", round(m.x, 1), round(m.y, 1), round(m.z, 2), round(e.Length, 1), type(e.Curve).__name__)
za = [e for e in cand if abs(T.emid(e).z) < 0.05]
s3 = tryf(sh, 5.0, za, "FilletJoinA z=zt")
sh = s3
fr = [e for e in sh.Edges if abs(e.BoundBox.ZMax) < 1e-6 and abs(e.BoundBox.ZMin) < 1e-6 and T.is_concave(sh, e) == "convex"]
for e in fr:
    m = T.emid(e); print("   conv", round(m.x, 1), round(m.y, 1), round(e.Length, 1), type(e.Curve).__name__)
inner = [e for e in fr if type(e.Curve).__name__ == "Circle" and abs(e.Curve.Radius - 293) < 1e-3]
nf = len(sh.Faces)
s4 = tryf(sh, 1.0, inner[:1], "OutlineBreak (inner arc, propagates)")
if s4: print("faces added", len(s4.Faces) - nf); sh = s4
import json
rows = []
for e in sh.Edges:
    k = T.is_concave(sh, e)
    if k in ("concave", "convex"):
        m = T.emid(e); rows.append((k, round(m.x,1), round(m.y,1), round(m.z,2), round(e.Length,1)))
print("SHARP concave", sum(r[0]=="concave" for r in rows), "convex", sum(r[0]=="convex" for r in rows))
for r in sorted(rows, key=lambda r: -r[4])[:30]: print("   ", r)
print("EXP_TOWER_OK")
