# Step 8.6.6 Engineer close: Designer-gate fixes finished, rings reverted to annular plates

## 0 Corrections to the brief

1. Scope change from Sean (via coordinator, 2026-12-09): TASK items 1 and 2 (rings as bar) and the ring STEP exports are dropped. Rings are the annular plates of commit 33d8502 (drill ring OD 460 x 12, bore D260; stabilizer ring OD 330 x 20, bore D200).
2. Brief says "do not run git"; the coordinator's change of scope allowed `git show 33d8502:<path>` and `git diff` reads. No git writes were made.
3. The "two suites" are tests/test_step8_parts.py and tests/test_params_bom.py (run as in the Step 8.6.5 close).
4. "Worst sweep pose": the sweep has no single worst pose. Least gap 10.0 mm occurs at several pairs; STEP exports are one file per column at that column's least-gap pose (section 4).

## 1 Designer FIX status

| FIX | Change | Evidence |
|---|---|---|
| 1 Cleat bolt M8 x 110 | stack block 32.5 + column 60 + strip 3 + washer 1.6 + nut 6.8 = 103.9 DERIVED, 6.1 mm of thread past the nut; `descent.cleat_bolts` text | params.yaml diff vs 33d8502; `STEP8_BUILD_OK 56.7 s` |
| 2 Stand-off tubes | 12 tubes deleted; one 25 x 3 x 110 S235 strip per column under the cleat nuts (`descent.cleat_strip`), 25 x 3 x 90 under the seat clamp heads (`loadcell.clamp_strip`); seat clamp snug 2 N m; `descent.cleat_standoff` removed; step8_heads.py builds `nut_cleat_strip_x`, `head_seat_strip_x` | R2e / R2f PNGs show strip, washer, nut; ratings: skin-bending element added to descent_cleat_joint (SF 2.286) and loadcell_seat_clamp (SF 9.437), results/step8_ratings.json |
| 3 Keeper M6 x 100 | lift_stack.py strings, `descent.cleat_block` text, and the "M6 keeper lengthened to M6 x 120" sentence in step8.6.5_engineer_build.md line 130 (task item 4), now M6 x 100 | grep of the file: one hit, M6 x 100 |
| 4 Swept margins | tests/probes/probe_step8_sweep.py, 138 pairs, results/probes/step8_sweep.json | section 4 |
| 5 Renders | step86_render.py carries the R2f generator; 16 PNGs regenerated, RENDER_OK | section 4 |
| t_joint DECLARED (DN 63 (k)) | `frame.t_joint` params text and frame_t.py `stock_part` read "confirmed by Sean 2026-12-09, DECLARED" | params.yaml diff |

bom_tools regenerated report_assumptions.md: `BOM_TOOLS_OK` DECLARED 138, ASSUMED 395, VERIFIED 39, DERIVED 205, total 777.

## 2 Rings reverted

Restored to 33d8502 (content-identical, `git diff 33d8502` is empty for these):
- build_parts/ring.py, build_parts/stabilizer.py (annular plate builders).
- params.yaml: removed `ring.bar_frame`, `ring.joint_bolt`, `stabilizer.bar_frame`; `ring.mass` back to 2.97 kg; `ring.material_grade` source text back to "flat plate 12, profile-cut". `git diff 33d8502 -- params.yaml` now shows only the FIX items and t_joint.
- build_parts/step8_ratings.py: the `drill_ring_bar` and `stabilizer_ring_bar` blocks removed (diff vs 33d8502 is the FIX 2 skin-bending lines only). results/step8_ratings.json has no ring_bar entries.
- parts_cache/step8/drill_ring.json and stabilizer_ring.json, output/step8/drill_ring.step and stabilizer_ring.step: rewritten by the rebuild.
- build_parts/ring_bars.py: deleted from build_parts/; copy kept at D:/Unleashed Robotics/_scratch/cutjig/open4/e867/ring_bars.py.removed. No module imports it (grep of build_parts and params.yaml for ring_bars, bar_frame, joint_bolt: no hits).

Evidence: R6 and R6b PNGs show the annular plates (OD 460 with bore D260 and three lobes; OD 330 with bore D200); probe and both suites green (section 4).

## 3 Ratings

Unchanged from the 33d8502 ring ratings; the only ratings edits are the two skin-bending elements of FIX 2: descent_cleat_joint SF 2.286, loadcell_seat_clamp SF 9.437 (results/step8_ratings.json). No bar-ring ratings exist.

## 4 Runs

- Build: STEP8_BUILD_OK 56.7 s (parts frame_t, frame_upper, tower, tie_ring, link, ring, ring_brackets, stabilizer, lift_stack, step8_heads).
- Probe tests/probes/probe_step8_parts.py: PROBE_OK 257 instances, 1102.5 s; PIDs in this folder: build 33100, probe 33145, sweep 33146, render 33158 (shell PIDs; all exited).
- Sweep: SWEEP_OK 138 pairs, 118.5 s. Least gaps (MEASURED, deflection 0.5): 10.0 tie_seg_2 | hood_23c at dz -220; 10.0 loadcell_carrier_a | bottom_bracket_a at dz -90; 10.109 descent_arm and descent_pad | top_bracket (a, b, c) at dz -500; 10.398 descent_arm_c | bottom_bracket_c at dz 110. Cleat block to bottom bracket: 35.0 (a, c), 41.3 (b).
- Renders: 16 PNGs in docs/renders/step8.6/ read. Findings: R2e title is clipped on the left edge (long title line); R4b title clipped on the right; R6 and R6b show the annular plates, ring bores and link holes; R2f a and c match the cleat block with strip, washer and nut stack; R3 shows the stop face at z_S 1902.55 with the ring below the boss. No geometry defect seen.
- Suites: tests/test_step8_parts.py + tests/test_params_bom.py: 468 collected, 468 passed, 0 failed (213 s). Reds: none.
- STEP for the 3D viewer (jig frame z_S; column, rails, descent arm, pad, cleat block, load cell seat and carrier, anchor block, top guide fixed; top and bottom bracket, roller carrier, drill ring, stabilizer ring moved by dz):
  - D:/Unleashed Robotics/_scratch/cutjig/open4/e867/out/col_a_worst_sweep_dz-90.step (column a at dz -90, carrier to bottom bracket 10.0)
  - D:/Unleashed Robotics/_scratch/cutjig/open4/e867/out/col_c_worst_sweep_dz-500.step (column c at dz -500, arm and pad to top bracket 10.109)
  - Export script: D:/Unleashed Robotics/_scratch/cutjig/open4/e867/exp.py.

## 5 Print hours

print_plan.py: TOTAL 297.1 h; one collet size 241.6 h (ASSUMED rate). Rings are not printed; the FIX items add only steel strips; no change from the Step 8.6.5 figure.

## 6 Items for the Software Engineer

1. Tests assume the annular plate ring (ring.thickness 12 datum, jack screw pass hole, nut screw and top bracket holes); all pass on the restored plates. No test edits needed.
2. FIX 4 swept margins: T-140 reads results/probes/step8_sweep.json; the file is untracked and generated by the probe; keep it in the commit set.
3. results/probes/step8_parts.json, results/step8_ratings.json, results/p2_counts.json, parts_cache/step8/*.json, output/step8/*.step and docs/renders/step8.6/*.png are regenerated and uncommitted.
4. step8.6.5_designer_gate.md FIX 9 (ring ruling) closes as "annular plates, jigsaw and drill press" per Sean; the DN 63 (k) wording in the gameplan still says bar triangles.

## Gameplan lines to change

1. DN 63 (k) text (research/sean/gameplan.md line 244) still reads "drill ring and stabilizer ring redrawn as bolted saw-cut, drilled bar triangles ... (the annular plates of 8.6.3 to 8.6.5 are void)". The latest ruling (commit 67ec9ea "rings stay annular plates") reverses it; confirm the line was edited by the orchestrator.

Old
```
drill ring and stabilizer ring redrawn as bolted saw-cut, drilled bar triangles around the bore, per DN 62 (b) (the annular plates of 8.6.3 to 8.6.5 are void)
```
New
```
drill ring and stabilizer ring stay annular plates (OD 460 x 12, bore D260; OD 330 x 20, bore D200), cut with a jigsaw and drilled (Sean 2026-12-09); the bar-triangle redraw is void
```
