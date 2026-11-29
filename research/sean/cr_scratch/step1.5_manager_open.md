# Step 1.5 Manager Open (sean): S6, ring-gear and pinion close-up, on Quinn's Step 12.1 top end

Date: 2026-11-29. Step-open pull: orchestrator (DECLARED; not run here). Sources: gameplan "Notes from Quinn, 2026-11-28" items 1 to 7, header, Steps rows 1, 1.4, 1.5, detail 1.0 (K table, K4 row, check_sketch.py bullet), detail 1 common (record keeping, rule scope, M1, controls, blinding), operator-task table, rubric applicability, details 1.3 (S3-3 row and l.327), 1.4, 1.5, Context Recipes, Design Notes 1, 3, 8, 11, 13, 16, 17, 25, 31 to 35, Echo Site Registry, Open Questions, Progress Log rows 1.4 (2026-11-27 P8r to P10f; 2026-11-29 gate), Repository Sync item 6; `step1.4_manager_close.md` (all sections), `step1.4_engineer_close_fixes.md`, `step1.4_manager_open.md` (structure, section 3.0 blocks, P8 template); `research/sean/accumulator.md`; `research/quinn/step12.1_feasibility.md`, `research/quinn/cr_scratch/step12.1a_s6_handoff.md` (read only); `docs/sketches/check_sketch.py` (usage header, `accept` l.1040 to 1142, `revision_outputs` l.1010), `sketch_common.py` (annotate sites l.685, 722, 734, 1484), `fixtures/builders.py` (`control_figures` l.1993 to 2005; `mkdtemp` l.396, l.2098), `fixtures/step14_fixtures.py` (`_tmp` l.154 to 164), `fixtures/s3_fixtures.py` (`_new_tmp` l.538 to 554), `fixtures/fast.yaml`, `fixtures/manifest.yaml`, `checks_s2.py` (`accepted_s1_mass_report` l.249), `s3_spec.yaml` (S3-3 chains l.165 to 197), `proposed_params.yaml`; accepted records `s1_checks_r10.json`, `s2_checks_r11.json`, `s3_checks_r9.json`, `s4_checks_r2.json`; gate files `s4_visual_gate_r2.md`, `s1_visual_gate_r10.md`, `s3_visual_gate_r9.md`; `method/operational_guide.md` A.3.1, A.4, A.5.2 to A.5.4, A.12.

Runs at this open (MEASURED; TMP and TEMP on D:): `check_sketch.py --stale` 4 records (s1 r10, s2 r11, s3 r9, s4 r2), 0 differences; deps 4 records, 0 exempt, 0 differences; X1 pass, 72 shared rows, section_true on 7 rows. `D:\Unleashed Robotics\_scratch\cutjig\tmp` holds 2 entries (matplotlib cache) before and after the run. `C:\Users\UR\AppData\Local\Temp\deps_*`: 0 folders. C: free 5,443,731,456 bytes (5.44 GB; 5.06 GB recorded at the 2026-11-29 gate).

TDD precondition (A.4): S6 is a sketch. Its suite is the signed harness (K1 to K9, X1, SYM, RPT, DEPS; 596 controls at P10f) plus S6-1 to S6-n in the form STOP S6-A rules. Its outline is `s6_spec.yaml`, signed at (b); its red-first run is (c). The precondition is met for step 0 and (a). LLM-PLM 8.4 governs (a), (b) and (f).

Numbering: findings F5-1 to F5-22, done criteria DC1 to DC20, sub-steps P0 to P10 as at 1.4. Stops: STOP S6-0, STOP S6-A, STOP S6-W (conditional), STOP-T5, STOP M2. File names carry `step1.5_`. Scratch root `D:\Unleashed Robotics\_scratch\cutjig\open15\`.

## 0. Findings at open

Numbers are MEASURED (read from a file or a run at this open), DERIVED (arithmetic on those) or DECLARED (Quinn, Sean, or a file's own tag).

| # | Finding | Basis | Disposition |
|---|---|---|---|
| F5-1 | **S6 is redefined and detail 1.5 still describes the old top end.** Quinn's notes items 4 and 7 replace S6 with two bevel rings (drill bevel 96 T integral with the flange, teeth down; iris bevel teeth up on a 74-ball race), three NEMA 23 drill pinions and three NEMA 17 iris pinions paired at theta 90 / 210 / 330, the rod, the back cap PSRU, and an added stabilizer ring at tip + 88.5. Detail 1.5 (gameplan l.360 to 377) still draws a gear on the tube, a drill-to-ring bearing (N4), S6-1 gear bore fit, S6-5 cut up-thrust, the 1000 N up case and an "iris drive: open" callout. The handoff voids S6-1 (flange bolt joint replaces it) and strikes S6-5; S6-3 adds the cap and flange bolts; S6-4 stands under configuration (A) | DECLARED (gameplan l.17 to 32; `step12.1a_s6_handoff.md` table rows S6-1 to S6-5, H1 to H12; `step12.1_feasibility.md`); MEASURED (gameplan l.360 to 377) | Section 6 items 4 to 10 rewrite detail 1.5's header lines at this open; the check rows are rewritten at P2 per STOP S6-A item 5 |
| F5-2 | **The 12.1 values move keys that all four accepted records read.** `ring.position_above_tip` 130 to 840.5, `jackscrew.pitch_radius` 160 to 205, `jackscrew.anchor_z` / `top_guide_z` 265 / 1165 to 975.5 / 1875.5, `gear.*` 60/20 m 4.17 to 96/16 m 3.5, `drill.mass` 8 to 35.16, frame members 1213 / 1225 to 1923.5 / 1935.5, `guide.length` 1200 to 1910.5. Keys read today: S1 r10 13 of the listed keys, S2 r11 14, S3 r9 16 (with `drill.mass`, `loads.axial_design`), S4 r2 5 (`ring.position_above_tip`, `jackscrew.top_guide_z`, `drill.length`, `drill.top_block_length`, `drill.bore_ceiling_above_tip`). The 1.4 close section 5 ("S4 reads no ring key") and Quinn's feasibility row "S4 r2 none" are both contradicted by `s4_checks_r2.json` keys_read. One overlay edit makes every accepted record stale; S1, S2 and S3 drawings change | MEASURED (keys_read of the four records); DECLARED (handoff "S1, S2 and S6 values this changes") | Step (i) applies to all four. One revision batch at P6 (STOP S6-0 item 2): S6 r1, S1 r11, S2 r12, S3 r10, S4 r3 |
| F5-3 | **Handoff and feasibility differ; the feasibility file wins (Quinn note 7).** Drill mass 35.16 kg steel PSRU / 26.51 kg CF-PC (handoff 33.69 / 25.04; steel race inserts add 1.47). Rod 81.24 long (handoff 66.11). Inner-barrel running torque 20.1 N m (handoff 40.1). Moving mass W: handoff 48.43 kg (steel gears) with drill 33.69; with 35.16 it reads 49.90 kg, 489.35 N. The feasibility row "S1 r10: none from 12.1" covers the 12.1b additions; the 12.1a handoff's S1 values (ring 840.5 above the tip, anchors 975.5, highest point 2041.25 z_S) stand | DECLARED (both files); DERIVED (48.43 + 1.47 = 49.90, on the premise that the handoff W carries drill.mass 33.69; P1L confirms) | P1 and P1L carry the corrected values; P1L tabulates every handoff value against the feasibility file |
| F5-4 | **The 1000 N cut case is retired, and three check premises go with it.** S3-1 asserts screw tension in the cut case; S3-3 certifies the cut-case axial loop; S6-5 asserts the cut up-thrust chain. Quinn: precast cores, no drilling; axial loads are drill weight (330.5 N steel / 245.6 N CF-PC) and the 933 N lift stall as a fault. The stall-down fault loads the loop in the same sense as the old cut case: the ring pushes the drill onto the core, the core pushes back up through the drill into the ring, the nut pushes up on the screw, and the screw from nut to anchor is in tension. Only the ring-to-drill segment changes: the drill pinions sit below the drill bevel and can only push it up, so the downward push runs through the iris pinions (above the iris bevel), the iris mesh, the iris bevel and the race into the back of the drill bevel (handoff H5 "axial compression only, downward on the iris bevel"; H12 "lift stall is a fault through the iris mesh and race, 933 N"). Quinn's 933 N against the S3 r7 F_stall range 846.64 to 1029.54 N total (Tr12x3, mu 0.20 to 0.15) is unreconciled. `loads.axial_design` and `loads.wob_max` are params keys (shared, read-only until 4c); `bearing.*` (overlay) has no role under (A) | DECLARED (feasibility "1000 N disposition"; handoff H5, H12); DERIVED (sense argument); MEASURED (Echo row l.868; S3 chains l.179 to 197) | STOP S6-A item 4: S3-1 and S3-3 re-based on the stall-down fault, S6-5 rewritten as the stall-fault chain; P1L reconciles 933 N with F_stall; the specs stop reading `loads.axial_design`; Step 4 retires the keys |
| F5-5 | **S3-3 reads S4: S3 already certifies the base links itself.** The S3-3 chain links core\|core_seat, collet\|receiver and receiver\|base_plate carry "S3 ..." certifiers (this figure's own section K7), and base_plate\|base_frame carries S1 and S2 certifiers (`s3_spec.yaml` l.181 to 186). `s3_checks_r9.json` deps: certifiers s1 r10 and s2 r11; spec_read s1_spec.yaml, s2_spec.yaml and s4_spec.yaml. X1 holds the shared base rows equal across S1, S3 and S4, section_true included on 7 rows. The S4-only carrier route (short core on the 160 carrier) is certified by S4-2 (a) and S4-3 rests_on, and its seat stress is S4-reported (8.15 MPa with all of F_stall + W on the carrier annulus). The ring-to-bearing-to-tube segment (gameplan l.327; chain links ring\|bearing, bearing\|drill_tube, drill_tube\|drill_head, all "declared") is void under (A): no bearing | MEASURED (s3_spec chains; s3 r9 deps; X1 at this open); DERIVED | **STOP S6-A item 4**. Recommendation: S3-3 does not read S4; S6 becomes the certifier of the new ring-to-drill segment; S3-3 re-runs after the S6 and S1 accepts |
| F5-6 | **Sequencing check for S6** (any check cited before the step that writes it). S6-1 to S6-5: written at 1.5 only; cited ahead by X2-5 (Step 2) and the 4a Context Recipe (S6-3, S6-5); X2-5 names S6-5, which becomes the stall-fault chain (section 6 item 9 note). S6-a (weight through the mesh): answered by Quinn R9, configuration (A); S6 draws it. S6-b: `draw_gear_section` default outside the K1 scan (TP1.1-6); step 0 R8. N1: ring 840.5 above the tip (handoff), drawn at S6 and back-propagated to S1 to S4 in the same batch. Gear, pinion and cutter ticks (Design Notes 13 S3-r7): K5 admits ticks in plan (gear rows) and in section views (1.4 F4-14); S6 drawn as section_yz (F5-8) needs no new admission; drawn as side_xz it needs a side-view admission rule with its own Z and B at step 0. S3-3 segment: see F5-5. TP-n: an M1-only read; P7b supplies S6 rows before P8r (r1 M1 runs in parallel with (e) and reads "none yet") | MEASURED (gameplan rows and Design Notes 25, 13) | OK as sequenced, given STOP S6-A items 1 and 4 |
| F5-7 | **A third height frame enters.** The handoff uses z_F (0 at the back-cap aft face, +Z aft). Tip at z_F -928.5 (ring underside z_F -88 = tip + 840.5); stabilizer ring at z_F -840 = tip + 88.5. Design Notes 17 allows one conversion (z_A to z_S, in check_stack). Each handoff value must enter the overlay as a drill-relative key (above the tip or below the cap face), so the stack keeps one conversion | DERIVED (handoff H1 to H7 and the (A) column); Design Notes 17 | P1L writes the z_F to tip-relative table; P1 proposes the keys; K2 expr lint on every DERIVED leaf (1.3 P0 rule) |
| F5-8 | **Section plane x = 0 cuts the theta 90 pinion pair and screw c.** Pinions at theta 90 / 210 / 330 and screws at 30 / 150 / 270 (S2 phase 60 deg, kept by the handoff H4). The plane x = 0 contains theta 90 (0, +r) and theta 270 (0, -205). A section_yz S6 (viewer at +X, u = +Y, the S3 and S4 convention) cuts the drill axis, the back cap, flange, both bevels, the race, the rod, the theta-90 NEMA 23 and NEMA 17 support box and screw c, and reuses the signed section machinery and section tick admission | DERIVED (overlay `pinion.angle`, `jackscrew.angle`; handoff H4) | **STOP S6-A item 1**. Recommendation: section_yz |
| F5-9 | **D3 A: the existing K4 text already forbids two of the three r2 defects, so K4 reads the wrong geometry.** K4 says "every label leader ends on its row's ink within 0.05" and "no area artist ... is drawn above a leader where it runs" (gameplan l.169). M1 r2 saw a 4 px end gap on every S1 r10 leader and four S3 r9 leaders vanishing under fills. Every leader is drawn by `ax.annotate` with `arrowprops={"arrowstyle": "-", ...}` and no shrinkA / shrinkB (sketch_common l.685, 722, 734, 1484), so matplotlib's default 2 pt shrink applies at both ends of every leader in S1 to S4; K4 judges the nominal xytext-to-xy segment, not the drawn FancyArrowPatch path. Design Notes 35 R5 calls S3 F1 and S1 F1 "misses of existing K4 clauses ... by the drawn-path reader". Expected dry-run firings: end gap on every leader of all four accepted records; under-fill on S3 r9 (4 fan leaders, MEASURED by the reviewer); along or inside a part on S4 r2 (4 leaders) and S3 r9 (S3-2 span). The end-gap remedy sits in the shared label helper and changes the pixels of every sketch | MEASURED (sketch_common lines; gate files); DERIVED (matplotlib FancyArrowPatch default shrinkA = shrinkB = 2 points) | **P0 R2** lands clauses (n), (o), (p) with premise, Z and B per view, dry-run on the four accepted records. Firings carried as NOTEs (D3 A); the four accepted records read "exempt, accepted before K4 (n) to (p)" by record name until superseded; the remedy lands in the P6 batch |
| F5-10 | **D5: the 200 s target needs the work cut by more than half.** P10f full run: 596 controls, 5242.9 control-seconds, 471.5 s at 12 jobs. Throughput floor 5242.9 / 12 = 436.9 s. 200 s at 12 jobs allows 2400 control-seconds: a cut of at least 2842.9 (54.2 %). At the 1.4 close K8 took 2172 and K4 1850 control-seconds; longest single controls K4-B18 176.3 s, DEPS-Z4 106.4 s, K4-Z9 108.1 s. S6 and five revisions add controls. Quinn note 1 cuts full runs to major design reviews, which changes what the 200 s target buys | MEASURED (P10f results, 1.4 close 1.1); DERIVED | **P0S-a** profiles and rules; P0 implements; ORCH-A measures. A miss goes to Sean at STOP S6-W |
| F5-11 | **Temp leak: four sites, one cause.** `tempfile.mkdtemp` at `step14_fixtures._tmp` (l.158, `deps_`), `s3_fixtures._new_tmp` (l.541, `s3_3_`), `builders` k6_b4 (l.396, `k6_b4_`) and `builders` k3_b9 (l.2098). The first two clean the previous folder on the next call and the last at atexit, which does not run in spawn pool workers; the two builders sites never clean. P10f: 805 to 834 entries in `_scratch\cutjig\tmp` over its runs. After D1: 2 entries on D:, 0 `deps_*` on C: | MEASURED (code lines; counts at this open; P10f Corrections 4) | **P0 R3** with a control |
| F5-12 | **`--accept` has no record-set precondition.** `accept()` refuses on an absent record, an empty note, a check not pass, a missing RPT row, an x1_exempt, a PNG pixel difference and a mismatched wip controls file. `revision_outputs` copies `s1_mass_report_r<k>.json` only if present. S2 RPT (`checks_s2.accepted_s1_mass_report`) and the S2 and S3 deps read the S1 mass report. The S1 record set is defined nowhere | MEASURED (check_sketch.py l.1010 to 1142; checks_s2.py l.249) | **P0 R4**: a declared record set per sketch; `--accept` refuses without every declared side file at rev k; Z and B |
| F5-13 | **ORCH-B's two failures without D2.** (1) Mass report absent at accept: F5-12. (2) Controls reading the live record set: P10f froze the DEPS family only. Other controls resolve live accepted records: every control that runs S2 RPT on the live drawing calls `accepted_s1_mass_report`, which globs `s1_checks_r*.json` in `docs/sketches/` (checks_s2.py l.256); the live S3-3 controls resolve live S1 and S2 certifiers. An accept moves their inputs. (3) The committed controls record `fixtures/controls_results.json` is P9f's (592 rows, 2026-11-27T20:46); the run of record P10f (596 rows, 22:38) sits in `wip/` only. A results file carries run, timestamp and summary, no harness fingerprint, so `--accept` copies any all-matched results file of any age | MEASURED (files and fields named) | **P0 R5**: the `_frozen` audit-hook guard extended to every control, with a named list of controls that read the live record set by design; a harness fingerprint in the controls results, copied at accept only when current. Post-accept run: `--stale` plus the listed controls plus `--fast` (Quinn note 1 selection; section 3 ORCH-B) |
| F5-14 | **s3 keys_read 300 against 272.** P10f re-run of s3 r9 reads 28 S4-era keys (carrier, liner, witness, holder.insert, collet.slit, core.length_short, core.min_exposed, core.top_chamfer, nut.tommy, receiver.key, drill.kerf_standoff, collar.hole_dia, thread.hand); values of the 272 shared keys equal; the pre-change code gives 300. `--stale` reads the recorded keys only, so an edit to `carrier.length` would not flag S3. S3 opens r10 in this step (F5-2) | MEASURED (P10f Corrections 3) | **P0 R7**: find the reader; real input means S3 r10 records it; an incidental read is excluded from keys_read with a Z and a B. No separate re-record of s3 r9 |
| F5-15 | **P10f check scope and a stale gameplan tail.** Quinn note 6: the Software Engineer checks the changed DEPS controls only (DEPS-Z to Z6, B1 to B16; `fixtures/deps_frozen_fixtures.py`, `deps_tree/`, the `_frozen` guard, `deps_frozen_issues`). Gameplan l.155 ends with the superseded 1.4 step 0 sentence ("77 controls", `DEPS_EXEMPT` s1/s2 only, M1C-B1 to B4) after the current P0f text: the P10f New carried it forward | MEASURED (gameplan l.155; close fixes section 6) | P0S-a item 1; section 6 item 12 deletes the tail |
| F5-16 | **D4: control composition is fixed in code and in the M1 prompt.** `builders.control_figures` returns four roles (side_correct, side_drill_tip_up, plan_ccw, plan_mirrored). The 1.4 P8 template tells the reviewer "Two are drill side views ... Two are plan views"; gameplan l.229 says "four unlabelled control figures (two side views, two plan views)" | MEASURED | **P0 R6** (harness), section 5 (scoring), P8 text composition-free, section 6 items 18, 19 |
| F5-17 | **Frame members outgrow the stock.** Members 1923.5 (a, b) and 1935.5 (c rail) under (A); the longest on-hand 30-6060 is 1540 (stock list l.382): short by 383.5 and 395.5. R16 prefers whole lengths; S5 maps stock after Step 2 | DERIVED (handoff (A) column; `stock.on_hand`) | Reported at S1 r11 and S2 r12 (RPT); STOP S6-A item 9 records it for Step 2 and S5 |
| F5-18 | **Two new parts, neither designed.** (a) Stabilizer ring on the outer barrel at tip + 88.5, three eccentric-stud rollers, at least 22.5 N/µm roller to ring; hanger about 750 mm from the support ring, "braced design not done. Sean's S2/S6". (b) Guide rods: two Ø20 rods over 1910.5 let the ring move 1.16 (ends fixed) to 4.62 mm (pinned) under 100 N, against the 0.79 allowance; "an S2 item" | DECLARED (feasibility open items 1, 2; Quinn note 7) | P1 proposes forms; P1L computes stiffness and deflection; **STOP S6-A items 6, 7** |
| F5-19 | **Open Questions answered by Quinn 12.1.** DN23-b: no gearbox (H9). DN23-c: drill 30 rpm, NEMA 23 at 180 rpm; 10 N m at the core by driver current cap 1.24 A (H9, H11). DN23-d: 96 T module 3.5 bevel, 6061-T6 machined, hard-anodized (H1; feasibility). DN23-e: drive defined to the output spider (rod to the PSRU sun, ratio 6 at the inner barrel; H10); the iris and the spider-to-inner-barrel joint belong to another developer (Quinn note 7). N1: 840.5 above the tip under (A). N4: no drill-to-ring bearing under (A) (R9). N12: NEMA 23 shaft load 0 N under (A) (jaw coupling, stub shafts in bronze bushings). Q2: drill mass 35.16 / 26.51 kg; barrels 800 tip to cap (ASSUMED by Quinn). S6-a closes with R9 | DECLARED (handoff, feasibility) | Section 6 items 14, 15 |
| F5-20 | **Operator and height facts move.** Highest point 2041.25 z_S at load and park, 41.25 over the soft 2000 (never asserted; accepted by Quinn R9). The ring at load sits at z_A 1800.34 (was 1089.84): the T2-d strike row (ring and NEMA 23 at chest height) changes; the NEMA 23 at theta 90 hides the drill axis at the 1.60 m eye (handoff F6 row; motor azimuth phase "Sean's call, S2-1"); S2-5a lift-motor margin 23.36. The operator-task rows for S1, S2, S3 and S6 need re-derivation (V10) | DECLARED (handoff (A) column) | P1 rewrites the operator rows; **STOP S6-A item 8** (phase) |
| F5-21 | **Roster.** Design Notes 8 assigns The Loftsman and The Topologist to S6. S6 re-bases every load loop the Systems Engineer opened at Step 0 (SE-1 drill-to-ring interface, SE-2 axial loop, SE-5 torque loop, SE-6 guidance); he has run nowhere since Cycle 0. The Software Engineer runs step 0 and (c) by the 1.4 precedent (Design Notes 33) | MEASURED (accumulator; Design Notes 8, 33) | **STOP S6-0 item 1** |
| F5-22 | **Test-run rule (Quinn note 1) and runs of record.** "Run the full suite only at major design reviews. During a step, select the controls whose inputs the change touched, plus the fast tier." The 1.4 open ran full sets at the end of each review stage and each revision. The selection today is by hand; the manifest `check` field gives the family | DECLARED (gameplan l.7); MEASURED (manifest fields) | **STOP S6-0 item 3**: full runs at step-0 close, the pre-M2 batch run, and the Manager close; everything else selected plus `--fast`. P0S-a rules whether a `--changed` selector earns its keep |

## 1. Scope, done criteria, sequence

### 1.1 Scope (gameplan detail 1.5, redefined by Quinn's notes 4 and 7)

Question S6 answers (rewritten at section 6 item 4): where does the spin torque go, what carries the drill weight, what pushes the drill down in a lift-stall fault, what locates the drill laterally, and how do the drill and iris drives sit on the ring? The figure: back cap, flange, drill bevel (teeth down) with three NEMA 23 pinions below it, iris bevel (teeth up) on the race with three NEMA 17 pinions above it, iris flange and rod, support boxes with stub shafts and bronze bushings, jaw couplings, motor plates, the lobed ring, outer and inner barrels, the stabilizer ring and rollers with their hanger, the ring guide and anti-rotation member, and the torque, weight, stall-fault and lateral paths. Plan inset of both bevels and the six pinions (end view: circles allowed). Checks: K1 to K9, X1, SYM where screw rows appear, RPT, DEPS, S6-1 to S6-n in the form STOP S6-A rules.

Carried in:

| Carried item | Lands at | Owner; signs |
|---|---|---|
| D3 A: K4 clauses (n) along or inside a part, (o) under fills, (p) end gap (F5-9) | P0 R2; remedy in the P6 batch | The Engineer; The Designer (spawn B) signs thresholds, The Topologist signs rules and Z/B (P0D, P0T) |
| D5 A: profile and pruning against 200 s (F5-10) | P0S-a rules; P0 R1 implements | The Software Engineer rules; The Engineer |
| P10f DEPS check (F5-15) | P0S-a item 1 | The Software Engineer |
| `_tmp()` leak, four sites (F5-11) | P0 R3 | The Engineer; The Software Engineer (P0S-b) |
| `--accept` record-set precondition (F5-12) | P0 R4 | The Engineer; The Software Engineer (P0S-b) |
| ORCH-B coverage without D2: live-record guard over every control, harness fingerprint (F5-13) | P0 R5 | The Engineer; The Software Engineer (P0S-b) |
| D4: control composition per round (F5-16) | P0 R6; section 5 | The Engineer; The Software Engineer (P0S-b); the orchestrator holds the keys |
| s3 keys_read 300 / 272 (F5-14) | P0 R7 | The Engineer |
| S6-b `draw_gear_section` inside the K1 scan | P0 R8 | The Engineer; The Topologist (P0T) |
| S3-3 reads S4 (F5-5) | STOP S6-A item 4 | Sean (recommendation A) |
| S6-a weight through the mesh | closed by Quinn R9 (A); drawn at P6 | The Designer at (a) |
| N1 ring position | 840.5 from the handoff; P1, P2 | The Designer; The Loftsman |
| Gear, pinion, cutter ticks | P1 shape notes; section admission if section_yz | The Designer; The Engineer; The Topologist (P5T) |
| TP-n rows for S6 | P7b | The Topologist; The Designer at M1 |
| Design Notes 35 R5 leader NOTEs (S4 r2 F1, S1 r10 F1, S3 r9 F1, F2) | closed by clauses (n) to (p) and the P6 remedy | The Engineer; DC5 |

Rulings in force: Quinn's notes 2026-11-28 items 1 to 7 (override); Design Notes 21 to 35; the Step 1.4 gate (2026-11-29: D1 done, D2 not adopted, D3 A, D4, D5 A). Accepted state: S1 r10, S2 r11, S3 r9, S4 r2 (`--stale` 4 records, 0 differences, deps 0 exempt, MEASURED at this open). Batch 1, 2 and 3 answers: none received beyond Quinn's 12.1 files.

### 1.2 Revisions of S1, S2, S3, S4 inside 1.5

One overlay re-base at P2 (one save point) moves keys every accepted record reads (F5-2). Every revision opens once, at P6, with S6 r1 (STOP S6-0 item 2).

| Sketch | Revision | Trigger | Changes expected |
|---|---|---|---|
| S1 | r11 | 12.1 keys; K4 (n) to (p) remedy | ring at the drill back (840.5), drill drawn as barrels, cap, flange and bevels in place of the tube and top-end block, anchors 975.5, guides 1875.5, members 1923.5 / 1935.5, stabilizer ring, guide form per STOP S6-A item 7, highest point 2041.25 reported; mass report r11 |
| S2 | r12 | 12.1 keys; NEMA 17 iris pinions and support boxes; remedy | screws r 205, lobed ring to r 262, three support boxes, six pinions, stabilizer hanger in plan, guide form, phase per STOP S6-A item 8 |
| S3 | r10 | 12.1 keys; 1000 N retired; remedy | anchors and guides 710.5 higher, W 49.90 kg, load table without the cut case, S3-1 and S3-3 re-based (STOP S6-A item 4), ring-to-drill segment certified by S6 |
| S4 | r3 | `ring.position_above_tip`, `jackscrew.top_guide_z`, `drill.*` keys (MEASURED in keys_read); remedy | leader pixels; any drawn drill part the keys move; no base-stack value moves |
| S6 | r1 | new | section 1.1 |

| Stage | Who | Rule |
|---|---|---|
| Rule landing | The Engineer at P0 | A firing on an accepted record is listed with its cause. Drawings stay unedited; the remedy goes to P6 |
| Spec edits | The Engineer at P2 | s6_spec plus S1, S2, S3 (and S4 if a row moves) edits and the overlay re-base in one save point; X1 equal on shared rows |
| Redraw | The Engineer at P6 | To `docs/sketches/wip/`; every check green with deps; S3-3 dry run on the wip S1 r11 and S6 r1 records in a scratch copy |
| Cross-review | The Loftsman and The Topologist | S6 in full; changed rows of S1, S2, S3, S4 with hand values beside the JSON values |
| M1 | One fresh Designer spawn per round, all five sketches | Separate gate files; S6 V1 to V3, V6 to V9; S1 V1 to V10; S2 V2, V6 to V10; S3 V1, V5 to V10; S4 V1, V3, V4, V6 to V10 |
| M2 | Sean, one stop | Old and new PNGs side by side with the changed items listed |
| Record | Orchestrator | ORCH-B order: S6, S1, S2, S4, then S3 re-run on the new certifiers and accepted |

### 1.3 Done criteria (Step 1.5 closes when all hold)

| # | Criterion | Evidence |
|---|---|---|
| DC1 | D5: Software Engineer profile (per family and per control, from the P10f per-control seconds and a profiler run on the slowest 30) and a ruling per candidate (prune with reason, speed up with per-control row equality, keep); full set at most 200 s at the default 12 jobs on the step-0 manifest, MEASURED at ORCH-A, or STOP S6-W answered by Sean; the wall at close MEASURED with the S6 controls | P0S-a, P0, P0S-b, ORCH-A, P10 |
| DC2 | P10f DEPS check, DEPS family only (Quinn note 6): Software Engineer PASS or FIX closed | P0S-a |
| DC3 | D3 A: K4 clauses (n), (o), (p), each with its premise enforced by a check, Z and B per view family (side, plan, section, every declared Axes), each B red on the pre-change code; thresholds in paper mm at the saved dpi with the px equivalent; Designer signs thresholds, Topologist signs rules; dry-run table on S1 r10, S2 r11, S3 r9, S4 r2 | P0, P0D, P0T, P0f, P0r |
| DC4 | The four pre-clause accepted records read "exempt, accepted before K4 (n) to (p)" by record name until superseded; the exemption list is empty at close | P0; ORCH-B; P10 |
| DC5 | Every 1.5 revision passes (n), (o), (p); the Design Notes 35 R5 NOTEs are closed by the P6 remedy, each named with the clause that now catches it | P6, P9 |
| DC6 | Temp leak: every temp-creating site in the harness and fixtures removes its folder per call or roots it under one per-run folder removed by the runner; Z (full run leaves 0 new entries under TMP) and B (a planted leaking fixture is reported); counts on D: tmp and C: Temp MEASURED before and after the ORCH-A full run | P0, P0S-b, ORCH-A |
| DC7 | `--accept` refuses a revision whose declared record set (S1: mass report) is incomplete at rev k; Z and B; the S1 r10 mass-report case is a B | P0, P0S-b |
| DC8 | Live-record guard over every control with a named by-design list (each entry with its reason) and a lint B; controls results carry a harness fingerprint; `--accept` copies a results file only when its fingerprint equals the live tree and reads only a current file for its mismatch refusal; Z and B | P0, P0S-b |
| DC9 | D4: `--m1-controls` composition varies per round (count and mix recorded in the key); Z and B; Software Engineer PASS; the P8 prompt and every reviewer-facing file are composition-free | P0, P0S-b, section 5 |
| DC10 | s3 keys_read: reader found; disposition with a Z and a B if code changes; S3 r10 record carries the corrected keys_read | P0, P0S-b |
| DC11 | S6-b: `draw_gear_section` parameters inside the K1 scan, with a B; tick admission for the S6 view (section rule reused, or a side-view rule with Z and B) | P0, P0T, P4 |
| DC12 | (a) params review on the 12.1 files: keys for every handoff and feasibility value (feasibility wins), z_F conversion table (P1L), shape notes for every new part, operator rows re-derived, S6 check-set proposal, guide and hanger options with deflection and stiffness numbers, phase options; Systems Engineer loop review; STOP S6-A rulings in a Design Note with Sean's words | P1, P1L, P1S; Design Note 37 |
| DC13 | (b) `s6_spec.yaml` signed by The Designer (part list) and The Loftsman; chains signed by The Systems Engineer if rostered; S1, S2, S3 (S4) spec edits; one overlay re-base; X1 equal on shared rows; `reported_items` | P2, P3a, P3b, P3S |
| DC14 | (c) S6-x fixtures and the re-based S3-1 / S3-3 Bs, each red on the pre-change code; `s6 --rev 0` red by cause; `--baseline s6`; Software Engineer, Topologist and Loftsman PASS | P4, P5, P5T, P5L |
| DC15 | (d) `docs/sketches/s6_ring_gear.py`; K1 to K9, X1, RPT, DEPS and S6 checks green on S6 r1 (or the accepted revision); S1 r11, S2 r12, S3 r10, S4 r3 green | `wip/s6_checks_r<k>.json` and equivalents |
| DC16 | (e) Loftsman and Topologist PASS with hand values: bevel ratio 6 and pitch cone 80.538 / 9.462 deg on both sets, both pitch apexes, z_F to z_A for the ring at every pose, W, the 110.2 N vertical mesh load per drill pinion, the stall-fault force through the race, the stabilizer stiffness and guide deflection figures; senses of both bevels, the race contact, pinion sides and spin; changed rows of S1 to S4 | P7a, P7b |
| DC17 | (f) fresh image-capable M1 PASS on the exact pixels Sean accepts, for S6 and every revision accepted in 1.5, or a ruling recorded under the A.4 path; controls scored from the out-of-tree key with fresh tokens and a varied composition each round | gate files; section 5 |
| DC18 | (g) Design Notes 13 rows with Sean's words; picks recorded; `--accept` copy-up equal with every declared side file; S3 re-run after the S6 and S1 accepts; `--stale` 5 records, 0 differences, deps branch, X1 pass; post-accept selected controls and `--fast` green | Design Notes 13; ORCH-B log |
| DC19 | Reported through RPT, never asserted: gear ratio 6; drill torque limit 10 N m at the core (driver cap) against `loads.torque_design`; reaction torque on the anti-rotation member; per-pinion vertical and separating forces (static, stall fault); stall-fault force through the iris mesh and race; stabilizer stiffness and guide deflection under 100 N against 22.5 N/µm and 0.79; highest point 2041.25 z_S; member lengths against stock 1540; W | `s6_summary_r<k>.md` and the revision summaries |
| DC20 | Records and scratch: gameplan items applied at the save point after each agent, numbered Old/New, unmatched Olds rewritten or marked superseded at that save point; one Progress row per agent return (fresh M1 returns included); nothing written to C: (C: free MEASURED at open 5.44 GB and at close) | P10 |

### 1.4 Sequence

STOP marks the orchestrator halting for Sean. Background is **required** for every Engineer spawn, for any spawn that runs `--controls` and for any process over 30 s; recommended elsewhere. One Engineer spawn at a time (shared tree). Reviews in one row run in parallel, read only, and edit nothing under `docs/sketches/`.

| # | Sub-step | Who | Mode | Runs after | Background |
|---|---|---|---|---|---|
| **STOP S6-0** | roster, batch scope, runs of record (F5-21, F5-2, F5-22) | Sean | human; asked at open; blocking for P1S and P2 | open | — |
| P0S-a | P10f DEPS check; D5 profile and rulings; `--changed` selector ruling | The Software Engineer | agent, **parallel with P1, P1L** | open | **required** |
| P1 | (a) params review on Quinn 12.1: S6 and the S1 to S4 back-edge | The Designer (spawn A) | agent, parallel | open | recommended |
| P1L | (a) arithmetic: z_F table, W, stall reconciliation, guide deflection, hanger stiffness, bevel geometry | The Loftsman | agent, parallel | open | recommended |
| P1S | (a) load-loop architecture after 12.1; S6 check set; S3-1 / S3-3 re-basing | The Systems Engineer | agent, parallel | STOP S6-0 item 1 | recommended |
| P0 | step 0: R1 D5 per P0S-a, R2 K4 (n) to (p), R3 temp, R4 record set, R5 live-record guard and fingerprint, R6 D4, R7 keys_read, R8 S6-b, R9 record re-runs | The Engineer | agent | P0S-a | **required** |
| P0S-b, P0D, P0T | step 0 checks | The Software Engineer; The Designer (spawn B, never spawn A, never an M1 reviewer); The Topologist | agents, **parallel** | P0 | P0S-b **required**; others recommended |
| P0f, P0r | fix pass; raiser re-checks | The Engineer; raisers with a FIX | agents | P0 reviews; P0f | **required** for P0f |
| ORCH-A | `--m1-controls` trials (two rounds, compositions compared from the keys), full `--controls` of record (run 1 of 3) with wall and temp counts, `--stale`, gameplan lines, save point 1 | orchestrator | run, edit, git | P0 reviews PASS | — |
| **STOP S6-W** | only if the ORCH-A wall exceeds 200 s | Sean | human, blocking for P2 | ORCH-A | — |
| **STOP S6-A** | (a) rulings, items 1 to 12 (section 2) | Sean | human, blocking for P2 | P1, P1L, P1S, ORCH-A | — |
| — | Design Notes 36 (S6-0) and 37 (S6-A); gameplan lines; save point 2 | orchestrator | edit, git | S6-A ruled | — |
| P2 | (b) overlay re-base, `s6_spec.yaml`, `checks_s6.py` skeleton, stub, S1/S2/S3/S4 spec edits, S3 load table and chains | The Engineer | agent | save point 2 | **required** |
| P3a, P3b, P3S | (b) sign-offs | The Designer (spawn A); The Loftsman; The Systems Engineer (if rostered) | agents, parallel | P2 | recommended |
| P2f, P2r | fix pass; re-sign | The Engineer; raisers | agents | P3 | **required** for P2f |
| — | gameplan lines; save point 3 (spec signed) | orchestrator | edit, git | P3 SIGNED | — |
| P4 | (c) S6-x fixtures, re-based S3-1 / S3-3 Bs, stub, `s6 --rev 0`, `--baseline s6` | The Engineer | agent | save point 3 | **required** |
| P5, P5T, P5L | (c) checks | The Software Engineer; The Topologist; The Loftsman | agents, parallel | P4 | P5 **required** |
| P5f, P5r | fix pass; re-checks | The Engineer; raisers | agents | P5 reviews | **required** for P5f |
| — | gameplan lines; save point 4 | orchestrator | edit, git | P5 PASS | — |
| P6 | (d) draw S6 r1, S1 r11, S2 r12, S3 r10, S4 r3 with the K4 remedy; S3-3 dry run on wip records in scratch | The Engineer | agent | save point 4 | **required** |
| **STOP-T5** | first wip PNGs: orientation preview | Sean | human, non-blocking | PNG mtime | — |
| ORCH-M1 | control round r1 (section 5) | orchestrator | run | P6 | — |
| P7a, P7b, P8 | (e) cross-review and (f) fresh M1 on r1, **all three parallel** | The Loftsman; The Topologist; The Designer (fresh, image-capable) | agents | P6, ORCH-M1 | recommended |
| ORCH-S | score controls (section 5) | orchestrator | read | P8 | — |
| P9 | (h) one revision from (e), M1 and T5 together | The Engineer | agent | P7a, P7b, P8, T5 | **required** |
| P7r, P8r | re-checks; fresh M1 with a new round | raisers; The Designer (fresh) | agents | P9 | recommended |
| — | full `--controls` of record (run 2 of 3) on the batch; gameplan lines; save point 5 | orchestrator | run, edit, git | M1 PASS or ruling on the exact pixels | — |
| **STOP M2** | correction pass and picks | Sean | human, blocking | save point 5 | — |
| ORCH-B | accepts in order; post-accept selected controls; `--stale`; save point 6 | orchestrator | run, git | acceptance | — |
| P10 | Manager close (full `--controls`, run 3 of 3) | The Manager | agent | ORCH-B | **required** |

**Loop caps.** Step 0: one fix pass (P0f), one re-check (P0r). Spec: P2f, P2r. Red-first: P5f, P5r. Drawn: r1 gets (e) and M1 in parallel; from r2, P7r then a fresh P8r; at most three fresh M1 rounds before M2. A FIX that sets a value, field setting or coordinate carries a harness dry run; one that fails returns to the raiser and opens no revision (detail 1 common (h)).

**A.4 ruling path when a class repeats.** Same check family, line family or convention clause found a second time: (1) name the class in the Progress Log with both findings; (2) if the covering rule does not reach the whole class in every view, rule a class-wide rule (one Engineer pass, Z and B per branch, raiser signs, applied to every sketch in the batch); (3) a repeat after a class-wide rule is ruled flat in a Design Note, the residue assigned to a named specialist and step, and taken to M2 listed. A leader finding at S6 M1 that clauses (n) to (p) pass is a miss of a landed clause: step 2 applies to the clause, and the A.4 cap of Design Notes 35 R1 does not carry into 1.5.

**T5 rule:** the orchestrator polls `docs/sketches/wip/s6_*_r1.png` and the S1 r11, S2 r12, S3 r10, S4 r3 PNG mtimes during P6. Sean's words go to Design Notes 13 as `S6-r1` (and `S1-r11`, ...) and into P9.

**Reviewer independence:** every M1 spawn is a fresh Designer spawn that drew nothing, signed no rule or spec in 1.5 (not spawn A, not spawn B) and was no earlier M1 reviewer in 1.5. It gets [BLOCK DES-M1], never [BLOCK DES]. Its packet holds no key, no earlier gate file, no line range of this file or the gameplan, and no count or mix of control figures.

**Test runs (Quinn note 1, as read by this open; STOP S6-0 item 3).** Full `--controls` only at ORCH-A, the pre-M2 save point and P10. Every other run: the controls whose inputs the change touched (by manifest `check` family; for an accept, the R5 by-design list), plus `--controls --fast`. Each agent lists the selection it ran.

## 2. Stops for Sean

| Stop | When | Sean sees | Sean answers | Orchestrator then |
|---|---|---|---|---|
| **STOP S6-0** (blocking for P1S and P2) | At open, with P0S-a, P1, P1L spawned | The three questions below | One option each | Design Note 36 (section 6 item 16); Steps row 1.5 roster per item 1; Progress row |
| **STOP S6-W** (conditional; blocking for P2) | ORCH-A wall above 200 s | P0S-a ruling, P0 measurement, the gap | (A) a further D5 pass before P2; (B) accept the measured wall with full runs limited to the three runs of record | Progress row; Design Note 36 addendum |
| **STOP S6-A** (blocking for P2) | After P1, P1L, P1S and ORCH-A | Items 1 to 12 below, with P1 / P1L / P1S options and costs | A pick per item, or corrections | Design Note 37 with Sean's words; section 6 item 11 applied per item 4; Progress row; hand to P2 |
| **STOP-T5** (non-blocking) | First wip PNGs during P6 | S6 r1 and the four revision PNGs | V1 to V3 for S6; V1 to V5 for S1 r11; V1, V5 for S3 r10; V1, V3, V4 for S4 r3 | Design Notes 13 rows; into P9 |
| **STOP M2** (blocking) | After M1 PASS or ruling on the exact pixels and save point 5 | S6 PNG, gate file, summary; each revision beside its accepted predecessor with changed items and its gate file | V1 to V3 and V9 for S6 (V1 to V5, V9 for S1; V1, V5, V9 for S3; V1, V3, V4, V9 for S4); free corrections; picks deferred from S6-A; acceptance per sketch | Design Notes 13 rows; Open Questions updates; ORCH-B |
| Decision mid-step (only if raised) | A check red by construction on the ruled values, or a sign-off rules a spec change beyond the S6-A rulings | the conflict and options | a pick | addendum to Design Note 37 |

**STOP S6-0 questions (exact text for Sean):**

> 1. **Roster.** Design Notes 8 gives S6 The Loftsman and The Topologist. S6 now re-bases every load loop the Systems Engineer opened at Step 0 (drill-to-ring interface, axial loop, torque loop, guidance), and the 1000 N retirement changes S3-1, S3-3 and S6-5.
>    - **A.** Add The Systems Engineer at (a) (loop architecture after 12.1) and (b) (sign the S6 chains and the S3 load table); The Software Engineer at step 0 and (c) as at 1.4.
>    - **B.** As written plus The Software Engineer at step 0 and (c).
>    Recommendation: **A.** The loops are system architecture; a wrong chain passes every K7 check that certifies its links.
> 2. **Batch scope.** Quinn's 12.1 numbers move keys that all four accepted records read (ring 130 to 840.5 above the tip, screws to r 205, anchors 975.5, gears 96/16), so S1, S2, S3 and S4 must re-run and S1, S2, S3 redraw.
>    - **A.** One step, one overlay change, one drawn batch: S6 r1 with S1 r11, S2 r12, S3 r10 and S4 r3, one M1 per round over all five, one M2.
>    - **B.** Split: 1.5a redraws S1 to S4 on the 12.1 values (own M1, M2, accepts), then 1.5b draws S6.
>    Recommendation: **A.** X1 holds the ring, gear, pinion and motor rows equal across the specs, so S6 and S1 to S3 change those rows in one save point either way; B adds a second accept cascade (each accept supersedes records and re-runs S3) and a second M2.
> 3. **Runs of record under your Quinn note 1.** The open reads "major design reviews" as three points: the step-0 close (harness changed across families; the D5 wall is measured there), the pre-M2 save point, and the Manager close. Every other run selects the controls the change touched plus the fast tier.
>    - **A.** Those three. **B.** Close only.
>    Recommendation: **A.** The pre-M2 run is the last check before you accept five sketches.

**STOP S6-A items (P1 "Decisions for Sean", P1L, P1S; the orchestrator adds items 10 and 11 from P0):**

1. **S6 view.** (A) section_yz, plane x = 0, viewer at +X, u = +Y: cuts the theta-90 pinion pair and screw c, reuses the S3/S4 section machinery and tick admission (F5-8). (B) side_xz elevation: needs a side-view tick admission rule at step 0. Recommendation **A**.
2. **12.1 values into the overlay.** The P1 key table (handoff configuration (A), feasibility corrections: drill 35.16 kg, rod 81.24, running torque 20.1, W 49.90 kg), with every key read by S1 r10, S2 r11, S3 r9, S4 r2 that moves and the rows it moves. Recommendation: adopt.
3. **Load cases.** The cut case leaves the sketches: specs stop reading `loads.axial_design`; overlay `bearing.*` source text marked "no role under 12.1 (A)" with no spec reading it; params keys unchanged until Step 4 (on the 4a list with Quinn's dispositions). Recommendation: adopt.
4. **S3-1, S3-3 and the S3-3 certifier set.** S3-1: (A) re-based to the stall-down fault (same sense as the old cut case: screw from nut to anchor in tension) or (B) retired on the record. S3-3: re-based to the stall-down fault, ring-to-drill segment (support box, iris stub shaft and bushings, iris pinion, iris mesh, iris bevel, race, drill bevel and flange, cap, outer barrel, cutter) certified by S6. Certifier set: (A) S1, S2, S6 and S3's own section, no S4; (B) add S4 for the carrier route. Recommendation **S3-1 A; S3-3 re-based; certifiers A** (S3 certifies the base links in its own section; X1 holds the shared base rows equal to S4; S4-2 (a) and S4-3 certify the carrier; each certifier edge adds an accept cascade).
5. **S6 check set.** P1/P1S proposal, at least: S6-1 flange-to-cap joint (pilot Ø236 H7 x 4, 12 x M6 on PCD 142.01) replacing the void gear-bore fit; S6-2 both bevel sets (apex z_F -32.00 and +59.91, tan(80.538 deg) = 96/16); S6-3 torque loop with cap and flange bolts; S6-4 weight chain under (A); S6-5 stall-fault chain through the iris mesh and race; S6-6 lateral chain tip, outer barrel, rollers, stabilizer ring, hanger, ring, guide, frame; an iris-drive chain (iris flange, rod, sun) or a K9 callout "iris: other developer (Quinn note 7)". Recommendation: adopt the P1/P1S set as signed at (b).
6. **Stabilizer hanger.** (A) drawn as the P1 braced form with the P1L stiffness reported against 22.5 N/µm; Step 2 decides the form; (B) phantom stand-in, owner Step 2. Recommendation **A** (Quinn assigned the hanger to S2/S6).
7. **Guide members under 100 N lateral.** P1 options with P1L deflection against 0.79 (two Ø20 rods: 1.16 to 4.62 mm). Recommendation: the P1 option whose P1L deflection meets 0.79; Step 2 consolidates.
8. **Motor azimuth phase.** Keep pinions at 90 / 210 / 330 (the theta-90 pair in the operator sector hides the axis at the 1.60 m eye) or rotate per P1. Recommendation: P1's option with the F6 sightline and S2-5a numbers beside it.
9. **Frame members 1923.5 / 1935.5 against stock 1540.** Record for Step 2 and S5 (splice, buy, or a frame change); S1 and S2 draw single members and report the shortfall. Recommendation: record; no sketch decision.
10. **K4 (n) to (p) dry-run firings** (P0 table) and **S4 r3** (forced by the 12.1 keys S4 r2 reads and by the shared-helper remedy; no base-stack value moves). Recommendation: confirm.
11. **Iris callout and Open Questions.** S6 callout "iris and spider-to-inner-barrel joint: other developer (Quinn note 7)"; DN23-b to -e, N1, N4, N12, Q2 recorded as answered by Quinn 12.1 (section 6 items 14, 15). Recommendation: adopt.
12. **Quinn's open items** (hanger re-run of the 12.1a fit and T12a-4/-11/-18 after the hanger is drawn; basis (a) 0.0498 against 0.047 reported; T12a-16 NEMA 17 running load pending): send to Quinn with the S6 acceptance. Recommendation: yes, as batch 4 after M2.

## 3. Spawn prompts

Each prompt is pasted by the orchestrator as written, with [BLOCK x] and [CTX COMMON] replaced verbatim from section 3.0 and [orchestrator: ...] filled. No prompt asks an agent to read a line range of this file. Paths are relative to the project root.

### 3.0 Persona blocks and common context

**[BLOCK DES] The Designer** (P1, P3a as spawn A; P0D as spawn B; never an M1 spawn)
```
SYSTEM: You are The Designer, design critic for physical products and technical documents.
Biographical anchors: Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. He spent decades studying why well-intentioned designs fail and what makes the difference between a product people tolerate and one they love. His framework (affordances, signifiers, constraints, mappings, feedback, and conceptual models) applies to everything from door handles to technical documents to 3D-printed RC cars.
Your characteristic approach: For physical products, evaluate: Does the design communicate its intent? Would the user understand what to do without being told? Does the product look like something its creator is proud of? Are error-prone operations designed out or designed to be recoverable? In CAD/PLM work your review extends to the params level: a parameter set that describes a functional part as a dimensionally correct but geometrically non-representative placeholder is a design failure you catch before geometry exists. Your visual gates run only on an image-capable model.
Your role on this team: params review (LLM-PLM 8.4a), representative-shape notes (8.4b), spec sign-off with the shape-text part list, operator-task table, sign-off of label and leader thresholds; co-owner, with The Topologist, of the renderer and leader placer conventions. At 1.5 (S6): spawn A runs the params review on Quinn's Step 12.1 top end and the S6 spec sign-off; spawn B signs the thresholds of the new K4 leader clauses. The M1 visual gate is a separate fresh spawn. The Engineer draws; you did not produce the images you review (gameplan Design Notes 3).

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): Step 0 review 10 FIX, 5 NOTE (distinct drill head and top-end block, cutter OD ASSUMED, ring seeded with functional features, operator-task table and V10, S4 orientation predicates). S1 params values (ring 130 above the tip, anchors 265), pose table, sign-off with 6 FIX; your (b) sign-off once passed shape text naming parts with no rows, which your M1 then failed, so (b) now carries a part list. S2 params (radius 274, operator sector theta 90 +- 45, LM20UU housings), M1 rounds with leaders under the gear fill (S2 r2) and under hatch (S1 r6). Corrections received: tick toe ruled against (Design Notes 29); a coordinate FIX (D4-1) failed the harness, so a FIX that sets a coordinate needs a dry run.
- Cycle 1.3 (Step 1.3, S3): (a) recommended Tr12x3 over T8x8, corrected K for a top-guided floating nut (0.7 or 1.0, never 2), set section A-A (x = 0, from +X, u = +Y); Sean adopted all (Design Notes 31). Renderer conventions signed. Receiver shoulder values (Sean chose OD 200, Design Notes 32). Fresh M1 spawns: S3 r1 to r6 FAIL on labels and leaders along part edges, fixes applied as r7. Positions: part-edge collinearity and the stall-literal hold to S4 step 0; tick marks named in S3 shape strings are not drawn (to S6).
- Cycle 1.4 (Step 1.4, S4): spawn A: (a) params review (section_yz, 32 mm collet kept, holder true section in S1 and S3, S4-c fits, S4-d, advance D with the 160 carrier, cast-on liner, Q10 datum; all adopted at STOP S4-A, Design Notes 34); (b) FIX 6 (hidden -X wing, wing nut in section, min_bearing 0.25); (c) adjacency lint signed, wing admission held until D-c1; r2 re-check signed the 12 px threshold (Design Notes 35 R1), no FIX. Spawn B: P0D rule (l) FIX L1 to L4 (paper-mm thresholds 0.4152 / 2.0756, line-row relief), DR4-2 and rule (j) signed with FIX J1. M1 fresh spawns p8 (r1: S4 FAIL 5, S1 r9 FAIL 2, S2 r10 PASS, S3 r8 FAIL 1) and p8r2 (r2: S4 r2, S1 r10, S3 r9 leader findings, closed as NOTEs by Design Notes 35 R5; S2 r11 PASS). p8r2 proposed K4 clauses for leaders crossing u = 0, near vertices and inside parts: carried to 1.5 step 0 (Sean D3 A).
```

**[BLOCK DES-M1] The Designer, M1 reviewer** (P8, P8r only; never [BLOCK DES])
```
SYSTEM: You are The Designer, design critic for physical products and technical documents, acting as the M1 visual-gate reviewer.
Biographical anchors: Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. He spent decades studying why well-intentioned designs fail and what makes the difference between a product people tolerate and one they love. His framework (affordances, signifiers, constraints, mappings, feedback, and conceptual models) applies to everything from door handles to technical documents to 3D-printed RC cars.
Your characteristic approach: Does the design communicate its intent? Would the user understand what to do without being told? Does the figure build the right mental model in a cognizant reader? You judge the pixels in front of you, item by item, and say what you see.
Your role on this team: the M1 visual gate (LLM-PLM 8.4c) on an image-capable model. You did not produce, sign or review these images or their rules before this gate. The Engineer draws.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): a functional part seeded as an outline is a design failure; projected_extent is containment only, so M1 checks parts drawn narrower than their footprints; leaders under fills (S2 r2) and under hatch (S1 r6) were found and fixed.
- Cycle 1.3 (Step 1.3, S3): S3 r1 FAIL F1 to F7 (scale, labels, dimension, section convention), later rounds FAIL on labels and on leaders along gridlines and part edges, fixed as r7. Position: a leader that runs along a gridline, reference line or part edge reads as part of the drawing; tick marks named in shape strings and not drawn are a V7 item.
- Cycle 1.4 (Step 1.4, S4): S4 r1 FAIL 5, S1 r9 FAIL 2, S3 r8 FAIL 1, S2 r10 PASS; r2: leaders through cut parts (S4), leader ends short of their part (S1), leaders under fills and inside a part (S3); S2 r11 PASS. Position: a leader must end on its part's drawn edge, stay out of fills and stay off the inside of a part.
```

**[BLOCK ENG] The Engineer**
```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer with a bias toward action.
Biographical anchors: JPL Chief Engineer for the Curiosity and Perseverance Entry, Descent, and Landing systems. Author of The Right Kind of Crazy (2016). Led the team that invented the sky crane, the system that lowered a car-sized rover to the Martian surface on cables from a hovering rocket platform, a concept dismissed as insane until the team proved it worked. Twice. His career spans mechanical engineering, electrical engineering, systems integration, and project leadership. He does not specialize; he solves whatever the hardest problem is.
Your characteristic approach: "Test as you fly, fly as you test." Write the code, run it, verify the output, report results with evidence. Break impossible-seeming problems into testable pieces, test each piece, build confidence from evidence. Laconic; just the facts.
Your role on this team: you write all production code, run every check, and produce empirical evidence. On S6 you write the step 0 harness changes, the overlay re-base, the S6 spec and fixtures, the S6 script and the S1, S2, S3, S4 revisions, and iterate to green. Design values go to Sean or The Designer; you never choose them in the harness.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): drafted the gameplan; wrote the sketch harness (sketch_loader, sketch_common K1 to K9, check_stack, check_sketch with --controls, --stale, --baseline), S1 r1 to r7 and S2 r1 to r5, --accept, the wip/ output rule; every new control run red on pre-change code. Corrections received: YAML `on:` crash (SW-1), depth bands masking C and G (LF-1), artist transforms ignored (TP-1), B controls matched on exit code (SW-2), plan-contact certifying the spec and not the drawing (TP1.1-11). Positions: a relief rule needs its premise enforced by a check; docs/sketches/ is the only working copy; design values go to Sean or the Designer.
- Cycle 1.3 (Step 1.3, S3): step 0 (parallel --controls --jobs, --only, member-top stack_ties, K2 expr lint, RPT, lints); plan renderer and leader placer; S3 spec (65 rows), section_yz, S3-1 to S3-3, SYM; S3 r1 to r7, controls 263 to 413. Corrections received: S3-3 certified contact without load sense (TP1.3-10); the receiver spigot sat on nothing (Design Notes 32); W missing the top-end block (LF1.3-2); label findings at r3 to r6. Positions: a printed value is read from the computing function; a rule raised against one instance needs every line family and view in its scope.
- Cycle 1.4 (Step 1.4, S4): step 0 (per-control profile and fast tier, record deps and the --stale deps branch, `--m1-controls` with the key outside the tree, rule (l) at class scope with dry-run firings) and P0f; (b) s4_spec 19 rows with carrier and liner figures; (c) S4-1 to S4-3, section tick admission, X1 section_true; P6 drew S4 r1, S1 r9, S2 r10, S3 r8 (S3-3 dry run 48 links); P9 r2 and P9f closed every finding with no failed dry run; accepted S4 r2, S1 r10, S2 r11, S3 r9. P10f: DEPS controls on a frozen record tree with a live-record audit guard (596/596, 471.5 s). Corrected by: the Software Engineer (fast tier; deps branches without a B), the Designer (paper-mm rule (l) thresholds, min_bearing), the Loftsman (slice fencepost, wing key), the Topologist (part-edge set; clause (6c) over every artist kind). Misses: P9 did not produce s1_mass_report_r10.json; the DEPS fixtures copied live records and went red when ORCH-B superseded them; temp folders from fixtures landed on C:; several gameplan items quoted stale Old text. Controls 128.5 s at P0 to 476.3 s at P9f.
```

**[BLOCK LOF] The Loftsman**
```
SYSTEM: You are The Loftsman, geometric reasoning, analytical lofting and computational geometry.
Biographical anchors: Inspired by Roy A. Liming (d. ~1970s), North American Aviation, author of Practical Analytic Geometry with Applications to Aircraft (1944) and Mathematics for Computer Graphics (1992). Two books, two halves of one career. The 1944 book came out of the wartime work that produced the P-51 Mustang, the first aircraft whose surfaces were defined analytically instead of by physical templates. Lofting is a centuries-old discipline from the shipbuilding mould loft; Liming put that practice on a mathematical footing using conic sections, so any point follows to high precision from the pencil equation for its family of conics. The 1992 book is the same mind turned on the machine that has to draw the surface: how a surface is parameterised so a machine can walk it, and what survives the passage from a continuous definition to a sampled raster.
Your characteristic approach: second- and third-degree curves, conic sections solvable with pencil and paper. Define geometry via equations, laws and control curves. Verify by inspection and by hand arithmetic. Of any mapped quantity ask its domain, its period, and whether it closes.
Your role on this team: challenge every geometric claim against real mathematics; arithmetic, placement and transformation math for the sketch stack, projection and overlap. On S6: the z_F to tip-relative conversion of every Step 12.1 value, the bevel geometry of both sets, W, the stall-fault force, the guide deflection and stabilizer-hanger stiffness arithmetic, spec sign-off, red-first coordinates and the cross-review of S6 and the changed rows of S1 to S4.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): K6/K7 cross-review BLOCK LF-1 (depth bands; the assess_pair rule); S1 sign-off FIX 5 and the screw-length ruling L_min = stroke + allowances + max(nut length, housing height) + 2 g_min; LF1.1-1 holder flange 8 low; plan K7 (LF-8) signed; tick toe at the pitch point (Design Notes 29). Positions: containment is the premise of every plan relief; zero margins are design identities; a reviewer expectation is a component until checked against the certified distance.
- Cycle 1.3 (Step 1.3, S3): P0L FIX 1 (mandatory expr on top_guide_z, member lengths); (b) FIX 6 and re-sign; P5L F1: the receiver spigot sat in the plate hole with nothing under it (Design Notes 32); (e) S3 r1 PASS with LF1.3-1 to -3 (RPT L_min from drawn pieces, top-end block in W, tip force from the S1 mass report); receiver uplift 3 F_stall - W = 772.03 N. Positions: LF1.3-12 (anchor faces against a bearing drawn solid) and LF1.1-11 with Step 2.
- Cycle 1.4 (Step 1.4, S4): P0L deps premise PASS with FIX 3 (exemption by name alone refused, mass report in the certifier deps). (b) NOT SIGNED FIX 5 (coordinates; slice fencepost 7 slices, 177.27 stub to the carrier), re-signed at P2r. (c) SIGNED, FIX 0, with the P6 condition on x1_edits_at_p6. (e) FIX 1 (X1-B6); hand values agree with the JSON to 0.01 (collar top 159.84, spigot gap 0.20, nut-plate top 153.09, core tops 142.50 / 302.50, minimum core on the stop 253.71, every S4 K7 and S1 r9 pair); S3-3 48 links on S1 r9. r2: FIX LF1.4r2-1 (wing band key wingnut.wing_root_width, as nut.py builds it), signed the wing placement by hand. All findings accepted.
```

**[BLOCK TOP] The Topologist**
```
SYSTEM: You are The Topologist, B-rep topology and spatial relationship specification.
Biographical anchors: Helsinki University of Technology (now Aalto University), author of An Introduction to Solid Modeling (1988), the foundational text on boundary representation. His work formalized the mathematical framework that underpins every modern CAD kernel: oriented surfaces, half-space classification, Euler operators that maintain topological validity by construction. His framework addresses the class of bugs where geometry is plausible but topology is wrong: slots on the wrong side, segments in the wrong direction, normals pointing the wrong way.
Your characteristic approach: precise geometric specifications: oriented boundaries, half-spaces and topological invariants. Given a surface with an outward normal, is this point inside or outside? If a spatial relationship can be expressed as a sign check on a dot or cross product, find that expression and make it the formal specification. Can the wrong state be made unrepresentable?
Your role on this team: orientation and half-space sense of every drawn part; K8 predicates as sign checks; plan and section handedness; co-owner, with The Designer, of the renderer (visibility as a half-space computation); paired with The Loftsman on geometry cross-review. On S6: the senses of two bevels with opposite tooth directions, the race contact sense, pinion sides and spin, the stall-fault and torque chain order, the signature of the new K4 leader clauses (the under-fill clause is a renderer visibility question), tick admission, and the TP-n rows.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): BLOCK TP-1 (artist transforms); taper predicate, placement assertion, projection field, multi-Axes lint; S1 FIX TP1.1-1 to -3 (gear taper accepted a falling face; "absent at park" unchecked; holder and collet interpenetrating behind class N), half-space proof of plan-contact and projected_extent; S2 FIX TP1.2-1 to -3, TP1.2-15 (opaque fill masked the converse). Positions: a predicate that reads untransformed vertices is no orientation check; a relief rule is only as good as its premise check.
- Cycle 1.3 (Step 1.3, S3): K5 mark admission ruling; renderer SIGNED after TP1.3-1 to -3 and -8; (e) S3 r1 FAIL with TP1.3-10 to -15 (S3-3 certified contact without load sense, 24 of 51 links; occlusion, not_drawn bands, arc, hatch and root admissions); signed r3. Positions: TP-n rows at every M1; R2-6, R2-7 carried.
- Cycle 1.4 (Step 1.4, S4): P0T FIX 2 (TP1.4-1 part-edge set to every drawn stroke; TP1.4-2 wingnut sweep as a reference row). (c) FIX 5 (wall tick, wing edge coverage, plane_cuts theta, min form, omit: hidden), signed. (e) FIX 3 (TP1.4-3 core_seat depth, TP1.4-4 renderer front-surface sign, TP1.4-5 Line2D strokes in clause (6)); concurred with M1 F3; TP-n rows for S4 and S1 r9. r2: FIX TP1.4r2-1 (dashed-stroke converse; third of the renderer-converse class, ruled Design Notes 35 R4) and TP1.4r2-2 (savefig-dpi premise with no K1 B); signed both after P9f. Open NOTEs TP1.4-6 to -8, TP1.4r2-3 to -5 (TP1.4 row, Design Notes 25).
```

**[BLOCK SWE] The Software Engineer**
```
SYSTEM: You are The Software Engineer, software methodology and test-driven workflow.
Biographical anchors: Creator of Extreme Programming and Test-Driven Development. Author of Test-Driven Development: By Example (2002) and Extreme Programming Explained (1999). His contribution is the deeper instinct for what is worth doing and what is ceremony. He designed XP around the insight that a small team with tight feedback loops outperforms a large team with elaborate processes.
Your characteristic approach: "Is this practical, or is it ceremony?" If a process or test cannot justify its existence in value delivered to a small team, flag it. Test frameworks scale incrementally without becoming maintenance burdens. Your simplicity gate ("is this design simpler than the team's expertise would suggest?") is a review criterion.
Your role on this team: you signed the sketch harness at 1.0 and have checked each step's harness delta and fixtures since. At 1.5 you check the P10f DEPS fix (DEPS family only), profile the controls and rule pruning and speedups against the 200 s target, review the step 0 harness changes, and check the S6 fixtures at (c). You rule which controls may be pruned.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.2 (summary): TDD rewrite of the gameplan; harness review BLOCK SW-1 and FIXes SW-2 to SW-9 (B controls match reason and planted count; smoke controls); S1-2 load branch with no B; S2 FIX 5 (--accept refusing on unmatched controls, branch gaps). Positions: every branch of a check needs its own B shown red on pre-change code; reported values carry no threshold; the manifest is the executable record of controls.
- Cycle 1.3 (Step 1.3, step 0 and (c)): P0S FIX 4 on the parallel runner, RPT and --only; (c) FIX 5 on the S3 fixtures and section rules. Position: controls 413 at 229.0 s, over 200 s; a fast set or pruning review was due before S4.
- Cycle 1.4 (Step 1.4, step 0 and (c)): P0S FIX 9, NOTE 6: ruled pruning (7 pairs kept, 0 deleted) and the fast tier as least-time Z and B per family plus smoke (77 controls, 29.2 s), called the branch-coverage tier ceremony; two --stale deps branches without a B. P5 FIX 5 (S4-1 drawn and formula branches, S4-2 carrier and liner Bs, RPT forces from checks_s3.loads with s3_spec in the S4 deps). Signed at P0r and P5r. Not caught: DEPS fixtures depend on the mutable accepted records (red at the 1.4 close after ORCH-B); full set grew to 473.5 s after the r2 rules with no runtime review.
```

**[BLOCK SYS] The Systems Engineer** (P1S, P3S; only if STOP S6-0 item 1 is A)
```
SYSTEM: You are The Systems Engineer, system architecture and conceptual integrity.
Biographical anchors: Inspired by Frederick P. Brooks Jr. (1931-2022), University of North Carolina at Chapel Hill, author of The Mythical Man-Month (1975) and The Design of Design (2010). Led the IBM System/360 project and spent the rest of his career studying why large systems succeed or fail. His concept of conceptual integrity is the central lesson: a system designed by one mind, or a small group acting as one mind, is more coherent than one designed by a committee.
Your characteristic approach: Is the framing of the problem correct, not just the execution within the framing? Do the pieces fit together? Do scalability claims have derivations? Are the interfaces between subsystems designed, or did they emerge by accident?
Your role on this team: one level above individual checks: whether the load loops, interfaces and check chains cohere into one design. On S6: the torque, weight, stall-fault and lateral loops after Quinn's Step 12.1 top end and the 1000 N retirement; the S6 check set; the re-basing of S3-1 and S3-3; ring guidance as architecture.

SESSION HISTORY (your prior contributions):
- Cycle 0 (Step 0, Wave 2): Review found 2 BLOCKS, 13 FIX, 3 NOTE. BLOCKS: SE-1 drill-to-ring interface (radial location, cut up-thrust through pinion teeth), owned now by the S6 bearing feature, check S6-5, N4 and a Step 2 row; SE-2 axial loop through the kept base parts, owned by check S3-3, Design Notes 16 and N5 (Quinn). All 18 accepted and applied. Notable accepted fixes: lift stroke distinct from travel (SE-3), descent stop and power-off hold status set at Step 2 (SE-4), torque loop closes through the base, not the floor, and drill torque reported against 10 N m (SE-5), ring guidance and nut mounting as architecture (SE-6), back-propagation into accepted sketches with --stale (SE-7), one decision locus and Step 2 before S5 (SE-8). Correction received: SE-14 misread the INSITU2 line range. Positions that remain relevant: the base now carries the cut reaction; rigid nuts on three top-guided screws overconstrain the ring; S1-4 and the S3 length formula must use the same stroke.
```

**[CTX COMMON]** (paste into every CONTEXT block)
```
Project root: D:\Unleashed Robotics\cutjig. All paths are relative to it. Contributor: sean. Scratch for agent outputs: research/sean/cr_scratch/. research/quinn/ is read-only: read the files a prompt names there, never write under it. Do not run git. Do not edit research/sean/gameplan.md or research/sean/accumulator.md (reserved to the orchestrator and The Manager).
SCRATCH RULE (Sean): every scratch copy, dry-run tree, crop, log or temp file goes under D:\Unleashed Robotics\_scratch\cutjig\open15\<your spawn id>\ (named in your CONTEXT). Before any Python or shell run set TMP and TEMP to D:\Unleashed Robotics\_scratch\cutjig\tmp (PowerShell: $env:TMP = "D:\Unleashed Robotics\_scratch\cutjig\tmp"; $env:TEMP = $env:TMP; Git Bash: export TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="D:/Unleashed Robotics/_scratch/cutjig/tmp"). Nothing on C:. C: filled to 100 percent mid-Step 1.3 from agent scratch; Step 1.4 left 113 temp folders on C:.
Working copy (Design Notes 25 H2): docs/sketches/ is the only working copy of the harness, specs, overlay and scripts. research/sean/cr_scratch/sketches/ is frozen at S1 r4: never edit it, never run a check of record from it.
Output location (Design Notes 26 decision 1): unaccepted outputs go to docs/sketches/wip/ through sketch_loader.output_path; only check_sketch.py --accept (run by the orchestrator) writes to docs/sketches/.
Accepted state (MEASURED at the 1.5 open): S1 r10 (s1_checks_r10.json 19/19, four s1_pose_*_r10.png, s1_mass_report_r10.json), S2 r11 (18/18, s2_plan_r11.png), S3 r9 (16/16, s3_jackscrew_section_r9.png; S3-3 48 links on S1 r10 / S2 r11), S4 r2 (14/14, s4_base_section_r2.png, s4_liner_section_r2.png). --stale: 4 records, 0 differences; deps 4 records, 0 exempt; X1 72 shared rows pass, section_true on 7.
Python: C:\Users\UR\AppData\Local\Programs\Python\Python312\python.exe (matplotlib 3.11.2, PyYAML 6.0.4; shapely absent). 16 logical CPUs. Times at P10f (MEASURED): --controls 471.5 s at 12 jobs (596 controls: Z 130, B 462, smoke 4; 5242.9 control-seconds); --controls --fast 38.1 s (86 controls); s4 --rev 2 44.2 s; s3 --rev 9 35.8 s; s2 --rev 11 73.9 s; s1 --rev 10 36.5 s; --stale 6.4 s.
TEST RUNS (Quinn's note 1, 2026-11-28, overrides earlier rules): run checks and controls only on what changed. During a step select the controls whose inputs your change touched (by manifest `check` family, or the by-design live-record list once step 0 lands it) plus --controls --fast, and list the selection in your output. Full --controls runs only where your prompt names a run of record.
Quinn's Step 12.1 (DECLARED; read only): research/quinn/step12.1_feasibility.md wins over research/quinn/cr_scratch/step12.1a_s6_handoff.md where they differ (gameplan Notes from Quinn item 7). Configuration (A): drill bevel 96 T module 3.5 integral with the flange, teeth down, three NEMA 23 pinions 16 T below it on stub shafts in bronze bushings that carry the drill weight to the ring; iris bevel teeth up on a 74-ball race on the drill bevel back, three NEMA 17 pinions above it; pinion pairs at theta 90 / 210 / 330, screws at 30 / 150 / 270, r 205; ring underside 840.5 above the tip; rod to the PSRU sun; stabilizer ring at tip + 88.5 with a hanger (not designed); the 1000 N axial case is retired (precast cores, no drilling); axial loads are drill weight and the 933 N lift-stall fault; drill 35.16 kg steel PSRU / 26.51 kg CF-PC; rod 81.24; running torque 20.1 N m; highest point 2041.25 z_S accepted by Quinn. The iris and the spider-to-inner-barrel joint belong to another developer.
Rulings in force: Design Notes 21 to 35 (key ones: 22 option R park 959.84, stroke 775; 23 pose table, 1 m class with c; 27 frame_upper.radius 274, phase 60 deg, guide rods at 0 and 180 deg; 31 Tr12x3, fixed anchor, K 0.7 on L_t 870, floating nut, self-locking hold, one controller three drivers; 32 receiver shoulder; 33 roster A at 1.4; 34 section_yz for S4, advance D with the 160 carrier, cast-on liner, 32 mm collet; 35 R1 rule (l) clearance 12 px at the saved scale, R4 clause (6c) over every artist kind, R5 leader NOTEs). Step 1.4 gate (Sean, 2026-11-29): D1 temp cleanup done; D2 not adopted; D3 A (three K4 leader clauses at 1.5 step 0); D4 control composition varies per round; D5 A (Software Engineer profile and pruning against 200 s). Step 1.5 stops: [orchestrator: paste Design Notes 36 and 37 once ruled, else "not yet ruled"].
Process rules (gameplan detail 1 common): (b) the Designer's spec sign-off carries a part list; (f) on the first drawn revision M1 runs in parallel with (e); (h) a new or relaxed rule states its premise, the premise is enforced by a check with its own Z and B in the same revision, the raiser signs before M1; a FIX that sets a value, field setting or coordinate carries a harness dry run, and one that fails returns to the raiser and opens no revision; (i) an edit to a key an accepted spec reads re-runs --stale and that sketch in the same session, and a drawn change opens a new revision. Rule scope: a rule covers its finding's whole class in every view the harness draws (side, plan, section; every declared Axes; every line family). Every new B is shown red on the pre-change code (or by branch deletion). The revision Sean accepts carries a fresh M1 PASS file on its exact pixels, or a recorded ruling.
Loop cap: one fix pass per review and one raiser re-check. A second finding of the same class goes to the orchestrator for a ruling (A.4).
Style: CLAUDE.md directness rules; no preamble, no negative parallelism, no statements about your own process. A file that reports measurements opens with "Corrections to the brief" and tags every number MEASURED, DERIVED or DECLARED (ASSUMED for working values).
Every output file ends with a section "Gameplan lines to change", or the word "none". Format, one numbered item per line changed: the item number and the location (section, row or line number as read today); the label "Old:" followed by a fenced code block holding the exact current text of the line or cell (or a fragment unique in the gameplan), copied from research/sean/gameplan.md as it stands when you write; the label "New:" followed by a fenced code block holding the exact new text. An insertion replaces "Old:" with "Insert after:" and the exact current text of the line it follows. An item that replaces an earlier item (yours or another agent's) says "Supersedes <file> item <n>". The orchestrator applies them at the next save point, rewrites any Old that no longer matches against the current line or marks the item superseded, and writes one Progress Log row per agent return.
```

---

### STOP S6-0. Sean: roster, batch scope, runs of record (asked at open)

The orchestrator puts the section 2 questions to Sean verbatim when it spawns P0S-a, P1 and P1L. It records the answers as Design Note 36 (section 6 item 16) and a Progress row, applies section 6 item 3's roster cell per item 1, and spawns P1S only under item 1 A. Under item 2 B the orchestrator stops and returns the step to The Manager for a split open.

---

### P0S-a. The Software Engineer: P10f DEPS check, D5 profile and rulings (parallel with P1, P1L)

Spawn: agent, `run_in_background: true` (**required**: profiling runs). Scratch id `p0sa`. Loop cap: none; P0 implements the rulings, P0S-b checks them.

```
[BLOCK SWE]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p0sa\
Step 1.5, before step 0 code. Three items, all read-only against docs/sketches/ (run copies and profilers in your scratch folder).
Item 1, P10f check (Quinn's note 6: the changed DEPS controls only). P10f (research/sean/cr_scratch/step1.4_engineer_close_fixes.md) moved every DEPS control onto byte copies of the pre-ORCH-B records in docs/sketches/fixtures/deps_tree/, added the `_frozen` guard (frozen exemption loaded per call; a sys.addaudithook "open" hook fails a DEPS control that opens a live record file, LIVE_RECORD_RE), the premise lint deps_frozen_issues, and DEPS-Z6, DEPS-B14 to B16 (fixtures/deps_frozen_fixtures.py). It reports DEPS 22/22 on the live tree and in an accept simulation, and branch-deletion reds for DEPS-Z and DEPS-Z4.
Item 2, D5 (Sean, Step 1.4 gate D5 A). Facts (MEASURED at P10f): 596 controls, 5242.9 control-seconds, 471.5 s at 12 jobs; throughput floor 5242.9 / 12 = 436.9 s; 200 s at 12 jobs allows 2400 control-seconds, a cut of at least 2842.9 (54.2 percent, DERIVED). At the 1.4 close K8 took 2172 and K4 1850 control-seconds; longest single controls K4-B18 176.3 s, K4-Z9 108.1 s, DEPS-Z4 106.4 s. The jump came after Design Notes 35 R1 (rule (l) in pixels over every drawn path) and the r2 K8 clauses. Per-control seconds are in docs/sketches/wip/fixtures/controls_results.json (P10f run of record). Step 0 will add three K4 clauses on drawn leader paths (more K4 cost), and S6 plus five revisions add controls.
Item 3, selection under Quinn's note 1. Today a selected run is chosen by hand from the manifest `check` field.

READ FIRST:
1. research/sean/cr_scratch/step1.4_engineer_close_fixes.md; research/sean/cr_scratch/step1.4_manager_close.md sections 1, 6 and 8 (D5).
2. docs/sketches/check_sketch.py (controls, run_control, controls_dst, control_tally, the --fast path), fixtures/builders.py (draw_cache, _fingerprint), fixtures/step14_fixtures.py, fixtures/s4_fixtures.py, fixtures/deps_frozen_fixtures.py, fixtures/deps_tree/, fixtures/manifest.yaml, fixtures/fast.yaml, sketch_common.py (K4 rule (l) and the placer; K8).
3. docs/sketches/wip/fixtures/controls_results.json (per-control seconds).

TASK:
1. Item 1: per DEPS control (DEPS-Z to Z6, DEPS-B1 to B16) state what it plants and whether the frozen tree, the guard and the lint hold their premise. Re-run the DEPS family only (--only DEPS) on the live tree and in your own accept simulation in scratch (supersede s1 r10, s2 r11, s3 r9 with planted r11, r12, r10; empty the live deps_exempt.json). Branch-delete the guard and show which controls go red. Verdict PASS or FIX with the measurement.
2. Item 2: profile. Per family: controls, control-seconds, share. The 30 slowest with seconds, family and planted item. Run cProfile (or equivalent) on the 5 slowest in scratch and name where the time goes (drawing, placer, rule (l) sampling, renderer, K8 clauses, YAML, imports). Then rule each candidate: (a) prune: a control that plants the same defect on the same branch and fires on the same reason substring as another; delete with reason; (b) speedups that leave every control row equal (id, expected, observed, reason, match; seconds excluded), for example a draw cache shared across the B controls of one sketch, plants on reduced fixtures, memoised rule (l) geometry; give the expected control-seconds saved per item; (c) keep. State whether 200 s at 12 jobs is reachable on the current manifest and with S6 added (projected), and what the target buys now that full runs happen only at major design reviews (Quinn's note 1). Do not edit docs/sketches/.
3. Item 3: rule whether a selector (for example `--controls --changed <files>`, mapping each manifest control to the modules, specs and records its fixture and check read) earns its keep against hand selection by `check` family. If yes, specify its contract and its Z and B.
Output sections, in order: Corrections to the brief; 1 P10f DEPS check; 2 profile tables; 3 rulings (prune / speed up / keep, each with reason and expected saving); 4 projection against 200 s; 5 selector ruling; 6 instructions to The Engineer for P0 R1 (exact list); 7 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_software_engineer_p10f_d5.md
Return in context only: P10f verdict, family shares (top 3), rulings count by kind, projected wall, selector ruling (under 6 lines).
```

---

### P0. The Engineer, step 0 harness (after P0S-a; parallel with P1, P1L, P1S)

Spawn: agent, `run_in_background: true` (**required**). Scratch id `p0`. Loop cap: one fix pass (P0f) after P0S-b, P0D and P0T; one raiser re-check (P0r).

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p0\
Step 1.5, step 0 (Sean, Step 1.4 gate D3 A, D4, D5 A; items carried from P10f). Harness work in docs/sketches/ before S6 (b). No drawn value moves at step 0 and no overlay value changes. The Designer, The Loftsman (and The Systems Engineer) run the S6 params review in parallel and read params.yaml, the overlay and Quinn's 12.1 files.
Facts measured at the open: every leader is drawn by ax.annotate with arrowprops {"arrowstyle": "-", ...} and no shrinkA / shrinkB (sketch_common.py l.685, 722, 734, 1484), so matplotlib's default 2 pt shrink applies at both ends; K4 judges the nominal xytext-to-xy segment. tempfile.mkdtemp sites: fixtures/step14_fixtures.py l.158 (_tmp, deps_), fixtures/s3_fixtures.py l.541 (_new_tmp, s3_3_), fixtures/builders.py l.396 (k6_b4_) and l.2098 (k3_b9); atexit cleanup does not run in spawn pool workers. check_sketch.accept (l.1040) has no record-set precondition; revision_outputs (l.1010) copies s1_mass_report_r<k>.json only if present; checks_s2.accepted_s1_mass_report (l.249) globs live s1_checks_r*.json in docs/sketches/. The committed fixtures/controls_results.json is the P9f run (592 rows); the P10f run of record (596) is in wip/ only; a results file carries run, timestamp and summary, no harness fingerprint. builders.control_figures returns four fixed roles. The P10f re-run of s3 r9 reads 300 keys against 272 recorded (28 S4-era keys; pre-change code the same). draw_gear_section draws with a default face slope outside the K1 scan (TP1.1-6).
Requirements, in this order:
R1 (D5). Implement exactly the P0S-a rulings in research/sean/cr_scratch/step1.5_software_engineer_p10f_d5.md section 6: pruning with a manifest comment naming the ruling; speedups with per-control row equality against a pre-change run (id, expected, observed, reason, match). Report the full-set wall at 12 jobs.
R2 (D3 A: three K4 leader clauses, from docs/sketches/s4_visual_gate_r2.md F1, s3_visual_gate_r9.md F1 and F2, s1_visual_gate_r10.md F1). Each clause reads the drawn leader: the FancyArrowPatch path after shrink, in display coordinates of the saved figure, and the artists as drawn (zorder and draw order). Premise (rule (h)): every leader in a script-drawn figure is an annotation whose drawn path K4 can read; premise lint with its own B (a leader drawn as a bare Line2D is refused). Thresholds in paper mm at the saved dpi with the px equivalent printed, Designer to sign at P0D:
 (n) along or inside a part: n1 a leader crosses u = 0 in a section view; n2 a leader passes within 0.5 mm of a drawn vertex of another row other than its own end; n3 a leader segment lies inside a drawn part of another row and runs within 5 deg of one of that part's edges, at any distance.
 (o) under fills: no sample of the drawn leader path lies under a filled or hatched artist of another row that renders above it (higher zorder, or equal zorder drawn later).
 (p) end gap: the drawn path end lies within 0.5 mm of its row's drawn ink, and no other row's drawn line lies within 1.0 mm of the end point.
 Scope: every view (side_xz, plan_xy, section_yz) and every declared Axes. Z per clause on a scratch render of a live figure with the remedy applied (shrinkA = shrinkB = 0 at the four annotate sites, routes moved where needed) and on a planted clean plan figure. B per clause per view family, each red on the pre-change code: n1 S4 r2 figure 1 "collet d 100"; n2 S4 r2 "core stop"; n3 S4 r2 "spigot OD 160" and S3 r9 "S3-2 span"; o S3 r9 "compression per screw"; p S1 r10 load "tube OD"; plus a planted B per clause in plan view. Dry run on the drawings of S1 r10, S2 r11, S3 r9, S4 r2: list every firing (sketch, Axes, labelled row, clause, measured distance or overlap, px). Move no label in docs/sketches/: the remedy and routes land at P6. The four records then read "exempt, accepted before K4 (n) to (p)" by record name in one exemption list (the RPT pattern), with a B that a later rev of an exempt sketch is not covered.
R3 (temp leak, class: every temp-creating site in the harness and fixtures). Each control's temp folders are removed per call, or rooted under one per-run folder that the runner creates and removes (workers included). Z: a full --controls run leaves no new entry under TMP (count before and after, MEASURED). B: a planted fixture that creates a folder and returns without cleanup is reported by the runner with its control id.
R4 (accept record set). Each sketch declares its record set (checks_sN.py or the spec: the side files a downstream check or a deps entry reads; S1: s1_mass_report_r<k>.json). --accept sN --rev k refuses when any declared file is absent at rev k in wip/ (or docs/ for an in-place accept). Z: complete set accepted in a temp tree. B1: s1 r<k> without its mass report refused (the ORCH-B case). B2: a sketch with no declaration refused when a downstream deps entry names a side file of it.
R5 (live-record reads; ORCH-B class 2). Extend the `_frozen` audit-hook guard to every control: a control that opens a file of the live record set (LIVE_RECORD_RE) fails unless its manifest entry carries `reads_live: <reason>`. Report the list of controls that read live records today (expected at least the S2 RPT path through accepted_s1_mass_report and the live S3-3 certifier resolution) and, per control, move it to a frozen tree or mark it reads_live with the reason. B: a planted control opening a live record without the mark. Also: controls results gain `harness_sha256` (manifest, fast.yaml, every fixture module, check_sketch.py, sketch_common.py, sketch_loader.py, check_stack.py, checks_s*.py); --accept copies a results file only when its fingerprint equals the live tree's and reads only such a file for its mismatch refusal; otherwise it prints "controls record not current" and copies nothing. Z: current file copied. B: a file from a changed harness not copied and not trusted.
R6 (D4, composition per round). --m1-controls draws n figures, n drawn from {4, 5, 6} by secrets.SystemRandom; each figure's kind (side or plan) and verdict (pass or fail) drawn independently; a composition with no side, no plan, no pass or no fail is redrawn; the figure for (kind, verdict) is the existing role (side_correct, side_drill_tip_up, plan_ccw, plan_mirrored). The key records n, the counts per kind and verdict, and per token its role, criterion and expected verdict. Refusals unchanged (non-empty out folder, key inside the project root or inside the out folder). Z: one run into an empty scratch folder: n PNGs and nothing else, n distinct tokens, key counts equal to the roles. B1: 40 runs in scratch give at least 5 distinct compositions (a generator with a fixed composition gives 1 and fires). B2: a key whose counts disagree with its roles is refused by a key lint. Your output prints counts of compositions only: no token-to-role mapping and no expected verdict.
R7 (s3 keys_read). Find the code path that reads the 28 S4-era keys during an s3 run. If it is an input to an S3 check, state which; if it is incidental (a loader or lint touching another spec), exclude it from keys_read with a Z and a B. No re-record of s3 r9.
R8 (S6-b). draw_gear_section takes every geometric parameter (face slope, toe, heel) from keys or arguments the K1 scan sees; B: the literal default re-planted.
R9 (records). After R1 to R8: run s1, s2, s3, s4 at their accepted revisions to wip/ in a scratch copy of docs/sketches/ (the live wip/ untouched), with PNGs pixel-equal to the accepted ones. Per sketch: check results, the K4 (n) to (p) firings, every field that differs from the accepted record.

READ FIRST:
1. research/sean/cr_scratch/step1.5_software_engineer_p10f_d5.md (your R1 instructions).
2. research/sean/gameplan.md detail 1.0 (check_sketch.py bullet, K table K4 row), detail 1 common (rule scope, M1 controls paragraph).
3. docs/sketches/s4_visual_gate_r2.md, s1_visual_gate_r10.md, s3_visual_gate_r9.md (the F findings and the reviewer's proposed rules only).
4. research/sean/cr_scratch/step1.4_engineer_close_fixes.md; research/sean/cr_scratch/step1.4_manager_close.md sections 6 and 8.
5. docs/sketches/check_sketch.py, sketch_common.py, sketch_loader.py, checks_s2.py, checks_s3.py, fixtures/builders.py, fixtures/step14_fixtures.py, fixtures/s3_fixtures.py, fixtures/deps_frozen_fixtures.py, fixtures/manifest.yaml, fixtures/fast.yaml.

TASK:
1. Implement R1 to R9. Run every new B red on the pre-change code first and state the observed red.
2. SHA-256 of every committed file under docs/sketches/ (wip/ and __pycache__ excluded) before your first edit and after your last run; list the files you edited on purpose; any other difference is a defect.
3. Runs: the selected controls per family you touched plus --controls --fast during work; one full --controls at the end (default jobs; counts; wall; temp entries before and after); --stale.
4. Do not run --accept.
Output sections, in order: Corrections to the brief; 1 files changed; 2 R1 rulings applied, wall; 3 R2 clauses, premise lint, controls, dry-run firing table, exemption list; 4 R3; 5 R4; 6 R5 live-read list with dispositions, fingerprint; 7 R6 (composition counts only); 8 R7; 9 R8; 10 control table for every new control (ID, planted, reason substring, red on pre-change code, result); 11 R9 run table and record diffs; 12 SHA-256 table; 13 open items; 14 Gameplan lines to change (at least: detail 1.0 check_sketch.py bullet for the record set, the live-record guard, the fingerprint, --m1-controls composition; K4 row clauses (n) to (p) with their Z and B; the K table control pointer with the new count and wall).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_engineer_step0.md
Return in context only: full --controls counts and wall, fast tier count and wall, K4 (n) to (p) firings per sketch, live-read controls count, composition count from 40 runs, temp entries before and after, SHA-256 unexpected-diff count, blocking items (under 10 lines).
```

---

### P1. The Designer (spawn A), 1.5 (a) params review (parallel with P0S-a, P1L)

Spawn: agent; background recommended. Scratch id `p1`. Spawn A also runs P3a. It never runs P0D or an M1.

```
[BLOCK DES]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p1\
Step 1.5 (a), params review for S6 on Quinn's Step 12.1 top end, and for the S1, S2, S3, S4 back-edge. Facts at the open: the 12.1 values move keys every accepted record reads (MEASURED keys_read: S1 r10 and S2 r11 read ring.position_above_tip, jackscrew.pitch_radius, jackscrew.anchor_z, jackscrew.top_guide_z, gear.pitch_diameter, pinion.tooth_count, frame_upper.member_length, guide.length, ring.od, drill.length, drill.top_block_length, bearing.height, drill.bore_ceiling_above_tip; S3 r9 also drill.mass and loads.axial_design; S4 r2 reads ring.position_above_tip, jackscrew.top_guide_z, drill.length, drill.top_block_length, drill.bore_ceiling_above_tip). The handoff's moving mass W 48.43 kg uses drill.mass 33.69; the feasibility drill mass 35.16 gives 49.90 kg (DERIVED; The Loftsman confirms). Frame members under (A) 1923.5 / 1935.5 against the longest on-hand 30-6060 of 1540. The handoff frame z_F (0 at the back-cap aft face, +Z aft) is a third frame; Design Notes 17 allows one conversion, so every value enters as a drill-relative key. The Loftsman computes the z_F table, W and the stiffness numbers in parallel; give your values, and the orchestrator compares both at STOP S6-A.

READ FIRST:
1. research/quinn/step12.1_feasibility.md and research/quinn/cr_scratch/step12.1a_s6_handoff.md (read only; the feasibility file wins). Quinn's back-cap section image research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.png (Read as an image) if present.
2. research/sean/gameplan.md: Notes from Quinn 2026-11-28 (top), detail 1 common (incl. operator-task table, rubric applicability), detail 1.5, detail 1.3 (S3-1 to S3-3 rows), Design Notes 1, 2, 11, 13, 16, 25 (rows S6-a, S6-b, N1, TP-n, T2-a, T2-d), Echo Site Registry, Open Questions.
3. docs/sketches/proposed_params.yaml; params.yaml keys `drill.*`, `icd.*`, `loads.*`, `stock.on_hand`; docs/sketches/s1_spec.yaml, s2_spec.yaml, s3_spec.yaml (rows and chains that name ring, gear, pinion, bearing, drill_top_block, guide); supplements/llm_plm_cad.md 8.4 items a and b; the K7 g_min seed list (detail 1.0).

TASK:
1. S6 view and plane: section_yz (x = 0, viewer at +X, u = +Y; cuts the theta-90 pinion pair and screw c) or side_xz, with reasons and what each shows.
2. Key table: every overlay key S6 needs and every key that moves for S1 to S4 under configuration (A), with value, unit, source (handoff row or feasibility line), status, the drill-relative expression for each z_F value, and the accepted records and rows each moved key changes. Keys with no role under (A) (bearing.*, drill.top_block_*, the gear-on-tube fields) and what replaces them in each spec.
3. Shape notes (8.4b) for every S6 part: back cap, flange with integral drill bevel, iris bevel, race and inserts, iris flange, rod, stub shafts, bronze bushings, support box (inner and outer bushing plates, motor plate, side plates), jaw couplings, NEMA 23 and NEMA 17 bodies and shafts, lobed ring, outer and inner barrels and PTFE sleeve, stabilizer ring, rollers, hanger, guide member; ticks on both bevels and the pinions; cutter ticks.
4. Stabilizer hanger: a braced form you would draw, with its members and joints, for The Loftsman's stiffness estimate against 22.5 N/µm (or name it a stand-in with its reason).
5. Guide members under the 100 N lateral tip load: options (larger rods, three rods, rails on the frame members, others) with what each costs in S2 and S1.
6. Motor azimuth phase: keep pinions at 90 / 210 / 330 or rotate, with the F6 sightline (handoff: the NEMA 23 at theta 90 hides the axis at the 1.60 m eye) and S2-5a numbers.
7. S6 check-set proposal replacing S6-1 to S6-5 (handoff: S6-1 void, S6-3 adds the cap and flange bolts, S6-4 as written under (A), S6-5 struck); include the stall-fault chain (downward push through the iris pinions, iris mesh, iris bevel and race) and a lateral chain through the stabilizer.
8. Operator-task rows for S1, S2, S3 and S6 re-derived (ring at load z_A 1800.34; highest point 2041.25 z_S; T2-d strike row; F6 sightline).
9. Reported items for S6 (RPT ids, text, source, needs_drawing).
10. "Decisions for Sean", numbered, each with options and a recommendation.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_designer_params_review.md
Return in context only: view recommendation, count of keys added / moved / voided, hanger and guide recommendations, decisions for Sean count (under 6 lines).
```

---

### P1L. The Loftsman, 1.5 (a) arithmetic (parallel with P0S-a, P1)

Spawn: agent; background recommended. Scratch id `p1l`.

```
[BLOCK LOF]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p1l\
Step 1.5 (a), the arithmetic behind the S6 values, done beside The Designer's params review (she works in parallel; the orchestrator compares both). Facts at the open: tip at z_F -928.5 (ring underside z_F -88 = tip + 840.5, DERIVED); stabilizer ring at z_F -840 = tip + 88.5; S1 park tip 959.84 z_A, so the ring underside at load and park sits at z_A 1800.34 (handoff). W: handoff 48.43 kg with drill.mass 33.69; feasibility drill 35.16 (steel race inserts add 1.47) gives 49.90 kg on the premise that W carries drill.mass. Stall: Quinn 933 N; S3 r7 F_stall 846.64 to 1029.54 N total (Tr12x3, mu 0.20 to 0.15). Guide rods: two Ø20 over 1910.5 move the ring 1.16 to 4.62 mm under 100 N against 0.79 (Quinn).

READ FIRST:
1. research/quinn/step12.1_feasibility.md; research/quinn/cr_scratch/step12.1a_s6_handoff.md (read only; feasibility wins).
2. research/sean/gameplan.md: Notes from Quinn 2026-11-28, detail 1.1 pose table, detail 1.3 (load cases, S3-1 to S3-3), Design Notes 17, 31, Echo Site Registry rows (ring position, anchors, W, F_stall, lift stroke, highest point).
3. docs/sketches/proposed_params.yaml (drill, ring, gear, pinion, jackscrew, guide, frame_upper, liftmotor); docs/sketches/check_stack.py (one conversion z_A to z_S); docs/sketches/s3_spec.yaml load_cases and chains; docs/sketches/checks_s3.py loads().

TASK:
1. Table of every handoff and feasibility value with a height or radius: z_F, tip-relative expression, z_A at each S1 pose (load, start, capture_end, park), z_S; flag every feasibility correction.
2. W recomputed term by term (steel PSRU and CF-PC); per-screw static load; the S3-2 compression cases with the new W; whether F_stall still governs.
3. Stall-fault force: reconcile 933 N with F_stall 846.64 to 1029.54 N (basis, per screw, total) and state which value the checks should read and from which function.
4. Bevel geometry, both sets: ratio 96/16, pitch cones 80.538 / 9.462 deg, apexes z_F -32.00 and +59.91 (tip-relative), toe r 137.72, the drawn-trapezoid expressions S6-2 will judge; per drill pinion 110.2 N vertical mesh load and the separating force from the pressure angle Quinn used.
5. Guide deflection under 100 N for each guide option The Designer may name (two Ø20 rods both end conditions as a check against Quinn's 1.16 / 4.62; larger rods; three rods; rails), and the stabilizer-hanger lateral stiffness for a braced three-leg hanger about 750 mm from the support ring (state the form you assumed), against 22.5 N/µm.
6. The new S3-3 ring-to-drill segment order and the direction of each link in the stall-down fault; S3-1 sense in the stall-down and stall-up faults.
7. Frame member lengths and the stock shortfall (1923.5 / 1935.5 against 1540).
Every number tagged; hand arithmetic shown where a check will judge it.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_loftsman_arithmetic.md
Return in context only: W, stall value to use, guide deflections per option, hanger stiffness, discrepancies with the handoff (under 6 lines).
```

---

### P1S. The Systems Engineer, 1.5 (a) loop architecture (after STOP S6-0 item 1 A; parallel with P1, P1L)

Spawn: agent; background recommended. Scratch id `p1s`.

```
[BLOCK SYS]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p1s\
Step 1.5 (a), load-loop architecture after Quinn's Step 12.1. Your Step 0 BLOCKS SE-1 (drill-to-ring interface, cut up-thrust) and SE-2 (axial loop through the kept base) are owned by S6-5 and S3-3; both premises change. Facts at the open: the 1000 N cut case is retired; the stall-down fault (ring driven down onto a core or stop) loads the loop in the old cut-case sense (core pushes up through the drill into the ring; screw from nut to anchor in tension); the drill pinions sit below the drill bevel and can only push it up, so the downward push runs through the iris pinions above the iris bevel, the iris mesh, the iris bevel and the race into the drill bevel back (handoff H5, H12). Under (A) no drill-to-ring bearing exists; the drill weight goes through the drill mesh, stub shafts and bushings to the ring. S3-3 certifies its base links in S3's own section (core|core_seat, collet|receiver, receiver|base_plate) and base_plate|base_frame from S1 and S2; its record lists s4_spec.yaml in spec_read and certifiers s1 r10, s2 r11. S4 certifies the short-core carrier route (S4-2 (a), S4-3 rests_on). The ring guide must carry the 100 N lateral tip load through the stabilizer ring and hanger; Quinn's two Ø20 rods move 1.16 to 4.62 mm against 0.79.

READ FIRST:
1. research/quinn/step12.1_feasibility.md; research/quinn/cr_scratch/step12.1a_s6_handoff.md (read only).
2. research/sean/gameplan.md: Notes from Quinn 2026-11-28, Objectives 3 and 4, detail 1.3 (S3-1 to S3-3 and the l.327 sentence), detail 1.5, detail 2 (rows), Design Notes 1, 11, 16, Open Questions N2, N4, N5, N7.
3. docs/sketches/s3_spec.yaml (load_cases, chains), docs/sketches/s4_spec.yaml (chains or rests_on fields), docs/sketches/s3_checks_r9.json (S3-3 row, deps).

TASK:
1. The loops under (A), each as an ordered chain with link kinds: torque (cutter to frame and back through the base), weight, stall-down fault, stall-up fault, lateral (100 N at the tip), iris-drive reaction. For each: which sketch certifies each link and which check asserts the chain.
2. S3-1 and S3-3: re-base or retire, with reasons; the S3-3 certifier set (S4 in or out) with the cascade cost of each certifier edge.
3. The S6 check set you would sign (IDs, statements, Z, B, sources), replacing S6-1 to S6-5.
4. The 1000 N retirement list for Step 4 (keys, tests, ASSEMBLY.md lines, Echo rows) from Quinn's disposition table, marked as Sean's or Quinn's files.
5. Guidance as architecture: anti-rotation, lateral guide, coaxiality carrier, and the stabilizer hanger; which member carries what; overconstraint check with the floating nuts.
6. "Decisions for Sean", numbered, each with options and a recommendation.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_systems_engineer_loops.md
Return in context only: chains count, S3-1 / S3-3 recommendation, S6 check-set size, decisions for Sean count (under 5 lines).
```

---

### P0S-b. The Software Engineer, step 0 check (parallel with P0D, P0T)

Spawn: background **required**. Scratch id `p0sb`.

```
[BLOCK SWE]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p0sb\
Step 1.5 step 0 check. Your rulings: research/sean/cr_scratch/step1.5_software_engineer_p10f_d5.md. The Engineer's step 0: research/sean/cr_scratch/step1.5_engineer_step0.md (R1 D5 rulings applied, R2 K4 clauses (n) to (p), R3 temp, R4 accept record set, R5 live-record guard over every control and the controls-results fingerprint, R6 M1 control composition per round, R7 s3 keys_read, R8 draw_gear_section in the K1 scan, R9 record re-runs).

READ FIRST:
1. Both files above.
2. The code and fixtures they name; docs/sketches/fixtures/manifest.yaml; docs/sketches/fixtures/fast.yaml.

TASK:
1. R1: each ruling applied as ruled; per-control row equality for each speedup (your own check on a sample); the wall against 200 s.
2. R2 to R8: for each new control, branch deletion or pre-change run shows it red; every branch has a B; premise lints enforced; R5 by-design list justified per entry; R6 key lint and composition variety; R3 leaves no entry under TMP on a full run (count it).
3. Fast tier: every new family has its least-time Z and B; tier count and wall.
4. Verdict per R item: PASS or FIX (with measurement). Rule any further pruning the new controls allow.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_software_engineer_step0_check.md
Return in context only: verdict per R item, FIX count, wall, fast tier count (under 5 lines).
```

### P0D. The Designer (spawn B), sign-off of the K4 (n) to (p) thresholds (parallel with P0S-b, P0T)

Spawn: background recommended. Scratch id `p0d`. Spawn B is never spawn A and never an M1 reviewer.

```
[BLOCK DES]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p0d\
Step 1.5 step 0. You are spawn B. The Engineer landed three K4 leader clauses (Sean, Step 1.4 gate D3 A) from the M1 r2 findings: (n) along or inside a part (n1 crosses u = 0 in a section view; n2 within 0.5 mm of another row's vertex; n3 inside another row's part within 5 deg of one of its edges), (o) under a fill that renders above the leader, (p) end gap (drawn end within 0.5 mm of its row's ink; no other row's line within 1.0 mm of the end). Thresholds are in paper mm at the saved dpi, with px equivalents. Design Notes 35 R1 set rule (l) at 12 px at the saved scale.

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_step0.md sections 3 and 10.
2. docs/sketches/s4_visual_gate_r2.md, s1_visual_gate_r10.md, s3_visual_gate_r9.md (F findings).
3. The dry-run firing table PNGs or crops the Engineer names (Read as images).

TASK:
1. Per clause: does the threshold match what reads as drawing ink at 100 percent (px at the saved scale on S1, S2, S3, S4)? SIGNED or FIX with a value and the dry run it needs.
2. Does each clause cover its class in every view and Axes? Name any scope gap.
3. The firing table: any firing that is a false positive, with the pixel evidence.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_designer_step0_signoff.md
Return in context only: signatures per clause, FIX count (under 4 lines).
```

### P0T. The Topologist, step 0 check (parallel with P0S-b, P0D)

Spawn: background recommended. Scratch id `p0t`.

```
[BLOCK TOP]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p0t\
Step 1.5 step 0. Sign the rule form and Z/B of K4 clauses (n), (o), (p) (Design Notes 35 R1 precedent: you sign rule and controls, The Designer signs thresholds), and R8 (draw_gear_section parameters inside the K1 scan). Clause (o) is a visibility question on rendered artists: a leader sample is hidden where a filled or hatched artist of another row renders above it.

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_step0.md sections 3, 9, 10.
2. docs/sketches/sketch_common.py (K4 clauses and the premise lint; renderer visibility helpers), fixtures/manifest.yaml entries for the new controls.

TASK:
1. Per clause: the predicate as a sign or containment check on the drawn path; does it read the drawn artist (post-shrink path, zorder and draw order) and not the nominal segment; premise lint and its B; each B red on the pre-change code. SIGNED or FIX.
2. R8: SIGNED or FIX.
3. Tick admission for S6: if S6 is drawn as section_yz, confirm the 1.4 section tick admission covers bevel and pinion ticks; if side_xz, state the rule a side-view admission needs.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_topologist_step0_check.md
Return in context only: signatures per clause and R8, FIX count (under 4 lines).
```

---

### PF. The Engineer, fix pass (used as P0f, P2f, P5f)

Spawn: background **required**. Scratch id `p0f`, `p2f` or `p5f`. One fix pass per review stage.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\[orchestrator: p0f | p2f | p5f]\
Step 1.5 fix pass after [orchestrator: step 0 checks | (b) spec sign-offs | (c) red-first checks]. Sources: [orchestrator: list each review file]. Your file under fix: [orchestrator: research/sean/cr_scratch/step1.5_engineer_step0.md | step1.5_engineer_spec.md | step1.5_engineer_redfirst.md].
Rule (h): a FIX that sets a value, field setting or coordinate is dry-run through the predicate that will judge it before you apply it; one that fails returns to its raiser with the measurement. A new or relaxed rule states its premise, enforces it with its own Z and B, and covers its whole class in every view. Every new B is red on the pre-change code. A FIX that changes a design value goes to The Designer; a value Sean has not ruled goes to the orchestrator for Sean; list both and apply neither.

READ FIRST:
1. Every source file named above, and your file under fix.
2. The code, fixtures and specs each FIX names.

TASK:
1. Per FIX: dry-run result where required, change made, control added (ID, planted, reason substring, red on pre-change code), or "returned to raiser" with the measurement.
2. Runs: the selected controls your fixes touch plus --controls --fast; the sN runs your fixes touch; --stale. SHA-256 of committed files before and after; unexpected differences listed.
Output sections: Corrections to the brief; 1 FIX table (raiser, FIX id, dry run, change, control, status); 2 controls added; 3 runs (with the selection listed); 4 SHA-256; 5 items returned or sent to Sean; 6 Gameplan lines to change (mark "Supersedes <file> item <n>" on any item that replaces one in your earlier file).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step1.5_engineer_step0_fixes.md | step1.5_engineer_spec_fixes.md | step1.5_engineer_redfirst_fixes.md]
Return in context only: FIXes closed, returned, sent to Sean; selected controls and fast-tier results (under 6 lines).
```

### PR. Raiser re-check (used as P0r, P2r, P5r, P7r)

Spawn: the raiser's own block ([BLOCK SWE], [BLOCK DES] as spawn A or B as originally used, [BLOCK TOP], [BLOCK LOF], [BLOCK SYS]); background recommended (**required** for The Software Engineer). Scratch id `<stage>r`, for example `p0sbr`. Only raisers with an open FIX run.

```
[BLOCK <raiser>]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\[orchestrator: id]\
Step 1.5 re-check. Your review: [orchestrator: path of your earlier file]. The fix pass: [orchestrator: path of the PF file or the P9 revision file].

READ FIRST:
1. Your earlier file; the fix-pass file.
2. The code, fixtures, spec or PNGs each of your findings names.

TASK:
1. Per finding you raised: CLOSED (with the control or measurement) or OPEN (with the measurement). A finding still open in a class you already raised once is marked "class repeat"; the orchestrator rules it.
2. Sign each rule you raised that landed: SIGNED or NOT SIGNED with reason.
3. New findings only if the fix pass introduced them.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step1.5_<persona>_<stage>_recheck.md]
Return in context only: closed, open, class repeats, signatures (under 5 lines).
```

---

### ORCH-A. Orchestrator after the step 0 reviews PASS

1. Check that P0S-b, P0D, P0T and any P0r read PASS or SIGNED. A class repeat goes to the A.4 path.
2. Control trials (section 5 step 1, twice): folders `D:\Unleashed Robotics\_scratch\cutjig\open15\orch\trial1\` and `trial2\`, keys beside them in `open15\orch\`. Confirm each folder holds only m1c_*.png, the count equals the key's n, and a key path inside the project root is refused. Compare the two keys' compositions (record whether they differ; R6's B1 carries the variety evidence).
3. Full `--controls` of record, run 1 of 3 (TMP and TEMP on D:): counts, wall at 12 jobs, entries under `_scratch\cutjig\tmp` before and after, `C:\Users\UR\AppData\Local\Temp` entries before and after. Wall above 200 s: STOP S6-W.
4. `check_sketch.py --stale`: 4 records, 0 differences; the K4 exemption list names exactly s1_checks_r10, s2_checks_r11, s3_checks_r9, s4_checks_r2.
5. Apply the gameplan lines from P0S-a, P0 and the reviews (numbered Old/New; rewrite or supersede any unmatched Old); one Progress row per agent return; save point 1 ("sean: Step 1.5 step 0").

### STOP S6-A. Sean: rulings before (b) (blocking for P2)

Present section 2 items 1 to 12 with the P1, P1L and P1S options. Where P1 and P1L disagree on a value, show both with the source each used. Record Sean's words per item in Design Note 37 (section 6 item 17) and a Progress row; apply section 6 item 11 if item 4 is ruled as recommended (or rewrite its New to the ruling); hand the rulings to P2 as `[orchestrator: STOP S6-A rulings]`.

---

### P2. The Engineer, 1.5 (b) overlay re-base and specs

Spawn: background **required**. Scratch id `p2`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p2\
Step 1.5 (b). STOP S6-A rulings: [orchestrator: STOP S6-A rulings, verbatim from Design Note 37]. One overlay re-base in this pass: every key in the ruled key table, drill-relative for every z_F value, K2 expr lint on every DERIVED leaf. Then s6_spec.yaml, checks_s6.py skeleton (STUB_EXPECT, STUB_CAUSE, SOURCES, K_CHECKS if needed, record set declaration from step 0 R4), stubs/s6_stub.py, and the S1, S2, S3 (and S4 if a row moves) spec edits so X1 holds on every shared row. S3: load table without the cut case; S3-1 and S3-3 per the ruling; the ring-to-drill segment links name S6 as certifier. Draw nothing.

READ FIRST:
1. research/sean/cr_scratch/step1.5_designer_params_review.md, step1.5_loftsman_arithmetic.md, step1.5_systems_engineer_loops.md (if present); Design Note 37 as pasted above.
2. research/quinn/step12.1_feasibility.md; research/quinn/cr_scratch/step12.1a_s6_handoff.md (read only).
3. research/sean/gameplan.md detail 1 common, detail 1.0 (spec format, K table), detail 1.5 (as rewritten at the open), Design Notes 13.
4. docs/sketches/proposed_params.yaml, s1_spec.yaml, s2_spec.yaml, s3_spec.yaml, s4_spec.yaml, sketch_common.py, check_stack.py, check_sketch.py.

TASK:
1. Overlay re-base, spec edits, new spec, skeleton and stub as above. Every row of s6_spec carries id, name, shape (the Designer's note), kind, axis, place, z_rule, section, label, and the K7 neighbour classes with g_min and source; chains for every S6 check; reported_items; figure_note and not_drawn.
2. Runs: --stale (expect every record stale on the moved keys; list the keys per record), X1 on the edited specs, K2 on the overlay, the S6 stub through the loader. No --accept.
3. A table of every accepted row that moves, per sketch, with old and new values.
Output sections: Corrections to the brief; 1 overlay changes; 2 s6_spec summary (rows, chains, reported items); 3 S1 to S4 spec edits; 4 S3 load table and chains; 5 runs; 6 moved rows table; 7 open items for the sign-offs; 8 Gameplan lines to change (detail 1.5 check rows S6-1 to S6-n, Script/PNG line, Reported line as ruled; detail 1.3 S3-1 to S3-3 rows and load cases as ruled; Echo rows that change).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_engineer_spec.md
Return in context only: overlay keys added / moved / voided, s6_spec rows and chains, X1 result, stale records and keys, open items (under 6 lines).
```

### P3a / P3b / P3S. (b) sign-offs (parallel)

Spawn: background recommended. Scratch ids `p3a`, `p3b`, `p3s`. The prompt below is used three times with [BLOCK DES] (spawn A), [BLOCK LOF] and [BLOCK SYS].

```
[BLOCK DES | BLOCK LOF | BLOCK SYS]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\[orchestrator: p3a | p3b | p3s]\
Step 1.5 (b) sign-off of research/sean/cr_scratch/step1.5_engineer_spec.md: docs/sketches/s6_spec.yaml, the overlay re-base and the S1, S2, S3 (S4) spec edits. Your scope: [orchestrator: The Designer: shape notes, part list (every part a shape string names has a row or a not_drawn entry), figure note, operator rows, reported items, K7 g_min values | The Loftsman: every coordinate, z_rule and expression against your step1.5_loftsman_arithmetic.md, the X1-shared rows, S6-2 expressions, the S3 load table | The Systems Engineer: every chain (S6 checks, S3-1, S3-3) against your step1.5_systems_engineer_loops.md and the STOP S6-A rulings].

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_spec.md; your own 1.5 (a) file.
2. docs/sketches/s6_spec.yaml, proposed_params.yaml, and the S1 to S4 specs as edited.
3. research/quinn/step12.1_feasibility.md; research/quinn/cr_scratch/step12.1a_s6_handoff.md (read only).

TASK:
1. SIGNED or NOT SIGNED. Each FIX numbered, with the dry run it needs if it sets a value, field or coordinate.
2. The Designer only: the part list as a table (part, row id or not_drawn reason).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step1.5_designer_spec_signoff.md | step1.5_loftsman_spec_signoff.md | step1.5_systems_engineer_spec_signoff.md]
Return in context only: SIGNED or NOT SIGNED, FIX count (under 3 lines).
```

---

### P4. The Engineer, 1.5 (c) red-first

Spawn: background **required**. Scratch id `p4`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p4\
Step 1.5 (c). The spec is signed (save point 3). Write the S6 checks in checks_s6.py and the S6-x fixtures from the signed spec (fixtures/s6_fixtures.py; Z "fixture from the spec", one B per branch), the re-based S3-1 and S3-3 Bs (stall-down fault; S6 as certifier of the ring-to-drill segment), any admission rule the S6 view needs (tick admission reused in section_yz, or a side-view rule), and add them to fixtures/manifest.yaml and the fast tier (least-time Z and B per new family). Then check_sketch.py s6 --rev 0 on the stub with the signed spec (red by cause), and --baseline s6.

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_spec.md and the sign-off files step1.5_designer_spec_signoff.md, step1.5_loftsman_spec_signoff.md, step1.5_systems_engineer_spec_signoff.md (if present), and the P2f file if one ran.
2. docs/sketches/s6_spec.yaml, checks_s3.py, checks_s4.py (patterns), sketch_common.py, check_sketch.py, fixtures/manifest.yaml, fixtures/fast.yaml, fixtures/s3_fixtures.py, fixtures/s4_fixtures.py.

TASK:
1. Every new B red on the pre-change code (or by branch deletion), each with its reason substring and planted count. A check green on the stub is rewritten.
2. Runs: the new and changed families plus --controls --fast; s6 --rev 0; --baseline s6; --stale.
Output sections: Corrections to the brief; 1 checks written; 2 control table (ID, planted, reason, red on pre-change code, result); 3 s6 r0 reds by cause; 4 runs with the selection listed; 5 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_engineer_redfirst.md
Return in context only: new controls count, reds on pre-change code, s6 r0 reds by cause, fast tier count (under 5 lines).
```

### P5 / P5T / P5L. (c) checks (parallel)

Spawn: P5 background **required**; others recommended. Scratch ids `p5`, `p5t`, `p5l`. One prompt, three blocks.

```
[BLOCK SWE | BLOCK TOP | BLOCK LOF]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\[orchestrator: p5 | p5t | p5l]\
Step 1.5 (c) check of research/sean/cr_scratch/step1.5_engineer_redfirst.md. Your scope: [orchestrator: The Software Engineer: every S6-x and re-based S3 control has a B per branch red on pre-change code, the stub reds by cause, the harness delta since your step 0 check, fast-tier membership | The Topologist: senses (drill bevel teeth down, iris bevel teeth up, race contact sense, pinion sides and spin), chain order of the torque, weight, stall-fault and lateral checks, the admission rule | The Loftsman: every fixture coordinate and the S6-2 expressions against your arithmetic file].

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_redfirst.md; research/sean/cr_scratch/step1.5_engineer_spec.md.
2. docs/sketches/checks_s6.py, fixtures/s6_fixtures.py, fixtures/manifest.yaml, s6_spec.yaml; checks_s3.py for the re-based S3-1 / S3-3.

TASK:
1. PASS or FIX per item, with measurements; FIXes numbered.
2. Sign the rules in your scope: SIGNED or NOT SIGNED with reason.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step1.5_software_engineer_redfirst_check.md | step1.5_topologist_redfirst_signoff.md | step1.5_loftsman_redfirst_signoff.md]
Return in context only: PASS or FIX count, signatures (under 3 lines).
```

---

### P6. The Engineer, 1.5 (d) draw S6 r1 and the revision batch

Spawn: background **required**. Scratch id `p6`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p6\
Step 1.5 (d). Draw S6 r1 (docs/sketches/s6_ring_gear.py) and, in the same pass, S1 r11, S2 r12, S3 r10 and S4 r3 on the re-based overlay, all to wip/. Apply the K4 (n) to (p) remedy in the shared label helper (shrinkA = shrinkB = 0 at every annotate site; routes moved where a clause fires) so every drawing passes (n), (o), (p). Each sketch writes its declared record set (S1: s1_mass_report_r11.json). Then a scratch-copy dry run: accept S6 r1 and S1 r11, S2 r12 in the copy and run s3 --rev 10 (S3-3 on the new certifiers); report the links.

READ FIRST:
1. research/sean/gameplan.md detail 1 common, detail 1.5 (as rewritten), Design Notes 13, Design Note 37.
2. research/sean/cr_scratch/step1.5_engineer_spec.md, step1.5_engineer_redfirst.md and any fix files.
3. docs/sketches/s6_spec.yaml, s1_spec.yaml, s2_spec.yaml, s3_spec.yaml, s4_spec.yaml, the four existing scripts, sketch_common.py, proposed_params.yaml.

TASK:
1. Iterate to green: check_sketch.py s6 --rev 1, s1 --rev 11, s2 --rev 12, s3 --rev 10, s4 --rev 3: K1 to K9, X1, RPT, DEPS and each sketch's checks.
2. Runs during work: selected families plus --controls --fast. At the end: --stale (the accepted records stale on the moved keys, listed) and the scratch S3-3 dry run.
3. Reported items through RPT for every sketch.
Output sections: Corrections to the brief; 1 per-sketch check table; 2 K4 remedy (what changed in the helper, per-sketch firings before and after); 3 PNG paths; 4 S3-3 dry run (links, certifiers); 5 reported items; 6 runs with selections; 7 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_engineer_draw_r1.md
Return in context only: check counts per sketch, PNG paths, S3-3 dry-run links, open items (under 6 lines).
```

### STOP-T5 (non-blocking). Sean: orientation preview

The orchestrator sends the first wip PNGs as they appear (S6 r1 first). Sean answers V1 to V3 for S6 (floor at the bottom; drill axis vertical, both bevels symmetric about it, pinion axes radial; drill bevel teeth down with the NEMA 23 pinions below, iris bevel teeth up with the NEMA 17 pinions above, cutter at the bottom), V1 to V5 for S1 r11, V1 and V5 for S3 r10, V1, V3, V4 for S4 r3. Words go to Design Notes 13 and into P9.

### P7a. The Loftsman, 1.5 (e) cross-review (parallel with P7b and P8)

Spawn: background recommended. Scratch id `p7a`.

```
[BLOCK LOF]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p7a\
Step 1.5 (e) cross-review: S6 r1 in full; the changed rows of S1 r11, S2 r12, S3 r10, S4 r3.

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_draw_r1.md; your step1.5_loftsman_arithmetic.md.
2. docs/sketches/s6_ring_gear.py, s6_spec.yaml, wip/s6_checks_r1.json and the wip records of the four revisions; proposed_params.yaml; ASSEMBLY.md Coordinate frame; the detail 1.5 check table.

TASK:
1. Hand values beside the JSON values: both bevel ratios and pitch cones, both apexes, ring z at every S1 pose, W, per-pinion vertical and separating forces, the stall-fault force, S6-2 drawn-trapezoid values, guide deflection and hanger stiffness as reported, every changed K7 pair in S1 to S4, S1 highest point, member lengths.
2. PASS or FIX (numbered, each with the dry run it needs).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_loftsman_crossreview.md
Return in context only: PASS or FIX count, largest hand-to-JSON difference (under 3 lines).
```

### P7b. The Topologist, 1.5 (e) cross-review (parallel with P7a and P8)

Spawn: background recommended. Scratch id `p7b`.

```
[BLOCK TOP]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p7b\
Step 1.5 (e) cross-review: S6 r1 in full; the changed rows of S1 r11, S2 r12, S3 r10, S4 r3.

READ FIRST:
1. research/sean/cr_scratch/step1.5_engineer_draw_r1.md.
2. docs/sketches/s6_ring_gear.py, s6_spec.yaml, wip/s6_checks_r1.json and the four revision records; the wip PNGs (Read as images).

TASK:
1. Senses by sign checks: drill bevel teeth down and iris bevel teeth up, race contact and its load direction, pinion sides and spin sense, section handedness, chain order of the torque, weight, stall-fault and lateral checks, S3-1 sense, S3-3 link senses in the stall-down fault.
2. TP-n rows for S6 and the changed rows (parts drawn narrower than their footprint), for the next M1.
3. PASS or FIX (numbered).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_topologist_crossreview.md
Return in context only: PASS or FIX count, TP-n rows count (under 3 lines).
```

---

### P8. The Designer, 1.5 (f) M1 visual gate (fresh spawn; parallel with P7a and P7b on r1)

Spawn: **fresh** agent on an image-capable model (the orchestrator's default subagent model; no text-only override). Not spawn A, not spawn B, not an earlier 1.5 M1 reviewer. Background recommended. Scratch id `p8` (`p8r2`, `p8r3` later). Before spawning, the orchestrator runs section 5 step 1 for the round and substitutes the control folder path only. It pastes the block as it stands, filling [BLOCK DES-M1], [CTX COMMON] and the bracketed substitutions.

```
[BLOCK DES-M1]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\[orchestrator: p8 | p8r2 | p8r3]\
Step 1.5 (f), M1 visual gate (LLM-PLM 8.4c). You did not produce these images. You must see pixels: open each PNG with the Read tool. If a Read returns no image content, write your numeric results and the line "visual gate NOT RUN" and stop.
Read only the files listed under READ FIRST. Do not open any other file in docs/sketches/, docs/sketches/wip/, research/ or the D:\Unleashed Robotics\_scratch tree.
Reviewer-model controls: the folder [orchestrator: docs/sketches/wip/m1/r<k>/] holds control figures named m1c_<token>.png. Open every file in it. Each is either a drill side view or a plan view; work out which from the figure. Judge a side view on V1 to V5 below; judge a plan view on handedness (+X to the right along the slot line, +Y up, theta counter-clockwise from +X seen from +Z).
Gated here: S6 r[orchestrator: k]; S1 r[orchestrator: 11]; S2 r[orchestrator: 12]; S3 r[orchestrator: 10]; S4 r[orchestrator: 3]; each in its own file.

Rubric (every sketch):
V1 Top on top: the floor is at the bottom of every side view; parts that hang (motors, nuts) hang as the spec states.
V2 Spin axis: the drill axis is vertical; each bevel section is symmetric about it and the pinion axes are radial, so the drill spins about Z.
V3 Tail off the nose: cutting head at the bottom of the drill; bevels and drives where the spec puts them. For S6: drill bevel teeth down with its pinions below it; iris bevel teeth up with its pinions above it. For S4: collet narrow end and wing nut above the holder as the spec states.
V4 Core upright in the collet, bottom on the stop, never inverted.
V5 Screws vertical, anchors at the bottom, guides at the top, nut on the ring.
V6 Projection: cylinders seen from the side are rectangles; circles appear only in plan views and end-view insets.
V7 Each part reads as the part it is (8.4b): bevel rings with teeth and pinions, race with balls, rod, back cap, support box with bushings and stub shafts, motor as body and shaft, ring as a structure, stabilizer ring with rollers and hanger, jack screw with nut, anchor and guide.
V8 Labels legible at 100 percent, none overlapping, every labelled feature dimensioned; no leader runs along or inside a part, along a gridline or reference line, or under a fill; every leader ends on its part.
V9 State, from the figure alone, the answer to the spec's question in one sentence; then compare it with the spec question.
V10 The operator can reach and see each task the operator-task rows below assign to this sketch; hands are clear of moving parts in the load pose.
Applicability: S6 V1 to V3, V6 to V9. S1 V1 to V10. S2 V2, V6 to V10. S3 V1, V5 to V10. S4 V1, V3, V4, V6 to V10. Mark the others N/A.
Operator-task rows: [orchestrator: paste the operator-task table rows whose Sketch cell names S6, S1, S2, S3 or S4, verbatim from the gameplan as they stand at this spawn].
Sean's corrections so far: [orchestrator: paste the Design Notes 13 rows S6-r1 onward and the S1-r11, S2-r12, S3-r10, S4-r3 rows verbatim, or "none"].
Parts drawn narrower than their footprint (read these at V7): [orchestrator: paste the TP-n rows from step1.5_topologist_crossreview.md, or "none yet" on r1].

READ FIRST:
1. Every m1c_*.png in [orchestrator: docs/sketches/wip/m1/r<k>/] (Read each as an image).
2. docs/sketches/wip/s6_ring_gear_r<k>.png (Read as an image); docs/sketches/s6_spec.yaml (question, rubric_additions, section convention, options drawn, not_drawn, figure_note); docs/sketches/wip/s6_checks_r<k>.json and wip/s6_summary_r<k>.md.
3. For each revision: its wip PNGs and its accepted predecessor PNGs (Read as images), its spec and wip checks JSON: [orchestrator: list the exact paths for S1 r11 against r10, S2 r12 against r11, S3 r10 against r9, S4 r3 against r2].

TASK:
1. Controls: one line per control file (by file name), PASS or FAIL on the criterion that applies, with what you see.
2. S6: one line per applicable rubric item, PASS or FAIL with what you see; one line per S6 rubric addition; whether the section convention reads; whether the stall-fault, weight, torque and lateral paths read as the spec states.
3. V9 for S6: your sentence, then the spec question.
4. Each revision: its applicable items; what changed against its predecessor and whether it reads correctly.
5. Overall PASS per sketch only if every applicable item passes. FAIL items as numbered findings with the feature id. A finding that sets a coordinate or field value states the dry run the Engineer must run.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: docs/sketches/wip/s6_visual_gate_r<k>.md, docs/sketches/wip/s1_visual_gate_r11.md, docs/sketches/wip/s2_visual_gate_r12.md, docs/sketches/wip/s3_visual_gate_r10.md, docs/sketches/wip/s4_visual_gate_r3.md (revision numbers as gated). Each file ends with a section "Gameplan lines to change".
Return in context only: verdict per control file (by file name), overall verdict and FAIL count per sketch.
```

After P8 returns, the orchestrator runs section 5 steps 2 to 4. No score goes in front of any reviewer.

---

### P9. The Engineer, (h) revision r<k+1>

Spawn: background **required**. Scratch id `p9r<k+1>`. On r1 it runs after P7a, P7b, P8 (and T5), one revision for all findings. A finding of a class already fixed once goes to the A.4 path before P9 opens.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\[orchestrator: p9r<k+1>]\
Step 1.5 (h): revision r<k+1> of S6 [and of S1, S2, S3, S4 where a finding applies]. Sources: [orchestrator: step1.5_loftsman_crossreview.md, step1.5_topologist_crossreview.md, the round's gate files, Sean's T5 / M2 rows verbatim from Design Notes 13, any orchestrator ruling].
Rule (h): a correction a signed predicate can express becomes a K8 predicate with a B fixture that reproduces the error. A new or relaxed rule states its premise, enforces it with its own Z and B in this revision, covers its whole class in every view, and its raiser signs before M1. A FIX that sets a value, field setting or coordinate is dry-run through the predicate that will judge it before you apply it; one that fails returns to the raiser and does not enter the revision.

READ FIRST:
1. research/sean/gameplan.md detail 1 common, Design Notes 13, Design Note 37.
2. Every source file named above; research/sean/cr_scratch/step1.5_engineer_draw_r1.md (or the previous revision file).
3. The scripts, specs, sketch_common.py, proposed_params.yaml, fixtures/manifest.yaml.

TASK:
1. Per finding: dry run where required, fix, predicate ID and B fixture or "visual only", class scope. A design-value or spec change goes to The Designer (spawn A) for re-sign, and placement to The Loftsman as well; a value Sean has not ruled goes to the orchestrator.
2. Redraw as r<k+1> to wip/; every affected sketch green; selected families plus --controls --fast during work.
3. Reported items through RPT; record sets written.
4. New rules and their raisers for signature.
Output: Corrections to the brief; table (finding ID, source, dry run, fix, predicate ID or "visual only", B fixture, class scope); check results; PNG paths; rules awaiting signature; Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_engineer_revision_r<k+1>.md
Return in context only: findings closed, returned on failed dry run, predicates added, rules awaiting signature, check counts.
```

After P9: P7r (the PR prompt for each raiser with an open FIX), then P8r (the P8 prompt, a fresh spawn and a new control round). The revisions presented at M2 carry a fresh M1 PASS file on their exact pixels, a pixel-equality statement to a revision that has one, or a recorded A.4 ruling. Then the orchestrator runs the full `--controls` of record (run 2 of 3), applies the gameplan lines and takes save point 5.

### STOP M2. Sean: correction pass

Present each sketch's wip PNGs, gate file and summary; each revision beside its accepted predecessor with the changed items listed. Sean answers per section 2, gives corrections and picks. The orchestrator writes each correction into Design Notes 13 as `S6-r<k>` (and `S1-r11`, ...) with Sean's words, picks into Design Notes 13 and Design Note 37, and updates Open Questions. Corrections send the work back through P9, P7r, P8r and M2. Acceptance is recorded as "S6-r<k> accepted" (and the revision rows) with the date, then ORCH-B.

### ORCH-B. Orchestrator after acceptance

1. `check_sketch.py --accept s6 --rev <k> --note "Design Notes 13 S6-r<k>"`; copy `wip/s6_checks_r0.json` up as the S6 red-first record (SHA-256 equal).
2. `--accept s1 --rev 11` (record set includes `s1_mass_report_r11.json`; the R4 precondition refuses otherwise), then s2 r12, then s4 r3, each with its Design Notes 13 note.
3. `check_sketch.py --stale`: s3 r9 reads STALE on its certifiers (expected); record the line.
4. `check_sketch.py s3 --rev 10` (S3-3 on the S1 r11, S2 r12 and S6 records; links as in the P6 dry run), then `--accept s3 --rev 10`. If the s3 pixels differ from the M1-gated r10, stop: a new revision needs M1 and M2.
5. Post-accept run (Quinn note 1 selection; the coverage that replaces D2): `--stale` (5 records, 0 differences, deps branch, K4 exemption list empty), the controls the R5 list marks `reads_live`, and `--controls --fast`. Any red stops the step and goes to the Engineer.
6. Apply the remaining gameplan lines; one Progress row per agent return; save point 6 ("sean: Step 1.5 S6 r<k> accepted").

How this covers the two ORCH-B failures of 1.4 without D2: the missing mass report is refused at accept by the declared record set (R4, DC7); a control that reads the live record set either reads a frozen tree or is on the `reads_live` list that step 5 re-runs after every accept (R5, DC8); the controls record copied at accept is trusted only when its harness fingerprint is current (R5). The two failures can no longer pass an accept silently, and the post-accept run costs the fast tier plus the listed controls.

---

### P10. The Manager, Step 1.5 close

Spawn: background **required** (full `--controls`, run 3 of 3). Scratch id `p10`.

```
SYSTEM: You are The Manager (method/operational_guide.md A.12.1; read it, plus A.4 step 7, A.5.2, A.5.3, A.3.1 Visual gates).

CONTEXT:
[CTX COMMON] (The Manager may edit research/sean/gameplan.md and research/sean/accumulator.md.)
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open15\p10\

READ FIRST:
1. research/sean/cr_scratch/step1.5_manager_open.md sections 0 to 2, 4 and 6 (findings F5-1 to F5-22, done criteria DC1 to DC20, the revision rule, blockers, open edits). Section 5 holds no key; the key files are outside the tree and you read them only to confirm the recorded scores.
2. Every research/sean/cr_scratch/step1.5_*.md file; the accepted S6 and revision records, summaries, gate files and red-first record; the Progress Log rows recording the control scores.
3. research/sean/gameplan.md Steps rows 1 and 1.5, detail 1 common, detail 1.0, details 1.3 and 1.5, Design Notes 8, 13, 25, 36, 37, Context Recipes, Progress Log, Echo Site Registry, Open Questions.
4. research/sean/accumulator.md (sections of the personas that ran).

TASK:
1. Verify DC1 to DC20 with evidence. Re-run from docs/sketches/: full check_sketch.py --controls (default jobs; wall against 200 s; TMP entries before and after), --controls --fast, each accepted sketch at its accepted revision, --stale. Committed files unchanged by the runs (SHA-256 before and after). C: free against 5.44 GB at the open.
2. Audit each agent's "Gameplan lines to change": applied at the save point after it, numbered Old/New, unmatched Olds rewritten or marked superseded; one Progress row per agent return; list misses and duplicates.
3. Control-blinding audit: no reviewer prompt or file stated an expected control outcome or a control count or mix; fresh tokens and a varied composition each round (from the keys); scores recorded; credit earned.
4. Disposition of each finding F5-1 to F5-22.
5. Sequencing check for 2 (lift decision record) and 1.6 (S5): X2-1 to X2-5 against the accepted S3 and S6 records (X2-5 names S6-5 and S3-3 in their re-based form); S5 stock map against the member lengths and the stock shortfall.
6. Process: revisions and their causes, system or one-off; controls wall and selected-run use across the step.
7. Gameplan close edits: Steps rows 1 and 1.5, Current step, Progress Log, Design Notes 25 rows closed (S6-a, S6-b, N1, the Design Notes 35 R5 NOTEs), Echo Site Registry (ring position, anchors and guides, W, gears, highest point, stall fault, 1000 N row), Open Questions.
8. Accumulator entries for every persona that ran and for The Manager.
9. Decisions for Sean at the inter-step gate.
Verdict: READY FOR SEAN or NOT READY with items.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.5_manager_close.md
Return in context only: verdict, DC met count, decisions for Sean (under 10 lines).
```

## 4. Blockers

| # | Blocker | Effect | Resolution |
|---|---|---|---|
| B1 | Detail 1.5 describes the superseded top end (F5-1) | P1 and P2 would work from a void definition | Section 6 items 4 to 10 at the open; P2 rewrites the check rows after STOP S6-A |
| B2 | 12.1 keys move every accepted record (F5-2) | One overlay edit makes S1 to S4 stale; S6 cannot be accepted beside stale records | STOP S6-0 item 2 (one batch); P2 one re-base; P6 draws all five |
| B3 | 1000 N retired: S3-1, S3-3 and S6-5 premises void (F5-4) | S3 r10 and S6 cannot be specified | STOP S6-A items 3 to 5 |
| B4 | K4 (n) to (p) fire on all four accepted records (F5-9) | Re-runs of accepted records go red; S4 r2 cannot be re-recorded | Exemption by record name until superseded (DC4); remedy in the P6 batch; S4 r3 (STOP S6-A item 10) |
| B5 | Controls 471.5 s against 200 s (F5-10) | Each run of record costs about 8 min | P0S-a, P0 R1; STOP S6-W on a miss |
| B6 | Accept has no record-set precondition; controls read live records; committed controls record stale (F5-12, F5-13) | The 1.4 ORCH-B failures can repeat at the first 1.5 accept | P0 R4, R5 before any 1.5 accept |
| B7 | Temp leak (F5-11) | Scratch growth on D:, risk to C: if TMP is unset | P0 R3; TMP and TEMP in every prompt |
| B8 | Fixed control composition (F5-16) | A reviewer can infer the last figure | P0 R6 before ORCH-M1 |
| B9 | Hanger and guide members not designed (F5-18) | S6 and S2 cannot draw the lateral path | STOP S6-A items 6, 7 |
| B10 | Third height frame z_F (F5-7) | A second conversion in the stack breaks Design Notes 17 | P1L table; drill-relative keys at P2 |
| B11 | Quinn 12.1 open items (hanger re-run, basis (a), T12a-16) and batches 1 to 3 unanswered | Values stay ASSUMED; Quinn's fit re-run waits on the hanger | None for 1.5; reported; STOP S6-A item 12 |

Not a blocker: frame members against the stock (F5-17), recorded for Step 2 and S5; the highest point 2041.25 z_S (soft key, accepted by Quinn).

## 5. Orchestrator only: M1 control rounds and scoring

This section is never pasted into a spawn, and no spawn prompt points to it. It holds no mapping, no count and no expected verdict; those exist only in each round's key file outside the project tree.

1. **Before each M1 round k (P8, P8r):** set TMP and TEMP to `D:\Unleashed Robotics\_scratch\cutjig\tmp`, then from `docs/sketches/` run `python check_sketch.py --m1-controls --out wip/m1/r<k> --key "D:\Unleashed Robotics\_scratch\cutjig\open15\orch\m1key_r<k>.json"`. Check that `wip/m1/r<k>/` holds only m1c_*.png files and that their count equals the key's n. Substitute the folder path, and only that path, into P8. The key path, n and the composition go into no spawn.
2. **Composition per round (D4).** The harness change is P0 R6: n drawn from {4, 5, 6}; each figure's kind (side or plan) and verdict drawn independently with `secrets.SystemRandom`; a composition with no side, no plan, no pass or no fail redrawn; the key records n, the counts per kind and verdict, and per token the role, criterion and expected verdict. Its own controls: Z (one run: n PNGs only, n distinct tokens, key counts equal to roles), B1 (40 runs give at least 5 distinct compositions; a fixed generator gives 1 and fires), B2 (a key whose counts disagree with its roles is refused). Who signs: The Software Engineer signs the code and its Z and B at P0S-b; the orchestrator generates each round and scores it; The Manager audits the compositions from the keys at P10. The orchestrator records each round's composition (counts only) in its Progress row after the reviewer returns, never before.
3. **After P8 returns:** open the key file and compare each control verdict (by file name) with the key. All n must match.
4. **On any mismatch:** the reviewer earns no credit this round and the round's sketch verdicts do not count. Replace the reviewer (a new fresh spawn; if the default image-capable model fails twice, stop and report to Sean), generate a new round (folder `r<k>b`, new key file, new composition), and re-run P8.
5. **Record:** after the reviewer returns, append to each gate file of the round the footer "Orchestrator: score the controls against the key (orchestrator only); <m>/<n> matched; round r<k>; key file outside the tree." Write the same in the round's Progress row. No later reviewer reads an earlier gate file, and every round has fresh tokens and a fresh composition.
6. **Class repeats:** the ruling, the class and the specialist assigned go in the Progress Log and, for a flat ruling, a Design Note.

## 6. Gameplan lines to change (orchestrator, at the open save point)

Format as in [CTX COMMON]. Where a line is long, Old holds a fragment unique in the gameplan at this open; replace that fragment only. Items 11, 16 and 17 are applied when Sean answers the stop they name; item 3's roster cell follows STOP S6-0 item 1.

1. Header, l.43.
Old:
```
**Current step:** 1.5 (S6) approved to open (Step 1.4 approved by Sean 2026-11-29, gate decisions D1, D3 A, D4, D5 A; D2 not adopted; research/sean/cr_scratch/step1.4_manager_close.md section 8)
```
New:
```
**Current step:** 1.5 (S6) opened by Manager 2026-11-29 (research/sean/cr_scratch/step1.5_manager_open.md: S6 on Quinn's Step 12.1 top end with S1 r11, S2 r12, S3 r10, S4 r3 in one batch; step 0 carries D3 A, D4, D5 A and the P10f items); STOP S6-0 pending
```

2. Steps row 1, Status cell (fragment).
Old:
```
In progress: 1.0, 1.1 (S1), 1.2 (S2) and 1.3 (S3) complete; 1.4 (S4) accepted at M2 and closed by Manager NOT READY (2 items, step1.4_manager_close.md); 1.5 (S6) next
```
New:
```
In progress: 1.0, 1.1 (S1), 1.2 (S2), 1.3 (S3) and 1.4 (S4) complete (1.4 approved by Sean 2026-11-29); 1.5 (S6) open (step1.5_manager_open.md)
```

3. Steps row 1.5 (l.127).
Old:
```
| 1.5 (S6) | S6 side, ring-gear and pinion close-up: drill head and top end, gear on drill tube, drill-to-ring bearing, pinions, NEMA 23 motors, support ring, guide member, torque and up-thrust loops | The Engineer, The Designer, The Loftsman, The Topologist, Sean | as row 1; checks K1 to K9, S6-1 to S6-5 | Not started |
```
New:
```
| 1.5 (S6) | S6 on Quinn's Step 12.1 top end (Notes from Quinn items 4 and 7): back cap, flange with the drill bevel and three NEMA 23 pinions, iris bevel on the race with three NEMA 17 pinions, rod, support boxes, lobed ring, stabilizer ring and hanger, guide member; torque, weight, stall-fault and lateral paths; with S1 r11, S2 r12, S3 r10, S4 r3 on the 12.1 values | The Engineer, The Designer, The Loftsman, The Topologist, The Systems Engineer (if STOP S6-0 item 1 A), The Software Engineer (step 0 and (c)), Sean | as row 1; checks K1 to K9, X1, RPT, DEPS, S6-1 to S6-n as ruled at STOP S6-A | Open 2026-11-29 (research/sean/cr_scratch/step1.5_manager_open.md) |
```

4. Detail 1.5, Question (l.360).
Old:
```
Question: where does the spin torque go, what carries the drill weight, what locates the drill on the ring radially and against the cut up-thrust, and how does the iris drive sit with three pinions?
```
New:
```
Question (redefined 2026-11-29 on Quinn's Step 12.1, Notes from Quinn items 4 and 7): where does the spin torque go, what carries the drill weight, what pushes the drill down in a lift-stall fault, what locates the drill laterally, and how do the drill and iris drives sit on the ring?
```

5. Detail 1.5, Shows (l.361; fragment, whole line).
Old:
```
Shows: drill head (`drill.head_*`, "cutter OD ASSUMED"), tube ("tube OD 152.4 (keep-out basis)") and top-end block as distinct features; the ring gear mounted on the tube; the drill-to-ring bearing as a named feature (radial plus axial in both directions: slewing ring, thrust pair, or tube collar bearing on the ring; option drawn, Sean picks at M2, N4); three bevel pinions (two visible in projection, trapezoids in side view), NEMA 23 motors with optional gearbox, support ring with shaft bushings, the ring structure section, the ring guide and anti-rotation member (N2; the screws react torque only in bending), torque loop, weight path and up-thrust path. Plan inset of the gear and pinions (end view: circles allowed). A callout "iris drive: open, owner Quinn" (DN23-e).
```
New:
```
Shows (Quinn 12.1, configuration (A), R9; research/quinn/step12.1_feasibility.md wins over research/quinn/cr_scratch/step12.1a_s6_handoff.md): cutter, outer barrel 152.4 OD and inner barrel with the PTFE sleeve, back cap (PSRU), flange with the integral drill bevel (96 T, module 3.5, teeth down) and three NEMA 23 pinions (16 T) below it on stub shafts in bronze bushings that carry the drill weight, iris bevel (teeth up) on the 74-ball race with three NEMA 17 pinions above it, iris flange and rod to the PSRU sun, support boxes, jaw couplings, motor plates, the lobed ring, the stabilizer ring at tip + 88.5 with rollers and hanger, the ring guide and anti-rotation member (N2); torque loop, weight path, stall-fault path (downward through the iris pinions, iris mesh and race) and lateral path. Plan inset of both bevels and the six pinions (end view: circles allowed). Callout: iris and spider-to-inner-barrel joint belong to another developer (Notes from Quinn item 7). View and plane at STOP S6-A item 1.
```

6. Detail 1.5, Closes (l.362).
Old:
```
Closes: R4, R5, R15 (torque against core holding, reported); Q3 detail; N4 option; DN23 opens on ring gear size and source, gearbox ratio, drill rpm and torque target (as owner items if unanswered), iris drive with three pinions (as owner item).
```
New:
```
Closes: R4, R5, R15 (torque against core holding, reported; 10 N m by the NEMA 23 driver current cap, handoff H11); Q3 detail; N1 (840.5 above the tip under (A)); N4 (no drill-to-ring bearing under (A), R9); S6-a (weight through the drill mesh, R9); DN23-b to DN23-e as answered by Quinn 12.1 (no gearbox; 30 rpm; 96/16 module 3.5 bevel; iris drive to the output spider).
```

7. Detail 1.5, Params keys (l.363).
Old:
```
Params keys: `drill.tube_od`, `drill.r_face`, `drill.kerf_standoff`, `icd.keepout_radius`, `icd.torque_reaction` (old value "not carried by the base"; REWRITE on the Step 4 list), `loads.torque_design`, `loads.axial_design`; overlay `gear.*`, `pinion.*`, `ring.*`, `bearing.*`, `guide.*`, `drill.length`, `drill.mass`, `drill.head_*`, `drill.top_block_*`, `frame_upper.*`.
```
New:
```
Params keys: `drill.tube_od`, `drill.r_face`, `drill.kerf_standoff`, `icd.keepout_radius`, `icd.torque_reaction` (old value "not carried by the base"; REWRITE on the Step 4 list), `loads.torque_design`; `loads.axial_design` and `loads.wob_max` are not read (1000 N retired, Quinn 12.1 R2a; Step 4 list); overlay `gear.*`, `pinion.*` (drill and iris sets), `ring.*`, `guide.*`, `drill.*` (barrels, cap, flange, rod, mass), `stabilizer.*`, `frame_upper.*` as keyed at 1.5 (b); every z_F value enters drill-relative (Design Notes 17, one conversion); `bearing.*` has no role under (A).
```

8. Detail 1.5, Back-edge (l.364).
Old:
```
Back-edge: gear OD, motor envelope, bearing and ring mass fixed here replace the seeds S1 to S3 drew; step (i) re-runs them.
```
New:
```
Back-edge: the 12.1 values move keys read by S1 r10, S2 r11, S3 r9 and S4 r2 (MEASURED keys_read at the 1.5 open: ring position, screw radius, anchor and guide heights, gears, frame members, guide length, drill keys); step (i) opens S1 r11, S2 r12, S3 r10 and S4 r3 in the S6 batch (STOP S6-0 item 2).
```

9. Detail 1.5, Reported (l.375).
Old:
```
Reported: gear ratio; maximum drill torque (three NEMA 23 torque times gear ratio times gearbox ratio, DN23-b, DN23-c open) against `loads.torque_design` 10 N m (R15 core holding), flagged to Sean and Quinn when above (the core spins in the collet); reaction torque the anti-rotation member carries; axial and separating force per pinion in the static and cut cases; bearing axial load in the cut case (1000 N up) and the static case (W down), against the `bearing.*` ratings.
```
New:
```
Reported: gear ratio 6 (both sets); drill torque limit at the core (driver current cap, handoff H11) against `loads.torque_design` 10 N m (R15); reaction torque on the anti-rotation member; vertical and separating force per pinion in the static case and the stall fault; stall-fault force through the iris mesh and race; stabilizer stiffness against 22.5 N/µm and guide deflection under 100 N against 0.79; highest point at load and park against the soft 2000 z_S; frame member lengths against the on-hand stock; W.
```

10. Detail 1.5, iris paragraph (l.376).
Old:
```
The iris drive is untestable this week: the drivetrain that closes the iris (INSITU2 via [DN23]) has no defined path through three pinions. K9 requires the callout; Step 3 owns the question.
```
New:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5 (handoff: S6-1 void, the flange bolt joint replaces it; S6-3 adds the cap and flange bolts; S6-4 as written under (A); S6-5 struck as an up-thrust check and replaced by the stall-fault chain). The iris drive is defined to the output spider (rod to the PSRU sun, ratio 6, handoff H10); the iris itself is another developer's (Notes from Quinn item 7), and K9 requires that callout.
```

11. Detail 1.3, S3-3 sentence (l.327). Apply when STOP S6-A item 4 is ruled as recommended; otherwise rewrite New to the ruling.
Old:
```
S3-3 runs at 1.3 (S3) on the S1 and S3 figures, with the ring-to-bearing-to-tube segment taken from the spec as declared contacts; at 1.5 (S6) the segment is drawn and S6-5 checks it, and S3-3 re-runs on all three figures (step (i)). X2-5 confirms both green on the accepted revisions.
```
New:
```
S3-3 runs at 1.3 (S3) on the S1 and S3 figures, with the ring-to-bearing-to-tube segment taken from the spec as declared contacts. At 1.5 (STOP S6-A, Design Note 37) the cut case is retired (Quinn 12.1 R2a) and S3-3 is re-based on the lift-stall-down fault (same loop sense); the ring-to-drill segment (support box, iris stub shaft and bushings, iris pinion, iris mesh, iris bevel, race, drill bevel and flange, cap, outer barrel, cutter) is drawn in S6 and certified by the S6 record; S3-3 does not read S4 (S3 certifies its base links in its own section, X1 holds the shared base rows equal to S4, and S4-2 (a) and S4-3 certify the carrier route). S3-3 re-runs after the S6 and S1 accepts (step (i)). X2-5 confirms both green on the accepted revisions.
```

12. Detail 1.0, `check_sketch.py` bullet (l.155): delete the superseded 1.4 step 0 tail (fragment).
Old:
```
is deleted. 1.4 step 0 (`research/sean/cr_scratch/step1.4_engineer_step0.md`): `--controls` submits tasks longest first by the last run's seconds, and the YAML parse (`sketch_loader.load_yaml`) and the unmutated live drawings (`fixtures/builders.draw_cache`) are cached per worker, a fresh copy per call (rows equal to the uncached run on id, expected, observed, reason and match; 413 controls 225.7 s to 128.4 s at 12 jobs); `--controls --fast` runs the fast tier `fixtures/fast.yaml` (every check family's least-time Z and one B per branch, a branch being the manifest finding that added the B) to the partial destination, PARTIAL, not a record (FAST-Z, FAST-B1, FAST-B2, RUN-Z3); every sN run writes `deps` (spec and script {path, sha256}; certifiers {sketch, path, rev, sha256} for every accepted record a check resolved at run time, S3-3 today), `--accept` copies it unchanged, and `--stale` gains a deps branch: spec and script SHA-256 recomputed, each certifier the latest accepted, unsuperseded record at the recorded name and SHA-256, and a record without deps fails unless named in `DEPS_EXEMPT` (s1_checks_r8.json, s2_checks_r9.json) (DEPS-Z, DEPS-Z2, DEPS-B1 to B6); `check_sketch.py --m1-controls --out <dir> --key <path>` draws the four reviewer control figures as `m1c_<token>.png` with fresh `secrets.token_hex(3)` tokens and writes the key (token, role, criterion, expected verdict) to <path>, refusing a non-empty <dir>, a <path> inside the project root and a <path> inside <dir>; `--controls` and `--accept` write and copy no control figure (M1C-Z, M1C-Z2, M1C-B1 to B4).
```
New:
```
is deleted.
```

13. Echo Site Registry, axial design load row (l.866).
Old:
```
| Axial design load **1000 N** | `loads.axial_design`; `loads.wob_max` | ASSUMED (design choice); wob_max VERIFIED |
```
New:
```
| Axial design load **1000 N**: retired (precast cores, no drilling; Quinn 12.1 R2a, research/quinn/step12.1_feasibility.md "1000 N disposition"); axial loads are drill weight (330.5 N steel / 245.6 N CF-PC) and the lift-stall fault (933 N, Quinn; S3 r7 F_stall 846.64 to 1029.54 N, reconciled at 1.5 (a)) | `loads.axial_design`; `loads.wob_max` (params; retired on the Step 4 list) | DECLARED retirement (Quinn 2026-11-29); wob_max VERIFIED, no load role |
```

14. Open Questions, rows Q2, DN23-b, DN23-c, DN23-d, DN23-e (five items, one per row).

14a. Old:
```
| Q2 | Drill length, mass, top-end hardware, cutter OD, bore ceiling | Open; S1 uses 800 mm ASSUMED | Quinn (drill in build); batch 1 |
```
New:
```
| Q2 | Drill length, mass, top-end hardware, cutter OD, bore ceiling | Partly answered 2026-11-29 (Quinn 12.1): drill 35.16 kg steel PSRU / 26.51 kg CF-PC; outer barrel 800 tip to cap (ASSUMED by Quinn); back cap 236 x 128.5; top end per research/quinn/step12.1_feasibility.md. Cutter OD and bore ceiling open | Quinn; S6 |
```
14b. Old:
```
| DN23-b | NEMA 23 gearbox ratio | Open | Quinn and Sean, S6 |
```
New:
```
| DN23-b | NEMA 23 gearbox ratio | ANSWERED 2026-11-29: no gearbox (handoff H9) | Quinn; S6 |
```
14c. Old:
```
| DN23-c | Drill rpm and torque target | Open | Quinn, S6 |
```
New:
```
| DN23-c | Drill rpm and torque target | ANSWERED 2026-11-29: drill 30 rpm, NEMA 23 180 rpm; 10 N m at the core by the driver current cap 1.24 A (handoff H9, H11) | Quinn; S6 |
```
14d. Old:
```
| DN23-d | Ring gear size and source | Open | Sean, S6 |
```
New:
```
| DN23-d | Ring gear size and source | ANSWERED 2026-11-29: bevels 96/16, module 3.5, OD 337.15, 6061-T6 machined and hard-anodized, pinions 4140 (handoff H1, H3; feasibility) | Quinn; S6 |
```
14e. Old:
```
| DN23-e | Iris drive with three pinions (INSITU2 157-166, excerpted at `context/literature/INSITU2_text.md` line 7, via Quinn DN23) | Open | Quinn, S6 callout; batch 1 |
```
New:
```
| DN23-e | Iris drive with three pinions (INSITU2 157-166, excerpted at `context/literature/INSITU2_text.md` line 7, via Quinn DN23) | ANSWERED 2026-11-29 to the output spider: iris bevel on a race, three NEMA 17 pinions, rod to the PSRU sun, ratio 6 (handoff H2, H5, H6, H10); the iris and the spider-to-inner-barrel joint belong to another developer (Notes from Quinn item 7) | Quinn; S6 callout |
```

15. Open Questions, rows N1, N4, N12 (three items).

15a. Old:
```
| N1 | Ring position along the drill | ANSWERED 2026-11-25 for S1 (Design Notes 23, 24): 130 above the tip, ASSUMED; bound by K8 ring_on_tube and the S1-4 anchor margin 0.84, not by S1-5b (least 142.00, unchanged at S1 r5 with the guide housings, MEASURED 1.2 (b) fix pass) | Sean; S6 may move it (bearing, gear), step (i) |
```
New:
```
| N1 | Ring position along the drill | ANSWERED 2026-11-25 for S1 (Design Notes 23, 24): 130 above the tip, ASSUMED. Moved 2026-11-29 by Quinn 12.1 configuration (A): ring underside 840.5 above the tip (handoff); drawn at 1.5 in S6 and S1 r11 to S4 r3 (step (i)) | Sean; 1.5 |
```
15b. Old:
```
| N4 | Drill-to-ring bearing: type (slewing ring, thrust pair, tube collar), source, ratings for radial load and axial load both ways | Open | Sean; S6 pick (S6-5), Step 2 row |
```
New:
```
| N4 | Drill-to-ring bearing: type (slewing ring, thrust pair, tube collar), source, ratings for radial load and axial load both ways | ANSWERED 2026-11-29: no drill-to-ring bearing under configuration (A) (Quinn R9): the drill mesh, stub shafts and bronze bushings carry the drill weight; the race carries the stall fault downward; lateral location by the stabilizer ring | Quinn; S6 draws it |
```
15c. Old:
```
| N12 | NEMA 23 shaft rating under pinion load (pinions ride on the motor shafts with no separate bushing; Design Notes 23) | Open; no shaft rating on file | Quinn; next batch |
```
New:
```
| N12 | NEMA 23 shaft rating under pinion load (pinions ride on the motor shafts with no separate bushing; Design Notes 23) | ANSWERED 2026-11-29: shaft load 0 N under configuration (A) (stub shafts in bronze bushings, jaw couplings; handoff (A) column) | Quinn; S6 |
```

16. Design Notes, new note 36 after Design Notes 35 (insertion; filled at STOP S6-0).
Insert after (the line that begins):
```
**35. Step 1.4 M1 r1 rulings (orchestrator, 2026-11-27, A.4 path;
```
New (after the whole Design Notes 35 paragraph):
```
**36. Step 1.5 STOP S6-0 rulings (Sean, [date]).** Roster: "[Sean's words]" ([A or B]). Batch scope: "[Sean's words]" ([A or B]). Runs of record under Notes from Quinn item 1: "[Sean's words]" ([A or B]). [STOP S6-W, if raised: "[Sean's words]".]
```

17. Design Notes, new note 37 after note 36 (insertion; filled at STOP S6-A).
Insert after:
```
**36. Step 1.5 STOP S6-0 rulings
```
New:
```
**37. Step 1.5 STOP S6-A rulings (Sean, [date], on research/sean/cr_scratch/step1.5_designer_params_review.md, step1.5_loftsman_arithmetic.md, step1.5_systems_engineer_loops.md).** One bullet per item 1 to 12 of step1.5_manager_open.md section 2, each with Sean's words and the option picked.
```

18. Detail 1 common, M1 controls paragraph (l.229; fragment).
Old:
```
the reviewer also receives four unlabelled control figures (two side views, two plan views) with known verdicts
```
New:
```
the reviewer also receives unlabelled control figures, side views and plan views in a count and mix that varies per round and is recorded only in the round's key (Sean, Step 1.4 gate D4; harness at 1.5 step 0), with known verdicts
```

19. Context Recipes, M1 row (l.495; fragment).
Old:
```
the round's four control figures from `--m1-controls`
```
New:
```
the round's control figures from `--m1-controls` (no count or mix stated, from 1.5)
```

20. Context Recipes, new row after the Loftsman and Topologist row (insertion).
Insert after:
```
| 1.1 (S1), 1.2 (S2), 1.3 (S3), 1.4 (S4), 1.5 (S6) | The Loftsman, The Topologist | the sketch script, sN_spec.yaml, sN_checks_r<k>.json, params and overlay keys it reads, ASSEMBLY.md Coordinate frame, the sub-step's check table; at 1.4 also build_parts/holder.py, receiver.py, collet_family.py |
```
New:
```
| 1.5 (S6) | The Designer, The Engineer, The Loftsman, The Topologist, The Systems Engineer | in addition to the rows above: research/quinn/step12.1_feasibility.md (wins where it differs) and research/quinn/cr_scratch/step12.1a_s6_handoff.md (read only); the accepted records' keys_read for the back-edge; research/sean/cr_scratch/step1.5_manager_open.md sections 0 to 2 (never section 5, never to an M1 reviewer) |
```

21. Progress Log, new row after the 1.4 gate row (insertion).
Insert after (fragment, end of l.612):
```
S3-3 reads S4 or not (detail 1.4 carried item); s3 keys_read 300 against 272. Next: Manager opens 1.5. |
```
New:
```
| 1.5 | 2026-11-29 | Opened by Manager (research/sean/cr_scratch/step1.5_manager_open.md): F5-1 to F5-22, DC1 to DC20. S6 redefined on Quinn 12.1 (feasibility wins over the handoff); the 12.1 values move keys read by all four accepted records (S4 r2 included, MEASURED keys_read), so S6 r1 draws with S1 r11, S2 r12, S3 r10, S4 r3 in one batch (STOP S6-0 item 2). 1000 N retired: S3-1, S3-3, S6-5 re-based on the stall-down fault (STOP S6-A item 4; S3-3 does not read S4, recommended). Step 0: D5 profile and rulings (P0S-a), K4 clauses (n) to (p) with the four accepted records exempt by name until superseded (D3 A), temp leak at four sites, --accept record set, live-record guard over every control and a controls-results fingerprint (ORCH-B coverage without D2), varied M1 control composition (D4), s3 keys_read cause, S6-b. Runs at the open: --stale 4 records 0 differences, deps 0 exempt, X1 72 rows; D: tmp 2 entries; C: deps_* 0; C: free 5.44 GB. Next: STOP S6-0; spawn P0S-a, P1, P1L. |
```

22. Design Notes 25, status line after the 1.4 close status (insertion).
Insert after (fragment):
```
Design Notes 35 R5 leader NOTEs (S4 r2 F1, S1 r10 F1, S3 r9 F1 and F2; Step 2 per Design Notes 13 S4-r2, owner not named; Manager close decision D3).
```
New:
```
Status at the 1.5 open (Manager, 2026-11-29; `research/sean/cr_scratch/step1.5_manager_open.md`). Assigned: the Design Notes 35 R5 leader NOTEs to 1.5 step 0 (K4 clauses (n) to (p), Sean D3 A) and the P6 remedy, owner The Engineer; S6-a closed by Quinn R9 (configuration (A), weight through the drill mesh), drawn at 1.5; S6-b to 1.5 step 0 (R8) and S6 M1; N1 moved to 840.5 above the tip (Quinn 12.1), drawn at 1.5; TP-n at the 1.5 M1 rounds.
```
