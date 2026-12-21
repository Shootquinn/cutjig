# Step 15.3b Manager ruling: group squawk of project terms

Squawk file: `step15_engineer_ste_squawks.md` (Engineer, written 2026-12-21T02:38:48-08:00). Ruling start 2026-12-21T02:40:01-08:00, ruling end 2026-12-21T02:41:41-08:00. Squawk file written to ruling end: about 4 minutes. Rulings are in the Manager ruling column of the squawk file.

## Rulings

| Measure | Count |
|---|---|
| Squawk rows | 119 |
| CONCUR | 118 |
| Rows with an approved alternative | 4 (1 whole row, 3 verb halves of concurred nouns) |
| Locked general words entered (reason "Quinn's locked text") | 67 |
| `ste_project.json` entries | 189 (122 term entries, 67 locked general words) |

Term entries exceed rows by 3: n.d. is two entries (`n`, `d`), because the checker splits it at the periods; `nut` and `resistor` are entered alone as well as in `wing nut` and `series resistor`, because `lead nuts` and `80 ohm resistors` also appear.

Approved alternatives (for new copy; Quinn's locked text stays as written):

| Word | Ruling | Entry |
|---|---|---|
| feed (v) | Use SUPPLY (v) | `feed` v, forms feeds, fed; reason "Quinn's locked text" (lines 81, 83) |
| drive (v) | Use TURN (v) or OPERATE (v) | Noun `drive` concurred (drive train); Quinn's locked verb uses (45, 59, 77) read as the noun |
| support (v) | Use HOLD (v) | Noun `support` concurred (dictionary gives SUPPORT as TN); locked "supports" (33) reads as the noun plural |
| bolt (v) | Use ATTACH (v) with bolts (STE Rule 1.7) | Noun `bolt` concurred; the row gave v, line 41 is Quinn's locked text |

Flagged rows: `leaves` entered as `leaf` (n) with form `leaves` (the plural rule reads only -s, -es, -ies); `teeth` entered as `tooth` with form `teeth`; `core holder` and `collet holder` entered, no finding, no rename. Phrase plurals carry forms (top bars, bearing blocks, lead nuts, stepper motors, opto inputs, load cells, load-cell, spherical-shell, reaction forces, dead weights), because the checker matches phrases exactly.

Builder: `step15/ste_project_build.py` writes `ste_project.json` (UTF-8, `entries` list, dictionary schema plus `squawked_by`, `manager_concurred` "15.3", `reason`).

## Rerun

`python -X utf8 scripts/check_ste.py research/quinn/cr_scratch/step15/outline_stripped.md --step 15 --project ste_project.json --report research/quinn/cr_scratch/step15/step15_manager_check_ste_outline_after_ruling.md`. Project words: 189. `check_ste.py --controls`: all PASS.

| Rule | Before (no --project) | After |
|---|---|---|
| NOTAPPROVED | 65 | 0 |
| UNLISTED | 406 | 0 |
| POS | 3 | 3 |
| ING | 18 | 16 |
| CONTRACTION | 0 | 0 |
| CLUSTER | 9 | 2 |
| SEMICOLON | 0 | 0 |
| LENGTH | 9 | 9 |
| PARAGRAPH | 1 | 1 |
| Total | 511 | 31 |

The 31 rows after the ruling are all in Quinn's locked text and stay as written: ING 16 (fixturing, severing, standing, cutting, mounting x2, facing, connecting, gearing, using x2, clamping, wiring x2, showing, stepping), LENGTH 9 (lines 33 x2, 39, 49, 51, 53, 65, 95, 105), POS 3 (85 "to level", 95 and 105 "the cut"), CLUSTER 2 (67, 85), PARAGRAPH 1 (line 9, 11 sentences). ING falls by 2 because `bearing` now matches inside `ball bearing` and `bearing block`. CLUSTER falls by 7 because concurred phrases and verbs now break the runs.

## For 15.5 and 15.6

`cut` as a noun (core cut, cut energy, cut torque) is not squawked; the dictionary approves CUT as a verb only, so copy outside locked text flags POS on "the cut". The Engineer squawks it in the copy squawk file at 15.5 if the copy uses it.
