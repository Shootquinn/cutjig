SOURCE GATE PASSED. 13 of 13 confirm defects CLOSED; release re-check: B-1 and F-2 to F-9 all CLOSED. No remaining list.

Tags: MEASURED (read from a file or a run today, 2026-12-11), DERIVED (arithmetic on measured values).

## Job 1: the 13 defects of `step8.75_fact_checker_confirm.md`, against `jig_test_plan.md` (154 rows) and `step8.75_engineer_outline.md`

| # | Location | Verdict | Reading now |
|---|---|---|---|
| 1 | Plan R-04 | CLOSED | Row 289 reads "at T 0.6 409.412 against 409.44, 6.8e-5"; 7.4e-5 has 0 hits. Recompute 6.75e-5 (MEASURED) |
| 2 | Plan O-17 Source | CLOSED | Reads DN 55 (7), `params.yaml` `loadcell.lamp_hole_d`, `release/bom.md`; "DN 61 (c)" gone (line number: Note 1) |
| 3 | Plan Corrections row 8 | CLOSED | Names `docs/sketches/proposed_params.yaml` lines 88 to 89 (ASSUMED), `parts_cache/step8/drill_ring.json` (MEASURED), 265.04 DERIVED; tag "MEASURED, ASSUMED, DERIVED" |
| 4 | Plan W-5 | CLOSED | Sentence carries the 04:31:11 / 02:57:29 split and the four `run_started_epoch` values as the confirm specified (it records the 2026-12-10 state; Note 3) |
| 5 | Plan R-16 Source | CLOSED | "DN 62 (d) (rapid cap 450 rpm); `gameplan.md` line 133 (capture 150 rpm)"; line 133 reads "150 rpm" today |
| 6 | Outline TM5 | CLOSED | "[`loadcell.lamp_hole_d` params line 804; DN 55 (7)]" (line number: Note 1) |
| 7 | Outline Corrections row 6 | CLOSED | Reads "isolator, lockout, driver: 0 hits; 'supply' 1 hit" as specified (history; Note 2) |
| 8 | Outline Corrections row 11 | CLOSED | Names `assembly_order.md` L2 as still printing "(+125)" and the writing wave replacing it. The writing wave did: L2 now reads "parking position (130.16 mm above the start position)" |
| 9 | Outline OPEN-6 | CLOSED | Same wording as #8; same release state |
| 10 | Outline R3 | CLOSED | "hacksaw, drill press, jigsaw, mill, lathe, hand taps and hand tools [`basement_hours.md` Rates; DN 62 (a); DN 63 (q)]". Rates table holds hacksaw, jigsaw, drill press, hand tap, mill, lathe; DN 62 (a) and DN 63 (q) exist |
| 11 | Outline FC1 | CLOSED | "equal the bill of materials fastener Qty column; spares are bought on top"; `bom.md` Fasteners has Qty and Spares as separate columns (M6 x 22: 40, 4) |
| 12 | Outline O-10 row | CLOSED | "equal to the bill of materials Qty; spares are bought on top"; plan O-10 reads the same |
| 13 | Outline TM10 | CLOSED | "[`assembly_order.md` step 11 and step 17; `bom.md` line 95; `drilling_templates.md` Members]"; step 11 holds "factory bottom end down", step 17 "far flank"; `bom.md` line 95 is now an S235 row, see Note 1 |

Zero control: `tests/plan_lint.py` 154 rows, 0 problems; `test_plan_keys.py`, `test_release_rows.py`, `test_plan_lint.py` 282 passed, 1 skipped; `release/release_check.py` 0 failures, 31 built parts, printed share 50.7 %.

## Job 2: 1 BLOCK and 8 FIX of `step8.75_fact_checker_release.md`, against the current `release/` (record: `step8.75_engineer_revision_rel.md`)

| Id | Verdict | Reading now |
|---|---|---|
| B-1 stabilizer ring S1 to S6 | CLOSED | `drilling_templates.md` line 156: "ream D5 H7 (drill 4.8 first), ISO 7379 shoulder screw to the roller carrier", through. "tap M6 x 6" has 0 hits. `basement_hours.md` line 67: ream 6 x D5 H7, 4 min. `bom.md` line 147: 5 x 20 shoulder screw, ISO 7379, Qty 6, "6 M4 taps in the roller carriers" (basement_hours line 99 taps M4 x 2 on 3 carriers, Qty 6); OI-14 carries the ASSUMED length. `assembly_order.md` step 14 names the carrier screws; Ring group stage 159 (153 + 6) |
| F-2 cleat block drilling | CLOSED | `basement_hours.md` line 76: "6 holes per block ... (3 blocks, 18 holes)", Qty 18 x 2.5 min |
| F-3 hole L2 | CLOSED | `drilling_templates.md` line 67: "blind 21 (the 20 leg plus 1.0; Design Note 63 (s))" |
| F-4 collet sentence | CLOSED | `print_list.md` line 22: "The build with one collet size prints in 242.0 h (one collet is 9.2 h)"; 242.0 follows the new 296.9 h total (0.1 h from the geometry revision) |
| F-5 hands finish day | CLOSED | Header and Day plan read day 23; days fill to their hours (day 20 and 21 at 8.0 of 8.0); the day sum is 114.0 against 114.17 by my line parse, inside the 0.2 h of T-11. The revision gives day 23 against my day 22 because 2.3 h of added work landed (cleat holes, step 23, anchor cover, holder taps) |
| F-6 strips and plates | CLOSED | Members and Holes for cleat strip CS1 (D9), seat strip SS1 (D9, pair at pitch 60), ring-top strip RS1 (D5.5), washer plate WP1 to WP4 (D4.5 on 26 x 26); `cut_list.md` line 26 "6 plates 40 x 40 x 3 (3 top bracket, 3 bottom bracket)" |
| F-7 plan Appendix B Q1 | CLOSED | Key reads live (`q1_key`): 114.17 h, 296.9 h, day 23; Totals grand total 114.17, printer 296.9 |
| F-8 no outside machining | CLOSED | `weld_list.md` line 3: "no welding and no outside machining: all cutting, drilling, milling, turning and printing is done in the shop" |
| F-9 O-25 zero control | CLOSED | Plan O-25 requires the full strip from every file; `test_O25_full_strip_leaves_no_fact_in_any_release_file`, the assembly_order-alone known-bad test and `test_O25_value_copy_changes_1540_in_every_file` pass. The reader spawns of the plan row stay MANUAL (grade lines at the 8.75.17 re-run) |

## Notes

1. The release and `params.yaml` regenerated at 2026-12-11 00:50 after the confirm. Line locators drifted: `loadcell.lamp_hole_d` is params line 808 (plan O-17, outline TM5 say 804); the lamp is in the `bom.md` Cell box row, line 80 (plan O-17 and outline row 6 say line 58); `bom.md` line 95 (outline TM10) is now an S235 row, the far flank sits in `assembly_order.md` step 17. Replace line numbers with key and row names.
2. Outline Corrections row 6 and T10 describe the old release: `bom.md` now holds Isolator, Padlock, Lockout tag and Power supply rows (lines 66 to 71), and the "machined ends if offered" text is gone.
3. Plan Appendix B Q4 still says the answer "fails today on 'machined ends if offered'"; the phrase has 0 hits in `release/`, and `weld_list.md` states the answer. Drop the clause.
4. Plan W-5 file times (04:31:11, 02:57:29) date to 2026-12-10; the release tables read 2026-12-11 00:50 now. The sentence carries its date; P-11 uses the hash.
5. Open items for Sean and Quinn stay on `bom.md` Open items: OI-3 (driver model, Vref), OI-4 (electrics board), OI-14 (carrier shoulder length).
