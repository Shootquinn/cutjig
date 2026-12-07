# Step 12.4 Manager close (with the Step 12.3 close)

Date 2026-12-07. HEAD 1c29eb8. Paths below are relative to `research/quinn/`.

## 1. Suite

| Run | Result | Time |
|---|---|---|
| `python -m pytest research/quinn/sketch3d/test_sketch3d.py -q` | 1 failed, 76 passed | 5.72 s |
| `python -m pytest -q` (repo root) | 55 failed, 694 passed | 212.5 s |
| `run_all.sh` (not re-run; log `cr_scratch/step12.4_build/run_all.log`) | run 7 05:20:47 and run 8 (report_render) 05:22:12, `RUN_ALL COMPLETE FAIL=0` | |

Every failure:

| Tests | Count | Cause | Class |
|---|---|---|---|
| `test_t1247_frame_stiffness` | 1 | no human ACCEPTED line under `## Requirement and acceptance` in `cr_scratch/step12.4_engineer_layout.md` | expected; gate item 1 |
| `tests/test_assembly.py` | 19 | Step 7 MISSING / ABSENT parts | known since Step 7 |
| `tests/test_exports.py` | 30 | Step 7 MISSING STEP exports (31 at the 12.3 6b run) | known since Step 7 |
| `test_P10_working_stroke_per_core_class` | 1 | `upper.park_z` 959.84 against 965 (Design Notes 23 park) | known |
| `test_P22_live_files_have_no_banned_language`, `test_P22_control_planted_iso_string_fires` | 2 | 56 "finger" hits in `docs/sketches/` (commit 7cc1821, 2026-12-05) | known |
| `test_common_guard_shifted_partner...` | 1 | stale probe timestamp | known |
| `test_T7_holding_torque_prediction_record...` | 1 | ABSENT FEATURE `common.holding_torque` | known |

The 12.3 6b run had 54 failures. Now 55: +1 `test_t1247` (new in 12.4, expected red), -1 in `test_exports.py`. None of the 54 non-12.4 failures reads a 12.4 file.

## 2. Detail 12.4 Done line (gameplan.md:412)

| Clause | Evidence | Status |
|---|---|---|
| R2-1 rails on the inboard face | cross-review L1 (`step12.4_cross_review.md`:9): rails s 245 to 260 = R - 45 to R - 30, every pose; visual gate rubric row 1 | met |
| R2-2 brackets on both rings | `top_bracket_x`, `bottom_bracket_x` in the build; 600 drop brackets in DELETE (T2, 20 ids) | met |
| R2-3 printed, each box <= 300 | L4 (:12): top 119.4 x 42.0 x 80.4, bottom 107.0 x 119.4 x 295.7, gussets 130 x 50 x 100, wedges 100 x 86.6 x 60 and 173.2 x 50 x 60 | met (bottom 4.3 under) |
| R2-4 stroke salvaged | `step12.4_engineer_layout.md`:83 travel 625.00, capture 500.00 (human cap 500 at 3g); L2 closed form 625.00 | reported; 650 target short by 25, set by the human's capture cap |
| R2-5 screws inboard of rails | layout :21 to :29 gaps 33 / 15 / 12; T4 (:45) no side-face fallback | met |
| R2-6 change made and listed | `frame_upper.radius` 274 -> 290, tie ring r_out 326; 63 Sean-owned keys, layout `## Sean-owned changes` :229 | met |
| Both stiffness paths reported and accepted | build :59 to :60: ring 0.1738 / 0.1535 low, stabilizer 0.2504 / 0.2092 low, req 0.143. Human ruling 2026-12-07: stiffness closed, L6 cancelled | reported; acceptance line not written (gate item 1) |
| Rebuild passes, controls fire | run_all.log 05:20:47 FAIL=0 (keys_read exit 2 as designed, four controls); sketch3d 76 pass | met |
| Loftsman and Topologist sign one cross-review | Topologist SIGN WITH EDITS (:48). Loftsman: L1 to L5 sign with three edits (:36); WITHHOLD rests on L6 only, cancelled by the human | met under the ruling; L3, L4, L5, T1, T3, T5 landed (build :139 to :146) |
| Designer visual gate PASS | PASS WITH FIXES Y1 to Y9 (`step12.4_visual_gate.md`:54); all nine landed in 6b (build :147 to :155). Spot check of the PNGs: `cutaway_bottom_bracket_c.png` shows walls 12 and diaphragms at s 163, 192.5, 222 (Y1); `plan_base.png` shows outlined, labelled wedges, the magenta stand node pad and the R 290 dimension (Y3, Y5) | met on the 12.2 precedent (fixes landed, no re-gate) |
| One FreeCAD model | `sketch3d/out/jig3d_start.FCStd` committed 106f8a8, 200 solids; `make_docx.js`:121 names it the only delivery | met |
| Manager close | this file | met |

**Step 12.4: CLOSE**, on the human writing the stiffness acceptance (gate item 1). No other gap.

## 3. Detail 12.3 Done line (gameplan.md:378)

| Clause | Evidence | Status |
|---|---|---|
| Base plate and guards gone, effects listed, seat option B | `step12.3_engineer_build.md`:47; controls `restore_base_plate`, `restore_gear_guard` | met |
| R1 rail stabilizer at final dimensions, 600 stroke, clearance and link checks | build :18 to :40; nut_clear min 21.03 (:155) | met; geometry superseded by 12.4 R2 |
| Human accepted stiffness and drift | `step12.3_hanger_design.md`:184 ACCEPTED 0.3686 / 0.1520 N/um, drift 658 um | met |
| Rebuild green, controls fire | 52 pass, ten controls (build :83 to :85, :162) | met |
| Cross-review signed | Loftsman SIGN WITH EDITS (6), Topologist SIGN WITH EDITS (9); landed in 6b (042f715) | met |
| Designer visual gate | r1 PASS WITH FIXES F1 to F8, r2 PASS WITH FIXES X1 to X4; all landed (build :170 to :183) | met |
| Seat-leg open item | moot: seat steel deleted, Design Notes 28 | closed |
| Manager close | this file | met |

**Step 12.3: CLOSE.** Its handoff items pass to the 12.4 handoff. `Step12.3_3D_Handoff.docx` and the 12.2/12.3 clash reports are superseded by `Step12.4_3D_Handoff.docx` and `sketch3d/clash_report.md` (Step 12.4).

## 4. Readiness for Sean

**READY** after gate item 1. Package: `sketch3d/Step12.4_3D_Handoff.docx` and `sketch3d/out/jig3d_start.FCStd`.

Open items the handoff carries (all in the DOCX or `clash_report.md`):

| Item | Number | Owner |
|---|---|---|
| Receiver placeholder overlaps the base (G2, G4 to G9) | base_member_c 60825, obtuse wedges 29906 each, members a/b 27461 each, acute wedges 2698 each (mm3); receiver z_S 48 to 68 into the 60-high base top | Sean: re-seat receiver and collet on the stand node pad (Design Notes 28) |
| Ring at the rails | stand-in ring cylinder overlaps the upper rails (B25 to B27); ring r 230 at the rail azimuths gives 15 to the rail face s 245; ring outer edge at the three rail azimuths must stay within r 235 (g_min 10) | Sean (ring section, S1/S6) |
| Ring link holes | D9 clearance -> M8 tapped blind from the underside (12.3 L5) | Sean |
| Load-cell box | lost its seat; no member under it, 25 from foot plate c | Sean |
| 63 Sean-owned keys | layout :229 table and DOCX | Sean |
| G1, G11, G12 (S3 flange pocket, washer 0.172, holder/receiver 0.125 vs 0.2) | unchanged from 12.2 | Sean |
| Hardware count from the model | 6 HGR15 rail runs (4 kit rails), 9 HGH15CA blocks (8 kit blocks) | Quinn, BOM fact |
| Stiffness | closed by human ruling 2026-12-07; figures not rerun for the floor pads or plywood | none |

## 5. Gate items for the human

1. Frame stiffness. You closed it on 2026-12-07. Say "accepted" and the orchestrator writes it on the record: the ring path holds 0.174 N/um (0.154 at the pessimistic end), the stabilizer path 0.250 (0.209); the requirement is 0.143. Both measured at the top-stop pose with a 100 N side load, jig standing free on the floor.
2. Send to Sean: the 12.4 handoff DOCX and the one FreeCAD file (start pose). His main job from it: re-seat the receiver and collet on the stand node, and keep the drill ring inside radius 235 where it passes the three rails.

## 6. Process (Plan-Do-Check-Act)

Common cause, twice: T3D-4 pinned absolute heights. Option B (-12) broke it in 12.3, the plywood and pads (+21.05) broke it in 12.4. The fix in 1c29eb8 reads the rise from keys. The system fix is the rule: no height test pins a number a base key can move.

Common cause: Amendments G3 and the 1c29eb8 echo fix carry the builder's signature (`step12.4_test_plan.md`:81, :90, "Software Engineer review pending"). The Software Engineer reviews every amendment before the build that depends on it.

Special causes, three, all late requirements from the floor boundary: free-standing (mid-build), plywood (mid-6b), L6 cancelled (mid-6b). Each was absorbed by redirecting the running agent; none cost a rerun of stiffness. The 12.4 open stated no support condition. Opens state the floor boundary condition as a DECLARED line.

Visual-gate fixes landed without a Designer re-gate in 12.4 (12.3 had r2). Spot check above found Y1, Y3, Y5 in place.

Word count excluding tables (`grep -v "^|" | wc -w`, before this line): 394.
