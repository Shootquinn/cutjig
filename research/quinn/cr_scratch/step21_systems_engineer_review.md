# Step 21.4 Systems Engineer review: release/instrumentation_plan.md (eecbe42)

The Systems Engineer, 2026-12-19. Scope per the Quinn ruling of 2026-12-19: each sample arrives with a lab UCS; the jig measures specific energy per sample. IP-3, 7, 25, 26 and 27 retired.

**Verdict: SIGN WITH EDITS.** 3 FIX, 4 NOTE. Drill current ruled below.

## 1. End-to-end chain

Blade to holder to load cell to HX711 to Pi to E_h to V_cut to E_v, one row per sample against the supplied UCS (sections 3, 4, 6, 7). Every link carries a derivation or a source, with two exceptions.

- **SE-1 FIX, `release/instrumentation_plan.md` section 4.** The θ_d column is "commanded X position", but the plan gives no route by which the Pi reads it. Marlin reports no position stream. Fix: θ_d(t) = ω_d·(t − t_start) between the M400-bounded markers. The close is one G1 from rest, so add the acceleration ramp from the Marlin X acceleration, or state that the ramp is under 1 s and falls inside the padding.
- **SE-2 FIX, `release/instrumentation_plan.md` section 7.** Task 3 asks for a number per sample with its spread. The result table has no spread column. Fix: add δE_v from the air-run holder difference (limit 2.2 J), the calibration-line residual and δV_cut. The diameter term is small: dV_k/da at a = 50 mm is 1,445 mm³/mm, so 0.05 mm of radius gives 0.25 % (DERIVED). The r_f trace term dominates when the sample fractures.

## 2. Interfaces

- **36 V feed.** The plan, `release/electrical.md` and the schematic show the same topology: PSU1 +V, then S1 on the high side, then DB1, then F1 to F6 (5 A drill, 3 A iris), each DM556 on its own pair, SW4 ON. One common ground with its star at PSU1 -V. PASS.
- **SE-3 NOTE, `output/electrical/build_wiring_schematic.py`.** The INA228 input filter (10 ohm per input, 1 µF differential) is in `release/electrical.md` and absent from the drawing (grep "10 ohm" = 0). Add it to the U2 label.
- **Logger and RAMPS.** The Pi is the only USB host and the only reader. G-code goes out and the M118 lines come back on one port, stamped on the Pi monotonic clock. There is one reader, so the port is not split. PASS.
- **SE-4 NOTE, `release/instrumentation_plan.md` section 4.** Opening the Mega USB port toggles DTR and resets the Mega. The logger holds the port open for a whole series. A reopen mid-series resets Marlin and is a rejected run.
- **Grounding.** INA228 and HX711 GND go to Pi GND, and Pi GND reaches the star through USB, Mega and RAMPS GND to PSU2 -V and PSU1 -V. The Pi runs from its own 5 V adapter (`release/bom.md` Logger row). The LRS outputs float from PE, so no loop forms. The ULN2803A sink current (18 x 9.0 mA = 162 mA, DERIVED) returns in the 12 V domain. The shunt is high side, with VBUS on the load side and GND on the common return. PASS.
- **Kinematics.** The group power equations, the 5/6 and 1/6 split and the free 2.667 carrier match MD section 3. Iris motor speed 176.0 rpm recomputes (180 − 3.96). PASS on signs.
- **SE-5 FIX, `release/instrumentation_plan.md` section 2, text and table.** The iris circulation figure −10.0 W is the MD 45 s value. At 94 s, ω_sun = 3.142 − 6 x 0.01151 = 3.073 rad/s, so iris absorption is 20.1 x 3.073 / 6 = 10.29 W. The drill term +10.52 W minus 10.29 W gives the stated 0.23 W (DERIVED). As written, the table nets 0.5 W against the 0.23 W in the text. Change −10.0 W to −10.3 W in both places.

## 3. Method

The air bracket, dead-weight calibration (0.2 to 8 kg, 2.0 to 78.5 N), k_e = ΣE_h/ΣΔE_el, and the E_h and ΔE_el integrals are consistent in units. V_k(50) = 29,500 mm³, A_s(50) = 9,391 mm², ratio 1.196, and the r_f factors 0.966, 0.862 and 0.680 recompute (DERIVED). Baselines recompute: 25.2, 39.1, 64.3 W and 0.31 W variation.

- **SE-6 NOTE.** Full scale 4.05 N m applies the 0.5 margin and then subtracts 1.0 N m friction from a pull-out that already carries the 0.9 efficiency. Both loss terms come from MD. The double count makes the result low and is acceptable for range sizing.

## 4. Drill current ruling

**Ruling: drill DM556 at 2.1 A peak (SW1 ON, SW2 OFF, SW3 OFF), plus a holder-torque trip at 9.0 N m (180 N on the 50 mm arm) that sends Marlin M410 quickstop, with `EMERGENCY_PARSER` enabled.**

Basis:
- Drill torque reaches the sample only through the collet, and the holder load cell reads that torque directly (MD section 5). A trip on the measured holder torque bounds the collet torque whatever the true 0.7 derate and 0.9 efficiency are. The 10.1 N m pull-out bound rests on both, and both are ASSUMED. A 0.8 derate would give 11.5 N m.
- Trip margin: 9.0 N m is 10 % under the 10 N m hold. 180 N is 37 % of the 490 N rating (ASSUMED). The trip sits at 2.2 x the 4.05 N m full scale and does not clip valid data.
- Response: HX711 at 80 samples/s gives 12.5 ms, plus 10 ms host serial (ASSUMED), so 23 ms. At 3.14 rad/s the drill turns 0.07 rad in that time. Cut torque builds over the 94 s close. M410 bypasses the planner queue only with `EMERGENCY_PARSER` (marlinfw.org M410, UNVERIFIED this session).
- 2.1 A delivers 5.05 N m usable at the 0.5 margin (INT item 2). It is the lowest step and the most stall headroom below the hold.
- A sample that trips is a rejected run, and the witness line stays as the slip check.
- A mechanical torque limiter is a design change in the Fusion model and is not selected.

File changes for the Engineer:
1. `release/electrical.md`, drill DM556 current line: OPEN becomes "2.1 A peak, SW1 ON, SW2 OFF, SW3 OFF; collet torque bounded by the holder trip". Add `EMERGENCY_PARSER` to the `Configuration_adv.h` line.
2. `release/instrumentation_plan.md` section 1: replace the OPEN paragraph. Section 4: the logger compares the calibrated F against 180 N on every HX711 read and sends M410. Section 8: add "torque trip" to the rejection list.
3. `output/electrical/build_wiring_schematic.py` note 6 (line 279): replace "Drill current OPEN ..." with the 2.1 A setting and the trip. Rebuild the PDF and PNG.

## 5. IP results (judged from the plan)

| ID | Result | Note |
|---|---|---|
| IP-1 | PASS | file present |
| IP-2 | PASS | 41 tagged lines; no untagged calculation input found |
| IP-4 | PASS | report present, 3 FLAG kept with reasons |
| IP-5 | PASS | "source TBD" = 0 |
| IP-6 | PASS | agrees with electrical.md, bom.md, params.yaml |
| IP-8, 9, 10 | PASS | |
| IP-11 | PASS | signs correct; arithmetic per SE-5 |
| IP-12, 13, 14, 15, 16 | PASS | |
| IP-17 | PASS | INA228 grep in electrical.md = 7 |
| IP-18 | PASS | UCS carried in section 7 |
| IP-19, 20, 21, 22, 23, 24 | PASS | IP-22 subject to SE-1 |
| IP-28 | PASS | |
| IP-29 | PASS | add torque trip per section 4 |
| IP-30 | PASS | |

25 PASS, 0 FAIL, 5 retired.

Signed with edits: The Systems Engineer, 2026-12-19.
