## Tests

| Item | Count |
|---|---|
| Before (pre-15 plan, `step15/report_test_plan_pre15.md`) | 171 |
| Retired | 4 (WD-A3, CA-05, DB-03, F-44) |
| Added | 4 (STE-01 to STE-04) |
| After (tally) | 171 |
| Remapped (covers moved from a cut id to a surviving id) | 24 test-to-id moves, list below |
| Criteria updated | 9 (TH-01, TH-04, CS-02, PQ-12, PQ-13, DL-02, TE-01, FAB-01; Thesis statement block) |

## Word-for-word copies

- Thesis statement block: replaced with locked span L2 of the rebuilt outline (DOCX f9b7200).
- TH-01 claim list: "seven-collet family" to "a family of collets for cores from 90 to 105 mm"; the sled clause takes the DOCX "hold and actuate the drill and its core-severing iris". The thesis does not state seven.
- CS-02 and the P-STALE note: PB.7 no longer states "10 N m"; the KEEP disposition moves to a "10 N m" collet hold in a PB.7 support sentence (F-56, EB-04).
- TE-01: "back cap holding the compound planetary gearbox" to "the compound planetary gearbox contained within the back cap" (P5.2 DOCX; CLAUDE.md example 9).
- DL-02: "flag F3 open for Quinn" to "Quinn's text, P4.3, DOCX f9b7200" (F3 closed, open R1).
- No other criterion, answer-key line or fixture quotes outline text.

## Remaps (cut id: test to surviving id, reason)

- P5.7: F-37 to P5.6 (gearbox paragraph; if-stated gear form). PS-01 already on P5.6.
- P5.8, P5.9: F-34, F-35, PS-03 to P5.6. The stage tooth counts are P5.6 sentences 2 and 3 (DOCX); F-34, F-35 added to the P5.6 facts field. AN-03 already on P5.6.
- P5.10: PS-02, F-38 to P5.6. Q-R5 (gameplan.md:1278) requires the one-piece input spider pins and M6 planet attachments; a P5.6 support sentence carries them.
- P5.11: PS-03 to P5.6; F-39 already on P7.2.
- P5.12: IR-01 already on P5.13; TH-04 on every section opener. Nothing to move.
- P5.14: F-11 to P5.13. Q-R8 and Quinn 2026-12-18 require the 101.5 mm throat for the 100 mm core.
- P5.15: IR-03, F-41 to P5.13 (iris drive paragraph). F-40 already on P5.13; F-30 on P5.4.
- P5.16, P5.17: IR-02 to P5.13. Quinn's P5.13 now states the different-rate actuation and the output spider turning the inner barrel.
- P5.19: DB-02 to P5.18. DB-01 already on P5.18.
- P5.20: F-43 to P5.18 (Quinn 2026-12-18: inner barrel length from the QMOD).
- P6.1: ST-01, F-09, AU-01, TH-04 to P6.2 (section 6 opener now).
- P6.4: F-08, F-06, SR-05 to P6.3. "A threaded wing nut drives a clamp sleeve down to compress the collet" states F-08.
- P6.5: ST-04, F-10, CS-07 to P6.2 (collet holder in its saddle, beside ST-01).
- P7.1: FAB-01 to P7.2. FAB-01 is the Table 1 content; criterion adds "no sentence calls out Table 1". Table 1 caption comment notes it.
- PB.9: F-58 to PB.8. EB-05 (kerf and close time) already on PB.8.
- PB.7 (not cut): facts field F-56 to none. Quinn's PB.7 no longer states 2.1 A, 10.1 N m or the Leadshine citation; F-56 stays in covers for the support sentences. Without this the validator reports "external claim F-56 without its APA citation".
- P1.1 (not cut): WD-A3 dropped from covers.

## Retirements

- WD-A3: Quinn's direction 2026-12-21: no Table 1 call-out.
- CA-05: Quinn's direction 2026-12-21: no Table 1 call-out.
- DB-03: Quinn cut P5.20, DOCX f9b7200, 2026-12-21.
- F-44: Quinn cut P5.20, DOCX f9b7200, 2026-12-21.

## Rows added and amended

- STE group, code STE (IDs STE-01 to STE-04; no clash with ST-01 to ST-04): STE-01 dictionary words (NOTAPPROVED, UNLISTED, POS), STE-02 LENGTH and PARAGRAPH, STE-03 CLUSTER, STE-04 SEMICOLON, CONTRACTION, ING. Run: `python -X utf8 scripts/check_ste.py FILE --project ste_project.json`. Pass: FLAG 0 outside locked spans; each kept non-dictionary word has a Manager-concurred squawk row and a `ste_project.json` entry. WD, A, B, baseline R. Control record: `check_ste.py --controls` 25 PASS, 0 FAIL (run 2026-12-21), row in the Controls table.
- Lock test: PQ-13 amended (I to B): `lockspans.py` exits 0 on the outline and on each report text; outline locked text equals the DOCX paragraph text (15.1 verify pass 0 mismatches of 51); report spans byte-identical to the outline's. A separate row would duplicate PQ-13.
- PQ-12: openers run on the `lockspans.py --strip` copies (open correction 3; on a fully locked outline the plain run reads nothing).
- Section code FAB: "7 Bill of Materials"; TH-04 subsystem list updated. Inputs table: Step 15 R1, R2 and R4 rows.

## Results

- `lockspans.py report_outline.md`: exit 0, PASS 51 spans (`step15/step15_se_lockspans_report_outline.md`). Span text before and after the comment edits: 51 of 51 equal.
- Validator `step15/validate_outline.py`: exit 0, RESULT PASS, 19 of 19 controls PASS (`step15/validate_outline_out.txt`). Tests 171, paragraphs 41 (41 locked), orphans 0, unknown IDs 0, external-citation problems 0, marker problems 0, open detector hits 0, P-OLDNAME 0, P-INTCITE 0. New controls: marker zero, marker known-bad (4 cases), locked-text detector, coverage re-pointed to P5.13 and F-11. Red run on the pre-15 plan and the 15.1 outline: exit 1, 25 orphans and the F-56 citation problem (`step15/validate_outline_red_pre15.txt`).
- Tally `step14.9/tally_report_tests.py --write`: 171 tests, suite checks PASS (0 problems). SEC 97, WD 74; B 103, I 68; R 120, INV 51.
- `citation_watch.py report_outline.md`: 4 citations, 4 paragraphs, 1 per sentence, flags 0; controls PASS.
- `report_outline_validation.md` updated.

## Ceremony for a reporting-copy step

- P-* detectors, KEPT dispositions, WD-A1 and WD-A4 on the outline: every paragraph is locked Quinn text, so they read 0 by construction. They earn their keep on the copy only.
- PQ-15 (topic sentence one claim, no colon): Quinn's topic sentences are locked and final; nothing can be fixed from its output.
- If-stated FACT rows remapped from cut ids (F-06, F-10, F-37, F-41): they gate only what the copy chooses to say.
- CW-02 and CW-03 on the outline: 4 citations, all in Quinn's text.
- The cold read WD-C1 key 8 (iris throat) now rests on a support sentence; Quinn cut its topic sentence.

## Items

- Quinn's cuts leave Required content for support sentences: F-11 (P5.13), PS-02 and F-38 (P5.6), F-58 (PB.8), F-56 and EB-04 (PB.7), F-57 radii (PB.8), TE-02 120-degree mesh (P5.4), F-03 10-degree cone (P6.3). P5.6 carries 10 tests and P6.2 carries 11; both have room for 3 and 4 support sentences under the 6-sentence cap.

Signed: The Software Engineer, 2026-12-21 01:57
