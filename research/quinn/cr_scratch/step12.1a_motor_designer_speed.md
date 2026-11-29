# Step 12.1a motors and speed (The Motor Designer, 2026-11-28)

## Corrections to the brief

1. **10 N m is used two ways, and the two uses conflict.** T12a-15 treats `loads.torque_design` 10 N m as the running cut load and requires load <= 0.5 pull-out. H11 / T12a-17 treat 10 N m as the core-hold limit, which the motor stall torque should not exceed. If the motors carry 10 N m at a 2x margin, their stall torque is at least 20 N m (DERIVED). H11 then flags on every ratio. Both readings are carried below:
   - **Basis A (T12a-15 as written):** 10 N m running at 0.5 pull-out.
   - **Basis B (stall capped at 10 N m by driver current):** running cut torque at most 5 N m (DERIVED).

   The required cutting torque has no source on file (UNVERIFIED). Quinn picks the basis.
2. **Lost-step size.** A stalled stepper slips in whole electrical cycles: 4 full steps = 7.2 deg of motor (DERIVED, 50 rotor teeth). It never slips a single full step. Both are given in section 5.
3. **Battery rule.** All six motors sit on the non-rotating ring. Drivers and supply go on the frame side with fixed wiring. The no-slip-ring rule (DN24) does not touch the motor set.
4. **Iris motor sense.** With both pinion shafts pointing inward and the same motor sense, the two bevels turn opposite ways (test plan T12a-9, orchestrator R3). For equal bevel speed, the NEMA 17 set runs reversed. This is done by inverting DIR at the NEMA 17 drivers, or by swapping one coil pair. The Loftsman and Topologist confirm the sign.
5. **R2a (precast cores, no drilling).** This file uses no axial load, and the 1000 N descent load appears nowhere in it.
   - The drill turns a core cutter on a precast core. The running drill torque is therefore the cutter load, and that has no source on file.
   - This favours basis B in correction 1: stall capped at the 10 N m core hold, with the running torque at most 5 N m.
   - Lift-motor stall force is an axial load, so it belongs to H12. It is not a load on this file's motors.
6. **Loftsman ratios.** `step12.1a_loftsman_gears_race.md` did not exist when this file was finished. All results are given over bevel ratio i = 3 to 8. The recommendation is a request to the Loftsman: i_d = i_i >= 6.

## 1. Motor curves

| Item | NEMA 23: StepperOnline 23HS30-3004S | NEMA 17: StepperOnline 17HS19-2004S1 | Tag |
|---|---|---|---|
| Holding torque | 1.9 N m | 0.59 N m | DECLARED, catalog |
| Rated current / phase | 3.0 A | 2.0 A | DECLARED, catalog |
| Phase R, L | 1.12 ohm, 4.8 mH | 1.4 ohm, 3.0 mH | DECLARED, catalog (retailer listings) |
| Body, length | 57 sq, 76 | 42 sq, 48 | DECLARED; matches overlay `pinion.motor_length` 76, `liftmotor.length` 48 |
| Driver, supply, microstep | DM542T-class, 4.24 A peak, 48 V, 1/8 (1600 steps/rev) | same driver class, 2.83 A peak, 48 V, 1/8 | DECLARED here |

**Pull-out model** (script `step12.1a_motor/pullout.py`, Steinmetz phasor form per phase):
- V² = (I R + E)² + (I ω_e L)², with E = k_e ω and k_e = k_t = T_h / (√2 I_r).
- ω_e = 50 ω. Usable sine amplitude is 0.9 V_s (DECLARED).
- T = k_t × min(I, √2 I_r).
- The model drops iron loss and detent, so it reads high. A derate of 0.7 on the model is applied for low-speed pull-out (DECLARED, typical catalog pull-out / holding ratio for hybrid steppers).

Results (DERIVED):

| Motor at 48 V | Model flat to | Derated pull-out, flat band | 400 rpm | 600 rpm |
|---|---|---|---|---|
| 23HS30 | 300 rpm | 1.33 N m | 1.14 | 0.64 |
| 17HS19 | > 800 rpm | 0.41 N m | 0.41 | 0.41 |

At 24 V the 23HS30 knee falls to about 150 rpm (DERIVED), so 48 V is the supply.

**Question for Quinn:** are the NEMA 23 and NEMA 17 on hand these models, or which models? The S2 r11 lengths fit these two. A 23HS45 (about 3 N m, 112 long) is the alternate if the drill ratio comes in under 6 without a gearbox. That alternate is unverified, and its length enters the fit.

## 2. Drill rpm and step rates (H9)

**Pick: drill 30 rpm (DECLARED here; DN24 sets no target).** At this speed:
- Motor speed is 90 to 240 rpm over i 3 to 8. That is inside the flat band of both motors.
- It is below the hybrid-stepper mid-band instability region (about 5 to 15 rev/s).
- The upper speed limit on the flat band is n_d <= 300 / (i_d g) rpm (DERIVED). At i 6 that is 50 rpm.
- Rim speed on the 152.4 tube is 0.24 m/s (DERIVED).

Both sets run at the same motor rpm and step rate when i_i = i_d g.

| i | Motor rpm | Step rate, Hz (1/8) | NEMA 23 load per motor, basis A (10 / (3 i η)) | Load / derated pull-out | T12a-15 (<= 0.5) |
|---|---|---|---|---|---|
| 3 | 90 | 2400 | 1.235 | 0.93 | FAIL |
| 4 | 120 | 3200 | 0.926 | 0.70 | FAIL |
| 5 | 150 | 4000 | 0.741 | 0.56 | FAIL |
| 6 | 180 | 4800 | 0.617 | 0.46 | pass |
| 7 | 210 | 5600 | 0.529 | 0.40 | pass |
| 8 | 240 | 6400 | 0.463 | 0.35 | pass |

- η = 0.90 for the bevel mesh and load share (DECLARED; covers a printed bevel and unequal pinion share).
- All values in the table are DERIVED.
- Basis A, gearbox 1: i_d g >= 10 / (3 × 0.9 × 0.5 × 1.33) = 5.57 (DERIVED), so i_d >= 6.
- Basis B: every i in 3 to 8 passes, because the running load is at most 5 N m. At i 3 the load fraction is 0.46 (DERIVED).

## 3. NEMA 23 gearbox (H9)

**Gearbox ratio 1** when the Loftsman gives i_d >= 6 (basis A), or for any i_d >= 3 under basis B. Reasons:
- It keeps i_i = i_d, so one step train drives all six drivers (section 6).
- A cheap planetary adds about 1 deg of backlash. That backlash shifts the drill bevel against the iris bevel whenever the torque reverses.
- A gearbox adds about 60 mm of motor length to the H4 fit.

If geometry caps i_d below 6 under basis A, g = 2 is the minimum (DERIVED, ceil(5.57 / i_d) for i_d 3 to 5). A stock 3:1 planetary is the purchase. The NEMA 17 set then needs i_i = 3 i_d, which is above 8 for i_d >= 3. The fallback is electronic gearing (section 6).

## 4. Iris torque (H10)

The rod is fixed to the iris flange, so rod torque equals iris bevel torque.
- Standstill (energized hold) = 3 × 0.59 × i × η.
- Running = 3 × 0.41 × i × η.
- Planetary output = rod torque × 2.25. This is CONDITIONAL on 12.1b naming the grounded member (test plan correction 2: 2.25 holds for the differential connection only).
- Braking (Retract) uses the energized holding torque, and the running pull-out applies when braking while turning.
- Unpowered detent is not counted.

| i_i | Rod, hold N m | Rod, running N m | Planetary out, hold | Planetary out, running |
|---|---|---|---|---|
| 3 | 4.78 | 3.35 | 10.8 | 7.5 |
| 4 | 6.37 | 4.46 | 14.3 | 10.0 |
| 5 | 7.96 | 5.58 | 17.9 | 12.5 |
| 6 | 9.56 | 6.69 | 21.5 | 15.1 |
| 7 | 11.15 | 7.81 | 25.1 | 17.6 |
| 8 | 12.74 | 8.92 | 28.7 | 20.1 |

All values are DERIVED. The planetary-output columns are CONDITIONAL.

**NEMA 17 running load while cutting:**
- With the bevels synchronized, the race between the two bevels has zero relative motion.
- The NEMA 17 load is then pinion mesh friction, pinion bearing drag, and the iris mechanism's reaction torque.
- The reaction torque has no source on file. T12a-16's pull-out criterion is PENDING 12.1b. Adequacy against the closing torque is also 12.1b.

## 5. Maximum drill torque (H11)

Test plan formula: 3 T23 i_d g, gearbox 1.

| i_d | At holding 1.9 N m | At derated pull-out 1.33 N m | Against 10 N m |
|---|---|---|---|
| 3 | 17.1 | 12.0 | FLAG |
| 4 | 22.8 | 16.0 | FLAG |
| 5 | 28.5 | 19.9 | FLAG |
| 6 | 34.2 | 23.9 | FLAG |
| 7 | 39.9 | 27.9 | FLAG |
| 8 | 45.6 | 31.9 | FLAG |

All values are DERIVED. Every ratio flags: the core spins in the collet before the motors stall.

**Fix (basis B): cap the NEMA 23 driver peak current** so the set's pull-out at the drill is 10 N m.
- I_pk = (10 / (3 i η)) / (0.7 × 0.448 N m/A) (DERIVED).
- Values: 3.94 A at i 3, 2.95 at 4, 2.36 at 5, 1.97 at 6, 1.69 at 7, 1.48 at 8.
- The usable cut torque is then 5 N m.

Under basis A the flag stands, and the collet is the weak link.

## 6. Synchronization

**Recommended: one controller, one STEP/DIR train, and closed-loop drivers on all six motors.**
- With i_i = i_d and g = 1, all six drivers take the same STEP line. The NEMA 17 DIR is inverted (correction 4).
- The commanded speed mismatch is then 0 by construction (DERIVED), against the T12a-16 limit of 1e-4.
- Closed-loop steppers carry an encoder on each motor: StepperOnline CL57T and CL42T class (DECLARED, catalog), or equivalent. They recover following error before it becomes lost steps.
- Each driver's alarm output stops the whole step train.
- If i_i ≠ i_d g, the controller runs the two sets as electronically geared axes, with integer step counting at the exact tooth ratio. Position error stays within one microstep and does not drift.
- Hall sensing alone does not see step loss, and is not recommended.

**A drill-side stall also moves the iris.** If the NEMA 23 set stalls while the NEMA 17 set keeps stepping, the iris is driven at full speed. Open-loop sync is therefore unsafe, and the alarm interlock is required.

**Iris travel per lost step (DERIVED):**
- Per lost full step: 1.8 / i deg of bevel relative angle, and 1.8 / (2.25 i) deg at the planetary output (CONDITIONAL).
- At i 6: 0.300 deg at the bevel, 0.133 deg at the output.
- A stall slip is 4 full steps: 1.20 deg and 0.53 deg at i 6.
- Over i 3 to 8, a full step gives 0.600 to 0.225 deg at the bevel.

**Known-bad control for T12a-16 (DERIVED):** with the iris ratio one tooth off at Z_p 13, i 6, the mismatch is 1 / 78 = 1.28e-2. That gives 4.6 deg of iris bevel drift per drill revolution, or 138 deg/min at 30 rpm. The control fires.

## 7. Handoff values

| Row | Value | Tag | Source |
|---|---|---|---|
| H9 | Drill 30 rpm; NEMA 23 at 30 i_d rpm, 800 i_d Hz at 1/8; gearbox 1 for i_d >= 6 (basis A) or i_d >= 3 (basis B) | DECLARED (rpm), DERIVED | this file, sections 2 and 3 |
| H10 | Rod hold 1.593 i_i N m, running 1.107 i_i N m; planetary output × 2.25 | DERIVED, CONDITIONAL | section 4 |
| H11 | 5.7 i_d N m at holding (34.2 at i 6), FLAG above 10; current cap 1.97 A peak at i 6 brings it to 10 | DERIVED | section 5 |
| Sync | Common STEP train, NEMA 17 DIR inverted, closed-loop drivers with an alarm interlock; i_i = i_d | DECLARED here | section 6 |

Scripts: `research/quinn/cr_scratch/step12.1a_motor/pullout.py` and `tables.py`. Outputs: `pullout.json` and `tables.json`. Both runs end with their SENTINEL line.
