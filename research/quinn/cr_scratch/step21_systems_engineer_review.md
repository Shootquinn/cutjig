# Step 21.4 Systems Engineer review: release/instrumentation_plan.md (eecbe42)

The Systems Engineer, 2026-12-19. IP-3, 7, 25, 26, 27 retired (Quinn ruling).

**Verdict: SIGN WITH EDITS.** 3 FIX, 4 NOTE. Drill current ruled below.

## 1. End-to-end chain

The chain runs blade, holder, load cell, HX711, Pi, E_h, V_cut, E_v, one row per sample against the supplied UCS. Every link is derived or sourced except two.

- **SE-1 FIX, `release/instrumentation_plan.md` section 4.** The θ_d column is "commanded X position", but the plan gives no route by which the Pi reads it. Marlin reports no position stream. Fix: θ_d(t) = ω_d·(t − t_start) between the M400-bounded markers. The close is one G1 from rest, so add the acceleration ramp from the Marlin X acceleration, or state that the ramp is under 1 s and falls inside the padding.
- **SE-2 FIX, `release/instrumentation_plan.md` section 7.** Task 3 asks for a number per sample with its spread. The result table has no spread column. Fix: add δE_v from the air-run holder difference (limit 2.2 J), the calibration-line residual and δV_cut. The diameter term is 0.25 % per 0.05 mm of radius (dV_k/da = 1,445 mm³/mm at a = 50, DERIVED). The r_f trace dominates.

## 2. Interfaces

- **36 V feed.** Plan, `release/electrical.md` and schematic agree: S1 high side, DB1, F1 to F6 (5 A, 3 A), own pair per DM556, one ground starred at PSU1 -V. PASS.
- **SE-3 NOTE, `output/electrical/build_wiring_schematic.py`.** The INA228 input filter (10 ohm per input, 1 µF differential) is in `release/electrical.md` and absent from the drawing (grep "10 ohm" = 0). Add it to the U2 label.
- **Logger and RAMPS.** The Pi is the only USB host: G-code out, M118 lines in, one port, one reader, Pi clock. PASS.
- **SE-4 NOTE, `release/instrumentation_plan.md` section 4.** Opening the Mega port resets the Mega (DTR). The logger holds the port open for the whole series.
- **Grounding.** INA228 and HX711 GND reach the star through Pi, USB, RAMPS and PSU2 -V. The Pi has its own 5 V adapter (`release/bom.md`) and the LRS outputs float from PE, so no loop forms. ULN2803A sink current (162 mA) returns in the 12 V domain. PASS.
- **Kinematics.** Group equations, 5/6 and 1/6 split and free 2.667 carrier match MD section 3; 176.0 rpm recomputes. PASS on signs.
- **SE-5 FIX, `release/instrumentation_plan.md` section 2, text and table.** The iris circulation figure −10.0 W is the MD 45 s value. At 94 s, ω_sun = 3.142 − 6 x 0.01151 = 3.073 rad/s, so iris absorption is 20.1 x 3.073 / 6 = 10.29 W. The drill term +10.52 W minus 10.29 W gives the stated 0.23 W (DERIVED). As written, the table nets 0.5 W against the 0.23 W in the text. Change −10.0 W to −10.3 W in both places.

## 3. Method

Bracket, calibration (2.0 to 78.5 N), k_e and the integrals carry units. V_k(50) 29,500 mm³, A_s(50) 9,391 mm², r_f factors and baselines (25.2, 39.1, 64.3 W, 0.31 W) recompute.

- **SE-6 NOTE.** Full scale 4.05 N m applies the 0.5 margin and then subtracts 1.0 N m friction from a pull-out that already carries the 0.9 efficiency. The double count is low-side and acceptable for range sizing.

## 4. Drill current ruling

**Ruling: drill DM556 at 2.1 A peak (SW1 ON, SW2 OFF, SW3 OFF), plus a holder-torque trip at 9.0 N m (180 N on the 50 mm arm) that sends Marlin M410 quickstop, with `EMERGENCY_PARSER` enabled.**

Basis:
- Drill torque reaches the sample only through the collet, and the holder load cell reads that torque directly (MD section 5). A trip on the measured holder torque bounds the collet torque whatever the true 0.7 derate and 0.9 efficiency are. The 10.1 N m bound rests on both (ASSUMED); a 0.8 derate gives 11.5 N m.
- Trip margin: 9.0 N m is 10 % under the 10 N m hold. 180 N is 37 % of the 490 N rating (ASSUMED). The trip sits at 2.2 x the 4.05 N m full scale and does not clip valid data.
- Response: HX711 at 80 samples/s gives 12.5 ms, plus 10 ms host serial (ASSUMED), so 23 ms. At 3.14 rad/s the drill turns 0.07 rad in that time. M410 bypasses the planner queue only with `EMERGENCY_PARSER` (marlinfw.org M410, UNVERIFIED this session).
- 2.1 A, the lowest step, delivers 5.05 N m usable at the 0.5 margin (INT item 2).
- A mechanical torque limiter is a design change in the Fusion model and is not selected.

File changes for the Engineer:
1. `release/electrical.md`, drill DM556 current line: OPEN becomes "2.1 A peak, SW1 ON, SW2 OFF, SW3 OFF; collet torque bounded by the holder trip". Add `EMERGENCY_PARSER` to the `Configuration_adv.h` line.
2. `release/instrumentation_plan.md` section 1: replace the OPEN paragraph. Section 4: the logger compares the calibrated F against 180 N on every HX711 read and sends M410. Section 8: add "torque trip" to the rejection list.
3. `output/electrical/build_wiring_schematic.py` note 6 (line 279): replace "Drill current OPEN ..." with the 2.1 A setting and the trip. Rebuild.

## 5. IP results (judged from the plan)

PASS: IP-1, 2 (41 tagged lines), 4 (3 FLAG kept with reasons), 5 (TBD = 0), 6, 8 to 24, 28, 29 (add the torque trip), 30. 25 PASS, 0 FAIL, 5 retired.

Signed with edits: The Systems Engineer, 2026-12-19.
