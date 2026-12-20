# Step 14.9.4 Engineer build record

The Engineer, 2026-12-20. Input: final `report_outline.md` (Writer phase B, then the Orchestrator's PB.7 edit ending "so the logger stops all motors when the core holder torque reaches 9.0 N m."). Not committed.

## Files

| File | SHA-256 |
|---|---|
| `report_outline.md` (input, unchanged) | 38b39e9efe2e6945ca22e21561fafb5f4dd5199145c15fe3fa2e8b8b602ae783 |
| `report_outline_review.docx` (overwritten; Quinn's comments stay in the step14.9 backup) | 89c7a6eebcc7d2d0ca9e04d2f3781626dc5ebe66948ad47b9727552052bb65d8 |
| `report_outline_review.pdf` (5 pages) | 3103b167947a38a6556604aa5c7c69235a3f36bdf0139098434d73c7b8b425be |
| `step14.9/build_review_docx.py` | da79d02468c506409962123d8a1ee5fffddcae6b54a28461764f8a17f62f6c0f |
| `step14.9/review_docx_text.md` (text extracted from the built DOCX) | b8d72178d41a2e6182ffad75828418f3050484ee642c001225262995cee5a91c |
| `report_outline_validation.md` | updated: 45 body paragraphs, 4 References entries, 5 external claims, opener ruling |

## Layout

From Quinn's DOCX (MEASURED, `word/document.xml` and `styles.xml`): Letter, 1 in margins, Times New Roman 12 pt, spacing after 4 pt, line 259/240. Title bold 14 pt centred; byline centred; headings "N. Title" bold, small caps, underlined, keep with next, 12 pt before; thesis tab-indented with no id; body paragraphs tab-indented "ID. sentence"; captions italic, no tab. Added: References with 0.5 in hanging indent (APA 7); closing "Comment Disposition" table, 7 rows (C0 to C4, thesis fact flags F1 and F2). Build: 10 headings, 64 id paragraphs, 6 captions, 4 references.

## Checks

| Check | Result |
|---|---|
| P-OLDNAME (PSRU, propeller speed, Christmas, xmas, stand as part name) over DOCX text | 0 |
| P-INTCITE over DOCX text | 0 |
| Retired-name grep over PDF text | 0 |
| `check_outline_openers.py report_outline.md review_docx_text.md --identical` | 76 of 76 matched; NOTSAME 0, DIFFERS 0, MISSING 0, EXTRA 0; PUNCT 1 (outline line 245, "https:" in the Prusa Research reference). Orchestrator ruling: kept, APA 7 requires the URL and the reference list holds no topic sentences. Recorded in `report_outline_validation.md` check 8 |
| `validate_outline.py report_test_plan.md report_outline.md` | exit 0, RESULT PASS; tests 172, paragraphs 66, references 4, citations 5; orphans 0; detector hits 0; P-OLDNAME 0; P-INTCITE 0; all controls PASS |
| `tally_report_tests.py report_test_plan.md --write` | Suite checks PASS (0 problems) |
| `citation_watch.py` on outline and DOCX text | 5 citations in 5 paragraphs each, 1 per sentence, flags 0; controls PASS |

## Cold read (WD-C1)

The cold reader's prompt (`step14.9_prompt_cold_reader.md`) asked a different question set from the test plan's answer key. Each key question is scored from the reader's answers that address it.

| Key | Reader answer used | Score |
|---|---|---|
| 1 What does the jig do | Q1, Q3, Q5: core held vertical, drill driven down and up, iris severs and holds the core for the lift | Pass |
| 2 How is a core clamped | Q2: collet, wing nut drives the clamp sleeve down the 10-degree cone | Pass |
| 3 Core size range | Q1, Q2: 90 to 105 mm, seven collets, 2.5 mm steps | Pass |
| 4 How does the drill move | Q3: three HGR15 rails, three Tr10x8 jackscrews, geared NEMA 17s | Pass |
| 5 How is the drill turned | Q4: three NEMA 23s, 16-tooth pinions, 96-tooth bevel on the flange | Pass |
| 6 How is the iris actuated | Q6: three NEMA 17s, second bevel, 16-to-1 gearbox, inner barrel against outer | Pass |
| 7 Frame material | Q7: 30-6060 columns and top bars, printed joints, free-standing base (Carlos's elbows not named) | Pass |
| 8 Iris throat | Not asked; mark 11 quotes the 101.5 mm throat but no answer was given | Fail |

Score 7 of 8, PASS (threshold 7). Fix for the next cold read: the cold-reader prompt takes its questions from the test plan's answer key.
