## Corrections to the brief

1. **step2_check.py could not read a frozen set.** `Sketches.latest_accepted` skipped every record with `superseded_by` set, so after the marks all six checks went red (X2-1, X2-2, X2-4 "no accepted S3", X2-3 "no accepted S6", X2-5 chain checks, X2-6 `*.tip_force_*` no longer resolving on the marked mass report; logs/step2_red_after_freeze.log, MEASURED). The plan expected only X2-3 and X2-5 to change. A frozen-set branch was added (section 5).
2. **R2-17e, g, i, j.** The brief says "the rest kept"; the plan's impact table (section 1) retires them with the freeze (Decision 2). They are RETIRED, Design Note 55 (2): with no further 2D revision there is no drawing to carry the NOTEs, literals or `--stale` blind-spot fix. R2-18d keeps its old retirement (KEPT, Design Note 34).
3. **s1_mass_report_r16.json has no `accepted` or `superseded_by` field** (side file of S1 r16). It takes `superseded_by` in the same form as the five records.
4. **Q3-1 lives in step82_check.py D82-3.** Steps row 8.2 names step3_check.py Q3-1; `step3_check.py check_q31` stays `NotImplementedError`. One implementation, in the 8.2 script.
5. **D82-3 stays red on the live gameplan** (I do not edit it). It passes on the gameplan with the section 6 lines applied in memory (`--apply-lines`). It goes green on the live file when the orchestrator applies those lines.
6. **Detail 3 closes Q8, DN23-a and R2-6a, R2-7a, R2-8, R2-9, R2-16i ANSWERED at Step 3.** No lift-motor model is on file, so they cannot close ANSWERED at 8.2. They are OWNED with a Step 8.6 due. Under Detail 3 that is a Sean ruling at the 8.2 gate.

Tags: MEASURED (tool output or file field), DERIVED (arithmetic, premise stated), DECLARED (Sean or Quinn), ASSUMED (working value). Scratch: `D:/Unleashed Robotics/_scratch/cutjig/open4/e82/` (freeze.py, gp_items.py, logs/).

## 1 Freeze and --stale

Field: `superseded_by`. This is the field `check_sketch.py --accept` writes (l.2151 to 2152) and `stale_records` reads (l.1758: skip when not None). No new field. Value: `"Quinn 12.4 layout (Design Note 55 (2))"` (DECLARED, Design Note 55 (2)). Script freeze.py writes with `json.dumps(indent=1, default=str)` through `write_text`, the accept form. A diff against the pre-freeze copies shows one line changed per file: the added field (MEASURED).

| File (docs/sketches/) | superseded_by before | SHA-256 before / after (first 16) |
|---|---|---|
| s1_checks_r16.json | absent | be5e2916c73031c1 / 9a1a944cfe612cd6 |
| s1_mass_report_r16.json | absent (side file) | c24799713bc9ee70 / 3e052c056f74ce05 |
| s2_checks_r16.json | absent | 65b35b5cbd91de30 / 432c528e2a0adc9b |
| s3_checks_r14.json | absent | 0ae2e7610cc50785 / 05b0192d8496ff04 |
| s4_checks_r8.json | absent | ff351c31777c7da8 / 62980ce2d810dc70 |
| s6_checks_r7.json | absent | db61dbb107e8ed2f / 65bb64db8040f544 |

PNGs, summaries, specs and scripts are unchanged and stay in docs/sketches/ as history.

`--stale` before (logs/stale_before.log, MEASURED, exit 0):
```
checked sketches/s1_checks_r16.json
checked sketches/s2_checks_r16.json
checked sketches/s3_checks_r14.json
checked sketches/s4_checks_r8.json
checked sketches/s6_checks_r7.json
--stale: 5 record(s) checked, 0 difference(s)
--stale deps: 5 record(s), 0 exempt, 0 difference(s)
X1 pass: 137 shared row(s) compared on place, z_rule, plan_poly; skipped 5 ...
```
`--stale` after (logs/stale_after.log and stale_final.log, MEASURED, exit 0):
```
--stale: 0 record(s) checked, 0 difference(s)
--stale deps: 0 record(s), 0 exempt, 0 difference(s)
X1 pass: 137 shared row(s) compared on place, z_rule, plan_poly; skipped 5 ...
```
0 accepted live records, no error. `check_sketch.py` is not edited. X1 still lints the specs, which are unchanged.

S5: r2 retires unaccepted. docs/sketches/wip/s5_checks_r0.json, r1, r2 all carry `accepted: false` (MEASURED). No s5_checks_* file exists under docs/sketches/ (MEASURED). The wip/ files are left as run output and nothing is marked. Its allocation logic S5-1 to S5-3 is reused at 8.7 (Design Note 55 (2)).

Consequence: `--stale` no longer guards anything in docs/sketches/. Each 8.x check (blockout_check.py, the 8.3 audit, the 8.4 suite) carries the step (i) rule for its own outputs (R2-17c, section 6).

## 2 step82_check red-first

`research/sean/cr_scratch/step82_check.py`, written before section 6 and before any Open Questions line:
- D82-1 dispositions. Every section 1 row has exactly one section 6 row: KEPT, REPLACED (12.3 or 12.4 plus a Quinn key resolving in proposed_overlay_12.3.yaml or proposed_overlay_12.4.yaml, or a research/quinn/ file with a quoted string found in it), MOVED (owner plus Step 8.1 to 8.8) or RETIRED (a Design Note present in the gameplan). A KEPT row with an owner needs a Step 8.x due. No Step column names Step 3, 4a, 4b, 4c, 5, 6 or 7.
- D82-2 restated values. The script reads the accepted/restated pairs at run time from step8.2_engineer_w_restatement.md section 2 (37 pairs, MEASURED; identities and bare integers dropped, plus W 82.51 to 63.67 and the ruled 2037.73). Rounding aliases count: 82.508 cites 82.51, and 5.826 cites 5.83. Every section 1 or section 4 row citing an accepted value needs the restated value in its section 6 row. Inside section 6, a cell citing an accepted value carries the restated one.
- D82-3 Q3-1 with a Step 8 due. Every Open Questions row is either ANSWERED (a date plus `source: <path> "<text>"`, the text found in the file; gameplan sources are searched with the Open Questions section removed, so a row cannot cite itself) or OWNED (owner named, Step 8.1 to 8.8 due).

Red on the current files (logs/step82_red.log, step82_red.json, MEASURED), exit 1:

| Check | Issues | Content |
|---|---|---|
| D82-1 | 52 | section 6 absent; 51 rows without a disposition |
| D82-2 | 63 | 62 citations of accepted values in 15 rows (R2-1, 2, 5, 6, 7, 7a, 8, 9, 10, 11, 13, 16a, 16d, 16g, 16i) with no restated value beside them |
| D82-3 | 32 | 10 rows ANSWERED without a resolvable source; 22 rows neither ANSWERED nor OWNED (Partly answered, Closed, Open, Ruled, Recorded) |

Controls (in memory, no file written): 12 of 12 match (Z for each check; B: row dropped, MOVED without step, planted Quinn key, planted Design Note 99, restated value removed, old value alone, blank owner, source text absent, Step 3 due).

## 3 Section 6 summary

step2_lift_decision.md section 6 "12.4 dispositions" was appended. Sections 1 to 5 are unchanged, and section 6 governs. Section 6.1 is the row table, 6.2 the restated numbers.

| Disposition | Count | Rows |
|---|---|---|
| KEPT | 18 | R2-1, 3, 5, 6, 6a, 7, 7a, 8, 9, 15b to f, 17c, 17d, 17h, 18d |
| REPLACED | 4 | R2-4 (`guide.type`, `guide.rail_face`, `guide.lift_block_count`), R2-12 (`base.footprint_tip_edge`, `base.plywood`), R2-14 (`link.form`, `stabilizer.mass`), R2-15a (placeholders.md `gear_guard_1`; Design Note 55 (8)) |
| MOVED | 24 | to 8.3: R2-16a to o (The Engineer, Sean approves); to 8.5: R2-13, 18a, 18b; to 8.6: R2-2, 10, 17a, 17b, 17f, 18c |
| RETIRED | 5 | R2-11 (Design Note 55 (7)); R2-17e, g, i, j (Design Note 55 (2)) |

Kept rows with open items moved off Step 3: R2-6a, 7a, 8, 9, 17d to Sean at 8.6; R2-17h to 8.7; R2-5 to Quinn at the 8.8 push; R2-15e hook height to 8.3.

Restated numbers (DERIVED, step8.2_engineer_w_restatement.md section 2): W 82.51 to 63.67 kg. N5 2037.72 to 1852.90 N. Race ratio 0.986 to 0.878. Rapid threshold 0.486 to 0.375 N m. Retract band 0.542 to 0.6 becomes 0.452 to 0.6 N m. Full current frees 300 N up to mu 0.174 to 0.222. S3-2 least margin 5.83 to 6.57. Flips: on a 0.45 N m class the capture lift moves from 121.6 to 96.9 percent of holding (marginal, flips back above W 66.05 kg), and R2-9 can now free 300 N at mu 0.20. No race flip.

Tie box: at r 326 it is 19.46 kg (DERIVED, step8.1_engineer_blockout.md Correction 3) against the 16.85 key (ASSUMED). It is fixed mass, outside W: s1_mass_report_r16.json `load.items` "box tie ring" 16.85 carries no W tag (MEASURED). W is unchanged; jig mass rises 2.61 kg, all on the foot-preload side.

## 4 Open Questions

The Old/New lines are in section 6, items 1 to 33. Status after them: 19 ANSWERED, 13 OWNED (MEASURED, D82-3 on the applied copy).

| Row | New status | Owner | Due |
|---|---|---|---|
| Q1 | ANSWERED 2026-12-07: travel 625, capture 500 (Quinn fixed) | Quinn | keys at 8.3 |
| Q2 | OWNED: cutter OD, bore ceiling | Quinn (Sean asks with batch 7) | 8.5 |
| Q3 | ANSWERED 2026-11-29 | Quinn | |
| Q4 | ANSWERED 2026-11-27: advance D | Sean | slice arithmetic at 8.5 |
| Q5 | OWNED: collet length (3 to 4 x 32 per Quinn) | Sean | 8.5 |
| Q6 | ANSWERED 2026-11-27: cast-on liner | Sean | re-check at 8.5 |
| Q7 | ANSWERED 2026-11-24: three jack screws | Quinn | |
| Q8 | OWNED: lift motor model and curve | Sean | 8.6 (Sean ruling, Correction 6) |
| Q9 | ANSWERED 2026-12-07: 0.5 m cores (775 and 1025 strokes exceed travel 625, DERIVED) | Quinn | |
| Q10 | ANSWERED 2026-11-27: 100 mm core on carrier | Sean | re-check at 8.5 |
| Q11 | OWNED | Sean | 8.3 |
| DN23-a | OWNED: model and curve | Sean | 8.6 |
| DN23-b to e | ANSWERED 2026-11-29 (handoff H9, H11, H1/H3, H10) | Quinn | |
| N1 | ANSWERED 2026-11-29: 840.5 above the tip | Quinn; Sean outline | 8.6 |
| N2 | ANSWERED 2026-12-07: inboard rails (Quinn fixed) | Quinn; Sean brackets | 8.6 |
| N3 | OWNED: lit_review flag | Sean | 8.4 |
| N4 | ANSWERED 2026-11-29: no drill-to-ring bearing | Quinn | |
| N5 | OWNED: stand rated to N5 1852.90 N | Sean | 8.5 |
| N6 | OWNED: core removal | Quinn (answer); Sean (operating sequence) | 8.7 |
| N7 | ANSWERED 2026-12-07: three pads; lead-only hold with lamp | Sean | pads, lamp at 8.6 |
| N8, N9 | OWNED: B7-3 | Quinn | needed by 8.3 |
| N10 | ANSWERED 2026-12-07: datum A 81.05 on pads and plywood | Quinn | |
| N11 | ANSWERED 2026-12-07: retired with the 1 m class | Quinn | |
| N12 | ANSWERED 2026-11-29: 0 N | Quinn | |
| N13 | OWNED: core face radius | Quinn (batch 4) | needed by 8.5 |
| N14 | OWNED: cutter joint | Quinn (batch 4) | 8.8 (record only) |
| N15 | OWNED: iris and cutter envelope | Quinn (batch 4) | needed by 8.5 |
| N16 | ANSWERED 2026-12-01: S3 table governs; 933 N lies below the T 0.6 band 999.98 to 1228.32 N | Quinn | |

Every row has a Step 8 owner or due. Seven OWNED rows wait on Quinn (Q2, N6, N8, N9, N13, N14, N15). Their due is the Sean step that needs the answer, and Quinn has not accepted any date. N14 is nominal: no Sean part in 8.1 to 8.7 reads it. Batch 4 delivery is not confirmed in the gameplan, and batch 7 is held for Sean to send.

## 5 Runs

Environment: TMP and TEMP set to D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No `--controls` of check_sketch.py. Logs in `D:/Unleashed Robotics/_scratch/cutjig/open4/e82/logs/`.

| Run | Result (MEASURED) |
|---|---|
| step82_check.py, current files before section 6 | exit 1; D82-1 52, D82-2 63, D82-3 32 issues |
| step82_check.py, after section 6, live gameplan | exit 1; D82-1 pass (KEPT 18, REPLACED 4, MOVED 24, RETIRED 5), D82-2 pass (37 pairs, 62 citations), D82-3 32 issues (waits on the gameplan lines) |
| step82_check.py --apply-lines step8.2_engineer_freeze.md (35 items) | exit 0; D82-1, D82-2, D82-3 (19 ANSWERED, 13 OWNED), APPLY pass (every Old once) |
| step82_check.py --controls --apply-lines | 12 / 12 match |
| step2_check.py before the freeze | exit 0; X2-3 deferred, the rest pass |
| step2_check.py after the freeze, before the edit | exit 1; all six red (Correction 1) |
| step2_check.py after the edit (logs/step2_final.log) | exit 0; X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 retired; 30.2 s |
| step2_check.py on a copy with s4_checks_r8 un-marked (B, logs/step2_frozen_B.log) | X2-5 fail: not_frozen, live_record, `--stale` 1 record (branches X2-5g, h, i fire) |
| check_sketch.py --stale, final | exit 0; 0 records, 0 differences, deps 0, X1 pass |

step2_check.py edit (research/sean/cr_scratch/step2_check.py; pre-edit copy at e82/step2_check_before.py): `FROZEN_MARK` and `is_frozen`; `latest_accepted` falls back to the latest record frozen at 8.2 when a sketch has no live record; X2-3 branch X2-3f; X2-5 frozen branch `x2_5_frozen`; the `*` path step in X2-6 skips `superseded_by`; exit code accepts `retired`.

X2 checks that no longer apply to the frozen set:
- **X2-3 retired.** It tied R2-4's members (rail_c, carriage_c, ring_ear_c) to the S6 spec and the S6-3 links, with an S5 allocation branch. R2-4 is REPLACED by the 12.4 rails and the ears are deleted, so the members are history, and S5 retired unaccepted.
- **X2-5 changed meaning.** Its live branch (stale keys on cited revisions) has nothing to read once `--stale` checks 0 records. The frozen branch instead asserts that every cited revision carries the freeze mark, that no sketch has a live record, and that `--stale` checks 0 records with exit 0.
- X2-1, X2-2, X2-4 and X2-6 pass on the frozen records as history: the Tr14x3 and S3-2 margins, the sync method, the motor roles, and the cited values against their recorded fields.

`step2_check.py --controls` was not re-run. Its fixtures re-base onto the latest live revisions and plant into live records, which a frozen set does not have. Those controls certify the 2D set as it stood at the Step 2 close.

pytest: not run. No test reads docs/sketches records (grep for `_checks_r`, `mass_report_r` and `superseded` in tests/, MEASURED).

## 6 Gameplan lines to change

Items 1 to 33 are the Open Questions intro line and rows; item 34 is the Steps row 8.2 status; item 35 inserts a Progress Log line. Each Old occurs exactly once in the gameplan at this save point (APPLY pass, MEASURED). Item 34 and item 35 carry this spawn's counts; the Systems Engineer review and Sean's confirmation (Steps row 8.2 gate) are pending.

1. Open Questions, intro line.
Old:
```
Full text of Q1 to Q11 is in section 9 of `context/2026-11-24_cutjig_critical_path.md`. Step 3 brings every row to ANSWERED or OWNED.
```
New:
```
Full text of Q1 to Q11 is in section 9 of `context/2026-11-24_cutjig_critical_path.md`. Step 8.2 brought every row to ANSWERED or OWNED (Q3-1 with a Step 8.x due, research/sean/cr_scratch/step82_check.py D82-3); OWNED rows owed by Quinn carry the Sean step that needs the answer.
```

2. Open Questions, row Q1.
Old:
```
| Q1 | Travel | ANSWERED 2026-11-24: 650 mm | Quinn; S1 confirms on the drawing |
```
New:
```
| Q1 | Travel | ANSWERED 2026-12-07: travel 625 mm, capture 500 mm on the 12.4 layout, fixed by Quinn (source: `research/sean/gameplan.md` "Travel 625 mm, capture 500 mm"); the 650 of 2026-11-24 is superseded; `upper.travel_max` lands at 8.3 | Quinn (fixed); keys into params.yaml at Step 8.3 |
```

3. Open Questions, row Q2.
Old:
```
| Q2 | Drill length, mass, top-end hardware, cutter OD, bore ceiling | Partly answered 2026-11-29 (Quinn 12.1): drill 35.16 kg steel PSRU / 26.51 kg CF-PC; outer barrel 800 tip to cap (ASSUMED by Quinn); back cap 236 x 128.5; top end per research/quinn/step12.1_feasibility.md. Cutter OD and bore ceiling open | Quinn; S6 |
```
New:
```
| Q2 | Drill length, mass, top-end hardware, cutter OD, bore ceiling | OWNED: drill 35.16 kg steel PSRU / 26.51 kg CF-PC, outer barrel 800, back cap 236 x 128.5 answered 2026-11-29 (Quinn 12.1); cutter OD and bore ceiling open; they bound the collet and stand clearances | Quinn (answer; Sean asks with batch 7), needed by Step 8.5 |
```

4. Open Questions, row Q3.
Old:
```
| Q3 | What spins the drill | ANSWERED 2026-11-24: ring gear, three NEMA 23 pinions | Quinn; S6 details |
```
New:
```
| Q3 | What spins the drill | ANSWERED 2026-11-29: drill bevel 96 T driven by three NEMA 23 pinions (source: `research/sean/gameplan.md` "three NEMA 23 drill pinions"); unchanged at 12.4 | Quinn; S6 r7 (frozen) and the 12.4 model |
```

5. Open Questions, row Q4.
Old:
```
| Q4 | Push-pop advance | Closed 2026-11-27: advance D (relative advance by the lift) with the 160 mm carrier drawn; push-pop rejected (Design Notes 34; S4-r2 accepted, Design Notes 13) | Sean, S4 |
```
New:
```
| Q4 | Push-pop advance | ANSWERED 2026-11-27: advance D with the 160 mm carrier (source: `research/sean/gameplan.md` "Relative advance by the lift (the core stays on the stop"); push-pop rejected; slice arithmetic re-done on the longer collet at 8.5 | Sean; Step 8.5 (slice arithmetic) |
```

6. Open Questions, row Q5.
Old:
```
| Q5 | Collet length | Sean 2026-11-27: keep 32 mm (Delta 0, Design Notes 13 S4-r2); open to Quinn's batch 3 answer | Quinn and Sean, S4 |
```
New:
```
| Q5 | Collet length | OWNED: the 32 mm collet of 2026-11-27 is superseded by Quinn's 2026-12-07 receiver note (collets 3 to 4 times longer, about 96 to 128); length, segment count and taper set with the scripted collet generator | Sean, Step 8.5 |
```

7. Open Questions, row Q6.
Old:
```
| Q6 | Sacrificial collet or liner | Closed 2026-11-27: cast-on liner, OD core d + 5, gripped by the next-size collet (Design Notes 34; S4-r2 figure 2) | Sean, S4 |
```
New:
```
| Q6 | Sacrificial collet or liner | ANSWERED 2026-11-27: cast-on liner, OD core d + 5, gripped by the next-size collet (source: `research/sean/gameplan.md` "Liner sleeve OD = core d + 5"); re-checked on the longer collet at 8.5 | Sean; Step 8.5 (slice arithmetic) |
```

8. Open Questions, row Q7.
Old:
```
| Q7 | Lift | ANSWERED 2026-11-24: three jack screws | Quinn; detail in S3 and Step 2 |
```
New:
```
| Q7 | Lift | ANSWERED 2026-11-24: three jack screws; at 12.4 inboard of the rails (source: `research/sean/gameplan.md` "jack screws inboard of the rails") | Quinn (fixed) |
```

9. Open Questions, row Q8.
Old:
```
| Q8 | Manual or powered travel; feed control | Powered travel decided at S3 (three NEMA 17 on Tr12x3, one controller, three drivers, home switch per screw; Design Notes 31); screws Tr14x3 and lift motors NEMA 17 at about 0.6 N m holding with a 0.45 N m homing cap from Step 1.5 (Design Note 37 C2, addendum 1A, 2E); loaded lift speed about 7.5 mm/s pending a motor curve before Step 2. Feed control open: the cut case is retired (Design Note 37 A3); capture-lift torque 0.392 / 0.481 N m per screw (mu 0.15 / 0.20) against 0.6 N m holding, required pull-out 0.481 N m at 7.5 mm/s (S3 r12 lift_torque, lift_pullout, DERIVED), so lift speed, feed and pull-out go to Step 2 row R2-8. Ruled 2026-12-03 (Design Note 46 D4 A with the addendum (b); Step 2 R2-8): loaded lift 7.5 mm/s; the 25 mm/s rapid runs only with the ring unloaded until the 500 rpm pull-out is shown at 0.486 N m or more at W 82.51 kg (Design Note 47 addendum 4 (n); 0.437 N m at the STOP S2-A W 74.22 kg); feed during capture is the loaded descent; homing runs at full current (addendum (a)); the motor curve comes with the R2-7a model | Sean (R2-7a model and curve), Step 3 |
```
New:
```
| Q8 | Manual or powered travel; feed control | OWNED: powered travel, loaded lift 7.5 mm/s, rapid only unloaded, homing at full current ruled (Design Note 46 D4, addendum (a)); restated at W 63.67 kg: rapid threshold 0.375 N m, capture lift 0.436 N m at mu 0.20 (step8.2_engineer_w_restatement.md section 2); open: the lift motor model and pull-out curve (R2-7a, R2-8). Detail 3 closed this ANSWERED at Step 3; an OWNED status with a later due is Sean's ruling at the 8.2 gate | Sean (R2-7a model and curve), Step 8.6 |
```

10. Open Questions, row Q9.
Old:
```
| Q9 | Core lengths to support (selects lift stroke and screw length) | Open; S1 r4 reports per option: 0.5 m only and 0.5 + 0.75 m, stroke 775, L_min 885.00 (900 screw); plus 1 m, stroke 1025, L_min 1135.00 (buy 1140), highest point 2219.84 z_S | Quinn; batch 1. S1 draws the 0.75 m core only (Design Notes 22, 23) |
```
New:
```
| Q9 | Core lengths to support (selects lift stroke and screw length) | ANSWERED 2026-12-07: 0.5 m cores; the 12.4 layout fixes travel 625 and capture 500 (source: `research/sean/gameplan.md` "Travel 625 mm, capture 500 mm"); the 0.75 m class needed stroke 775 and the 1 m class 1025 (S1 r4), both above 625 (DERIVED) | Quinn (fixed) |
```

11. Open Questions, row Q10.
Old:
```
| Q10 | Short 100 x 100 mm cores | Closed 2026-11-27: 100 mm core on the 160 mm nylon carrier, gripped and exposed (S4-2; S4-r2 accepted) | Sean, S4 |
```
New:
```
| Q10 | Short 100 x 100 mm cores | ANSWERED 2026-11-27: 100 mm core on the 160 mm nylon carrier (source: `research/sean/gameplan.md` "a 160 mm nylon carrier drawn for short cores"); re-checked on the longer collet at 8.5 | Sean; Step 8.5 (slice arithmetic) |
```

12. Open Questions, row Q11.
Old:
```
| Q11 | Tests and params that become void | Open | Sean (contributor making the change), Step 8.3 |
```
New:
```
| Q11 | Tests and params that become void | OWNED: the 8.3 change list (12.3 and 12.4 keys into params.yaml, deleted parts VOID with reason, tests dispositioned, Detail 4 audit A4-1 to A4-4) | Sean (contributor making the change), Step 8.3 |
```

13. Open Questions, row DN23-a.
Old:
```
| DN23-a | NEMA 17 count on hand | Counts answered 2026-12-03 (Design Note 45 item 6): at least six NEMA 17 and three NEMA 23 on hand against the need of six (three lift, three iris) and three (drill), S3 r12 and S6 r5; model and pull-out curve not available (batch 2 B2-2 still reads 0.45 N m against the 0.6 N m class of Design Note 37 C2); 0.6 N m kept ASSUMED (Design Note 46 D3; Step 2 R2-7, R2-7a; on a 0.45 N m class the capture lift needs 110.7 percent of holding at the 2.R W 74.22 kg, DERIVED) | Sean (owns the motors; model and pull-out curve), Step 3 |
```
New:
```
| DN23-a | NEMA 17 count on hand | OWNED: counts answered 2026-12-03 (Design Note 45 item 6: at least six NEMA 17 and three NEMA 23); model and pull-out curve open (R2-7a). At W 63.67 kg the capture lift needs 72.7 percent of 0.6 N m and 96.9 percent of a 0.45 N m class (marginal) | Sean (owns the motors; model and curve), Step 8.6 |
```

14. Open Questions, row DN23-b.
Old:
```
| DN23-b | NEMA 23 gearbox ratio | ANSWERED 2026-11-29: no gearbox (handoff H9) | Quinn; S6 |
```
New:
```
| DN23-b | NEMA 23 gearbox ratio | ANSWERED 2026-11-29: no gearbox (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "no gearbox") | Quinn; S6 |
```

15. Open Questions, row DN23-c.
Old:
```
| DN23-c | Drill rpm and torque target | ANSWERED 2026-11-29: drill 30 rpm, NEMA 23 180 rpm; 10 N m at the core by the driver current cap 1.24 A (handoff H9, H11) | Quinn; S6 |
```
New:
```
| DN23-c | Drill rpm and torque target | ANSWERED 2026-11-29: drill 30 rpm, NEMA 23 180 rpm; 10 N m at the core by the driver current cap 1.24 A (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "drill 30 rpm") | Quinn; S6 |
```

16. Open Questions, row DN23-d.
Old:
```
| DN23-d | Ring gear size and source | ANSWERED 2026-11-29: bevels 96/16, module 3.5, OD 337.15, 6061-T6 machined and hard-anodized, pinions 4140 (handoff H1, H3; feasibility) | Quinn; S6 |
```
New:
```
| DN23-d | Ring gear size and source | ANSWERED 2026-11-29: bevels 96/16, module 3.5, OD 337.15 (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "96 T, module 3.5") | Quinn; S6 |
```

17. Open Questions, row DN23-e.
Old:
```
| DN23-e | Iris drive with three pinions (INSITU2 157-166, excerpted at `context/literature/INSITU2_text.md` line 7, via Quinn DN23) | ANSWERED 2026-11-29 to the output spider: iris bevel on a race, three NEMA 17 pinions, rod to the PSRU sun, ratio 6 (handoff H2, H5, H6, H10); the iris and the spider-to-inner-barrel joint belong to another developer (Notes from Quinn item 7) | Quinn; S6 callout |
```
New:
```
| DN23-e | Iris drive with three pinions (INSITU2 157-166, excerpted at `context/literature/INSITU2_text.md` line 7, via Quinn DN23) | ANSWERED 2026-11-29 to the output spider: iris bevel on a race, three NEMA 17 pinions, rod to the PSRU sun, ratio 6 (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "H10 iris drive"); the iris and the spider-to-inner-barrel joint belong to another developer | Quinn; S6 callout |
```

18. Open Questions, row N1.
Old:
```
| N1 | Ring position along the drill | ANSWERED 2026-11-25 for S1 (Design Notes 23, 24): 130 above the tip, ASSUMED. Moved 2026-11-29 by Quinn 12.1 configuration (A): ring underside 840.5 above the tip (handoff); drawn at 1.5 in S6 and S1 r11 to S4 r3 (step (i)) | Sean; 1.5 |
```
New:
```
| N1 | Ring position along the drill | ANSWERED 2026-11-29: ring underside 840.5 above the tip, configuration (A) (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "tip + 840.5"); the ring outline within r 235 at the rails is Sean's at 8.6 | Quinn (position); Sean (outline, Step 8.6) |
```

19. Open Questions, row N2.
Old:
```
| N2 | Ring guidance: anti-rotation, lateral guide, coaxiality carrier (R13); nut mounting rigid or floating | Picked at Step 1.5 (Design Note 37 B2, "Steel tube + tie plate", "Adopt box ring"; drawn in S6 r5, S1 r14, S2 r14, accepted 2026-12-02, Design Note 43): HGR15 rails on steel-tube columns 60 x 60 x 4, HGH15CA carriages on ring ears (anti-rotation and lateral guide; S6-3, S6-7; 12.17 N per carriage at arm 274.00), tops welded into the S355 box tie ring (S6-8 lateral term 0.263 against 0.30); coaxiality by the stabilizer ring and rollers (basis (a) 0.0498 against 0.047, reported). The Design Notes 27 guide rods are superseded. Nut mounting ANSWERED at the S3 M2 pass (Design Notes 31): floating brass flange nut on three shoulder screws (Tr14x3 since Design Note 37 2E). Consolidated in Step 2 row R2-4 (research/sean/cr_scratch/step2_lift_decision.md, 2026-12-03; X2-3 S6 branch pass on rail_c, carriage_c, ring_ear_c, S5 branch due at the 1.6 close) | Sean; Step 2 R2-4 (consolidated) |
```
New:
```
| N2 | Ring guidance: anti-rotation, lateral guide, coaxiality carrier (R13); nut mounting rigid or floating | ANSWERED 2026-12-07: HGR15 rails on the inboard face of each column, two runs per column, one HGH15CA per carriage, fixed by Quinn (source: `research/sean/gameplan.md` "HGR15 rails on the inboard face of each column"); nut floating on three shoulder screws (Design Note 31); Step 2 R2-4 REPLACED (step2_lift_decision.md section 6) | Quinn (fixed); Sean (brackets, Step 8.6) |
```

20. Open Questions, row N3.
Old:
```
| N3 | lit_review flag: does this phase carry technical claims that need primary sources? (`no` here, `yes` in Quinn's plan) | Open | Sean at the Step 0 gate (A.6.1) |
```
New:
```
| N3 | lit_review flag: does this phase carry technical claims that need primary sources? (`no` here, `yes` in Quinn's plan) | OWNED: lit_review flag for the detailed-design phase | Sean, Step 8.4 (work order states it) |
```

21. Open Questions, row N4.
Old:
```
| N4 | Drill-to-ring bearing: type (slewing ring, thrust pair, tube collar), source, ratings for radial load and axial load both ways | ANSWERED 2026-11-29: no drill-to-ring bearing under configuration (A) (Quinn R9): the drill mesh, stub shafts and bronze bushings carry the drill weight; the race carries the stall fault downward; lateral location by the stabilizer ring | Quinn; S6 draws it |
```
New:
```
| N4 | Drill-to-ring bearing: type (slewing ring, thrust pair, tube collar), source, ratings for radial load and axial load both ways | ANSWERED 2026-11-29: no drill-to-ring bearing under configuration (A) (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "Quinn's pick (R9)") | Quinn; S6 |
```

22. Open Questions, row N5.
Old:
```
| N5 | Kept base parts carry the cut reaction under the screw lift (Design Notes 16): accept, or name the rating check | Accepted provisionally by Sean 2026-12-03 (Design Note 46 D8), restated at each W with no rating check: 1956.38 N at 74.22 kg, 1974.37 N at 76.08, 2002.10 N at 78.88, 2037.73 N at W 82.51 kg (Design Note 47 addendum 4 (n); 2037.72 N on S3 r14 and S4 r8 kept_axial, MEASURED; Step 2 R2-13); batch 6 B6-10 (superseding B5-8) asks Quinn to confirm; batches 5 and 6 unsent at the Step 2 close. The cut case is retired (Quinn 12.1 R2a); the kept parts now see the lift stall-down fault 3 F_stall + W, 1699.68 to 1928.02 N (Tr14x3, T 0.6, W 71.32 kg; S3 r12 kept_axial), the loop asserted by S6-5 (S6 r5) | Quinn (confirmation, batch 6 B6-10), Step 3 |
```
New:
```
| N5 | Kept base parts carry the cut reaction under the screw lift (Design Notes 16): accept, or name the rating check | OWNED: base plate and receiver deleted at 12.3; the core load bears on the collet and the stand on the stand node (Quinn receiver note 2026-12-07); the stand is rated to N5 = 1852.90 N at W 63.67 kg (was 2037.73 N at 82.51; step8.2_engineer_w_restatement.md section 2); R2-13 MOVED to 8.5 | Sean (stand rating), Step 8.5 |
```

23. Open Questions, row N6.
Old:
```
| N6 | Removing the 500 mm captured core from the raised drill (tied to DN23-e) | Open | Quinn; batch 1 |
```
New:
```
| N6 | Removing the 500 mm captured core from the raised drill (tied to DN23-e) | OWNED: removing the 500 mm captured core from the raised drill; no answer from batch 1 | Quinn (answer); Sean (operating sequence in the assembly order), Step 8.7 |
```

24. Open Questions, row N7.
Old:
```
| N7 | Descent end (gate B5 metal stop kept or replaced by limits) and power-off hold | Ruled 2026-12-03 (Design Note 46 D5 B, D6 C; Step 2 R2-10, R2-11): three descent pads, one per column member, rated to the stall-down fault, drawn at 2.R (pads at theta 4, 176, 296, S6 landing chains; S1 r15, S2 r15, S6 r6, carried into r16 / r7); park pin with visible flag and a pin-in switch inhibiting up and down motion on the self-locking lead; `upper.metal_stop` and `upper.park_lock` REWRITE at 4c (R2-16a, b); Quinn consulted in batch 5 B5-2, B5-3. Power-off hold picked at the S3 M2 pass (Design Notes 31): self-locking lead, Tr14x3 since Design Note 37 addendum 2E (lambda 4.37 deg against phi_n 8.83 to 11.70 deg; back-drive efficiency -1.021 / -1.684, S3 r12 backdrive, DERIVED, friction ASSUMED; self-locking for mu above 0.0738); the hold state is not visible (operator-task row, Step 2: park pin flag or enable lamp, interlock on homing). S1, S2 and S6 draw three pads and the park pin since 2.R (accepted S1 r16, S2 r16, S6 r7) | Quinn consulted (batch 6 B6-5, B6-6, superseding B5-2, B5-3; unsent at the Step 2 close), Step 3 |
```
New:
```
| N7 | Descent end (gate B5 metal stop kept or replaced by limits) and power-off hold | ANSWERED 2026-12-07: three descent pads kept (Design Note 46 D5 B); power-off hold by the self-locking lead with an enable lamp, park pin dropped (source: `research/sean/gameplan.md` "(7) Power-off hold"); pad, post and arm rating at 8.6 on N5 1852.90 N | Sean; Step 8.6 (pads, lamp) |
```

25. Open Questions, row N8.
Old:
```
| N8 | ASSEMBLY.md authority: its source line and ICD freeze point at Quinn's cr_scratch file | Open | Quinn; batch 1; ruling before 4b |
```
New:
```
| N8 | ASSEMBLY.md authority: its source line and ICD freeze point at Quinn's cr_scratch file | OWNED: ASSEMBLY.md authority; asked again in batch 7 B7-3 (held for Sean to send); ASSEMBLY.md ICD rows wait on it | Quinn (batch 7 B7-3), needed by Step 8.3 |
```

26. Open Questions, row N9.
Old:
```
| N9 | test_P10_every_key_in_concept_icd_table_exists reads Quinn's cr_scratch file | Open | Quinn; batch 1; ruling before 4b |
```
New:
```
| N9 | test_P10_every_key_in_concept_icd_table_exists reads Quinn's cr_scratch file | OWNED: test_P10 source; asked again in batch 7 B7-3 (held for Sean to send) | Quinn (batch 7 B7-3), needed by Step 8.3 |
```

27. Open Questions, row N10.
Old:
```
| N10 | Shop-floor datum: base frame directly on the floor (datum A 60 mm above it) or on feet (Design Notes 17) | Open; S1 uses 60 mm ASSUMED | Quinn; batch 1 |
```
New:
```
| N10 | Shop-floor datum: base frame directly on the floor (datum A 60 mm above it) or on feet (Design Notes 17) | ANSWERED 2026-12-07: the star stands on floor pads on a loose 3/4 in plywood sheet; datum A 81.05 above the floor (source: `research/quinn/sketch3d/proposed_overlay_12.4.yaml` "the base stands on the floor pads on the plywood"); `jig.datum_a_above_floor` lands at 8.3 | Quinn (fixed) |
```

28. Open Questions, row N11.
Old:
```
| N11 | 1 m core class: clearance c between the start tip and the 1 m core top (stop 392.50 + c, start 1042.50 + c z_A, capture 650 − c; Design Notes 23) | Open; S1 reports it as an expression | Sean |
```
New:
```
| N11 | 1 m core class: clearance c between the start tip and the 1 m core top (stop 392.50 + c, start 1042.50 + c z_A, capture 650 − c; Design Notes 23) | ANSWERED 2026-12-07: retired with the 1 m core class; travel 625 does not reach the 1025 stroke (source: `research/sean/gameplan.md` "Travel 625 mm, capture 500 mm") | Quinn (fixed) |
```

29. Open Questions, row N12.
Old:
```
| N12 | NEMA 23 shaft rating under pinion load (pinions ride on the motor shafts with no separate bushing; Design Notes 23) | ANSWERED 2026-11-29: shaft load 0 N under configuration (A) (stub shafts in bronze bushings, jaw couplings; handoff (A) column) | Quinn; S6 |
```
New:
```
| N12 | NEMA 23 shaft rating under pinion load (pinions ride on the motor shafts with no separate bushing; Design Notes 23) | ANSWERED 2026-11-29: shaft load 0 N under configuration (A) (source: `research/quinn/cr_scratch/step12.1a_s6_handoff.md` "0 N (jaw coupling); the 75 N limit is moot") | Quinn; S6 |
```

30. Open Questions, row N13.
Old:
```
| N13 | Core face radius 71.4375 against the 70 drill head length: the sphere pole sits 1.44 below the tip (Design Note 40 R2); S4 slice arithmetic stays on the params 106.369 basis until Step 4c | Open | Quinn, batch 4 (Design Note 37 A16); Step 4c |
```
New:
```
| N13 | Core face radius 71.4375 against the 70 drill head length: the sphere pole sits 1.44 below the tip (Design Note 40 R2); S4 slice arithmetic stays on the params 106.369 basis until Step 4c | OWNED: core face radius 71.4375 against the 70 head; slice arithmetic stays on the params 106.369 basis until answered | Quinn (batch 4), needed by Step 8.5 |
```

31. Open Questions, row N14.
Old:
```
| N14 | Cutter-to-outer-barrel joint: form and owner (Design Note 37 A11); S6 r5 draws the joint as declared | Open | Quinn, batch 4 |
```
New:
```
| N14 | Cutter-to-outer-barrel joint: form and owner (Design Note 37 A11); S6 r5 draws the joint as declared | OWNED: cutter-to-outer-barrel joint form; drill side, no Sean part in 8.1 to 8.7 reads it | Quinn (batch 4), recorded at Step 8.8 |
```

32. Open Questions, row N15.
Old:
```
| N15 | Iris and cutter envelope below the 70 head (Design Note 37 C1, `drill.head_length` 70 ASSUMED) | Open | Quinn, batch 4 |
```
New:
```
| N15 | Iris and cutter envelope below the 70 head (Design Note 37 C1, `drill.head_length` 70 ASSUMED) | OWNED: iris and cutter envelope below the 70 head; bounds the collet top and stand clearances | Quinn (batch 4), needed by Step 8.5 |
```

33. Open Questions, row N16.
Old:
```
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | Recorded; no check reads 933 N | Quinn hears it with batch 4 |
```
New:
```
| N16 | Quinn's lift-stall 933 N (eta 0.33) lies 11.76 N above the Tr14x3 stall-up band 749.99 to 921.24 N; the S3 load table governs (Design Note 37 A9, 1A) | ANSWERED 2026-12-01: the S3 load table governs (source: `research/sean/gameplan.md` "Quinn's 933 N (eta 0.33) lies 11.76 N above it"); at T 0.6 the stall band is 999.98 to 1228.32 N and 933 N lies below it; no check reads 933 N | Quinn heard it with batch 4 |
```

34. Steps row 8.2.
Old:
```
| 8.2 | Freeze and restatement: five accepted records marked superseded; S5 r2 closed; Step 2 record section 6 (12.4 dispositions); W and W-dependent numbers restated; Open Questions ANSWERED or OWNED | The Engineer, The Systems Engineer (review), Sean | step3_check.py Q3-1 and step82_check.py red-first; --stale 0 records after the marks | Not started |
```
New:
```
| 8.2 | Freeze and restatement: five accepted records marked superseded; S5 r2 closed; Step 2 record section 6 (12.4 dispositions); W and W-dependent numbers restated; Open Questions ANSWERED or OWNED | The Engineer, The Systems Engineer (review), Sean | step3_check.py Q3-1 and step82_check.py red-first; --stale 0 records after the marks | Engineer draft 2026-12-07 (research/sean/cr_scratch/step8.2_engineer_freeze.md): five records frozen, --stale 0 records; step82_check.py red 147 then green; Step 2 record section 6 (51 rows); Open Questions 19 ANSWERED, 13 OWNED; Systems Engineer review and Sean confirmation pending |
```

35. Progress Log, insert after the 8.2 W restatement line.
Old:
```
| 8.2 | 2026-12-07 | W restatement input (`step8.2_engineer_w_restatement.md`, report only): W 63.67 kg on 12.4 with Design Note 55 rulings (Quinn's model as drawn 65.07), down 18.84 from 82.51; race ratio 0.878 (was 0.986); N5 1852.90 N; flips: a 0.45 N m class passes the capture lift at 96.9 percent (2.38 kg margin), full current frees a 300 N bind to mu 0.222 (was 0.174), homing at 0.45 not ruled out by mass (R2-1 not reopened). Quinn batch 7 drafted (`step1_quinn_batch7.md`, B7-1 rails, B7-2 one-block estimate, B7-3 N8/N9, B7-5 'segments'; B7-4 dropped), held for Sean to send. |
```
New:
```
| 8.2 | 2026-12-07 | W restatement input (`step8.2_engineer_w_restatement.md`, report only): W 63.67 kg on 12.4 with Design Note 55 rulings (Quinn's model as drawn 65.07), down 18.84 from 82.51; race ratio 0.878 (was 0.986); N5 1852.90 N; flips: a 0.45 N m class passes the capture lift at 96.9 percent (2.38 kg margin), full current frees a 300 N bind to mu 0.222 (was 0.174), homing at 0.45 not ruled out by mass (R2-1 not reopened). Quinn batch 7 drafted (`step1_quinn_batch7.md`, B7-1 rails, B7-2 one-block estimate, B7-3 N8/N9, B7-5 'segments'; B7-4 dropped), held for Sean to send. |
| 8.2 | 2026-12-07 | Engineer freeze and restatement (`step8.2_engineer_freeze.md`): S1 r16 (and its mass report), S2 r16, S3 r14, S4 r8, S6 r7 `superseded_by` "Quinn 12.4 layout (Design Note 55 (2))"; --stale 5 records to 0, exit 0; S5 r2 retires unaccepted (wip/ only). step82_check.py D82-1 to D82-3 red 52 / 63 / 32 issues, green after section 6 and these lines. step2_lift_decision.md section 6: 51 rows, KEPT 18, REPLACED 4, MOVED 24, RETIRED 5. step2_check.py frozen-set branch: X2-1, 2, 4, 5 (frozen), 6 pass; X2-3 retired. |
```

## 7 Fix pass (Systems Engineer FIX 1 to 12)

Source: research/sean/cr_scratch/step8.2_systems_engineer_review.md. The orchestrator applied the review's ten gameplan items before this pass, and they are not re-applied here. Pre-pass copies are in `D:/Unleashed Robotics/_scratch/cutjig/open4/e82/`: step2_lift_decision_r1.md and step82_check_r1.py. Logs are in `logs/fix_*.log`.

| FIX | Outcome | Where |
|---|---|---|
| 1 R2-18d | Closed. Now REPLACED: push rod, pucks and push-pop stay retired; the taller-collet alternate is reversed (Quinn receiver note item 4, Q5). Key cell placeholders.md "Sean (receiver / collet redesign, Design Notes 28)", which resolves (MEASURED). Owner Sean, Step 8.5 | 6.1 |
| 2 R2-13 core axial | Closed. Last cell: the core's axial reaction at N5 (collet grip or seat; was carrier annulus 12.91 MPa) is checked at 8.5 against the core's compressive strength. The Open Questions N5 clause is the orchestrator's (gameplan item set) | 6.1 |
| 3 stall-down loop | Closed. R2-13 effect names the pad M6 T-nuts, node wedges, arms A and B, feet, and 160.6 / 117.3 N m at the node face (DERIVED by the Systems Engineer). Owner: stand, pad T-nut joint and node wedges rated to N5. R2-16m adds the node wedges. The Steps row 8.5 edit is the orchestrator's | 6.1, 6.3 G-1 |
| 4 R2-1 owners | Closed. R2-1 owner: top stop and top-guide block rated to 409.44 N per screw, 1228.32 N for three; controller I/O list. Step 8.6. R2-11 stays RETIRED, and its owner cell points at R2-1 for the lamp output. Check change: D82-1 now requires a Step 8.x on any row with an owner, not only KEPT rows. Red first: the planted B (RETIRED R2-17e with owner and no step) passes under the r1 rule and fails under the new rule (logs/fix_owner_rule_red.log, MEASURED). Standing control D82-1-B5 | 6.1; step82_check.py |
| 5 R2-4 | Closed. Key cell adds 12.3 `guide.stab_block_count` 2, set to 1 at 8.3 per Quinn handoff note item 6 and Design Note 55 (4), with the 0.109 against 0.143 estimate (B7-2, N18). Effect cites `guide.lift_block_count` 1 and Design Note 55 (4). Owner adds rail mounting to coaxiality allocations [2] 0.283 and [3] 0.15. R2-16j adds the printed top brackets | 6.1 |
| 6 R2-6a, R2-15e | Closed. R2-6a: drawn bar 831.56 (`jackscrew.length` 820.56 source). R2-15e: hook height re-derived at 8.3 from the 12.4 keys (datum +21.05 z_S, 12.3 stack -12 z_A, travel 625) | 6.1 |
| 7 due dates | Closed in section 6: R2-7a Step 8.4 (model, holding torque, body length; curve may follow at 8.6). The Q8, DN23-a and N6 rows are the orchestrator's, already applied | 6.1 |
| 8 write-back | Returned to the orchestrator: Steps rows 8.3, 8.5 and 8.6 are gameplan lines, already applied. Section 6 needs no edit; G-4 names the coaxiality write-back | 6.3 G-4 |
| 9 N17 to N19 | Returned to the orchestrator: Open Questions rows, already applied. D82-3 reads them: 36 rows, 20 ANSWERED, 16 OWNED (MEASURED) | gameplan |
| 10 8.3 entry condition | Returned to the orchestrator: Steps row 8.3, already applied | gameplan |
| 11 load and unload sequence | Returned to the orchestrator: Steps row 8.7, already applied. Section 6.3 G-6 owns it (Sean, 8.7) | 6.3 G-6 |
| 12 record keeping | (a) duplicate Progress Log line: returned to the orchestrator, already applied (`grep -c` gives 1, MEASURED). (b) The coverage gap (D82-1 reads R2 rows only; Design Note 54 items and hold-list lines are checked by hand) is not closed by a check in this pass. The Systems Engineer found all of them owned. The Steps row 8.2 status records it (below) | gameplan |
| G-1 to G-7 | Closed. Section 6.3 table, one row per gap with owner and Step 8.x: G-1, G-2 Step 8.5; G-3, G-4, G-7 Step 8.6; G-5, G-6 Step 8.7. New check D82-4: an Interfaces table holds G-1 to G-7, each with an owner and Step 8.1 to 8.8. Red first on the r1 record: "section 6 has no Interfaces table" (logs/fix_red.log, MEASURED). Controls D82-4-Z, B1 (G-5 dropped), B2 (G-7 step blank) | 6.3; step82_check.py |

Runs (MEASURED):

| Run | Result |
|---|---|
| step82_check.py before the section 6 edits, new checks in place | exit 1; D82-1, D82-2, D82-3 pass; D82-4 fail (1 issue: no Interfaces table) |
| step82_check.py after the edits, live gameplan | exit 0; D82-1 51 rows (KEPT 17, REPLACED 5, MOVED 24, RETIRED 5); D82-2 37 pairs, 62 citations; D82-3 36 rows (20 ANSWERED, 16 OWNED); D82-4 7 rows |
| step82_check.py --controls | 16 / 16 match (new: D82-1-B5, D82-4-Z, D82-4-B1, D82-4-B2) |
| step2_check.py | exit 0; X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 retired; 29.8 s |

## 8 Gameplan lines to change

Fix pass, against the current gameplan. Each Old occurs once (APPLY pass, MEASURED).

1. Steps row 8.2, Status cell (fragment).
Old:
```
section 6 fixes and Sean confirmation pending |
```
New:
```
fix pass 2026-12-07 (step8.2_engineer_freeze.md section 7): FIX 1 to 7 and G-1 to G-7 applied to step2_lift_decision.md section 6 (6.1, new 6.3); step82_check.py adds D82-4 (interfaces) and the owner-needs-Step-8 rule on every disposition, each red-first; step82_check.py exit 0 (KEPT 17, REPLACED 5, MOVED 24, RETIRED 5; Open Questions 20 ANSWERED, 16 OWNED; G-1 to G-7 owned), controls 16/16; step2_check.py exit 0 (X2-3 retired). Design Note 54 items and hold-list lines stay hand-checked (no script). Sean confirmation pending |
```

2. Progress Log, 8.2 freeze line (fragment).
Old:
```
step2_lift_decision.md section 6: 51 rows, KEPT 18, REPLACED 4, MOVED 24, RETIRED 5.
```
New:
```
step2_lift_decision.md section 6: 51 rows, KEPT 18, REPLACED 4, MOVED 24, RETIRED 5 (after the Systems Engineer fix pass: KEPT 17, REPLACED 5; section 6.3 interfaces G-1 to G-7 owned; step82_check.py D82-4 added).
```
