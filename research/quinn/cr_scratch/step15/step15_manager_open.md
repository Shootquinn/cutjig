# Step 15 Manager open: Engineer reporting copy (STE pilot)

Date: 2026-12-21. Step owner: The Manager. Gameplan entry: Detail 15.

## Inputs

- Master: `report_outline_review.docx` (repo root) at commit f9b7200, Quinn's final save. SHA-256 7141b89c26f14e0e596a3be77b82f10c3e6c13c10abbca991e80f39f784d957c. `docProps/core.xml`: modified 2026-12-21T09:30:00Z, last modified by Quinn Morley, revision 25. No comment parts. One change since 0fbd916: P4.2 "provides attachment locations for the lead nuts".
- DOCX content (MEASURED, python-docx read at open): title, byline, 10 headings (1 Thesis Statement to 7 Bill of Materials, Appendix A Electronics, Appendix B Energy Measurement, References), the thesis paragraph (no id), 39 id paragraphs, 6 captions (Figure 1, Table 1, Figure A1, Table A1, Table B1, Figure B1), 4 References entries, and Quinn's direction paragraph "(Claude: we do not need to explicitly call out table 1 ...)".
- HEAD outline `git show HEAD:report_outline.md` (last changed 5a991ff): 58 ids. The working copy of `report_outline.md` is stale (uncommitted LOCKED restore); its copy is `research/quinn/cr_scratch/step14.9/report_outline_pre_r3_restore.md`. The rebuild replaces it.
- Test plan `report_test_plan.md` (171 tests, 5a991ff), `report_outline_validation.md`, Step 14.9 tools in `research/quinn/cr_scratch/step14.9/`: `validate_outline.py`, `tally_report_tests.py`, `citation_watch.py`, `build_review_docx.py`.
- STE: `supplements/writing-guides/ste.md`, `scripts/check_ste.py`, local dictionary `supplements/ste/ste_dictionary.json` (MEASURED counts: 878 approved, 1,317 not approved, 2,195 total), `research/quinn/ste_provisional.md` (local note). `ste_project.json` does not exist yet.
- Design sources for the copy: Fusion `CUT JIG - QMOD.step` (design authority), `release/bom.md` (BOM counts), `release/electrical.md`, `release/instrumentation_plan.md`, `release/topend/`. Our own design claims carry no citation.

## Corrections to the brief

1. Cut ids: 17, not 21 (MEASURED, HEAD outline ids against DOCX ids). The HEAD outline and the working copy each hold 58 ids; the DOCX keeps 41 (P0.1 byline, P1.1 thesis, 39 numbered). Cut: P5.7 to P5.12, P5.14 to P5.17, P5.19, P5.20, P6.1, P6.4, P6.5, P7.1, PB.9. No DOCX id is new.
2. "The outline's term list": `report_outline.md` carries no term list. The project term list is the WD-A4 term list in `report_test_plan.md` (section "Term list (WD-A4)"). The group squawk takes its terms from there, plus the technical nouns `check_ste.py` lists on the rebuilt outline text.
3. `check_outline_openers.py` skips locked spans on both sides. On a fully locked outline the word-for-word opener check reads nothing. Every opener check in this step runs on copies made by `scripts/lockspans.py --strip` (marker lines removed, text kept).

## R5 check: method sync in f9b7200

Result: PASS on every item.
- CR-Agents HEAD is 787d69e. Each of `docs/technical_note.md`, `method/operational_guide.md`, `method/tdd_method.md`, `supplements/writing-guides/reporting-copy.md`, `supplements/writing-guides/ste.md`, `scripts/check_ste.py`, `scripts/ste_extract.py` and the 27 files `scripts/controls/ste_*` is identical to `git show 787d69e:PATH` in CR-Agents after CR removal (34 of 34 SAME; 27 control files on each side).
- `python -X utf8 scripts/check_ste.py --controls`: 25 PASS rows, 0 FAIL.
- `git check-ignore -v supplements/ste/ste_dictionary.json`: `.gitignore:37:supplements/ste/ste_dictionary*.json`.
- f9b7200 changes 36 files: the 34 above, `report_outline_review.docx` and `.gitignore`. Nothing else.

## Rulings in force (Orchestrator R1 to R7, not reopened)

R1. The DOCX at f9b7200 is the master. Thesis flags F1, F2, F3, F5, F6 are closed by Quinn's word. No agent rewords, splits, merges or reorders any DOCX sentence. The reporting copy states design facts in its own support sentences and does not reopen a flag.
R2. The Engineer rebuilds `report_outline.md` from the DOCX by script, word for word. Every DOCX body paragraph (byline, thesis, id paragraphs, captions, References entries) goes inside its own LOCKED span: Quinn's text, copied at his direction. Title and headings are copied word for word outside the spans (checkers skip headings). The id/covers/facts fields carry from the HEAD outline by id. Cut ids drop. Quinn's "(Claude: ...)" paragraph is a direction, not text: it is not copied, and no sentence in the outline or the copy calls out Table 1.
R3. The Software Engineer brings `report_test_plan.md` and `report_outline_validation.md` to the rebuilt outline and signs before the copy starts.
R4. STE pilot: the copy is written in STE approved words plus squawked project words. Group squawk once, from the term list, into `ste_project.json` (repo root; the Orchestrator commits it). The Manager rules each squawk row before revision. Locked text is skipped by `check_ste.py`.
R6. Standing: no citation on our own design claims; external claims cite APA entries in References; cores are not our business; bought parts get bolt pattern and fit-changing dimensions only; no hedging, no caveat lists; BOM counts from `release/bom.md`; the QMOD is the design authority. Output: `report_reporting_copy.md`.
R7. Lean: minutes per check, no probes.

Standing writing rules for every prompt: CLAUDE.md in full, including the Joe Friday directive and "Writing roles and trick sentences" with examples 1 to 9. Example 9 (relation verb): write where one part is relative to another; "holds" or "carries" passes only when it names a load path.

## Sub-steps and spawn order

| Sub-step | Persona | Prompt | Outputs |
|---|---|---|---|
| 15.0 | The Manager | (this open) | this file, the prompts, gameplan Detail 15, Steps row 15, Context Recipes row 15, Current step |
| 15.1 | The Engineer, phase 1 | `step15_prompt_engineer.md` ("phase 1") | `step15/rebuild_outline_from_docx.py`; `report_outline.md`; `step15/docx_text.md`; `step15/step15_engineer_rebuild_record.md` (counts, cut ids with their covers, text changes against HEAD by id); `step15/step15_engineer_check_ste_outline.md`; group rows in `step15/step15_ste_squawks.md` |
| 15.2 | The Software Engineer | `step15_prompt_software_engineer.md` | `report_test_plan.md`, `report_outline_validation.md`, `step15/validate_outline.py`, `step15/validate_outline_out.txt`, `step15/step15_software_engineer_signoff.md` (signed) |
| 15.3 | The Manager, group ruling (runs beside 15.2) | Orchestrator spawn; inputs: this open, `step15_ste_squawks.md`, `ste.md`, the dictionary, `scripts/controls/ste_fixture_project.json` (schema) | ruling column of every group row; `ste_project.json` (repo root); ruling start and end times in the squawk file |
| 15.4 | The Engineer, phase 2 (background) | `step15_prompt_engineer.md` ("phase 2"); starts after the 15.2 signature and 15.3 | `report_reporting_copy.md`; check reports run 1 to k; copy squawk rows; `step15/step15_engineer_copy_record.md` |
| 15.5 | The Manager, copy ruling | Orchestrator spawn; same inputs plus the copy | ruling on every copy squawk row; concurred words added to `ste_project.json`; times recorded |
| 15.6 | The Engineer, phase 3 (revision) | `step15_prompt_engineer.md` ("phase 3") | rulings applied; final check runs; `step15/step15_engineer_ste_pilot.md` |
| 15.7 | The Manager, close | Orchestrator spawn | `step15/step15_manager_close.md`, accumulator entries (Engineer, Software Engineer, Manager) |

15.1 to 15.6 run in this order, with 15.2 and 15.3 in parallel. Engineer phases resume one agent by SendMessage, or respawn with the same prompt and the phase word. No writing wave in this step (Steps 16 and 17) and no Wave 2 (Step 18).

## Done criteria

1. Rebuild. `report_outline.md` is the output of `step15/rebuild_outline_from_docx.py`. The script's compare of each locked span (italic asterisks removed) against its DOCX paragraph (leading tab, id prefix "Pn.m. " and trailing spaces removed) reads 0 mismatches over 51 spans (byline 1, thesis 1, id paragraphs 39, captions 6, References 4). `python -X utf8 scripts/lockspans.py report_outline.md` exits 0. `check_outline_openers.py --identical` on the `--strip` copy against `step15/docx_text.md`: NOTSAME 0, MISSING 0, EXTRA 0. The "(Claude:" paragraph is absent. "Table 1" occurs in reader text only in its caption. The 17 cut ids are absent; each surviving id comment carries id, covers and facts from HEAD.
2. Test plan. Every test that copies outline text word for word carries the DOCX text. Each test whose covering id was cut is remapped to a surviving id or retired with a one-line reason. The plan carries one STE test group (tdd_method: dictionary words, sentence length, noun clusters; run by `check_ste.py --project ste_project.json`), with `check_ste.py --controls` 25 PASS as its control record. `step15/validate_outline.py` exits 0 with every control PASS on the rebuilt outline; tally PASS; `citation_watch.py` on the outline recorded. `report_outline_validation.md` updated. The Software Engineer's signature line is dated before 15.4 starts.
3. Group squawk. Every term-list word and outline technical noun that `check_ste.py` flags has a row in `step15_ste_squawks.md` (word, part of speech, rule hit, first line, cause, approved alternative that does not work) and a Manager ruling. Each concurred word is in `ste_project.json` (fixture schema; `source` "project", `squawked_by`, `manager_concurred` "15", `reason`, `gloss`). The `check_ste.py --project` report header reads "Project words: N" with N equal to the concurred count.
4. Reporting copy. `report_reporting_copy.md` holds every outline paragraph in outline order. Each opens with its LOCKED span copied verbatim from the outline: `lockspans.py` exits 0, and openers `--identical` on the two `--strip` copies reads NOTSAME 0, MISSING 0, EXTRA 0. Support sentences follow `reporting-copy.md`. Each paragraph has 6 sentences or fewer, Quinn's sentences counted. Tables 1, A1 and B1 carry their data; Table 1 counts come from `release/bom.md` with no fasteners. No sentence calls out Table 1. Reader text has 0 internal citations (grep for `params.yaml`, `release/`, `gameplan`, `QMOD`, `.md`, `.py`, `.FCStd`, `step1`, file:line). Each external claim cites a References entry; each References entry is cited at least once; each new external claim has a FACT row naming its reference, and the tally passes. `citation_watch.py` on the copy recorded; any firing gets a Manager root-cause entry at close.
5. STE gate. Final `check_ste.py report_reporting_copy.md --project ste_project.json`: FLAG 0 outside locked spans. Every squawk row carries a Manager ruling before 15.6 opens. Each Manager alternative is in the text.
6. Plain order. Final `check_plain_order.py` on the copy: each FLAG fixed or kept with a one-line reason (reporting-copy.md: never reorder a plain sentence to clear a flag); COLON, SEMI, PUNCT, PERSON 0.
7. Pilot record, `step15/step15_engineer_ste_pilot.md` (Engineer; the Manager reports it at close):
   - squawk count: group rows, copy rows, concurred, alternatives given, per report section;
   - `check_ste.py` hit counts per rule (NOTAPPROVED, UNLISTED, POS, ING, CONTRACTION, CLUSTER, SEMICOLON, LENGTH, PARAGRAPH) for the outline run and for each copy run 1 to k, each run's report kept under its run number;
   - gate cycles: the number of `check_ste.py` runs on the copy from the first draft to FLAG 0, and the number of Manager ruling passes;
   - Manager ruling time per pass (start and end times from the squawk file);
   - locked-span hit counts (Quinn's text, information only).
8. R5 sync check recorded in this open (done above).
9. Gameplan: Detail 15, Steps row 15, Context Recipes row 15 and Current step written at open; the Progress Log row at close (Orchestrator).
10. Accumulator entries at close: The Engineer, The Software Engineer, The Manager.

## Routing

| Item | Owner | Written into |
|---|---|---|
| Outline and copy topic text is locked; the Writer and Editor copy it and never edit it (A.3.2) | Steps 16, 17 | method A.3.2 (standing). Detail 16 and 17 are not edited at this open: the Orchestrator writes it into their opens |
| Writer and Editor run `check_ste.py --project ste_project.json`; ste.md loads with structure.md, style.md and signs_of_ai_writing.md (A.3.2) | Steps 16, 17 | method A.3.2 and A.3.3 (standing); Context Recipes rows 16 and 17 lack ste.md: the Orchestrator adds it at their opens |
| Opener checks on locked text run on `lockspans.py --strip` copies | Steps 16, 17, 19 | Detail 15 (this open). Tool gap for CR-Agents: `check_outline_openers.py --identical` reads nothing on a fully locked outline |
| Pilot record (criterion 7) feeds the CR-Agents STE provisional status | Orchestrator, after the close | `research/quinn/ste_provisional.md` (local note) |

## Items for Quinn

None.
