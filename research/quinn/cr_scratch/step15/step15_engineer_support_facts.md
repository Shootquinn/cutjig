1 paragraph has an item, 1 item in total. The other 40 paragraphs: none.

## Byline

**P0.1.** Quinn's sentence: "Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary"
- none

## 1 Thesis Statement

**P1.1.** Quinn's sentence: "The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. ... See Figure 1."
- none

## 2 Frame

**P2.1.** Quinn's sentence: "The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle."
- none

**P2.2.** Quinn's sentence: "3D-printed brackets join the 30-6060 aluminum extrusion at frame joints."
- none

**P2.3.** Quinn's sentence: "The top triangle comes off for servicing the sled and drill."
- none

## 3 Linear Motion System

**P3.1.** Quinn's sentence: "The linear motion system lowers the sled and the drill into core-cutting position."
- none

**P3.2.** Quinn's sentence: "A linear rail attaches to each of the three vertical columns."
- none

**P3.3.** Quinn's sentence: "One 1 m leadscrew attaches to the side of each column. Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled when the power is off."
- none

## 4 Sled

**P4.1.** Quinn's sentence: "The sled carries the drill on the linear motion system through a 500 mm capture stroke."
- none

**P4.2.** Quinn's sentence: "The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. ..."
- none

**P4.3.** Quinn's sentence: "The drill hangs from the sled by the bevel ring gear, on its flange. The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load."
- none

## 5 Drill

**P5.1.** Quinn's sentence: "The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris."
- none

**P5.2.** Quinn's sentence: "The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap."
- none

**P5.3.** Quinn's sentence: "The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down."
- none

**P5.4.** Quinn's sentence: "Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears."
- none

**P5.5.** Quinn's sentence: "The iris bevel gear is a second 96-tooth ring gear that faces up. Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear."
- none

**P5.6.** Quinn's sentence: "The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. ..."
- none

**P5.13.** Quinn's sentence: "The inner barrel turns against the outer barrel to open and close the iris. ... The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque."
- Add: "The output spider is the planet carrier of the output stage in the gearbox."
  Why the reader needs it: "output spider" appears here for the first time, and no other sentence in the report says what part it is.
  Source: QMOD gearbox (PSRU UNIT), output-stage planet carrier; params.yaml `spider_out`, `pin_out_hole_depth` (output planet pins seat in the output spider).
  Quinn: approve / strike

**P5.18.** Quinn's sentence: "The outer and inner barrels are aluminum tubes of 6.0" and 5.5" OD with 1/8" walls and a PTFE sleeve in the interstitial space."
- none

## 6 Core Holder

**P6.2.** Quinn's sentence: "The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. ..."
- none

**P6.3.** Quinn's sentence: "A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to the core."
- none

## 7 Bill of Materials

**P7.2.** Quinn's sentence: "The jig uses PLA for most printed parts, CF-PC for gears and shaft supports, PTFE sheet for washers, aluminum plate for the drill mounting ring and 20 mm marine-grade plywood for the sled base."
- none

**P7.3.** Quinn's sentence: "Every printed part fits the 360 mm build cube of the Prusa XL printer (Prusa Research, n.d.)."
- none

## Appendix A Electronics

**PA.1.** Quinn's sentence: "Nine stepper motors run from one RAMPS 1.4 board on an Arduino Mega."
- none

**PA.2.** Quinn's sentence: "Six DM556 drivers run the three NEMA 23 drill motors and the three NEMA 17 iris motors."
- none

**PA.3.** Quinn's sentence: "The three drivers in each of the drill and iris groups share one step, direction and enable line."
- none

**PA.4.** Quinn's sentence: "One ULN2803A Darlington array drives the 18 DM556 opto inputs in common-anode wiring."
- none

**PA.5.** Quinn's sentence: "Each DM556 input draws 9.0 mA from +12 V through its own 680 ohm series resistor (Leadshine, 2009)."
- none

**PA.6.** Quinn's sentence: "A Mean Well LRS-350-36 supply feeds the six DM556 drivers at 36 V through shunt S1, distribution block DB1 and one fuse per driver."
- none

**PA.7.** Quinn's sentence: "The 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers."
- none

**PA.8.** Quinn's sentence: "Marlin firmware homes each 100-to-1 geared lift motor to its own column endstop to level the sled."
- none

**PA.9.** Quinn's sentence: "Both supplies, the RAMPS board and the logger share one ground with its star point at the -V terminal of the 36 V supply, PSU1."
- none

## Appendix B Energy Measurement

**PB.1.** Quinn's sentence: "A beam load cell on a 50 mm arm under the core holder measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy."
- none

**PB.2.** Quinn's sentence: "An HX711 amplifier reads the load cell at 80 samples/s into the Raspberry Pi logger (Avia Semiconductor, n.d.)."
- none

**PB.3.** Quinn's sentence: "In an air close the iris closes with no core in the drill, and the core holder torque reads zero."
- none

**PB.4.** Quinn's sentence: "Dead weights on the 50 mm arm calibrate the load cell."
- none

**PB.5.** Quinn's sentence: "An INA228 measures the 36 V trunk energy through a 10 mOhm high-side shunt ahead of all six fuses as the cross-check (Texas Instruments, 2022)."
- none

**PB.6.** Quinn's sentence: "The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it."
- none

**PB.7.** Quinn's sentence: "The logger stops all motors when the core holder torque reaches 9.0 N m."
- none

**PB.8.** Quinn's sentence: "The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through."
- none

**PB.10.** Quinn's sentence: "Specific energy is the load-cell cut energy divided by the kerf volume."
- none

## Quinn ruling 2026-12-21
P5.13 item 1: APPROVED ("ok sounds good").
