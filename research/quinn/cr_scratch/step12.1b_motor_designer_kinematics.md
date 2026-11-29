# Step 12.1b Motor Designer: iris drive kinematics, step-stick capacity, C2 (2026-11-29)

Script `step12.1b_motor/kinematics.py` (imports the 12.1a `pullout.py` model), output `kinematics.json`, log `kinematics.log`, which ends with `SENTINEL kinematics.py done`. Every assert in the script passes, and every control fires.

## Corrections to the brief

1. **H10 rod torque (handoff l.28).** The handoff gives 10.62 N m hold and 7.43 N m running. Those values are at 2.83 A peak on a DM542T-class driver at 48 V. On step-sticks at Vref 0.75 V, rod hold at η 1 is 1.76 to 7.04 N m (DERIVED, over the chip and Rs bounds). Running rod torque at the 0.5 margin is 0.55 to 2.22 N m (DERIVED). The 12.1a values remain upper bounds for strength checks (T12b-12).
2. **H9/H10 supply (handoff l.27-28).** The 48 V supply holds for the NEMA 23 drivers only. A step-stick on that bus is over its rating: A4988 35 V maximum, DRV8825 45 V maximum (ASSUMED, datasheets not on disk). The NEMA 17 drivers need their own supply. 12 V is taken here (ASSUMED). At 12 V and 180 rpm the supply can drive 2.68 A (DERIVED), which is above every current bound, so the pull-out is the same at 12 V and at 24 V (DERIVED).
3. **H10 sync hardware (re-check l.60-63).** The 12.1a sync layout put closed-loop drivers with a common alarm stop on all six motors. Step-sticks are open-loop and have no alarm output. The alarm interlock therefore covers the NEMA 23 set only. A NEMA 17 stall slips 4 full steps, which is 0.20 deg of inner barrel (DERIVED), and nothing detects it. The controller's offset count is then wrong by that amount until the iris is re-homed.
4. **Prompt line numbers for INSITU2.** "INSITU2_text.md l.157-166" are line numbers in the source proposal. The file on disk is an 11-line index; it cites those lines at l.7. The torque statement is at source l.408-414, carried in `step0_engineer_source_extraction.md` l.11, l.45, l.79-80.

## 1. Planetary as the drill uses it (R9)

- **Grounded member.** In the cap frame, both ring gears (Z 100, MEASURED) are fixed in the back cap. In the ground frame nothing in the PSRU is grounded: the rings turn at θ_d with the cap, the outer barrel and the drill flange. Reaction torque goes ring → cap → drill flange → drill mesh → NEMA 23 pinions → support boxes → ring.
- **Input.** The sun shaft (`COMPOUND001`, carrying the output sun Z 20 and the input sun Z 60, MEASURED). It is driven through the hex slip joint by the rod, and the rod is pinned to the iris flange.
- **Output.** The output-stage carrier (output spider). It turns the inner barrel at 1/6 of the sun angle relative to the cap (DERIVED, 20/120).
- **Input stage.** The input carrier is free. It turns at Z_s1/(Z_s1 + Z_r1) = 60/160 = 0.375 of the rod-relative angle (DERIVED), carries no torque beyond planet-pin drag, and its five planets spin at the actuation speed only.

## 2. Kinematic relation

Angles are about +Z in ground. The motor angle is positive about a = -e_r (T12a-9). S_23 and S_17 are 1/8-step counts on the common clock, and the NEMA 17 DIR is inverted.

- θ_d = +θ_m23/6, with θ_m23 = +0.225 S_23 deg.
- θ_i = -θ_m17/6, with θ_m17 = -0.225 S_17 deg.
- **Δ = θ_i - θ_d = θ_rod/cap = 0.0375 (S_17 - S_23) deg**
- **θ_ib/ob = Δ/6 = 0.00625 (S_17 - S_23) deg**
- θ_c1/cap = 0.375 Δ
- θ_ib, ground = θ_d + Δ/6

| Quantity | Per 1/8 step of NEMA 17 offset | Per full step | Tag |
|---|---|---|---|
| Bevel differential Δ = rod relative to cap | 0.0375 deg | 0.300 deg | DERIVED |
| Free input carrier relative to cap | 0.01406 deg | 0.1125 deg | DERIVED |
| Inner barrel relative to outer barrel | 0.00625 deg | 0.050 deg | DERIVED |
| Steps per inner-barrel degree | 160 (1/8) | 20 | DERIVED |

**Script checks.**
- At Δ = +1, -1 and 0 deg the relation gives +1/6, -1/6 and 0 deg, to 1e-9.
- One minute on one clock at 4800 Hz gives θ_d = θ_i = 10800 deg and spider motion exactly 0.
- Control: rod on the input carrier gives 0.444 (1/2.25), and the check fails.
- Control: iris sense +1 gives -12.5 deg of spider motion per 1000 equal steps, and the check fails.

**Idle.** S_17 = S_23. The bevels run at equal speed, every PSRU member is at rest relative to the cap, and the iris holds.

**Actuate.** The NEMA 17 clock drops pulses (slow) or reverses. With the drill turning +Z, S_17 < S_23 gives Δ < 0, and the inner barrel lags the outer. R7 names this as closing. Drill rotation sense is not on file. If the iris project's closing direction is the opposite one, closing needs the NEMA 17s to run faster than sync.

| NEMA 17 rpm | Δ, rpm | Free carrier, rpm | Inner barrel/outer, rpm | Tag |
|---|---|---|---|---|
| 180 (idle) | 0 | 0 | 0 | DERIVED |
| 90 (actuation case for C2) | -15 | -5.625 | -2.5 | DERIVED |
| 0 | -30 | -11.25 | -5.0 | DERIVED |
| -180 (reverse) | -60 | -22.5 | -10.0 | DERIVED |

## 3. Iris inputs

- **Closing angle.** `Double_dong_params.md` l.7 gives IRIS_CLOSED_DEG -62.0 (MEASURED, 7 in model). That is leaf rotation about the leaf pivot. The INSITU2 closure test spans 0 to 90 deg in 10 deg steps (DECLARED, source l.408-411; extraction l.45, l.79), but no file gives the barrel differential that produces either angle. The barrel angle is **UNVERIFIED**.
- **Torque.** No file states a closing torque. INSITU2 makes the closure torque curve a Phase I measurement (extraction l.11, l.80). INSITU2 l.157-166 names a braked sun gear and gives no number. The torque is **UNVERIFIED**, and the required side of T12b-2 is PENDING.

The table below converts at a 1:1 barrel-to-leaf linkage. That linkage is UNVERIFIED; it shows only the scale.

| Angle at inner barrel | 1/8 steps | Full steps | Bevel Δ | Rod turns | s at NEMA 17 90 rpm / 0 rpm |
|---|---|---|---|---|---|
| 62 deg | 9920 | 1240 | 372 deg | 1.03 | 4.13 / 2.07 |
| 90 deg | 14400 | 1800 | 540 deg | 1.50 | 6.0 / 3.0 |

All values in this table are DERIVED; their basis is UNVERIFIED.

## 4. Actuator capacity at the step-stick current

**Driver chip.** "AXXX" is taken to be the A4988 (ASSUMED). Current is I = Vref/(8 Rs), set by the sense resistor. The resistor marking next to the chip (R050, R068, R100 or R200) settles which case applies. DRV8825 boards give I = 2 Vref (ASSUMED).

**Torque model.**
- k_t = 0.59/(√2 x 2.0) = 0.2086 N m/A pk (DERIVED, catalog).
- T_hold = k_t I.
- T_po(180 rpm) = 0.7 k_t min(I, I_supply). This is the 12.1a phasor model at 12 V with 1/8 step; derate 0.7 (DECLARED, 12.1a). The current setting limits it.

**Rod and inner-barrel torque.**
- Rod: hold 3 T_hold 6 η; running 3 x 0.5 T_po 6 η; braking 3 T_hold 6.
- Inner barrel: the same expressions x 6 (that is, x 36 from the motor).
- η = 0.9 (DECLARED, 12.1a). PSRU efficiency is 1 (DECLARED, upper bound).

| Case (ASSUMED) | I pk, A | T_hold | T_po 180 | Rod hold / run / brake | Inner barrel hold / run / brake |
|---|---|---|---|---|---|
| **A4988 Rs 0.2 (gate)** | **0.469** | **0.0978** | **0.0685** | **1.58 / 0.554 / 1.76** | **9.50 / 3.33 / 10.56** |
| A4988 Rs 0.1 | 0.938 | 0.196 | 0.137 | 3.17 / 1.11 / 3.52 | 19.0 / 6.65 / 21.1 |
| DRV8825 | 1.50 | 0.313 | 0.219 | 5.07 / 1.77 / 5.63 | 30.4 / 10.6 / 33.8 |
| A4988 Rs 0.068 | 1.38 | 0.288 | 0.201 | 4.66 / 1.63 / 5.18 | 28.0 / 9.78 / 31.1 |
| **A4988 Rs 0.05 (strength)** | **1.875** | **0.391** | **0.274** | **6.34 / 2.22 / 7.04** | **38.0 / 13.3 / 42.2** |

Torques are N m and DERIVED. The capacity gate uses the Rs 0.2 case. T12b-4 and T12b-12 read the Rs 0.05 case from the JSON keys `for_T12b_4` and `for_T12b_12`: rod hold at η 1 of 7.04 N m and inner-barrel braking of 42.2 N m. The 12.1a bounds of 10.62 and 63.7 N m are carried in the same keys. T12b-2 control (a): the rated 2.0 A gives 40.6 N m inner-barrel hold against 9.50 N m, and the check fails.

## 5. C2 / T12a-16: NEMA 17 running load

Every term is computed per motor at its relative speed.

| Term | Basis | Idle (Δ 0, pinion 180 rpm) | Actuation (Δ -15 rpm, pinion 90 rpm) | Tag, source |
|---|---|---|---|---|
| Race rolling | μ_r 0.0020 x F_a x 0.151 m, with F_a = 39.85 N (iris bevel 2.943 + flange 1.093 + rod 0.026 kg) + 2.343 N per N m of rod torque | 0 | 0.0120 N m at the bevel, 0.00067 N m at the motor | μ_r ASSUMED (SKF simplified coefficient, angular contact; not on disk); masses DERIVED (fit r6); 2.343 DERIVED (Loftsman r6) |
| Iris pinion bushings | μ_b 0.15 x Σ\|R\| x 6 mm + flange thrust x 8 mm; two bushings at r 183.83 / 213.83; pinion 0.5 kg, stub 0.083 kg, coupling half 0.025 kg | 0.0137 N m (Σ\|R\| 15.2 N) | 0.0138 N m | μ_b and 8 mm ASSUMED (sintered bronze class, as fit r6 l.187); pinion mass ASSUMED (fit r6) |
| Iris mesh loss | (1/η_m - 1) x transmitted, η_m 0.90 | 0 (nothing transmitted) | 0.00007 N m | DECLARED (12.1a) |
| PSRU mesh | locked at idle; free-carrier no-load drag | 0 | 0 (no source for no-load drag) | DERIVED / UNVERIFIED |
| Rod slip joint | the hex transmits torque with no rotation in the joint; axial friction 0.10 x T/0.00231 = 43 N per N m of rod torque goes to the race and sun stops | 0 | 0 about Z | DERIVED; μ 0.10 ASSUMED (Topologist) |
| **T_run** | | **0.0137** | **0.0146** | DERIVED |
| T_run with μ_r x 10 (unground race) | | 0.0137 | 0.0221 | DERIVED |

| Case | 0.5 T_po | T_run / T_po idle / actuation (μ_r x 10) | T12a-16 | Left for actuation, rod / inner barrel, N m |
|---|---|---|---|---|
| **Rs 0.2 (gate)** | **0.0342** | **0.20 / 0.21 (0.32)** | **PASS** | **0.319 / 1.91 (1.18 at μ_r x 10)** |
| Rs 0.1 | 0.0685 | 0.10 / 0.11 | PASS | 0.873 / 5.24 |
| DRV8825 | 0.110 | 0.063 / 0.066 | PASS | 1.54 / 9.23 |
| Rs 0.05 | 0.137 | 0.050 / 0.053 | PASS | 1.98 / 11.9 |

All values are DERIVED. "Left" means 3 x (0.5 T_po - T_run) x 6 (or x 36) x 0.9.

**Controls.**
- T12b-3 (a): race drag taken at the absolute 30 rpm at idle gives 0.0120 N m against a required 0, and fires.
- T12b-3 (b): 1.01 x 0.5 T_po fails.

**Finding.** Sync holds at every current bound. The bushing drag of the pinion's own weight is 40 percent of the gate-case allowance. At Rs 0.2 the iris has 1.9 N m at the inner barrel to close with. If the board carries R100 or R050, the figure is 5.2 or 11.9 N m.

## 6. Values

| Value | Tag | Source |
|---|---|---|
| Ring 100 both stages, sun 20 / 60, planets 40 x 3 / 20 x 5 | MEASURED | intake l.28-33, `psru_gears.json` |
| Bevels 16/96, ratio 6 | DECLARED | R6/R7, H1-H3 |
| Senses drill +1, iris -1; NEMA 17 DIR inverted | DERIVED | T12a-9; Topologist s1 |
| 1/6, 0.375, 0.00625 deg per 1/8 step, 0.050 per full step | DERIVED | this file s2 |
| Drill 30 rpm, motors 180 rpm, 4800 Hz | DECLARED / DERIVED | H9 |
| Leaf -62 deg; test 0-90 deg | MEASURED / DECLARED | Double_dong l.7; extraction l.45 |
| Barrel closing angle, closing torque | UNVERIFIED | none on file |
| Vref 0.75 V | DECLARED | R9 |
| A4988, Rs 0.05 / 0.068 / 0.1 / 0.2; DRV8825 2 Vref | ASSUMED | R11; board marking settles |
| 12 V step-stick supply | ASSUMED | this file |
| k_t 0.2086 N m/A; derate 0.7; η 0.9; margin 0.5 | DERIVED / DECLARED | 12.1a speed l.23-33; 12.1a plan |
| μ_r 0.0020, μ_b 0.15, μ hex 0.10, pinion 0.5 kg | ASSUMED | SKF class; bronze class; Topologist; fit r6 |
| Iris bevel 2.943, flange 1.093, rod 0.026 kg | DERIVED | `fit_r6.json` mass_drill_items |

## Open items

1. Quinn reads the sense resistor on the step-stick and names the NEMA 17 supply.
2. The iris project supplies the barrel closing angle and torque. T12b-2's required side stays PENDING until then.
3. A lost NEMA 17 step goes undetected under open-loop drivers (correction 3).

Word count (prose, tables excluded): 1295
