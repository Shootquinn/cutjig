# Core Cutter Test Jig Design Report

<!-- Step 15 engineering reporting copy: Quinn's outline (report_outline.md), every LOCKED span unchanged, plus the Engineer's 15.4 support sentences in STE on the line after each span. -->

<!-- LOCKED L1 -->
Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary
<!-- /LOCKED L1 -->
<!-- id: P0.1 | covers: FB-13 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

## 1 Thesis Statement

<!-- LOCKED L2 -->
The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.
<!-- /LOCKED L2 -->
The jig measures the specific energy of the iris cut for each core sample.
<!-- id: P1.1 | covers: TH-01, TH-02, TH-05, WD-C2, AU-01, CS-08, CA-02, WD-A2, WD-A3, CS-05 | facts: F-01, F-17, F-19, F-20, F-22, F-28, F-30 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L3 -->
*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*
<!-- /LOCKED L3 -->
<!-- Figure 1 (CA-02, WD-A2): FreeCAD schematic of the whole jig, macro named at build. Body claim P1.1. -->

## 2 Frame

<!-- LOCKED L4 -->
The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle.
<!-- /LOCKED L4 -->
The columns are 1540 mm long, and the top bars are 980 mm long. The three columns are 120 degrees apart around the drill. The base is a T of two lengths of 30-6060 extrusion, 952 mm and 644 mm long. The T is on a plywood sheet of 914 mm by 914 mm.
<!-- id: P2.1 | covers: FR-01, F-12, F-13, AU-01, TH-04 | facts: F-12, F-13 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L5 -->
3D-printed brackets join the 30-6060 aluminum extrusion at frame joints.
<!-- /LOCKED L5 -->
A printed bracket attaches the bottom of each column to the base. A second printed bracket attaches the top of the column to its top bar. Two printed T brackets attach the two extrusions of the base to each other. M6 screws in roll-in T-nuts attach each bracket to the slots of the extrusion.
<!-- id: P2.2 | covers: FR-02, CS-04 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L6 -->
The top triangle comes off for servicing the sled and drill.
<!-- /LOCKED L6 -->
The bracket at the top of each column fits over the column with 0.3 mm clearance and has no screw into the column. Thus, the top triangle lifts off the columns as one unit.
<!-- id: P2.3 | covers: FR-03 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

## 3 Linear Motion System

<!-- LOCKED L7 -->
The linear motion system lowers the sled and the drill into core-cutting position.
<!-- /LOCKED L7 -->
<!-- id: P3.1 | covers: AU-01, TH-04 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L8 -->
A linear rail attaches to each of the three vertical columns.
<!-- /LOCKED L8 -->
On each column, a 1200 mm HIWIN HGR15 rail is above a 200 mm length of the same rail. Two HIWIN HGH15CA bearing blocks move on the rails of each column. M4 screws in drop-in T-nuts attach each rail to the inboard face of its column.
<!-- id: P3.2 | covers: LM-01, F-17 | facts: F-17 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L9 -->
One 1 m leadscrew attaches to the side of each column. Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power is off.
<!-- /LOCKED L9 -->
Each leadscrew is a Tr10x8 leadscrew, and one turn moves its lead nut 8 mm. With the 100-to-1 gearbox, one motor turn moves the sled 0.08 mm. A brass lead nut on each leadscrew attaches to the sled base with four M3 screws.
<!-- id: P3.3 | covers: LM-02, F-19, F-20, F-22, CS-05, CS-08 | facts: F-19, F-20, F-22 | DOCX final with grammar fix 2026-12-21, locked -->

## 4 Sled

<!-- LOCKED L10 -->
The sled carries the drill on the linear motion system through a 500 mm capture stroke.
<!-- /LOCKED L10 -->
A printed rail stop at the bottom of the rails on each column sets the bottom end of the travel.
<!-- id: P4.1 | covers: F-23, AU-01, TH-04 | facts: F-23 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L11 -->
The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture.
<!-- /LOCKED L11 -->
The sled base is 599 mm by 587 mm. The six PVC pipes are 722 mm long. Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. The stabilizer collar has two printed PLA parts that attach to the outer barrel near its bottom end. Three V-wheels on the sled base turn in a V groove on the stabilizer collar.
<!-- id: P4.2 | covers: DL-01, DL-03, F-25, F-27 | facts: F-27 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L12 -->
The drill hangs from the sled by the bevel ring gear, on its flange. The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load.
<!-- /LOCKED L12 -->
The three support boxes are printed parts. Each support box attaches to the drill mounting ring with four M6 screws. Each pinion shaft turns in two bronze bushings with flanges in a support box. The drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring.
<!-- id: P4.3 | covers: DL-02, F-32, TE-01 | facts: F-32 | DOCX final with grammar fix 2026-12-21, locked -->

## 5 Drill

<!-- LOCKED L13 -->
The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris.
<!-- /LOCKED L13 -->
One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box.
<!-- id: P5.1 | covers: TE-01, AU-01, TH-04 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L14 -->
The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap.
<!-- /LOCKED L14 -->
The back cap is one printed PLA part with an outer diameter of 236 mm.
<!-- id: P5.2 | covers: TE-01 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L15 -->
The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down.
<!-- /LOCKED L15 -->
The drill bevel has an outer diameter of 336.5 mm and a module of 3.5 mm.
<!-- id: P5.3 | covers: TE-01, F-28 | facts: F-28 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L16 -->
Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears.
<!-- /LOCKED L16 -->
The three pinions are 120 degrees apart around the drill bevel. A flexible coupling connects each motor shaft to its 12 mm pinion shaft. The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction ratio.
<!-- id: P5.4 | covers: TE-02, F-28, F-30, CS-05 | facts: F-30, F-28 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L17 -->
The iris bevel gear is a second 96-tooth ring gear that faces up. Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear.
<!-- /LOCKED L17 -->
The ball bearing is a full ring of 74 steel balls, 12.7 mm in diameter, on a pitch diameter of 302 mm. The balls move in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel.
<!-- id: P5.5 | covers: TE-03, F-31 | facts: F-31 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L18 -->
The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.
<!-- /LOCKED L18 -->
The input stage gives 2.667 to 1, the output stage gives 6 to 1, and 2.667 multiplied by 6 is 16.
<!-- id: P5.6 | covers: PS-01, AU-03, AN-03, F-36 | facts: F-36 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L19 -->
The inner barrel turns against the outer barrel to open and close the iris. This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque.
<!-- /LOCKED L19 -->
The output spider is the planet carrier of the output stage in the gearbox. The iris has four leaves.
<!-- id: P5.13 | covers: IR-01, F-40 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L20 -->
The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space.
<!-- /LOCKED L20 -->
The PTFE sleeve is 3.0 mm sheet, bonded with epoxy to the inner surface of the outer barrel. The radial clearance from the sleeve to the inner barrel is 0.175 mm. The outer barrel is 790.5 mm long, and the inner barrel is 732.4 mm long.
<!-- id: P5.18 | covers: DB-01, F-42 | facts: F-42 | DOCX final with grammar fix 2026-12-21, locked -->

## 6 Core Holder

<!-- LOCKED L21 -->
The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments.
<!-- /LOCKED L21 -->
Each collet holds cores from 1.5 mm under to 1.0 mm over its size. Each collet is a printed PLA part with slots, 112 mm long. A script makes the CAD model of a collet for a new diameter.
<!-- id: P6.2 | covers: ST-03, F-01 | facts: F-01 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L22 -->
A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to the core.
<!-- /LOCKED L22 -->
The wing nut turns on a threaded part of the collet holder. The wing nut is 230 mm across. A PTFE washer is between the wing nut and the clamp sleeve.
<!-- id: P6.3 | covers: ST-02 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

## 7 Bill of Materials

<!-- LOCKED L23 -->
*Table 1. Bill of materials by class with counts, no fasteners.*
<!-- /LOCKED L23 -->
<!-- Table 1 (FAB-01): parts by class with design counts. -->

<!-- LOCKED L24 -->
The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base.
<!-- /LOCKED L24 -->
The drill mounting ring is 12 mm 6061-T6 aluminum plate. A jigsaw cuts the drill mounting ring and the sled base to full-size templates.
<!-- id: P7.2 | covers: FAB-02, F-39, F-25 | facts: F-25 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L25 -->
Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.).
<!-- /LOCKED L25 -->
The two bevel gears have an outer diameter of 336.5 mm and fit in the 360 mm build cube (Prusa Research, n.d.).
<!-- id: P7.3 | covers: FAB-03, F-45 | facts: F-45 | DOCX final with grammar fix 2026-12-21, locked -->

## Appendix A Electronics

<!-- LOCKED L26 -->
Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.
<!-- /LOCKED L26 -->
The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position. The motors that lift the sled use the Z, E0 and E1 positions. Marlin firmware operates on the Arduino Mega.
<!-- id: PA.1 | covers: EA-01, EA-06, F-46 | facts: F-46 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L27 -->
Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.
<!-- /LOCKED L27 -->
The maximum current of the drill drivers is 2.1 A, and the maximum current of the iris drivers is 2.7 A. All six drivers use 1/8 microsteps, 1,600 steps for each motor turn.
<!-- id: PA.2 | covers: EA-02, F-47, CS-05 | facts: F-47 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L28 -->
The three drivers in each of the drill and iris groups share one step, direction and enable line.
<!-- /LOCKED L28 -->
Thus, Marlin operates the three motors in a group as one motor. All three drivers in a group have the same current and the same microstep adjustment.
<!-- id: PA.3 | covers: EA-02 | facts: F-47 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L29 -->
One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.
<!-- /LOCKED L29 -->
Each DM556 opto input draws 7 to 16 mA, and thus three inputs on one line draw a maximum of 48 mA (Leadshine, 2009). The ULN2803A uses six of its eight channels, one for each step, direction and enable line.
<!-- id: PA.4 | covers: EA-03, F-48 | facts: F-48 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L30 -->
Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009).
<!-- /LOCKED L30 -->
The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA, in the 7 to 16 mA input range. The power in each resistor is 55 mW.
<!-- id: PA.5 | covers: EA-03, F-49 | facts: F-49 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L31 -->
A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.
<!-- /LOCKED L31 -->
The DM556 must have a minimum of 20 V, and thus the 12 V supply cannot operate the drivers (Leadshine, 2009). The supply gives 9.7 A and 349 W, and the six drivers draw a maximum of approximately 255 W. Each drill driver has a 5 A fuse, and each iris driver has a 3 A fuse.
<!-- id: PA.6 | covers: EA-04, F-50 | facts: F-50 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L32 -->
The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.
<!-- /LOCKED L32 -->
Each lift stepstick draws approximately 1 A, in the limit of the 5 A motor input of the RAMPS board.
<!-- id: PA.7 | covers: EA-04, F-51 | facts: F-51 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L33 -->
Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled.
<!-- /LOCKED L33 -->
Each column has one endstop. Each lift motor stops at its own endstop, and thus the three lead nuts stop at the same height.
<!-- id: PA.8 | covers: EA-05, F-52 | facts: F-52 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L34 -->
Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1.
<!-- /LOCKED L34 -->
The ground wire of each DM556 goes to the -V terminal of PSU1. A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2.
<!-- id: PA.9 | covers: EA-05 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L35 -->
*Figure A1. Motor wiring schematic.*
<!-- /LOCKED L35 -->
<!-- Figure A1 (EA-06): FreeCAD wiring schematic. Body claims PA.1 to PA.9. -->

<!-- LOCKED L36 -->
*Table A1. Electrical parts.*
<!-- /LOCKED L36 -->
<!-- Table A1 (EA-06): drill motor, stepper driver, stepstick adapter, ULN2803A, 680 ohm resistors, INA228, shunt, HX711, load cell, distribution block, logger, both supplies. -->

## Appendix B Energy Measurement

<!-- LOCKED L37 -->
A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy.
<!-- /LOCKED L37 -->
The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. Marlin sends a marker to the logger when the iris starts to close and when it stops. The logger integrates the reaction torque between the two markers. Marlin does not send the drill position, and thus the logger calculates the rotation angle of the drill from the G-code that it sends.
<!-- id: PB.1 | covers: EB-01, EB-07, F-53 | facts: F-53 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L38 -->
An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).
<!-- /LOCKED L38 -->
The logger also sends the G-code to the Arduino Mega through USB. The logger records all channels of a sample at the same times, in one data set.
<!-- id: PB.2 | covers: EB-02, F-54 | facts: F-54 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L39 -->
In an air close the iris closes with no core in the drill, and the core holder torque reads zero.
<!-- /LOCKED L39 -->
An air close occurs before and after each core cut, at the same drill speed of 30 rpm. The air close before the core cut and the air close after it show changes in the zero of the load cell. The data of a sample is correct only when the load-cell energies of the air close operations are not more than 2.2 J different.
<!-- id: PB.3 | covers: EB-01 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L40 -->
Dead weights on the 50 mm arm calibrate the load cell.
<!-- /LOCKED L40 -->
Before each set of core cuts, the calibration uses masses of 0.2, 1, 2, 4 and 8 kg. The calibration calculates the slope and the zero of the HX711 data from the five points.
<!-- id: PB.4 | covers: EB-01 | facts: F-53 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L41 -->
An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022).
<!-- /LOCKED L41 -->
At the 9.7 A supply limit, the shunt gives 97 mV, in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). The trunk energy includes the work that closes the iris, and the load cell does not measure this work. The INA228 connects to the logger on I2C at address 0x40.
<!-- id: PB.5 | covers: EB-03, F-55 | facts: F-55 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L42 -->
The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it.
<!-- /LOCKED L42 -->
When a motor does not turn, its DM556 keeps the full current in the motor (Leadshine, 2009). Thus, the trunk baseline does not decrease between movements. The electrical cut energy, multiplied by one constant calculated from all samples, gives the load-cell cut energy.
<!-- id: PB.6 | covers: EB-03 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L43 -->
The logger stops all motors when the core holder torque reaches 9.0 N m.
<!-- /LOCKED L43 -->
The logger stops the motors at a force of 180 N on the 50 mm arm. The logger tells the Marlin firmware to stop at the first load-cell value that is 180 N or more.
<!-- id: PB.7 | covers: EB-08 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L44 -->
The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through.
<!-- /LOCKED L44 -->
The inner face of each leaf has a radius of 67.58 mm, and the outer face has a radius of 70.75 mm. Thus, each leaf is 3.175 mm thick. The 29,500 mm3 value is for a core diameter of 100 mm. The logger calculates the kerf volume of each sample from the measured radius of its core.
<!-- id: PB.8 | covers: EB-05, EB-07, F-57 | facts: F-57 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L45 -->
Specific energy is the load-cell cut energy divided by the kerf volume.
<!-- /LOCKED L45 -->
Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa. Each sample comes with a UCS value from a laboratory, and the result table shows this value adjacent to the specific energy.
<!-- id: PB.10 | covers: EB-06, F-59 | facts: F-59 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L46 -->
*Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).*
<!-- /LOCKED L46 -->
<!-- Table B1 (EB-07): signal, baseline, calibration and hardware rows for the two routes. Body claims PB.1 to PB.6. -->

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
