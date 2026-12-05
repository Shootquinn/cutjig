# Step 2 ORCH-L record restatement (The Engineer, spawn l11, 2026-12-05)

Target: research/sean/cr_scratch/step2_lift_decision.md, section 2 re-cited against S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 (`accepted` true, `superseded_by` null, MEASURED; S1, S3, S6 note "Design Note 50 (a) and addenda, STOP M2-L 2026-12-04"). The ORCH-L line replaces the ORCH-R line under the headings of sections 1, 3 and 4. Values read from the JSON with step2_check.py's own resolver (`_field_value`, anchors as filed). Script `D:\Unleashed Robotics\_scratch\cutjig\open2\l11\work\recite.py` (log recite.log), edit `edit.py`; pre-change copy `D:\Unleashed Robotics\_scratch\cutjig\open2\l11\work\step2_lift_decision.pre_orchl.md`.

## Corrections to the brief

1. The brief's X2-5 sentence is garbled: it lists the 2.R records, then a second list (`...).json, s2_checks_r14.json, s3_checks_r12.json, s4_checks_r6.json and s6_checks_r5.json`). The pre-change record cited only the 2.R records (s1_mass_report_r15, s1_checks_r15, s2_checks_r15, s3_checks_r13, s4_checks_r7, s6_checks_r6). None of the r14 / r12 / r6 / r5 names were in section 2 (MEASURED, x2_pre.log).
2. Task item 2 says "add one line"; READ FIRST 1 says to replace the ORCH-R lines. Sections 1, 3 and 4 each carried the ORCH-R line. Each now carries the ORCH-L line only. Two lines under one heading would give two conflicting restatements.
3. The record preamble (line 3) still reads "Accepted state: S1 r14, S2 r14, S3 r12, S4 r6, S6 r5". It is outside sections 1 to 4, and no X2 check reads it. The orchestrator decides.
4. Section 1 R2-2 says "42 mm square block". S3 r14, S6 r7 and S1 r16 keys_read show `jackscrew.anchor_block_length` 56 and `jackscrew.anchor_block_width` 42 (MEASURED; Design Note 50 addendum, block reworked to 56 x 42). The section 2 row "Anchor block width 42 mm" is correct as a width. The R2-2 ruled text stays under the ORCH-L line.
5. W did not move: 82.508 kg on S6 r7 `s6_W`, 82.5082 kg on s1_mass_report_r16 `load.W_kg` (MEASURED). Jig mass rose 4.339 kg (DERIVED, 195.294 - 190.955). This is the fixed load-cell provision (Design Note 48 addendum, about 4.0 kg with the clamped seat, DECLARED). It moves the tip forces but none of the W-dependent ruled numbers.

## 1 Moved values

Map: s1_mass_report_r15 to r16, s1_checks_r15 to r16, s2_checks_r15 to r16, s3_checks_r13 to r14, s4_checks_r7 to r8, s6_checks_r6 to r7. All values MEASURED.

| Row (Quantity) | Old | New | Record | Field |
|---|---|---|---|---|
| Tip force at the COM, four poses | 417 to 665 N | 430 to 679 N (429.81 to 678.86) | s1_mass_report_r16.json | *.tip_force_at_com_N |
| Tip force at the frame top, four poses | 249 to 272 N | 256 to 278 N (255.50 to 277.68) | s1_mass_report_r16.json | *.tip_force_frame_top_N |
| Jig mass at load and at park | 190.96, 175.36 kg | 195.29, 179.69 kg | s1_mass_report_r16.json | load.mass_kg, park.mass_kg |

The other 61 rows were re-cited with no value change. Every S3 row (s3_checks_r14), every S6 row except the retired one (s6_checks_r7), the footprint, `upper.metal_stop` text, lift stroke (s1_checks_r16), the plan extents (s2_checks_r16) and both S4 rows (s4_checks_r8; Design Note 50 addendum 3, no spec change) read the same numbers as on the 2.R records.

## 2 Retired rows

| Old row | Old value | Retired by | Replacing row: value, record, field |
|---|---|---|---|
| Descent arm to bracket_anchor_a | 10.00 mm (s6_checks_r6 `s6_clearances`, anchor "descent arm to bracket_anchor_a") | 2.L: the bracket_anchor stub arm becomes the load-cell carrier (Design Note 48 addendum), with the anchor block reworked (Design Note 50 addendum). The anchor is absent from the S6 r7 `s6_clearances` text | Descent arm a to the load-cell carrier foot: 10.14 mm (z), 8.96 mm (plan), s6_checks_r7.json, `s6_clearances:descent arm a to the load-cell carrier foot` |

Section 2 still has 65 rows. The retired quantity appears in the replacing row's label.

## 3 step2_check.py result

step2_check.py SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 (MEASURED; unedited). Logs and JSON are in `D:\Unleashed Robotics\_scratch\cutjig\open2\l11\work\` (x2_pre.*, x2.*).

| Check | Pre-change record | Restated record |
|---|---|---|
| X2-1 | pass | pass |
| X2-2 | pass | pass |
| X2-3 | deferred (S5 branch, 1.6 close) | deferred (S5 branch, 1.6 close) |
| X2-4 | pass | pass |
| X2-5 | fail: S1 r15, S2 r15, S3 r13, S4 r7, S6 r6 superseded_by 16, 16, 14, 8, 7 | pass (cited S1 r16, S2 r16, S3 r14, S4 r8, S6 r7; --stale exit 0, 19.3 s) |
| X2-6 | pass (pinned to the r15 / r13 / r7 / r6 files) | pass |

Times (MEASURED): exit 0 on the restated record in 26.2 s; exit 1 on the pre-change copy in 29.8 s. Shared tmp D:\Unleashed Robotics\_scratch\cutjig\tmp had 3 entries before (mpl, system-commandline-sentinel-files, and the live per-run root `cutjig_run_fr6y0fwf`, which another process created at 00:40) and 2 after. That root was removed by its owner. This spawn did not create it and did not touch it. No controls were run (Design Note 44 D3).

## 4 Gameplan lines to change

none
