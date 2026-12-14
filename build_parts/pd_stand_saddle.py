"""stand_saddle_plus and stand_saddle_minus (Detail 12.7 lane 6): printed PLA halves that hold the stand receiver, moved off Quinn's T brackets (t_joint_0 / _1,
root 8020_bracket_v2_good.step: stem leg x 30..39 from y -10.5, hypotenuse y = x - 47.42, MEASURED on parts_cache/step8/t_joint.FCStd).
Per half (+x; the -x half is the mirror, no key peg), jig frame, keys jig2.stand.saddle and saddle.*:
  Cheek     8 thick on the stem side face, y -78..-12.5 (2.0 south of the bracket leg end), z_S 26..79.5; 3 x D6.6 on the lower slot z_S 36.05 (M6 x 16 + washer into roll-in T-nuts).
  Tray      hollow plan lobe from the cheek out to the tower, z_S 44..79.5 (1.55 under the receiver plinth), edge B-C on y = x - 50.5 (2.18 off the bracket hypotenuse),
            r 5 / r 10 plan arcs, pocketed from below to 6 walls and a 7.5 roof; the key peg (saddle.peg) stands on its wall.
  Tower     unchanged from DN 63 (aa): side walls, guide floor, roof, inner arc r 98.3 to the plinth, M4 roof slot, detent bump; the bar (saddle_bar) runs in it.
  Fillets   r 5 cheek-tray junction, r 1 edge breaks (tower top, tray underside, vertical corners).
Print: cheek inner face (x = 30) on the bed, 85.5 tall, bar channel vertical. Run: STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_stand_saddle.py (sentinels STEP8_PD_OK, DRIVE2_RECORD_OK)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.join(os.getcwd(), "build_parts")
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import drive2 as D  # noqa: E402

pd, C6, L = D.pd, D.C6, D.L
IDS = ["stand_saddle_plus", "stand_saddle_minus"]


def rect(u0, u1, v0, v1):
    import Part
    return Part.Face(Part.makePolygon([pd.V(u0, v0, 0), pd.V(u1, v0, 0), pd.V(u1, v1, 0), pd.V(u0, v1, 0), pd.V(u0, v0, 0)]))


def breaks(bd, label, r, pred, maxn=60):
    """r edge breaks one edge per PartDesign Fillet: candidates re-picked on the tip after each landing (edges touching an r fillet face skipped);
    an edge whose fillet fails is logged by Build.fillet and left sharp. Returns the count landed."""
    import Part  # noqa: F401
    failed, k = [], 0
    for _ in range(maxn):
        sh = bd.b.Tip.Shape
        cand = None
        for e in sh.Edges:
            if not pred(e):
                continue
            c = e.BoundBox.Center
            if any((c - f).Length < 1e-3 for f in failed):
                continue
            adj = sh.ancestorsOfType(e, Part.Face)
            if any(abs(getattr(f.Surface, "Radius", getattr(f.Surface, "MinorRadius", -1.0)) - r) < 1e-6 for f in adj):
                continue
            cand = c
            break
        if cand is None:
            break
        if bd.fillet(f"{label} {k + len(failed)}", r, lambda e, c=cand: (e.BoundBox.Center - c).Length < 1e-3):
            k += 1
        else:
            failed.append(cand)
    return k


def build(pb, iid, s, p):
    import Part
    g = lambda k: D.g(p, k)
    st = g("jig2.stand.saddle")
    ins = D.Inst(pb, iid)
    bd = ins.bd
    cx0, cx1, cy0, cy1, cz0, cz1 = st["cheek"]
    tz0, tz1 = st["tray_z"]
    # cheek: YZ sketch (local y, z), pad +x from the inner face (+x half) or from the outer face (-x half)
    xs = cx0 if s > 0 else -cx1
    bd.pad("Cheek", "CheekProfile", "YZ", pd.off(0, 0, xs), rect(cy0, cy1, cz0, cz1), cx1 - cx0, "Cheek on the stem side face (y, z), south of the bracket leg.")
    pts = [(s * x, y) for x, y in st["tray_plan"]]
    tray = Part.Face(C6.fillet_wire_xy(pts, st["tray_radii"]))
    bd.pad("Tray", "TrayOutline", "XY", D.xy(tz0), tray, tz1 - tz0, "Tray plan (x, y), clear of the bracket hypotenuse; r 5 / r 10 plan arcs.")
    inner = Part.Face(tray.OuterWire.makeOffset2D(-st["tray_wall"], 0, False, False, False))
    zr = tz1 - st["tray_roof"]
    bd.pocket("TrayPocket", "TrayPocketOutline", "XY", D.xy(zr), inner, zr - tz0, "Tray hollow from below: 6 walls, 7.5 roof.")
    bz, bdia = g("saddle.bolt_z"), g("saddle.bolt_hole_d")
    x_in = cx0 if s > 0 else -cx1
    bd.boolean("BoltHoles", [Part.makeCylinder(bdia / 2, cx1 - cx0 + 2.0, pd.V(x_in - 1.0, y, bz), pd.V(1, 0, 0)) for y in st["bolt_y"]])
    w0, w1 = g("saddle.wall_y")
    tx0, tx1, twz0, twz1 = g("saddle.tower")
    xa, xb = sorted((s * tx0, s * tx1))
    walls = Part.makeCompound([rect(xa, xb, w0, w1), rect(xa, xb, -w1, -w0)])
    bd.pad("Walls", "WallsPlan", "XY", D.xy(twz0), walls, twz1 - twz0, "Tower side walls, |y| 6.9..12.9.")
    fz0, fz1 = g("saddle.floor_z")
    gz0, gz1 = g("saddle.guide_z")
    bd.pad("GuideFloor", "GuideFloorPlan", "XY", D.xy(fz0), rect(xa, xb, -w1, w1), fz1 - fz0, "Bar guide floor.")
    bd.pad("Roof", "RoofPlan", "XY", D.xy(gz1), rect(xa, xb, -w1, w1), twz1 - gz1, "Bar guide roof.")
    ztop = twz1 + 0.5
    arc = Part.Face(Part.Wire(Part.makeCircle(g("saddle.arc_r"), pd.V(0, 0, 0))))
    bd.pocket("ArcCut", "ArcCircle", "XY", D.xy(ztop), arc, ztop - tz1, "Tower inner faces on the plinth arc r 98.3; everything inside it ends at z_S 79.5.")
    sx0, sx1, sy0, sy1, sz0, sz1 = g("saddle.slot")
    xa2, xb2 = sorted((s * sx0, s * sx1))
    bd.pocket("ScrewSlot", "ScrewSlotPlan", "XY", D.xy(sz1), rect(xa2, xb2, sy0, sy1), sz1 - sz0, "Roof slot for the M4 retaining screw.")
    bx, by, bdd, bh = g("saddle.detent_bump")
    bd.pad("DetentBump", "DetentBumpPlan", "XY", D.xy(gz0), D.circles([(s * bx, by, bdd)]), bh, "Detent bump on the guide floor.")
    if s > 0:
        px, py, pdia, pz0, pz1 = g("saddle.peg")
        bd.pad("KeyPeg", "KeyPegPlan", "XY", D.xy(pz0), D.circles([(px, py, pdia)]), pz1 - pz0, "Key peg into the receiver flange key hole.")
    ax = lambda e: (abs(e.BoundBox.XMin), abs(e.BoundBox.XMax))
    flat = lambda e, a: getattr(e.BoundBox, a) < 1e-3
    bd.fillet("Cheek junction", 5.0, lambda e: flat(e, "XLength") and flat(e, "ZLength") and abs(abs(e.BoundBox.XMin) - cx1) < 1e-3
              and abs(e.BoundBox.ZMin - tz0) < 1e-3)
    zl = lambda e, z: flat(e, "ZLength") and abs(e.BoundBox.ZMin - z) < 1e-3
    on = lambda e, w, z: e.distToShape(w.translated(pd.V(0, 0, z)))[0] < 1e-3
    in_slot = lambda e: abs(e.BoundBox.YMax) < 2.3 and abs(e.BoundBox.YMin) < 2.3
    bd.fillet("Tray outline breaks", 1.0, lambda e: zl(e, tz0) and min(ax(e)) > cx1 + 5.5 and not on(e, inner.OuterWire, tz0))
    corners = [(cx1, cy0), (tx1, w1), (tx1, -w1), (cx0, cy0), (cx0, cy1)]
    breaks(bd, "Corner break", 1.0, lambda e: flat(e, "XLength") and flat(e, "YLength") and e.BoundBox.ZLength > 1.0
           and any(abs(abs(e.BoundBox.XMin) - a) < 1e-3 and abs(e.BoundBox.YMin - b) < 1e-3 for a, b in corners))
    bd.fillet("Tower top breaks", 1.0, lambda e: zl(e, twz1) and not in_slot(e) and e.Curve.__class__.__name__ == "Line")
    bd.fillet("Cheek bottom break", 1.0, lambda e: flat(e, "XLength") and flat(e, "ZLength") and abs(abs(e.BoundBox.XMin) - cx1) < 1e-3
              and abs(e.BoundBox.ZMin - cz0) < 1e-3)
    return ins


def main():
    p = D.params()
    pb = D.new_build("stand_saddle", IDS)
    insts = {}
    with D.B.dup_labels():
        for iid, s in (("stand_saddle_plus", 1.0), ("stand_saddle_minus", -1.0)):
            insts[iid] = build(pb, iid, s, p)
        D.finish(pb, insts, {i: 0.0 for i in IDS})
    old = json.loads((pd.PART_DIR / "stand_saddle.json").read_text(encoding="utf-8"))
    D.write_record("stand_saddle", {
        "module": "build_parts/pd_stand_saddle.py", "make": "printed PLA, one half per stem side face, minus half = mirror print", "material": "printed",
        "print": "cheek inner face (x = 30) on the bed, bar channel vertical, 85.5 tall",
        "print_placement": {i: [[[0, 1, 0], -90.0 if i.endswith("plus") else 90.0]] for i in IDS}, "record": old.get("record", {}),
        "features": ["cheek 8 thick on the stem side face y -78..-12.5, 2.0 south of the T bracket leg end; 3 x D6.6 on the lower slot z_S 36.05 (M6 x 16 + ISO 7092 small washer OD 11 into roll-in T-nuts)",
                     "hollow tray z_S 44..79.5 from the cheek to the tower, edge on y = x - 50.5 (2.18 off the bracket hypotenuse), 6 walls, 7.5 roof, r 5 / r 10 plan arcs",
                     "tower with side walls, guide floor and roof; inner faces follow the plinth arc r 98.3", "13.8 wide bar guide z 95.1 to 103.0",
                     "roof slot for the M4 retaining screw", "detent bump on the guide floor", "key peg D5 on the +x half only, on the tray wall",
                     "r 5 cheek-tray junction, r 1 edge breaks"]}, IDS)


pd.run(main)
