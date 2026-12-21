AMENDED 2026-12-21 (Quinn: "my outline and thesis are locked, not the copy"; no sentence-level review, hands off until the step gate). Gameplan Detail 15 governs. There is no Quinn 15.4 gate. Wherever this file says "approved list", "approved items", "his approved support facts" or "Quinn's 15.4 ruling", read: `step15/step15_engineer_support_sentences.md` (the Engineer's 15.4 support sentences, all of them). The number check passes a number that is in Quinn's locked text or in the source named beside its sentence. The cut-detail check reads `step15/step15_cut_ids_exclusion.md`.

# Step 15 (redo) Manager open: Engineer reporting copy

Date 2026-12-21. Contract: gameplan Detail 15 (Quinn approved the corrected plan 2026-12-21; the 15.4 support-fact checkpoint stays as written). Step folder: `research/quinn/cr_scratch/step15/`.

## Inputs (state at open)

| Item | State |
|---|---|
| HEAD | 23a33a2 (gameplan current for compaction); outline last changed df77ff0 |
| `report_outline.md` | sha256 c65af9b5dcc329f688cf18b48e52f80f8f574273d8a29f938a4975eb7631b9c6; 51 LOCKED spans, 41 ids kept, 17 cut (P5.7 to P5.12, P5.14 to P5.17, P5.19, P5.20, P6.1, P6.4, P6.5, P7.1, PB.9) |
| `report_outline_review.docx` | core.xml modified 2026-12-21T09:30:00Z, last modified by Quinn Morley |
| `report_test_plan.md` | sha256 9e0b11a29273c6111d8d0c2b6a87bdad43cac77c2bc100e5019e9b576185c7f1; 171 tests; id comments in the outline still list pre-Step-15 tests |
| `report_outline_validation.md` | sha256 32ecb2b1d1e49eaf162028f3753b8a0729c436c6cb9dab43f55fe7daaeb5d35c; Step 14.9 r2 record |
| Cut paragraph text | `git show febed71:report_outline.md` (58 ids; the 17 cut ids with their text and old id comments) |
| Known-bad references (attempt 1) | test plan remap: `git show 37d934f -- report_test_plan.md`; copy with cut detail written back: `git show 7555912:report_reporting_copy.md` |
| `ste_project.json` | absent (attempt 1 version reverted) |
| `supplements/ste/ste_dictionary.json` | present, local, gitignored |

## Scope

Write the engineering reporting copy `report_reporting_copy.md` from Quinn's outline and his approved support facts only. Before that: prune the test plan to his outline, squawk the project terms once, and put the support-fact list in front of Quinn. No Writer, Editor or Wave 2 in Step 15 (Steps 16 to 18).

## Binding rulings (Quinn)

1. Quinn's outline decides the content; the test plan follows it. Every test whose covering id was cut is RETIRED, never remapped to another paragraph. Every FACT test whose number is not in Quinn's text is retired. No fact from a cut id enters any output. The copy adds no fact to satisfy a test. Cause of the revert: the Software Engineer remapped 24 tests from cut ids and the Engineer wrote that cut detail back; Quinn: that detail "was only added to pump up the test plan".
2. Quinn's text is copied, never edited. No agent edits text inside LOCKED spans. The outline is locked to Quinn; the only outline change authorized in 15.2 is the id comments (the `<!-- id ... -->` comments outside locked text that list tests), and only to drop retired tests. Quinn's "(Claude: ...)" note: no Table 1 call-out in the text.
3. Our own design claims carry no citations. No internal-file citations in outline, copy or report. External facts cite APA entries in References.
4. Cores are not our business. Bought parts: bolt pattern and fit-changing dimensions only. No hedging, no out-of-scope lists.
5. Stray output: a file an agent writes outside `research/quinn/cr_scratch/step15/` (for example a `cr_scratch/` folder at the repo root from a checker's default `--report` path) is moved by the Orchestrator. No tool change, no finding.
6. STE pilot: measure squawk count, check_ste hits per run, gate cycles, ruling times.
7. Opener check `check_outline_openers.py --identical` runs on `scripts/lockspans.py --strip` copies.
8. `supplements/ste/ste_dictionary.json` is local and gitignored. `ste_project.json` goes at the repo root and is committed. No project terms go into CR-Agents.

## Corrections to the brief

| # | Brief item | Finding | Disposition |
|---|---|---|---|
| C1 | 15.2: run `scripts/tally_report_tests.py` | MEASURED: the shared script reports "FACT row with no file:line or QMOD source" on the own-design FACT rows (F-55 to F-59 and others); its suite check predates the no-citation ruling. The plan's Tally section names the Step 14.9 copy (`research/quinn/cr_scratch/step14.9/tally_report_tests.py`) as the authority; that copy reads PASS today. | The Software Engineer copies the Step 14.9 tally into `step15/` and gates on it; he runs the shared script once for the record. No change to `scripts/`. |
| C2 | Cold-read key (WD-C1) | MEASURED: question 8 (iris throat 101.5 mm) and parts of answers 3 and 6 rest on cut ids (P5.14 iris throat; the 101.5 figure is in no locked span). | Pruned in 15.2 with the rest of the plan. Routed: gameplan Detail 15 to 20, Step 19 line ("copies the 8 questions verbatim") changes to the pruned key count. Owner: Orchestrator, after 15.2 signs. |
| C3 | Checker report paths | `check_ste.py` and `check_plain_order.py` write to `cr_scratch/step{N}_...` at the repo root when `--report` is absent. | Every prompt passes `--report` into `step15/`. Ruling 5 covers a miss. |
| C4 | Candidate retire set | MEASURED (id comments, `febed71` outline against the current outline): 25 tests are named only in cut-id comments: CA-05, CS-07, DB-02, DB-03, F-06, F-08, F-09, F-10, F-11, F-34, F-35, F-37, F-38, F-41, F-43, F-44, F-58, FAB-01, IR-02, IR-03, PS-02, PS-03, SR-05, ST-01, ST-04. | Starting list for 15.2, not the answer. The Software Engineer reads each test's own criterion: a whole-document test (for example SR-05) or a caption test (FAB-01 against Quinn's Table 1 caption) stays when Quinn's kept text carries its subject. Ruling 1 adds the FACT rows on kept ids whose numbers are not in his text. |

## STE pilot baseline (MEASURED by the Manager at open)

`lockspans.py --strip report_outline.md` then `check_ste.py` on the stripped copy, no project file: FLAG 511 (UNLISTED 406 rows, 170 distinct words; NOTAPPROVED 65 rows, 43 distinct words; ING 18; CLUSTER 9; LENGTH 9; POS 3; PARAGRAPH 1; SEMICOLON 0; CONTRACTION 0). All of it is Quinn's locked text and stays as written. Attempt 1 for comparison: 107 group squawks, 21 copy squawks, 6 copy check_ste runs.

Pilot measures, one table in `step15/step15_ste_pilot.md`, written by the Engineer at 15.5 and closed by the Manager at 15.7:

| Measure | Recorded by | When |
|---|---|---|
| Squawk count (group rows 15.3, copy rows 15.5) and rulings (concur, approved alternative) | Engineer, Manager | 15.3, 15.3b, 15.5, 15.6 |
| check_ste FLAG rows per rule, per run (outline run, each copy run) | Engineer | every run |
| Gate cycles (check_ste reruns to 0 open FLAG rows; Quinn 15.4 rounds) | Engineer, Orchestrator | 15.4, 15.5, 15.6 |
| Ruling times (squawk file written to ruling written; 15.4 list sent to Quinn to his answer) | Orchestrator, from spawn and return times | 15.3b, 15.4, 15.6 |

## Sub-steps

| Sub-step | Owner | Prompt | Pass condition |
|---|---|---|---|
| 15.2 Prune test plan and validation to Quinn's outline | The Software Engineer | `step15_prompt_software_engineer.md` | Retire log lists every retired test with id and reason; 0 remaps (no test gains a kept id it did not cover at `febed71`); 0 FACT rows requiring a number absent from Quinn's text; word-for-word copies match the current locked text; id comments list only kept tests; locked text byte-identical before and after (sha256 of the 51 span texts) and `lockspans.py` exit 0; `step15/validate_outline.py` exit 0; Step 15 tally copy `--write` PASS; signed |
| 15.3 Group squawk of project terms | The Engineer | `step15_prompt_engineer_squawk.md` | `step15_engineer_ste_squawks.md`: one row per project term in Quinn's current text, none from cut ids; locked general words listed once, not squawked |
| 15.3b Squawk ruling, `ste_project.json` | The Manager (separate spawn; the Orchestrator spawns the Manager for the ruling with this open file and the squawk file) | this file, section 15.3b | Every row CONCUR or an approved alternative; `ste_project.json` at the repo root in the schema below; rerun of check_ste with `--project` on the stripped outline reads UNLISTED 0 for every concurred word |
| 15.4 Support-fact list for Quinn | The Engineer | `step15_prompt_engineer_support_facts.md` | `step15_engineer_support_facts.md`: every kept id listed, "none" or items; each item self-contained in plain terms with its source; 0 items from a cut id; no test ids. Gate: Quinn strikes or approves (or rules the copy adds nothing) |
| 15.5 Reporting copy | The Engineer | `step15_prompt_engineer_copy.md` (written now, released by the Orchestrator only after Quinn's 15.4 ruling is recorded) | `report_reporting_copy.md`: 51 spans byte-identical to the outline; support text only from the approved list; all checks run with reports in `step15/` (below) |
| 15.6 Copy squawk ruling; checks rerun | The Manager (ruling spawn), then the Engineer (rerun, same prompt, rerun section) | 15.3b rules; `step15_prompt_engineer_copy.md` | Every copy squawk ruled before revision; final check_ste run FLAG 0 outside locked text; reruns PASS |
| 15.7 Close | The Manager | close spawn | Close checks below; accumulator entries for the Manager, Software Engineer and Engineer |

Waves: 15.2 and 15.3 run in parallel (no shared file: 15.2 writes the plan, validation and outline id comments; 15.3 reads a stripped copy). 15.4 runs after 15.2 signs, so the Engineer lists facts against the final id set. 15.5 waits for Quinn. Build agents run in the background (A.3.4).

## 15.3b Manager ruling spec (for the ruling spawn)

Read `step15_engineer_ste_squawks.md`, its check_ste report, and the docstring of `scripts/check_ste.py`. For each row write CONCUR or the approved alternative, in the row. Write `ste_project.json` at the repo root, UTF-8, the format `check_ste.py --project` reads (`load_list` reads the top-level `entries` list; each entry the same schema as `ste_dictionary.json`, source `project`):

```json
{
 "_about": "Project words for the core cutter test jig report: squawked by the team, concurred by the Manager. Read by scripts/check_ste.py --project.",
 "entries": [
  {"word": "leadscrew", "pos": "n", "approved": true, "source": "project", "squawked_by": "The Engineer", "manager_concurred": "15.3", "reason": "Part name; no approved word names it.", "gloss": "Threaded shaft that lifts the sled", "forms": []}
 ]
}
```

`pos` uses the dictionary codes: `n`, `v`, `adj`, `adv`, `prep`, `conj`, `pron`, `art` (comma or slash joins two). A verb or adjective entry lists its permitted forms in `forms`; an approved noun matches its plural without a form. A multi-word term goes in as one entry (the checker matches phrases longest first). One entry per concurred word; an approved alternative adds no entry. Then run `python -X utf8 scripts/check_ste.py research/quinn/cr_scratch/step15/outline_stripped.md --step 15 --project ste_project.json --report research/quinn/cr_scratch/step15/step15_manager_check_ste_outline_project.md` and record UNLISTED before and after. At 15.6 the same spawn type rules `step15_ste_squawks.md` (copy rows) with `manager_concurred` "15.6". Record the ruling start and end times at the head of each squawk file.

## Close check (15.7)

1. Numbers: every number token in `report_reporting_copy.md` outside LOCKED spans and HTML comments is in Quinn's locked text or on his approved 15.4 list. Script `step15/check_copy_numbers.py` (the Engineer writes it at 15.5; the Manager reruns it). Known-bad control: the attempt-1 copy (`git show 7555912:report_reporting_copy.md`) fires; zero control: the stripped outline reads 0.
2. No cut detail: no sentence outside locked text restates a claim of a cut id (`febed71` outline text of the 17 ids); read against the approved list.
3. Locked text: 51 spans byte-identical to `report_outline.md`; `lockspans.py` exit 0 on both files.
4. Openers `--identical` on `--strip` copies: NOTSAME 0, MISSING 0, EXTRA 0.
5. check_ste `--project ste_project.json`: FLAG 0 outside locked text, every squawk ruled.
6. check_plain_order: every FLAG row fixed or kept with a one-line reason; COLON, SEMI, PUNCT, PERSON fixed.
7. citation_watch counts recorded; 0 internal-file citations; every external citation maps to a References entry.
8. Test plan: retire log complete; `step15/validate_outline.py` and the Step 15 tally exit 0 at close; no test requires a fact absent from Quinn's text or his approved list.
9. STE pilot table complete.
10. No file from this step outside `step15/` except `report_test_plan.md`, `report_outline_validation.md`, `report_outline.md` (id comments only), `ste_project.json`, `report_reporting_copy.md`.

## Items routed to later spawns (Orchestrator writes each into the gameplan step that spawns it)

| Item | To | Gameplan location |
|---|---|---|
| WD-C1 key count after the 15.2 prune; the cold-reader prompt copies the pruned key verbatim | Step 19 cold reader | Detail 15 to 20, TDD stage line 19 |
| `ste_project.json` is the `--project` file for every later check_ste run | Writer, Editor, Systems Engineer | Detail 15 to 20, lines 16, 17, 18 |
| Step 16 and 17 test runs use the pruned plan and the Step 15 tally copy | Writer, Editor, Engineer | Detail 15 to 20, TDD stage lines 16, 17 |

## Decisions only Quinn can make

15.4: strike or approve each support fact, or rule that the copy adds nothing beyond his text.
