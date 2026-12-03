# Step 2 suite review: step2_check.py (The Software Engineer, spawn P2S, 2026-12-03)

## Corrections to the brief

1. **E1 section 2 says a superseding acceptance turns X2-5 Z and X2-6 Z red.** Only X2-5 Z turns red. With s3_checks_r12.json set superseded_by 13 in a copy: X2-5 fail (superseded 1, chain_check 1, stale_deps 1), X2-6 pass, X2-1 fail "no accepted S3 record" (the copy holds no r13) (MEASURED, probe2). X2-6 reads the named file. Superseded files stay on disk (s1_checks_r10.json present, superseded_by 14, MEASURED), so the pinned X2-6 Z lines stay green.
2. **The x1 branch of X2-5 cannot be planted on a copy.** `check_sketch.py --stale --docs-dir DIR` calls `x1_lint()` with no argument, which reads `s*_spec.yaml` beside check_sketch.py (docs/sketches/check_sketch.py l.339 to 340, l.1827), not DIR. X1 always reads the live specs.
3. **The --accept gate makes four B plants implausible.** `--accept` refuses a record with any check not pass (check_sketch.py l.1994 to 2000, MEASURED by read). X2-1-B3 (S3-2 fail), X2-3-B4 (S6-3 fail), X2-5-B3 (S6-5 fail) and X2-5-B4 (S3-3 fail) plant a state no accepted record can hold. The branches stay; FIX 5 re-plants them.
4. **Every marked branch was already deleted at P1 (19/19).** The extra branch per check below is an unmarked branch or a plausible-defect plant on live code.

## 1 Re-runs

| Run | Result | Seconds |
|---|---|---|
| empty_record.md | 6/6 fail by cause "row absent: ..." (X2-1 R2-6, X2-2 R2-1, X2-3 R2-4, X2-4 R2-7, X2-5 no citation, X2-6 no Cited values line), exit 1 | 0.3 (MEASURED) |
| no_such.md | 6/6 fail "record missing", exit 1 | 0.0 (MEASURED) |
| z_record.md on live docs/sketches | X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 deferred; exit 0 | 17.8 (MEASURED) |
| --controls | Z 8/8 clean, B 20/20 fired, 0 mismatches, exit 0 | 104.2 (MEASURED) |

TMP (`D:\Unleashed Robotics\_scratch\cutjig\tmp`) entries: 1 before and 1 after each run, and after both probe scripts (MEASURED; the entry is `mpl`). The `step2chk_*` root is removed in `finally` and by atexit. No `__pycache__` under research/sean/cr_scratch/ after the runs (MEASURED). Probe drivers and logs: `D:\Unleashed Robotics\_scratch\cutjig\open2\p2s\` (probe.py, probe2.py, probe_results.json, probe2_results.json, controls.json, controls.log); probe copies were removed at exit. No check_sketch.py --controls run.

## 2 Per check and branch

Literals: no check holds a value of an accepted file (MEASURED by read of l.203 to 556). Names held as literals: key names `jackscrew.nominal`, `jackscrew.lead`, RPT item `pcr_margin` and its `"; two-screw"` separator, chain check ids S3-3 and S6-3 to S6-7 (from the Detail 2 X2-5 definition), member families rail, carriage, ring_ear. These are names, not values. Accepted.

| Check | Reads files | Bs plausible, fire on reason and count | Empty record red by cause | Extra deletion or plant (P2S, MEASURED) |
|---|---|---|---|---|
| X2-1 | yes (keys_read, s3_spec S3-2 block, RPT pcr_margin) | B1, B2, B4 yes; B3 implausible (correction 3) | yes | Case-absent branch of margin_missing deleted, plant: `stall_up 10.34` dropped from the floating segment. Original: fail, margin_missing 1. Deleted: **pass**. --controls --only X2-1 on the deleted copy: Z 1/1, B 4/4. Silent pass, no control sees it (FIX 1). |
| X2-2 | yes (sync_callout label key, keys_read) | B1 yes | yes | sync_callout guard deleted, plant: row renamed in the spec copy. Original: fail "has no sync_callout row with keys". Deleted: crash (AttributeError), red. No B owed. |
| X2-3 | yes (s6_spec ids, S6-3 listed, S5 allocation) | B1, B2, B3 yes; B4 implausible (correction 3) | yes | s5_format branch deleted, plant: s5_checks_r1.json accepted without `allocation`. Original: fail, s5_format 1. Deleted: **pass**. Silent pass (FIX 2). |
| X2-4 | yes (spec rows named `NEMA <n> ...`) | B1, B2 yes | yes | Plant: s3 and s6 spec copies with the `NEMA 23` and `NEMA 17 (iris drive)` rows and the s3 lift rows renamed `Motor ... NEMA <n>` (the s6 liftmotor rows kept their names). Required fell to {17: 3}; R2-7 "NEMA 17 x 6, NEMA 23 x 3" **pass**. The NEMA 23 requirement vanished without an issue (FIX 3). The `if not required` guard deletion was not exercised by this plant (3 roles remained). |
| X2-5 | yes (cited records, --stale stdout, chain checks) | B1, B2, B5, B6 yes; B3, B4 implausible (correction 3) | yes | stale_deps branch deleted, plant: S6 r5 copy deps spec_read s3_spec.yaml sha256 zeroed. Original: fail, stale_deps 1 (reason names s6_checks_r5.json). Deleted: fail, stale_run 1 "--stale exit 1 with no difference parsed". Red via the backstop. --controls --only X2-5 on the deleted copy: 7/7; x1 deleted: 7/7. No B owed for either (red via stale_run; x1 unplantable, correction 2). |
| X2-6 | yes (named record, field path or RPT item) | B1, B2, B3 yes | yes | Text-pool match (RPT text items): P_cr floating printed `1556.0 N` (the K 1.0 segment value) **pass**; required pull-out printed `0.392 N m` (mu 0.15 value) **pass**; printed `0.6 N m` (the ASSUMED holding torque in the same text) **pass**. Any number anywhere in the item text matches (FIX 6). |

## 3 Fixture premise

Committed fixtures: empty_record.md and z_record.md. Neither copies a JSON record. B sketch states are built at run time from copies of the live accepted files, and every sketch-side B locates its target by `latest_accepted` (re-bases on acceptance). Two dependencies on mutable state remain, both the 1.4 DEPS class:

- z_record.md cites `S3 r12`, `S6 r5`, `S1 r14`, `S2 r14`, `S4 r6` in Sketch revision cells and `s3_checks_r12.json`, `s6_checks_r5.json`, `s1_checks_r14.json`, `s1_mass_report_r14.json` in Cited values. Any 2.R acceptance supersedes one; X2-5-Z then fails (correction 1). 2.R is when the suite runs.
- X2-5-B2, B5, B6 call `cite_first(("S1 r14", ...))` and `cite_first(("S3 r12", ...))`: literal revisions. After the Z text is re-based they raise KeyError.

Stable dependencies, accepted: X2-5-B2 needs s1_checks_r10.json superseded (history file), X2-5-B6 needs s1_checks_r0.json accepted false (stub record). Both are immutable by the accept rule.

## 4 X2-3 S5 deferred status

Distinct and visible. `result` is "deferred" (not "pass"), reason "S5 branch deferred to 1.6 close", JSON `branches` {"s6": "pass", "s5": "deferred"}, `s5_record` null (MEASURED, zlive.json). Exit 0 counts deferred with pass by design (docstring l.4 to 5). An S6 issue overrides deferral to fail (`_result` takes issues first, l.168 to 171). Controls X2-3-Z1 (deferred) and Z2 (pass with S5 fixture) pin both states. Accepted.

## 5 P1 items for ruling

1. **S6-3 listed links carry only the c set.** Recommendation: R2-4 Choice names rail_c, carriage_c, ring_ear_c; the Reason states the a and b sets follow by the S6 symmetry premise. No symmetry branch. A symmetry branch would pass a and b tokens on a link list S6-3 never wrote for them, at the cost of a branch, a Z and a B; the a and b rows exist in s6_spec.yaml (rail_a l.2188, carriage_a l.2204, ring_ear_a l.2222, MEASURED) and add no defect class the c set misses.
2. **S5 allocation interface ASSUMED.** Accepted as E1 item 2 carries it to the 1.6 spec. The branch that will meet it first is s5_format, which needs its B (FIX 2).
3. **R2-7 text `NEMA <class> x <n>` ASSUMED.** Accepted. Other phrasings fail closed as count_missing (l.351 to 355); "NEMA 23 x 3+" parses as 3. The record writer uses the form.

## 6 Ceremony and unread slips

Ceremony:
- X2-5 `not_latest` (l.423 to 424): fires only when two accepted, unsuperseded records of one sketch exist, which the accept rule excludes; no B, deletion silent but unreachable. Goes.
- The four result-fail Bs (correction 3): ceremony as planted; FIX 5 turns them into the plausible defect (check id absent after a renumbering, as at the S6-3 rewrite).
- Kept without B: X2-5 x1 (named reason over the stale_run backstop), stale_deps (red via stale_run, MEASURED), stale_run, X2-1 `no screw_* row`, X2-2 and X2-4 spec guards (crash or fail closed).

Slips the record format invites that no check reads:
- A number in a Choice cell without a Cited values line (R2-9 "300 N", R2-6 vendor bar length 911.00, R2-8 0.481 N m) is read by nothing. Systems Engineer checklist line, not code (a script rule trips on counts, designations and K values in Choice text).
- X2-3 passes R2-4 naming one member: Choice "HGR15 rail rail_c" gives deferred, s6 pass (MEASURED). Covered by the checklist (the row names the member set).
- X2-2 is containment: Choice "belt link between the three screws, one motor (one controller, ... no belt rejected)" passes (MEASURED). Low plausibility; options belong in the Options column. NOTE.

## 7 Verdict: FIX (7)

1. **X2-1 case-absent B.** Add X2-1-B5: S3 copy with `stall_up <n>` removed from the drawn-mounting per-screw segment (item value and rows), expect margin_missing 1, substring "case stall_up absent". Measurement: branch deleted, plant passes; controls 5/5 blind (section 2).
2. **X2-3 s5_format B.** Add X2-3-B5: s5_checks_r1.json accepted with no `allocation`, expect s5_format 1, substring "carries no allocation list". Measurement: branch deleted, plant passes (section 2).
3. **X2-4 lost role class.** Add branch X2-4c (role_lost): a class R2-7 names with zero role rows in the accepted S3 and S6 specs gives an issue naming the class. B: s3 and s6 spec copies with the `NEMA 23` rows renamed, R2-7 unchanged, expect role_lost 1, substring "NEMA 23". Measurement: renamed rows dropped the NEMA 23 requirement and X2-4 passed (section 2). Partial loss within a class stays visible in the JSON `roles` field.
4. **Z fixture re-based at run time.** `run_controls` rewrites the X2-5-Z text: each `S<N> r<k>` in Sketch revision cells and each `s<N>_..._r<k>.json` in Cited values to the latest accepted revision in DIR; X2-5-B2, B5, B6 take their source revision from the same map, with no literal `S1 r14` or `S3 r12`. X2-6-Z stays pinned to the cited files. Measurement: S3 r12 superseded in a copy, X2-5-Z fail superseded 1 (correction 1).
5. **Re-plant the four result-fail Bs as check entry absent.** X2-1-B3 removes S3-2, X2-3-B4 removes S6-3, X2-5-B3 removes S6-5, X2-5-B4 removes S3-3 from the copy; substring "result None". Measurement: S3-2 removed gives s3_2_result 1; S6-3 removed gives s6_3_result 1 (plus absent_s6_3_links 3, other kind) and X2-5 chain_check 1 (MEASURED, probe2).
6. **X2-6 anchored match for text items.** A Field naming an RPT text item takes `<item>:<anchor>`; the printed numbers match, in order, the numbers that follow the first occurrence of the anchor in the item text. A text field with no anchor fails as field_absent "text item needs :<anchor>". Z lines: `pcr_margin:P_cr`, `lift_pullout:required pull-out`. Bs: X2-6-B4 P_cr printed 1556.0 N, expect value_mismatch 1; X2-6-B5 Field `pcr_margin` with no anchor, expect field_absent 1. Measurement: three wrong values passed (section 2).
7. **Remove X2-5 not_latest** (section 6). Measurement: no B, unreachable under the accept rule; the 7/7 X2-5 controls do not touch it.

Each new B is shown red on pre-change code by the P1 rule: FIX 1 and 2 by the deletion above; FIX 3, 6 by the probes above (pass where the B expects fail). One fix pass; I re-check the controls tally and the TMP count.

## 8 Gameplan lines to change

1. Detail 2, line 477.
Insert after:
```
Red-first: the script on an empty record fails all six.
```
New:
```
P2S review (research/sean/cr_scratch/step2_software_engineer_suite_review.md): FIX 7 (Bs for X2-1 case absent and X2-3 s5_format; X2-4 lost role class; Z record re-based to the latest accepted revisions; chain Bs re-planted as check absent; X2-6 anchored match for RPT text items; X2-5 not_latest removed). Ruling recommended: R2-4 names rail_c, carriage_c, ring_ear_c, a and b by symmetry in the Reason. Re-run: empty 6/6 red, controls Z 8/8, B 20/20, 104.2 s.
```
(Applies after E1 item 1 at the same anchor.)
