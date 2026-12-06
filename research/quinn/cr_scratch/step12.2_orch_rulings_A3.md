# Step 12.2 orchestrator rulings A3 (2026-12-05), on the cross-review and visual gate

Sources: `step12.2_cross_review.md` (SIGNED WITH EDITS), `step12.2_visual_gate.md` (PASS WITH FIXES). All edits accepted.

## Test-plan rulings (The Software Engineer codes them in `test_sketch3d.py` and the plan as Amendment A3)
A3-1 Pose scope: an id is present at a pose if any of its usable rows applies at that pose; its geometry at that pose comes from the first row in order S4, S3, S6, S2, S1 that is usable and applies there. Fixes `core_750` (S1 draws it at load, start and capture_end).
A3-2 Not modelled, added to EXCLUDE: `core_100`, `carrier` (S4 figure-only parts); `flange_bolts`, `nut_screws_a/b/c` (fasteners, rule 4); `race` (balls, rule 4).
A3-3 Top-stop classes: rows and neighbour entries flagged `stop_overtravel` in S6 govern at top_stop; park entries are not carried to top_stop. nut_housing/stop_sleeve: G 5 at park, C at top_stop.
A3-4 Build-artefact tag by nesting is valid only when the outer solid is a stand-in with no bore that the real part has; otherwise the overlap is tagged geometry.
A3-5 back_cap/drill_tube C open 0.100 is the designed socket clearance ((152.60 - 152.40)/2); S2 declares C, S1/S3/S6 declare G 0. Tag `view_disagreement`, listed in the per-view disagreement table, not counted as a geometry finding.

## Build fixes (The Engineer)
B1 Hangers: cylinder Ø48.3 between the spec `ends` points (inclined strut), replacing the vertical plate.
B2 Receiver z placement +100 (on its floor; model includes the spigot); collet from the Kd1 clamped file to match the holder's Kd1 position.
B3 Apply A3-1 to A3-5 in the build.
B4 Designer fixes I1 to I5 and S1 to S5 in `step12.2_visual_gate.md` (azimuth -40, colours visible, screw labels, clash markers; section label size, hatching, view direction).
B5 Re-check washer/wingnut 0.17 mm seat overlap after B2.
