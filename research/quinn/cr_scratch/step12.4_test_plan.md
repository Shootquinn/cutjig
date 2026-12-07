# Step 12.4 test plan: T12.4-1 to T12.4-10 and controls (The Software Engineer, 2026-12-06)

Suite `research/quinn/sketch3d/test_sketch3d.py`. Expected values: params + proposed + 12.3 and 12.4 overlays and merged design rows, evaluated in the test. Build JSON gives measurements only. Column frame: s radial at `jackscrew.angle` (b 0, a 1, c 2), t counter-clockwise. Controls perturb real data in memory.

## Checks
| ID | Pass | Control |
|---|---|---|
| T12.4-1 | `rail_<x>` col_box s = [R - 30 - `guide.rail_height`, R - 30], R `frame_upper.radius`, 30 `profile.width`/2; t centred, width `guide.rail_width` (0.05) | `rail_side_face`: rail_b at its R1 face |
| T12.4-2 | One live `top_bracket_<x>` and `bottom_bracket_<x>` per rail; declared C to ring (`ring`/`ring_ear_<x>`; `stabilizer_ring`) and carriage, C ok at every pose; 12 R1 drop-bracket ids and `delete:` ids absent, reason `superseded, Detail 12.4 R2` | `drop_top_bracket` (c) |
| T12.4-3 | Six brackets `printed: true`; printed rows: `obb` edges <= 300; `material`, `print_orientation` name 12.4 keys with values | `print_301` |
| T12.4-4 | Travel line; tip park - capture_end = TRAVEL = `guide.stroke`; start - capture_end = capture; `stop.height_z` = `upper.park_z` - `guide.stroke`; limit pair clearance = declared g_min or rail-end gap = `guide.rail_end_margin`; `descent_stop*` tops = ring bottom at capture_end. 650 reported | `capture_shift` +1 mm |
| T12.4-5 | `inboard`: (s, t) footprint, G1; `side_face`: reason and T12.4-1 clean | `screw_shift` +30 s |
| T12.4-6 | Changed 12.4 keys (frame_upper., ring., jackscrew., descent., base., guide.) vs params + proposed + 12.3 = `## Sean-owned changes` keys | `unlisted_key` (ring.*) |
| T12.4-7 | Leaves tagged; required keys; exprs and downstream exprs re-evaluate (1 %); path exprs read `printed.E_xy`/`E_z`, match the R2 table; both paths >= `stabilizer.stiffness_min` (G1); acceptance line consistent | `overlay_stale` (modulus x2) |
| T12.4-8 | `link.form` in 12.4 overlay; kept: tension only, stabilizer top to ring underside; dropped: all in `delete:` | `drop_link` (210) |
| T12.4-9 | T3D-0 to -5 green; manifest 12.4 fields; `out_r1/` = out/ at 08a1b2c; `## Changes from R1`; placeholders; DOCX newer than manifest | five build controls, carriage_off_rail, carriage_volume |
| T12.4-10 (retired, G2) | Angles bear on the spigot (x overlap > `angle_thickness`, top on spigot bottom) iff `receiver_seat.angle_leg_side` inboard; variant stage satisfies the other side | `flip_leg_side` |

## Amended in place; retired
- `test_t1233_frame_stiffness` -> `test_t1247_frame_stiffness`; overlay_stale perturbs the printed modulus. Retired: R1 table, R1 TRAVEL line, R1 acceptance regex.
- `test_t1234_new_solids`: R2 roles; `bracket` only on deleted rows; link presence moved to T12.4-8.
- `test_t1234_rails_carriages`: carriage z length from block counts (`guide.lift_block_count`, default 1; `guide.stab_block_count`).
- `test_t1234_carriage_volume`: block volume from keys (9,854.7 at R1).
- `test_t1234_changes_from_run7` -> `test_t1249_changes_from_r1`; run-7 table retired.
- T3D-1 to -3: DELETE gains the R2 ids; 12.4 rows labelled revision `12.4`.

## Red run against the R1 build
`33 failed, 37 passed in 9.15s`, collected 70, no collection error.
- Green: T3D-0, -4, -5, cross-sketch, report; 12.2 controls except move_part; all 12.3 checks and controls still valid.
- Red, R2 deletions (12): t3d1_totals, t3d2 x5, t3d3 x5, control_move_part: "stab_ear_a: superseded, Detail 12.4 R2 ... solid".
- Red, new (21): MISSING proposed_overlay_12.4.yaml (t1247, overlay_stale, ring_min_fallback, t1246, unlisted_key, t1248, drop_link, t1249_layer); MISSING design_12.4.yaml (new_solids, t1242, drop_top_bracket, t1243, print_301); MISSING step12.4_engineer_layout.md (t1244, capture_shift); "no '## Changes from R1' table"; "rail_b: MISSING col_box (load)"; "jackscrew.placement missing"; "screw_c has no col_box"; MISSING `receiver_seat.angle_leg_side` (t12410, flip_leg_side).

Scratch probe (synthetic 12.4 layer at R 285, 3b key names, six brackets): bases of T12.4-1, -2, -3, -8, -10 clean; all eleven controls fire. At R 285 with R1 parts, T12.4-5 fires on `bracket_guide_c` and `anchor_c`; T12.4-7 on stale `guide.k_ring_ear`, `guide.k_stab_ear`, `ring.ear_theta_offset`.

## Problems
1. Solids JSON has world bboxes only; columns a, b sit at 150 and 30 deg. The build adds `col_box`; column c is cross-checked against the bbox.
2. `obb` (`optimalBoundingBox` edges) is a new solids field.
3. The travel line gains `` against `<id>` at `<pose>` ``. The limit pair needs a declared G g_min; the R1 pair `descent_arm_c / rail_c` has none.
4. Prefixes guide. and jackscrew. make every re-set stiffness term and `jackscrew.placement` Sean-owned rows.
5. Requirement split (3b): closed by G1.
6. `bracket_guide` and `bracket_anchor` bolt to the inboard face; the rail z span must clear them (3a).
7. Outboard seat legs: the vertical leg (|x| 79 to 82) still meets the spigot rim at z_S 48; the check reads it as no bearing.

Word count (script, interface table excluded): 775.

SIGNED, The Software Engineer, 2026-12-06. Collected 70, red 33, green 37.

## Amendment G1 (2026-12-07, 3g rulings)
- Capture max 500 (human). Numbers come from the layout and build files at test time. The 650 gate on a `guide.stroke`-limited TRAVEL line is retired; `TRAVEL_TARGET` removed.
- T12.4-7: one requirement. Both paths gate on `stabilizer.stiffness_min`. An acceptance line carrying `, ring <k>` fails. `RING_MIN_SPLIT` and `test_control_ring_min_fallback` removed.
- T12.4-5: (s, t) footprint. A STACK part that shares z with a rail run of its column must clear that run's col_box rectangle by >= 10, and each carriage on the run it shares z with. Gap = max(s-gap, t-gap). Load-cell parts at gaps 10.0 and 22.85 pass. Control `screw_shift` unchanged.
- Two runs per column. `rail_runs()`: the rail ids per column from live design rows of role `rail`. `carriage_map()`: carriage -> (field `rail`, blocks). Lift `carriage_<x>` with no row rides `rail_<x>`, `guide.lift_block_count` blocks; stab carriage `guide.stab_block_count`.
  - T12.3-4 rails_carriages: rail set and per-run length key (`guide.rail_length*` in the row's keys); carriages checked on their own run. One stab_carriage per column (new_solids).
  - carriage_volume: block count x `block_n_vol()` per carriage on its rail.
  - T12.4-2 `bracket_spec`: bottom bracket to the column's stab carriage.
  - T12.4-1: every run on the inboard face.
  - T12.4-4 limit pair: carriage / rail pairs from `carriage_map()`.
- Controls re-based: `carriage_off_rail` and `carriage_volume` on column a's stab carriage and its run; `rail_side_face` must fire on rail_b alone.
- R1 build: collected 69, red 31, green 38. Red set as signed, less `ring_min_fallback`; `capture_shift` is green now that the layout file exists.
- Probe: candidate R2 overlay and design rows staged as the 12.4 layer, with synthetic two-run solids at R 290. All bases clean except T12.4-7 (no acceptance line yet). `carriage_off_rail`, `carriage_volume`, `rail_side_face`, `drop_top_bracket`, `screw_shift` and `overlay_stale` fire. A lower run moved off the face fires. A load-cell part at t-gap 9.9 fires. A ring path below `stabilizer.stiffness_min` fires, with or without the split key.

SIGNED G1, The Software Engineer, 2026-12-07.

## Amendment G2 (2026-12-07, Detail 12.4 items 8 to 10, sub-step 3a2)
- Item 8: T12.4-10 and `flip_leg_side` retired; `receiver_seat.angle_leg_side` leaves the required 12.4 keys; seat variant dropped. T12.4-11: `receiver_seat`, `receiver_seat_angle_px`, `_nx` and every `receiver_support` row in `design_12.4.yaml` `delete:` and DELETE with reason `deleted, Design Notes 28`, matching not_modelled reason, no solid at any pose; `receiver`, `collet`, `holder` a solid at every pose and a placeholders.md row with owner Sean. Control `restore_seat_angle`. T12.3-1 skips the seat-solid check once the seat is deleted; T12.4-2 accepts either 12.4 delete reason.
- Item 9: T12.4-12: one `column_foot` row per column (count `len(jackscrew.angle)`); each bolt of its `bolts` key on a top-face slot line of a `base_member` (lines at +-`profile.slot_pitch`/2 from `ends`, TOL_BASE, between the ends); one `stand_node` with solid centre within its `tol` of (0, 0) at every pose, declared C to a `base_member`, clash C ok; every `base_bracket` `printed: true` and clean in T12.4-3. Controls `foot_shift_out` (column c bolts +16 along its radial), `drop_stand_node`.
- Item 10: T12.4-13: `## Brackets (R2-8)` rows `top_bracket`, `bottom_bracket`: governing term, share (0, 100] %, tag from the four statuses; bottom: a tag other than ASSUMED and a number in the section-property cell. Control `bracket_assumed`.
- R1 build: collected 74, red 35, green 39. New red: T12.4-11 (seat solids present, owners Quinn), T12.4-12 and its two controls (MISSING design_12.4.yaml), T12.4-13 and `bracket_assumed` (MISSING section). `restore_seat_angle` green. T3D-1 to -3 add `receiver_seat` to their (already red) deletion lists.
- Probe (synthetic rows, three base members, R1 angles): all three bases clean; `restore_seat_angle`, `foot_shift_out`, `drop_stand_node`, `bracket_assumed` fire; a stand node 10 off axis, an unprinted or 301 base bracket, a Quinn-owned collet and an unlisted `receiver_support` row each fire.
- Problem 8: a foot on a member along its own radial slides along the slot under the 16 mm shift; `foot_shift_out` fires there only past the member end. Column c's member runs across its radial.

SIGNED G2, The Software Engineer, 2026-12-07.

## Amendment G3 (2026-12-07, user ruling: free-standing, no floor anchors)
Written by the Engineer on the coordinator's instruction (sub-step 4).
- T12.4-12 base rows that tested anchored feet become a no-floor-term check (`floor_failures`): no `frame_upper.foot_anchor*` or `bolt_down.anchor*` key in the merged layer; `bolt_down.count` 0 if present; no live `foot_anchor` row; under `## Frame-path stiffness (R2)` the first number of each path's Band cell (the low band) is at least `stabilizer.stiffness_min`.
- Bolt lines: a `base_member` row may carry `bolt_line: <key>`; its bolts then lie at +-that value from `ends` (steel arm, bolts through the flange bars outside the section). Without the field the lines stay at +-`profile.slot_pitch`/2.
- Control `floor_term` (in-test): a `frame_upper.foot_anchor_k` key added, then the ring Band cell set to 0.114 low; both fire.
- `foot_shift_out` stands: column c's bolts at y -380 move to -396, past the arm end -395.

SIGNED G3, The Engineer, 2026-12-07 (Software Engineer review pending).

### Amendment G3, Rerun: floor contact (2026-12-07, orchestrator ruling on sub-step 4)
- Base back to the R2-7 30-6060 star (welded SHS star withdrawn). `bolt_line` stays optional; the 8020 base rows carry none, so foot bolts sit on the top slot lines +-`profile.slot_pitch`/2.
- T12.3-1 foot check (`foot_failures`): each `foot_plate_<x>` z_min equals the top (bbox z_max) of the base under it: `base_frame` while it is live (12.3), `base_member_<x>` once `base_frame` is in DELETE (12.4). It read the deleted `base_frame` before.
- T3D-1 count: not_modelled rows for ids outside `all_ids()` are excluded from the count when the id is in SEAT_DELETE and in DELETE (`receiver_seat_angle_px`, `_nx`). Any other such row fires. Reason: s3d_plan generates the two angles from the `receiver_seat` row; they have no spec or design row, so T3D-1's per-id rule-6 checks (`source()`) cannot run on them, and T12.4-11 already checks their not_modelled reason and that no solid exists. Adding them to `all_ids()` would need a row source the build does not have.
- Controls (in-test): `foot_lifted` (foot_plate_a +1 mm at capture_end, T12.3-1 fires) and `stray_not_modelled` (a not_modelled row for an unknown id, T3D-1 fires).
- T12.4-7 human ACCEPTED line: unchanged; stays red until the human signs (gate).

SIGNED G3 (floor contact), The Engineer, 2026-12-07 (Software Engineer review pending).

## Interface (12.4 build)
| Item | Contract |
|---|---|
| Layering | params.yaml + proposed_params + `proposed_overlay_12.3.yaml` + `proposed_overlay_12.4.yaml`, last wins, for every expectation after T3D-0; T3D-0 gates against params + proposed. |
| Design files | `design_12.3.yaml` then `design_12.4.yaml`. A 12.4 row with an existing id replaces that whole row; a new id is appended (12.3 merge rule (b) otherwise). Solid `revision` = `12.4` for a 12.4 row, `12.3` for a 12.3 row. Top-level 12.4 keys other than `rows` / `delete` override 12.3 (e.g. `receiver_seat`). |
| Deletions | Fixed: `stab_plate_*`, `stab_top_*`, `stab_post_*`, `stab_ear_*` (12). Plus `design_12.4.yaml` `delete: [{id, reason}]`, reason exactly `superseded, Detail 12.4 R2` (links if dropped; any other R1 row R2 removes) or `deleted, Design Notes 28` (G2: seat plate, angles, `receiver_support` rows). No solid; not_modelled row with that reason. |
| Roles | `rail`, `carriage` (lift), `stab_carriage` (field `rail`, one per rail), `top_bracket`, `bottom_bracket`, `link`, `receiver_seat`, `other`; G2: `receiver_support` (deleted), `base_member` (field `ends: [[x, y], [x, y]]` world, member centreline, numbers or exprs), `column_foot` (fields `col`, `bolts: <overlay key>` valued `[[x, y], ...]` world), `stand_node` (field `tol`, number or key; neighbour C to a `base_member`), `base_bracket` (`printed: true`); `bracket` only on deleted rows. Ids `top_bracket_<x>`, `bottom_bracket_<x>`. Neighbours: top C to `ring` or `ring_ear_<x>` and `carriage_<x>`; bottom C to `stabilizer_ring` and its stab_carriage. |
| Printed rows | `printed: true`, `material: printed.material`, `print_orientation: <12.4 overlay key with a value>` (`printed.orientation` from 3b, or a per-bracket key the Engineer adds). Solid field `obb: [e1, e2, e3]` mm. |
| Printed keys (Systems Engineer, `printed_keys.yaml` top block copied into the 12.4 overlay; alternates stay under `candidates:` in printed_keys.yaml) | Required, names as `research/quinn/cr_scratch/step12.4_systems/printed_keys.yaml`: `printed.material`, `printed.orientation`, `printed.E_xy`, `printed.E_z` (MPa), `printed.creep_factor`, `printed.k_rot_flange_oop`, `printed.k_rot_flange_twist`, `printed.k_rot_insert`, `printed.k_rot_through` (N mm/rad), `printed.design_temperature` (C). Optional, carried as given: `printed.yield_xy`, `yield_z`, `hdt`, `load_duration_factor`, `k_rot_flange_twist_2blk`, `preload_loss_day`, `preload_loss_month`, `flange_thickness`. The expr parser accepts the upper-case `E_xy`, `E_z`. |
| Other 12.4 keys | `jackscrew.placement` (`inboard` or `side_face`), `jackscrew.placement_reason`, `link.form` restated, `guide.stiffness_ring_frame` and `guide.stiffness_stabilizer_frame` re-set as exprs reading a printed modulus, `guide.lift_block_count` (1 if absent); no `stabilizer.stiffness_min_ring` (G1). Required in the merged layer: `guide.rail_length`, `guide.stroke`, `stabilizer.stiffness_min`. |
| `col_box` | On every solid whose id ends `_a`, `_b`, `_c`: `{col, theta, s: [min, max], t: [min, max]}`, theta = `jackscrew.angle[{b: 0, a: 1, c: 2}]`, from the shape's BoundBox after rotation by -theta about Z. |
| Manifest | `overlay_12_4: {path, sha256, keys_changed}` (keys whose value differs from or is absent in params + proposed + 12.3 overlay); `design_12_4: {path, sha256}`; 12.3 fields kept; `unique_id_count` = 218 + design-only ids of the merged files. |
| Baseline | `out_r1/` = `out/` at 08a1b2c (Engineer copies before the rebuild). |
| `step12.4_engineer_layout.md` | `## Sean-owned changes` `\| Key \| Was \| Now \| Effect \| Owner \|`, Key backticked. `## Travel (R2)`: `` TRAVEL <mm> mm, capture <mm> mm, limited by `<id>` against `<id>` at `<pose>` ``. `## Frame-path stiffness (R2)`: R1 columns, Path `ring-to-frame` / `stabilizer-to-frame`, number first. `## Requirement and acceptance`: `` ACCEPTED (human, YYYY-MM-DD): ring-to-frame <k> N/um, stabilizer-to-frame <k> N/um, drift <u> um at the roller plane; requirement <k_min> N/um[, ring <k_min> N/um]; material `<printed.material>` ``. |
| `## Brackets (R2-8)` (G2, layout file) | `\| Bracket \| Governing term \| Share (%) \| Section property \| Tag \|`, Bracket `top_bracket` / `bottom_bracket`. |
| `clash_report.md` | `## Changes from R1` `\| Poses \| Pair \| Change \| R1 \| Rebuild \| Note \|` (12.3 rules). |
| Controls | Build: move_part, push_c, drop_row, shift_band, keys_read. In-test: the nine above (G1) less `flip_leg_side`, plus `restore_seat_angle`, `foot_shift_out`, `drop_stand_node`, `bracket_assumed` (G2), plus the 12.3 in-test controls. |
| DOCX | `research/quinn/sketch3d/Step12.4_3D_Handoff.docx`, mtime after `out/manifest.json`. |
| ECHO heights | Unchanged: run-7 value - `base.plate_thickness` (1975.40, 2035.40, 2085.40, 2029.25, 2034.25). R2-6 moves radii, not heights. If `frame_upper.top_tie_z` changes, T3D-4 fires with that key named and is amended then. |
