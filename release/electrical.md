# Motor electrical plan

Wiring schematic: [output/electrical/wiring_schematic.pdf](../output/electrical/wiring_schematic.pdf) (PNG alongside; built in FreeCAD by output/electrical/build_wiring_schematic.py).

Nine steppers in three groups on one RAMPS 1.4 board (Arduino Mega). Each group of three motors shares one step/direction signal. Parts are in release/bom.md (Bought).

## Power

| Supply | Feeds | Status |
|---|---|---|
| 12 V 30 A switching supply (from the old Creality printer) | RAMPS board (Mega, lift stepsticks on Z, E0, E1) | on hand |
| Mean Well LRS-350-36, 36 V 9.7 A (349.2 W) | the six DM556 drivers (worst case about 255 W) | bought 2026-12-19 ($36.15); set the input switch to 115 V before first power-up |

- Lift stepsticks: about 1 A each, with heatsinks; three stay inside the RAMPS 5 A motor input.
- The DM556 needs at least 20 V, so it cannot run from the 12 V supply.
- Each DM556 takes its own fused supply pair from the 36 V terminals. The 36 V supply, the 12 V supply and the RAMPS board share one common ground.
- Mains: 115 V AC L, N and PE to the input terminals of both supplies.
- Fuse in each DM556 +V lead: 5 A for each drill driver (F1 to F3), 3 A for each iris driver (F4 to F6).

## Socket map

| RAMPS socket | Axis | Motors | Driver |
|---|---|---|---|
| X | Drill | 3 x STEPPERONLINE NEMA 23, 2.4 N m, 4.0 A/phase | 3 x DM556, one per motor, through a HiLetgo stepstick adapter |
| Y | Iris | 3 x NEMA 17 (iris pinions) | 3 x DM556, one per motor, through a HiLetgo stepstick adapter |
| Z, E0, E1 | Lift (Z, Z2, Z3) | 3 x NEMA 17 with 100:1 planetary gearboxes | stepstick driver in each socket |

## Drill and iris groups (X, Y)

- The stepstick adapter in the socket brings out STEP, DIR, EN, 5 V and GND. Cut the far end of its six-pin cable and land the wires in the DM556 screw terminals.
- STEP, DIR and EN go to the PUL+, DIR+ and ENA+ inputs of all three drivers in parallel. PUL-, DIR- and ENA- of each driver go to the adapter GND.
- Each DM556 optocoupler input draws about 10 to 15 mA. Three in parallel exceed the 20 mA continuous rating of a Mega pin, so each line goes through a 74HCT244 buffer (or one transistor per line) between the adapter and the drivers.
- 74HCT244 (DIP-20) wiring: VCC (pin 20) from the X adapter 5 V, GND (pin 10) to the X adapter GND; 1OE (pin 1) and 2OE (pin 19) to GND; unused inputs 1A4 (pin 8) and 2A4 (pin 17) to GND. X STEP, DIR, EN on 1A1 to 1A3 (pins 2, 4, 6), out 1Y1 to 1Y3 (pins 18, 16, 14); Y STEP, DIR, EN on 2A1 to 2A3 (pins 11, 13, 15), out 2Y1 to 2Y3 (pins 9, 7, 5).
- All three drivers in a group take the same DIP settings for current and microstepping.
- DM556 current: NEMA 23 at the 4.0 A setting nearest the motor rating; iris NEMA 17 at its own rated current.
- Bench-test each DM556 before installation.

## Lift group (Z, Z2, Z3)

- Marlin multi-Z: `NUM_Z_STEPPER_DRIVERS 3`, with Z2 on E0 and Z3 on E1.
- `Z_MULTI_ENDSTOPS`: one endstop switch per column. On homing each motor runs to its own switch, which levels the sled.
- After homing the three move as one Z axis. The 100:1 gearboxes hold the sled with the power off.

## Drill and iris motion

- Drill and iris are separate axes. At idle the iris axis moves the same distance as the drill axis, and the drill, PSRU and barrels turn as one.
- To close the iris, the iris axis moves less than the drill axis; the difference turns the inner barrel against the outer barrel through the PSRU.
- Marlin has no continuous-spin mode; the drill turns on long G1 moves on X and Y together.

## Parts this plan adds

- 3 endstop switches (lift homing), one per column.
- 74HCT244 buffer for the X and Y signal lines.
