## Corrections to the brief

None. The record holds 51 decision rows (R2-1 to R2-18d). The E1 rowcheck (`open2\e1\rowcheck.py`) counted the same 51 (MEASURED, `D:\Unleashed Robotics\_scratch\cutjig\open2\e1y\rows.py`, log rows.log).

## 0 Verdict

**FIX, 8 items.** The record values agree with the accepted records: 24 spot-checks, 0 differences. The row table is complete in form: every row has a choice, and every owner has a due step. Where the design fails to cohere is the downstream plan. Four row homes name work that no plan step does: Step 4c has no sketch or drawing pass, and no step owns the strut test. Three Step 4 status rows still carry pre-2.R text, and one of them contradicts the foot design basis. One carry (R2-17b) is due later than the part it governs is released.

## 1 Detail 2 checklist, row by row

Checklist item "every row has a choice, or an owner and a due step": all 51 rows have a Choice cell. No row has half an owner/due pair (MEASURED, rows.py). The due steps used are Step 3, Step 4a, Step 4c, "Step 4a; 4c" and "next S6 revision (Step 4c at the latest)". Step 3, 4a and 4c exist in the plan (gameplan Steps table l.130 to 137). The failures below are rows whose due step exists in name, but the step does not contain the work.

| Row | Failure | Basis |
|---|---|---|
| R2-14 | "the Step 4 strut-and-joint test certifies the joint stiffness" has no owner and no step. | Plan Step 4 (detail 4) covers params, ASSEMBLY.md and tests, and holds no strut test. The phrase appears only in Design Note 47 addendum 4 (m) (l.1111) and Progress l.789. The block-out hold list releases the strut final length, tabs, cheeks and node blocks on "Step 4 strut test". S6-12 is 24.95 against 22.5 N/um, ratio 1.109 (MEASURED S6-12; ratio DERIVED), on ASSUMED joint dimensions. |
| R2-17b | Due "Step 4c (shop drawings)". No plan step produces shop drawings, and 4c holds no drawing or sketch work. | Detail 4c (l.510): params, ASSEMBLY.md, tests and pytest. The block-out sheet places shop drawings "later" with no step. |
| R2-18b | "drawn with the nut model", due Step 4c. No step builds a nut model. | Detail 4c, as above. Step 7 (upper-assembly CAD) is "scoped at the week-close gate". |
| R2-18c | "nut housing model", due Step 4c. Same failure as R2-18b. | as R2-18b |

Format only, no failure: the R2-17e Owner cell reads "Step 4c (The Engineer: ...)", which puts a step in the owner cell. The owner is The Engineer.

The other checklist items pass on the rows read. Pick rows cite the revision and the Design Note. Rows with a blank revision (R2-15d, R2-15e, R2-16c to f, l, n) are undrawn or status rows and say so. Quinn rows name the batch item and the ASSUMED value (section 4).

## 2 Spot-checks (record value against accepted record, all MEASURED)

Scripts: `open2\e1y\spot.py`, `spot2.py`; logs spot.log, spot2.log.

| # | Record value (row) | Accepted record, key | Record field value | Agree |
|---|---|---|---|---|
| 1 | S3-2 least 5.826 (R2-2, R2-6) | s3_checks_r14 checks[S3-2].measured | 5.826 | yes |
| 2 | margins 11.77, 10.45, 8.59, 5.83, 7.76; K 1.0 static lateral 2.85 (R2-6) | s3_checks_r14 reported_drawn.items.pcr_margin | same | yes |
| 3 | F_stall 409.44 per screw, 1228.32 / 999.98 total (R2-1, R2-9) | s3 f_stall | same | yes |
| 4 | 3 F_stall + W 2037.72 / 1809.39 N (R2-10, R2-11, R2-13) | s3 wob_max; s4_checks_r8 kept_axial | same | yes |
| 5 | capture lift 0.547 N m, 91.1 percent; rapid 0.395 / 0.486, 66 / 81 percent (R2-7a, R2-8) | s3 lift_pullout | same | yes |
| 6 | retract 369.80 N, 0.542 / 0.666 N m, mu limit 0.174, freed 418.91 / 190.58 N (R2-9, R2-16i) | s3 retract_limit | same | yes |
| 7 | race 1692.80 / 1464.47 N, ring-side 47.35 kg (R2-5) | s6_checks_r7 s6_race_fault | same | yes |
| 8 | W 82.508 kg, 809.41 N, 269.80 per screw | s6 s6_W; s1_mass_report_r16 load.W_kg 82.5082 | same | yes |
| 9 | hexapod 24.95 against 22.5; residual 229.13 N/um (R2-14) | s6 checks[S6-12] | same | yes |
| 10 | foot bolt T_max a, b 904.8 N; c 690.4 N against 1755 N (R2-10) | s6 checks[S6-13].reason | same; Mx a 249.67, c 129.06 / My 185.36 N m | yes |
| 11 | enable trip s 284.00 (R2-1, R2-11) | s6 checks[S6-14].reason | same | yes |
| 12 | lift-off 5.28 against 5 (R2-14) | s6 checks[S6-15] | same | yes |
| 13 | S6-8 0.2632 against 0.30 (R2-4) | s6 checks[S6-8] | same | yes |
| 14 | NEMA 23 0.590 against 0.556 N m (R2-7a) | s6 s6_iris_torque | same | yes |
| 15 | pad azimuths 4, 176, 296 (R2-10) | s6 keys_read descent.pad_theta | [4, 176, 296] | yes |
| 16 | block 56 x 42 (R2-2) | s3 keys_read jackscrew.anchor_block_length / width | 56 / 42 | yes |
| 17 | nut mass 0.14 kg (R2-17d) | s3 keys_read jackscrew.nut_mass | 0.14 | yes |
| 18 | stall torque up 0.6 N m (R2-1) | s3 keys_read liftmotor.stall_torque_up | 0.6 | yes |
| 19 | guard 0.80, camera 0.15, hood r 348.33 (R2-15a, c, f) | s6 keys_read guard.mass, camera.mass, hood.r_out | 0.8, 0.15, 348.33 | yes |
| 20 | pin lug 0.42, fixed 0.57 kg (R2-11) | s6 keys_read park_pin.lug_mass, fixed_mass | 0.42, 0.57 | yes |
| 21 | end fittings 5.546, cheeks 0.865 kg (R2-14) | s6 keys_read hanger.end_fitting_mass, top_node_mass | same | yes |
| 22 | pad coplanarity 0.05 mm (R2-10) | s1_checks_r16 keys_read descent.pad_coplanar_tol | 0.05 | yes |
| 23 | tip force at the COM 430 to 679 N, frame top 256 to 278 N (R2-12, R2-16k) | s1_mass_report_r16 *.tip_force_* | 429.81 to 678.86; 255.50 to 277.68 | yes |
| 24 | carrier annulus 12.91 MPa (R2-13) | s4_checks_r8 seat_bearing | 12.91 | yes |

DERIVED re-checks: DV-18 0.581 x 1692.80 / 997.7 = 0.9858; headroom 997.7 / 0.581 - 1692.80 = 24.41 N, 2.49 kg. DV-20: 1755 / 904.8 = 1.94, 1755 / 690.4 = 2.54. All agree.

## 3 The four Step 4c carries

The plan places 1.6 (S5), Step 3, 4a, 4b, Step 5 and Quinn's review ahead of 4c (Execution order, l.141). The block-out cut list (rows 1 to 9: columns, stubs, tie ring, foot plates, base plate, struts) is not touched by any of the four carries. Anchor blocks, the stabilizer ring and the carriers sit on the hold list, and their release triggers come before 4c.

| Carry | Right home? | What earlier depends on it |
|---|---|---|
| R2-17b, LF1.3-12 | **No.** | This is a fit check, not a drawing note: the cover bore and the locknut OD against the catalogue shoulders d1, D1 of the back-to-back pair. Cover on the outer race only and locknut on the inner race only both hold only if the inner ring edge is at r 8 or less and the outer ring edge at r 9 or more (step1.3_loftsman_recheck_r2.md l.167 to 172). The faces are now on the 56 x 42 block. The hold list releases "lift motor mounts, anchor and top-guide blocks" on "Sean: motor model", which is due Step 3 (Design Note 51 (D2)). The check must close before that release: Step 3, with R2-2 named. |
| R2-17e, S6 detail T nut-housing top and path arrows | **Yes, if 4c gets a sketch pass.** | Nothing cut or drawn earlier: these are presentation items on S6. 4c as written has no S6 revision (FIX 2). |
| R2-17f, KRE32 `stabilizer.stud_d` 12 | **No.** Due at the stabilizer-ring and carrier release, 4c at the latest. | stud_d sets the hole through the roller carrier at stud_r 92.2. The radial wall to the carrier inner edge r 82 is 92.2 - 6 - 82 = 4.2 mm (DERIVED, carrier radial, overlay keys ASSUMED). On an eccentric stud the sheet must say which diameter passes the carrier, the thread or the eccentric collar; a larger diameter thins that wall. The hold list releases "ring, stabilizer ring, ... " on "Quinn's replies", which can arrive at Step 3 (batches 5 and 6 sent at the gate, Design Note 51 (D1)). The Designer can do the sheet lookup at Step 3. |
| R2-18a, S6 half (torque link collet / receiver certifier "Step 2 bolt / key row", s6_spec.yaml l.3751) | **Yes for the S6 edit, if 4c gets a sketch pass. The text change also goes on the 4a list.** | Nothing is cut: the collet is a kept printed part. R2-16j writes the S6-3 route through the collet into `icd.torque_reaction`. The 4a Systems Engineer reads S6-3 (Context Map l.562), and Quinn reviews the 4a/4b list before 4c. Without a list entry the reviewed list quotes a link certified by a row label. |

R2-18b and R2-18c (the same 4c home with no nut model) are in section 1.

## 4 System read

1. **R2-16g contradicts R2-10, R2-16o, S6-13 and Design Note 47 addendum (d).** R2-16g writes `icd.column_foot_moment` from the all-three-pads case (DV-10: 82.3 N m at W 74.22 kg, "offset ASSUMED at the one-pad geometry until the azimuths are set"). The feet are designed and gated at the one-pad bound: S6-13 gives Mx 249.67 / My 50.95 N m (a, b) and 129.06 / 185.36 N m (c) (MEASURED), and every capture lands at full current (47 addendum (d)). The ICD would carry about one third of the moment the feet are rated to.
2. **R2-16a and R2-16d are stale.** They read "at the azimuths set at 2.R ... value set at 2.R" and "per-pad rating set at 2.R". The azimuths are 4, 176, 296 (MEASURED). The per-pad band is F_stall + W / 3 = 409.44 + 269.80 = 679.24 N (DERIVED) to 3 F_stall + W = 2037.72 N (MEASURED). "Each rated to the stall-down fault" has no rating source for the pad, post, arm and cleat: S6-13 rates the foot bolts and nut lip, and S6 landing chains assert closure only. This is the class of E1 Correction 2 (rows outside the edit list kept pre-2.R text).
3. **Step 4c is not designed as an interface to the sketches.** 4c edits keys that accepted specs read (`upper.metal_stop` in S1, S2, S6; record 3.1 last row, "S1, S2, S6 re-run at 4c"; overlay promotions change origin). `--stale` will then flag those records, and detail 4 has no step, owner (Designer, Loftsman) or gate (M1, M2) for that. The Step 2 carries assume a sketch pass exists there.
4. **Step 3 can re-defer Sean's inputs without a stop.** R2-6a, R2-7a, R2-8, R2-9 and R2-16i are due Step 3 (Design Note 51 (D2)), but Q3-1 passes an OWNED row. The motor model decides whether the 0.6 N m class holds: on 0.45 N m the capture lift needs 121.6 percent (DV-19). It moves `liftmotor.*` keys on the 4a list and releases the anchor blocks and motor mounts. Moving it past Step 3 is a re-decision of D2 and belongs to Sean at the Step 3 gate.
5. **Manufacturability (Design Note 51 (D3)).** No row contradicts D3. The Step 4a candidates (R2-11 lead-only hold, R2-15a lid-only or switchless guard) are owned and due. The welded seat and pinned joints are recorded "not taken" (R2-14). R2-14 section 4 says pinned joints "can return" if 22.5 relaxes; that is stated as a consequence of Quinn's answer, not a pick, and needs a Sean ruling to act on. Two coherence notes, NOTE 1 and NOTE 2.
6. Rows checked with no conflict: R2-1 against R2-11 (pin latched out at re-home, in after), R2-1 against R2-15a (three interlocks as inputs), R2-9 against R2-16i (band, mu limit, no core on retract), R2-5 against R2-14 (race 0.986 at 82.51 kg; the 48.3 x 5 option at 1.011 declined), R2-10 against R2-16o (feet text identical), and R2-16h (0.953 chain unchanged, DV-17).

NOTE 1. The park-pin block is welded to member a (R2-11), which makes it a frame weldment. The block-out hold list puts "park pin" under Quinn's replies with the ring parts and does not name the member-a block. If the columns are finished before 4a rules on the lead-only hold, the block is either welded and then dead, or added later to a finished column. The hold list owner should name the block as held until 4a.
NOTE 2. Race headroom is 2.49 kg of ring-side mass (DV-18). The D3 candidates remove ring mass (guard 0.80 kg and lug 0.42 kg in W, MEASURED keys). Any 4a substitute mounted on the ring (enable lamp, lid) counts against the 2.49 kg.
NOTE 3. The R2-11 4a review waits on B6-6 (section 4). If Quinn has not answered by 4a, 4b approves the R2-16b status with the review open. Sean decides at 4b.
NOTE 4. Detail 2 X2-1 (l.474) still reads "stall up at the 0.45 N m homing cap"; the script and record use T 0.6 (D13 (ii)). Historical plan text; no change requested.

## 5 FIX list

1. **R2-17b home.** Options cell: "drawing note" becomes "cover bore and locknut OD against the catalogue d1, D1 of the anchor pair (R2-2)". Due Step 3, before the hold-list release of the anchor blocks on the motor model. Owner The Designer (catalogue), Loftsman re-measure on the 56 x 42 block. Drop "(shop drawings)". Basis: section 3 row 1; Design Note 51 (D2); block-out hold list.
2. **4c sketch pass.** Add the pass to detail 4c (gameplan item 1). R2-17e, the S6 half of R2-18a and the S1, S2, S6 re-runs forced by the 4c key edits ride on it. Basis: section 4 item 3; record 3.1.
3. **R2-17f due.** Due "before the hold-list release of the stabilizer ring and roller carriers (Quinn's replies), Step 4c at the latest". The Choice names the diameter that passes the carrier (thread or eccentric collar). Basis: section 3 row 3.
4. **R2-18a on the 4a list.** Owner cell gains "(Step 4 list)", so the certifier change to the key rating (146 N, 8.0 MPa, SF about 6, DERIVED on ASSUMED material) is in the list Quinn reviews before R2-16j lands. Basis: section 3 row 4.
5. **R2-16g basis.** Restate to the one-pad foot moments of S6-13 at the drawn azimuths (a, b Mx 249.67, My 50.95 N m; c Mx 129.06, My 185.36 N m), keeping DV-10 as the all-bearing reading. Delete "until the azimuths are set". Basis: section 4 item 1.
6. **R2-16a, R2-16d text.** Insert azimuths 4, 176, 296 and the band 679.24 to 2037.72 N. Either name the check that rates the pad, post, arm and cleat, or record the rating as open with an owner and step. Basis: section 4 item 2.
7. **R2-14 strut test.** Name an owner and a step for "the Step 4 strut-and-joint test" (Sean at the gate). Until named, R2-14 carries it as an open item with that due. Basis: section 1 row R2-14; block-out hold list.
8. **Step 3 due rows close ANSWERED.** Add to detail 3 (gameplan item 2). Basis: section 4 item 4; Design Note 51 (D2).

Items 1, 3 to 7 are record edits for The Engineer (one pass, step2_check.py after). Items 2 and 8 are gameplan lines below. R2-18b and R2-18c (nut model, no step): Sean names the step at the gate (section 1).

## Gameplan lines to change

1. Detail 4, after the 4c line (l.510). Insert after:
```
4c. Execution after Quinn's review: edit `params.yaml` first
```
New:
```
4c sketch pass (Step 2 close carries; Systems Engineer step2_systems_engineer_close_record.md FIX 2): after the params edit run `check_sketch.py --stale`; each record a changed key makes stale (at least S1, S2 and S6 on `upper.metal_stop`, Step 2 record section 3.1) is re-run or revised with The Designer and The Loftsman through M1 and M2, folding the Step 2 carries R2-17e (S6 detail T nut-housing top, path arrows) and R2-18a (S6 torque link collet|receiver certifier to the key rating), and R2-17b and R2-17f if not closed earlier; R2-18b and R2-18c (nut and nut-housing model) take the step Sean names at the Step 2 gate.
```

2. Detail 3, after the Red-first line (l.494). Insert after:
```
Red-first: run on the current Open Questions table, which has open rows; record the failures.
```
New:
```
Rows whose due point is Step 3 itself (Q8, DN23-a and Step 2 rows R2-6a, R2-7a, R2-8, R2-9, R2-16i, Design Note 51 (D2)) close ANSWERED at Step 3; an OWNED status with a later due is a Sean ruling at the Step 3 gate (Systems Engineer step2_systems_engineer_close_record.md FIX 8).
```

## 6 Re-check (commit 5545227)

Read: the live record `step2_lift_decision.md` rows R2-14, R2-16a, R2-16d, R2-16g, R2-17b, R2-17f, R2-18a, R2-18b, R2-18c and DV-21, DV-22; `step2_engineer_close_record.md` section 5; gameplan l.495 (detail 3) and l.512 (detail 4c). The Engineer's step2_check.py run after the pass reads X2-1, X2-2, X2-4, X2-5 and X2-6 pass, X2-3 deferred, rowcheck 51 rows with 0 failures (DECLARED, their section 5.2). No values were re-measured: the fix pass changed text only, and the new numbers equal section 2 of this file (679.24 = 409.44 + 269.80 DERIVED; 2037.72, Mx and My MEASURED S6-13; 4.2 DERIVED).

| FIX | Status | Reason |
|---|---|---|
| 1 R2-17b | CLOSED | The Options cell is now the fit check. The Choice states the r 8 / r 9 condition on the 56 x 42 block. Owner The Designer and The Loftsman; due "Step 3 (before the anchor-block release on the motor model)". "(shop drawings)" is gone. |
| 2 4c sketch pass | CLOSED, one consequence (6.1) | Inserted at l.512 as filed. |
| 3 R2-17f | CLOSED | The Choice names thread or eccentric collar against the 4.2 mm wall (DV-21). Due at the stabilizer-ring and carrier release, 4c at the latest. |
| 4 R2-18a | CLOSED | Owner "(Step 4 list: S6 torque link certifier to the key rating)"; due Step 4a (list), then the next S6 revision, 4c at the latest. |
| 5 R2-16g | CLOSED | Rewritten at the one-pad bound: a and b Mx 249.67, My 50.95 N m; c Mx 129.06, My 185.36 N m (S6-13, S6 r7). DV-10 is reported beside it. "Until the azimuths are set" is deleted. It agrees with R2-10 and R2-16o. |
| 6 R2-16a, R2-16d | CLOSED | Theta 4, 176, 296; band 679.24 to 2037.72 N (DV-22). The pad, post, arm and cleat rating is recorded as open, owned on the Step 4 list, due 4a. The quoted status text still says "each rated to the stall-down fault"; that is the proposed final wording, and the open rating sits next to it in the same cell. |
| 7 R2-14 | CLOSED for the record. Open with Sean. | The strut test is recorded as having no plan step. Owner Sean, due "Step 2 gate (Sean names the step)". The gate is a plan point; the step itself is Sean's ruling. |
| 8 Step 3 due rows | CLOSED | Inserted at l.495 as filed. |
| R2-18b, R2-18c (ruling) | Acceptable | Due "Step 4c sketch pass (nut model step: Sean names it at the Step 2 gate)". It matches the 4c insert text. |

### 6.1 Defect introduced by the pass (mechanical)

The 4c sketch pass (l.512) names The Designer and The Loftsman, M1 and M2. The Steps table row 4c (l.137) lists The Engineer, The Software Engineer and Sean only. The Context Map has no 4c row for The Designer or The Loftsman. Two parts of the plan now disagree on who runs 4c. The orchestrator can apply gameplan item 3 below as a mechanical edit; it needs no raiser re-check.

No other new defect. The section 4 R2-16 line already names B6-5 for R2-16a and d to g, which matches the new Quinn cells. The R2-16o text "foot moment per R2-16g" now points to the one-pad moments.

### 6.2 Gameplan lines to change (re-check)

3. Steps table, row 4c (l.137).
Old:
```
| The Engineer (params change, test run), The Software Engineer (audit, signs), Sean (step close) | Audit checks A4-1 to A4-4; pytest before and after | Not started |
```
New:
```
| The Engineer (params change, test run), The Software Engineer (audit, signs), The Designer and The Loftsman (4c sketch pass, M1), Sean (step close; M2 on the sketch pass) | Audit checks A4-1 to A4-4; pytest before and after; `check_sketch.py --stale` clean after the sketch pass | Not started |
```

**Final verdict: PASS.** FIX 1 to 8 are closed. Item 3 is a mechanical plan edit. Open with Sean at the gate: the R2-14 strut-test step and the R2-18b and R2-18c nut-model step.
