# Core Cutter Test Jig Design Report

<!-- Step 15.5 engineering reporting copy: Quinn's outline (report_outline.md) copied byte for byte, LOCKED spans with markers, plus the support sentences Quinn approved at 15.4 (2026-12-21). -->

<!-- LOCKED L1 -->
Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary
<!-- /LOCKED L1 -->
<!-- id: P0.1 | covers: FB-13 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

## 1 Thesis Statement

<!-- LOCKED L2 -->
The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.
<!-- /LOCKED L2 -->
<!-- id: P1.1 | covers: TH-01, TH-02, TH-05, WD-C2, AU-01, CS-08, CA-02, WD-A2, WD-A3, CS-05 | facts: F-01, F-17, F-19, F-20, F-22, F-28, F-30 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L3 -->
*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*
<!-- /LOCKED L3 -->
<!-- Figure 1 (CA-02, WD-A2): FreeCAD schematic of the whole jig, macro named at build. Body claim P1.1. -->

## 2 Frame

<!-- LOCKED L4 -->
The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle.
<!-- /LOCKED L4 -->
<!-- id: P2.1 | covers: FR-01, F-12, F-13, AU-01, TH-04 | facts: F-12, F-13 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L5 -->
3D-printed brackets join the 30-6060 aluminum extrusion at frame joints.
<!-- /LOCKED L5 -->
<!-- id: P2.2 | covers: FR-02, CS-04 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L6 -->
The top triangle comes off for servicing the sled and drill.
<!-- /LOCKED L6 -->
<!-- id: P2.3 | covers: FR-03 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

## 3 Linear Motion System

<!-- LOCKED L7 -->
The linear motion system lowers the sled and the drill into core-cutting position.
<!-- /LOCKED L7 -->
<!-- id: P3.1 | covers: AU-01, TH-04 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L8 -->
A linear rail attaches to each of the three vertical columns.
<!-- /LOCKED L8 -->
<!-- id: P3.2 | covers: LM-01, F-17 | facts: F-17 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L9 -->
One 1 m leadscrew attaches to the side of each column. Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power is off.
<!-- /LOCKED L9 -->
<!-- id: P3.3 | covers: LM-02, F-19, F-20, F-22, CS-05, CS-08 | facts: F-19, F-20, F-22 | DOCX final with grammar fix 2026-12-21, locked -->

## 4 Sled

<!-- LOCKED L10 -->
The sled carries the drill on the linear motion system through a 500 mm capture stroke.
<!-- /LOCKED L10 -->
<!-- id: P4.1 | covers: F-23, AU-01, TH-04 | facts: F-23 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L11 -->
The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture.
<!-- /LOCKED L11 -->
<!-- id: P4.2 | covers: DL-01, DL-03, F-25, F-27 | facts: F-27 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L12 -->
The drill hangs from the sled by the bevel ring gear, on its flange. The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load.
<!-- /LOCKED L12 -->
<!-- id: P4.3 | covers: DL-02, F-32, TE-01 | facts: F-32 | DOCX final with grammar fix 2026-12-21, locked -->

## 5 Drill

<!-- LOCKED L13 -->
The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris.
<!-- /LOCKED L13 -->
<!-- id: P5.1 | covers: TE-01, AU-01, TH-04 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L14 -->
The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap.
<!-- /LOCKED L14 -->
<!-- id: P5.2 | covers: TE-01 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L15 -->
The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down.
<!-- /LOCKED L15 -->
<!-- id: P5.3 | covers: TE-01, F-28 | facts: F-28 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L16 -->
Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears.
<!-- /LOCKED L16 -->
<!-- id: P5.4 | covers: TE-02, F-28, F-30, CS-05 | facts: F-30, F-28 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L17 -->
The iris bevel gear is a second 96-tooth ring gear that faces up. Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear.
<!-- /LOCKED L17 -->
<!-- id: P5.5 | covers: TE-03, F-31 | facts: F-31 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L18 -->
The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.
<!-- /LOCKED L18 -->
<!-- id: P5.6 | covers: PS-01, AU-03, AN-03, F-36 | facts: F-36 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L19 -->
The inner barrel turns against the outer barrel to open and close the iris. This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque.
<!-- /LOCKED L19 -->
The output spider is the planet carrier of the output stage in the gearbox.
<!-- id: P5.13 | covers: IR-01, F-40 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L20 -->
The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space.
<!-- /LOCKED L20 -->
<!-- id: P5.18 | covers: DB-01, F-42 | facts: F-42 | DOCX final with grammar fix 2026-12-21, locked -->

## 6 Core Holder

<!-- LOCKED L21 -->
The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments.
<!-- /LOCKED L21 -->
<!-- id: P6.2 | covers: ST-03, F-01 | facts: F-01 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L22 -->
A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to the core.
<!-- /LOCKED L22 -->
<!-- id: P6.3 | covers: ST-02 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

## 7 Bill of Materials

<!-- LOCKED L23 -->
*Table 1. Bill of materials by class with counts, no fasteners.*
<!-- /LOCKED L23 -->
<!-- Table 1 (FAB-01): parts by class with design counts. -->

<!-- LOCKED L24 -->
The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base.
<!-- /LOCKED L24 -->
<!-- id: P7.2 | covers: FAB-02, F-39, F-25 | facts: F-25 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L25 -->
Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.).
<!-- /LOCKED L25 -->
<!-- id: P7.3 | covers: FAB-03, F-45 | facts: F-45 | DOCX final with grammar fix 2026-12-21, locked -->

## Appendix A Electronics

<!-- LOCKED L26 -->
Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.
<!-- /LOCKED L26 -->
<!-- id: PA.1 | covers: EA-01, EA-06, F-46 | facts: F-46 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L27 -->
Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.
<!-- /LOCKED L27 -->
<!-- id: PA.2 | covers: EA-02, F-47, CS-05 | facts: F-47 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L28 -->
The three drivers in each of the drill and iris groups share one step, direction and enable line.
<!-- /LOCKED L28 -->
<!-- id: PA.3 | covers: EA-02 | facts: F-47 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L29 -->
One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.
<!-- /LOCKED L29 -->
<!-- id: PA.4 | covers: EA-03, F-48 | facts: F-48 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L30 -->
Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009).
<!-- /LOCKED L30 -->
<!-- id: PA.5 | covers: EA-03, F-49 | facts: F-49 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L31 -->
A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.
<!-- /LOCKED L31 -->
<!-- id: PA.6 | covers: EA-04, F-50 | facts: F-50 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L32 -->
The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.
<!-- /LOCKED L32 -->
<!-- id: PA.7 | covers: EA-04, F-51 | facts: F-51 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L33 -->
Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled.
<!-- /LOCKED L33 -->
<!-- id: PA.8 | covers: EA-05, F-52 | facts: F-52 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L34 -->
Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1.
<!-- /LOCKED L34 -->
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
<!-- id: PB.1 | covers: EB-01, EB-07, F-53 | facts: F-53 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L38 -->
An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).
<!-- /LOCKED L38 -->
<!-- id: PB.2 | covers: EB-02, F-54 | facts: F-54 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L39 -->
In an air close the iris closes with no core in the drill, and the core holder torque reads zero.
<!-- /LOCKED L39 -->
<!-- id: PB.3 | covers: EB-01 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L40 -->
Dead weights on the 50 mm arm calibrate the load cell.
<!-- /LOCKED L40 -->
<!-- id: PB.4 | covers: EB-01 | facts: F-53 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L41 -->
An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022).
<!-- /LOCKED L41 -->
<!-- id: PB.5 | covers: EB-03, F-55 | facts: F-55 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L42 -->
The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it.
<!-- /LOCKED L42 -->
<!-- id: PB.6 | covers: EB-03 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L43 -->
The logger stops all motors when the core holder torque reaches 9.0 N m.
<!-- /LOCKED L43 -->
<!-- id: PB.7 | covers: EB-08 | facts: none | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L44 -->
The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through.
<!-- /LOCKED L44 -->
<!-- id: PB.8 | covers: EB-05, EB-07, F-57 | facts: F-57 | DOCX final with grammar fix 2026-12-21, locked -->

<!-- LOCKED L45 -->
Specific energy is the load-cell cut energy divided by the kerf volume.
<!-- /LOCKED L45 -->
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
