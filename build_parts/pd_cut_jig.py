"""Saw cut jigs (Step 12.8): two printed PLA squaring collars, OUTER CUT JIG on the 6.000 in outer barrel (OD 152.4) and INNER CUT JIG on the
5.500 in inner barrel (OD 139.7). Perpendicularity only: Quinn marks the cut line by layout, clamps the jig with its reference face on the line and
saws along that face. No stops, no scales.
Section: one-piece ring, bore = tube OD + 0.3, radial wall 6.0, height 40. One axial slit (gap 2.0) on +x with a clamp boss (y +-18, out to the
screw axis + 7). Clamp copied from te_barrel_collar (build_parts/pd_te_barrel_collar.py, params te_barrel.collar): ISO 4762 M5 x 35 + ISO 4032 M5,
screw axis along y at x = bore r + 8.8, clearance D5.5, head counterbore D10 from y +14 out, hex nut pocket AF 8.4 from y -14 out. 2 screws, z 11 and 29.
Reference face z 0: flat, square to the bore axis, sharp bore edge; print it bed-down. Top bore edge: 1.5 x 45 lead-in.
Frame: bore axis on Z, reference face z 0, top z 40. Output repo root OUTER CUT JIG.FCStd/.step and INNER CUT JIG.FCStd/.step.
Run from the repo root: freecadcmd -c "exec(open('build_parts/pd_cut_jig.py').read())". Sentinel CUT_JIG_OK per part."""
import math
import os
import FreeCAD as App
import Part

ROOT = os.getcwd()
V = App.Vector
H, WALL, BORE_OVER, SLIT = 40.0, 6.0, 0.3, 2.0
LEAD = 1.5
# copied from params te_barrel.collar (12.7 lane 5)
SCREW_OFF, SEAT_Y, CB_D, CLR_D, NUT_AF = 8.8, 14.0, 10.0, 5.5, 8.4
BOSS_Y, BOSS_PAST = 18.0, 7.0
SCREW_Z = (11.0, 29.0)
# purchased hardware envelopes for the clearance check (ISO 4762 M5 x 35, ISO 4032 M5)
SHANK_D, SCREW_L, HEAD_D, HEAD_K, NUT_S, NUT_M = 5.0, 35.0, 8.5, 5.0, 8.0, 4.7
JIGS = (("OUTER CUT JIG", "OuterCutJig", 152.4), ("INNER CUT JIG", "InnerCutJig", 139.7))


def cyl_y(d, x, z, y0, y1):
    return Part.makeCylinder(d / 2.0, y1 - y0, V(x, y0, z), V(0, 1, 0))


def hex_y(af, x, z, y0, y1):
    rc = af / math.sqrt(3.0)
    pts = [V(x + rc * math.cos(math.radians(90 + 60 * k)), 0, z + rc * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    f = Part.Face(Part.makePolygon(pts + [pts[0]]))
    f.translate(V(0, y0, 0))
    return f.extrude(V(0, y1 - y0, 0))


def jig_shape(tube_od):
    br = (tube_od + BORE_OVER) / 2.0
    orr = br + WALL
    sx = br + SCREW_OFF
    s = Part.makeCylinder(orr, H)
    s = s.fuse(Part.makeBox(sx + BOSS_PAST - (br - 2.0), 2 * BOSS_Y, H, V(br - 2.0, -BOSS_Y, 0))).removeSplitter()
    s = s.cut(Part.makeCylinder(br, H + 2.0, V(0, 0, -1.0)))
    s = s.cut(Part.makeCone(br, br + LEAD + 1.0, LEAD + 1.0, V(0, 0, H - LEAD)))
    s = s.cut(Part.makeBox(orr + 50.0, SLIT, H + 2.0, V(0, -SLIT / 2.0, -1.0)))
    for z in SCREW_Z:
        s = s.cut(cyl_y(CLR_D, sx, z, -BOSS_Y - 1.0, BOSS_Y + 1.0))
        s = s.cut(cyl_y(CB_D, sx, z, SEAT_Y, BOSS_Y + 5.0))
        s = s.cut(hex_y(NUT_AF, sx, z, -BOSS_Y - 5.0, -SEAT_Y))
    return s.removeSplitter(), br, orr, sx


def hardware(sx):
    hw = []
    for z in SCREW_Z:
        hw.append(cyl_y(SHANK_D, sx, z, SEAT_Y - SCREW_L, SEAT_Y))
        hw.append(cyl_y(HEAD_D, sx, z, SEAT_Y, SEAT_Y + HEAD_K))
        hw.append(hex_y(NUT_S, sx, z, -SEAT_Y - NUT_M, -SEAT_Y))
    return hw


def measure(s, tube_od, sx):
    cyl = [f for f in s.Faces if type(f.Surface).__name__ == "Cylinder" and abs(f.Surface.Axis.z) > 0.999]
    bore_d = 2.0 * min(f.Surface.Radius for f in cyl)
    od = 2.0 * max(f.Surface.Radius for f in cyl)
    ys = [f for f in s.Faces if type(f.Surface).__name__ == "Plane" and abs(abs(f.normalAt(0, 0).y) - 1.0) < 1e-9 and abs(f.CenterOfMass.y) < 5.0]
    gap = min(f.CenterOfMass.y for f in ys if f.CenterOfMass.y > 0) - max(f.CenterOfMass.y for f in ys if f.CenterOfMass.y < 0)
    ref = [f for f in s.Faces if type(f.Surface).__name__ == "Plane" and abs(f.CenterOfMass.z) < 1e-6]
    ref_ang = max(math.degrees(f.normalAt(0, 0).getAngle(V(0, 0, -1))) for f in ref)
    clash = sum(s.common(h).Volume for h in hardware(sx))
    shank_to_bore = sx - SHANK_D / 2.0 - (tube_od + BORE_OVER) / 2.0
    tip_past = -(SEAT_Y - SCREW_L) - SEAT_Y - NUT_M
    return bore_d, od, gap, len(ref), ref_ang, clash, shank_to_bore, tip_past


def build(name, body_name, tube_od):
    s, br, orr, sx = jig_shape(tube_od)
    doc = App.newDocument(body_name)
    base = doc.addObject("Part::Feature", body_name + "Solid")
    base.Shape = s
    b = doc.addObject("PartDesign::Body", body_name)
    b.BaseFeature = base
    base.Visibility = False
    doc.recompute()
    bore_d, od, gap, nref, ref_ang, clash, s2b, tip = measure(b.Shape, tube_od, sx)
    bb = b.Shape.BoundBox
    ok = (b.Shape.isValid() and len(b.Shape.Solids) == 1 and abs(bore_d - (tube_od + BORE_OVER)) < 1e-6 and abs(gap - SLIT) < 1e-6
          and nref >= 1 and ref_ang < 1e-6 and clash < 1e-3 and s2b > 0 and abs(bb.ZLength - H) < 1e-6 and max(bb.XLength, bb.YLength) <= 300.0)
    fc, st = os.path.join(ROOT, name + ".FCStd"), os.path.join(ROOT, name + ".step")
    doc.saveAs(fc)
    Part.export([b], st)
    chk = Part.Shape()
    chk.read(st)
    ok = ok and abs(chk.Volume - b.Shape.Volume) < 1e-3 * b.Shape.Volume
    print(f"{'CUT_JIG_OK' if ok else 'CUT_JIG_FAIL'} {name}: tube_od {tube_od} bore_d {bore_d:.3f} ring_od {od:.3f} wall {orr - br:.2f} height {bb.ZLength:.2f} "
          f"slit_gap {gap:.3f} screw_x {sx:.2f} shank_to_bore {s2b:.2f} hw_overlap {clash:.2e} tip_past_nut {tip:.1f} ref_faces {nref} ref_tilt_deg {ref_ang:.2e} "
          f"bbox {bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f} vol {b.Shape.Volume:.0f} mass_PLA {b.Shape.Volume * 1.24e-6:.3f} kg step_vol {chk.Volume:.0f} "
          f"-> {fc} ; {st}", flush=True)
    App.closeDocument(doc.Name)


for n, bn, od in JIGS:
    build(n, bn, od)
