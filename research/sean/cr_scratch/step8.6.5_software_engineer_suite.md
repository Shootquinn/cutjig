# Corrections to the brief

- Item 3 (W4 zone s 120 to 152 covers 125 to 145) needed no zone edit. The zone is Quinn's bottom_bracket box grown by 5 (MEASURED, W4 passes with 6 holes at s 125 / 135 / 145). What the brief meant by "apply" is done as position checks (T-131).
- Item 8 "frozen 5.16 park constants": the only copied constant in the step 8 suite was `QUINN_PARK_Z` 947.84, now read from research/quinn/sketch3d/proposed_overlay_12.3.yaml. The `953.0` and `630.16` in tests/test_params_bom.py (ICD_FROZEN, CHANGED) are the DN 63 (h) freeze pins, not stale copies; I left them. A freeze is a literal by design, and `test_P18_start_z_and_park_arithmetic` already ties them to the install rule.
- The brief said the Engineer's B3 block "4 M8 through-bolts"; params `descent.cleat_bolts` is still [2, 9.0, 9.0] (MEASURED, params.yaml). The new B3 test reads it and is red on the count until the Engineer writes 4.
- The probe is stale against the build. results/probes/step8_parts.json is 2026-12-08 23:47; the Engineer's rebuilt STEP files are 00:56. The stub gate then reads "MISSING probe older than <part>.step" for every rebuilt part. This is the cause of the second run below, not a suite defect.
- The five probe poses cannot see the bridge-arc worst case. The review close (section 5) puts the arc 2 / hood gap at 10.0 mm at dz -210; the probe measures load, start, capture_end, park and top_stop only (dz 125, 0, -500, 125 + park_dz, 130 + park_dz). T2c passes on the old arcs (MEASURED 146 mm at start) and will pass on a bridge arc that is fine at the five poses and touches at -210. See "Open".

All numbers below are MEASURED unless tagged.

# 1 Items closed (8.6.4 close section 8, items 1 to 8)

| Item | Closed by | Where |
|---|---|---|
| 1 pose table | `POSE_DZ_Q` (Quinn 125 / 130, probe asserts) and `pose_dz(p)`: park = 125 + park_dz, top_stop = 130 + park_dz, park_dz = params upper.park_z less Quinn's value. R2, O3 and the R4 control use it; probe `bdz` uses it | T-130 |
| 2 hole counts | bottom bracket and stabilizer ring 6 per foot (`len(BOT_FOOT_ST)`, positions from the 8.6.4 close, DECLARED); tower rods `TOWER_RODS = 2` (params `tower.rod` text: two M8 rods; the key carries diameters only); tower skirt bolts read `tower.skirt_bolts[0]` | T-131 |
| 3 positions | link socket bolts at s 137.5 / 146.5, t +-44 (link frame) checked as plan points on the drill ring, the stabilizer ring and each socket; bracket inserts and ring clearance holes checked at the six foot points | T-131 |
| 4 | see ruling 4 below | T-133 |
| 5 cleat SF | W9 `descent_cleat_joint` not touched, still red | none |
| 6 tie arcs | T2 rewritten per arc (section 2) | T-133 |
| 7 roller_carrier | added to the bottom_bracket clear list | T-136 |
| 8 frozen constants | `QUINN_PARK_Z` read from Quinn's overlay | T-130 |

Orchestrator rulings 1 to 7: 1, 2, 3 above; 4 section 2; 5 untouched; 6 sections 3 and 4; 7 section 5.

# 2 Tie arcs (ruling 4, DN 63 (i))

- `test_T2_tie_arc_chord_fits_the_print_volume_per_arc`: params tie_segments 9, nine probe records, each arc's own `print_bbox` plan side <= `printed.envelope_max` 300. Old `tie_chord_errors(n, r_out, limit)` (equal arcs) replaced by a per-arc function. Arcs today print in 74.6 to 234.0 mm sides.
- `test_T2b_tie_bay_laps_join_the_arcs_with_half_lap_bolts[0,1,2]`: from the probe lap holes (d `tie_lap[2]` 5.5, vertical). Per bay: two coaxial joints (arc 1-2, arc 2-3), the two hole z centres `tie_lap[1]` (6.0) apart, each hole 6.0 long; holes with no partner (wing-tongue bolts) only on the outer arcs. Green on the current arcs.
- `test_T2c_bridge_arcs_are_the_middle_arc_of_each_bay_and_clear_the_motors_and_hood`: arcs 2, 5, 8 (`TIE_BRIDGE_IDS`, DECLARED DN 63 (i)) hold `BRIDGE_CLEAR` 10.0 (DECLARED, B1 (ii)) to hood_23c, motor23_x, motor17_x at the five poses.
- `place_skip` on the PARTS row: bridge arcs skip the r_out and r_in datums (they leave the ring radii, 347); bottom_z still applies to all nine.
- Control `test_control_tie_arc_chord_and_lap_planted_bad_fire` replaces the nine-versus-six control: over-long arc, missing print bed, six-arc ring (347.0), lap 10 mm off, stray hole on the middle arc, lap tongues at one z all fire.
- Risk: T2b assumes the bridge arc still laps arcs 1 and 3 with a half-lap bolt at each joint. If the Engineer joins the bridge differently, T2b[bay] goes red and the test needs a new rule from the Engineer's drawing; I will not guess one.

# 3 New parts

- B3 `test_B3_cleat_block_four_m8_bolts_through_the_column_at_40_pitch[a,b,c]` (ruling 6): `descent.cleat_bolts[0] == 4`; a probe instance `cleat_block_<x>` (id prefix `cleat_block`, ASSUMED name: the Engineer must use it or tell me) of material steel, height 60 +-0.5, 4 holes of the arm bolt diameter coaxial with the column holes; in the column, 4 bolt axes in the cleat zone whose bore spans reach both faces (|t| >= 29), with a z pair 40 apart. The column check was tried on today's column probe with count 2: it reads the 316.5 bolt as two wall spans and the 286.5 bolt as one rib span, so the through test handles both shapes.
- `test_B3_cleat_joint_rating_with_the_block_reaches_sf_min`: ratings entry capacity >= `rating.sf_min` x load, basis names "cleat block". W9 itself is unchanged and red (214.3 against 2.0 x 266.7 = 533.4, SF 0.804).
- B4 `test_B4_t_joints_are_bought_hardware_and_absent_from_the_print_plan` (ruling 6): the t_joint PARTS row is now `bought=True` with no `printed` flag (W5 no longer applies to it); probe material `bought`, no print_bbox, no t_joint group in results/step8_print_time.json, no t_joint_* in results/step8_print_geom.json. Red on all of these until the Engineer rebuilds the joint and re-runs the print plan.

# 4 Print cap (ruling 7)

`test_B5_print_plan_total_within_the_300_hour_cap`: total_machine_h <= 300 and equal to the sum of the group hours (so a stale total cannot pass). Red: 325.2 h (MEASURED). Left red as ordered. Control `test_control_print_plan_cap_and_stale_total_fire`.

# 5 Suite runs

Command: venv python, `-m pytest -p no:cacheprovider -q tests/test_step8_parts.py tests/test_params_bom.py`, TMP and TEMP on D:. Collected 461 in both runs (test_step8_parts.py 248, test_params_bom.py 213).

Run 1 (artifacts consistent: probe and STEP files of the same build): 446 pass, 15 fail.

| Red | Cause |
|---|---|
| W9 `descent_cleat_joint` | design pending: B3 block not rated (214.3 below 533.4) |
| B3 x3 (a, b, c) | design pending: count 2 not 4, no `cleat_block_<x>` |
| B3 rating | design pending (capacity and basis) |
| B4 | design pending: t_joint still printed, still in the print plan |
| B5 | design pending: 325.2 h over 300 |
| test_params_bom P7 x3 (`every_assumed_or_declared_listed`, `control_missing_row_fires`, `control_wrong_label_fires`) and `test_P10_height_soft_recorded_reported_untested` | params / report defect (Engineer): report_assumptions.md (22:02) is older than params.yaml (00:55); counts line wrong; the Engineer regenerates it |
| T2b[0,1,2] and the tie control | test defect of mine (a variable named wrong in `tie_lap_errors`); fixed |

After the fix those four pass (`-k "T2 or control_tie or control_cleat or control_print or B3 or B4 or B5"`: the only reds are B3 x4, B4, B5, as listed). Expected state on a consistent build: 11 fail, 450 pass.

Run 2 (after the fix, with the Engineer's rebuild landing): 390 pass, 71 fail. 124 failure messages read "MISSING probe older than <part>.step": the STEP files were rewritten at 00:56, the probe is from 23:47. Those 56 reds are stale probe (not a design or test fault) and clear when the probe is re-run (about 1170 s). The 11 reds of run 1 are still red for the same reasons. I did not start the probe: the Engineer is mid-build and the suite note says not to.

The probe edit (T-130) needs that re-run once: `bdz` now shifts built moving parts by `park_dz` at park and top_stop, so built-to-Quinn gaps at those two poses move by up to 5.16 mm (DERIVED, upper.park_z 953.0 less 947.84).

# 6 Open

1. Bridge-arc worst pose. Add a swept check: sample the lift at 10 mm steps over dz -500 to +135 between the bridge arcs and hood_23c / motor23_x, and write the least gap into the probe record. The review close found its 10.0 at dz -210. Not done: it touches the probe's Quinn-solid distance code and I cannot run the probe now. Until it exists, T2c is a five-pose screen only.
2. `cleat_block_<x>` naming: confirm with the Engineer.
3. `liftmotor` mass: the probe gives any `bought` part the load-cell box mass (`loadcell.box_mass`), so a bought t_joint will carry that mass in W0 and the W6 roll-up reads only W_ITEMS parts, so W6 is unaffected; the number is wrong for a joint. Engineer to set t_joint mass in the build meta.

# Gameplan lines to change

none
