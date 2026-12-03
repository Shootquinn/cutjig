## Corrections to the brief

Tags: MEASURED (file, record field or run), DERIVED (arithmetic, premise stated), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value).

1. `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 2 entries before and after this run (`mpl`, `system-commandline-sentinel-files`), not the 1 entry PF2 and PF2b report (MEASURED). The second entry was present before this spawn started.

## 1 Runs

| Run | Result | Seconds |
|---|---|---|
| `step2_check.py --record research/sean/cr_scratch/step2_lift_decision.md --json ...\p4yr\run.json` (live docs/sketches) | X2-1 pass (Tr14x3, floating K 0.7, margins 13.62, 11.88, 9.53, 6.24, 10.34), X2-2 pass, X2-3 deferred ("S5 branch deferred to 1.6 close"; s6 branch pass), X2-4 pass, X2-5 pass (S1 r14, S2 r14, S3 r12, S4 r6, S6 r5; --stale exit 0, 15.0 s), X2-6 pass (63 lines, 127 numbers); exit 0 | 18.6 script, 19.0 wall (MEASURED) |
| `sha256sum step2_check.py` before and after | fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 both times, equal to the signed hash (MEASURED) | |

No `check_sketch.py` run; nothing written under docs/sketches/ or research/quinn/; no `__pycache__` written (MEASURED). Logs: `D:\Unleashed Robotics\_scratch\cutjig\open2\p4yr\run.log`, `run.json`.

## 2 Findings

| Finding | Status | Control or measurement |
|---|---|---|
| FIX 1 rows the accepted specs assign to Step 2 | CLOSED | R2-18a to d present, each with an owner and due step (2.R); 3.1 row opens S3, S4, S6. Spec sources match: s6_spec.yaml l.2726 `collet`/`receiver` "Step 2 bolt / key row"; s4_spec.yaml l.151, 153, 154; s3_spec.yaml l.278; params `receiver.key_offset_deg` 37, `holder.key_width` 11.75 (MEASURED). Checklist items 1 to 4 pass on R2-18a to d (R2-18d cites Design Note 34 and S4 r6). |
| FIX 2 R2-9 retract with bind, drive capacity | CLOSED | DV-14 carries the four percentages of P4Y 3.1 (81.4 / 100.0, 83.7 / 102.8, 89.7 / 110.2, 92.0 / 113.0). Torque to free 300 N at 74.22 kg: 342.69 x 3 / (2 pi x 0.32582) = 0.502 N m, / (2 pi x 0.26525) = 0.617 N m; bind freed at mu 0.20: 999.98 - 728.06 = 271.92 N; eta = 0.2727 (needed at 0.6 N m) is reached at mu 0.1927 (DERIVED, tan 4.37 deg, cos 15). Addendum 2 (e) and (f) written in R2-9 and R2-16i: 300 N kept to mu 0.193, limit at mu 0.15 inside 0.502 to 0.6 N m, R2-7a model read against 0.617 N m at 2.R, never with the core. |
| FIX 3 R2-11 park pin, load case and chain | CLOSED | R2-11 names the latch on a frame member (Designer, 2.R), the pin cases (DV-15: hold 728.06 N; failed interlock up 500.26 / 271.92 N = 1228.32 / 999.98 - 728.06, down 1956.38 / 1728.04 N, DERIVED), the S6 chain red-first at 2.R (ring, pin, latch, member k, bracket_anchor_k, anchor k, screw k, nut k, ring) and the operator sequence; R2-1 carries the same sequence. |
| FIX 4 (a) member a, b foot joint | CLOSED | Addendum 2 (g) written in R2-10 and R2-16o: 4 x M8 through the 12 mm base plate into the end members, S6 `fastened` with a moment branch at 2.R, nut pull-out rated by the Designer at 2.R. 82.31 x 1000 / 80 / 2 = 514.4 N per bolt (DERIVED). R2-16o's text now agrees with the overlay and the 2.R S6 record. |
| FIX 4 (b) pad-face height tolerance | CLOSED | Addendum 2 (h) written in R2-10: shimmed coplanar, tolerance by the Designer at 2.R against the HGH15CA moment rating (catalogue value to file). Tilt 0.1 / (1.5 x 207.5) = 0.321 mrad; x 61.4 = 0.020 mm (DERIVED). |
| FIX 5 R2-16h chain entries, ICD row | CLOSED | R2-16h lists [0.32, 0.20, 0.283, 0.15], sum 0.953 (DV-17), entries [2] and [3] kept by addendum 2 (h), ASSEMBLY.md ICD row l.116, the P10 pin and `base.spigot_hole_dia` 160.4 (reads [1]). |
| FIX 5 R2-16n ICD row "U15 manual raise" | CLOSED | R2-16n retires the ICD row entry with the bullet; jam limit per R2-16i. |
| FIX 6 hand-check references | CLOSED | DV-2, DV-3, DV-12 cite step2_loftsman_hand_values.md l.142 (B row, 19.678, 33.13, rest 70.1), l.36 (nut mass +3 x 0.09 kg), l.29 (self-lock 0.07379) (MEASURED). Checklist item 3 now passes on R2-11, R2-14, R2-17d. |
| FIX 7 Quinn column R2-16c, g, j, k | CLOSED | Each reads "yes (N9: ... in ICD_FROZEN)"; section 4 row R2-16 reads "Quinn column per row". |
| NOTE 1 controller I/O and modes | CLOSED | R2-1 reason lists three home switches, pin-in switch, gear-guard interlock, homing at full current and retract limited as one interface; owner The Engineer, 2.R. |
| NOTE 2 R2-16k values | CLOSED | r14 values quoted; 2.R values (370 to 594, 225 to 247 N) named for 4c. |
| NOTE 3 S5 stock map | carried | X2-3 S5 branch at 1.6. |

Class repeats: none.

## 3 Sean's rulings in the rows they govern

| Ruling | Rows | Written |
|---|---|---|
| Addendum (a) D13 (ii), D13 (i) withdrawn, 1A reopened for homing, 7.76 | R2-1, R2-6, R2-11, DV-8 (retired), DV-9, 3.1 D13 row and expected changes, batch 5 B5-1, B5-3, B5-5 | yes; 3175.6 / 409.44 = 7.756 (DERIVED) |
| Addendum (b) race 0.938, rapid 0.437 N m, N5 1956.38 N | R2-5, R2-8, R2-13, DV-4, DV-5, DV-13, section 4, B5-8 | yes |
| Addendum (c) retract current limit | R2-16i, R2-16n, engineer record section 4 | yes |
| Addendum (d) D5 B moves no W, W 74.22 | record Correction 1, DV-1, 3.1 | yes |
| Addendum 2 (e) keep 300 N, to mu 0.193 | R2-9, R2-16i, DV-14 | yes |
| Addendum 2 (f) never with the core | R2-9, R2-16i, DV-14, 3.1 | yes |
| Addendum 2 (g) 4 x M8 through-bolted | R2-10, R2-16o, DV-16, 3.1, section 4 | yes |
| Addendum 2 (h) both A | R2-10, R2-16h, DV-16, DV-17, section 4 | yes |

Loops after the fix pass: weight, torque (collet key now owned at R2-18a), stall-down (B4-2 the one undesigned link, D1), descent end (three landing chains plus the a, b foot as `fastened` with a moment branch), park pin (chain named), stall-up at T 0.6 (S6-6), retract with bind (drive capacity stated and ruled), lateral: each closed by a designed member or owned at 2.R with a red-first chain.

## 4 New findings from the fix pass

### FIX

8. **step2_engineer_record.md section 5 item 3 keeps the unruled option text and the superseded owner.** It reads "... 300 N freed up to mu 0.193. retract current limit (reopens 1A) or F_bind 300 N with the jam limit recorded as dropped. Owner Sean, due Step 4a." (MEASURED). The PF2 and PF2b edits appended the rulings and left the options sentence and the owner, which contradict R2-16i (owner The Engineer, limit check at mu 0.15, 2.R; Sean, R2-7a model read against 0.617 N m, 2.R; Step 4a; 4c). Delete the options sentence and set the owner to the R2-16i owners. No value set; no dry run.

### NOTE

1. step2_engineer_record.md Correction 5 states "DV-1 to DV-13" and "61 lines, 125 numbers"; the record now holds DV-1 to DV-17 and X2-6 reads 63 lines, 127 numbers (MEASURED). Section 2 self-run row R2-11 cites DV-12 and owner Designer only; the record row adds DV-15 and The Engineer (park-pin chain). History text; correct at the next record touch.
2. step2_engineer_record.md section 5 item 1 keeps the pre-ruling options ("a 2.23 kg mass budget ... or D13 (ii)") after "Ruled"; it reads as history.

## Verdict

**OPEN: 1 item (FIX 8).** P4Y FIX 1 to 7 and NOTE 1, 2 CLOSED; NOTE 3 carried; no class repeats. step2_check.py X2-1, X2-2, X2-4, X2-5, X2-6 pass, X2-3 deferred; hash unchanged. Sean's Design Note 46 rulings and both addenda stand in the rows they govern.

## Gameplan lines to change

none
