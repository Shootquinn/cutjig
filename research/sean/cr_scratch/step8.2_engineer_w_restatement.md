## Corrections to the brief

1. **Receiver seat steel was never in W.** The S1 r16 mass report carries the receiver, the base plate and every base item as fixed, outside W (s1_mass_report_r16.json `load.items`, MEASURED). The 12.3 receiver seat was a 6061-T6 plate on two 30 x 30 x 3 angles (12.3 overlay `receiver_seat.material`, `receiver_seat.form`, DECLARED), also fixed. Deleting it moves W by 0 kg (DERIVED).
2. **Two W changes the brief does not list.** (a) Gear guard band and lid, 0.80 kg in W at r16, deleted at 12.3 and confirmed by Design Note 55 (8): -0.80 kg. (b) Stabilizer ring 4.371 to 3.501 kg at 12.3: the node blocks and bottom clevis cheeks went with the hexapod (12.3 overlay `stabilizer.mass`, DERIVED by Quinn; Topologist T2, step12.3_cross_review.md). The 12.3 link (three M8 rods), 0.737 kg in W, is also new (12.3 overlay `link.mass`, DERIVED by Quinn).
3. **Quinn's model does not match Sean's rulings on two items.** It draws two HGH15CA per stabilizer carriage (`stab_carriage_*`, 98952.24 mm3, twice `carriage_*` 49476.12, MEASURED; placeholders.md) and carries the park-pin lug at 0.80 kg in W (12.4 overlay `park_pin.lug_mass`). W below follows the rulings: one block (Notes from Quinn 2026-12-07 item 6; Design Note 55 (4)) and no lug (Design Note 55 (7)). Quinn's model as drawn is 65.07 kg (DERIVED), shown beside the result.
4. **The 0.45 N m homing cap is retired.** Design Note 46 addendum (a) moved homing to full current (R2-1). The 0.45 N m figure survives only as the batch 2 B2-2 motor-class reading (R2-7a, DV-19). Both readings are restated below.
5. **The 12.4 overlays give no mass for the printed brackets.** The masses below are model volume (MEASURED, solids_*.json, identical at all five poses) times Quinn's CF-PC density 1.25 g/cm3 (step12.1b_loftsman/materials.py `CFPC rho`, ASSUMED there). Quinn's bracket review took 0.40 kg per bottom bracket (step12.4_systems_engineer_brackets.md section 3, ASSUMED). The model gives 2.198 kg (DERIVED). That bracket is the largest new mass in W.

Script and log: `D:/Unleashed Robotics/_scratch/cutjig/open4/w82/calc.py`, `logs/calc.log`. Check: at the r16 item list the script reproduces the record exactly: W 82.508 kg, N5 2037.72 N, race 0.9858, capture lift 0.547 N m, mu limit 0.174, S3-2 margins 11.77 / 10.45 / 8.59 / 5.83 / 7.76 (DERIVED = MEASURED).

## 1 W itemised (12.4 layout with Sean's rulings)

**W = 63.67 kg (63.668), 624.58 N, 208.19 N per screw (DERIVED). The accepted W was 82.51 kg: -18.84 kg, -22.8 percent.**

Kept from the r16 list, unchanged by 12.3 or 12.4 (s1_mass_report_r16.json `load.items`, MEASURED as filed; the values themselves are overlay ASSUMED):

| Item | kg | Source | Tag |
|---|---|---|---|
| Drill, steel PSRU | 35.16 | r16 `load.items`; `drill.mass` (Quinn 12.1) | MEASURED (record), DECLARED by Quinn |
| Ring (lobed plate, bore 260) | 2.97 | r16; `ring.mass`. Ears deleted at 12.4 and the ring is redrawn by Sean within r 235. Kept at 2.97 until 8.6 | MEASURED (record), ASSUMED |
| Support boxes x3 | 3.252 | r16; `support_box.mass` | MEASURED (record), ASSUMED |
| NEMA 23 x3 | 3.0 | r16 | MEASURED (record), ASSUMED |
| NEMA 17 (iris) x3 | 1.05 | r16 | MEASURED (record), ASSUMED |
| Drill pinions x3 | 1.5 | r16 | MEASURED (record), ASSUMED |
| Iris pinions x3 | 1.5 | r16 | MEASURED (record), ASSUMED |
| Lift nuts x3 | 0.42 | r16; `jackscrew.nut_mass` 0.14 (R2-17d) | MEASURED (record), ASSUMED |
| Lift carriages x3, one HGH15CA each | 0.6 | r16; `guide.carriage_mass` 0.2; `guide.lift_block_count` 1 (12.4) | MEASURED (record), ASSUMED |
| Stub shafts, drill and iris sets | 0.496 | r16 (0.248 + 0.248) | MEASURED (record), ASSUMED |
| Bronze bushings, both sets | 0.12 | r16 (0.06 + 0.06) | MEASURED (record), ASSUMED |
| Jaw couplings, both sets | 0.30 | r16 (0.15 + 0.15) | MEASURED (record), ASSUMED |
| NEMA 23 strike hood | 0.31 | r16; `hood.mass`; `hood_23c` still in the 12.4 model (moving) | MEASURED (record), ASSUMED |
| End-of-cut camera | 0.15 | r16; `camera.mass`; still on the stabilizer underside between the bottom-bracket feet | MEASURED (record), ASSUMED |
| **Subtotal kept** | **50.828** | | DERIVED |

Removed from W:

| Item | kg | Reason | Tag |
|---|---|---|---|
| Hexapod struts 48.3 x 4 | -19.678 | 12.3 R1: stabilizer on rails, hung on the link (R2-14 superseded) | MEASURED (record) |
| Hexapod end fittings | -5.546 | as above | MEASURED (record) |
| Top-node blocks and clevis cheeks | -0.865 | as above | MEASURED (record) |
| Stabilizer ring at r16 | -4.371 | replaced by 3.501 (added below) | MEASURED (record) |
| Park-pin lug | -0.42 | Design Note 55 (7): lead-only hold, pin dropped (Quinn's 0.80 not taken) | MEASURED (record) |
| Gear guard band and lid | -0.80 | 12.3 deletion; Design Note 55 (8) | MEASURED (record) |
| **Subtotal removed** | **-31.680** | | DERIVED |

Added to W at 12.3 and 12.4:

| Item | kg | Source | Tag |
|---|---|---|---|
| Stabilizer ring (ring 2.85, carriers 0.354, rollers 0.30) | 3.501 | 12.3 overlay `stabilizer.mass` | DERIVED (Quinn) |
| Link: three M8 rods 791.5, 9 nuts, 3 spherical washer pairs, 3 inserts | 0.737 | 12.3 overlay `link.mass`; 12.4 `link.form` keeps it ("the link carries the hung stabilizer") | DERIVED (Quinn) |
| Stabilizer carriages, one HGH15CA each x3 | 0.60 | Notes from Quinn 2026-12-07 item 6; `guide.carriage_mass` 0.2 | ASSUMED |
| Printed CF-PC top brackets x3 | 0.447 | 119149.71 mm3 each (MEASURED, `top_bracket_*`) x 1.25 g/cm3 = 0.149 each | DERIVED, density ASSUMED |
| Printed CF-PC bottom brackets x3 | 6.595 | 1758756.06 mm3 each (MEASURED, `bottom_bracket_*`; hollow torsion box as drawn, design_12.4.yaml) x 1.25 g/cm3 = 2.198 each. Hand check of the 12 mm torsion-box walls, three diaphragms and flange: about 1.3e6 mm3 before the body box and feet; consistent | DERIVED, density ASSUMED |
| Top-bracket fasteners and washer plates x3 | 0.36 | per bracket: 4 x M5 through-bolts with nuts, two steel washer plates on the ring top, 4 x M4: 0.12 | ASSUMED (hand estimate) |
| Bottom-bracket fasteners and washer plates x3 | 0.60 | per bracket: 8 x M5 through-bolts with nuts, washer plate on the stabilizer top, 4 x M4: 0.20 | ASSUMED (hand estimate) |
| **Subtotal added** | **12.840** | | DERIVED |

**W 12.4 = 82.508 - 31.680 + 12.840 = 63.668 kg** (DERIVED; equals kept 50.828 plus added 12.840).

Readings beside it (DERIVED):

| Basis | W | Note |
|---|---|---|
| As above (Sean's rulings) | 63.67 kg | governs |
| Fastener allowance left out | 62.71 kg | lower bound on the printed-part basis |
| Quinn's model as drawn (two blocks per stabilizer carriage, lug 0.80) | 65.07 kg | +1.40 kg |
| Bottom brackets at Quinn's 0.40 kg ASSUMED | 58.27 kg | not used: the model volume governs |

Sensitivity: each kg of W adds 9.81 N to N5 and 0.0057 to the race ratio, and costs 0.0059 N m of capture lift per screw at mu 0.20 (DERIVED, record premises).

The tipping check is unaffected. Quinn's uplift check (floor_base.py, ring-path margin 31.6 N at foot b) counts drill, ring, stabilizer, gear, bearing, tie box and pinion motors only. Printed parts, link, lug and guard are outside it (floor_base.py l.64 to 76, MEASURED). The 7.0 kg of brackets this restatement adds sit on the restoring side, and the two Sean deletions were never in it. His 31.6 N stays a lower bound (DERIVED).

## 2 Restated numbers and record rows

Premises as the Step 2 record: F_stall 409.44 / 333.33 N per screw at T 0.6, mu 0.15 / 0.20 (S3 r14 `f_stall`, MEASURED, independent of W); eta 0.32582 / 0.26525, lead 3 (DV-7); race = 3 F_stall + (W - 35.16 kg) g, ratio = 0.581 x race / 997.7 (DV-18, Quinn's 0.581 at 997.7 N DECLARED); P_cr 3175.6 N (S3 r14, K 0.7, L 870). Every new value is DERIVED. Steel PSRU drill.

| Quantity | Accepted at 82.51 kg | At 63.67 kg | Record rows that cite it |
|---|---|---|---|
| W, weight, per screw static | 809.41 N, 269.80 N | 624.58 N, 208.19 N | R2-11 (pin hold), section 2 "W", DV-22; section 4 header |
| Per screw, capture lift (W + 10.4 kg) | 303.81 N | 242.20 N | R2-6 (via S3-2) |
| **N5, 3 F_stall + W** (mu 0.15 / 0.20) | 2037.72 / 1809.39 N | **1852.90 / 1624.56 N** | R2-10, R2-11, R2-13, R2-16a, R2-16d, R2-16g, R2-16m; section 2 "Stall-down force", "Kept-part load" |
| Per-pad band, F_stall + W / 3 to 3 F_stall + W | 679.24 to 2037.72 N | 617.63 to 1852.90 N | R2-16a, R2-16d; DV-22 |
| Ring-side mass in the race load | 47.35 kg | 28.51 kg | R2-5; section 2 "Ring-side weight" |
| Race and iris mesh, stall-down (mu 0.15 / 0.20) | 1692.80 / 1464.47 N | 1507.98 / 1279.64 N | R2-5; section 2 "Race and iris mesh" |
| **Race ratio, load reading** (governs) | 0.986 | **0.878** | R2-5; DV-18 |
| Race ratio, contact-stress reading | 0.693 | 0.667 | R2-5; DV-18 |
| Race headroom | 24.41 N, 2.49 kg ring-side | 209.23 N, 21.33 kg ring-side | R2-5; DV-18 |
| W at which the race reaches 1.0 | 85.00 kg | 85.00 kg (unchanged threshold) | R2-5 |
| Iris pinion vertical; inner bushing (linear, DV-6 premise) | 564.27 N; 1140.3 N, 9.50 MPa | 502.66 N; 1015.8 N, 8.47 MPa | R2-5; section 2 "Iris inner and outer bushing" |
| Drill pinion static vertical | 114.97 N | 114.97 N (drill only, unchanged) | R2-5 |
| Empty-ring static lift (mu 0.15 / 0.20) | 0.395 / 0.486 N m, 66 / 81 % of 0.6 | 0.305 / 0.375 N m, 51 / 62 % of 0.6 | R2-1, R2-8; section 2 "Empty-ring rapid" |
| **Rapid threshold** (empty-ring static at mu 0.20) | 0.486 N m | **0.375 N m** | R2-8 |
| Capture lift (mu 0.15 / 0.20) | 0.445 / 0.547 N m | 0.355 / 0.436 N m | R2-7a, R2-8; section 2 "Lift torque", "Required pull-out" |
| Capture lift at mu 0.20 against 0.6 N m ASSUMED | 91.1 % | 72.7 % | R2-7a, R2-8 |
| **Capture lift at mu 0.20 against a 0.45 N m class** | 121.6 % | **96.9 %** | R2-7a; DV-19 |
| Empty-ring static at mu 0.20 against the retired 0.45 homing cap | 107.9 % | 83.3 % | DV-8 (retired) |
| Retract with bind, per screw (W g + 300) / 3 | 369.80 N | 308.19 N | R2-9; section 2 "Retract with bind" |
| Retract against F_stall (mu 0.15 / 0.20) | 90.3 / 110.9 % | 75.3 / 92.5 % | R2-9; DV-19 |
| Torque to free 300 N (mu 0.15 / 0.20) | 0.542 / 0.666 N m | 0.452 / 0.555 N m | R2-9, R2-16i |
| **Retract current limit band** (at mu 0.15) | 0.542 to 0.6 N m | **0.452 to 0.6 N m** | R2-1, R2-9, R2-16i |
| **Full current frees 300 N up to** | mu 0.174 | **mu 0.222** | R2-9, R2-16i |
| Bind freed at full current, 3 F_stall - W (mu 0.15 / 0.20) | 418.91 / 190.58 N | 603.74 / 375.40 N | R2-9, R2-11; section 2 "Bind freed" |
| S3-2 per-screw margins (static, capture, retract, lateral, stall up) at P_cr 3175.6 | 11.77, 10.45, 8.59, 5.83, 7.76 | 15.25, 13.11, 10.30, 6.57, 7.76 | R2-6; section 2 "Per-screw margins". The 12.4 screw is 820.56 against 900 (`jackscrew.length`), so P_cr rises and these are conservative. Not re-run |

**Verdicts that flip (W below a threshold):**

1. **R2-7a / DV-19, 0.45 N m motor class: fail to pass, but thin.** At 82.51 kg a 0.45 N m NEMA 17 could not do the capture lift at mu 0.20 (121.6 percent of holding). At 63.67 kg it needs 96.9 percent. The flip-back threshold is W 66.05 kg, 2.38 kg above this W. The printed-part density, the fastener allowance and Sean's bracket redesign all sit inside that 2.38 kg. Quinn's model as drawn (65.07 kg) is at 98.7 percent. Read this as "marginal on a 0.45 class", not "a 0.45 class works". The 0.6 N m class is at 72.7 percent. Sean's motor model, owed at Step 3 and now 8.2, still settles it.
2. **R2-9 / R2-16i, retract with bind at mu 0.20: cannot free 300 N to can.** Full current now frees 300 N up to mu 0.222, above the 0.20 upper friction value (was 0.174). The per-screw demand 308.19 N is 92.5 percent of F_stall at mu 0.20 (was 110.9). The model read target drops from 0.666 to 0.555 N m. The current-limit band widens to 0.452 to 0.6 N m. R2-9's choice (F_bind 300 N, limit set at mu 0.15) stands; its numbers change.
3. **DV-8, homing at the 0.45 cap (retired): infeasible to feasible on torque.** The cap binds at W 76.45 kg; at 63.67 kg the empty-ring static at mu 0.20 is 83.3 percent of 0.45. This does not reopen R2-1: homing at full current is ruled (Design Note 46 addendum (a)) and still works. It means the withdrawn D13 (i) is no longer blocked by mass, if Sean ever wants a lower homing current.
4. **No race flip.** 0.986 to 0.878. B7-4 is dropped.

**Rows that change for reasons other than W** (no number restated here; dispositions are in step_replan_manager_open.md section 1):
- R2-11 pin load cases (hold W, 3 F_stall - W, 3 F_stall + W) retire with the pin (Design Note 55 (7)). Self-locking does not depend on W (mu 0.0738 threshold, DV-12).
- R2-10 and R2-16g foot-bolt T_max (904.8 / 690.4 N) and column foot moments were for the 2.R feet. At 12.4 the feet are three identical 210 x 210 x 10 plates, so they are not scaled here. Restate at 8.6 on N5 1852.90 N.
- R2-13 carrier annulus 12.91 MPa: the receiver and base plate path is gone. The stand is rated to N5 1852.90 N at 8.5.
- R2-14 hexapod W items, S6-12 and 229.13 N/um retire (superseded by 12.3 R1).

## 3 Batch 7 summary

Draft written to research/sean/cr_scratch/step1_quinn_batch7.md, held for Sean to send. Four items:

| ID | Item | Our assumption |
|---|---|---|
| B7-1 | Rail count: six HGR15 1200 rails for 3 x 701.4 + 3 x 762.8; two bought (Design Note 55 (3)). Also asks whether the lower runs may be cut 701.4 now that the stabilizer carriage has one block (one cut length for all six) | Six rails, runs as ruled |
| B7-2 | One-block stabilizer stiffness, hand estimate 0.162 / 0.109 N/um against 0.143 (note only; Quinn closed stiffness) | Build one block; no rerun |
| B7-3 | N8 and N9 ICD authority (ASSEMBLY.md; test_P10 source) | Yes to both; no ASSEMBLY.md ICD edit at 8.3 until answered |
| B7-5 | "segments" in place of "finger" for the collet leaves (F-8; LANG_BANNED, test_P22) | Sean's files say "segments"; Quinn's text untouched |

B7-4 (race above 1.0) is dropped: 0.878 at 63.67 kg. The batch header gives Quinn the new W and race ratio as information.

## 4 Gameplan lines to change

none
