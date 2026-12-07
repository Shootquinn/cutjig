# Step 12.4 sub-step 4: build record (The Engineer)

## Corrections to the brief

1. Free-standing (user ruling 2026-12-07): anchors and spacer tubes deleted. Runs 1 and 2 used a welded steel SHS star; superseded by Rerun: floor contact.
2. Seat-leg stage dropped (orchestrator).
3. `park_pin_lug` overlapped `top_bracket_a` (19560 mm3, every pose): web to t -70 to -90, leg to s 242 to 274, `lug_mass` 0.80 kg (was 0.42).
4. Bottom-bracket camera notch read `camera.body[1]` (25); the camera is 30 in t. Now `camera.body[0] / 2 + guide.stack_clear` (gap 10.0, was 7.5).
5. `make_layer.py` candidate fixes: `replace_z_only` rows expanded; `bodies` rows given plan_poly and envelope z_rule; bottom bracket as the R2-8 torsion box; top-bracket feet 10 into the flange band; delete reasons normalised; `bottom_bracket.k_blades` expr in `printed.E_xy` (T12.4-7).
6. `foot_plate_<x>` ids kept (role `column_foot`) for the T12.3 tests.
7. Control `move_part` picked a diagonal gap (`frame_upper_a` / `loadcell_a`) and did not fire; it now keeps axis-aligned gaps (`build_sketch3d.py`).
8. Control `keys_read` stops at the T3D-0 gate with exit 2 by design; `run_all.sh` expects 2.

## Runs 1 and 2

Run 1: PID 1627, 03:17:22 to 03:24:13, FAIL=1 (keys_read scoring; Corrections 7, 8). Run 2: PID 2298, 03:25:39 to 03:35:01, FAIL=0. Expected finishes were 03:45 and 03:36. HEAD 572efdd, FreeCAD 1.1.4. Stages: make_layer, smoke capture_end, main build (five poses, meshes), five controls, report, render, docx_data, docx.

Runs 1 and 2 built the welded steel SHS star of the free-standing amendment: ring 0.1952 / 0.1726, stabilizer 0.3518 / 0.2717 N/um, model held at the stand node only (free_base.py). In that model the R2-7 30-6060 star read 0.0084 (printed node wedges) and 0.0318 (rigid joints). Knee braces added under 0.002 and 30 x 30 ties 0.0002. The orchestrator rejected that base; the next section governs.

## What was built (all runs)

- Layer: `proposed_overlay_12.4.yaml` (overlay_keys_R2 plus lug keys and the `k_blades` expr), `design_12.4.yaml` (delete reasons "superseded, Detail 12.4 R2" or "deleted, Design Notes 28").
- Printed CF-PC rows with `printed: true`, `material`, `print_orientation`. Boxes (MEASURED, `obb`): top bracket 119.4 x 42.0 x 80.4, bottom 107.0 x 119.4 x 295.7, foot gussets 130 x 50 x 100, node wedges 100 x 86.6 x 60 and 173.2 x 50 x 60. All at or under 300.
- Code:
  - `s3d_plan`: 12.4 layer, deletes, `s_c_rail` plane, `col_theta`, seat-angle not_modelled rows.
  - `s3d_fc`: `col_box` and `obb` on every solid.
  - `s3d_report`: `## Changes from R1`, Owner on every note, placeholders 12.4.
  - `s3d_render`: 12.4 renders.
  - `build_sketch3d`: manifest layers, move_part filter.
- Receiver, collet, holder and loadcell_box placeholders stay in place (rulings (a), (b)); overlaps reported Owner: Sean.

## Renders

`iso_<pose>.png` (5), `section_screw_c.png`, `section_screw_c_x0.png`, `section_screw_c_s_c_rail.png` (s 252.5, rail c inboard face), `closeup_top_bracket_<x>_load.png` and `closeup_bottom_bracket_<x>_load.png` (printer Z along s), `plan_base.png` (base, floor contact), `closeup_foot_gusset_c.png` (printer Z along t). DOCX `sketch3d/Step12.4_3D_Handoff.docx`: base section with cut list, feet, uplift, printed-part table, anchors none; seat one line.

## Files

- `research/quinn/sketch3d/`: `proposed_overlay_12.4.yaml`, `design_12.4.yaml`, `s3d_plan.py`, `s3d_fc.py`, `s3d_report.py`, `s3d_render.py`, `build_sketch3d.py`, `test_sketch3d.py` (G3, G3 floor contact), `clash_report.md`, `placeholders.md`, `not_modelled.md`, `Step12.4_3D_Handoff.docx`, renders, `out/`, `out_r1/`.
- `research/quinn/cr_scratch/step12.4_build/`: `make_layer.py`, `run_all.sh`, `run_all.log` and earlier run logs, `docx_data.py`, `docx_data.json`, `make_docx.js`, `mesh/`.
- `research/quinn/cr_scratch/step12.4_layout/`: `floor_base.py`, `floor_base.json`, `floor_base.log`, `floor_patch.py`, `free_base.py` (superseded), `overlay_keys_R2.yaml`, `design_rows_R2.yaml`, state copies `ovl_R2_pre_free.yaml`, `rows_R2_pre_free.yaml`, `ovl_R2_free_shs.yaml`, `rows_R2_free_shs.yaml`.
- `research/quinn/cr_scratch/`: `step12.4_engineer_layout.md` (Amendment: free-standing, Rerun: floor contact), `step12.4_test_plan.md` (Amendment G3 and its floor-contact block), this file.

## Rerun: floor contact (2026-12-07)

Orchestrator ruling: the SHS base is rejected; the base stays 8020 with printed CF-PC brackets. free_base.py held the jig at the stand node only, so the couple crossed the hub in arm bending (0.0084 N/um). On the floor, the feet react it as floor compression. This section governs.

### Model

`step12.4_layout/floor_base.py` (log `floor_base.log`, `floor_base.out`, numbers `floor_base.json`):
- The free_base.py beam FE, with the R2-7 30-6060 star and printed node wedges (K_JPR 1.7e7 N mm/rad).
- Supports: three compression-only floor points per foot under the arm (s -90, 0, +90; 1e6 N/mm, ASSUMED, x0.3 low), preloaded by the weight; friction mu 0.3 (ASSUMED) per foot; active set for lift-off and slip. The stand node stays on member C.
- Load pair: +F on the body, -F at the stand node. k = secant at 100 N from the weight-only state; 30 deg steps over every pose, 5 deg over 360 at the worst.
- Weight (DERIVED lower bound, no core, printed parts or fasteners): 132.8 kg. Axis 66.0, per column 19.7, hub 7.7. Preload per foot 432.2 / 432.2 / 438.2 N.

### Paths (DERIVED)

| Path | Nominal (N/um) | Low band (N/um) | Worst pose | Full contact, linear, nominal | Requirement |
|---|---|---|---|---|---|
| ring-to-frame | 0.1738 | 0.1535 | top_stop | 0.2116 | 0.143, pass |
| stabilizer-to-frame | 0.2504 | 0.2092 | top_stop | 0.2684 | 0.143, pass |

Low band: bracket chain low (3b), node joints x0.3, member J x0.5, floor contact x0.3. No triangulation added. Spare 30 x 30 extrusion (1 x 600, 5 x 455): pieces used, none. Overlay series terms `guide.k_frame_ring` 182.9, `guide.k_frame_stab` 312.31 N/mm.

### Uplift (DERIVED)

No foot lifts at any pose, both paths, worst direction. Least foot load 31.6 N (foot b, ring path, nominal, top_stop, load at 210 deg) against a 432 N preload. In the worst-k direction (90 deg) the inner two contact points of foot c leave the floor and foot c slips on mu 0.3; the secant values include both. Low band: least foot 43.8 N. Stabilizer path: least foot 254.1 N. No ballast.

### What was rebuilt

- `floor_patch.py` writes the 8020 base into the candidate files from the free_base.py state and the R2-7 state:
  - R2-7 members with `ends`; `node_bracket_*` x 4 (printed);
  - foot bolts in the top slot lines +-15;
  - gussets kept; stand node pad bolted;
  - added `base.floor_contact`, `base.uplift_check` and `base.footprint_tip_edge` 190.0;
  - removed SHS, flange-bar and weld keys and rows.
- `make_layer.py`: 45 rows. The base text is updated in the renders, report, DOCX and layout file (Rerun block, `## Frame-path stiffness (R2)` rows).
- Amendment G3, floor contact (`step12.4_test_plan.md`, `test_sketch3d.py`):
  - `foot_failures` reads `base_member_<x>` once `base_frame` is deleted.
  - T3D-1 excludes not_modelled rows for the two generated seat angles: they have no spec or design row for `source()`, and T12.4-11 checks them. Any other stray row fires.
  - In-test controls `foot_lifted` and `stray_not_modelled`.

### Run

| Run | PID | Start | End | Result |
|---|---|---|---|---|
| 3 | 5858 | 04:07:44 | 04:12:06 | FAIL=2: builds and controls pass; docx_data read the old free_base keys, fixed |
| 4 | 6400 | 04:12:47 | 04:17:07 | FAIL=0 (gusset text corrected after it) |
| 5 | 6689 | 04:17:39 | 04:21:56 | FAIL=0 (least-foot sweep widened to 360 deg after it) |
| 6 | 7616 | 04:37:44 | 04:42:10 | `RUN_ALL COMPLETE FAIL=0` |

Log `step12.4_build/run_all.log` (earlier: `run_all_r1.log`, `run_all_r2_shs.log`, `run_all_r3_build.log`, `run_all_r3_report.log`, `run_all_r4.log`, `run_all_r5.log`). Solids 196 / 196 / 196 / 195 / 195.

### Clash results

347 finding pose rows, 70 distinct (12 geometry, 58 build artefact). Against out_r1/: 115 removed, 0 changed, 207 added.

| Group | Least (mm) | To | Pose | Class, verdict |
|---|---|---|---|---|
| base_member_*, node_bracket_* | 0.00 (overlap) | receiver | all | F, finding: placeholder, Sean (G2, G4 to G9) |
| rail_* (upper run) | 0.00 (overlap) | ring | start, capture_end | build artefact: ring stand-in r 262; ring r 230 at the rail gives 15 (DERIVED) |
| stand_node | 0.00 (face) | node_bracket_acute_a | all | F ok |
| carriage_*, stab_carriage_* | 4.30 | frame_upper_* | all | G 4.3 ok |
| top_bracket_*, bottom_bracket_*, park_pin_lug | 10.00 | screw_b, liftmotor_c, frame_upper_a | top_stop, load | G 10 ok |
| foot_gusset_* | 10.00 | base_member_a | load | F ok |
| rail_low_*, descent_arm_* | 13.00, 15.89 | bottom_bracket_a, _c | load, top_stop | F ok |
| foot_plate_* | 33.04 | node_bracket_acute_b | top_stop | F ok |

Geometry findings on the base, all the receiver placeholder (Sean, rulings (a) and (b)): base_member_c 60825, node_bracket_obtuse_a/b 29906 each, base_member_a/b 27461 each, node_bracket_acute_a/b 2698 each (mm3).

### Suite

`python -m pytest test_sketch3d.py -q`: 1 failed, 76 passed, 2 warnings in 5.83 s. The failure is `test_t1247_frame_stiffness`: no human ACCEPTED line under Requirement and acceptance (3g gate, left red). The expr and value checks pass.

### Problems

1. Ring-path uplift margin 31.6 N (foot b, top_stop), weight a lower bound; ballast on the stand node if the measured mass is lower.
2. Floor contact stiffness and mu are ASSUMED.
3. The receiver placeholder overlaps the base arms and node wedges (Sean).
4. Park-pin lug 0.42 to 0.80 kg (Correction 3).
5. Ring stand-in overlaps the upper rails (build artefact); the ring section at the rails is Sean's.

## Revision pass (6b)

Run 7: PID 10665, started 05:16:09, log `step12.4_build/run_all.log` (run 6 log kept as `run_all_r6.log`), expected finish 05:22. `out/` copied to `out_r2a/` before launch.
Run 7 finished 05:20:47, `RUN_ALL COMPLETE FAIL=0`. Run 8 (`report_render`, label fixes): 05:21:58 to 05:22:12, `RUN_ALL COMPLETE FAIL=0`.

### Corrections to the brief

1. R-L6 cancelled by user ruling 2026-12-07 during the pass. `floor_base.py` and `floor_base.json` are byte-identical to their pre-6b state; the L6 scratch was deleted. No stiffness, uplift or brace work. The hub close-up went with it.
2. User addition (plywood) arrived mid-pass. The brief asked for role `base_plate`. The id `base_plate` is a DELETE id (Design Notes 26), and `base_plate` is not in the T12.3-4 (e) role list. The row is `plywood_base`, role `other`, and the shape text records the requested role.
3. The plywood raises everything above it 19.05. The T5 pads add 2, so the total rise is 21.05 in z_S (DERIVED). The rise is carried by the overlay key `jig.datum_a_above_floor` 60 to 81.05. z_A is unchanged. The T3D-0 gate reads params plus proposed without the overlay, and it passes.
4. T5 "hub stands 2 above the floor" now reads "2 above the plywood". The members bear on the pads. Every plywood bolt with no pad under it carries a 2 mm steel shim washer, so the bolt does not bend the member into the gap.
5. The stiffness and uplift figures in the DOCX and the overlay are the Rerun: floor contact values. They are labelled "not rerun for the floor pads or the plywood".

### Edits

| Id | Change | File | Evidence | Tag |
|---|---|---|---|---|
| L1, L2 | none (SOUND) | | | |
| L3 | `ring.ear_s_out`, `ring.ear_theta_offset` labelled "NO ROLE: not used by this layout" | `step12.4_engineer_layout.md` Sean table | T12.4-6 passes | DECLARED |
| L4 | node wedge rows 100 x 86.6 x 60 and 173.2 x 50 x 60, CF-PC printed; design-row shape text loses the stale `bbox [60, np.float64(86.6), ...]` | layout `## Brackets (R2-8)`; `design_rows_R2.yaml` | obb in solids_load: acute 100.0 x 86.6 x 60.0, obtuse 173.2 x 50.0 x 60.0 | MEASURED |
| L5 | `guide.block_bolt_cbore` 4.5 (D 8); bracket forms cite it; DOCX Table 3: M4 x 10 | `overlay_keys_R2.yaml`, `make_docx.js` | head reach s 218 to 222: screw gap 9.10 to 10.00 (flange face governs) | DERIVED |
| L6 | closed by user ruling 2026-12-07; no stiffness work | none | `floor_base.py` unchanged (cmp) | DECLARED |
| T1 | stand_node and node_bracket_* x 4 declare C both ways | `design_rows_R2.yaml` | clash: 4 pairs C ok, d 0.00, every pose | MEASURED |
| T3 | `changes_section_r1` calls `SP._delete14()` before the cause rule | `s3d_report.py` | base_frame / foot_plate_a now "base_frame superseded, Detail 12.4 R2: pair gone"; receiver_spigot rows read "deleted, Design Notes 28" | MEASURED |
| T5 | `floor_pad_a/b/c` steel 210 x 60 x 2, z_S 19.05 to 21.05; members and wedges on them | `patch_6b.py` -> both candidate files | member / pad C ok 0.00; member / plywood F ok 2.00 (members a, b, c, four wedges) | MEASURED |
| Y1 | bottom bracket hollow: three `void` bodies cut from the fused solid (walls 12, diaphragms 6 at 163, 192.5, 222); `section_panel` draws holes; new `cutaway_bottom_bracket_c.png` (Fig 5b) | `make_layer.py`, `s3d_plan.py`, `s3d_fc.py`, `s3d_render.py` | cells 23.0 / 23.5 / 23.5 x 189.3 (s-z), 95.4 x 189.3 (t-z), off the FreeCAD cuts; solid valid, n_solids 1 | MEASURED |
| Y2 | DOCX Table 3 "Fasteners and inserts" column; holes marked on Figs 4, 5a, 7 and plan (wedge T-nuts) | `make_docx.js`, `s3d_render.py` | M4 x 4 / 8, M5 x 4, M8 x 4, M6 x 8 per wedge | DECLARED |
| Y3 | wedges outlined dark, labelled acute / obtuse a, b, T-nut dots; receiver outline only; "stand node pad on C" label | `s3d_render.py` | plan_base.png viewed | MEASURED |
| Y4 | Fig 3b and suptitle: "rail c and carriages c"; brackets end at s 232 | `s3d_render.py`, `make_docx.js` | | DECLARED |
| Y5 | R 290 dimension axis to column c; hull text to the legend | `s3d_render.py` | | DERIVED |
| Y6 | legend boxes black on white, off the part; bed face shaded; blade zones yellow; arrow -s from the bed face | `s3d_render.py` | | DECLARED |
| Y7 | gusset legs, triangular web and M8 drawn over the translucent envelope; caption says so; label off the axis; Table 5.2 adds top bracket and gusset envelopes | `s3d_render.py`, `make_docx.js` | | DECLARED |
| Y8 | close-up box in part frame s x t x z (bottom 107.0 x 119.4 x 295.7); tip text right edge, clear of label 27 | `s3d_render.py` | section_screw_c_x0.png viewed | MEASURED |
| Y9 | one close-up per bracket type, "b and c identical"; b, c PNGs removed in `run_all.sh`; Sources and Table 5.1 cite Rerun: floor contact and 6b; layout print table restored (with L4) | `s3d_render.py`, `make_docx.js`, `run_all.sh`, layout | | DECLARED |
| Plywood | `plywood_base` 914.4 x 914.4 x 19.05, turned 15.00 deg, centre (33.78, -19.50); 19 x M6 x 25 from below, hole 6.6, counterbore D 20 x 8; keys `base.plywood*`; drilling template DOCX 4.1 | `patch_6b.py`, `s3d_render.py`, `docx_data.py`, `make_docx.js` | least edge margin 76.06 to foot_plate_c (`out/plywood_margin.json`); pad / plywood C ok 0.00 | MEASURED |

### Plywood

Rotation and centre come from a 0.25 deg sweep. At each angle the footprint extents are centred in the sheet frame. Least margin 76.06 at 15.00 deg (DERIVED). The build reads 76.06 to foot_plate_c (MEASURED, vertices below z_S 200, pose load). All parts fit and nothing overhangs. Bolt stations: 65, 215, 290 (both slot lines) and 365 on each arm, 85 and 145 on C behind the hub, and two under the stand node pad. Total 19. Bolt length: 11.05 + 1.6 + 2 + 2.2 slot lip (ASSUMED) + 4 T-nut (ASSUMED) = 20.85 to the nut top. M6 x 25 leaves 4.15 in the slot (DERIVED). Shim washers: 7. Sheet frame origin: corner 1, world (-289.51, -579.45).

### Delivery

`research/quinn/sketch3d/out/jig3d_start.FCStd` (start pose, 200 solids, plywood and pads included) is the only FreeCAD delivery named in the DOCX. The other poses are built for the tests.

### Suite

`run_all.sh`: run 7 `RUN_ALL COMPLETE FAIL=0` (make_layer, smoke, main build, keys_read exit 2 as expected, four controls, report, render, docx_data, docx). Solids 200 / 200 / 200 / 199 / 199. Clash: 115 removed, 0 changed, 220 added against out_r1/. Geometry findings 12; the base findings are the receiver placeholder (Sean), as before.

`python -m pytest test_sketch3d.py -q`: 6 failed, 71 passed, 2 warnings in 5.96 s.

- `test_t1247_frame_stiffness`: no human ACCEPTED line (3g gate). Unchanged from run 6.
- `test_t3d4_echo[load, start, capture_end, park, top_stop]`: **test defect, to the Manager.** T3D-4 pins the sub-step 4 heights: tie underside 2035.40, top 2085.40, moving top 2029.25 at load. The user-ruled plywood and the T5 pads raise every part by 21.05. The build reads 2056.45, 2106.45 and 2050.295; each difference is 21.05 (MEASURED). The echo must add `base.plywood[2] + base.floor_pad[2]`, as it subtracts `base.plate_thickness` for R1 option B. The test file is not edited.

### Problems

1. Stiffness and uplift are not modelled with the plywood or the pads (user ruling). The tipping hull is still drawn at the pad edge (R + 90).
2. The slot lip 2.2 and the drop-in T-nut 4 are ASSUMED; check the bolt length against the bought T-nuts.
3. The receiver placeholder overlaps the base arms and the wedges (Sean, unchanged).
4. The top bracket stays a solid envelope. Its blades are drawn as zones only.

### Files (6b)

- `step12.4_layout/patch_6b.py`, `footprint_6b.yaml`; pre-6b copies `ovl_R2_pre6b.yaml`, `rows_R2_pre6b.yaml`, `layout_md_pre6b.md`.
- `step12.4_build/make_layer.py`, `docx_data.py`, `make_docx.js`, `run_all.sh`; pre-6b copies `*_pre6b.*`; `run_all_r6.log`.
- `sketch3d/`: `s3d_plan.py`, `s3d_fc.py`, `s3d_report.py`, `s3d_render.py`, `cutaway_bottom_bracket_c.png`, `out_r2a/` (pre-6b out/).

Word count (section excluding tables, `grep -v "^|" | wc -w`, this line included): 685.
