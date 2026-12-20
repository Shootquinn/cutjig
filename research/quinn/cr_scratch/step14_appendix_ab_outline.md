# Appendices A and B: topic-sentence outline

<!-- Step 14 draft, 2026-12-19, for The Editor to insert into report_outline_review.docx after review. Each paragraph is its topic sentence; the comment under it carries the id and the source. -->

## Appendix A Electronics

Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.
<!-- id: PA.1 | source: release/electrical.md line 5 -->

Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.
<!-- id: PA.2 | source: release/electrical.md socket map, lines 27-28; release/bom.md Bought rows (drill motor, stepper driver) -->

The three drivers in each of the drill and iris groups share one step, direction and enable line.
<!-- id: PA.3 | source: release/electrical.md lines 36, 38-45 -->

One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.
<!-- id: PA.4 | source: release/electrical.md line 34; step21_motor_designer_measurement.md, Signal drive fix; release/bom.md Bought row (Darlington array) -->

Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor.
<!-- id: PA.5 | source: release/electrical.md line 35 (DERIVED); DM556 manual p.4 -->

A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.
<!-- id: PA.6 | source: release/electrical.md lines 12, 16, 21; release/bom.md Bought rows (power supply, motors; current shunt; distribution block) -->

The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.
<!-- id: PA.7 | source: release/electrical.md line 11; release/bom.md Bought row (power supply, logic) -->

Marlin homes each 100-to-1 geared lift motor to its own column endstop to level the sled.
<!-- id: PA.8 | source: release/electrical.md lines 29, 60-63 -->

Both supplies, the RAMPS board and the logger share one ground with its star point at the PSU1 -V terminal.
<!-- id: PA.9 | source: release/electrical.md line 18 -->

*Figure A1. Motor wiring schematic (output/electrical/wiring_schematic.pdf).*
<!-- Figure A1: output/electrical/wiring_schematic.pdf, built in FreeCAD by output/electrical/build_wiring_schematic.py. Body claims PA.1 to PA.9. -->

*Table A1. Electrical parts (release/bom.md, Bought table rows 64 to 76).*
<!-- Table A1: drill motor, stepper driver, stepstick adapter, ULN2803A, 680 ohm resistors, INA228, shunt, HX711, load cell, distribution block, logger, both supplies. -->

## Appendix B Energy Measurement

A beam load cell on a 50 mm arm under the core holder reads the cut torque as the primary energy measurement.
<!-- id: PB.1 | source: step21_motor_designer_measurement.md section 5 (ruling); release/electrical.md line 73; release/bom.md Bought row (beam load cell) -->

An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger.
<!-- id: PB.2 | source: release/electrical.md line 78; release/bom.md Bought rows (load-cell amplifier, logger) -->

The holder torque reads zero in an air close.
<!-- id: PB.3 | source: step21_motor_designer_measurement.md section 5 table, Baseline row -->

Dead weights on the 50 mm arm calibrate the load cell.
<!-- id: PB.4 | source: step21_motor_designer_measurement.md section 6 -->

An INA228 on a 10 mOhm high-side shunt ahead of all six fuses measures 36 V trunk energy as the cross-check.
<!-- id: PB.5 | source: step21_motor_designer_measurement.md sections 3, 4, 5 (ruling); release/electrical.md lines 16-17, 75; TI INA228 data sheet SLYS021A -->

The electrical cut energy is the core-run trunk energy less the mean of the two air closes that bracket it.
<!-- id: PB.6 | source: step21_motor_designer_measurement.md section 6; step21_space_resources_engineer_method.md section 5 -->

Drill pull-out torque at the lowest DM556 current step, 2.1 A peak, is 10.1 N m, above the 10 N m core hold.
<!-- id: PB.7 | source: release/electrical.md line 52 (DERIVED, step21_motor/signal.json); step21_motor_designer_measurement.md corrections item 3; params.yaml loads.torque_design (DECLARED) -->

The kerf is a spherical shell of 29,500 mm3 between the leaf faces at radii 67.58 and 70.75 mm.
<!-- id: PB.8 | source: step21_space_resources_engineer_method.md corrections item 2 and section 2 (radii MEASURED from BCTJ2 STEP; volume DERIVED) -->

The iris close takes at least 94 s to hold the depth of cut at 0.3 mm or less per leaf pass.
<!-- id: PB.9 | source: step21_space_resources_engineer_method.md section 5 (DERIVED); Zhang, Le and Detournay (2022), Table 2 -->

Specific energy equals the cut energy divided by the kerf volume less the fractured ligament volume.
<!-- id: PB.10 | source: step21_space_resources_engineer_method.md sections 1 and 2; Zhou et al. (2017), Eqs. 24-25 -->

*Table B1. Holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).*
<!-- Table B1: step21_motor_designer_measurement.md section 5 table. Body claims PB.1 to PB.6. -->

*Figure B1. Section through the iris leaves showing the spherical-shell kerf.*
<!-- Figure B1: BCTJ2_assembly for Cutjig.step, FreeCAD render. Body claims PB.8, PB.10. -->
