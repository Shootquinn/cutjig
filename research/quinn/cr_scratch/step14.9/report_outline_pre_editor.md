# Core Cutter Test Jig Design Report

<!-- Step 14.9 topic-sentence outline, rebuilt from Quinn's DOCX of 2026-12-20. Contract: the report test plan. Each paragraph is its topic sentence on one line; the comment under it carries id, covers (test IDs) and facts (FACT test IDs for the numbers in the sentence). Own-design claims carry no source. External claims carry an APA in-text citation to the References section. Figure and table caption lines sit where they appear in the DOCX. -->

Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary
<!-- id: P0.1 | covers: FB-13 | facts: none | front matter (byline) -->

## 1 Thesis Statement

The core cutter test jig is built from 30-6060 aluminum extrusion and 3D printed parts. A collet holder and a family of collets were developed to hold cores ranging in diameter from 90 to 105 mm. The drill is attached to a sled, which consists of custom fixturing to hold and actuate the drill and iris mechanism and is attached to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring, which is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring, which transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.
<!-- id: P1.1 | covers: TH-01, TH-02, TH-05, WD-C2, AU-01, CS-08, CA-02, WD-A2, WD-A3, CS-05 | facts: F-01, F-17, F-19, F-20, F-22, F-28, F-30 | Quinn's thesis, grammar and clarity fixes only (R4) -->

*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*
<!-- Figure 1 (CA-02, WD-A2): FreeCAD schematic of the whole jig, macro named at build. Body claim P1.1. -->

## 2 Frame

The frame holds the rails, the jackscrews and the core holder in fixed positions around the drill axis.
<!-- id: P2.1 | covers: FR-01, AU-01, TH-04 | facts: none -->

The frame is a free-standing base, three 1540 mm 30-6060 extrusion columns and three 980 mm top bars that form the top triangle.
<!-- id: P2.2 | covers: FR-01, F-12, F-13, F-16 | facts: F-12, F-13 -->

Printed parts make every frame joint, so the columns stay whole and undrilled.
<!-- id: P2.3 | covers: FR-02, F-15 | facts: none -->

A Carlos's elbow joins the top bars at each of the three top-triangle corners.
<!-- id: P2.4 | covers: FR-02, F-14, CS-04 | facts: F-14 -->

The top triangle comes off for service.
<!-- id: P2.5 | covers: FR-03 | facts: none -->

## 3 Linear Motion System

The linear motion system moves the sled, and with it the drill, down over the core and back up.
<!-- id: P3.1 | covers: LM-01, AU-01, TH-04 | facts: none -->

One HGR15 rail line on the inboard face of each column guides the sled through two HGH15CA rail blocks.
<!-- id: P3.2 | covers: LM-01, F-17, F-18 | facts: F-17, F-18 -->

Three Tr10x8 jackscrews, one beside each column, drive the sled through brass nuts in the stabilizer ring.
<!-- id: P3.3 | covers: LM-02, F-19 | facts: F-19 -->

Each jackscrew hangs from a bearing in its top guide and turns on a geared NEMA 17 motor below it.
<!-- id: P3.4 | covers: LM-02, F-20, F-21, CS-05 | facts: none -->

The three lift motors run as one axis so the sled stays level on its three rails.
<!-- id: P3.5 | covers: LM-03 | facts: F-20, F-17 -->

The 100-to-1 geared NEMA 17 lift motors hold the sled with the power off.
<!-- id: P3.6 | covers: F-22 | facts: F-22 -->

## 4 Sled

The sled carries the drill down over the core and back up through a 500 mm capture stroke.
<!-- id: P4.1 | covers: DL-01, F-23, AU-01, TH-04 | facts: F-23 -->

The stabilizer ring at the bottom of the sled carries the rail-block brackets, the three lead nuts and the three V-wheels.
<!-- id: P4.2 | covers: DL-01, F-25 | facts: F-25 -->

Six link pipes stand on the stabilizer ring in printed sockets and carry the drill ring at their tops.
<!-- id: P4.3 | covers: DL-01, F-27, F-24 | facts: F-27 -->

The drill hangs from the sled by its flange bevel ring, which rests on the pinion stub shafts.
<!-- id: P4.4 | covers: DL-02 | facts: none -->

Three V-wheels on the stabilizer ring bear on a V-ridge collar on the outer barrel and steady the drill below its flange.
<!-- id: P4.5 | covers: DL-03, F-26 | facts: F-26 -->

## 5 Drill

The top end turns the drill and carries the separate drive that works the iris.
<!-- id: P5.1 | covers: TE-01, AU-01, TH-04 | facts: none | drill section lead (old P6.1); old P9.1 folded into P5.19 -->

The top-end stack runs from the drill tip through the outer barrel, the back cap that holds the gearbox and the flange bolted to the back cap's aft face.
<!-- id: P5.2 | covers: TE-01, F-33 | facts: none -->

The drill bevel is a 96-tooth ring gear on the flange with its teeth facing down.
<!-- id: P5.3 | covers: TE-01, F-28, F-29 | facts: F-28 -->

Three NEMA 23 motors drive the drill bevel through 16-tooth pinions that mesh from below at 120 degree spacing.
<!-- id: P5.4 | covers: TE-02, F-28, F-30, CS-05 | facts: F-30, F-28 -->

The pinion stub shafts carry the weight of the drill in bronze bushings.
<!-- id: P5.5 | covers: F-32, DL-02 | facts: none -->

The iris bevel, a second 96-tooth ring with its teeth up, turns about the flange on a ball race between the two bevels.
<!-- id: P5.6 | covers: TE-03, F-31, F-29 | facts: F-31 -->

The compound planetary gearbox in the back cap reduces the iris drive with a gear reduction ratio of 16 (in) to 1 (out).
<!-- id: P5.7 | covers: PS-01, AU-03, AN-03, F-36 | facts: F-36 | comments C0, C1, C2; the old P7.1 clause on the motors turning the inner barrel slowly is folded into P5.18 -->

The gearbox has two helical planetary stages whose ring gears turn with the back cap and the outer barrel.
<!-- id: P5.8 | covers: PS-01, F-37 | facts: F-37 -->

The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring.
<!-- id: P5.9 | covers: F-34, PS-03, AN-03 | facts: F-34 -->

The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.
<!-- id: P5.10 | covers: F-35, PS-03, AN-03 | facts: F-35 -->

The input spider prints in one piece with its planet pins and takes M6 screws at the planet attachments.
<!-- id: P5.11 | covers: PS-02, F-38 | facts: none -->

The gearbox gears print in CF-PC and run on PTFE thrust washers cut from sheet.
<!-- id: P5.12 | covers: F-39, PS-03 | facts: none -->

The iris at the drill tip severs the core and holds it in the drill for the lift out.
<!-- id: P5.13 | covers: IR-01, TH-04 | facts: none -->

Turning the inner barrel against the outer barrel opens and closes the iris at their tip ends.
<!-- id: P5.14 | covers: IR-01, F-40 | facts: none -->

The iris throat is 101.5 mm for the 100 mm core.
<!-- id: P5.15 | covers: F-11 | facts: F-11 -->

Three NEMA 17 motors turn the iris bevel through pinions, and the iris bevel turns the gearbox input sun through the iris flange and a steel rod.
<!-- id: P5.16 | covers: IR-03, F-40, F-41, F-30 | facts: F-30 -->

At idle the NEMA 17 motors run in step with the drill, so the drill, gearbox and barrels turn as one.
<!-- id: P5.17 | covers: IR-02 | facts: none -->

To close the iris, the NEMA 17 motors slow, the sun turns against the back cap and the output spider turns the inner barrel slowly against the outer barrel.
<!-- id: P5.18 | covers: IR-02, F-40 | facts: none -->

The outer and inner barrels are aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in wall, separated by a PTFE sleeve.
<!-- id: P5.19 | covers: DB-01, F-42 | facts: F-42 | old P9.2; old P9.1 folded here -->

Radial M6 screws join the outer barrel to the back cap and the inner barrel to the output spider.
<!-- id: P5.20 | covers: DB-01, DB-02 | facts: none -->

Printed tooling prepares both barrels, with drill guides for the radial screw holes and two saw cut jigs for length.
<!-- id: P5.21 | covers: DB-03, F-44, F-43 | facts: F-44 -->

## 6 Core Holder

The core holder holds the core vertical through the cut cycle and carries its weight through the collet to the base.
<!-- id: P6.1 | covers: ST-01, F-09, AU-01, TH-04 | facts: none | comment C4 -->

Seven collets, one for each 2.5 mm step from 90 to 105 mm, give the core holder its range of core sizes.
<!-- id: P6.2 | covers: ST-03, F-01, F-02, F-05 | facts: F-01 -->

The wing nut drives the clamp sleeve down the collet's 10 degree cone and compresses the collet on the core.
<!-- id: P6.3 | covers: ST-02, F-03, F-07 | facts: F-03 -->

The wing nut runs on a thread so that it transfers enough compressive load to the collet to hold the core.
<!-- id: P6.4 | covers: F-08, F-06, SR-05 | facts: none -->

The collet holder lifts out of two printed saddle halves on the base without tools.
<!-- id: P6.5 | covers: ST-04, F-10, CS-07 | facts: F-10 -->

## 7 Fabrication and Bill of Materials

The jig builds from extrusion, aluminum plate, marine-grade plywood, rails and blocks, jackscrews, motors, barrel tube, PVC pipe and printed parts, counted in Table 1.
<!-- id: P7.1 | covers: FAB-01, WD-A3, CA-05 | facts: none -->

*Table 1. Bill of materials by class with counts, no fasteners.*
<!-- Table 1 (FAB-01): parts by class with design counts. Body claim P7.1. -->

The part materials are PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill ring and 20 mm marine-grade plywood for the stabilizer ring.
<!-- id: P7.2 | covers: FAB-02, F-39, F-25 | facts: F-25 -->

Every printed part fits the 360 mm cube of the Prusa XL printer (Prusa Research, n.d.).
<!-- id: P7.3 | covers: FAB-03, F-45 | facts: F-45 -->

## Appendix A Electronics

Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.
<!-- id: PA.1 | covers: EA-01, EA-06, F-46 | facts: F-46 -->

Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.
<!-- id: PA.2 | covers: EA-02, F-47, CS-05 | facts: F-47 -->

The three drivers in each of the drill and iris groups share one step, direction and enable line.
<!-- id: PA.3 | covers: EA-02 | facts: F-47 -->

One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.
<!-- id: PA.4 | covers: EA-03, F-48 | facts: F-48 -->

Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009).
<!-- id: PA.5 | covers: EA-03, F-49 | facts: F-49 -->

A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.
<!-- id: PA.6 | covers: EA-04, F-50 | facts: F-50 -->

The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.
<!-- id: PA.7 | covers: EA-04, F-51 | facts: F-51 -->

Marlin homes each 100-to-1 geared lift motor to its own column endstop to level the sled.
<!-- id: PA.8 | covers: EA-05, F-52 | facts: F-52 -->

Both supplies, the RAMPS board and the logger share one ground with its star point at the PSU1 -V terminal.
<!-- id: PA.9 | covers: EA-05 | facts: none -->

*Figure A1. Motor wiring schematic.*
<!-- Figure A1 (EA-06): FreeCAD wiring schematic. Body claims PA.1 to PA.9. -->

*Table A1. Electrical parts.*
<!-- Table A1 (EA-06): drill motor, stepper driver, stepstick adapter, ULN2803A, 680 ohm resistors, INA228, shunt, HX711, load cell, distribution block, logger, both supplies. -->

## Appendix B Energy Measurement

A beam load cell on a 50 mm arm under the core holder reads the cut torque as the primary energy measurement.
<!-- id: PB.1 | covers: EB-01, EB-07, F-53 | facts: F-53 -->

An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).
<!-- id: PB.2 | covers: EB-02, F-54 | facts: F-54 -->

The core holder torque reads zero in an air close.
<!-- id: PB.3 | covers: EB-01 | facts: none -->

Dead weights on the 50 mm arm calibrate the load cell.
<!-- id: PB.4 | covers: EB-01 | facts: F-53 -->

An INA228 on a 10 mOhm high-side shunt ahead of all six fuses measures 36 V trunk energy as the cross-check (Texas Instruments, 2022).
<!-- id: PB.5 | covers: EB-03, F-55 | facts: F-55 -->

The electrical cut energy is the core-run trunk energy less the mean of the two air closes that bracket it.
<!-- id: PB.6 | covers: EB-03 | facts: none -->

Drill pull-out torque at the lowest DM556 current step, 2.1 A peak, is 10.1 N m, above the 10 N m collet hold (Leadshine, 2009).
<!-- id: PB.7 | covers: EB-04, F-56 | facts: F-56 -->

The kerf is a spherical shell of 29,500 mm3 between the leaf faces at radii 67.58 and 70.75 mm.
<!-- id: PB.8 | covers: EB-05, EB-07, F-57 | facts: F-57 -->

The iris close takes at least 94 s to hold the depth of cut at 0.3 mm or less per leaf pass.
<!-- id: PB.9 | covers: EB-05, F-58 | facts: F-58 -->

Specific energy equals the cut energy divided by the kerf volume.
<!-- id: PB.10 | covers: EB-06, F-59 | facts: F-59 -->

*Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).*
<!-- Table B1 (EB-07): signal, baseline, calibration and hardware rows for the two routes. Body claims PB.1 to PB.6. -->

*Figure B1. Section through the iris leaves showing the spherical-shell kerf.*
<!-- Figure B1 (EB-07): FreeCAD section of the iris leaves. Body claims PB.8, PB.10. -->

## References

Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet].

Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0).

Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/

Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet].


