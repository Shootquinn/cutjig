"""Inner barrel drill guide (Step 12.8): printed PLA ring for the 6 C2 holes in te_barrel_in, sister of Quinn's repo-root `DRILL GUIDE.step` (outer barrel C1).
Ring OD D187.2 (wall 23.5, as Quinn's D200 / D153.0 guide), bore D140.2 over the 5.500 in (139.7) tube (0.25 radial), height 42: bore 40, then a 2.0 lip
(ID D128) whose underside is the stop face on the barrel top end. 6 x D4.2 radial guide holes at theta 30 + 60n, centres 9.0 below the stop face
(te_barrel.in_holes from_top: C2 row z_F -124.0, barrel top z_F -115.0). Use: slide the ring on the top end until the tube end touches the stop face, clamp,
pilot D4.2 through each hole, remove, open to D6.4. Print lip down on the bed (flat face), no supports.
Frame: guide axis on Z, bore foot z 0, stop face z 40, top z 42. Output repo root INNER DRILL GUIDE.FCStd and .step.
Run: freecadcmd build_parts/pd_inner_drill_guide.py from the repo root. Sentinel INNER_GUIDE_OK."""
import math
import os
import FreeCAD as App
import Part
import Sketcher

ROOT = os.getcwd()
BORE_R, OD_R, LIP_IR = 140.2 / 2, 187.2 / 2, 128.0 / 2
H_BORE, LIP_T = 40.0, 2.0
STOP_Z = H_BORE
ROW_BELOW, HOLE_D, N, TH0 = 9.0, 4.2, 6, 30.0
ROW_Z = STOP_Z - ROW_BELOW
V = App.Vector


def reference():
    s = Part.makeCylinder(OD_R, H_BORE + LIP_T).cut(Part.makeCylinder(BORE_R, H_BORE)).cut(Part.makeCylinder(LIP_IR, H_BORE + LIP_T))
    for k in range(N):
        t = math.radians(TH0 + 360.0 / N * k)
        d = V(math.cos(t), math.sin(t), 0)
        s = s.cut(Part.makeCylinder(HOLE_D / 2, OD_R - BORE_R + 6.0, d * (BORE_R - 3.0) + V(0, 0, ROW_Z), d))
    return s


def build():
    doc = App.newDocument("INNER_DRILL_GUIDE")
    b = doc.addObject("PartDesign::Body", "InnerDrillGuide")
    xz = [o for o in b.Origin.OriginFeatures if o.Role == "XZ_Plane"][0]
    sk = b.newObject("Sketcher::SketchObject", "RingSection")
    sk.AttachmentSupport = [(xz, "")]
    sk.MapMode = "FlatFace"
    pts = [(LIP_IR, H_BORE), (BORE_R, H_BORE), (BORE_R, 0.0), (OD_R, 0.0), (OD_R, H_BORE + LIP_T), (LIP_IR, H_BORE + LIP_T)]
    for i in range(len(pts)):
        a, c = pts[i], pts[(i + 1) % len(pts)]
        sk.addGeometry(Part.LineSegment(V(a[0], a[1], 0), V(c[0], c[1], 0)))
    for i in range(len(pts)):
        sk.addConstraint(Sketcher.Constraint("Coincident", i, 2, (i + 1) % len(pts), 1))
    doc.recompute()
    rev = b.newObject("PartDesign::Revolution", "Ring")
    rev.Profile = sk
    rev.ReferenceAxis = (sk, ["V_Axis"])
    rev.Angle = 360.0
    sk.Visibility = False
    doc.recompute()
    holes = []
    for k in range(N):
        t = TH0 + 360.0 / N * k
        c = b.newObject("PartDesign::SubtractiveCylinder", f"GuideHole{k}")
        c.Radius, c.Height = HOLE_D / 2, OD_R - BORE_R + 6.0
        r0 = BORE_R - 3.0
        c.Placement = App.Placement(V(r0 * math.cos(math.radians(t)), r0 * math.sin(math.radians(t)), ROW_Z),
                                    App.Rotation(V(0, 0, 1), t).multiply(App.Rotation(V(0, 1, 0), 90)))
        holes.append(c)
        doc.recompute()
    b.Tip = holes[-1]
    doc.recompute()
    return doc, b


def main():
    doc, b = build()
    s = b.Shape
    ref = reference()
    x = s.cut(ref).Volume + ref.cut(s).Volume
    bb = s.BoundBox
    hz = sorted({round(f.Surface.Center.z, 3) for f in s.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - HOLE_D / 2) < 1e-6})
    nh = sum(1 for f in s.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - HOLE_D / 2) < 1e-6)
    ok = s.isValid() and len(s.Solids) == 1 and x < 1e-6 * s.Volume and nh == N and hz == [ROW_Z] and bb.XLength <= 360 and bb.ZLength <= 360
    fc = os.path.join(ROOT, "INNER DRILL GUIDE.FCStd")
    st = os.path.join(ROOT, "INNER DRILL GUIDE.step")
    doc.saveAs(fc)
    Part.export([b], st)
    chk = Part.Shape()
    chk.read(st)
    ok = ok and abs(chk.Volume - s.Volume) < 1e-3 * s.Volume
    print(f"{'INNER_GUIDE_OK' if ok else 'INNER_GUIDE_FAIL'} vol {s.Volume:.1f} mass_PLA {s.Volume * 1.24e-6:.3f} kg xor {x:.4g} holes {nh} row_z {hz} "
          f"stop_z {STOP_Z} below_stop {ROW_BELOW} bbox {bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f} step_vol {chk.Volume:.1f} -> {fc} ; {st}", flush=True)


main()
