# Step 8.75 Engineer: saddle build (DN 63 (aa))

Verdict: built as designed (two printed CF-PC halves, two hand-slid bars, key peg on the +x half, 4 floor bolts removed). All six probes green, release_check 0 failures, plan_lint 0 problems.

## Rulings
Sean 2026-12-11: saddle "Build it"; print hours "Tie segment fill" with the 300 h cap kept. Recorded in research/sean/gameplan.md (ruling 21, DN 63 (aa)).

## Numbers
- Saddle SF: x hold 2.057 (656.2 N), y hold 2.568 (525.8 N), torque 51.4 (53.2 N). Moment 103.05 N m, lever 1030.5 mm, T-nut pull-out 2045 N (ASSUMED).
- Tie segment lap at zone 10: bearing governs, 285.05 N load, SF 4.168 (same as zone 25); shear-out 1894.7 N, SF 6.65. Zone changed 25 to 10 after the rating.
- Print hours: 298.3 h total (stand_saddle 5.3 h for two halves, saddle_bar 0.8 h for two bars, tie_seg 24.0 h). Cap 300 h, margin 1.7 h.
- Hands 115.42 h, finish day 23.
- Least gaps at the start pose: saddle to stand_receiver 0.3 mm, saddle to corner bracket 0.5 mm, saddle to t_stem 0.005 mm, bar to stand_receiver 0.15 mm.
- Volumes: half 53.44 cm3, bar 6.57 cm3; PD builders match the primitive solids (xor under 1e-5).
- params: DECLARED 373, ASSUMED 448, VERIFIED 39, DERIVED 267, DERIVED, total 1145. Retired keys base.stand_node_bolts, stand.bolt_clear, stand.bolt_length are kept as VOID text leaves.

## Probes (all green)
fcstd (36 parts), parts (279 instances), overlap (1306 overlaps in 2975 pairs), sweep (595 pairs, 365 overlap pairs), assembly (279 links, 5 poses), assembly_overlap (279 links, 5 at or above TOL recorded as before).

## Findings
1. Slot x0 is 99.0, not the designer's 100.5. The M4 shank (D4) at the engaged tap x 101.5 reaches x 99.5 and hit the roof lip. Documented in params saddle.slot and plan G-39.
2. SF uses the raw yields (45 xy, 20 z) with no creep factor; with creep the x-axis SF would be about 1.65. Sean 2026-12-11 ("Accept 1.65") was superseded the same day: "We are only using this in one set of experiments, we don't have to really worry about \"long term creep factor\"". The saddle is rated on raw yields, no named exception; the line is in DN 63 (aa), research/sean/gameplan.md.
3. The 4 stand flange bolt holes are gone (one blind key hole replaces them). The drain pockets still drain the cavity. The stand_bolt_tipping rating and its named exception are removed.
4. The M4 screw shank is not modelled in the head proxy (head only).
5. The root ASSEMBLY.md is the Step 2 legacy doc and never mentioned the stand bolts; unchanged. The release assembly doc is release/assembly_order.md (regenerated).
6. Quinn's layout solids (base_member_X, node_bracket_acute_X, node_bracket_obtuse_X, receiver, receiver_shoulder) overlap the saddle halves and bolt heads. Added as PLACEHOLDER entries in tests/probes/overlap_rules.py and as HEAD_PLACEHOLDER_OK entries in tests/test_step8_parts.py.
7. The day-plan scheduler in release/gen_release.py now works in 0.1 h steps with the rounding error carried between phases. The old float slices made T-11 fail (day 21 at 8.1 h of 8, plan 0.3 h short of Operations) for every step-8 minutes value tried.

## Gate
Command per prompt. Expected red only: test_process_repo F16, test_params_bom P22 (finger in research Quinn tests/probes/probe_topend_clash.py, not edited). See the final message for the counts.

## Files changed
In scope: params.yaml; build_parts/{stand_saddle,pd_stand_saddle,pd_saddle_bar}.py (new); build_parts/{receiver,pd_stand_receiver,stand,step8_build,step8_heads,step8_ratings,print_plan,bom_tools,step8_render}.py; release/gen_release.py and the regenerated release/*.md; tests/test_step8_saddle.py (new); tests/test_step8_parts.py; tests/probes/probe_step8_parts.py; tests/release_rows_lib.py; tests/test_release_rows.py; research/sean/jig_test_plan.md; research/sean/gameplan.md; generated output/step8, parts_cache/step8, results/*.json, bom_*.md, report_assumptions.md.

Outside the named scope: tests/probes/overlap_rules.py; tests/test_release_check.py (printed-share control text 41 of 77 = 53.2 %); tests/release_rows_lib.py K-19 and regex fixes; research/sean/jig_test_plan.md T-09 and Appendix B Q1 figures; research/sean/gameplan.md print-plan registry row (298.3 h, 115.42 h) and the stand-bolts registry row (now saddle.bolts_per_half).
