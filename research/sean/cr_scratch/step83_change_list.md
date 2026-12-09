## 0 Scope and rules

Step 8.3 gate 1 change list (The Engineer, 2026-12-07). Judged by `research/sean/cr_scratch/step83_audit.py` (A4-1, A4-2 at gate 1; A4-3, A4-4 at gate 2). Sean approves this list (gate 1); execution is gate 2. Report and runs: `research/sean/cr_scratch/step8.3_engineer_list.md`.

Inputs: params.yaml, docs/sketches/proposed_params.yaml, research/quinn/sketch3d/proposed_overlay_12.3.yaml and proposed_overlay_12.4.yaml (12.4 wins), design_12.4.yaml `delete:`, placeholders.md, research/quinn/cr_scratch/step12.4_engineer_layout.md `## Sean-owned changes`, step2_lift_decision.md section 6 (governs), Design Note 55.

Dispositions (relative to params.yaml, the file of record):
- **ADD**: key enters params.yaml with Quinn's value, unit, source, status and expr; if it sits in the docs/sketches overlay it is deleted there in the same edit (section 4).
- **CHANGE**: params.yaml leaf takes the new value or text.
- **VOID**: deleted part. A params.yaml leaf is kept with its value and gains the source prefix `VOID 2026-12-xx (<ruling>): `; tests, probes, build_parts and frozen records that read it keep loading; deletion of the leaf goes to the 8.4 work order. A key that lives only in an overlay is not promoted; a docs/sketches overlay key stays there as frozen history. Group rows (`grp.*`) cover every key with that stem.
- **KEEP**: value unchanged; HELD rows name the Step that restates them.
- Owner: `Quinn (fixed)` = DECLARED by Quinn (Notes from Quinn 2026-12-07 item 3); the leaf status stays as Quinn wrote it (ASSUMED moduli stay ASSUMED). `Sean` = the 63 keys of the Sean-owned table, one row each, plus Sean's rulings; the "Sean signs" column is blank for Sean at gate 1. `Engineer (Sean approves)` = R2-16 rewrites assigned to this step.

## 1 Decisions for Sean at gate 1

1. **K-1 Stabilizer two-block exprs (`guide.k_stab_couple`, `guide.stiffness_stabilizer_frame`): promote Quinn's accepted values and drop the two exprs (Rec.).** With `guide.stab_block_count` set to 1 (Design Note 55 (4)), both exprs evaluate the one-block case and no longer equal the accepted 0.2504 N/um; stiffness is closed (Quinn DN 29). The one-block estimate stays with Quinn as B7-2 (N18). Rejected alternative: keep the exprs and restate the value (a stiffness rerun, which Quinn closed). Both leaves are tagged ASSUMED; each source opens with the two-block basis (Software Engineer FIX 9).
2. **K-2 Printer-key collision (`printed.material`, `top_bracket.material`, `bottom_bracket.material`): rename the leaves `material_grade`, values unchanged (Rec.).** `build_parts/common.py` `_PRINTER_KEY` (gate B2) matches a leaf named `material`; validate_params, test_P1_accepts_seed, test_P20_new_keys_pass_printer_key_filter and test_P20_printer_filter_not_weakened go red under Quinn's names. Rejected alternative: amend the gate B2 regex (test_P20_printer_filter_not_weakened pins it).
3. **K-3 `frame.members` schema: complete Quinn's entries with `source_mm` (C 644, A/B 468) and `role`, cuts as saw cuts (Rec.).** `bom_tools.gen_stock_md` and `check_allocation` read `source_mm`, `role` and integer `Cut_mm`; Quinn's entries carry `id`, `cut_mm` 559.96 / 377.68, `qty`, `end`. Rejected alternative: keep Quinn's schema and rewrite both generators to infer the source piece. bom_stock_allocation.md `Cut_mm` = round(frame.members cut_mm) (C 560, A/B 378); `frame.members` keeps 559.96 / 377.68; check_allocation, test_P3_1540_unused, both P3 controls and the P5 compare stay unchanged (whole-mm chop-saw cut list, Software Engineer FIX 6).
4. **D-3 Park below the 1 m class start: carry test_P10_working_stroke_per_core_class as expected red (Rec.).** Red today (959.84 against 965) and after (947.84 against 953). Rejected alternative: re-derive the park rule here (U13 is Quinn's).
5. **D-4 `icd.mass_target` 40 kg: KEEP and ask Quinn whether it still applies (Rec.).** W is 63.67 kg (was 82.51); no ruling retires the target.
6. **P-1 pytest: ruled by Sean.** pytest 9.2.0 installed in a venv on D: (`python -m venv --system-site-packages "D:/Unleashed Robotics/_scratch/cutjig/venv"`, then `"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pip install --no-cache-dir pytest`; nothing written to C:). The gate 2 runs use this python.

## 2 Gate 2 execution order

1. Pre-run (P-1 venv and FIX 1 conftest in place), repo root, venv python `D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe`, TMP and TEMP on D:, PYTHONDONTWRITEBYTECODE=1, no `freecadcmd` builder run from here to step 9: `python -m pytest tests research/quinn/sketch3d/test_sketch3d.py --collect-only -q -p no:cacheprovider > before_collect.txt` and `python -m pytest tests research/quinn/sketch3d/test_sketch3d.py -q -rfE -p no:cacheprovider > before_log.txt`, saved to research/sean/cr_scratch/step83_runs/; record collected / pass / fail against the gate 1 baseline (step8.3_engineer_list.md section 8: 749 collected, 692 pass, 57 fail, 0 error; failing node IDs in D:/Unleashed Robotics/_scratch/cutjig/open4/e83/before_log.txt) and name any difference before an edit.
2. Red-first: section 5 REWRITE rows in tests/test_params_bom.py (T-001 tables, T-006, T-027, T-059) and the new test_P18_stop_height_is_park_minus_stroke written first; run those node IDs on the old params.yaml: each is red. T-009 is a refactor (literal 8 read from three keys, 7.5 + 1.3 - 0.8 = 8.0): green before and after. Log to step83_runs/redfirst_log.txt.
3. params.yaml: section 3 ADD and CHANGE rows; VOID marks; K-1, K-2, K-3 as ruled; R2-16 texts (section 6). Rerun step 2's node IDs: each is green, or sits in an EXPECTED-RED or held REWRITE row. Log to step83_runs/redfirst_green_log.txt.
4. Overlay reduction: section 4 keys deleted from docs/sketches/proposed_params.yaml in the same edit (K2 shadowing clean: no key in both files).
5. Tests and probes: section 5 REWRITE and RETIRE rows; retirement table (test ID, old criterion, reason, replacement) in the same file as the edit record.
6. report_assumptions.md: rows and counts line regenerated for every promoted ASSUMED or DECLARED leaf (test_P7_every_assumed_or_declared_listed).
7. bom_stock_allocation.md regenerated from `frame.members` (K-3): gen_stock_md writes `Cut_mm` = round(cut_mm) (C 560, A/B 378); the "1540 reserved for columns" sentence (columns are steel tube; the 1540s are free) and the "whole stock piece, no saw cut" sentence in `bom_tools.gen_stock_md` retire.
8. After-run, same interpreter, paths and flags as step 1: `... --collect-only -q -p no:cacheprovider > after_collect.txt` and `... -q -rfE -p no:cacheprovider > after_log.txt` in step83_runs/. Then `python research/sean/cr_scratch/step83_audit.py --list research/sean/cr_scratch/step83_change_list.md --checks A4-3 --inv-before step83_runs/before_collect.txt --inv-after step83_runs/after_collect.txt` and `... --checks A4-4 --res-before step83_runs/before_collect.txt,step83_runs/before_log.txt --res-after step83_runs/after_collect.txt,step83_runs/after_log.txt`. A newly red test outside section 5 stops the gate.
9. Builders (`freecadcmd`) only after step 8.

No ASSEMBLY.md edit at 8.3 (N8): section 7 goes to The Systems Engineer.

## 3 Keys

| # | Key | Disposition | Old | New | Status | Owner | Sean signs | Reason / ruling |
|---|---|---|---|---|---|---|---|---|
| K-001 | `base.floor_contact` | ADD | absent | the jig stands on a loose 3/4 in plywood ... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-002 | `base.floor_pad` | ADD | absent | [210.0, 60.0, 2.0] | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-003 | `base.foot_gusset` | ADD | absent | two printed CF-PC gussets per column, one... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-004 | `base.foot_gusset_height` | ADD | absent | 100.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-005 | `base.foot_gusset_material` | ADD | absent | printed.material_grade | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; value repointed to printed.material_grade (Decision K-2, Software Engineer FIX 10) |
| K-006 | `base.foot_gusset_print_orientation` | ADD | absent | web face on the bed: the 100 tall leg and... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-007 | `base.foot_gusset_s` | ADD | absent | [260.0, 390.0] | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-008 | `base.foot_gusset_t` | ADD | absent | [30.0, 80.0] | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-009 | `base.footprint_tip_edge` | ADD | absent | 190.0 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-010 | `base.layout` | ADD | absent | star: member C (30-6060) along column c's... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-011 | `base.member_end_r` | ADD | absent | 395.0 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-012 | `base.node_bracket_leg` | ADD | absent | 100.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-013 | `base.node_bracket_material` | ADD | absent | printed.material_grade | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; value repointed to printed.material_grade (Decision K-2, Software Engineer FIX 10) |
| K-014 | `base.node_bracket_print_orientation` | ADD | absent | side face on the bed: the 60 member heigh... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-015 | `base.node_brackets` | ADD | absent | four printed CF-PC wedge brackets, one in... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-016 | `base.node_member_back` | ADD | absent | 164.961524 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-017 | `base.plate_thickness` | CHANGE | params 12 | 0.0 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-018 | `base.plywood` | ADD | absent | [914.4, 914.4, 19.05] | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-019 | `base.plywood_bolt` | ADD | absent | M6 x 25 SHCS ISO 4762 8.8 from below, M6 ... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-020 | `base.plywood_bolts` | ADD | absent | [[-63.79, 19.51], [-178.7, 120.49], [-243... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-021 | `base.plywood_centre` | ADD | absent | [33.78, -19.5] | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-022 | `base.plywood_rot` | ADD | absent | 15.0 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-023 | `base.spare_extrusion` | ADD | absent | not used: the 30-6060 star on the floor m... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-024 | `base.stand_node` | ADD | absent | member C top face under the drill axis: s... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-025 | `base.stand_node_size` | ADD | absent | [120.0, 120.0, 8.0] | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-026 | `base.stand_node_tol` | ADD | absent | 1.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-027 | `base.uplift_check` | ADD | absent | least foot load 31.6 N (foot b, ring path... | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-028 | `bolt_down.count` | CHANGE | params 4 | 0 | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-029 | `bolt_down.method` | CHANGE | params foot plate 100 x 60 x 8 on two M6 T-nuts ... | free-standing: the jig rests on the floor... | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-030 | `bottom_bracket.blade_height` | ADD | absent | 32.0 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-031 | `bottom_bracket.blade_thickness` | ADD | absent | 5.0 | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-032 | `bottom_bracket.body_s` | ADD | absent | [125.0, 163.0] | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-033 | `bottom_bracket.box_down` | ADD | absent | 20.0 | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-034 | `bottom_bracket.box_up` | ADD | absent | 81.2 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-035 | `bottom_bracket.box_wall` | ADD | absent | 12.0 | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-036 | `bottom_bracket.diaphragms` | ADD | absent | [163.0, 192.5, 222.0] | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-037 | `bottom_bracket.flange_half` | ADD | absent | 50.7 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-038 | `bottom_bracket.form` | ADD | absent | printed CF-PC, one piece per column: two ... | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-039 | `bottom_bracket.half_width` | ADD | absent | 59.69834843183213 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-040 | `bottom_bracket.k_blades` | ADD | absent | 7186.085 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-041 | `bottom_bracket.k_body` | ADD | absent | 4790.575 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-042 | `bottom_bracket.k_crank` | ADD | absent | 3664.949 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-043 | `bottom_bracket.k_foot` | ADD | absent | 12233.869 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-044 | `bottom_bracket.k_radial` | ADD | absent | 624.987 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-045 | `bottom_bracket.material` | ADD | absent | leaf renamed bottom_bracket.material_grade; value 'printed.material_grade' | DECLARED | Quinn (fixed) | | Quinn 12.4; gate B2 printer-key regex; Decision K-2 |
| K-046 | `bottom_bracket.print_orientation` | ADD | absent | flange face on the bed: printer Z along t... | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-047 | `bottom_bracket.wall` | ADD | absent | 10.0 | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-048 | `collet.core_stop_z` | ADD | overlay 42.5 | 30.5 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-049 | `descent.arm_z` | ADD | absent | 1034.48 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-050 | `frame.end_x` | VOID | params 232 | leaf marked VOID | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (star base, Detail 12.4 item 9); end member centre ... |
| K-051 | `frame.joints` | CHANGE | params 8 | 2 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-052 | `frame.members` | CHANGE | params [{"id": "rail", "source_mm": 644, "cut_mm... | C 559.96 x1 from 644 (square); A/B 377.68 x2 from 468 (30 deg mitre one end) | DERIVED | Quinn (fixed) | | Quinn 12.4; schema completed per Decision K-3: each entry gains source_mm (644, 468) and role; cuts are saw cuts |
| K-053 | `frame.notch` | VOID | params [20, 30, 2] | leaf marked VOID | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (star base, Detail 12.4 item 9); datum C slot-line ... |
| K-054 | `frame.support_x` | VOID | params 112 | leaf marked VOID | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (star base, Detail 12.4 item 9); plate support cent... |
| K-055 | `frame_upper.foot` | ADD | overlay members a, b (theta 150, 30) on foot plat... | all three columns on identical feet on th... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-056 | `frame_upper.foot_bolt_slot_x` | ADD | overlay 15 | 15.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-057 | `frame_upper.foot_bolts_a` | ADD | absent | [[-165.705, 112.99], [-180.705, 87.01], [... | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-058 | `frame_upper.foot_bolts_b` | ADD | absent | [[180.705, 87.01], [165.705, 112.99], [20... | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-059 | `frame_upper.foot_bolts_c` | ADD | absent | [[-15.0, -200.0], [15.0, -200.0], [-15.0,... | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-060 | `frame_upper.foot_c_bolt_count` | VOID | overlay 12 | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); member c fo...; stays in docs/sketches overlay as frozen history |
| K-061 | `frame_upper.foot_c_bolt_rows` | VOID | overlay [60, 90] | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); rail bolts ...; stays in docs/sketches overlay as frozen history |
| K-062 | `frame_upper.foot_c_plate_mass` | VOID | overlay 2.245 | not promoted | - | Sean | signed 2026-12-07 (DN 58) | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); steel 7850 ...; stays in docs/sketches overlay as frozen history |
| K-063 | `frame_upper.foot_c_plate_x` | VOID | overlay 220 | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); member c fo...; stays in docs/sketches overlay as frozen history |
| K-064 | `frame_upper.foot_c_plate_y` | VOID | overlay 130 | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); Design Note...; stays in docs/sketches overlay as frozen history |
| K-065 | `frame_upper.foot_c_slot_x` | VOID | overlay 15 | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); rail top sl...; stays in docs/sketches overlay as frozen history |
| K-066 | `frame_upper.foot_c_support_x` | VOID | overlay 97 | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); plate-suppo...; stays in docs/sketches overlay as frozen history |
| K-067 | `frame_upper.foot_c_support_y` | VOID | overlay [-214, -189] | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE in R2-7 (column c on the same foot as a and b); plate-suppo...; stays in docs/sketches overlay as frozen history |
| K-068 | `frame_upper.foot_krot` | VOID | absent | not promoted | - | Sean | signed 2026-12-07 (DN 58) | Quinn NO ROLE: NO ROLE since Rerun: floor contact (the foot on the arm and the flo... |
| K-069 | `frame_upper.foot_plate_mass` | ADD | overlay 1.484 | 3.46185 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-070 | `frame_upper.foot_plate_x` | ADD | overlay 90 | 210.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-071 | `frame_upper.member_length_rail` | ADD | overlay 1935.5 | 1923.5 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml |
| K-072 | `frame_upper.radius` | ADD | overlay 274 | 290.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-073 | `frame_upper.tie_plate_r_out` | ADD | overlay 310 | 326.0 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-074 | `frame_upper.top_tie_z` | ADD | overlay 1987.4 | 1975.4 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml |
| K-075 | `guide.block_bolt_cbore` | ADD | absent | 4.5 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-076 | `guide.block_length_listing` | ADD | absent | 41.4 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-077 | `guide.carriage_separation` | ADD | absent | 758.0 | DERIVED | Quinn (fixed) | | Quinn 12.3 |
| K-078 | `guide.k_carriage_radial` | ADD | absent | 200000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.3 |
| K-079 | `guide.k_flexure` | VOID | absent | not promoted | - | Quinn (fixed) | | ring-ear flexure term; ring ears deleted (design_12.4.yaml, Detail 12.4 R2); 12.4 uses top_bracket.k_blades |
| K-080 | `guide.k_frame_ring` | ADD | absent | 182.9 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4 |
| K-081 | `guide.k_frame_stab` | ADD | absent | 312.31 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4 |
| K-082 | `guide.k_lift_yaw` | ADD | absent | 25785.739841 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-083 | `guide.k_rail_mount` | ADD | absent | 40000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.3 |
| K-084 | `guide.k_ring_ear` | VOID | absent | not promoted | - | Sean | signed 2026-12-07 (DN 58) | Quinn NO ROLE: NO ROLE in R2 (ring ears and R1 drop brackets deleted); re-evaluate... |
| K-085 | `guide.k_stab_couple` | ADD | absent | 9723.784518 | ASSUMED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; value of record (Quinn accepted 2026-12-07, stiffness closed, Quinn DN 29); expr dropped at promotion: it evaluates the two-block basis (Decision K-1; one-block estimate B7-2, N18); params source opens: two-block value accepted by Quinn 2026-12-07 (DN 29), expr dropped at 8.3; one-block estimate open as B7-2 (N18): |
| K-086 | `guide.k_stab_ear` | VOID | absent | not promoted | - | Sean | signed 2026-12-07 (DN 58) | Quinn NO ROLE: NO ROLE in R2 (ring ears and R1 drop brackets deleted); re-evaluate... |
| K-087 | `guide.k_stab_pitch` | VOID | absent | not promoted | - | Quinn (fixed) | | 12.3 two-block pitch term, replaced by guide.k_stab_couple (Quinn 12.4); one block per Design Note 55 (4) |
| K-088 | `guide.k_stab_post` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 post bracket term; stab_post/top/plate deleted, design_12.4.yaml (Detail 12.4 R2) |
| K-089 | `guide.kit_rail_length` | ADD | absent | 1200.0 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-090 | `guide.lift_block_count` | ADD | absent | 1 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-091 | `guide.path_factor` | ADD | absent | 1.5 | DERIVED | Quinn (fixed) | | Quinn 12.3 |
| K-092 | `guide.rail_face` | ADD | absent | inboard | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-093 | `guide.rail_length` | ADD | absent | 701.4 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4 |
| K-094 | `guide.rail_length_low` | ADD | absent | 762.8 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-095 | `guide.ring_bracket_offset` | ADD | absent | 55.7 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4 |
| K-096 | `guide.stab_block_count` | ADD | absent | 1 | DECLARED | Sean (DN 55 (4)) | | Quinn 12.3; one HGH15CA per stabilizer carriage, Quinn handoff note item 6, Design Note 55 (4); R2-4; Quinn 12.3 value 2 |
| K-097 | `guide.stab_block_pitch` | ADD | absent | 61.4 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-098 | `guide.stab_bracket_offset` | ADD | absent | 600.0 | DERIVED | Quinn key, value per DN 55 (4) | | Quinn 12.3; expr evaluated at stab_block_count 1 = guide.stab_lower_block_offset (Design Note 55 (4)); Quinn 12.3 value 630.7; block position detailed at 8.6 |
| K-099 | `guide.stab_carriage_span` | ADD | absent | 61.4 | DERIVED | Quinn key, value per DN 55 (4) | | Quinn 12.3; expr evaluated at stab_block_count 1 (one block, Design Note 55 (4)); Quinn 12.3 value 122.8 |
| K-100 | `guide.stab_hang_offset` | ADD | absent | 235.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-101 | `guide.stab_joint_krot` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 post bracket term; stab_post/top/plate deleted, design_12.4.yaml (Detail 12.4 R2) |
| K-102 | `guide.stab_lower_block_offset` | ADD | absent | 600.0 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-103 | `guide.stab_plate_krot` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 post bracket term; stab_post/top/plate deleted, design_12.4.yaml (Detail 12.4 R2) |
| K-104 | `guide.stab_post_length` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 post bracket term; stab_post/top/plate deleted, design_12.4.yaml (Detail 12.4 R2) |
| K-105 | `guide.stab_section_inertia` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 post bracket term; stab_post/top/plate deleted, design_12.4.yaml (Detail 12.4 R2) |
| K-106 | `guide.stab_top_length` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 post bracket term; stab_post/top/plate deleted, design_12.4.yaml (Detail 12.4 R2) |
| K-107 | `guide.stack_clear` | ADD | absent | 10.0 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-108 | `guide.stiffness_ring_frame` | ADD | absent | 0.1738 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4 |
| K-109 | `guide.stiffness_stabilizer_frame` | ADD | absent | 0.2504 | ASSUMED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4; value of record (Quinn accepted 2026-12-07, stiffness closed, Quinn DN 29); expr dropped at promotion: it evaluates the two-block basis (Decision K-1; one-block estimate B7-2, N18); params source opens: two-block value accepted by Quinn 2026-12-07 (DN 29), expr dropped at 8.3; one-block estimate open as B7-2 (N18): |
| K-110 | `guide.stroke` | ADD | absent | 625.0 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4 |
| K-111 | `guide.type` | ADD | overlay profile rail on the side face of each fra... | HGR15 profile rail on the inboard face of... | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-112 | `hanger.residual_stiffness_min` | VOID | overlay 229.13 | not promoted | - | Quinn (fixed) | | Quinn NO ROLE: NO ROLE: retired with the triangle hanger (Detail 12.3 item 3 R1); stays in docs/sketches overlay as frozen history |
| K-113 | `icd.datum_a` | CHANGE | params frame top plane (base plate underside, z ... | frame top plane (base-frame top, receiver... | DECLARED | Quinn (fixed) | | Quinn 12.3; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-114 | `icd.floor_above_datum_a` | CHANGE | params 40 | 28 | DERIVED | Quinn (fixed) | | Quinn 12.3; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-115 | `icd.footprint_x` | CHANGE | params 644 | 789.16 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-116 | `icd.footprint_y` | CHANGE | params 608 | 683.43 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-117 | `icd.stop_height` | CHANGE | params 184.84 | 322.84 | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4 |
| K-118 | `jackscrew.anchor_bearing_z` | ADD | overlay 990.5 | 1057.94 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-119 | `jackscrew.anchor_z` | ADD | overlay 975.5 | 1042.94 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-120 | `jackscrew.guide_bearing_z` | ADD | overlay 1860.5 | 1848.5 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml |
| K-121 | `jackscrew.length` | ADD | overlay 900 | 820.56 | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-122 | `jackscrew.placement` | ADD | absent | inboard | DECLARED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-123 | `jackscrew.placement_reason` | ADD | absent | inboard holds at R 290: screw s_max 212 +... | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.4 |
| K-124 | `jackscrew.thread_start_z` | ADD | overlay 1010.5 | 1077.94 | DERIVED | Sean | signed 2026-12-07 (DN 58) | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-125 | `jackscrew.top_guide_z` | ADD | overlay 1875.5 | 1863.5 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml |
| K-126 | `jig.datum_a_above_floor` | ADD | overlay 60 | 81.05 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-127 | `link.angle` | ADD | absent | [90.0, 210.0, 330.0] | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-128 | `link.count` | ADD | absent | 3 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-129 | `link.form` | ADD | absent | three M8 steel threaded rods (class 4.6, ... | DECLARED | Quinn (fixed) | | Quinn 12.3+12.4 |
| K-130 | `link.length` | ADD | absent | 742.0 | DERIVED | Quinn (fixed) | | Quinn 12.3 |
| K-131 | `link.mass` | ADD | absent | 0.737 | DERIVED | Quinn (fixed) | | Quinn 12.3 |
| K-132 | `link.radius` | ADD | absent | 150.0 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-133 | `link.rod_d` | ADD | absent | 8.0 | DECLARED | Quinn (fixed) | | Quinn 12.3 |
| K-134 | `loadcell.cable_s` | ADD | overlay 324 | 340.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-135 | `loadcell.carrier_bolt_z` | ADD | overlay [980.5, 993.5] | [1047.94, 1060.94] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-136 | `loadcell.cell_z` | ADD | overlay [917.5, 939.5] | [984.94, 1006.94] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-137 | `loadcell.clamp_bolt_s` | ADD | overlay 262 | 278.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-138 | `loadcell.clamp_bolt_z` | ADD | overlay [836.5, 896.5] | [903.94, 963.94] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-139 | `loadcell.foot_z` | ADD | overlay [945.5, 955.5] | [1012.94, 1022.94] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-140 | `loadcell.s_in` | ADD | overlay 174 | 190.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-141 | `loadcell.s_out` | ADD | overlay 304 | 320.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-142 | `loadcell.seat_leg_s` | ADD | overlay [248, 272] | [264.0, 288.0] | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-143 | `loadcell.seat_leg_z` | ADD | overlay [821.5, 911.5] | [888.94, 978.94] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-144 | `loadcell.seat_shelf_s` | ADD | overlay [272, 304] | [288.0, 320.0] | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-145 | `loadcell.seat_shelf_z` | ADD | overlay [891.5, 911.5] | [958.94, 978.94] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-146 | `loadcell.web_z_top` | ADD | overlay 998.5 | 1065.94 | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-147 | `park_pin.lug_leg_s_in` | VOID | absent | not promoted | - | Quinn (fixed) | | park pin, lug, block dropped, Design Note 55 (7); R2-11 RETIRED |
| K-148 | `park_pin.lug_mass` | VOID | overlay 0.42 | not promoted | - | Quinn (fixed) | | park pin, lug, block dropped, Design Note 55 (7); R2-11 RETIRED; stays in docs/sketches overlay as frozen history |
| K-149 | `park_pin.lug_web_t` | VOID | absent | not promoted | - | Quinn (fixed) | | park pin, lug, block dropped, Design Note 55 (7); R2-11 RETIRED |
| K-150 | `printed.E_xy` | ADD | absent | 2600.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-151 | `printed.E_z` | ADD | absent | 1470.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-152 | `printed.creep_factor` | ADD | absent | 0.8 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-153 | `printed.design_temperature` | ADD | absent | 30.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-154 | `printed.flange_thickness` | ADD | absent | 10.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-155 | `printed.hdt` | ADD | absent | 114.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-156 | `printed.k_rot_flange_oop` | ADD | absent | 17460000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-157 | `printed.k_rot_flange_twist` | ADD | absent | 15150000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-158 | `printed.k_rot_flange_twist_2blk` | ADD | absent | 156820000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-159 | `printed.k_rot_insert` | ADD | absent | 146110000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-160 | `printed.k_rot_through` | ADD | absent | 146110000.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-161 | `printed.load_duration_factor` | ADD | absent | 0.9203 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-162 | `printed.material` | ADD | absent | leaf renamed printed.material_grade; value unchanged | DECLARED | Quinn (fixed) | | Quinn 12.4; leaf name 'material' trips build_parts/common.py _PRINTER_KEY (gate B2) in validate_params; rename per Decision K-2 |
| K-163 | `printed.orientation` | ADD | absent | load plane in XY: bracket printed lying o... | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-164 | `printed.preload_loss_day` | ADD | absent | 0.137 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-165 | `printed.preload_loss_month` | ADD | absent | 0.195 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-166 | `printed.yield_xy` | ADD | absent | 45.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-167 | `printed.yield_z` | ADD | absent | 20.0 | ASSUMED | Quinn (fixed) | | Quinn 12.4 |
| K-168 | `receiver.shoulder_z` | ADD | overlay 12 | 0.0 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-169 | `receiver_seat.angle_leg` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-170 | `receiver_seat.angle_thickness` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-171 | `receiver_seat.form` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-172 | `receiver_seat.material` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-173 | `receiver_seat.size_y` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-174 | `receiver_seat.spigot_hole_dia` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-175 | `receiver_seat.thickness` | VOID | absent | not promoted | - | Quinn (fixed) | | receiver seat deleted, design_12.4.yaml delete (Quinn DN 28); Sean re-seats on the stand node (8.5) |
| K-176 | `ring.ear_s_out` | VOID | overlay 291.0 | not promoted | - | Sean | signed 2026-12-07 (DN 58) | Quinn NO ROLE: NO ROLE in R2 (ring ears and R1 drop brackets deleted); re-evaluate...; stays in docs/sketches overlay as frozen history |
| K-177 | `ring.ear_theta_offset` | VOID | overlay 11.95 | not promoted | - | Sean | signed 2026-12-07 (DN 58) | Quinn NO ROLE: NO ROLE in R2 (ring ears and R1 drop brackets deleted); re-evaluate...; stays in docs/sketches overlay as frozen history |
| K-178 | `stab_bracket.ear_root_s` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-179 | `stab_bracket.ear_root_t` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-180 | `stab_bracket.ear_thickness` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-181 | `stab_bracket.form` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-182 | `stab_bracket.mass` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-183 | `stab_bracket.plate_thickness` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-184 | `stab_bracket.post_t_outer` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-185 | `stab_bracket.tube` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-186 | `stab_bracket.wall` | VOID | absent | not promoted | - | Quinn (fixed) | | R1 steel stabilizer bracket deleted, design_12.4.yaml delete stab_ear/plate/post/top (Detail 12.4 R2) |
| K-187 | `stabilizer.mass` | ADD | overlay 4.371 | 3.501 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml |
| K-188 | `stabilizer.stiffness_min` | ADD | overlay 22.5 | 0.143 | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-189 | `stockmap.arm_length` | ADD | overlay 18 | 34.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-190 | `stop.collar_top_z` | CHANGE | params 159.84 | 147.84 | DERIVED | Quinn (fixed) | | Quinn 12.3; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-191 | `stop.collar_top_z_min` | CHANGE | params 152.75 | 140.75 | DERIVED | Quinn (fixed) | | Quinn 12.3; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-192 | `stop.height_range` | CHANGE | params [184.84, 315] | [322.84, 453.0] | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4 |
| K-193 | `stop.height_z` | CHANGE | params 184.84 | 322.84 | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4 |
| K-194 | `stop.start_z` | CHANGE | params [834.84, 965] | [822.84, 953] | DERIVED | Quinn (fixed) | | Quinn 12.3; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-195 | `top_bracket.blade_height` | ADD | absent | 19.0 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-196 | `top_bracket.blade_thickness` | ADD | absent | 4.0 | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-197 | `top_bracket.foot_s` | ADD | absent | [190.0, 222.117] | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-198 | `top_bracket.foot_t` | ADD | absent | [35.0, 59.69834843183213] | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-199 | `top_bracket.form` | ADD | absent | printed CF-PC, one piece per column: flan... | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-200 | `top_bracket.k_blades` | ADD | absent | 7423.857132 | DERIVED | Quinn (fixed) | | Quinn 12.4 |
| K-201 | `top_bracket.material` | ADD | absent | leaf renamed top_bracket.material_grade; value 'printed.material_grade' | DECLARED | Quinn (fixed) | | Quinn 12.4; gate B2 printer-key regex; Decision K-2 |
| K-202 | `top_bracket.print_orientation` | ADD | absent | flange face on the bed: printer Z along t... | DECLARED | Quinn (fixed) | | Quinn 12.4 |
| K-203 | `tray.notch_ab_x_jig` | ADD | overlay 189.29 | 143.147367 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-204 | `tray.notch_ab_y_jig` | ADD | overlay 29.0 | 37.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-205 | `tray.notch_c_y_jig` | ADD | overlay -171 | -187.0 | DERIVED | Quinn (fixed) | | Quinn 12.4; promote: delete from docs/sketches/proposed_params.yaml |
| K-206 | `tray.z_max_jig` | ADD | overlay 37 | 25.0 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-207 | `tray.z_min_jig` | ADD | overlay 12 | 0.0 | DERIVED | Quinn (fixed) | | Quinn 12.3; promote: delete from docs/sketches/proposed_params.yaml; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-208 | `upper.park_stroke` | CHANGE | params 775.0 | 625.0 | DERIVED | Quinn (fixed) | | Quinn 12.3+12.4 |
| K-209 | `upper.park_z` | CHANGE | params 959.84 | 947.84 | DERIVED | Quinn (fixed) | | Quinn 12.3; stack chain on the 12.3 receiver seat (deleted at 12.4); restated with the stand at 8.5 |
| K-210 | `upper.travel_max` | CHANGE | params 650 | 500.0 | DECLARED | Quinn (fixed) | | Quinn 12.3+12.4; status kept DECLARED (human gate 3g ruling 3, capture max 500; REGISTER_STATUS in test_P2) |
| K-211 | `upper.metal_stop` | CHANGE | text: rated 1000 N axial | metal descent stop on three pads on the descent arms (descent.arm_z), owned by the upper assembly; per-pad band 617.63 to 1852.90 N; the nut is never a stop | DECLARED | Engineer (Sean approves) | | R2-16a MOVED (W 63.67 kg, step2_lift_decision.md 6.2); pad, post, arm rating written back at 8.6 |
| K-212 | `upper.park_lock` | CHANGE | text: metal pin latch, flag | lead-only hold: self-locking Tr14x3 (mu threshold 0.0738 against 0.15) with an enable lamp; no pin, block, flag or switch | DECLARED | Sean (DN 55 (7)) | | R2-16b MOVED; R2-11 RETIRED; Design Note 55 (7) |
| K-213 | `upper.manual_raise` | VOID | text: ratchet hoist | leaf marked VOID (text kept for check_icd) | - | Engineer (Sean approves) | | R2-16n manual raise RETIRE; no hoist line on the jig (R2-15e); ICD_FIELDS entry waits on N8/N9 |
| K-214 | `upper.raise_fuse` | VOID | 300 | leaf marked VOID | - | Engineer (Sean approves) | | shear link in the manual-raise hoist line (U15) retires with it, R2-16n; ICD_FIELDS entry waits on N8/N9 |
| K-215 | `upper.load_clearance` | KEEP | 50 | 50 | ASSUMED | Quinn (fixed) | | U13 park rule unchanged; upper.park_z 947.84 reads it (Quinn 12.3) |
| K-216 | `upper.captured_length` | KEEP | 465.07 | 465.07 | DERIVED | Quinn (fixed) | | 500 core minus dome offset; layout-independent |
| K-217 | `upper.drill_advance_500core` | KEEP | 534.93 | 534.93 | DERIVED | Quinn (fixed) | | layout-independent |
| K-218 | `stop.pad_thickness` | KEEP | 12 | 12 | ASSUMED | Sean | | descent pads ride the stack (R2-10 MOVED); rating and detail at 8.6 |
| K-219 | `stop.pad_xy` | KEEP | [0, 214] | [0, 214] (stale: column face 244 at R 274) | ASSUMED | Sean | | R2-10 MOVED: pad position on the 12.4 descent arm written back at 8.6; tests that pin it are pending |
| K-220 | `stop.pad_hole_dia` | KEEP | 6.6 | 6.6 | ASSUMED | Sean | | R2-10, 8.6 |
| K-221 | `stop.pad_hole_x` | KEEP | 15 | 15 | ASSUMED | Sean | | R2-10, 8.6 |
| K-222 | `stop.pad_width` | KEEP | 60 | 60 | ASSUMED | Sean | | R2-10, 8.6 |
| K-223 | `stop.pad_length` | KEEP | 60 | 60 | ASSUMED | Sean | | R2-10, 8.6 |
| K-224 | `stop.owner` | KEEP | upper assembly | upper assembly | DECLARED | Quinn (fixed) | | gate B5 |
| K-225 | `stop.g_stop` | KEEP | 25 | 25 | DECLARED | Quinn (fixed) | | gate rule |
| K-226 | `stop.margin` | KEEP | 5 | 5 | ASSUMED | Quinn (fixed) | | unchanged |
| K-227 | `stop.rated_load` | CHANGE | 1000 (= loads.axial_design) | 1852.90 N one-pad bound; per-pad band 617.63 to 1852.90 N in source | DERIVED | Engineer (Sean approves) | | R2-16d MOVED (W 63.67 kg, step2_lift_decision.md 6.2); component rating written back at 8.6 |
| K-228 | `icd.stop_rating` | CHANGE | 1000 | 1852.90 (equals stop.rated_load) | DERIVED | Engineer (Sean approves) | | R2-16e follows R2-16d; ASSEMBLY.md row R2-16f waits on N8 |
| K-229 | `icd.datum_b` | KEEP | receiver register bore axis, located through the plate | unchanged; text names the deleted plate | ASSUMED | Sean | | HELD 8.5: datum B re-stated with the receiver re-seat on the stand node (R2-13) |
| K-230 | `icd.datum_c` | KEEP | rail slot line, plate keys, stop pin | unchanged; text names deleted plate keys | ASSUMED | Sean | | HELD 8.5: datum C on member C re-stated with the stand (R2-16h) |
| K-231 | `icd.mounting_pattern` | KEEP | T-slot 30 pitch, M6 T-nuts | unchanged | ASSUMED | Quinn (fixed) | | 30-6060 star keeps the T-slot pattern (frame.members, Quinn 12.4) |
| K-232 | `icd.coaxiality_budget` | KEEP | 1.0 | 1.0 | ASSUMED | Quinn (fixed) | | unchanged |
| K-233 | `icd.coaxiality_chain` | CHANGE | [0.32, 0.2, 0.283, 0.15]; [0] plate key/stop pin, [1] receiver spigot | values kept; source: [0] stand node pad to member C, [1] collet to stand, [2] rail to column, [3] carriage guide | ASSUMED | Engineer (Sean approves) | | R2-16h MOVED: entries [0], [1] name deleted parts; allocations confirmed or re-split at 8.5 / 8.6 (G-4) and written back |
| K-234 | `icd.keepout_radius` | KEEP | 86.2 | 86.2 | DERIVED | Quinn (fixed) | | unchanged |
| K-235 | `icd.cable_exit` | KEEP | back cap, tray in the base | unchanged | ASSUMED | Sean | | load-cell cable route G-5 at 8.7 |
| K-236 | `icd.core_lead_in_capture` | KEEP | 10 | 10 | ASSUMED | Sean | | HELD 8.5 (collet redesign) |
| K-237 | `icd.core_lead_in_centring` | KEEP | 0.25 | 0.25 | ASSUMED | Sean | | HELD 8.5 |
| K-238 | `icd.core_lead_in_bore` | KEEP | 56.0 | 56.0 | ASSUMED | Sean | | HELD 8.5 |
| K-239 | `icd.core_axis_offset_max` | KEEP | 0.805 | 0.805 | DERIVED | Sean | | HELD 8.5 |
| K-240 | `icd.core_lead_in_clearance_min` | KEEP | 2.055 | 2.055 | DERIVED | Sean | | HELD 8.5 |
| K-241 | `icd.core_lead_in_capture_min` | KEEP | 9.31 | 9.31 | DERIVED | Sean | | HELD 8.5 |
| K-242 | `icd.column_foot_moment` | CHANGE | 100; source 'column foot on the frame slot lines' | 100 kept as placeholder; source: three identical 210 x 210 x 10 feet (frame_upper.foot), value from 8.6 | ASSUMED | Engineer (Sean approves) | | R2-16g MOVED; 2.R moments retire; value written back at 8.6 |
| K-243 | `icd.torque_reaction` | CHANGE | not carried by the base | carriages, printed top brackets, rails, columns, feet, star; core end through collet, stand, stand node pad, member C | DECLARED | Engineer (Sean approves) | | R2-16j MOVED (12.4 base.stand_node); Detail 4 REWRITE |
| K-244 | `icd.tipover_statement` | CHANGE | unbolted tip force 158 N; bolt-down required | free-standing on the star (789.16 x 683.43) on a loose 914.4 plywood sheet, no floor anchors; least foot load 31.6 N at foot b (Quinn lower bound) | DECLARED | Engineer (Sean approves) | | R2-16k MOVED; R2-12 REPLACED (base.footprint_tip_edge, base.uplift_check) |
| K-245 | `icd.mass_target` | KEEP | 40 | 40 | ASSUMED | Sean | | no ruling; W 63.67 kg already exceeds it (as 82.51 did); question D-4 to Sean |
| K-246 | `hoist.anchor_member` | VOID | 728 30-6060 cross member | leaf marked VOID (text kept for check_icd) | - | Engineer (Sean approves) | | no hoist eye on the jig, shop hook (R2-15e); manual raise RETIRE R2-16n; ICD_FIELDS entry waits on N8/N9 |
| K-247 | `column.spacing` | VOID | 548 (rails at y +-274) | leaf marked VOID | - | Quinn (fixed) | | base rails deleted; columns at frame_upper.radius 290 (Quinn 12.4, Notes from Quinn item 3); ICD_FIELDS entry waits on N8/N9 |
| K-248 | `strap.rating` | KEEP | 80 | 80 | ASSUMED | Sean | | R2-16c KEEP (U14 core strap) |
| K-249 | `strap.handle_radial` | KEEP | 250 | 250 | ASSUMED | Sean | | R2-16c KEEP |
| K-250 | `install.hook_height_min` | ADD | overlay 3307.8 z_S | 3316.86 z_S = frame top 2106.45 (tie 1975.40 + box 50 + datum 81.05) + rod top 960.41 + rigging 250 | DERIVED | Engineer (Sean approves) | | R2-15e KEPT, restated at 8.3 (F-9): +21.05 datum, -12 tie (Quinn 12.3) = +9.05; promote: delete from docs/sketches/proposed_params.yaml |
| K-251 | `bolt_down.floor_fastener` | VOID | M8 | leaf marked VOID | - | Quinn (fixed) | | no floor fixings, bolt_down.count 0 (Quinn 12.4) |
| K-252 | `bolt_down.head_access` | VOID | same sector as access.key_sector_deg | leaf marked VOID | - | Quinn (fixed) | | no floor fixings (Quinn 12.4) |
| K-253 | `foot.*` | VOID | bolt-down foot 100 x 60 x 8 (5 keys) | leaves marked VOID | - | Quinn (fixed) | | no floor fixings, bolt_down.count 0 (Quinn 12.4) |
| K-254 | `base.spigot_hole_dia` | VOID | 160.4 | leaf marked VOID | - | Quinn (fixed) | | R2-16h: retires with the base plate (Quinn DN 26, base.plate_thickness 0.0) |
| K-255 | `base.slot_centres` | VOID | [[-255, 289], [-90, 289], [75, 289], [240, 289], [-240, -289], [-75, -289], [90, -289], [255, -289]] | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-256 | `base.key_pocket_xy` | VOID | [160, 259] | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-257 | `base.pin_pocket_xy` | VOID | [249, 0] | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-258 | `base.drain_xy` | VOID | [-172, 0] | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-259 | `base.column_notch` | VOID | [70, 65] | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-260 | `base.column_notch_x` | VOID | 35 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-261 | `base.key_pocket_size` | VOID | 12 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-262 | `base.pocket_depth` | VOID | 4 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-263 | `base.pin_pocket_size` | VOID | [10, 14] | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-264 | `base.key_width` | VOID | 11.5 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-265 | `base.pin_dia` | VOID | 6.0 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-266 | `base.pin_x` | VOID | 247 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-267 | `base.drain_hole_dia` | VOID | 26 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-268 | `base.slot_width` | VOID | 7 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-269 | `base.slot_length` | VOID | 20 | leaf marked VOID | - | Quinn (fixed) | | base plate feature; base plate deleted (Quinn DN 26, 12.3 base.plate_thickness 0.0) |
| K-270 | `park_pin.*` | VOID | group | not promoted; overlay keys stay in docs/sketches overlay as frozen history | - | Sean (DN 55 (7)) | | park pin, lug, block, flag, switch dropped, Design Note 55 (7); R2-11 RETIRED |
| K-271 | `guard.*` | VOID | group | not promoted; overlay keys stay in docs/sketches overlay as frozen history | - | Quinn (fixed) | | gear guard deleted (Quinn 12.3, placeholders.md hazards); Design Note 55 (8) |
| K-272 | `hanger.*` | VOID | group | not promoted; overlay keys stay in docs/sketches overlay as frozen history | - | Quinn (fixed) | | triangle hanger and hexapod deleted (Quinn DN 26 R1); R2-14 REPLACED |
| K-273 | `ring.ear_*` | VOID | group | not promoted; overlay keys stay in docs/sketches overlay as frozen history | - | Quinn (fixed) | | ring ears deleted (design_12.4.yaml, Detail 12.4 R2); R2-4 |
| K-274 | `frame_upper.foot_c_*` | VOID | group | not promoted; overlay keys stay in docs/sketches overlay as frozen history | - | Quinn (fixed) | | Quinn NO ROLE in R2-7: column c on the same foot as a and b |

## 4 Overlay reduction (docs/sketches/proposed_params.yaml)

Deleted from the overlay in the params edit, 40 keys (39 Quinn keys promoted from the overlay plus `install.hook_height_min`): `collet.core_stop_z`, `frame_upper.foot`, `frame_upper.foot_bolt_slot_x`, `frame_upper.foot_plate_mass`, `frame_upper.foot_plate_x`, `frame_upper.member_length_rail`, `frame_upper.radius`, `frame_upper.tie_plate_r_out`, `frame_upper.top_tie_z`, `guide.type`, `install.hook_height_min`, `jackscrew.anchor_bearing_z`, `jackscrew.anchor_z`, `jackscrew.guide_bearing_z`, `jackscrew.length`, `jackscrew.thread_start_z`, `jackscrew.top_guide_z`, `jig.datum_a_above_floor`, `loadcell.cable_s`, `loadcell.carrier_bolt_z`, `loadcell.cell_z`, `loadcell.clamp_bolt_s`, `loadcell.clamp_bolt_z`, `loadcell.foot_z`, `loadcell.s_in`, `loadcell.s_out`, `loadcell.seat_leg_s`, `loadcell.seat_leg_z`, `loadcell.seat_shelf_s`, `loadcell.seat_shelf_z`, `loadcell.web_z_top`, `receiver.shoulder_z`, `stabilizer.mass`, `stabilizer.stiffness_min`, `stockmap.arm_length`, `tray.notch_ab_x_jig`, `tray.notch_ab_y_jig`, `tray.notch_c_y_jig`, `tray.z_max_jig`, `tray.z_min_jig`

VOID overlay keys stay in the overlay as frozen history (12 Quinn keys in rows, plus the `park_pin.*`, `guard.*`, `hanger.*`, `ring.ear_*`, `frame_upper.foot_c_*` groups). After the edit no key is in both files.

## 5 Tests and probes

| # | File | Function | Disposition | Names | Criterion or reason | Replacement | Hold |
|---|---|---|---|---|---|---|---|
| T-001 | `tests/test_params_bom.py` | `<module>` | REWRITE | ICD_FROZEN, CHANGED tables | re-pin to 12.4: icd.floor_above_datum_a 28; icd.stop_height and stop.height_z 322.84; stop.collar_top_z 147.84; stop.height_range [322.84, 453.0] DERIVED; stop.start_z [822.84, 953]; upper.travel_max 500; upper.park_z 947.84 DERIVED; upper.park_stroke 625; icd.footprint 789.16 / 683.43; icd.stop_rating 1852.90; icd.column_foot_moment stays 100; VOID-marked leaves stay listed (leaf present); NEW_P15: base.plate_thickness 0.0 DECLARED, bolt_down.count 0 DECLARED, bolt_down.method K-029 text DECLARED; NEW_P17: stop.collar_top_z_min 140.75 DERIVED |  | pending: icd.stop_rating (R2-16d) and icd.column_foot_moment (R2-16g) written back at 8.6 |
| T-002 | `tests/test_params_bom.py` | `test_P10_icd_frozen_keys_exist_with_source_and_status` | KEEP | ICD_FROZEN | reads the re-pinned module table |  |  |
| T-003 | `tests/test_params_bom.py` | `test_P10_every_key_in_concept_icd_table_exists` | KEEP | concept ICD table | no leaf deleted at 8.3, stays green; disposition held |  | HELD N9 |
| T-004 | `tests/test_params_bom.py` | `test_P10_coaxiality_chain_sums_inside_budget` | KEEP | icd.coaxiality_chain | values kept (R2-16h changes the source only) |  | pending: allocations confirmed at 8.5 / 8.6 (R2-16h, G-4) |
| T-005 | `tests/test_params_bom.py` | `test_P10_working_stroke_per_core_class` | EXPECTED-RED | upper.park_z, stop.start_z | red before (959.84 against 965) and after (947.84 against 953): park below the 1 m class start; Design Notes 23 park; Decision D-3 |  | cleared by Quinn (park rule U13, D-3) |
| T-006 | `tests/test_params_bom.py` | `test_P10_stop_ownership_upper_assembly` | REWRITE | upper.metal_stop | literal '1000' replaced: metal_stop names three pads and contains stop.rated_load formatted to 0.01 (1852.90); ASSEMBLY.md hard-stop sentence assertion kept (R2-16l); the base-side stop-key scan exempts collet.core_stop_z by name (core-seat ledge height, not the descent stop; precedent collet.core_seat_width, renamed from core_stop_width) |  | HELD N8 (sentence); pending: rating at 8.6 (R2-16a) |
| T-007 | `tests/test_params_bom.py` | `test_P10_assembly_load_loop_ten_members` | KEEP | ASSEMBLY.md load path | ASSEMBLY.md load path not edited at 8.3; REWRITE on the stand path when the Systems Engineer edits it (R2-16m) |  | HELD N8 |
| T-008 | `tests/test_params_bom.py` | `test_P18_changed_value` | KEEP | CHANGED | reads the re-pinned module table |  |  |
| T-009 | `tests/test_params_bom.py` | `test_P18_collar_top_recomputed_from_params` | REWRITE | stop.collar_top_z | nut plate literal 8 read as nut.plate_thickness + washer.thickness - nut.washer_pocket_depth (Detail 4, LF-13); 119.84 + 28 = 147.84 (DERIVED) |  |  |
| T-010 | `tests/test_params_bom.py` | `test_P18_stop_height_is_collar_top_plus_g_stop` | RETIRE | stop.height_z, stop.collar_top_z | goes red at gate 2: 147.84 + 25 = 172.84 against 322.84; Quinn 12.3 sets stop.height_z = upper.park_z - guide.stroke (capture end) | tests/test_params_bom.py::test_P18_stop_height_is_park_minus_stroke (new: equality to park - guide.stroke, and stop.height_z >= stop.collar_top_z + stop.g_stop as a bound) |  |
| T-011 | `tests/test_params_bom.py` | `test_P18_clamped_range_and_step` | KEEP | stop.collar_top_z, stop.collar_top_z_min | 147.84 - 140.75 = 7.09, unchanged (DERIVED) |  |  |
| T-012 | `tests/test_params_bom.py` | `test_P18_start_z_and_park_arithmetic` | KEEP | stop.start_z, upper.park_z, upper.park_stroke | rules hold on the 12.4 values: 322.84 / 453 + 500 = 822.84 / 953; 147.84 + 750 + 50 = 947.84; 947.84 - 322.84 = 625 (DERIVED) |  |  |
| T-013 | `tests/test_params_bom.py` | `test_P6c_working_stroke_per_core_class` | KEEP | stop.start_z, stop.height_range | 500, 500 against travel 500 (DERIVED) |  |  |
| T-014 | `tests/test_params_bom.py` | `test_P6d_park_clears_core_both_lengths` | KEEP | upper.park_z | 897.84 >= 647.84; park rule holds (DERIVED) |  |  |
| T-015 | `tests/test_params_bom.py` | `test_P6_split_ids_a_to_d_each_have_a_home` | KEEP | park | function names unchanged at 8.3 |  |  |
| T-016 | `tests/test_params_bom.py` | `test_P3_1540_unused` | KEEP | 1540 | star cuts from 644 and 468 only; the generator's '1540 reserved for columns' sentence retires (gate 2 step 6) |  |  |
| T-017 | `tests/test_params_bom.py` | `test_P3_allocation_respects_stock` | KEEP | frame.members | whole-mm saw cuts from 644 and 468; check_allocation unchanged (K-3) |  |  |
| T-018 | `tests/test_params_bom.py` | `test_P5_frame_profile_bbox_and_length` | EXPECTED-RED | 1540, frame.members | unchanged rule (round(cut_mm) == Cut_mm); red until results/frame_profiles.json is rebuilt |  | pending 8.4 |
| T-019 | `tests/test_params_bom.py` | `test_P9_step_measure_is_fresh_and_is_30_6060` | KEEP | 1540 | '1540' is the vendor STEP file length of the 30-6060 bar |  |  |
| T-020 | `tests/test_params_bom.py` | `test_P9_profile_value_matches_step` | KEEP | 1540 | vendor STEP file name |  |  |
| T-021 | `tests/test_params_bom.py` | `test_P2_status_counts_match_register` | KEEP | upper.travel_max | upper.travel_max kept DECLARED (K row); counts file rewritten by the test |  |  |
| T-022 | `tests/test_params_bom.py` | `test_P7_every_assumed_or_declared_listed` | KEEP | promoted keys | report_assumptions.md rows and counts line regenerated at gate 2 step 5 |  |  |
| T-023 | `tests/test_params_bom.py` | `test_P7_keys_the_cad_tests_read_exist_or_are_declared_gaps` | KEEP | voided keys | no leaf deleted at 8.3 |  |  |
| T-024 | `tests/test_params_bom.py` | `test_P1_accepts_seed` | KEEP | validate_params | green only with Decision K-2 (no leaf named 'material') |  |  |
| T-025 | `tests/test_params_bom.py` | `test_P20_new_keys_pass_printer_key_filter` | KEEP | _find_printer_keys | red at gate 2 if printed.material, top_bracket.material, bottom_bracket.material land under that name; Decision K-2 |  |  |
| T-026 | `tests/test_params_bom.py` | `test_P20_printer_filter_not_weakened` | KEEP | _PRINTER_KEY | regex untouched; validate_params green with Decision K-2 |  |  |
| T-027 | `tests/test_params_bom.py` | `test_P17_key_present` | REWRITE | upper.load_clearance, stop.collar_top_z_min (via NEW_P17) | reads the re-pinned NEW_P17 (T-001): stop.collar_top_z_min 140.75 DERIVED; upper.load_clearance 50 unchanged |  |  |
| T-028 | `tests/test_params_bom.py` | `test_P24_src_tags_valid` | KEEP | key= tags | no tagged key changes status |  |  |
| T-029 | `tests/test_assembly.py` | `<module>` | KEEP | MEASURES map | Step 7 measure map; re-based in the 8.4 suite |  |  |
| T-030 | `tests/test_assembly.py` | `test_A1c_no_printed_solid_in_the_column_foot_path` | RETIRE | column foot | Quinn-fixed 12.4 feet carry printed CF-PC gussets (frame_upper.foot, base.foot_gusset); the criterion contradicts the layout | 8.4 suite: foot gusset envelope and N5 rating (G-1) |  |
| T-031 | `tests/test_assembly.py` | `test_A1d_column_to_base_plate_is_class_G_or_F` | RETIRE | base plate | base plate deleted (Quinn DN 26, 12.3) | 8.4 suite: foot plate on the member top slot lines, 24 of 24 bolts in slots |  |
| T-032 | `tests/test_assembly.py` | `test_A1e_strap_handle_clears_the_parked_upper_assembly` | KEEP | strap, park | R2-16c strap kept; measured on the 12.4 parts by the 8.4 suite |  |  |
| T-033 | `tests/test_assembly.py` | `test_A2c_stop_and_torque_path_holds_no_printed_member` | REWRITE | stop path | new criterion: the stop path (pads, posts, arms, columns, feet, star) holds no printed member; the torque route through the printed top brackets is Quinn's (R2-16j) and is rated at 8.6 (G-3) |  | test not edited at 8.3; rewrite at 8.6 with the stop-path measure (G-3) |
| T-034 | `tests/test_assembly.py` | `test_A2d_no_cutter_or_lead_in_face_bears_on_the_core_at_the_stop` | KEEP | stop | Detail 4 seed; 12.4 does not touch it (S3-3 note stands) |  |  |
| T-035 | `tests/test_assembly.py` | `test_A2h_manual_raise_path_holds_no_printed_member` | RETIRE | manual_raise | manual raise retired (R2-16n, Design Note 55 (7)) | none: the lead-only hold has no raise path to test |  |
| T-036 | `tests/test_assembly.py` | `test_A3b_built_fits_within_the_coaxiality_chain_key_pin_and_spigot` | REWRITE | icd.coaxiality_chain, spigot | entries [0], [1] on the stand path (R2-16h): fit stand node pad to member C, fit collet to stand |  | test not edited at 8.3; rewrite at 8.5 with the stand fit measures |
| T-037 | `tests/test_assembly.py` | `test_A3b_built_fits_within_the_coaxiality_chain_column_foot_and_carriage_guide` | REWRITE | icd.coaxiality_chain, column foot, carriage guide | entries [2] rail to column, [3] HGH15CA on HGR15 (G-4) |  | test not edited at 8.3; rewrite at 8.6 with the rail and carriage fit measures (G-4) |
| T-038 | `tests/test_assembly.py` | `test_A6a_receiver_underside_carries_no_force_on_the_base_plate` | RETIRE | base plate | plate deleted; on the 12.4 stand the collet seat carries N5 into the stand (R2-13) | 8.5 suite: stand, pad T-nut joint and wedges rated to N5 1852.90 N (G-1) |  |
| T-039 | `tests/test_assembly.py` | `test_P6b_frame_solids_644_by_608` | EXPECTED-RED | icd.footprint_x, icd.footprint_y | reads the keys; the Step 7 frame measures 644 x 608 against 789.16 x 683.43 until the 8.4 build; renamed at 8.4 with a RETIRE row (test_P6_split_ids reads the name) |  | pending 8.4 |
| T-040 | `tests/test_step6_parts.py` | `<module>` | KEEP | column notch, base, foot, frame features | LOFTSMAN_KEYS names Step 6 base-part features; VOID leaves are marked with values unchanged; the Step 6 base parts retire in the 8.4 work order |  |  |
| T-041 | `tests/test_step6_parts.py` | `test_F5_frame_one_solid_per_member_and_bracket_and_flip_of_the_notched_rail` | RETIRE | frame.members | base frame rails and notch deleted (design_12.4.yaml base_frame, Detail 12.4 R2; frame.notch NO ROLE) | 8.4 suite: one solid per star member C, A, B |  |
| T-042 | `tests/test_step6_parts.py` | `test_FR1_member_lengths_counts_and_footprint` | RETIRE | frame.members, icd.footprint_x, icd.footprint_y | measures the Step 6 rails and end members (deleted, Detail 12.4 R2) | 8.4 suite: star member lengths C 559.96, A/B 377.68 mitred, footprint 789.16 x 683.43 |  |
| T-043 | `tests/test_step6_parts.py` | `test_FR1_stock_allocation_whole_pieces_not_above_quantity_on_hand` | RETIRE | frame.members | whole-piece rule broken by the star saw cuts (Quinn 12.4 frame.members) | tests/test_params_bom.py::test_P3_allocation_respects_stock (REWRITE) and the 8.7 cut-list check |  |
| T-044 | `tests/test_step6_parts.py` | `test_FR2_FR3_bracket_and_tnut_counts` | RETIRE | frame.joints | 8 purchased-bracket joints replaced by 2 node joints with printed wedges (Quinn 12.4 frame.joints, base.node_brackets) | 8.4 suite: four node wedges, 4 x M6 roll-in T-nuts per leg |  |
| T-045 | `tests/test_step6_parts.py` | `test_ST1_stop_pad_face_height_owner_and_no_nut_volume` | REWRITE | stop.height_z | pad face on the descent arm at the 12.4 stack (descent.arm_z, R2-10) |  | test not edited at 8.3; red until rewritten at 8.6 on the descent-arm pad (R2-10) |
| T-046 | `tests/test_step6_parts.py` | `test_control_stock_and_count_checks_fire` | RETIRE | 644 x 608 stock control | control of the retired FR1 stock check | control inside the rewritten test_P3_allocation_respects_stock |  |
| T-047 | `tests/test_step7_assembly.py` | `test_G1_measure_passes_its_good_value_and_fires_on_its_known_bad_control` | EXPECTED-RED | icd.footprint_y (MEAS, case frame_footprint_y) | good control 608 against 683.43 until the 8.4 build; other cases unchanged |  | pending 8.4 |
| T-048 | `tests/test_step7_fix_controls.py` | `<module>` | KEEP | spigot | docstring and parametrize names; chain values unchanged |  |  |
| T-049 | `tests/test_step7_fix_controls.py` | `test_A3b_fit_measure_passes_its_good_value_and_fires_on_its_bad_control` | KEEP | icd.coaxiality_chain, spigot | chain entries [0], [1] values unchanged |  | pending 8.5 (with A3b) |
| T-050 | `tests/test_step7_fix_controls.py` | `test_P6b_frame_footprint_x_passes_good_and_fires_on_bad_control` | EXPECTED-RED | icd.footprint_x | good control 644 against 789.16 until the 8.4 build |  | pending 8.4 |
| T-051 | `tests/probes/gates.py` | `thresholds` | KEEP | icd.footprint_x, icd.footprint_y | reads the keys |  |  |
| T-052 | `tests/probes/probe_poses.py` | `<module>` | KEEP | base.key_width, spigot, column foot, carriage guide | Step 7 probe; VOID leaves unchanged; retires with the Step 7 assembly at 8.4 |  |  |
| T-053 | `tests/probes/probe_poses.py` | `analyse` | KEEP | base plate keys, spigot, fit_column_foot, fit_carriage_guide | as module row; Detail 4 seed fit_column_foot, fit_carriage_guide are measure names inside analyse |  |  |
| T-054 | `tests/probes/probe_poses.py` | `key_pin_fit` | KEEP | base plate keys | as module row |  |  |
| T-055 | `tests/probes/probe_poses.py` | `spigot_fit` | KEEP | spigot | as module row |  |  |
| T-056 | `tests/probes/probe_ws.py` | `<module>` | KEEP | icd.footprint_x | docstring |  |  |
| T-057 | `research/quinn/sketch3d/test_sketch3d.py` | `test_t1249_layer_and_baseline` | EXPECTED-RED | keys_changed14 | red before gate 2 (MEASURED 2026-12-07): MISSING out_r1/ files (Quinn build output absent from the checkout); second cause at gate 2: keys_changed14 shrinks with promotion; batch 8 skipped (DN 58) |  | Quinn pushes out_run7/ and out_r1/ |
| T-058 | `research/quinn/sketch3d/test_sketch3d.py` | `test_t3d0_input_gate` | EXPECTED-RED | params + proposed | read-only (Quinn): gates the 2D records against params + proposed, which gate 2 changes; to Quinn if it goes red |  | cleared by Quinn (batch 8 item; file read-only to this gameplan) |
| T-059 | `tests/test_params_bom.py` | `test_P15_key_present` | REWRITE | base.plate_thickness, bolt_down.count, bolt_down.method (via NEW_P15) | reads the re-pinned NEW_P15 (T-001); VOID entries keep value and status |  |  |
| T-060 | `tests/test_step7_assembly.py` | `<module>` | KEEP | icd.footprint_y | MEAS table reads the key; the case it turns red is rowed in T-047 |  |  |
| T-061 | `research/quinn/sketch3d/test_sketch3d.py` | `test_t1234_layer_and_baseline` | EXPECTED-RED | out_run7/ | read-only (Quinn): red before gate 2 (MEASURED 2026-12-07), MISSING out_run7/ clash and solids files; batch 8 skipped (DN 58) |  | Quinn pushes out_run7/ and out_r1/ |
| T-062 | `research/quinn/sketch3d/test_sketch3d.py` | `test_t1249_changes_from_r1` | EXPECTED-RED | out_r1/ | read-only (Quinn): red before gate 2 (MEASURED 2026-12-07), MISSING out_r1/clash_load.json; batch 8 skipped (DN 58) |  | Quinn pushes out_run7/ and out_r1/ |
| T-063 | `research/quinn/sketch3d/test_sketch3d.py` | `test_t3d4_echo` | EXPECTED-RED | base.plate_thickness | read-only (Quinn): Quinn's test reads the pre-promotion params layer; echo() subtracts base.plate_thickness from bare params.yaml (run-7 value 12, promoted 0.0), so the echo reads 1987.40 against 1975.40; built solids correct (orchestrator ruling, gate 2) |  | Quinn re-bases test_sketch3d.py on the promoted params.yaml |
| T-064 | `research/quinn/sketch3d/test_sketch3d.py` | `test_t1246_sean_owned` | EXPECTED-RED | params + overlay 12.4 | read-only (Quinn): Quinn's test reads the pre-promotion params layer; it expects the Sean-owned keys to differ between params and the 12.4 overlay, and promotion empties that set (45 keys) (orchestrator ruling, gate 2) |  | Quinn re-bases test_sketch3d.py on the promoted params.yaml |
| T-065 | `tests/test_params_bom.py` | `test_P18_stop_height_is_park_minus_stroke` | KEEP | stop.height_z, upper.park_z, guide.stroke, stop.collar_top_z, stop.g_stop | new at gate 2 as the T-010 replacement named in section 8: stop.height_z == upper.park_z - guide.stroke at 0.01, collar top + g_stop a lower bound, known-bad 1 mm offset fires |  |  |
| T-066 | `tests/test_params_bom.py` | `<module>` (ICD_FROZEN) | REWRITE | icd.coaxiality_chain | re-pin [0.32, 0.20, 0.283, 0.15] to [0.27, 0.25, 0.283, 0.15] (linear sum 0.953 unchanged): the R2-16h / T-004 write-back of entries [0] and [1] at Step 8.5 (Design Note 60; research/sean/cr_scratch/step8.5_engineer_exploratory.md sections 1 and 8). [0] 0.27 pad and stand dialled to the drill axis and clamped; [1] 0.25 = register.g_reg. Authorized by the orchestrator, Step 8.5 production pass. Red before the re-pin, green after (step8.5 section 8) | | N9 (ICD authority) open: Quinn may re-split |
| T-067 | `report_assumptions.md` | (register, read by test_P7 and test_P10_height_soft) | REWRITE | 22 NEW 8.5 keys + loadcell.cable_entry; counts line | regenerated by build_parts/bom_tools.py gen_assumptions_md (only report_assumptions.md written): 23 rows added, the counts line DECLARED 97, ASSUMED 323, VERIFIED 38, DERIVED 180, total 638; changed source texts of collet.core_seat_width, receiver.floor_hole_dia and icd.coaxiality_chain carried. Authorized by the orchestrator, Step 8.5 production pass | | |
| T-068 | `tests/test_params_bom.py` | `test_P14_key_present[collet.core_seat_width]` | REWRITE | collet.core_seat_width | re-pin 3 to 5 ASSUMED: the Step 8.5 production-pass ruling 1 (core axial bearing; SF 1.79 to 4.54; research/sean/cr_scratch/step8.5_engineer_exploratory.md section 8.0 item 1). Authorized by the orchestrator, Step 8.5. Red before the re-pin, green after | | |
| T-069 | `tests/test_step8_parts.py` | `zone_filter`, `test_W4_hole_callouts`, `test_control_zone_filter_column_frame_drops_the_far_wall_bore` | REWRITE + NEW | (Quinn hole records with col_box) | zone_filter accepts a Quinn hole record carrying a column-frame box (col_box: s, t, z in the column frame) and W4 passes the record's zone; the new control plants a far-wall bore outside the box and asserts the filter drops it (red with the old world-frame filter, green after). Authorized by the orchestrator, Step 8.6 production pass (research/sean/cr_scratch/step8.6_engineer_exploratory.md section 8.6) | | |
| T-070 | `tests/test_params_bom.py` | `<module>` (ICD_FROZEN, line 359) | REWRITE | icd.column_foot_moment | re-pin 100 to 255.3 (one-pad N5 cantilever bound, results/step8_ratings.json column_foot, Design Note 61). Red before (frozen 100 against the written 255.3), green after. Authorized by the orchestrator, Step 8.6 production pass | | |
| T-071 | `tests/test_step8_parts.py` | `test_O3_ordered_stop_set_nut_lands_first[a,b,c]`, `test_control_stopset_planted_ring_first_fires`, `test_M1` to `test_M7` [a,b,c], `test_M8_fastener_heads_clash_only_with_their_seats` [18 groups], `test_control_head_overlap_planted_clash_fires`, `test_M9_stabilizer_to_camera_declared_face_mount` | NEW | top_guide.stop_face_z, ring.nut_*, jackscrew.nut_*, stabilizer.stud_d, stabilizer.carrier_boss, descent.pad_cbore, guide.block_bolt_cbore | 8.6 production-pass review items M1 to M9 and the O3 stop order; probe datums from tests/probes/probe_step8_parts.py and build_parts/step8_heads.py (head proxies with seats). Each control fires on its planted fault. Authorized by the orchestrator, Step 8.6 production pass | | |
| T-072 | `tests/test_params_bom.py` | `<module>` (ICD_FROZEN) | REWRITE | icd.column_foot_moment, icd.footprint_x, icd.footprint_y, stop.collar_top_z | re-pin 255.3 to 285.7 (DN 63 (f): foot moment at R 311); 789.16 / 683.43 to 952.0 / 704.0 (DN 63 (c): T frame 952 x 704); 147.84 to 227.84 (DN 63 (b): collet L 112). Red before (4 frozen values stale), green after for these four keys. icd.coaxiality_chain stays pinned [.., 0.15] and stays red: params carries 0.022 from the 8.6 write-back (Loftsman F5), no numbered ruling names it | | ICD authority: Sean / Quinn rule 0.022 (sum 0.825) or restore 0.15 |
| T-073 | `tests/test_params_bom.py` | `test_P11_key_present[receiver.register_bore_radius, receiver.register_depth]`, `test_P12_key_present[nut.washer_pocket_od, nut.arrow_length, nut.tommy_bar_length]` | REWRITE | NEW_P11, NEW_P12 | re-pin 67.29 / 48.0 to 81.7488 / 128.0 and 143.8 / 21.86 / 122 to 172.7176 / 7.4 / 107.7512: the Step 7 base plus the growth of the collet L 112 set, one atomic write (DN 63 (b); Loftsman F3). Red before, green after | | |
| T-074 | `tests/test_params_bom.py` | `test_P17_key_present[stop.collar_top_z_min]`, `test_P18_changed_value[stop.collar_top_z]`, `test_P18_collar_top_recomputed_from_params`, `test_P18_start_z_and_park_arithmetic`, `test_P6d_park_clears_core_both_lengths` | REWRITE | stop.collar_top_z_min, stop.collar_top_z, upper.park_z, upper.bore_feed | 140.75 to 220.75; 147.84 to 227.84; recomputed collar top 119.84 to 199.84; park rule collar_top_z + core.length_install - upper.bore_feed (947.84) replaces + upper.load_clearance (void as a park term); P6d asserts park >= collar top + 500 capture and the new rule, known-bad twice-as-long core still fires (DN 62 (c), DN 63 (b)). Red before, green after | | |
| T-075 | `tests/test_params_bom.py` | `test_P10_working_stroke_per_core_class` | REWRITE + EXPECTED-RED | stop.start_z, stop.height_range, upper.travel_max, upper.park_z | test defect, no ruling: 822.84 - 322.84 is 500.00000000000006 in floats against 500.0; tolerance 1e-9 added. The row stays red on its second assert (park 947.84 against class start 953), T-005 EXPECTED-RED, cleared by Quinn (park rule U13, D-3) | | |
| T-076 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W2`, `test_W3` [star_member_c] | RETIRE | PARTS row star_member_c | 8020 star member C 560 cut from 644: void (DN 63 (c): T frame, ruling 17 no cutting); W1 already crashed on `frame.members` (the id C is gone) | PARTS `t_stem` rows W0 W1 W2 W3 | |
| T-077 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W3` [star_member_ab] | RETIRE | PARTS row star_member_ab | star members A/B 378 mitred: void (DN 63 (c), ruling 17) | PARTS `t_crossbar` rows W0 W1 W3 | |
| T-078 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W3`, `test_W4_hole_callouts[node_wedge_acute-0]`, `test_W5` [node_wedge_acute] | RETIRE | PARTS row node_wedge_acute | printed node wedge for the star corner: void (DN 63 (c): the T frame has one joint) | PARTS `t_joint` rows W0 W4-0 W5 (Qmod v2, DN 63 (e)) | |
| T-079 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W3`, `test_W4_hole_callouts[node_wedge_obtuse-0]`, `test_W5` [node_wedge_obtuse] | RETIRE | PARTS row node_wedge_obtuse | as T-078 | PARTS `t_joint` | |
| T-080 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W2`, `test_W3`, `test_W4_hole_callouts[foot_gusset-0]`, `test_W5` [foot_gusset]; `test_M8` [head_gusset, nut_gusset, head_gflange] | RETIRE | PARTS row foot_gusset, HEAD_GROUPS | six printed foot gussets: void (DN 63 (c), (f): one printed foot saddle per column); the three head groups judged the gusset and gusset-flange bolts | PARTS `foot_saddle` rows W0 W1 W2 W4-0 W5 | |
| T-081 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W3`, `test_W4_hole_callouts[stand_node_pad-0]` [stand_node_pad] | RETIRE | PARTS row stand_node_pad | steel stand node pad plate 8: void (DN 63 (c): stand flange 14 bolts to the stem; `base.stand_node_size[2]` 0) | PARTS `stand_receiver` W4-0 re-pinned to 8 bolts on the stem slot lines | |
| T-082 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W2`, `test_W3` [tie_ring] | RETIRE | PARTS row tie_ring | welded S355 tie box r 326 at z_S 2056: void (DN 63 (a): printed arc segments r 290 to 347 at the column tops, ruling 11) | PARTS `tie_segment` (6 ids) rows W0 W1 W2 W5, `test_T2` | |
| T-083 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W3` [link_rod]; `test_M8` [nut_linktop, nut_linkbot] | RETIRE | PARTS row link_rod, HEAD_GROUPS | three M8 link rods cut 791.5: void (DN 63 (d): PVC pipes); W1 was already red on the cut length 791.5 against 742 | PARTS `link_pipe`, `link_socket`; `test_M8` [head_linksocket]; `test_L1` | |
| T-084 | `tests/test_step8_parts.py` | `test_W0`, `test_W1`, `test_W2`, `test_W3` [coupling_sleeve] | RETIRE | PARTS row coupling_sleeve | bent sheet coupling sleeve: deleted (8.6.1 close section 4; DN 63 (e) printed or deleted; drivers-locked-out rule) | none (the keep-out list drops the sleeve exclusion) | Sean may keep the sleeve: then the row returns as printed |
| T-085 | `tests/test_step8_parts.py` | `test_W3_envelope_within_layout[bottom_bracket, rail]` | RETIRE | Quinn layout envelopes | Quinn's bottom bracket box (z 687 to 982, hanging below the ring) and the cut rail runs (701.4, t 0) do not describe the flipped bracket (stands above the stabilizer ring, Sean 2026-12-08 flip) or two uncut rails at t -15 / +15 (ruling 4); DN 63 (a) | `test_W1` [bottom_bracket] height 230.7 and flange_face_s, `test_R2`, `test_R4`, `test_W1` [rail] | |
| T-086 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[column-0, column-1]` | RETIRE | column holes 0 and 1 | HGR15 M4 tapped holes in the column, upper and lower run: void (ruling 17: rails sit on M4 drop-in T-nuts in one face slot, the column carries no rail holes; ruling 4: one run of 1200) | `test_W4_hole_callouts[rail-0, rail-1]` (20 holes per rail at 60 pitch from 20), `test_control_rail_hole_count_arithmetic` | |
| T-087 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[column-3, column-4, column-5]` | RETIRE | column holes 3 to 5 | foot plate 8 x M8 and foot gusset l / r M8 through the tube wall: void (DN 63 (c), (f): foot saddle with M6 into roll-in T-nuts, nothing drilled in the column) | `test_W4_hole_callouts[foot_saddle-0]` | |
| T-088 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[column-7, top_guide-0]` | RETIRE | column hole 7, top_guide hole 0 | top guide 2 x M8 through the column: void (DN 63 (a): the guide cap bolts to the printed tower; the tower socket uses T-nuts); the top_guide-0 row was already red (0 holes of d 9.0) | `test_W4_hole_callouts[top_guide-1, tower-1]` (cap bolts, NEW key `tower.cap_bolts`) | |
| T-089 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[drill_ring-0, stabilizer_ring-0]` | RETIRE | ring hole 0 | link M8 tapped blind and link D9 clearance at r 150: void (DN 63 (d): PVC sockets, 4 x M5 per position) | `test_W4_hole_callouts[drill_ring-5, stabilizer_ring-2]` (NEW key `link.socket_bolts`) | |
| T-090 | `tests/test_step8_parts.py` | `test_W0` to `test_W4` [rail] | REWRITE | PARTS rail: ids rail_lift_<x>, rail_stab_<x>; datums length 1200, bottom_z / top_z from `guide.rail_z`, rail_abs_t 15; hole rows rail-0, rail-1 | ruling 4 (two uncut 1200 rails per column), ruling 17 (T-nuts, holes live in the rail): `guide.rail_length_low` void so the upper / lower special case in W1 goes; HGR15 hole 4.5 / 7.5 DECLARED (catalogue, read on the built rail). Red on the current build (ids absent) | | |
| T-091 | `tests/test_step8_parts.py` | `test_W1`, `test_W3` [column] | REWRITE | PARTS column | whole 1540 30-6060 (ruling 17): W1 gains `length` = `frame_upper.column_length`; W3 takes its box from params (`col_env`: 60 x 60 on the azimuth at R 311, datum A to +1540) in place of Quinn's frame_upper / foot_plate / tie_post envelopes (R 290, 2056 top). DN 63 (a). Red on the current build | | |
| T-092 | `tests/test_step8_parts.py` | `test_W2` [drill_ring, top_bracket, bottom_bracket, stabilizer_ring, anchor_block, loadcell_carrier, loadcell_seat, top_guide, descent_arm, jackscrew]; `test_W11`; `test_Z_clear_lists_name_no_superseded_quinn_solid_and_instances_match_params` | REWRITE + NEW | clear lists, KEEPOUT_FIXED, SUPERSEDED_Q | Quinn rail_x, rail_low_x, carriage_x, stab_carriage_x, frame_upper_x, tie_post_x, top_tie_plate and the Quinn links are replaced by the built ids rail_lift_<x>, rail_stab_<x>, column_<x>, tower_<x>, tie_seg_<k>, link_pipe_*; the new Z row fails a clear list or layout that names a superseded id (control: planted id fires). Rulings 4, 17, DN 63 (a), (d). W2 / W11 red on the current build until the ids exist | | |
| T-093 | `tests/test_step8_parts.py` | `zone_filter`, `ride_box`, `ride_dr`, `test_W3` (ride rows), `test_W4_hole_callouts` (ride specs) | REWRITE + NEW | frame_upper.radius 311 | column-frame hole zones (seat, cleat) grow outward by 21 (R 311 against Quinn's R 290) so the near-wall pair is found at either radius and the far-wall bore of the same bolt stays out (planted far-wall bore, control); W3 envelopes of column-carried Quinn items grow outward only (the inboard side keeps Quinn's value, so a part 4.9 inboard of the drawn guide stays red). DN 63 (a) | | |
| T-094 | `tests/test_step8_parts.py` | `place_errors` | REWRITE | datum None | test defect, no ruling: a datum measured as None crashed W1 with TypeError (W1[roller_carrier]); now reads "ABSENT FEATURE datum" | | |
| T-095 | `tests/test_step8_parts.py` | `test_W1_placement_against_layout[top_bracket, bottom_bracket]` | REWRITE | datum flange_gap to flange_face_s; bottom_bracket height | flange face s = `frame_upper.radius` - 58.0 (58.0 = 290 - Quinn carriage_a s 232.0, MEASURED), tolerance `fit.model_contact_gap`; bottom bracket z extent = `bottom_bracket.stand_height` 230.7. DN 63 (a), Sean 2026-12-08 flip. Red on the current build | | |
| T-096 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[stand_receiver-0]`, `test_W2` [wingnut, loadcell_box] | REWRITE | base.stand_node_bolts 8 | 8 M6 on the stem slot lines, coaxial mate (the pad) removed; wingnut and load-cell box clear the T frame (t_stem, t_crossbar, foot_saddle_c) in place of the star members and gussets. DN 63 (c). Red on the current build (4 holes against 8) | | |
| T-097 | `tests/test_step8_parts.py` | `test_W5_printed_within_build_volume[anchor_block, loadcell_carrier, loadcell_seat, top_guide]` | NEW | PARTS printed flags | printed CF-PC by default (ruling 12, DN 63 (e)); 8.6.1 close section 4: anchor block and cover, load-cell carrier 16 to 20, load-cell seat, guide cap on the tower. Red: the built parts are machined, no print_bbox | | |
| T-098 | `tests/test_step8_parts.py` | `test_W1` [top_guide] stop_face_z; `test_W4_hole_callouts[top_guide-1, tower-0, tower-1]` | NEW | top_guide.stop_face_z, tower.insert_hole, tower.cap_bolts | cap bottom face = `top_guide.stop_face_z` + datum A (1897.39); tower rail inserts = rail holes above the column top (4 per rail, 2 rails, 8 per tower, by arithmetic from the rail pitch and ends, control moves the column top); cap bolts coaxial between tower and cap. NEW keys tower.insert_hole, tower.cap_bolts listed in NEW_KEYS (W10) | | |
| T-099 | `tests/test_step8_parts.py` | `test_W0` to `test_W5` [t_crossbar, t_stem, foot_saddle, t_joint]; `test_T1_t_frame_and_columns_are_whole_stock_lengths`; controls | NEW | base.t_crossbar, base.t_stem, base.t_foot_saddle, base.t_foot_bolt_rows, frame.members, stock.on_hand | crossbar 952 and stem 644 whole (cut = source, stock on hand), saddle print bbox, 12 M6 at rows 55 / 95 / 135 on both slot lines (plan points computed from R 311, control with a swapped-axis planted pattern), socket axis at R, Qmod joint 12 x D6.5. DN 63 (c), (e), (f); ruling 17. Red: no module, STEP or probe entry | | |
| T-100 | `tests/test_step8_parts.py` | `test_W0` to `test_W5` [tower]; `test_M8` [head_tower] | NEW | tower.*, top_guide.stop_face_z | printed tower per column: top face at the stop face, inserts, cap bolts, print bbox, g_min to the drill ring and screw; head proxies for the tower socket bolts. DN 63 (a). Red: no module | | |
| T-101 | `tests/test_step8_parts.py` | `test_W0` to `test_W5` [tie_segment]; `test_T2_tie_segment_outer_chord_fits_the_print_volume`; `test_control_tie_chord_nine_arcs_pass_six_arcs_fire` | NEW | frame_upper.tie_segments, tie_plate_r_in 290, tie_plate_r_out 347, top_tie_z | six printed arcs: r_in 290, r_out 347, bottom z 1609.05, g_min to the drill ring at every pose (top_stop included), print bbox. T2 is red on params alone: six equal arcs at r 347 have an outer chord 347.0 (the close report's 291.7 is the chord at the mean radius; outer chord of the 303 arc is 317.9), both over 300 | | Engineer: nine arcs (layout 8.1 said 9) or smaller r_out |
| T-102 | `tests/test_step8_parts.py` | `test_W0` to `test_W5` [link_pipe, link_socket]; `test_L1_socket_bore_fits_the_pvc_pipe_and_is_deep_enough`; `test_W9_rating_capacity_covers_the_load[link_pvc_buckling]`; `test_W6_moving_mass_rollup_within_W` | NEW + REWRITE | link.pipe, link.pipe_cut_length, link.pipe_pitch, link.socket_*, link.fault_load | six pipes 722 long, OD 26.67, pairs 40 apart at r 150; six sockets 45 tall with two bores in the OD + 0.1 to + 0.8 window and 35 deep, 4 x M5 inserts coaxial with the ring holes; rating at 402.61 N, capacity >= 805.2 N (two pipes, Euler); W6 swaps the rod record 0.737 for the built pipes and sockets (the PVC set is 2.38 kg: W 63.67 must be restated by the Engineer). NEW keys link.socket_bolts, link.socket_bore. DN 63 (d) | | |
| T-103 | `tests/test_step8_parts.py` | `test_R1_six_uncut_1200_rails_two_per_column_on_opposite_slot_lines`, `test_R2_blocks_sit_on_their_rails_with_end_margin_at_every_pose`, `test_R3_stroke_and_capture_by_arithmetic_on_the_built_positions`, `test_R4_block_positions_follow_the_ring_offsets`, 4 controls | NEW | guide.rail_count, rail_length, kit_rail_length, carriage_length, stack_clear, stroke, core.length_capture, ring_bracket_offset, stab_stand_offset | ruling 4 and DN 63 (a): rail count 6 at 1200 uncut and opposite slot lines; block ends on the rail at load / start / capture_end / park / top_stop (margin >= 0); capture room >= 500 and stroke room >= 625 from the built block, anchor cover and rail top; block centres 55.7 below the ring mid-plane and 200 above the stabilizer ring top. Red: bracket datums block_zc / block_t absent and the rails not built | | |
| T-104 | `tests/test_step8_parts.py` | `test_W9_rating_capacity_covers_the_load[column_foot]`, `basis_errors` | REWRITE + NEW | RATING_BASIS_MUST | the foot rating must state the N5 axial credit in its basis (DN 63 (f): SF 2.40 with it, 1.93 moment only); loads 285.7 and 266.7 come from params (already read). Red: results/step8_ratings.json carries 255.3 and 233.9 | | |
| T-105 | `tests/test_step8_parts.py` | `test_M8_fastener_heads_clash_only_with_their_seats[head_tower, head_linksocket]` | NEW | HEAD_GROUPS | new head groups for the tower socket bolts and the link socket bolts (clash candidates: rail, pipes); head_saddle and head_tjoint not added (saddle heads sit 55 or more from the column wall, joint bolts have no neighbour). Red: no head instances | | |
| T-106 | `tests/test_step8_parts.py` | `test_W10_new_keys_written_back` | REWRITE | NEW_KEYS | drops base.foot_gusset_wall and base.foot_gusset_sleeve (void keys); adds tower.insert_hole, tower.cap_bolts, link.socket_bolts, link.socket_bore at "8.6.2". Red until the Engineer writes the four keys with status and source | | |
| T-107 | `tests/test_step8_parts.py` | `test_control_rail_hole_count_arithmetic` | REWRITE | guide.rail_length | 1200 gives 20 holes (last hole 40 from the far end); planted lengths 1180 / 1179 / 1160 give 20 / 19 / 19; the 701.4 and 762.8 runs are void (ruling 4). Red before (20 against 12), green after | | |
| T-108 | `tests/probes/probe_step8_parts.py` | `main` | REWRITE | PARTS85, CLEAR, datums | retired parts and the bought-carriage mates leave; new parts and datums (length, top_z, socket_axis_r, rail_t, flange_face_s, block_zc / block_t / block_s, stop_face_z, tie r_in / r_out, pipe od); roller_carrier collar bore selected by `stabilizer.stud_d` 15 (the selector still read D12: test defect behind W1[roller_carrier]). New-part datum code has not run on a build; a smoke run on the current STEPs completes (section 4 of step8.6.2_software_engineer_suite.md) | | first probe run after the rebuild |
| T-109 | `tests/test_step8_parts.py` | `test_Z_quinn_printed_envelopes_fit_300_and_the_park_pin_and_guard_are_not_parts`, `test_control_keepout_ids_exclude_the_seated_sleeve` | REWRITE | Quinn envelopes, keepout_ids | Quinn node bracket and foot gusset envelope checks dropped (parts void); the keep-out control asserts only the own motor is excluded (id kept) | | |
| T-110 | `tests/test_params_bom.py` | `<module>` (ICD_FROZEN), `test_P10_coaxiality_chain_sums_inside_budget` | REWRITE | icd.coaxiality_chain | re-pin entry [3] 0.15 to 0.022 (HIWIN DECLARED) and the chain sum 0.953 to 0.825; ruling O8 of the 8.6 production pass (step8.6_engineer_exploratory.md section 8.0), N9 closed at compaction. Red before (two rows), green after | | |
| T-111 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[t_joint-0]` | RETIRE | PARTS t_joint holes | simplicity gate, Step 8.6.2: bought Qmod pattern | W0 and W5 on t_joint | |
| T-112 | `tests/test_step8_parts.py` | `test_W5_printed_within_build_volume[link_socket]` | RETIRE | PARTS link_socket printed flag | simplicity gate, Step 8.6.2: socket 45 tall | `test_L1` reads the height | |
| T-113 | `tests/test_step8_parts.py` | `test_M8_fastener_heads_clash_only_with_their_seats[head_tie]` | RETIRE | HEAD_GROUPS head_tie | simplicity gate, Step 8.6.2 | `head_tower`, `head_linksocket` | |
| T-114 | `tests/test_step8_parts.py` | `test_W2_clearance_g_min[tie_segment]` | REWRITE | clear lists | simplicity gate, Step 8.6.2: one clearance check (tie_seg_1 to the drill ring); the nine arcs are identical | | |
| T-115 | `tests/test_step8_parts.py` | `test_T2_tie_segment_outer_chord_fits_the_print_volume`, TIE_IDS, `test_W0` to `test_W5` [tie_segment] | REWRITE | frame_upper.tie_segments | 9 printed arcs (round 3, DN 63 (a)); T2 asserts 9 segments and outer chord <= 300 (237.4). Red until params carries 9 | | Engineer writes tie_segments 9 |
| T-116 | `tests/test_step8_parts.py` | `test_R1_six_uncut_1200_rails_two_per_column_on_opposite_slot_lines` | REWRITE | guide.rail_count | rail-count assert RETIRE, simplicity gate, Step 8.6.2 (W1 length and the Z instance count hold it); slot-line check stays | | |
| T-117 | `tests/test_step8_parts.py` | `test_W9_rating_capacity_covers_the_load[node_wedge_n5]` | RETIRE | RATINGS_DUE | Step 8.6.4: wedges retired with the T frame (DN 63 (c)); no rating is written, entry removed from RATINGS_DUE | none: the wedge is not built | |
| T-118 | `tests/probes/probe_step8_parts.py` | `<tie_segment datums loop>` | REWRITE | TIE_IDS | Step 8.6.4: loop was tie_seg 1..6, the suite has 9 (DN 63 (a)); probe carries TIE_IDS (1..9) and measures r_out, r_in, bottom_z on all nine | | |
| T-119 | `tests/probes/probe_step8_parts.py` | `CLEAR` | REWRITE | head_topbracket_{x}_{0..3} | Step 8.6.4: M7 reads each top-bracket head against jackscrew_{x}; heads are now over 12 mm from it, so the 12 pairs are named in CLEAR and min_dist is written at any gap | | |
| T-120 | `tests/test_step8_parts.py` | `test_W5_printed_within_build_volume[anchor_block, loadcell_carrier, loadcell_seat, top_guide]` | RETIRE | PARTS `printed` flag | Step 8.6.4: these four are machined (build meta material aluminium, steel, steel, aluminium), no print_bbox; rows carry `machined=<material>` instead of `printed=` | `test_W5_machined_rows_match_the_build_meta_material[<id>]` (new: probe material equals the row's `machined` value) | |
| T-121 | `tests/test_params_bom.py` | `test_P22_live_files_have_no_banned_language`, `test_P22_control_planted_iso_string_fires` | REWRITE | `_live_files` | Step 8.6.4 test defect: the scan read docs/sketches (frozen history, Step 8.2 closed, DN 57) and hit 57 times (finger, crush, hand entry). Scan now skips docs/sketches; the 2 params.yaml hits (lines 874, 876, "crush sleeve") stay as a params defect for the Engineer | | |
| T-122 | `tests/test_step8_parts.py` | `test_W3_envelope_within_layout[roller_carrier]` | REWRITE | PARTS roller_carrier `env_top_grow` 1.0 | Step 8.6.4 ruling (1): KRE32 collar bore 11 is DECLARED catalog data; envelope top raised 1.0 mm over Quinn's. Clash pairs unchanged | | |
| T-123 | `tests/test_step8_parts.py` | `quinn()` | REWRITE | descent_arm col_box | Step 8.6.4 ruling (2): solids_start.json writes descent_arm (column a) as column c, theta 270; the suite reads the corrected box (col a, theta 150, s 173.76 to 310, t 30 to 110.96, mirror of descent_arm_b). research/quinn/ untouched | | |
| T-124 | `tests/test_step8_parts.py` | `test_W4_hole_callouts[column-2]`, `[column-6]` | REWRITE | `near_wall_filter`, `slot_clear_errors`, specs `near_wall=True` | Step 8.6.4 ruling (2): near-wall zone derived from the built 30-6060 (0 < sign*t <= profile.width/2 on the leg side, one hole per bolt); added check: bolt edge clears both T-slot openings (profile.slot_opening 8, slot_offset 15 about the face centre = frame_upper.radius) | | |
| T-125 | `tests/test_step8_parts.py` | `test_control_near_wall_zone_takes_the_built_column_wall_and_clears_the_slot` | NEW | | planted-bad control: far-wall span and off-z hole drop, old Quinn-t zone loses the near wall, slot-centre bolt fires, rib bolt passes, corrected col_box asserted | | |
| T-126 | `tests/test_step8_parts.py` | `test_W3_envelope_within_layout[top_guide]`, `[jackscrew]` | REWRITE | PARTS `env_top_park`, `park_dz` | DN 63 (h): the envelope top rises by upper.park_z less 947.84 (Quinn's solids), 5.16 now, read from params | | |
| T-127 | `tests/test_step8_parts.py` | `test_O3_ordered_stop_set_nut_lands_first[a,b,c]` | REWRITE | POSE_DZ top_stop, park_dz | DN 63 (h): hard-coded 130 replaced by POSE_DZ["top_stop"] + park_dz(p) (135.16 now) | | |
| T-128 | `tests/test_params_bom.py` | `ICD_FROZEN`, `CHANGED`, `test_P18_changed_value[upper.park_z, upper.park_stroke]` | REWRITE | upper.park_z 953.0, upper.park_stroke 630.16 | DN 63 (h) re-freeze | | |
| T-129 | `tests/test_params_bom.py` | `test_P10_working_stroke_per_core_class` | REWRITE | upper.park_z, stop.start_z | DN 63 (h): assert is park >= max(start_z); park equals the class 2 start 953, the cut begins at park. T-005 EXPECTED-RED closes | | cleared by DN 63 (h) |

Watch at gate 2 (A4-4): build_parts readers of changed keys (`gen_purchased_md` reads hardware joint counts beside `frame.joints`), docs/blockout/blockout_check.py (layered read), and Quinn's test_sketch3d.py beyond the two rows above.

## 6 R2-16 statuses on the stand-node path (step2_lift_decision.md section 6)

| Row | Status at 8.3 | Key or file | Hold |
|---|---|---|---|
| R2-16a | `upper.metal_stop` CHANGE: three pads on the descent arms, per-pad band 617.63 to 1852.90 N | params | pending: pad, post, arm rating at 8.6 |
| R2-16b | `upper.park_lock` CHANGE: lead-only hold with an enable lamp | params | |
| R2-16c | `strap.*` KEEP | params | |
| R2-16d | `stop.rated_load` CHANGE 1000 to 1852.90 N (band in source) | params | pending: component rating at 8.6 |
| R2-16e | `icd.stop_rating` CHANGE to 1852.90 (follows R2-16d) | params | |
| R2-16f | ASSEMBLY.md ICD stop-rating row | ASSEMBLY.md | HELD N8 (section 7) |
| R2-16g | `icd.column_foot_moment` CHANGE source (three identical feet); value 100 kept | params | pending: value at 8.6 |
| R2-16h | `icd.coaxiality_chain` CHANGE source to the stand path; `base.spigot_hole_dia` VOID | params | pending: allocations at 8.5 / 8.6 |
| R2-16i | retract current limit 0.452 to 0.6 N m: no params key; carried in step2_lift_decision.md 6.2 | none | |
| R2-16j | `icd.torque_reaction` CHANGE: carriages, printed top brackets, rails, columns, feet, star; core end through collet, stand, stand node pad, member C | params | |
| R2-16k | `icd.tipover_statement` CHANGE: free-standing star on plywood, uplift margin 31.6 N at foot b | params | |
| R2-16l | ASSEMBLY.md hard-stop sentence unchanged | ASSEMBLY.md | HELD N8 |
| R2-16m | ASSEMBLY.md descent loop on the stand path | ASSEMBLY.md | HELD N8 (section 7) |
| R2-16n | `upper.manual_raise`, `upper.raise_fuse`, `hoist.anchor_member` VOID; test_A2h RETIRE | params, tests | |
| R2-16o | ASSEMBLY.md column feet | ASSEMBLY.md | HELD N8 (section 7) |

## 7 ASSEMBLY.md items for The Systems Engineer (no text drafted; all held on N8)

1. Line 3 source line (names research/quinn/cr_scratch/step2_system_concept.md as the frozen ICD authority): N8.
2. Coordinate frame line 7: datum A "base plate underside" against `icd.datum_a` (12.3) and the 12.4 star top (F-9).
3. Relations row line 45 `base | frame` (base plate) and every pair row naming the base plate or receiver seat; test_P10_assembly_load_loop_ten_members counts the pairs.
4. Load path line 103: the clamp chain ending in "receiver floor seat" and "receiver underside force on the base plate is 0" (R2-16m; receiver re-seat 8.5).
5. Load path line 109 descent bullet: "1000 N path ... never enters ... base plate. Drill torque is not carried by the base." (R2-16a, R2-16j, R2-16m).
6. Load path line 111 manual raise bullet (R2-16n: retire).
7. Load path line 112 column feet bullet (R2-16o).
8. ICD table: stop rating (R2-16f), "travel 500 with start_z 684.84 / 815" (Detail 4: stale), footprint, tip-over, torque reaction rows; header line 116 names `column.*` and `hoist.*` (both VOID at 8.3).
9. Hard-stop sentence (R2-16l): unchanged; test_P10_stop_ownership_upper_assembly reads it.
10. Core-cutter row line 78 citing A2d: unchanged (Detail 4 seed).
11. Lift-screw lubrication rule (`jackscrew.lube_rule`, Step 8.6 S2): KP2K-30 grease to DIN 51502, relubricate every 500 lift cycles, clean and regrease yearly. The 17HS19-2004S1 capture margin holds at mu 0.15 and is 3.7 percent short at mu 0.20.
12. Dial both rail faces (s and t) along each run to `icd.coaxiality_chain`[2] 0.283 at Step 8.7 (O8).
13. Re-shim the descent pads after any full-stall stop (O1 / O2 stall path).
14. Quinn item 6 (one uncut rail per column, both carriages on it) is open: step8.6_engineer_exploratory.md section 8.A.

## 8 Retirements from 8.1 and 8.2

- Detail 4 block-out hold-list line "node blocks" (docs/blockout/blockout_2026-12-04.md l.36): handled by block-out r2. docs/blockout/blockout_2026-12-07.md l.85 lists "hexapod struts and their end fittings and node blocks" as retired, not held, and the r2 hold list (section 2) has no hexapod line (MEASURED, grep). Nothing to carry.
- R2-17i (`--stale` blind spots): replaced by this audit (A4-1 to A4-4).
- R2-17j (overlay source texts): section 4.
