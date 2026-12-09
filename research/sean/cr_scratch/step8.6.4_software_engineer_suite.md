## Corrections to the brief

1. The brief says W5 should "read meta material". The suite does not read the build meta files; it reads the probe JSON, and the probe copies the meta `material` into every instance entry (`e["material"]`). The new check reads that field. MEASURED: the probe wrote anchor_block_a and anchor_cover_a aluminium, loadcell_carrier_a and loadcell_seat_a steel, top_guide_a aluminium, no `print_bbox` on any of them.
2. The brief names "the three pairs" for M7. The test reads four heads per column (`head_topbracket_{x}_0..3`) against `jackscrew_{x}`, so the pairs are 12, three jackscrews by four heads. All 12 are named.
3. The 8 reds in params_bom (defect 5 of the rebuild) are 8 test ids, not 3 causes. They fall into four causes (below): P7 report (3 ids), P7 keys (1), P10 park (2 ids: working stroke and height-soft), P22 language (2).
4. The rebuild report called node_wedge_n5 "MISSING entry"; `step8_ratings.py` line 234 already says no rating is written. Nothing else reads the id.
5. Timing: the probe takes about 1130 s (MEASURED, 1126.9 s). The Engineer rebuilt `output/step8` while my first probe ran, which made the probe older than five STEP files. The suite counts below are from the probe the Engineer finished at 21:07:01 on the settled build (it loads my edited probe file, so it carries edits T-118 and T-119). Probe and STEP timestamps are fresh.

## Edits (log T-117 onward; rows added to step83_change_list.md section 5)

| Id | File | Edit | Disposition |
|---|---|---|---|
| T-117 | tests/test_step8_parts.py | `node_wedge_n5` removed from RATINGS_DUE (line 423 now a comment). | RETIRE `test_W9_rating_capacity_covers_the_load[node_wedge_n5]` |
| T-118 | tests/probes/probe_step8_parts.py | Added `TIE_IDS` (tie_seg_1..9) and the datums loop runs `for iid in TIE_IDS` (was `range(1, 7)`). | REWRITE |
| T-119 | tests/probes/probe_step8_parts.py | `CLEAR.update({head_topbracket_{x}_{j}: [jackscrew_{x}] ...})`, 12 pairs. A named pair is never skipped by the 12 mm head gap filter and always gets a `min_dist` row. | REWRITE |
| T-120 | tests/test_step8_parts.py | PARTS rows anchor_block, loadcell_carrier, loadcell_seat, top_guide: `printed=` replaced by `machined="aluminium"` or `"steel"`, `make` text corrected. W5 parametrizes over rows with `printed`, so it skips them. New `test_W5_machined_rows_match_the_build_meta_material[<id>]` (4 ids): probe material must equal the row's `machined` value. | RETIRE W5 for 4 ids, 4 new ids |
| T-121 | tests/test_params_bom.py | `_live_files` skips `docs/sketches` (frozen history, Step 8.2 closed, DN 57). | REWRITE |

Ceremony check on T-120: the new test is four cheap lookups. Without it a part moved back to printing would silently skip W5. I kept it; it is the only guard on the skip. T-121 is not ceremony: 57 of 59 P22 hits were words (finger, crush, hand entry) in frozen sketch files nobody edits.

## Run on the current build

Collect: `tests/test_step8_parts.py` 234 ids (was 235: -1 node_wedge_n5, -4 W5 machined ids, +4 new machined ids, so net -1). `tests/test_params_bom.py` 213 ids, unchanged. Together 447 (MEASURED, pytest --collect-only).

Ids kept or RETIREd with a row: node_wedge_n5 (T-117), W5 for the four machined parts (T-120). No id lost without a row.

| Suite | Passed | Failed |
|---|---|---|
| test_step8_parts.py | 230 | 4 |
| test_params_bom.py | 205 | 8 |

Before my edits, the same suite on the earlier build showed 74 failed, 160 passed. The big drop is the Engineer's rebuild; 5 of the failures I was asked about are gone:

| Rebuild test defect | Result now |
|---|---|
| 1 W9 node_wedge_n5 | id removed, no failure |
| 2 W1/W4 tie_segment ABSENT FEATURE r_out | tie_seg_1..9 all carry r_out 347.0, r_in 290.0, bottom_z 1609.05 (MEASURED); W0 to W4 [tie_segment] pass |
| 3 M7 top_bracket_heads_clear_the_jackscrew a/b/c | min_dist written, 28.20 to 35.73 mm at every pose (MEASURED); M7 passes |
| 4 W5 anchor_block, loadcell_carrier, loadcell_seat, top_guide | skipped, 4 machined-material checks pass |
| 5 params_bom P10, P22, P7 | see next section |

The 4 remaining test_step8_parts failures are geometry, not test defects, and belong to the Engineer: `test_W2_clearance_g_min[descent_arm]`, `test_W3_envelope_within_layout[roller_carrier]` (the 2 mm carrier height, rebuild item 4), `test_W4_hole_callouts[column-2]` and `[column-6]` (rebuild item 5, hole s 327.5 outside the zone filter).

## params_bom baseline reds: cause and owner

Eight ids red at baseline. After T-121: still eight red; the P22 ids now fail only on the 2 params.yaml hits.

| Id | Cause | Test or params defect | Action |
|---|---|---|---|
| test_P22_live_files_have_no_banned_language, test_P22_control_planted_iso_string_fires | 59 hits. 57 were in `docs/sketches/` (finger, crush, hand entry in frozen sketch scripts and specs). 2 are in `params.yaml` lines 874 and 876. | 57 hits: test defect (scan scope). 2 hits: params defect (banned word `crush`). | Scan fixed (T-121). The 2 params hits are listed below; both P22 ids stay red until the Engineer edits them. |
| test_P7_every_assumed_or_declared_listed, test_P7_control_missing_row_fires, test_P7_control_wrong_label_fires, test_P10_height_soft_recorded_reported_untested | `check_assumptions_md` reports 42 more items beginning with "frame.members not listed with label DECLARED", plus the counts line. `report_assumptions.md` (last written 15:53) is a generated file from before the 8.3 and 8.6 write-backs, so it lacks every row added since. The P10 height id fails on the same check. | Neither the test nor the key values: stale generated file. The test is right. | Regenerate: `bom_tools.py` line 176 writes `report_assumptions.md`. Run it once after the Engineer's last params.yaml edit, not before. Params defect list below. |
| test_P7_keys_the_cad_tests_read_exist_or_are_declared_gaps | 11 keys read by test_step8_parts.py exist only in the frozen overlay `docs/sketches/proposed_params.yaml` (the suite layers it over params.yaml, `_load_layered`). params.yaml is the geometry of record; the overlay is history. | Params defect. The test is right. | Write the 11 keys into params.yaml (list below). |
| test_P10_working_stroke_per_core_class | `upper.park_z` 947.84 against `stop.start_z` max 953 (MEASURED): the assertion that park sits above the working range fails by 5.16 mm. T-005 and T-075 record it EXPECTED-RED, Decision D-3, owner Quinn (park rule U13). | Neither. It is a design conflict in Quinn's values: the test states the park rule correctly and the geometry of record breaks it. | Not touched. I did not weaken the assertion to make it green. It needs a Quinn ruling: either park_z rises 5.16 mm or start_z for the 1 m class falls. |

Result of params_bom after T-121: 8 failed, 205 passed (MEASURED). All 8 are params or Quinn items, none a test defect.

## Params defects for the Engineer (exact lines)

1. `params.yaml` line 874, `top_guide.column_bolts` source: `14 OD crush sleeve` -> `14 OD spacer sleeve`.
2. `params.yaml` line 876: key `top_guide.crush_sleeve` -> `top_guide.spacer_sleeve`. No reader in `build_parts/` or `tests/` (grep, MEASURED), only `report_assumptions.md` line 472, which regenerates.
3. Write these 11 keys into `params.yaml` (values from `docs/sketches/proposed_params.yaml`, status in brackets): `loadcell.hole_near` 14.2 [ASSUMED], `ring.thickness` 12 [ASSUMED], `stabilizer.ring_od` 330 [ASSUMED], `stabilizer.stud_r` 92.2 [DERIVED], `jackscrew.pitch_radius` 205 [ASSUMED; ruling 19, jack screws stay at r 205], `ring.position_above_tip` 840.5 [DERIVED], `liftmotor.coupling_length` 36 [ASSUMED], `ring.mass` 2.97 [ASSUMED], `stabilizer.lateral_tip_load` 100 [ASSUMED], `ring.nut_float` 0.5 [ASSUMED], `guide.carriage_length` 61.4 [ASSUMED]. Check each value against the 12.4 layout before copying; the overlay is history.
4. After 1 to 3 and the last params edit, regenerate `report_assumptions.md` (bom_tools line 176) so the 42 rows and the counts line match.
5. Not the Engineer's: `upper.park_z` 947.84 against `stop.start_z` 953 (Quinn, D-3).

## Addendum: last reds (orchestrator rulings 1 and 2), T-122 to T-125

Edits in tests/test_step8_parts.py, logged in step83_change_list.md section 5.
- T-122: roller_carrier row carries `env_top_grow=1.0`; W3 raises the envelope top by it. The z overshoot is gone.
- T-123: `quinn()` replaces Quinn's descent_arm col_box (written column c, theta 270) with column a, theta 150, s 173.76 to 310, t 30 to 110.96 (mirror of descent_arm_b, DERIVED). research/quinn/ untouched.
- T-124: the two column W4 specs use `near_wall_filter` (near side of the built 60 x 60 column, 0 < sign*t <= 30, one hole per bolt, s grown by ride dr) and `slot_clear_errors` (bolt edge clear of both T-slot openings: opening 8, offset 15 about the face centre s 311). Hole counts and coaxiality with the mating part now pass.
- T-125: planted-bad control, passes.

Run (probe finished 21:56:02 on the Engineer's build, MEASURED): test_step8_parts 232 passed, 3 failed (235 ids with the new control).

Reds left, all hole or part geometry, not zone defects:
1. W4 column-2: seat holes D9 at s 298.5 sit 2.5 from the slot centre line s 296; edge is 6.0 mm into the opening (MEASURED). A D9 at s 311 (the rib, 300 to 322) clears it.
2. W4 column-6: cleat holes D11 at s 317.5 (1.0 into the opening of the s 326 slot) and s 290.0 (3.5 into the opening of the s 296 slot). Solid at the column face: ribs s 281 to 292, 300 to 322, 330 to 341. Two D11 bolts fit at, for example, s 286.5 and s 311 (needs the arm block moved to match); the Engineer owns the position.
3. W3 roller_carrier_c: after the 1.0 z ruling a second overshoot shows: s from 79.20 against Quinn's 82.00, 2.8 mm inboard (y -110.30 to -79.20 against -110.30 to -82.00, MEASURED). Carriers a and b pass only because their world boxes are axis-aligned. No ruling covers it; either the carrier loses 2.8 mm inboard or the envelope grows 2.8 in s.

## Addendum 2: Design Note 63 (h) re-pin, T-126 to T-129

- T-126: W3 top_guide and jackscrew envelopes: top raised by `park_dz(p)` = params upper.park_z less 947.84 (Quinn's solids), 5.16 now.
- T-127: O3 x3: the 130 literal is `POSE_DZ["top_stop"] + park_dz(p)` (135.16 now), so a later ruling moves it.
- T-128: ICD_FROZEN and CHANGED re-frozen at upper.park_z 953.0 and upper.park_stroke 630.16.
- T-129: P10 working stroke asserts park >= max(start_z). T-005 EXPECTED-RED closes.

Run on the probe finished 22:21 (after the last STEP at 22:03), MEASURED: test_step8_parts 235 passed, 0 failed; test_params_bom 213 passed, 0 failed. Total 448 / 448. The three reds of Addendum 1 and the P10 red are gone with the Engineer's rebuild and these pins. No red remains.

## Gameplan lines to change

none
