VERDICT: RETURN (1 item OPEN: pilot finding 4, the orientation/closed/signed-volume test row. The geometry itself is clean; the fix is one probe field and one test row.)

## Scope and method

Re-check of every BLOCK, FIX and NOTE in step8.75_topologist_review.md and the five pilot "PATTERN SIGNED WITH FIXES" items against the current tree (build 2026-12-11 00:50): parts_cache/step8 (34 FCStd), output/step8 (34 part STEP + jig_assembly.step/.FCStd), build_parts/pd_*.py, step8pd.py, common.py, results/probes/*.json, tests. Record of changes: step8.75_engineer_revision_geo.md, step8.75_engineer_consolidate2.md. Tags: MEASURED (run in this pass), DECLARED (read from the Engineer record, not re-run). Scripts and logs: D:/Unleashed Robotics/_scratch/cutjig/m875_w19_topologist/ (chk1.py parts_cache, chk2.py STEP files, chk3.py and chk4.py assembly pairs).

## Solid validity (MEASURED)

| Set | Result |
|---|---|
| parts_cache/step8, 34 FCStd | 99 PartDesign Bodies, every Body: isValid, 1 solid, 1 shell, isClosed, volume > 0, no Invalid or Error feature state, ParamsSha256 present, sha256(ParamsSlice) equals ParamsSha256; 0 Pad/Pocket/Hole with Reversed or Midplane set. The two proxy files (fastener_heads 76, fastener_heads_mov 96 heads) valid, 1 solid per head |
| output/step8, 34 part STEP | all read; 0 invalid, open or non-positive solids |
| output/step8/jig_assembly.step | 271 solids (271 labels), shape valid, 0 solids invalid, open, multi-shell or non-positive; total 31 674 960 mm3 (includes 3 motor_keepout and 6 parked alternate collets) |
| results/probes/step8_fcstd.json | 271 instances: xor ratio vs STEP 0 on all, 0 sketches with DoF other than 0, 0 invalid, 0 Bodies without params_sha, 0 features reversed, midplane or off the nominal half-space |
| Ledger results/step8_assembly_ledger.json | 271 instances, roles: 262 plain, 6 alternate, 3 keepout; partial false, missing 0 |
| Assembly overlap (results/probes/step8_assembly_overlap.json, ASM_OVERLAP_OK, 271 links, 379 bbox-hit pairs) | 5 pairs only, all named: collet_100p0/holder 20754.178, liftmotor_X/motor_keepout_X 84261.563 x3, washer/wingnut 1.327 |
| Sweep (SWEEP_OK) and overlap (OVERLAP_OK, 271 built, 2880 pairs) | sentinels green; the 6 sweep overlap rows are the named loadcell_carrier / loadcell_foot pairs |

## Review items

| Item | Verdict | Evidence |
|---|---|---|
| BLOCK-1 stand bolts 4..7 buried | CLOSED | `base.stand_node_bolts` cut to 4. Assembly STEP: head_stand_0..3 common volume with stand_receiver 0.0 (heads 471.24 mm3 each); head_stand_4..7 gone from fastener_heads (76 instances). MEASURED |
| FIX-1 washer / wingnut 1.327 | CLOSED | Measured 1.3274 mm3 in the assembly STEP. Named in tests/probes/assembly_overlap_rules.py with cause (flat pad box on round rim, nut.retention, pad_interference_r 0.1). Shortfall against nut.pad_overlap_min 2.0 is carried to 8.8 by the Manager; no topology consequence |
| FIX-2 top_guide sliver | CLOSED | top_guide_a/b/c smallest face 3.46 mm2, smallest edge 5.0 mm; 22/22/21 faces; volumes 201866.22, 201866.22, 206426.01 (match the record). MEASURED |
| FIX-3 tower CapInserts | CLOSED | Built as CapInsertsInboard depth 8.0 at s 255 plus CapInserts 12 at s 276 (DECLARED, bore-closure probe in the Engineer record, 36 of 36 points in material). Tower solid valid, XOR 0 vs STEP, smallest face 24.6 mm2, smallest edge 6.0 (MEASURED). The Engineer's 8.0 instead of 11.0 is accepted: depth 11 stays open to the slope |
| FIX-4 collet stacking | CLOSED | Assembly STEP: collet_100p0 at the seat (ymin -78.6), the six alternates at ymin -878.6 on the park row. Collet-collet pairs 0 in the overlap record; the only collet pair is collet_100p0/holder, named. MEASURED |
| FIX-5 motor_keepout | CLOSED | Ledger role keepout on 3 rows; the 3 liftmotor/motor_keepout pairs are named explained pairs. MEASURED |
| FIX-6 floating heads | CLOSED | `unseated_gap` in both heads JSON: 55 entries, seat_kind washer 46, envelope 9, open 0 (MEASURED). test_M8b fires on `open` (DECLARED) |
| FIX-7 head_tower_X_2 buried | CLOSED | 6 rod-nut proxies (X_2, X_3 at s 326, t +-15 per tower); common volume with tower_a/b/c 0.0 for all heads (MEASURED). The 43.507 mm3 with Quinn's frame_upper is a named placeholder pair (overlap_rules.py lines 46-47); frame_upper is not in the assembly STEP |
| NOTE-1 threads | CLOSED | Cosmetic holes kept; no change needed |
| NOTE-2 placement | CLOSED | Five poses resolve, 271 of 271 links (Engineer rebuild, ledger partial false) |
| NOTE-3 seating, c column and 90 degree link | CLOSED | distToShape at start: cleat_block_c/descent_arm_c, bottom_bracket_c/stabilizer_ring, drill_ring/top_bracket_c, link_socket_90_bot/stabilizer_ring, roller_carrier_a/stabilizer_ring all 0.0; column_a, _b, _c to foot_saddle 0.3 on all three (declared fit gap). The a/b/c split reported in the review does not exist (the area-0 reading was edge or point contact) |

## Pilot items (PATTERN SIGNED WITH FIXES)

| Pilot finding | Verdict | Evidence |
|---|---|---|
| 1 FP-9 symmetric difference row, xor <= 1e-5 per instance | CLOSED | tests/test_step8_fcstd_parity.py FP-9 (xor, centre of mass, bbox minimum; missing STEP instance fails). Probe: 271 of 271 instances xor 0. Controls for reversed pad, rotated body, flipped notch, deleted hole, shifted sketch are in the file header |
| 2 preflight xor, no `startswith` | CLOSED | common.preflight_check: xor, centre of mass, bbox minimum, exact feature names (step8pd.py header lines 10-12; F7 tests in test_freecad_finder.py) |
| 3 wrong-sign state unrepresentable | CLOSED | `reverse` argument removed from pad/pocket/hole (no `reverse` in step8pd.py or any pd_*.py); `direction_problems` raises before save; FP-10 row; 0 features reversed or off-side in 271 instances (MEASURED) |
| 4 orientation row: isClosed, signed volume > 0, faces_normal_wrong == 0 | OPEN | The state holds: all 99 Bodies and 271 assembly solids are closed, 1 shell, volume > 0 (MEASURED above), and xor 0 against the STEP catches a flipped solid. No test row reads it: `isClosed`, signed volume and a normal check appear in neither tests/test_step8_fcstd_parity.py nor tests/probes/probe_step8_fcstd.py (FP-10 was reused for feature direction; FP-7 reads isValid and the solid count only). Exact fix: in probe_step8_fcstd.py add per instance `closed` (`shape.isClosed()`), `shells` (len(shape.Shells)), `volume_positive` (shape.Volume > 0) and `faces_normal_wrong` (the pilot probe's normalAt test, p +- 0.01 n, one sample per face, count of faces whose outside point lies inside); in the parity test add row FP-13 `closed and shells == 1 and volume_positive and faces_normal_wrong == 0` with a control (a Body with one reversed face, or an open shell) that fires. Then rerun the probe |
| 5 params sha, RefVolume, RefCog, three causes | CLOSED | ParamsSha256, ParamsSlice, RefVolume, RefCog, RefMin written on every Body (99 of 99 carry the sha, 99 of 99 sha match, MEASURED); preflight reports params changed / FCStd edited / both (test file header, step8pd.py line 11) |
| 6-9 notes (topology census +-12 faces, index-bound links, DoF, stale probe row) | CLOSED | FP-12 (named axis) and FP-11 (DoF 0 after solve, 0 non-zero in 271) are in the parity test; DoF is now 0 on every sketch |

## Notes

1. The b1a record states `direction_problems` is exact for identity Body.Placement and for Bodies turned only about z with vertical normals; a Body with a tilted sketch normal and a non-identity Placement is outside it. No current part is in that class (xor 0 vs STEP on all 271 instances covers it); keep the limit in mind for Step 9 parts.
2. The sweep and overlap probes read Quinn's frame_upper from the Quinn STEPs; jig_assembly.step holds no frame_upper, so the two 43.5 mm3 rod-nut/frame pairs cannot be re-measured from the assembly STEP. Named placeholder pairs; no action.
3. Washer/wingnut pad overlap 1.327 against designed 2.40 is the Manager's carried 8.8 item, not re-opened here.
4. The loadcell_carrier / loadcell_foot 14695.761 mm3 pair is the intended fill of Quinn's foot box (overlap_rules.py line 83-88).
