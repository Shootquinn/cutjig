# Step 12.6.0 close: top-end detailed design, Step 0 drafting variant (The Manager, 2026-12-10)

## 1. Verdict

READY for the human gate, with six close edits applied in the section 4 text below. None needs another drafting cycle.

Close edits (applied in section 4; the revision file stays as written):

| No | Defect | Edit |
|---|---|---|
| C1 | LO 6 writes the socket floor as "z_F -51.33 = 31.91 - 81.24". 31.91 - 81.24 = -49.33. That is the rod end; -51.33 is the socket floor 2.0 below it (BC rod hex row: "axially free, floor gap 2.0"). The revision repeats the equation's label. | Make-route sun-shaft line restated: hex z_F -51.33 to -27.20 (24.13 deep); rod end -49.33; floor gap 2.0; engagement 22.13. 12.6.2 adds keys `te_sun.floor_gap` 2.0 (DECLARED, BC) and `te_sun.engagement` 22.13 (DERIVED). |
| C2 | Amended TE-M7 passes only when "rod lower end at `te_sun.socket_floor` within 0.01". That puts the rod on the floor, closes the 2.0 gap and locks the slip joint, which must stay axially free (12.1a Topologist item 3, BC). Per the BC stack, the test fails a correct build. | 12.6.1 carries the TE-M7 amendment for the Software Engineer: rod lower end = `te_sun.socket_floor` + `te_sun.floor_gap` within 0.01; rod z overlap with the hex ≥ `te_sun.engagement` - 0.01. Added control: rod bottomed on the floor (gap 0) fires. Count stays 63. He signs it in his amendments table at 12.6.1, before the red run. |
| C3 | 12.6.8 Done reads "green or each failure dispositioned". That clause would let a red test close the step as a deferral. | 12.6.8 Done: 63 green. A red test goes back to the sub-step that owns it, and that sub-step reruns. |
| C4 | The revision's bevel make-route line keeps the passing effects (bending 0.284, runout 0.78 of 0.79). It drops the creep sentence the plan carried. MAT section 2 names creep as one of the two effects that decide. | Creep basis restored from the plan. The `make_alt` machined route stays in params. |
| C5 | 12.6.3 to 12.6.8 carry no "Stage:" field, and 12.6.4 and 12.6.5 carry no "Outputs:" field (D1 form). | Stage and Outputs fields added from the text already in each sub-step. |
| C6 | Purchase line "Dowels Ø4: 6 x 44.5" names a length nobody stocks. | Purchase reads Ø4 x 45. 12.6.2 sets `te_backcap.dowel_*` lengths to stock lengths. |

No scoped work is deferred. Every item that waits sits in a numbered sub-step with a Done clause: fastener lengths and planet-pin fits (12.6.2), hole moves only on a failed box rating (one move, after 12.6.6), shed readings (M6, non-blocking). The excluded classes (M8) do not appear in the plan.

## 2. Done clause

| No | Status | Evidence |
|---|---|---|
| D1 | MET (with C1, C3 to C5) | `step12.6.0_engineer_revision.md` A: objective, inputs, make routes, part list with route and keys, 8 sub-steps, each with Assigned To, stage, Done, outputs, commit. B: recipes rows. C: Steps-row cell. |
| D2 | MET | Revision D: items 1 to 6 and Q3 to Q9 mapped. Q7, Q9 out per open section 4. F18 and the 12.3 pinch-point placeholder are added. |
| D3 | MET (with C2) | `step12.6.0_software_engineer_tests.md` B: 63 tests (at most 80). Every scripted check has a `ctrl_` control. Values are read from keys. Tests key on part ids and release `Id` / `Cache part`. Signature line D is blank until the 12.6.1 red run. Amendments table: 16 applied, 2 modified. Tally by sub-step 2 + 8 + 10 + 14 + 3 + 17 + 8 + 1 = 63. Accepted in revision G (SW-A). |
| D4 | MET | SE review SIGN WITH EDITS, 8 FIX and 4 NOTE. LO review SIGN WITH EDITS, 7 FIX and 2 NOTE. SW problems P1 to P5. Revision G gives one row each: SE 1 to 12 and LO 1 to 9 all ACCEPTED or MODIFIED; conflicts SW-P3 / SE 8 and SW-P5 / SE 1 are ruled side by side; 0 REJECTED. |
| D5 | MET | Revision E: 9 lines covering ownership, the existing hole pattern, the te_ block, the join, the sweep, the hand-back of the 12.4 solids to Sean's probe, the W re-roll and print hours. Section 6 below is the final text. |
| D6 | MET | Revision F: 1 gate item, standalone, plus purchase and outside-operation one-liners. Section 5 below is the final text (C6). |
| D7 | MET | This file. |

## 3. System-versus-one-off

- **System (recurring).** An amended test criterion came from a reviewer's sentence without a fresh derivation against the source stack table (C2). It is the same cause as 12.2 (T3D-2 form not re-derived) and 12.4 (T3D-4 pinned heights). Rule: an amended test that places a part re-derives the position from the source table's rows and names those rows in the Source column.
- **System (recurring).** An equation's label did not match its arithmetic (C1). This is the Loftsman's basis pattern from Steps 2 and 3 again. The value was right and its label was wrong. Two downstream files copied the label.
- **System.** Cutting text to a word cap stripped a basis sentence from a make-route decision (C4). Make-route lines name every effect the source file says decides the route, passing or not.
- **One-off.** M1 had Sean rebuild his ring before anyone checked whether the existing lobe holes fit a box. SE 1 found they fit, and the orchestrator withdrew the rebuild. Lesson for opens: check whether an existing interface serves before moving its ownership.
- **One-off.** The bevel OD carried two bases, 337.15 (addendum m bound) and 336.64 (Gleason tooth). It is settled at 336.64 everywhere.

## 4. Text for `research/quinn/gameplan.md`

### (a) Replacement "Detail 12.6"

```
**Detail 12.6. Top-end detailed design (added 2026-12-10, the human's word; Design Notes 32). Step 0 closed 2026-12-10 (`research/quinn/cr_scratch/step12.6.0_manager_close.md`); production opens on the human's word.**
Human: "create a gameplan step in my gameplan to finish the detailed design. do it like a step 0, where the team will populate the full step."
Step 0 record: `research/quinn/cr_scratch/step12.6.0_manager_open.md` (scope, rulings M1 to M8), `_engineer_plan.md`, `_software_engineer_tests.md` (test plan), `_systems_engineer_review.md`, `_loftsman_review.md`, `_engineer_revision.md`, `_manager_close.md`. Every production prompt carries M8 (excluded classes) from the open.

Tags: MEASURED, DERIVED, DECLARED, ASSUMED. Frame z_F (M3). Sources: HO = `step12.1a_s6_handoff.md`; VAL = `step12.1a_values.yaml`; BC = `step12.1b_engineer_back_cap.md`; MAT = `step12.1b_loftsman_materials.md`; LR6 = `step12.1a_loftsman/bevel_race_r6.json`; PG = `step12.1a_intake/psru_gears.json`; FIND = `step12.5_buildability.md`; LO = `step12.6.0_loftsman_review.md`; SE = `step12.6.0_systems_engineer_review.md`; HR = Design Notes 32 (360 cube; round parts print whole; 300 for non-round).

**Objective.** Turn the 12.1 values into a released top end (back cap lower face to the motor mounts on Sean's drill ring): per-part PartDesign FCStds, STEPs, one top-end assembly joined to Sean's jig with zero overlap and his clearance floor, and shop files in `release/topend/`.

**Inputs.** `step12.1_feasibility.md`; HO; VAL; BC; MAT; LR6; PG; R1 to R15; Design Notes 24, 29, 31, 32; FIND (Findings 7, 11, 12, 18, 22 to 28); motor acceptance file; `step8pd.py`, `step8_assemble.py`; `params.yaml` `ring:`; M1 to M8; LO 1, 3 to 6.

**Make-route decisions.**
- Bevels (OD 336.64) and pinions print in CF-PC: bending ≤ 0.284 of allowable; printed runout term 0.78 inside the 0.79 allowance (DERIVED, MAT 2); tooth creep under the drill weight is a tooth-thickness drop of the same class as the wear drop R9 accepts. Bevels print whole (HR). Printed parts are net shape. The machined route (6061-T6 anodized, 4140 QT pinions) stays as `make_alt`, not ordered.
- Race inserts hardened steel: CF-PC groove 2.77, 6061 1.20 (DERIVED, MAT 3).
- Back cap cup CF-PC (Ø236, round, HR); M6 heat-set inserts for the flange bolts.
- Rod: 8 A/F hex bar, 81.24 (R15). Iris flange hub: hex pocket plus Ø3 cross pin. Sun shaft socket (LO 6, BC): hex 8 A/F from the floor z_F -51.33 to -27.20 (24.13 deep); rod end z_F -49.33 (31.91 - 81.24), floor gap 2.0 (BC, slip joint axially free), engagement 22.13; Ø10.0 clearance from -27.20 to -19.20 (wall 2.40; hex corners Ø9.24).
- Planet pins: ground dowels m6, output Ø20, input Ø16, length 40; journals and length reset in 12.6.2 (SE 12).
- Support box base drawn to Sean's existing `ring.support_box_holes` [[238, ±25], [252, ±25]] Ø6.6 (SE 1). M6 from under the lobe into heat-set inserts in a base pad ±36 (lobe ±40). Values move only if the box rating fails, once, after 12.6.6.
- NEMA 23 keep-out (SE 2). Bridge span r 358.33 (tie_seg_2 bbox 388.33 less 30, MEASURED); motor back r 333.83; G_MIN 10 limits the envelope to r 348.33. Design: motor turned on its axis, lead exit to +z_F; the lead allowance becomes a side box over the rear 20 of the body; rear keep-out 14.0 (DECLARED). Envelope r 347.83, gap 10.5. Bridge stays. NEMA 17: r 340.83, gap 17.5.

**Part list.** Records also carry `rotates` and `mass_kg`. Owner Quinn for all (boxes, shafts, bushings, couplings under M1).

| Part id | Qty | Material | Make route | Size basis | Keys |
|---|---|---|---|---|---|
| te_drill_flange (96T bevel, teeth down) | 1 | CF-PC | print whole (HR) | OD 336.64 DERIVED (LO 2); blank 22.5, z_F -10.50 to 12.00 DERIVED (BC) | te_bevel, te_flange |
| te_iris_bevel (96T, teeth up) | 1 | CF-PC | print whole (HR) | OD 336.64; z_F 15.91 to 38.41 DERIVED (H2) | te_bevel |
| te_iris_flange | 1 | CF-PC | print | disc r ≤ 126, z_F 23.91 to 31.91; hub r ≤ 15, z_F 15.91 to 23.91; pin axis z_F 19.91 DECLARED (BC) | te_bevel.iris_flange_* |
| te_race_v_insert, te_race_arc_insert | 1 + 1 | 52100 / O1, 58 to 62 HRC | outside: turn, harden, grind (contact stress) | r 141.0 to 161.0 x 9.5; r 143.0 to 159.0 x 6.92 DERIVED (MAT 3) | te_race |
| te_race_ball | 74 (+8) | 52100 G25 | bought | Ø12.7 on Ø302 DECLARED (H5) | te_race |
| te_pinion_drill, te_pinion_iris | 3 + 3 | CF-PC | print | 16T m 3.5, OD 65.99, r 137.72 to 177.33 DERIVED (LR6) | te_pinion |
| te_stub_shaft | 6 | ground steel Ø12 | saw (journal wear) | 93.11 DERIVED (BC) | te_pinion.shaft_* |
| te_bushing | 12 (+2) | flanged bronze | bought | 12 x 16 x 10 ASSUMED (VAL) | te_box.bushing_* |
| te_jaw_coupling | 6 | Al / elastomer | bought | D25 x 30, r 220.83 to 250.83 ASSUMED | te_box.coupling_* |
| te_support_box | 3 | CF-PC | print, 79 x 72 x 160.06 | r 178.83 to 257.83, z_F -76 to 84.06 DECLARED (VAL); pad ±36 | te_box; ring.support_box_* status/source |
| te_backcap_cup, _plate, te_ring_spacer_lower, _mid | 1 each | CF-PC | print | BC DECLARED | te_backcap |
| te_psru suns 60T, 20T; planets 20T x 5, 40T x 3; rings 100T x 2 | 12 | CF-PC | print (0.952, MAT 1) | m_t 2.000, β 21.5 DECLARED; tip_r, root_r, hand MEASURED (PG) | te_psru |
| te_spider_in Ø192 x 12, te_spider_out Ø168 x 12 | 1 + 1 | CF-PC | print | DECLARED (BC) | te_psru.spider_* |
| te_sun_shaft | 1 | CF-PC | print (R15) | socket as above DERIVED | te_sun |
| te_planet_pin_in, _out | 5 + 3 | dowel m6 | bought | Ø16 / Ø20 x 40 DECLARED | te_psru.pin_* |
| te_rod | 1 | steel hex 8 A/F | saw 81.24, drill Ø3 | DECLARED (R15) | te_rod |
| washers, retainers, PTFE, shims 0.20 / 0.15 | per BC | bronze, steel, PTFE | bought / cut; shims ground at assembly | BC | te_backcap, te_psru |
| dowels Ø4 barrel, Ø4 ring pin, Ø3 cross | 6, 6, 2 | steel | bought | 44.5 (set to stock 45 in 12.6.2), 12 DERIVED (BC) | te_backcap.dowel_* |
| fasteners M6, M5, M4, M3; 24 M6 inserts | as bom | steel, brass | bought | lengths in 12.6.2 | te_fast |
| NEMA 23, NEMA 17 | 3 + 3 | | on hand / found | R5 76 / 48 DECLARED | te_box.n23_*, n17_* |

**Sub-steps.** Test plan specification: `research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md` section B, with its amendments table and the TE-M7 amendment of the Step 0 close (C2). Each sub-step commits and pushes.

**12.6.1 Test plan and suite, red first.** Assigned To: The Software Engineer. Stage: params keys. Work: apply the TE-M7 amendment (rod lower end = `te_sun.socket_floor` + `te_sun.floor_gap` within 0.01; overlap ≥ `te_sun.engagement` - 0.01; control: rod bottomed on the floor fires) and sign it in the amendments table; then write the suite. Done: `tests/test_topend.py` collects 63 TE tests and their `ctrl_` functions; all red for their stated reason except TE-P4 (invariant); every `ctrl_` fires; signature filled. Outputs: `tests/test_topend.py`, `tests/probes/probe_topend.py`, `tests/probes/probe_topend_clash.py`, `tests/probes/make_topend_controls.py`, `results/topend/red_run.log`.

**12.6.2 Params keys, F11 sizes, ratings.** Assigned To: The Engineer. Stage: params keys. One appended te_ block (M2). F11 keys: bevel blank 22.5; pinion 39.61 x 65.99; inserts 20 x 9.5, 16 x 6.92; dowels 44.5 and 12, each set to a stock length with the hole depth to match; PSRU rings 2; allowance 0, machining allowance on `make_alt` only. Also: pinion torque feature, coupling bores, fastener lengths, planet dowels, motor keep-outs, `te_sun.floor_gap` 2.0 (DECLARED, BC), `te_sun.engagement` 22.13 (DERIVED), `te_join.ring_underside_zF`, `te_join.min_gap_moving` with basis (first case back cap r 118 to link_socket top r 125, 7.0), te_bevel.backlash 0.30 and K 0 (LO 1). `ring.support_box_*` keep values; status DERIVED, source te_box keys. Ratings: iris hex pocket 10.62 N m (R15); cup ring-pin bearing; flange-insert pull-out; box bushing seats 110.2 N (HO (A)) and 311 N (MAT); box-base inserts. A failing part is redesigned here. Done: `-m s2` green: TE-P1 to TE-P7, TE-R1, TE-H1; `build_parts/te_keys.py` holds `DERIVED` and `SOURCES`. Outputs: `params.yaml`, `research/quinn/cr_scratch/step12.6.2_params.md`, `build_parts/te_keys.py`, `results/topend/ratings.json`.

**12.6.3 Geometry definition and cross-review.** Assigned To: The Loftsman (definition), The Topologist (cross-review). Stage: geometry definition and cross-review. Before any build:
- Straight bevel 16/96 per LO 1: all cones through the apex (z_F -32.00 / +59.91); Tredgold heel involute on Z_v 16.221 / 583.945, x ±0.447; s_P 6.637, s_G 4.359 less backlash / 2; pinion sections wrapped on back and front cones; ruled-loft tooth-space tool extended past the ends; seam on a tooth centre line; one fused tool, one cut (LLM-PLM 2.5, 2.6).
- PSRU per LO 3: m_t 2.000, β 21.5, m_n 1.86084, α_n 20, x 0, member values from PG; segment twist ≤ 2 acos(1 − 0.005 / r_tip); planet phase rule; source STEP parity on count, tip_r, root_r, hand.
- Race: V 90 (apex z_F 4.5), arc R 6.40 (centre z_F 13.43), revolved in the recesses; te_race.web_min from the root cone (2.03, LO 8).
- Back cap per LO 4: profiles from `back_cap_section.json`; holes, ring pins, barrel dowels as listed there.
Done: `-m s3` green: TE-G1 to TE-G8, TE-G10 (pure python, `build_parts/te_geometry.py`, `results/topend/geometry_samples.json`); TE-G9 Topologist SIGN. Outputs: `research/quinn/cr_scratch/step12.6.3_loftsman_geometry.md`, `build_parts/te_geometry.py`, `results/topend/geometry_samples.json`, `research/quinn/cr_scratch/step12.6.3_topologist_crossreview.md`.

**12.6.4 Exploratory build.** Assigned To: The Engineer; The Designer (completeness, image-capable). Stage: exploratory build with the Designer completeness pass. One `build_parts/pd_te_<part>.py` per part on `step8pd.PartBuild`; one Body per instance in `parts_cache/topend/<part>.FCStd`; `<part>.json` with `moves: true`, `rotates`, `frame: "z_F"`, `make`, `print_round`, `features`, `mass_kg`, volume, bbox. Bought parts that occupy space get solids. Proxies (`material: none`): `te_motor_envelope` (bodies, keep-outs, NEMA 23 lead box), `te_fastener_heads`. Internal sweep: every pair ≤ 0.01 mm3; fits line-to-line; gears at backlash. Done: `-m s4` green: TE-H2, TE-H3, TE-B1 to TE-B8, TE-B12, TE-B13, TE-B15; TE-B14 Designer PASS. Outputs: `build_parts/pd_te_*.py`, `parts_cache/topend/*.FCStd` and `*.json`, `results/probes/topend_fcstd.json`, `results/probes/topend.json`, `output/topend/renders/`, `research/quinn/cr_scratch/step12.6.4_designer_completeness.md`.

**12.6.5 Production build, STEP, preflight.** Assigned To: The Engineer. Stage: production build; STEP export and preflight. Fits, counterbores, chamfers, insert bores; STEP per FCStd in `output/topend/`; preflight (LLM-PLM 5.2.1). Done: `-m s5` green: TE-B9 to TE-B11; `-m s4` rerun. Outputs: `parts_cache/topend/*.FCStd` (production), `output/topend/*.step`, refreshed probe JSON.

**12.6.6 Assembly join and clash sweep.** Assigned To: The Engineer. Stage: assembly join and clash sweep. `build_parts/te_assemble.py` writes `output/topend/topend_assembly.FCStd` (App::Link, LinkTransform False), its STEP and `results/topend/assembly_ledger.json`. Join: pure translation, x_jig = x_F, y_jig = y_F; z_jig = drill_ring z min + 88 + z_F (1832.4 against Sean N5 1832.41); pose dz from Sean's ledger incl. park_dz 5.16. `output/topend/jig_with_topend.FCStd` links Sean's assembly when it exists, else his FCStds and STEPs. `probe_topend_clash.py`: `Part.common` between every top-end instance (proxies; `rotates` parts as revolved envelopes) and every Sean instance at 5 poses, bbox skip only. Fixed Sean parts: overlap ≤ 0.01 mm3, gap ≥ G_MIN imported with its exceptions, sampled between poses at 5 mm (8.6.5 rule). Ring-borne Sean parts: gap ≥ `te_join.min_gap_moving`. Done: `-m s6` green: TE-A1 to TE-A5, TE-M1 to TE-M7, TE-K1 to TE-K5. Outputs: `build_parts/te_assemble.py`, `output/topend/topend_assembly.FCStd`, `output/topend/topend_assembly.step`, `output/topend/jig_with_topend.FCStd`, `results/topend/assembly_ledger.json`, `results/topend/clash.json`.

**12.6.7 Release.** Assigned To: The Engineer; The Designer (Wave 2, image-capable). Stage: release. `release/topend/`: bom, cut_list, print_list (hours summed by script), drilling_templates, basement_hours (operations, outside included), assembly_order, renders. Tables carry `Id` and `Cache part`. Order onto the ring: boxes, drill pinions and shafts; flange, race and iris bevel lowered as one (Ø236 through bore Ø260); iris pinions radially; rod and iris flange; couplings and motors. Pinch-point operating rule in assembly_order. Done: `-m s7` green: TE-L1 to TE-L7; TE-L8 Designer PASS. Outputs: `release/topend/*.md`, `results/topend/print_time.json`, `output/topend/renders/`, Designer Wave 2 file.

**12.6.8 Check run and close.** Assigned To: The Software Engineer (signs); The Manager. Stage: check run and close. Done: three probes rerun, full `python -m pytest tests/test_topend.py`: 63 green; a red test returns to the sub-step that owns it and that sub-step reruns; every `ctrl_` fires; `step12.6.8_check_results.md` signed; `step12.6_manager_close.md`. Outputs: `research/quinn/cr_scratch/step12.6.8_check_results.md`, `research/quinn/cr_scratch/step12.6_manager_close.md`.
```

### (b) Steps-row 12.6 cells (Description | Assigned To | Status)

```
| 12.6 | Detailed design of Quinn's drill top end to a shop release in eight sub-steps: test plan red first; te_ keys, F11 sizes and ratings, support boxes on Sean's existing ring holes; bevel, PSRU, race and back-cap geometry with cross-review; PartDesign builds with STEP and preflight; top-end assembly joined to Sean's jig, swept for overlap and his clearance floor; release in release/topend/; check run and close. See detail 12.6. | The Software Engineer (test plan, signs), The Engineer (params, builds, release), The Loftsman and The Topologist (geometry), The Designer (completeness and Wave 2, image-capable), The Manager (close) | Step 0 closed 2026-12-10; production 12.6.1 opens on the human's word |
```

### (c) Context Recipes rows (replace the 12.6 "all agents" row)

```
| 12.6.1 | The Software Engineer | research/quinn/cr_scratch/step12.6.0_manager_close.md (C2), research/quinn/cr_scratch/step12.6.0_engineer_revision.md, research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md, method/tdd_method.md, tests/test_step8_fcstd_parity.py, tests/test_step8_assembly_fcstd.py, tests/probes/probe_step8_fcstd.py, tests/probes/probe_step8_assembly.py, tests/probes/probe_step8_sweep.py, release/release_check.py |
| 12.6.2 | The Engineer | Detail 12.6, params.yaml, research/quinn/cr_scratch/step12.1a_values.yaml, research/quinn/cr_scratch/step12.1a_s6_handoff.md, research/quinn/cr_scratch/step12.1b_engineer_back_cap.md, research/quinn/cr_scratch/step12.1b_loftsman_materials.md, research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json, research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json, research/quinn/cr_scratch/step12.1a_orch_rulings.md (R15), docs/sketches/proposed_params.yaml (`pinion:`), parts_cache/step8/drill_ring.json, parts_cache/step8/tie_segment.json, parts_cache/step8/link_socket.json, tests/test_topend.py |
| 12.6.3 | The Loftsman, The Topologist | research/quinn/cr_scratch/step12.6.0_loftsman_review.md, research/quinn/cr_scratch/step12.1a_loftsman_gears_race_r6.md, research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json, research/quinn/cr_scratch/step12.1a_intake/psru_gears.json, research/quinn/cr_scratch/step12.1a_intake/psru_interference.json, research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json, research/quinn/cr_scratch/step12.1a_topologist_crossreview.md, supplements/llm_plm_cad.md 2.4 to 2.6, params.yaml te_ |
| 12.6.4 | The Engineer | Detail 12.6, build_parts/step8pd.py, build_parts/common.py, build_parts/te_geometry.py, research/quinn/cr_scratch/step12.6.3_loftsman_geometry.md, research/quinn/cr_scratch/step12.6.3_topologist_crossreview.md, params.yaml te_, research/sean/cr_scratch/step8.75_engineer_pilot.md, tests/test_topend.py |
| 12.6.4 | The Designer | Detail 12.6 part list, parts_cache/topend/*.json, output/topend/renders/, supplements/llm_plm_cad.md 7.6 |
| 12.6.5 | The Engineer | as 12.6.4, plus research/quinn/cr_scratch/step12.6.4_designer_completeness.md |
| 12.6.6 | The Engineer | build_parts/step8_assemble.py, build_parts/step8col.py, tests/probes/probe_step8_sweep.py, parts_cache/step8/*.json, parts_cache/step8/*.FCStd, output/step8/*.step, parts_cache/topend/*.json, tests/test_topend.py |
| 12.6.7 | The Engineer | release/bom.md, release/cut_list.md, release/print_list.md, release/drilling_templates.md, release/basement_hours.md, release/assembly_order.md, release/gen_release.py, results/topend/clash.json |
| 12.6.7 | The Designer | release/topend/, output/topend/renders/ |
| 12.6.8 | The Software Engineer, The Manager | tests/test_topend.py, results/topend/, all 12.6 outputs, research/quinn/accumulator.md (Manager) |
```

## 5. Gate items for the human

**G1. Who designs the motor support boxes on the drill ring.** The drill ring has three lobes, at 90, 210 and 330 deg. Each lobe gets one box. A box holds a drill motor (NEMA 23) and an iris motor (NEMA 17), and carries their short pinion shafts in bronze bushings with the jaw couplings between motor and shaft. Each box bolts to the 4 holes already in its lobe of Sean's ring. Sean's ring does not change under either option.
- A: Quinn's step 12.6 designs the boxes, shafts, bushings and couplings now, sized to the gears and motors it designs. They are swept for clashes against Sean's jig and released with the rest of the top end.
- B: they stay in Sean's drive step, which is not yet scheduled. The top end releases with no motor mounts until he draws them.

Recommendation: A.

**Purchases and outside operations:**
- 82 balls 12.7 mm, 52100 G25 (74 plus 8 spares).
- 2 race insert rings (V r 141 to 161 x 9.5; arc r 143 to 159 x 6.92): outside turn, harden 58 to 62 HRC, grind.
- 8 ground dowel pins m6: 5 x Ø16 x 40, 3 x Ø20 x 40.
- Ground rod Ø12, 700 mm; hex bar 8 A/F, 100 mm.
- 14 flanged bronze bushings ID 12; 2 sun bushings; bronze thrust washers per the back cap stack.
- 6 jaw couplings D25 x 30 (3 x 12-8, 3 x 12-5).
- Dowel pins: 6 x Ø4 x 45, 6 x Ø4 x 12, 2 x Ø3 cross pins.
- PTFE sheet 2 mm; shim stock 0.05 to 0.20.
- M6, M5, M4, M3 screws; 24 M6 heat-set inserts.
- NEMA 23 x 2 and NEMA 17 x 3 (1 NEMA 23 in hand).
- Print hours: totalled in `release/topend/print_list.md` at 12.6.7 (PSRU about 66 h), separate from Sean's 300 h.

## 6. Note to Sean (top of `research/sean/gameplan.md`)

```
Notes from Quinn, Step 12.6.0 close (2026-12-10):
1. Quinn's 12.6 owns the support boxes, stub shafts, bushings, couplings and motor plates (pending Quinn's gate). Retire DN 60 (d) D2 and handoff (A) "Sean draws".
2. The boxes bolt to your existing lobe holes [[238, ±25], [252, ±25]] Ø6.6. R34 to R45 stand; no drill_ring rebuild unless 12.6.6 moves them, then once.
3. 12.6.2 edits only status and source of `ring.support_box_holes` and `_hole_d`; your preflight slice stays valid.
4. Top-end keys: te_ block at the end of params.yaml. Do not edit.
5. Top-end parts: `parts_cache/topend/`, `output/topend/`, z_F, `moves: true`; join at ring underside + 88, pure translation, your pose dz.
6. `output/topend/jig_with_topend.FCStd` links your assembly unedited; a link in `jig_assembly.FCStd` is your call.
7. The top-end sweep fails on overlap and on gaps under your G_MIN to fixed parts, at and between poses (`results/topend/clash.json`). Bridges tie_seg_2, 5, 8 stay: NEMA 23 envelope r 347.83, 10.5 inside the span. hood_23c is dropped; no stop sleeve proxy.
8. `probe_step8_sweep.py` moves Quinn's 12.4 solids (hood_23c, motor23_x, motor17_x, `jig3d_start.step`); from 12.6.6 use `output/topend/topend_assembly.step`. Re-roll W (F18) from each `parts_cache/topend/<part>.json` `mass_kg`.
9. Top-end print hours are separate from your 300 h.
```
