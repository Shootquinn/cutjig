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
- 36 V feed (Step 21): PSU1 +V, then shunt S1 (high side), then distribution block DB1, then fuses F1 to F6, one to each DM556 +V. Each DM556 takes its own +V and GND pair; no daisy chain (DM556 manual p.8). The fuses sit downstream of S1. Every DM556 GND returns to PSU1 -V. Source: `research/quinn/cr_scratch/step21_motor_designer_measurement.md` section 7.
- S1: 10 mOhm, 2 W, four-terminal shunt. At the 9.7 A supply limit it drops 97 mV and dissipates 0.94 W (DERIVED, `step21_motor/signal.json`). The INA228 breakout's own shunt serves as S1 only if it is at most 16.4 mOhm and rated at least 1.6 W (9.7^2 x 0.0164 = 1.54 W); otherwise remove it from the breakout and fit the separate shunt.
- One common ground for the 36 V supply, the 12 V supply, the RAMPS board and the logger. Star point: the PSU1 -V terminal.
- Mains: 115 V AC L, N and PE to the input terminals of both supplies.
- DM556 SW4 ON on all six drivers: standstill current equals dynamic current, so the supply baseline does not step down one second after the last pulse (DM556 manual pp.10-11).
- Fuse in each DM556 +V lead: 5 A for each drill driver (F1 to F3), 3 A for each iris driver (F4 to F6).

## Socket map

| RAMPS socket | Axis | Motors | Driver |
|---|---|---|---|
| X | Drill | 3 x STEPPERONLINE NEMA 23, 2.4 N m, 4.0 A/phase | 3 x DM556, one per motor, through a HiLetgo stepstick adapter |
| Y | Iris | 3 x NEMA 17 (iris pinions) | 3 x DM556, one per motor, through a HiLetgo stepstick adapter |
| Z, E0, E1 | Lift (Z, Z2, Z3) | 3 x NEMA 17 with 100:1 planetary gearboxes | stepstick driver in each socket |

## Drill and iris groups (X, Y)

- The stepstick adapter in the socket brings out STEP, DIR, EN, 5 V and GND. Cut the far end of its six-pin cable and land STEP, DIR and EN on the ULN2803A inputs (table below) and the X adapter GND on ULN2803A pin 9.
- Signal drive: one ULN2803A (U1, DIP-18) in common-anode wiring; the 74HCT244 is removed. Each DM556 opto input draws 7 / 10 / 16 mA min / typ / max (DM556 manual section 2, p.2), so three inputs on one line need up to 48 mA, above one 74HCT244 output (Designer review D-1; Motor Designer, Signal drive fix).
- PUL+, DIR+ and ENA+ of every DM556 go to +12 V (PSU2 +V) through their own 680 ohm 1/4 W resistor, R1 to R18 (DM556 manual p.4, series resistor for 12 V signals). Input current (12 - 0.9 - 5) / 680 = 9.0 mA, inside 7 to 16 mA; 55 mW per resistor (DERIVED; 0.9 V ULN2803A saturation and 5 V opto drop ASSUMED).
- PUL-, DIR- and ENA- of the three drivers in a group join one ULN2803A output. The adapter STEP, DIR and EN lines drive the ULN2803A inputs.

| Line | ULN2803A input | ULN2803A output | Drivers, terminal |
|---|---|---|---|
| X STEP | 1B (pin 1) | 1C (pin 18) | D1, D2, D3 PUL- |
| X DIR | 2B (pin 2) | 2C (pin 17) | D1, D2, D3 DIR- |
| X EN | 3B (pin 3) | 3C (pin 16) | D1, D2, D3 ENA- |
| Y STEP | 4B (pin 4) | 4C (pin 15) | I1, I2, I3 PUL- |
| Y DIR | 5B (pin 5) | 5C (pin 14) | I1, I2, I3 DIR- |
| Y EN | 6B (pin 6) | 6C (pin 13) | I1, I2, I3 ENA- |

- ULN2803A pin 9 (GND) to the X adapter GND; pin 10 (COM) to +12 V; spare inputs 7B (pin 7) and 8B (pin 8) to GND. Pinout: TI ULN2803A data sheet, UNVERIFIED (not read). Channel load 3 x 16 = 48 mA against 500 mA per channel (same source, UNVERIFIED).
- The adapter 5 V pin is unused on both adapters; the Y adapter GND is unused.
- Polarity: a Mega HIGH turns the ULN2803A channel on and lights the opto LED, the same sense as direct wiring. No Marlin pin inversion changes.
- Marlin `Configuration_adv.h`: `MINIMUM_STEPPER_PULSE 3` (us); `MINIMUM_STEPPER_PRE_DIR_DELAY 5000` and `MINIMUM_STEPPER_POST_DIR_DELAY 5000` (ns). `EMERGENCY_PARSER` enabled, so the logger's M410 bypasses the planner queue (marlinfw.org M410, UNVERIFIED). The DM556 needs pulse width at least 2.5 us and DIR ahead of PUL by at least 5 us (DM556 manual section 10, p.12); the margin covers about 1 us ULN2803A switching (UNVERIFIED). The 1/8-step rate of 4800 Hz has a 208 us period (Motor Designer, Signal drive fix).
- All three drivers in a group take the same DIP settings for current and microstepping.
- DM556 current, drill NEMA 23: 2.1 A peak / 1.5 A RMS, SW1 ON, SW2 OFF, SW3 OFF; collet torque bounded by the holder trip (Systems Engineer ruling, Step 21.4). Pull-out at the drill is 4.81 N m per A peak: 3 motors x 0.7 derate x 0.424 N m/A pk x 6 x 0.9 (DERIVED, `step21_motor/signal.json` capacity; 0.7 derate ASSUMED), so 2.1 A, the lowest DIP step, gives 10.1 N m against the 10 N m collet hold (`params.yaml` loads.torque_design, DECLARED). The logger sends Marlin M410 when the holder load cell reads 180 N, 9.0 N m on the 50 mm arm (`release/instrumentation_plan.md` sections 1 and 4).
- DM556 current, iris NEMA 17 (17HS19-2004S1, 2.0 A/phase, ASSUMED): 2.7 A peak / 1.9 A RMS (SW1 OFF, SW2 ON, SW3 OFF), the step nearest below the 2.83 A peak rating.
- DIP table: DM556 manual section 7 p.10 (Motor Designer); DM556 Specification sheet p.3 (2.1 A ON OFF OFF to 5.6 A ON ON ON). The clone table on the drivers on hand is UNVERIFIED; read the label on each unit.
- Microstep 1/8 (1600 steps/rev) on all six: SW5 OFF, SW6 OFF, SW7 ON, SW8 ON (DM556 Specification sheet p.2).
- Bench-test each DM556 before installation.

## Lift group (Z, Z2, Z3)

- Marlin multi-Z: `NUM_Z_STEPPER_DRIVERS 3`, with Z2 on E0 and Z3 on E1.
- `Z_MULTI_ENDSTOPS`: one endstop switch per column. On homing each motor runs to its own switch, which levels the sled.
- Endstop headers (SIG and GND pins): Z column on Z- (D18); Z2 column on X+ (D2); Z3 column on Y+ (D15). Set `Z2_STOP_PIN X_MAX_PIN` and `Z3_STOP_PIN Y_MAX_PIN` in `Configuration_adv.h` (Designer review F1; Marlin defaults quoted from memory, so set them explicitly).
- After homing the three move as one Z axis. The 100:1 gearboxes hold the sled with the power off.

## Drill and iris motion

- Drill and iris are separate axes. At idle the iris axis moves the same distance as the drill axis, and the drill, PSRU and barrels turn as one.
- To close the iris, the iris axis moves less than the drill axis; the difference turns the inner barrel against the outer barrel through the PSRU.
- Marlin has no continuous-spin mode; the drill turns on long G1 moves on X and Y together.
- X acceleration 4,800 steps/s² in `Configuration.h` (DEFAULT_MAX_ACCELERATION and DEFAULT_ACCELERATION, in axis units): the drill motors reach 180 rpm in 1 s, and the logger computes drill angle from that ramp (`release/instrumentation_plan.md` section 4).

## Instrumentation (Step 21)

Plan: `release/instrumentation_plan.md`. Primary route: holder reaction torque on a load cell; cross-check: 36 V trunk power on the INA228 (Motor Designer section 5).

- INA228 (U2, breakout) on S1: IN+ to the S1 supply-side Kelvin terminal, IN- to the load-side Kelvin terminal, VBUS to the load side. 10 ohm in series with each input and 1 uF across IN+ and IN- (TI INA228 data sheet SLYS021A, section 8.1.4 p.34 and Figure 8-1 p.35: under 100 ohm, 0.1 to 1 uF). ADCRANGE 0 (+/-163.84 mV full scale), continuous mode.
- INA228 address 0x40: A0 and A1 to GND (SLYS021A Table 7-2 p.19; 16 addresses via A0, A1, p.1).
- INA228 VS to logger 3.3 V, GND to logger GND, SDA and SCL to the logger I2C bus (Raspberry Pi pins 3 and 5).
- HX711 (U3) and beam load cell (LC1): E+, E-, A+, A- to the load cell excitation and signal leads per the colour code on the cell label. VCC to logger 3.3 V, GND to logger GND, DT to Raspberry Pi GPIO5 (pin 29), SCK to GPIO6 (pin 31). RATE high for 80 samples/s (Avia HX711 data sheet, pin 15 p.2: 0 = 10 Hz, 1 = 80 Hz; supply 2.6 to 5.5 V). Load cell rating 50 kg, ASSUMED until the label is read.
- Logger (LOG1): Raspberry Pi. USB to the Mega USB port; the Pi sends the G-code and receives the Marlin M118 marker lines on the same clock as the INA228 and HX711 reads. Opening the Mega port resets the Mega (DTR), so the logger holds the port open for the whole series.

## Wire gauge

Gauges are ASSUMED from common chassis-wiring practice; run currents are DERIVED from the fuse or supply limits above.

| Run | Current limit | Gauge |
|---|---|---|
| Mains L, N, PE to both supplies | supply input | 18 AWG |
| PSU1 +V to S1 to DB1 (36 V trunk) | 9.7 A supply limit | 14 AWG |
| DB1 through F1 to F6 to each DM556 +V; each DM556 GND to PSU1 -V | 5 A (drill), 3 A (iris) fuse | 18 AWG |
| NEMA 23 phases, D1 to D3 to M1 to M3 | 4.0 A RMS rating | 18 AWG |
| NEMA 17 phases, I1 to I3 to M4 to M6 | 2.0 A RMS rating | 22 AWG |
| PSU2 +V and -V to the RAMPS 5 A input pair; PSU1 -V to PSU2 -V | 5 A RAMPS input | 18 AWG |
| +12 V to U1 COM and R1 to R18; ULN2803A outputs; adapter signals; I2C; HX711; load cell; endstops | under 0.2 A | 24 AWG |

## Parts this plan adds

- 3 endstop switches (lift homing), one per column.
- ULN2803A (U1) and eighteen 680 ohm 1/4 W resistors (R1 to R18) for the X and Y signal lines.
- 10 mOhm 2 W four-terminal shunt (S1, unless the breakout shunt qualifies), 36 V distribution block (DB1), INA228 breakout (U2), HX711 (U3), beam load cell (LC1, on hand), Raspberry Pi logger (LOG1).
