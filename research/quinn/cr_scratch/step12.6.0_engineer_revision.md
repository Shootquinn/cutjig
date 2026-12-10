# Step 12.6.0 Engineer revision: top-end detailed design (The Engineer, 2026-12-10)

Tags: MEASURED, DERIVED, DECLARED, ASSUMED. Frame z_F (M3). Sources: HO = `step12.1a_s6_handoff.md`; VAL = `step12.1a_values.yaml`; BC = `step12.1b_engineer_back_cap.md`; MAT = `step12.1b_loftsman_materials.md`; LR6 = `step12.1a_loftsman/bevel_race_r6.json`; PG = `step12.1a_intake/psru_gears.json`; FIND = `step12.5_buildability.md`; LO = `step12.6.0_loftsman_review.md`; SE = `step12.6.0_systems_engineer_review.md`; HR = Design Notes 32 (360 cube; round parts print whole; 300 for non-round).

## A. Detail 12.6 replacement text

**Objective.** Turn the 12.1 values into a released top end (back cap lower face to the motor mounts on Sean's drill ring): per-part PartDesign FCStds, STEPs, one top-end assembly joined to Sean's jig with zero overlap and his clearance floor, and shop files in `release/topend/`.

**Inputs.** `step12.1_feasibility.md`; HO; VAL; BC; MAT; LR6; PG; R1 to R15; Design Notes 24, 29, 31, 32; FIND (Findings 7, 11, 12, 18, 22 to 28); motor acceptance file; `step8pd.py`, `step8_assemble.py`; `params.yaml` `ring:`; M1 to M8; LO 1, 3 to 6.

**Make-route decisions.**
- Bevels (OD 336.64) and pinions print in CF-PC: bending ≤ 0.284 of allowable, printed runout 0.78 inside the 0.79 allowance (DERIVED, MAT). Bevels print whole (HR). Printed parts are net shape. The machined route (6061-T6 anodized, 4140 QT pinions) stays as `make_alt`, not ordered.
- Race inserts hardened steel: CF-PC groove 2.77, 6061 1.20 (DERIVED, MAT 3).
- Back cap cup CF-PC (Ø236, round, HR); M6 heat-set inserts for the flange bolts.
- Rod: 8 A/F hex bar. Iris flange hub: hex pocket plus Ø3 cross pin. Sun shaft socket per LO 6: hex from z_F -51.33 to -27.20 (22.13 engagement), Ø10.0 clearance to -19.20 (wall 2.40).
- Planet pins: ground dowels m6, output Ø20, input Ø16, length 40; journals and length reset in 12.6.2 (SE 12).
- Support box base drawn to Sean's existing `ring.support_box_holes` [[238, ±25], [252, ±25]] Ø6.6 (SE 1). M6 from under the lobe into heat-set inserts in a base pad ±36 (lobe ±40). Values move only if the box rating fails, once, after 12.6.6.
- NEMA 23 keep-out (SE 2). Bridge span r 358.33 (tie_seg_2 bbox 388.33 less 30, MEASURED); motor back r 333.83; G_MIN 10 limits the envelope to r 348.33. A 35 rear keep-out overlaps by 10.5. Moving the motor 20.5 inboard cuts the bushing span 42 to 21.5: rejected. Design: motor turned on its axis, lead exit to +z_F; the 35 lead allowance becomes a side box over the rear 20 of the body; rear keep-out 14.0 (DECLARED). Envelope r 347.83, gap 10.5 at every pose. Bridge stays. NEMA 17: r 340.83, gap 17.5.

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
| dowels Ø4 barrel, Ø4 ring pin, Ø3 cross | 6, 6, 2 | steel | bought | 44.5, 12 DERIVED (BC) | te_backcap.dowel_* |
| fasteners M6, M5, M4, M3; 24 M6 inserts | as F | steel, brass | bought | lengths in 12.6.2 | te_fast |
| NEMA 23, NEMA 17 | 3 + 3 | | on hand / found | R5 76 / 48 DECLARED | te_box.n23_*, n17_* |

**Sub-steps.** Test plan specification: `research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md` section B, amended per section G of this file. Each sub-step commits and pushes.

**12.6.1 Test plan and suite, red first.** The Software Engineer. Stage: params keys. Done: `tests/test_topend.py` collects 63 TE tests and their `ctrl_` functions; all red for their stated reason except TE-P4 (invariant); every `ctrl_` fires; signature filled. Outputs: `tests/test_topend.py`, `tests/probes/probe_topend.py`, `probe_topend_clash.py`, `make_topend_controls.py`, `results/topend/red_run.log`.

**12.6.2 Params keys, F11 sizes, ratings.** The Engineer. Stage: params keys. One appended te_ block (M2). F11 keys: bevel blank 22.5; pinion 39.61 x 65.99; inserts 20 x 9.5, 16 x 6.92; dowels 44.5, 12; PSRU rings 2; allowance 0, machining allowance on `make_alt` only. Also: pinion torque feature, coupling bores, fastener lengths, planet dowels, motor keep-outs, `te_join.ring_underside_zF`, `te_join.min_gap_moving` with basis (first case back cap r 118 to link_socket top r 125, 7.0), te_bevel.backlash 0.30 and K 0 (LO 1). `ring.support_box_*` keep values; status DERIVED, source te_box keys. Ratings: iris hex pocket 10.62 N m (R15); cup ring-pin bearing; flange-insert pull-out; box bushing seats 110.2 N (HO (A)) and 311 N (MAT); box-base inserts. A failing part is redesigned here. Done: `-m s2` green: TE-P1 to TE-P7, TE-R1, TE-H1; `build_parts/te_keys.py` holds `DERIVED` and `SOURCES`. Outputs: `params.yaml`, `step12.6.2_params.md`, `results/topend/ratings.json`.

**12.6.3 Geometry definition and cross-review.** The Loftsman (definition), The Topologist (cross-review). Before any build:
- Straight bevel 16/96 per LO 1: all cones through the apex (z_F -32.00 / +59.91); Tredgold heel involute on Z_v 16.221 / 583.945, x ±0.447; s_P 6.637, s_G 4.359 less backlash / 2; pinion sections wrapped on back and front cones; ruled-loft tooth-space tool extended past the ends; seam on a tooth centre line; one fused tool, one cut (LLM-PLM 2.5, 2.6).
- PSRU per LO 3: m_t 2.000, β 21.5, m_n 1.86084, α_n 20, x 0, member values from PG; segment twist ≤ 2 acos(1 − 0.005 / r_tip); planet phase rule; source STEP parity on count, tip_r, root_r, hand.
- Race: V 90 (apex z_F 4.5), arc R 6.40 (centre z_F 13.43), revolved in the recesses; te_race.web_min from the root cone (2.03, LO 8).
- Back cap per LO 4: profiles from `back_cap_section.json`; holes, ring pins, barrel dowels as listed there.
Done: `-m s3` green: TE-G1 to TE-G8, TE-G10 (pure python, `build_parts/te_geometry.py`, `results/topend/geometry_samples.json`); TE-G9 Topologist SIGN. Outputs: `step12.6.3_loftsman_geometry.md`, `te_geometry.py`, `step12.6.3_topologist_crossreview.md`.

**12.6.4 Exploratory build.** The Engineer; The Designer (completeness, image-capable). One `build_parts/pd_te_<part>.py` per part on `step8pd.PartBuild`; one Body per instance in `parts_cache/topend/<part>.FCStd`; `<part>.json` with `moves: true`, `rotates`, `frame: "z_F"`, `make`, `print_round`, `features`, `mass_kg`, volume, bbox. Bought parts that occupy space get solids. Proxies (`material: none`): `te_motor_envelope` (bodies, keep-outs, NEMA 23 lead box), `te_fastener_heads`. Internal sweep: every pair ≤ 0.01 mm3; fits line-to-line; gears at backlash. Done: `-m s4` green: TE-H2, TE-H3, TE-B1 to TE-B8, TE-B12, TE-B13, TE-B15; TE-B14 Designer PASS.

**12.6.5 Production build, STEP, preflight.** The Engineer. Fits, counterbores, chamfers, insert bores; STEP per FCStd in `output/topend/`; preflight (LLM-PLM 5.2.1). Done: `-m s5` green: TE-B9 to TE-B11; `-m s4` rerun.

**12.6.6 Assembly join and clash sweep.** The Engineer. `build_parts/te_assemble.py` writes `output/topend/topend_assembly.FCStd` (App::Link, LinkTransform False), its STEP and `results/topend/assembly_ledger.json`. Join: pure translation, x_jig = x_F, y_jig = y_F; z_jig = drill_ring z min + 88 + z_F (1832.4 against Sean N5 1832.41); pose dz from Sean's ledger incl. park_dz 5.16. `jig_with_topend.FCStd` links Sean's assembly when it exists, else his FCStds and STEPs. `probe_topend_clash.py`: `Part.common` between every top-end instance (proxies; `rotates` parts as revolved envelopes) and every Sean instance at 5 poses, bbox skip only. Fixed Sean parts: overlap ≤ 0.01 mm3, gap ≥ G_MIN imported with its exceptions, sampled between poses at 5 mm (8.6.5 rule). Ring-borne Sean parts: gap ≥ `te_join.min_gap_moving`. Done: `-m s6` green: TE-A1 to TE-A5, TE-M1 to TE-M7, TE-K1 to TE-K5.

**12.6.7 Release.** The Engineer; The Designer (Wave 2, image-capable). `release/topend/`: bom, cut_list, print_list (hours summed by script), drilling_templates, basement_hours (operations, outside included), assembly_order, renders. Tables carry `Id` and `Cache part`. Order onto the ring: boxes, drill pinions and shafts; flange, race and iris bevel lowered as one (Ø236 through bore Ø260); iris pinions radially; rod and iris flange; couplings and motors. Pinch-point operating rule in assembly_order. Done: `-m s7` green: TE-L1 to TE-L7; TE-L8 Designer PASS.

**12.6.8 Check run and close.** The Software Engineer (signs); The Manager. Done: three probes rerun, full `pytest tests/test_topend.py` green or each failure dispositioned; every `ctrl_` fires; `step12.6.8_check_results.md` signed; `step12.6_manager_close.md`.

## B. Context Recipes rows

| Step | Agent | Files / Excerpts |
|---|---|---|
| 12.6.1 | The Software Engineer | research/quinn/cr_scratch/step12.6.0_engineer_revision.md, research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md, method/tdd_method.md, tests/test_step8_fcstd_parity.py, tests/test_step8_assembly_fcstd.py, tests/probes/probe_step8_fcstd.py, tests/probes/probe_step8_sweep.py, release/release_check.py |
| 12.6.2 | The Engineer | params.yaml, research/quinn/cr_scratch/step12.1a_values.yaml, research/quinn/cr_scratch/step12.1a_s6_handoff.md, research/quinn/cr_scratch/step12.1b_engineer_back_cap.md, research/quinn/cr_scratch/step12.1b_loftsman_materials.md, research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json, research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json, docs/sketches/proposed_params.yaml (`pinion:`), parts_cache/step8/drill_ring.json, parts_cache/step8/tie_segment.json, parts_cache/step8/link_socket.json |
| 12.6.3 | The Loftsman, The Topologist | research/quinn/cr_scratch/step12.6.0_loftsman_review.md, research/quinn/cr_scratch/step12.1a_loftsman_gears_race_r6.md, research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json, research/quinn/cr_scratch/step12.1a_intake/psru_gears.json, research/quinn/cr_scratch/step12.1a_intake/psru_interference.json, research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json, research/quinn/cr_scratch/step12.1a_topologist_crossreview.md, supplements/llm_plm_cad.md 2.4 to 2.6, params.yaml te_ |
| 12.6.4 | The Engineer | build_parts/step8pd.py, build_parts/common.py, build_parts/te_geometry.py, research/quinn/cr_scratch/step12.6.3 files, params.yaml te_, research/sean/cr_scratch/step8.75_engineer_pilot.md |
| 12.6.4 | The Designer | output/topend/renders/, supplements/llm_plm_cad.md 7.6, section A part list |
| 12.6.5 | The Engineer | as 12.6.4, plus step12.6.4_designer_completeness.md |
| 12.6.6 | The Engineer | build_parts/step8_assemble.py, build_parts/step8col.py, tests/probes/probe_step8_sweep.py, parts_cache/step8/*.json, parts_cache/step8/*.FCStd, output/step8/*.step |
| 12.6.7 | The Engineer | release/bom.md, release/cut_list.md, release/print_list.md, release/drilling_templates.md, release/basement_hours.md, release/assembly_order.md, release/gen_release.py |
| 12.6.7 | The Designer | release/topend/, output/topend/renders/ |
| 12.6.8 | The Software Engineer, The Manager | tests/test_topend.py, results/topend/, all 12.6 outputs |

## C. Steps-row cell (12.6)

Description: "Detailed design of Quinn's drill top end to a shop release in eight sub-steps: test plan red first; te_ keys, F11 sizes and ratings, support boxes on Sean's existing ring holes; bevel, PSRU, race and back-cap geometry with cross-review; PartDesign builds with STEP and preflight; top-end assembly joined to Sean's jig, swept for overlap and his clearance floor; release in release/topend/; check run and close. See detail 12.6."
Assigned To: "The Software Engineer (test plan, signs), The Engineer (params, builds, release), The Loftsman and The Topologist (geometry), The Designer (completeness and Wave 2, image-capable), The Manager (close)".

## D. Coverage

| Input item | Closed by |
|---|---|
| Item 1 (Q3 to Q9) | rows below |
| Item 2, 12.1 basis, R14 | 12.6.2 keys; scope ends at the spider face |
| Item 3, LLM-PLM pattern | 12.6.4, 12.6.5 |
| Item 4, Sean interfaces | 12.6.2, 12.6.6 |
| Item 5, release format | 12.6.7 |
| Item 6, shed findings | in, non-blocking (M6) |
| Q3 / F7 ring holes | 12.6.2 (existing pattern) |
| Q4 / F11, F22 | 12.6.2, the step |
| Q5 / F12, F24 | 12.6.7 (M4) |
| Q6 / F23 | make-route decisions; lathe items 0 |
| Q7 / F25, Q9 / F28 | out, section 4 |
| Q8 / F27 | 12.6.2 keep-outs, 12.6.6 sweep |
| F18 weight W | `mass_kg` (12.6.4); note line 8 |
| Mesh pinch points (12.3) | 12.6.7 operating rule |

## E. Note to Sean

1. Quinn's 12.6 owns the support boxes, stub shafts, bushings, couplings and motor plates (pending Quinn's gate). Retire DN 60 (d) D2 and handoff (A) "Sean draws".
2. The boxes bolt to your existing lobe holes [[238, ±25], [252, ±25]] Ø6.6. R34 to R45 stand; no drill_ring rebuild unless 12.6.6 moves them, then once.
3. 12.6.2 edits only status and source of `ring.support_box_holes` and `_hole_d`; your preflight slice stays valid.
4. Top-end keys: te_ block at the end of params.yaml. Do not edit.
5. Top-end parts: `parts_cache/topend/`, `output/topend/`, z_F, `moves: true`; join at ring underside + 88, pure translation, your pose dz.
6. `output/topend/jig_with_topend.FCStd` links your assembly unedited; a link in `jig_assembly.FCStd` is your call.
7. The top-end sweep fails on overlap and on gaps under your G_MIN to fixed parts, at and between poses (`results/topend/clash.json`). Bridges tie_seg_2, 5, 8 stay: NEMA 23 envelope r 347.83, 10.5 inside the span. hood_23c is dropped; no stop sleeve proxy.
8. `probe_step8_sweep.py` moves Quinn's 12.4 solids (hood_23c, motor23_x, motor17_x, `jig3d_start.step`); from 12.6.6 use `output/topend/topend_assembly.step`. Re-roll W (F18) from each `parts_cache/topend/<part>.json` `mass_kg`.
9. Top-end print hours are separate from your 300 h.

## F. Gate items and purchases

**G1. Who designs the motor support boxes on the drill ring.** Three boxes, one per ring lobe (90 / 210 / 330 deg). Each carries a drill motor (NEMA 23), an iris motor (NEMA 17), their stub shafts, bronze bushings and jaw couplings, and bolts to the 4 holes already in that lobe of Sean's ring. His ring does not change either way.
- A: Quinn's step designs boxes, shafts, bushings and couplings now, to the gears and motors it designs.
- B: they stay in Sean's unscheduled drive step; the top end has no motor mounts until he draws them.

Recommendation: A.

**Purchases and outside operations:**
- 82 balls 12.7 mm, 52100 G25.
- 2 race insert rings (V r 141 to 161 x 9.5; arc r 143 to 159 x 6.92): outside turn, harden 58 to 62 HRC, grind.
- 8 ground dowels m6: 5 x Ø16 x 40, 3 x Ø20 x 40.
- Ground rod Ø12, 700 mm; hex bar 8 A/F, 100 mm.
- 14 flanged bronze bushings ID 12; 2 sun bushings; bronze thrust washers per BC.
- 6 jaw couplings D25 x 30 (3 x 12-8, 3 x 12-5).
- Dowels Ø4: 6 x 44.5, 6 x 12; Ø3 x 2.
- PTFE sheet 2 mm; shim stock 0.05 to 0.20.
- M6, M5, M4, M3 screws; 24 M6 heat-set inserts.
- CF-PC filament: total in 12.6.7; PSRU about 66 h (DERIVED, FIND).
- NEMA 23 x 2 and NEMA 17 x 3 (find; 1 NEMA 23 in hand).

## G. Disposition

SW = Software Engineer tests file; SE = Systems Engineer; LO = Loftsman.

| ID | Finding | Disposition |
|---|---|---|
| SW-A | Sub-step test lines 12.6.1 to 12.6.8 | ACCEPTED, folded into A; "TE-H3 closes red pending Sean" dropped (SE 1) |
| SW-P1 | Zero-tolerance sweep is noise | ACCEPTED: 0.01 mm3 |
| SW-P2 | No pair rule | ACCEPTED: all pairs, bbox skip only |
| SW-P3 / SE 8 | SW adds `te_stop_sleeve_env`; SE deletes the input | SE 8 ACCEPTED; SW-P3 superseded; TE-K5 drops it |
| SW-P4 / SE 7 | Sean's sweep carries 12.4 solids; note lines | ACCEPTED: note lines 1, 8 |
| SW-P5 / SE 1 | TE-H3 red pending rebuild / draw to existing holes | SE 1 ACCEPTED (orchestrator); TE-H3 green at 12.6.4 |
| SE 2 | NEMA 23 keep-out overlaps bridge 10.5 | MODIFIED: motor turned, side lead box, rear 14.0, gap 10.5; bridge stays |
| SE 3 | No clearance floor | ACCEPTED: G_MIN fixed; `min_gap_moving` ring-borne |
| SE 4 | Rotating parts at one angle | ACCEPTED: revolved envelope |
| SE 5 | hood_23c, pinch guard | ACCEPTED |
| SE 6 | TE-P3, TE-P4 fire on Sean's edits | ACCEPTED, test change |
| SE 9 | Join statement, park_dz | ACCEPTED |
| SE 10 | `Cache part`, basement_hours.md | ACCEPTED |
| SE 11 | Assembly order onto ring | ACCEPTED |
| SE 12 | Planet pins as dowels | MODIFIED: one diameter each, Ø16 / Ø20 x 40 |
| LO 1 | Bevel tooth definition | ACCEPTED |
| LO 2 / TE-B13 | OD 336.64 vs 337.15 | ACCEPTED (orchestrator): 336.64 everywhere |
| LO 3 / plan parity | Quarter-turn rule; volume parity | ACCEPTED: twist rule, tooth-form parity |
| LO 4 | Back cap geometry | ACCEPTED |
| LO 5 | Iris flange hub boss | ACCEPTED |
| LO 6 | Sun shaft socket | ACCEPTED |
| LO 7 | TE-B15; TE-G4, G6, G7, G8 | ACCEPTED, test change |
| LO 8 | Race web 2.03 | ACCEPTED: web_min key |
| LO 9 | F11 bases; allowance 0 | ACCEPTED |

**Test changes for the Software Engineer:**
- TE-P3: one contiguous te_ block. TE-P4: over `quinn:` commits since BASE_SHA, only the two `ring.support_box_*` keys change outside te_.
- TE-H1: values equal the existing pattern and 6.6; status DERIVED; source te_box. TE-H3: green at 12.6.4.
- TE-B3: `rotates`, `mass_kg`. TE-B13: passing control Ø336.64 from te_bevel.od.
- TE-B15 (new, 12.6.4): samples within 0.01 of the built tooth face; controls planar pinion section (0.36), one-segment sun (0.27). Count 63.
- TE-G4 reads K, backlash; TE-G6 β DECLARED; TE-G7 from m_t plus source parity (count, tip_r, root_r, hand); TE-G8 chord gap; TE-G10 reads web_min.
- TE-K1 counts revolved envelopes; TE-K2, K3 add the G_MIN and `min_gap_moving` floors; TE-K5 adds the NEMA 23 lead box, drops te_stop_sleeve_env.
- TE-L1: `Id`, `Cache part`; basement_hours.md. TE-M7: te_sun.socket_floor.

Word count: 3072 (whole file); section A 1617
