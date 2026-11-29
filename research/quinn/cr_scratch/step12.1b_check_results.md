# Step 12.1b check results (The Software Engineer, 2026-11-29)

Script `step12.1b_check/check.py` reads the four Wave 1 JSONs and imports `loads.py` (TERMS, ST, TORQUE_LOOP, lateral_solve) and `back_cap_section.py` (build_figure, member_table, c1_retention, run_checks). It writes `check.json` and `check.log`, which ends `SENTINEL check.py done`. In the tables, "log l.N" means `step12.1b_check/check.log` line N. All four Wave 1 logs end with their SENTINEL (MEASURED).

## Corrections to the brief

1. **T12b-15, -16, -17 not run.** They read the Systems Engineer's 8a output and the overlay yaml. R13 dropped Wave 2, and `step12.1_proposed_params_overlay.yaml` does not exist (MEASURED). The 1000 N disposition and the effects list go to the orchestrator's feasibility file. Their 5 controls are not run, so 26 of the 31 plan controls run here (DERIVED).
2. **Stabilizer-ring T12a rows.** The plan table (l.66) names rows 13 and 22. Those rows cover the cap envelope and the rod. The stabilizer hangers run from the ring lobes down to z_F -840, past the cap at r >= 130, so the rows they affect are **T12a-4 and T12a-11** (envelope and plan clearance), as the Engineer listed (`step12.1b_engineer_loads.md` l.93). These rows are not run because no hanger geometry exists. T12a-13 and T12a-22 are re-run for the back cap stack (plan l.61).
3. **T12a-18 runs.** Plan l.61 triggers it when a chain (ii) face moves, and the 3c stack moved the spider, shim, PTFE and plate faces. The chain (ii) face contacts are re-run here.
4. **Basis (a) with the stabilizer, 0.044.** `loads.py` l.296 sets the cyclic term to 0 and leaves bevel radial eccentricity out of the fix row ("translation of the top no longer reaches the tip"). With the rollers as the pivot, a translation u at the mesh plane reaches the tip as u x 88.5 / 808 = 0.110 u (DERIVED). This adds 0.0027 + 0.0029 = 0.0057 (DERIVED) and gives e_a 0.0498 at 50 N/um (DERIVED). Basis (b) moves from 0.559 to 0.570 (DERIVED).
5. **Sun shaft material for the hex check.** The member table lists the sun shaft as 4140 (ASSUMED, `step12.1b_engineer_back_cap.md` l.52). The brief asks for CF-PC, and the check covers both.
6. **T12b-4 worst normal-case ratio.** The worst is the iris coupling at 0.393 (DERIVED; rating ASSUMED), above the 0.211 drill pinion quoted in Findings l.13. It passes.
7. **Drill weight.** The Loftsman's steel inserts raise the drill mass from 33.69 to 35.16 kg (DERIVED, materials l.10). Scaling every normal-case row by 1.044 gives a worst of 0.410 (DERIVED). The T12b-4 verdict does not change.

## Checks

| Check | Criterion | Value | Verdict | Source |
|---|---|---|---|---|
| T12b-1 | output spider / rod 1/6 to 1e-9; 0 at equal speeds; free carrier 0.375; 0.05 deg per full step | 1/6, 0.0, 0.375, 0.050 (DERIVED) | PASS | log l.1; kinematics.json `kin` |
| T12b-2 | available torque recomputed to 1 % (info, R12) | hold 57.35, run 20.07, brake 63.72 N m at the spider (DERIVED) | INFO | log l.4; motor md l.97 |
| T12b-3 | race, PSRU, slip and mesh terms = 0 at idle (info) | T_run 0.0137 / 0.0146 N m; 0.033 / 0.035 of T_po (DERIVED) | INFO | log l.6; motor md l.112 |
| T12b-4 | member set = fit_r6 (A) stems + SUP; W, W_cf, WT, WTI ratio <= 1 at SF 2 (DECLARED); PV <= 1.75 (ASSUMED); 227.0 N reproduced | 22 members; worst 0.393, 0.410 at 35.16 kg; WT 227.0 N (DERIVED). Motor rows 1.00 by definition (R4 cap, 12.1a bound) | PASS | log l.8; loads md l.13, l.106-111 |
| T12b-5 | F 933 N (DERIVED): ratio <= 1 at SF 1.0 (DECLARED); chain closed | worst iris inner bushing 0.385 (DERIVED); PV 0.61 recorded | PASS | log l.12; loads md l.14, l.146 |
| T12b-6 | drill branch closes on the NEMA 23 stator; iris branch ends at the spider face (R14); reaction branch ends on the NEMA 17 stator; all pairs class C with a named face | all hold | PASS | log l.15; loads.py l.331-375 |
| T12b-7 (b), gates | e_b <= 1.29 (DERIVED); term set covers meshes, supports, wear/tolerance, lobe (ST c_lobe), barrel bending | as drawn: 0.896 at W+T, 6.35 at W+T+I+L, FAIL. Stabilizer ring at z_F -840, 50 N/um: 0.570 (corr. 4), chain form 1.023 (DERIVED) | PASS WITH FIX: stabilizer ring, adjustable rollers, z_F -840, >= 22.5 N/um | log l.18; loads md l.20-21, l.82 |
| T12b-8 (a), reported | e_a <= 0.047 (DERIVED), or the fix row recomputed <= 0.047 | as drawn 0.958 (DERIVED). Fix as filed 0.044; corrected 0.0498 at 50 N/um, 0.0474 at rigid rollers (DERIVED) | FAIL by 0.003; does not gate (R10). Closes if band roundness + roller set residual <= 0.017 (DERIVED; 0.020 ASSUMED now) | log l.21; loads.py l.296 |
| L 100 N, top end | NEMA 23 demand <= 0.556 N m hold cap (DERIVED, R4) | as drawn 1.38 N m, 2.49 x (DERIVED); with stabilizer 0.245 (DERIVED) | PASS WITH FIX: same stabilizer ring | log l.11; loads md l.17, l.82 |
| Guide rods, S2 | none; outside the R12 term set | ring lateral 1.16 to 4.62 mm at 100 N (DERIVED; fixity ASSUMED) against the 0.79 allowance | INFO, Sean S2 | loads.json `ring_to_frame_record`; loads md l.22 |
| T12b-9 | all categories, fields, bands; no unnamed r-z overlap | 0 missing, 0 unnamed overlaps (DERIVED) | PASS | log l.24 |
| T12b-10 | (i) to (vi) on `build_figure()`, unsaved | all six true | PASS | log l.25 |
| T12b-11 | every planet face +Z and -Z; p <= 10 MPa (Loftsman, ASSUMED) | axial 0.231 at 68.7 N; 0.351 at K_g 1.5 (DERIVED). Couple 8.37 N m: face 5.33, or pin edge 3.98 if the pin reacts it (DERIVED) | PASS | log l.26; back cap md l.137; materials md l.36 |
| T12b-12 | sigma_F <= 55 / 2 = 27.5 MPa (ASSUMED / DECLARED), both cases, face 16 (MEASURED) | sun 26.17, ratio 0.952 at K_g 1.5 (DERIVED); case (b) 26.16 | PASS | log l.27; materials md l.53 |
| T12b-13 | drill <= Sy / 2 at W + T; iris <= Sy at F | worst 0.284, CF-PC iris pinion (DERIVED); REC drill mass 35.16 / 26.51 kg (DERIVED) | PASS | log l.30; materials md l.70-71 |
| T12b-14 | p_max <= 4200 MPa at F (ISO 76, ASSUMED); weight <= 2100 | 52100 inserts: 0.581 at F, n_eff 3; 0.467 weight (DERIVED). 6061 groove 1.20 FAIL | PASS WITH FIX: hardened steel insert rings (materials md l.32) | log l.32; materials md l.79-80 |
| Added: hex socket | hoop <= 27.5 MPa (Loftsman CF-PC tensile / 2); flat bearing <= 10 MPa (Loftsman C1) | CF-PC: 49.4 MPa, 1.80; 92.7 if all torque enters the thin 8 mm; flat 14.75 MPa, 1.48 (DERIVED). 4140: 0.15 | PASS WITH FIX if CF-PC (see below); PASS if 4140 | log l.35 |
| T12b-15, -16, -17 | per plan | not run (correction 1) | NOT RUN | plan l.48-50 |
| T12a-3 to -11 | body sections with insert recesses | inputs unchanged (git, MEASURED); inserts inside the bodies; balls r 144.65-157.35 inside both inserts; webs 4.21 / 6.80 (DERIVED) | PASS | log l.36; materials md l.40-42 |
| T12a-13 | OD - bore >= 2 x 8; dL - tol >= 0 | 16.0 against 16; 0.39 (DERIVED) | PASS | log l.36 |
| T12a-18 (ii) | spider, shim, PTFE, plate faces meet to 0.01; dowels pin plate to cup | all faces meet | PASS | log l.36; back cap md l.190 |
| T12a-22 | rod 66.11 against model to 0.5; engagement 15 in 17; walls >= 2 | 66.11, 15/17, 2.00 (DERIVED) | PASS (re-run if the hex fix is taken: rod 74.11) | log l.36 |
| T12a-16 | info (R12) | 0.033 idle, 0.035 actuation of T_po (DERIVED) | INFO | log l.36 |
| T12a-4, -11 (stabilizer) | clearance of hangers | no hanger geometry | NOT RUN | correction 2 |

**Hex socket model.** Torque 10.62 N m (DERIVED, 12.1a bound). The hex is 8 A/F (DECLARED), corner radius 4.619 (DERIVED). The contact resultant sits at 0.75 of the half-flat from the flat centre (ASSUMED, slip fit +0.05/+0.10), giving 1022 N per flat (DERIVED). The 15 engagement is shared uniformly (ASSUMED), so 8/15 of it falls on the Ø14.8 section. The wall over z_F -27.2 to -19.2 is treated as a thin ring under 6 equal radial loads (Roark n-load ring, ASSUMED form), with t 2.78 at the corners (DERIVED) and R 6.01 (DERIVED). Hoop plus bending is 49.4 MPa (DERIVED).

**Smallest fix for CF-PC.** Open the top 8.0 of the socket to a round relief (Ø9.5, clears the hex corners Ø9.24) and move the 17-deep hex socket down by 8.0, so the floor is at z_F -44.2, inside the Ø24.8 section, which ends near z_F -59.0 (MEASURED, carrier_profile). Hoop drops to 12.7 MPa, ratio 0.46 (DERIVED). **Rod 66.11 → 74.11 (+8.0)** (DERIVED). Flat bearing stays at 14.75 MPa against 10. Meeting both allowables needs 22.1 engagement in the Ø24.8 section, floor z_F -51.3, **rod 81.24 (+15.1)** (DERIVED). With the 4140 shaft in the member table, no change is needed.

**C1 allowable.** C1 at 0.231 MPa (DERIVED) against the Loftsman's 10 MPa (ASSUMED) gives 0.023, PASS. The Engineer's 30 MPa is retired, and 10 MPa governs T12b-11.

**Planet couple.** Both files use 177.0 N tangential per planet at 10.62 N m and an 80 mm planet pitch diameter (DERIVED). They differ only in helix angle. The Engineer's 68.7 N is 177.0 x tan 21.2 (68.65, DERIVED; r6 bending angle), giving 5.50 N m. The Loftsman's 69.72 N is 177.0 x tan 21.5, giving 5.58 N m. Thrust takes its worst helix angle, 21.5 (DECLARED STEP label, materials correction 2). **Adopted: 5.58 N m at K_g 1.0, 8.37 N m at K_g 1.5 (DERIVED).** Net planet axial is 0 (DERIVED). The +-68.7 N retention sizing remains an upper bound.

## Controls

| Control | Fired |
|---|---|
| T12b-1 (a) rod on input carrier, 0.444; (b) iris sense +1 | yes; yes |
| T12b-2 (a) one value x 1.01 | yes |
| T12b-3 (a) race at absolute 30 rpm at idle | yes |
| T12b-4 (a) side plate removed; (b) each member x 1.01 / ratio (22 of 22) | yes; yes |
| T12b-5 (a) worst x 1.01 / ratio; (b) iris pinion removed | yes; yes |
| T12b-6 (a) bond and dowels removed; (b) one pair class G | yes; yes |
| T12b-7 (a) lobe deflection (ST c_lobe) deleted; (b) r_lead 0.953 + 0.805 | yes; yes |
| T12b-8 (a) 0.01 wear alone, no fix; (b) lower radial guide fix | yes; yes |
| T12b-9 (a) planet retention deleted; (b) empty face | yes; yes |
| T12b-10 (a) cylinder as Circle; (b) z negated; (c) label removed | yes; yes; yes |
| T12b-11 (a) +Z face removed; (b) A = 0.99 F / p_allow, at 10 MPa | yes; yes |
| T12b-12 (a) allow 0.9 sigma; (b) face 29 | yes; yes |
| T12b-13 allow 0.9 sigma, every set | yes |
| T12b-14 (a) V side omitted; (b) allow 0.9 p_max | yes; yes |
| T12b-15, -16, -17 (5 controls) | not run |
| Added: hex fix case at allow 0.9 sigma; T12a-13 core 100.60; T12a-22 rod OD = bore - 2; T12a-3..11 web 0; T12a-18 shim removed | yes x 5 |

Plan controls: 26 of 26 run fired; 5 not run. All controls: 31 of 31 fired (MEASURED, log l.37).

## Open items

1. Stabilizer hangers: about 750 mm of hanger to reach 22.5 N/um is not designed. T12a-4 and T12a-11 wait on that geometry (feasibility file).
2. Basis (a) misses 0.047 by 0.003 with the stabilizer (corr. 4). It closes if band roundness plus roller set residual is <= 0.017 (DERIVED). Quinn's call at the 12.1 gate under R10 (feasibility file).
3. Hex socket: choose the sun shaft material. If CF-PC, deepen the socket and lengthen the rod to 74.11 (hoop only) or 81.24 (hoop and flat bearing). T12a-22 then re-runs (feasibility file).
4. Guide-rod lateral compliance, 1.16 to 4.62 mm at 100 N, is more than the 0.79 basis (b) allowance (Sean, S2).
5. 1000 N disposition and effects list (T12b-15, -16) and the overlay (T12b-17): orchestrator's feasibility file.

Signed: The Software Engineer, 2026-11-29

Overall: PASS WITH FIXES. Gating basis (b) and all strength checks pass with the stabilizer ring, the steel race inserts and, for a CF-PC sun shaft, the deeper hex socket. Basis (a), which is reported and does not gate, fails by 0.003.
