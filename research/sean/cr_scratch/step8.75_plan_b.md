## Corrections to the brief

Tags: MEASURED (read from a file or run at plan time), DERIVED (arithmetic on those), DECLARED (ruling, Design Note, standard), ASSUMED (working value).

| # | Brief statement | Reading | Tag |
|---|---|---|---|
| B-1 | K: "bom_purchased.md and bom_stock_allocation.md agree with release/bom.md" | They do not. bom_purchased.md lists 8 corner brackets 8020-14089, 115 roll-in T-nuts, 106 M6 x 16 and 4 printed brackets (Step 2 text); release/bom.md has 2 brackets, 108 T-nuts, 16 M6 x 16 and no printed bracket. bom_stock_allocation.md Allocation lists X 952 and S 644 only; Consumption shows 1540 pieces used 0 and "Jig consumes 1596 mm"; cut_list.md uses 3 x 1540 + 952 + 644 = 6216 mm. Rows K-07, K-08 are RED-expected | MEASURED |
| B-2 | T: "release_check.py families C1 to C7" | Correct. `python release/release_check.py` exits 0: 0 failures in 7 families, 31 built parts read. `pytest tests/test_release_check.py`: 40 passed in 44.0 s (log D:/Unleashed Robotics/_scratch/cutjig/m875_w1_plan_b/relcheck_pytest.log). The SE review (step8.7_software_engineer_review.md) read 30 parts and 22 tests; the build now has descent_post as a 31st part | MEASURED |
| B-3 | P: "bbox <= 300 per axis" | Tower print_bbox max is 300.0 exactly (tower_a, tower_b, tower_c; probe results/probes/step8_parts.json, 37 printed instances). Margin 0. release_check.py hard-codes PRINT_MAX = 300.0 and HOURS_CAP = 300.0; neither reads params.yaml printed.envelope_max (P-04) | MEASURED |
| B-4 | P: "total print hours <= 300" | print_list total 297.1 h = sum of results/step8_print_time.json groups (297.1); margin 2.9 h. Each group machine_h = (extruded + support + brim) / rate 20 cm3/h within 0.06 h (all 10 groups). Rate is ASSUMED | MEASURED, DERIVED |
| B-5 | P: "printed share by part count reported (ruling 12)" | bom.md reports it (37 of 73 shop-made pieces = 50.7 %; 37 of 96 all pieces = 38.5 %; part types 10 of 24 = 41.7 % in the script line). print_list.md "Printed share" says "See the line printed by `python release/release_check.py`": the reader-facing file points to script output (P-10) | MEASURED |
| B-6 | O: "every step names tool access and the fastener count and size" | assembly_order.md Steps table has columns No, Operation, Parts, Phase. No tool column, no table-citation column. 23 steps. Fasteners are named in 13 of 23 steps, several as "each" or "per rail" with no total | MEASURED |
| B-7 | O: "ring group before the arms, per the file's own derivation" | The file's derivation: drill ring reaches r 262, arm starts at s 170.99. Steps 14 and 15 put the ring group on the rails; steps 16 and 17 mount the arms. Order holds. Gap: no step holds the ring group against sliding between step 15 (blocks on rails, "park at the start pose") and step 19 (jackscrew engages the ring nut). The lead-only hold (DN 55 (7)) exists only once the screws are in | MEASURED (text), DERIVED (gap) |
| B-8 | O: "drivers locked out and enable lamp off" | L1 says "Lock out the drivers at the isolator and tag it". bom.md has no isolator, no tag, no motor driver and no supply. The enable lamp is in the cell box row (D16 lamp); no assembly step mounts or wires it; basement_hours.md has no wiring operation. Step 23 checks the lamp dark | MEASURED |
| B-9 | T: "every drilled member has a template" | C4 checks member rows, STEP hole diameters present in the hole table, 42 plywood rows and PNG presence. It does not compare hole positions or count to the STEP, and does not check that each table diameter exists in the STEP (T-04, T-07) | MEASURED |
| B-10 | T: "no outside services" (DN 62 (a)) | bom.md Bought, Lead screw bar: "buy with machined ends if offered". That is vendor machining. T-14 fires on it | MEASURED |
| B-11 | O (2): "pad shimming coplanar" | Step 20 says coplanar, straightedge, feeler, no tolerance. The 0.05 mm tolerance is in work order row 27 and in the text of params.yaml descent.shim_set; `descent.pad_coplanar_tol` is not a leaf key (grep: 0 hits as a key). Ruling 10 bars straightness and parallelism verification on hardware; Detail 8.7.2 requires "descent pads shimmed coplanar at fitting". The plan treats the shim step as an assembly operation with a stated tolerance, not a qualification test (O-20) | MEASURED |
| B-12 | F: "Part::Feature only for the frozen proxies fastener_heads, fastener_heads_mov and the motor_keepout prism" | parts_cache/step8 holds 34 JSON records: 31 real parts (printed 10, steel 9, aluminium 7, bought 4, ptfe 1) and 3 with material "none" (the three proxies). Matches ALLOW_FEATURE in tests/test_step8_fcstd_parity.py | MEASURED |
| B-13 | F: "preflight_check exists" | At the Manager open, `grep preflight build_parts/*.py` returned 0 hits (Manager open C-2). At plan time build_parts/common.py defines `FreeCADNotFound` (line 36) and `preflight_check` (line 142) and tests/test_freecad_finder.py has F1 to F7. F-01 to F-04 baseline is the state at the Manager open (RED-expected); the Engineer's 8.75.1 run turns them green | MEASURED |
| B-14 | F: "parity test being written" | tests/test_step8_fcstd_parity.py (rows FP-1 to FP-8) and tests/probes/probe_step8_fcstd.py exist at plan time; parts_cache/step8 holds 0 FCStd files and output/step8 holds none. results/step8_gate_evidence.json and output/step8/jig_assembly.FCStd are absent | MEASURED |
| B-15 | Accumulator | research/sean/accumulator.md header reads "Last updated: 2026-12-05"; sections exist for Manager, Engineer, Software Engineer, Systems Engineer, Designer, Loftsman, Topologist; no "Cycle 8" entry. cr_scratch step8.* reports exist from designer, engineer, loftsman, software engineer, systems engineer, topologist (and the Manager's step_replan open). No Manager open or close exists for 8.1 to 8.7 | MEASURED |

Row format: | ID | Requirement | Source | Method | Evidence | Baseline |. Baseline values: PASS-invariant (green on the build now, measured), RED-expected (fails or file absent now), n.a. Where a NEW test is unwritten and the property is already true by reading, Baseline is "PASS-invariant (predicted)"; 8.75.10 runs it and replaces the word. Rows whose property I could not evaluate carry "n.a. (unrun)".

Section scripts. Existing: `release/release_check.py` (families C1 to C7), `tests/test_release_check.py` (40 tests). NEW files proposed: `tests/test_release_plan.py` (P, K, T rows), `tests/test_release_order.py` (O-01 to O-21), `tests/test_release_comprehension.py` (O-22 to O-27), `tests/test_process_repo.py` (F rows not already in tests/test_freecad_finder.py or tests/test_step8_fcstd_parity.py), `tests/test_plan_lint.py` (F-20). Row-level NEW names are the test ids to be written.

## P Print budget

Proves: one CF-PC printer can make every printed part, each part fits the 300 mm bed in its stated orientation, and the machine hours fit the month (297.1 h planned against 300).

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| P-01 | Every part with material "printed" in parts_cache/step8 (10 stems, 37 instances) is on print_list.md with qty equal to its instance count | gameplan.md Detail 8.7.1: "every printed part has orientation, bbox <= 300 and mass"; ruling 12 | AUTO release_check.py C3 (print_row_dropped control) | FAIL lines "printed part X is not on the print list", "qty" | PASS-invariant |
| P-02 | Every printed part has a non-empty orientation sentence naming the bed face and the axis along printer Z | Detail 8.7.1; params.yaml printed.orientation (load plane in XY); module STEPn_PRINT_PLACEMENT (build_parts/holder.py:155, collet_family.py:483, nut.py:408, receiver.py:241) | AUTO release_check.py C3 (orientation_blank control) | FAIL "has no orientation" | PASS-invariant |
| P-03 | Print bbox of every printed part, per axis, after PRINT_PLACEMENT, is <= printed.envelope_max (300, DECLARED, ruling 12: "at most 300 mm per axis"); print_list bbox equals the probe print_bbox maximum within 0.1 mm | ruling 12; params.yaml printed.envelope_max | AUTO release_check.py C3 (bbox_over_300, bbox_x_over_300 controls); probe results/probes/step8_parts.json print_bbox | FAIL "exceeds", "differs from the probe print_bbox maximum" | PASS-invariant (tower z = 300.0, margin 0) |
| P-04 | The limits the check uses equal the params values: release_check.PRINT_MAX == params printed.envelope_max, HOURS_CAP == 300 from the DN 63 (g) pin | params.yaml printed.envelope_max; DN 63 (g) | NEW test_release_plan.py::test_P04 reads both | pytest id | RED-expected (PRINT_MAX and HOURS_CAP are literals; the test is absent) |
| P-05 | Printed mass each is within 2 % of probe volume_mm3 x printed.density (1250 kg/m3, DECLARED) | Detail 8.7.1 "mass"; params.yaml printed.density | AUTO release_check.py C3 (mass_tiny, mass_blank controls) | FAIL "differs from the STEP volume mass" | PASS-invariant |
| P-06 | Total planned print hours <= 300 and equals results/step8_print_time.json total_machine_h within 0.25 h | DN 63 (g): "Print budget about 300 machine hours including collets"; results/step8_print_time.json | AUTO release_check.py C3 (hours_over_cap, hours_each_times_qty controls) | FAIL "exceeds the 300 h cap", "differs from results/step8_print_time.json" | PASS-invariant (297.1 h) |
| P-07 | Each group machine_h in step8_print_time.json equals (extruded + support + brim cm3) / rate_cm3_per_h within 0.1 h, and total_machine_h_one_collet_size equals total minus 6/7 of the collet group within 0.1 h | results/step8_print_time.json; print_list.md "One collet size only: 241.6 h" | NEW test_release_plan.py::test_P07 | pytest id | PASS-invariant (predicted; measured by hand at plan time: 10 of 10 groups within 0.06 h, one-collet 241.64 vs 241.6) |
| P-08 | One printer serves all jobs: the Print order table covers every printed part exactly once (collets as 1 + 6), job hours sum to the print_list total, cumulative column is monotone | DN 63 (g): "One CF-PC printer ... including collets"; print_list.md Print order | NEW test_release_plan.py::test_P08 | pytest id | PASS-invariant (predicted; table reads 297.1 cumulative) |
| P-09 | Before the first print, Sean records real hours for foot_saddle, tower and collet from a slicer pass in the "Real h (record)" column; the recomputed running total stays <= 300 or the shortfall is reported | Designer gate step8.6.5_designer_gate.md section 8 FIX 6; print_list.md order 0 | MANUAL Sean, print_list.md "Real h (record)" column (rate ASSUMED 20 cm3/h until then) | filled column and a total line | n.a. (bench action) |
| P-10 | The printed share by part count is stated as a sentence in a reader-facing release file with the three counts, not as a pointer to script output | ruling 12: "8.7 reports the printed share by part count"; A.10 item 7 | AUTO release_check.py C1 text match for bom.md (bom_share_wrong control); NEW test_release_plan.py::test_P10 checks print_list.md carries the sentence | FAIL "printed share text does not contain" | RED-expected (print_list.md says "See the line printed by `python release/release_check.py`") |
| P-11 | The probe results/probes/step8_parts.json is newer than every output/step8/*.step it describes, so print_bbox and mass come from the current STEP | LLM-PLM 2.1 (most concrete artifact wins); tdd_method Key Principle 9 | NEW test_release_plan.py::test_P11 (mtime compare) | pytest id | PASS-invariant (predicted; probe mtime 1796844018 > newest STEP 1796842886) |

### P controls (Key Principle 9)

| Family | Zero control (reads clean) | Known-bad control (must fire) | Existing id |
|---|---|---|---|
| P-03 bbox | real print_list.md (tower z 300.0 passes) | tower z 301.0; collet x 301.0 | test_broken_table_is_red[bbox_over_300], [bbox_x_over_300] |
| P-05 mass | real print_list.md | tower mass 0.001 kg | [mass_tiny] |
| P-06 hours | real print_list.md (297.1) | tower hours total 50.0 gives 305.1; hours each 5.00 x qty 3 against total 42 | [hours_over_cap], [hours_each_times_qty] |
| P-04 limits | real release_check.py and params.yaml | params printed.envelope_max set to 250 in a copy: the test fires because PRINT_MAX stays 300 | NEW |
| P-07 rate | real json | rate_cm3_per_h set to 15 in a copy: total 396 h, test fires | NEW |
| P-08 order | real print_list.md | delete the wingnut job row | NEW |
| P-10 share | real bom.md and print_list.md after the fix | print_list.md with the sentence removed | NEW (bom half exists as [bom_share_wrong]) |

## K Stock and BOM

Proves: the build uses only the 30-6060 pieces on hand, whole, buys no extrusion and no rails, and every part, purchase and fastener in release/bom.md is counted, declared or flagged with its open item.

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| K-01 | Every 30-6060 row in cut_list.md has Cut mm equal to Source mm and a Source in stock.on_hand (1540, 980, 952, 728, 644, 488, 468) | ruling 17: "No cuts, no mitres, no purchases of 8020"; params.yaml stock.on_hand | AUTO release_check.py C2 (cut_8020_shortened, cut_8020_no_such_length controls) | FAIL "ruling 17 allows whole members only", "is not an 8020 length on hand" | PASS-invariant |
| K-02 | Pieces used per length <= pieces on hand (1540: 3 of 4; 952: 1 of 1; 644: 1 of 2) | ruling 17; params.yaml stock.allocation | AUTO release_check.py C2 (cut_8020_over_stock control) | FAIL "used 5, on hand 4" | PASS-invariant |
| K-03 | No 8020 row in cut_list.md or bom.md names a mitre, angle, "cut to", or a length different from its source | ruling 17 ("no mitres") | NEW test_release_plan.py::test_K03 (word scan on 30-6060 rows) | pytest id | PASS-invariant (predicted) |
| K-04 | Six HGR15 rails, 1200 mm uncut: bom Bought qty 6, spares 0; no rail row in cut_list.md; Built-parts rail qty equals parts_cache instances (6) | rulings 4, 6; ruling 4: "No rail is cut" | AUTO release_check.py C1, C2 (rails_spares, rail_row_in_cut_list controls) | FAIL "HGR15 rails must be qty 6, spares 0", "is a rail row" | PASS-invariant |
| K-05 | Blocks: HGH15CA qty 6 used, spares 2, and the Owned cell says none are bought | ruling 6: "6 blocks used, 2 kit blocks spare, none bought" | AUTO release_check.py C1 (qty, spares); NEW test_release_plan.py::test_K05 (Owned cell has no "buy") | FAIL "HGH15CA blocks must be qty 6, spares 2" | PASS-invariant (predicted for the Owned half) |
| K-06 | No 30-6060 or other extrusion appears in "Stock to buy" or "Bought"; 8020-14089 corner brackets are joining hardware and are allowed | ruling 17; DN 63 (i): t_joints "bought as stock 8020 joining hardware" | NEW test_release_plan.py::test_K06 | pytest id | PASS-invariant (predicted) |
| K-07 | bom_stock_allocation.md Allocation lists every 30-6060 member of cut_list.md (3 x 1540 columns, X 952, S 644) and Consumption and "Jig consumes" equal the cut-list totals (6216 mm used) | ruling 17; params.yaml stock.allocation ("columns 3 x 1540; crossbar 1 x 952; stem 1 x 644"); generator build_parts/bom_tools.py gen_stock_md | NEW test_release_plan.py::test_K07 | pytest id | RED-expected (Allocation has X and S only; Consumption shows 1540 used 0; "Jig consumes 1596 mm") |
| K-08 | Bracket, T-nut and M6 screw quantities in bom_purchased.md equal release/bom.md Bought and Fasteners (brackets 2, T-nuts 108, M6 x 16 = 16 for brackets); no "printed brackets" paragraph for a build with none | brief K; release/bom.md; params.yaml hardware.purchased_bracket_joints (stale text) | NEW test_release_plan.py::test_K08 | pytest id | RED-expected (bom_purchased.md: brackets 8, T-nuts 115, M6 x 16 106) |
| K-09 | Every part in parts_cache/step8 with material other than "none" has a bom.md Built-parts row with qty equal to its instance count; every STEP has a record and every record a STEP | brief K "every built part appears in the BOM"; Detail 8.7.1 | AUTO release_check.py C1 (bom_row_dropped, bom_qty_wrong controls) | FAIL "built part X has no BOM row", "counted N, the build has M" | PASS-invariant |
| K-10 | Fastener quantities that come from head proxies in results/probes/step8_parts.json (cleat 12, seat 6, pad 6, post 6, plywood 42, bottom bracket 18, top bracket 12, shoulder 9) equal the bom.md Fasteners rows | bom.md header ("fasteners counted from the head proxies"); SE review step8.7_software_engineer_review.md BOM tie-out | NEW test_release_plan.py::test_K10 | pytest id | PASS-invariant (predicted; the SE tied these by hand at 8.7) |
| K-11 | Roll-in T-nut: bom Qty 108 equals 12 x 3 saddle + 42 plywood + 8 stand + 8 x 2 brackets + 2 x 3 tower skirt; packs bought x 12 >= qty + spares (10 packs = 120 >= 108 + 12) | bom.md Fasteners row "DERIVED sum"; params.yaml base.t_foot_bolts, base.plywood_bolts, base.stand_node_bolts, hardware.tnuts_per_bracket, tower.skirt_bolts | NEW test_release_plan.py::test_K11 | pytest id | PASS-invariant (predicted; sum measured by hand at plan time) |
| K-12 | Every bom.md Bought row carries a status: DECLARED standard or SKU, ASSUMED with the open item named, DERIVED, or "user's" (DN 48) | brief K; DN 61 (b) (PZRT ASSUMED); DN 63 (k) (SKU DECLARED by Sean) | NEW test_release_plan.py::test_K12 | pytest id | RED-expected (10 of 17 Bought rows carry no tag: rail, block, lead screw bar, track roller, PVC pipe, load cell, cell box, locknut, home switch, grease) |
| K-13 | Every ASSUMED value in bom.md points to a row of an "Open items" table that names what closes it and where (bearing bore vs Quinn's lift-stack note; M4, M5, M3 lengths set at fit-up) | brief K; step8.7_engineer_release.md "Open items for Sean" 2 and 3 | NEW test_release_plan.py::test_K13 | pytest id | RED-expected (22 ASSUMED mentions, 13 fastener rows, no Open items table in release/) |
| K-14 | Every Fasteners row has a non-empty Standard cell | brief K ("DECLARED standard"); standards named in bom.md are UNVERIFIED (list at the end) | NEW test_release_plan.py::test_K14 | pytest id | PASS-invariant (predicted) |
| K-15 | Filament spools x 0.8 kg >= (extruded + support + brim cm3) x 1.25 g/cm3, and the spare spool is extra (10 x 0.8 = 8.0 kg >= 7.43 kg DERIVED) | bom.md Bought Filament row; print_list.md "Filament about 7.4 kg"; results/step8_print_time.json | NEW test_release_plan.py::test_K15 | pytest id | PASS-invariant (predicted; 5943.2 cm3 x 1.25 = 7.429 kg) |
| K-16 | Every shop-made non-printed row (classes machined, sawn-drilled, plate-jigsaw, turned-bar, sheet) states why it is not printed | ruling 12: "Steel or machined only where a printed part cannot carry the load or the wear, with the reason stated" | NEW test_release_plan.py::test_K16 (a "Why not printed" cell) | pytest id | RED-expected (the Note column carries process and stock; no reason cell) |

### K controls

| Family | Zero control | Known-bad control | Existing id |
|---|---|---|---|
| K-01, K-02 8020 whole and within stock | real cut_list.md | 1540 cut to 1500; qty 5 of 1540; source 1200 | [cut_8020_shortened], [cut_8020_over_stock], [cut_8020_no_such_length] |
| K-03 no mitre | real cut_list.md | add a "mitre 30 deg" note on a 30-6060 row | NEW |
| K-04 rails | real bom.md and cut_list.md | rail spares 1; rail row in cut list | [rails_spares], [rail_row_in_cut_list] |
| K-05 blocks | real bom.md | block Owned cell "buy 2" | NEW |
| K-06 no extrusion purchase | real bom.md | add "30-6060 | 1000 mm | 1" to Stock to buy | NEW |
| K-07, K-08 file agreement | the three files after regeneration | drop the column row from bom_stock_allocation.md; set brackets 8 in bom_purchased.md | NEW (K-07 and K-08 are known-bad on the current files) |
| K-09 coverage | real bom.md | tower row dropped; tower qty 2 | [bom_row_dropped], [bom_qty_wrong] |
| K-10 proxy tie | real bom.md | cleat bolt qty 11 | NEW |
| K-11 T-nut and packs | real bom.md | 9 packs; T-nut qty 107 | NEW |
| K-12, K-13 status tags | a Bought row with a tag; an ASSUMED row with an open item | strip the tag from the locknut row; an ASSUMED row with no open item | NEW |
| K-15 spools | 10 spools | 9 spools (7.2 kg < 7.43 kg) | NEW |

## T Release tables

Proves: the tables (BOM, cut list, print list, drilling templates, weld list, basement hours) match the build of record, a shop can drill and cut from them, no weld or outside service is needed, and the hand and printer hours finish inside the month.

Family map. release_check.py proves: C1 every built part is in the BOM with its instance count, rails 6/0, blocks 6/2, bought parts named in params present, printed-share text equals the computed line (K-04, K-05, K-09, P-10); C2 no rail row, 8020 whole, within stock on hand, allocation members present (K-01, K-02); C3 print list complete, bbox, mass, hours (P-01 to P-06); C4 member template, STEP hole diameters in the table, 42 plywood rows, template PNG files (T-02, T-03, T-05, T-06); C5 empty weld list says so, a weld row has a reason (T-08); C6 numbered steps, every part named, five required phrases (O-01, O-03, O-14); C7 operation minutes, process and grand totals, printer line, an hours row per step, day plan present (T-09, T-10).

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| T-01 | `python release/release_check.py` exits 0 on release/ with 0 failures in 7 families, and `pytest tests/test_release_check.py` passes (40 tests: 7 real-release, 7 empty-release, 25 broken-table controls and 1 weld control) | gameplan.md Detail 8.7.1; ruling 20 ("release_check.py stays as the scripted subset") | AUTO release/release_check.py; tests/test_release_check.py | exit code and "0 failures in 0 of 7 families" line | PASS-invariant (40 passed, 44.0 s) |
| T-02 | Every shop-made member with a non-native hole, or with turning, milling or machining in its make text, has a Members row with datum and method | Detail 8.7.1 "every drilled member has a template"; ruling 17 | AUTO release_check.py C4 (drill_member_dropped control) | FAIL "drilled member X has no template row", "has no datum" | PASS-invariant |
| T-03 | Every non-native STEP hole diameter of a member (not 7.06 or 2.144) appears in its hole table | Detail 8.7.1; probe results/probes/step8_parts.json holes | AUTO release_check.py C4 (cleat_holes_dropped control) | FAIL "STEP hole Dd is not in its hole table" | PASS-invariant |
| T-04 | Every diameter in a member's hole table exists in that member's STEP holes (reverse direction) | brief T; B-9 | NEW test_release_plan.py::test_T04 | pytest id | PASS-invariant (predicted) |
| T-05 | Plywood hole rows equal len(base.plywood_bolts) (42) | params.yaml base.plywood_bolts; DN 55 (10) (match-drilled through the assembled base) | AUTO release_check.py C4 (plywood_hole_dropped control) | FAIL "plywood hole rows 41, base.plywood_bolts has 42" | PASS-invariant |
| T-06 | Template PNGs exist for drill_ring, stabilizer_ring, descent_arm; printed at 100 % the 100 mm bar measures 100 mm +- 0.5 (ASSUMED tolerance) | step8.7_engineer_release.md Files ("1:1, 100 mm bar"); drilling_templates.md | AUTO release_check.py C4 (file presence); MANUAL Sean prints one tile and measures the bar | FAIL "names X, file absent"; bar reading in the hours record | PASS-invariant (files); n.a. (bar, PNG not opened at plan time) |
| T-07 | For drill_ring, stabilizer_ring, descent_arm and plywood, each hole row's position (r and angle, or x and y) equals the STEP hole centre within 0.1 mm, and the count per diameter equals the STEP count for one instance | brief T; B-9; ruling 8 and DN 55 (10) | NEW test_release_plan.py::test_T07 (SE writes the Position parser per member format) | pytest id | n.a. (unrun; C4 compares diameters only) |
| T-08 | No weld in the build: weld_list.md is empty and says so; no parts_cache make text, params frame_upper.weld_sequence or release table names a weld except as "no weld"; a weld row without a reason fails | ruling 11: "Any weld that remains is listed with the reason"; ruling 17; weld_list.md | AUTO release_check.py C5 (weld_without_reason, test_weld_with_reason_is_clean); NEW test_release_plan.py::test_T08 (grep) | FAIL "weld 'W1' has no reason" | PASS-invariant (parts_cache hits: column.json "no weld (rulings 11, 17)") |
| T-09 | Operation hours by process sum to the Totals table and the grand total (110.40 h); every operation has minutes and a count | DN 62 (a): "per-part process, stock, tools and hours reported against the month"; basement_hours.md | AUTO release_check.py C7 (zero_minutes, blank_minutes, grand_total_wrong controls) | FAIL "grand total X differs from the operations sum" | PASS-invariant |
| T-10 | Every assembly step has an hours row | basement_hours.md; DN 62 (a) | AUTO release_check.py C7 | FAIL "assembly step N has no hours row" | PASS-invariant |
| T-11 | Day plan: last hand day <= 30, hours allocated per day <= hours available, allocated total within 0.2 h of the grand total (110.3 of 114.3 available over 25 days) | DN 62 (a): "Sean builds the jig in a basement in about one month" (30 days ASSUMED reading) | NEW test_release_plan.py::test_T11 | pytest id | PASS-invariant (predicted; plan reads day 25) |
| T-12 | Printer days = ceil(print total / 20 h per day) <= 30 and each print group finishes before the phase that needs it (days waiting on prints 0) | DN 62 (a); DN 63 (g); basement_hours.md Day plan (20 h per day ASSUMED) | NEW test_release_plan.py::test_T12 | pytest id | PASS-invariant (predicted; 297.1 / 20 = 14.9, day 15) |
| T-13 | Stock to buy covers the cut list: for each non-8020 stock line, bar length >= qty x cut + qty x kerf (3 mm ASSUMED), e.g. 6061 flat 50 x 25: 200 >= 3 x 59 + 9 | brief K; bom.md Stock to buy; cut_list.md | NEW test_release_plan.py::test_T13 | pytest id | PASS-invariant (predicted; the tightest line is 186 of 200) |
| T-14 | Every operation process is in {saw, drill, tap, mill, lathe, jigsaw, deburr, layout, insert, assembly, print}, and no release text asks for vendor machining, cutting, laser, waterjet or "if offered" services | DN 62 (a): "No outside services: no laser, waterjet or profile cutting, no vendor machining"; build constraint | NEW test_release_plan.py::test_T14 | pytest id | RED-expected (bom.md Bought, Lead screw bar: "buy with machined ends if offered") |

### T controls

| Family | Zero control | Known-bad control | Existing id |
|---|---|---|---|
| T-02, T-03 hole coverage | real tables | drill_ring row dropped; cleat_block B rows dropped | [drill_member_dropped], [cleat_holes_dropped] |
| T-04 reverse diameter | real tables | add a D12 hole row to anchor_block | NEW |
| T-05 plywood | real table (42) | drop P42 | [plywood_hole_dropped] |
| T-07 positions | real tables | shift one drill_ring hole 1.0 mm in a copy | NEW |
| T-08 weld | real weld_list.md; weld row with reason clean | weld row with blank reason; parts_cache make "welded" in a copy | [weld_without_reason], test_weld_with_reason_is_clean; NEW |
| T-09 hours | real basement_hours.md | grand total 115.40; minutes 0 | [grand_total_wrong], [zero_minutes], [blank_minutes] |
| T-11 month | real day plan | every operation minutes x 1.3 in a copy (finish day > 30) | NEW |
| T-12 printer | real day plan | printer 5 h per day (60 days) | NEW |
| T-13 bar lengths | real tables | bar 100 for the 50 x 25 line | NEW |
| T-14 services | real tables after fix | a process "laser" in basement_hours.md | NEW (known-bad on the current bom.md) |

## O Assembly order, load and unload

Proves: a person with a basement shop and no contact with the design team can build the jig by following release/assembly_order.md in order, with every part placed before it is needed, every slot opened before it is covered, every hold and tool named, and every internal code defined or removed.

### O1 Structure (automatable)

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| O-01 | Every parts_cache part with material other than "none" (31) is named in the Parts cell of some step | brief O (1); release_check C6 | AUTO release_check.py C6 (step_missing_part control) | FAIL "part X has no assembly-order step" | PASS-invariant |
| O-02 | Every bom.md Built-parts row, by its Part column (not its cache part), is named in a step, including anchor_cover, washer plates, spreader strips, floor strips, plywood | brief O (1); bom.md Built parts and Stock to buy | NEW test_release_order.py::test_O02 | pytest id | RED-expected (anchor_cover is in step 19 text but not in any Parts cell; C6 reads cache stems and misses it) |
| O-03 | Step numbers are unique, numeric, ascending | release_check C6 | AUTO release_check.py C6 | FAIL "step numbers must be unique" | PASS-invariant |
| O-04 | Slot ledger: for each T-slot line that takes roll-in or drop-in T-nuts (crossbar top, bottom, -y face; stem top, bottom, sides; column inboard and outboard), the step that inserts the nuts has a lower number than any step that covers the line (saddles, plywood, t_joint, receiver, tower, rails) | assembly_order.md header ("T-nuts in before anything covers a slot"); Designer gate step8.6.5_designer_gate.md section 6 item 1 | NEW test_release_order.py::test_O04 (a Covers and Needs column on the steps, or a ledger table the test reads) | pytest id | n.a. (unrun; steps 2, 3, 9 precede 4, 7, 8, 10 by reading) |
| O-05 | Order pairs hold: step 6 (plywood bolted, base) before step 12 (columns stand); step 11 (rails) before step 15 (blocks); steps 14, 15 (ring group) before steps 16, 17 (arms, cleat); inside step 17: cleat bolts, nuts on the far flank, then the arm along t, then the keeper from the top; tower rods and nuts under the cap (step 10) before the top guide (step 19); stabilizer blocks before lift blocks (step 15) | assembly_order.md header and "Order of the ring group before the arms (DERIVED)"; Designer gate section 6 items 2 to 5 | NEW test_release_order.py::test_O05 (pair list in the test) | pytest id | n.a. (unrun; holds by reading) |
| O-06 | The ring-group derivation numbers (drill ring reaches r 262; arm starts at s 170.99) equal the STEP extents within 0.1 mm, so the reason for the order is true | assembly_order.md derivation paragraph (MEASURED bbox, z_S 1115 to 1232) | NEW probe over output/step8 STEP in the column frame (freecadcmd, background) and test_release_order.py::test_O06 | results/probes JSON and pytest id | n.a. (unrun) |
| O-07 | The ring group can be raised from its trestle position to the rail bottom end and fed up the rails with every fixed part (stand_receiver, tie ring, saddles, loadcell_box) clear by >= 0 mm along the path | assembly_order.md steps 14 and 15; LLM-PLM 7.4 (interference and spatial validation) | NEW sweep probe extending results/probes/step8_sweep.json along the feed path | probe JSON min_dist per step | n.a. (unrun; the existing sweep covers poses load to top_stop only) |
| O-08 | Between the step that places the ring group on the rails and the step that engages the jackscrews, the text states how the group is held against sliding (prop, strap, or "hold at start pose with the stop sleeves") | DN 55 (7) (the hold is the self-locking screws, which exist from step 19); B-7 | NEW test_release_order.py::test_O08 (the steps between carry a "hold" word; a MANUAL Designer read confirms the method) | pytest id | RED-expected (steps 15 to 18 state no hold) |
| O-09 | Every step names the tool or tools and the access (from above, from below, from the far flank, through the column cell) for each fastener or operation | brief O (1); A.10 item 7 | NEW test_release_order.py::test_O09 (Tools cell non-empty; tool words from a declared allowlist: hex key sizes, wrench, hacksaw, drill, tap, heat-set iron, straightedge, feeler set, torque wrench) | pytest id | RED-expected (no tool column; B-6) |
| O-10 | Every step that places a fastener states count x size (M6 x 22), and the sum per size over all steps equals the bom.md Fasteners quantity less spares, or a per-unit multiplier is stated and applied | brief O (1); bom.md Fasteners | NEW test_release_order.py::test_O10 | pytest id | RED-expected (steps 11, 14, 17, 19 give "each" or "per" with no total) |
| O-11 | Every step has a Table cell naming the release table that holds its numbers, and each integer >= 2 in the step text appears in that table | brief O (1) ("every number cites its table"); A.10 item 2 | NEW test_release_order.py::test_O11 | pytest id | RED-expected (only step 5 names a table) |
| O-12 | Every bolt through a column skin (cleat M8 x 110, seat M8 x 80) is "snug" with the N m value from bom.md (2 N m), and no step gives a higher torque for them | Designer gate section 6 item 6 and section 8 FIX 2; bom.md Fasteners | NEW test_release_order.py::test_O12 | pytest id | PASS-invariant (predicted; steps 17 and 18 read "snug 2 N m") |
| O-13 | Every tool, consumable and supply a step or L-step names (isolator, lockout tag, tommy bar, trestles, straightedge, feeler set, heat-set iron, tap set, torque wrench, grease) is in bom.md or a "Tools and supplies" table | brief O; DN 62 (a); B-8 | NEW test_release_order.py::test_O13 | pytest id | RED-expected (no tool list; isolator, tag, tommy bar, trestles, drivers absent from bom.md) |

### O2 Lead-only hold, cable route, pad shimming

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| O-14 | assembly_order.md contains "locked out", "enable lamp", "coplanar", "box beside foot c", "before the stem", "bottom end" | release_check C6 | AUTO release_check.py C6 (phrase_missing is the control for "coplanar"; B controls for the other five are NEW) | FAIL "required text 'X' is absent" | PASS-invariant |
| O-15 | Load and unload sequence as a state machine: L1 locks out and confirms the lamp OFF before any step that puts a hand under the drill ring or into the mesh; power returns only after "clear hands" and before the lift command; U1 locks out before U2; no step reaches under the ring in the powered state | DN 55 (7), (8); ruling 20; params.yaml upper.park_lock; gameplan Detail 8.7.2 | NEW test_release_order.py::test_O15 (Kind column parser) | pytest id | PASS-invariant (predicted; L1 to L4, U1, U2 read in order) |
| O-16 | The release fits no park pin, block, flag or gear guard, and the text says the drivers-locked-out rule replaces the gear guards | DN 55 (7): "park pin, block, flag and switch dropped"; DN 55 (8): "Gear guard deleted" | NEW test_release_order.py::test_O16 (grep the BOM and steps) | pytest id | PASS-invariant (predicted) |
| O-17 | The isolator, lockout tag, enable lamp and the three motor drivers with their supply are each either in the BOM or declared the user's, and a step mounts and wires the lamp before step 23 | DN 55 (7) ("enable lamp"); DN 61 (c) (D16 lamp in the cell box, loadcell.lamp_hole_d); B-8 | NEW test_release_order.py::test_O17 | pytest id | RED-expected (no isolator or driver in bom.md; no step wires the lamp) |
| O-18 | Cable route: from each cell outboard to the drop line at s 340 (equals params loadcell.cable_s), strain relief, down the column outboard flank to the saddle, along the base slots to the cell box beside foot c; clip every 150 mm; one M20 gland; 3 leads + 1 supply (equals params loadcell.cable_entry); the a and b route along the crossbar slot to the stem is marked ASSUMED with the open item | gameplan DN 61 (c); params.yaml loadcell.cable_s, loadcell.cable_entry; step8.7_engineer_release.md open item 5 | NEW test_release_order.py::test_O18 (numbers read from params) | pytest id | n.a. (unrun; step 22 carries the numbers, the open-item flag is absent) |
| O-19 | The cell box is screwed to the plywood beside foot c with 4 wood screws, cable gland on the +x wall, matching params loadcell.box and cable_entry (x 210) | DN 55 (6): "Load-cell box screwed to the plywood beside foot c"; bom.md wood screw row | AUTO release_check.py C6 phrase "box beside foot c"; NEW test_release_order.py::test_O19 for screw count and wall | pytest id | PASS-invariant (predicted) |
| O-20 | Step 20 shims the three descent pads coplanar with the 0.1 / 0.2 / 0.5 mm set (equals params descent.shim_set) to 0.05 mm (work order row 27), names the straightedge and feeler set, and treats it as a fitting step | gameplan Detail 8.7.2 ("descent pads shimmed coplanar at fitting"); work order row 27 (step8.4_engineer_work_order.md line 65); ruling 10 (no parallelism verification; B-11) | NEW test_release_order.py::test_O20 | pytest id | RED-expected (the 0.05 tolerance is absent from the step) |
| O-21 | A dry run of load and unload without a core exists as a step after the lift stack, cable route and lamp, with the lamp checked dark when the drivers are off | assembly_order.md step 23; DN 55 (7) | NEW test_release_order.py::test_O21 (step 23 follows 19, 20, 22) | pytest id | PASS-invariant (predicted) |

### O3 Comprehension and outline

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| O-22 | Banned-code scan of release/*.md finds 0 banned codes outside the allowlist (Appendix A) | ruling 20 ("every internal code is defined or removed" in Detail 8.75 P-4); A.10 item 7 ("every internal code or abbreviation is introduced on first use or removed") | NEW test_release_comprehension.py::test_O22 (regex list in Appendix A) | per-file counts | RED-expected (assembly_order.md: 25 phase codes A0 to A6, 1 S or P code, 1 params key, 3 tag words, 1 z_S, 2 pose letters, 1 Design Note, 1 persona name; bom.md: 34 params keys, 34 tag words, 6 DN, 6 ruling numbers) |
| O-23 | A "Parts and terms" glossary exists in release/ and defines every part id, coordinate (s, t, z), pose or place name (park, start pose, capture end, mesh, ring group, tie ring, cleat, keeper, Dold nut, lift stack) used in the steps; each term is defined before its first use or in the glossary; the reader-facing step text uses the glossary names | A.10 item 7; Detail 8.75 P-4 ("every internal code ... is defined or removed") | NEW test_release_comprehension.py::test_O23 | pytest id | RED-expected (no glossary; 22 distinct underscore part ids appear in assembly_order.md undefined) |
| O-24 | Cold read: a reader agent given only release/ and the tool list (Read, Glob, Grep) answers the 10 questions in Appendix B; pass is 9 of 10 per reader on two readers, and Q8 (lockout) must be right | brief O (3); tdd_method.md Principle 5; A.4 TDD precondition | MANUAL Fact-Checker spawns two Sonnet readers at 8.75.17 and grades against the key | step8.75_fact_checker_release.md with a 10-line grade per reader | RED-expected (Q9 has no tolerance answer today; Q4 meets the machined-ends line) |
| O-25 | Cold-read controls: (zero) a reader given the release with the answer sentences for Q6 to Q10 removed fails those five; (known-bad) a reader given a copy with 1540 changed to 1450 in cut_list.md reports 1450, which shows the reader reads the release and not memory | tdd_method.md Key Principle 9 | MANUAL Fact-Checker; copies under D:/Unleashed Robotics/_scratch/cutjig/ | grade lines | n.a. (run at 8.75.17) |
| O-26 | The outline exists: research/sean/cr_scratch/step8.75_engineer_outline.md has one topic sentence per step group (A0 to A6 equivalents, in plain names) and per table, and one per load-sequence block | tdd_method.md Prompt 2; Manager open P-4 ("Order: plan O rows, then the topic-sentence outline"); A.4 TDD precondition | NEW test_release_comprehension.py::test_O26 (file exists; sentence count >= step-group count + 6 tables + 1) | pytest id | RED-expected (file absent) |
| O-27 | The outline was validated against O-01 to O-26 before the prose: step8.75_se_outline_validation.md exists, names pass or gap for every O row, ends "SIGNED", and its mtime is earlier than the mtime of the rewritten release/assembly_order.md | tdd_method.md Key Principle 5 ("Validate at outline stage"); Manager open P-4 ("No prose before 8.75.14 is signed"); A.10 item 1 | NEW test_release_comprehension.py::test_O27 (mtime order and row coverage) | pytest id | RED-expected (file absent) |

### O controls

| Family | Zero control | Known-bad control | Existing id |
|---|---|---|---|
| O-01, O-02 coverage | real file | foot_saddle replaced by "none" in Parts; anchor_cover removed from step 19 text | [step_missing_part]; NEW |
| O-04, O-05 order | real order | swap steps 2 and 4 (stem set before crossbar nuts); put arms (16) before ring group (14) | NEW |
| O-08 hold | a step 15 to 18 that carries the hold | the current text | NEW (known-bad on the current file) |
| O-09, O-10, O-11 tool, fastener, table cells | a rewritten step 5 and 6 with all three cells | step 6 with the tool cell blank; qty 43 against 42 | NEW |
| O-14 phrases | real file | "coplanar" replaced by "flush"; "locked out" deleted | [phrase_missing] (coplanar); NEW for the rest |
| O-15 hold sequence | real L1 to U2 | L1 deleted; "restore power" moved before L3 | NEW |
| O-18 cable | real step 22 | drop line s 324 in a copy; gland count 2 | NEW |
| O-20 shim | the step with 0.05 | the step without the tolerance (the current file) | NEW |
| O-22 banned codes | a clean paragraph | the current assembly_order.md | NEW |
| O-24 cold read | reader on the clean release | reader on the copy with answers removed | O-25 |
| O-27 order in time | outline mtime before release mtime | touch release first | NEW |

## F Process and repo

Proves: FreeCAD is found or the failure lists every folder searched, every part design is an editable PartDesign file that matches its record, the assembly is built from those files and exports STEP, a hand edit is reported and kept, gate claims are checkable from the repo, and the bookends and plan reporting exist.

| ID | Requirement | Source | Method | Evidence | Baseline |
|---|---|---|---|---|---|
| F-01 | The finder returns the FreeCAD 1.x install path from FREECADCMD, from PATH, and from any `Program Files*` layout on every drive (incl. the flat `bin` layout, `D:/Program Files (x86)/bin/freecadcmd.exe` on this machine) with FREECADCMD unset and PATH stripped; newest 1.x first; 0.x rejected and named | gameplan Detail 8.75 P-1 ("freecadcmd_path() also checks shutil.which, FREECADCMD, ... on every drive, including the flat layout"); Manager open C-1 | AUTO tests/test_freecad_finder.py F1 to F4 and F6 | pytest ids | RED-expected (state at the Manager open: both candidates absent, `freecadcmd_path()` returned None) |
| F-02 | On a miss the finder raises FreeCADNotFound listing every folder it searched, and never returns None | Detail 8.75 P-1 ("raises with the folders it searched rather than returning None") | AUTO tests/test_freecad_finder.py F5 (empty tree raises with the list; never None) | pytest ids | RED-expected |
| F-03 | `preflight_check(fcstd, expected_volume, expected_features, expected_bbox)` returns True on a match, raises with a diff report on a 1 % volume divergence, a missing feature or a bbox divergence, and does not write the file | LLM-PLM 5.2.1 (pre-flight diff law); Detail 8.75 P-1 | AUTO tests/test_freecad_finder.py F7 (zero: match and no-expectations; known-bad: volume one percent off, missing feature, bbox off; read-only) | pytest ids | RED-expected (no `preflight_check` at the Manager open) |
| F-04 | No new report, plan or log written after the 8.75 open says "FreeCAD is not installed" without a list of the folders searched | Detail 8.75 P-1 last bullet; Manager open section 1 close conditions | NEW test_process_repo.py::test_F04 (regex over research/sean/cr_scratch/step8.75_* and later files; quotes of the old sentence in a line that starts "Old:" or inside the corrections table are allowed) | pytest id | PASS-invariant (predicted) |
| F-05 | Each of the 34 part designs has parts_cache/step8/<part>.FCStd | ruling 20; LLM-PLM 2.4; Detail 8.75 P-1 | AUTO tests/test_step8_fcstd_parity.py FP-1 | pytest ids (per part) | RED-expected (0 FCStd files, B-14) |
| F-06 | Each instance id in the JSON has an object with that Label; the object is a PartDesign::Body (or an App::Link to one); Part::Feature appears only for fastener_heads, fastener_heads_mov, motor_keepout (LLM-PLM 2.5 cases 1 and 3) | LLM-PLM 2.4 ("Every part is a PartDesign::Body"), 2.5; Detail 8.75 P-1 | AUTO tests/test_step8_fcstd_parity.py FP-2, FP-3 | pytest ids | RED-expected |
| F-07 | Each Body has at least one feature and a Tip, so it shows a feature tree | LLM-PLM 2.4; Manager open pitfalls ("each Body must show a feature tree") | AUTO tests/test_step8_fcstd_parity.py FP-4 | pytest ids | RED-expected |
| F-08 | Volume and each bbox extent of each instance are within 0.1 % of parts_cache/step8/<part>.json; each FCStd is valid with the recorded solid count; the probe file is newer than every FCStd | Detail 8.75 P-1 ("within 0.1 %"); Manager open P-1b | AUTO tests/test_step8_fcstd_parity.py FP-5, FP-6, FP-7, FP-8 | pytest ids | RED-expected |
| F-09 | output/step8/jig_assembly.FCStd exists and holds one App::Link per instance: count equals the sum of instances over parts_cache/step8 (real parts and the three proxies) | LLM-PLM 2.7; Detail 8.75 P-1 ("App::Links") | NEW test_process_repo.py::test_F09 (JSON from a freecadcmd probe, pytest reads JSON) | probe JSON and pytest id | RED-expected (file absent) |
| F-10 | Each link placement equals the ledger within 0.01 mm and 0.01 deg (ASSUMED tolerance); the ledger is the per-instance world position in the parts_cache JSON; no link is displaced | LLM-PLM 7.5 (placement audit, item 3); Detail 8.75 P-1 ("placements checked against a ledger") | NEW test_process_repo.py::test_F10 | pytest id | RED-expected |
| F-11 | The five poses load, start, capture_end, park, top_stop are present; each moving instance is translated by the pose dz computed from params (upper.park_z, stop.start_z, capture) and every fixed instance is unchanged | Detail 8.75 P-1 ("the poses Quinn needs to review (load, start, capture_end, park, top_stop)"); Detail 8.6.1 pose list; Loftsman step8.6.4_loftsman_cross_review.md section 1 (pose dz table) | NEW test_process_repo.py::test_F11 | pytest id | RED-expected |
| F-12 | STEP is exported from the FCStd: output/step8/jig_assembly.step exists with mtime >= jig_assembly.FCStd, and each output/step8/<part>.step has mtime >= its FCStd | ruling 20 ("STEP as export only"); LLM-PLM 2.1 | NEW test_process_repo.py::test_F12 (mtime compare, volume sum of the STEP within 0.1 % of the FCStd) | pytest id | RED-expected |
| F-13 | Divergence demo on a copy: edit one sketch constraint in one part FCStd; the next build's preflight reports the divergence naming the part, feature and values, exits non-zero, and the edited file hash is unchanged | LLM-PLM 5.2.1; Detail 8.75 P-1 done-when ("reports the divergence instead of overwriting it") | NEW test_process_repo.py::test_F13 (freecadcmd in the background; zero: an unedited copy passes and rebuilds; known-bad: the edited copy) | log with sentinel line and sha256 pair | RED-expected |
| F-14 | Every build script that creates an FCStd (`build_parts/pd_*.py`, step8_assemble.py) calls `preflight_check` before `FreeCAD.newDocument` | LLM-PLM 5.2.1 ("every build script calls before FreeCAD.newDocument()") | NEW test_process_repo.py::test_F14 (AST order check; zero: a script with the call first; known-bad: a script without it) | pytest id | RED-expected (no pd_ scripts exist; the test is absent) |
| F-15 | results/step8_gate_evidence.json exists; every gate claim in the 8.6 and 8.7 closes has 1 to 5 summary lines, a log path, a sha256, a repo artifact value and a status; the status is recomputed by reading the repo artifact | Detail 8.75 P-5; Manager open P-5 ("Zero control in the script: planted false claim reads NOT FOUND") | NEW script and test from 8.75.5 (test_process_repo.py::test_F15) | JSON and pytest id | RED-expected (file absent) |
| F-16 | Manager bookends: step8.75_manager_open.md exists (now) and step8.75_manager_close.md exists at the close, written after the last 8.75 report | Detail 8.75 P-3; A.4 steps 1 and 7; A.5.2 | NEW test_process_repo.py::test_F16 (existence and mtime order) | pytest id | RED-expected (close absent; open present) |
| F-17 | accumulator.md has a "Cycle 8" entry in the section of each persona that wrote an 8.x report (Designer, Engineer, Loftsman, Software Engineer, Systems Engineer, Topologist) and of the Manager, plus 8.75 entries for each persona that runs in 8.75; the header date is >= 2026-12-09 | Detail 8.75 P-3 ("each persona section ... entries for 8.0 to 8.7"); A.5.2, A.5.3 | NEW test_process_repo.py::test_F17 (persona set derived from step8.* file names) | pytest id | RED-expected (header 2026-12-05; no Cycle 8 entry) |
| F-18 | Each later step close reports plan rows by ID: it lists every row ID of the sections in its scope with PASS, RED or n.a. and the run date, and no ID appears that the plan lacks | Detail 8.75 P-2 ("From then on, step closes report plan rows"); gameplan.md Quinn's note (2026-12-09) | NEW test_process_repo.py::test_F18 (regex `[YGCSRPKTOF]-\d\d` against research/sean/jig_test_plan.md) | pytest id | n.a. (no later close exists; checked at 8.75 close and each step after) |
| F-19 | Plan lint: every row of research/sean/jig_test_plan.md has six cells, a unique ID, a Source with a location, a Baseline in the allowed set; Method AUTO names an existing file or NEW; no row is a hardware test (rulings 7, 10); each UNVERIFIED source appears in the closing list | A.10 items 1 and 2; tdd_method.md Key Principle 7; brief rules | NEW tests/test_plan_lint.py | pytest id | PASS-invariant (predicted; run on this file) |

### F controls

| Family | Zero control | Known-bad control | Existing id |
|---|---|---|---|
| F-01 finder | tree with a flat-layout install; real D: install | empty tree | tests/test_freecad_finder.py F3, F6 / F5 |
| F-03 preflight | matching FCStd | volume 1 % off; missing feature; bbox off | F7 ids |
| F-05 to F-08 parity | ctrl_zero | ctrl_nofile, ctrl_missing, ctrl_type, ctrl_badlink, ctrl_nofeat, ctrl_vol, ctrl_bbox, ctrl_solids; a stale probe file | tests/test_step8_fcstd_parity.py header controls |
| F-09 to F-11 assembly | untouched assembly | one link displaced 1 mm; a pose with one moving part left behind; a missing link | NEW |
| F-12 export | STEP newer than FCStd | STEP older than FCStd (touch the FCStd) | NEW |
| F-13 divergence | unedited copy | sketch constraint edited in a copy | NEW |
| F-14 static preflight | pd script with the call first | pd script without the call | NEW |
| F-15 evidence | the real claims read FOUND | a planted false claim reads NOT FOUND | NEW (Manager open P-5) |
| F-16, F-17 bookends, accumulator | closes and entries present | remove the close file; remove one persona entry | NEW |
| F-19 plan lint | this file | a copy with a duplicate ID and a row with no Source | NEW |

## Appendix A. Banned-code list and allowlist (O-22)

Scope: release/bom.md, cut_list.md, print_list.md, drilling_templates.md, weld_list.md, basement_hours.md, assembly_order.md and the glossary. Test passes when every pattern below returns 0 matches after the allowlist is applied. Draft scanner: D:/Unleashed Robotics/_scratch/cutjig/m875_w1_plan_b/banned.py (counts below are from it, MEASURED).

| Class | Pattern (regex, case as shown) | Count today in assembly_order.md | In all 7 files |
|---|---|---|---|
| Phase codes | `\bA[0-6]\b`, `\b(S[1-6]\|P[01])\b` | 25 and 1 | 76 and 116 (hole labels A1, P1 and similar inflate this; the allowlist removes hole ids) |
| Design Note and ruling numbers | `\bDN\s*\d+`, `Design Note \d+`, `\b[Rr]uling[s]? \d+` | 1 (Design Note 55) and 0 | 7 DN, 8 ruling |
| Step and gate codes | `\b(W\d+\|N\d+\|P\d{2}\|Step 8\.\d+)` | 1 | 53 (mostly hole labels N1 to N5, T1 to T5, P1) |
| Params keys | `\b(frame_upper\|guide\|descent\|loadcell\|jackscrew\|base\|tower\|link\|liftmotor\|top_guide\|upper\|hardware\|printed\|ring\|stabilizer\|top_bracket\|bottom_bracket)\.[a-z_0-9]+` | 1 (upper.park_lock) | 38 |
| Status words without a gloss | `\b(DERIVED\|ASSUMED\|MEASURED\|DECLARED)\b` | 3 | 55 |
| Coordinate codes | `\bz_[SA]\b`, `\bs \d`, `\bt [-+]?\d` unless the glossary defines s, t, z | 1 z_S; s and t used in 12 steps | 2 z_S |
| Pose letters | `\bpose [A-Z]\b` | 2 (pose R, pose K) | 2 |
| Persona and review names | `\b(Designer\|Loftsman\|Topologist\|Quinn\|Engineer)\b` | 1 | 8 |
| Part ids | any `[a-z]+_[a-z_]+` equal to a parts_cache stem that the glossary does not define | 22 ids (anchor_block, bottom_bracket, cleat_block, descent_arm, descent_pad, descent_post, drill_ring, foot_saddle, link_pipe, link_socket, loadcell_box, loadcell_carrier, loadcell_seat, roller_carrier, stabilizer_ring, stand_receiver, t_crossbar, t_joint, t_stem, tie_segment, top_bracket, top_guide) | 31 stems |

Allowlist (match, do not count):
- Hole labels in the drilling_templates.md Holes table (the Hole column values, e.g. K1, B1, A1, P1, N1, T1) and their uses in that file.
- Standards and SKUs: M3 to M10 sizes with length, ISO, DIN, ASTM, ASME, EN numbers, 30-6060, 8020-14089, HGR15, HGH15CA, KRE32, EBFM14x3, 17HS19-2004S1, PZRT 3030, Tr14x3, NEMA 17, KP2K-30, S235, 6061, PVC Sch 40.
- File names of release tables and templates (bom.md, cut_list.md, and so on) and `release/templates/*.png`.
- Part ids that the glossary defines, written as the glossary writes them, with the plain name beside the id on first use in each file.
- Words "DERIVED" and "ASSUMED" only inside a "How to read this release" gloss that defines them once in plain words; elsewhere the plain gloss ("worked out from the model", "a working value; confirm at the bench") replaces them.
- Column-frame coordinates s, t, z inside a table cell after the glossary entry that defines them.

## Appendix B. Cold-read questions (O-24, O-25)

Reader: a Sonnet agent with Read, Glob and Grep restricted to release/ (all 7 tables, templates, glossary). Prompt: "You know a metal and 3D-printing shop but not this design. Answer from the files only; quote the line you used." Each answer below is in release/ today (location given); Q9 and Q4 turn on the fixes named in O-20 and T-14.

| Q | Question | Answer key and location | Facts that must appear |
|---|---|---|---|
| 1 | How many hours of your own work and how many printer hours does the build take, and on which day do your hands finish? | basement_hours.md Totals and Day plan: 110.4 h hands, 297.1 h printer, day 25 | 110.4; 297.1; day 25 |
| 2 | Which 30-6060 pieces does the build use, and is any cut or bought? | cut_list.md 8020 line and Cuts table: three 1540 columns, one 952 crossbar, one 644 stem, all whole; none bought | 3 x 1540; 952; 644; no cut; no purchase |
| 3 | How many linear rails and blocks are used, and what is bought for them? | bom.md Bought rows: 6 rails 1200 uncut, 6 blocks used and 2 spare; all owned, none bought | 6; 6 and 2; none bought |
| 4 | Does the build need welding or any outside machining? | weld_list.md ("No welds"); bom.md and basement_hours.md operations are saw, drill, mill, lathe, jigsaw | no welding; no outside service (fails today on "machined ends if offered") |
| 5 | Which three parts are marked out from a 1:1 paper template, and how are the plywood holes made? | drilling_templates.md Members: drill_ring, stabilizer_ring, descent_arm; plywood match-drilled through the assembled base | 3 names; match-drill |
| 6 | In what order do the T-nuts, the stem and the crossbar go together, and why? | assembly_order.md steps 2 to 4: crossbar nuts, stem nuts from its free end, then stem against the crossbar; the joints cover the slots | nuts before stem; joints cover slots |
| 7 | Why does the ring group go up the rails before the arms are fitted? | assembly_order.md header and steps 14 to 17: the drill ring reaches past where the arm starts, so it cannot pass an installed arm | ring cannot pass an installed arm |
| 8 | What must be true before any hand goes under the drill ring or into the mesh? | assembly_order.md Load and unload L1: drivers locked out at the isolator and tagged, enable lamp OFF | locked out; lamp OFF (mandatory) |
| 9 | How are the three descent pads brought to one plane, and to what tolerance? | assembly_order.md step 20: shim set 0.1 / 0.2 / 0.5 mm, straightedge then feeler; tolerance 0.05 mm after O-20 | shim set; straightedge and feeler; 0.05 mm |
| 10 | Where does each load-cell lead run, how many leads enter the box, and through what? | assembly_order.md step 22: outboard to the drop line, down the column flank, along the base slots to the box beside foot c; 3 leads + 1 supply through one M20 gland; clips every 150 mm | box beside foot c; 3 + 1; M20; 150 |

Grading: a question passes when every listed fact appears and no stated number differs from the key. Pass: 9 of 10 per reader, Q8 correct, two readers. O-25: reader A on the clean release; reader B on a copy with the sentences for Q6 to Q10 removed (expected 5 or more failures); reader C on a copy with cut_list.md 1540 changed to 1450 (expected to report 1450).

## Pinned values (re-pinning needs a Design Note naming who ruled)

| Value | Tag | Source |
|---|---|---|
| print bbox <= 300 mm per axis | DECLARED | ruling 12; params printed.envelope_max |
| print hours <= 300 | DECLARED | DN 63 (g) ("about 300") |
| planned print hours 297.1 | MEASURED volume, ASSUMED rate 20 cm3/h | results/step8_print_time.json |
| printed density 1250 kg/m3; filament 1.25 g/cm3; spool 0.8 kg | DECLARED; DECLARED; ASSUMED | params printed.density; bom.md |
| mass tolerance 2 %; hours tolerance 0.1 h | ASSUMED | release_check.py MASS_TOL, HOURS_TOL |
| rails 6 spares 0; blocks 6 spares 2 | DECLARED | rulings 4, 6 |
| 8020 on hand 1540 x 4, 980 x 4, 952 x 1, 728 x 2, 644 x 2, 488 x 2, 468 x 2 | DECLARED | ruling 17; params stock.on_hand |
| roll-in T-nuts 108 | DERIVED | bom.md; params base.* |
| kerf 3 mm; printer 20 h per day; month = 30 days; hand days 4 h weekday, 8 h weekend | ASSUMED | cut_list.md; basement_hours.md; DN 62 (a) |
| coplanar tolerance 0.05 mm; shim set 0.1, 0.2, 0.5 | DECLARED | work order row 27; params descent.shim_set |
| FCStd volume and bbox match 0.1 %; placement ledger 0.01 mm, 0.01 deg | DECLARED; ASSUMED | Detail 8.75 P-1; LLM-PLM 7.5 (no figure stated) |
| cold-read pass 9 of 10, two readers | ASSUMED | this plan |

## Sources UNVERIFIED

- ASSEMBLY.md: only the final section ("Assembly order and shop release") read; cited by no row except as a pointer.
- Standards named in bom.md (ISO 4762, 4032, 7089, 7093-1, 7379, 10511, DIN 7984, 975, 103, 51502, ASME B18.6.1, ASTM D1785, EN 60423): the standards were not read; K-14 asks only that a Standard cell exists.
- Vendor sheets (8020-14089 hole pattern and SKU: params.yaml hardware.bracket_sku says unconfirmed, DN 63 (k) has Sean declare it; PZRT 3030; Dold EBFM14x3; Schaeffler KRE32-PP-A; HIWIN HGR15 and HGH15CA; StepperOnline 17HS19-2004S1): not read.
- release/templates/*.png: not opened; the "1:1, 100 mm bar" statement comes from step8.7_engineer_release.md and drilling_templates.md (T-06).
- tests/test_step8_fcstd_parity.py (FP-1 to FP-8, read from its docstring) and tests/test_freecad_finder.py (F1 to F7, read from section headings and test names) are in progress files; the rows may move when the Engineer and the Software Engineer finish them.
- Classification of motor_keepout as a frozen proxy under LLM-PLM 2.5 case 1: from the brief and ALLOW_FEATURE; the keepout prism's own record was not read.
- step8.6.4_loftsman_cross_review.md: sections 0 and 1 read (pose dz table); the rest not read.
- Quinn's gameplan lines named in the Manager open (research/quinn/gameplan.md): not read; no row cites them.
- Persona anchors for the accumulator check (F-17): the Systems Engineer and Writer, Editor, Fact-Checker sections do not all exist in accumulator.md (sections found: Manager, Engineer, Software Engineer, Systems Engineer, Designer, Loftsman, Topologist); whether the Fact-Checker, Writer and Editor need new sections is a Manager call at 8.75.20.
