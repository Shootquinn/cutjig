# Step 12.1a Motor Designer re-check at R6/R7 (2026-11-28)

Script `step12.1a_motor/tables_r6.py` (imports the model from `pullout.py`), output `tables_r6.json`; stdout ends `SENTINEL tables_r6.py done`. Basis unchanged from the first pass: 48 V, 1/8 step, derate 0.7, eta 0.90 bevel (DECLARED); k_t 0.448 N m/A pk (23HS30), 0.209 (17HS19) (DERIVED, catalog).

## Corrections to the brief

1. **First-pass H11 cap.** The 1.49 A accepted at i 5 is the holding cap (10 / (3 x 5 x 0.448)). The first pass published the dynamic cap (2.36 A at i 5, 1.97 at i 6), which is wrong for R4. A closed-loop driver stalled on a jammed core holds k_t x I, the full holding torque. At 1.97 A the drill stall torque is 15.87 N m (DERIVED; control row in the script). The holding cap governs.
2. **Cutting torque left is ratio-independent.** Once the cap holds 10 N m at the drill, the running pull-out at the drill is 10 x 0.7 x 0.9 = 6.30 N m, and the 0.5 margin leaves 3.15 N m at every i (DERIVED). The ratio sets only the current.
3. **The iris drive loads the drill set.** By R7, every NEMA 17 torque on the rod reacts through the PSRU onto the cap, then into the drill bevel. During running actuation the drill set carries cut torque plus rod torque. Rod running torque at i 6 is 7.43 N m at eta 1 (DERIVED). The capped drill pull-out is 6.30 N m. **The NEMA 17 set can pull the capped NEMA 23 set out of step.** Options for 12.1b: actuate with the drill stopped (holding 10 N m against a 7.43 N m rod reaction, factor 1.35), or cap the NEMA 17 current.
4. **R4 with both sets.** If the iris is at an end stop when the core jams, rod torque adds to drill torque at the core: 10 + 10.62 = 20.62 N m (DERIVED). R4 then rests on the alarm interlock stopping both sets. The current caps alone do not hold it.

## H9: speed

Drill 30 rpm stands (DECLARED). With the driver capped, the 23HS30 flat band extends to 746 rpm (DERIVED), so 180 rpm sits low on the flat band.

| Set | i | NEMA 23 rpm | Step rate, Hz (1/8) | Knee, full / capped current, rpm | 10 N m running, full current: load / pull-out | Cut torque at 0.5, capped |
|---|---|---|---|---|---|---|
| **REC 16/96 m 3.5** | **6** | **180** | **4800** | 352 / 746 | 0.464 pass | 3.15 |
| ALT-3 18/54 m 6 | 3 | 90 | 2400 | 352 / 531 | 0.928 FAIL | 3.15 |
| ALT-8 14/112 m 3 | 8 | 240 | 6400 | 352 / 806 | 0.348 pass | 3.15 |

All values DERIVED except drill rpm (DECLARED). Under R4 the T12a-15 load is the cutter torque. It passes for cutter torque <= 3.15 N m. The cutter torque has no source on file.

## H10: iris

The rod is pinned to the iris flange, so rod torque = iris bevel torque. The inner-barrel columns are CONDITIONAL on 12.1b: x6 with the rod on the sun shaft, x2.25 with the rod on the input spider. PSRU efficiency is taken as 1 (DECLARED, upper bound).

| i | Rod hold, eta 1 / 0.9 | Rod running, eta 1 / 0.9 | Inner barrel hold, x6 / x2.25 | Inner barrel running, x6 / x2.25 | Braking, rod / x6 / x2.25 |
|---|---|---|---|---|---|
| **6** | **10.62 / 9.56** | **7.43 / 6.69** | **57.3 / 21.5** | **40.1 / 15.1** | **10.62 / 63.7 / 23.9** |
| 3 | 5.31 / 4.78 | 3.72 / 3.35 | 28.7 / 10.8 | 20.1 / 7.5 | 5.31 / 31.9 / 11.9 |
| 8 | 14.16 / 12.74 | 9.91 / 8.92 | 76.5 / 28.7 | 53.5 / 20.1 | 14.16 / 85.0 / 31.9 |

All values N m, DERIVED. Inner-barrel hold and running use eta 0.9. Braking is energized holding at eta 1: a back-driven mesh resists at least this much.

**Sync.** n17 = -n23 (i_i = i_d): 180 rpm and 4800 Hz at i 6, the same STEP train as the NEMA 23 set, with DIR inverted (DERIVED).

**Iris differential per lost step.** Bevel relative to the cap, then the inner barrel relative to the outer barrel for the two readings.

| i | Full step: bevel / x6 / x2.25, deg | Stall slip, 4 full steps: bevel / x6 / x2.25, deg |
|---|---|---|
| **6** | **0.300 / 0.050 / 0.133** | **1.20 / 0.200 / 0.533** |
| 3 | 0.600 / 0.100 / 0.267 | 2.40 / 0.400 / 1.067 |
| 8 | 0.225 / 0.038 / 0.100 | 0.90 / 0.150 / 0.400 |

All DERIVED. A lost step on either set gives the same differential.

## H11: current cap

| i | Holding cap, A pk (sets 10 N m at drill) | Dynamic cap, A pk (first-pass method) | Drill stall at dynamic cap, N m | Drill pull-out under holding cap, N m | Cut torque left at 0.5, N m |
|---|---|---|---|---|---|
| **6** | **1.24** | 1.97 | 15.87 FAIL | 6.30 | **3.15** |
| 3 | 2.48 | 3.94 | 15.87 FAIL | 6.30 | 3.15 |
| 8 | 0.93 | 1.48 | 15.87 FAIL | 6.30 | 3.15 |

All DERIVED. **Set the driver to 1.24 A peak** (or the nearest setting below it). A DM542T DIP table starts at 1.00 A pk (DECLARED, catalog). That setting gives 8.06 N m stall and 2.54 N m cut torque at i 6 (DERIVED). ALT-8's 0.93 A is below the DIP floor and needs a software-set driver. CL57T-class closed-loop drivers set peak current in software (DECLARED, catalog; Quinn confirms the resolution).

## Controller and sync

No change to the layout: one controller, one STEP train, six closed-loop drivers, NEMA 17 DIR inverted, a common alarm stop. g = 1 and i_i = i_d = 6 keep the commanded mismatch at 0 (DERIVED).

Additions:
- The alarm stop is now part of R4 (correction 4). The stop must cut both sets.
- Actuation is an offset step stream on the NEMA 17 axis, n17 = -n23 + delta. The controller must count the offset to keep the iris position.
- The NEMA 17 peak current (2.83 A) or the actuation schedule is limited by correction 3. 12.1b rules.
