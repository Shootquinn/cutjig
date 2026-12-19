# Core Cutter Test Jig Design Report

<!-- Step 14 topic-sentence outline. Contract: report_test_plan.md (149 tests). Each paragraph is its topic sentence; the comment under it carries id, covers (test IDs) and facts (test ID and source status for every number in the sentence). Figures and tables are listed where they sit. -->

Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary
<!-- id: P0.1 | covers: FB-13 | facts: none | front matter (byline) -->

## 1 Summary

The core cutter test jig holds a core vertical, lowers the spinning drill over it, closes the iris at the drill tip to cut the core free and hold it, and lifts it out.
<!-- id: P1.1 | covers: SUM-01, TH-01, TH-02, TH-05, WD-C2, AU-01 | facts: none -->

The jig has eight subsystems, the Christmas tree stand with its collets and wing nut, the frame, the linear motion system, the sled, the top end, the propeller speed reduction unit (PSRU), the iris drive and the drill barrels.
<!-- id: P1.2 | covers: SUM-02, TH-03, WD-C2, AU-03, CA-02, WD-A2, WD-A3 | facts: eight SUM-02 (VERIFIED) -->

The Christmas tree stand holds the core in one of seven collets, which span cores from 90 to 105 mm in 2.5 mm steps.
<!-- id: P1.3 | covers: TH-01, WD-C2, CS-08 | facts: seven, 90 to 105, 2.5 F-01 (VERIFIED) -->

A threaded wing nut drives the holder down over the collet and clamps the collet on the core.
<!-- id: P1.4 | covers: TH-01, WD-C2 | facts: none -->

Three Tr10x8 jackscrews on NEMA 17 motors raise and lower the sled and drill on three HGR15 rails.
<!-- id: P1.5 | covers: TH-01 | facts: three jackscrews F-19 (VERIFIED); three NEMA 17 F-20 (VERIFIED); three rails F-17 (VERIFIED) -->

Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring that is part of the drill flange.
<!-- id: P1.6 | covers: TH-01, CS-05 | facts: three NEMA 23, 96-tooth F-30 (VERIFIED); F-28 (VERIFIED) -->

Three NEMA 17 motors close the iris by turning the inner barrel against the outer barrel through a second bevel ring and the PSRU in the drill's back cap.
<!-- id: P1.7 | covers: TH-01, CS-05 | facts: three NEMA 17 F-30 (VERIFIED) -->

The jig builds from 30-6060 aluminum extrusion, printed parts in PLA with CF-PC gears and shaft supports, and hardware on hand.
<!-- id: P1.8 | covers: SUM-03 | facts: none -->

<!-- Figure 1 (CA-02, WD-A2): the whole jig from the QMOD screengrab, CUT JIG - QMOD SCREENGRAB 12-16-26.png, with stand, frame, linear motion system, sled and drill labelled. Body claim P1.2. -->

## 2 Christmas Tree Stand, Collets and Wing Nut

The Christmas tree stand holds the core vertical through the cut cycle and carries its weight through the collet to the base.
<!-- id: P2.1 | covers: ST-01, F-09, AU-01, TH-04 | facts: none -->

Seven collets, one for each 2.5 mm step from 90 to 105 mm, give the stand its range of core sizes.
<!-- id: P2.2 | covers: ST-03, F-01, F-02, F-05 | facts: seven, 2.5, 90 to 105 F-01 (VERIFIED) -->

The wing nut drives the holder down the collet's 10 degree cone and compresses the collet on the core.
<!-- id: P2.3 | covers: ST-02, F-03, F-07 | facts: 10 degree F-03 (VERIFIED) -->

The wing nut runs on a thread so that it transfers enough compressive load to the collet to hold the core.
<!-- id: P2.4 | covers: F-08, F-06, SR-05 | facts: none -->

The stand lifts out of two printed saddle halves on the base without tools.
<!-- id: P2.5 | covers: ST-04, F-10, CS-07 | facts: two F-10 (VERIFIED) -->

## 3 Frame

The frame holds the rails, the jackscrews and the stand in fixed positions around the drill axis.
<!-- id: P3.1 | covers: FR-01, AU-01, TH-04 | facts: none -->

The frame is a free-standing base, three 1540 mm 30-6060 extrusion columns and three 980 mm top bars that form the top triangle.
<!-- id: P3.2 | covers: FR-01, F-12, F-13, F-16 | facts: three, 1540 F-12 (VERIFIED); three, 980 F-13 (VERIFIED) -->

Printed parts make every frame joint, so the columns stay whole and undrilled.
<!-- id: P3.3 | covers: FR-02, F-15 | facts: none -->

A Carlos's elbow joins the top bars at each of the three top-triangle corners.
<!-- id: P3.4 | covers: FR-02, F-14, CS-04 | facts: three F-14 (VERIFIED) -->

The top bars come off for installation and service, because the stabilizer ring of the sled is wider than the top-triangle opening.
<!-- id: P3.5 | covers: FR-03 | facts: none -->

## 4 Linear Motion System

The linear motion system moves the sled, and with it the drill, down over the core and back up.
<!-- id: P4.1 | covers: LM-01, AU-01, TH-04 | facts: none -->

One HGR15 rail line on the inboard face of each column guides the sled through two HGH15CA rail blocks.
<!-- id: P4.2 | covers: LM-01, F-17, F-18 | facts: one rail line F-17 (VERIFIED); two blocks F-18 (VERIFIED) -->

Three Tr10x8 jackscrews, one beside each column, drive the sled through brass nuts in the stabilizer ring.
<!-- id: P4.3 | covers: LM-02, F-19 | facts: three F-19 (VERIFIED) -->

Each jackscrew hangs from a bearing in its top guide and turns on a NEMA 17 motor below it.
<!-- id: P4.4 | covers: LM-02, F-20, F-21, CS-05 | facts: none -->

The three lift motors run as one axis so the sled stays level on its three rails.
<!-- id: P4.5 | covers: LM-03 | facts: three motors F-20 (VERIFIED); three rails F-17 (VERIFIED) -->

The Tr10x8 jackscrews back-drive at power off and lower the sled onto printed rail stops.
<!-- id: P4.6 | covers: F-22 | facts: none -->

## 5 Sled

The sled carries the drill down over the core and back up through a 500 mm capture stroke.
<!-- id: P5.1 | covers: DL-01, F-23, AU-01, TH-04 | facts: 500 F-23 (VERIFIED) -->

The stabilizer ring at the bottom of the sled carries the rail-block brackets, the three lead nuts and the three V-wheels.
<!-- id: P5.2 | covers: DL-01, F-25 | facts: three, three F-25 (VERIFIED) -->

Six link pipes stand on the stabilizer ring in printed sockets and carry the drill ring at their tops.
<!-- id: P5.3 | covers: DL-01, F-27, F-24 | facts: six F-27 (VERIFIED) -->

The drill hangs from the sled by its flange bevel ring, which rests on the pinion stub shafts.
<!-- id: P5.4 | covers: DL-02 | facts: none -->

Three V-wheels on the stabilizer ring bear on a V-ridge collar on the outer barrel and steady the drill below its flange.
<!-- id: P5.5 | covers: DL-03, F-26 | facts: three F-26 (VERIFIED) -->

## 6 Top End

The top end turns the drill and carries the separate drive that works the iris.
<!-- id: P6.1 | covers: TE-01, AU-01, TH-04 | facts: none -->

The top-end stack runs from the drill tip through the outer barrel, the back cap that holds the PSRU and the flange bolted to the back cap's aft face.
<!-- id: P6.2 | covers: TE-01, F-33 | facts: none -->

The drill bevel is a 96-tooth ring gear on the flange with its teeth facing down.
<!-- id: P6.3 | covers: TE-01, F-28, F-29 | facts: 96 F-28 (VERIFIED) -->

Three NEMA 23 motors drive the drill bevel through 16-tooth pinions that mesh from below at 120 degree spacing.
<!-- id: P6.4 | covers: TE-02, F-28, F-30, CS-05 | facts: three F-30 (VERIFIED); 16 F-28 (VERIFIED); 120 TE-02 (VERIFIED) -->

The pinion stub shafts carry the weight of the drill in bronze bushings.
<!-- id: P6.5 | covers: F-32, DL-02 | facts: none -->

The iris bevel, a second 96-tooth ring with its teeth up, turns about the flange on a ball race between the two bevels.
<!-- id: P6.6 | covers: TE-03, F-31, F-29 | facts: 96, two F-31 (VERIFIED) -->

## 7 Propeller Speed Reduction Unit

The PSRU in the back cap reduces the iris drive so that the three NEMA 17 motors turn the inner barrel slowly against the outer barrel.
<!-- id: P7.1 | covers: PS-01, AU-01, AU-03, TH-04 | facts: three F-30 (VERIFIED) -->

The PSRU is a two-stage helical planetary whose two ring gears turn with the back cap and the outer barrel.
<!-- id: P7.2 | covers: PS-01, F-37 | facts: two, two PS-01 (VERIFIED) -->

The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring.
<!-- id: P7.3 | covers: F-34, PS-03 | facts: 60, five, 20, 100 F-34 (VERIFIED) -->

The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.
<!-- id: P7.4 | covers: F-35, PS-03 | facts: 20, three, 40, 100 F-35 (VERIFIED) -->

The input spider prints in one piece with its planet pins and takes M6 screws at the planet attachments.
<!-- id: P7.5 | covers: PS-02, F-38 | facts: none -->

The PSRU gears print in CF-PC and run on PTFE thrust washers cut from sheet.
<!-- id: P7.6 | covers: F-39, PS-03 | facts: none -->

## 8 Iris Drive

The iris at the drill tip severs the core and holds it in the drill for the lift out.
<!-- id: P8.1 | covers: IR-01, AU-01, TH-04 | facts: none -->

Turning the inner barrel against the outer barrel opens and closes the iris at their tip ends.
<!-- id: P8.2 | covers: IR-01, F-40 | facts: none -->

The iris throat is 101.5 mm for the 100 mm core.
<!-- id: P8.3 | covers: F-11 | facts: 101.5, 100 F-11 (VERIFIED) -->

Three NEMA 17 pinions drive the iris bevel, which turns the PSRU input sun through the iris flange and a steel rod.
<!-- id: P8.4 | covers: IR-03, F-40, F-41, F-30 | facts: three F-30 (VERIFIED) -->

At idle the NEMA 17 motors run in step with the drill, so the drill, PSRU and barrels turn as one.
<!-- id: P8.5 | covers: IR-02 | facts: none -->

To close the iris, the NEMA 17 motors slow, the sun turns against the back cap and the output spider turns the inner barrel against the outer barrel.
<!-- id: P8.6 | covers: IR-02, F-40 | facts: none -->

## 9 Drill Barrels

The two drill barrels carry the iris at the drill tip and take the drill and iris drives down from the top end.
<!-- id: P9.1 | covers: DB-01, AU-01, TH-04 | facts: two F-42 (VERIFIED) -->

The outer and inner barrels are aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in wall, separated by a PTFE sleeve.
<!-- id: P9.2 | covers: DB-01, F-42 | facts: 1/8, 6.00, 5.5 F-42 (VERIFIED) -->

Radial M6 screws join the outer barrel to the back cap and the inner barrel to the output spider.
<!-- id: P9.3 | covers: DB-01, DB-02 | facts: none -->

Printed tooling prepares both barrels, with drill guides for the radial screw holes and two saw cut jigs for length.
<!-- id: P9.4 | covers: DB-03, F-44, F-43 | facts: two F-44 (VERIFIED) -->

## 10 Analysis

The design meets four requirements, a 90 to 105 mm collet range, a 101.5 mm iris throat for the 100 mm core, a 500 mm capture stroke and a drill bevel no wider than 340 mm.
<!-- id: P10.1 | covers: AN-01, CA-05 | facts: four AN-01 (VERIFIED); 90 to 105 F-01 (VERIFIED); 101.5, 100 F-11 (VERIFIED); 500 F-23 (VERIFIED); 340 F-29 (VERIFIED) -->

<!-- Table 1 (AN-01, CA-05): requirements with sources, four rows. Body claim P10.1. -->

The 10 degree cone converts the wing nut's axial force into radial grip on the core, as the free-body diagram of the holder, collet and core shows.
<!-- id: P10.2 | covers: AN-02, AN-04, WD-A2 | facts: 10 F-03 (VERIFIED) -->

<!-- Figure 2 (AN-02, WD-A2): clamp free-body diagram, FreeCAD render with its macro named, axial force, cone normal and radial grip, no torque value. Body claim P10.2. -->

The 10 degree cone self-locks because tan 10 degrees, 0.176, is below 0.25, the lowest kinetic friction coefficient of the pair.
<!-- id: P10.3 | covers: F-04, AN-04 | facts: 10, 0.176, 0.25 F-04 (VERIFIED) -->

The drill bevel reduces the NEMA 23 pinion speed by 96 to 16, a ratio of 6.
<!-- id: P10.4 | covers: AN-03, F-28, AN-04 | facts: 96, 16, 6 F-28 (VERIFIED) -->

The PSRU input and output stages give ratios of 2.667 and 6 from their tooth counts.
<!-- id: P10.5 | covers: AN-03, F-36, AN-04 | facts: 2.667, 6 F-36 (VERIFIED) -->

## 11 Fabrication and Bill of Materials

The jig builds from extrusion, aluminum plate, marine-grade plywood, rails and blocks, lead screws, motors, barrel tube, PVC pipe and printed parts, counted in Table 2.
<!-- id: P11.1 | covers: FAB-01, WD-A3, CA-05 | facts: none -->

<!-- Table 2 (FAB-01): bill of materials by class with counts from release/bom.md and release/topend/bom.md, no fasteners. Body claim P11.1. -->

The part materials are PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill ring and 20 mm marine-grade plywood for the stabilizer ring.
<!-- id: P11.2 | covers: FAB-02, F-39, F-25 | facts: 20 F-25 (VERIFIED) -->

Every printed part fits the 360 mm cube of the Prusa XL printer.
<!-- id: P11.3 | covers: FAB-03 | facts: 360 FAB-03 (VERIFIED) -->

## 12 Resolution

One cut cycle uses every subsystem in turn, as the stand clamps the core, the sled lowers the spinning drill over it, the iris closes and the sled lifts the core out.
<!-- id: P12.1 | covers: RES-03, RES-01 | facts: none -->

The Christmas tree stand, frame, linear motion system, sled, top end, PSRU, iris drive and drill barrels together hold a core from 90 to 105 mm, cut it free at the drill tip and lift it out.
<!-- id: P12.2 | covers: RES-01, RES-02, TH-03, CA-04 | facts: 90 to 105 F-01 (VERIFIED) -->

## References

<!-- Reference list (FB-11, FB-12): APA 7 entries for every source cited in the body, set at Step 15. -->
