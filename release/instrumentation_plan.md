# Instrumentation plan: cut energy and specific energy per sample

The Engineer, Step 21.3, 2026-12-19. Sources: `research/quinn/cr_scratch/step21_motor_designer_measurement.md` (MD), `research/quinn/cr_scratch/step21_motor/signal.json`, `research/quinn/cr_scratch/step21_space_resources_engineer_method.md` (SRE), `research/quinn/cr_scratch/step21_engineer_integration.md` (INT), `release/electrical.md`, `release/bom.md`, `params.yaml`. Tags: MEASURED, DERIVED, DECLARED, ASSUMED.

The energy the iris spends severing a sample is the holder reaction torque on a beam load cell integrated over drill rotation between two Marlin markers, cross-checked by 36 V trunk power on one INA228 and divided by the spherical-shell kerf volume to give one specific energy per sample.

## 1. Configuration and sensing route

The jig turns the drill with three NEMA 23 motors and closes the iris with three NEMA 17 motors on six DM556 drivers fed from one LRS-350-36 supply, as declared in `release/electrical.md` and `release/bom.md`. The drill motors are STEPPERONLINE NEMA 23, 2.4 N m, 4.0 A/phase, 0.65 ohm (DECLARED, `release/bom.md`). The iris motors are 17HS19-2004S1, 2.0 A/phase (ASSUMED, `release/electrical.md`), 1.4 ohm (ASSUMED, MD section 1). The supply is 36 V, 9.7 A (DECLARED, `release/electrical.md` Power). The iris DM556 setting is 2.7 A peak, SW1 OFF, SW2 ON, SW3 OFF (DECLARED, `release/electrical.md`).

The drill DM556 setting is 2.1 A peak, SW1 ON, SW2 OFF, SW3 OFF, with a holder-torque trip at 9.0 N m (DECLARED, Systems Engineer ruling, Step 21.4). Pull-out at the drill is 4.81 N m per A peak (DERIVED, signal.json), so the 2.1 A step, the lowest, gives 10.1 N m against the 10 N m collet hold (DECLARED, `params.yaml` loads.torque_design). The 10.1 N m figure rests on the 0.7 derate and the 0.9 train efficiency (ASSUMED). A 0.8 derate gives 11.5 N m (DERIVED). Drill torque reaches the sample only through the collet, and the holder load cell reads that torque (MD section 5), so a trip on the measured holder torque bounds the collet torque whatever the derate. The trip is 180 N on the 50 mm arm, 10 % under the hold, 37 % of the 490 N cell rating (50 kg ASSUMED) and 2.2 x the 4.05 N m full scale, so it clips no valid data (DERIVED). Section 4 gives the trip action and response. The plan sizes baselines, ranges and floors at 2.1 A peak. Section 3 gives the electrical floor at the 5.6 A step for comparison.

Holder reaction torque on one beam load cell is the primary route because it reads cut torque over a zero air-close baseline with an energy floor of 2.2 J per close, against 29 J for the trunk power route (DERIVED, section 3). An air close turns no sample, so the holder carries no torque (MD section 5). The holder misses the closing work, the torque that drives the inner barrel against the outer barrel. The closing-work bound is 20.1 N m x 1.082 rad = 21.7 J per 62 deg close (DERIVED; A = 20.1 N m DERIVED, 12.1b running bound, `step12.1b_motor_designer_kinematics.md` line 8, via MD section 3), 0.23 W over the 94 s close. The electrical cross-check carries that term.

The 36 V trunk power on one INA228 is the cross-check because it carries the closing work the holder misses and shows stalls and baseline drift. The per-sample residual E_h − k_e·ΔE_el estimates the closing work plus the load-dependent train loss (MD section 6). A stall drops the drill group's T·ω term and shows as a step in trunk power. Winding warm-up shows as a slope in the air runs (MD section 1).

The 36 V feed runs from PSU1 +V through shunt S1 on the high side to distribution block DB1 and then through fuses F1 to F6 to the six drivers, with the wiring in `release/electrical.md`. Each DM556 takes its own +V and GND pair (DM556 manual p.8, via `release/electrical.md`). The fuses sit downstream of S1. SW4 is ON on all six drivers, so standstill current equals dynamic current (DM556 manual pp.10-11). The full feed, the INA228 and HX711 wiring and the wire gauges are in `release/electrical.md` (36 V feed, Instrumentation, Wire gauge).

## 2. Measurement physics and range

DM556 supply power rises with shaft load because the bridge draws the back-EMF power T·ω from the 36 V bus at fixed phase current, while copper and driver losses stay fixed (DERIVED, MD section 1; DM556 manual section 7). The chopper holds phase current amplitude I at the DIP setting. Back-EMF is e = k_t·ω (−sin θ_r, cos θ_r) and converted power is k_t·I·ω·sin(θ_c − θ_r) = T·ω (DERIVED, MD section 1). Supply power is

    P_in = I_pk²·R + P_drv + P_fe + T·ω

with P_in supply power (W), I_pk peak phase current (A), R phase resistance (ohm), P_drv driver loss (W), P_fe core loss (W), T shaft torque (N m) and ω shaft speed (rad/s). The load angle θ_c − θ_r grows with shaft torque. Copper loss and driver loss hold at fixed current amplitude (MD section 1).

Copper loss per motor equals two phases times (I_pk/√2)² times R, so the drill group at the 2.1 A peak step carries 8.6 W and the iris group at 2.7 A peak carries 30.6 W at 20 °C (DERIVED, INT correction 3; MD section 1; DM556 manual p.10). Drill group copper is 3 x 2.1² x 0.65 = 8.60 W (DERIVED; 2.1 A peak sizing step, 0.65 ohm DECLARED). Iris group copper is 3 x 2.7² x 1.4 = 30.6 W (DERIVED; 2.7 A peak DECLARED, 1.4 ohm ASSUMED). The DM556 DIP table sets peak current (DM556 manual section 7 p.10, via MD correction 1). Copper resistance rises 0.39 %/K (DERIVED, MD section 1).

The group baseline at 30 rpm is 25.2 W for the drill and 39.1 W for the iris at the 2.1 A drill step, with a run-to-run variation of 0.31 W from a 2 K winding difference (DERIVED, INT; MD section 1 losses ASSUMED).

| Baseline at 30 rpm drill | Drill group | Iris group | Tag, source |
|---|---|---|---|
| Copper, 20 °C | 8.60 W | 30.6 W | DERIVED, above |
| Driver loss | 9.0 W (3 W each) | 6.0 W (2 W each) | ASSUMED, MD section 1 |
| Core loss | 4.5 W | 2.1 W | ASSUMED, MD section 1 |
| Train friction | 3.1 W (1.0 N m at the drill) | 0.4 W | ASSUMED / DERIVED, MD section 1 |
| Total | 25.2 W | 39.1 W | DERIVED |

Trunk baseline is 64.3 W, 1.79 A at 36 V (DERIVED). Run-to-run variation is 2 K x 0.0039 /K x (8.60 + 30.6) W = 0.31 W (DERIVED, 2 K winding difference between bracket runs ASSUMED, MD section 4). At the 5.6 A drill step the drill group copper is 61.2 W, the trunk baseline 116.9 W and the variation 0.72 W (DERIVED, MD sections 1, 4).

The jig's measurable cut torque at the holder spans the load-cell floor of 0.0074 N m to the 4.05 N m the drill delivers at 2.1 A with its 0.5 margin (DERIVED, section 3; INT item 2). Usable drill torque at 2.1 A with the 0.5 margin is 5.05 N m (DERIVED, INT item 2), less 1.0 N m train friction (ASSUMED, MD section 1), so 4.05 N m reaches the holder (DERIVED). At 30 rpm, 3.14 rad/s (DECLARED, gameplan line 258), that is 12.7 W of cut power and 1,196 J over one 94 s close, 295 rad of drill rotation (DERIVED; 94 s close DECLARED, SRE section 5). Holder torque above 9.0 N m trips M410 (section 4), under the 10 N m collet hold.

The cut torque reaches the two motor groups through the 16:96 bevels and the PSRU rod-to-inner-barrel ratio of 6, and the 2.667 stage carries no torque (DECLARED `params.yaml` z_pinion; MD correction 2). The 2.667 input carrier is free (DERIVED, 12.1b section 1 via MD correction 2). The PSRU sun carries T_ib/6 and the cap ring carries 5·T_ib/6 (DERIVED, MD section 3). The group powers are

    P_i = (T_ib/6)·(ω_d + Δ̇)
    P_d = (T_ob + 5·T_ib/6)·ω_d
    P_i + P_d = T_s·ω_d + T_ib·φ̇

with T_ib inner-barrel torque (N m), T_ob outer-barrel torque (N m), T_s holder reaction torque (N m), ω_d drill speed (rad/s), Δ̇ iris-axis speed relative to the drill (rad/s) and φ̇ = Δ̇/6 the closing rate (rad/s) (MD section 3).

The drill group delivers power during a close and the back-driven iris group absorbs about 10.3 W of circulating closing power, of which 0.23 W reaches the sample (DERIVED, MD section 3; SE outline check fix 1). The drill group carries +A·ω_d/6 = +10.5 W and the iris group −A·ω_sun/6 = −10.3 W at the 20.1 N m closing bound and the 94 s close, ω_sun = ω_d − 6·(1.082 rad / 94 s) = 3.073 rad/s (DERIVED, MD section 3). Drill speed sets the circulation. The net closing work rate is A·|φ̇| = 20.1 N m x (1.082 rad / 94 s) = 0.23 W (DERIVED).

| Term, closing (φ̇ < 0) | Drill group | Iris group | Tag |
|---|---|---|---|
| Sweep drag T_s·ω_d | + (5/6 to all) | + (0 to 1/6) | DERIVED, MD section 3 |
| Closing torque A | +10.5 W | −10.3 W, back-driven, absorbing | DERIVED, MD section 3 |
| Net closing work A·\|φ̇\| | 0.23 W total | | DERIVED |

Per-group deltas carry the circulation and are not cut energy. The signed sum is (MD section 3).

A back-driven DM556 returns absorbed power to its bulk capacitor on the shared 36 V node, so the single trunk shunt sees a current that never reverses and the INA228 ENERGY register stays valid (DERIVED, MD section 3; SLYS021A Tables 7-12 to 7-14). The DM556 manual lists no brake resistor among its protection functions (section 11, pp.12-13: over-current, over-voltage at 52 VDC, phase error) and states no protection against power-lead reversal (p.13); internal circuit UNVERIFIED. The iris group draws 39.1 W and returns 10.3 W, so its feed current stays positive (DERIVED). The INA228 POWER and ENERGY registers are unsigned (SLYS021A Tables 7-12 to 7-14, pp.25-26, via MD correction 4). The trunk current stays positive because drill draw exceeds iris return (DERIVED, MD section 3).

The smallest resolvable cut signal is 0.023 W at the drill on the load cell and 0.28 W at the drill on the trunk, and the iris group carries no separate cut signal because its delta is circulation (DERIVED, section 3; MD section 3). The holder figure is 0.0074 N m x 3.14 rad/s = 0.023 W (DERIVED). The trunk figure is the 0.31 W variation times the 0.9 train efficiency, 0.28 W (DERIVED; 0.9 DECLARED, 12.1a via MD section 6).

## 3. Sensing hardware

The load cell reads up to 81 N of cut force on a 50 mm arm against a 490 N rating, and its 0.147 N repeatability sets a torque floor of 0.0074 N m and an energy floor of 2.2 J per close (DERIVED; rating and 0.03 % FS repeatability ASSUMED, MD section 5). The beam load cell is on hand, rating 50 kg (490 N) ASSUMED until Quinn reads the label (`release/bom.md`). Repeatability is 0.0003 x 490 N = 0.147 N (DERIVED). The floor is 0.147 N x 0.050 m = 0.0074 N m, and 0.0074 N m x 295 rad = 2.2 J (DERIVED). The 4.05 N m top of range gives 81 N, 17 % of the rating, and a full-scale-to-floor margin of 1,196 J / 2.2 J = 550 (DERIVED). At the 10 N m collet hold the arm load is 200 N, 41 % of the rating (DERIVED, MD section 5). The holder rotary mount under the sample holder is in Quinn's Fusion model (MD section 5).

The INA228 resolves 14.6 mW of noise-free power at 540 µs conversion and 16-sample averaging, one result per 17.3 ms, so baseline variation limits the electrical route (DERIVED, MD section 4; SLYS021A Table 8-2 p.33). VSHCT = VBUSCT = 540 µs and AVG 16 give 2 x 540 µs x 16 = 17.3 ms per result, 58 Hz (DERIVED, MD section 4). Current LSB is 10 A / 2^19 = 19.1 µA, power LSB 61 µW and energy LSB 0.98 mJ (DERIVED, MD section 4). Continuous mode integrates every conversion into ENERGY (SLYS021A p.13, via MD section 4). The noise floor over one 94 s close is 0.0146 W x 94 s = 1.4 J (DERIVED).

The electrical floor is 29 J per close at the 2.1 A drill step, 13 times the holder floor (DERIVED). The 0.31 W variation over 94 s is 29 J at the trunk (DERIVED). Full-scale cut power at the motor shafts is 12.7 W / 0.9 = 14.1 W, a full-scale-to-floor margin of 14.1 / 0.31 = 45 (DERIVED). At the 5.6 A drill step the variation is 0.72 W and the floor 68 J per close (DERIVED, MD section 4). A sample whose cut energy falls below 29 J reads on the holder route alone.

Shunt S1 is 10 mΩ, drops 97 mV at the 9.7 A supply limit inside the ±163.84 mV range and dissipates 0.94 W (DERIVED, MD section 4; SLYS021A p.1; `release/electrical.md`). 9.7 A x 0.010 ohm = 97 mV (DERIVED). 9.7² x 0.010 = 0.94 W on a 2 W part (DERIVED; 2 W DECLARED, `release/bom.md`). At the 1.79 A baseline S1 drops 17.9 mV and dissipates 0.032 W (DERIVED). The INA228 common-mode range is −0.3 to 85 V (SLYS021A p.1, via MD section 4), above the 36 V bus. The breakout's own shunt serves as S1 when it is at most 16.4 mΩ and rated at least 1.6 W: 16.4 mΩ is 163.84 mV / 10 A, and 9.7² x 0.0164 = 1.54 W (DERIVED, `release/electrical.md` 36 V feed).

## 4. Logging and event marking

One Raspberry Pi logs every channel on one clock as the G-code host over USB, the INA228 at I2C address 0x40 and the HX711 on two GPIO lines (DECLARED `release/electrical.md`; SLYS021A Table 5-1 p.3). The Pi sends the G-code to the Mega and receives the M118 marker lines (DECLARED, `release/electrical.md` Instrumentation). The INA228 sits at 0x40 with A0 and A1 to GND, on Pi pins 3 and 5 (DECLARED, `release/electrical.md`; SLYS021A Table 7-2 p.19). The HX711 DT goes to GPIO5 and SCK to GPIO6 (DECLARED, `release/electrical.md`). Read rates are 58 Hz for the INA228 (DERIVED, section 3) and 80 samples/s for the HX711 with RATE high (DECLARED, `release/electrical.md`; Avia HX711 data sheet pin 15 p.2: RATE 0 = 10 Hz, 1 = 80 Hz). One power monitor gives one address.

Each record holds time, trunk voltage, current, power, accumulated energy, load-cell force, drill angle and marker text, one file per sample named with the sample ID.

| Column | Unit | Source |
|---|---|---|
| t | s, Pi monotonic clock | logger |
| V_bus | V | INA228 VBUS |
| I | A | INA228 CURRENT |
| P | W | INA228 POWER |
| E_acc | J | INA228 ENERGY |
| F | N | HX711, calibrated (section 5) |
| θ_d | rad | planned drill angle from the close-start marker time, ω_d and the X acceleration (this section) |
| δE_v | MPa | per-sample spread (section 7) |
| marker | text | Marlin M118 line, blank between markers |

The logger writes one file, `<sample ID>.csv`, holding the two air runs and the sample run.

Each close sits between M400 and M118 lines so the marker prints after the planner queue empties, with a residual error of host serial latency plus one 17.3 ms INA228 result, 27 ms in all (DERIVED, MD marker timing; marlinfw.org M400, M118). M400 waits until every planner move completes (marlinfw.org M400, via MD). The sequence is M400, M118 "close start", G1 close, M400, M118 "close end" (DERIVED, MD marker timing). Host serial latency is 10 ms (ASSUMED, not measured). The residual marker error is 10 + 17.3 = 27 ms (DERIVED). Each integration window has 1 s of padding on each side (MD marker timing), so a 27 ms marker error moves the window inside the padding and changes no holder energy. Trunk energy in 27 ms at the 64.3 W baseline is 1.7 J, and the matched air runs repeat the same M400 stop (DERIVED, MD marker timing). Marlin first-block start delay is UNVERIFIED (MD marker timing).

Marlin reports no position stream, so the logger computes θ_d from the planned move. The close is one G1 from rest. The X acceleration is 4,800 steps/s² in `Configuration.h` (DEFAULT_MAX_ACCELERATION and DEFAULT_ACCELERATION, in axis units). The drill motors reach 4,800 Hz, 180 rpm, in t_r = 1 s, so the drill accelerates at α_d = ω_d / t_r = 3.14 rad/s² (DECLARED, this plan; 1/8 step, 1,600 steps/rev, ratio 6). The planned angle is

    θ_d(t) = ½·α_d·(t − t_s)²                  for t_s ≤ t < t_s + t_r
    θ_d(t) = ω_d·(t − t_s − t_r/2)             for t_s + t_r ≤ t ≤ t_e − t_r
    θ_d(t) = θ_d(t_e) − ½·α_d·(t_e − t)²       for t_e − t_r < t ≤ t_e

with t_s the close-start marker time (s), t_e = t_s plus the planned G1 duration (s), ω_d = 3.14 rad/s and θ_d = 0 outside the move. Each ramp moves ω_d·t_r/2 = 1.57 rad (DERIVED). The air runs use the same profile, so a ramp error common to all three runs cancels in E_h.

Opening the Mega USB port resets the Mega through DTR, so the logger opens the port once and holds it open for the whole series (Systems Engineer review SE-4).

The logger compares the calibrated F against 180 N on every HX711 read and sends M410 on the first read at or above it. M410 stops all steppers. `EMERGENCY_PARSER` in `Configuration_adv.h` lets M410 bypass the planner queue (marlinfw.org M410, UNVERIFIED). Response is one 12.5 ms HX711 period at 80 samples/s plus 10 ms host serial latency (ASSUMED), 23 ms, in which the drill turns 3.14 rad/s x 0.023 s = 0.07 rad (DERIVED).

## 5. Air-close bracket and calibration

An air close at the same 30 rpm and 94 s close runs before and after each sample, and a run passes when the two air runs differ by no more than 2.2 J of holder energy and 0.31 W of mean trunk power (DERIVED, section 3; the load-cell energy floor and the 2 K variation). Holder energy in an air run measures load-cell zero drift, since no sample turns the holder. The 0.31 W limit equals the 2 K run-to-run variation (DERIVED, section 2).

Dead weights on the 50 mm arm calibrate the load cell as T = m·g·r before each series, read through the HX711 at 80 samples per second. The masses are 0.2, 1, 2, 4 and 8 kg, 2.0 N to 78.5 N, 97 % of the 81 N top of the cut range (DECLARED, this plan; g = 9.81 m/s²). A least-squares line through the five points gives the HX711 counts-to-newtons gain and zero. T is torque (N m), m mass (kg), g 9.81 m/s² and r = 0.050 m the arm radius (DECLARED, MD section 5).

The electrical delta maps to holder energy through one factor k_e per test speed, fitted over all samples and expected near the 0.9 train efficiency (DECLARED 12.1a; MD section 6). The mapping is

    k_e = Σ E_h / Σ ΔE_el
    T_el = k_e·ΔP_el / ω_d

with E_h holder cut energy per sample (J), ΔE_el electrical cut energy per sample (J), ΔP_el the trunk power delta over the matched air run (W), ω_d = 3.14 rad/s (DECLARED) and T_el the electrical estimate of shaft torque at the drill (N m) (MD section 6). The test runs at one drill speed, so one k_e applies.

## 6. Reduction

Holder cut energy is E_h = r ∫ F dθ_d between the close-start and close-end markers padded by 1 s, minus the mean of the two air runs, with θ_d from the planned profile in section 4 (MD section 6).

    E_h = r·∫ F dθ_d |sample − ½·(r·∫ F dθ_d |air1 + r·∫ F dθ_d |air2)
    ΔE_el = ∫ P dt |sample − ½·(∫ P dt |air1 + ∫ P dt |air2)

with r = 0.050 m (DECLARED), F load-cell force (N), θ_d drill angle (rad), P trunk power (W) and t time (s). Each integral runs from 1 s before the "close start" marker to 1 s after the "close end" marker (MD section 6, marker timing). ΔE_el also reads directly as the difference of INA228 ENERGY values at the window ends.

Specific energy per volume is E_v = E_h / V_cut in J/mm³, with 1 J/mm³ = 1,000 MPa, and per area is E_A = E_h / A_cut in J/m². V_cut is the cut volume (mm³) and A_cut the cut surface (m²) (SRE section 1). 1 J/mm³ = 10^9 J/m³ = 1,000 MPa (DERIVED). E_v reads in MPa as 1,000 x E_h / V_cut with E_h in J and V_cut in mm³. E_v is the primary figure. E_A goes in the log as a secondary column and is proportional to E_v for this blade set.

The kerf is a spherical shell between the leaf faces at R 67.5785 mm and 70.7535 mm, which gives a cut surface of 9,391 mm² and a kerf volume of 29,500 mm³ at the 100 mm nominal bore (radii MEASURED, BCTJ2 STEP; 100 mm DECLARED and areas DERIVED, SRE section 2).

    V_k(a) = (2π/3)·{[R2³ − (R2² − a²)^1.5] − [R1³ − (R1² − a²)^1.5]}
    A_s(a) = 2π·R1·[R1 − (R1² − a²)^0.5]

with R1 = 67.5785 mm and R2 = 70.7535 mm (MEASURED, `BCTJ2_assembly for Cutjig.step`, SRE correction 2) and a the sample radius (mm), measured per sample. V_k(50) = 29,500 mm³ and A_s(50) = 9,391 mm² (DERIVED). The cut surface is 1.196 x the 7,854 mm² planar disc (DERIVED). Leaf thickness 70.7535 − 67.5785 = 3.175 mm (MEASURED) matches `params.yaml` iris.leaf_thickness 3.175 mm (VERIFIED). The `params.yaml` face radii 71.4375 and 74.6125 mm belong to the 7 in model (SRE correction 3).

The fracture-zone area on the photographed face sets a ligament radius r_f when the sample fractures before the leaves meet, and V_cut = V_k(a) − V_k(r_f) (SRE section 2). The operator photographs each severed face along the axis with a scale in frame. The cut zone is smooth and spherical with circumferential score marks. The fracture zone is rough and centred on the axis, and rim spalls count as fracture zone (SRE section 2). The traced fracture outline gives projected area A_f and r_f = (A_f/π)^0.5. A_cut = A_s(a) − A_s(r_f). r_f = 10, 20 and 30 mm give V_cut = 0.966, 0.862 and 0.680 x V_k(50) (DERIVED, SRE section 2).

## 7. Result table

Each sample gives one row.

| Sample ID | Lab UCS (supplied) | Cut energy E_h (J) | Kerf volume V_cut (mm³) | Specific energy E_v (MPa) | Spread δE_v (MPa) |
|---|---|---|---|---|---|

E_h is from section 6, V_cut from section 6 with the measured radius and r_f, and E_v = 1,000 x E_h / V_cut (DERIVED). The spread combines the holder-energy and volume terms (DECLARED, this plan):

    δE_h = [ΔE_air² + (r·s_F·Δθ_d)²]^0.5
    δV_cut = [(V_k'(a)·δa)² + (V_k'(r_f)·δr_f)²]^0.5
    δE_v = E_v·[(δE_h/E_h)² + (δV_cut/V_cut)²]^0.5

with ΔE_air the air1-to-air2 holder energy difference (J, limit 2.2 J, section 5), s_F the residual standard error of the calibration line (N), Δθ_d the drill angle over the integration window (rad), V_k'(a) = dV_k/da = 2π·a·[(R2² − a²)^0.5 − (R1² − a²)^0.5] (mm³/mm), δa the radius reading error (mm) and δr_f the r_f trace error (mm). V_k'(50) = 1,445 mm³/mm, so 0.05 mm of radius moves V_cut 0.25 % (DERIVED). V_k'(r_f) is 202, 417 and 664 mm³/mm at r_f = 10, 20 and 30 mm, 0.68, 1.41 and 2.25 % of V_k(50) per mm of r_f, so the r_f trace dominates δV_cut (DERIVED).

## 8. Per-sample run sequence and rejection

Each sample runs in numbered steps of warm-up to under 0.1 W per minute drift, air close, sample close and air close, each close at 30 rpm and 94 s between start and end markers (MD section 1; SRE section 5).

1. Warm-up. Run the drill and iris axes together at 30 rpm drill speed (DECLARED), iris open, until mean trunk power over 1 min changes by less than 0.1 W/min (DECLARED, MD section 1).
2. Air close. Empty holder. M400, M118 "air1 start", close the iris 62 deg relative in 94 s (drill motors 180 rpm, iris motors 176.0 rpm, DERIVED, INT correction 6), M400, M118 "air1 end". Reopen the iris.
3. Load the sample. Measure its diameter, draw a witness line across the sample and the collet, and enter the sample ID.
4. Sample close. M400, M118 "sample start", the same 94 s close, M400, M118 "sample end".
5. Remove the sample, photograph both severed faces with a scale (section 6) and check the witness line.
6. Air close. Repeat step 2 with markers "air2 start" and "air2 end".
7. Reduce. Compute E_h, ΔE_el, V_cut and E_v (section 6), apply the rejection rules and fill the section 7 row.

The operator rejects a run for a missed step or stall, a torque trip, an air-run difference over the section 5 limit, a missing marker, or sample rotation in the collet.

- Missed step or stall: a step in trunk power, or the X or Y position after the final M400 differs from the commanded position.
- Torque trip: the logger sent M410 on a load-cell read at or above 180 N (section 4).
- Air-run difference: holder energy above 2.2 J or mean trunk power above 0.31 W between air1 and air2 (section 5).
- Missing marker: any of the six M118 lines absent from the file.
- Sample rotation: the witness line across sample and collet offset after the close.

## 9. Parts list

The sensing and logging parts are one beam load cell on hand, one HX711, one INA228 breakout, one 10 mΩ shunt, one distribution block and one Raspberry Pi to buy, each a row in `release/bom.md`.

| Part | Ref | Qty | Status | `release/bom.md` row |
|---|---|---|---|---|
| Beam load cell, 50 kg ASSUMED | LC1 | 1 | on hand | Beam load cell |
| HX711 breakout | U3 | 1 | buy | Load-cell amplifier |
| INA228 breakout | U2 | 1 | buy | Power monitor |
| 10 mΩ 2 W four-terminal shunt | S1 | 1 | buy, skip if the breakout shunt qualifies | Current shunt |
| 36 V distribution block, 1 in, 6 out | DB1 | 1 | buy | Distribution block |
| Raspberry Pi 4 Model B | LOG1 | 1 | buy | Logger |
| ULN2803A, DIP-18 | U1 | 1 | buy | Darlington array |
| 680 ohm 1/4 W resistor | R1 to R18 | 18 | on hand (Quinn's stock) | Resistor 680 ohm |

The 36 V feed change, the ULN2803A signal drive and the instrument wiring are in `release/electrical.md` and on the wiring schematic. The schematic is `output/electrical/wiring_schematic.pdf`, built by `output/electrical/build_wiring_schematic.py`.

## References

Component documentation (read by The Motor Designer, `step21_motor_designer_measurement.md` Sources; INA228, DM556 and HX711 re-read by The Fact-Checker, Step 21.4):

- Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A, January 2021, revised May 2022).
- Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0).
- Avia Semiconductor. *HX711 24-bit analog-to-digital converter (ADC) for weigh scales*.
- Marlin Firmware. G-code reference, M118 and M400. https://marlinfw.org/docs/gcode/M118.html, https://marlinfw.org/docs/gcode/M400.html.
