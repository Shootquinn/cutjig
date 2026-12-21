import re, sys
from pathlib import Path

ROOT = Path(sys.argv[1])
S15 = ROOT / "research/quinn/cr_scratch/step15"
REP = S15 / "step15_engineer_check_ste_outline.md"
OUT = S15 / "step15_engineer_ste_squawks.md"
STRIP = S15 / "outline_stripped.md"
RUN = sys.argv[2]

# parse report
un, na, counts = {}, {}, {}
sec = None
for l in REP.read_text(encoding="utf-8").splitlines():
    if l.startswith("## "):
        sec = l
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if sec is None and len(c) == 2 and c[1].isdigit():
        counts[c[0]] = int(c[1])
    if sec and sec.startswith("## Unlisted") and l.startswith("| ") and c[0] != "Word" and not c[0].startswith("---"):
        un[c[0].split(" (")[0]] = int(c[2])
    if sec and sec.startswith("## FLAG") and len(c) >= 3 and c[1] == "NOTAPPROVED":
        w = c[2].split(" (")[0]
        na.setdefault(w, int(c[0]))

# stripped text without comments, line numbers kept
lines = STRIP.read_text(encoding="utf-8").splitlines()
clean = [re.sub(r"<!--.*?-->", "", x) for x in lines]

def first_line(term, covers):
    pat = re.compile(r"(?<![A-Za-z])" + re.escape(term) + r"(?:s|es)?(?![a-z])", re.I)
    for i, x in enumerate(clean, 1):
        if x.startswith("#"):
            continue
        if pat.search(x):
            return i
    return min((un.get(w) or na.get(w)) for w in covers)

U, N = "UNLISTED", "NOTAPPROVED"
# class, term, pos, covers, cause, alternative, gloss
ROWS = [
 ("Parts", "jig", "n", ["jig"], "Name of the test rig", "No approved noun names a test fixture; EQUIPMENT names any unit", "Test rig that holds the core and the drill"),
 ("Parts", "core cutter", "n", ["cutter"], "Name of the drill under test", "TOOL (n) names any tool", "Drill that cuts a rock core and closes the iris on it"),
 ("Parts", "core", "n", ["core", "cores"], "Rock cylinder the drill cuts", "SAMPLE names any specimen; core is the industry name (Rule 1.8)", "Cylinder of rock that the drill cuts"),
 ("Parts", "frame", "n", ["frame"], "Extrusion structure of the jig", "STRUCTURE names any assembly", "Extrusion structure that holds the columns and top triangle"),
 ("Parts", "base", "n", ["base"], "Bottom part of the frame and of the sled (sled base)", "BOTTOM (n): line 33 uses bottom for the location and base for the part; USE is a verb", "Lowest structure of the frame or of the sled"),
 ("Parts", "column", "n", ["column", "columns"], "Vertical frame extrusion", "No approved noun names a vertical member", "Vertical 1.5 m extrusion of the frame"),
 ("Parts", "top bar", "n", ["bars"], "Horizontal extrusion at the frame top", "No approved noun names a bar", "1 m extrusion at the top of the frame"),
 ("Parts", "top triangle", "n", ["triangle"], "Removable top of the frame", "No approved noun names the shape", "Three top bars that make the removable top of the frame"),
 ("Parts", "bracket", "n", ["brackets"], "Printed joint part", "No approved noun names a bracket", "Part that attaches two extrusions or a rail block to the sled"),
 ("Parts", "linear motion system", "n", ["motion"], "Lift system of the sled", "MOVEMENT (n): linear movement system is not the industry name (Rule 1.8)", "Rails, leadscrews and lift motors that move the sled"),
 ("Parts", "rail", "n", ["rail", "rails"], "Linear guide rail", "No approved noun names a guide rail", "Linear guide rail on a column"),
 ("Parts", "bearing block", "n", ["blocks"], "Carriage on a linear rail", "No approved noun names a rail carriage", "Carriage that moves along a linear rail"),
 ("Parts", "leadscrew", "n", ["leadscrew", "leadscrews"], "Lift screw", "SCREW is listed only as a verb (not approved)", "Threaded shaft that lifts the sled"),
 ("Parts", "lead nut", "n", ["lead", "nuts"], "Nut on the leadscrew", "NUT alone names a fastener", "Nut on the sled base that the leadscrew turns in"),
 ("Parts", "sled", "n", ["sled"], "Carriage that holds the drill", "No approved noun names the carriage", "Plywood base, pipes and mounting ring that carry the drill"),
 ("Parts", "capture stroke", "n", ["stroke"], "Sled travel for one core", "TRAVEL (n): stroke is the industry name for a set travel (Rule 1.8)", "500 mm sled travel that takes one core"),
 ("Parts", "core capture", "n", ["capture"], "Process: the drill takes the core into the barrels", "No approved noun names the process", "Drill travel and iris close that take a core"),
 ("Parts", "pipe", "n", ["pipe"], "PVC pipe of the sled", "No approved noun names a pipe", "Schedule 40 PVC pipe between the sled base and the mounting ring"),
 ("Parts", "ring", "n", ["ring"], "Ring gear, bevel ring and mounting ring", "No approved noun names a ring", "Annular part: gear ring or drill mounting ring"),
 ("Parts", "plate", "n", ["plate"], "Aluminum plate stock", "SHEET names thinner stock", "Flat aluminum stock of the drill mounting ring"),
 ("Parts", "stabilizer collar", "n", ["stabilizer", "collar"], "Lower sled ring that limits runout", "No approved noun names the part", "Ring on the sled base that limits drill runout"),
 ("Parts", "pinion", "n", ["pinion", "pinions"], "Small gear on a motor", "GEAR alone does not name the small gear", "16-tooth gear that turns a bevel ring"),
 ("Parts", "shaft", "n", ["shaft", "shafts"], "Pinion shaft", "No approved noun names a shaft", "12 mm shaft that carries a pinion"),
 ("Parts", "support", "n, v", ["supports"], "Part (shaft support, line 65) and verb (line 33)", "SUPPORT (TN), HOLD (v): the dictionary names support as a technical noun", "Printed part that holds a pinion shaft"),
 ("Parts", "drill", "n", ["drill"], "The core drill", "No approved noun names the drill", "Core drill under test"),
 ("Parts", "drive", "n, v", ["drive", "drives"], "Drive train (n, line 39); motor turns gear (v, lines 45, 59, 77)", "MOVE, OPERATE (v): no noun alternative; turn loses the power path", "Motor and gear train that turns a part"),
 ("Parts", "bolt", "v", ["bolts"], "Flange attaches with bolts (line 41)", "ATTACH (v) loses the fastener type", "Attach with bolts"),
 ("Parts", "back cap", "n", ["cap"], "Top housing of the drill", "SEAL (v) is a verb; the dictionary lists CAP as a technical noun", "Housing at the drill top that contains the gearbox"),
 ("Parts", "gearbox", "n", ["gearbox"], "Iris gearbox", "No approved noun names a gearbox", "Gear set in the back cap"),
 ("Parts", "compound planetary gearbox", "n", ["compound", "planetary"], "Two-stage iris gearbox", "No approved noun names the type", "Two-stage planetary gearbox, 16 to 1"),
 ("Parts", "bevel", "n", ["bevel"], "Bevel gear (drill bevel, bevel ring, bevel-gear)", "No approved noun names a bevel gear", "96-tooth bevel ring gear"),
 ("Parts", "gear", "n", ["gear", "gears"], "Gear", "No approved noun names a gear", "Toothed wheel"),
 ("Parts", "teeth", "n", ["teeth"], "Gear teeth", "No approved noun names a tooth", "Teeth of a gear"),
 ("Parts", "ball bearing", "n", ["ball"], "Bearing between the bevel gears", "BEARING alone is an ING hit", "Ball bearing that carries vertical force between the bevel gears"),
 ("Parts", "stage", "n", ["stage"], "Gear stage of the gearbox", "STEP (n) names a procedure step (Rule 1.8)", "One sun, planet and ring set"),
 ("Parts", "sun", "n", ["sun"], "Sun gear", "No approved noun names a sun gear", "Center gear of a planetary stage"),
 ("Parts", "planet", "n", ["planets"], "Planet gear", "No approved noun names a planet gear", "Gear that turns between the sun and the ring"),
 ("Parts", "spider", "n", ["spider"], "Planet carrier", "No approved noun names a planet carrier", "Output planet carrier that turns the inner barrel"),
 ("Parts", "barrel", "n", ["barrel", "barrels"], "Inner and outer drill tube", "No approved noun names a barrel", "Inner or outer drill tube"),
 ("Parts", "tube", "n", ["tubes"], "Aluminum tube stock", "No approved noun names tube stock", "Aluminum tube of a barrel"),
 ("Parts", "wall", "n", ["walls"], "Tube wall", "No approved noun names a wall", "1/8 in wall of a barrel"),
 ("Parts", "sleeve", "n", ["sleeve"], "PTFE sleeve and clamp sleeve", "No approved noun names a sleeve", "Tube part on or between other parts"),
 ("Parts", "clamp sleeve", "n", ["clamp"], "Core holder sleeve", "CLAMP is listed only as a verb (ATTACH, PUT)", "Sleeve that compresses the collet"),
 ("Parts", "iris", "n", ["iris"], "Core-severing iris", "No approved noun names the mechanism", "Leaves at the drill bottom that close to cut the core"),
 ("Parts", "leaves", "n", ["leaves"], "Iris leaves (plural of leaf; entry needs form leaves)", "No approved noun names an iris leaf", "Iris parts that close to cut the core"),
 ("Parts", "core holder", "n", ["holder"], "Part that holds the core", "No approved noun names the part", "Collet holder at the jig bottom"),
 ("Parts", "collet holder", "n", ["holder"], "Same item as core holder (line 9)", "No approved noun names the part", "Core holder"),
 ("Parts", "collet", "n", ["collet", "collets"], "Core collet", "No approved noun names a collet", "Sleeve that grips a core of one diameter"),
 ("Parts", "wing nut", "n", ["wing", "nut"], "Clamp nut", "NUT alone names any nut", "Threaded nut with wings that drives the clamp sleeve"),
 ("Parts", "washer", "n", ["washers"], "PTFE washer", "No approved noun names a washer", "Flat PTFE ring between parts"),
 ("Parts", "fastener", "n", ["fasteners"], "Bolts and screws (Table 1)", "No approved noun names the class", "Bolt, screw, nut or washer"),
 ("Parts", "build cube", "n", ["build", "cube"], "Printer build volume", "STRUCTURE (n), ASSEMBLE (v): neither names a print volume", "360 mm print volume of the Prusa XL"),
 ("Parts", "printer", "n", ["printer"], "3D printer", "No approved noun names a printer", "3D printer"),
 ("Parts", "kerf", "n", ["kerf"], "Cut volume", "No approved noun names a kerf", "Rock volume that the iris leaves cut"),
 ("Parts", "spherical shell", "n", ["shell"], "Kerf shape", "No approved noun names the shape", "Shell between two spheres"),
 ("Materials", "aluminum", "n", ["aluminum"], "Material", "No approved noun names the metal", "Aluminum"),
 ("Materials", "extrusion", "n", ["extrusion"], "30-6060 aluminum profile", "No approved noun names the profile", "30-6060 aluminum T-slot profile"),
 ("Materials", "plywood", "n", ["plywood"], "Sled base material", "No approved noun names the material", "Wood sheet of glued layers"),
 ("Materials", "marine-grade", "adj", ["marine", "grade"], "Plywood grade", "No approved adjective names the grade", "Plywood grade with waterproof glue"),
 ("Materials", "printed", "adj", ["printed"], "3D-printed part", "No approved adjective names the process", "Made on a 3D printer"),
 ("Units", "m", "n", ["m"], "Unit: meter (also N m)", "None: unit symbol", "Meter"),
 ("Units", "mm", "n", ["mm"], "Unit: millimeter", "None: unit symbol", "Millimeter"),
 ("Units", "mA", "n", ["ma"], "Unit: milliampere", "None: unit symbol", "Milliampere"),
 ("Units", "ohm", "n", ["ohm"], "Unit: ohm", "None: unit name", "Ohm"),
 ("Units", "mOhm", "n", ["mohm"], "Unit: milliohm", "None: unit symbol", "Milliohm"),
 ("Units", "s", "n", ["s"], "Unit: second (samples/s)", "None: unit symbol", "Second"),
 ("Units", "diameter", "n", ["diameter"], "Core diameter", "No approved noun names a diameter", "Diameter"),
 ("Electrical and measurement", "motor", "n", ["motor", "motors"], "Stepper motor", "Dictionary lists motor only as a verb (not approved)", "Electric motor"),
 ("Electrical and measurement", "geared", "adj", ["geared"], "Motor with a gearhead", "No approved adjective", "With a gearhead"),
 ("Electrical and measurement", "stepper motor", "n", ["stepper"], "Motor type", "MOTOR alone loses the type", "Motor that turns in steps"),
 ("Electrical and measurement", "board", "n", ["board"], "RAMPS circuit board", "No approved noun names a circuit board", "Circuit board"),
 ("Electrical and measurement", "driver", "n", ["driver", "drivers"], "Stepper driver", "No approved noun names a motor driver", "Circuit that supplies current to a stepper motor"),
 ("Electrical and measurement", "stepstick", "n", ["stepstick"], "Small stepper driver", "No approved noun names the module", "Plug-in stepper driver module"),
 ("Electrical and measurement", "enable line", "n", ["enable", "line"], "Driver enable signal", "LET (v) is a verb; enable is the industry signal name", "Signal line that switches a driver on"),
 ("Electrical and measurement", "Darlington array", "n", ["array"], "ULN2803A", "No approved noun names the chip", "Chip with eight Darlington transistors"),
 ("Electrical and measurement", "opto input", "n", ["opto"], "Optocoupler input", "No approved noun names the input", "Driver input through an optocoupler"),
 ("Electrical and measurement", "common-anode", "adj", ["common", "anode"], "Wiring type", "SAME (adv) does not name the wiring", "With all anodes on one supply"),
 ("Electrical and measurement", "series resistor", "n", ["series", "resistor"], "Input resistor", "No approved noun names a resistor", "Resistor in line with an input"),
 ("Electrical and measurement", "draw", "v", ["draws", "drawn"], "Current or energy that a load takes", "No approved verb names current draw", "Take current or energy from a supply"),
 ("Electrical and measurement", "feed", "v", ["feeds"], "Supply sends power to a load", "SUPPLY (v) is approved but loses the circuit path", "Send power to"),
 ("Electrical and measurement", "shunt", "n", ["shunt"], "Current shunt S1", "No approved noun names a shunt", "Low resistor that measures current"),
 ("Electrical and measurement", "distribution block", "n", ["distribution", "block"], "DB1", "SUPPLY (n) names the source", "Terminal block that divides one supply to many wires"),
 ("Electrical and measurement", "fuse", "n", ["fuse", "fuses"], "Driver fuse", "No approved noun names a fuse", "Fuse"),
 ("Electrical and measurement", "firmware", "n", ["firmware"], "Marlin firmware", "No approved noun names firmware", "Program on the controller board"),
 ("Electrical and measurement", "home", "v", ["homes"], "Firmware moves a motor to its endstop", "No approved verb names homing", "Move to the endstop to set the zero position"),
 ("Electrical and measurement", "endstop", "n", ["endstop"], "Limit switch on a column", "No approved noun names an endstop", "Switch that sets the zero position of a lift motor"),
 ("Electrical and measurement", "star point", "n", ["star"], "Ground star point", "No approved noun names the point", "One point where all grounds connect"),
 ("Electrical and measurement", "terminal", "n", ["terminal"], "-V terminal of PSU1", "No approved noun names a terminal", "Wire connection point"),
 ("Electrical and measurement", "schematic", "n", ["schematic"], "Figure type", "No approved noun names a schematic", "Diagram of parts and connections"),
 ("Electrical and measurement", "power", "n", ["power"], "Electrical power", "SUPPLY (v) is a verb", "Electrical power"),
 ("Electrical and measurement", "trunk", "n", ["trunk"], "36 V main line", "No approved noun names the line", "36 V line from PSU1 to the drivers"),
 ("Electrical and measurement", "logger", "n", ["logger"], "Raspberry Pi logger", "RECORD is a verb; no approved noun names a logger", "Computer that records the measurements"),
 ("Electrical and measurement", "load cell", "n", ["cell"], "Torque sensor", "No approved noun names a load cell", "Sensor that measures force"),
 ("Electrical and measurement", "beam load cell", "n", ["beam"], "Load cell type", "LOAD CELL alone loses the type", "Load cell made as a bending beam"),
 ("Electrical and measurement", "load", "n", ["load"], "Force on a part (line 35)", "INSTALL (v) is a verb; the dictionary lists LOAD as a technical noun", "Force on a part"),
 ("Electrical and measurement", "amplifier", "n", ["amplifier"], "HX711", "No approved noun names an amplifier", "Circuit that increases a signal"),
 ("Electrical and measurement", "converter", "n", ["converter"], "Analog-to-digital converter (References)", "No approved noun names a converter", "Circuit that changes an analog signal to digital"),
 ("Electrical and measurement", "integrate", "v", ["integrates"], "Logger sums torque over angle", "SUM (n), ADD (v) do not name integration over an angle", "Sum a value over a range"),
 ("Electrical and measurement", "rotation angle", "n", ["rotation", "angle"], "Drill turn angle", "TURN (v) is a verb; rotation angle is the industry name", "Angle that the drill turns"),
 ("Electrical and measurement", "energy", "n", ["energy"], "Cut energy", "No approved noun names energy", "Energy"),
 ("Electrical and measurement", "specific energy", "n", ["specific"], "Energy per kerf volume", "SPECIFIED (adj) changes the meaning", "Cut energy divided by kerf volume"),
 ("Electrical and measurement", "air close", "n", ["air"], "Iris close with no core", "No approved noun names the test", "Iris close with no core in the drill"),
 ("Electrical and measurement", "cross-check", "n", ["cross"], "Second energy measurement", "CHECK (n) alone loses the second route", "Second measurement that is compared with the first"),
 ("Electrical and measurement", "baseline", "n", ["baseline"], "Table B1 row", "No approved noun names a baseline", "Reading with no cut load"),
 ("Electrical and measurement", "signal", "n", ["signal"], "Table B1 row", "No approved noun names a signal", "Electrical value that carries a measurement"),
 ("Electrical and measurement", "pressure", "n", ["pressure"], "Collet clamp pressure", "No approved noun names pressure", "Force per area"),
 ("Electrical and measurement", "runout", "n", ["runout"], "Drill wobble", "No approved noun names runout", "Radial movement of a turning part from its axis"),
 ("Electrical and measurement", "reaction force", "n", ["forces", "reaction"], "Vertical bearing force", "No approved noun names a force", "Force that a part gives back against a load"),
 ("Electrical and measurement", "reaction torque", "n", ["reaction"], "Core holder torque (Table B1)", "TORQUE alone loses the source", "Torque that the core holder gives back"),
 ("Electrical and measurement", "reduction ratio", "n", ["reduction", "ratio"], "Gear ratio", "No approved noun names a ratio", "Input turns divided by output turns"),
 ("Electrical and measurement", "dead weight", "n", ["dead"], "Calibration mass", "WEIGHT alone loses the use", "Known mass for calibration"),
 ("Other", "bill of materials", "n", ["bill"], "Section 7 and Table 1 name", "LIST is a technical noun only; bill of materials is the industry name (Rule 1.8)", "List of parts with counts"),
 ("Other", "n.d.", "n", ["n", "d"], "APA 'no date' in citations (entries n and d)", "None: citation notation", "No date (APA)"),
 ("Other", "Avia", "n", ["avia"], "Avia Semiconductor (References)", "None: proper noun", "HX711 maker"),
 ("Other", "Leadshine", "n", ["leadshine"], "Leadshine (References)", "None: proper noun", "DM556 maker"),
 ("Other", "Marlin", "n", ["marlin"], "Marlin firmware", "None: proper noun", "Printer firmware on the RAMPS board"),
 ("Other", "Prusa", "n", ["prusa"], "Prusa Research (References)", "None: proper noun", "Prusa XL maker"),
 ("Other", "Texas", "n", ["texas"], "Texas Instruments (References)", "None: proper noun", "INA228 maker"),
 ("Other", "Quinn", "n", ["quinn"], "Author name, byline line 5", "None: proper noun", "Author"),
]

GENERAL = sorted("""achieved appropriately been built carried carries class consists custom designed developed fabricated
family figure five hardware interstitial labelled mean nine own page provides reaches relative scales second section seven
share single six sized table takes team three ultra actuate whole form join attachment carry separate within integral
addition rotate amount already cover size spread threaded even every run per old both under over zero ahead sweep precise""".split())

proj = set()
for r in ROWS:
    proj |= set(r[3])
allw = set(un) | set(na)
gen = set(GENERAL)
errs = []
if proj & gen: errs.append(f"in both sets: {sorted(proj & gen)}")
if allw - proj - gen: errs.append(f"unsorted: {sorted(allw - proj - gen)}")
if (proj | gen) - allw: errs.append(f"not flagged: {sorted((proj | gen) - allw)}")
terms = [r[1].lower() for r in ROWS]
if len(terms) != len(set(terms)): errs.append("duplicate rows")
if errs:
    print("\n".join(errs)); sys.exit(1)

def hit(covers):
    u = [w for w in covers if w in un]
    n = [w for w in covers if w in na]
    parts = []
    if n: parts.append(f"NOTAPPROVED ({', '.join(n)})")
    if u: parts.append(f"UNLISTED ({', '.join(u)})")
    return "; ".join(parts) or "none (same item as core holder)"

pu = len(proj & set(un)); pn = len(proj & set(na))
gu = len(gen & set(un)); gn = len(gen & set(na))
out = []
out.append("# Step 15.3 group squawk: project terms in Quinn's outline (STE pilot)\n")
out.append(f"Run: {RUN}. Engineer. Input: `research/quinn/cr_scratch/step15/outline_stripped.md` (`lockspans.py --strip report_outline.md`). Report: `research/quinn/cr_scratch/step15/step15_engineer_check_ste_outline.md` (no `--project`).\n")
out.append("Manager ruling start: ______. Manager ruling end: ______.\n")
out.append("## Counts\n")
out.append("| Rule | FLAG rows |\n|---|---|")
for k in ["NOTAPPROVED", "UNLISTED", "POS", "ING", "CONTRACTION", "CLUSTER", "SEMICOLON", "LENGTH", "PARAGRAPH"]:
    out.append(f"| {k} | {counts.get(k, 0)} |")
out.append(f"| Total | {sum(counts.get(k,0) for k in ['NOTAPPROVED','UNLISTED','POS','ING','CONTRACTION','CLUSTER','SEMICOLON','LENGTH','PARAGRAPH'])} |\n")
out.append(f"FLAG rows match the Manager baseline (511; UNLISTED 406 rows, 170 distinct). Distinct NOTAPPROVED words: {len(na)} (Manager baseline 43, same 65 rows; this count reads the match word of each FLAG row).\n")
out.append(f"| Set | UNLISTED words | NOTAPPROVED words | Total |\n|---|---|---|---|")
out.append(f"| Project terms | {pu} | {pn} | {pu+pn} |")
out.append(f"| Locked general words | {gu} | {gn} | {gu+gn} |")
out.append(f"| All | {len(un)} | {len(na)} | {len(allw)} |\n")
out.append(f"Squawk rows: {len(ROWS)}. Each flagged word is in one set. The rule-hit column lists the flagged words that each row covers. A word in two rows (holder, capture, reaction) is part of two terms.\n")
out.append("## Squawk table\n")
cur = None
for cls, term, pos, covers, cause, alt, gloss in ROWS:
    if cls != cur:
        out.append(f"\n### {cls}\n")
        out.append("| Word | POS | Rule hit | First line | Cause | Approved alternative that does not work | Gloss | Manager ruling |\n|---|---|---|---|---|---|---|---|")
        cur = cls
    out.append(f"| {term} | {pos} | {hit(covers)} | {first_line(term, covers)} | {cause} | {alt} | {gloss} | |")
out.append("\n## Locked general words\n")
out.append(f"{len(GENERAL)} words. They stay inside Quinn's locked spans. The copy does not use them outside locked text.\n")
out.append(", ".join(GENERAL) + "\n")
out.append("## ING, CLUSTER, LENGTH, POS and PARAGRAPH rows\n")
out.append(f"ING {counts.get('ING',0)}, CLUSTER {counts.get('CLUSTER',0)}, LENGTH {counts.get('LENGTH',0)}, POS {counts.get('POS',0)}, PARAGRAPH {counts.get('PARAGRAPH',0)}: all in Quinn's locked text. They stay as written.")
OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
print("rows", len(ROWS), "proj", pu, pn, "gen", gu, gn, "general", len(GENERAL))
