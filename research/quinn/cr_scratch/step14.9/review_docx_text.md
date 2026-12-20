# Core Cutter Test Jig Design Report

Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary

## 1. Thesis Statement

The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.

*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*

## 2. Frame

<!-- P2.1 --> The frame holds the rails, the jackscrews and the core holder in fixed positions around the drill axis.

<!-- P2.2 --> The frame consists of a free-standing base, three 30-6060 extrusion columns 1540 mm long and three 980 mm top bars that form the top triangle.

<!-- P2.3 --> Printed parts form every frame joint, so the columns stay whole and undrilled.

<!-- P2.4 --> Printed corner brackets called Carlos's elbows join the top bars at the three corners of the top triangle.

<!-- P2.5 --> The top triangle comes off for service.

## 3. Linear Motion System

<!-- P3.1 --> The linear motion system moves the sled and the drill down over the core and back up.

<!-- P3.2 --> One HGR15 rail line on the inboard face of each column guides the sled through two HGH15CA rail blocks.

<!-- P3.3 --> Three 1 m Tr10x8 jackscrews, one beside each column, drive the sled through brass lead nuts in the stabilizer ring at the bottom of the sled.

<!-- P3.4 --> Each jackscrew hangs from a bearing in its top guide, and a geared NEMA 17 motor turns it from the bottom end.

<!-- P3.5 --> The three lift motors run as one axis so the sled stays level on its three rails.

<!-- P3.6 --> The lift motors' 100-to-1 gearheads hold the sled with the power off.

## 4. Sled

<!-- P4.1 --> The sled carries the drill down over the core and back up through a 500 mm stroke.

<!-- P4.2 --> The stabilizer ring at the bottom of the sled carries the rail-block brackets, the three lead nuts and the three V-wheels.

<!-- P4.3 --> Six link pipes stand on the stabilizer ring in printed sockets and carry the drill ring, the aluminum plate that holds the top end, at their tops.

<!-- P4.4 --> The drill hangs from the sled with its flange bevel ring on the stub shafts of the drill-motor pinions.

<!-- P4.5 --> The three V-wheels on the stabilizer ring bear on a V-ridge collar on the outer barrel and steady the drill below its flange.

## 5. Drill

<!-- P5.1 --> The top end at the head of the drill turns the drill and carries a separate drive for the iris.

<!-- P5.2 --> The top-end stack runs up from the drill tip through the outer barrel, the back cap that holds the gearbox and the flange bolted to the back cap's top face.

<!-- P5.3 --> The drill bevel is a 96-tooth ring gear on the flange with its teeth facing down.

<!-- P5.4 --> Three NEMA 23 motors drive the drill bevel through 16-tooth pinions that mesh from below at 120-degree spacing.

<!-- P5.5 --> The pinion stub shafts carry the weight of the drill in bronze bushings.

<!-- P5.6 --> The iris bevel is a second 96-tooth ring gear that faces up and turns about the flange on a ball race between the two bevels.

<!-- P5.7 --> The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out).

<!-- P5.8 --> The gearbox has two helical planetary stages whose ring gears turn with the back cap and the outer barrel.

<!-- P5.9 --> The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring.

<!-- P5.10 --> The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.

<!-- P5.11 --> The input spider, the input-stage planet carrier, prints in one piece with its planet pins, and M6 screws hold the planet attachments.

<!-- P5.12 --> The gearbox gears print in CF-PC and run on PTFE thrust washers cut from sheet.

<!-- P5.13 --> The iris at the drill tip severs the core and holds it in the drill during the lift.

<!-- P5.14 --> The inner barrel turns against the outer barrel to open and close the iris at their tip ends.

<!-- P5.15 --> The iris throat is 101.5 mm for the 100 mm core.

<!-- P5.16 --> Three NEMA 17 motors drive the gearbox input sun through pinions, the iris bevel and its flange, and a steel rod.

<!-- P5.17 --> At idle the iris motors run in step with the drill, so the drill, gearbox and barrels turn as one.

<!-- P5.18 --> The iris closes when the iris motors slow, the input sun turns against the back cap and the output spider turns the inner barrel slowly against the outer barrel.

<!-- P5.19 --> The outer and inner barrels are aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in walls and a PTFE sleeve between them.

<!-- P5.20 --> Radial M6 screws join the outer barrel to the back cap and the inner barrel to the output spider.

<!-- P5.21 --> Printed drill guides locate the radial screw holes in both barrels, and two printed saw cut jigs set the barrel lengths.

## 6. Core Holder

<!-- P6.1 --> The core holder holds the core vertical through the cut cycle and carries its weight through the collet to the base.

<!-- P6.2 --> The core holder takes cores from 90 to 105 mm in diameter with seven collets, one for each 2.5 mm step.

<!-- P6.3 --> The wing nut drives the clamp sleeve down the collet's 10-degree cone to compress the collet on the core.

<!-- P6.4 --> The wing nut's thread transfers enough compressive load to the collet to hold the core.

<!-- P6.5 --> The collet holder lifts out of two printed saddle halves on the base without tools.

## 7. Fabrication and Bill of Materials

<!-- P7.1 --> Table 1 counts the jig's extrusion, aluminum plate, marine-grade plywood, rails and blocks, jackscrews, motors, barrel tube, PVC pipe and printed parts.

*Table 1. Bill of materials by class with counts, no fasteners.*

<!-- P7.2 --> The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill ring and 20 mm marine-grade plywood for the stabilizer ring.

<!-- P7.3 --> Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.).

## Appendix A. Electronics

<!-- PA.1 --> Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.

<!-- PA.2 --> Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.

<!-- PA.3 --> The three drivers in each of the drill and iris groups share one step, direction and enable line.

<!-- PA.4 --> One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.

<!-- PA.5 --> Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009).

<!-- PA.6 --> A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.

<!-- PA.7 --> The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.

<!-- PA.8 --> Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled.

<!-- PA.9 --> Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1.

*Figure A1. Motor wiring schematic.*

*Table A1. Electrical parts.*

## Appendix B. Energy Measurement

<!-- PB.1 --> A beam load cell on a 50 mm arm under the core holder reads the cut torque, and its integral over drill rotation is the primary energy measurement.

<!-- PB.2 --> An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).

<!-- PB.3 --> In an air close the iris closes with no core in the drill, and the core holder torque reads zero.

<!-- PB.4 --> Dead weights on the 50 mm arm calibrate the load cell.

<!-- PB.5 --> An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022).

<!-- PB.6 --> The electrical cut energy is the core-run trunk energy less the mean of the two air closes that bracket it.

<!-- PB.7 --> The drill pull-out torque at the lowest DM556 current step of 2.1 A peak is 10.1 N m, above the 10 N m collet hold (Leadshine, 2009), so the logger stops all motors when the core holder torque reaches 9.0 N m.

<!-- PB.8 --> The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through the 100 mm core, between leaf faces at radii 67.58 and 70.75 mm.

<!-- PB.9 --> The iris close takes at least 94 s to hold the depth of cut at 0.3 mm or less each time a leaf crosses the cut.

<!-- PB.10 --> Specific energy is the load-cell cut energy divided by the kerf volume.

*Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).*

*Figure B1. Section through the iris leaves showing the spherical-shell kerf.*

## References

Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet].

Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0).

Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/

Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet].

## Comment Disposition

| # | Comment | Disposition | Paragraphs |
|---|---|---|---|
| C0 | Quinn, on old heading 7: one section for the top end, drill barrels and gearbox; describe the mechanism as a compound planetary gearbox and drop the old name. | Merged into 5 Drill in the order top end, gearbox, iris drive, drill barrels. The mechanism is the compound planetary gearbox, short form gearbox, throughout. | P5.1 to P5.21 |
| C1 | Guest, on old P7.1: add "with a gear reduction ratio of 16 (in) to 1 (out)". | The gearbox lead paragraph states the ratio in those words. | P5.7 |
| C2 | Guest, on old P7.1: ratio = (1 + Z_ring1/Z_sun1)(1 + Z_ring2/Z_sun2). | Tooth counts match the design: (1 + 100/60)(1 + 100/20) = (8/3)(6) = 16. | P5.7, P5.9, P5.10 |
| C3 | Quinn, on old heading 8: the iris drive is part of the drill section. | The iris drive paragraphs sit in 5 Drill after the gearbox. | P5.13 to P5.18 |
| C4 | Quinn, on old heading 2: the part is a core holder; one component of it is the collet holder. | Section 6 Core Holder. Names: core holder (assembly), collet holder (seats the collet), clamp sleeve (driven down the collet cone by the wing nut). Figure 1 and Table B1 captions carry the new names. | P6.1 to P6.5, PB.1, PB.3, PB.7, Figure 1, Table B1 |
| F1 | Thesis fact flag: the gearbox "attaches to the inner drill barrel". | The gearbox sits in the back cap on the outer barrel; the output spider joins the inner barrel. Thesis text left for Quinn. | P1.1; P5.8, P5.18, P5.20 |
| F2 | Thesis fact flag: "30-6060 aluminum extrusion and 3D-printed parts". | The list leaves out aluminum plate, plywood, barrel tube and PVC pipe. Thesis text left for Quinn. | P1.1; P7.1, P7.2 |
