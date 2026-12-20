"""Motor wiring schematic for the core cutter test jig, drawn from release/electrical.md.
Draft 2D geometry on an A3 landscape sheet (mm). PNG: 3D-view saveImage. PDF: Draft SVG export used as the TechDraw page template.
Run: freecad.exe build_wiring_schematic.py. Sentinel SCHEMATIC_OK in build_log.txt."""
import os, sys, traceback
ROOT = "C:/Users/Quinn Morley/OneDrive/PROJECTS/CC/cutjig"
OUT = ROOT + "/output/electrical/"
LOG = open(OUT + "build_log.txt", "w")
def log(s): LOG.write(s + "\n"); LOG.flush()

try:
    import FreeCAD as App, FreeCADGui as Gui, Draft
    V = App.Vector
    doc = App.newDocument("wiring_schematic")

    COL = {"frame": (0.0, 0.0, 0.0), "ac": (0.45, 0.25, 0.05), "p36": (0.80, 0.0, 0.0), "p12": (0.85, 0.40, 0.0),
           "gnd": (0.0, 0.0, 0.0), "sig": (0.0, 0.25, 0.80), "mot": (0.0, 0.50, 0.15), "text": (0.0, 0.0, 0.0)}
    groups = {k: doc.addObject("App::DocumentObjectGroup", "g_" + k) for k in COL}
    LW = {"frame": 2.0, "ac": 2.0, "p36": 2.5, "p12": 2.0, "gnd": 2.0, "sig": 1.5, "mot": 1.5}

    def add(obj, g):
        groups[g].addObject(obj)
        vo = obj.ViewObject
        if vo is not None:
            if hasattr(vo, "LineColor"): vo.LineColor = COL[g]
            if hasattr(vo, "PointColor"): vo.PointColor = COL[g]
            if hasattr(vo, "LineWidth") and g in LW: vo.LineWidth = LW[g]
            if hasattr(vo, "ShapeColor"): vo.ShapeColor = COL[g]
            if hasattr(vo, "TextColor"): vo.TextColor = COL[g]
        return obj

    def wire(pts, g):
        return add(Draft.make_wire([V(x, y, 0) for x, y in pts], closed=False, face=False), g)

    def box(x0, y0, x1, y1, g="frame"):
        pl = App.Placement(V(x0, y0, 0), App.Rotation())
        return add(Draft.make_rectangle(x1 - x0, y1 - y0, placement=pl, face=False), g)

    TEXTS = []  # (lines, x, y, size, just, group) for the vector sheet

    def text(lines, x, y, size=2.0, just="Left", g="text"):
        if isinstance(lines, str): lines = [lines]
        TEXTS.append((lines, x, y, size, just, g))
        t = Draft.make_text(lines, V(x, y, 0))
        add(t, g)
        t.ViewObject.TextColor = COL[g]
        t.ViewObject.FontSize = size
        t.ViewObject.Justification = just
        t.ViewObject.LineSpacing = 1.15
        return t

    def dot(x, y, g):
        pl = App.Placement(V(x, y, 0), App.Rotation())
        c = Draft.make_circle(0.7, placement=pl, face=True)
        return add(c, g)

    def fuse(x, y, label):
        """Fuse on a horizontal wire at height y, body from x to x+10."""
        box(x, y - 1.3, x + 10, y + 1.3, "p36")
        text(label, x + 5, y + 2.0, 2.0, "Center")

    # ---------------- sheet frame and title block ----------------
    box(10, 10, 410, 287)
    box(290, 10, 410, 42)
    wire([(290, 32), (410, 32)], "frame")
    wire([(290, 21), (410, 21)], "frame")
    text("Core cutter test jig: motor wiring", 295, 35, 3.5)
    text(["Date: 2026-12-19", "Sheet 1 of 1"], 295, 26.5, 2.2)
    text(["Source: release/electrical.md", "Parts: release/bom.md (Bought)"], 352, 26.5, 2.2)
    text(["Drawn in FreeCAD (Draft/TechDraw):", "output/electrical/build_wiring_schematic.py"], 295, 16.5, 2.0)

    # ---------------- mains ----------------
    box(14, 182, 32, 212, "ac")
    text(["MAINS", "115 V AC"], 23, 205, 2.2, "Center")
    for lab, y in (("L", 200), ("N", 194), ("PE", 188)):
        text(lab, 30.5, y - 0.7, 1.8, "Right")
    # buses x40 (L), 43 (N), 46 (PE)
    wire([(32, 200), (40, 200)], "ac"); dot(40, 200, "ac")
    wire([(32, 194), (43, 194)], "ac"); dot(43, 194, "ac")
    wire([(32, 188), (46, 188)], "ac"); dot(46, 188, "ac")
    wire([(40, 152), (40, 262)], "ac")
    wire([(43, 146), (43, 256)], "ac")
    wire([(46, 140), (46, 250)], "ac")
    for xb, y1, y2 in ((40, 262, 152), (43, 256, 146), (46, 250, 140)):
        wire([(xb, y1), (52, y1)], "ac"); dot(xb, y1, "ac")
        wire([(xb, y2), (52, y2)], "ac"); dot(xb, y2, "ac")

    # ---------------- PSU1: LRS-350-36 ----------------
    box(52, 232, 84, 272)
    text(["PSU1", "Mean Well", "LRS-350-36", "36 V 9.7 A"], 68, 248.5, 2.0, "Center")
    text("Input switch: 115 V", 68, 234, 1.8, "Center")
    for lab, y in (("L", 262), ("N", 256), ("PE", 250)):
        text(lab, 53, y - 0.7, 1.8)
    text("+V", 83, 261.3, 1.8, "Right"); text("-V", 83, 251.3, 1.8, "Right")

    # ---------------- PSU2: 12 V 30 A ----------------
    box(52, 122, 84, 162)
    text(["PSU2", "12 V 30 A", "switching supply", "(Creality, on hand)"], 68, 132.5, 1.9, "Center")
    for lab, y in (("L", 152), ("N", 146), ("PE", 140)):
        text(lab, 53, y - 0.7, 1.8)
    text("+V", 83, 149.3, 1.8, "Right"); text("-V", 83, 135.3, 1.8, "Right")

    # ---------------- common ground bus x89 ----------------
    wire([(84, 252), (89, 252)], "gnd"); dot(89, 252, "gnd")
    wire([(89, 128), (89, 281)], "gnd")
    wire([(84, 136), (98, 136)], "gnd"); dot(89, 136, "gnd")
    # ground symbol at (89,128)
    wire([(85, 128), (93, 128)], "gnd"); wire([(86.5, 126.6), (91.5, 126.6)], "gnd"); wire([(88, 125.2), (90, 125.2)], "gnd")
    text(["COMMON GROUND:", "star point PSU1 -V;", "PSU2 -V, RAMPS GND,", "LOG1 GND"], 96.5, 120.5, 1.8, "Right")

    # ---------------- 12 V to RAMPS ----------------
    wire([(84, 150), (98, 150)], "p12")
    text("+12 V", 93.5, 151, 1.8, "Center", "p12")

    # ---------------- 36 V rails ----------------
    wire([(84, 262), (86, 262), (86, 284), (400, 284), (400, 85)], "p36")
    wire([(89, 281), (395, 281), (395, 81)], "gnd")
    text("+36 V", 150, 285, 2.2, "Left", "p36")
    text("36 V GND (common)", 150, 277.3, 2.0, "Left", "gnd")
    dot(89, 281, "gnd")

    # ---------------- RAMPS 1.4 ----------------
    box(98, 100, 165, 250)
    text(["RAMPS 1.4", "+ Arduino Mega", "Marlin"], 131.5, 190, 2.8, "Center")
    text(["12 V in, 5 A pair", "(11 A pair unused)", "Mega, Z/E0/E1"], 100, 154, 1.8)
    text("GND", 100, 135.3, 1.8)
    text("X socket", 163, 239, 1.8, "Right")
    text("Y socket", 163, 129, 1.8, "Right")
    text(["NUM_Z_STEPPER_DRIVERS 3", "Z2 on E0, Z3 on E1", "Z_MULTI_ENDSTOPS", "Z2_STOP_PIN X_MAX_PIN", "Z3_STOP_PIN Y_MAX_PIN"], 131.5, 164, 1.8, "Center")

    # endstops on top edge
    for i, (lab, col, hdr) in enumerate((("Zmin", "Z column", "Z- D18"), ("Z2", "Z2 column", "X+ D2"), ("Z3", "Z3 column", "Y+ D15"))):
        cx = 110 + 21 * i
        box(cx - 8, 258, cx + 8, 274, "frame")
        # switch symbol
        wire([(cx - 4, 266), (cx - 2, 266)], "sig"); wire([(cx + 2, 266), (cx + 4, 266)], "sig")
        wire([(cx - 2, 266), (cx + 2.2, 268.4)], "sig")
        text([f"{lab} endstop", f"({col})"], cx, 271.9, 1.8, "Center")
        wire([(cx - 4, 266), (cx - 4, 250)], "sig")
        wire([(cx + 4, 266), (cx + 4, 250)], "gnd")
        text(hdr, cx, 246.5, 1.8, "Center")
    text("SIG", 105, 253, 1.8, "Right"); text("GND", 115, 253, 1.8, "Left")

    # lift stepsticks inside RAMPS, bottom
    lift = (("Z", "Z lift"), ("E0", "Z2 lift"), ("E1", "Z3 lift"))
    for i, (sock, name) in enumerate(lift):
        x0 = 101 + 22 * i
        box(x0, 103, x0 + 19, 117)
        text([f"{sock} socket", "stepstick", "~1 A, heatsink"], x0 + 9.5, 114.6, 1.8, "Center")
        for k, lab in enumerate(("1A", "1B", "2A", "2B")):
            xw = x0 + 3.5 + 4 * k
            wire([(xw, 103), (xw, 80)], "mot")
            text(lab, xw, 104.4, 1.8, "Center", "mot")
        box(x0, 60, x0 + 19, 80, "mot")
        text([name, "NEMA 17", "100:1 gearbox", "~1 A"], x0 + 9.5, 76.5, 1.8, "Center")
    text(["4-wire motor leads,", "one stepstick per motor"], 99, 93, 1.8, "Right")

    # ---------------- stepstick adapters ----------------
    def adapter(y0, y1, name, pins):
        box(165, y0, 185, y1)
        text(["HiLetgo", "stepstick", "adapter", name], 167, y1 - 2.5, 1.8)
        for lab, y in pins:
            text(lab, 184, y - 0.6, 1.8, "Right")

    adapter(218, 250, "(X)", (("STEP", 246), ("DIR", 243), ("EN", 240), ("5V n/c", 236), ("GND", 232)))
    adapter(108, 142, "(Y)", (("STEP", 131), ("DIR", 128), ("EN", 125), ("5V n/c", 121), ("GND n/c", 117)))
    for yc in (254.5, 137.2):
        text(["6-pin", "cable"], 190, yc, 1.8, "Center", "sig")

    # ---------------- U1: ULN2803A, common anode ----------------
    BUSX = {"PUL": 228, "DIR": 234, "ENA": 240}   # ULN2803A outputs, sink the minus inputs
    ANODE = 245                                    # +12 V anode rail (PSU2 +V)
    box(195, 112, 222, 250)
    text(["U1", "ULN2803A", "DIP-18"], 208.5, 190, 2.2, "Center")
    text(["sinks PUL-, DIR-,", "ENA- of three", "DM556 per line", "spare 7B (7),", "8B (8) to GND"], 208.5, 172, 1.8, "Center")
    for lab, y in (("1 1B", 246), ("2 2B", 243), ("3 3B", 240), ("9 GND", 232), ("4 4B", 131), ("5 5B", 128), ("6 6B", 125)):
        text(lab, 196, y - 0.6, 1.8)
    for lab, y in (("1C 18", 246), ("2C 17", 243), ("3C 16", 240), ("COM 10", 225), ("4C 15", 131), ("5C 14", 128), ("6C 13", 125)):
        text(lab, 221, y - 0.6, 1.8, "Right")
    for y in (246, 243, 240, 131, 128, 125):
        wire([(185, y), (195, y)], "sig")
    wire([(185, 232), (195, 232)], "gnd")
    # COM pin 10 to the +12 V anode rail
    wire([(222, 225), (ANODE, 225)], "p12"); dot(ANODE, 225, "p12")

    # ---------------- DM556 drivers ----------------
    tops = [274, 238, 202, 160, 124, 88]
    drv = [("D1", "drill"), ("D2", "drill"), ("D3", "drill"), ("I1", "iris"), ("I2", "iris"), ("I3", "iris")]
    motors = [("M1", "NEMA 23", "2.4 N m, 4.0 A"), ("M2", "NEMA 23", "2.4 N m, 4.0 A"), ("M3", "NEMA 23", "2.4 N m, 4.0 A"),
              ("M4", "NEMA 17", "iris pinion"), ("M5", "NEMA 17", "iris pinion"), ("M6", "NEMA 17", "iris pinion")]
    fuses = ["F1 5 A", "F2 5 A", "F3 5 A", "F4 3 A", "F5 3 A", "F6 3 A"]
    for i, T in enumerate(tops):
        name, grp = drv[i]
        box(255, T - 26, 300, T)
        text([f"{name} DM556", f"({grp})"], 277.5, T - 11, 2.0, "Center")
        for lab, dy in (("PUL+", 5), ("PUL-", 8), ("DIR+", 11), ("DIR-", 14), ("ENA+", 17), ("ENA-", 20)):
            text(lab, 256, T - dy - 0.6, 1.8)
        for lab, dy in (("+V", 3), ("GND", 7), ("A+", 12), ("A-", 15), ("B+", 18), ("B-", 21)):
            text(lab, 299, T - dy - 0.6, 1.8, "Right")
        # plus inputs: 680 ohm resistor from the +12 V anode rail
        for dy in (5, 11, 17):
            wire([(ANODE, T - dy), (247, T - dy)], "p12"); dot(ANODE, T - dy, "p12")
            box(247, T - dy - 0.9, 253, T - dy + 0.9, "p12")
            wire([(253, T - dy), (255, T - dy)], "p12")
        # minus inputs: taps from the ULN2803A output buses
        for lab, dy in (("PUL", 8), ("DIR", 14), ("ENA", 20)):
            x = BUSX[lab]
            wire([(x, T - dy), (255, T - dy)], "sig"); dot(x, T - dy, "sig")
        # power taps with fuse
        wire([(400, T - 3), (300, T - 3)], "p36"); dot(400, T - 3, "p36")
        fuse(362, T - 3, fuses[i])
        text("18 AWG", 384, T - 2.4, 1.8, "Center", "p36")
        text("18 AWG" if grp == "drill" else "22 AWG", 311, T - 10.6, 1.8, "Center", "mot")
        wire([(395, T - 7), (300, T - 7)], "gnd"); dot(395, T - 7, "gnd")
        # motor
        m, mt, mr = motors[i]
        box(322, T - 24, 356, T - 10, "mot")
        text([f"{m} {mt}", mr], 339, T - 15.5, 1.8, "Center")
        for lab, dy in (("A+", 12), ("A-", 15), ("B+", 18), ("B-", 21)):
            wire([(300, T - dy), (322, T - dy)], "mot")

    # signal buses: drill group spans D1..D3, iris group spans I1..I3
    for lab, x in BUSX.items():
        dy = {"PUL": 8, "DIR": 14, "ENA": 20}[lab]
        wire([(x, 274 - dy), (x, 202 - dy)], "sig")
        wire([(x, 160 - dy), (x, 88 - dy)], "sig")
    for lab, y in (("PUL", 246), ("DIR", 243), ("ENA", 240)):
        wire([(222, y), (BUSX[lab], y)], "sig"); dot(BUSX[lab], y, "sig")
    for lab, y in (("PUL", 131), ("DIR", 128), ("ENA", 125)):
        wire([(222, y), (BUSX[lab], y)], "sig"); dot(BUSX[lab], y, "sig")
    text(["1C-3C to PUL-,", "DIR-, ENA- of", "D1-D3"], 234, 176, 1.8, "Center", "sig")
    text(["4C-6C to PUL-,", "DIR-, ENA- of", "I1-I3"], 234, 63, 1.8, "Center", "sig")
    # anode rail
    wire([(ANODE, 271), (ANODE, 71)], "p12")
    text("+12 V (PSU2 +V)", ANODE, 278.4, 1.8, "Center", "p12")
    text(["R1-R18:", "680 ohm", "1/4 W"], 251, 172, 1.8, "Center", "p12")
    for lab, x in BUSX.items():
        text(lab, x, 276, 1.8, "Center", "sig")

    # ---------------- S1 shunt, U2 INA228, DB1 distribution block ----------------
    # trunk +36 V at y 284: S1 body x 312..324 (the wire passes under it), DB1 is the x 400 rail with six fused taps
    box(312, 282.7, 324, 285.3, "p36")
    text("S1 10 mOhm 2 W (high side), 14 AWG trunk", 326, 284.9, 1.8, "Left", "p36")
    for xs in (313.5, 322.5):
        wire([(xs, 282.7), (xs, 279.8)], "sig"); dot(xs, 282.7, "sig")
    box(302, 271.3, 358, 279.8)
    text(["U2 INA228 0x40 (A0, A1 to GND); IN+ / IN- / VBUS to S1", "10 ohm in series with each input, 1 uF across IN+ / IN-", "VS 3.3 V, GND, SDA, SCL: to LOG1 I2C"], 304, 277.6, 1.8)
    box(397.5, 82, 402.5, 279)
    text(["DB1", "dist.", "block"], 405.5, 276.5, 1.8, "Center", "p36")

    # ---------------- LOG1 logger, U3 HX711, LC1 load cell ----------------
    box(168, 78, 200, 100)
    text(["LOG1", "Raspberry Pi", "logger + G-code host", "USB to Mega", "I2C: U2 (pins 3, 5)", "3.3 V pin 1, GND pin 6"], 184, 97.3, 1.8, "Center")
    box(206, 84, 224, 100)
    text(["U3 HX711", "VCC, GND,", "DT GPIO5,", "SCK GPIO6", "RATE high"], 215, 97.3, 1.8, "Center")
    for y in (96, 93, 90, 87):
        wire([(200, y), (206, y)], "sig")
    box(206, 60, 224, 76, "frame")
    text(["LC1 beam", "load cell", "50 kg", "(ASSUMED)", "on hand"], 215, 73.3, 1.8, "Center")
    for xw in (209, 213, 217, 221):
        wire([(xw, 84), (xw, 76)], "sig")
    for xw, lab in ((209, "E+"), (213, "E-"), (217, "A+"), (221, "A-")):
        text(lab, xw, 85.0, 1.8, "Center", "sig")
    wire([(184, 78), (184, 70)], "sig")
    text(["USB to Mega:", "G-code out, M118 in"], 184, 67.5, 1.8, "Center", "sig")

    # ---------------- legend and notes ----------------
    lx, ly = 14, 52
    for k, (g, lab) in enumerate((("ac", "Mains AC"), ("p36", "+36 V"), ("p12", "+12 V / +5 V logic"), ("gnd", "Ground"),
                                   ("sig", "Step/dir/enable, endstop signal"), ("mot", "Motor phase leads"))):
        y = ly - 4.5 * k
        wire([(lx, y), (lx + 10, y)], g)
        text(lab, lx + 12, y - 0.7, 1.8)
    text(["Notes (release/electrical.md):",
          "1. Set the PSU1 input switch to 115 V before first power-up.",
          "2. The DM556 needs at least 20 V; it cannot run from the 12 V supply.",
          "3. 36 V trunk: PSU1 +V, S1, DB1, then F1 to F6, one own +V / GND pair per DM556: 5 A per drill driver, 3 A per iris driver. SW4 ON on all six.",
          "4. U1 ULN2803A sinks the minus inputs of three DM556 per line; each plus input takes +12 V through its own 680 ohm resistor (R1 to R18).",
          "5. Cut the far end of each adapter's six-pin cable; STEP, DIR, EN to the U1 inputs, X adapter GND to U1 pin 9. Adapter 5 V unused.",
          "6. Microstep 1/8 on all six. Iris 2.7 A peak (SW1 OFF, SW2 ON, SW3 OFF). Drill 2.1 A peak (SW1 ON, SW2 OFF, SW3 OFF); LOG1 sends M410 at 180 N on LC1 (9.0 N m holder trip).",
          "7. Lift stepsticks about 1 A each with heatsinks; three stay inside the RAMPS 5 A motor input. Bench-test each DM556 before installation.",
          "8. Gauges: 14 AWG trunk, 18 AWG mains, 36 V feeds, 12 V input and NEMA 23 phases, 22 AWG NEMA 17 phases, 24 AWG signal."],
         62, 54, 1.8)

    doc.recompute()

    # ---------------- PNG from the 3D view ----------------
    Gui.updateGui()
    gd = Gui.getDocument(doc.Name)
    v = gd.ActiveView
    v.viewTop(); Gui.updateGui()
    cam = v.getCameraNode()
    cam.position.setValue(210, 148.5, 100)
    cam.height.setValue(297)
    import time
    for _ in range(20):          # let the view finish its first paint before the grab (blank PNG at 530 objects otherwise)
        Gui.updateGui(); v.redraw(); time.sleep(0.1)
    v.saveImage(OUT + "wiring_schematic.png", 4200, 2970, "White")
    log("png saved")

    # ---------------- vector sheet: Draft SVG export, placed as the TechDraw page template ----------------
    import importSVG, re
    p = App.ParamGet("User parameter:BaseApp/Preferences/Mod/Draft")
    old = p.GetInt("svg_export_style")
    p.SetInt("svg_export_style", 1)  # raw: model coordinates, y flipped
    objs = [o for o in doc.Objects if o.TypeId != "App::DocumentObjectGroup" and Draft.get_type(o) != "Text"]
    raw = OUT + "wiring_schematic_sheet.svg"
    importSVG.export(objs, raw)
    p.SetInt("svg_export_style", old)
    svg = open(raw, encoding="utf-8").read()
    body = svg[svg.index(">", svg.index("<svg")) + 1: svg.rindex("</svg>")]
    hdr = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" xmlns:freecad="http://www.freecad.org/wiki/index.php?title=Svg_Namespace" '
           'width="420mm" height="297mm" viewBox="0 0 420 297">\n<g transform="translate(0,297)">\n')
    # Draft's SVG export draws lines 0.5 to 0.9 mm wide; thin them to drawing weights
    body = re.sub(r'stroke-width(:|=")([0-9.]+)', lambda m: "stroke-width%s%.3f" % (m.group(1), float(m.group(2)) * 0.45), body)
    # Draft's SVG export drops per-object font size and multi-line spacing: write the texts from TEXTS, one element per line
    from xml.sax.saxutils import escape
    anchor = {"Left": "start", "Center": "middle", "Right": "end"}
    tx = []
    for lines, x, y, size, just, g in TEXTS:
        r, gg, b = (int(255 * c) for c in COL[g])
        for k, ln in enumerate(lines):
            tx.append('<text x="%.2f" y="%.2f" font-family="Arial" font-size="%.2f" text-anchor="%s" fill="#%02x%02x%02x">%s</text>'
                      % (x, 297 - y + k * size * 1.25, size, anchor[just], r, gg, b, escape(ln)))
    open(raw, "w", encoding="utf-8").write(hdr + body + "\n</g>\n" + "\n".join(tx) + "\n</svg>\n")
    log("svg sheet written; raw header: " + svg[:300].replace("\n", " "))

    page = doc.addObject("TechDraw::DrawPage", "Page")
    tpl = doc.addObject("TechDraw::DrawSVGTemplate", "Template")
    tpl.Template = raw
    page.Template = tpl
    doc.recompute()
    doc.saveAs(OUT + "wiring_schematic.FCStd")
    log("fcstd saved")
    import TechDrawGui
    page.ViewObject.doubleClicked(); Gui.updateGui()
    TechDrawGui.exportPageAsPdf(page, OUT + "wiring_schematic.pdf")
    log("pdf saved")
    log("SCHEMATIC_OK")
except Exception:
    log(traceback.format_exc()); log("SCHEMATIC_FAIL")
LOG.close(); os._exit(0)
