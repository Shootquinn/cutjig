# Step 19.1b The Engineer: QMOD read and Tables 1, A1, B1

Date 2026-12-21. Brief `step19/step19_prompt_engineer_qmod_release.md`; its ORCHESTRATOR RULING header governs (TASK 2 struck).

## Corrections to the brief

1. TASK 2 struck (ruling header). No file in `release/`, `ASSEMBLY.md`, `params.yaml` or `report_assumptions.md` changed. No `release_pre19/` copies, no echo search, no `release_check.py` run, no `step19_engineer_release_check.txt`. Rows D-N1, D-N2, SE-9 and SE-N2a go to the Step 20 list for Quinn.
2. `report_draft_final.md` does not exist at 19.1b. The tables are for the Editor to place under the Table 1, A1 and B1 comments (`report_draft_editor.md` lines 151, 228, 287) when 19.2 writes the final file.
3. D-F2 premise. The 225.5 x 225.5 mm figure is the axis-aligned bounding box of the wing nut (QMOD x and y -112.76 to 112.76). The two long wings point at azimuth -56.5 and 123.5 degrees, off the x and y axes, so the box cuts them. The tip-to-tip width is 230.43 mm. Report line 143 "230 mm" is correct to 1 mm; to 0.5 mm it is 230.5 mm.
4. RESULT B (below) conflicts with `release/instrumentation_plan.md` line 67: "The holder rotary mount under the sample holder is in Quinn's Fusion model". The QMOD STEP (export 2026-12-16) has no rotary mount, no arm and no load-cell body. Locked L37, Table A1 row "Beam load cell" and Table B1 still state the 50 mm arm under the core holder, from the instrumentation plan. Under findings row SE-1 result B, L37 and Appendix B stand and G4 goes to the Step 20 list.
5. Table 1 takes four rows from outside the named Built and Bought tables: iris motor (top-end BOM Proxies, TB-28), stabilizer collar part (QMOD te_barrel_collar_a group, report line 73, `release/bom.md` line 133), plywood sheet (`release/bom.md` Stock, line 94) and corner bracket (Carlos's elbow, 3, `research/quinn/gameplan.md` line 1383). Without them Table 1 omits parts the report body names. The release `top_gusset` row (6) is out: the QMOD has Carlos's elbow at the corners (findings P4).
6. Table 1 gives the inner barrel no length. The release saw length 736.91 mm and the QMOD 732.41 mm disagree (findings P2); the report carries 732.4 mm at line 129.

## QMOD read (TASK 1)

Extract: `C:\Users\QUINNM~1\AppData\Local\Temp\qmod19\CUT JIG - QMOD.step` (outside the repo, not committed), 143,116,162 bytes, sha256 1a831e6dda4b4fc66aadc5e1d2c7fcd4b779979a5e6d82e91a20709c167086e6. Product tree from the STEP text (PRODUCT and NEXT_ASSEMBLY_USAGE_OCCURRENCE entities, 166 occurrences). Geometry from FreeCAD 1.1.4 `Import.insert`, global placements, scripts and logs in the same temp folder (`qmod19_scripts/read.py`, `read2.py`; `qmod19/read_log.txt`, `read2_log.txt`). All coordinates global, mm.

### 1a. Core holder (SE-1, D-F5)

RESULT B: no rotary mount under the collet holder.

Evidence. The STEP product tree gives group CHRISTMAS TREE STAND (the core holder) 14 children: stand_saddle_plus, stand_saddle_minus, washer, wingnut, holder, saddle_bar_minus, saddle_bar_plus, 7 collets, and one unnamed body (FreeCAD label SOLID002). No product in the 166-occurrence tree carries a bearing, turntable, rotary, arm or load-cell name. A FreeCAD pass over every body with z min under 350 and centre within 300 of the drill axis found only these bodies, the frame base parts, the three lower rails and the three rail stops. SOLID002 is 1 solid.

| Body (QMOD) | Report name | x | y | z | Tag |
|---|---|---|---|---|---|
| t_stem (FRAME) | 644 mm extrusion of the base T | -30.00 to 30.00 | -518.50 to 125.50 | 21.05 to 81.05 | MEASURED |
| stand_saddle_plus / _minus | core holder bracket (2) | ±30.00 to ±115.50 | -78.82 to 13.31 | 26.00 to 108.50 | MEASURED |
| SOLID002 | collet holder (release `stand_receiver`) | -106.07 to 106.07 | -106.07 to 106.07 | 81.05 to 281.15 | MEASURED |
| saddle_bar_plus / _minus | bracket plate (2) | ±90.00 to ±123.50 | -14.00 to 14.00 | 90.00 to 113.00 | MEASURED |
| collet_100p0 (in place) | collet | -78.60 to 78.60 | -78.60 to 78.60 | 109.05 to 221.05 | MEASURED |
| holder | clamp sleeve | -90.66 to 90.66 | -90.66 to 90.66 | 118.14 to 308.89 | MEASURED |
| wingnut | wing nut | -112.76 to 112.76 | -112.76 to 112.76 | 241.95 to 302.14 | MEASURED |
| washer | PTFE washer | -86.06 to 86.06 | -86.06 to 86.06 | 294.14 to 295.44 | MEASURED |

Z order, bottom to top: stem top face z 81.05, collet holder bottom z 81.05, collet 109.05, clamp sleeve 118.14, wing nut 241.95, PTFE washer 294.14 to 295.44, collet holder top 281.15, clamp sleeve top 308.89. The six other collets sit off the axis at y -878.60 to -721.40 (storage positions).

The collet holder sits on the top face of the 644 mm extrusion: its bottom z 81.05 equals the stem top z 81.05 (DERIVED), its centre is on the drill axis, and its footprint y -106.07 to 106.07 is inside the stem length (-518.50 to 125.50), clear of the crossbar SOLID003 (y 125.50 to 185.50). Stem length 125.50 - (-518.50) = 644.00 mm (MEASURED). The two core holder brackets lie against the two sides of the stem (x ±30.00) and rise to z 108.50, above the collet holder bottom. D-F5 result B text applies: "The collet holder attaches to the 644 mm extrusion of the base T."

### 1b. Wing nut (D-F2)

Axis: global Z through x 0, y 0 (thread-side cylinder faces r 82.50 and r 86.36, centre 0, 0, MEASURED). Largest tip-to-tip width normal to the axis: 230.43 mm (MEASURED, tessellation 0.02 mm, max chord of the projected points), between two opposite wings at r 115.21 mm, azimuth -56.5 and 123.5 degrees. The other two wings reach r 112.84 mm. Edge discretisation at 0.05 mm gives the same r 115.213. Value for line 143: 230.5 mm (230.43 to the nearest 0.5 mm). Matches the step13 record (r 115.2, 230.4).

### 1c. Iris position (SE-6)

| Body (QMOD) | z min | z max | Tag |
|---|---|---|---|
| IRIS WORKINGS (103 bodies) | 901.35 | 1000.15 | MEASURED |
| OUTER BARREL tube (SOLID006, r 76.20) | 903.89 | 1694.39 | MEASURED |
| INNER BARREL (r 69.85) | 980.48 | 1712.89 | MEASURED |
| TEFLON BARREL SLEEVE | 1012.39 | 1616.39 | MEASURED |

The iris is at the bottom ends of both barrels: the iris workings start 2.54 mm below the outer barrel bottom end and end 19.67 mm above the inner barrel bottom end (DERIVED). No report sentence uses it (findings P1, SE-6).

## Tables (TASK 3)

File: `step19/step19_engineer_tables.md`. Table 1: 75 rows in five classes (Whole extrusion 4, Plate that a jigsaw cuts 2, Cut sheet 5, Printed part 29, Supplied part 35). Table A1: 14 rows. Table B1: 4 rows by 2 columns.

### Table 1 class mapping

Jig, `release/bom.md` Built parts (line, row → class, Table 1 part):

| Line | Row | Class | Table 1 part |
|---|---|---|---|
| 13 | cage_block | Supplied part | Bearing block |
| 14 | cage_bracket | Printed part | Bearing block bracket |
| 15 | collet | Printed part | Collet |
| 16 | column | Whole extrusion | Column |
| 17 | drill_ring | Plate that a jigsaw cuts | Drill mounting ring |
| 18 | foot_saddle | Printed part | Column bracket |
| 19 | holder | Printed part | Clamp sleeve |
| 20 | jackscrew | Supplied part | Leadscrew |
| 21 | lift_nut | Supplied part | Lead nut |
| 22 | liftmotor (3 motors + 3 couplings) | Supplied part | Lift motor; Flexible coupling, lift motor |
| 23 | link_pipe | Supplied part | PVC pipe |
| 24 | link_socket | Printed part | Pipe socket |
| 25 | motor_bracket | Supplied part | Lift motor bracket |
| 26 | rail (3 whole + 3 cut) | Supplied part | Linear rail, 1200 mm; Linear rail, 200 mm |
| 27 | rail_stop | Printed part | Rail stop |
| 28 | saddle_bar | Printed part | Bracket plate, core holder |
| 29 | screw_support | Printed part | Screw support |
| 30 | stabilizer_ring | Plate that a jigsaw cuts | Sled base |
| 31 | stand_receiver | Printed part | Collet holder |
| 32 | stand_saddle | Printed part | Core holder bracket |
| 33 | t_crossbar | Whole extrusion | Base extrusion, 952 mm |
| 34 | t_joint | Printed part | Base T bracket |
| 35 | t_stem | Whole extrusion | Base extrusion, 644 mm |
| 36 | top_bar | Whole extrusion | Top bar |
| 37 | top_guide | Printed part | Top guide |
| 38 | top_gusset | out | QMOD has Carlos's elbow (Corner bracket, 3) |
| 39 | vwheel | Supplied part | V-wheel |
| 40 | washer | Cut sheet | PTFE washer |
| 41 | wingnut | Printed part | Wing nut |

Jig, `release/bom.md` Bought (line → disposition): 49 Ball bearing, 6000-2RS; 50 merged with line 25; 51 merged with line 22; 52, 53 Bronze bushing (with TB-08); 54 Sun shaft bushing (with TB-22); 55 Flexible coupling, drill motor (with TB-09); 56 Flexible coupling, iris motor (with TB-09); 57 stock for Drill pinion shaft; 58 stock for Iris pinion shaft; 59 stock for Sled base; 60 stock for Drill mounting ring; 61 merged with line 20; 62 merged with line 21; 63 merged with line 22; 64 Drill motor; 65 Driver, DM556; 66 Stepstick adapter; 67 Darlington array; 68 Resistor 680 ohm, out (small hardware, line 68 note; in Table A1); 69 Power monitor; 70 Shunt; 71 Amplifier; 72 Beam load cell; 73 Distribution block; 74 Logger; 75 Power supply, 36 V; 76 Power supply, 12 V; 77 merged with line 26; 78 merged with line 13; 79 merged with line 39; 80 Outer barrel; 81 Inner barrel; 82 stock for PTFE washer and PTFE sleeve (Cut sheet); 83 stock for the whole extrusions; 84 merged with line 23. Stock table: line 94 Plywood sheet (Supplied part); lines 92, 93 (steel washer plates, floor strips) out as small hardware and shop stock. Fasteners table (lines 102 to 145) out.

Top end, `release/topend/bom.md`: TB-01 Drill bevel, TB-02 Iris bevel, TB-03 Iris flange, TB-05 Drill pinion, TB-06 Iris pinion, TB-10 Support box, TB-11 Back cap, TB-12 Gearbox ring gears, TB-13 Input planet, TB-14 Output planet, TB-15 Input spider, TB-16 Output spider, TB-17 Planet carrier ring, TB-18 Sun shaft: Printed part. TB-07 Drill pinion shaft and Iris pinion shaft, TB-21 Iris drive shaft: Supplied part (cut from rod or bar). TB-23 Planet washer, TB-24 Gearbox washer, TB-25 Planet plate: Cut sheet. TB-04 Steel ball, TB-08 Bronze bushing, TB-09 couplings, TB-22 Sun shaft bushing: Supplied part. TB-19, TB-20, TB-26, TB-27 (pins and dowels): out. TB-28 Iris motor: Supplied part (correction 5). TB-29 and TB-30 to TB-43: out (fasteners). TB-44 to TB-47: stock for TB-07, TB-21, TB-24, TB-25.

Name notes for the Editor. Term-list names that give UNLISTED words take the report-body name: foot saddle → Column bracket (report line 34 "printed bracket ... bottom of each column"); Carlos's elbow → Corner bracket (SE-8 fix text). Release names under P-OLDNAME or the term list: stand_receiver → Collet holder, stand_saddle → Core holder bracket, holder → Clamp sleeve, t_crossbar → Base extrusion, 952 mm (term list fails "crossbar"), TB-12 PSRU housing → Gearbox ring gears (term list fails "gearbox housing"). Thrust, retainer, carrier, saddle, hex and rod are UNLISTED; the table uses Planet washer, Gearbox washer, Planet plate, Planet carrier ring, Bracket plate and Iris drive shaft. Material for electrical parts: "Electrical part". Supplied part includes on-hand stock cut to length (200 mm rails, PVC pipe, barrels, pinion shafts, iris drive shaft).

### Table A1 and B1 sources

A1: parts from the `report_draft_editor.md` line 228 comment plus the lift-driver row; RAMPS positions from `release/electrical.md` lines 25 to 29 (X drill, Y iris; Z, E0, E1 lift). B1: `release/instrumentation_plan.md` sections 1, 3, 5 (lines 13, 15, 17, 67, 111, 113, 115 to 120, 127, 183 to 188). The calibration cell of the trunk column states one constant, from a fit to all samples, that multiplies the electrical cut energy to give the load-cell cut energy. B1 column headers are "Load cell" and "36 V trunk": ROUTE is NOTAPPROVED and MEASUREMENT is UNLISTED.

## Numbers (TASK 4)

`step19/step19_number_sources_addendum.md`: 96 items, item 1 the D-F2 wing nut value (230.5 mm, QMOD body `wingnut`), items 2 to 96 every table row with its number tokens and source lines. `step19/step19_approved_numbers.md`: `step17/step17_approved_numbers.md` (198 lines) followed by the addendum, 309 lines.

## Check runs

| Command | Exit | Result |
|---|---|---|
| `python -X utf8 scripts/check_ste.py research/quinn/cr_scratch/step19/step19_engineer_tables.md --step 19 --project ste_project.json --report research/quinn/cr_scratch/step19/step19_engineer_check_ste_tables.md` | 0 | FLAG 5, all UNLISTED, all in squawk rows (V-wheel line 54; stepstick adapter lines 70, 88, 89); locked 0; project words 235 |
| `python -X utf8 scripts/check_plain_order.py research/quinn/cr_scratch/step19/step19_engineer_tables.md --step 19 --report research/quinn/cr_scratch/step19/step19_engineer_check_plain_order_tables.md` | 0 | FLAG 0 |

First check_ste run: FLAG 32 (UNLISTED 29, NOTAPPROVED 2, POS 1). Two fix passes with approved words took it to 5. Squawks: `step19/step19_ste_squawks.md`, rows 1 (V-wheel) and 2 (stepstick adapter), for the Orchestrator's ruling before 19.2.

## Run times

| Run | Start | End | Sentinel |
|---|---|---|---|
| FreeCAD read 1 (`read.py`): bodies, wing nut | 04:36:14 | 04:37:00 | SENTINEL_DONE 45.5 s |
| FreeCAD read 2 (`read2.py`): iris and barrel bodies, near-axis sweep, wing nut on Z | about 04:45 | about 04:46 | SENTINEL_DONE 51.3 s |

Read 1 took the wing nut axis from the smallest cylinder face, which is a radial wing hole (axis in the xy plane), and its group filter missed the INNER BARREL, TEFLON BARREL SLEEVE and IRIS WORKINGS bodies. Read 2 took the axis from the Z-axis cylinder faces and listed those bodies. Read 2 values govern. Both runs under 1 min against the 20 min cap.

SIGNED, The Engineer, 2026-12-21.
