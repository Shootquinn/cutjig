"""Outer barrel drill guide r2 (Step 12.8, Quinn ruling 2026-12-15): Quinn's repo-root `DRILL GUIDE.step` modified in place, original untouched.
Source (MEASURED): OD D200, bore D153.0 z 899.5..988.5, relief D154.18 z 988.5..990.5 (relief floor z 988.5 = tube-end datum), 12 x D4.2 radial at
0, 30 ... 330 deg, row z 918.57 (69.93 below the datum). r2: OD cut to D195.0 (common with a cylinder); relief filled by a 2.0 inward lip, ID D140.0,
z 988.5..990.5, whose underside (z 988.5) is the stop face on the outer barrel end (ID 146.05). Hole row stays 69.93 below the stop face.
Print lip face down (z 990.5 face on the bed), no supports. Frame: Quinn's STEP frame. Output repo root DRILL GUIDE r2.FCStd and .step.
Run: freecadcmd -c "exec(open('build_parts/pd_outer_drill_guide_r2.py').read())" from the repo root. Sentinel OUTER_GUIDE_R2_OK."""
import math
import os
import FreeCAD as App
import Part

ROOT = os.getcwd()
V = App.Vector
OD_R_OLD, OD_R = 100.0, 97.5
BORE_R, LIP_IR = 76.5, 70.0
Z0, STOP_Z, ZTOP = 899.5, 988.5, 990.5
ROW_Z, HOLE_R, N = 918.57, 2.1, 12


def reference():
    s = Part.makeCylinder(OD_R, ZTOP - Z0, V(0, 0, Z0)).cut(Part.makeCylinder(BORE_R, STOP_Z - Z0, V(0, 0, Z0)))
    s = s.cut(Part.makeCylinder(LIP_IR, ZTOP - Z0, V(0, 0, Z0)))
    for k in range(N):
        t = math.radians(30.0 * k)
        d = V(math.cos(t), math.sin(t), 0)
        s = s.cut(Part.makeCylinder(HOLE_R, 30.0, d * (BORE_R - 3.0) + V(0, 0, ROW_Z), d))
    return s


def main():
    src = Part.Shape()
    src.read(os.path.join(ROOT, "DRILL GUIDE.step"))
    sb = src.BoundBox
    src_ok = (abs(sb.XLength - 2 * OD_R_OLD) < 1e-3 and abs(sb.ZMin - Z0) < 1e-3 and abs(sb.ZMax - ZTOP) < 1e-3)
    s = src.common(Part.makeCylinder(OD_R, ZTOP - Z0 + 2.0, V(0, 0, Z0 - 1.0)))
    lip = Part.makeCylinder(BORE_R + 2.0, ZTOP - STOP_Z, V(0, 0, STOP_Z)).cut(Part.makeCylinder(LIP_IR, ZTOP - STOP_Z, V(0, 0, STOP_Z)))
    s = s.fuse(lip).removeSplitter()
    s = Part.Solid(s.Solids[0]) if len(s.Solids) == 1 else s
    ref = reference()
    x = s.cut(ref, 1e-3).Volume + ref.cut(s, 1e-3).Volume   # fuzzy: STEP faces sit within 1e-3 of the primitives, exact BOP misreads
    dv = abs(s.Volume - ref.Volume)
    bb = s.BoundBox
    hf = [f for f in s.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Radius - HOLE_R) < 1e-6]
    dirs = {round(math.degrees(math.atan2(f.Surface.Axis.y, f.Surface.Axis.x)) % 180, 1) for f in hf}
    hz = sorted({round(f.Surface.Center.z, 3) for f in hf})
    hl = OD_R - BORE_R
    ok = (src_ok and s.isValid() and len(s.Solids) == 1 and x < 1e-6 * s.Volume and dv < 1e-5 * s.Volume and len(dirs) == 6 and hz == [ROW_Z]
          and abs(bb.XLength - 2 * OD_R) < 1e-3 and abs(bb.ZMin - Z0) < 1e-3 and abs(bb.ZMax - ZTOP) < 1e-3)
    doc = App.newDocument("DRILL_GUIDE_R2")
    f = doc.addObject("Part::Feature", "OuterDrillGuideR2")
    f.Shape = s
    doc.recompute()
    fc = os.path.join(ROOT, "DRILL GUIDE r2.FCStd")
    st = os.path.join(ROOT, "DRILL GUIDE r2.step")
    doc.saveAs(fc)
    Part.export([f], st)
    chk = Part.Shape()
    chk.read(st)
    ok = ok and abs(chk.Volume - s.Volume) < 1e-3 * s.Volume
    print(f"{'OUTER_GUIDE_R2_OK' if ok else 'OUTER_GUIDE_R2_FAIL'} src_vol {src.Volume:.1f} vol {s.Volume:.1f} mass_PLA {s.Volume * 1.24e-6:.3f} kg "
          f"xor {x:.4g} dvol {dv:.2f} OD {2 * OD_R:g} (was {2 * OD_R_OLD:g}) lip ID {2 * LIP_IR:g} t {ZTOP - STOP_Z:g} hole_dirs {len(dirs)} row_z {hz} "
          f"row_below_stop {STOP_Z - ROW_Z:.2f} guide_len {hl:.2f} bbox {bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f} step_vol {chk.Volume:.1f} "
          f"-> {fc} ; {st}", flush=True)


main()
