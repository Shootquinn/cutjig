# Step 16.2 The Software Engineer: report test runner, fixtures, controls, PQ-12 amendment

Date 2026-12-21. Plan `report_test_plan.md` (134 tests). Baseline input `report_reporting_copy.md` (sha256 989b853b...). Not committed.

## 1. Usage

```
python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls
python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py BUILD_SOURCE --plan report_test_plan.md --report PATH [--outline report_outline.md]
```

- Patterns are read from the plan's Detector patterns code block. Case-insensitive except P-ABBR and P-CITE. APA citations (P-CITE) are removed from a sentence before the other patterns run.
- Default reader text: prose and caption sentences, with locked spans, headings, HTML comments and the reference list excluded. Rows whose criterion names more text use more (table below).
- Every normal run executes the controls first and records them in the report. Exit 1 on any A-mode FAIL or control FAIL, 0 otherwise, 2 on a usage error or a malformed LOCKED marker. `--report` is required, so no output lands at a default path.
- X-mode disposition: `<!-- KEEP ROW-ID: reason -->` on the line after a sentence (or at the end of its line) moves that line's hits for that row to the Kept table with the reason.
- Run time on the copy: 0.7 s, controls included.
- Parsing reused: `scripts/lockspans.py` (spans, `--strip`), `scripts/check_plain_order.py` (sentence split), `scripts/check_outline_openers.py` (PQ-12, PQ-15), `step15/validate_outline.py` (term list, P-ABBR allowed list, reference authors, coverage matrix), `step14.9/citation_watch.py` (CW-01), `step15/tally_report_tests.py` (SR-11).

## 2. Rows the runner checks

| Row | Mode | Text scanned | What the runner checks |
|---|---|---|---|
| WD-A1 | A | reader text; locked text read only for definitions | P-ABBR tokens outside the allowed list must be expanded at first use in each `##` section ("ICD (...)" or "... (ICD)"). Tokens that start with a digit and figure or table labels (Figure A1, Table B1) are skipped. An undefined first use inside a locked span is a note, not a hit. |
| WD-A3 | A | reader text incl. locked spans and captions | Each "Figure N" or "Table N" call-out resolves to a caption. Each figure and table except Table 1 is called out. No call-out to Table 1. |
| WD-A4 | A | reader text | Term-list synonym counts (plurals included) read zero. |
| CA-01 | A | id and caption comments | Step 15 validator `coverage()` on the build source: zero orphan tests, zero orphan paragraphs, zero unknown ids. The full validator is not run on a draft (section 6, item 3). |
| CS-01 | X | reader text incl. locked spans, captions, tables | Value-location table from `step13_controls/echo_values.json`: collet range 90 to 105 mm, 500 mm stroke, barrel sizes 6.0 in, 5.5 in and 1/8 in, tooth counts (sun 60 and 20, planets 20 and 40, ring 100, bevel 96, pinion 16), 16 (in) to 1 reduction, 50 mm arm (0.050 m converted). A mismatch is a candidate. The full location table is printed. |
| CS-02 | X | reader text | P-STALE. |
| CS-05 | A | reader text incl. locked spans | The count word before each NEMA 17 or NEMA 23 reads three, or one in a sentence with "each". "stepper motors" reads nine. "DM556 drivers" reads six. |
| CS-08 | A | thesis (first locked span in section 1); body (section 2 to References, locked included) | Each thesis number has a body statement: 30-6060, 90 to 105 mm, geared NEMA 17, 1 m leadscrew, NEMA 23 with the drill, 96-tooth, NEMA 17 with the iris. A thesis numeral with no rule is a hit. |
| CS-09 | A | reader text incl. locked spans, headings, captions, comments | P-OLDNAME. |
| CS-10 | A | reader text incl. locked spans, headings, captions, comments | P-INTCITE. |
| PQ-01, PQ-05, PQ-06, PQ-07, PQ-08 | A | reader text | P-BANNED, P-PUFF, P-ING, P-COPULA, P-DASH. |
| PQ-02, PQ-03 | X | reader text | P-NEGPAR, P-PROC candidates. KEEP comments are honoured. |
| PQ-10 | X | reader text | P-HISTORY candidates. "Repeats a number just given" stays a reader mark. |
| PQ-11 | X | build source and `research/quinn/cr_scratch/**` | `check_plain_order.py --controls` exit 0. A check_plain_order report exists whose title names the build source. The newest report's FLAG count is listed as candidates for the disposition check in the writer and editor logs. |
| PQ-12 | A | `lockspans.py --strip` copies of the outline and the build source, written to a temp folder | `check_outline_openers.check(..., identical=True)`. Zero DIFFERS, EXTRA, MISSING and NOTSAME rows. Zero PUNCT rows on body paragraphs. A PUNCT row on a References entry goes to Kept (amended row, section 4). |
| PQ-13 | A | build source and outline | lockspans parse PASS. Each span id is in the outline and its text is byte-identical. No outline span is missing. |
| PQ-15 | X | PQ-12 openers rows | Outline-side PUNCT rows outside the References section are candidates. The one-claim check stays a reader mark. |
| SR-01 | A | reader text, plus every heading and bold block title | P-HEDGE. A heading or bold block title matching limitation, assumption, not verified, open item, exclusion, future work or scope is a hit. |
| SR-02, SR-03, SR-05, SR-06 | X | reader text | P-SOFT, P-CORE, P-TORQUE, P-TEST candidates. SR-05 adds a note when a hit sentence names the wing nut and carries a number. |
| SR-04, SR-09, SR-10 | A | reader text | P-GEARBOX, P-PROCESS, P-KEY. |
| SR-07, SR-08 | A | every line of the build source (comments, locked spans, references) | P-EMAIL, P-PRIVATE. The DOCX and PDF targets run at Step 19. |
| SR-11 | A | plan | `tally_report_tests.py` exit 0 with zero length-limit criteria. |
| FB-11 | A | reader text incl. locked spans; References | Every parenthetical citation matches P-CITE (a year or n.d. in a parenthesis with a capitalized word that does not match is malformed). Every citation (parenthetical and narrative) has a References entry. Every entry is cited. No source is cited twice in one sentence. Each id paragraph whose facts list an external FACT row carries that row's citation. |
| FB-12 | X | References | Entries in alphabetical order by first author. Entry form is a reader check. Indent and spacing are DOCX checks. |
| CW-01 | A | build source | `citation_watch.py --controls` exit 0. The CW-02 counts and flags on the build source are recorded. |
| FB-01 to FB-10, FB-13, FB-14, PQ-14 | n/a | n/a | NOT RUN: these rows need the DOCX or PDF (Step 19 build). |

## 3. Controls

`python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py --controls > research/quinn/cr_scratch/step16/step16_software_engineer_runner_controls.txt`: exit 0, 80 PASS, 0 FAIL, 1 NOT RUN (DOCX side of SR-07 and SR-08, Step 19).

Fixtures are in `research/quinn/cr_scratch/step13_controls/`: zero.md, bad_tells.md, bad_negpar.md, para_negpar.md, bad_proc.md, bad_hedge.md, para_hedge.md, bad_core.md, para_core.md, bad_gearbox.md, para_gearbox.md, bad_torque.md, para_torque.md, bad_test.md, bad_email.md, bad_process.md, para_key.md, bad_stale.md, zero_abbr.md, bad_abbr.md, zero_cite.md, bad_cite.md, bad_cite_ext.md, bad_echo.md, echo_values.json (CS-01 value table), oldname_zero.md, oldname_bad.md, oldname_para.md, intcite_zero.md, intcite_bad.md, trick_zero.md, trick_bad.md, trick_para.md (PQ-04, manual), pq12_ref.md, pq12_body.md. The controls for WD-A3, WD-A4, CS-05, CS-08, FB-12, PQ-13 and the WD-A1 label case are in-memory strings in the runner. These rows are outside the plan's Controls table, and Principle 9 still requires them.

Two controls failed on the first run and were fixed before any output counted:
- WD-A3: the runner crashed on a caption sentence fragment ("Jig.*"). Fixed in the runner: only the caption sentence that matches the caption form defines a figure or table.
- SR-01 known-bad: the control required the alternative "not tested". P-HEDGE fires on "was not" in the same sentence, which is the leftmost match. Fixed in the control: the planted sentence must fire on any P-HEDGE alternative.

After the baseline, a WD-A1 paraphrase control was added. It confirms that figure and table labels (Figure A1, Table B1) read 0. Without this rule, a call-out written to fix WD-A3 would fail WD-A1.

| Detector | Control | Case | Result | Observed |
|---|---|---|---|---|
| P-BANNED (PQ-01) | zero | zero.md reads 0 | PASS | 0 hits |
| P-BANNED (PQ-01) | known-bad | bad_tells.md fires every alternative (8) | PASS | 8 of 8 fired |
| P-PUFF (PQ-05) | zero | zero.md reads 0 | PASS | 0 hits |
| P-PUFF (PQ-05) | known-bad | bad_tells.md fires every alternative (17) | PASS | 17 of 17 fired |
| P-ING (PQ-06) | zero | zero.md reads 0 | PASS | 0 hits |
| P-ING (PQ-06) | known-bad | bad_tells.md fires every alternative (9) | PASS | 9 of 9 fired |
| P-COPULA (PQ-07) | zero | zero.md reads 0 | PASS | 0 hits |
| P-COPULA (PQ-07) | known-bad | bad_tells.md fires every alternative (5) | PASS | 5 of 5 fired |
| P-DASH (PQ-08) | zero | zero.md reads 0 | PASS | 0 hits |
| P-DASH (PQ-08) | known-bad | bad_tells.md fires every alternative (4) | PASS | 4 of 4 fired |
| P-NEGPAR (PQ-02) | zero | zero.md reads 0 | PASS | 0 hits |
| P-NEGPAR (PQ-02) | known-bad | bad_negpar.md: both sentences fire | PASS | 2 hits on 2 lines: rather than, not just |
| P-NEGPAR (PQ-02) | paraphrase | para_negpar.md: live-Y contrast dispositioned KEEP, 0 candidates | PASS | candidates 0, kept 1 |
| P-PROC (PQ-03) | zero | zero.md reads 0 | PASS | 0 hits |
| P-PROC (PQ-03) | known-bad | bad_proc.md: both sentences fire | PASS | ensur, preserv |
| Trick sentences (PQ-04, manual) | zero | trick_zero.md: 8 items for the reader (reader marks: 0) | PASS | 8 items |
| Trick sentences (PQ-04, manual) | known-bad | trick_bad.md: 8 items for the reader (reader marks: 8) | PASS | 8 items |
| Trick sentences (PQ-04, manual) | paraphrase | trick_para.md: 1 items for the reader (reader marks: 0) | PASS | 1 items |
| P-HEDGE, P-SOFT (SR-01, SR-02) | zero | zero.md: SR-01 PASS, P-SOFT 0 | PASS | SR-01 PASS, P-SOFT 0 |
| P-HEDGE, P-SOFT (SR-01, SR-02) | known-bad | bad_hedge.md: Limitations heading, 'Core retention was not tested.', 'may' fire | PASS | SR-01 2 hits (was not, Limitation), P-SOFT may |
| P-HEDGE, P-SOFT (SR-01, SR-02) | paraphrase | para_hedge.md: top triangle sentence passes | PASS | SR-01 PASS, P-SOFT 0 |
| P-CORE (SR-03) | zero | zero.md (holds the seven-collet sentence) reads 0 | PASS | 0 hits |
| P-CORE (SR-03) | known-bad | bad_core.md fires | PASS | Mines, 12 cores, ± |
| P-CORE (SR-03) | paraphrase | para_core.md passes | PASS | 0 hits |
| P-GEARBOX (SR-04) | zero | zero.md reads 0 | PASS | 0 hits |
| P-GEARBOX (SR-04) | known-bad | bad_gearbox.md fires | PASS | planet retention, investigat |
| P-GEARBOX (SR-04) | paraphrase | para_gearbox.md passes | PASS | 0 hits |
| P-TORQUE (SR-05) | zero | zero.md reads 0 | PASS | 0 hits |
| P-TORQUE (SR-05) | known-bad | bad_torque.md fires | PASS | N m |
| P-TORQUE (SR-05) | paraphrase | para_torque.md passes | PASS | 0 hits |
| P-TEST (SR-06) | zero | zero.md reads 0 | PASS | 0 hits |
| P-TEST (SR-06) | known-bad | bad_test.md fires | PASS | passed, hold test, passed |
| P-STALE (CS-02) | zero | zero.md reads 0 | PASS | 0 hits |
| P-STALE (CS-02) | known-bad | bad_stale.md fires | PASS | 108.585 |
| P-EMAIL (SR-07) | zero | zero.md (every line) reads 0 | PASS | 0 hits |
| P-EMAIL (SR-07) | known-bad | bad_email.md fires | PASS | jig.builder@example.com |
| P-PRIVATE (SR-08) | zero | zero.md (every line) reads 0 | PASS | 0 hits |
| P-PRIVATE (SR-08) | known-bad | bad_email.md fires | PASS | C:\Users, OneDrive, 555-555-0100 |
| P-EMAIL, P-PRIVATE (SR-07, SR-08) | DOCX | DOCX built from zero.md / DOCX with an address in core properties | NOT RUN | Step 19 build |
| P-PROCESS (SR-09) | zero | zero.md reads 0 | PASS | 0 hits |
| P-PROCESS (SR-09) | known-bad | bad_process.md fires | PASS | agent, Step 16 |
| P-PROCESS (SR-09) | paraphrase | para_key.md ('The input spider') passes | PASS | 0 hits |
| P-KEY (SR-10) | zero | zero.md reads 0 | PASS | 0 hits |
| P-KEY (SR-10) | known-bad | bad_process.md fires | PASS | te_spider_in, jig2.drive |
| P-KEY (SR-10) | paraphrase | para_key.md ('The input spider') passes | PASS | 0 hits |
| P-OLDNAME (CS-09) | zero | oldname_zero.md reads 0 | PASS | 0 hits |
| P-OLDNAME (CS-09) | known-bad | oldname_bad.md: each of 5 planted lines fires | PASS | 5 lines: PSRU, Christmas, propeller speed, xmas, the stand |
| P-OLDNAME (CS-09) | paraphrase | oldname_para.md (verb 'stand') reads 0 | PASS | 0 hits |
| P-INTCITE (CS-10) | zero | intcite_zero.md reads 0 | PASS | 0 hits |
| P-INTCITE (CS-10) | known-bad | intcite_bad.md: each of 2 planted lines fires | PASS | 2 lines: params.yaml, release/, bom.md |
| P-CITE and external citation check (FB-11) | zero | zero_cite.md: three APA citations (one group author, one n.d.) with entries, each external row cited: 0 problems | PASS | 0 problems |
| External citation check (FB-11) | known-bad | bad_cite_ext.md: F-54 sentence with its citation removed fires | PASS | References entry never cited; external FACT row F-54 without its APA citation (Avia Semiconductor) in paragraph PX.1 |
| P-CITE (FB-11) | known-bad | bad_cite.md: citation with no entry and '(Morley 2026)' both fire | PASS | citation with no References entry: (Smith, 2020); malformed citation (P-CITE no match): (Morley 2026); References entry never cited: Leadshine |
| P-ABBR (WD-A1) | zero | zero_abbr.md: defined ICD, Prusa XL, V-wheel, V-ridge read 0 | PASS | 0 hits |
| P-ABBR (WD-A1) | known-bad | bad_abbr.md: undefined ICD fires | PASS | ICD |
| P-ABBR (WD-A1) | paraphrase | figure and table labels (Figure A1, Table B1) read 0 | PASS | 0 hits |
| Echo-site audit (CS-01) | zero | zero.md with echo_values.json: 0 mismatches, values located | PASS | 0 mismatches, 2 locations |
| Echo-site audit (CS-01) | known-bad | bad_echo.md: 85 to 105 against 90 to 105 fires | PASS | 85 to 105 mm |
| check_plain_order.py (PQ-11) | zero, known-bad, paraphrase | check_plain_order.py --controls exit 0 | PASS | exit 0 |
| check_outline_openers.py (PQ-12) | zero, known-bad, paraphrase | check_outline_openers.py --controls exit 0 | PASS | exit 0 |
| lockspans.py (PQ-13) | zero, known-bad, paraphrase | lockspans.py --controls exit 0 | PASS | exit 0 |
| citation_watch.py (CW-01) | zero, known-bad | citation_watch.py --controls exit 0 | PASS | exit 0 |
| tally_report_tests.py (SR-11) | zero, known-bad | tally_report_tests.py --controls exit 0 | PASS | exit 0 |
| PQ-12 amendment (check_outline_openers.py) | zero | pq12_ref.md: PUNCT on a References entry only: PASS | PASS | PASS, hits 0, kept 1 |
| PQ-12 amendment (check_outline_openers.py) | known-bad | pq12_body.md: PUNCT on a body paragraph: FAIL | PASS | FAIL, hits 1, kept 0 |
| PQ-13 span identity | zero | lockspans_zero.md against itself: 0 differ | PASS | PASS |
| PQ-13 span identity | known-bad | one word changed inside L1: DIFFERS fires | PASS | FAIL |
| Coverage matrix (CA-01) | zero | report_outline.md: full matrix, no orphans | PASS | orphan tests [], orphan paragraphs [], unknown [] |
| Coverage matrix (CA-01) | known-bad | delete P5.18: F-42 orphaned | PASS | orphans ['DB-01', 'F-42'] |
| Coverage matrix (CA-01) | known-bad | delete the Table 1 caption comment: FAB-01 orphaned | PASS | orphans ['FAB-01'] |
| Coverage matrix (CA-01) | known-bad | planted paragraph with no test: orphaned | PASS | ['PX'] |
| Call-outs (WD-A3) | zero | Figure 1 called, Table 1 not called: PASS | PASS | PASS |
| Call-outs (WD-A3) | known-bad | Figure 2 missing, Figure 1 uncalled, Table 1 called: 3 hits | PASS | call-out to a figure or table that does not exist, Table 1 called out, figure or table never called out in the text |
| Term list (WD-A4) | zero | terms only: 0 | PASS | 0 hits |
| Term list (WD-A4) | known-bad | wingnut, the holder, jackscrews, carriage: 4 hits | PASS | the holder, wingnut, jackscrews, carriage |
| Motor counts (CS-05) | zero | design counts: 0 | PASS | 0 hits |
| Motor counts (CS-05) | known-bad | four NEMA 23, eight stepper motors: 2 hits | PASS | 4 NEMA 23, 8 stepper motors |
| Thesis to body (CS-08) | zero | plan thesis, body with every value: 0 | PASS | 0 hits |
| Thesis to body (CS-08) | known-bad | body with 85 to 105 and 90-tooth: 2 hits | PASS | from 90 to 105 mm, 96-tooth bevel ring |
| Reference order (FB-12) | zero | alphabetical entries: 0 | PASS | 0 hits |
| Reference order (FB-12) | known-bad | swapped entries: 1 hit | PASS | 1 hits |

## 4. PQ-12 amendment (open problem P2)

Row text in `report_test_plan.md` (Pass/fail criterion, Evidence and Primary source cells changed; mode A, severity B and baseline R unchanged):

> | PQ-12 | WD | PQ | Outline openers | `check_outline_openers.py --identical` on the `lockspans.py --strip` copies of `report_outline.md` and the build source reports zero DIFFERS, EXTRA, MISSING and NOTSAME rows and zero PUNCT rows on body paragraphs; a PUNCT row on a References entry does not fail the test, because Quinn's References entries are locked spans copied verbatim by standing ruling and the Prusa Research entry (L50) carries a URL colon (Step 16.2) | Script output, controls exit 0; `run_report_tests.py --controls`: a PUNCT row on a References entry passes (`pq12_ref.md`), a PUNCT row on a body paragraph fails (`pq12_body.md`) | A | B | operational_guide.md A.12.11 rule 6; scripts/check_outline_openers.py; gameplan Detail 15 ruling 7; standing ruling: locked spans copied verbatim (Quinn) | VERIFIED | R |

Controls: pq12_ref.md (PUNCT on the References entry only) gives PASS with 1 Kept. pq12_body.md (PUNCT on a body topic sentence) gives FAIL with 1 hit. On the copy, PQ-12 reads PASS: 51 of 51 matched, the Prusa L50 PUNCT row Kept. No other test row was edited. The Controls table row for check_outline_openers.py was not edited. The new controls are named in the PQ-12 Evidence cell.

## 5. Tally and validator after the amendment

| Command | Exit | Result | Output |
|---|---|---|---|
| `python -X utf8 research/quinn/cr_scratch/step15/tally_report_tests.py report_test_plan.md` | 0 | 134 tests, Suite checks PASS (0 problems) | `step16/step16_software_engineer_tally.txt` |
| `python -X utf8 research/quinn/cr_scratch/step15/validate_outline.py report_test_plan.md report_outline.md` | 0 | 134 tests, 41 paragraphs, orphans 0, 19 controls PASS, RESULT PASS | `step16/step16_software_engineer_validate_outline.txt` |

## 6. Baseline (Principle 10): runner on `report_reporting_copy.md`

`python -X utf8 research/quinn/cr_scratch/step16/run_report_tests.py report_reporting_copy.md --plan report_test_plan.md --report research/quinn/cr_scratch/step16/step16_software_engineer_run_report_reporting_copy.md`: exit 1 (A-mode FAIL on WD-A1, WD-A3 and CS-10). Controls 80 PASS. Output counts.

| ID | Group | Mode | Sev | Result | Hits | Kept |
|---|---|---|---|---|---|---|
| WD-A1 | CA | A | B | FAIL | 10 | 0 |
| WD-A3 | CA | A | B | FAIL | 4 | 0 |
| WD-A4 | CA | A | I | PASS | 0 | 0 |
| CA-01 | CA | A | B | PASS | 0 | 0 |
| CS-01 | CS | X | B | PASS | 0 | 0 |
| CS-02 | CS | X | B | PASS | 0 | 0 |
| CS-05 | CS | A | B | PASS | 0 | 0 |
| CS-08 | CS | A | B | PASS | 0 | 0 |
| CS-09 | CS | A | B | PASS | 0 | 0 |
| CS-10 | CS | A | B | FAIL | 1 | 0 |
| PQ-01 | PQ | A | B | PASS | 0 | 0 |
| PQ-02 | PQ | X | B | PASS | 0 | 0 |
| PQ-03 | PQ | X | B | PASS | 0 | 0 |
| PQ-05 | PQ | A | B | PASS | 0 | 0 |
| PQ-06 | PQ | A | B | PASS | 0 | 0 |
| PQ-07 | PQ | A | I | PASS | 0 | 0 |
| PQ-08 | PQ | A | B | PASS | 0 | 0 |
| PQ-10 | PQ | X | I | PASS | 0 | 0 |
| PQ-11 | PQ | X | B | CANDIDATES | 1 | 0 |
| PQ-12 | PQ | A | B | PASS | 0 | 1 |
| PQ-13 | PQ | A | I | PASS | 0 | 0 |
| PQ-15 | PQ | X | I | PASS | 0 | 0 |
| SR-01 | SR | A | B | PASS | 0 | 0 |
| SR-02 | SR | X | B | CANDIDATES | 2 | 0 |
| SR-03 | SR | X | B | PASS | 0 | 0 |
| SR-04 | SR | A | B | PASS | 0 | 0 |
| SR-05 | SR | X | B | CANDIDATES | 2 | 0 |
| SR-06 | SR | X | B | CANDIDATES | 1 | 0 |
| SR-07 | SR | A | B | PASS | 0 | 0 |
| SR-08 | SR | A | B | PASS | 0 | 0 |
| SR-09 | SR | A | B | PASS | 0 | 0 |
| SR-10 | SR | A | B | PASS | 0 | 0 |
| SR-11 | SR | A | B | PASS | 0 | 0 |
| FB-11 | FB | A | B | PASS | 0 | 0 |
| FB-12 | FB | X | I | PASS | 0 | 0 |
| CW-01 | CW | A | I | PASS | 0 | 0 |
| FB-01 | FB | A | B | NOT RUN | 0 | 0 |
| FB-02 | FB | A | B | NOT RUN | 0 | 0 |
| FB-03 | FB | A | B | NOT RUN | 0 | 0 |
| FB-04 | FB | A | B | NOT RUN | 0 | 0 |
| FB-05 | FB | A | I | NOT RUN | 0 | 0 |
| FB-06 | FB | A | I | NOT RUN | 0 | 0 |
| FB-07 | FB | A | I | NOT RUN | 0 | 0 |
| FB-08 | FB | A | B | NOT RUN | 0 | 0 |
| FB-09 | FB | X | I | NOT RUN | 0 | 0 |
| FB-10 | FB | A | I | NOT RUN | 0 | 0 |
| FB-13 | FB | A | B | NOT RUN | 0 | 0 |
| FB-14 | FB | A | I | NOT RUN | 0 | 0 |
| PQ-14 | PQ | A | B | NOT RUN | 0 | 0 |

Baseline hits:
- WD-A1 FAIL (10): HIWIN (L53), M4 (L53), M3 (L59), T6 (L156, 6061-T6), E0 and E1 (L170), PSU2 (L218), USB (L242), I2C (L260), UCS (L284). All are in support sentences. Quinn's locked first uses of A1 and B1 are figure labels; the runner skips figure and table labels.
- WD-A3 FAIL (4): Figure A1, Table A1, Table B1 and Figure B1 have captions and no call-out. Only Figure 1 is called out (locked L2). A support sentence can add each call-out.
- CS-10 FAIL (1): the file header comment at L3 names `report_outline.md`. This is a text defect in the comment. The 19.4 build source removes comments, but the criterion covers outline comments.
- PQ-11 CANDIDATES: the newest report is `step16/step16_manager_check_plain_order_copy_open.md`, with 6 FLAG rows outside locked text (the 6 kept rows of Step 15). Controls exit 0.
- SR-02 CANDIDATES (2): "approximately" at L200 (255 W) and L206 (1 A).
- SR-05 CANDIDATES (2): "reaction torque" in PB.1 support sentences (L236). This is the Appendix B measurand; no hit is on the wing nut.
- SR-06 CANDIDATES (1): "measured radius" at L278.
- CS-01 PASS: 23 locations, 0 mismatches. The table is in the report.
- CS-08 PASS: all 7 thesis numbers are in the body. PQ-12 PASS (1 Kept). PQ-13 PASS (51 of 51 byte-identical). FB-11 PASS (9 citations, 4 references, all cited). CW-01 PASS (CW-02 record: citations 9, flags 0).
- Invariants on the copy (green at baseline; each has a known-bad control that fires): WD-A4, CA-01, CS-01, CS-02, CS-05, CS-08, CS-09, PQ-01 to PQ-03, PQ-05 to PQ-08, PQ-10, PQ-12, PQ-13, PQ-15, SR-01, SR-03, SR-04, SR-07 to SR-11, FB-11, FB-12, CW-01. The plan's Base column was not changed.

## 7. Test defects and runner limits found (no test row edited; for the Orchestrator)

1. P-ABBR allowed-list gaps (WD-A1). The following are designations, not abbreviations a reader expands. M3 and M4 are thread sizes; M5 and M6 are already allowed. T6 is the alloy temper in 6061-T6. E0 and E1 are RAMPS driver positions; Z does not match. PSU2 is a reference designator; PSU1 is allowed. HIWIN is a maker name, the same class as Prusa. USB, I2C and UCS are true undefined tokens: the Writer or Editor expands them, or the allowed list takes them by ruling. The plan owner rules on the list, and the runner reads the list from the plan.
2. Paragraphs PA.4, PA.6 and PB.6 have support sentences that cite Leadshine (2009) for claims with no external FACT row in their facts list. The only Leadshine row is F-49. The claims are: 7 to 16 mA and 48 mA per line (PA.4), the 20 V minimum (PA.6), and the full holding current (PB.6). Principle 8 wants a FACT row naming the source for each external claim. FB-11 passes, and the runner lists these as notes.
3. The Step 15 validator does not accept a full draft. Its paragraph text is the line above each id comment, which on a draft is the support sentence. Its EB-08 verbatim control and external-citation check then misread (exit 1 on the copy). CA-01 runs the validator's coverage functions only, which read id comments and are valid on a draft. FB-11 carries the external-citation check using full paragraph text.
4. CS-01 value table: "ring" covers both the 100-tooth gearbox rings and the 96-tooth bevel ring gears, so a 96-tooth gearbox ring would not fire. The 6-to-1 bevel ratio and the 2.667 stage ratio are outside the CS-01 list and are not located.
5. CS-08 checks that each thesis number has a body statement anywhere in sections 2 to Appendix B. It does not check the specific section that develops the number. Thesis flag F1 (gearbox "attached to the inner drill barrel" in the thesis against "contained within the back cap" in L14) is a location claim with no number, so CS-08 does not see it. It stays with CS-06 at 19.5 (R10).
6. PQ-10 "zero sentences that repeat a number just given" and PQ-15 "one claim" are reader checks. The runner gives P-HISTORY and PUNCT candidates only.
7. The runner splits sentences per line. A sentence wrapped across two lines is read as two units. The copy and drafts hold one paragraph per line.
8. The Controls table names fixtures outside the runner rows: `zero_fact.md` and `bad_fact.md` (FACT group), and the cold-read controls (WD-C1). They are not written here. Their gates run at Steps 18 and 19.

## 8. Signature

SIGNED, The Software Engineer, 2026-12-21. Runner `--controls` exit 0 with every control line recorded (80 PASS, 0 FAIL, 1 NOT RUN on the DOCX side). Baseline report written. PQ-12 amended with its control. Tally and validator exit 0.
