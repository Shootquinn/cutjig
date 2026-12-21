import json, sys
E = "The Engineer"
C = "15.3"
LOCK = "Quinn's locked text"
rows = []
def t(word, pos, gloss, reason, forms=None, by=E, c=C):
    rows.append({"word": word, "pos": pos, "approved": True, "source": "project", "squawked_by": by,
                 "manager_concurred": c, "reason": reason, "gloss": gloss, "forms": forms or []})
PN = "Part name (STE Rule 1.5); no approved word names it."
IN = "Industry name (STE Rule 1.8); the approved alternative changes the meaning."
UN = "Unit symbol or unit name (technical noun, STE Rule 1.5)."
PR = "Proper noun in a reference or byline; the checker reads it at the start of a sentence or cell."
# Parts
t("jig","n","Test rig that holds the core and the drill",PN)
t("core cutter","n","Drill that cuts a rock core and closes the iris on it",PN)
t("core","n","Cylinder of rock that the drill cuts",IN)
t("frame","n","Extrusion structure that holds the columns and top triangle",PN)
t("base","n","Lowest structure of the frame or of the sled",PN+" BOTTOM (n) names the location; base names the part.")
t("column","n","Vertical 1.5 m extrusion of the frame",PN)
t("top bar","n","1 m extrusion at the top of the frame",PN,["top bars"])
t("top triangle","n","Three top bars that make the removable top of the frame",PN)
t("bracket","n","Part that attaches two extrusions or a rail block to the sled",PN)
t("linear motion system","n","Rails, leadscrews and lift motors that move the sled",IN+" MOVEMENT (n) is not the industry name.")
t("rail","n","Linear guide rail on a column",PN)
t("bearing block","n","Carriage that moves along a linear rail",PN,["bearing blocks"])
t("leadscrew","n","Threaded shaft that lifts the sled",PN)
t("lead nut","n","Nut on the sled base that the leadscrew turns in",PN,["lead nuts"])
t("sled","n","Plywood base, pipes and mounting ring that carry the drill",PN)
t("capture stroke","n","500 mm sled travel that takes one core",IN+" TRAVEL (n) is not the name of a set travel.")
t("core capture","n","Drill travel and iris close that take a core",IN)
t("pipe","n","Schedule 40 PVC pipe between the sled base and the mounting ring",PN)
t("ring","n","Annular part: gear ring or drill mounting ring",PN)
t("plate","n","Flat aluminum stock of the drill mounting ring",PN+" SHEET names thinner stock.")
t("stabilizer collar","n","Ring on the sled base that limits drill runout",PN)
t("pinion","n","16-tooth gear that turns a bevel ring",PN)
t("shaft","n","12 mm shaft that carries a pinion",PN)
t("support","n","Printed part that holds a pinion shaft",
  "Technical noun: the dictionary gives SUPPORT (TN). Noun only. Verb support is not concurred: use HOLD (v) in new copy. Quinn's locked verb use (line 33, 'supports') reads as the noun plural.")
t("drill","n","Core drill under test",PN)
t("drive","n","Motor and gear train that turns a part",
  "Technical noun for the drive train (STE Rule 1.5). Noun only. Verb drive is not concurred: use TURN (v) or OPERATE (v) in new copy. Quinn's locked verb uses (lines 45, 59, 77) read as the noun.")
t("bolt","n","Threaded fastener",
  "Part name (STE Rule 1.5). The squawk row gave v; the use at line 41 ('bolts to the back cap') is Quinn's locked text. Verb bolt is not concurred (STE Rule 1.7): use ATTACH (v) with bolts in new copy.")
t("back cap","n","Housing at the drill top that contains the gearbox","Technical noun: the dictionary gives CAP (TN).")
t("gearbox","n","Gear set in the back cap",PN)
t("compound planetary gearbox","n","Two-stage planetary gearbox, 16 to 1",IN)
t("bevel","n","Bevel gear",PN)
t("gear","n","Toothed wheel",PN)
t("tooth","n","Tooth of a gear",PN+" Irregular plural.",["teeth"])
t("ball bearing","n","Ball bearing that carries vertical force between the bevel gears",PN)
t("stage","n","One sun, planet and ring set",IN+" STEP (n) names a procedure step.")
t("sun","n","Center gear of a planetary stage",PN)
t("planet","n","Gear that turns between the sun and the ring",PN)
t("spider","n","Output planet carrier that turns the inner barrel",PN)
t("barrel","n","Inner or outer drill tube",PN)
t("tube","n","Aluminum tube of a barrel",PN)
t("wall","n","Wall of a barrel tube",PN)
t("sleeve","n","Tube part on or between other parts",PN)
t("clamp sleeve","n","Sleeve that compresses the collet",PN)
t("iris","n","Leaves at the drill bottom that close to cut the core",PN)
t("leaf","n","Iris part that closes to cut the core",PN+" Irregular plural: form leaves.",["leaves"])
t("core holder","n","Collet holder at the jig bottom","Quinn's locked text. Part name.")
t("collet holder","n","Holder for the core collets at the jig bottom","Quinn's locked text. Part name.")
t("collet","n","Sleeve that grips a core of one diameter",PN)
t("wing nut","n","Threaded nut with wings that drives the clamp sleeve",PN)
t("nut","n","Threaded fastener part",PN)
t("washer","n","Flat PTFE ring between parts",PN)
t("fastener","n","Bolt, screw, nut or washer",PN)
t("build cube","n","360 mm print volume of the Prusa XL",IN+" STRUCTURE (n) does not name a print volume.")
t("printer","n","3D printer",PN)
t("kerf","n","Rock volume that the iris leaves cut",IN)
t("spherical shell","n","Shell between two spheres",IN,["spherical-shell"])
# Materials
t("aluminum","n","Aluminum","Material name (STE Rule 1.5).")
t("extrusion","n","30-6060 aluminum T-slot profile","Material and stock name (STE Rule 1.5).")
t("plywood","n","Wood sheet of glued layers","Material name (STE Rule 1.5).")
t("marine-grade","adj","Plywood grade with waterproof glue",IN)
t("printed","adj","Made on a 3D printer","Manufacturing process (STE Rule 1.5); no approved adjective names it.")
# Units
for w,g in [("m","Meter"),("mm","Millimeter"),("mA","Milliampere"),("ohm","Ohm"),("mOhm","Milliohm"),("s","Second")]:
    t(w,"n",g,UN)
t("diameter","n","Diameter","Dimension name (technical noun, STE Rule 1.5).")
# Electrical and measurement
t("motor","n","Electric motor","Technical noun (STE Rule 1.5); the dictionary lists motor only as a verb.")
t("geared","adj","With a gearhead",IN)
t("stepper motor","n","Motor that turns in steps",PN,["stepper motors"])
t("board","n","Circuit board",PN)
t("driver","n","Circuit that supplies current to a stepper motor",PN)
t("stepstick","n","Plug-in stepper driver module",PN)
t("enable line","n","Signal line that switches a driver on",IN+" LET (v) is a verb.")
t("Darlington array","n","Chip with eight Darlington transistors",PN)
t("opto input","n","Driver input through an optocoupler",PN,["opto inputs"])
t("common-anode","adj","With all anodes on one supply",IN)
t("series resistor","n","Resistor in line with an input",PN)
t("resistor","n","Resistor",PN)
t("draw","v","Take current or energy from a supply",IN+" MAKE (v) and PULL (v) do not name current draw.",["draws","drew","drawn"])
t("feed","v","Send power to",LOCK+" (lines 81, 83). New copy: use SUPPLY (v).",["feeds","fed"])
t("shunt","n","Low resistor that measures current",PN)
t("distribution block","n","Terminal block that divides one supply to many wires",IN)
t("fuse","n","Fuse",PN)
t("firmware","n","Program on the controller board",PN)
t("home","v","Move to the endstop to set the zero position","Technical verb (STE Rule 1.12); no approved verb names homing.",["homes","homed"])
t("endstop","n","Switch that sets the zero position of a lift motor",PN)
t("star point","n","One point where all grounds connect",IN)
t("terminal","n","Wire connection point",PN)
t("schematic","n","Diagram of parts and connections",IN)
t("power","n","Electrical power","Technical noun (STE Rule 1.5); the dictionary lists power only as a verb. Noun only.")
t("trunk","n","36 V line from PSU1 to the drivers",IN)
t("logger","n","Computer that records the measurements",PN)
t("load cell","n","Sensor that measures force",PN,["load cells","load-cell"])
t("beam load cell","n","Load cell made as a bending beam",PN)
t("load","n","Force on a part","Technical noun: the dictionary gives LOAD (TN).")
t("amplifier","n","Circuit that increases a signal",PN)
t("converter","n","Circuit that changes an analog signal to digital",PN)
t("integrate","v","Sum a value over a range",IN+" ADD (v) does not name integration over an angle.",["integrates","integrated"])
t("rotation angle","n","Angle that the drill turns",IN)
t("energy","n","Energy","Technical noun (STE Rule 1.5).")
t("specific energy","n","Cut energy divided by kerf volume",IN)
t("air close","n","Iris close with no core in the drill",IN)
t("cross-check","n","Second measurement that is compared with the first",IN)
t("baseline","n","Reading with no cut load",IN)
t("signal","n","Electrical value that carries a measurement","Technical noun (STE Rule 1.5).")
t("pressure","n","Force per area","Technical noun (STE Rule 1.5).")
t("runout","n","Radial movement of a turning part from its axis",IN)
t("reaction force","n","Force that a part gives back against a load",IN,["reaction forces"])
t("reaction torque","n","Torque that the core holder gives back",IN)
t("reduction ratio","n","Input turns divided by output turns",IN)
t("dead weight","n","Known mass for calibration",IN,["dead weights"])
# Other
t("bill of materials","n","List of parts with counts",IN)
t("n","n","First letter of the APA no-date mark n.d.","APA citation notation n.d.; the checker reads it as the two words n and d.")
t("d","n","Second letter of the APA no-date mark n.d.","APA citation notation n.d.; the checker reads it as the two words n and d.")
for w,g in [("Avia","HX711 maker"),("Leadshine","DM556 maker"),("Marlin","Printer firmware on the RAMPS board"),
            ("Prusa","Prusa XL maker"),("Texas","INA228 maker (Texas Instruments)"),("Quinn","Author")]:
    t(w,"n",g,PR)
# Step 15.6: copy squawks (step15_ste_squawks.md), Manager ruling
def u(word, pos, gloss, reason, forms=None):
    t(word, pos, gloss, reason, forms, c="15.6")
NW = "Number word; 15.3 precedent (three, five, six, seven, nine concurred). Digits beside Quinn's locked number words break STE Rule 9.4."
MT = "Material name (STE Rule 1.5); METAL (n) loses the material."
u("two","adj","The number 2",NW)
u("four","adj","The number 4",NW)
u("eight","adj","The number 8",NW)
u("degree","n","Unit of angle, 1/360 of a full turn",UN)
u("screw","n","Threaded fastener that goes into a nut or a threaded hole",
  PN+" Noun only. Verb screw is not approved: use TURN (v) or ATTACH (v).")
u("roll-in","adj","T-nut that turns into the slot of an extrusion",IN+" The T-nut type sets the fit in the slot.")
u("brass","n","Copper and zinc alloy",MT)
u("socket","n","Printed part with a hole that a pipe end goes into",PN+" BRACKET (n) is a different frame part (STE Rule 1.11).")
u("drill mounting ring","n","Aluminum plate at the top of the sled that holds the drill",
  "Quinn's locked part name (L11, L24). RING (n) alone is also the bevel ring gear and the planetary ring.")
u("support box","n","Printed housing on the drill mounting ring for a pinion shaft, a drill motor and an iris motor",PN,["support boxes"])
u("box","n","Short name of the support box after first use",PN)
u("bronze","n","Copper and tin alloy",MT)
u("bushing","n","Tube in which a shaft turns",PN+" SLEEVE (n) is the PTFE barrel sleeve (STE Rule 1.11).")
u("module","n","Pitch diameter of a gear divided by its number of teeth",IN+" DIMENSION (n) loses the gear standard.")
u("flexible coupling","n","Flexible part that connects two shafts",PN)
u("steel","n","Iron and carbon alloy",MT)
u("ball","n","Steel sphere that turns between two grooves",PN)
u("pitch diameter","n","Diameter of the circle through the centers of the balls",IN)
u("planet carrier","n","The part of a planetary gear stage on which the planet gears turn",IN+" Quinn approved line 123 word for word (15.4 file line 87).")
u("epoxy","n","Two-part resin that bonds parts","Material name (STE Rule 1.5); no approved noun names an adhesive.")
u("script","n","Computer program that makes a CAD model",IN+" PROGRAM is not approved; SEQUENCE (n) loses the item.")
u("CAD model","n","3D solid model of a part in CAD",IN+" DRAWING (n) loses the 3D solid.")
u("jigsaw","n","Hand power saw with a reciprocal blade",PN+" SAW alone loses the tool type.")
u("template","n","Full-size paper outline that the cut follows",PN)
u("current","n","Flow of electrical charge, in A or mA","Technical noun (STE Rule 1.5); no approved noun names electrical current.")
u("microstep","n","Part of one full motor step",IN+" STEP (n) is the full step.")
u("line","n","Conductor that carries one signal",IN+" Quinn's locked 'enable line' (L28). SIGNAL (n) is the data.")
u("channel","n","One input and output path of a device","Technical noun: the dictionary gives CHANNEL (TN).")
u("mW","n","Milliwatt",UN)
u("wire","n","Electrical conductor",PN+" Noun only. Verb wire is not approved: use ATTACH (v) or CONNECT (v).")
u("force","n","Push or pull on a part, in N","Technical noun: the dictionary gives FORCE (TN). Noun only. Verb force is not approved: use PUSH (v).")
u("marker","n","Text that Marlin sends to mark a time in the log",IN+" SIGNAL (n) is an electrical value.")
u("rpm","n","Revolutions per minute",UN)
u("kg","n","Kilogram",UN)
u("mV","n","Millivolt",UN)
u("address","n","Number that identifies a device on the I2C bus","Technical noun (STE Rule 1.5); no approved noun names a bus address.")
u("radius","n","Distance from the center to the surface of a circle or sphere",
  "Dimension name (technical noun, STE Rule 1.5). DIAMETER (n) changes the values. Irregular plural: form radii.",["radii"])
u("laboratory","n","Facility that tests the rock samples","Technical noun (STE Rule 1.5); no approved noun names a test facility.")
u("cut","n","One core capture by the drill: core cut, cut energy, cut torque",
  IN+" Open since 15.3b. The dictionary approves CUT as a verb only; the noun names the measured event in Quinn's locked text (L37, L42) and the copy.")
# Locked general words: stay as Quinn wrote them
L = {"achieved":"v","actuate":"v","addition":"n","ahead":"adv","already":"adv","amount":"n","appropriately":"adv",
"attachment":"n","been":"v","both":"adj","built":"v","carried":"v","carries":"v","carry":"v","class":"n",
"consists":"v","cover":"v","custom":"adj","designed":"v","developed":"v","even":"adv","every":"adj",
"fabricated":"v","family":"n","figure":"n","five":"adj","form":"v","hardware":"n","integral":"adj",
"interstitial":"adj","join":"v","labelled":"v","mean":"adj","nine":"adj","old":"adj","over":"prep","own":"adj",
"page":"n","per":"prep","precise":"adj","provides":"v","reaches":"v","relative":"adj","rotate":"v","run":"v",
"scales":"n","second":"adj","section":"n","separate":"adj","seven":"adj","share":"v","single":"adj","six":"adj",
"size":"n","sized":"adj","spread":"n","sweep":"v","table":"n","takes":"v","team":"n","threaded":"adj",
"three":"adj","ultra":"adj","under":"prep","whole":"adj","within":"prep","zero":"n"}
for w,p in L.items():
    rows.append({"word": w, "pos": p, "approved": True, "source": "project", "squawked_by": E,
                 "manager_concurred": C, "reason": LOCK, "gloss": "", "forms": []})
out = {"_about": "Project words for the core cutter test jig report: squawked by the team, concurred by the Manager. Read by scripts/check_ste.py --project.",
       "entries": rows}
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(rows), "entries;", sum(r["reason"] != LOCK for r in rows), "terms;", len(L), "locked")
