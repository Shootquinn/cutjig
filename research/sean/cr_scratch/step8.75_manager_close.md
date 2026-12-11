# Step 8.75 Manager Close (sean): process repair (ruling 20)

Date: 2026-12-11. Tree: HEAD 8ae8d48, no uncommitted changes at read time. Tags: MEASURED (read or run at this close), DERIVED, DECLARED (orchestrator or Sean statement, not re-run here).

## Verdict: NOT READY

Five acceptance items are not met (P-1d, P-2, P-4 sequence, P-5, plus the F-16 and F-17 tests). The build, the release tables and the test files are in place. What is missing is sign-off and evidence: the plan's source gate was never re-graded after its last FAIL, nobody signed the release outline, the evidence file stops at 2026-12-09, and two plan rows have no test file. Each item is a short pass for one persona (section 4). Current step in gameplan.md stays "8.75 process repair".

## 1. Checks rerun at this close

| Check | Result | Tag |
|---|---|---|
| `tests/plan_lint.py` | 154 rows, 0 problems | MEASURED |
| `release/release_check.py` | 0 failures, 31 built parts, printed share 37 of 73 = 50.7 % (the closing line reads "0 failures in 0 of 7 families", the wording flagged in the 8.7 report) | MEASURED |
| `tests/test_release_rows.py`, `test_plan_keys.py`, `test_release_check.py`, `test_plan_lint.py` | 322 passed, 1 skipped (77 s) | MEASURED |
| `tests/test_freecad_finder.py`, `tests/test_step8_assembly_overlap.py` | 43 passed (28 s) | MEASURED |
| Gate set `test_params_bom.py`, `test_release_*`, `test_plan_keys.py`, `test_step8_*.py` | 5183 passed, 0 failed (2026-12-11). Not re-run here (parity and params files need over an hour); the log sits on D: only | DECLARED |
| Full suite before the merge | 118 red: 78 known Step 3 to 7 (plan F-24), 35 in `tests/test_topend.py` (Quinn's 12.6.6 and 12.6.7 outputs absent), 5 in `test_params_bom.py` (fixed since) | DECLARED (step8.75_engineer_consolidate2.md) |

## 2. Acceptance table

| Item | Done when | Verdict | Evidence or gap |
|---|---|---|---|
| P-1a | Finder and `preflight_check`; F1 to F7 red then green; miss raises with folders | MET | `tests/test_freecad_finder.py` passes; step8.75_engineer_finder.md (20 failed, 1 passed, 6 errors, then 27 passed); no new report says "not installed" without a folder list (grep: manager_open and plan_b only, both quoting the old claim) |
| P-1b | 34 designs as FCStd; parity within 0.1 %; Body per design except the proxy parts | MET | 34 `parts_cache/step8/*.FCStd` on disk; `results/probes/step8_fcstd.json` 34 parts, 266 instances, 0 with XOR above 1e-5 (step8.75_engineer_consolidate.md, 2026-12-10); parity file is in the gate set above |
| P-1c | `step8_assemble.py`, `jig_assembly.FCStd` with App::Links, five poses, ledger, STEP from it, divergence demo | MET | `output/step8/jig_assembly.FCStd` (271 links), `jig_assembly.step`, `results/step8_assembly_ledger.json`; demo in step8.75_engineer_assembly.md (STEP8_ASM_DIVERGED on a +1 mm link and on a changed part, overwrite only under STEP8_ASM_REBUILD=1) |
| P-1d | Loftsman and Topologist sign the pilot pattern and the conversion; findings fixed | NOT MET | Pilot: both PATTERN SIGNED WITH FIXES (5 each), fixes applied, no re-sign file. Conversion: step8.75_loftsman_review.md (1 BLOCK, 6 FIX, 8 NOTE) and step8.75_topologist_review.md (1 BLOCK, 7 FIX) closed by the Engineer in step8.75_engineer_revision_geo.md; neither reviewer re-checked. The file names `step8.75_loftsman_convert.md` and `step8.75_topologist_convert.md` in the open do not exist |
| P-2 | One plan; every row sourced; id map and retire list; SE-reviewed fresh; Fact-Checker source gate passed; NEW rows red first | NOT MET | Plan 154 rows, lint 0 problems, id map `step8.75_se_idmap.json` (1260 ids). SE review: ACCEPT WITH FIXES, recheck RETURN (7 open), recheck2 RETURN (17 open), then step8.75_se_plan_fix.md closed the list; no SE sign-off after it. Source gate: FAILED at 32, 21, 16 and 13 defects (confirm, 2026-12-10 17:36). I checked 13 of 13 confirm defects against the plan and outline text and all read fixed; the Fact-Checker has not graded them. The manager_open names "SOURCE GATE PASSED" as a close condition |
| P-3 | Close file; each persona section has a Cycle 8.x entry; header date moved | MET | This file; accumulator entries written at this close for 8.0 to 8.7 and 8.75, with new Fact-Checker, Writer and Editor sections; header 2026-12-11 |
| P-4 | O and T rows green; comprehension rows green; `release_check.py` green; Designer and Fact-Checker Wave 2 findings fixed | MET (Done-when); sequence NOT MET | `test_release_rows.py` green; banned-code test and cold read O-24 PASS (commit 8158f62 text; step8.75_fact_checker_release.md); Designer 2 BLOCK 14 FIX and Fact-Checker 1 BLOCK 8 FIX closed in step8.75_engineer_revision_rel.md. The TDD order (outline validated and signed, then prose) broke: step8.75_se_outline_validation.md RETURNED 15 gaps; the Engineer closed them in step8.75_engineer_outline_r3.md; prose started with no SE sign-off. No Designer or Fact-Checker re-check of the revised release |
| P-5 | Every 8.6 and 8.7 gate claim in the repo with summary lines, log path, sha256, repo value, status; zero control | NOT MET | `results/step8_gate_evidence.json` (2026-12-09 15:57): 69 rows, 37 copied from D: logs, 11 evidenced in the repo, 21 NOT FOUND; repo compare AGREES 27, DIFFERS 21, n/a 21. Not refreshed after 8.75.18. The 8.75 gate claims (271 links, 296.9 h, 5183 passed, 154 plan rows) have no row. Section 1 above puts the figures I ran into the repo; the 5183 line stays on D: |
| F-16, F-17 (plan) | Close file and accumulator entries tested | NOT MET | Both files exist now; `tests/test_process_repo.py` does not exist. Plan row Y-09 (`tests/test_echo_sites.py`) has no test file either |
| Close conditions | G-1 to G-6 applied; no folderless "not installed" | MET | Steps row 8.75, DN root-cause bullet, finder bullet, Document Structure, Detail 8.7 first line, Gate line, Context Recipes and the 8.75 open Progress row read as the open specifies |

## 3. Wing nut pad ruling: carry to 8.8

Washer and wing nut overlap 1.327 mm3 (3 pads x 0.4425) against `nut.pad_overlap_min` 2.0, designed 2.40. Reason: the pads only hold the washer (0.5 proud) in the nut pocket (`nut.retention`, ASSUMED), the core load runs through the collet and holder, and no rating row or test reads the pad, so the shortfall changes no safety factor; the cause (flat pad box on a round rim, sagitta 0.145 against 0.10 interference) is cited and the fix is a pad-face or floor decision. No file gives a retention force; `results/step8_ratings.json` has no wing nut washer row, and ruling 10 bars a pull test, so a figure would be new arithmetic. Owner: Engineer picks a curved pad face or re-pins the floor with a Design Note that names who ruled; Software Engineer adds the test that reads `nut.pad_overlap_*` and moves the `EXPLAINED` entry (washer/wingnut 1.327) with it. Sean may answer "accept as built" at the gate and the floor moves to 1.3.

## 4. Open rows carried to 8.8

| # | Row | Owner |
|---|---|---|
| 1 | Re-grade the 13 confirm defects and issue SOURCE GATE PASSED or the next list (plan, outline) | Fact-Checker |
| 2 | Sign or return the release outline against O and T rows on the shipped `release/`; re-sign plan after step8.75_se_plan_fix.md | Software Engineer (fresh spawn) |
| 3 | Write `tests/test_process_repo.py` (F-16, F-17) and `tests/test_echo_sites.py` (Y-09; the registry now matches params) and the other plan rows still RED-expected | Software Engineer |
| 4 | Refresh `results/step8_gate_evidence.json`: 21 NOT FOUND and 21 DIFFERS rows get a superseded or FOUND status; add the 8.75 close claims | Engineer |
| 5 | Loftsman and Topologist re-check of the revision (BLOCK-1 stand bolts, tower cap inserts, unseated heads, top_guide sliver) | Loftsman, Topologist |
| 6 | Designer and Fact-Checker re-check of the revised release (wood blocks, lockout wording, glossary) | Designer, Fact-Checker |
| 7 | Wing nut pad (section 3) | Engineer, Software Engineer |
| 8 | Full pytest from the D: venv, and 8.8 hash comparison; 35 `test_topend.py` reds wait for Quinn's 12.6.6 and 12.6.7 outputs; 78 known reds stay rowed (F-24) | Manager (8.8), Quinn for the top end |
| 9 | bom.md Open items OI-1 and OI-2 (bearing and coupling sizes), OI-4 (electrics, now Sean's and Quinn's under DN 63 (x)), OI-5 to OI-21 (fit-up measures) | Sean and Quinn, at the bench |
| 10 | Release `enable lamp` wording (Designer N-10) needs one pass in `release_check.py`, O-15, O-17, O-21 | Engineer, Software Engineer |

## 5. System faults

1. The test plan was revised while changes were landing. The plan went through 171, 160, 148, 154 rows and four Fact-Checker gates (32, 21, 16, 13 defects) while the S-4 apply, D-1, the carrier raise and Wave 2 changed params. Each gate graded a state that was already stale (P-11 mtime, 297.7 against 297.0 h, 110.4 against 111.9 against 114.17 hands hours). The gate never closed.
2. Sign-off steps were skipped when a fix pass landed. The outline validation (15 gaps), the pilot re-sign, the Loftsman and Topologist conversion re-check and the Designer re-check have no closing file; the Engineer's closure table stood in for the reviewer.
3. Evidence went stale at the point it was written. P-5 was done at 8.75.5, before 8.75.18 moved print hours, link counts and ratings; no step carried "refresh evidence" as an exit item after the last build.
4. Gate counts rest on D: logs. The 5183 figure and the 49-minute full-suite run have no repo file; the same defect P-5 was opened to repair.
5. The brief named files that do not exist (`step8.75_loftsman_convert.md`, `test_release_plan.py`, `test_release_order.py`, F-16 and F-17 tests). Agents corrected the names in their reports; the open was not amended.
6. Read-only git was run in three Engineer reports and one Editor report against a no-git brief (disclosed each time; nothing written).
7. Quinn's top-end tests share the repo suite, so every full run carries 35 reds the Sean side cannot fix.

## 6. Gate list for Sean (decisions only he can make)

1. Accept the wing nut pad as printed (floor 1.3 mm3) or order a curved pad face (section 3). Not answered in the Design Notes.
2. Close 8.75 with items 1 to 6 of section 4 carried to 8.8, or hold 8.75 until the Fact-Checker and Software Engineer sign-offs land. The Manager recommends holding; each pass is one spawn.
3. Visual gate: `docs/renders/` holds step8.5 and step8.6 only; no 8.75 pose renders exist. Sean opens the five poses in `output/step8/jig_assembly.FCStd` (Poses sheet, `pose_index` 0 to 4), or the gate reads "visual gate NOT RUN".

Answered already and left off the list: electrics (DN 63 (x)), stand tipping SF 1.88 (DN 63 (w)), wood blocks and board (DN 63 (v)), home switches and padlock (DN 63 (u)).

## 7. Draft one-line note to Quinn (for Sean to send)

Quinn, 8.75 changed these files since 9f00b2c: release/assembly_order.md, basement_hours.md, bom.md, cut_list.md, drilling_templates.md, print_list.md, weld_list.md, gen_release.py, release_check.py, release/templates/ (three PNGs and outlines.json), 24 STEPs under output/step8/ (git diff --name-only 9f00b2c HEAD -- release output/step8; release/topend/ there is yours), and the FCStd files output/step8/jig_assembly.FCStd (271 links) and parts_cache/step8/<part>.FCStd (34); anchor stack is 5 mm lower and the lift rails 5 mm higher (DN 63 (o)), so your anchor top reads 1148.99.

## 8. Counts for the record

Reports read: 8.0 to 8.7 set in cr_scratch (two digests plus the 8.6 and 8.7 closes), 74 step8.75_* files. Plan: 154 rows. Release: 114.17 h hands, 296.9 h printer (margin 3.1), 37 of 73 printed (50.7 %). Assembly: 271 links, 34 FCStd.
