# Top tie ring on the guide caps: build Engineer record (2026-12-13)

Spec: `research/quinn/cr_scratch/top_tie_alt/study.md` section 3, M8 rod spacer option, Quinn approval 2026-12-13. Builder `build_parts/pd_top_tie.py`. Probe `tests/probes/probe_top_tie.py`. Renders `tests/probes/render_top_tie_gui.FCMacro`. Tags: MEASURED, DERIVED, DECLARED.

## Corrections to the brief

1. `research/quinn/gameplan.md` has no "TOP TIE AT GUIDE CAPS" text: not on line 19 and not anywhere else in the file. The only top tie item is entry E (line 529, pd_top_ring). The study and the approval are the spec here.
2. `tests/test_topend.py` has no top_ring reference (grep `top_ring|TOP_RING|pd_top`: no hits). The references that need routing are listed under Routing below.
3. The rods sit at s 326 (r 326.3), outboard of the study's R_OUT 300 band, so the plate cannot reach them as a plain band. Each cap piece gets a plan bump over its tower (s 280 to 355, t +-42, DECLARED): spacer 28 + gap 8 + rib 6. The rib inner face is 8 from the spacer, so the r 5 rib blend at the plate underside stays 3 off it.
4. Rod lengthening is +75, not the study's "about 62" (DERIVED). Rod bottom z_S 1601.05 (column top 1621.05 less 20 tapped; tower.rod M8 x 300 tops at 1901.05). New top: plate top 1964.71 + ISO 7093 washer 2.0 + ISO 4032 nut 6.8 + 2.5 protrusion = 1976.0. Length 374.95, so 375.
5. The laps are stacked, as in pd_top_ring. The cap pieces sit on the caps (z 1949.71 to 1964.71) and the bridges sit 15 higher (1964.71 to 1979.71), resting on the cap-piece ends. With half-laps the captive nut pocket (5.5) would leave 2.0 of PLA in a 7.5 half. Bridge ribs stop 6 (arc at r 300) short of the cap-piece end face so the r 5 rib-end blend stays off the cap piece.
6. Lap bolts move from pd_top_ring's 303 / 330 to r 245 / 280 because the band is now 230 to 300. Each is M6 x 35 + washer, since the 30 stack (15 + 15) leaves M6 x 30 with 3.6 in the nut (DERIVED).
7. Cap bolts are M6 x 70 + ISO 7089 washer. The washer goes under the head on PLA. The tip lands at 1896.31, leaving 6.2 engaged in the s 255 inserts, whose bore bottom is at 1894.5. Without the washer the engagement is 7.8. M6 x 75 would bottom out in the s 255 bores (DERIVED).
8. The FBD calls for no gussets (record `fbd` field):
   - Tie loads act in the ring plane, and the 15 x 40 band takes the U offset as in-plane bending.
   - The spacer is a compression block under the rod preload.
9. 3D edge breaks had two failures before the fixes:
   - The vertical edges at the piece end faces refused r 1 and the 0.8 chamfer one at a time and as one feature (builds 1 and 2; MEASURED, `top_tie_build/sharp.txt` from build 2). The fix is a r 1 plan round on the plate end-face corners (PLAN_BREAK) and r 2.5 plan rounds on the free bridge rib ends (RIB_END_ROUND).
   - The spacer's loop-by-loop breaks stranded the 4 verticals (build 1). The break planner now tries every free edge in one feature first.
   - Build 3: every fillet feature landed whole at r 1 / r 5, with no chamfer fallback and 0 sharp edges.

## Runs

| Run | PID | Log | Expected finish | Result |
|---|---|---|---|---|
| dry, no fillets, no save | fg | `top_tie_build/logs/dry_nofillet.log` | 1 min | TOP_TIE_DRY_OK, all 9 valid single solids |
| build 1, 03:30 | 41316 | `top_tie_build/logs/build1.log` | about 04:00 (pd_top_ring took 10 to 15 min per design) | TOP_TIE_BUILD_OK in 2 min; sharp: cap 4, bridge 6, spacer 4 (correction 9) |
| build 2, 03:32 | 27968 | `top_tie_build/logs/build2.log` | 03:35 | TOP_TIE_BUILD_OK; spacer clean, cap 4 and bridge 6 end verticals refused |
| build 3, 03:36 | 36464 | `top_tie_build/logs/build3.log` | 03:39 | STEP8_PD_OK x 3, TOP_TIE_BUILD_OK; 0 sharp in all designs. Final. |
| probe, 03:38 | 39940 | `top_tie_build/logs/probe1.log` | about 04:00 (pd_top_ring probe 1135 s) | PENDING |
| GUI renders | | `output/step8/renders/top_tie/render_log.txt` | after the probe (uses its check STEP) | PENDING |

(Paths under `research/quinn/cr_scratch/`.)
