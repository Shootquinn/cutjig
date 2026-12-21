# Step 15 Manager close: Engineer reporting copy (STE pilot)

Date: 2026-12-21 02:12. Sub-step 15.7. Open: `step15_manager_open.md`.

## Verdict

READY. Done criteria 1 to 10 are met. No blocking item. Two Quinn items below; neither blocks Step 16.

## Check reruns (Manager, 2026-12-21 02:12)

Inputs: `report_reporting_copy.md` SHA-256 dc821912374e84ffd9b5c805aa7eed068156bb2f2ddf462bd753d02e2ce32173 (equal to the copy record); `report_outline.md` SHA-256 e8ff7c3891b6abfdc8398fad2932cc8838a6e2052f248b4da395cace59bb2ef8, equal to HEAD 37d934f; `report_test_plan.md` equal to HEAD; DOCX SHA-256 7141b89c... (equal to the open). Strip copies regenerated in the session scratchpad. Every report path given with `--report`; no `cr_scratch/` folder at the repo root after the runs.

| Check | Command | Result |
|---|---|---|
| STE gate | `check_ste.py report_reporting_copy.md --project ste_project.json` | FLAG 0; locked-span flags 168; Project words: 128 (`ste_project.json` entries 128). Exit 0. Report `step15_manager_close_check_ste_reporting_copy.md` |
| STE controls | `check_ste.py --controls` | 25 PASS |
| Plain order | `check_plain_order.py report_reporting_copy.md` | FLAG 0 (every rule 0, COLON, SEMI, PUNCT, PERSON included); locked-span flags 6. Report `step15_manager_close_check_plain_order_reporting_copy.md` |
| Lockspans, copy | `lockspans.py report_reporting_copy.md` | exit 0, PASS 51 spans. Report `step15_manager_close_lockspans_reporting_copy.md` |
| Lockspans, outline | `lockspans.py report_outline.md` | exit 0, PASS 51 spans |
| Openers, copy | `check_outline_openers.py outline_stripped copy_stripped --identical` | 51 matched of 51; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (Prusa Research URL colon, Quinn's References entry) |
| Openers, outline | `check_outline_openers.py outline_stripped docx_text.md --identical` | 51 matched of 51; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (same URL) |
| Citation watch, copy | `citation_watch.py report_reporting_copy.md` | citations 5, paragraphs 5, flags 0; controls PASS |
| Citation watch, outline | `citation_watch.py report_outline.md` | citations 4, paragraphs 4, flags 0 |
| Tally | `tally_report_tests.py report_test_plan.md` | 171 tests; suite checks PASS, 0 problems |
| Validator | `step15/validate_outline.py report_test_plan.md report_outline.md` | exit 0, RESULT PASS; controls 19 PASS, 0 FAIL; orphans 0, unknown IDs 0, external-citation problems 0, LOCKED marker problems 0, P-OLDNAME 0, P-INTCITE 0; locked paragraphs 41 of 41 |
| Internal citations | grep `params.yaml`, `release/`, `gameplan`, `QMOD`, `.md`, `.py`, `.FCStd`, `step1`, file:line on the stripped copy, comments removed | 0 |
| Table 1 call-out | grep "Table 1" in stripped copy reader text | 1 line, the caption |

The stored `step15/copy_stripped.md` is byte-identical to the regenerated strip. The stored `step15/outline_stripped.md` differs from a fresh strip in the HTML id comments only (the 15.2 remaps); reader text is identical. The validator takes two positional arguments (plan, outline); a bare run raises IndexError.

## Done criteria

| # | Criterion | Status | Evidence |
|---|---|---|---|
| 1 | Rebuild | Met | Rebuild record: 0 of 51 mismatches; lockspans exit 0; openers rerun above; "(Claude:" absent; 17 cut ids absent; 41 id comments |
| 2 | Test plan | Met | Signoff 2026-12-21 01:57, before copy run 1 (02:03); 4 retired with reasons, 4 STE added, 24 remaps; validator and tally rerun PASS |
| 3 | Group squawk | Met | 107 rows, 107 concurred (15.3, 01:52 to 01:55); 105 entries (G13 and G45 need no entry of their own; teeth and leaves have their own entries); header read "Project words: 105" at 15.4 |
| 4 | Reporting copy | Met | 41 paragraphs in outline order, 51 spans verbatim; max 6 sentences on paragraphs with support sentences; Tables 1, A1, B1 with data; internal citations 0; 4 References entries each cited; 0 new external claims beyond F-56 (Leadshine, 2009); citation watch 0 flags |
| 5 | STE gate | Met | FLAG 0 outside locked spans (rerun); every squawk row ruled before 15.6; 0 alternatives named, so none to place |
| 6 | Plain order | Met | FLAG 0; earlier LEFT 4, RIDDLE 1, THIS 1 fixed in text (copy record) |
| 7 | Pilot record | Met | `step15_engineer_ste_pilot.md`, every item present |
| 8 | R5 sync | Met | Recorded in the open |
| 9 | Gameplan | Met | Detail 15, Steps row, recipes row 15, Current step at open; close edits listed below |
| 10 | Accumulator | Met | Engineer, Software Engineer, Manager entries appended |

Criterion 4 note: P1.1, Quinn's thesis, has 11 locked sentences and no support sentence. R1 closes it; the copy adds nothing to it.

## Review of the copy

Read in full (reader text). Support sentences state locations, counts and numbers in STE words. No hedge, no caveat list, no trick sentence (CLAUDE.md examples 1 to 9). Relation verbs in support text name load paths: "Vertical reaction forces are carried" is Quinn's locked text; "The weight of the core goes through the collet into the collet holder" names the load path. The source conflicts in the copy record (Table 1 printed count 49, input planet pins, rod material) carry Orchestrator rulings in `step15_ste_squawks.md`; the copy follows them.

## Quinn items (routed by the Orchestrator; not blocking)

1. Grammar in his locked text. P3.3: "hold the sled when the power off" has no verb after "power". P6.3: "apply an even clamping pressure to core" has no article before "core". The copy carries both as written (R1). A one-word DOCX edit each, at his choice.
2. Facts the copy restored from sentences he cut (Software Engineer item list; each is Required content in the test plan). Quinn confirms whether any was cut on purpose; a deliberate cut retires the test and removes the sentence.
   - F-11 (P5.13): "The iris is at the bottom ends of the 2 barrels and opens to a diameter of 101.5 mm for the 100 mm core."
   - PS-02, F-38 (P5.6): "The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins."
   - F-58 (PB.8): "The iris closes in a minimum of 94 s. Thus, each leaf cuts a maximum of 0.3 mm each time that it goes across the cut."
   - F-56, EB-04 (PB.7): the 2.1 A peak lowest DM556 step (Leadshine, 2009), 10.1 N m from the 3 drill motors at the drill, above the 10 N m collet hold, and the 9.0 N m limit as 180 N on the 50 mm arm.
   - F-57 (PB.8): leaf faces at radii 67.58 mm and 70.75 mm; kerf volume for a 100 mm core.
   - TE-02 (P5.4): "The 3 pinions engage the drill bevel from below, at intervals of 120 degrees."
   - F-03 (P6.3): "The outer surface of the collet is a cone with a half-angle of 10 degrees."

## Stray `cr_scratch/` folder at the repo root: system cause

Two occurrences, one cause. `lockspans.py` (line 146), `check_ste.py` (line 401) and `check_plain_order.py` (line 420) default the report path to `cr_scratch/step{N}_engineer_...` relative to the working directory. That default matches the CR-Agents layout. cutjig uses the per-contributor layout `research/quinn/cr_scratch/` (75d8a30). The Step 15 Engineer prompt gives `--report` for check_ste and check_plain_order and omits it on the two plain `lockspans.py` calls (prompt items 2 and 4), so each parse run wrote its report to a new root folder. It recurs on every step whose prompt omits `--report`.

Fix, two places:
- CR-Agents tool gap (beside the opener gap logged at open): the three checkers take their default report directory from the project, or a parse-only run writes no report file unless `--report` is given. Logged for the Orchestrator to carry to CR-Agents.
- Project prompt line, written into Detail 16 and 17 now: every checker call in a cutjig prompt passes `--report research/quinn/cr_scratch/stepN/...`.

## STE pilot report

Source: `step15_engineer_ste_pilot.md`, `step15_ste_squawks.md`.

- Squawk load: 128 rows (group 107, copy 21). 128 concurred, 0 approved alternatives. Rows by section, group and copy: Thesis 26 and 0, Frame 6 and 0, Linear Motion 2 and 2, Sled 13 and 0, Drill 15 and 6, Core Holder 2 and 2, BOM 4 and 1, Appendix A 19 and 4, Appendix B 18 and 6, term list only 2 and 0. Each concurred word is a part, material, unit, gear-form, rating or call-out name. `ste_project.json`: 128 entries.
- Gate cycles: 6 `check_ste.py` runs on the copy, first draft to FLAG 0. FLAG totals 63, 43, 42, 42, 42, 0. Runs 1 and 2 cleared 20 rows by edits (LENGTH 3, NOTAPPROVED 2, UNLISTED 14, POS 1); run 3 cleared 1 POS; runs 3 to 5 carried plain-order and fact edits only; the 42 rows of run 5 were the 21 copy squawk words awaiting ruling; run 6 followed the ruling with no text change. Manager ruling passes: 2.
- Ruling time: 15.3 group pass, 107 rows, 01:52 to 01:55 (3 min); 15.5 copy pass, 21 rows, 02:07 to 02:10 (3 min).
- Locked-span hits (Quinn's text, information only): 511 on the outline with no project file; 168 on the copy with 128 project words; 47 of 51 spans with at least 1 hit.
- Cost per writing wave: 1 squawk table, 1 ruling pass of about 3 min, and 1 rerun after the ruling.
- `ste_provisional.md` watch items: squawk load is light (3 min per pass), so the fallback (UNLISTED and NOTAPPROVED advisory) is not needed. The gate adds one ruling pass and one rerun per wave. Prose stiffness is not measurable in Step 15: no Writer ran. Steps 16 and 17 are the first Writer and Editor runs under STE.
- Verdict: STE stays on, as a full gate, for Steps 16 to 18. Writer and Editor squawk new words as rows; the Manager rules before revision; `ste_project.json` carries forward.

## Routing

| Item | Owner | Written into |
|---|---|---|
| ste.md loads for Writer and Editor; gate `check_ste.py --project ste_project.json`, FLAG 0 outside locked spans; new words squawked for a Manager ruling before revision | Steps 16, 17 | Detail 15 to 20 bullets 16 and 17; Context Recipes rows 16, 17 (this close) |
| Locked text copied byte for byte, never edited; `lockspans.py` exit 0 on each draft | Steps 16, 17 | Detail 16 and 17 bullets (this close); method A.3.2 (standing) |
| Opener checks on `lockspans.py --strip` copies | Steps 16, 17, 19 | Detail 16 and 17 bullets (this close); Detail 15 (open). Tool gap for CR-Agents: `check_outline_openers.py --identical` reads nothing on a fully locked outline |
| Every checker call passes `--report research/quinn/cr_scratch/stepN/...` | Steps 16 to 19 | Detail 16 and 17 bullets (this close). Tool gap for CR-Agents: checker default report path |
| Pilot verdict feeds CR-Agents STE provisional status | Orchestrator | `research/quinn/ste_provisional.md` |
| Quinn items 1 and 2 | Orchestrator to Quinn | This close; Progress Log row "15 close" |

## Gameplan edits (this close)

Steps row 15 status; line 19 Current step; Detail 15 to 20 bullets 16 and 17; Context Recipes rows 16 and 17; Progress Log row "15 close". Nothing else.

## Accumulator

Entries appended for The Manager, The Software Engineer and The Engineer; header date updated.
