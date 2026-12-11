VERDICT: P-5 CLOSED; pose renders CLOSED (five PNGs written and viewed). No new finding that stops the build.

# Step 8.75 Engineer: evidence close (w19), 2026-12-11

## 1. P-5: results/step8_gate_evidence.json

Now 78 rows (69 old, 9 new). Old rows and fields are unchanged. 28 old rows (the union of the 21 NOT FOUND and the 21 DIFFERS rows; 14 are both) carry four new fields: `status_8_75` (FOUND, SUPERSEDED or UNVERIFIABLE), `current_value`, `current_file`, `current_note`. Values read from the repo on 2026-12-11. Script: D:/Unleashed Robotics/_scratch/cutjig/tmp/w19_evidence.py.

| Status | Rows |
|---|---|
| FOUND (1) | N-08 (drill ring plate 12, base r 230, bore D260 in parts_cache/step8/drill_ring.json) |
| SUPERSEDED (17) | R-02 (31 built parts), R-04 (37 of 73 = 50.7 %; 10 of 24 types = 41.7 %), R-06 (114.17 h), R-07 (hands day 23, printer day 15), P-04 (296.9 h), P-05 (242.0 h), T-04 and T-05 (descent_cleat_joint 2.312), T-08 (column_foot 2.072), T-09 (link_pvc_buckling 3.239), B-02, B-03, B-04 (271 instances), B-05 (595 pairs), B-08 (pad pair 10.109 at dz -500 holds; arm plate alone 34.711), B-13 (DECLARED 142, ASSUMED 399, VERIFIED 39, DERIVED 210, total 790) |
| UNVERIFIABLE (10) | R-10 (one-piece arm retired, row gone), N-05 (50.3 N/mm beam model not stored), N-06 (t_joint 17.0 h group removed), X-01 and X-02 (commit ids, no git), X-03 (mutation output stayed in D: scratch), Z-01 to Z-05 (planted false controls: no repo file carries them, which is the intended result) |

New rows, all FOUND in the repo except C-09:

| Row | Claim | Repo value |
|---|---|---|
| C-01 | 271 links | 271 App::Link in jig_assembly.FCStd Document.xml; 271 ledger instances |
| C-02 | 34 FCStd | 34 files in parts_cache/step8 |
| C-03 | print 296.9 h | step8_print_time.json total_machine_h 296.9 |
| C-04 | hands 114.2 h | basement_hours.md grand total 114.17 |
| C-05 | plan 154 rows | plan_lint: rows 154 problems 0 |
| C-06 | release_check 0 failures | run at this pass: 0 failures in 0 of 7 families, 31 built parts |
| C-07 | T-nuts 104 | bom.md lines 77 and 135 |
| C-08 | stand bolt SF 1.984 | step8_ratings.json stand_bolt_tipping.sf 1.984 (load 1030.5 N, capacity 2045.0 N) |
| C-09 | "5183 passed in 354.43s" | log D:/Unleashed Robotics/_scratch/cutjig/tmp/gate_merged.txt, mtime 2026-12-11 00:56, sha256 6611456ceab62f5d2361fe2a7b7213098280e81b856b41c166b3bf7669d105bc, last line `5183 passed in 354.43s (0:05:54)`. Status copied-from-log; the log stays on D: |

## 2. Renders: docs/renders/step8.75/

Script: build_parts/step875_render.py (freecadcmd; opens a copy of output/step8/jig_assembly.FCStd and of parts_cache/step8 in D:/Unleashed Robotics/_scratch/cutjig/tmp/w19r; selects each pose through the Poses sheet; tessellates at 2.0 mm; matplotlib Agg raster). Files: pose_load.png, pose_start.png, pose_capture_end.png, pose_park.png, pose_top_stop.png. Three-quarter view from +x, -y, above (az 35, el 27), orthographic, same framing for all five, 271 links, colours by part group with legend, the seven collets, holder, washer and wing nut lie loose beside the stand (they are fixed instances in the ledger). I opened the PNGs (start, capture_end, top_stop viewed at full size, load and park written by the same run): the ring, stabilizer, brackets and links move between poses; frame, rails, towers, descent arms and anchor blocks stay.

Drill-ring underside z (ring link bounding box ZMin), against the ledger (start z 1744.39 + pose dz):

| Pose | Assembly z (mm) | Ledger (mm) | Diff |
|---|---|---|---|
| load | 1869.390 | 1869.390 | 0.000 |
| start | 1744.390 | 1744.390 | 0.000 |
| capture_end | 1244.390 | 1244.390 | 0.000 |
| park | 1874.550 | 1874.550 | 0.000 |
| top_stop | 1879.550 | 1879.550 | 0.000 |

## Notes

1. release/bom.md and release/basement_hours.md (mtime 01:19) are newer than the gate log (00:56); the values above match their current text. A re-run of the `test_release_*` part of the gate would tie the 5183 line to the final release text.
2. DN 63 (w) and the gate list quote stand tipping SF 1.88; step8_ratings.json computes 1.984 (the exception covers 1.88 and above).
3. jig_test_plan.md rows B-14 and F-15 say "69 entries"; the file now has 78.
4. Planted controls Z-01 to Z-05 stay in the file with status NOT FOUND, as the zero control; `status_8_75` reads UNVERIFIABLE for them.
5. Fixed collets in the ledger have no pose logic, so the loose collets are identical in all five renders.
