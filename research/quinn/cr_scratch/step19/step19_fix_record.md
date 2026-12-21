## Step 19.8b The Editor: fix record

Input copy: `research/quinn/cr_scratch/step19/report_draft_final_pre_fix.md` (byte copy of `report_draft_final.md` before this round). Lines are `report_draft_final.md` lines; no line count changed.

### Fix rows

| # | Source file | Id | Line | Before | After |
|---|---|---|---|---|---|
| 1 | step19_designer_echo_audit.md | D19-4 | 208 | `\| Supplied part \| Inner barrel \| 1 \| 6061-T6 aluminum tube \|` | `\| Supplied part \| Inner barrel \| 1 \| 6061-T6 aluminum tube, 732.4 mm \|` |
| 2 | step19_designer_echo_audit.md | D19-5 | 386 | `\| Row \| Load cell \| 36 V trunk \|` | `\| Row \| Core holder reaction torque \| 36 V trunk power \|` |
| 3 | step19_software_engineer_final_run.md | AU-04 | 378 | "The result table shows the UCS value adjacent to the specific energy." | Cut. The logger file (release/instrumentation_plan.md lines 79, 93) carries time, trunk values, load-cell force, drill angle and markers; it carries no UCS value, so the "logger output" rewrite would be a new claim. Paragraph PB.10 is now 2 sentences. |
| 4 | step19_software_engineer_final_run.md | CS-06 | 73 | "Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring." | "Three printed sockets on the sled base have the lower pipe ends, and three sockets under the drill mounting ring have the top ends. Each socket has two pipes, and four M5 screws attach it to the sled base or to the drill mounting ring." Source: step19_engineer_figures_r2.md socket table (link_socket_90/210/330, bot on SOLID001, top on drill_ring); release/bom.md lines 129 to 131 (M5 heat-set insert, D6.4 bore, 4 per socket; M5 screws 4 per socket). Paragraph P4.2: 6 sentences. First draft used "take" and "upper" (check_ste NOTAPPROVED 3, LENGTH 1); replaced with "have" and "top". |
| 5 | step19_cold_read_wd_c1.md | WD-C1 mark 4 | 216 | `\| Supplied part \| Iris drive shaft \| 1 \| Aluminum \|` | RETURNED to the Orchestrator, no edit. The part is TB-21, an aluminum hex rod 16 A/F x 81.24 mm between the iris flange hex pocket and the sun shaft hex socket (release/topend/bom.md lines 13, 25, 26). No body sentence names or describes it: the iris drive text (locked L13, L18, L19; P5.6 line 117) names the input sun, the planet carrier and the output spider. The body has no name for the part, and no unlocked body sentence describes it, so both ruled routes need a new sentence or a new claim. Options for a ruling: keep the row as is (WD-C1 PASS stands, the mark is an AU-04 append); or authorize one added clause in P5.6, e.g. "An aluminum iris drive shaft turns the sun shaft." |
| 6 | Ruling 6 | Figure A1 | 298 to 301 | Caption L35 locked, one caption | No edit. |
| 7 | Ruling 7 | numbers | addendum | 96 items | Items 97 (inner barrel 732.4 mm) and 98 (socket counts and four M5 screws per socket) appended to `step19_number_sources_addendum.md`; `step19_approved_numbers.md` rebuilt as 19.1b did: `step17/step17_approved_numbers.md` (198 lines) followed by the addendum, 314 lines. |

### Echo search (A.4 step 6), `report_draft_final.md`

| Key phrase | Hit lines | Disposition |
|---|---|---|
| result table | none | cut at 378 |
| UCS | 378 | the kept sentence |
| socket | 73, 173, 311, 312, 313 | 173 Table 1 "Pipe socket 6" agrees with 3 + 3; 311 to 313 are RAMPS driver sockets |
| pipe end | 73 | fixed sentence |
| 732.4 | 129, 208 | body and Table 1 agree |
| inner barrel | 121, 127, 129, 208 | no length conflict |
| 36 V trunk power | 382, 386, 388 | caption L46 and header agree |
| reaction torque | 330, 382, 386, 388 | caption L46 and header agree |
| Load cell (as a column header) | none | 225, 319 are table rows "Beam load cell" |
| Iris drive shaft | 216 | row 5, returned |

### Self-check run table

| Command | Exit | Result |
|---|---|---|
| `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_final.md > research/quinn/cr_scratch/step19/step19_editor_locked_compare_fix.txt` | 0 | spans 51 / 51; differ 0 |
| `python -X utf8 scripts/lockspans.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_editor_lockspans_fix.md` | 0 | PASS 51 |
| `python -X utf8 research/quinn/cr_scratch/step15/check_copy_numbers.py report_draft_final.md report_outline.md research/quinn/cr_scratch/step19/step19_approved_numbers.md --out research/quinn/cr_scratch/step19/step19_editor_copy_numbers_fix.txt` | 0 | tokens 352; FAIL 0 |
| `python -X utf8 scripts/check_plain_order.py report_draft_final.md --step 19 --report research/quinn/cr_scratch/step19/step19_editor_check_plain_order_fix.md` | 0 | FLAG 0; locked-span flags 6 |
| `python -X utf8 scripts/check_ste.py report_draft_final.md --step 19 --project ste_project.json --report research/quinn/cr_scratch/step19/step19_editor_check_ste_fix.md` | 0 | FLAG 0; locked-span flags 27; project words 237 |
| `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_final.md > research/quinn/cr_scratch/step19/step19_editor_citation_watch_fix.txt` | 0 | identical to the 19.2 output |

### Changed-sentence list (for `step19_prompt_fact_checker_changed.md`, output `step19_factcheck_changed_fix.md`, and `step19_prompt_engineer_close_checks.md` with `_fix` report names)

| Line | Text |
|---|---|
| 73 | Three printed sockets on the sled base have the lower pipe ends, and three sockets under the drill mounting ring have the top ends. |
| 73 | Each socket has two pipes, and four M5 screws attach it to the sled base or to the drill mounting ring. |
| 208 | Table 1 row: Supplied part \| Inner barrel \| 1 \| 6061-T6 aluminum tube, 732.4 mm |
| 378 | Sentence cut: "The result table shows the UCS value adjacent to the specific energy." Paragraph now: "Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa. Each sample comes with an unconfined compressive strength (UCS) value from a laboratory." |
| 386 | Table B1 header: Row \| Core holder reaction torque \| 36 V trunk power |

### Open items

1. WD-C1 mark 4 (Iris drive shaft, line 216): Orchestrator ruling, row 5.
2. Socket screw size: the 19.8a Engineer read 6.4 mm holes and named an M6 clearance size; ruling 4 settles them as M5 heat-set insert bores (release/bom.md line 129). The Fact-Checker sees the line 73 sentences on the changed list.
