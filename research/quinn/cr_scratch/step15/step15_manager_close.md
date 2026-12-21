# Step 15.7 Manager close: Engineer reporting copy

Date 2026-12-21. HEAD bcce3cb. Contract: gameplan Detail 15; open `step15_manager_open.md` (AMENDED header governs).

## Verdict: NOT READY

| # | Defect | Owner | Fix |
|---|---|---|---|
| D1 | `report_reporting_copy.md` line 87, "Each support box holds one NEMA 23 drill motor and one NEMA 17 iris motor.", is the relation-verb trick (CLAUDE.md example 9). The 15.4 sentence read "has a mount for"; the 15.5 STE edit changed it to "holds". | The Engineer (15.6b revision brief, `step15_prompt_engineer_revision.md`) | Replace line 87 with "One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box." Rerun check_ste `--project`, check_plain_order, number check, lockspans, openers. Manager scratch run on the fixed copy: check_ste FLAG 0 outside locked text, plain order 6 (same kept rows), numbers 132 tokens FAIL 0, lockspans PASS 51. |
| D2 | Routing: two of the three items the open routes are not in the gameplan step that spawns them (section 8). | The Orchestrator | (a) Detail 15 to 20, TDD stage lines 16 and 17: add "Test runs use the pruned `report_test_plan.md` (134 tests) and the tally copy `research/quinn/cr_scratch/step15/tally_report_tests.py`; `scripts/tally_report_tests.py` flags the own-design FACT rows (open C1)." (b) Context Recipes row 18, The Systems Engineer: add `ste_project.json`. |
| D3 | The PB.7 id-comment edit (2953b03) adds a test id. Quinn's 15.2 authorization covers id comments "only to drop retired tests" (open ruling 2); memory rule "outline locked to Quinn" requires his scoped authorization for any outline edit, the Orchestrator included. No authorization is recorded in the gameplan, the open or the commit. | The Orchestrator | Put one item in the Step 15 gate list: "The outline's PB.7 tracking comment (a hidden line, not your text) now names its one test, EB-08, which checks your 9.0 N m sentence word for word. Approve the comment, or the comment goes back to 'covers: none' and the validator keeps the link." |

D1 is a defect in the deliverable. D2 and D3 are pre-gate actions for the Orchestrator. D1 is one sentence; its pass condition is the rerun set named in its row.

Common cause (D1 and 15.6 row 18): two STE substitutions in one step went to HOLD for a mounting or carrier relation (line 87 in the copy; the Manager's own first row 18 alternative, "The output spider holds the planets"). STE pressure toward approved verbs drives the relation-verb trick. Process fix, routed in section 8: every brief that rewords to STE (Steps 16, 17, 19, and squawk rulings) carries "an STE substitution never uses HOLD, CARRY, CONTAIN or SUPPORT for a mounting or spatial relation; use ATTACH, IN, ON with the location".

## 1. Open close check

| # | Item | Evidence | Result |
|---|---|---|---|
| 1 | Numbers | `check_copy_numbers.py report_reporting_copy.md report_outline.md step15_engineer_support_sentences.md --out step15/step15_manager_copy_numbers_close.txt`: exit 0, 132 tokens, FAIL 0. Known-bad (attempt-1 copy, `git show 7555912`): exit 1, 237 tokens, FAIL 8. Zero (outline as copy): exit 0, 0 tokens. Source trace in section 3. | pass |
| 2 | No cut detail | Section 2: 0 restatements in 94 sentences. | pass |
| 3 | Locked text | Section 4: 51 of 51 span hashes identical to the outline; lockspans exit 0 on both files. | pass |
| 4 | Openers | `check_outline_openers.py --identical` on `--strip` copies (`step15_manager_openers_close.md`): exit 1 on PUNCT 1 (Prusa URL colon, standing ruling); NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0; 51 of 51 matched. | pass |
| 5 | check_ste | `step15_manager_check_ste_close.md`: exit 0, FLAG 0 outside locked text, 27 locked-span flags, 228 project words. Copy squawks 37, ruled 37. | pass |
| 6 | Plain order | `step15_manager_check_plain_order_close.md`: exit 0; FLAG 6 outside locked text (FRONTED 1, PASSIVE 1, RIDDLE 1, LEFT 3), each kept with a one-line reason in `step15_engineer_copy_record.md`; COLON 0, SEMI 0, PUNCT 0, PERSON 0. The 6 locked-span rows are Quinn's text. | pass |
| 7 | Citations | `step15_manager_citation_watch_close.txt`: exit 0, 4 controls PASS, citations 9 in 9 paragraphs, flags 0. Internal-file citations 0. The 9 citations (Prusa Research n.d. 2, Leadshine 2009 4, Texas Instruments 2022 2, Avia Semiconductor n.d. 1; 4 in locked text, 5 in support sentences) each map to a References entry. | pass |
| 8 | Test plan | Retire log complete (38 retired, 47 amended, 1 added, 0 remaps; SE signoff items 1 to 7 PASS). `validate_outline.py report_test_plan.md report_outline.md`: exit 0, 134 tests, orphans 0 both ways, unknown 0, 19 controls PASS (`step15_manager_validate_outline_close.txt`, identical to `validate_outline_out_pb7.txt`). Step 15 tally: exit 0, suite checks PASS (`step15_manager_tally_close.txt`). | pass |
| 9 | STE pilot table | Closed by the Manager in `step15_ste_pilot.md`: copy rows ruled 37 (CONCUR 37), runs 2 and 3 FLAG 0, gate cycles 2 official runs, 15.6 ruling time 03:04:57 to 03:06:23 (about 3 min), 15.4 row n/a (no Quinn gate). | pass |
| 10 | Files outside `step15/` | `git diff --name-only 23a33a2 HEAD` outside `step15/`: `report_outline.md`, `report_outline_validation.md`, `report_reporting_copy.md`, `report_test_plan.md`, `ste_project.json`, `research/quinn/gameplan.md` (Orchestrator record). No `cr_scratch/` at the repo root. The partial-run stray was moved by the Orchestrator (f0d7fd6, ruling 5). | pass |

## 2. Cut sentences

Every non-locked sentence (94, lines 15 to 284) read against the 17 sentences in `step15_cut_ids_exclusion.md`. Restatements: 0.

Near neighbours, each a different claim:
- Line 117 (stage ratios 2.667 and 6) uses the tooth counts of cut P5.8 and P5.9. Those counts are in Quinn's locked L18; the ratios derive from his text.
- Line 123 "output spider is the planet carrier of the output stage": P5.10 names the input spider and its pins; P5.17 the close action. Quinn approved line 123 word for word.
- Line 129 PTFE sleeve: P5.11 names PTFE thrust washers in the gearbox.
- Line 143 wing nut on the collet holder thread: P6.4 claims the thread's compressive load; line 143 states location only.
- Line 156 jigsaw and full-size templates for the plates: P5.20 names barrel drilling guides and saw-cut jigs.
- Line 248 air close at 30 rpm: PB.9 claims the 94 s close time and 0.3 mm crossing depth; neither number is in the copy.
- Line 278 29,500 mm3 for a 100 mm core: P5.14 claims the 101.5 mm iris throat; not in the copy.

## 3. Number trace

Each non-locked number read in the source named beside its sentence in `step15_engineer_support_sentences.md`.

| Copy line | Numbers | Source read | Result |
|---|---|---|---|
| 28 | 1540, 980 | `step13_fact_check.md` line 48 (QMOD columns 1540, top bars 980); `release/bom.md` column, top_bar | match |
| 28 | 120 degrees | `ASSEMBLY.md` line 7, azimuths 150, 30, 270 | match |
| 28 | 952, 644 | `release/bom.md` t_crossbar 952, t_stem 644 | match |
| 28 | 914 by 914 | `ASSEMBLY.md` line 19, plywood 914.4 square | match (rounded) |
| 34 | M6, roll-in T-nuts | `release/bom.md` M6 rows, PZRT 3030 roll-in | match |
| 40 | 0.3 mm | `ASSEMBLY.md` line 41, column top 0.3 clear, no bolt in the column | match |
| 53 | 1200, 200, HGR15, HGH15CA, M4 | `release/bom.md` rail, Linear rail, Rail block, M4 drop-in T-nut; `ASSEMBLY.md` line 20 inboard face | match |
| 59 | Tr10x8, 8 mm, 0.08 mm, four M3 | `release/bom.md` Lead screw Tr10x8; Lead nut "4 x M3 into the stabilizer ring"; 8 / 100 = 0.08 | match |
| 73 | 599 by 587, 722, M5 | `step13_fact_check.md` line 26 (598.66 x 587.12, link pipe 722.0); `release/bom.md` link_pipe, M5 x 25 and M5 x 16 link socket rows | match |
| 73 | two PLA halves | `params.yaml` te_barrel.collar "printed PLA collar, two halves" | match |
| 79 | four M6, two bushings | `release/topend/bom.md` TB-30 "4 per lobe", TB-08; `release/bom.md` bushing "2 per box" | match |
| 93 | 236 | `step13_fact_check.md` F-33 row, QMOD te_backcap OD 236.0; `release/topend/bom.md` TB-11 one-piece PLA | match |
| 99, 162 | 336.5, 3.5 | `step13_fact_check.md` F-29 row, 336.54; `params.yaml` te_bevel.m 3.5 | match |
| 105 | 120 degrees, 12 mm, 6-to-1 | `params.yaml` te_pinion.azimuths_drill 90, 210, 330; `release/bom.md` coupling 8 to 12; z_gear 96 / z_pinion 16 | match |
| 111 | 74, 12.7, 302, 90-degree | `params.yaml` te_race n_balls 74, ball_d 12.7, pitch_d 302.0, groove_angle 90.0 | match |
| 117 | 2.667, 6, 16 | Quinn's L18 tooth counts: 1 + 100/60, 1 + 100/20 | match |
| 123 | four leaves | `step13_fact_check.md` line 32 (QMOD four leaves); `params.yaml` iris.leaf_count 4 | match |
| 129 | 3.0, 0.175 | `params.yaml` te_barrel.sleeve t 3.0, 0.175 radial running clearance, epoxy-bonded | match |
| 129 | 790.5, 732.4 | `release/bom.md` outer saw 790.5; `step13_fact_check.md` line 38 QMOD 732.41; Quinn's F-43 ruling (gameplan line 1043, QMOD value) | match |
| 137 | 1.5, 1.0, 112 | `params.yaml` collets grip_window_lo -1.5, grip_window_hi 1.0; `step13_fact_check.md` line 31, collets 112.0 long | match |
| 143 | 230 | `params.yaml` wingnut.span 230; `step13_fact_check.md` line 48 (230.4 tip to tip) | match |
| 156 | 12 mm 6061-T6, templates | `release/bom.md` drill_ring "6061-T6 plate 12", jigsaw templates 1:1 | match |
| 170 | X, Y, Z, E0, E1 | `release/electrical.md` Socket map | match |
| 176 | 2.1 A, 2.7 A, 1/8, 1,600 | `release/electrical.md` lines 52, 53, 55 | match |
| 188 | 7 to 16 mA, 48 mA, six of eight | `release/electrical.md` lines 34, 47 (spare 7B, 8B) | match |
| 194 | 12, 0.9, 5, 680, 9.0, 55 mW | `release/electrical.md` line 35 | match |
| 200 | 20 V, 9.7 A, 349 W, 255 W, 5 A, 3 A | `release/electrical.md` lines 12, 15, 21 (349.2 W) | match |
| 206 | 1 A, 5 A | `release/electrical.md` line 14 | match |
| 236 | 0.050 m | `release/instrumentation_plan.md` line 129, r = 0.050 m | match |
| 248 | 30 rpm, 2.2 J | `release/instrumentation_plan.md` lines 111, 173 | match |
| 254 | 0.2, 1, 2, 4, 8 kg | `release/instrumentation_plan.md` line 113 | match |
| 260 | 9.7 A, 97 mV, 163.84 mV, 0x40 | `release/instrumentation_plan.md` line 73; `release/electrical.md` line 77 | match |
| 266 | full current at standstill | `release/electrical.md` line 20 (SW4 ON on all six drivers) | match |
| 272 | 180 N, 50 mm | `release/instrumentation_plan.md` lines 107, 172; 9.0 N m / 0.050 m = 180 N | match |
| 278 | 67.58, 70.75, 3.175, 100 mm | `release/instrumentation_plan.md` lines 133, 138 (67.5785, 70.7535; difference 3.175) | match |
| 284 | 1 J/mm3 = 1,000 MPa | `release/instrumentation_plan.md` line 131 | match |

## 4. Locked spans

`python -X utf8 scripts/lockspans.py report_reporting_copy.md --step 15 --report research/quinn/cr_scratch/step15/step15_manager_lockspans_close.md`: exit 0, PASS 51 spans. Outline: exit 0, PASS 51 (`step15_manager_lockspans_outline_close.md`). sha256 per span text: copy against outline 51 of 51 identical; outline against df77ff0 (Quinn's grammar-fix rebuild) 51 of 51 identical. `report_reporting_copy.md` unchanged since ff7179f.

## 5. Check reruns

| Check | Command output | Exit | Counts |
|---|---|---|---|
| check_ste `--project ste_project.json` | `step15_manager_check_ste_close.md` | 0 | FLAG 0 outside locked text; locked-span 27; project words 228 |
| check_plain_order | `step15_manager_check_plain_order_close.md` | 0 | FLAG 6 outside locked text (FRONTED 1, PASSIVE 1, RIDDLE 1, LEFT 3), all kept with reasons; locked 6 |
| lockspans `--strip` (outline, copy) | `step15_manager_outline_stripped_close.md`, `step15_manager_copy_stripped_close.md` | 0, 0 | written |
| openers `--identical` | `step15_manager_openers_close.md` | 1 | PUNCT 1 (standing ruling); NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0 |
| citation_watch | `step15_manager_citation_watch_close.txt` | 0 | 4 controls PASS; citations 9; flags 0 |
| step15 tally | `step15_manager_tally_close.txt` | 0 | suite checks PASS, 0 problems |
| step15 validate_outline | `step15_manager_validate_outline_close.txt` | 0 | 134 tests, 41 paragraphs, orphans 0, unknown 0, 19 controls PASS |
| number check | `step15_manager_copy_numbers_close.txt` | 0 | 132 tokens, FAIL 0 |

## 6. Orchestrator edits

PB.7 id comment (2953b03), `<!-- id: PB.7 | covers: EB-08 | facts: none | ... -->`. Content correct: EB-08 is the only live test on PB.7 (EB-04 and F-56 retired, retire log rows 19 and 45); `facts: none` is correct, because PB.7 has no FACT row left. The comment is outside locked text; span hashes are unchanged. Authority: outside the 15.2 drop-only scope (D3).

Validator control change. Correct. The control "without EB-08 in the plan, PB.7's comment names an unknown id" checks `"EB-08" in unv` and passes on the current outline. Manager known-bad: PB.7 comment set back to `covers: none` gives this control FAIL and RESULT FAIL, so the control detects loss of the comment link. Rerun output is identical to `validate_outline_out_pb7.txt`. Residue: `VERBATIM = {"EB-08": "PB.7"}` stays in the script, and the matrix lists EB-08 as "PB.7, PB.7 (verbatim)". The SE signoff said the entry goes on the comment edit. With the entry removed, the run still reads PASS and the bad-comment case fails three controls. The residue causes no false pass; no fix is needed for the gate.

15.6 row 18 re-ruling (planet carrier, CONCUR). Correct. Quinn approved line 123 word for word (`step15_engineer_support_facts.md` line 67; copy prompt "QUINN 15.4 RULING"). The Manager's first ruling, "The output spider holds the planets", is the relation-verb trick (example 9). The entry is in `ste_project.json` (`planet carrier`, n, 15.6), and the ruling file and squawk row 18 record the amendment.

15.6b skip. Correct. Approved alternatives 0, so the copy is unchanged (no diff ff7179f to HEAD), and every 15.6b rerun is repeated in section 5 with the same results. D1 now gives 15.6b one sentence to apply.

## 7. Trick sentences

Non-locked lines 15 to 284 read against CLAUDE.md examples 1 to 9.
- Line 87: relation-verb trick (D1).
- Line 137, "Each collet holds cores from 1.5 mm under to 1.0 mm over its size.", is not a trick. HOLD here is the clamp function with its range, in Quinn's own word from L2 ("collets to hold cores").
- Other trick types (epigram, dash reveal, negative parallelism, rhythm heading, report-card antithesis): 0.

## 8. Routing

| Item (open) | To | Gameplan location | Carried |
|---|---|---|---|
| WD-C1 key pruned to 7; the cold-reader prompt copies it verbatim | Step 19 cold reader | Detail 15 to 20, TDD stage line 19 ("copies the 7 questions verbatim ... (8 to 7 at 15.2; pass 6 of 7)") | yes |
| `ste_project.json` is the `--project` file | Writer, Editor, Systems Engineer | Context Recipes rows 16 (Writer) and 17 (Editor) carry it; row 18 Systems Engineer does not | partial (D2b) |
| Step 16 and 17 test runs use the pruned plan and the Step 15 tally copy | Writer, Editor, Engineer | Detail 15 to 20, TDD stage lines 16, 17: not present | no (D2a) |
| New (this close): STE substitution never uses HOLD, CARRY, CONTAIN or SUPPORT for a mounting or spatial relation | Writer, Editor, Engineer, Manager squawk rulings | Detail 15 to 20 lines 16, 17, 19; recipe rows 16, 17 | to write (Orchestrator, with D2) |

## 9. Accumulator

Entries appended to `research/quinn/accumulator.md` under The Manager, The Software Engineer and The Engineer.

## Re-close (15.7, after 15.6b)

Date 2026-12-21. HEAD 7a2a66e.

### Verdict: READY

| # | Defect | Evidence | Result |
|---|---|---|---|
| D1 | Line 87 relation-verb trick | `report_reporting_copy.md` line 87 reads "One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box." `git diff ff7179f HEAD -- report_reporting_copy.md`: one line changed, line 87 only. 7a2a66e also changes `build_copy.py` P5.1 to the same sentence and adds the run2 reports. Run2 against the D1 pass conditions: check_ste `--project` FLAG 0 outside locked text, locked 27, project words 228 (`step15_engineer_check_ste_reporting_copy_run2.md`); plain order FLAG 6, rows at lines 59, 79, 248, 254, 260, 266 identical to `step15_manager_check_plain_order_close.md` (diff empty); numbers 132 tokens, FAIL 0 (`step15_engineer_copy_numbers_run2.txt`); lockspans PASS 51; span sha256 51 of 51 identical to the outline (`step15_engineer_locked_compare_run2.txt`); openers `--identical` 51 of 51 matched, NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (Prusa URL colon, standing ruling). Manager rerun: `python -X utf8 scripts/lockspans.py report_reporting_copy.md --step 15 --report research/quinn/cr_scratch/step15/step15_manager_lockspans_reclose.md` exit 0, PASS 51 spans. | closed |
| D2 | Routing | Gameplan at 9a48abd. (a) Detail 15 to 20 TDD stage lines 16 and 17 (gameplan lines 650, 651) carry "Test runs use the pruned `report_test_plan.md` (134 tests) and the tally copy `research/quinn/cr_scratch/step15/tally_report_tests.py`; `scripts/tally_report_tests.py` flags the own-design FACT rows (open C1)." (b) Context Recipes row 18, The Systems Engineer (line 866), lists `ste_project.json`. HOLD/CARRY/CONTAIN/SUPPORT rule: Detail 15 to 20 step lines 16, 17, 19 (lines 642, 643, 645); recipe rows 16 and 17 (lines 862, 863); squawk rulings in the Detail 15 STE pilot line (line 627). Every location in section 8 carries its item. | closed |
| D3 | PB.7 id comment outside the 15.2 drop-only authorization | Orchestrator gate item. Gameplan current-step line (line 19) sends the PB.7 id-comment approval to Quinn's gate. Recorded below as the one gate item. | gate item |

### Gate item for Quinn (one)

1. The outline's PB.7 tracking comment (a hidden line, not your text) now names its one test, EB-08, which checks your 9.0 N m sentence word for word. Approve the comment, or the comment goes back to 'covers: none' and the validator keeps the link.
