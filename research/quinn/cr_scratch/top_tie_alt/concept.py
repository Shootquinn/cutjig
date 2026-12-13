"""Top tie alt concept: ring plan on the guide-cap tops. Shared by measure.py (freecadcmd) and render.py (GUI)."""
import math
import FreeCAD as App
import Part

Z0, T, RIB_W, RIB_D = 1949.71, 15.0, 6.0, 30.0      # plate on the cap top, plate thickness, outer rib
R_IN, R_OUT = 230.0, 300.0                          # cap arc band
SLOT_U, SLOT_V = 46.0, 357.83                       # slot round the lobe: support box |u| 36 + 10, motor v 347.83 + 10
BR_U, BR_V = 86.0, 397.83                           # bridge outer: band 40
TOWERS = (30.0, 150.0, 270.0)
LOBES = (90.0, 210.0, 330.0)
CAP_HOLES = [(255.0, -15.0), (255.0, 15.0), (276.0, -15.0), (276.0, 15.0)]   # s, t (top_guide record)


def rot(sh, deg):
    s = sh.copy(); s.rotate(App.Vector(), App.Vector(0, 0, 1), deg); return s


def lobe_rect(u0, u1, v0, v1, az, h=1.0):
    # lobe frame: v radial along az, u tangential; build at az 0 (x = v, y = u), rotate
    b = Part.makeBox(v1 - v0, u1 - u0, h, App.Vector(v0, u0, 0))
    return rot(b, az)


def plan_solid(h=1.0):
    disc = lambda r: Part.makeCylinder(r, h)
    outer = disc(R_OUT)
    for az in LOBES:
        outer = outer.fuse(lobe_rect(-BR_U, BR_U, 0.0, BR_V, az, h))
    pl = outer.cut(disc(R_IN))
    for az in LOBES:
        pl = pl.cut(lobe_rect(-SLOT_U, SLOT_U, -1.0, SLOT_V, az, h))
    return outer.removeSplitter(), pl.removeSplitter()


def sector(a0, a1, h, z):
    r = 1000.0
    pts = [App.Vector(0, 0, 0)] + [App.Vector(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), 0) for a in (a0, (a0 + a1) / 2, a1)]
    w = Part.makePolygon(pts + [pts[0]])
    f = Part.Face(w)
    s = f.extrude(App.Vector(0, 0, h)); s.translate(App.Vector(0, 0, z)); return s


def build():
    outer, pl = plan_solid(T)
    pl.translate(App.Vector(0, 0, Z0))
    # rib: band RIB_W inside the outer boundary, below the plate
    top_face = [f for f in outer.Faces if abs(f.CenterOfMass.z - T) < 1e-6 and abs(f.normalAt(0, 0).z) > 0.99][0]
    off = top_face.makeOffset2D(-RIB_W)
    band = Part.Face(top_face.OuterWire).cut(Part.Face(off.OuterWire) if hasattr(off, 'OuterWire') else off)
    rib = band.extrude(App.Vector(0, 0, RIB_D))
    rib.translate(App.Vector(0, 0, Z0 - T - RIB_D))
    ring = pl.fuse(rib).removeSplitter()
    holes = []
    for az in TOWERS:
        for s, t in CAP_HOLES:
            c = Part.makeCylinder(3.3, T + 2, App.Vector(s, t, Z0 - 1))
            holes.append(rot(c, az))
    for h in holes:
        ring = ring.cut(h)
    segs = {}
    for az in TOWERS:
        segs[f"tie_cap_{int(az):03d}"] = ring.common(sector(az - 30, az + 30, 400, 1800)).removeSplitter()
    for az in LOBES:
        segs[f"tie_bridge_{int(az):03d}"] = ring.common(sector(az - 30, az + 30, 400, 1800)).removeSplitter()
    return ring, segs, pl


def plan_prism(z0=1000.0, h=1200.0):
    """ring plan (plate + rib footprint) as a tall prism: its gap to a vertically moving part at one pose is the plan gap at every pose."""
    outer, pl = plan_solid(h)
    pl.translate(App.Vector(0, 0, z0))
    return pl
