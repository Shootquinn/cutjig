# Core Cutter Test Jig Design Report

Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary

## 1 Thesis Statement

The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.

*Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled.*

## 2 Frame

The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle.

3D-printed brackets join the 30-6060 aluminum extrusion at frame joints.

The top triangle comes off for servicing the sled and drill.

## 3 Linear Motion System

The linear motion system lowers the sled and the drill into core-cutting position.

A linear rail attaches to each of the three vertical columns.

One 1 m leadscrew attaches to the side of each column. Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power is off.

## 4 Sled

The sled carries the drill on the linear motion system through a 500 mm capture stroke.

The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. The sled base also provides attachment locations for the lead nuts of the linear motion system and supports the stabilizer collar that limits drill runout during core capture.

The drill hangs from the sled by the bevel ring gear, on its flange. The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load.

## 5 Drill

The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris.

The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap.

The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down.

Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears.

The iris bevel gear is a second 96-tooth ring gear that faces up. Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear.

The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring.

The inner barrel turns against the outer barrel to open and close the iris. This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque.

The outer and inner barrels are aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space.

## 6 Core Holder

The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments.

A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to the core.

## 7 Bill of Materials

*Table 1. Bill of materials by class with counts, no fasteners.*

The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base.

Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.).

## Appendix A Electronics

Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega.

Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors.

The three drivers in each of the drill and iris groups share one step, direction and enable line.

One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring.

Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009).

A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver.

The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers.

Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled.

Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1.

*Figure A1. Motor wiring schematic.*

*Table A1. Electrical parts.*

## Appendix B Energy Measurement

A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy.

An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.).

In an air close the iris closes with no core in the drill, and the core holder torque reads zero.

Dead weights on the 50 mm arm calibrate the load cell.

An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022).

The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it.

The logger stops all motors when the core holder torque reaches 9.0 N m.

The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through.

Specific energy is the load-cell cut energy divided by the kerf volume.

*Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware).*

*Figure B1. Section through the iris leaves showing the spherical-shell kerf.*

## References

Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet].

Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0).

Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/

Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet].
