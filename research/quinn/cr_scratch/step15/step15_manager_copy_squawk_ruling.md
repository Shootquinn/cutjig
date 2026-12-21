# Step 15.6 Manager ruling: copy squawks

Ruling start 2026-12-21T03:04:57-08:00 (local clock). Ruling end 2026-12-21T03:06:23-08:00 (local clock). Squawk file: `step15_ste_squawks.md` (Engineer, written 2026-12-21T03:03-08:00). Rulings are in its Manager ruling column.

## Rulings

| Measure | Count |
|---|---|
| Squawk rows ruled | 37 |
| CONCUR | 37 |
| Approved alternative | 0 |
| Entries added to `ste_project.json` | 39 (37 concurred rows, plus `box` beside `support box`, plus `cut` (n)) |
| `ste_project.json` entries before | 189 |
| `ste_project.json` entries after | 228 (161 terms, 67 locked general words) |

Row 18 (planet carrier): first ruled ALTERNATIVE ("The output spider holds the planets ..."). Amended to CONCUR on the Orchestrator ruling: Quinn approved line 123 word for word on 2026-12-21 (15.4 file line 87), and the alternative is the relation-verb trick (CLAUDE.md example 9). Entry `planet carrier` (n), gloss "The part of a planetary gear stage on which the planet gears turn". Line 123 stays as written.

Noun-only concurrences (verb stays not approved): screw (TURN or ATTACH), wire (ATTACH or CONNECT), force (PUSH).

## Cut as a noun (open since 15.3b)

CONCUR, `cut` (n), gloss "One core capture by the drill: core cut, cut energy, cut torque". Reason: industry name (STE Rule 1.8); the noun names the measured event in Quinn's locked text (L37, L42) and in the copy. The dictionary approves CUT as a verb only; the entry adds the noun. Locked POS flags "the cut" at lines 234 and 264 clear.

## Builder

`step15/ste_project_build.py` carries the 39 entries in a "Step 15.6" block, `manager_concurred` "15.6", reason and gloss on each. Rebuilt `ste_project.json`; the file parses. `check_ste.py --controls`: 25 PASS, 0 FAIL.

## Rerun

`PYTHONIOENCODING=utf-8 python -X utf8 scripts/check_ste.py report_reporting_copy.md --step 15 --project ste_project.json --report research/quinn/cr_scratch/step15/step15_manager_check_ste_reporting_copy_after_ruling.md`

| Rule | Run 1 (189 words) | After ruling (228 words) |
|---|---|---|
| NOTAPPROVED | 4 | 0 |
| UNLISTED | 64 | 0 |
| ING | 6 | 0 |
| FLAG outside locked text | 74 | 0 |
| Locked-span flags | 31 | 27 |

No FLAG outside locked text. Locked-span flags stay as Quinn wrote them.
