# Step 15.2 sign-off: The Software Engineer

Date 2026-12-21. Contract: gameplan Detail 15 rulings 1, 2, 5, 7; `step15_manager_open.md` C1, C2, C4.

Result: SIGNED.

## Pass conditions

| # | Condition | Evidence | Result |
|---|---|---|---|
| 1 | Retire log complete | `step15_software_engineer_retire_log.md`: 38 retired (ID, scope, group, covering ids at `febed71`, reason), 47 amended (new criterion, reason), 1 added (EB-08) | PASS |
| 2 | 0 remaps | Kept id covers lists against `febed71`: 47 entries (41 paragraphs, 6 captions), gained 0, lost only retired ids | PASS |
| 3 | 0 FACT rows requiring a number absent from Quinn's text | `step15_se_fact_numbers.txt`: 31 FACT rows, 0 missing; known-bad (pre-Step-15 plan) 27 | PASS |
| 4 | Copies match the locked text | Thesis statement section equals span L2; TH-01 lists the L2 claims; F-22 "when the power is off" (P3.3 fix); ST-02 and the P-TORQUE paraphrase fixture carry P6.3 as locked ("to the core"); EB-08 equals span L43 (validator control) | PASS |
| 5 | Id comments list only kept tests | 11 comment lines edited; validator unknown IDs 0 | PASS |
| 6 | Locked spans byte-identical; lockspans exit 0 | `step15_se_locked_hash.txt`: 51 spans, sha256 7a44c215563f354d7f65ca30f81b799c441efbb737b853ecc64a6148ebe10a2e before and after; `lockspans.py --step 15` exit 0, 51 spans; `git diff report_outline.md`: 11 lines, all `<!-- id:` comments | PASS |
| 7 | Validator exit 0 | Red run `validate_outline_red_pre15.txt` exit 1 (orphan EB-08, 15 unknown IDs, 2 facts not in plan); `validate_outline_out.txt` exit 0: orphan tests 0, orphan paragraphs 0, unknown IDs 0, external-citation problems 0, 19 controls PASS | PASS |
| 8 | Step 15 tally PASS | `tally_out.txt`: `--controls` 7 PASS, exit 0; `--write` 134 tests, suite checks PASS (0 problems), exit 0. Shared `scripts/tally_report_tests.py` exit 1 (31 "FACT row with no file:line or QMOD source" lines, own-design rows; open C1), `tally_shared_scripts_out.txt` | PASS |

## Counts

| Item | Count |
|---|---|
| Tests before | 171 |
| Retired at Step 15 | 38 (23 of the Manager's 25 C4 candidates; 15 beyond C4) |
| Amended | 47 |
| Kept unchanged | 86 |
| Added | 1 (EB-08) |
| Tests after | 134 (WD 70, SEC 64; FACT 31) |
| Cold-read key (WD-C1) | 7 questions, pass at 6 of 7 (was 8, pass at 7 of 8) |
| Validation classes | covered 78, run at Step 15 5, cold read 1, post-draft 50 |

C4 candidates kept: FAB-01 (Table 1 caption comment carries it at `febed71`; criterion cut to Quinn's caption and his no-call-out note), SR-05 (whole-document detector, moved to post-draft; KEEP list cut to Quinn's locked torque mentions).

## Validator changes (Step 14.9 copy to Step 15)

1. Paragraph text read from the LOCKED span above each id comment. Forced by the 15.1 format: the Step 14.9 validator read the `<!-- /LOCKED Ln -->` marker as the sentence (citations 0, every paragraph hit P-DASH and P-ABBR).
2. Caption comments `<!-- Figure|Table X (IDs): -->` count as coverage. Forced by cut P7.1: FAB-01 rides on the Table 1 caption comment it carried at `febed71`.
3. SR-05 added to POST_DRAFT. Forced by cut P6.4.
4. `covers: none` reads empty; VERBATIM map EB-08 to PB.7. Forced by the PB.7 retirements and the drop-only outline authorization. Two controls added (PB.7 orphaned without EB-08; EB-08 text equals the span).
5. KEPT: PB.7 P-TORQUE reason restated to the 9.0 N m stop; PB.7 P-STALE entry removed (no 10 N m in Quinn's PB.7); P5.13 P-TORQUE added (Quinn's "high amount of torque").
6. Orphan control moved from P5.14/F-11 to P5.18/F-42; a Table 1 caption control added.
7. RUN_NOW labels name Step 15; WD-C1 label reads Step 19 on the pruned key.

Tally copy: byte-identical to the Step 14.9 copy.

## Open item

PB.7's id comment reads `covers: none | facts: none`. EB-08 is wired to PB.7 in the validator's VERBATIM map because 15.2 may only drop ids from outline comments. Writing `covers: EB-08` into the PB.7 comment needs the Orchestrator's scoped authorization; on that edit the VERBATIM entry is removed. Not blocking.

Routed (Manager C2): Step 19 cold-reader line copies 7 questions, pass at 6 of 7.

## Files

Edited in place: `report_test_plan.md`, `report_outline_validation.md`, `report_outline.md` (11 id comments). Written in `research/quinn/cr_scratch/step15/`: `report_test_plan_pre15.md`, `report_outline_validation_pre15.md`, `report_outline_pre15.md`, `step15_software_engineer_retire_log.md`, `validate_outline.py`, `validate_outline_red_pre15.txt`, `validate_outline_out.txt`, `tally_report_tests.py`, `tally_out.txt`, `tally_shared_scripts_out.txt`, `step15_se_lockspans_report_outline.md`, `step15_se_locked_hash.txt`, `step15_se_fact_numbers.txt`, this file.
