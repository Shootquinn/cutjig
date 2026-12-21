## Copy

| Item | Value |
|---|---|
| File | `report_reporting_copy.md` (repo root), SHA-256 dc821912374e84ffd9b5c805aa7eed068156bb2f2ddf462bd753d02e2ce32173 (MEASURED) |
| Build | support sentences and tables inserted after each LOCKED span of `report_outline.md` by script; spans copied byte for byte (MEASURED, openers `--identical` below) |
| Locked spans | 51 (MEASURED), same ids and order as the outline |
| Support words | 1,069 (MEASURED), 41 paragraphs and 6 captions |
| Table words | 407 (MEASURED), Tables 1, A1 and B1 |
| Paragraphs with support sentences | 38 of 41 (MEASURED); none on P0.1, P1.1 (thesis), P4.3, P7.3 |
| New References entries | 0 (MEASURED) |
| New FACT rows | 0 (MEASURED). The one external claim in the support sentences, the 2.1 A lowest DM556 current step (PB.7), is F-56 (Leadshine, 2009) |
| Tally | `tally_report_tests.py report_test_plan.md`: 171 tests, suite checks PASS (MEASURED); the plan is unchanged, so `--write` was not needed |

## Sentences per paragraph (MEASURED, script count: Quinn's locked sentences plus support sentences)

| Paragraph | Quinn | Support | Total |
|---|---|---|---|
| P0.1 | 1 | 0 | 1 |
| P1.1 | 11 | 0 | 11 |
| P2.1, P2.2, P2.3, P3.1, P3.2 | 1 | 2 | 3 |
| P3.3 | 2 | 1 | 3 |
| P4.1 | 1 | 1 | 2 |
| P4.2 | 3 | 2 | 5 |
| P4.3 | 2 | 0 | 2 |
| P5.1, P5.2, P5.3, P5.4, P5.18 | 1 | 2 | 3 |
| P5.5 | 2 | 1 | 3 |
| P5.6 | 3 | 3 | 6 |
| P5.13 | 3 | 3 | 6 |
| P6.2 | 2 | 3 | 5 |
| P6.3 | 1 | 3 | 4 |
| P7.2 | 1 | 2 | 3 |
| P7.3 | 1 | 0 | 1 |
| PA.1, PA.8 | 1 | 2 | 3 |
| PA.2 to PA.7, PA.9 | 1 | 1 | 2 |
| PB.1, PB.3, PB.4, PB.10 | 1 | 2 | 3 |
| PB.2, PB.5 | 1 | 1 | 2 |
| PB.6, PB.7 | 1 | 4 | 5 |
| PB.8 | 1 | 5 | 6 |

Maximum with support sentences: 6 (MEASURED). P1.1 is Quinn's thesis, 11 locked sentences (MEASURED), with no support sentence.

## Required content left by Quinn's cuts (Software Engineer item list)

| Test | Paragraph | Support sentence |
|---|---|---|
| F-11 | P5.13 | The iris is at the bottom ends of the 2 barrels and opens to a diameter of 101.5 mm for the 100 mm core. |
| PS-02, F-38 | P5.6 | The input spider and its planet pins are 1 printed part, and M6 screws attach the 5 input planets to their pins. |
| F-58 | PB.8 | The iris closes in a minimum of 94 s. Thus, each leaf cuts a maximum of 0.3 mm each time that it goes across the cut. |
| F-56, EB-04 | PB.7 | 2.1 A peak (Leadshine, 2009); 10.1 N m at the drill; more than the 10 N m torque that the collet holds; 9.0 N m limit is 180 N on the 50 mm arm |
| F-57 | PB.8 | Leaf faces at radii 67.58 mm and 70.75 mm; kerf volume for a 100 mm core |
| TE-02 | P5.4 | The 3 pinions engage the drill bevel from below, at intervals of 120 degrees. |
| F-03 | P6.3 | The outer surface of the collet is a cone with a half-angle of 10 degrees. |

## Checks

| Check | Result |
|---|---|
| `lockspans.py report_reporting_copy.md` | exit 0, PASS 51 spans (MEASURED); report `step15_engineer_lockspans_report_reporting_copy.md` |
| `lockspans.py --strip` to `step15/copy_stripped.md` | exit 0 (MEASURED); `report_outline.md` unchanged since 37d934f (git diff empty), so `outline_stripped.md` was not regenerated |
| `check_outline_openers.py outline_stripped.md copy_stripped.md --identical` | 51 matched of 51; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (MEASURED; the Prusa Research URL colon in Quinn's References entry, same as 15.1) |
| `check_plain_order.py` (final) | FLAG 0 (MEASURED); locked-span flags 6. Earlier run on the same file: LEFT 4, RIDDLE 1, then THIS 1; each fixed in the text |
| `citation_watch.py report_reporting_copy.md` | citations 5, paragraphs with citations 5, flags 0 (MEASURED); controls PASS |
| Internal-citation grep on `copy_stripped.md`, HTML comments excluded | 0 hits (MEASURED) |
| "Table 1" in reader text | 1 line, the caption (MEASURED) |

## check_ste gate runs (`--project ste_project.json`, Project words: 105)

| Rule | Run 1 | Run 2 | Run 3 | Run 4 | Run 5 |
|---|---|---|---|---|---|
| NOTAPPROVED | 4 | 2 | 2 | 2 | 2 |
| UNLISTED | 51 | 37 | 37 | 37 | 37 |
| POS | 5 | 4 | 3 | 3 | 3 |
| ING | 0 | 0 | 0 | 0 | 0 |
| CONTRACTION | 0 | 0 | 0 | 0 | 0 |
| CLUSTER | 0 | 0 | 0 | 0 | 0 |
| SEMICOLON | 0 | 0 | 0 | 0 | 0 |
| LENGTH | 3 | 0 | 0 | 0 | 0 |
| PARAGRAPH | 0 | 0 | 0 | 0 | 0 |
| FLAG total | 63 | 43 | 42 | 42 | 42 |
| Locked-span flags | 176 | 176 | 176 | 176 | 176 |

All counts MEASURED; reports `step15_engineer_check_ste_reporting_copy_run{1..5}.md`. Runs 3 to 5 changed plain-order and fact wording only. The 42 FLAG rows of run 5 are the 21 copy squawk words.

## 15.6 gate run 6 (after the 15.5 ruling, no text change)

| Check | Result |
|---|---|
| `check_ste.py --project ste_project.json` | FLAG 0, locked-span flags 168, Project words: 128 (MEASURED); report `step15_engineer_check_ste_reporting_copy_run6.md` |
| `check_plain_order.py` | FLAG 0, locked-span flags 6 (MEASURED) |
| `lockspans.py` | exit 0, PASS 51 spans (MEASURED) |
| openers `--identical` | 51 of 51; NOTSAME 0, MISSING 0, EXTRA 0, PUNCT 1 (Quinn's References URL) (MEASURED) |
| `citation_watch.py` | citations 5, paragraphs 5, flags 0 (MEASURED) |
| Internal-citation grep, `copy_stripped.md` | 0 (MEASURED) |
| `tally_report_tests.py` | Suite checks PASS, 0 problems (MEASURED) |

## Copy squawks

21 rows, C1 to C21 (MEASURED), in `step15_ste_squawks.md`, table "Copy squawks": lift (in lift motor, lift driver), steel, module, degree, helical, pin, screw, rod, cone, half-angle, V-wheel, socket, figure, adapter, beam, force, kg, table, current, peak, radius.

## Items

- Table 1 printed-part count 49 is `release/bom.md`, which lists 6 top gussets; the QMOD has a Carlos's elbow at each top corner. Table 1 names no gusset. The count follows R6 (BOM counts from `release/bom.md`).
- `release/topend/bom.md` lists the 5 input planet pins as bought ISO 2338 steel pins (TB-19); F-38 and Q-R5 state that the pins print as one piece with the input spider. The copy follows F-38.
- IR-03 names a steel rod; `release/topend/bom.md` gives the rod as aluminium hex bar (TB-21). The copy names no rod material.
- Thesis (P1.1) has 11 sentences, over the 6-sentence cap; Quinn's locked text.
