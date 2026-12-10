DONE

# Step 8.75 tooling W5 (SE)

## Red (before the fix)
Command: `STEP8_FCSTD_CTRL=<scratch>/ctrl pytest tests/test_step8_fcstd_parity.py -k "control_column or control_threaded"`
Result: `2 failed, 1 passed, 2495 deselected`.
- test_control_column_azimuth_yz_pad_correct_side_passes_FP10: FP-10 "changed solid is not on the nominal side of its sketch plane (along -29.16 to -3.12)" on a correct Pad (Body Rz(37), YZ sketch).
- test_control_threaded_part_json_bbox_equals_optimal_bbox: JSON bbox [90, -8.66, 0, 105, 8.66, 10] vs optimal [95, -5, 0, 105, 5, 10] (diff 5.0).
- test_control_column_azimuth_yz_reversed_pad_fires_FP10: passed (the planted Reversed Pad also fires on the old code).

## Fix
A. `step8pd.direction_problems` and `probe_step8_fcstd.feature_rec` now take the feature and base shapes to the jig frame (Shape.Placement, then Body.Placement) before the half-space test. b2a `direction_problems_global` / `install()` folded in and removed.
B. `step8lib.export_part` writes `optimalBoundingBox(False, False)`.

## Green
- Controls: `pytest ... -k control` = 34 passed.
- Probe: `freecadcmd tests/probes/probe_step8_fcstd.py` -> results/probes/step8_fcstd.json (34 parts, 22 with FCStd).
- Whole file `pytest tests/test_step8_fcstd_parity.py`: 557 passed, 1941 failed. All 1941 are the 12 parts with no FCStd yet (FP-1/FP-2 per part, FP-3..7, 9..12 per instance, 213 instances x 9 rows): anchor_block, collet, column, fastener_heads, fastener_heads_mov, liftmotor, loadcell_carrier, motor_keepout, rail, tie_segment, top_guide, tower. No failure on any of the 22 converted parts.
- FP-10 green on cleat_block a/b/c and loadcell_seat a/b/c (Body.Placement = azimuth). FP-6 green on stand_receiver (zmax 277.55) and wingnut (zmin 246.139).
- foot_saddle, top_bracket, bottom_bracket: XOR ratio 0.0 against the STEP for all 9 Bodies; every Pad/Pocket/Hole Reversed False, half_space_ok True.

## JSON bbox regeneration
Scan of all 34 STEP files against the JSON: only stand_receiver (zmax 281.15 -> 277.55) and wingnut (zmin 241.95 -> 246.139) change; all others differ <= 5e-4 (3-decimal rounding). Regenerated through `step8_build.py` into a scratch STEP8_OUT_DEV, volumes identical (dvol 0.0), `instances` merged into the two records. STEP files not touched: sha256 stand_receiver 975991ee263fb04b, wingnut 52a1db02525cf10e, identical before and after. jackscrew, loadcell_carrier, anchor_block records and STEP untouched.

## Stale `features` text (generator fixed, JSON regenerated through the scratch build, features merged)
loadcell_box (stand.py: 80 x 40 x 50, y -280, from params); drill_ring (ring.py: link bolts D5.8, M5 clearance plain holes); stabilizer_ring (stabilizer.py: D5.8); top_bracket (ring_brackets.py: flange s 243 to 253); stand_receiver and wingnut (step8_build.py: thread text, BSpline stud-subtract). bottom_bracket and roller_carrier regenerated identical.

## Pattern moves (STEP8_PD_REBUILD=1, logs `_scratch/cutjig/m875_w5_tooling/logs`, `logs2`)
foot_saddle, top_bracket, bottom_bracket: Body.Placement = column azimuth, offsets in the sketch AttachmentOffset (foot_saddle uses column centre (R, 0), bar spin = bar azimuth less column azimuth). Preflight "match, xor 0.00e+00" on all 9 Bodies; STEP8_PD_OK each. Dry builds into a scratch STEP8_PD_DIR of wingnut, cleat_block, loadcell_seat, descent_arm after the helper folding: STEP8_PD_OK each (real FCStd of those four not rewritten).

## Helpers
Folded into `step8pd.py`: jig-frame `direction_problems` (b2a), `PartBuild.polar` (b1a polar_pattern + b5a polar; axis_sketch optional). Removed: ext_b4.col_sketch (unused after the move), ext_b2a install/direction_problems_global, ext_b1a polar_pattern, ext_b5a polar. Single-use helpers left: b1a off_vertical, b2a off_flip_x, b4 lobed_outline/circles/rect, b5a frame/radial_frame/sketch_at.

## Files changed
build_parts/step8pd.py, step8lib.py, step8pd_ext_b1a/b2a/b4/b5a.py, pd_foot_saddle.py, pd_top_bracket.py, pd_bottom_bracket.py, pd_wingnut.py, pd_cleat_block.py, pd_descent_arm.py, pd_loadcell_seat.py, pd_descent_post.py, stand.py, ring.py, stabilizer.py, ring_brackets.py, step8_build.py; tests/probes/probe_step8_fcstd.py, make_step8_fcstd_controls.py; tests/test_step8_fcstd_parity.py; parts_cache/step8/{drill_ring,loadcell_box,stabilizer_ring,stand_receiver,top_bracket,wingnut}.json, {foot_saddle,top_bracket,bottom_bracket}.FCStd; results/probes/step8_fcstd.json.

## Left red
- tests/test_step8_parts.py::test_W3_envelope_within_layout[loadcell_carrier] (z 1088.99 to 1141.99 vs envelope 1093.99 to 1146.99): loadcell_carrier is being moved by the params editor; not touched.
- FP rows of the 12 unconverted parts (listed above).
