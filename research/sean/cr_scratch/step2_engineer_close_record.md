## Corrections to the brief

1. **Four rows due "2.R" were not executed at 2.R or 2.L.** They cannot close as drawn: R2-17b (anchor-face note, LF1.3-12: S3 r13 and r14 carry none), R2-17e (S6 r7 detail T top and path arrows "Carried, unchanged", s6_visual_gate_r7.md), R2-17f (`stabilizer.stud_d` 12 still ASSUMED, "confirm on the KRE32 sheet at Step 2") and the S6 half of R2-18a (the S6 r7 torque link collet|receiver still has the certifier "Step 2 bolt / key row"; the key form and rating were stated at 2.R R0 1.12 (a) and signed by the Loftsman). No 2.R or 2.L return reported them open (MEASURED, grep over step2_engineer_r*, l*, designer_r*, loftsman_r* and the gate files). Each is carried with the Step 4c option from its own Options cell (R2-18a: next S6 revision, Step 4c at the latest). Sean confirms at the gate (Design Note 51 (D5)).
2. **Four rows outside the edit list still carried values from before 2.R:** R2-6 (S3 r12 margins), R2-12 and R2-16k (S1 r14 tip forces 364 to 582 N), and R2-16b (pin-in switch, retired as the trip point by Design Note 47 addendum 2 (g)). They are restated here. Total: 35 rows (31 listed plus these 4).
3. **Preamble design-note range.** The brief gives Design Notes 45 to 50. The restated rows also cite Design Note 51 (D2 due dates, D3 Step 4a review). The preamble names 45 to 51.
4. **Section 3 header.** Section 3 (3.1 and DV-1 to DV-17) is the step (i) record at the STOP S2-A picks, W 74.22 kg, which Design Note 47 accepted. Its ORCH-L line is replaced by a line stating that status and pointing to section 2 and DV-18 to DV-20; the line is not deleted. The ORCH-L lines in sections 1 and 4 are removed. Count of "Values restated at ORCH-L" in the record: 3 before, 0 after (MEASURED).
5. **No control reads the --fast budget.** `FAST_CS_MAX` appears only at check_sketch.py l.1083, 1249, 1251 and 1270. It is reported and prints a line, with no assertion and no manifest or fixture reference (MEASURED, grep over docs/sketches *.py and *.yaml outside wip). There is nothing to re-base. The dry run is the import print (section 2).
6. **fixtures/fast.yaml l.7 to 8** still reads "control-seconds <= 1400" in its header comment. That file is in HARNESS_GLOBS and was not edited (the brief allows one constant). Its owner updates it at the next harness edit.
7. **Harness fingerprint.** check_sketch.py is in HARNESS_GLOBS, so `harness_sha256` changes. Any controls results file recorded before this edit reads "not current" (`controls_current`). The next run of record writes a new one.

## 1 rows restated

File: research/sean/cr_scratch/step2_lift_decision.md, SHA-256 d48ba0c7... after (pre-edit copy `D:\Unleashed Robotics\_scratch\cutjig\open2\e1\pre\step2_lift_decision.md`). Values are from the accepted records S1 r16, S2 r16, S3 r14, S4 r8 and S6 r7 (MEASURED, cited in record section 2), from DV-18 to DV-20 (DERIVED, `open2\e1\calc.py`, log `logs\calc.log`) and from Design Notes 45 to 51 (DECLARED). Owner and Due: "-" means empty (closed).

| Row | Choice: old → new | Owner / Due: old → new | Source |
|---|---|---|---|
| R2-1 | pin-in switch, homing at full current → pin latched out at re-home; controller inputs (3 home switches, latched-out enable trip s 284.00, 3 guard interlocks) and modes (full-current homing, 7.5 mm/s loaded, rapid unloaded, full-current landing, retract limit 0.542 to 0.6 N m) written in; X2-2 phrase unchanged | The Engineer (controller line) / 2.R → - / - | DN46 addendum (a), DN47 addenda (d), 2 (g); S3 r14, S6 r7 (S6-6, S6-14); close section 9 item 13 |
| R2-2 | 42 mm square block → 56 x 42 block on the load-cell carrier (4 x M4 x 20); mount stiffness 5.49e6 N mm/rad for a fitted cell; S3-2 least 6.245 → 5.826 | - / - → - / - | DN50 addendum; DN48 addendum D4; S3 r14 keys_read `jackscrew.anchor_block_length` 56 |
| R2-5 | race 0.938 at 74.22 kg → 0.986 at 82.51 kg, 0.693 contact, headroom 24.41 N, 2.49 kg; race 1692.80 N, bushing 1140.3 N, 9.50 MPa | Quinn / Step 3 → Quinn (B6-3, B6-7) / Step 3 | DN47 addendum 4 (n); S6 r7 s6_race_fault, s6_pinion_forces; DV-18 |
| R2-6 | choice unchanged; reason margins S3 r12 → S3 r14 11.77, 10.45, 8.59, 5.83, 7.76; K 1.0 static lateral 2.85 | - / - → - / - | S3 r14 pcr_margin |
| R2-6a | bar 911.00 ASSUMED, vendor not named → same, carried to Step 3 | Sean / 2.R → Sean / Step 3 | DN51 (D2) |
| R2-7a | 0.6 N m ASSUMED → same, carried to Step 3; capture lift 0.481 → 0.547 N m (91.1 percent), 0.45 class 121.6 percent | Sean / 2.R → Sean / Step 3 | DN51 (D2); S3 r14 lift_pullout; DV-19 |
| R2-8 | rapid threshold 0.437 → 0.486 N m at 82.51 kg | Sean / 2.R → Sean / Step 3 | DN47 addendum 4 (n); DN51 (D2); S3 r14 lift_pullout |
| R2-9 | mu limit 0.193, band 0.502 to 0.6, model vs 0.617 → mu limit 0.174, band 0.542 to 0.6, freed 190.58 N at mu 0.20, model vs 0.666 N m; drive capacity 90.3 / 110.9 percent | Sean / 2.R → Sean / Step 3 | DN47 addendum 4 (n); DN51 (D2); S3 r14 retract_limit; DV-19 |
| R2-10 | three pads, azimuths at 2.R, 4 x M8 feet a, b → drawn at theta 4, 176, 296; full-current landing; feet a, b 8 x M8 on 210 x 90 x 10, c 12 x M8 on 220 x 130 bridging; T_max 904.8 / 690.4 N against 1755 N (S6-13); pad faces 0.05 mm | The Designer; The Engineer / 2.R → - / - | DN47 addenda (a), (d), 2 (f), 3 (i); DN49 (d), DN50 (a); S6 r7 S6-13; DV-20 |
| R2-11 | pin-in switch, pin loads at 74.22 kg → latched-out enable trip s 284.00; pin hold 809.41 N, up 418.91 N, down 2037.72 N; lug 0.42 kg in W, 0.57 kg fixed; S6-14 gates the chains; Step 4a lead-only review | The Designer; The Engineer / 2.R → The Engineer (Step 4a list entry) / Step 4a | DN47 addendum 2 (g); DN51 (D3); S6 r7 S6-14; S3 r14 retract_limit, wob_max |
| R2-12 | choice unchanged; tip forces S1 r14 364 to 582 / 221 to 243 N → S1 r16 430 to 679 / 256 to 278 N | - / - → - / - | s1_mass_report_r16 |
| R2-13 | N5 1956.38 N at 74.22 kg → 2037.72 N record value (2037.73 ruled) at 82.51 kg; seat 12.91 MPa; B6-10 | Quinn / Step 3 → Quinn (B6-10) / Step 3 | DN47 addendum 4 (n); S3 r14, S4 r8 kept_axial; S4 r8 seat_bearing |
| R2-14 | struts-only 33.13 N/um, +2.62 kg → friction-grip M16 joints, 24.95 N/um against 22.5 (S6-12); struts 19.678, fittings 5.546, cheeks 0.865 kg in W; residual 229.13 N/um open with Quinn; lift-off 5.28 (S6-15) | The Engineer; The Designer / 2.R → Quinn (B6-1, B6-2, B6-9) / Step 3 | DN47 addenda 3 (k), 4 (m); DN49 (c), (d); S6 r7 |
| R2-15a | form at 2.R → drawn: 3 polycarbonate segments, band r 172 to 174, 120 high, 3 coded interlocks, 0.80 kg in W, K7 relief; Step 4a lid-only or switchless review | The Designer / 2.R → The Engineer (Step 4a list entry) / Step 4a | DN47 addendum (b); DN51 (D3); S6 r7 keys_read guard.* |
| R2-15b | form at 2.R → drawn: sleeves 42 x 42 x 1, 0.05 kg each, fixed | The Designer / 2.R → - / - | Designer 2.R R0 1.7; S3 r14, S1 r16 keys_read liftmotor.coupling_sleeve_* |
| R2-15c | form at 2.R → drawn: hood on motor23_c, outer r 348.33, 0.31 kg in W | The Designer / 2.R → - / - | Designer 2.R R0 1.6; S2 r16, S6 r7 |
| R2-15e | eye or shop hoist → shop hoist, hook 3.31 m or more (3307.8 z_S), no eye | The Designer / 2.R → - / - | DN47 addendum (e); overlay install.hook_height_min |
| R2-15f | camera mass at 2.R → drawn: theta 270, r 140 to 165, 0.15 kg in W | The Designer / 2.R → - / - | DN37 A13; S6 r7 keys_read camera.* |
| R2-16b | pin-in switch text → latched-out enable text; block on member a; Step 4a review may retire it | The Engineer / Step 4a; 4c → unchanged | DN47 addendum 2 (g); DN51 (D3) |
| R2-16i | band 0.502 to 0.6 at 74.22 kg, mu 0.193 → 0.542 to 0.6 at 82.51 kg, mu 0.174; limit check printed on S3 r13 and r14 (`liftload.retract_limit_mu` 0.15); model vs 0.666 N m | The Engineer; Sean / 2.R; Step 4a; 4c → The Engineer (Step 4 list); Sean (model) / Step 3 (model read); Step 4a; 4c | DN47 addendum 4 (n); DN51 (D2); S3 r14 retract_limit |
| R2-16k | S1 r14 values → S1 r16 430 to 679 / 256 to 278 N | The Engineer / Step 4a; 4c → unchanged | s1_mass_report_r16 |
| R2-16o | 4 x M8 a, b → 8 x M8 a, b on 210 x 90 x 10; 12 x M8 c on 220 x 130 bridging; lip 1755 N rating | The Engineer; The Designer / 2.R (rating); Step 4a; 4c → The Engineer (Step 4 list) / Step 4a; 4c | DN47 addenda (a), 3 (i); S6 r7 S6-13, s6_members_stock |
| R2-17a | re-measure at 2.R → pad a to ear a 14.43, to housing a 46.62; arm a to carrier foot 10.14 z / 8.96 plan; pads b, c by SYM | The Loftsman / 2.R → - / - | S6 r7 s6_clearances, SYM, SYM-P; DN48 addendum, DN50 addendum |
| R2-17b | fold into S3 at 2.R → not folded; carried, faces re-measured on the 56 x 42 block | The Engineer / 2.R → The Engineer / Step 4c | Correction 1 |
| R2-17c | step (i) on every 2.R edit → applied (S4 r8 re-run, DN50 addendum 3; --stale 0 at close) | The Engineer / 2.R → - / - | step2_manager_close.md section 2 |
| R2-17d | overlay 0.14 at 2.R → done at R1; nuts x3 0.42 kg in W; vendor mass supersedes (R2-6a) | The Engineer / 2.R → - / - | step2_engineer_rspec.md section 1; s1_mass_report_r16 |
| R2-17e | fold into 2.R → not folded; detail T top and path arrows carried | The Engineer / 2.R → Step 4c (The Engineer: detail T nut-housing top, path arrows) / Step 4c | close section 11 item 2; F2-20; s6_visual_gate_r7.md |
| R2-17f | confirm at the S6 revision → not confirmed; stud_d 12 ASSUMED | The Designer / 2.R → The Designer / Step 4c | Correction 1; overlay stabilizer.stud_d |
| R2-17g | fix at 2.R → fixed at R1 (S2 r15, S4 r7; carried to r16, r8) | The Engineer / 2.R → - / - | step2_engineer_rspec.md section 1 |
| R2-17i | first harness edit → done at R1: K4NP_EXEMPT emptied, KEYS_READ_RPT | The Engineer / 2.R → - / - | step2_engineer_rspec.md section 2 |
| R2-17j | rewrite at 2.R → rewritten at R1 | The Engineer / 2.R → - / - | step2_engineer_rspec.md section 1 |
| R2-18a | Designer states key and rating at 2.R → key stays declared, rating stated (146 N, 8.0 MPa, SF about 6; off the S4 plane); S6 certifier text open | The Designer; The Engineer / 2.R → The Engineer (S6 torque link certifier) / next S6 revision (Step 4c at the latest) | Designer 2.R R0 1.12 (a); Loftsman rspec signoff l.106; s6_spec.yaml l.3751 |
| R2-18b | place pads at 2.R → angles in `nut.pad_angle`; drawing deferred, omit owner Step 4c | The Designer / 2.R → The Designer / Step 4c | s4_spec.yaml l.151 |
| R2-18c | model or convention at 2.R → convention kept; omit owner Step 4c | The Designer / 2.R → The Designer / Step 4c | s3_spec.yaml l.299 |
| R2-18d | retire at 2.R → retired; omits read "retired, Design Note 34 (Step 2 R2-18d)" | The Engineer / 2.R → - / - | s4_spec.yaml l.153, 154 |

Record section 2 gains 16 cited lines, checked by X2-6: anchor block length, K 1.0 margins, retract_limit (two lines), pad azimuths, S6-13 T_max a and c, S6-14 trip, park-pin masses, guard, hood, camera, coupling sleeve, pad-face tolerance, rest-of-chain 229.13, S6-15. Table 3.2 gains DV-18 (race), DV-19 (motor and retract ratios) and DV-20 (foot-bolt SF). Section 4 is restated at W 82.51 kg with each batch 6 row beside the batch 5 row it supersedes, plus a 2.L tray line for B6-11.

## 2 budget change

docs/sketches/check_sketch.py l.1083 (pre-edit copy `open2\e1\pre\check_sketch.py`; SHA-256 after 245e182a...):

```
FAST_CS_MAX = 1660.0    # control-seconds (Design Note 51 (D4), "Re-base to 1660 (Rec.)": Step 2 close median 1508.1 plus 10 percent; wall 180 s kept; was 1400)
```

`FAST_WALL_MAX` stays 180.0 (l.1082). Dry run: `import check_sketch` prints FAST_CS_MAX 1660.0, FAST_WALL_MAX 180.0 (MEASURED). No control reads the constant (Correction 5). This is the only edit under docs/sketches/.

## 3 runs

Environment: TMP and TEMP set to `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1. Logs are in `D:\Unleashed Robotics\_scratch\cutjig\open2\e1\logs\`.

| Run | Result (MEASURED) | Wall |
|---|---|---|
| step2_check.py `--record` on the scratch copy of the restated record | X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 deferred "S5 branch deferred to 1.6 close"; rc 0 | 26.0 s |
| X2-6 plants on the new section 2 lines (0.174 to 0.175, 690.4 to 690.5, 284.00 to 285.00; scratch copy, deleted after) | X2-6 fail, 3 issues, one per plant | 25.5 s |
| step2_check.py on the live record | X2-1, X2-2, X2-4, X2-5, X2-6 pass (X2-6: 81 lines, 182 numbers); X2-3 deferred; rc 0 | 26.2 s |
| Systems Engineer checklist item "every row has a choice, or an owner and a due step" (`open2\e1\rowcheck.py` on record section 1) | 51 rows; 0 failures; 0 rows with half an owner/due pair; 0 rows due "2.R"; 20 closed, 31 owned | <1 s |
| `check_sketch.py --controls --fast` on a copy of docs/sketches and params.yaml at `open2\e1\live\` (removed after) | Z 117/117 clean, B 121/121 fired, smoke 4/4; jobs 12; wall 175.7 s; control-seconds 1479.7 against 1660 (180.3 under), wall against 180 (4.3 under); no over-budget line (1479.7 is over the old 1400); sibling_lint 0 over 790 pairs; rc 0 | 181 s (process) |

- **Selection (Design Note 44 D3).** The touched code is one reported constant that no control reads, so no manifest family and no full-only family reaches it. The selection is `--controls --fast` alone: 242 controls (fixtures/fast.yaml). No full `--controls` was run.
- **SHA-256.** step2_check.py fe3cfc79... (signed, unchanged); check_sketch.py 245e182a...; step2_lift_decision.md d48ba0c7...
- **TMP** `D:\Unleashed Robotics\_scratch\cutjig\tmp`: 2 entries before (`mpl`, `system-commandline-sentinel-files`), 2 after, same names. The runner removed the per-run roots ("temp left by ... removed by the runner"). Nothing was written on C:. No `__pycache__` entry is newer than this spawn's start.

## 4 Gameplan lines to change

none

## 5 Fix pass (Systems Engineer FIX 1, 3 to 7)

Source: research/sean/cr_scratch/step2_systems_engineer_close_record.md sections 3 to 5, with the coordinator rulings on FIX 6, FIX 7, R2-18b and R2-18c. File: research/sean/cr_scratch/step2_lift_decision.md, SHA-256 d48ba0c7... before, 12fe6367... after (pre-fix copy `D:\Unleashed Robotics\_scratch\cutjig\open2\e1\pre\step2_lift_decision_prefix.md`; script `open2\e1\fix.py`, old and new rows in `open2\e1\fixlog.json`). FIX 2 and FIX 8 are gameplan lines; the orchestrator applies them.

### 5.1 Rows changed

| FIX | Row | Old | New | Source |
|---|---|---|---|---|
| 1 | R2-17b | Options "drawing note"; Choice "not folded ... carried to Step 4c (shop drawings)"; Owner The Engineer; Due Step 4c | Options "cover bore and locknut OD against the catalogue d1, D1 of the anchor pair (R2-2)"; Choice: an open fit check (cover on the outer race only, locknut on the inner race only, if the inner ring edge is at r 8 or less and the outer ring edge at r 9 or more, Loftsman 1.3 l.167 to 172, DECLARED), re-measured on the 56 x 42 block, closing before the anchor-block release on the motor model; Owner The Designer (catalogue d1, D1), The Loftsman (re-measure); Due "Step 3 (before the anchor-block release on the motor model)" | SE section 3 row 1; Design Note 51 (D2) |
| 3 | R2-17f | Due Step 4c; Choice did not say which diameter | Choice adds: the sheet states which diameter passes the carrier at `stabilizer.stud_r` 92.2, the M12 thread or the eccentric collar, against the 4.2 mm wall to r 82 (DV-21); Due "before the hold-list release of the stabilizer ring and roller carriers (Quinn's replies), Step 4c at the latest"; Owner The Designer (unchanged) | SE section 3 row 3 |
| 4 | R2-18a | Owner "The Engineer (S6 torque link certifier text)"; Due "next S6 revision (Step 4c at the latest)" | Owner "The Engineer (Step 4 list: S6 torque link certifier to the key rating)"; Due "Step 4a (list, before Quinn's review of R2-16j); next S6 revision (Step 4c at the latest)"; Choice unchanged (146 N, 8.0 MPa, SF about 6) | SE section 3 row 4 |
| 5 | R2-16g | Choice: all-three-bearing foot moment (DV-10), "offset ASSUMED at the one-pad geometry until the azimuths are set"; revision blank | Choice: foot moment at the one-pad bound (2037.72 N, full-current landing) at theta 4, 176, 296: a and b Mx 249.67, My 50.95 N m; c Mx 129.06, My 185.36 N m (S6-13); DV-10 reported beside it; "until the azimuths are set" deleted; revision S6 r7; check "S6-13; Step 4 list" | SE section 4 item 1; Design Note 47 addenda (a), (d), 3 (i) |
| 6 | R2-16a | Choice: "at the azimuths set at 2.R ... at the 2.R W, value set at 2.R"; Owner The Engineer (Step 4 list); Quinn B5-2 | Choice: theta 4, 176, 296; band F_stall + W / 3 = 679.24 N to 3 F_stall + W = 2037.72 N at W 82.51 kg (DV-22); the pad, post, arm and cleat rating is open (no check rates them; S6-13 covers the feet only); Owner "The Engineer (Step 4 list; pad, post, arm and cleat rating open)"; Due "Step 4a; executed at 4c after Quinn's review" (unchanged); revision S1 r16, S6 r7; Quinn "yes (B6-5 superseding B5-2; N8)" | SE section 4 item 2; coordinator ruling FIX 6 |
| 6 | R2-16d | Choice "REWRITE to the R2-16a per-pad rating set at 2.R"; Quinn B5-2 | Choice: the R2-16a band, 679.24 to 2037.72 N at W 82.51 kg, rating of pad, post, arm and cleat open; Owner "The Engineer (Step 4 list; pad, post, arm and cleat rating open)"; Due "Step 4a; 4c" (unchanged); Quinn "yes (B6-5 superseding B5-2)" | as above |
| 7 | R2-14 | Choice "... the Step 4 strut-and-joint test certifies the joint stiffness"; Owner Quinn (B6-1, B6-2, B6-9); Due Step 3 | Choice: the strut-and-joint test has no plan step and stays open; Sean names the step at the Step 2 gate (the hold list releases strut length, tabs, cheeks and node blocks on it); Owner "Quinn (...); Sean (strut-and-joint test step)"; Due "Step 3 (Quinn); Step 2 gate (Sean names the step)" | SE section 1 row R2-14; coordinator ruling FIX 7 |
| ruling | R2-18b | Owner "The Designer (drawn with the nut model)"; Due Step 4c | Owner unchanged; Due "Step 4c sketch pass (nut model step: Sean names it at the Step 2 gate)" | SE section 1; coordinator ruling |
| ruling | R2-18c | Owner "The Designer (nut housing model)"; Due Step 4c | Owner unchanged; Due "Step 4c sketch pass (nut model step: Sean names it at the Step 2 gate)" | as above |

Table 3.2 gains DV-21 (carrier wall 92.2 - 6 - 82 = 4.2 mm, DERIVED) and DV-22 (679.24 = 409.44 + 269.80 N, DERIVED; 2037.72 N MEASURED). The preamble and the section 3 line now read "DV-18 to DV-22". The section 4 R2-14 line is unchanged; it has no strut-test text.

### 5.2 step2_check.py

Run on the live record (TMP and TEMP set to `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1): X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 deferred "S5 branch deferred to 1.6 close"; rc 0; 26.0 s (MEASURED, `open2\e1\logs\x2_fix.log`). rowcheck: 51 rows, 0 failures, 0 half owner/due pairs, 0 due "2.R". step2_check.py SHA-256 fe3cfc79... unchanged. No docs/sketches edit and no --controls run. TMP: 2 entries before, 2 after (`mpl`, `system-commandline-sentinel-files`).

### 5.3 Open after the pass

- R2-14 (strut-test step), R2-18b and R2-18c (nut model step): Sean names them at the Step 2 gate.
- R2-16a and R2-16d: no check rates the pad, post, arm and cleat. The rating is owned on the Step 4a list.

### 5.4 Gameplan lines to change

none
