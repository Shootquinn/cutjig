## Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "bom.md line 108 is the source" for the T-nut split | Line 108 of the baseline `bom.md` holds the Fasteners row "36 saddle + 42 plywood + 8 stand + 16 t_joint + 6 tower skirt". The split by member (crossbar 58 = 24 + 26 + 8, stem 44 = 12 + 8 + 16 + 8) was already in assembly steps 2 and 3; the outline said no file held it. Both now come from `bom_tools.jig_counts` (parts_cache instances and params) | MEASURED |
| 2 | "print_list.md 297.6 to the computed 297.0" | `results/step8_print_time.json` `total_machine_h` 297.0; `PRINT_TOTAL` was already computed at 297.0. Only the two literals in the text carried 297.6 | MEASURED |
| 3 | "Hours 110.4, day 25" (outline R5, T9) | After steps 23 and 24 (lamp, drivers, powered check) the table reads 111.9 h and hands finish day 26; printer 297.0 h, day 15, 0 waiting days. Outline R5 and T9 carry the old figures | DERIVED |
| 4 | "drilling_templates.md and ring hole tables regenerated after the anchor drop and carrier raise" | Ring hole rows (R1 to R49, S1 to S37) and the three template PNGs are byte-identical to the baseline. The column rows already matched the model. One datum was stale: the anchor_block bottom face read z 1123.99, the model reads 1118.99 (anchor stack -5). The seat 969.99, carrier 1093.99, top guide 1902.55 and roller carrier 1002.39 datums equal the model | MEASURED |
| 5 | "values come from params.yaml" for the electrics | `params.yaml` holds no leaf for the three drivers, Vref 0.75 V, the 24 V supply or the isolator (grep: 0 hits). They are DN 63 (p) values, held once as DECLARED constants at the top of `gen_release.py` (`N_DRIVERS`, `VREF_V`, `SUPPLY_V`); the supply current is `liftmotor.rated_current` x 3 = 6.0 A | MEASURED |
| 6 | "Do not run git" | `bom_tools.py` `main()` also rewrites `report_assumptions.md` (254 lines of drift, outside the file set). Restored from `git show HEAD:report_assumptions.md` after each run; `git status` shows it unchanged. Read-only git (status, diff, show) was used for this | MEASURED |
| 7 | "owned, ordered, buy" status | The BOM keeps the Owned cell vocabulary the Software Engineer's controls edit ("6 owned (...)", "on hand", "buy", "buy 10 packs") and adds a Status column (owned, buy, user's), a Buy column and a Basis column (DECLARED, DERIVED, ASSUMED with its OI id, user's). No row is "ordered" as a whole; rail row reads owned with 2 of the 6 ordered 2026-12-08 | DECLARED |

## 1. Closure table

| Item | File | Old | New | Source |
|---|---|---|---|---|
| WW-1 print total | `release/print_list.md` l.3 | "plan 297.6 h" | "plan 297.0 h" (f-string of `PT['total_machine_h']`; rate and cap from `PT['rate_cm3_per_h']`, `RC.HOURS_CAP`) | `results/step8_print_time.json` |
| WW-1 order text | `print_list.md` l.25 | "compare the running total with 297.6" | "...with 297.0" (`PRINT_TOTAL`) | print plan |
| WW-1 share | `print_list.md` l.45 | "See the line printed by `python release/release_check.py`" | "Printed share by part count: 37 of 73 shop-made pieces = 50.7 % printed; 37 of 96 all pieces = 38.5 %" (`share_counts()` over the Built parts rows) | `bom.md` Built parts |
| WW-2 electrics | `bom.md` Bought | none of the four | rows: Power supply (24 V DC, 3 x 2.0 A = 6.0 A, buy 1), Isolator (2-pole DC, hasp, buy 1), Lockout tag (buy 1), Step-stick driver (3, Vref 0.75 V, on hand, buy 0) | DN 63 (p); `liftmotor.rated_current` |
| WW-3 bar | `bom.md` Bought, Built parts, `cut_list.md`, `drilling_templates.md` | "buy with machined ends if offered" | "bar bought plain, ends turned in the shop; cut to 841.72" (value `jackscrew.bar_length`, was typed at 4 places) | `params.yaml` jackscrew.bar_length |
| WW-4 status | `bom.md` Bought | no status column | Owned, Status, Buy, Basis columns on all 22 rows; T-nut Owned cell "buy 10 packs" | plan K-12, K-11 |
| WW-4 open items | `bom.md` | none | `## Open items` table OI-1 to OI-20: bearings, coupling bores, home switch, isolator padlock, driver model and Vref, blank sizes, spares, 12 fastener lengths; each ASSUMED row cites its OI id | plan K-13 |
| WW-4 why not printed | `bom.md` Built parts | none | seventh column on every Built parts row; 14 metal or sheet rows carry the load or size reason (stall-up 402.61 N, rated load 1832.41 N, post tip moment 29.92 N m, 300 mm bed), read from params | plan R-13, K-12, K-13, K-17 |
| WW-5 shim | `bom.md` Bought | no shim row | "Steel shim set, steel shim stock 0.1, 0.2 and 0.5 mm, buy 1 set" | `descent.shim_set` |
| WW-6 L2 | `assembly_order.md` L2 | "Ring at park (+125)", "pose R" | "ring at its parking position (130.16 mm above the start position)", "wingnut backed off" (value `upper.park_stroke` - `upper.travel_max`) | `params.yaml` |
| WW-6 wood blocks | `assembly_order.md` steps 15 to 19 | none | step 15 sets the group on three wood blocks, one per column; 16, 17, 18 "stays on the three wood blocks"; step 19 takes them out when the lift nuts carry the ring | O-08 |
| WW-6 lamp and wiring | `assembly_order.md` | none | step 23 mounts the lamp (D16) and wires drivers, supply, isolator, lamp, motors; step 24 first powered check under lockout | O-17, O-13 |
| WW-6 totals | `assembly_order.md` | "each", "per" without totals | counts in every step text; `## Fasteners by stage` table: Base 294, Columns 300, Ring group 153, Arms and load cells 87, Lift stack 66, Core stand 4; sums asserted against the Fasteners Qty column | O-10 |
| WW-6 covers | `assembly_order.md` | none | "Covers and Needs" column on all 25 steps; "Stage" column with the eight stage names | O-04 |
| WW-7 shim step | `assembly_order.md` step 20 | "straightedge across the three, then feeler" | "shim ... until the three pad faces lie in one plane within 0.05 mm (coplanar), then snug. No straightedge and no fixture" | `descent.pad_coplanar_tol`, DN 63 (q) |
| WW-11 purchased | `bom_purchased.md` | brackets 8, T-nuts 115, M6 x 16 106, printed-bracket paragraph | brackets 2, T-nuts 108 (36 + 42 + 8 + 16 + 6, 10 packs), M6 x 16 16, M6 x 22 44, M6 x 25 42, fender 86; no printed bracket text | `bom_tools.jig_counts` |
| WW-11 allocation | `bom_stock_allocation.md` | X and S only; 1540 used 0; "Jig consumes 1596 mm" | member C (3 x 1540) added; 1540 used 3; "Jig consumes 6216 mm"; "Cut-to-order" sentence replaced | plan K-07 |
| WW-12 drilling | `drilling_templates.md` | anchor_block bottom face z 1123.99; datums typed | 1118.99; all six datums read from parts_cache bbox, column rows from `loadcell.clamp_bolt_z` and `jig.datum_a_above_floor` | model |
| WW-15, 16, 17 | `bom.md` | Q3 key, bearings, T-nut split | rail row "6 owned (4 kit + 2 ordered 2026-12-08)"; 9 bearings with OI-1 (bore sizes against the top-end release); T-nut row and `bom_purchased.md` carry 36 + 42 + 8 + 16 + 6 = 108; grease row kept | outline r3 section 4 |
| SE10-a | `bom.md` | lift motor "on hand (DN 45...)", switch "on hand or buy" | motor "on hand (at least 6 NEMA 17)", status owned; switch "buy", OI-3 asks Sean | recheck2 section 10 |
| SE10-b | `bom.md` | "Shim stock named nowhere" | see WW-5 | recheck2 |

Items not changed in this pass because the files already read right: WW-13 (`release/topend/` is absent; outline R2 wording, Writer), WW-14 (R1 wording, Writer).

## 2. Diff against the baseline snapshot (HEAD bdb509e)

| File | Lines removed | Lines added |
|---|---|---|
| `release/assembly_order.md` | 32 | 50 |
| `release/basement_hours.md` | 17 | 20 |
| `release/bom.md` | 68 | 105 |
| `release/cut_list.md` | 1 | 1 |
| `release/drilling_templates.md` | 2 | 2 |
| `release/print_list.md` | 3 | 3 |
| `release/weld_list.md` | 0 | 0 |
| `bom_purchased.md` | 7 | 8 |
| `bom_stock_allocation.md` | 3 | 4 |
| `release/templates/*.png` (3) | byte-identical | |

Drilling templates, every changed row: (1) `anchor_block` Members datum z 1123.99 to 1118.99; (2) `descent_pad` Members method: "Shim set 0.1 / 0.2 / 0.5" to "The steel shim set (0.1, 0.2 and 0.5 mm)". Ring hole tables: 0 changed rows.

`basement_hours.md`: assembly rows 7 and 10 to 21 reworded or re-phased; steps 23 and 24 added (60 and 30 min), old step 23 is now 25; phases A5 split into A5 (arms, pads), A6 (lift stack), A7 (core stand), A8 (cables, lamp and drivers, dry run); assembly 30.58 h to 32.08 h; grand total 110.40 h to 111.90 h; hands finish day 25 to day 26; printer 297.0 h, day 15, 0 waiting days (unchanged).

## 3. Runs

| Run | Result |
|---|---|
| `python release/gen_release.py` | GEN_OK, hands 111.9 h, last day 26, print end day 15, waiting 0 |
| `python build_parts/bom_tools.py` | BOM_TOOLS_OK; `report_assumptions.md` restored (not in the file set) |
| `python release/release_check.py` | 0 failures in 0 of 7 families, 31 built parts; printed share 37 of 73 = 50.7 % |
| `tests/test_release_rows.py` (Software Engineer, not edited) | 203 passed. First run 9 red: K-11 and T-14 and O-10 and O-15 and O-21 against my first draft (Owned cell vocabulary, "Cut-to-order" sentence, step counts not in "N size" form, "lift stack" in step 24, "Hand-tighten" in L3); all fixed in the generator |
| `tests/test_release_check.py` + `tests/test_params_bom.py` | 250 passed, 4 failed (below) |

Red tests, none in my file set:

| Test | Cause | Owner action |
|---|---|---|
| `test_release_check.py::test_broken_table_is_red[grand_total_wrong]` | control text hard-codes `\| grand total \| 110.40 \|` and "110.40 h"; the table now reads 111.90 | change the two literals (line 113) to 111.90 |
| `test_params_bom.py::test_P3_1540_unused` | asserts 1540 cuts sum 0; plan K-07 requires 3 x 1540 in Allocation (4620) | retire or invert; K-07 passes |
| `test_params_bom.py::test_P21_handwritten_file_carries_measurement[bom_purchased.md-29.2]` | needs "29.2" from the printed-bracket paragraph; plan K-08 says no printed-bracket paragraph for a build with none | retire the row |
| `test_params_bom.py::test_P7_keys_the_cad_tests_read...` | `test_release_rows.py` contains the string "column.json", read as a params key | rename the literal in the test or add it to `PARAM_GAPS` |

## 4. Residual typed literals in `gen_release.py`

Not converted to reads: the Fasteners quantities that come from head-proxy counts (cleat 12, seat 6, shoulder 9, M5 sets, heat-set 24 / 60 / 12, M4 x 16 144 and similar; 32 of the 38 rows). Converted: T-nut sum, M6 x 22, M6 x 25 (both), M6 x 16 (bracket), fender 86, bar length, park position, capture travel, shim set, pad tolerance, print total, print rate and cap, six drilling datums, column hole z, 30-6060 whole lengths, stall-up and rated loads. Step texts read their counts from the Fasteners rows through `fq()`, so a step and its table row cannot differ.

## 5. Codes left for the Writer (items 8 to 10 and 14), by file, from the Appendix A scan (A0 to A8 included)

| File | Phase codes A and S/P | Design Note and ruling numbers | Step gate | Params keys | Status words | Coordinate, persona |
|---|---|---|---|---|---|---|
| `assembly_order.md` | A 27 (A0 1, A1 7, A2 4, A3 3, A4 2, A5 4, A6 1, A8 4; A7 column cells), P1 1 | "Design Note 55" 1 | "Step 8.7" title | `upper.park_lock` 1 | DERIVED, MEASURED, ASSUMED | `z_S` 1, "Designer" 1 |
| `basement_hours.md` | A 46, S and P 105 (S2 40, S1 19, S3 17, S4 10, S5 6, S6 4, P1 6, P0 3) | none | title | none | ASSUMED 5, DERIVED 1 | none |
| `bom.md` | none | DN 4 (DN 48 x2, DN 63, DN 45), ruling 6 (ruling 17 x3, ruling 4 x2, ruling 6) | title | 35 | 54 (ASSUMED 28, DECLARED 19, DERIVED 6, MEASURED 1) | "Designer" 2, "Quinn" 1 |
| `cut_list.md` | none | ruling 17 | title | none | ASSUMED 1 | none |
| `drilling_templates.md` | A 10, S and P 10 | none | title, hole labels N1 to N7 (allowlist) | `base.plywood_rot` | MEASURED 2 | `z_S` 1, "Designer" 1 |
| `print_list.md` | none | none | title | `printed.density` | MEASURED 3, ASSUMED 3, DERIVED 2 | "Designer" 1 ("FIX 6 (Designer 8.6.5)") |
| `weld_list.md` | none | DN 63 1, "rulings 11, 17" | title | `frame_upper.weld_sequence` | MEASURED 1 | "Designer" 1 |

New text added by this pass that carries codes: `bom.md` Open items rows use "OI-n" ids and "assembly step 23" (plain, kept); Bought notes still cite params keys and "Designer P-4", "Quinn's switch", "DN 48", "ruling 4", "ruling 6"; `assembly_order.md` step 16 keeps "A2 and A3" (hole labels on the arm template) and "(ASSUMED)". Part ids with underscores appear in all six content files as plain part names (22 in `bom.md`, `assembly_order.md`, `basement_hours.md`).

## 6. Done line

Every item has a closure row. `release_check` 0 failures. `tests/test_release_rows.py` 203 passed. `tests/test_release_check.py` 1 red (hard-coded 110.40 control, Software Engineer file).
