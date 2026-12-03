# Step 2 P1: cross-check suite step2_check.py (The Engineer, spawn E1, 2026-12-03)

## Corrections to the brief

1. **X2-3 against S6-3 lists only the c set.** s6_checks_r5.json S6-3 `listed` holds 20 of 27 closed links (MEASURED); rail_c appears in `frame_upper_c|rail_c`, carriage_c and ring_ear_c in `carriage_c|ring_ear_c`; `rail_c|carriage_c` (journal) is judged in the figure and not listed. No a or b rail, carriage or ring ear appears in any S6-3 listed link (MEASURED). As briefed, a record that names rail_a, rail_b (or the a, b carriages and ears) fails X2-3. The Z fixture names rail_c, carriage_c, ring_ear_c. Ruling needed (Sean or The Software Engineer at review): R2-4 names the c set under the SYM premise, or X2-3 gains a symmetry branch with its own B.
2. **X2-3 S5 interface has no source.** No S5 spec or record format exists. Interface ASSUMED: the latest accepted, unsuperseded `s5_checks_r<k>.json` carries `allocation`, a list of `{member, stock}`; a record without the list fails with kind `s5_format`. Carried to the 1.6 spec (section 7 item 2).
3. **X2-4 counts.** No key or file holds an on-hand count (manager open F2-6). The check reads it from the R2-7 Choice cell as `NEMA <class> x <n>`; a shortfall plan is text `shortfall: ...` in Choice or Reason. Role counts come from the accepted specs by row name: liftmotor_a/b/c "NEMA 17 lift motor", motor17_a/b/c "NEMA 17 (iris drive)", motor23_a/b/c "NEMA 23" (s3_spec.yaml and s6_spec.yaml union by row id): NEMA 17 6, NEMA 23 3 (MEASURED). The liftmotor rows carry no class key; the row name is the only class source in the specs.
4. **X2-1 margins.** The check reads the per-screw values of the drawn-mounting segment of RPT `pcr_margin` (S3-2 rule: per-screw force). The two-screw floating values (least static_lateral 4.16, DERIVED in the record) are reported only and not gated.
5. **X2-5 B1 cascades.** Changing keys_read in the S1 r14 copy changes its SHA-256, so `--stale` also reports deps differences on s2_checks_r14.json and s6_checks_r5.json (S1 r14 is their certifier). B1 matches on kind `stale_key` count 1; the two `stale_deps` issues are reported under their own kind. Same for X2-5 B4 (S3 r12 copy, one `stale_deps` on S6 r5).
6. **First controls run: one mismatch, fixture error.** X2-3-B3 removed the S6-3 listed link of ring_ear_c, which is `carriage_c|ring_ear_c` and also carries carriage_c: 2 issues against 1 planted. Re-planted on rail_c (sole listed link `frame_upper_c|rail_c`): 1. Check code unchanged.
7. **First branch-deletion run: three guard branches crashed.** X2-4a, X2-5e, X2-6c each guarded the next statement; deleting the condition crashed the copy (AttributeError, FileNotFoundError). Each split into guard plus marked append; second run 19/19 B clean (section 5). Controls re-run on the split code: 8/8, 20/20.
8. **Pycache.** The branch-deletion driver ran `python -I`, which ignores PYTHONDONTWRITEBYTECODE; it wrote `research/sean/cr_scratch/__pycache__/step2_check.cpython-312.pyc`. Removed.
10. **Fix pass PF (2026-12-03), P2S FIX 1 to 7.** Sections 1, 2, 4 and 5 carry the fixed state (script SHA-256 and runs in step2_engineer_fixes.md section 2). Correction 1 closed by the P2S ruling recommended: R2-4 names the c set, a and b by symmetry in the Reason; no symmetry branch. The final paragraph of section 2 ("a superseding acceptance turns X2-5 Z and X2-6 Z red") is replaced: the X2-5 controls run on the Z text re-based to the latest accepted revisions in DIR; X2-6-Z stays pinned to the cited files, which stay on disk when superseded.
9. **--stale runner.** `check_sketch.py` in a copied tree finds no params.yaml above it. The script runs `docs/sketches/check_sketch.py --stale --docs-dir <DIR>` for every DIR, live or copy.

## 1 Test plan

Record parse (all checks): sections by heading `#+ <n> <title>`; section 1 must start "Decision table" and its first table row must equal `| ID | Item | Options | Choice | Reason | Sketch revision | Check ID or source | Owner | Due | Quinn |`; rows keyed by ID. Section 2 "Cited values", header `| Quantity | Value | Record | Field |`. A row check needs the row and a non-empty Choice; an empty Choice reports `choice empty: R2-n (owner, due)`. Accepted record per sketch: latest `sN_checks_r<k>.json` in DIR with accepted true and superseded_by null (the check_sketch.stale_records rule).

Causes on the empty record: "row absent: R2-n" (X2-1 to X2-4), "row absent: no Sketch revision or Cited values record cited" (X2-5), "row absent: Cited values table has no line" (X2-6). Missing file: "record missing: <path>" (all six).

| Check | Reads | Row parse | Branch (kind) | Z | B (planted defect) | Expected reason substring |
|---|---|---|---|---|---|---|
| X2-1 | accepted S3 record keys_read `jackscrew.nominal`, `jackscrew.lead` (designation `Tr<nominal>x<lead>`), `jackscrew.buckling_sf` (SF), the K key named by s3_spec `s3_checks.S3-2.column.K`; s3_spec `s3_checks.S3-2` mounting and cases; screw_* rows (name); checks S3-2; `reported_drawn.items.pcr_margin.value` | R2-6 Choice: tokens `Tr<d>x<d>` | X2-1a spec screw row does not name the designation (spec_screw); X2-1b Choice token other than the designation, or none (record_screw); X2-1c S3-2 not pass (s3_2_result); X2-1d a case of the drawn-mounting segment below SF (margin_below_sf); X2-1e case absent (margin_missing) | Z record on live files | B1 Choice Tr12x3; B2 S3 copy: floating stall_up set to 0.9 SF; B3 S3 copy: S3-2 entry removed; B4 S3 spec copy: screw_a named Tr99x9; B5 S3 copy: stall_up removed from the floating per-screw segment (item and rows) | "R2-6 names Tr12x3"; "stall_up"; "S3-2 result None"; "row screw_a name"; "case stall_up absent" |
| X2-2 | s3_spec row sync_callout (label key `liftsync.method`); accepted S3 keys_read of that key | R2-1 Choice, whitespace and case normalised | X2-2a Choice does not contain the method (method_mismatch) | Z record | B1 Choice "belt link between the three screws, one motor" | "R2-1 choice does not carry liftsync.method" |
| X2-3 | accepted S6 spec row ids; S6 record S6-3 result and `listed`; latest accepted S5 record `allocation` (ASSUMED) | R2-4 Choice: tokens `rail_x`, `carriage_x`, `ring_ear_x` | X2-3a member not an S6 row id (absent_s6_spec); X2-3b S6-3 not pass (s6_3_result); X2-3c member in no S6-3 listed link (absent_s6_3_links); X2-3d member not in the S5 allocation (absent_s5); X2-3e S5 record without an allocation list (s5_format). No S5 record: status "deferred", reason "S5 branch deferred to 1.6 close", branches {s6: pass, s5: deferred} | Z1 no S5: deferred; Z2 S5 fixture allocating every R2-4 member: pass | B1 S6 spec copy: rail_c id renamed; B2 S5 fixture without ring_ear_c; B3 S6 copy: listed link of rail_c removed; B4 S6 copy: S6-3 entry removed; B5 S5 fixture accepted with no allocation | "is not a row id of s6_spec.yaml"; "is not allocated in s5_checks_r1.json"; "is not in the S6-3 listed links"; "S6-3 result None"; "carries no allocation list" |
| X2-4 | accepted S3 and S6 specs: rows named `NEMA <n> ...` (class per row id) | R2-7 Choice `NEMA <n> x <count>`; `shortfall:` in Choice or Reason | X2-4a class with no count (count_missing); X2-4b count below the role count and no plan (shortfall_no_plan); X2-4c a class R2-7 names with zero role rows in the accepted specs (role_lost) | Z1 6 and 3; Z2 NEMA 17 x 5 with "shortfall: ..." | B1 NEMA 17 x 5, no plan; B2 NEMA 23 count deleted; B3 S3 and S6 spec copies: every row named "NEMA 23 ..." renamed "Drill motor NEMA 23 ..." | "NEMA 17 on hand 5 < required"; "R2-7 states no NEMA 23 on-hand count"; "NEMA 23" |
| X2-5 | every cited `sN_checks_r<k>.json` (accepted, superseded_by); `check_sketch.py --stale --docs-dir DIR` stdout (subprocess, cached per DIR); latest S3 S3-3 and S6 S6-3 to S6-7 | Sketch revision cells `S<N> r<k>`; Cited values Record `sN_..._r<k>.json` | X2-5a key difference on a cited record (stale_key); deps difference (stale_deps); X1 not pass (x1); X2-5b superseded; X2-5d S3-3 or S6-3 to S6-7 not pass (chain_check); X2-5e record file absent (record_absent); X2-5f accepted false (not_accepted) | Z record re-based to the latest accepted revisions, on an unmutated copy | B1 latest S1 copy: keys_read stop.collar_top_z + 1.0; B2 latest S1 cite replaced by S1 r10; B3 S6 copy: S6-5 entry removed; B4 S3 copy: S3-3 entry removed; B5 latest S3 cite replaced by S3 r99; B6 latest S1 cite replaced by S1 r0 | "stop.collar_top_z recorded"; "s1_checks_r10.json superseded_by"; "S6-5 result None"; "S3-3 result None"; "s3_checks_r99.json absent"; "s1_checks_r0.json accepted False" |
| X2-6 | the named record in DIR; Field as a JSON path (dotted keys matched longest first, `list[ID]` selects by id, `*` maps; a list yields min and max) or an RPT item id (`reported_drawn.items.<id>.value`); a text item takes `<item>:<anchor>` and yields, in order, the numbers after the first occurrence of the anchor | each Cited values line; numbers of the Value cell, matched in order | X2-6a a printed number off its field by more than half a unit of its last digit (value_mismatch); X2-6b field does not resolve (field_absent); X2-6c record absent (record_absent); X2-6d text item without :<anchor> (field_absent) | Z 7 lines, 8 numbers from S3 r12, S6 r5, S1 r14 (`pcr_margin:P_cr`, `lift_pullout:required pull-out`) | B1 tip force "258 to 531 N" on `s1_mass_report_r14.json *.tip_force_at_com_N`; B2 Field `reported.no_such_field`; B3 Record `s1_checks_r99.json`; B4 P_cr printed 1556.0 N (the K 1.0 value); B5 Field `pcr_margin` with no anchor | "printed 258, 531 against"; "field reported.no_such_field does not resolve"; "record absent"; "printed 1556.0 against 3175.6"; "a text item needs :<anchor>" |

Match rule: a Z matches on its expected result (and reason substring where given); a B matches when result is fail, the count of issues of its kind equals the planted count (1 for every B), and an issue of that kind carries the substring.

## 2 Script and fixtures

| File | Lines | Content |
|---|---|---|
| research/sean/cr_scratch/step2_check.py | 941 | record parser, X2-1 to X2-6, 33 controls, per-run temp root, Z re-base for X2-5 (fix pass PF) |
| research/sean/cr_scratch/step2_fixtures/empty_record.md | 19 | headers and table headers, no rows |
| research/sean/cr_scratch/step2_fixtures/z_record.md | 49 | R2-1 to R2-17, 7 Cited values lines |
| research/sean/cr_scratch/step2_check_r0.json | 1090 | red-first, Z-record live run, controls, branch deletion; script SHA-256 |

CLI: `--record PATH`, `--sketches DIR`, `--controls`, `--json OUT`; added `--only` (control or check ids) for the branch-deletion runs. Fixtures: every sketch mutation acts on a copy of the top-level files of DIR (no PNG, no subfolder) in `step2chk_*` under TMP, removed in `finally` and by atexit. Committed fixtures are the two Markdown records; B records are built from z_record.md by cell replacement at run time. The Z record quotes values of accepted records (Tr14x3, 364 to 582 N, 6.245, and others); a superseding acceptance turns X2-5 Z and X2-6 Z red until the fixture is re-cited.

## 3 Red-first results (empty record, missing file)

| Check | empty_record.md | no_such_record.md |
|---|---|---|
| X2-1 | fail: row absent: R2-6 | fail: record missing |
| X2-2 | fail: row absent: R2-1 | fail: record missing |
| X2-3 | fail: row absent: R2-4 | fail: record missing |
| X2-4 | fail: row absent: R2-7 | fail: record missing |
| X2-5 | fail: row absent: no Sketch revision or Cited values record cited | fail: record missing |
| X2-6 | fail: row absent: Cited values table has no line | fail: record missing |

MEASURED, exit 1 both; default path (step2_lift_decision.md, absent): 6/6 "record missing", exit 1.

Z record against the live accepted files (MEASURED): X2-1 pass (Tr14x3; floating K 0.7 per screw static 13.62, capture_lift 11.88, retract_bind 9.53, static_lateral 6.24, stall_up 10.34 against SF 3); X2-2 pass; X2-3 deferred ("S5 branch deferred to 1.6 close", s6 pass); X2-4 pass (required 17: 6, 23: 3); X2-5 pass (S1 r14, S2 r14, S3 r12, S4 r6, S6 r5; --stale exit 0); X2-6 pass (7 lines, 8 numbers). Exit 0.

## 4 Controls (Z, B per branch, reason substrings)

Z 8/8 clean, B 25/25 fired (MEASURED, fix pass PF; P1 rows kept where unchanged, reasons as at PF).

| Control | Branch | Result | Issues of kind | Reason (head) |
|---|---|---|---|---|
| X2-1-Z | | pass | | clean |
| X2-1-B1 | X2-1b | fail | record_screw 1 | R2-6 names Tr12x3; accepted S3 (s3_checks_r12.json) draws Tr14x3 |
| X2-1-B2 | X2-1d | fail | margin_below_sf 1 | pcr_margin floating (K 0.7) stall_up 2.70 below SF 3 |
| X2-1-B3 | X2-1c | fail | s3_2_result 1 | s3_checks_r12.json S3-2 result None, not pass |
| X2-1-B4 | X2-1a | fail | spec_screw 1 | s3_spec.yaml row screw_a name 'Tr99x9 jack screw' does not name Tr14x3 |
| X2-1-B5 | X2-1e | fail | margin_missing 1 | s3_checks_r12.json pcr_margin floating: case stall_up absent |
| X2-2-Z | | pass | | clean |
| X2-2-B1 | X2-2a | fail | method_mismatch 1 | R2-1 choice does not carry liftsync.method '...' |
| X2-3-Z1 | | deferred | | S5 branch deferred to 1.6 close |
| X2-3-Z2 | | pass | | clean (S5 fixture) |
| X2-3-B1 | X2-3a | fail | absent_s6_spec 1 | R2-4 member rail_c is not a row id of s6_spec.yaml |
| X2-3-B2 | X2-3d | fail | absent_s5 1 | R2-4 member ring_ear_c is not allocated in s5_checks_r1.json |
| X2-3-B3 | X2-3c | fail | absent_s6_3_links 1 | R2-4 member rail_c is not in the S6-3 listed links |
| X2-3-B4 | X2-3b | fail | s6_3_result 1 (absent_s6_3_links 3) | s6_checks_r5.json S6-3 result None |
| X2-3-B5 | X2-3e | fail | s5_format 1 | s5_checks_r1.json carries no allocation list |
| X2-4-Z1 | | pass | | clean |
| X2-4-Z2 | | pass | | clean (shortfall plan) |
| X2-4-B1 | X2-4b | fail | shortfall_no_plan 1 | NEMA 17 on hand 5 < required 6 and R2-7 states no 'shortfall:' plan |
| X2-4-B2 | X2-4a | fail | count_missing 1 | R2-7 states no NEMA 23 on-hand count (required 3: motor23_a, motor23_b, motor23_c) |
| X2-4-B3 | X2-4c | fail | role_lost 1 | R2-7 names NEMA 23; the accepted S3 and S6 specs carry no row named 'NEMA 23 ...' |
| X2-5-Z | | pass | | clean (copy) |
| X2-5-B1 | X2-5a | fail | stale_key 1 (stale_deps 2) | s1_checks_r14.json: stop.collar_top_z recorded 160.84, live 159.84 |
| X2-5-B2 | X2-5b | fail | superseded 1 | s1_checks_r10.json superseded_by 14 |
| X2-5-B3 | X2-5d | fail | chain_check 1 | s6_checks_r5.json S6-5 result None |
| X2-5-B4 | X2-5d | fail | chain_check 1 (stale_deps 1) | s3_checks_r12.json S3-3 result None |
| X2-5-B5 | X2-5e | fail | record_absent 1 | s3_checks_r99.json absent or unreadable |
| X2-5-B6 | X2-5f | fail | not_accepted 1 | s1_checks_r0.json accepted False |
| X2-6-Z | | pass | | clean |
| X2-6-B1 | X2-6a | fail | value_mismatch 1 | printed 258, 531 against 364.192, 582.358 |
| X2-6-B2 | X2-6b | fail | field_absent 1 | field reported.no_such_field does not resolve |
| X2-6-B3 | X2-6c | fail | record_absent 1 | record absent in sketches/ |
| X2-6-B4 | X2-6a | fail | value_mismatch 1 | printed 1556.0 against 3175.6 |
| X2-6-B5 | X2-6d | fail | field_absent 1 | field pcr_margin is a text item; a text item needs :<anchor> |

Branches without a B (P2S section 6 ruling): X2-5 stale_deps (red via stale_run when deleted), x1 (unplantable on a copy: X1 reads the live specs), stale_run; X2-1 `no screw_* row`; X2-2 and X2-4 spec guards (crash or fail closed). X2-5 not_latest removed (unreachable under the accept rule, P2S FIX 7).

## 5 Branch-deletion evidence

Driver `D:\Unleashed Robotics\_scratch\cutjig\open2\p1\branch_delete.py`: one copy per `# BRANCH` marker with its condition set to False, run with `--controls --only <the B controls of that branch>`. 23/23 branches: B clean (MISMATCH) after deletion (MEASURED, fix pass PF, driver copy `D:\Unleashed Robotics\_scratch\cutjig\open2\pf\branch_delete.py`). P1 measured 19/19.

| Check | Branches deleted, B clean |
|---|---|
| X2-1 | a (B4), b (B1), c (B3), d (B2), e (B5) |
| X2-2 | a (B1) |
| X2-3 | a (B1), b (B4), c (B3), d (B2), e (B5) |
| X2-4 | a (B2), b (B1), c (B3) |
| X2-5 | a (B1), b (B2), d (B3, B4), e (B5), f (B6) |
| X2-6 | a (B1, B4), b (B2), c (B3), d (B5) |

## 6 Runtime and temp

| Run | Seconds |
|---|---|
| empty record | 0.3 (MEASURED) |
| missing file | 0.0 (MEASURED) |
| Z record live (one --stale, 15.0) | 17.5 (MEASURED) |
| --controls (28 controls, four --stale runs 15.2 to 16.2) | 103.4 (MEASURED) |
| branch deletion (19 copies) | 131.6 (MEASURED, sum of per-branch seconds, second run) |

TMP (`D:\Unleashed Robotics\_scratch\cutjig\tmp`) entries: 1 before, 1 after every run (MEASURED; the entry is `mpl`). Spawn scratch: `D:\Unleashed Robotics\_scratch\cutjig\open2\p1\` (run logs, run JSONs, branch_copies/). docs/sketches/: no file newer than the fixtures (MEASURED by find). No check_sketch.py --controls run.

## 7 Gameplan lines to change

1. Detail 2, line 477.
Insert after:
```
Red-first: the script on an empty record fails all six.
```
New:
```
P1 (research/sean/cr_scratch/step2_engineer_check_suite.md, step2_check_r0.json): step2_check.py X2-1 to X2-6; empty record 6/6 red "row absent", missing file 6/6 "record missing"; controls Z 8/8, B 20/20; 19/19 branches deleted turn their B clean; --controls 103.4 s, live run 17.5 s. Open for review: X2-3 reads S6-3 listed links, which carry only rail_c, carriage_c, ring_ear_c (R2-4 names the c set, or a symmetry branch is added); X2-4 reads on-hand counts from the R2-7 Choice text "NEMA <class> x <n>".
```
2. Detail 1.6, line 429.
Insert after:
```
Script: `docs/sketches/s5_stock_map.py`. PNG: `s5_stock_map_r1.png` (location per the Design Notes 25 output rule).
```
New:
```
Record interface read by Step 2 X2-3 (ASSUMED at Step 2 P1): s5_checks_r<k>.json carries `allocation`, a list of {member, stock}, one entry per allocated member (bought stock included); X2-3 fails on a record without it.
```
