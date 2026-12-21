[L001] # Core Cutter Test Jig Design Report

[L010] ## 1 Thesis Statement

[L015] The jig measures the specific energy of the iris cut for each core sample.

[L023] ## 2 Frame

[L028] The accurate lengths are 1540 mm for the columns and 980 mm for the top bars. The three columns are 120 degrees apart around the drill. The base is a T of two lengths of 30-6060 extrusion, 952 mm and 644 mm long. The T is on a plywood sheet of 914 mm by 914 mm.

[L034] A printed bracket attaches the bottom of each column to the base. A second printed bracket attaches the top of each column to its top bar. Two printed T brackets attach the two extrusions of the base to each other. M6 screws in roll-in T-nuts attach each bracket to the slots of the extrusion.

[L040] The bracket at the top of each column fits over the column with 0.3 mm clearance and has no screw into the column.

[L043] ## 3 Linear Motion System

[L053] The rail on each column is a 1200 mm length of HIWIN HGR15 rail above a 200 mm length of HGR15 rail. M4 screws in drop-in T-nuts attach each rail to the inboard face of its column. Two HIWIN HGH15CA bearing blocks move on the rails of each column.

[L059] A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. Each leadscrew is a Tr10x8 leadscrew. One turn of the leadscrew moves the lead nut 8 mm. Thus, one motor turn moves the sled 0.08 mm through the 100-to-1 gearbox.

[L062] ## 4 Sled

[L067] A printed rail stop at the bottom of the rails on each column sets the bottom end of the travel.

[L073] The sled base is 599 mm by 587 mm, and the six PVC pipes are 722 mm long. The stabilizer collar has two printed PLA parts that attach near the bottom end of the outer barrel. Three V-wheels on the sled base turn in a V groove on the stabilizer collar.

[L079] Each of the three pinion shafts turns in two bronze bushings with flanges in a printed support box. Each support box attaches to the drill mounting ring with four M6 screws. Thus, the drill weight goes from the bevel ring gear through the pinions, the shafts and the support boxes to the drill mounting ring.

[L082] ## 5 Drill

[L087] One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box.

[L093] The back cap is one printed PLA part with an outer diameter of 236 mm.

[L099] The drill bevel has an outer diameter of 336.5 mm and a module of 3.5 mm.

[L105] The three pinions are 120 degrees apart around the drill bevel. The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction ratio. A flexible coupling connects each motor shaft to its 12 mm pinion shaft.

[L111] The ball bearing is a full ring of 74 steel balls on a pitch diameter of 302 mm. Each ball is 12.7 mm in diameter. The balls move in 90-degree V grooves in the top face of the drill bevel and the bottom face of the iris bevel.

[L117] The sun is the input of each stage, the planet carrier is the output, and the ring attaches to the back cap. Thus, the input stage gives 2.667 to 1, and the output stage gives 6 to 1.

[L123] The output spider is the planet carrier of the output stage in the gearbox. The iris has four leaves.

[L129] The PTFE sleeve is 3.0 mm sheet. Epoxy bonds the sleeve to the inner surface of the outer barrel. The radial clearance from the sleeve to the inner barrel is 0.175 mm. The outer barrel is 790.5 mm long, and the inner barrel is 732.4 mm long.

[L132] ## 6 Core Holder

[L137] Each collet holds cores from 1.5 mm under to 1.0 mm over its size. Each collet is a printed PLA part with slots and a length of 112 mm. A script makes the CAD model of a collet for a new diameter.

[L143] The wing nut turns on a threaded part of the collet holder. The wing nut is 230 mm across. A PTFE washer is between the wing nut and the clamp sleeve.

[L146] ## 7 Bill of Materials

[L156] The drill mounting ring is 12 mm 6061-T6 aluminum plate. A jigsaw cuts the drill mounting ring and the sled base to full-size templates.

[L164] ## Appendix A Electronics

[L169] The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position (Figure A1, Table A1). The three lift motors use the Z, E0 and E1 positions. Marlin firmware operates on the Arduino Mega.

[L175] The drill drivers are set to 2.1 A, and the iris drivers are set to 2.7 A. All six drivers use 1/8 microsteps. Thus, each motor turn is 1,600 steps.

[L181] Thus, Marlin operates the three motors in a group as one motor. All three drivers in a group have the same current and the same microstep adjustment.

[L187] Each DM556 opto input draws 7 to 16 mA (Leadshine, 2009). Thus, three inputs on one line draw a maximum of 48 mA. The ULN2803A uses six of its eight channels, one for each step, direction and enable line of the two groups.

[L193] The current is (12 V - 0.9 V - 5 V) / 680 ohm = 9.0 mA. The 0.9 V is across a ULN2803A channel, and the 5 V is across a DM556 opto input. The power in each resistor is 55 mW.

[L199] The DM556 must have a minimum of 20 V (Leadshine, 2009). Thus, the drivers cannot operate at 12 V. The 36 V supply gives 9.7 A and 349 W, and the six drivers draw a maximum of 255 W. Each drill driver has a 5 A fuse, and each iris driver has a 3 A fuse.

[L205] The three lift stepsticks draw a total of 3 A, less than the 5 A limit of the motor input on the RAMPS board.

[L211] Thus, the three lead nuts stop at the same height.

[L217] The ground wire of each DM556 goes to the -V terminal of PSU1. A wire connects the -V terminal of PSU1 to the -V terminal of the 12 V supply, PSU2.

[L230] ## Appendix B Energy Measurement

[L235] The load cell measures force, and the reaction torque is that force multiplied by the 0.050 m arm. Marlin sends a marker to the logger when the iris starts to close and when the iris stops. The logger integrates the reaction torque between the two markers. Marlin does not send the drill position. The logger sends the G-code to Marlin. Thus, the logger calculates the rotation angle of the drill from this G-code.

[L241] The G-code goes from the logger to the Arduino Mega through Universal Serial Bus (USB). The logger records all channels of a sample at the same times, in one data set.

[L247] An air close occurs before and after each core cut, at the same drill speed of 30 rpm. The two air close operations show changes in the zero of the load cell. The data of a sample is not correct when the load-cell energies of the two air close operations are more than 2.2 J different.

[L253] The calibration before each set of core cuts uses masses of 0.2, 1, 2, 4 and 8 kg. The masses give 2.0 N to 78.5 N on the 50 mm arm. The 78.5 N is 97 % of the 81 N maximum force of a core cut. The 180 N motor stop is above the cut range. The calibration calculates the slope and the zero of the HX711 data from the five points.

[L259] The shunt gives 97 mV at the 9.7 A supply limit. The 97 mV is in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). The INA228 connects to the logger on Inter-Integrated Circuit (I2C) at address 0x40. The trunk energy includes the work that closes the iris. But the load cell does not measure this work, because this work does not go through the core into the core holder.

[L265] A DM556 keeps the full current in its motor when the motor does not turn (Leadshine, 2009). Thus, the trunk baseline does not decrease between movements, and the air close energy includes the same baseline. The electrical cut energy multiplied by one constant gives an estimate of the load-cell cut energy. The constant comes from a fit to all samples (Table B1).

[L271] The logger tells the Marlin firmware to stop at the first load-cell value that is 180 N or more.

[L277] The inner face of each leaf has a radius of 67.5785 mm, and the outer face has a radius of 70.7535 mm (Figure B1). Thus, each leaf is 3.175 mm thick. The 29,500 mm3 value is for a core diameter of 100 mm. The logger calculates the kerf volume of each sample from the measured radius of its core.

[L283] Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa. Each sample comes with an unconfined compressive strength (UCS) value from a laboratory. The result table shows the UCS value adjacent to the specific energy.

[L296] ## References

[L299] Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet].

[L303] Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0).

[L307] Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/

[L311] Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet].
