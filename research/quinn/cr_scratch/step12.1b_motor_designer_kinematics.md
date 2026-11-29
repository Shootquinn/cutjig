# Step 12.1b Motor Designer: iris drive kinematics and C2 (2026-11-29)

Script `step12.1b_motor/kinematics.py` (12.1a `pullout.py` model), output `kinematics.json`; log `kinematics.log` ends `SENTINEL kinematics.py done`. All asserts pass; all controls fire. Rulings R9, R11 and R12 apply. Under R12, actuator torque and running load are information only.

## Corrections to the brief

1. **INSITU2 lines.** l.157-166 are line numbers in the source proposal. The file on disk is an 11-line index that cites them at l.7. The torque statement is at source l.408-414, carried in `step0_engineer_source_extraction.md` l.11, l.45, l.79-80.
2. **H10 inner-barrel column (handoff l.28; re-check l.30).** The handoff and the re-check give inner-barrel running torque 40.1 N m, which is the rod running value 7.43 (eta 1, full pull-out) x 6. On the T12b-2 basis (0.5 margin, eta 0.9) the value is 20.1 N m (DERIVED). Hold 57.3 and braking 63.7 agree.

No other conflict with H9, H10, Detail 12.1 or the rulings.

## 1. Planetary as the drill uses it (R9)

- **Grounded member.**
  - Cap frame: both ring gears (Z 100, MEASURED), fixed in the back cap.
  - Ground frame: no PSRU member is grounded. The rings turn at θ_d with the cap, outer barrel and drill flange.
  - Reaction path: ring → cap → drill flange → drill mesh → NEMA 23 pinions → support boxes → ring.
- **Input.** The sun shaft (`COMPOUND001`: output sun Z 20 and input sun Z 60, MEASURED). The rod drives it through the hex slip joint; the rod is pinned to the iris flange.
- **Output.** The output spider (stage 2 carrier) drives the inner barrel at 20/120 = 1/6 of the sun angle relative to the cap (DERIVED).
- **Input stage.** The carrier is free. It turns at 60/160 = 0.375 of the rod angle relative to the cap (DERIVED) and carries only pin drag. Its planets turn only during actuation.

## 2. Kinematic relation

Conventions:
- Angles are about +Z in ground.
- Motor angle is positive about a = -e_r (T12a-9: drill sense +1, iris sense -1).
- S_23 and S_17 are 1/8-step counts on the common clock. NEMA 17 DIR is inverted.

Relations:
- θ_d = +θ_m23/6, where θ_m23 = +0.225 S_23 deg.
- θ_i = -θ_m17/6, where θ_m17 = -0.225 S_17 deg.
- **Δ = θ_i - θ_d = θ_rod/cap = 0.0375 (S_17 - S_23) deg**
- **θ_ib/ob = Δ/6 = 0.00625 (S_17 - S_23) deg**
- θ_c1/cap = 0.375 Δ
- θ_ib in ground = θ_d + Δ/6

| Quantity | Per 1/8 step of NEMA 17 offset | Per full step | Tag |
|---|---|---|---|
| Bevel differential Δ = rod relative to cap | 0.0375 deg | 0.300 deg | DERIVED |
| Free input carrier relative to cap | 0.01406 deg | 0.1125 deg | DERIVED |
| Inner barrel relative to outer barrel | 0.00625 deg | 0.050 deg | DERIVED |
| Steps per inner-barrel degree | 160 | 20 | DERIVED |

**Script checks.**
- Δ = +1, -1 and 0 give +1/6, -1/6 and 0, to 1e-9.
- One minute at 4800 Hz on one clock gives θ_d = θ_i = 10800 deg and spider motion 0.
- Control: the rod on the input carrier gives 0.444 (1/2.25). It fires.
- Control: iris sense +1 gives -12.5 deg per 1000 equal steps. It fires.

**Idle.** S_17 = S_23. The PSRU is at rest relative to the cap, and the iris holds.

**Actuate.** The NEMA 17 drops pulses (slows) or reverses. With the drill turning +Z, Δ < 0 and the inner barrel lags the outer (R7: closing). Drill sense is not on file. If the iris closes the other way, the NEMA 17s run faster than sync.

| NEMA 17 rpm | Δ, rpm | Free carrier, rpm | Inner barrel relative to outer, rpm | Tag |
|---|---|---|---|---|
| 180 (idle) | 0 | 0 | 0 | DERIVED |
| 90 (C2 actuation case) | -15 | -5.625 | -2.5 | DERIVED |
| 0 | -30 | -11.25 | -5.0 | DERIVED |
| -180 (reverse) | -60 | -22.5 | -10.0 | DERIVED |

## 3. Iris inputs

- **Closing angle.**
  - `Double_dong_params.md` l.7: IRIS_CLOSED_DEG -62.0 (MEASURED, 7 in model). This is leaf rotation about the leaf pivot.
  - The INSITU2 closure test runs 0 to 90 deg (DECLARED, source l.408-411; extraction l.45, l.79).
  - No file gives the barrel differential that produces either angle: **UNVERIFIED**.
- **Torque.** No file states one. INSITU2 makes the closure torque curve a Phase I measurement (extraction l.11, l.80), and l.157-166 gives no number: **UNVERIFIED**. The T12b-2 required side is PENDING.

The table converts both angles at a 1:1 barrel-to-leaf linkage (UNVERIFIED), to show scale:

| Inner-barrel angle | 1/8 steps | Full steps | Bevel Δ | Rod turns | Seconds at NEMA 17 90 / 0 rpm |
|---|---|---|---|---|---|
| 62 deg | 9920 | 1240 | 372 deg | 1.03 | 4.13 / 2.07 |
| 90 deg | 14400 | 1800 | 540 deg | 1.50 | 6.0 / 3.0 |

Values are DERIVED on an UNVERIFIED basis.

## 4. Actuator torque at rated current (information only, R12)

Motor: 17HS19-2004S1 (R5 placeholder), rated 2.0 A rms, which is 2.83 A pk (DECLARED, catalog).

**Model.**
- k_t = 0.59/(√2 x 2.0) = 0.2086 N m/A pk (DERIVED).
- T_hold = 0.59 N m.
- T_po at 180 rpm = 0.7 k_t I, from the 12.1a phasor model at 48 V, 1/8 step, derate 0.7 (DECLARED, 12.1a).
- At 12 V the supply limits the current to 2.68 A, giving T_po 0.392 (DERIVED).

**Torque at rod and inner barrel.**
- Rod: hold 3 T_hold 6 η; running 3 x 0.5 T_po 6 η; braking 3 T_hold 6.
- Inner barrel: each rod value x 6.
- η 0.9; PSRU efficiency 1 (DECLARED, 12.1a).

| Quantity | Hold | Running (0.5 margin) | Braking | Tag |
|---|---|---|---|---|
| Per motor, N m | 0.590 | 0.5 x 0.413 | 0.590 | DECLARED / DERIVED |
| Rod, N m | 9.56 | 3.35 | 10.62 | DERIVED |
| Inner barrel, N m | 57.3 | 20.1 | 63.7 | DERIVED |

**JSON for downstream checks.** `for_T12b_4` and `for_T12b_12` carry the rod hold at η 1 (10.62) and the inner-barrel braking torque (63.7). These equal the 12.1a bounds that R12 sets as the T12b-12 load; an assert reproduces them.

Control: taking 2.0 A as the peak gives an inner-barrel hold of 40.6, which mismatches 57.3. It fires.

## 5. C2 / T12a-16: NEMA 17 running load (information only, R12)

| Term | Basis | Idle (Δ 0, pinion 180 rpm), N m at motor | Actuation (Δ -15 rpm, pinion 90 rpm), N m at motor | Tag, source |
|---|---|---|---|---|
| Race rolling | μ_r 0.0020 x F_a x 0.151 m; F_a 39.85 N (iris bevel 2.943 + flange 1.093 + rod 0.026 kg) + 2.343 N per N m of rod torque | 0 | 0.00067 (0.0120 at the bevel) | μ_r ASSUMED (SKF simplified coefficient, angular contact; not on disk); masses DERIVED (`fit_r6.json`); 2.343 DERIVED (Loftsman r6) |
| Iris pinion bushings | μ_b 0.15 x Σ\|R\| x 6 mm + flange thrust x 8 mm; bushings at r 183.83 / 213.83; pinion 0.5, stub 0.083, half coupling 0.025 kg | 0.0137 (Σ\|R\| 15.2 N) | 0.0138 | μ_b, 8 mm, pinion mass ASSUMED (sintered bronze class as fit r6 l.187; fit r6) |
| Iris mesh loss | (1/η_m - 1) x transmitted, η_m 0.90 | 0 | 0.00007 | DECLARED (12.1a) |
| PSRU mesh | locked at idle; free-carrier no-load drag | 0 | 0 | DERIVED; no-load drag UNVERIFIED |
| Rod slip joint | hex transmits torque with no rotation in the joint; axial friction 0.10 x T/0.00231 = 43 N per N m of rod torque goes to the race and sun stops | 0 | 0 about Z | DERIVED; μ 0.10 ASSUMED (Topologist) |
| **T_run** | | **0.0137** | **0.0146** | DERIVED |
| T_run, μ_r x 10 (unground race) | | 0.0137 | 0.0221 | DERIVED |

**Running load against pull-out.**
- T_run/T_po at 180 rpm, 48 V: 0.033 idle, 0.035 actuation, 0.054 with μ_r x 10 (DERIVED).
- Torque left for the iris at the 0.5 margin: 3.11 N m at the rod and 18.7 N m at the inner barrel (17.9 with μ_r x 10) (DERIVED).
- Controls fire: race drag at absolute 30 rpm at idle gives 0.0120 where 0 is required; 1.01 x 0.5 T_po fails.

## 6. Values

| Value | Tag | Source |
|---|---|---|
| Ring 100 both stages; sun 20 / 60; planets 40 x 3 / 20 x 5 | MEASURED | intake l.28-33, `psru_gears.json` |
| Bevels 16/96, ratio 6 | DECLARED | R6/R7, H1-H3 |
| Senses drill +1, iris -1; NEMA 17 DIR inverted | DERIVED | T12a-9; Topologist s1 |
| 1/6; 0.375; 0.00625 deg per 1/8 step; 0.050 deg per full step | DERIVED | this file, section 2 |
| Drill 30 rpm; motors 180 rpm; 4800 Hz | DECLARED / DERIVED | H9 |
| Leaf -62 deg; INSITU2 test 0-90 deg | MEASURED / DECLARED | Double_dong l.7; extraction l.45 |
| Barrel closing angle; closing torque | UNVERIFIED | none on file |
| 17HS19 0.59 N m, 2.0 A rms; k_t 0.2086 | DECLARED / DERIVED | R5; 12.1a speed l.23 |
| Derate 0.7; η 0.9; margin 0.5; 48 V | DECLARED | 12.1a |
| μ_r 0.0020; μ_b 0.15; μ hex 0.10; pinion 0.5 kg | ASSUMED | SKF class; bronze class; Topologist; fit r6 |
| Iris bevel 2.943, flange 1.093, rod 0.026 kg | DERIVED | `fit_r6.json` mass_drill_items |

## Open items

1. The iris project supplies the barrel closing angle and torque. Until then, the T12b-2 required side is PENDING.

Word count (prose, tables excluded): 932
