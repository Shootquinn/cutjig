# Core Cutter Test Jig Design Report

<!-- Step 14.9 topic-sentence outline, rebuilt from Quinn's DOCX of 2026-12-20; r2 rebuild of sections 2 to 4 from his 16:51 master. Quinn's multi-sentence paragraphs sit whole on one line; the first sentence is the topic sentence. Contract: the report test plan. Each paragraph is its topic sentence on one line; the comment under it carries id, covers (test IDs) and facts (FACT test IDs for the numbers in the sentence). Own-design claims carry no source. External claims carry an APA in-text citation to the References section. Figure and table caption lines sit where they appear in the DOCX. -->

Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary
<!-- id: P0.1 | covers: FB-13 | facts: none | front matter (byline) -->

## 1 Thesis Statement

The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.
<!-- id: P1.1 | covers: TH-01, TH-02, TH-05, WD-C2, AU-01, CS-08, CA-02, WD-A2, WD-A3, CS-05 | facts: F-01, F-17, F-19, F-20, F-22, F-28, F-30 | Quinn's thesis, grammar and clarity fixes only (R4) -->

*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*
<!-- Figure 1 (CA-02, WD-A2): FreeCAD schematic of the whole jig, macro named at build. Body claim P1.1. -->

## 2 Frame

The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle.
<!-- id: P2.1 | covers: FR-01, F-12, F-13, F-16, AU-01, TH-04 | facts: F-12, F-13 | Quinn's P3.1 (16:51 master), unchanged -->

3D-printed brackets join the 30-6060 aluminum extrusion at every frame joint.
<!-- id: P2.2 | covers: FR-02, F-14, F-15, CS-04 | facts: none | Quinn's P3.3 (16:51 master); "The material" names the frame, "3D printed" hyphenated; r2 Writer: "material ... bracketry" to "is ... brackets" (FR-02 wording); r2 Writer B: cold-read mark 2, brackets at every joint as the new fact (FR-02) -->

The top triangle comes off for servicing the sled and drill.
<!-- id: P2.3 | covers: FR-03 | facts: none | Quinn's P3.5 (16:51 master), unchanged -->

## 3 Linear Motion System

The linear motion system lowers the sled and the drill into core-cutting position.
<!-- id: P3.1 | covers: AU-01, TH-04 | facts: none | Quinn's P4.1 (16:51 master); "core-cutting" hyphenated; r2 Writer: "moves ..., and with it the drill, down" to "lowers the sled and the drill" -->

A linear rail attaches to each of the three vertical columns.
<!-- id: P3.2 | covers: LM-01, F-17, F-18 | facts: F-17 | Quinn's P4.2 (16:51 master); passive "are attached" to "attach" (r2 Editor); r2 Writer: one rail per column stated (LM-01) -->

One 1 m leadscrew attaches to the side of each column. Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled with the power off.
<!-- id: P3.3 | covers: LM-02, F-19, F-20, F-21, F-22, CS-05, CS-08 | facts: F-19, F-20, F-22 | Quinn's P4.3 (16:51 master), three sentences kept whole on one line (P1.1 form); one leadscrew per column; 1 m from his thesis (CS-08); 100-to-1 house form; r2 Writer: sentences 2 and 3 joined on one subject; "lift motors" named at first use -->

## 4 Sled

The sled carries the drill on the linear motion system through a 500 mm capture stroke, the drill's travel down over the core.
<!-- id: P4.1 | covers: F-23, AU-01, TH-04 | facts: F-23 | Quinn's P5.1 (16:51 master); comma before "through" cut; r2 Writer B: mark 3, capture stroke defined -->

The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. The sled base also carries the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture.
<!-- id: P4.2 | covers: DL-01, DL-03, F-24, F-25, F-26, F-27 | facts: F-27 | Quinn's P5.2 (16:51 master), three sentences kept whole on one line; grammar, units and P-COPULA fixes listed in the r2 disposition; r2 Writer: "lower" to "bottom of the sled"; passive pipe sentence to active; lead nuts before the collar provision so the collar leads into P4.3; r2 Writer B: mark 4, "provision for" to "supports" -->

The drill hangs from the sled by the bevel ring gear on its flange. The ring gear connects to a large back cap, and the back cap attaches to the outer barrel, the main structure of the drill. The 12 mm pinion shafts carry most of the drill weight, and the stabilizer collar carries some.
<!-- id: P4.3 | covers: DL-02, F-32, TE-01 | facts: F-32 | Quinn's P5.4 (16:51 master), three sentences kept whole on one line; "lower support collar" is the stabilizer collar (one name, r2 rule 2); fact flag F3 (collar support) open for Quinn; DL-02 accepts the collar statement (Orchestrator ruling 2026-12-20); covers F-32, DL-02 of cut P5.5 already here; TE-01 added (outer barrel, back cap, ring gear part of the stack); r2 Writer: which-clause split; "12 mm pinion shafts" (Quinn's term) -->

## 5 Drill

The top end, the drive assembly at the head of the drill, turns the drill and carries a separate drive for the iris.
<!-- id: P5.1 | covers: TE-01, AU-01, TH-04 | facts: none | drill section lead (old P6.1); old P9.1 folded into P5.19; r2 Writer B: mark 5, top end defined -->

The back cap holds the gearbox, and the flange bolts to the back cap's top face.
<!-- id: P5.2 | covers: TE-01, F-33 | facts: none | r2 Editor: outer barrel to back cap link cut, stated in P4.3 -->

The drill bevel is a 96-tooth ring gear on the flange with its teeth facing down.
<!-- id: P5.3 | covers: TE-01, F-28, F-29 | facts: F-28 -->

Three NEMA 23 motors drive the drill bevel through 16-tooth pinions that mesh from below at 120-degree spacing.
<!-- id: P5.4 | covers: TE-02, F-28, F-30, CS-05 | facts: F-30, F-28 -->

The iris bevel is a second 96-tooth ring gear that faces up and turns about the flange on a ball race between the two bevels.
<!-- id: P5.6 | covers: TE-03, F-31, F-29 | facts: F-31 -->

The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out).
<!-- id: P5.7 | covers: PS-01, AU-03, AN-03, F-36 | facts: F-36 | comments C0, C1, C2; the old P7.1 clause on the motors turning the inner barrel slowly is folded into P5.18 -->

The gearbox has two helical planetary stages whose ring gears turn with the back cap and the outer barrel.
<!-- id: P5.8 | covers: PS-01, F-37 | facts: F-37 -->

The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring.
<!-- id: P5.9 | covers: F-34, PS-03, AN-03 | facts: F-34 -->

The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.
<!-- id: P5.10 | covers: F-35, PS-03, AN-03 | facts: F-35 -->

The input spider, the input-stage planet carrier, prints in one piece with its planet pins. M6 screws hold the five input planets on their pins.
<!-- id: P5.11 | covers: PS-02, F-38 | facts: none | r2 Writer B: mark 6, planet attachments named as the screws holding the planets (Q-R5) -->

The gearbox gears print in CF-PC and run on PTFE thrust washers cut from sheet.
<!-- id: P5.12 | covers: F-39, PS-03 | facts: none -->

The iris at the drill tip severs the core and holds it in the drill during the lift.
<!-- id: P5.13 | covers: IR-01, TH-04 | facts: none -->

The inner barrel turns against the outer barrel to open and close the iris at their tip ends.
<!-- id: P5.14 | covers: IR-01, F-40 | facts: none -->

The iris throat is 101.5 mm for the 100 mm core.
<!-- id: P5.15 | covers: F-11 | facts: F-11 -->

Three NEMA 17 motors turn the iris bevel through pinions. The iris bevel's own flange carries a steel rod down inside the drill flange to the gearbox input sun.
<!-- id: P5.16 | covers: IR-03, F-40, F-41, F-30 | facts: F-30 | r2 Writer B: mark 7, drive path in two sentences (IR-03 order kept) -->

The iris motors run in step with the drill while the iris holds its position, so the drill, gearbox and barrels turn as one.
<!-- id: P5.17 | covers: IR-02 | facts: none | r2 Writer B: mark 8, "at idle" defined -->

The iris closes when the iris motors slow, the input sun turns against the back cap and the output spider turns the inner barrel slowly against the outer barrel.
<!-- id: P5.18 | covers: IR-02, F-40 | facts: none -->

The outer and inner barrels are aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in walls and a PTFE sleeve between them.
<!-- id: P5.19 | covers: DB-01, F-42 | facts: F-42 | old P9.2; old P9.1 folded here -->

Radial M6 screws join the outer barrel to the back cap and the inner barrel to the output spider.
<!-- id: P5.20 | covers: DB-01, DB-02 | facts: none -->

Printed drilling guides locate the radial screw holes in both barrels, and two printed saw-cut jigs set the barrel lengths.
<!-- id: P5.21 | covers: DB-03, F-44, F-43 | facts: F-44 | r2 Writer B: mark 9, "drilling guides" -->

## 6 Core Holder

The core holder holds the core vertical through the cut cycle and carries its weight through the collet to the base.
<!-- id: P6.1 | covers: ST-01, F-09, AU-01, TH-04 | facts: none | comment C4 -->

The core holder takes cores from 90 to 105 mm in diameter with seven collets, one for each 2.5 mm step.
<!-- id: P6.2 | covers: ST-03, F-01, F-02, F-05 | facts: F-01 -->

A threaded wing nut drives a clamp sleeve down the collet's 10-degree cone to compress the collet on the core.
<!-- id: P6.3 | covers: ST-02, F-03, F-07 | facts: F-03 | r2 Writer B: mark 10, wing nut and clamp sleeve introduced -->

The wing nut's thread transfers enough compressive load to the collet to hold the core.
<!-- id: P6.4 | covers: F-08, F-06, SR-05 | facts: none -->

The collet holder lifts out of two printed saddle halves on the base without tools.
<!-- id: P6.5 | covers: ST-04, F-10, CS-07 | facts: F-10 -->

## 7 Fabrication and Bill of Materials

Table 1 counts the jig's extrusion, aluminum plate, marine-grade plywood, rails and blocks, leadscrews, motors, barrel tube, PVC pipe and printed parts.
<!-- id: P7.1 | covers: FAB-01, WD-A3, CA-05 | facts: none -->

*Table 1. Bill of materials by class with counts, no fasteners.*
<!-- Table 1 (FAB-01): parts by class with design counts. Body claim P7.1. -->

The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base.
<!-- id: P7.2 | covers: FAB-02, F-39, F-25 | facts: F-25 -->

Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.).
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

Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled.
<!-- id: PA.8 | covers: EA-05, F-52 | facts: F-52 -->

Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1.
<!-- id: PA.9 | covers: EA-05 | facts: none -->

*Figure A1. Motor wiring schematic.*
<!-- Figure A1 (EA-06): FreeCAD wiring schematic. Body claims PA.1 to PA.9. -->

*Table A1. Electrical parts.*
<!-- Table A1 (EA-06): drill motor, stepper driver, stepstick adapter, ULN2803A, 680 ohm resistors, INA228, shunt, HX711, load cell, distribution block, logger, both supplies. -->

## Appendix B Energy Measurement

A beam load cell on a 50 mm arm under the core holder reads the cut torque, and its integral over drill rotation is the primary energy measurement.
<!-- id: PB.1 | covers: EB-01, EB-07, F-53 | facts: F-53 -->

An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).
<!-- id: PB.2 | covers: EB-02, F-54 | facts: F-54 -->

In an air close the iris closes with no core in the drill, and the core holder torque reads zero.
<!-- id: PB.3 | covers: EB-01 | facts: none -->

Dead weights on the 50 mm arm calibrate the load cell.
<!-- id: PB.4 | covers: EB-01 | facts: F-53 -->

An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022).
<!-- id: PB.5 | covers: EB-03, F-55 | facts: F-55 -->

The electrical cut energy is the core-run trunk energy less the mean of the two air closes that bracket it.
<!-- id: PB.6 | covers: EB-03 | facts: none -->

The drill pull-out torque at the lowest DM556 current step is 10.1 N m, above the 10 N m collet hold. The lowest step is 2.1 A peak (Leadshine, 2009), and 10.1 N m is the combined torque of the three drill motors at the drill. So the logger stops all motors when the core holder torque reaches 9.0 N m.
<!-- id: PB.7 | covers: EB-04, F-56 | facts: F-56 | r2 Writer B: mark 12, split; 10.1 N m is the three-motor total at the drill; citation on the 2.1 A step -->

The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through the 100 mm core, between leaf faces at radii 67.58 and 70.75 mm.
<!-- id: PB.8 | covers: EB-05, EB-07, F-57 | facts: F-57 -->

Each leaf crossing cuts 0.3 mm deep or less because the iris close takes at least 94 s.
<!-- id: PB.9 | covers: EB-05, F-58 | facts: F-58 | r2 Writer B: mark 13, cause and effect in plain order -->

Specific energy is the load-cell cut energy divided by the kerf volume.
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


