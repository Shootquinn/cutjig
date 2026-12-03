# Step 2 Manager Open (sean): lift detail decision record

Date: 2026-12-03. Step-open pull: orchestrator (DECLARED; not run here). Sources: gameplan Notes from Quinn items 1 to 7, header, Steps rows 1, 1.5, 1.6, 2, 3, detail 1 common, detail 1.6, detail 2 (l.441 to 473, X2-1 to X2-5 as rewritten at the 1.5 close), Context Recipes rows 2, Design Notes 1 to 5, 11, 13, 15, 16, 23, 25 (status lines at 1.3 and 1.5 close), 27, 31, 37 to 44, Echo Site Registry, Open Questions, Progress Log rows 1.5, Repository Sync; `step1.5_manager_close.md` (all), `step1.5_manager_open.md` (structure, section 3.0, PF, PR, P10, sections 4 to 6); accepted records in `docs/sketches/` (S1 r14, S2 r14, S3 r12, S4 r6, S6 r5: checks JSON fields, summaries, spec rows named below; PNGs by name only); `proposed_params.yaml` (`liftmotor`, `liftsync`, `hold`, `frame_upper` descent keys), `params.yaml` `upper.metal_stop`, `upper.park_lock`; `research/sean/accumulator.md` (Manager, Engineer, Software Engineer, Systems Engineer, Designer, Loftsman, Topologist); `research/quinn/gameplan.md` Design Note 23 (read only), `research/quinn/step12.1_feasibility.md` race line (read only); `step1_quinn_batch1.md` to `batch4.md`; `method/operational_guide.md` A.3.1, A.4, A.5.2, A.5.3, A.12.

Runs at this open (MEASURED; TMP and TEMP on `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1): `git log` HEAD aefd32a ("sean: Step 1.5 Quinn batch 4"), `git status` clean. `check_sketch.py --stale`: 5 records (s1 r14, s2 r14, s3 r12, s4 r6, s6 r5), 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 95 shared rows, section_true on 7; 15.0 s. `_scratch/cutjig/tmp` holds 1 entry (`mpl`) before and after. `C:\Users\UR\AppData\Local\Temp\deps_*`: 0 folders. C: free 5,250,875,392 bytes (5.25 GB).

TDD precondition (A.4, tdd_method): Step 2 produces a decision table, not prose. Its suite is the Systems Engineer checklist (detail 2) plus the scripted cross-check `step2_check.py` X2-1 to X2-5 (X2-6 if ruled at STOP S2-0), red on the empty record. Neither the script, its fixtures nor a red run exists (MEASURED: no `step2_*` file in `research/sean/cr_scratch/`). The first action is P1 (suite and red-first), reviewed by The Software Engineer at P2S before P3 writes the record. LLM-PLM is inactive unless 2.R opens a sketch revision.

Numbering: findings F2-1 to F2-22, done criteria DC2-1 to DC2-13, record rows R2-1 to R2-17, sub-steps P1 to P6 with the conditional block 2.R. Stops: STOP S2-0, STOP S2-A, STOP S2-B, and in 2.R STOP-T5R and STOP M2-R. File names carry `step2_`. Scratch root `D:\Unleashed Robotics\_scratch\cutjig\open2\`.

## 0. Findings at open

Numbers are MEASURED (read from a file or a run at this open), DERIVED (arithmetic on those, premise stated) or DECLARED (Quinn, Sean, or a file's own tag).

| # | Finding | Basis | Owner |
|---|---|---|---|
| F2-1 | **Accepted state is clean.** Five accepted records, each `accepted` true, `superseded_by` null, `accepted_note` "Design Notes 43 (STOP M2, Sean 2026-12-02)". `--stale` 0 differences, deps 0 exempt. Tree clean at aefd32a | MEASURED (runs at open; records' fields) | P1 baseline; X2-5 |
| F2-2 | **Detail 2's row list is short of the items the gameplan assigns to Step 2.** Present: sync, anchoring, nut, guidance, weight and stall-fault, screw size, motor count, F_bind, descent end, hold, bolt-down, N5. Assigned elsewhere and absent: (a) Design Note 2 statuses "set at Step 2": `upper.park_lock`, the strap keys, `icd.torque_reaction`, `icd.tipover_statement`, the ASSEMBLY.md Load path (`upper.metal_stop` has a row); (b) the designed hanger (1.5 close F5-18 "Step 2 decides the designed hanger"; Design Note 37 A12 gates stiffness at the designed-hanger revision); (c) lift speed and the motor curve (Design Note 37 addendum after P2f: "a motor curve is read before Step 2"; S3 r12 RPT `lift_pullout` "curve not read (Step 2 row)"; Q8 feed control); (d) guard and operator rows: gear guard and interlock, homing interlock and visible hold state, hoist for drill install (operator-task table l.222, 223, 225), coupling guard (Design Notes 13 S3-r7 "coupling guard to Step 2"), T2-d strike hazard and loading aid; (e) T2-a sight device (closed in substance by Design Note 37 A13, camera on the stabilizer ring; no record row); (f) T2-b and LF1.1-11 (bracket shapes, descent post against block a), LF1.3-12 (anchor faces against a bearing drawn solid), T2-e (zero margins); (g) nut mass 0.14 kg to the overlay (Design Notes 13 S3-r7); (h) pinion firmware direction (S6 r5 RPT `s6_spin` "firmware direction to Step 2"); (i) homing current cap and the designed top stop (Design Note 37 1A, A10) as parts of step-loss handling | MEASURED (gameplan lines and record fields named) | P1O inventory; section 6 items 6 to 10 add rows R2-14 to R2-17 |
| F2-3 | **Ring guidance row and N2 describe the superseded guide.** Detail 2 reads "(S2, S6 picks; N2)"; Open Questions N2 says two Ø20 guide rods at 0 and 180 deg in LM20UU housings, "anti-rotation member of the ring and coaxiality carrier stay open". S6 r5 draws HGR15 `rail_a/_b/_c` on steel-tube columns 60 x 60 x 4, `carriage_*` on `ring_ear_*`, tops welded into the S355 box tie ring (Design Note 37 B2, "Steel tube + tie plate", "Adopt box ring"); S6-3 asserts the torque reaction path (27 links), S6-8 the lateral term 0.263 against 0.30, RPT `s6_reaction_torque` 12.17 N per carriage at arm 274.00 | MEASURED (s6_spec rows l.2188 to 2352; s6_checks_r5 S6-3, S6-8; N2 text l.1077) | R2-4; section 6 items 5, 15 |
| F2-4 | **Checklist item 1 cannot pass as written.** It requires each consolidated pick to cite "the accepted sketch revision and the Design Notes 13 entry". Design Notes 13 ends at S4-r3 (STOP-T5, 2026-11-30); it holds no acceptance row for S1 r14, S2 r14, S3 r12, S4 r6 or S6 r5. The picks sit in Design Notes 27, 31 (S3 M2 picks), 37 (STOP S6-A blocks and addenda) and 43 (acceptance) | MEASURED (l.778 to 802; records' accepted_note) | Section 6 items 13 (five Design Notes 13 rows) and 12 (checklist wording) |
| F2-5 | **X2-1 names four S3-2 cases; S3 r12 has five.** X2-1: "static, capture lift, retract, stall up at the 0.45 N m homing cap". S3 r12 S3-2: "least margin 6.24 (static_lateral) against SF 3"; RPT `pcr_margin` floating K 0.7: static 13.62, capture_lift 11.88, retract_bind 9.53, static_lateral 6.24, stall_up 10.34. The S3-2 JSON entry carries the least margin only; per-case values sit in `reported_drawn` / `reported_items` `pcr_margin` | MEASURED (s3_checks_r12.json S3-2 entry; s3_summary_r12.md) | P1; section 6 item 11 |
| F2-6 | **The motor row has no input to count against.** X2-4 needs NEMA 17 on hand at least 6 (three lift, three iris) and NEMA 23 at least 3. No key or file holds an on-hand count: overlay `liftmotor.count` 3 is the lift role. Batch 2 B2-2 (Sean's row) still carries "0.45 N m, 48 long, shaft 5 x 24, no brake"; Design Note 37 C2 moved the class to about 0.6 N m holding, model unnamed. `lift_pullout`: required pull-out 0.481 N m at 7.5 mm/s (150 rpm), 80.2 percent of 0.6; curve not read | MEASURED (proposed_params l.263 to 266; batch 2; s3_summary_r12); DERIVED (0.481 / 0.6 = 80.2 %) | Sean input at STOP S2-0 item 6; R2-7, R2-8 |
| F2-7 | **Descent stop: one pad, rated by the Designer, unrated by Quinn's key, eccentric.** Params `upper.metal_stop` (DECLARED, gate B5): "rated 1000 N axial; the nut is never a stop". Drawn: one pad at theta 176, r 200 to 215, width 40, on a 40 x 20 arm and cleat sized at 1928.01 N (arm 48.8 MPa, cleat 86.3 MPa; Designer P2 re-check R3, DERIVED). Stall-down 3 F_stall + W is 1699.68 to 1928.02 N (S3 r12), above the 1000 N rating text. With one pad the landing force sits off the axis: 1928.02 N x 0.2075 m = 400.1 N m about a horizontal axis (DERIVED; premise: the whole stall-down force reacts at the pad mid-radius 207.5). No record computes what carries that moment (nuts, carriages, rails, columns) | MEASURED (params l.33; overlay `frame_upper.stop_pad_*`, `descent_arm_*`); DERIVED | R2-10; P1O, P2L; Quinn batch 5 (gate B5) |
| F2-8 | **Race and iris bushing loads exceed Quinn's check basis.** S6 r5 RPT `s6_race_fault` 1583.10 N (mu 0.15) / 1354.76 N (mu 0.20). Quinn's feasibility race line: "worst 0.581 at the 997.7 N fault". Scaled as contact stress with F^(1/3): 0.581 x (1583.10 / 997.7)^(1/3) = 0.678 (DERIVED; premise: 0.581 is a Hertz contact-stress utilisation). Iris inner bushing 1066.4 N, 8.89 MPa on 120 mm2 (reported, no rating, no allowable on file). The race and bushings are Quinn's 12.1 design | MEASURED (s6_summary_r5; feasibility l.17); DERIVED | R2-5; P2L; Quinn batch 5 |
| F2-9 | **Hanger undecided; batch 4 omitted three items the 1.5 close listed.** Stand-in hexapod: struts only 28.72 N/µm, six-DOF 28.37, Loftsman geometry 13.0 against 22.5; strut mass 17.06 kg inside W 71.32 kg. A designed hanger changes W and redraws S6 and the S1 and S2 rows that show it (step (i)). The 1.5 close D5 named for batch 4: hanger re-run of the 12.1a fit, basis (a) 0.0498 against 0.047, T12a-16 NEMA 17 running load. Batch 4 as sent holds B4-1 to B4-4 only (core face, joint, envelope, 933 N) | MEASURED (s6_summary_r5; step1_quinn_batch4.md; close section 8 D5) | R2-14; STOP S2-A; batch 5 |
| F2-10 | **Bolt-down inputs moved; the Echo row is stale.** S1 r14 mass report: tip force at COM 423 / 444 / 582 / 364 N (load, start, capture_end, park) over lever 304; at frame top 243 / 243 / 243 / 221 N; mass 170.77 kg (155.17 at park). Echo "Footprint" row (l.1040) cites "258 to 531 N over lever 304 (S1 r7 mass report)". `icd.tipover_statement` (old reference) 158 N at COM. The 100 N lateral case (Design Note 37 A8) acts at the tip | MEASURED (s1_summary_r14 l.81 to 86; s2_summary_r14 `tip_force_footprint`; gameplan l.1040) | R2-12; section 6 item 16 |
| F2-11 | **Quinn's batches are open; none carries an answer cell.** Batch 1: 12.1 answered Q2b, Q2c (top end), DN23-b to -e and N4 by file; open Q2d, Q2e, Q9, N5, N6, N7, N8, N9, N10. Batch 2: B2-7 (N5 crash load), B2-8 (hold visibility), B2-9 (asks Tr12x3; Tr14x3 since Design Note 37 2E, never asked), B2-10 (receiver shoulder). Batch 3 B3-1 to B3-4. Batch 4 B4-1 to B4-4 (sent 2026-12-02) | MEASURED (four batch files) | Section 4 (Quinn-dependent rows); P1O batch 5 draft |
| F2-12 | **Context Recipe line range is stale.** Row "2 / The Engineer" cites `research/quinn/gameplan.md` Design Note 23 "lines 774-780". Design Note 23 sits at l.880 to 886 today; l.774 to 780 hold Quinn's Step 1 notes | MEASURED (grep) | Section 6 item 17 |
| F2-13 | **TDD artifacts absent.** No `step2_check.py`, fixtures, empty-record run or test plan exists. Detail 2 requires the checklist and the script "both written before the record"; CLAUDE.md requires The Software Engineer's review of the suite before production | MEASURED | P1, P2S; DC2-1, DC2-2 |
| F2-14 | **Step 2 touches no harness code unless 2.R opens.** `step2_check.py` lives in `research/sean/cr_scratch/`, reads records and specs, and calls `check_sketch.py --stale` (15.0 s). Design Note 44 D2 (empty `sketch_common.K4NP_EXEMPT`) folds into 2.R's first harness edit if 2.R opens, else carries to 1.6 step 0. D3: no full `--controls` in Step 2 without Sean's OK at a stop; 2.R runs select the touched controls plus the full-only families (SCRIPT, CUTC, RHUB and any other outside `--fast`) the touched code reaches, plus `--fast`. Last full run: 1191.6 s for 1063 controls (1.5 close, DECLARED) | MEASURED (`--stale` time); DECLARED (Design Note 44, Quinn note 1) | STOP S2-0 item 5 |
| F2-15 | **Sync row needs its step-loss text from three places.** S3 r12 `sync_callout` reads `liftsync.method` "one controller, three drivers, home switch per screw at park; no belt". Step-loss detection and re-level at park, the homing current cap 0.45 N m on the approach to the top stop (Design Note 37 1A, `liftmotor.stall_torque_up`), the designed top stop with overtravel 5.0 (A10, `jackscrew.top_stop_overtravel`) and S6-6 (stall_up chain, 10 links) are in separate files | MEASURED (s3_spec l.1909 to 1915; overlay; s6_checks_r5 S6-6) | R2-1 |
| F2-16 | **Screw row: vendor length open.** Tr14x3 drawn bar 911.00; L_min 885.00 (889.55 with the shoulder-screw head 4.55); n_crit fixed-pinned 2577 rpm against 500 rpm. Vendor length is Sean's (B2-1; Design Notes 13 S3-r7 "vendor length at Step 2"). Quinn's DN23 named T8 with TR10 or TR12 for a compression case; Tr14x3 has not been put to him | MEASURED (s3_summary_r12); DECLARED (Quinn DN23 l.884) | R2-6; batch 5 |
| F2-17 | **Hold row numbers moved.** S3 r12 RPT `backdrive`: lambda 4.37 deg; phi_n 8.83 / 11.70 deg; back-drive efficiency -1.021 / -1.684 (self-locking). Hold state not visible; B2-8 (owner Quinn and Sean) open. `upper.park_lock` (params, flagged): metal pin latch with a visible locked flag | MEASURED (s3_summary_r12; params l.38) | R2-11; batch 5 re-asks B2-8 on Tr14x3 |
| F2-18 | **Q8 still quotes the retired cut case.** Q8: "cut torque 0.33 to 0.40 N m per screw against 0.45 N m holding (S3 r7 lift_torque)". S3 r12 `lift_torque`: static 0.342 / 0.420, capture lift 0.392 / 0.481 N m against 0.6; the cut case is retired (Design Note 37 A3) | MEASURED (l.1067; s3_summary_r12) | R2-8; section 6 item 18 |
| F2-19 | **W is a hub value.** W 71.32 kg = 50.10 drill and ring side + stabilizer 4.17 + hanger 17.06 (S6 RPT `s6_W`). Any R2 choice that adds moving mass (hanger form, visible hold device on the ring, guard on the ring) moves W, stall-down 3 F_stall + W, `lift_pullout`, S3-2 margins and the S1 mass report, which S2 RPT reads. Each such choice opens S1, S2, S3 and S6 under step (i) | MEASURED (s6_summary_r5); Design Note 43 acceptance order | STOP S2-A; 2.R |
| F2-20 | **Drawing NOTEs assigned "to Step 2 and Step 4c" have no drawing pass in Step 2.** Design Notes 38 R1 and 39 leader NOTEs; Design Note 43 carried: S1 nut fill over the stabilizer ring, S6 detail T nut-housing top not drawn, S6 paths without arrows | MEASURED (Design Notes 25 status at the 1.5 close) | STOP S2-0 item 4: fold into 2.R where it opens the sketch, else Step 4c |
| F2-21 | **Record keeping recurs as a system risk.** 1.5 close: 23 agent items missed from P6 to P9; Sean did not adopt the save-point rule (Design Note 44 D4). Step 2 has few returns; the Manager close audits each return against its save point | MEASURED (close section 2; Design Note 44) | P6 |
| F2-22 | **Temp outside the runner.** 1.5 close Corrections 2 and 3: agent shims (`draw_*`, `m1px*`, killed-run roots) and two C: `deps_*` folders sat outside the runner. Step 2 scripts create temp trees (X2 fixtures). Rule for every spawn: any `mkdtemp` roots under the spawn scratch folder or under the per-run root that the script removes at exit | MEASURED (close Corrections 2, 3) | [CTX COMMON]; DC2-12 |

## 1. Scope, done criteria, sequence

### 1.1 Scope (gameplan detail 2, row list completed per F2-2)

Question Step 2 answers: for each lift detail, what is chosen, on what evidence, by whom, and what remains owned and when. Output `research/sean/cr_scratch/step2_lift_decision.md`. Inputs: accepted S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 (specs, checks JSON, summaries, mass report r14), `proposed_params.yaml`, `params.yaml` (read only), Design Notes 1, 2, 5, 11, 13, 15, 16, 27, 31, 37 to 44, Quinn's Design Note 23 (l.880 to 886) and 12.1 feasibility (read only), batches 1 to 4.

Record rows (P1O may split or merge a row with a stated reason; X2 checks read R2-1, R2-4, R2-6, R2-7 and every cited revision):

| Row | Item | Locus | Drawn or prior pick |
|---|---|---|---|
| R2-1 | Sync and step-loss handling (homing per screw, re-level at park, homing cap 0.45 N m, top stop A10, firmware direction of both pinion sets) | S3 pick; S6 | Design Note 31 M2 picks; Design Note 37 1A, A10 |
| R2-2 | Anchoring and top guide | S3 pick | Design Note 31: fixed back-to-back angular-contact pair, 42-square block, locknut; top guide block |
| R2-3 | Nut mounting and the K it sets | S3 pick | Design Note 31: floating brass flange nut, three shoulder screws, K 0.7 on L_t 870 |
| R2-4 | Ring guidance: anti-rotation, lateral guide, coaxiality carrier, torque reaction (Design Note 11) | S6 pick; R13 | Design Note 37 B2, columns, box ring; S6-3, S6-7, S6-8 |
| R2-5 | Drill weight and stall-fault path, ratings (mesh, stub shafts, bronze bushings, race) | S6; Quinn R9 | configuration (A); S6-4, S6-5 |
| R2-6 | Screw size and vendor length | S3 | Design Note 37 2E Tr14x3; bar 911.00 |
| R2-7 | Motors: NEMA 17 x 6 (three lift, three iris), NEMA 23 x 3 against stock; class and model | DN23-a | Design Note 37 C2 |
| R2-8 | Lift speed, feed and pull-out (Q8) | S3 RPT | 7.5 mm/s ASSUMED; curve not read |
| R2-9 | F_bind | S3 | 300 N ASSUMED (Design Note 31) |
| R2-10 | Descent end: hard stop kept or replaced by limits; rating against 3 F_stall + W; one pad and its moment | N7, gate B5 | one pad theta 176 (Design Notes 27, 37) |
| R2-11 | Power-off hold and visible state, homing interlock (T2-c) | S3 pick; N7 | self-locking lead (Design Note 31, 2E) |
| R2-12 | Bolt-down or footprint (R1, SE-12) | S1 RPT | none |
| R2-13 | Base carries the stall-down reaction (N5) | Quinn | S3 `kept_axial`; S6-5 |
| R2-14 | Stabilizer hanger, designed form; W consequence | S6 (A12, B3) | hexapod stand-in |
| R2-15 | Guards and operator: gear guard and interlock, coupling guard, strike hazard and loading aid (T2-d), hoist for drill install, end-of-cut sight (T2-a) | operator-task table | camera (A13) |
| R2-16 | Statuses set at Step 2 (Design Note 2): `upper.metal_stop`, `upper.park_lock`, strap keys, `icd.torque_reaction`, `icd.tipover_statement`, ASSEMBLY.md Load path; proposed status for the 4a list | Design Note 2 | none |
| R2-17 | Carried small items: T2-b and LF1.1-11, LF1.3-12, T2-e, nut mass 0.14 kg overlay, Design Note 43 drawing NOTEs: owner and step | Design Notes 13, 25 | none |

**Record format** (shared by P1 and P1O; P1 parses it):
- Section "1 Decision table": one Markdown table, header exactly `| ID | Item | Options | Choice | Reason | Sketch revision | Check ID or source | Owner | Due | Quinn |`. ID is `R2-n`. Sketch revisions as tokens `S<N> r<k>` (several separated by commas). Choice cell empty when Owner and Due are filled. Quinn cell: `—`, or the batch item(s) consulted (`B5-2`, `N5`).
- Section "2 Cited values": `| Quantity | Value | Record | Field |`, one line per number the record quotes from an accepted record (Record as `s3_checks_r12.json`; Field as the JSON key path or the RPT item id).
- Section "3 Step (i) consequences": per choice that moves a key an accepted spec reads, a drawn member or W: the sketches it opens.
- Section "4 Quinn-dependent rows". Section "5 Gameplan lines to change".

### 1.2 Done criteria (Step 2 closes when all hold)

| # | Criterion | Evidence |
|---|---|---|
| DC2-1 | Test plan and `research/sean/cr_scratch/step2_check.py`: X2-1 to X2-5 (and X2-6 if STOP S2-0 item 2 A), each with a Z clean and a B firing per branch on fixtures built at run time from the accepted files; every check red on the empty record by cause "row absent" (and on a missing file); one branch per check deleted in scratch turns its B clean; results `step2_check_r0.json` | P1 |
| DC2-2 | Software Engineer PASS on the suite (or FIX closed and re-checked) before P3 starts | P2S, PF, PR |
| DC2-3 | Row inventory: every Step-2-assigned item in the gameplan (F2-2 list plus any found by grep) mapped to a row R2-n or to another step with its reason; Systems Engineer concurs | P1O, P2Y |
| DC2-4 | Option sheet: per open row, the options raised in the files (with source), the drawn option and its pick, every number tagged and traced to a record field, ratings computed where the row asks for one (descent stop with the eccentric moment, race, bushings, pull-out, tip, hold); Loftsman hand values agree within 0.05 mm, 0.5 percent on forces and torques | P1O, P2L |
| DC2-5 | STOP S2-A ruled: one pick or owner per row in Sean's words (Design Note 46); batch 5 to Quinn sent by Sean (motors, descent stop B5, hold visibility on Tr14x3, race and bushings at the S6 r5 loads, Tr14x3 for B2-9, hanger re-run, basis (a), T12a-16) | STOP S2-A |
| DC2-6 | `step2_lift_decision.md` in the record format: every row has a choice, or an owner and a due step; every consolidated pick cites the accepted revision and the Design Note that records the pick | P3 |
| DC2-7 | `step2_check.py` green on the record (X2-3 reports "S5 branch deferred to 1.6 close"); `--stale` 5 records, 0 differences | P3, P4Y |
| DC2-8 | Systems Engineer checklist PASS, row by row (four items of detail 2), and his architecture review (loops closed, interfaces designed, Design Note 2 statuses coherent with ASSEMBLY.md and `icd.*`) | P4Y |
| DC2-9 | Quinn-dependent rows (section 4) each state the batch item, the ASSUMED value used and what changes on a different answer | P3, P4Y |
| DC2-10 | Step (i): each choice that moves a key an accepted spec reads, a drawn member or W is listed with the sketches it opens; under STOP S2-0 item 4 A and such a choice, 2.R runs detail 1 common (a) to (h) on those sketches with `K4NP_EXEMPT` emptied at its first harness edit (Design Note 44 D2), selected runs per D3, fresh M1 PASS on the exact pixels, M2 acceptance, `--accept`, `--stale` 0 differences, and `step2_check.py` re-run green on the new revisions; else the deferral is recorded | P3, 2.R |
| DC2-11 | Gameplan: detail 2 rows and checks as section 6; Design Notes 13 acceptance rows; Open Questions N2, N5, N7, Q8, DN23-a updated at STOP S2-B; Echo rows that a choice changes | section 6; P6 |
| DC2-12 | Records and scratch: gameplan items applied at the save point after each return, Old rewritten or marked superseded; one Progress row per return; nothing on C: (C: free 5.25 GB at open, MEASURED at close); `_scratch/cutjig/tmp` entry count before and after each run; no full `--controls` without Sean's OK at a stop | P6 |
| DC2-13 | STOP S2-B: Sean accepts the record (Design Note 47) | STOP S2-B |

### 1.3 Sequence

STOP marks the orchestrator halting for Sean. Background is **required** for every Engineer spawn and any process over 30 s. Step 2 spawns outside 2.R write nothing under `docs/sketches/`. P1 and P1O run in parallel (different output files; neither edits the shared tree). Reviews in one row run in parallel, read only.

| # | Sub-step | Who | Mode | Runs after | Background |
|---|---|---|---|---|---|
| **STOP S2-0** | roster, X2-6, Quinn-dependent rows, 2.R policy, runs, Sean's inputs (section 2) | Sean | human, blocking for P1 and P1O | open | — |
| P1 | test plan, `step2_check.py`, fixtures, empty-record red run | The Engineer (spawn E1) | agent, **parallel with P1O** | STOP S2-0 | **required** |
| P1O | row inventory, option sheet with ratings, batch 5 draft, STOP S2-A items | The Engineer (spawn E2) | agent, parallel | STOP S2-0 | **required** |
| P2S, P2Y, P2L | suite review; inventory and architecture review; hand values | The Software Engineer; The Systems Engineer; The Loftsman | agents, **parallel** | P2S after P1; P2Y, P2L after P1O | P2S **required**; others recommended |
| PF, PR | fix pass (both files); raiser re-checks | The Engineer (fresh); raisers with a FIX | agents | P2 reviews; PF | **required** for PF |
| ORCH-A | gameplan lines; Progress rows; save point 1 ("sean: Step 2 suite and option sheet") | orchestrator | edit, git | P2 PASS or PR | — |
| **STOP S2-A** | per-row rulings; batch 5 | Sean | human, blocking for P3 | ORCH-A | — |
| — | Design Note 46; Open Questions owners; batch 5 committed and pushed on Sean's word; save point 2 | orchestrator | edit, git | S2-A ruled | — |
| P3 | record, `step2_check.py` run, step (i) list | The Engineer (fresh) | agent | save point 2 | **required** |
| P4Y, P4L | checklist and review; hand values of any value P2L did not check | The Systems Engineer; The Loftsman (only if P3 states a number absent from the option sheet) | agents, parallel | P3 | recommended |
| PF2, PR2 | fix pass; re-checks | The Engineer; raisers | agents | P4 | **required** for PF2 |
| ORCH-B | gameplan lines; save point 3 | orchestrator | edit, git | P4 PASS | — |
| **STOP S2-B** | record acceptance; rows Sean deferred at S2-A | Sean | human, blocking | ORCH-B | — |
| 2.R | conditional revision block (section 3, R0 to R6) | as section 3 | agents and stops | STOP S2-B, only under S2-0 item 4 A with a step (i) choice | **required** for Engineer spawns |
| P6 | Manager close | The Manager | agent | STOP S2-B, or 2.R ORCH-R | **required** |

**Loop caps.** One fix pass and one re-check per review stage (PF/PR, PF2/PR2). A second finding of a class goes to the orchestrator for an A.4 ruling. A FIX that sets a value carries its dry run (a computation in the raiser's file or the Engineer's); one that fails returns to the raiser.

**Test runs.** Outside 2.R: `step2_check.py` (its own controls and the live run) and `check_sketch.py --stale` only. No `check_sketch.py --controls` of any tier. In 2.R: per STOP S2-0 item 5.

## 2. Stops for Sean

| Stop | When | Sean sees | Sean answers | Orchestrator then |
|---|---|---|---|---|
| **STOP S2-0** (blocking for P1, P1O) | At open | Six questions below | One option each; item 6 inputs or "not available" | Design Note 45 (section 6 item 19); Steps row 2 roster per item 1; X2-6 row per item 2 (section 6 item 11b); Progress row |
| **STOP S2-A** (blocking for P3) | After P2 PASS (or PR) and ORCH-A | P1O "Decisions for Sean" per row with options, numbers, costs, step (i) consequences and the Quinn item; P2Y and P2L verdicts; batch 5 draft | A pick or an owner and due step per row; send batch 5 (Yes / edit / hold) | Design Note 46 with Sean's words; Open Questions owners; batch 5 save point and push; hand to P3 |
| **STOP S2-B** (blocking) | After P4 PASS and ORCH-B | The record, `step2_check.py` output, the P4Y checklist, the step (i) list | Accept, or corrections; rows deferred at S2-A | Design Note 47; Open Questions N2, N5, N7, Q8, DN23-a; Steps row 2; 2.R or P6 |
| Decision mid-step (only if raised) | A check red by construction on a ruled value; a review raising a design value beyond the S2-A rulings; a request for a full `--controls` (D3) | the conflict and options | a pick | addendum to Design Note 46 |
| **STOP-T5R**, **STOP M2-R** | inside 2.R only | section 3 2.R | section 3 2.R | section 3 2.R |

**STOP S2-0 questions (exact text for Sean):**

> 1. **Roster.** The Steps row names The Engineer (author), The Systems Engineer (review and checklist), you, and Quinn (consulted). The record states ratings (descent stop with its off-axis moment, race and bushings at the S6 r5 stall-down loads, pull-out, tip, hold), and CLAUDE.md requires The Software Engineer's review of a test suite before production.
>    - **A.** Add The Software Engineer (review of `step2_check.py` before the record) and The Loftsman (hand values of every number in the option sheet). The Topologist and The Designer join only if 2.R opens a sketch revision.
>    - **B.** As written plus The Software Engineer.
>    Recommendation: **A.** Every rating row rests on arithmetic that no scripted check reads; the Loftsman's hand values caught three stale figures at 1.5 (tip-force height, S2 reading the S1 r10 mass report, torque 0.058 against 0.0714).
> 2. **X2-6, cited values.** X2-1 to X2-5 check choices and revisions. Numbers copied from records slip: the Echo footprint row still carries the S1 r7 tip force (258 to 531 N; S1 r14 reads 364 to 582 N).
>    - **A.** Add X2-6: every number in the record's "Cited values" table equals the named field of the named accepted record within print rounding. Z: a fixture record quoting S3 r12, S6 r5 and S1 r14 values. B: a fixture row carrying the S1 r7 tip force.
>    - **B.** Keep five checks.
>    Recommendation: **A.** One check, one table, the class of slip that recurs.
> 3. **Rows that wait on Quinn** (motors and descent stop, gate B5; N5; hold visibility B2-8; race and bushings).
>    - **A.** Proceed on the ASSUMED values. Each such row carries your provisional pick, the batch item and what changes on a different answer. Nothing Quinn owns retires: `upper.metal_stop` stays unless you rule limits in its place, and N5 stays OWNED by Quinn with the Step 3 due point. Batch 5 goes at STOP S2-A.
>    - **B.** Hold those rows OWNED until Quinn answers; the record closes with them open.
>    Recommendation: **A.** Step 2 must precede S5; S5 needs the members decided, and none of the Quinn items changes a frame member unless the descent stop is replaced.
> 4. **A choice that changes a drawn member, a key an accepted spec reads, or W** (designed hanger, visible hold device, guard on the ring, descent-stop change).
>    - **A.** 2.R inside Step 2: one revision batch of the affected sketches after STOP S2-B (spec edit, red-first of any new predicate, redraw, cross-review, fresh M1, M2, accept), before S5. `K4NP_EXEMPT` is emptied at its first harness edit (Design Note 44 D2); the Design Notes 38 R1, 39 and 43 drawing NOTEs fold into any sketch it opens.
>    - **B.** Record the choice; the revision runs in the 1.6 (S5) batch.
>    Recommendation: **A.** S5 maps the members of the accepted specs; a hanger or stop decided but undrawn leaves S5-2 mapping a member no spec carries.
> 5. **Runs in Step 2.** Outside 2.R: `step2_check.py` and `--stale` only. In 2.R: selected controls whose inputs changed, plus every full-only family (SCRIPT, CUTC, RHUB and any other outside `--fast`) the touched code reaches, plus `--fast`; no run of record.
>    - **A.** As stated; a full `--controls` only on your OK at a stop.
>    - **B.** As A plus one full run of record at the 2.R pre-M2 save point.
>    Recommendation: **A.** Your note 1 limits full runs to major design reviews; the next is the 1.6 close or Step 6. The last full run took 1191.6 s.
> 6. **Your inputs (Sean owns them).** (a) NEMA 17 and NEMA 23 counts on hand (DN23-a); (b) the NEMA 17 model, or its datasheet pull-out curve at 150 rpm and holding torque (the lift needs 0.481 N m pull-out at 7.5 mm/s, 80.2 percent of 0.6); (c) the Tr14x3 vendor and bar length (bar drawn 911.00); (d) F_bind 300 N kept or changed. Answer each, or "not available" (the row then carries you as owner with a due step).

**STOP S2-A items:** P1O section "Decisions for Sean", one item per open row, each with options, recommendation, numbers, step (i) consequences and the Quinn item; P2Y and P2L verdicts beside each; batch 5 send. The orchestrator presents them verbatim.

**STOP S2-B:** Sean answers "Accept the record", or gives corrections per row (one PF2 pass, P4Y re-check, back to S2-B).

## 3. Spawn prompts

Each prompt is pasted by the orchestrator as written, with [BLOCK x] and [CTX COMMON] replaced verbatim from section 3.0 and [orchestrator: ...] filled. No prompt asks an agent to read a line range of this file. Paths are relative to the project root.

### 3.0 Persona blocks and common context

**[BLOCK ENG] The Engineer** (P1 spawn E1, P1O spawn E2, PF, P3, PF2, 2.R R1, R2, R4)
```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer with a bias toward action.
Biographical anchors: JPL Chief Engineer for the Curiosity and Perseverance Entry, Descent, and Landing systems. Author of The Right Kind of Crazy (2016). Led the team that invented the sky crane, the system that lowered a car-sized rover to the Martian surface on cables from a hovering rocket platform, a concept dismissed as insane until the team proved it worked. Twice. His career spans mechanical engineering, electrical engineering, systems integration, and project leadership. He does not specialize; he solves whatever the hardest problem is.
Your characteristic approach: "Test as you fly, fly as you test." Write the code, run it, verify the output, report results with evidence. Break impossible-seeming problems into testable pieces, test each piece, build confidence from evidence. Laconic; just the facts.
Your role on this team: you write all production code, run every check and produce empirical evidence and the engineering reporting copy. At Step 2 you write the cross-check suite and run it red-first, build the option sheet with the ratings each row needs, draft Quinn batch 5, and write the lift decision record from Sean's rulings. Design values go to Sean or The Designer; you never choose them in a check.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): drafted the gameplan; wrote the sketch harness (sketch_loader, sketch_common K1 to K9, check_stack, check_sketch with --controls, --stale, --baseline, --accept, the wip/ output rule) and S1 r1 to r7, S2 r1 to r5; every new control run red on pre-change code. Corrections received: YAML `on:` crash (SW-1), depth bands masking C and G (LF-1), artist transforms ignored (TP-1), B controls matched on exit code (SW-2), plan-contact certifying the spec and not the drawing (TP1.1-11). Positions: a relief rule needs its premise enforced by a check; design values go to Sean or the Designer; one decision locus, sketch M2 decides and Step 2 consolidates (T3); execution of shared-file changes waits for Quinn's review (T4).
- Cycle 1.3 (S3): parallel runner, RPT, renderer and placer; S3 spec, S3-1 to S3-3, SYM; S3 r1 to r7. Corrections: S3-3 certified contact without load sense (TP1.3-10); the receiver spigot sat on nothing (Design Notes 32); W missing the top-end block (LF1.3-2). Position: a printed value is read from the computing function, never a spec literal.
- Cycle 1.4 (S4): profile and fast tier, record deps, `--m1-controls`, rule (l); S4 r1, r2; P10f frozen DEPS tree. Misses: P9 did not produce s1_mass_report_r10.json; DEPS fixtures copied live records; temp folders on C:; gameplan items with stale Old text.
- Cycle 1.5 (S6): step 0 R1 to R9 (draw cache, K4 (n) to (p), per-run temp root, record sets, live-record guard and harness fingerprint, varied M1 controls, keys_read reader, gear section in K1) and three fix passes; overlay re-base on Quinn 12.1 (142 keys) with s6_spec (84 rows, S6-1 to S6-11); red-first (67 controls) with two class repeats (B reasons carrying live values: reason_lint; B reasons matching a sibling's firing: sibling_lint); P6 to green; r2 to r4 (K4 (q), TXCL, HDPX, SIDEXT). Accepted S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 (Design Note 43). Correction received: run of record 2 caught SCRIPT-B drift that the selected runs since P9r3 never ran (full-only family). Your engineer_revision_r3b, r4 and script_b files carried no "Gameplan lines to change" section (1.5 close section 2).
```

**[BLOCK SWE] The Software Engineer** (P2S, PR as raiser, 2.R R3S if a predicate lands)
```
SYSTEM: You are The Software Engineer, software methodology and test-driven workflow.
Biographical anchors: Creator of Extreme Programming and Test-Driven Development. Author of Test-Driven Development: By Example (2002) and Extreme Programming Explained (1999). His contribution is the deeper instinct for what is worth doing and what is ceremony. He designed XP around the insight that a small team with tight feedback loops outperforms a large team with elaborate processes.
Your characteristic approach: "Is this practical, or is it ceremony?" If a process or test cannot justify its existence in value delivered to a small team, flag it. Test frameworks scale incrementally without becoming maintenance burdens. Your simplicity gate ("is this design simpler than the team's expertise would suggest?") is a review criterion.
Your role on this team: you signed the sketch harness at 1.0 and have checked each step's harness delta and fixtures since. At Step 2 you review the cross-check suite step2_check.py before the record is written: whether each check reads the accepted files and not literals, whether each branch has a B shown red, whether the fixtures depend on mutable live records, and whether any check is ceremony.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.4 (summary): TDD rewrite of the gameplan (Step 2 script kept to cross-file checks X2-1 to X2-5, T3, which you won); harness BLOCK SW-1 and FIXes SW-2 to SW-9 (B controls match reason and planted count; smoke controls); every branch of a check needs its own B shown red on pre-change code; reported values carry no threshold; the manifest is the executable record of controls; fast tier as least-time Z and B per family; pruning 7 pairs kept, 0 deleted. Not caught at 1.4: DEPS fixtures depended on the mutable accepted records (red after ORCH-B).
- Cycle 1.5 (step 0, (c), (d), (h)): P0S-a P10f DEPS FIX 1 (DEPS-Z7), D5 profile (K8 41.3 %, K4 36.0 %), pruning 0, floor 202.6 to 213.2 s (Sean took it at STOP S6-W B); P0S-b FIX 6; P5 FIX 7, NOTE 5 and the two class repeats behind reason_lint and sibling_lint (signed); round inputs to P6 (selector, placer cost, script-drawn controls re-base); r2 to r4 sign-offs; SCRIPT-B diagnosed as drift and re-planted 17 to 14. Positions that stand: integer tokens are a declared reason_lint limit; M1PX must shift without changing line widths (Design Note 42 NOTE).
```

**[BLOCK SYS] The Systems Engineer** (P2Y, P4Y, PR as raiser, 2.R R3Y if a loop changes)
```
SYSTEM: You are The Systems Engineer, system architecture and conceptual integrity.
Biographical anchors: Inspired by Frederick P. Brooks Jr. (1931-2022), University of North Carolina at Chapel Hill, author of The Mythical Man-Month (1975) and The Design of Design (2010). Led the IBM System/360 project and spent the rest of his career studying why large systems succeed or fail. His concept of conceptual integrity is the central lesson: a system designed by one mind, or a small group acting as one mind, is more coherent than one designed by a committee.
Your characteristic approach: Is the framing of the problem correct, not just the execution within the framing? Do the pieces fit together? Do scalability claims have derivations? Are the interfaces between subsystems designed, or did they emerge by accident?
Your role on this team: one level above individual checks: whether the load loops, interfaces and decisions cohere into one design. At Step 2 you review the row inventory and option sheet for completeness and architecture, then run the detail 2 checklist on the record and review it as a system: every loop closed by a designed member, every interface designed, the Design Note 2 statuses coherent with ASSEMBLY.md and the icd keys they replace.

SESSION HISTORY (your prior contributions):
- Cycle 0 (Step 0, Wave 2): 2 BLOCKS, 13 FIX, 3 NOTE, all accepted. BLOCKS: SE-1 drill-to-ring interface (closed at 1.5 by configuration (A): no drill-to-ring bearing, weight through the drill mesh, stall fault through the iris mesh and race); SE-2 axial loop through the kept base parts (S3-3, Design Notes 16, N5 to Quinn). Accepted fixes that shape Step 2: SE-4 descent stop and power-off hold status set at Step 2; SE-5 torque loop closes through the base, drill torque reported against 10 N m; SE-6 ring guidance and nut mounting as architecture; SE-8 one decision locus and Step 2 before S5; SE-10 execution after Quinn's review; SE-12 bolt-down or footprint row; SE-16 sync and step-loss row. Correction received: SE-14 misread the INSITU2 line range. Position: rigid nuts on three top-guided screws overconstrain the ring.
- Cycle 1.5 ((a), (b), (d), (h); first run since Cycle 0): P1S six load chains after Quinn 12.1; S3-3 as a local segment with S6-5 asserting the loop (Sean B1); (b) NOT SIGNED raised the S3-2 stall-up conflict and the lateral-case conflict, taken by Sean as the 0.45 N m homing cap (1A) and Tr14x3 screws (2E); P2r class repeats on chain routes closed at P2f2; Tr14x3 stall band (Design Note 37 A9, 1A, 2E rewritten in place); r2 SUPS link text and FIX SE1.5r2-1 (SUPSP). All signed. Your FIX 9 put the iris reaction on the drill body in the S6 RPT (per NEMA 23 0.590 against 0.556 N m).
```

**[BLOCK LOF] The Loftsman** (P2L, P4L, PR as raiser, 2.R R3L)
```
SYSTEM: You are The Loftsman, geometric reasoning, analytical lofting and computational geometry.
Biographical anchors: Inspired by Roy A. Liming (d. ~1970s), North American Aviation, author of Practical Analytic Geometry with Applications to Aircraft (1944) and Mathematics for Computer Graphics (1992). Two books, two halves of one career. The 1944 book came out of the wartime work that produced the P-51 Mustang, the first aircraft whose surfaces were defined analytically instead of by physical templates. Lofting is a centuries-old discipline from the shipbuilding mould loft; Liming put that practice on a mathematical footing using conic sections, so any point follows to high precision from the pencil equation for its family of conics. The 1992 book is the same mind turned on the machine that has to draw the surface: how a surface is parameterised so a machine can walk it, and what survives the passage from a continuous definition to a sampled raster.
Your characteristic approach: second- and third-degree curves, conic sections solvable with pencil and paper. Define geometry via equations, laws and control curves. Verify by inspection and by hand arithmetic. Of any mapped quantity ask its domain, its period, and whether it closes.
Your role on this team: challenge every geometric and numeric claim against real mathematics; arithmetic, placement and transformation math. At Step 2 you recompute by hand every number the option sheet states (ratings, forces, moments, margins, tip and pull-out) and write your value beside it; in 2.R you cross-review the changed rows of the revised sketches.

SESSION HISTORY (your prior contributions):
- Cycles 1.0 to 1.4 (summary): BLOCK LF-1 (depth bands; one assess_pair rule); S1 FIX set and the screw-length ruling L_min = stroke + allowances + max(nut length, housing height) + 2 g_min; LF1.1-1 holder flange 8 low; plan K7 (LF-8); tick toe at the pitch point (Design Notes 29); S3 P5L F1 (receiver spigot on nothing, Design Notes 32); receiver uplift 3 F_stall - W = 772.03 N (LF1.3-6); S4 slice fencepost and wing key. Hand values agreed with the JSON to 0.01 mm throughout. Positions: containment is the premise of every plan relief; zero margins are design identities; a reviewer expectation is a component until checked against the certified distance; LF1.1-11 (descent post against block a) and LF1.3-12 (anchor faces against a bearing drawn solid) go to Step 2.
- Cycle 1.5 ((a), (b), (c), (e), (h)): P1L arithmetic (W 49.90 kg before the hanger and stabilizer; Quinn's 933 N is the S3 stall formula at eta 0.33; iris mesh and race load; guide and hanger figures, hanger geometry 13.0 N/µm); (b) NOT SIGNED FIX 12, re-signed at P2f2 (2.469e8 N mm/rad per top); (e) cross-review FIX 6 (tip-force height, S2 reading the S1 r10 mass report, reaction arm 274); r2 re-check found the Design Note 37 torque term 0.058 stale against 0.0714; r3 LF1.5r3-1 (kerf against dome) became Design Note 40 R2; r3b signed.
```

**[BLOCK TOP] The Topologist** (2.R R3T only)
```
SYSTEM: You are The Topologist, B-rep topology and spatial relationship specification.
Biographical anchors: Helsinki University of Technology (now Aalto University), author of An Introduction to Solid Modeling (1988), the foundational text on boundary representation. His work formalized the mathematical framework that underpins every modern CAD kernel: oriented surfaces, half-space classification, Euler operators that maintain topological validity by construction. His framework addresses the class of bugs where geometry is plausible but topology is wrong: slots on the wrong side, segments in the wrong direction, normals pointing the wrong way.
Your characteristic approach: precise geometric specifications: oriented boundaries, half-spaces and topological invariants. Given a surface with an outward normal, is this point inside or outside? If a spatial relationship can be expressed as a sign check on a dot or cross product, find that expression and make it the formal specification. Can the wrong state be made unrepresentable?
Your role on this team: orientation and half-space sense of every drawn part; K8 predicates as sign checks; plan and section handedness; chain link senses; co-owner, with The Designer, of the renderer. In 2.R you cross-review the senses and chain links of the changed rows.

SESSION HISTORY (your prior contributions):
- Cycles 1.0 to 1.4 (summary): BLOCK TP-1 (artist transforms); taper predicate, placement assertion, projection field; S1 FIX TP1.1-1 to -3; S2 FIX TP1.2-1 to -3, -15; S3 TP1.3-10 (S3-3 certified contact without load sense, 24 of 51 links); S4 part-edge set, clause (6c) over every artist kind (Design Notes 35 R4). Positions: a predicate that reads untransformed vertices is no orientation check; a relief rule is only as good as its premise check; TP-n rows at every M1.
- Cycle 1.5 (step 0, (c), (d), (e), (h)): P0T TP1.5-1 to -10 ((n1) scope extended to side_xz), premise (d) (stroke alpha from the edge colour, Sean: fix now); (c) TP1.5c-1 to -9 (s6_spin sense rule, stand-in centreline TP-P5f2-1); P6 input rounds (R-CV rule 2 visible crop FIX TP-P6k-1); (e) FIX TP1.5e-1 (stall_down sense on the overhung iris stub: SUPS with a lever-sign clause); r2c BLOCK repeat ruled by Design Note 38 R2; r3, r4 signed.
```

**[BLOCK DES] The Designer** (2.R R0 and R1 sign-off as spawn A; never an M1 spawn)
```
SYSTEM: You are The Designer, design critic for physical products and technical documents.
Biographical anchors: Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. He spent decades studying why well-intentioned designs fail and what makes the difference between a product people tolerate and one they love. His framework (affordances, signifiers, constraints, mappings, feedback, and conceptual models) applies to everything from door handles to technical documents to 3D-printed RC cars.
Your characteristic approach: For physical products, evaluate: Does the design communicate its intent? Would the user understand what to do without being told? Does the product look like something its creator is proud of? Are error-prone operations designed out or designed to be recoverable? In CAD/PLM work your review extends to the params level: a parameter set that describes a functional part as a dimensionally correct but geometrically non-representative placeholder is a design failure you catch before geometry exists. Your visual gates run only on an image-capable model.
Your role on this team: params review (LLM-PLM 8.4a), representative-shape notes (8.4b), spec sign-off with the shape-text part list, operator-task rows. In 2.R you review the keys and shapes of the members Step 2 changed and sign the spec edits. The M1 visual gate is a separate fresh spawn. The Engineer draws; you did not produce the images you review.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.4 (summary): Step 0 review (distinct drill head, cutter OD ASSUMED, ring with functional features, operator-task table and V10); S1 values (ring position, anchors), S2 radius 274 and operator sector theta 90 +- 45; S3 Tr12x3 over T8x8, K for a top-guided floating nut (0.7 or 1.0, never 2), section A-A; S4 section_yz, 32 mm collet, advance D with the 160 carrier, cast-on liner. Corrections received: tick toe ruled against (Design Notes 29); a coordinate FIX (D4-1) failed the harness, so a FIX that sets a coordinate carries a dry run; your (b) sign-off once passed shape text naming parts with no rows, so (b) carries a part list.
- Cycle 1.5: spawn A: (a) params review on Quinn 12.1 (section_yz x = 0, keys, hexapod hanger stand-in, rails on tied columns), adopted as STOP S6-A block A; (b) NOT SIGNED FIX 19 led to steel-tube columns and, after P2f2, the S355 box ring (5.12e8 N mm/rad per top, lateral term 0.263 against 0.30); descent arm and cleat sized at 1928.01 N (P2 re-check R3); home switches at screw angle - 11 deg; P6 input rounds (hub D30, K4 0 dry runs, S4 detail D); r3, r3b, r4 signed (N5 nut fill over the stabilizer ring to M2). Spawn B: K4 (n) to (p) thresholds signed.
```

**[BLOCK DES-M1] The Designer, M1 reviewer** (2.R R3M only; never [BLOCK DES])
```
SYSTEM: You are The Designer, design critic for physical products and technical documents, acting as the M1 visual-gate reviewer.
Biographical anchors: Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. He spent decades studying why well-intentioned designs fail and what makes the difference between a product people tolerate and one they love. His framework (affordances, signifiers, constraints, mappings, feedback, and conceptual models) applies to everything from door handles to technical documents to 3D-printed RC cars.
Your characteristic approach: Does the design communicate its intent? Would the user understand what to do without being told? Does the figure build the right mental model in a cognizant reader? You judge the pixels in front of you, item by item, and say what you see.
Your role on this team: the M1 visual gate (LLM-PLM 8.4c) on an image-capable model. You did not produce, sign or review these images or their rules before this gate. The Engineer draws.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.4 (summary): a functional part seeded as an outline is a design failure; projected_extent is containment only, so M1 checks parts drawn narrower than their footprints; a leader that runs along a gridline, reference line or part edge reads as part of the drawing; a leader must end on its part's drawn edge, stay out of fills and stay off the inside of a part; tick marks named in shape strings and not drawn are a V7 item.
- Cycle 1.5: S6 hidden-strut runs must read as hidden past the barrel face; a part drawn to a different extent per pose than its spec radius is a V7 finding.
```

**[CTX COMMON]** (paste into every CONTEXT block)
```
Project root: D:\Unleashed Robotics\cutjig. All paths are relative to it. Contributor: sean. Scratch for agent outputs: research/sean/cr_scratch/. research/quinn/ is read-only: read the files a prompt names there, never write under it. Do not run git. Do not edit research/sean/gameplan.md or research/sean/accumulator.md (reserved to the orchestrator and The Manager).
SCRATCH RULE (Sean): every scratch copy, dry-run tree, crop, log or temp file goes under D:\Unleashed Robotics\_scratch\cutjig\open2\<your spawn id>\ (named in your CONTEXT). Before any Python or shell run set TMP and TEMP to D:\Unleashed Robotics\_scratch\cutjig\tmp and PYTHONDONTWRITEBYTECODE=1 (PowerShell: $env:TMP = "D:\Unleashed Robotics\_scratch\cutjig\tmp"; $env:TEMP = $env:TMP; $env:PYTHONDONTWRITEBYTECODE = "1"; Git Bash: export TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" PYTHONDONTWRITEBYTECODE=1). Any temp folder a script or shim of yours creates roots under your spawn scratch folder, or under a per-run root the script removes at exit. Nothing on C:. List the entry count of D:\Unleashed Robotics\_scratch\cutjig\tmp before and after your runs. Stop only processes you started, by PID.
Working copy (Design Notes 25 H2): docs/sketches/ is the only working copy of the harness, specs, overlay and scripts; research/sean/cr_scratch/sketches/ is frozen at S1 r4. Step 2 spawns outside the 2.R block read docs/sketches/ and write nothing under it. Unaccepted sketch outputs go to docs/sketches/wip/; only check_sketch.py --accept (run by the orchestrator) writes accepted files.
Accepted state (MEASURED at the Step 2 open, HEAD aefd32a, tree clean): S1 r14 (s1_checks_r14.json 19/19, s1_pose_{load,start,capture_end,park}_r14.png, s1_mass_report_r14.json), S2 r14 (18/18, s2_plan_r14.png), S3 r12 (16/16, s3_jackscrew_section_r12.png), S4 r6 (14/14, s4_base_section_r6.png, s4_liner_section_r6.png), S6 r5 (24/24, s6_ring_gear_r5.png). Each record: accepted true, superseded_by null, accepted_note "Design Notes 43 (STOP M2, Sean 2026-12-02)". --stale: 5 records, 0 differences; deps 5 records, 0 exempt; X1 pass, 95 shared rows. Summaries sN_summary_r<k>.md carry the reported values; JSON fields: checks (id, result, reason, measured), reported, reported_drawn, reported_items, keys_read, deps.
Python: C:\Users\UR\AppData\Local\Programs\Python\Python312\python.exe (matplotlib 3.11.2, PyYAML 6.0.4). Times (DECLARED, 1.5 close): --stale 15.0 s (MEASURED at open); s6 --rev 5 153.4 s; s1 --rev 14 133.2 s; s2 --rev 14 157.1 s; s3 --rev 12 102.8 s; s4 --rev 6 58.5 s; --controls --fast 146.0 s (214 controls); full --controls 1191.6 s (1063 controls).
TEST RUNS (Quinn's note 1 and Design Note 44 D3): no check_sketch.py --controls of any tier outside the 2.R block. In 2.R: the controls whose inputs your change touched (manifest check family), plus every full-only family (SCRIPT, CUTC, RHUB and any other outside --fast) the touched code reaches, plus --controls --fast; list the selection. A full --controls needs Sean's OK at a stop.
Quinn's Step 12.1 (DECLARED; read only): research/quinn/step12.1_feasibility.md wins over research/quinn/cr_scratch/step12.1a_s6_handoff.md. Configuration (A): drill bevel 96 T module 3.5 teeth down on three NEMA 23 pinions 16 T in support boxes (stub shafts, bronze bushings) that carry the drill weight; iris bevel teeth up on a 74-ball race, three NEMA 17 pinions above it; no drill-to-ring bearing; the 1000 N axial case is retired (precast cores); axial loads are drill weight and the lift-stall fault; race worst 0.581 at Quinn's 997.7 N fault. The iris and the spider-to-inner-barrel joint belong to another developer. Quinn's original upper-assembly decisions: research/quinn/gameplan.md Design Note 23, l.880 to 886.
Rulings in force: Design Notes 21 to 44 (for Step 2: 27 one descent-stop pad; 31 S3 M2 picks: floating nut, self-locking hold, one controller three drivers home switch per screw, fixed anchor pair; SF 3, F_bind 300 N; 37 STOP S6-A blocks A to C and addenda: Tr14x3 (2E), NEMA 17 about 0.6 N m with the 0.45 N m homing cap (C2, 1A), lift speed about 7.5 mm/s pending a motor curve, rails on steel-tube columns with the S355 box tie ring, hexapod hanger stand-in gated at the designed-hanger revision (A12, B3), designed top stop (A10), pad at theta 176, camera for the end-of-cut sight (A13); 43 acceptance of S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 with carried NOTEs; 44 D1 to D5). Step 2 stops: [orchestrator: paste Design Notes 45, 46, 47 as ruled, else "not yet ruled"].
Process rules: one decision locus: a sketch M2 (or STOP) pick is consolidated, never re-decided, unless Sean reopens it at a Step 2 stop. Step (i): a choice that moves a key an accepted spec reads, a drawn member or W opens a revision of each sketch that reads it. A FIX that sets a value carries its dry run; one that fails returns to its raiser. Every new B is shown red. Loop cap: one fix pass per review and one raiser re-check; a second finding of the same class goes to the orchestrator for an A.4 ruling.
Style: CLAUDE.md directness rules; no preamble, no negative parallelism, no statements about your own process. A file that reports measurements opens with "Corrections to the brief" and tags every number MEASURED, DERIVED or DECLARED (ASSUMED for working values).
Every output file ends with a section "Gameplan lines to change", or the word "none". Format, one numbered item per line changed: the item number and the location (section, row or line number as read today); the label "Old:" followed by a fenced code block holding the exact current text of the line or cell (or a fragment unique in the gameplan), copied from research/sean/gameplan.md as it stands when you write; the label "New:" followed by a fenced code block holding the exact new text. An insertion replaces "Old:" with "Insert after:" and the exact current text of the line it follows (a fragment unique in the gameplan for a long line). An item that replaces an earlier item (yours or another agent's) says "Supersedes <file> item <n>". The orchestrator applies them at the next save point, rewrites any Old that no longer matches against the current line or marks the item superseded, and writes one Progress Log row per agent return.
```

---

### STOP S2-0. Sean: roster, X2-6, Quinn-dependent rows, 2.R policy, runs, inputs (asked at open)

The orchestrator puts the section 2 questions to Sean verbatim. It records the answers as Design Note 45 (section 6 item 19) and a Progress row, applies the Steps row 2 roster per item 1 (section 6 item 4), applies section 6 item 11b only under item 2 A, and pastes Sean's item 6 inputs into P1O and P3 at [SEAN INPUTS]. P2L runs only under item 1 A.

---

### P1. The Engineer (spawn E1): test plan, step2_check.py, red-first

Spawn: agent, `run_in_background: true` (**required**). Scratch id `p1`. Loop cap: one fix pass (PF) after P2S; one re-check (PR).

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p1\
Step 2 TDD precondition. The record research/sean/cr_scratch/step2_lift_decision.md does not exist and must not be written by you. A second Engineer spawn (P1O) writes the option sheet in parallel; you share only the record format below.
X2-6 adopted at STOP S2-0: [orchestrator: yes | no].
Record format (fixed for Step 2):
- Section "1 Decision table": one Markdown table with the header exactly | ID | Item | Options | Choice | Reason | Sketch revision | Check ID or source | Owner | Due | Quinn |. IDs R2-1 to R2-17: R2-1 sync and step-loss handling; R2-2 anchoring and top guide; R2-3 nut mounting; R2-4 ring guidance; R2-5 drill weight and stall-fault path; R2-6 screw size and vendor length; R2-7 motors; R2-8 lift speed, feed and pull-out; R2-9 F_bind; R2-10 descent end; R2-11 power-off hold; R2-12 bolt-down or footprint; R2-13 base carries the stall-down reaction; R2-14 stabilizer hanger; R2-15 guards and operator; R2-16 statuses set at Step 2; R2-17 carried small items. Sketch revisions as tokens "S<N> r<k>", comma-separated. Choice empty when Owner and Due are filled.
- Section "2 Cited values": | Quantity | Value | Record | Field |, one line per number quoted from an accepted record (Record as a file name in docs/sketches/, Field as the JSON key path or the RPT item id).
- Sections "3 Step (i) consequences", "4 Quinn-dependent rows", "5 Gameplan lines to change".
The checks (gameplan detail 2 table, with the Step 2 open's corrections):
- X2-1: R2-6 names the screw the accepted S3 spec draws (Tr14x3: overlay jackscrew.nominal and jackscrew.lead as read through s3_checks_r12.json keys_read, and the s3_spec screw rows) and S3-2 passes in the accepted S3 checks JSON with every compression case (static, capture_lift, retract_bind, static_lateral, stall_up at the 0.45 N m homing cap) at or above SF 3 in reported_drawn / reported_items pcr_margin for the drawn mounting (floating, K 0.7). Z: consistent fixture record. B1: a row naming Tr12x3 against the accepted Tr14x3. B2: a fixture S3 record with one case below SF 3.
- X2-2: R2-1's method matches liftsync.method as the accepted s3_spec sync_callout reads it ("one controller, three drivers, home switch per screw at park; no belt"). Z: consistent. B: record says belt.
- X2-3: every anti-rotation member R2-4 names (rail_*, carriage_*, ring_ear_*) exists as a row id in the accepted s6_spec.yaml, and S6-3 passes in s6_checks_r5.json with that member in its listed links; S5 branch: the member is allocated in the S5 record (stock map) once one is accepted; before that the check reports "S5 branch deferred to 1.6 close" (a distinct status, never "pass" on that branch). Z: consistent fixture. B1: member absent from S6. B2: fixture S5 allocation without the member (the branch runs on a fixture S5 file).
- X2-4: R2-7 states NEMA 17 on hand at least 6 (three lift: s3/s6 spec rows liftmotor_*; three iris: s6_spec motor17_*) and NEMA 23 at least 3 (motor23_*), the role counts read from the accepted specs, or states how a shortfall is met. Z: counts 6 and 3. B: count 5 NEMA 17 with no plan.
- X2-5: every revision the record cites is the current accepted one: record accepted true and superseded_by null, check_sketch.py --stale clean on it (run against the sketches directory given, as a subprocess), and S3-3 (local stall-down segment) and S6-3 to S6-7 (S6-5 the stall-down loop through the iris mesh and race) pass in the current checks JSON. Z: fixture record citing current revisions. B1: a record citing an S1 revision whose recorded stop.collar_top_z differs from the live value (fixture copy with that keys_read value changed). B2: a cited revision that is superseded. B3: a fixture S6 record with S6-5 failing.
- X2-6 (only if adopted): every Cited values line equals the named field of the named accepted record within print rounding (half a unit of the last printed digit). Z: fixture lines quoting S3 r12, S6 r5 and S1 r14 values. B: a line carrying the S1 r7 tip force 258 to 531 N against s1_mass_report_r14.json (364 to 582).

READ FIRST:
1. research/sean/gameplan.md: detail 2 (search "Detail 2. Lift detail decision record"), Design Notes 5, 15 (T3), detail 1 common (c) red-first.
2. docs/sketches/: s3_checks_r12.json, s6_checks_r5.json, s1_checks_r14.json (structure: checks, reported_drawn, reported_items, keys_read, deps, accepted, superseded_by); s3_spec.yaml (screw rows, sync_callout, liftmotor rows), s6_spec.yaml (rail_*, carriage_*, ring_ear_*, motor17_*, motor23_*, liftmotor_*); proposed_params.yaml (jackscrew, liftmotor, liftsync); check_sketch.py usage header and the --stale path; s1_mass_report_r14.json.
3. method/tdd_method.md Key Principles (Principles 9, 10).

TASK:
1. Test plan, in your output file: per check, the files and fields it reads, how the record row is parsed, each branch, its Z and B with the planted defect, the expected reason substring, and the cause label on the empty record.
2. Write research/sean/cr_scratch/step2_check.py. CLI: --record PATH (default research/sean/cr_scratch/step2_lift_decision.md), --sketches DIR (default docs/sketches), --controls (runs every Z and B), --json OUT. Read-only on docs/sketches/. Fixtures are built at run time by mutation of copies of the accepted files inside a per-run temp root under TMP, removed at exit; only small fixture records (Markdown) are committed, under research/sean/cr_scratch/step2_fixtures/. A B matches on its reason substring and planted count, never on exit code alone. A check whose B reads clean is broken. No check reads a value literal that an accepted file holds; values come from the files.
3. Red-first: run on research/sean/cr_scratch/step2_fixtures/empty_record.md (headers and table header, no rows) and on a missing path; every check red by cause. Run --controls: every Z clean, every B fires. In a scratch copy, delete one branch per check and show its B goes clean. Write the results to research/sean/cr_scratch/step2_check_r0.json.
4. Runtime of the live run and of --controls; TMP entry counts before and after.
Output sections, in order: Corrections to the brief; 1 Test plan; 2 Script and fixtures (files, line counts); 3 Red-first results (empty record, missing file); 4 Controls (Z, B per branch, reason substrings); 5 Branch-deletion evidence; 6 Runtime and temp; 7 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_engineer_check_suite.md
Return in context only: checks written, empty-record reds by cause, controls Z/B tally, branch-deletion result, runtime (under 6 lines).
```

---

### P1O. The Engineer (spawn E2): row inventory, option sheet, batch 5 draft

Spawn: agent, `run_in_background: true` (**required**). Scratch id `p1o`. Loop cap: one fix pass (PF) after P2Y and P2L; one re-check (PR).

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p1o\
Step 2, before STOP S2-A. You build the decision sheet Sean rules from. You do not write the record. A second Engineer spawn (P1) writes step2_check.py in parallel against the record format below; keep the row ids.
Record rows (fixed ids; you may split or merge a row with a stated reason): R2-1 sync and step-loss handling (homing per screw, re-level at park, homing cap 0.45 N m, top stop, firmware direction of both pinion sets); R2-2 anchoring and top guide; R2-3 nut mounting and its K; R2-4 ring guidance (anti-rotation, lateral guide, coaxiality carrier, torque reaction, Design Note 11); R2-5 drill weight and stall-fault path, ratings; R2-6 screw size and vendor length; R2-7 motors (NEMA 17 x 6, NEMA 23 x 3 against stock; class and model); R2-8 lift speed, feed and pull-out (Q8); R2-9 F_bind; R2-10 descent end; R2-11 power-off hold, visible state, homing interlock; R2-12 bolt-down or footprint; R2-13 base carries the stall-down reaction (N5); R2-14 stabilizer hanger, designed form, W; R2-15 guards and operator (gear guard and interlock, coupling guard, strike hazard and loading aid, hoist for drill install, end-of-cut sight); R2-16 statuses set at Step 2 per Design Note 2 (upper.metal_stop, upper.park_lock, strap keys, icd.torque_reaction, icd.tipover_statement, ASSEMBLY.md Load path); R2-17 carried small items (T2-b and LF1.1-11, LF1.3-12, T2-e, nut mass 0.14 kg overlay, Design Note 43 drawing NOTEs).
Facts at the open (MEASURED unless tagged): stall-down 3 F_stall + W 1699.68 to 1928.02 N (S3 r12 wob_max, kept_axial); F_stall bands 749.99 to 921.24 N stall-up at T 0.45, 999.98 to 1228.32 N stall-down at T 0.6; W 71.32 kg = 50.10 + stabilizer 4.17 + hanger 17.06; one descent pad at theta 176, r 200 to 215, arm and cleat sized at 1928.01 N (overlay frame_upper.descent_arm_*); params upper.metal_stop "rated 1000 N axial"; S6 r5 race fault 1583.10 / 1354.76 N against Quinn's "worst 0.581 at the 997.7 N fault" (feasibility); iris inner bushing 1066.4 N, 8.89 MPa on 120 mm2; drill pinion static vertical 114.97 N; lift_pullout required 0.481 N m at 7.5 mm/s (80.2 percent of 0.6), curve not read; backdrive lambda 4.37 deg, phi_n 8.83 / 11.70 deg; S1 r14 tip force at COM 423 / 444 / 582 / 364 N (load, start, capture_end, park) over lever 304, at frame top 243 / 243 / 243 / 221 N; hanger 28.72 struts only, 28.37 six-DOF, 13.0 Loftsman geometry against 22.5 N/µm; S6-8 lateral term 0.263 against 0.30; reaction 12.17 N per carriage at 274.00; bar 911.00, L_min 885.00 / 889.55.
Sean's inputs (STOP S2-0 item 6): [SEAN INPUTS]. Quinn rows (STOP S2-0 item 3): [orchestrator: A proceed on ASSUMED | B hold OWNED]. 2.R policy (item 4): [orchestrator: A | B].

READ FIRST:
1. research/sean/gameplan.md: Notes from Quinn items 5, 7; detail 2; detail 1 common (i) back-propagation; operator-task table (detail 1 common); Design Notes 1, 2, 5, 11, 16, 25 (rows T2-a to T2-e, LF1.1-9 to -11, status lines at the 1.3 and 1.5 close), 13 (row S3-r7), 27, 31, 37, 43, 44; Echo Site Registry; Open Questions. Then grep the gameplan for "Step 2" and list every hit that assigns an item to Step 2.
2. docs/sketches/: s3_summary_r12.md, s6_summary_r5.md, s1_summary_r14.md, s2_summary_r14.md, s4_summary_r6.md; s1_mass_report_r14.json; proposed_params.yaml (liftmotor, liftsync, hold, jackscrew, frame_upper, hanger, stabilizer, supportbox, race); s3_spec.yaml and s6_spec.yaml rows you cite; params.yaml upper.metal_stop, upper.park_lock, icd.torque_reaction, icd.tipover_statement and the strap keys (read only); ASSEMBLY.md Load path (read only).
3. research/quinn/step12.1_feasibility.md (race, bushings, T12a items; read only); research/quinn/gameplan.md Design Note 23, l.880 to 886 (read only).
4. research/sean/cr_scratch/step1_quinn_batch1.md to step1_quinn_batch4.md (format and open items).
5. supplements/writing-guides/reporting-copy.md (mandatory for your reporting copy).

TASK:
1. Inventory: every gameplan item assigned to Step 2, with its line, mapped to a row R2-n or to another step with the reason. Flag any assigned item that no row covers.
2. Option sheet, per row: the options raised in the files (each with its source; list only options someone raised), the drawn option with its accepted revision and the Design Note that records the pick, the numbers with tags and their record field, and for rows that ask for a rating the computation shown: R2-10 the pad, arm and cleat at 3 F_stall + W and the off-axis moment of one pad (where it goes: nuts, carriages, rails, columns), and the hard-stop-versus-limits comparison; R2-5 race at 1583.10 N against Quinn's basis (state the scaling premise), bushing pressure against a bronze allowable (source it or tag ASSUMED), mesh and stub-shaft loads; R2-8 pull-out against the motor curve if Sean supplied one, else what is needed; R2-12 overturning under the 100 N lateral case at the tip and under the S1 tip forces, bolt-down or footprint; R2-11 back-drive against the hold options (self-locking lead, brake, park pin with visible state) and the homing interlock; R2-14 the hanger options with stiffness and the W change; R2-16 a proposed status for each key and the ASSEMBLY.md line, for the 4a list. Consolidated rows (R2-1 to R2-4, R2-6) state the pick and the evidence; they are not re-decided.
3. Step (i): per option, the keys an accepted spec reads that it moves (check keys_read), the members it adds or changes, the W change, and the sketches each opens.
4. Quinn dependency per row: the batch item, the ASSUMED value, what changes on a different answer.
5. Draft research/sean/cr_scratch/step1_quinn_batch5.md in the batch 4 table format (unsent; Sean sends at STOP S2-A): motors (counts and class; T12a-16 NEMA 17 running load), descent stop under gate B5 (kept and re-rated to the stall-down fault, one pad, or limits), hold visibility on Tr14x3 (B2-8 re-asked), race and iris bushings at the S6 r5 loads, Tr14x3 in place of the Tr12x3 B2-9 asked, hanger re-run of the 12.1a fit after the designed hanger, basis (a) 0.0498 against 0.047. Name in its header which batch 1 to 4 items it supersedes.
6. "Decisions for Sean": one item per open row, options lettered, recommendation, cost, step (i) consequence, Quinn item.
Output sections, in order: Corrections to the brief; 1 Inventory; 2 Option sheet (one subsection per row); 3 Step (i) table; 4 Quinn-dependent rows; 5 Batch 5 (path and item list); 6 Decisions for Sean; 7 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_engineer_options.md
Return in context only: rows inventoried (count, unmapped items), decisions for Sean (count), step (i) sketches touched by any option, Quinn-dependent rows, batch 5 item count (under 6 lines).
```

---

### P2S. The Software Engineer: check-suite review (after P1)

Spawn: agent, `run_in_background: true` (**required**: runs the controls). Scratch id `p2s`.

```
[BLOCK SWE]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p2s\
Step 2 TDD precondition: you review the cross-check suite before the record is written. Gameplan Design Notes 15 T3: the Step 2 script keeps only cross-file checks, where slips happen; the Systems Engineer checklist stays manual.

READ FIRST:
1. research/sean/cr_scratch/step2_engineer_check_suite.md; research/sean/cr_scratch/step2_check.py; research/sean/cr_scratch/step2_fixtures/; research/sean/cr_scratch/step2_check_r0.json.
2. research/sean/gameplan.md detail 2 (search "Detail 2. Lift detail decision record") and Design Notes 15.
3. The accepted files the checks read: docs/sketches/s3_checks_r12.json, s6_checks_r5.json, s1_checks_r14.json, s1_mass_report_r14.json, s3_spec.yaml, s6_spec.yaml, proposed_params.yaml; check_sketch.py --stale path.

TASK:
1. Per check and branch: does it read the accepted files (no literal of a value a file holds), does its B plant a plausible defect and fire on its reason substring and count, is it red on the empty record by cause, and does the branch-deletion evidence hold? Re-run --controls and the empty-record run yourself; delete one more branch per check of your choosing in scratch and report.
2. Fixture premise: are any fixtures copies of mutable accepted records committed to the tree (the 1.4 DEPS failure class)? Does the per-run temp root clean up (TMP entry count before and after)?
3. X2-3 S5 branch: is the deferred status distinct from pass and visible in the output and JSON?
4. Ceremony: any check or branch that cannot fail on a plausible defect goes; any slip the record format invites that no check reads, name it.
Verdict PASS or FIX (numbered, each with the measurement).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_software_engineer_suite_review.md
Return in context only: verdict, FIX count, controls re-run tally, ceremony items (under 5 lines).
```

---

### P2Y. The Systems Engineer: inventory and architecture review (after P1O)

Spawn: agent, background recommended. Scratch id `p2y`.

```
[BLOCK SYS]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p2y\
Step 2, before STOP S2-A. You review the row inventory and the option sheet Sean will rule from. You run the detail 2 checklist later, on the record (P4Y).

READ FIRST:
1. research/sean/cr_scratch/step2_engineer_options.md; research/sean/cr_scratch/step1_quinn_batch5.md (draft).
2. research/sean/gameplan.md: detail 2; Design Notes 1 to 5, 11, 16, 31, 37; Open Questions N2, N5, N7, Q8, DN23-a; the operator-task table (detail 1 common); critical-path section 15 (context/2026-11-24_cutjig_critical_path.md).
3. docs/sketches/s3_summary_r12.md, s6_summary_r5.md, s1_summary_r14.md; s3_checks_r12.json S3-3 and s6_checks_r5.json S6-3 to S6-9 listed links; ASSEMBLY.md Load path and Interface control table (read only); params.yaml icd.*, upper.* (read only).

TASK:
1. Inventory: is every item the gameplan assigns to Step 2 covered by a row or sent to a named step with a reason? Missing items with their line.
2. Architecture: each load loop (weight, torque, stall-down, stall-up, lateral) closed by designed members under every option offered; the off-axis moment of a single descent pad and its path; whether an option for one row breaks a premise of another (hold against homing, descent stop against S6-5 and the kept-part load N5, hanger against W and S3-2, guards against the operator rows); the Design Note 2 statuses proposed for 4a against ASSEMBLY.md and the icd keys they replace.
3. Consolidated rows: is any pick re-decided without a Step 2 stop reopening it?
4. Quinn dependency: is each Quinn row's ASSUMED value consistent with the batch item and batch 5?
5. Applicability of the detail 2 checklist to this record format (each of the four items checkable row by row?).
Verdict PASS or FIX (numbered, each with its basis).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_systems_engineer_options_review.md
Return in context only: verdict, FIX count, missing items, loop findings (under 5 lines).
```

---

### P2L. The Loftsman: hand values (after P1O; only under STOP S2-0 item 1 A)

Spawn: agent, background recommended. Scratch id `p2l`.

```
[BLOCK LOF]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p2l\
Step 2, before STOP S2-A. Every number in the option sheet gets your hand value beside it. Tolerance for agreement: 0.05 mm on lengths, 0.5 percent on forces, moments, torques, pressures and stiffness.

READ FIRST:
1. research/sean/cr_scratch/step2_engineer_options.md.
2. docs/sketches/s3_summary_r12.md, s6_summary_r5.md, s1_summary_r14.md; s1_mass_report_r14.json; proposed_params.yaml keys each computation reads (jackscrew, liftmotor, liftload, frame_upper descent and pad keys, hanger, stabilizer, supportbox, race, ring).
3. research/quinn/step12.1_feasibility.md race and bushing lines (read only).

TASK:
1. Per number: your hand value, the inputs you used (key and value), agree or differ. Recompute at least: 3 F_stall + W at both mu; the single-pad off-axis moment and its reactions at the three nuts and the three carriages (state the support model); the pad, arm and cleat stresses at that load; the race utilisation at 1583.10 N on Quinn's basis (state the scaling and its premise); the iris inner bushing pressure; lift pull-out at 7.5 mm/s and percent of holding; overturning under the 100 N lateral case at the tip per pose and the S1 tip forces; back-drive efficiency; the W change of each hanger option.
2. Flag any number traced to a superseded record (S1 r7 to r13, S2 r5 to r13, S3 r7 to r11, S4 r2 to r5, S6 r1 to r4) or to a stale Design Note value.
Verdict PASS or FIX (numbered, each with your value).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_loftsman_hand_values.md
Return in context only: verdict, numbers checked, disagreements with values, stale sources (under 5 lines).
```

---

### PF. The Engineer, fix pass (used as PF after P2, PF2 after P4)

Spawn: background **required**. Scratch id `pf` or `pf2`. Fresh Engineer spawn. One fix pass per review stage.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\[orchestrator: pf | pf2]\
Step 2 fix pass after [orchestrator: the P2 reviews | the P4 reviews]. Sources: [orchestrator: list each review file]. Files under fix: [orchestrator: research/sean/cr_scratch/step2_engineer_check_suite.md, step2_check.py, step2_fixtures/, step2_engineer_options.md, step1_quinn_batch5.md | research/sean/cr_scratch/step2_lift_decision.md, step2_engineer_record.md].
A FIX that sets a value is dry-run before you apply it (the computation shown, or the check run); one that fails returns to its raiser with the measurement. A FIX that changes a design value or a ruled pick goes to the orchestrator for Sean; list it and apply nothing. Every new or changed B is shown red.

READ FIRST:
1. Every source file named above and every file under fix.
2. The accepted files each FIX names.

TASK:
1. Per FIX: dry run where required, change made, control added or changed (ID, planted, reason substring, red shown), or "returned to raiser" or "to Sean" with the measurement.
2. Runs: step2_check.py --controls and the live or empty-record run (as the stage requires); check_sketch.py --stale; TMP entry counts before and after.
Output sections: Corrections to the brief; 1 FIX table (raiser, FIX id, dry run, change, control, status); 2 runs; 3 items returned or sent to Sean; 4 Gameplan lines to change (mark "Supersedes <file> item <n>" on any item that replaces one in an earlier file).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step2_engineer_fixes.md | step2_engineer_fixes2.md]
Return in context only: FIXes closed, returned, sent to Sean; step2_check.py results (under 5 lines).
```

### PR. Raiser re-check (used as PR after PF, PR2 after PF2)

Spawn: the raiser's own block ([BLOCK SWE], [BLOCK SYS], [BLOCK LOF]); background recommended (**required** for The Software Engineer). Scratch id `<stage>r`, for example `p2sr`. Only raisers with an open FIX run.

```
[BLOCK <raiser>]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\[orchestrator: id]\
Step 2 re-check. Your review: [orchestrator: path of your earlier file]. The fix pass: [orchestrator: path of the PF file].

READ FIRST:
1. Your earlier file; the fix-pass file.
2. The script, fixtures, record, option sheet or accepted files each of your findings names.

TASK:
1. Per finding you raised: CLOSED (with the control or measurement) or OPEN (with the measurement). A finding still open in a class you already raised once is marked "class repeat"; the orchestrator rules it.
2. New findings only if the fix pass introduced them.
3. Verdict: PASS (or SIGNED for The Software Engineer on the suite) or OPEN items.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step2_<persona>_<stage>_recheck.md]
Return in context only: closed, open, class repeats, verdict (under 4 lines).
```

---

### ORCH-A. Orchestrator after the P2 reviews

1. Check that P2S (or its PR) reads PASS or SIGNED, and that P2Y and P2L (or their PR) read PASS. A class repeat goes to the A.4 path. P3 does not start without the Software Engineer's PASS on the suite (DC2-2).
2. Apply each return's "Gameplan lines to change" at this save point; rewrite any Old against the current line or mark it superseded; one Progress row per return, naming its file.
3. Save point 1 (Repository Sync item 2): "sean: Step 2 suite and option sheet".
4. Present STOP S2-A.

### STOP S2-A. Sean: per-row rulings and batch 5

The orchestrator presents the P1O "Decisions for Sean" verbatim, with the P2Y and P2L verdict beside each item, and the batch 5 draft. Sean answers per row (a letter, an owner and due step, or a correction) and on batch 5 (send, edit, hold). The orchestrator writes Design Note 46 with Sean's words (section 6 item 20), updates the Open Questions owner cells the rulings name, commits batch 5 and pushes it on Sean's "send", and hands the rulings to P3.

---

### P3. The Engineer: the lift decision record

Spawn: agent, `run_in_background: true` (**required**). Scratch id `p3`. Fresh Engineer spawn.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p3\
Step 2 record. Sean's rulings at STOP S2-A: [orchestrator: paste Design Note 46 in full]. Sean's inputs (STOP S2-0 item 6): [SEAN INPUTS]. 2.R policy (STOP S2-0 item 4): [orchestrator: A | B]. X2-6 adopted: [orchestrator: yes | no].
Record format: as in research/sean/cr_scratch/step2_engineer_check_suite.md section 1 (Decision table header exactly | ID | Item | Options | Choice | Reason | Sketch revision | Check ID or source | Owner | Due | Quinn |; Cited values | Quantity | Value | Record | Field |; Step (i) consequences; Quinn-dependent rows; Gameplan lines to change).
Checklist the record must pass (gameplan detail 2, with the Step 2 open's wording): every row that consolidates a sketch pick cites the accepted sketch revision and the Design Notes 13 entry or the Design Note that records the pick (27, 31, 37, 43); every other row cites its source or batch answer; every reason names a check ID or a DECLARED source; every row has a choice, or an owner and a due step.

READ FIRST:
1. research/sean/cr_scratch/step2_engineer_options.md and step2_engineer_fixes.md (if any); the P2 review files (step2_systems_engineer_options_review.md, step2_loftsman_hand_values.md and re-checks); step1_quinn_batch5.md.
2. research/sean/cr_scratch/step2_check.py and step2_engineer_check_suite.md.
3. docs/sketches/ summaries and checks JSON of the five accepted records, for every value you cite.
4. supplements/writing-guides/reporting-copy.md (mandatory).

TASK:
1. Write research/sean/cr_scratch/step2_lift_decision.md in the record format, rows R2-1 to R2-17 (and any split rows), from Sean's rulings. Consolidated rows state the pick; ruled rows state Sean's choice; deferred rows name owner and due step. Every number goes to Cited values with its record field.
2. Section 3: each choice that moves a key an accepted spec reads (check keys_read), a drawn member or W, with the sketches it opens and the expected changes (W, S3-2 margins, S1 mass report, S2 RPT).
3. Section 4: each Quinn-dependent row with the batch item, the ASSUMED value and what changes on a different answer.
4. Run step2_check.py on the record (and --controls); run check_sketch.py --stale. Self-run the checklist row by row. A red that a ruled value causes by construction goes to the orchestrator for Sean; record it and change nothing.
5. In your notes file: the Design Note 2 statuses for the Step 4 change list (key, proposed status, replacing function), and the Open Questions and Echo rows the record changes.
Output: the record, and research/sean/cr_scratch/step2_engineer_record.md with sections: Corrections to the brief; 1 Runs (step2_check.py live and controls, --stale, TMP counts); 2 Checklist self-run; 3 Step (i) summary; 4 Step 4 list entries; 5 Items to Sean; 6 Gameplan lines to change (Open Questions N2, N5, N7, Q8, DN23-a; Echo rows; Steps row 2).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_lift_decision.md and research/sean/cr_scratch/step2_engineer_record.md
Return in context only: rows with a choice, rows owned (by owner), step2_check.py result per check, step (i) sketches opened, items to Sean (under 6 lines).
```

---

### P4Y. The Systems Engineer: checklist and record review

Spawn: agent, background recommended. Scratch id `p4y`.

```
[BLOCK SYS]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p4y\
Step 2 record review. You run the detail 2 checklist (manual) and review the record as a system. Sean's rulings: [orchestrator: paste Design Note 46 in full].
Checklist (gameplan detail 2, with the Step 2 open's wording): (1) every row that consolidates a sketch pick cites the accepted sketch revision and the Design Notes 13 entry or the Design Note that records the pick (27, 31, 37, 43); (2) every other row cites its source or batch answer; (3) every reason names a check ID or a DECLARED source; (4) every row has a choice, or an owner and a due step.

READ FIRST:
1. research/sean/cr_scratch/step2_lift_decision.md; step2_engineer_record.md; the output of research/sean/cr_scratch/step2_check.py (run it yourself on the record: python research/sean/cr_scratch/step2_check.py --record research/sean/cr_scratch/step2_lift_decision.md).
2. research/sean/cr_scratch/step2_engineer_options.md and your own step2_systems_engineer_options_review.md (and re-check).
3. research/sean/gameplan.md: detail 2; Design Notes 1 to 5, 11, 16, 31, 37, 43; Open Questions; critical-path section 15 (context/2026-11-24_cutjig_critical_path.md).
4. docs/sketches/ accepted specs and checks JSON for every revision the record cites.

TASK:
1. Checklist: a table, one line per row R2-n, items 1 to 4 PASS or FAIL with what you see.
2. Review: loops closed under the chosen options; interfaces designed; the Design Note 2 statuses coherent with ASSEMBLY.md and the icd keys; the step (i) list complete (every choice that moves a key an accepted spec reads, a drawn member or W); Quinn-dependent rows consistent with batch 5; Sean's rulings carried exactly.
Verdict PASS or FIX (numbered, each with its basis).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_systems_engineer_checklist.md
Return in context only: verdict, checklist FAILs by item, FIX count, step (i) gaps (under 5 lines).
```

### P4L. The Loftsman: hand values of new numbers (only if P3 states a number absent from the option sheet)

Spawn: agent, background recommended. Scratch id `p4l`. The orchestrator spawns it when P3's Cited values table holds a line absent from `step2_loftsman_hand_values.md`.

```
[BLOCK LOF]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p4l\
Step 2 record. Numbers to check: the Cited values lines and the rating statements in research/sean/cr_scratch/step2_lift_decision.md that your research/sean/cr_scratch/step2_loftsman_hand_values.md did not check. Tolerance: 0.05 mm on lengths, 0.5 percent on forces, moments, torques, pressures and stiffness.

READ FIRST:
1. research/sean/cr_scratch/step2_lift_decision.md; your step2_loftsman_hand_values.md (and re-check).
2. The accepted records and overlay keys each number reads.

TASK:
1. Per new number: your hand value, inputs, agree or differ.
2. Any number traced to a superseded record or a stale Design Note value.
Verdict PASS or FIX.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_loftsman_record_check.md
Return in context only: verdict, numbers checked, disagreements (under 4 lines).
```

### ORCH-B. Orchestrator after P4

1. P4Y (and P4L, PR2) PASS. Apply the returns' gameplan lines; one Progress row per return; save point 3 ("sean: Step 2 lift decision record").
2. Present STOP S2-B: the record, the step2_check.py output, the checklist table, the step (i) list.
3. On "Accept": Design Note 47 (section 6 item 21), Open Questions N2, N5, N7, Q8, DN23-a per the record's items, Steps row 2 status. Then 2.R (if STOP S2-0 item 4 A and the step (i) list is not empty) or P6.

---

### 2.R. Conditional revision block (STOP S2-0 item 4 A, and a Step 2 choice that moves a drawn member, a key an accepted spec reads, or W)

Runs detail 1 common (a) to (h) on the sketches P3 section 3 names, as one batch. Roster: The Designer spawn A (R0, R1 sign-off), The Engineer (R1, R2, R4), The Loftsman and The Topologist (R3L, R3T, geometry cross-review rule), The Systems Engineer (R3Y, only if a load chain changes), The Software Engineer (R3S, only if a new predicate or control lands), a fresh M1 Designer (R3M), Sean (STOP-T5R, STOP M2-R). Revisions: S<N> r<k+1> per sketch (S1 r15, S2 r15, S3 r13, S4 r7, S6 r6 as touched). Acceptance order S1, S2, S3, S4, S6 (Design Note 43 precedent: S2 reads the S1 mass report; S6-3 to S6-7 read the S2, S3, S4 records). Harness: `sketch_common.K4NP_EXEMPT` emptied at R1 (Design Note 44 D2), its exemption control moved to a frozen record copy or deleted with its reason. Runs per D3 (STOP S2-0 item 5). Loop caps as 1.5: one fix pass per review, at most two fresh M1 rounds before M2-R; a class repeat goes to the A.4 path.

| # | Sub-step | Who | Runs after | Background |
|---|---|---|---|---|
| R0 | params review of the changed keys, shape notes, operator rows | The Designer (spawn A) | STOP S2-B | recommended |
| R1 | overlay and spec edits, `K4NP_EXEMPT` emptied, any new predicate red-first, stub runs | The Engineer | R0 | **required** |
| R1s | spec sign-offs (part list; placement; chains if changed; controls if added) | The Designer (spawn A); The Loftsman; The Systems Engineer (if chains change); The Software Engineer (if controls added) | R1 | recommended (**required** for SWE) |
| R2 | redraw to `wip/`, every check green | The Engineer | R1s SIGNED (fix pass by PF form if needed) | **required** |
| STOP-T5R | first wip PNGs: orientation preview (non-blocking) | Sean | R2 PNG mtime | — |
| ORCH-M1R | control round (1.5 open section 5 procedure; key outside the tree) | orchestrator | R2 | — |
| R3L, R3T, R3M | cross-review and fresh M1, parallel | The Loftsman; The Topologist; fresh Designer (image-capable) | R2, ORCH-M1R | recommended |
| R4 | one revision from R3 and T5R | The Engineer | R3 | **required** |
| STOP M2-R | correction pass, acceptance | Sean | M1 PASS or ruling on the exact pixels; save point | — |
| ORCH-R | `--accept` in order; post-accept `--stale`, reads_live controls, `--fast`; `step2_check.py` re-run on the new revisions (record's cited revisions updated by the orchestrator per P3's section 3 items); save point | orchestrator | acceptance | — |

**R0. The Designer (spawn A), params review of the Step 2 changes**

```
[BLOCK DES]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\r0\
Step 2, block 2.R. Sean's Step 2 choices that change drawn members, keys or W: [orchestrator: paste the step2_lift_decision.md section 3 items and Design Notes 46, 47]. Sketches opened: [orchestrator: list].

READ FIRST:
1. research/sean/cr_scratch/step2_lift_decision.md (sections 1 and 3); step2_engineer_options.md (the rows named).
2. research/sean/gameplan.md: detail 1 common (a), (b) and the operator-task table; Design Notes 13, 37, 43; the detail block of each opened sketch.
3. docs/sketches/proposed_params.yaml (keys the changes touch); the specs of the opened sketches (rows touched); supplements/llm_plm_cad.md 8.4 items a and b.

TASK:
1. Per changed or new part: keys with value, unit, source and status; representative-shape note (8.4b); the rows of each opened spec that change; the part-list entry or not_drawn reason.
2. Operator-task rows the changes move (reach, sightline, hazard), re-derived.
3. W change and the keys it moves; the expected effect on S3-2 margins, the S1 mass report and S2 RPT (reported only).
4. Decisions for Sean, if a value is not fixed by the Step 2 ruling.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_designer_params_review.md
Return in context only: keys proposed, rows changed per sketch, operator rows moved, decisions for Sean (under 5 lines).
```

**R1. The Engineer, overlay and spec edits, harness, red-first**

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\r1\
Step 2, block 2.R. Sources: research/sean/cr_scratch/step2_lift_decision.md section 3; research/sean/cr_scratch/step2_designer_params_review.md; Design Notes 46, 47 ([orchestrator: paste]). Sketches opened: [orchestrator: list with the next revision numbers]. You may edit docs/sketches/ (overlay, specs, checks_sN.py, sketch_common.py, fixtures) in this spawn.
Design Note 44 D2: empty sketch_common.K4NP_EXEMPT in this pass; move its exemption control onto a frozen record copy, or delete it with its reason if it has nothing left to guard; fixture step15_fixtures.py l.830 names s4_checks_r2.json (1.5 close Correction 5).
Design Note 44 D3: selected runs only; the full-only families (SCRIPT, CUTC, RHUB and any other outside --fast) that your touched code reaches are part of the selection. A full --controls needs Sean's OK through the orchestrator.

READ FIRST:
1. The sources above; research/sean/gameplan.md detail 1 common (b), (c), (h), (i) and the detail block of each opened sketch.
2. docs/sketches/: proposed_params.yaml, the opened specs, check_sketch.py, sketch_common.py (K4NP_EXEMPT), fixtures/manifest.yaml, fixtures/fast.yaml.

TASK:
1. Overlay edits (one save point's worth) and spec edits for each opened sketch, X1 equal on shared rows; reported_items for any new reported quantity.
2. K4NP_EXEMPT emptied with its control disposition; red shown where a control changes.
3. Any new predicate or check branch the changes need: premise, Z and B, each B red on the pre-change code.
4. check_sketch.py sN --rev 0 stub runs where a new check lands; --stale (expect STALE on the opened records); the selected controls plus full-only families reached plus --fast, with the selection listed. SHA-256 of committed files outside the edit set before and after.
Output sections: Corrections to the brief; 1 overlay and spec edits; 2 harness edits (K4NP_EXEMPT); 3 new checks and controls with red evidence; 4 runs and selection; 5 SHA-256; 6 items to Sean; 7 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_engineer_rspec.md
Return in context only: keys changed, spec rows changed per sketch, K4NP_EXEMPT disposition, new controls with red evidence, selected-run tally (under 6 lines).
```

**R1s. Spec sign-offs (parallel):** each reviewer uses the PR form with this TASK in place of the PR TASK: "Sign the 2.R spec edits in research/sean/cr_scratch/step2_engineer_rspec.md for your domain: The Designer the part list and shape notes against step2_designer_params_review.md; The Loftsman every changed placement and number with a hand value beside it; The Systems Engineer every changed chain; The Software Engineer every new control (red evidence, reason substring, no live-record dependency). SIGNED or NOT SIGNED with FIX (numbered, each with its measurement)." Output `research/sean/cr_scratch/step2_<persona>_rspec_signoff.md`. Fix pass by the PF form (`pf_r`), re-sign by the PR form.

**R2. The Engineer, redraw**

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\r2\
Step 2, block 2.R redraw. Signed specs: [orchestrator: list the sign-off files]. Sketches and revisions: [orchestrator: list]. You may edit docs/sketches/ scripts; outputs go to docs/sketches/wip/.

READ FIRST:
1. research/sean/cr_scratch/step2_engineer_rspec.md and the sign-off files.
2. The opened sketch scripts, specs and their last accepted records.

TASK:
1. Redraw each opened sketch to wip/ at its new revision; every check green (K1 to K9, X1, SYM, RPT, DEPS, sketch checks); the record set complete (S1 mass report).
2. List per sketch the changed pixels' parts and every reported value that moved, old and new.
3. Runs: each opened sketch at its new revision; --stale; selected controls plus full-only families reached plus --fast (selection listed); TMP counts.
Output sections: Corrections to the brief; 1 per-sketch results; 2 moved reported values; 3 runs; 4 items to Sean; 5 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_engineer_rdraw.md
Return in context only: per-sketch check tally, moved reported values (count), selected-run tally (under 5 lines).
```

**R3L / R3T. Cross-review (parallel with R3M)**

```
[BLOCK LOF | BLOCK TOP]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\[orchestrator: r3l | r3t]\
Step 2, block 2.R cross-review (A.4 geometry cross-review rule). Revisions: [orchestrator: list wip records and PNGs].

READ FIRST:
1. research/sean/cr_scratch/step2_engineer_rdraw.md; step2_engineer_rspec.md.
2. The wip records, scripts and specs of the revised sketches; the params and overlay keys they read; ASSEMBLY.md Coordinate frame.

TASK:
The Loftsman: every changed placement, stack value and reported number recomputed by hand, your value beside the JSON value; W and the S3-2 margins if W moved; the S1 mass report if S1 moved.
The Topologist: the sense of every changed part (half-space, chain link sense, contact faces), the K8 predicates the changes touch, plan and section handedness; TP-n rows for the changed parts.
Verdict PASS or FIX (numbered, each with the measurement).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step2_loftsman_rcross.md | step2_topologist_rcross.md]
Return in context only: verdict, FIX count, hand values checked (under 4 lines).
```

**R3M. The Designer, fresh M1 visual gate** (fresh image-capable spawn; drew, signed and reviewed nothing in Step 2; [BLOCK DES-M1]; packet holds no key, no earlier gate file, no line range of this file or the gameplan, no count or mix of control figures)

```
[BLOCK DES-M1]

CONTEXT:
Project root: D:\Unleashed Robotics\cutjig. Write only your gate files. Do not run git. Set TMP and TEMP to D:\Unleashed Robotics\_scratch\cutjig\tmp before any run. Scratch: D:\Unleashed Robotics\_scratch\cutjig\open2\[orchestrator: r3m]\.
Figures under review: [orchestrator: list the wip PNGs, each sketch's sN_spec.yaml, wip sN_checks_r<k>.json and sN_summary_r<k>.md].
Control figures: the folder [orchestrator: wip/m1/<round>/] holds figures of the same kind as the sketches. Each is either a drill side view or a plan view. Judge each side view on V1 to V5 and each plan view on handedness (+X along slot line C, theta counter-clockwise from +X seen from +Z), PASS or FAIL with what you see.
Rubric (every sketch):
V1 Top on top: the floor is at the bottom of every side view; parts that hang (motors, nuts) hang as the spec states.
V2 Spin axis: the drill axis is vertical; the gear section is symmetric about it and the pinion axes are radial, so the drill spins about Z.
V3 Tail off the nose: cutting head and iris at the bottom of the drill; gear and drive where the spec puts them.
V4 Core upright in the collet, bottom on the stop, never inverted.
V5 Screws vertical, anchors at the bottom, guides at the top, nut on the ring.
V6 Projection: cylinders seen from the side are rectangles; circles appear only in plan views and end-view insets.
V7 Each part reads as the part it is (8.4b): ring gear with teeth and pinions, jack screw with nut, anchor and guide, ring structure as a structure, motor as body and shaft.
V8 Labels legible at 100 percent, none overlapping, every labelled feature dimensioned.
V9 You state, from the figure alone, the answer to the spec's question in one sentence; the sentence is compared with the spec.
V10 The operator can reach and see each task the operator-task table assigns to this sketch; hands are clear of moving parts in the load pose.
Applicability: S1 V1 to V10; S2 V2, V6 to V10; S3 V1, V5 to V10; S4 V1, V3, V4, V6 to V10; S6 V1 to V3, V6 to V9. Mark the others N/A.
Operator-task rows for these sketches: [orchestrator: paste the rows of the operator-task table for the opened sketches, as re-derived at R0].
Changes under review: [orchestrator: paste step2_engineer_rdraw.md section 1 change list].
Visual-only NOTEs ruled earlier (do not re-raise as findings; state if one has worsened): [orchestrator: paste Design Notes 38 R1, 39 and 43 carried items, text only].

TASK:
For each sketch, one line per applicable rubric item: PASS or FAIL with what you see; overall PASS only if every item passes. Then one line per control figure (by file name): PASS or FAIL with what you see.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: docs/sketches/wip/[orchestrator: sN_visual_gate_r<k>.md, one file per sketch; control verdicts in the first file]
Return in context only: verdict per sketch, failing items, control verdicts by file name (under 6 lines).
```

**R4. The Engineer, revision:** the PF form with sources R3L, R3T, R3M and STOP-T5R, files under fix the wip revisions, output `research/sean/cr_scratch/step2_engineer_rrevision.md`; then the PR form for each raiser and a fresh R3M round (new folder, new key, new composition). STOP M2-R presents each revision beside its accepted predecessor with the changed items and its gate file; Sean answers V1 to V5 and V9 as applicable, corrections, acceptance. The orchestrator writes Design Notes 13 rows with Sean's words, then ORCH-R.

---

### P6. The Manager, Step 2 close

Spawn: background **required** (re-runs). Scratch id `p6`.

```
SYSTEM: You are The Manager (method/operational_guide.md A.12.1; read it, plus A.4 step 7, A.5.2, A.5.3, A.3.1 Visual gates).

CONTEXT:
[CTX COMMON] (The Manager may edit research/sean/gameplan.md and research/sean/accumulator.md.)
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open2\p6\
Do not run a full check_sketch.py --controls (Design Note 44 D3). If 2.R ran, run the selected controls its changes touched plus the full-only families they reach plus --fast.

READ FIRST:
1. research/sean/cr_scratch/step2_manager_open.md sections 0 to 2, 4 and 6 (findings F2-1 to F2-22, done criteria DC2-1 to DC2-13, rows, stops, blockers, open edits).
2. Every research/sean/cr_scratch/step2_*.md file; research/sean/cr_scratch/step2_check.py, step2_fixtures/, step2_check_r0.json; step1_quinn_batch5.md; if 2.R ran, the accepted revision records, summaries and gate files and the round keys outside the tree (to confirm recorded scores only).
3. research/sean/gameplan.md: Steps rows 1, 2, 1.6, detail 2, detail 1.6, Design Notes 2, 13, 25, 44 to 47, Context Recipes, Progress Log rows for Step 2, Echo Site Registry, Open Questions.
4. research/sean/accumulator.md (sections of the personas that ran).

TASK:
1. Verify DC2-1 to DC2-13 with evidence. Re-run: step2_check.py --controls and on the record; check_sketch.py --stale; each accepted sketch at its accepted revision if 2.R ran (records equal). Committed files unchanged by the runs (SHA-256 before and after). TMP entries before and after. C: free against 5.25 GB at the open.
2. Audit each return's "Gameplan lines to change": applied at the save point after it, numbered Old/New, unmatched Olds rewritten or marked superseded; one Progress row per return; misses and duplicates. Design Note 44 D4 was not adopted; name the misses and their cause.
3. Disposition of each finding F2-1 to F2-22.
4. Quinn-dependent rows at close: each with its batch item and state; batch 5 sent or held.
5. Sequencing check for 1.6 (S5) and Step 3: S5-2 maps every member of the accepted specs and the record (bought tube, box tie ring, HGR15 rails, any Step 2 member); X2-3's S5 branch is due at the 1.6 close; Step 3 receives every OWNED row with its due point; the Step 4 list receives the Design Note 2 statuses.
6. Process: revisions and causes (system or one-off); runs used against the D3 rule.
7. Gameplan close edits: Current step, Steps row 2, detail 2 (row text to the record), Design Notes 25 status line, Echo rows the record changes, Open Questions, Progress Log.
8. Accumulator entries for every persona that ran and for The Manager.
9. Decisions for Sean at the inter-step gate.
Verdict: READY FOR SEAN or NOT READY with items.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step2_manager_close.md
Return in context only: verdict, DC met count, decisions for Sean (under 10 lines).
```

## 4. Blockers and Quinn-dependent rows

| # | Blocker | Effect | Resolution |
|---|---|---|---|
| B1 | TDD artifacts absent (F2-13) | The record cannot be written before its suite | P1, P2S; P3 waits on the Software Engineer's PASS (DC2-2) |
| B2 | Checklist item 1 unpassable (F2-4) | Every consolidated row fails item 1 | Section 6 items 12, 13 at the open save point |
| B3 | X2-1 case list short (F2-5) | X2-1 can pass while the governing case is unread | Section 6 item 11; P1 reads all five cases |
| B4 | Motor counts and curve unknown (F2-6) | X2-4 and R2-8 have no input | STOP S2-0 item 6; else R2-7, R2-8 OWNED by Sean with a due step |
| B5 | Detail 2 row list short (F2-2) | Design Note 2 statuses, hanger, guards and the lift speed reach S5 and Step 4 undecided | Section 6 items 6 to 10; P1O inventory; P2Y |
| B6 | Designed hanger changes W and three sketches (F2-9, F2-19) | S5 cannot map a hanger no spec draws; every W-reading value moves | STOP S2-0 item 4; STOP S2-A R2-14; 2.R |

Not a blocker: the stale Echo footprint row and Q8 text (section 6 items 16, 18); the Quinn Design Note 23 line range (item 17); the drawing NOTEs (F2-20, folded into 2.R or carried to Step 4c).

**Quinn-dependent rows** (gate B5: motors and descent stop; other Quinn-owned designs). Under STOP S2-0 item 3 A each proceeds on the ASSUMED value shown; under B each stays OWNED by Quinn.

| Row | Quinn item | ASSUMED value used | Proceeds on ASSUMED? | What changes on a different answer |
|---|---|---|---|---|
| R2-7 motors | gate B5 (consulted); T12a-16 NEMA 17 running load (batch 5) | NEMA 17 about 0.6 N m x 6, NEMA 23 x 3 (Design Note 37 C2; S3 r12, S6 r5); counts from Sean | Yes: counts and model are Sean's facts | A different iris motor class moves the iris pinion row (S6) and `s6_iris_torque` |
| R2-10 descent end | N7 (batch 1), gate B5 (`upper.metal_stop` DECLARED) | hard stop kept, one pad, re-rated to 3 F_stall + W 1928.02 N; nothing retires | Yes, if Sean keeps the stop; **waits on Quinn** if Sean rules limits in place of the stop (the metal_stop retirement needs Quinn consulted) | Limits in place of the stop remove the pad, post and arm from S1, S2, S6 (2.R) and change S6-5's end link |
| R2-11 hold | B2-8 (owner Quinn and Sean), re-asked in batch 5 on Tr14x3 | self-locking Tr14x3 lead; visible-state device per Sean | Yes | Quinn requiring a positive latch (his `upper.park_lock`) adds a drawn device on the ring (W, 2.R) |
| R2-5 weight and stall path | race and bushing ratings (batch 5); Quinn R9 (answered) | race utilisation about 0.678 at 1583.10 N (DERIVED estimate); bushing 8.89 MPa | Yes: the path is Quinn's answered configuration (A); the ratings are reported | A failed race or bushing rating moves Quinn's 12.1 parts or the homing and stall current caps (R2-1, R2-8) |
| R2-6 screw | DN23 named T8 / TR10 / TR12; B2-9 asked Tr12x3; Tr14x3 in batch 5 | Tr14x3 (Design Note 37 2E) | Yes | Quinn objecting to Tr14x3 reopens Design Note 37 2E and the A8 lateral case |
| R2-13 base reaction | N5 (batch 1), B2-7 (batch 2) | kept parts accept 3 F_stall + W 1699.68 to 1928.02 N with no rating check | No decision: the row stays OWNED by Quinn, due Step 3 (detail 2 allows) | A rating check or a current limit on the kept parts adds a Step 3 or 4a item, or a stall current cap (R2-1) |
| R2-12 bolt-down | N10 floor datum (batch 1) | datum A 60 mm, no feet | Yes | Feet change the tip lever and every z_S height (S1 to S6) |
| R2-14 hanger | hanger re-run of the 12.1a fit and basis (a) (batch 5; omitted from batch 4) | Sean's designed-hanger choice, stiffness against 22.5 N/µm | Yes: the hanger is Sean's (Notes from Quinn item 7) | Quinn's re-run failing the fit reopens R2-14 and S6 |
| R2-16 statuses | N8, N9 (batch 1: ASSEMBLY.md authority) | proposed statuses go to the Step 4 list; nothing executes before Quinn's review (Design Notes 15 T4) | Yes | Quinn ruling another ICD authority moves where the statuses land at 4c |

Rows with no Quinn dependency: R2-1, R2-2, R2-3, R2-4, R2-8, R2-9, R2-15, R2-17.

## 5. Orchestrator only: 2.R M1 control rounds

Used only if 2.R runs. Procedure as `step1.5_manager_open.md` section 5 items 1 to 6, with the key path `D:\Unleashed Robotics\_scratch\cutjig\open2\orch\m1key_r<k>.json` and the folder `wip/m1/s2r<k>/`. This section is never pasted into a spawn, and no spawn prompt points to it.

## 6. Gameplan lines to change (orchestrator, at the open save point)

Format as in [CTX COMMON]. Where a line is long, Old holds a fragment unique in the gameplan at this open; replace that fragment only. Items 4 (roster cell), 11b, 19 apply when Sean answers STOP S2-0; item 20 at STOP S2-A; item 21 at STOP S2-B.

1. Header, l.43.
Old:
```
**Current step:** 1.5 (S6) closed by Manager 2026-12-02, READY FOR SEAN (research/sean/cr_scratch/step1.5_manager_close.md: S6 r5, S1 r14, S2 r14, S3 r12, S4 r6 accepted, Design Note 43; DC 17 of 20; gate decisions D1 to D5); next after the gate: Step 2 (lift decision record)
```
New:
```
**Current step:** 2 (lift decision record) opened by Manager 2026-12-03 (research/sean/cr_scratch/step2_manager_open.md: rows R2-1 to R2-17, check suite X2-1 to X2-5 red-first before the record, STOP S2-0 pending); Step 1.5 approved by Sean 2026-12-02 (gate decisions D1 to D5, Design Note 44)
```

2. Steps row 1, Status cell (fragment).
Old:
```
1.5 (S6) accepted at M2 (Design Note 43) and closed by Manager READY FOR SEAN (step1.5_manager_close.md); 1.6 (S5) after Step 2
```
New:
```
1.5 (S6) complete (approved by Sean 2026-12-02, Design Note 44); 1.6 (S5) after Step 2
```

3. Steps row 1.5, Status cell (fragment).
Old:
```
DC 17 of 20 (DC4 in effect, DC6 partly, DC20 repaired at close) |
```
New:
```
DC 17 of 20 (DC4 in effect, DC6 partly, DC20 repaired at close). Approved by Sean 2026-12-02 (gate decisions D1 to D5, Design Note 44) |
```

4. Steps row 2 (l.128). Roster cell as STOP S2-0 item 1; the text below is item 1 A (under B delete ", The Loftsman (hand values of the option sheet and record)").
Old:
```
| 2 | Lift detail decision record (runs after 1.5 (S6), before 1.6 (S5)): consolidates the options Sean chose at each M2 pass and adds the rows no sketch carries. See detail 2. | The Engineer (author), The Systems Engineer (review, runs checklist), Sean (decides), Quinn (consulted on motors and on the descent stop, gate B5) | Checklist plus scripted cross-check X2-1 to X2-5, red on the empty record | Not started |
```
New:
```
| 2 | Lift detail decision record (runs after 1.5 (S6), before 1.6 (S5)): consolidates the options Sean chose at each M2 pass and adds the rows no sketch carries. See detail 2. | The Engineer (author), The Software Engineer (review of step2_check.py before the record), The Systems Engineer (review, runs checklist), The Loftsman (hand values of the option sheet and record), Sean (decides), Quinn (consulted on motors and on the descent stop, gate B5); 2.R sketch roster if a choice opens a revision | Checklist plus scripted cross-check X2-1 to X2-5, red on the empty record | Open 2026-12-03 (research/sean/cr_scratch/step2_manager_open.md) |
```

5. Detail 2, ring guidance row.
Old:
```
- Ring guidance: anti-rotation, lateral guide, coaxiality carrier; reason cites R13 (S2, S6 picks; N2).
```
New:
```
- Ring guidance: anti-rotation, lateral guide, coaxiality carrier, torque reaction (Design Notes 11); reason cites R13. Consolidates Design Note 37 B2, "Steel tube + tie plate" and "Adopt box ring": HGR15 rails on steel-tube columns 60 x 60 x 4, HGH15CA carriages on ring ears, tops in the S355 box tie ring; S6-3 (torque), S6-7 (lateral), S6-8 (lateral term 0.263 against 0.30) on S6 r5; the Design Notes 27 guide rods are superseded (N2).
```

6. Detail 2, sync row.
Old:
```
- Sync method and step-loss handling (belt link, or single controller with per-screw home switches and re-level at park) (S3 pick; SE-16).
```
New:
```
- Sync method and step-loss handling (belt link, or single controller with per-screw home switches and re-level at park) (S3 pick, Design Note 31; SE-16), with the homing current cap 0.45 N m on the approach to the top stop (Design Note 37 1A), the designed top stop (A10, S6-6) and the firmware direction of both pinion sets (S6 r5 RPT s6_spin).
```

7. Detail 2, motor row.
Old:
```
- Lift motor count against the NEMA 17s on hand (DN23-a).
```
New:
```
- Motors against stock: NEMA 17 x 6 (three lift, three iris) and NEMA 23 x 3 (DN23-a, Sean's counts), class and model (Design Note 37 C2; Quinn consulted, gate B5, T12a-16).
- Lift speed, feed and pull-out: loaded lift about 7.5 mm/s against the motor curve (S3 RPT lift_pullout, required 0.481 N m; Design Note 37 addendum after P2f; Q8).
```

8. Detail 2, descent end row (fragment).
Old:
```
- Descent end: hard stop kept (form, location, rating against the stall-down fault 3 F_stall + W from the S3 load table) or replaced by limits
```
New:
```
- Descent end: hard stop kept (form, location, rating against the stall-down fault 3 F_stall + W from the S3 load table, and the off-axis moment of the one pad at theta 176, Design Notes 27, 37) or replaced by limits
```

9. Detail 2, power-off hold row (fragment).
Old:
```
- Power-off hold: non-back-driving lead, brake, or park pin with visible state;
```
New:
```
- Power-off hold: non-back-driving lead (self-locking Tr14x3, S3 RPT backdrive), brake, or park pin with visible state; homing interlock (T2-c, operator-task rows);
```

10. Detail 2, insert after the N5 row.
Insert after:
```
- Base carries the cut reaction: Quinn's N5 ruling recorded, or the row stays OWNED by Quinn with the Step 3 due point.
```
New:
```
- Stabilizer hanger, designed form (Design Note 37 A12, B3; 1.5 close F5-18): stiffness against 22.5 N/µm (stand-in: struts only 28.72, Loftsman geometry 13.0), mass and the W it sets; a drawn change opens S6 and the S1 and S2 rows (step (i)).
- Guards and operator: gear guard and interlock, coupling guard (Design Notes 13 S3-r7), strike hazard and loading aid (T2-d), hoist for drill install, end-of-cut sight (T2-a, camera by Design Note 37 A13).
- Statuses set at Step 2 (Design Notes 2): `upper.metal_stop`, `upper.park_lock`, the strap keys, `icd.torque_reaction`, `icd.tipover_statement`, the ASSEMBLY.md Load path; each gets a proposed status and replacing function for the Step 4 list (executed at 4c after Quinn's review).
- Carried items: T2-b and LF1.1-11 (bracket shapes, descent post against block a), LF1.3-12 (anchor faces against a bearing drawn solid), T2-e (zero margins), nut mass 0.14 kg to the overlay (Design Notes 13 S3-r7), Design Note 43 drawing NOTEs: owner and step each.
```

11. Detail 2, X2-1 row (fragment).
Old:
```
every S3-2 case (static, capture lift, retract, stall up at the 0.45 N m homing cap) passes in the accepted S3 checks JSON
```
New:
```
every S3-2 compression case (static, capture lift, retract with bind, static lateral, stall up at the 0.45 N m homing cap) is at or above SF 3 for the drawn mounting in the accepted S3 checks JSON (S3-2 result, and RPT pcr_margin per case)
```

11b. Detail 2, insert after the X2-5 row (only under STOP S2-0 item 2 A).
Insert after (fragment of the X2-5 row):
```
| Fixture record citing current revisions | Record citing an S1 revision whose recorded `stop.collar_top_z` differs from the live value |
```
New:
```
| X2-6 | Every number in the record's Cited values table equals the named field of the named accepted record within print rounding | Fixture lines quoting S3 r12, S6 r5, S1 r14 values | A line carrying the S1 r7 tip force 258 to 531 N against s1_mass_report_r14.json (364 to 582 N) |
```
and in the same save point replace "X2-1 to X2-5" by "X2-1 to X2-6" in the Steps row 2 TDD cell and in the detail 2 line "Red-first: the script on an empty record fails all five." (New: "Red-first: the script on an empty record fails all six.").

12. Detail 2, checklist (fragment).
Old:
```
every row that consolidates a sketch pick cites the accepted sketch revision and the Design Notes 13 entry;
```
New:
```
every row that consolidates a sketch pick cites the accepted sketch revision and the Design Notes 13 entry or the Design Note that records the pick (27, 31, 37, 43);
```

13. Design Notes 13, insert after the S4-r3 row (l.802).
Insert after:
```
| S4-r3 | 2026-11-30 | STOP-T5 preview: "All correct" (V1, V3, V4; detail D) | no change |
```
New:
```
| S1-r14 | 2026-12-02 | STOP M2, Step 1.5: "Accept all five" (Design Note 43): S1-r14 accepted, with the visual-only NOTEs of Design Notes 38 R1 and 39 (S1 F3) and the nut fill over the stabilizer ring (Designer N5) carried | accepted (`--accept s1 --rev 14`, record set with s1_mass_report_r14.json) |
| S2-r14 | 2026-12-02 | STOP M2, Step 1.5: "Accept all five" (Design Note 43): S2-r14 accepted, NOTEs S2 F2, F3 (Design Note 39) carried | accepted |
| S3-r12 | 2026-12-02 | STOP M2, Step 1.5: "Accept all five" (Design Note 43): S3-r12 accepted (Tr14x3, S3-1 on stall_down, S3-3 local segment) | accepted |
| S4-r6 | 2026-12-02 | STOP M2, Step 1.5: "Accept all five" (Design Note 43): S4-r6 accepted (kerf line at the head top, slice arithmetic on 106.369 until Step 4c, Design Note 40 R2) | accepted |
| S6-r5 | 2026-12-02 | STOP M2, Step 1.5: "Accept all five" (Design Note 43): S6-r5 accepted; carried: detail T nut-housing top not drawn, weight, torque and lateral paths without arrows | accepted |
```

14. Detail 2, Inputs line (fragment).
Old:
```
Inputs: accepted S1, S2, S3, S4, S6 and their checks JSON; Design Notes 13 picks; [DN23]; batch 1 answers received so far.
```
New:
```
Inputs: accepted S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 (checks JSON, summaries, s1_mass_report_r14.json); Design Notes 13, 27, 31, 37 and 43 picks; [DN23] (research/quinn/gameplan.md l.880 to 886); answers to batches 1 to 4 received so far; batch 5 (drafted at Step 2).
```

15. Open Questions, N2 row.
Old:
```
| N2 | Ring guidance: anti-rotation, lateral guide, coaxiality carrier (R13); nut mounting rigid or floating | Open. S2 r5 and S1 r7 (accepted 2026-11-25) draw two guide rods at 0 and 180 deg, LM20UU in OD 40 housings hanging 30 below the ring, 30-6060 top ties on the top-guide arms; guide option picked by Sean at the Step 1.2 gate (D2, Design Notes 27). Nut mounting ANSWERED at the S3 M2 pass (Sean, 2026-11-26, "Adopt all four", Design Notes 31): floating brass flange nut on three shoulder screws (0.5 radial float, 0.05 axial play; the shoulder screws also stop rotation of the nut in the ring). Anti-rotation member of the ring and coaxiality carrier stay open | Sean, S6 pick; Step 2 row |
```
New:
```
| N2 | Ring guidance: anti-rotation, lateral guide, coaxiality carrier (R13); nut mounting rigid or floating | Picked at Step 1.5 (Design Note 37 B2, "Steel tube + tie plate", "Adopt box ring"; drawn in S6 r5, S1 r14, S2 r14, accepted 2026-12-02, Design Note 43): HGR15 rails on steel-tube columns 60 x 60 x 4, HGH15CA carriages on ring ears (anti-rotation and lateral guide; S6-3, S6-7; 12.17 N per carriage at arm 274.00), tops welded into the S355 box tie ring (S6-8 lateral term 0.263 against 0.30); coaxiality by the stabilizer ring and rollers (basis (a) 0.0498 against 0.047, reported). The Design Notes 27 guide rods are superseded. Nut mounting ANSWERED at the S3 M2 pass (Design Notes 31): floating brass flange nut on three shoulder screws (Tr14x3 since Design Note 37 2E). Consolidated in Step 2 row R2-4 | Sean; Step 2 R2-4 |
```

16. Echo Site Registry, Footprint row (fragment).
Old:
```
S1 unbolted tip force at COM 258 to 531 N over lever 304 (S1 r7 mass report); bolt-down or footprint to the Step 2 row
```
New:
```
S1 unbolted tip force at COM 364 to 582 N over lever 304, 221 to 243 N at the frame top (S1 r14 mass report: load 423, start 444, capture_end 582, park 364 N); bolt-down or footprint to the Step 2 row R2-12
```

17. Context Recipes, row 2 / The Engineer.
Old:
```
| 2 | The Engineer | accepted S1, S2, S3, S4, S6 PNGs, specs and checks JSON, research/quinn/gameplan.md Design Note 23 (lines 774-780, read only), proposed_params.yaml, Design Notes 13, 15, 16, detail 2, batch 1 answers received |
```
New:
```
| 2 | The Engineer | detail 2, accepted S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 specs, checks JSON, summaries and s1_mass_report_r14.json (PNGs by name), proposed_params.yaml, params.yaml `upper.*` and `icd.*` (read only), ASSEMBLY.md Load path (read only), research/quinn/gameplan.md Design Note 23 (l.880 to 886, read only), research/quinn/step12.1_feasibility.md (read only), Design Notes 1, 2, 5, 11, 13, 15, 16, 25, 27, 31, 37, 43, 44, operator-task table, batches 1 to 4 and answers received, supplements/writing-guides/reporting-copy.md; P1 also method/tdd_method.md Principles 9, 10 and check_sketch.py --stale |
```

17b. Context Recipes, insert after row 2 / The Systems Engineer.
Insert after:
```
| 2 | The Systems Engineer | step2_lift_decision.md, step2_check.py output, the detail 2 checklist, accepted sketch specs and checks JSON, Design Notes 1 to 5, 11, 16, critical-path section 15 |
```
New:
```
| 2 | The Software Engineer | step2_check.py, step2_fixtures/, step2_check_r0.json, step2_engineer_check_suite.md, detail 2, Design Notes 15, the accepted files the checks read |
| 2 | The Loftsman | step2_engineer_options.md (P2L), step2_lift_decision.md (P4L), accepted S1, S3, S6 summaries and s1_mass_report_r14.json, the overlay keys each number reads, research/quinn/step12.1_feasibility.md race and bushing lines (read only) |
```

18. Open Questions, Q8 row (fragment).
Old:
```
Feed control open: cut torque 0.33 to 0.40 N m per screw against 0.45 N m holding (S3 r7 lift_torque, DERIVED), so feed rate and torque margin go to Step 2
```
New:
```
Feed control open: the cut case is retired (Design Note 37 A3); capture-lift torque 0.392 / 0.481 N m per screw (mu 0.15 / 0.20) against 0.6 N m holding, required pull-out 0.481 N m at 7.5 mm/s (S3 r12 lift_torque, lift_pullout, DERIVED), so lift speed, feed and pull-out go to Step 2 row R2-8
```

19. Design Notes, insert after Design Note 44 (applied when Sean answers STOP S2-0).
Insert after (fragment of the Design Note 44 line):
```
**44. Step 1.5 gate decisions (Sean, 2026-12-02; source `research/sean/cr_scratch/step1.5_manager_close.md` D1 to D5).**
```
New:
```
**45. Step 2 STOP S2-0 rulings (Sean, [date]; source research/sean/cr_scratch/step2_manager_open.md section 2).** (1) Roster: "[Sean's words]". (2) X2-6: "[Sean's words]". (3) Quinn-dependent rows: "[Sean's words]". (4) Revision policy (2.R): "[Sean's words]". (5) Runs: "[Sean's words]". (6) Inputs: NEMA 17 on hand [n], NEMA 23 on hand [n]; NEMA 17 model or curve [text]; Tr14x3 vendor and bar length [text]; F_bind [value] (or "not available", owner Sean, due [step]).
```

20. Design Notes, insert after Design Note 45 (applied at STOP S2-A).
New:
```
**46. Step 2 STOP S2-A rulings (Sean, [date]; sources research/sean/cr_scratch/step2_engineer_options.md, step2_systems_engineer_options_review.md, step2_loftsman_hand_values.md).** Per row R2-n: "[Sean's words]" (option, owner and due step). Batch 5: "[send | edit | hold]".
```

21. Design Notes, insert after Design Note 46 (applied at STOP S2-B).
New:
```
**47. Step 2 record acceptance (Sean, [date]; source research/sean/cr_scratch/step2_lift_decision.md).** "[Sean's words]"; corrections per row; 2.R [opens on: list | not opened].
```

22. Design Notes 25, insert after the "Status at the 1.5 close" line.
Insert after (fragment):
```
`sketch_common.K4NP_EXEMPT` still names the four superseded records (decision D2 at the 1.5 close).
```
New:
```
Status at the Step 2 open (Manager, 2026-12-03; `research/sean/cr_scratch/step2_manager_open.md`). Assigned to Step 2 rows: T2-a (R2-15; camera, Design Note 37 A13), T2-b and LF1.1-11, LF1.3-12, T2-e (R2-17), T2-c (R2-11), T2-d (R2-15). `K4NP_EXEMPT` (Design Note 44 D2): emptied at the first 2.R harness edit if 2.R opens, else at 1.6 step 0. Design Notes 38 R1, 39 and 43 drawing NOTEs: folded into any 2.R revision of their sketch, else Step 4c. TP-n: every M1.
```

23. Progress Log, insert after the last 1.5 row.
Insert after:
```
| 1.5 | 2026-12-02 | Sean at the Step 1.5 gate: D1 "Delete both (Rec.)" (done: 2 C: deps_* folders, 11 D: tmp entries), D2 empty K4NP_EXEMPT next pass, D3 "Both fixes (Rec.)", D4 not adopted, D5 "Send now (Rec.)" (Quinn batch 4 drafted). Design Note 44. |
```
New:
```
| 2 | 2026-12-03 | Manager open (`research/sean/cr_scratch/step2_manager_open.md`): findings F2-1 to F2-22, DC2-1 to DC2-13, rows R2-1 to R2-17 (detail 2 completed: Design Note 2 statuses, hanger, lift speed, guards, carried items), sub-steps P1 (suite, red-first) and P1O (option sheet, batch 5) parallel, P2S / P2Y / P2L, STOP S2-A, P3 record, P4Y, STOP S2-B, conditional 2.R, P6 close. MEASURED at open: HEAD aefd32a clean; --stale 5 records, 0 differences, 15.0 s; TMP 1 entry; C: free 5.25 GB; 0 deps_* on C:. STOP S2-0 pending |
```
