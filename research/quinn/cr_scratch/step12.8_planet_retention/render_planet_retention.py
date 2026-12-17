"""PSRU planet retention diagram: half sections of the te_ part solids (parts_cache/topend, z_F placements) through one input pin (theta 90, r 80),
one output pin (theta 30, r 60) and one carrier post (theta 90, r 80); labels, leaders and dimensions as FreeCAD objects; GUI saveImage.
Run: freecad.exe research/quinn/cr_scratch/step12.8_planet_retention/render_planet_retention.py   Sentinel PR_RENDER_OK / PR_RENDER_FAIL in render_log.txt."""
import os, math, traceback
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig/"
PC = ROOT + "parts_cache/topend/"
OUT = ROOT + "output/renders/"
os.makedirs(OUT, exist_ok=True)
LOG = open(ROOT + "research/quinn/cr_scratch/step12.8_planet_retention/render_log.txt", "w")
def log(s): LOG.write(s + "\n"); LOG.flush()
try:
    import FreeCAD as App, FreeCADGui as Gui, Part
    V = App.Vector
    docs = {}
    def src(f, n):
        if f not in docs: docs[f] = App.openDocument(PC + f + ".FCStd")
        return docs[f].getObject(n).Shape.copy()
    def secfaces(sh, th, z0, z1, u0=0.0, u1=116.0):
        s2 = sh.copy(); s2.rotate(V(0, 0, 0), V(0, 0, 1), -th)
        c = s2.common(Part.makeBox(u1 - u0, 60, z1 - z0, V(u0, 0, z0)))
        return [f for f in c.Faces if abs(f.BoundBox.YMax) < 1e-3 and abs(f.BoundBox.YMin) < 1e-3]
    STEEL, PLA, CFPC, PTFE, BRONZE, SCREW = (0.60, 0.62, 0.66), (0.80, 0.86, 0.95), (0.36, 0.36, 0.40), (0.70, 1.0, 0.75), (0.85, 0.65, 0.35), (0.20, 0.20, 0.22)
    SUN, RING = (0.72, 0.62, 0.82), (0.93, 0.88, 0.72)
    r = App.newDocument("psru_planet_retention"); gd = Gui.getDocument(r.Name)
    cnt = [0]
    def add(shape, color=None, lc=(0, 0, 0), lw=1.6, y=0.0):
        cnt[0] += 1
        o = r.addObject("Part::Feature", "o%d" % cnt[0]); s = shape.copy(); s.translate(V(0, y, 0)); o.Shape = s
        vo = o.ViewObject
        if color is not None: vo.ShapeColor = color
        vo.LineColor = lc; vo.LineWidth = lw; vo.PointSize = 1
        return o
    def place(fs, ox, oz):
        out = []
        for f in fs:
            g = f.copy(); g.translate(V(ox, 0, oz)); out.append(g)
        return out
    def section(f, n, th, z0, z1, ox, oz, color, y=0.0, u0=0.0, u1=116.0, shape=None):
        sh = shape if shape is not None else src(f, n)
        fs = secfaces(sh, th, z0, z1, u0, u1)
        log("%s th %s faces %d" % (n, th, len(fs)))
        for g in place(fs, ox, oz): add(g, color, y=y)
        return len(fs)
    def line(p, q, lw=1.0, col=(0, 0, 0)):
        add(Part.makeLine(V(p[0], -1, p[1]), V(q[0], -1, q[1])), lc=col, lw=lw)
    def dot(p, rad=0.5):
        add(Part.Face(Part.Wire(Part.makeCircle(rad, V(p[0], -1.1, p[1]), V(0, -1, 0)))), (0, 0, 0), lw=1)
    FONT = "C:/Windows/Fonts/arial.ttf"
    TXT = []
    def text(p, s, size=2.2, just="Left", bold=False):
        lines = s.split("\n")
        for i, ln in enumerate(lines):
            if not ln.strip(): continue
            faces = []
            for ch in Part.makeWireString(ln, FONT, size, 0):
                ws = [w for w in ch if w.isClosed()]
                if not ws: continue
                try: faces.append(Part.makeFace(ws, "Part::FaceMakerBullseye"))
                except Exception: pass
            if not faces: continue
            comp = Part.makeCompound(faces)
            bb = comp.BoundBox
            dx = -bb.XMax if just == "Right" else 0.0
            # wirestring lies in XY; map to XZ facing -Y
            comp.rotate(V(0, 0, 0), V(1, 0, 0), 90)
            comp.translate(V(p[0] + dx, -1.5, p[1] - i * size * 1.3))
            add(comp, (0, 0, 0), lc=(0, 0, 0), lw=0.5)
    def label(pt, tp, s, ox, oz):
        P = (pt[0] + ox, pt[1] + oz); T = (tp[0] + ox, tp[1] + oz)
        dot(P); line(P, T, 0.9)
        text((T[0] + (0.8 if T[0] >= P[0] else -0.8), T[1] - 0.8), s, just=("Left" if T[0] >= P[0] else "Right"))
    def arrow(tip, d):
        # filled triangle at tip pointing along d (+1 up, -1 down)
        a = 0.6; L = 1.8
        pts = [V(tip[0], -1.1, tip[1]), V(tip[0] - a, -1.1, tip[1] - d * L), V(tip[0] + a, -1.1, tip[1] - d * L)]
        add(Part.Face(Part.makePolygon(pts + [pts[0]])), (0, 0, 0), lw=1)
    def vdim(x, za, zb, s, ox, oz, ext_from=None, tx=None, tz=None):
        X = x + ox; A = za + oz; B = zb + oz
        line((X, A), (X, B), 0.9)
        arrow((X, B), 1); arrow((X, A), -1)
        if ext_from is not None:
            for z in (A, B): line((ext_from + ox - 0.5, z), (X - 1.5, z), 0.5, (0.45, 0.45, 0.45))
        text(((tx if tx is not None else x - 1.0) + ox, (tz if tz is not None else (za + zb) / 2 - 0.8) + oz), s, just="Right")
    # ---------------- View A: input stage, plane theta 90 ----------------
    oxA, ozA = 0.0, 40.0; zA = (-66.0, -10.0)
    section("te_spider_in", "te_spider_in", 90, *zA, oxA, ozA, PLA)
    section("te_planet_pin_in", "te_planet_pin_in_a", 90, *zA, oxA, ozA, STEEL)
    section("te_planet_in", "te_planet_in_090", 90, *zA, oxA, ozA, CFPC)
    section("te_thrust_washer", "te_thrust_washer_in_hi_a", 90, *zA, oxA, ozA, PTFE)
    section("te_thrust_washer", "te_thrust_washer_in_lo_a", 90, *zA, oxA, ozA, PTFE)
    section("te_retainer_in", "te_retainer_in_a", 90, *zA, oxA, ozA, STEEL)
    m4 = src("te_fastener_heads", "te_head_retainer_in_a").fuse(Part.makeCylinder(2.0, 10.0, V(0, 80, -59.4)))
    section(None, "M4x10", 90, *zA, oxA, ozA, SCREW, y=-0.3, shape=m4)
    section("te_sun_bushing_upper", "te_sun_bushing_upper", 90, *zA, oxA, ozA, BRONZE)
    section("te_ptfe_washer", "te_ptfe_washer_sun_upper", 90, *zA, oxA, ozA, PTFE)
    section("te_sun_shaft", "te_sun_shaft", 90, *zA, oxA, ozA, SUN)
    section("te_ring_in", "te_ring_in", 90, *zA, oxA, ozA, RING)
    line((oxA, zA[0] + ozA - 2), (oxA, zA[1] + ozA + 2), 0.6, (0.3, 0.3, 0.3)); text((oxA + 1, zA[1] + ozA + 0.5), "jig axis", 1.8)
    line((80 + oxA, zA[0] + ozA - 2), (80 + oxA, -14.2 + ozA + 3), 0.5, (0.3, 0.3, 0.3)); text((80.8 + oxA, -14.2 + ozA + 1.6), "pin axis r 80, theta 90", 1.8)
    text((oxA - 60, 46.5), "VIEW A   INPUT stage: cantilever pin, screw-on retainer", 3.2)
    text((oxA - 60, 42.8), "half section, plane through jig axis and input pin (a), theta 90, r 80; z_F, aft up", 1.9)
    A = lambda pt, tp, s: label(pt, tp, s, oxA, ozA)
    A((93, -20), (122, -16), "te_spider_in  PLA disc D192 x 12")
    A((93, -26.7), (122, -22.5), "PTFE thrust washer, upper  OD30 / ID16 x 1.0")
    A((92, -33), (122, -29), "te_planet_in  20T CF-PC, bore 16.3 (0.5 lead-ins)")
    A((85, -40), (122, -35.5), "te_planet_pin_in  D16 x 40  ISO 2338 m6, steel")
    A((106, -48), (122, -42), "te_ring_in  100T PLA")
    A((80, -48.4), (122, -48.5), "M4 tap 10 deep in pin end (drill 3.3)")
    A((90, -56.7), (122, -55), "PTFE thrust washer, lower  OD22 / ID16 x 1.0")
    A((89, -58.4), (122, -61), "te_retainer_in  steel D22 x 2, hole 4.5")
    A((83, -62), (122, -66.5), "M4 x 10  ISO 4762, 8 into the pin")
    A((18, -16), (10, -3.5), "te_sun_bushing_upper  bronze flange bushing")
    A((61, -46), (24, -70.0), "te_sun_shaft  input sun 60T")
    A((82, -23), (122, -10.5), "pin pressed up into blind hole, 8.8 deep")
    # dims, left of the axis; extension lines from the pin flank u 72
    vdim(-6, -27.2, -26.2, "1.0", oxA, ozA, 58.6, tz=-26.0)
    vdim(-6, -56.2, -27.2, "planet 29.0", oxA, ozA, 58.6)
    vdim(-6, -57.2, -56.2, "1.0", oxA, ozA, 58.6, tz=-55.6)
    vdim(-6, -57.4, -57.2, "0.2 float", oxA, ozA, 69, tx=-9, tz=-57.6)
    vdim(-6, -59.4, -57.4, "2.0", oxA, ozA, 69, tz=-60.6)
    vdim(-22, -26.2, -17.4, "8.8 in spider", oxA, ozA, 72)
    vdim(-22, -57.4, -26.2, "31.2 free", oxA, ozA, 72)
    vdim(-22, -17.4, -14.2, "3.2 skin", oxA, ozA, 72, tz=-14.5)
    vdim(-44, -57.4, -17.4, "pin 40", oxA, ozA, 72)
    vdim(-44, -57.4, -47.4, "tap 10", oxA, ozA, None, tx=-46, tz=-51.5)
    text((oxA - 60, -34.5), "Axial stack (z_F): spider underside -26.2 | washer 1.0 | planet 29.0 |\nwasher 1.0 | 0.2 end float | retainer 2.0 on pin end -57.4 | M4 head 4.0", 1.8)
    # ---------------- View B: output stage, plane theta 30 ----------------
    oxB, ozB = 295.0, 90.0; zB = (-116.0, -62.0)
    section("te_spider_out", "te_spider_out", 30, *zB, oxB, ozB, PLA)
    section("te_planet_pin_out", "te_planet_pin_out_a", 30, *zB, oxB, ozB, STEEL)
    section("te_planet_out", "te_planet_out_030", 30, *zB, oxB, ozB, CFPC)
    section("te_thrust_washer", "te_thrust_washer_out_lo_a", 30, *zB, oxB, ozB, PTFE)
    section("te_thrust_washer", "te_thrust_washer_out_hi_a", 30, *zB, oxB, ozB, PTFE)
    section("te_carrier_out_top", "te_carrier_out_top", 30, *zB, oxB, ozB, PLA)
    section("te_ring_out", "te_ring_out", 30, *zB, oxB, ozB, RING)
    section("te_sun_shaft", "te_sun_shaft", 30, *zB, oxB, ozB, SUN)
    line((oxB, zB[0] + ozB - 2), (oxB, zB[1] + ozB + 2), 0.6, (0.3, 0.3, 0.3)); text((oxB + 1, zB[1] + ozB + 0.5), "jig axis", 1.8)
    line((60 + oxB, zB[0] + ozB - 1), (60 + oxB, -66.1 + ozB + 3), 0.5, (0.3, 0.3, 0.3)); text((60.8 + oxB, -66.1 + ozB + 1.6), "pin axis r 60, theta 30", 1.8)
    text((oxB - 70, 46.5), "VIEW B   OUTPUT stage: pin captured between spider and carrier ring", 3.2)
    text((oxB - 70, 42.8), "half section, plane through jig axis and output pin (a), theta 30, r 60; spider spigot below z_F -116 not shown", 1.9)
    B = lambda pt, tp, s: label(pt, tp, s, oxB, ozB)
    B((85, -68.6), (118, -64), "te_carrier_out_top  PLA ring r30-92 x 5, caps pin top")
    B((72, -71.8), (118, -69.5), "PTFE thrust washer, upper  OD28 / ID20 x 1.0")
    B((105, -80), (118, -75), "te_ring_out  100T PLA")
    B((66, -86), (118, -80.5), "te_planet_pin_out  D20 x 45  ISO 8734 hardened")
    B((85, -95), (118, -86), "te_planet_out  40T CF-PC, bore 20.3 (0.5 lead-ins)")
    B((77, -101.8), (118, -93), "PTFE thrust washer, lower  OD40 / ID20 x 1.0")
    B((75, -108), (118, -99), "te_spider_out  PLA disc D168 x 12")
    B((60, -106.7), (118, -105), "pin pressed down into blind hole, 8.8 deep")
    B((22, -80), (8, -57.5), "te_sun_shaft  output sun 20T")
    vdim(-6, -71.3, -71.1, "0.2 float", oxB, ozB, 46, tx=-9, tz=-70.4)
    vdim(-6, -72.3, -71.3, "1.0", oxB, ozB, 46, tz=-74.9)
    vdim(-6, -101.3, -72.3, "planet 29.0", oxB, ozB, 18.8)
    vdim(-6, -102.3, -101.3, "1.0", oxB, ozB, 40, tz=-103.5)
    vdim(-30, -111.1, -102.3, "8.8 in spider", oxB, ozB, 50, tx=-37)
    vdim(-30, -114.3, -111.1, "3.2 floor", oxB, ozB, 50, tx=-37, tz=-114.0)
    vdim(-30, -71.1, -66.1, "5.0 in carrier", oxB, ozB, 50, tx=-37)
    vdim(-55, -111.1, -66.1, "pin 45", oxB, ozB, 50)
    text((oxB - 70, -34.5), "Axial stack (z_F): spider top -102.3 | washer 1.0 | planet 29.0 | washer 1.0 |\n0.2 end float | carrier ring -71.1 to -66.1, pin top flush -66.1", 1.8)
    # ---------------- View C: carrier post, plane theta 90 ----------------
    oxC, ozC = 255.0, 18.0; zC = (-116.0, -62.0); uC = (64.0, 96.0)
    section("te_spider_out", "te_spider_out", 90, *zC, oxC - 0.0, ozC, PLA, u0=uC[0], u1=uC[1])
    section("te_carrier_out_top", "te_carrier_out_top", 90, *zC, oxC, ozC, PLA, u0=uC[0], u1=uC[1])
    m5 = src("te_fastener_heads", "te_head_carrier_090").fuse(Part.makeCylinder(2.5, 45.0, V(0, 80, -111.1)))
    section(None, "M5x45", 90, *zC, oxC, ozC, SCREW, y=-0.3, u0=uC[0], u1=uC[1], shape=m5)
    section("te_fastener_heads", "te_nut_carrier_090", 90, *zC, oxC, ozC, STEEL, y=-0.2, u0=uC[0], u1=uC[1])
    oxC2 = oxC  # u maps to X = u + oxC
    line((80 + oxC, -114 + ozC), (80 + oxC, -63 + ozC), 0.5, (0.3, 0.3, 0.3))
    text((oxC + 30, -41.0), "VIEW B-2   carrier clamp at a post, theta 90, r 80", 2.6)
    C = lambda pt, tp, s: label(pt, tp, s, oxC, ozC)
    C((80, -67.3), (104, -64), "M5 x 45  ISO 10642 countersunk, head flush -66.1")
    C((90, -68.6), (104, -69.5), "te_carrier_out_top  csk D10.4 x 90, hole 5.5")
    C((86.5, -90), (104, -84), "post D16, integral with te_spider_out")
    C((82, -107.3), (104, -102), "M5 nut ISO 4032 in pocket 8.2 x 4.9, open to the OD")
    C((90, -112), (104, -110), "te_spider_out rim")
    vdim(70, -111.1, -66.1, "M5 x 45", oxC, ozC, 77.5, tx=68)
    vdim(62, -109.75, -104.85, "pocket 4.9", oxC, ozC, 75.4, tx=60)
    r.recompute(); Gui.updateGui()
    # legend
    lx, lz = -60.0, -45.0
    for i, (nm, col) in enumerate([("steel (pins, retainer)", STEEL), ("PLA print", PLA), ("CF-PC print (gears)", CFPC), ("PTFE sheet washers", PTFE), ("bronze bushing", BRONZE), ("ISO screw / nut", SCREW), ("sun shaft CF-PC (context)", SUN), ("ring gear PLA (context)", RING)]):
        x = lx + (i % 4) * 62; z = lz - (i // 4) * 6
        add(Part.Face(Part.makePolygon([V(x, 0, z), V(x + 5, 0, z), V(x + 5, 0, z + 3), V(x, 0, z + 3), V(x, 0, z)])), col)
        text((x + 6.5, z + 0.4), nm, 2.0)
    text((lx, -61.5), "Sections cut from parts_cache/topend te_* solids at their z_F placements; screw shanks drawn from te_fast lengths (heads and nut from te_fastener_heads).", 1.8)
    text((lx, -64.5), "PTFE washer thickness 1.0 is the modelled value; sheet thickness not on file (params te_psru.thrust_washers ASSUMED).", 1.8)
    r.recompute(); Gui.updateGui()
    v = gd.ActiveView
    v.setCameraType("Orthographic"); v.viewFront(); Gui.updateGui(); v.fitAll(); Gui.updateGui()
    bb = App.BoundBox()
    for o in r.Objects: bb.add(o.Shape.BoundBox)
    W, H = 5200, int(5200 * (bb.ZLength + 8) * 1.2 / ((bb.XLength + 8) * 1.2))
    import re
    cs = v.getCamera(); log(cs)
    cs = re.sub(r"position\s+[-\deE.+]+\s+[-\deE.+]+\s+[-\deE.+]+", "position %f %f %f" % (bb.Center.x, bb.YMin - 300, bb.Center.z), cs)
    cs = re.sub(r"orientation\s+[-\deE.+]+\s+[-\deE.+]+\s+[-\deE.+]+\s+[-\deE.+]+", "orientation 1 0 0 1.5707963", cs)
    cs = re.sub(r"height\s+[-\deE.+]+", "height %f" % ((bb.ZLength + 8) * 1.2), cs)
    cs = re.sub(r"nearDistance\s+[-\deE.+]+", "nearDistance 1", cs); cs = re.sub(r"farDistance\s+[-\deE.+]+", "farDistance 2000", cs)
    v.setCamera(cs)
    Gui.updateGui()
    tmp = OUT + "_pr_full.png"
    v.saveImage(tmp, W, H, "White")
    from PySide import QtGui
    img = QtGui.QImage(tmp); w, h = img.width(), img.height(); xs, ys = [], []; log("raw %d x %d" % (w, h))
    for yy in range(0, h, 3):
        for xx in range(0, w, 3):
            if img.pixel(xx, yy) & 0xFFFFFF != 0xFFFFFF: xs.append(xx); ys.append(yy)
    x0, x1, y0, y1 = max(min(xs) - 50, 0), min(max(xs) + 50, w), max(min(ys) - 50, 0), min(max(ys) + 50, h)
    img.copy(x0, y0, x1 - x0, y1 - y0).save(OUT + "psru_planet_retention.png"); os.remove(tmp)
    log("saved %d x %d" % (x1 - x0, y1 - y0))
    r.saveAs(ROOT + "research/quinn/cr_scratch/step12.8_planet_retention/psru_planet_retention_sections.FCStd")
    log("PR_RENDER_OK")
except Exception:
    log(traceback.format_exc()); log("PR_RENDER_FAIL")
LOG.close()
os._exit(0)
