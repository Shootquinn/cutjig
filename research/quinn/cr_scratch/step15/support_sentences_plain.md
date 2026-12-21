The jig measures the specific energy of the iris cut for each core sample.

The columns are 1540 mm long, and the top bars are 980 mm long.

The three columns are 120 degrees apart around the drill axis.

The base is a T of two 30-6060 bars, 952 mm and 644 mm long, on a 914 mm square plywood sheet.

Printed foot saddles attach the bottom of each column to the base and the top of each column to its top bar.

Two printed T brackets attach the two base bars to each other.

M6 screws in roll-in T-nuts attach each bracket to the extrusion slots.

Each top foot saddle fits over its column top with 0.3 mm clearance and has no screw into the column.

Thus, the top triangle lifts off the columns as one unit.

Each rail line is a 1200 mm HIWIN HGR15 rail above a 200 mm length of the same rail.

Two HIWIN HGH15CA bearing blocks move on each rail line.

M4 screws in drop-in T-nuts attach each rail to the inboard face of its column.

Each leadscrew is a Tr10x8 screw with an 8 mm lead.

With the 100-to-1 gearbox, one motor turn moves the sled 0.08 mm.

A brass lead nut on each leadscrew attaches to the sled base with four M3 screws.

A printed rail stop at the bottom of each rail line sets the bottom end of the travel.

The sled base is 599 mm by 587 mm.

The six PVC pipes are 722 mm long.

Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring.

The stabilizer collar is a printed PLA collar in two halves, clamped on the outer barrel near its bottom end.

Three V-wheels on the sled base turn in a V groove on the stabilizer collar.

Three printed support boxes attach to the drill mounting ring with four M6 screws each.

Each pinion shaft turns in two flanged bronze bushings in a support box.

The drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring.

Each support box has a mount for one NEMA 23 drill motor and one NEMA 17 iris motor.

The back cap is a one-piece PLA print with an outer diameter of 236 mm.

The drill bevel has an outer diameter of 336.5 mm and a module of 3.5 mm.

The three pinions are 120 degrees apart around the drill bevel.

A flexible coupling connects each motor shaft to its 12 mm pinion shaft.

The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction.

The bearing is a full ring of 74 steel balls, 12.7 mm in diameter, on a 302 mm pitch diameter.

The balls run in 90-degree V grooves in the back face of the drill bevel and the bottom face of the iris bevel.

The input stage gives 2.667 to 1 and the output stage gives 6 to 1, and these two ratios multiply to 16 to 1.

The output spider is the planet carrier of the output stage in the gearbox.

The iris has four leaves.

The PTFE sleeve is 3.0 mm sheet, bonded with epoxy to the inner surface of the outer barrel.

The radial clearance from the sleeve to the inner barrel is 0.175 mm.

The outer barrel is 790.5 mm long, and the inner barrel is 732.4 mm long.

Each collet grips cores from 1.5 mm under to 1.0 mm over its size.

Each collet is a PLA print with slits, 112 mm long.

A parametric generator script makes the model of a collet for a new diameter.

The wing nut turns on a thread on the collet holder.

The wing nut is 230 mm across its two wings.

A PTFE washer is between the wing nut and the clamp sleeve.

The drill mounting ring is 12 mm 6061-T6 aluminum plate.

A jigsaw cuts the drill mounting ring and the sled base to full-size templates.

The two bevel gears, 336.5 mm in outer diameter, fit on the 360 mm bed.

The drill group uses RAMPS socket X, the iris group uses socket Y, and the lift motors use sockets Z, E0 and E1.

The Arduino Mega runs Marlin firmware.

The drill drivers are set to 2.1 A peak, and the iris drivers are set to 2.7 A peak.

All six drivers use 1/8 microsteps, 1,600 steps for each motor turn.

Thus, the three motors in a group turn together as one axis.

All three drivers in a group have the same current and microstep settings.

Each DM556 opto input draws 7 to 16 mA, and thus three inputs on one line draw a maximum of 48 mA (Leadshine, 2009).

Six of the eight ULN2803A channels are in use, one for each step, direction and enable line.

The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA, in the 7 to 16 mA input range.

Each resistor dissipates 55 mW.

The DM556 must have a minimum of 20 V, and thus the 12 V supply cannot operate the drivers (Leadshine, 2009).

The supply gives 9.7 A and 349 W, and the six drivers draw a maximum of approximately 255 W.

Each drill driver has a 5 A fuse, and each iris driver has a 3 A fuse.

Each lift stepstick draws approximately 1 A, in the limit of the 5 A motor input of the RAMPS board.

Each column has one endstop switch.

Each lift motor stops at its own switch, and thus the three lead nuts stop at the same height.

Every DM556 ground wire returns to the -V terminal of PSU1.

A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2.

The load cell measures force, and the cut torque is that force times the 0.050 m arm.

Marlin prints a marker line at the start and at the end of each close, and the logger integrates between the markers.

Marlin gives no drill position, and thus the logger calculates the drill angle from the planned move.

The logger also sends the G-code to the Arduino Mega through USB.

The logger records all channels on one clock, in one file for each sample.

An air close runs before and after each core cut, at the same 30 rpm drill speed.

The two air closes show changes in the zero of the load cell.

The data of a sample is correct only when the load-cell energies of its two air closes are not more than 2.2 J different.

Before each series, the calibration uses masses of 0.2, 1, 2, 4 and 8 kg.

A straight line through the five points gives the slope and the zero of the HX711 data.

The shunt drops 97 mV at the 9.7 A supply limit, in the 163.84 mV input range of the INA228 (Texas Instruments, 2022).

The trunk energy includes the work that closes the iris, and the load cell does not measure this work.

The INA228 connects to the logger on I2C at address 0x40.

Each DM556 keeps full phase current at standstill, and thus the trunk baseline does not decrease between moves (Leadshine, 2009).

The electrical cut energy, multiplied by one constant calculated from all samples, gives the load-cell cut energy.

The trip point is 180 N on the 50 mm arm.

The logger sends a stop command to the Marlin firmware at the first load-cell measurement at or above the trip point.

The leaf faces are spheres of radius 67.58 mm and 70.75 mm, and thus each leaf is 3.175 mm thick.

The 29,500 mm3 value is for a core diameter of 100 mm.

The logger calculates the kerf volume of each sample from its measured radius.

Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa.

Each sample arrives with a laboratory UCS value, and the result table shows it adjacent to the specific energy.
