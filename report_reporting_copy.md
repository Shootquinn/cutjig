# Core Cutter Test Jig Design Report

<!-- Step 15.4 Engineer reporting copy: each LOCKED span copied verbatim from report_outline.md; support sentences in STE follow each span; contract: the report test plan. -->

<!-- LOCKED L1 -->
Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary
<!-- /LOCKED L1 -->
<!-- id: P0.1 | covers: FB-13 | facts: none | DOCX f9b7200, locked -->

## 1 Thesis Statement

<!-- LOCKED L2 -->
The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.
<!-- /LOCKED L2 -->
<!-- id: P1.1 | covers: TH-01, TH-02, TH-05, WD-C2, AU-01, CS-08, CA-02, WD-A2, CS-05 | facts: F-01, F-17, F-19, F-20, F-22, F-28, F-30 | DOCX f9b7200, locked; 15.2: WD-A3 retired -->

<!-- LOCKED L3 -->
*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*
<!-- /LOCKED L3 -->
<!-- Figure 1 (CA-02, WD-A2): FreeCAD schematic of the whole jig, macro named at build. Body claim P1.1. -->

## 2 Frame

<!-- LOCKED L4 -->
The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle.
<!-- /LOCKED L4 -->
The columns are 1540 mm long, and the top bars are 980 mm long. The base is 2 extrusions in a T shape on a 3/4 in plywood sheet.
<!-- id: P2.1 | covers: FR-01, F-12, F-13, F-16, AU-01, TH-04 | facts: F-12, F-13 | DOCX f9b7200, locked -->

<!-- LOCKED L5 -->
3D-printed brackets join the 30-6060 aluminum extrusion at frame joints.
<!-- /LOCKED L5 -->
Printed foot saddles attach the bottom of each column to the base and the top of each column to the top bars. A Carlos's elbow attaches the top bars at each corner of the top triangle.
<!-- id: P2.2 | covers: FR-02, F-14, F-15, CS-04 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L6 -->
The top triangle comes off for servicing the sled and drill.
<!-- /LOCKED L6 -->
The sled base is wider than the opening in the top triangle. Thus, the top end and the drill lift out through the top of the frame when the top triangle is off.
<!-- id: P2.3 | covers: FR-03 | facts: none | DOCX f9b7200, locked -->

## 3 Linear Motion System

<!-- LOCKED L7 -->
The linear motion system lowers the sled and the drill into core-cutting position.
<!-- /LOCKED L7 -->
The drill turns and moves down around the core in the core holder. Then the iris closes and cuts the core, and the linear motion system lifts the drill and the core.
<!-- id: P3.1 | covers: AU-01, TH-04 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L8 -->
A linear rail attaches to each of the three vertical columns.
<!-- /LOCKED L8 -->
Each column has 1 line of HIWIN HGR15 rail, with a 200 mm bottom length and a 1200 mm top length. Each rail line has 2 HGH15CA bearing blocks.
<!-- id: P3.2 | covers: LM-01, F-17, F-18 | facts: F-17 | DOCX f9b7200, locked -->

<!-- LOCKED L9 -->
One 1 m leadscrew attaches to the side of each column. Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power off.
<!-- /LOCKED L9 -->
Each leadscrew hangs from the top of its column, and its lift motor is below it on a steel L-bracket.
<!-- id: P3.3 | covers: LM-02, F-19, F-20, F-21, F-22, CS-05, CS-08 | facts: F-19, F-20, F-22 | DOCX f9b7200, locked -->

## 4 Sled

<!-- LOCKED L10 -->
The sled carries the drill on the linear motion system through a 500 mm capture stroke.
<!-- /LOCKED L10 -->
In this travel, the drill moves down around the core.
<!-- id: P4.1 | covers: F-23, AU-01, TH-04 | facts: F-23 | DOCX f9b7200, locked -->

<!-- LOCKED L11 -->
The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture.
<!-- /LOCKED L11 -->
The drill mounting ring is 12 mm 6061-T6 aluminum plate. The sled base has 3 V-wheels that turn against the stabilizer collar on the outer barrel.
<!-- id: P4.2 | covers: DL-01, DL-03, F-24, F-25, F-26, F-27 | facts: F-27 | DOCX f9b7200, locked -->

<!-- LOCKED L12 -->
The drill hangs from the sled by the bevel ring gear, on its flange. The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load.
<!-- /LOCKED L12 -->
<!-- id: P4.3 | covers: DL-02, F-32, TE-01 | facts: F-32 | DOCX f9b7200, locked -->

## 5 Drill

<!-- LOCKED L13 -->
The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris.
<!-- /LOCKED L13 -->
The drill drive turns the outer barrel. The iris drive turns the inner barrel against the outer barrel.
<!-- id: P5.1 | covers: TE-01, AU-01, TH-04 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L14 -->
The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap.
<!-- /LOCKED L14 -->
The back cap is a printed PLA part with an OD of 236 mm. The back cap attaches to the top of the outer barrel.
<!-- id: P5.2 | covers: TE-01, F-33 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L15 -->
The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down.
<!-- /LOCKED L15 -->
The drill bevel and its flange are 1 printed CF-PC part. The drill bevel has a module of 3.5 and an OD of 336.5 mm.
<!-- id: P5.3 | covers: TE-01, F-28, F-29 | facts: F-28 | DOCX f9b7200, locked -->

<!-- LOCKED L16 -->
Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears.
<!-- /LOCKED L16 -->
The 3 pinions engage the drill bevel from below, at intervals of 120 degrees. The gear ratio from the pinions to the drill bevel is 96 to 16, or 6 to 1.
<!-- id: P5.4 | covers: TE-02, F-28, F-30, CS-05 | facts: F-30, F-28 | DOCX f9b7200, locked -->

<!-- LOCKED L17 -->
The iris bevel gear is a second 96-tooth ring gear that faces up. Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear.
<!-- /LOCKED L17 -->
The iris bevel turns around the drill bevel on this ball bearing.
<!-- id: P5.5 | covers: TE-03, F-31, F-29 | facts: F-31 | DOCX f9b7200, locked -->

<!-- LOCKED L18 -->
The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.
<!-- /LOCKED L18 -->
The input stage ratio is 1 + 100/60, or 2.667, and the output stage ratio is 1 + 100/20, or 6. The 2 stages have helical gears, and the 2 ring gears turn with the back cap and the outer barrel. The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins.
<!-- id: P5.6 | covers: PS-01, AU-03, AN-03, F-36, F-34, F-35, PS-03, F-37, PS-02, F-38 | facts: F-36, F-34, F-35 | DOCX f9b7200, locked; 15.2 remap from cut P5.7 to P5.11 -->

<!-- LOCKED L19 -->
The inner barrel turns against the outer barrel to open and close the iris. This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque.
<!-- /LOCKED L19 -->
The iris motors turn the iris bevel through pinions, and a rod connects the iris bevel to the input sun. The drill, the gearbox and the barrels turn as 1 unit when the iris bevel and the drill bevel turn at the same speed. The iris is at the bottom ends of the 2 barrels and opens to a diameter of 101.5 mm for the 100 mm core.
<!-- id: P5.13 | covers: IR-01, F-40, F-11, IR-03, F-41, IR-02 | facts: none | DOCX f9b7200, locked; 15.2 remap from cut P5.14 to P5.17 -->

<!-- LOCKED L20 -->
The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space.
<!-- /LOCKED L20 -->
Radial M6 screws attach the outer barrel to the back cap and the inner barrel to the output spider. The inner barrel is 732.41 mm long.
<!-- id: P5.18 | covers: DB-01, F-42, DB-02, F-43 | facts: F-42 | DOCX f9b7200, locked; 15.2 remap from cut P5.19, P5.20 -->

## 6 Core Holder

<!-- LOCKED L21 -->
The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments.
<!-- /LOCKED L21 -->
The weight of the core goes through the collet into the collet holder. The collet holder is open at the bottom and is in a printed saddle of 2 parts on the base. The collet holder comes out of the saddle without tools.
<!-- id: P6.2 | covers: ST-03, F-01, F-02, F-05, ST-01, F-09, ST-04, F-10, CS-07, AU-01, TH-04 | facts: F-01 | DOCX f9b7200, locked; 15.2 remap from cut P6.1, P6.5 -->

<!-- LOCKED L22 -->
A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core.
<!-- /LOCKED L22 -->
The collet goes into the collet holder, and the clamp sleeve goes on the collet. The outer surface of the collet is a cone with a half-angle of 10 degrees. The wing nut turns and pushes the clamp sleeve down the cone, and the collet decreases in diameter on the core.
<!-- id: P6.3 | covers: ST-02, F-03, F-07, F-08, F-06, SR-05 | facts: F-03 | DOCX f9b7200, locked; 15.2 remap from cut P6.4 -->

## 7 Bill of Materials

<!-- LOCKED L23 -->
*Table 1. Bill of materials by class with counts, no fasteners.*
<!-- /LOCKED L23 -->
<!-- Table 1 (FAB-01, covered by P7.2): parts by class with design counts; no call-out sentence (Quinn's direction 2026-12-21). -->

| Type | Parts | Quantity |
|---|---|---|
| 30-6060 aluminum extrusion | Columns, top bars and base | 8 |
| Aluminum plate, 6061-T6, 12 mm | Drill mounting ring | 1 |
| Marine-grade plywood, 20 mm | Sled base | 1 |
| Plywood, 3/4 in | Base sheet | 1 |
| Linear rails, HIWIN HGR15 | 3 rails of 1200 mm and 3 rails of 200 mm | 6 |
| Bearing blocks, HIWIN HGH15CA | Sled | 6 |
| Leadscrews, Tr10x8, 1000 mm | Linear motion system | 3 |
| Lead nuts | Sled base | 3 |
| Motors | 3 NEMA 17 lift motors, 3 NEMA 23 drill motors and 3 NEMA 17 iris motors | 9 |
| Aluminum tubes | Outer barrel and inner barrel | 2 |
| PVC pipe, 3/4 in Schedule 40, 722 mm | Sled | 6 |
| V-wheels | Sled base | 3 |
| PTFE sheet parts | Washers and the barrel sleeve | 21 |
| Printed parts, PLA and CF-PC | Frame, linear motion system, sled and core holder | 49 |
| Printed parts, PLA and CF-PC | Top end | 26 |

<!-- LOCKED L24 -->
The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base.
<!-- /LOCKED L24 -->
The 2 bevel gears and the gears of the gearbox are CF-PC. The PTFE sheet also gives the sleeve between the 2 barrels.
<!-- id: P7.2 | covers: FAB-02, F-39, F-25, FAB-01 | facts: F-25 | DOCX f9b7200, locked; 15.2 remap from cut P7.1 -->

<!-- LOCKED L25 -->
Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.).
<!-- /LOCKED L25 -->
<!-- id: P7.3 | covers: FAB-03, F-45 | facts: F-45 | DOCX f9b7200, locked -->

## Appendix A Electronics

<!-- LOCKED L26 -->
Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.
<!-- /LOCKED L26 -->
The drill motors use socket X, the iris motors use socket Y, and the lift motors use sockets Z, E0 and E1. Figure A1 shows the electrical connections, and Table A1 gives the electrical parts.
<!-- id: PA.1 | covers: EA-01, EA-06, F-46 | facts: F-46 | DOCX f9b7200, locked -->

<!-- LOCKED L27 -->
Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.
<!-- /LOCKED L27 -->
Each group of 3 DM556 drivers connects to its RAMPS socket through 1 stepstick adapter.
<!-- id: PA.2 | covers: EA-02, F-47, CS-05 | facts: F-47 | DOCX f9b7200, locked -->

<!-- LOCKED L28 -->
The three drivers in each of the drill and iris groups share one step, direction and enable line.
<!-- /LOCKED L28 -->
Thus, the 3 motors in each group turn at the same speed.
<!-- id: PA.3 | covers: EA-02 | facts: F-47 | DOCX f9b7200, locked -->

<!-- LOCKED L29 -->
One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.
<!-- /LOCKED L29 -->
Each line goes to 1 input of the ULN2803A, and the output for that input connects to the 3 drivers of the group.
<!-- id: PA.4 | covers: EA-03, F-48 | facts: F-48 | DOCX f9b7200, locked -->

<!-- LOCKED L30 -->
Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009).
<!-- /LOCKED L30 -->
The 18 resistors are R1 to R18, 1 for each input.
<!-- id: PA.5 | covers: EA-03, F-49 | facts: F-49 | DOCX f9b7200, locked -->

<!-- LOCKED L31 -->
A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.
<!-- /LOCKED L31 -->
Fuses F1 to F3 are 5 A fuses for the drill drivers, and fuses F4 to F6 are 3 A fuses for the iris drivers.
<!-- id: PA.6 | covers: EA-04, F-50 | facts: F-50 | DOCX f9b7200, locked -->

<!-- LOCKED L32 -->
The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.
<!-- /LOCKED L32 -->
The lift drivers are in sockets Z, E0 and E1 of the RAMPS board.
<!-- id: PA.7 | covers: EA-04, F-51 | facts: F-51 | DOCX f9b7200, locked -->

<!-- LOCKED L33 -->
Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled.
<!-- /LOCKED L33 -->
Each column has 1 endstop. The 3 lift motors move together after they home.
<!-- id: PA.8 | covers: EA-05, F-52 | facts: F-52 | DOCX f9b7200, locked -->

<!-- LOCKED L34 -->
Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1.
<!-- /LOCKED L34 -->
The ground of each DM556 connects to the -V terminal of PSU1.
<!-- id: PA.9 | covers: EA-05 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L35 -->
*Figure A1. Motor wiring schematic.*
<!-- /LOCKED L35 -->
<!-- Figure A1 (EA-06): FreeCAD wiring schematic. Body claims PA.1 to PA.9. -->

<!-- LOCKED L36 -->
*Table A1. Electrical parts.*
<!-- /LOCKED L36 -->
<!-- Table A1 (EA-06): drill motor, stepper driver, stepstick adapter, ULN2803A, 680 ohm resistors, INA228, shunt, HX711, load cell, distribution block, logger, both supplies. -->

| Part | Name on Figure A1 | Quantity | Function |
|---|---|---|---|
| STEPPERONLINE NEMA 23 motor | M1 to M3 | 3 | Drill motors |
| NEMA 17 motor | M4 to M6 | 3 | Iris motors |
| NEMA 17 motor, 100-to-1 gearbox | | 3 | Lift motors |
| DM556 driver | D1 to D3, I1 to I3 | 6 | Drill and iris drivers |
| Stepstick driver | | 3 | Lift drivers in RAMPS sockets Z, E0 and E1 |
| HiLetgo stepstick adapter | | 2 | RAMPS sockets X and Y to the DM556 drivers |
| RAMPS 1.4 board on an Arduino Mega | | 1 | Motor control |
| ULN2803A Darlington array | U1 | 1 | DM556 input drive |
| Resistor, 680 ohm, 1/4 W | R1 to R18 | 18 | DM556 inputs |
| Supply, Mean Well LRS-350-36, 36 V | PSU1 | 1 | DM556 drivers |
| Supply, 12 V 30 A | PSU2 | 1 | RAMPS board and lift drivers |
| Shunt, 10 mOhm, 2 W | S1 | 1 | 36 V trunk |
| Distribution block, 1 in, 6 out | DB1 | 1 | 36 V trunk |
| Fuse, 5 A and 3 A | F1 to F6 | 6 | 1 for each DM556 driver |
| Endstop | | 3 | 1 for each column |
| INA228 | U2 | 1 | Trunk energy |
| HX711 | U3 | 1 | Load cell amplifier |
| Beam load cell | LC1 | 1 | Core holder torque |
| Logger, Raspberry Pi 4 Model B | LOG1 | 1 | Logger |

## Appendix B Energy Measurement

<!-- LOCKED L37 -->
A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy.
<!-- /LOCKED L37 -->
The torque is the force on the load cell times the 50 mm arm. The logger calculates the drill angle from the drill movement that it sends to the RAMPS board.
<!-- id: PB.1 | covers: EB-01, EB-07, F-53 | facts: F-53 | DOCX f9b7200, locked -->

<!-- LOCKED L38 -->
An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).
<!-- /LOCKED L38 -->
The HX711 connects to 2 input lines of the logger.
<!-- id: PB.2 | covers: EB-02, F-54 | facts: F-54 | DOCX f9b7200, locked -->

<!-- LOCKED L39 -->
In an air close the iris closes with no core in the drill, and the core holder torque reads zero.
<!-- /LOCKED L39 -->
An air close occurs before and after each core cut, at the same drill speed. A core cut with more than 2.2 J of load-cell energy difference between its 2 air closes gives no value.
<!-- id: PB.3 | covers: EB-01 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L40 -->
Dead weights on the 50 mm arm calibrate the load cell.
<!-- /LOCKED L40 -->
The calibration weights are 0.2, 1, 2, 4 and 8 kg. The 5 points give a line that changes the HX711 output into force.
<!-- id: PB.4 | covers: EB-01 | facts: F-53 | DOCX f9b7200, locked -->

<!-- LOCKED L41 -->
An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022).
<!-- /LOCKED L41 -->
The trunk energy includes the work that closes the iris, and the load cell does not measure this work.
<!-- id: PB.5 | covers: EB-03, F-55 | facts: F-55 | DOCX f9b7200, locked -->

<!-- LOCKED L42 -->
The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it.
<!-- /LOCKED L42 -->
The smallest load-cell cut energy that the logger can find is 2.2 J for each close. The smallest electrical cut energy is 29 J. Thus, the load cell gives the primary value. Table B1 compares the 2 methods.
<!-- id: PB.6 | covers: EB-03 | facts: none | DOCX f9b7200, locked -->

<!-- LOCKED L43 -->
The logger stops all motors when the core holder torque reaches 9.0 N m.
<!-- /LOCKED L43 -->
The lowest current step of the DM556 is 2.1 A peak (Leadshine, 2009). At this step, the 3 drill motors can apply a maximum torque of 10.1 N m at the drill. This torque is more than the 10 N m torque that the collet holds. The 9.0 N m limit is a force of 180 N on the 50 mm arm.
<!-- id: PB.7 | covers: EB-04, F-56 | facts: none | DOCX f9b7200, locked; 15.2: F-56 stays in covers for the support sentences; DOCX text no longer states it -->

<!-- LOCKED L44 -->
The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through.
<!-- /LOCKED L44 -->
The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm. The kerf volume is for a core with a diameter of 100 mm. The iris closes in a minimum of 94 s. Thus, each leaf cuts a maximum of 0.3 mm each time that it goes across the cut. Figure B1 shows the kerf.
<!-- id: PB.8 | covers: EB-05, EB-07, F-57, F-58 | facts: F-57 | DOCX f9b7200, locked; 15.2 remap from cut PB.9 -->

<!-- LOCKED L45 -->
Specific energy is the load-cell cut energy divided by the kerf volume.
<!-- /LOCKED L45 -->
The unit of specific energy is J/mm3, and 1 J/mm3 is 1,000 MPa. Each core cut gives 1 value of specific energy.
<!-- id: PB.10 | covers: EB-06, F-59 | facts: F-59 | DOCX f9b7200, locked -->

<!-- LOCKED L46 -->
*Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).*
<!-- /LOCKED L46 -->
<!-- Table B1 (EB-07): signal, baseline, calibration and hardware rows for the two routes. Body claims PB.1 to PB.6. -->

| Item | Core holder reaction torque | 36 V trunk power |
|---|---|---|
| Signal | Load cell force on the 50 mm arm, 80 samples/s | INA228 power and energy, 58 values/s |
| Baseline | No torque in an air close | Trunk energy of the 2 air closes |
| Calibration | Weights of 0.2 to 8 kg on the 50 mm arm | 1 value for each drill speed, from the load-cell energy |
| Hardware | Beam load cell, HX711 and logger | INA228, shunt S1 and logger |

<!-- LOCKED L47 -->
*Figure B1. Section through the iris leaves showing the spherical-shell kerf.*
<!-- /LOCKED L47 -->
<!-- Figure B1 (EB-07): FreeCAD section of the iris leaves. Body claims PB.8, PB.10. -->

## References

<!-- LOCKED L48 -->
Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet].
<!-- /LOCKED L48 -->

<!-- LOCKED L49 -->
Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0).
<!-- /LOCKED L49 -->

<!-- LOCKED L50 -->
Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/
<!-- /LOCKED L50 -->

<!-- LOCKED L51 -->
Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet].
<!-- /LOCKED L51 -->
