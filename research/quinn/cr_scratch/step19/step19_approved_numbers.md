87 sentences proposed, one per numbered item. Ids with none: P0.1, P3.1.

Each numbered sentence follows Quinn's locked text in its paragraph. The bracket after each sentence is the source, for Quinn's review only; the copy carries no internal citation. Quinn: approve or strike each number.

## Byline

**P0.1.** "Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary"
- none

## 1 Thesis Statement

**P1.1.** "The core cutter test jig is built from 30-6060 aluminum extrusion and..."
1. The jig measures the specific energy of the iris cut for each core sample. [release/instrumentation_plan.md, opening paragraph and section 7]

## 2 Frame

**P2.1.** "The frame consists of a free-standing base, three 1.5 m columns and..."
1. The columns are 1540 mm long, and the top bars are 980 mm long. [QMOD FRAME, read in step13_fact_check.md "QMOD values that agree"; release/bom.md column, top_bar]
2. The three columns are 120 degrees apart around the drill axis. [ASSEMBLY.md Jig interface values, column azimuths 150, 30 and 270]
3. The base is a T of two 30-6060 bars, 952 mm and 644 mm long, on a 914 mm square plywood sheet. [ASSEMBLY.md Parts, frame rows; release/bom.md t_crossbar, t_stem; the QMOD carries the crossbar and stem (step13_fact_check.md); plywood sheet size from ASSEMBLY.md, not read in the QMOD]

**P2.2.** "3D-printed brackets join the 30-6060 aluminum extrusion at frame joints."
1. Printed foot saddles attach the bottom of each column to the base and the top of each column to its top bar. [ASSEMBLY.md Parts, foot_saddle; QMOD FRAME joints, step13_fact_check.md FR-02 row]
2. Two printed T brackets attach the two base bars to each other. [ASSEMBLY.md Parts, t_joint; QMOD FRAME, step13_fact_check.md FR-02 row]
3. M6 screws in roll-in T-nuts attach each bracket to the extrusion slots. [release/bom.md Fasteners and hardware, M6 rows and PZRT 3030 roll-in T-nut]

**P2.3.** "The top triangle comes off for servicing the sled and drill."
1. Each top foot saddle fits over its column top with 0.3 mm clearance and has no screw into the column. [ASSEMBLY.md Jig interfaces, column top; Parts, foot_saddle top: screws go up into the top bar only]
2. Thus, the top triangle lifts off the columns as one unit. [follows from item 1]

## 3 Linear Motion System

**P3.1.** "The linear motion system lowers the sled and the drill into core-cutting..."
- none

**P3.2.** "A linear rail attaches to each of the three vertical columns."
1. Each rail line is a 1200 mm HIWIN HGR15 rail above a 200 mm length of the same rail. [release/bom.md rail, Linear rail; QMOD rails 200 and 1200, step13_fact_check.md]
2. Two HIWIN HGH15CA bearing blocks move on each rail line. [release/bom.md cage_block, Rail block "2 per column on the one rail line"]
3. M4 screws in drop-in T-nuts attach each rail to the inboard face of its column. [ASSEMBLY.md Parts, rail; release/bom.md M4 x 16 rail rows]

**P3.3.** "One 1 m leadscrew attaches to the side of each column. Three..."
1. Each leadscrew is a Tr10x8 screw with an 8 mm lead. [release/bom.md Lead screw, ReliaBot RZ028-1000 Tr10x8; QMOD jackscrews 1000, step13_fact_check.md]
2. With the 100-to-1 gearbox, one motor turn moves the sled 0.08 mm. [8 mm lead / 100, arithmetic]
3. A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. [release/bom.md Lead nut, RZ028 brass flange nut, "4 x M3 into the stabilizer ring" (the sled base)]

## 4 Sled

**P4.1.** "The sled carries the drill on the linear motion system through a..."
1. A printed rail stop at the bottom of each rail line sets the bottom end of the travel. [ASSEMBLY.md Jig interfaces, bottom stop; release/bom.md rail_stop]

**P4.2.** "The bottom of the sled is a plywood sled base on six..."
1. The sled base is 599 mm by 587 mm. [QMOD SLED body, envelope 598.66 x 587.12, 20.0 thick, step13_fact_check.md; ASSEMBLY.md calls this part 6061 plate, the QMOD and Quinn's rulings give 20 mm marine-grade plywood]
2. The six PVC pipes are 722 mm long. [QMOD link pipe length 722.0, step13_fact_check.md; release/bom.md link_pipe]
3. Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. [release/bom.md link_socket; Fasteners M5 x 25 and M5 x 16 link socket rows]
4. The stabilizer collar is a printed PLA collar in two halves, clamped on the outer barrel near its bottom end. [params.yaml te_barrel.collar]
5. Three V-wheels on the sled base turn in a V groove on the stabilizer collar. [ASSEMBLY.md Parts, vwheel; release/bom.md V-wheel kit, CR-10 S5 eccentric; QMOD SLED V-wheels, step13_fact_check.md]

**P4.3.** "The drill hangs from the sled by the bevel ring gear, on..."
1. Three printed support boxes attach to the drill mounting ring with four M6 screws each. [release/topend/bom.md TB-10, TB-30; ASSEMBLY.md Jig interfaces, top end]
2. Each pinion shaft turns in two flanged bronze bushings in a support box. [release/bom.md Flanged sintered bronze bushing rows, "2 per box"; release/topend/bom.md TB-08]
3. The drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring. [Quinn's P4.3; ASSEMBLY.md Jig load path, top-end support boxes to the drill ring]

## 5 Drill

**P5.1.** "The top end is the drive assembly at the head of the..."
1. Each support box has a mount for one NEMA 23 drill motor and one NEMA 17 iris motor. [release/topend/bom.md TB-10, "NEMA 23 / NEMA 17 mounts"]

**P5.2.** "The gearbox is contained within the back cap, and the bevel-gear flange..."
1. The back cap is a one-piece PLA print with an outer diameter of 236 mm. [QMOD te_backcap OD 236.0, step13_fact_check.md F-33 row; release/topend/bom.md TB-11]

**P5.3.** "The drill bevel is a 96-tooth ring gear with an integral flange,..."
1. The drill bevel has an outer diameter of 336.5 mm and a module of 3.5 mm. [QMOD bevel OD 336.54, step13_fact_check.md F-29 row; params.yaml te_bevel.m]

**P5.4.** "Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion..."
1. The three pinions are 120 degrees apart around the drill bevel. [params.yaml te_pinion.azimuths_drill 90, 210, 330]
2. A flexible coupling connects each motor shaft to its 12 mm pinion shaft. [release/bom.md Flexible coupling 8 to 12 (drill motors)]
3. The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction. [params.yaml te_bevel.z_gear 96, z_pinion 16; 96 / 16 = 6]

**P5.5.** "The iris bevel gear is a second 96-tooth ring gear that faces..."
1. The bearing is a full ring of 74 steel balls, 12.7 mm in diameter, on a 302 mm pitch diameter. [params.yaml te_race.ball_d, n_balls, pitch_d; release/topend/bom.md TB-04]
2. The balls run in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel. [params.yaml te_race.groove_angle, lower_depth, upper_depth; release/topend/bom.md TB-01, TB-02]

**P5.6.** "The compound planetary gearbox in the back cap gives the iris drive..."
1. The input stage gives 2.667 to 1 and the output stage gives 6 to 1, and these two ratios multiply to 16 to 1. [Quinn's tooth counts in P5.6: 1 + 100/60 and 1 + 100/20; step14.9_r2_comment_disposition.md section (f)]

**P5.13.** "The inner barrel turns against the outer barrel to open and close..."
1. The output spider is the planet carrier of the output stage in the gearbox. [approved by Quinn 2026-12-21; QMOD gearbox output-stage carrier; params.yaml spider_out]
2. The iris has four leaves. [QMOD IRIS WORKINGS, four leaves, step13_fact_check.md; params.yaml iris.leaf_count]

**P5.18.** "The outer and inner barrels are aluminum tubes of 6.0” and 5.5”..."
1. The PTFE sleeve is 3.0 mm sheet, bonded with epoxy to the inner surface of the outer barrel. [params.yaml te_barrel.sleeve]
2. The radial clearance from the sleeve to the inner barrel is 0.175 mm. [params.yaml te_barrel.sleeve]
3. The outer barrel is 790.5 mm long, and the inner barrel is 732.4 mm long. [outer: release/bom.md Drill tube, outer, saw 790.5; inner: QMOD INNER BARREL 732.41, step13_fact_check.md and Quinn's F-43 ruling 2026-12-18; params.yaml te_barrel.in and release/bom.md give 736.91, the QMOD value is used]

## 6 Core Holder

**P6.2.** "The core holder takes cores from 90 to 105 mm in diameter,..."
1. Each collet grips cores from 1.5 mm under to 1.0 mm over its size. [params.yaml collets.grip_window]
2. Each collet is a PLA print with slits, 112 mm long. [QMOD collet_090p0 to collet_105p0, 112.0 long, step13_fact_check.md; release/bom.md collet]
3. A parametric generator script makes the model of a collet for a new diameter. [params.yaml collets: "A custom collet is a generator argument"]

**P6.3.** "A threaded wing nut drives a clamp sleeve down to compress the..."
1. The wing nut turns on a thread on the collet holder. [ASSEMBLY.md Load path, nut thread on the receiver thread; collet holder is BOM stand_receiver, step14.9_engineer_comment_disposition.md C4]
2. The wing nut is 230 mm across its two wings. [QMOD wing nut, two wings at r 115.2, step13_fact_check.md; params.yaml wingnut.span]
3. A PTFE washer is between the wing nut and the clamp sleeve. [release/bom.md washer; ASSEMBLY.md Load path]

## 7 Bill of Materials

**P7.2.** "The jig uses PLA for most printed parts, CF-PC for gears and..."
1. The drill mounting ring is 12 mm 6061-T6 aluminum plate. [release/bom.md drill_ring; QMOD drill_ring 12 thick, step13_fact_check.md]
2. A jigsaw cuts the drill mounting ring and the sled base to full-size templates. [release/bom.md drill_ring and stabilizer_ring rows, 1:1 templates]

**P7.3.** "Every printed part fits the 360 mm build cube of the Prusa..."
1. The two bevel gears, 336.5 mm in outer diameter, fit on the 360 mm bed. [QMOD bevel OD 336.54, step13_fact_check.md F-29 row; Prusa Research (n.d.)]

## Appendix A Electronics

**PA.1.** "Nine stepper motors run from one RAMPS 1.4 board on an Arduino..."
1. The drill group uses RAMPS socket X, the iris group uses socket Y, and the lift motors use sockets Z, E0 and E1. [release/electrical.md Socket map]
2. The Arduino Mega runs Marlin firmware. [release/electrical.md Drill and iris groups, Lift group]

**PA.2.** "Six DM556 drivers run the three NEMA 23 drill motors and the..."
1. The drill drivers are set to 2.1 A peak, and the iris drivers are set to 2.7 A peak. [release/electrical.md Drill and iris groups, DM556 current]
2. All six drivers use 1/8 microsteps, 1,600 steps for each motor turn. [release/electrical.md Drill and iris groups, Microstep]

**PA.3.** "The three drivers in each of the drill and iris groups share..."
1. Thus, the three motors in a group turn together as one axis. [release/electrical.md opening and Drill and iris groups]
2. All three drivers in a group have the same current and microstep settings. [release/electrical.md Drill and iris groups]

**PA.4.** "One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode..."
1. Each DM556 opto input draws 7 to 16 mA, and thus three inputs on one line draw a maximum of 48 mA (Leadshine, 2009). [release/electrical.md Signal drive; DM556 manual section 2 p.2]
2. Six of the eight ULN2803A channels are in use, one for each step, direction and enable line. [release/electrical.md ULN2803A table; spare inputs 7B and 8B]

**PA.5.** "Each DM556 input draws 9.0 mA from +12 V through its own..."
1. The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA, in the 7 to 16 mA input range. [release/electrical.md Signal drive; 0.9 V array drop and 5 V opto drop from the same section]
2. Each resistor dissipates 55 mW. [release/electrical.md Signal drive]

**PA.6.** "A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36..."
1. The DM556 must have a minimum of 20 V, and thus the 12 V supply cannot operate the drivers (Leadshine, 2009). [release/electrical.md Power]
2. The supply gives 9.7 A and 349 W, and the six drivers draw a maximum of approximately 255 W. [release/electrical.md Power table]
3. Each drill driver has a 5 A fuse, and each iris driver has a 3 A fuse. [release/electrical.md Power, fuse line]

**PA.7.** "The 12 V 30 A supply from the old Creality printer feeds..."
1. Each lift stepstick draws approximately 1 A, in the limit of the 5 A motor input of the RAMPS board. [release/electrical.md Power, lift stepsticks]

**PA.8.** "Marlin firmware homes each 100-to-1 geared lift motor to its own column..."
1. Each column has one endstop switch. [release/electrical.md Lift group; Parts this plan adds]
2. Each lift motor stops at its own switch, and thus the three lead nuts stop at the same height. [release/electrical.md Lift group, Z_MULTI_ENDSTOPS]

**PA.9.** "Both supplies, the RAMPS board and the logger share one ground with..."
1. Every DM556 ground wire returns to the -V terminal of PSU1. [release/electrical.md Power, 36 V feed]
2. A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2. [release/electrical.md Wire gauge, PSU1 -V to PSU2 -V]

## Appendix B Energy Measurement

**PB.1.** "A beam load cell on a 50 mm arm under the core..."
1. The load cell measures force, and the cut torque is that force times the 0.050 m arm. [release/instrumentation_plan.md sections 5 and 6]
2. Marlin prints a marker line at the start and at the end of each close, and the logger integrates between the markers. [release/instrumentation_plan.md section 4]
3. Marlin gives no drill position, and thus the logger calculates the drill angle from the planned move. [release/instrumentation_plan.md section 4]

**PB.2.** "An HX711 amplifier reads the load cell at 80 samples/s into the..."
1. The logger also sends the G-code to the Arduino Mega through USB. [release/electrical.md Instrumentation; release/instrumentation_plan.md section 4]
2. The logger records all channels on one clock, in one file for each sample. [release/instrumentation_plan.md section 4]

**PB.3.** "In an air close the iris closes with no core in the..."
1. An air close runs before and after each core cut, at the same 30 rpm drill speed. [release/instrumentation_plan.md sections 5 and 8]
2. The two air closes show changes in the zero of the load cell. [release/instrumentation_plan.md section 5]
3. The data of a sample is correct only when the load-cell energies of its two air closes are not more than 2.2 J different. [release/instrumentation_plan.md sections 5 and 8]

**PB.4.** "Dead weights on the 50 mm arm calibrate the load cell."
1. Before each series, the calibration uses masses of 0.2, 1, 2, 4 and 8 kg. [release/instrumentation_plan.md section 5]
2. A straight line through the five points gives the slope and the zero of the HX711 data. [release/instrumentation_plan.md section 5]

**PB.5.** "An INA228 measures the 36 V trunk energy through a 10 mOhm..."
1. The shunt drops 97 mV at the 9.7 A supply limit, in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). [release/instrumentation_plan.md section 3; release/electrical.md Power]
2. The trunk energy includes the work that closes the iris, and the load cell does not measure this work. [release/instrumentation_plan.md section 1]
3. The INA228 connects to the logger on I2C at address 0x40. [release/electrical.md Instrumentation]

**PB.6.** "The electrical cut energy is the 36 V trunk energy drawn during..."
1. Each DM556 keeps full phase current at standstill, and thus the trunk baseline does not decrease between moves (Leadshine, 2009). [release/electrical.md Power, SW4; DM556 manual pp.10-11]
2. The electrical cut energy, multiplied by one constant calculated from all samples, gives the load-cell cut energy. [release/instrumentation_plan.md section 5, k_e]

**PB.7.** "The logger stops all motors when the core holder torque reaches 9.0..."
1. The trip point is 180 N on the 50 mm arm. [release/instrumentation_plan.md section 4]
2. The logger sends a stop command to the Marlin firmware at the first load-cell measurement at or above the trip point. [release/instrumentation_plan.md section 4]

**PB.8.** "The kerf is the 29,500 mm3 of spherical shell that the leaves..."
1. The leaf faces are spheres of radius 67.58 mm and 70.75 mm, and thus each leaf is 3.175 mm thick. [release/instrumentation_plan.md section 6; radii measured on BCTJ2_assembly for Cutjig.step]
2. The 29,500 mm3 value is for a core diameter of 100 mm. [release/instrumentation_plan.md section 6]
3. The logger calculates the kerf volume of each sample from its measured radius. [release/instrumentation_plan.md section 6]

**PB.10.** "Specific energy is the load-cell cut energy divided by the kerf volume."
1. Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa. [release/instrumentation_plan.md section 6]
2. Each sample arrives with a laboratory UCS value, and the result table shows it adjacent to the specific energy. [release/instrumentation_plan.md section 7]
## Step 17.7 number sources addendum (Orchestrator rulings 1 and 3, 2026-12-21)

1. The calibration masses give 2.0 N to 78.5 N on the arm, 97 % of the 81 N top of the cut range. [release/instrumentation_plan.md line 113]
2. The leaf faces are spheres of radius 67.5785 mm and 70.7535 mm. [release/instrumentation_plan.md lines 133, 138]
## Step 19.1b number sources addendum (The Engineer, 2026-12-21)

QMOD = `CUT JIG - QMOD.step` from `step_zips/CUT JIG - QMOD.step.zip`, sha256 1a831e6dda4b4fc66aadc5e1d2c7fcd4b779979a5e6d82e91a20709c167086e6, read in FreeCAD 1.1.4 (Import.insert, global placements). Table numbers: one item per table row; every number token in the row is listed with its source.

### Report line 143 (D-F2)

1. The wing nut is 230.5 mm across. [QMOD body `wingnut` (group CHRISTMAS TREE STAND): largest tip-to-tip width normal to its axis 230.43 mm MEASURED, two opposite wings at r 115.21 mm, axis global Z through x 0, y 0; 230.5 is 230.43 to the nearest 0.5 mm. Axis-aligned bounding box 225.5 x 225.5 mm, the D-F2 print figure, is not the tip-to-tip width.]

### Table 1

2. Column: 3, 30-6060, 1540 mm. [release/bom.md line 16; QMOD column_a to column_c, z 81.05 to 1621.05]
3. Top bar: 3, 30-6060, 980 mm. [release/bom.md line 36]
4. Base extrusion: 1, 30-6060, 952 mm. [release/bom.md line 33]
5. Base extrusion: 1, 30-6060, 644 mm. [release/bom.md line 35; QMOD t_stem, y -518.50 to 125.50, 644.00 MEASURED]
6. Sled base: 1, 20 mm. [release/bom.md lines 30, 59]
7. Drill mounting ring: 1, 6061-T6, 12 mm. [release/bom.md line 17]
8. PTFE washer: 1, 1.3 mm. [release/bom.md line 40]
9. PTFE sleeve: 1, 3.0 mm. [release/bom.md line 82 (te_barrel.sleeve); params.yaml line 901 (t 3.0)]
10. Planet washer: 16, 1.0 mm. [release/topend/bom.md line 27 (TB-23)]
11. Gearbox washer: 3, 2.0 mm and 1.0 mm. [release/topend/bom.md line 28 (TB-24)]
12. Planet plate: 5, 2.0 mm. [release/topend/bom.md lines 29, 77 (TB-25, TB-47)]
13. Column bracket: 6. [release/bom.md line 18 (foot_saddle)]
14. Base T bracket: 2. [release/bom.md line 34 (t_joint)]
15. Corner bracket: 3. [research/quinn/gameplan.md line 1387 (Carlos elbow x3); PLA default line 497]
16. Rail stop: 3. [release/bom.md line 27]
17. Top guide: 3. [release/bom.md line 37]
18. Screw support: 3. [release/bom.md line 29]
19. Bearing block bracket: 6. [release/bom.md line 14 (cage_bracket)]
20. Pipe socket: 6. [release/bom.md line 24 (link_socket)]
21. Stabilizer collar part: 2. [QMOD te_barrel_collar_a group, two bodies, z 1003.39 to 1046.39; report_draft_editor.md line 73; release/bom.md line 133]
22. Support box: 3. [release/topend/bom.md line 17 (TB-10)]
23. Drill bevel: 1. [release/topend/bom.md line 11 (TB-01)]
24. Iris bevel: 1. [release/topend/bom.md line 12 (TB-02)]
25. Iris flange: 1. [release/topend/bom.md line 13 (TB-03)]
26. Drill pinion: 3. [release/topend/bom.md line 14 (TB-05)]
27. Iris pinion: 3. [release/topend/bom.md line 15 (TB-06)]
28. Back cap: 1. [release/topend/bom.md line 18 (TB-11)]
29. Gearbox ring gears: 1 part, count 1. [release/topend/bom.md line 19 (TB-12)]
30. Input planet: 5. [release/topend/bom.md line 20 (TB-13)]
31. Output planet: 3. [release/topend/bom.md line 21 (TB-14)]
32. Input spider: 1. [release/topend/bom.md line 22 (TB-15)]
33. Output spider: 1. [release/topend/bom.md line 23 (TB-16)]
34. Planet carrier ring: 1. [release/topend/bom.md line 24 (TB-17)]
35. Sun shaft: 1. [release/topend/bom.md line 25 (TB-18)]
36. Collet: 7. [release/bom.md line 15]
37. Collet holder: 1. [release/bom.md line 31 (stand_receiver); QMOD body SOLID002]
38. Clamp sleeve: 1. [release/bom.md line 19 (holder)]
39. Wing nut: 1. [release/bom.md line 41]
40. Core holder bracket: 2. [release/bom.md line 32 (stand_saddle)]
41. Bracket plate, core holder: 2. [release/bom.md line 28 (saddle_bar)]
42. Linear rail, 1200 mm: 3, HGR15. [release/bom.md lines 26, 77]
43. Linear rail, 200 mm: 3, HGR15, cut from 1 rail of 1200 mm. [release/bom.md lines 26, 77]
44. Bearing block: 6, HGH15CA. [release/bom.md lines 13, 78]
45. Leadscrew: 3, Tr10x8, 1000 mm. [release/bom.md lines 20, 61]
46. Lead nut: 3. [release/bom.md lines 21, 62]
47. Lift motor: 3, NEMA 17, 100-to-1. [release/bom.md lines 22, 63]
48. Lift motor bracket: 3. [release/bom.md lines 25, 50]
49. Flexible coupling, lift motor: 3, 5 mm and 10 mm. [release/bom.md lines 22, 51]
50. Ball bearing, 6000-2RS: 6, 10 mm by 26 mm by 8 mm. [release/bom.md line 49]
51. V-wheel: 3. [release/bom.md lines 39, 79]
52. PVC pipe: 6, 3/4 in Schedule 40, 722 mm. [release/bom.md lines 23, 84]
53. Plywood sheet: 1, 914 mm by 914 mm. [release/bom.md line 94 (914.4 x 914.4)]
54. Outer barrel: 1, 6061-T6, 790.5 mm. [release/bom.md line 80]
55. Inner barrel: 1, 6061-T6. [release/bom.md line 81]
56. Steel ball: 74, 12.7 mm. [release/topend/bom.md line 35 (TB-04)]
57. Bronze bushing: 12. [release/topend/bom.md line 36 (TB-08); release/bom.md lines 52, 53]
58. Sun shaft bushing: 1. [release/topend/bom.md line 40 (TB-22); release/bom.md line 54]
59. Flexible coupling, drill motor: 3. [release/topend/bom.md line 37 (TB-09); release/bom.md line 55]
60. Flexible coupling, iris motor: 3. [release/topend/bom.md line 37 (TB-09); release/bom.md line 56]
61. Drill pinion shaft: 3, 12 mm. [release/topend/bom.md line 16 (TB-07)]
62. Iris pinion shaft: 3, 8 mm. [release/topend/bom.md line 16 (TB-07)]
63. Iris drive shaft: 1. [release/topend/bom.md line 26 (TB-21)]
64. Drill motor: 3, NEMA 23. [release/bom.md line 64]
65. Iris motor: 3, NEMA 17. [release/topend/bom.md line 48 (TB-28)]
66. Driver, DM556: 6. [release/bom.md line 65]
67. Stepstick adapter: 2. [release/bom.md line 66]
68. Darlington array, ULN2803A: 1. [release/bom.md line 67]
69. Power monitor, INA228: 1. [release/bom.md line 69]
70. Shunt: 1. [release/bom.md line 70]
71. Amplifier, HX711: 1. [release/bom.md line 71]
72. Beam load cell: 1. [release/bom.md line 72]
73. Distribution block: 1. [release/bom.md line 73]
74. Logger, Raspberry Pi 4 Model B: 1. [release/bom.md line 74]
75. Power supply, 36 V: 1. [release/bom.md line 75]
76. Power supply, 12 V: 1. [release/bom.md line 76]

### Table A1

77. Drill motor, NEMA 23: 3. [release/bom.md line 64; release/electrical.md line 27]
78. Driver, DM556: 6, 1 motor each, 3 drill drivers on X, 3 iris drivers on Y. [release/bom.md line 65; release/electrical.md lines 27, 28]
79. Lift driver, stepstick: 3, 1 lift motor each, sockets Z, E0 and E1. [release/electrical.md lines 11, 14, 29]
80. Stepstick adapter: 2, X socket or Y socket. [release/bom.md line 66; release/electrical.md lines 27, 28, 33]
81. Darlington array, ULN2803A: 1, 2 stepstick adapters, 6 DM556 drivers. [release/bom.md line 67; release/electrical.md lines 33, 34, 36]
82. Resistor, 680 ohm: 18, +12 V, DM556. [release/bom.md line 68; release/electrical.md line 35]
83. Power monitor, INA228: 1, 36 V. [release/bom.md line 69; release/instrumentation_plan.md lines 15, 17]
84. Shunt, 10 mOhm: 1, 36 V, INA228. [release/bom.md line 70; release/electrical.md line 17]
85. Amplifier, HX711: 1, 80 samples/s. [release/bom.md line 71; release/instrumentation_plan.md line 77]
86. Beam load cell: 1, 50 mm. [release/bom.md line 72; release/instrumentation_plan.md lines 67, 113]
87. Distribution block: 1, 36 V, 6 fuses. [release/bom.md line 73; release/electrical.md line 16]
88. Logger, Raspberry Pi 4 Model B: 1. [release/bom.md line 74; release/instrumentation_plan.md lines 77, 79]
89. Power supply, 36 V, LRS-350-36: 1, 6 DM556 drivers. [release/bom.md line 75; release/electrical.md line 12]
90. Power supply, 12 V: 1, 3 lift drivers. [release/bom.md line 76; release/electrical.md lines 11, 14]

### Table B1

91. Signal, load cell: 0.050 m arm. [release/instrumentation_plan.md lines 113, 129]
92. Signal, 36 V trunk: INA228, 36 V. [release/instrumentation_plan.md lines 15, 17]
93. Baseline, 36 V trunk: mean of the air close before and after the cut. [release/instrumentation_plan.md line 127]
94. Calibration, load cell: 0.2, 1, 2, 4 and 8 kg on the 50 mm arm, before each series. [release/instrumentation_plan.md line 113]
95. Calibration, 36 V trunk: one constant from a fit to all samples. [release/instrumentation_plan.md lines 115, 117, 120]
96. Hardware: HX711, INA228, 10 mOhm shunt. [release/instrumentation_plan.md lines 183 to 188]

### Step 19.8b additions (The Editor, 2026-12-21)

97. Inner barrel: 732.4 mm. [QMOD INNER BARREL 732.41, step13_fact_check.md; Quinn's F-43 ruling 2026-12-18; step17_approved_numbers.md P5 item 3]
98. Report line 73: three pipe sockets on the sled base, three under the drill mounting ring, two pipes per socket, four M5 screws per socket. [step19_engineer_figures_r2.md QMOD socket table (link_socket_90/210/330 bot and top); release/bom.md lines 129 to 131 (M5 heat-set insert, D6.4 bore, 4 per socket; M5 x 25 and M5 x 16 screws, 4 per socket)]
