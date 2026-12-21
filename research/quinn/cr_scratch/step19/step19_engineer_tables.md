## Table 1

| Class | Part | Count | Material |
|---|---|---|---|
| Whole extrusion | Column | 3 | 30-6060 aluminum extrusion, 1540 mm |
| Whole extrusion | Top bar | 3 | 30-6060 aluminum extrusion, 980 mm |
| Whole extrusion | Base extrusion | 1 | 30-6060 aluminum extrusion, 952 mm |
| Whole extrusion | Base extrusion | 1 | 30-6060 aluminum extrusion, 644 mm |
| Plate that a jigsaw cuts | Sled base | 1 | Marine-grade plywood, 20 mm |
| Plate that a jigsaw cuts | Drill mounting ring | 1 | 6061-T6 aluminum plate, 12 mm |
| Cut sheet | PTFE washer | 1 | PTFE sheet, 1.3 mm |
| Cut sheet | PTFE sleeve | 1 | PTFE sheet, 3.0 mm |
| Cut sheet | Planet washer | 16 | PTFE sheet, 1.0 mm |
| Cut sheet | Gearbox washer | 3 | PTFE sheet, 2.0 mm and 1.0 mm |
| Cut sheet | Planet plate | 5 | Steel plate, 2.0 mm |
| Printed part | Column bracket | 6 | PLA |
| Printed part | Base T bracket | 2 | PLA |
| Printed part | Corner bracket | 3 | PLA |
| Printed part | Rail stop | 3 | PLA |
| Printed part | Top guide | 3 | CF-PC |
| Printed part | Screw support | 3 | CF-PC |
| Printed part | Bearing block bracket | 6 | PLA |
| Printed part | Pipe socket | 6 | PLA |
| Printed part | Stabilizer collar part | 2 | PLA |
| Printed part | Support box | 3 | CF-PC |
| Printed part | Drill bevel | 1 | CF-PC |
| Printed part | Iris bevel | 1 | CF-PC |
| Printed part | Iris flange | 1 | PLA |
| Printed part | Drill pinion | 3 | CF-PC |
| Printed part | Iris pinion | 3 | CF-PC |
| Printed part | Back cap | 1 | PLA |
| Printed part | Gearbox ring gears, 1 part | 1 | CF-PC |
| Printed part | Input planet | 5 | CF-PC |
| Printed part | Output planet | 3 | CF-PC |
| Printed part | Input spider | 1 | PLA |
| Printed part | Output spider | 1 | PLA |
| Printed part | Planet carrier ring | 1 | PLA |
| Printed part | Sun shaft | 1 | CF-PC |
| Printed part | Collet | 7 | PLA |
| Printed part | Collet holder | 1 | PLA |
| Printed part | Clamp sleeve | 1 | PLA |
| Printed part | Wing nut | 1 | PLA |
| Printed part | Core holder bracket | 2 | PLA |
| Printed part | Bracket plate, core holder | 2 | PLA |
| Supplied part | Linear rail, 1200 mm | 3 | HIWIN HGR15 rail |
| Supplied part | Linear rail, 200 mm | 3 | HIWIN HGR15 rail, cut from 1 rail of 1200 mm |
| Supplied part | Bearing block | 6 | HIWIN HGH15CA |
| Supplied part | Leadscrew | 3 | Steel, Tr10x8, 1000 mm |
| Supplied part | Lead nut | 3 | Brass |
| Supplied part | Lift motor | 3 | NEMA 17 motor, 100-to-1 gearbox |
| Supplied part | Lift motor bracket | 3 | Steel |
| Supplied part | Flexible coupling, lift motor | 3 | For 5 mm and 10 mm shafts |
| Supplied part | Ball bearing, 6000-2RS | 6 | 10 mm by 26 mm by 8 mm |
| Supplied part | V-wheel | 3 | - |
| Supplied part | PVC pipe | 6 | PVC, 3/4 in Schedule 40, 722 mm |
| Supplied part | Plywood sheet | 1 | Plywood, 914 mm by 914 mm |
| Supplied part | Outer barrel | 1 | 6061-T6 aluminum tube, 790.5 mm |
| Supplied part | Inner barrel | 1 | 6061-T6 aluminum tube |
| Supplied part | Steel ball | 74 | Steel, 12.7 mm |
| Supplied part | Bronze bushing | 12 | Bronze |
| Supplied part | Sun shaft bushing | 1 | Bronze |
| Supplied part | Flexible coupling, drill motor | 3 | Aluminum |
| Supplied part | Flexible coupling, iris motor | 3 | Aluminum |
| Supplied part | Drill pinion shaft | 3 | Steel, 12 mm |
| Supplied part | Iris pinion shaft | 3 | Steel, 8 mm |
| Supplied part | Iris drive shaft | 1 | Aluminum |
| Supplied part | Drill motor | 3 | NEMA 23 motor |
| Supplied part | Iris motor | 3 | NEMA 17 motor |
| Supplied part | Driver, DM556 | 6 | Electrical part |
| Supplied part | Stepstick adapter | 2 | Electrical part |
| Supplied part | Darlington array, ULN2803A | 1 | Electrical part |
| Supplied part | Power monitor, INA228 | 1 | Electrical part |
| Supplied part | Shunt | 1 | Electrical part |
| Supplied part | Amplifier, HX711 | 1 | Electrical part |
| Supplied part | Beam load cell | 1 | Electrical part |
| Supplied part | Distribution block | 1 | Electrical part |
| Supplied part | Logger, Raspberry Pi 4 Model B | 1 | Electrical part |
| Supplied part | Power supply, 36 V | 1 | Electrical part |
| Supplied part | Power supply, 12 V | 1 | Electrical part |

## Table A1

| Part | Count | Function |
|---|---|---|
| Drill motor, NEMA 23 | 3 | Turns a drill pinion through a flexible coupling. |
| Driver, DM556 | 6 | Each driver operates 1 motor. The 3 drill drivers are on the X socket of the RAMPS board. The 3 iris drivers are on the Y socket. |
| Lift driver, stepstick | 3 | Each driver operates 1 lift motor. These 3 drivers are in the Z, E0 and E1 sockets of the RAMPS board. |
| Stepstick adapter | 2 | Connects the X socket or the Y socket of the RAMPS board to the Darlington array. |
| Darlington array, ULN2803A | 1 | Sends the signals from the 2 stepstick adapters to the opto inputs of the 6 DM556 drivers. |
| Resistor, 680 ohm | 18 | Series resistor from +12 V to each opto input of a DM556 driver. |
| Power monitor, INA228 | 1 | Measures the power and the energy in the 36 V trunk. |
| Shunt, 10 mOhm | 1 | Gives the current signal of the 36 V trunk to the INA228. |
| Amplifier, HX711 | 1 | Reads the load cell at 80 samples/s. |
| Beam load cell | 1 | Measures the force on the 50 mm arm under the core holder. |
| Distribution block | 1 | Divides the 36 V feed from the shunt to the 6 fuses. |
| Logger, Raspberry Pi 4 Model B | 1 | Sends the G-code to the Arduino Mega and records all channels. |
| Power supply, 36 V, LRS-350-36 | 1 | Supplies power to the 6 DM556 drivers. |
| Power supply, 12 V | 1 | Supplies power to the RAMPS board and the 3 lift drivers. |

## Table B1

| Row | Load cell | 36 V trunk |
|---|---|---|
| Signal | The load-cell force multiplied by the 0.050 m arm gives the reaction torque of the core holder. | The INA228 measures the 36 V trunk power through the shunt. |
| Baseline | Zero in an air close, because no core turns the core holder. | The mean trunk energy of the air close before the cut and the air close after the cut. |
| Calibration | Dead weights of 0.2, 1, 2, 4 and 8 kg on the 50 mm arm, before each set of samples. | One constant, from a fit to all samples, multiplies the electrical cut energy to give the load-cell cut energy. |
| Hardware | Beam load cell, HX711 amplifier and Raspberry Pi logger. | INA228 power monitor, 10 mOhm shunt and Raspberry Pi logger. |
