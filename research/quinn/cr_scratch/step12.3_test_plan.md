# Step 12.3 test plan: T12.3-1 to T12.3-5 and controls (The Software Engineer, 2026-12-06)

Suite: `research/quinn/sketch3d/test_sketch3d.py`, plain pytest. Expected sets come from the specs, params, the 12.3 overlay and `design_12.3.yaml`, evaluated here; build JSON supplies measurements only. R-b in force. R-a unruled: T12.3-1 passes under A, B or C; `design_12.3.yaml: receiver_seat.option` records the ruling.

## Checks
| ID | Pass criterion | Reads | Control (must fire) |
|---|---|---|---|
| T12.3-1 base plate | No `base_plate` solid; not_modelled reason `deleted, Design Notes 26` under its heading; effects table holds the 97 refs computed here (rows naming `base_plate` or reading `base.*`, neighbour entries, sections); `receiver_seat.option` A/B/C with seat_id, ruled_by, date, source; `receiver_shoulder / seat_id` C ok at every pose; A: seat_id a `receiver_seat` design row; B: each changed `base.`/`icd.`/`jig.`/`frame_upper.` key has a `key:` ref; foot plates a, b, c z_min = `base_frame` z_max | `solids_*`, `not_modelled.*`, `clash_*`, `step12.3_systems_engineer.md`, `design_12.3.yaml` | `restore_base_plate` (in-test: base_plate solid injected at capture_end) |
| T12.3-2 gear guards | Same deletion criteria for `gear_guard_1` to `_3` (17 refs) | as T12.3-1 | `restore_gear_guard` (in-test, gear_guard_2) |
| T12.3-3 hanger design | Leaves tagged; required keys present; strut_od 33.40, strut_wall 4.55; no steel density in `hanger.mass`; every overlay expr re-evaluates within 1 %; each derived key downstream of an overlay key is re-set or still evaluates within 1 % (stale check); both stiffness exprs read strut_od, strut_wall, youngs_modulus, stiffness_joints and match the design table within 1 %; `stabilizer.stiffness_min` <= stated stiffness of the fitted case; acceptance line consistent (red until the gate) | `proposed_overlay_12.3.yaml`, `step12.3_hanger_design.md` | `overlay_stale` (in-test: `stiffness_joints` doubled, nothing else re-set) |
| T12.3-4 rebuild | T3D-0 to T3D-5 green with the 12.3 layer; manifest overlay and design SHA, `keys_changed` as computed here; `out_run7/` equals `aa7614d`; six `strut` rows on the hanger ids, one `y_end` per node, `node_bolt` at each node only, `mid_ring` iff `ring_fitted`, all at the hanger poses, valid; strut solid fitted as square-cut tube on its `ends` axis: OD, wall = overlay (0.05); change table = added / removed / changed (class, verdict, tag) set from `out_run7/` vs `out/`; findings Notes carry `Owner: ` | `manifest.json`, `out_run7/`, `solids_*`, `clash_*`, `clash_report.md` | `strut_od_wrong` (build control: `hanger_90_30` at capture_end, OD + 2.0) |
| T12.3-5 placeholders | Every `assumed_envelope`, `base_part` or simplified solid (copies via `copy_of`) has a row with what, owner, step non-empty | `solids_*`, `placeholders.md` | `drop_placeholder` (in-test: first expected row removed) |

Collected 48 (34 + 14).

## Interface (12.3 build)
| Item | Contract |
|---|---|
| (a) Deleted ids | `DELETE` = base_plate, gear_guard_1, _2, _3, reason `deleted, Design Notes 26`. No solid; `not_modelled.json` row; `not_modelled.md` section `## Deleted (Design Notes 26)`. Spec rows stay; their own neighbour lists and every neighbour entry naming them are dropped from the clash views. |
| (b) Design source `research/quinn/sketch3d/design_12.3.yaml` | `receiver_seat: {option: A\|B\|C\|open, seat_id, ruled_by, date, source}`. `rows:` in the spec-row schema `check_stack.evaluate_spec` reads (id, kind, z_rule, plan_poly / place / section / depth, `ends`, poses, moves, simplification) plus `sketch` (host spec: names, poses, evaluation), `role` (strut, y_end, node_bolt, mid_ring, receiver_seat, other), `node` (`top_90`, `top_210`, `top_330`, `bottom_30`, `bottom_150`, `bottom_270`; from pinion.angle and stabilizer.roller_angle), optional `xy_box: [[x expr, x expr], [y expr, y expr]]`, `neighbours` [{id, class, g_min, source}]. Dimensions are expressions over overlay keys. |
| (b) Merge rule | A row with a spec id replaces that id's geometry in its host spec; spec neighbours kept, design neighbours added. The id's rows in other specs are superseded (neighbours kept, no geometry, no cross-sketch row). A new id is appended to the host spec. A design neighbour entry governs its pair: spec views of that pair are dropped. The six hanger ids keep their ids. |
| (b) Solid labels | Design-row solid: `source_sketch` = host, `revision` "12.3", `form` per the source rule; a row with `ends` and no plan form is form `ends` (x/y exempt, z band checked, A4). Strut solid = the pipe as cut: hollow, square ends, axis on the row's `ends` line. |
| (c) Overlay `research/quinn/sketch3d/proposed_overlay_12.3.yaml` | Leaves {value, unit, source, status, expr optional}. Required: hanger.strut_od, strut_wall, youngs_modulus, stiffness_joints, mass, form, end_fitting, stiffness_lateral (no ring), stiffness_lateral_ring, ring_fitted (bool); stabilizer.stiffness_min. Applied after T3D-0: T3D-0 gates records against params + proposed_params; every other expectation (stacks, g_min, T3D-2, T3D-4) uses params + proposed + this overlay, overlay last and winning (12.2 problem 1: `Params` lets params.yaml win; the build sets `leaves` from the overlay after construction, as the suite does). |
| (c) Manifest | `overlay_12_3: {path, sha256, keys_changed}` (keys whose value differs from or is absent in params + proposed); `design_12_3: {path, sha256}`; `unique_id_count` = 218 + new design ids. |
| (d) Fasteners | Node bolts modelled as design rows of role `node_bolt` for the hanger only; 12.2 `EXCLUDE` unchanged. |
| (e) Controls | Build: `out/controls/strut_od_wrong/` with `control.json` target {id: hanger_90_30, pose: capture_end, d_od: 2.0}, stage solids at capture_end. In-test: restore_base_plate, restore_gear_guard, overlay_stale, drop_placeholder. |
| Baseline | Engineer copies `out/` to `out_run7/` before the rebuild. |
| `step12.3_systems_engineer.md` | `## Deletion effects` table `\| Ref \| Deleted id \| Loses \| Proposed change \| z effect \|`; Ref cell holds one or more backticked refs: `s2:base_frame` (row), `s1:ring>base_plate` (neighbour entry), `s2:@s2_checks` (section), `key:base.plate_thickness` (moved key, option B). |
| `step12.3_hanger_design.md` | `## Stiffness and drift` table, first column `no ring` and `ring`, second column k in N/um (number first); further columns drift (um) at the roller plane under 100 N, W+T, W+T+I+L, tag. Under `## Requirement and acceptance`, one line: `ACCEPTED (human, YYYY-MM-DD): stiffness <k> N/um, drift <u> um at the roller plane, ring <fitted\|not fitted>; requirement <k_min> N/um (...)`. |
| `clash_report.md` | `## Changes from run 7` table `\| Poses \| Pair \| Change \| Run 7 \| Rebuild \| Note \|`; Poses `all` or a comma list; Pair `a / b`; Change `added`, `removed` or `changed`; Note non-empty. Findings tables keep their 10 columns; Note carries `Owner: <who>`. |
| `placeholders.md` | `## Placeholders` table `\| Id \| What it is \| Owner \| Proposed step \|`; Id cell one or more backticked ids. |

## Red run against run 7
`26 failed, 22 passed in 4.38s`. No collection error.
- Green (22): T3D-0 ×5 and manifest, T3D-2 cross-sketch, T3D-3 report, T3D-4 ×5, T3D-5 ×5; controls keys_read, drop_row, shift_band, push_c.
- Red, 12.2 checks the deletions change (12): t3d1_totals "base_plate: deleted (Design Notes 26) but a solid at [load ... top_stop]"; t3d2_fidelity ×5 "base_plate: solid at <pose>, deleted (Design Notes 26)"; t3d3_clash_matrix ×5 "<pose> base_plate: deleted (Design Notes 26), solid present"; control_move_part "control clash matrix inconsistent: capture_end base_plate: deleted". Guards likewise.
- Red, new (14): t1231, t1232, restore_base_plate, restore_gear_guard: MISSING step12.3_systems_engineer.md. t1233, overlay_stale, t1234_layer_and_baseline: MISSING proposed_overlay_12.3.yaml. t1234_new_solids, t1234_struts: MISSING design_12.3.yaml. t1234_changes_from_run7: "no '## Changes from run 7' table". t1234_report_notes: "69: G1 receiver / receiver_spigot: note without 'Owner: '". control_strut_od_wrong: MISSING out/controls/strut_od_wrong/. t1235, drop_placeholder: MISSING placeholders.md.

Scratch probe with a synthetic design file and overlay: merge, `ends` form, governed views, stale check, recompute and acceptance parse run; the tube fit returns OD 33.40, wall 4.55; OD + 2 reads 35.40.

## Problems
1. R-a option B moves datum-A heights: the T3D-4 `ECHO` literals (2047.40, 2097.40, 2041.25, 2046.25) then need an amendment at the gate. T12.3-1 passes either way; T3D-4 does not.
2. The stale check puts `hanger.stiffness_struts` and `hanger.residual_stiffness_min` into the overlay. If `stabilizer.stiffness_min` equals the hanger stiffness, the residual expr divides by zero and reports "does not evaluate"; the Engineer states the residual as unbounded with a literal.
3. The Owner rule covers all 69 run-7 finding rows.
4. The tube fit assumes square-cut hollow pipe on the `ends` line. A mitred or solid strut fails it; that is a test defect for the Manager, not a build fix.

Word count (script, interface table excluded): 697.

SIGNED, The Software Engineer, 2026-12-06. Collected 48, red 26, green 22.
