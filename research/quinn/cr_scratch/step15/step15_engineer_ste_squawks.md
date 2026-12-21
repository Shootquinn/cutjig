# Step 15.3 group squawk: project terms in Quinn's outline (STE pilot)

Run: 2026-12-21T02:34:27-08:00. Engineer. Input: `research/quinn/cr_scratch/step15/outline_stripped.md` (`lockspans.py --strip report_outline.md`). Report: `research/quinn/cr_scratch/step15/step15_engineer_check_ste_outline.md` (no `--project`).

Manager ruling start: 2026-12-21T02:40:01-08:00. Manager ruling end: 2026-12-21T02:41:41-08:00.

## Counts

| Rule | FLAG rows |
|---|---|
| NOTAPPROVED | 65 |
| UNLISTED | 406 |
| POS | 3 |
| ING | 18 |
| CONTRACTION | 0 |
| CLUSTER | 9 |
| SEMICOLON | 0 |
| LENGTH | 9 |
| PARAGRAPH | 1 |
| Total | 511 |

FLAG rows match the Manager baseline (511; UNLISTED 406 rows, 170 distinct). Distinct NOTAPPROVED words: 45 (Manager baseline 43, same 65 rows; this count reads the match word of each FLAG row).

| Set | UNLISTED words | NOTAPPROVED words | Total |
|---|---|---|---|
| Project terms | 132 | 16 | 148 |
| Locked general words | 38 | 29 | 67 |
| All | 170 | 45 | 212 |

Squawk rows: 119. Each flagged word is in one set. The rule-hit column lists the flagged words that each row covers. A word in two rows (holder, capture, reaction) is part of two terms.

## Squawk table


### Parts

| Word | POS | Rule hit | First line | Cause | Approved alternative that does not work | Gloss | Manager ruling |
|---|---|---|---|---|---|---|---|
| jig | n | UNLISTED (jig) | 9 | Name of the test rig | No approved noun names a test fixture; EQUIPMENT names any unit | Test rig that holds the core and the drill || CONCUR |
| core cutter | n | UNLISTED (cutter) | 9 | Name of the drill under test | TOOL (n) names any tool | Drill that cuts a rock core and closes the iris on it || CONCUR |
| core | n | UNLISTED (core, cores) | 9 | Rock cylinder the drill cuts | SAMPLE names any specimen; core is the industry name (Rule 1.8) | Cylinder of rock that the drill cuts || CONCUR |
| frame | n | UNLISTED (frame) | 11 | Extrusion structure of the jig | STRUCTURE names any assembly | Extrusion structure that holds the columns and top triangle || CONCUR |
| base | n | NOTAPPROVED (base) | 15 | Bottom part of the frame and of the sled (sled base) | BOTTOM (n): line 33 uses bottom for the location and base for the part; USE is a verb | Lowest structure of the frame or of the sled || CONCUR |
| column | n | UNLISTED (column, columns) | 15 | Vertical frame extrusion | No approved noun names a vertical member | Vertical 1.5 m extrusion of the frame || CONCUR |
| top bar | n | UNLISTED (bars) | 15 | Horizontal extrusion at the frame top | No approved noun names a bar | 1 m extrusion at the top of the frame || CONCUR |
| top triangle | n | UNLISTED (triangle) | 15 | Removable top of the frame | No approved noun names the shape | Three top bars that make the removable top of the frame || CONCUR |
| bracket | n | UNLISTED (brackets) | 17 | Printed joint part | No approved noun names a bracket | Part that attaches two extrusions or a rail block to the sled || CONCUR |
| linear motion system | n | NOTAPPROVED (motion) | 9 | Lift system of the sled | MOVEMENT (n): linear movement system is not the industry name (Rule 1.8) | Rails, leadscrews and lift motors that move the sled || CONCUR |
| rail | n | UNLISTED (rail, rails) | 9 | Linear guide rail | No approved noun names a guide rail | Linear guide rail on a column || CONCUR |
| bearing block | n | UNLISTED (blocks) | 33 | Carriage on a linear rail | No approved noun names a rail carriage | Carriage that moves along a linear rail || CONCUR |
| leadscrew | n | UNLISTED (leadscrew, leadscrews) | 9 | Lift screw | SCREW is listed only as a verb (not approved) | Threaded shaft that lifts the sled || CONCUR |
| lead nut | n | UNLISTED (lead, nuts) | 33 | Nut on the leadscrew | NUT alone names a fastener | Nut on the sled base that the leadscrew turns in || CONCUR |
| sled | n | UNLISTED (sled) | 9 | Carriage that holds the drill | No approved noun names the carriage | Plywood base, pipes and mounting ring that carry the drill || CONCUR |
| capture stroke | n | NOTAPPROVED (stroke) | 31 | Sled travel for one core | TRAVEL (n): stroke is the industry name for a set travel (Rule 1.8) | 500 mm sled travel that takes one core || CONCUR |
| core capture | n | UNLISTED (capture) | 33 | Process: the drill takes the core into the barrels | No approved noun names the process | Drill travel and iris close that take a core || CONCUR |
| pipe | n | UNLISTED (pipe) | 33 | PVC pipe of the sled | No approved noun names a pipe | Schedule 40 PVC pipe between the sled base and the mounting ring || CONCUR |
| ring | n | UNLISTED (ring) | 9 | Ring gear, bevel ring and mounting ring | No approved noun names a ring | Annular part: gear ring or drill mounting ring || CONCUR |
| plate | n | UNLISTED (plate) | 33 | Aluminum plate stock | SHEET names thinner stock | Flat aluminum stock of the drill mounting ring || CONCUR |
| stabilizer collar | n | UNLISTED (stabilizer, collar) | 33 | Lower sled ring that limits runout | No approved noun names the part | Ring on the sled base that limits drill runout || CONCUR |
| pinion | n | UNLISTED (pinion, pinions) | 9 | Small gear on a motor | GEAR alone does not name the small gear | 16-tooth gear that turns a bevel ring || CONCUR |
| shaft | n | UNLISTED (shaft, shafts) | 35 | Pinion shaft | No approved noun names a shaft | 12 mm shaft that carries a pinion || CONCUR |
| support | n, v | UNLISTED (supports) | 33 | Part (shaft support, line 65) and verb (line 33) | SUPPORT (TN), HOLD (v): the dictionary names support as a technical noun | Printed part that holds a pinion shaft || CONCUR noun (SUPPORT is a TN in the dictionary). Verb: use HOLD (v) in new copy; Quinn's locked 'supports' stays. |
| drill | n | UNLISTED (drill) | 9 | The core drill | No approved noun names the drill | Core drill under test || CONCUR |
| drive | n, v | NOTAPPROVED (drive); UNLISTED (drive, drives) | 39 | Drive train (n, line 39); motor turns gear (v, lines 45, 59, 77) | MOVE, OPERATE (v): no noun alternative; turn loses the power path | Motor and gear train that turns a part || CONCUR noun (drive train). Verb: use TURN (v) or OPERATE (v) in new copy; Quinn's locked verb uses stay. |
| bolt | v | UNLISTED (bolts) | 41 | Flange attaches with bolts (line 41) | ATTACH (v) loses the fastener type | Attach with bolts || CONCUR as noun (line 41 'bolts' is Quinn's locked text). Verb (STE Rule 1.7): use ATTACH (v) with bolts in new copy. |
| back cap | n | NOTAPPROVED (cap) | 41 | Top housing of the drill | SEAL (v) is a verb; the dictionary lists CAP as a technical noun | Housing at the drill top that contains the gearbox || CONCUR |
| gearbox | n | UNLISTED (gearbox) | 9 | Iris gearbox | No approved noun names a gearbox | Gear set in the back cap || CONCUR |
| compound planetary gearbox | n | UNLISTED (compound, planetary) | 9 | Two-stage iris gearbox | No approved noun names the type | Two-stage planetary gearbox, 16 to 1 || CONCUR |
| bevel | n | UNLISTED (bevel) | 9 | Bevel gear (drill bevel, bevel ring, bevel-gear) | No approved noun names a bevel gear | 96-tooth bevel ring gear || CONCUR |
| gear | n | UNLISTED (gear, gears) | 35 | Gear | No approved noun names a gear | Toothed wheel || CONCUR |
| teeth | n | UNLISTED (teeth) | 43 | Gear teeth | No approved noun names a tooth | Teeth of a gear || CONCUR: entry 'tooth' (n), form 'teeth'. |
| ball bearing | n | UNLISTED (ball) | 47 | Bearing between the bevel gears | BEARING alone is an ING hit | Ball bearing that carries vertical force between the bevel gears || CONCUR |
| stage | n | NOTAPPROVED (stage) | 49 | Gear stage of the gearbox | STEP (n) names a procedure step (Rule 1.8) | One sun, planet and ring set || CONCUR |
| sun | n | UNLISTED (sun) | 49 | Sun gear | No approved noun names a sun gear | Center gear of a planetary stage || CONCUR |
| planet | n | UNLISTED (planets) | 49 | Planet gear | No approved noun names a planet gear | Gear that turns between the sun and the ring || CONCUR |
| spider | n | UNLISTED (spider) | 51 | Planet carrier | No approved noun names a planet carrier | Output planet carrier that turns the inner barrel || CONCUR |
| barrel | n | UNLISTED (barrel, barrels) | 9 | Inner and outer drill tube | No approved noun names a barrel | Inner or outer drill tube || CONCUR |
| tube | n | UNLISTED (tubes) | 53 | Aluminum tube stock | No approved noun names tube stock | Aluminum tube of a barrel || CONCUR |
| wall | n | UNLISTED (walls) | 53 | Tube wall | No approved noun names a wall | 1/8 in wall of a barrel || CONCUR |
| sleeve | n | UNLISTED (sleeve) | 53 | PTFE sleeve and clamp sleeve | No approved noun names a sleeve | Tube part on or between other parts || CONCUR |
| clamp sleeve | n | UNLISTED (clamp) | 59 | Core holder sleeve | CLAMP is listed only as a verb (ATTACH, PUT) | Sleeve that compresses the collet || CONCUR |
| iris | n | UNLISTED (iris) | 9 | Core-severing iris | No approved noun names the mechanism | Leaves at the drill bottom that close to cut the core || CONCUR |
| leaves | n | UNLISTED (leaves) | 109 | Iris leaves (plural of leaf; entry needs form leaves) | No approved noun names an iris leaf | Iris parts that close to cut the core || CONCUR: entry 'leaf' (n), form 'leaves'. |
| core holder | n | UNLISTED (holder) | 11 | Part that holds the core | No approved noun names the part | Collet holder at the jig bottom || CONCUR (Quinn's locked text). |
| collet holder | n | UNLISTED (holder) | 9 | Same item as core holder (line 9) | No approved noun names the part | Core holder || CONCUR (Quinn's locked text). |
| collet | n | UNLISTED (collet, collets) | 9 | Core collet | No approved noun names a collet | Sleeve that grips a core of one diameter || CONCUR |
| wing nut | n | UNLISTED (wing, nut) | 59 | Clamp nut | NUT alone names any nut | Threaded nut with wings that drives the clamp sleeve || CONCUR |
| washer | n | UNLISTED (washers) | 65 | PTFE washer | No approved noun names a washer | Flat PTFE ring between parts || CONCUR |
| fastener | n | UNLISTED (fasteners) | 63 | Bolts and screws (Table 1) | No approved noun names the class | Bolt, screw, nut or washer || CONCUR |
| build cube | n | NOTAPPROVED (build); UNLISTED (cube) | 67 | Printer build volume | STRUCTURE (n), ASSEMBLE (v): neither names a print volume | 360 mm print volume of the Prusa XL || CONCUR |
| printer | n | UNLISTED (printer) | 67 | 3D printer | No approved noun names a printer | 3D printer || CONCUR |
| kerf | n | UNLISTED (kerf) | 109 | Cut volume | No approved noun names a kerf | Rock volume that the iris leaves cut || CONCUR |
| spherical shell | n | UNLISTED (shell) | 109 | Kerf shape | No approved noun names the shape | Shell between two spheres || CONCUR |

### Materials

| Word | POS | Rule hit | First line | Cause | Approved alternative that does not work | Gloss | Manager ruling |
|---|---|---|---|---|---|---|---|
| aluminum | n | UNLISTED (aluminum) | 9 | Material | No approved noun names the metal | Aluminum || CONCUR |
| extrusion | n | UNLISTED (extrusion) | 9 | 30-6060 aluminum profile | No approved noun names the profile | 30-6060 aluminum T-slot profile || CONCUR |
| plywood | n | UNLISTED (plywood) | 33 | Sled base material | No approved noun names the material | Wood sheet of glued layers || CONCUR |
| marine-grade | adj | UNLISTED (marine, grade) | 65 | Plywood grade | No approved adjective names the grade | Plywood grade with waterproof glue || CONCUR |
| printed | adj | UNLISTED (printed) | 9 | 3D-printed part | No approved adjective names the process | Made on a 3D printer || CONCUR |

### Units

| Word | POS | Rule hit | First line | Cause | Approved alternative that does not work | Gloss | Manager ruling |
|---|---|---|---|---|---|---|---|
| m | n | UNLISTED (m) | 15 | Unit: meter (also N m) | None: unit symbol | Meter || CONCUR |
| mm | n | UNLISTED (mm) | 9 | Unit: millimeter | None: unit symbol | Millimeter || CONCUR |
| mA | n | UNLISTED (ma) | 79 | Unit: milliampere | None: unit symbol | Milliampere || CONCUR |
| ohm | n | UNLISTED (ohm) | 79 | Unit: ohm | None: unit name | Ohm || CONCUR |
| mOhm | n | UNLISTED (mohm) | 103 | Unit: milliohm | None: unit symbol | Milliohm || CONCUR |
| s | n | UNLISTED (s) | 81 | Unit: second (samples/s) | None: unit symbol | Second || CONCUR |
| diameter | n | UNLISTED (diameter) | 9 | Core diameter | No approved noun names a diameter | Diameter || CONCUR |

### Electrical and measurement

| Word | POS | Rule hit | First line | Cause | Approved alternative that does not work | Gloss | Manager ruling |
|---|---|---|---|---|---|---|---|
| motor | n | NOTAPPROVED (motor); UNLISTED (motors) | 9 | Stepper motor | Dictionary lists motor only as a verb (not approved) | Electric motor || CONCUR |
| geared | adj | UNLISTED (geared) | 9 | Motor with a gearhead | No approved adjective | With a gearhead || CONCUR |
| stepper motor | n | UNLISTED (stepper) | 71 | Motor type | MOTOR alone loses the type | Motor that turns in steps || CONCUR |
| board | n | UNLISTED (board) | 71 | RAMPS circuit board | No approved noun names a circuit board | Circuit board || CONCUR |
| driver | n | UNLISTED (driver, drivers) | 73 | Stepper driver | No approved noun names a motor driver | Circuit that supplies current to a stepper motor || CONCUR |
| stepstick | n | UNLISTED (stepstick) | 83 | Small stepper driver | No approved noun names the module | Plug-in stepper driver module || CONCUR |
| enable line | n | NOTAPPROVED (enable); UNLISTED (line) | 75 | Driver enable signal | LET (v) is a verb; enable is the industry signal name | Signal line that switches a driver on || CONCUR |
| Darlington array | n | UNLISTED (array) | 77 | ULN2803A | No approved noun names the chip | Chip with eight Darlington transistors || CONCUR |
| opto input | n | UNLISTED (opto) | 77 | Optocoupler input | No approved noun names the input | Driver input through an optocoupler || CONCUR |
| common-anode | adj | NOTAPPROVED (common); UNLISTED (anode) | 77 | Wiring type | SAME (adv) does not name the wiring | With all anodes on one supply || CONCUR |
| series resistor | n | UNLISTED (series, resistor) | 79 | Input resistor | No approved noun names a resistor | Resistor in line with an input || CONCUR |
| draw | v | UNLISTED (draws, drawn) | 79 | Current or energy that a load takes | No approved verb names current draw | Take current or energy from a supply || CONCUR |
| feed | v | UNLISTED (feeds) | 81 | Supply sends power to a load | SUPPLY (v) is approved but loses the circuit path | Send power to || Locked text only: entry so Quinn's 'feeds' does not flag. New copy: use SUPPLY (v). |
| shunt | n | UNLISTED (shunt) | 81 | Current shunt S1 | No approved noun names a shunt | Low resistor that measures current || CONCUR |
| distribution block | n | NOTAPPROVED (distribution, block) | 81 | DB1 | SUPPLY (n) names the source | Terminal block that divides one supply to many wires || CONCUR |
| fuse | n | UNLISTED (fuse, fuses) | 81 | Driver fuse | No approved noun names a fuse | Fuse || CONCUR |
| firmware | n | UNLISTED (firmware) | 85 | Marlin firmware | No approved noun names firmware | Program on the controller board || CONCUR |
| home | v | UNLISTED (homes) | 85 | Firmware moves a motor to its endstop | No approved verb names homing | Move to the endstop to set the zero position || CONCUR |
| endstop | n | UNLISTED (endstop) | 85 | Limit switch on a column | No approved noun names an endstop | Switch that sets the zero position of a lift motor || CONCUR |
| star point | n | UNLISTED (star) | 87 | Ground star point | No approved noun names the point | One point where all grounds connect || CONCUR |
| terminal | n | UNLISTED (terminal) | 87 | -V terminal of PSU1 | No approved noun names a terminal | Wire connection point || CONCUR |
| schematic | n | UNLISTED (schematic) | 11 | Figure type | No approved noun names a schematic | Diagram of parts and connections || CONCUR |
| power | n | NOTAPPROVED (power); UNLISTED (power) | 27 | Electrical power | SUPPLY (v) is a verb | Electrical power || CONCUR |
| trunk | n | UNLISTED (trunk) | 103 | 36 V main line | No approved noun names the line | 36 V line from PSU1 to the drivers || CONCUR |
| logger | n | UNLISTED (logger) | 87 | Raspberry Pi logger | RECORD is a verb; no approved noun names a logger | Computer that records the measurements || CONCUR |
| load cell | n | UNLISTED (cell) | 95 | Torque sensor | No approved noun names a load cell | Sensor that measures force || CONCUR |
| beam load cell | n | UNLISTED (beam) | 95 | Load cell type | LOAD CELL alone loses the type | Load cell made as a bending beam || CONCUR |
| load | n | NOTAPPROVED (load); UNLISTED (load) | 35 | Force on a part (line 35) | INSTALL (v) is a verb; the dictionary lists LOAD as a technical noun | Force on a part || CONCUR |
| amplifier | n | UNLISTED (amplifier) | 97 | HX711 | No approved noun names an amplifier | Circuit that increases a signal || CONCUR |
| converter | n | UNLISTED (converter) | 119 | Analog-to-digital converter (References) | No approved noun names a converter | Circuit that changes an analog signal to digital || CONCUR |
| integrate | v | UNLISTED (integrates) | 95 | Logger sums torque over angle | SUM (n), ADD (v) do not name integration over an angle | Sum a value over a range || CONCUR |
| rotation angle | n | NOTAPPROVED (rotation); UNLISTED (angle) | 95 | Drill turn angle | TURN (v) is a verb; rotation angle is the industry name | Angle that the drill turns || CONCUR |
| energy | n | UNLISTED (energy) | 95 | Cut energy | No approved noun names energy | Energy || CONCUR |
| specific energy | n | NOTAPPROVED (specific) | 111 | Energy per kerf volume | SPECIFIED (adj) changes the meaning | Cut energy divided by kerf volume || CONCUR |
| air close | n | UNLISTED (air) | 99 | Iris close with no core | No approved noun names the test | Iris close with no core in the drill || CONCUR |
| cross-check | n | UNLISTED (cross) | 103 | Second energy measurement | CHECK (n) alone loses the second route | Second measurement that is compared with the first || CONCUR |
| baseline | n | UNLISTED (baseline) | 113 | Table B1 row | No approved noun names a baseline | Reading with no cut load || CONCUR |
| signal | n | UNLISTED (signal) | 113 | Table B1 row | No approved noun names a signal | Electrical value that carries a measurement || CONCUR |
| pressure | n | UNLISTED (pressure) | 59 | Collet clamp pressure | No approved noun names pressure | Force per area || CONCUR |
| runout | n | UNLISTED (runout) | 33 | Drill wobble | No approved noun names runout | Radial movement of a turning part from its axis || CONCUR |
| reaction force | n | UNLISTED (forces, reaction) | 47 | Vertical bearing force | No approved noun names a force | Force that a part gives back against a load || CONCUR |
| reaction torque | n | UNLISTED (reaction) | 113 | Core holder torque (Table B1) | TORQUE alone loses the source | Torque that the core holder gives back || CONCUR |
| reduction ratio | n | UNLISTED (reduction, ratio) | 49 | Gear ratio | No approved noun names a ratio | Input turns divided by output turns || CONCUR |
| dead weight | n | UNLISTED (dead) | 101 | Calibration mass | WEIGHT alone loses the use | Known mass for calibration || CONCUR |

### Other

| Word | POS | Rule hit | First line | Cause | Approved alternative that does not work | Gloss | Manager ruling |
|---|---|---|---|---|---|---|---|
| bill of materials | n | UNLISTED (bill) | 63 | Section 7 and Table 1 name | LIST is a technical noun only; bill of materials is the industry name (Rule 1.8) | List of parts with counts || CONCUR |
| n.d. | n | UNLISTED (n, d) | 67 | APA 'no date' in citations (entries n and d) | None: citation notation | No date (APA) || CONCUR: entries 'n' and 'd' (the checker splits n.d. at the periods). |
| Avia | n | UNLISTED (avia) | 97 | Avia Semiconductor (References) | None: proper noun | HX711 maker || CONCUR |
| Leadshine | n | UNLISTED (leadshine) | 79 | Leadshine (References) | None: proper noun | DM556 maker || CONCUR |
| Marlin | n | UNLISTED (marlin) | 85 | Marlin firmware | None: proper noun | Printer firmware on the RAMPS board || CONCUR |
| Prusa | n | UNLISTED (prusa) | 67 | Prusa Research (References) | None: proper noun | Prusa XL maker || CONCUR |
| Texas | n | UNLISTED (texas) | 103 | Texas Instruments (References) | None: proper noun | INA228 maker || CONCUR |
| Quinn | n | UNLISTED (quinn) | 5 | Author name, byline line 5 | None: proper noun | Author || CONCUR |

## Locked general words

67 words. They stay inside Quinn's locked spans. The copy does not use them outside locked text.

achieved, actuate, addition, ahead, already, amount, appropriately, attachment, been, both, built, carried, carries, carry, class, consists, cover, custom, designed, developed, even, every, fabricated, family, figure, five, form, hardware, integral, interstitial, join, labelled, mean, nine, old, over, own, page, per, precise, provides, reaches, relative, rotate, run, scales, second, section, separate, seven, share, single, six, size, sized, spread, sweep, table, takes, team, threaded, three, ultra, under, whole, within, zero

## ING, CLUSTER, LENGTH, POS and PARAGRAPH rows

ING 18, CLUSTER 9, LENGTH 9, POS 3, PARAGRAPH 1: all in Quinn's locked text. They stay as written.
