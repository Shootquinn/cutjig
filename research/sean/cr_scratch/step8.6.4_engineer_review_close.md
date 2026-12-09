# Corrections to the brief

- Hollow 30-6060 (MEASURED, slice of output/step8/column.step): 2.26 mm skin, 55.6 void, cell bores D7.06 at (s 296/326, t +-15). No spacer tube of OD >= 2 fits at any s. The brief's "spacer tube" fix for the cleat and seat M8 joints is infeasible; the T-nut fails (s 326 edge distance against the s 330 envelope; tension 5648 N against an ASSUMED 2045 N pull-out).
- Loftsman F5 pose table (125 / 130) stays in the tests; the probe asserts it against Quinn's ring.
- F11 (wingnut nub) is a bounding-box artifact (BSpline control points): mesh ZMin 246.1391, 0 vertices below the skirt plane. No fix.
- Wall-clock: print plan is 325.2 h (MEASURED, step8_print_time.json), 25.2 h over the 300 h cap. Not closed in Part A.

# 1 Part A fixes

| Finding | Fix | Evidence |
|---|---|---|
| Loftsman F1 link-bolt hole edge | LINK_BOLT_ST rows (137.5, 146.5) x t +-44; SOCK_HW 55 (socket 110 x 50) | verA.json: rim 17.73 / 9.14, drill-ring bore 11.47 / 20.06, insert to pipe bore 10.38 / 7.57, socket side 7.8 mm (MEASURED) |
| F3/F4 bracket inserts, arm clearance | BOT_FOOT_ST s 125/135/145 x t 37/49 (6 inserts); arm starts s 118 | arm to carrier 11.154 on a, b, c; worst rim wall 9.19 (MEASURED) |
| Topologist F3 / Loftsman F2 hollow 30-6060, tower tie-down | Tower rod off the missing centre bore: two M8 rods in the cell bores s 326, t +-15; tower bores D9 with D16 pockets; rating uses one rod, thread 0.5 pi d Le x 0.6 x 110 | tower.py, step8_ratings.py |
| Cleat M8 joints on the hollow section | Skin-bearing element added (2 x 2.26 x D9 x 165 MPa = 6712 N per bolt) | cleat SF 0.803 (DERIVED). Open: item B3 below |
| Seat M8 joint | New loadcell_seat_clamp rating, 10 N m torque limit | SF 9.437, tension 711 N (DERIVED) |
| Topologist F7 supports and brim | print_plan: support = (flat + 0.5 steep overhang area) x mean height x 0.10; brim 2 cm3 per instance | total 325.2 h; 269.7 h with one collet size (MEASURED) |
| F11 wingnut nub | none (artifact) | see corrections |
| Saddle | rib 12 to 10; M6 x 22 | saddle SF 2.049 |
| Remaining MEDIUM/LOW | Text corrected in params.yaml (16 notes tagged "Step 8.6.4 close"): bore_feed, t_crossbar overhang, cleat_bolts / cleat_bolt_s / clamp_bolt_s / hole_near (hollow section), pad_bolts M6 x 16, pipe_cut_length 721 +0/-1, block and rail bolts, column_bolts and spacer_sleeve VOID, cap_bolts, rod, skirt_bolts M6 x 25, tie_segments | yaml loads |
| Loftsman F5 | not edited; see section 8 | |

# 2 Ratings

Lowest: descent_cleat_joint SF 0.803 (DERIVED, fails sf_min 2.0). Next: column_foot / foot_saddle_a 2.049, link_pvc_buckling 3.239, stand_path_n5 3.778, t_frame_tipping 3.874, tie_segment_lap 4.121, top_guide_stall_up 4.252. All others above 2.0.

# 3 Runs

- Build: output/step8/*.step regenerated (all parts).
- Probe: PROBE_OK, 236 instances, 1166.8 s; results/probes/step8_parts.json.
- tests/test_step8_parts.py: 235 collected, 232 pass, 3 fail (W4 hole callouts bottom_bracket and stabilizer_ring: 6 holes against hard-coded 8; W9 descent_cleat_joint capacity 214.3 below 2.0 x 266.7).
- tests/test_params_bom.py + test_probe_import.py + test_exports.py: 263 collected, 233 pass, 30 fail, all in test_exports.py (missing step-1 artifacts output/stl/*.stl, results/rebuild_record.json, independent/x1_remeasure.py; unrelated to this step).
- The remaining test files (test_assembly, test_step6/7, test_collet_family, test_thread_clamp) were started as one 898-test run and stopped after about 25 tests at roughly 25 s each; not completed.
- Print hours 325.2.

# 4 Print plan against the 300 h cap

325.2 h total (MEASURED). Reliefs: buy the t_joints -17.0; B1 (i) or (iii) -9.3; one collet size -55.5. Buy t_joints plus B1 (i) gives about 298.9 h (DERIVED). Any single relief alone leaves the plan over 300 h except the collet-size one.

# 5 B1 options (tie arcs 2, 5, 8 against motor23, motor17, hood_23c)

Baseline (MEASURED): arc 2 intersects the hood and motors, 0.0 mm at dz -210 to -300.

| Option | Ring-to-frame stiffness (single column, radial / tangential, DERIVED beam model, ASSUMED lap slip 15000 N/mm) | Parts, print h | Worst clearance (MEASURED) |
|---|---|---|---|
| as built | 61.7 / 31.0 N/mm | 9 arcs | 0 (collides) |
| (i) delete 2, 5, 8 | 20.7 / 20.7 (column cantilever only, ring open) | -3 arcs, -9.3 h | 28.7 mm hood at dz -155 |
| (ii) printed bridge outboard of motor and hood (span y 358.3 to 388.3, 30 wide, 112 cm3 per bay, max extent 211 x 112 x 12, fits 300) | 50.3 / 28.9 | 3 bridge arcs replace 3, about 0 h change (about 3.4 h each against 3.1 h) | 10.0 mm hood at dz -210 |
| (iii) steel flats: leg 20 x 6 x about 60, leg 20 x 6, spacer 6, span 25 x 6 per bay | 60.9 / 30.9 | -9.3 h print, 3 flats + spacer per bay to cut, drill, M5 | 10.0 mm hood at dz -210 |

Option (i) loses a third of the stiffness the ring adds; (iii) keeps 99 percent.

# 6 B2 options (stabilizer rail at t +15 conflicts in every column)

Baseline (MEASURED, minimum over dz -500 to +135): a stab block to load cell 0.0 (dz -170) and arm 1.0; b stab block to cleat nut stack 1.8; c stab block to arm 1.0.

| Option | Parts changed | Brackets | Worst clearance (MEASURED) | Rails |
|---|---|---|---|---|
| (i) two rails kept, roles swapped on a and c (stab t -15, lift t +15), 12 mm nut stand-off tubes, c load cell, seat shelf and carrier foot moved 10 mm outboard | arm cleat nuts, seat, carrier at c, lift rail t | top and bottom bracket T_TOP/T_BOT swap sign on a and c | 3.8 mm stab block to cleat tube (dz -105, all columns); 4.0 mm bottom bracket to load cell at c; 10.0 mm stab block to load cell at c | 6 (unchanged) |
| (ii) one rail per column carrying both carriages | same stand-offs and c move | both brackets at one t; ruling 4 deviates (one line to Quinn) | 3.8 and 4.0 mm as in (i) | 3 (minus 3) |

Neither reaches >= 10. The 3.8 mm limiter is the OD 12 stand-off tube (radius 6 at s 286.5) against the block end at s 276.7. Candidate (ASSUMED, not run): tube OD 10 and cleat_bolt_s shifted +5 (291.5, 321.5; 321.5 + 8 = 329.5 inside the s 330 envelope) gives about 9.8 mm in s. A one-rail-at-t-0 variant (rpt "iii" run: stab block to nut 12.44, bottom bracket to load cell 9.0) needs a slot the column does not have; rejected.

# 7 Recommendation

- B1: (iii) steel-flat bridge; keeps the ring stiffness (60.9 against 61.7 N/mm) and drops 9.3 print hours.
- B2: (i) two rails kept (ruling 4), with the nut stack stand-off redesigned as above; (ii) saves 3 rails but shows the same two clearances and deviates from ruling 4.

# 8 Items for the Software Engineer

1. F5 pose table: park = 125 + park_dz, top_stop = 130 + park_dz.
2. Hard-coded hole counts of 8 (bottom bracket, stabilizer ring) become 6; rod hole counts become 2 per tower.
3. W4 zone s 120 to 152 now covers 125 to 145.
4. Link-socket insert positions (137.5 / 146.5 x t +-44).
5. The cleat SF is 0.803; W9 fails until B3 is decided.
6. tie_chord_errors and T2 assume 9 equal arcs.
7. Add roller_carrier to the bottom_bracket clear list.
8. Frozen 5.16 park constants.

B3 (new, needs Sean): descent cleat joint on the hollow section. Candidate: 60 mm tall steel cleat block on the arm plate, 4 M8 through-bolts at z pitch 40: V about 2953 N, skin bearing SF 2.27, upper-bolt tension 1087 N (DERIVED).

Option files (scratch): D:/Unleashed Robotics/_scratch/cutjig/open4/e865/out/ (b1_{i,ii,iii}_worst_pose.step and .png; b2_{base,i,ii}_colc_worst_pose.step and .png; b2_iii is the rejected t 0 variant).

# Gameplan lines to change

none
