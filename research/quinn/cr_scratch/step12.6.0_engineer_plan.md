# Step 12.6.0 Engineer plan: top-end detailed design (The Engineer, 2026-12-10)

Tags: MEASURED, DERIVED, DECLARED, ASSUMED. Frame z_F (M3). Short sources: HO = `step12.1a_s6_handoff.md`; VAL = `step12.1a_values.yaml`; BC = `step12.1b_engineer_back_cap.md`; MAT = `step12.1b_loftsman_materials.md`; LR6 = `step12.1a_loftsman/bevel_race_r6.json`; FIND = `step12.5_buildability.md`; HR = human ruling 2026-12-10, Design Notes 32 (printer 360 cube; round parts print whole; 300 envelope for non-round parts only).

## A. Detail 12.6 replacement text

**Objective.** Turn the 12.1 values into a released top end (back cap lower face to the motor mounts on Sean's drill ring) as per-part PartDesign FCStds, STEPs, one top-end assembly that joins Sean's jig with zero solid overlap, and shop files in `release/topend/`.

**Inputs.** `research/quinn/step12.1_feasibility.md`; HO; VAL; BC; MAT; rulings R1 to R15; Design Notes 24, 29, 31, 32; FIND (Gap list, Findings 7, 11, 12, 22 to 28); `step12.5_motor_designer_acceptance.md`; Sean's 8.75 pattern (`build_parts/step8pd.py`, `step8_assemble.py`); `params.yaml` `ring:`; manager open M1 to M8.

**Make-route decisions.**
- Bevels and pinions print in CF-PC for the first build. Bending ratios are at most 0.284 of the allowable on every CF-PC tooth (DERIVED, MAT section 2). The 337.15 bevels print whole on the 360 bed as round parts (HR). Tooth creep under the drill weight is a tooth-thickness drop of the same class as the wear drop R9 accepts. The printed runout term of 0.78 sits inside the 0.79 basis (b) allowance (DERIVED, MAT). The machined route (6061-T6 with Type III anodize; 4140 QT pinions) stays in params as `make_alt`; it is not ordered.
- Race inserts are hardened steel. A CF-PC groove fails at 2.77 and a 6061 groove at 1.20 (DERIVED, MAT section 3). This is the only metal set by stress.
- Back cap cup prints in CF-PC (OD 236 x 128.5 is round, HR). This removes the F23 lathe item. M6 heat-set inserts take the 12 flange bolts.
- Rod: full-length 8 A/F hex bar (FIND row "Hex bar"). The iris flange hub gets an 8 A/F hex pocket plus the Ø3 cross pin. This replaces the Ø8 H7 seat (DECLARED, this plan; rated in 12.6.2).

**Part list.**

| Part id | Qty | Material | Make route (reason if not printed) | Size basis | params keys | Owner |
|---|---|---|---|---|---|---|
| te_drill_flange (flange + 96T bevel, teeth down) | 1 | CF-PC | print whole, 360 bed (HR) | H1, H8 DECLARED/DERIVED; blank 22.5 = z_F -10.50 to 12.00 DERIVED (BC) | te_bevel.*, te_flange.* | Quinn |
| te_iris_bevel (96T, teeth up) | 1 | CF-PC | print whole (HR) | H2 DERIVED; 22.5 = z_F 15.91 to 38.41 DERIVED | te_bevel.* | Quinn |
| te_iris_flange | 1 | CF-PC | print | OD 252, z_F 23.91 to 31.91 DERIVED (H2); hex hub DECLARED | te_bevel.iris_flange_* | Quinn |
| te_race_v_insert, te_race_arc_insert | 1 + 1 | 52100 or O1, 58 to 62 HRC | outside: turn, harden, grind (groove contact stress, MAT) | r 141.0 to 161.0 x 9.5; r 143.0 to 159.0 x 6.92 DERIVED (MAT section 3) | te_race.* | Quinn |
| te_race_ball | 74 (+8) | 52100 G25 | bought | Ø12.7 on Ø302 DECLARED (H5) | te_race.* | Quinn |
| te_pinion_drill, te_pinion_iris | 3 + 3 | CF-PC | print | 16T m 3.5, OD 65.99, hub D30, axial r 137.72 to 177.33 DERIVED (LR6; proposed_params `pinion.hub_d`) | te_pinion.* | Quinn |
| te_stub_shaft | 6 | ground steel Ø12 | saw from bought rod (journal wear) | r 137.72 to 230.83, 93.11 DERIVED (BC external table) | te_pinion.shaft_* | Quinn (M1) |
| te_bushing | 12 (+2) | sintered bronze, flanged | bought | ID 12, OD 16, L 10 ASSUMED (VAL `A_bush`) | te_box.bushing_* | Quinn (M1) |
| te_jaw_coupling | 6 | Al / elastomer | bought | 12 to 8 (NEMA 23), 12 to 5 (NEMA 17) ASSUMED (FIND) | te_box.coupling_* | Quinn (M1) |
| te_support_box (bushing plates, motor plates, sides, one piece) | 3 | CF-PC | print, 79 x 60 x 160.06 (under 300) | r 178.83 to 257.83, z_F -76 to 84.06, half-width 30 DECLARED (VAL `support_A`) | te_box.*; ring.support_box_holes, ring.support_box_hole_d | Quinn (M1) |
| te_backcap_cup | 1 | CF-PC | print (HR) | BC Envelope table DECLARED | te_backcap.* | Quinn |
| te_backcap_plate, te_ring_spacer_lower, te_ring_spacer_mid | 1 + 1 + 1 | CF-PC | print | BC member table DECLARED | te_backcap.* | Quinn |
| te_psru_sun_in 60T, te_psru_sun_out 20T, te_psru_planet_in 20T, te_psru_planet_out 40T, te_psru_ring_in, te_psru_ring_out 100T | 1, 1, 5, 3, 1, 1 | CF-PC | print (0.952, MAT section 1) | counts and m_n 1.8608, β 21.5 MEASURED/DECLARED (VAL `psru`) | te_psru.* | Quinn |
| te_spider_in Ø192 x 12, te_spider_out Ø168 x 12 | 1 + 1 | CF-PC | print | DECLARED (BC correction 3) | te_psru.spider_* | Quinn |
| te_sun_shaft | 1 | CF-PC | print (R15) | hex 8 A/F x 22.1 into Ø24.8 DECLARED (R15) | te_sun.* | Quinn |
| te_planet_pin_in, te_planet_pin_out | 5 + 3 | steel | outside: lathe (H7/p6 shank, g6 journal) | BC pin fits DECLARED | te_psru.pin_* | Quinn |
| te_rod | 1 | steel hex 8 A/F | saw 81.24, drill Ø3 (R9 steel) | 81.24 DECLARED (R15) | te_rod.* | Quinn |
| washers, retainers, PTFE washers, shims 0.20 / 0.15 | per BC | bronze, steel, PTFE | bought or cut from sheet; shims ground at assembly | BC member table | te_backcap.shim_*, te_psru.washer_* | Quinn |
| dowels: barrel 6 x Ø4, ring pins 6 x Ø4, cross pins Ø3 | 6, 6, 2 | steel | bought | barrel 44.5 = r 73.5 to 118 DERIVED; ring pin 12 = r 106 to 118 DERIVED; ring count 2 DERIVED (BC) | te_backcap.dowel_* | Quinn |
| fasteners: 12 M6 flange-to-cap + 12 M6 inserts; 12 M6 box-to-lobe; 12 M5 (NEMA 23); 12 M3 (NEMA 17); 3 M5, 5 M4 retainer | as listed | steel 8.8 / 12.9, brass | bought | H8; lengths set in 12.6.2 | te_fast.* | Quinn |
| NEMA 23 x 3, NEMA 17 x 3 | 6 | | on hand / found | R5 envelopes 76 and 48 DECLARED | te_box.n23_*, te_box.n17_* | Quinn |

**Sub-steps.**

**12.6.1 Test plan and suite, red first.** Assigned To: The Software Engineer. Stage: params keys (tests before keys). Done: `step12.6.0_software_engineer_tests.md` signed; `tests/test_topend.py` collects, every test red for its stated reason; every control fires. Outputs: `tests/test_topend.py`, `results/topend/red_run.log`. Commit `quinn: Step 12.6.1 suite red`.

**12.6.2 Params keys, F11 sizes, ratings.** Assigned To: The Engineer. Stage: params keys. Work: one appended block of te_ sections (M2). F11 sizes become keys: bevel blank 22.5 plus allowance; pinion part 39.61 axial x OD 65.99; insert sections 20 x 9.5 and 16 x 6.92; dowels 44.5 and 12; PSRU rings 2. The machining or print allowance on each blank is ASSUMED and set here. Further keys: pinion-to-shaft torque feature; jaw coupling bores; fastener lengths; motor rear keep-out (NEMA 23 76 + 35, NEMA 17 48 + 35, ASSUMED on the `liftmotor.rear_keepout` connector-and-bend split 15 + 20). Arithmetic ratings for the printed parts: iris flange hex pocket at 10.62 N m (R15 method); cup ring-pin bearing and flange-insert pull-out under the drill weight; box bushing seats at 110.2 N per pinion (HO (A)) and 311 N (MAT, iris fault). A failing part is redesigned in this sub-step. `ring.support_box_holes` and `_hole_d` are set from the box footprint and fixed at this commit. Done: params loads; te_ keys green; ratings file has every member at ≤ 1.0. Outputs: `params.yaml`, `research/quinn/cr_scratch/step12.6.2_params.md`, `results/topend/ratings.json`. Commit and send the hole pattern to Sean.

**12.6.3 Geometry definition and cross-review.** Assigned To: The Loftsman (definition), The Topologist (cross-review). Stage: geometry definition and cross-review. Definitions, before any build:
- Straight bevel 16/96, Σ 90 deg, α 20 deg. Octoid form approximated by the Tredgold back-cone involute on Z_v 16.221 / 583.945 (LR6). Heel addenda 5.065 / 1.935 (Gleason, LR6). Tooth taper to the apex z_F -32.00 (drill) and +59.91 (iris). One tooth is a loft of heel and toe involute sections toward the apex. It becomes an OCCT tool through PartDesign::Boolean (LLM-PLM 2.5 case 3) and is patterned 96 or 16 times by fusing the tools before one cut (2.6). Backlash key te_bevel.backlash.
- PSRU helical gears: rebuilt from the counts, m_n 1.8608, β 21.5 and face 16, with quarter-turn ruled segments (Step 4 record: OCC helicoid booleans fail). Reason: the spiders, sun shaft and bores change (BC corrections 3, R15), and imported bodies carry no editable tree. The STEP solids are the parity reference (volume and tooth-tip radius).
- Race: V 90 deg (apex z_F 4.5) and arc R 6.40 (centre z_F 13.43) as sketch profiles revolved inside the insert recesses.
Done: the definition file gives each curve as equations with sample points; the scripted checks pass (pitch apex coincidence, tooth thickness at the heel, involute base radius, helix lead); the Topologist signs mesh senses and face classes. Outputs: `step12.6.3_loftsman_geometry.md`, `build_parts/te_geometry.py`, `step12.6.3_topologist_crossreview.md`. Commit.

**12.6.4 Exploratory build.** Assigned To: The Engineer; The Designer (completeness pass, image-capable). Stage: exploratory build with the Designer completeness pass. One `build_parts/pd_te_<part>.py` per part on `step8pd.PartBuild`. One Body per instance in `parts_cache/topend/<part>.FCStd` with a `<part>.json` (`moves: true`). Every functional feature present. Top-end internal sweep at zero tolerance. Done: all parts build valid; internal sweep 0 overlaps; Designer PASS on completeness. Outputs: FCStds, `results/topend/explore.json`, `step12.6.4_designer_completeness.md`. Commit.

**12.6.5 Production build, STEP export, preflight.** Assigned To: The Engineer. Stage: production build; STEP export and preflight. Fits, counterbores, chamfers, heat-set bores. STEP exported from each FCStd (`output/topend/<part>.step`). Preflight per LLM-PLM 5.2.1. Done: parity FCStd against STEP (volume 1e-5, bbox 1e-3); preflight match on rerun; suite green for these ids. Commit.

**12.6.6 Assembly join and clash sweep.** Assigned To: The Engineer. Stage: assembly join and clash sweep. `build_parts/te_assemble.py` writes `output/topend/topend_assembly.FCStd` (App::Link per instance). Join: z_jig = (drill_ring underside read from `parts_cache/step8/drill_ring.json`) + 88 + z_F. Poses come from `step8col.POSE_DZ` by import. `output/topend/jig_with_topend.FCStd` links Sean's `jig_assembly.FCStd` when it exists, else his part FCStds and `output/step8/*.step`. The sweep runs `Part.common` between every top-end solid (motor envelopes and keep-outs included, F27) and every Sean solid at 5 poses. Any volume over 0.01 mm3 fails, with no exceptions (M3). Inputs: anchor top 1148.99; stop sleeve envelope 11.68 to the drill bevel. No edit to `step8*.py`. Done: 0 overlaps; least clearance per pair recorded. Outputs: assembly FCStds, `results/topend/clash.json`. Commit.

**12.6.7 Release.** Assigned To: The Engineer; The Designer (Wave 2 visual gate, image-capable). Stage: release. `release/topend/`: bom.md, cut_list.md, print_list.md (hours per part, summed by script), drilling_templates.md (te_ holes, ring lobe pattern), operations.md (shop and outside operations), assembly_order.md (BC order, then the top end onto the ring), renders. Format follows Sean's files. Done: every part id in bom and in exactly one of print, cut or outside operation; Designer PASS. Commit.

**12.6.8 Check run and close.** Assigned To: The Software Engineer (full run, signs); The Manager (close). Done: suite green or each failure dispositioned; `step12.6.8_check_results.md` signed; `step12.6_manager_close.md`. Commit and push.

## B. Context Recipes rows

| Step | Agent | Files / Excerpts |
|---|---|---|
| 12.6.1 | The Software Engineer | research/quinn/cr_scratch/step12.6.0_engineer_revision.md, research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md, method/tdd_method.md, tests/test_step8_fcstd_parity.py, tests/test_step8_assembly_fcstd.py, release/release_check.py, build_parts/step8pd.py (docstring) |
| 12.6.2 | The Engineer | params.yaml, research/quinn/cr_scratch/step12.1a_values.yaml, research/quinn/cr_scratch/step12.1a_s6_handoff.md, research/quinn/cr_scratch/step12.1b_engineer_back_cap.md, research/quinn/cr_scratch/step12.1b_loftsman_materials.md, research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.json, research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json, docs/sketches/proposed_params.yaml (`pinion:`), parts_cache/step8/drill_ring.json |
| 12.6.3 | The Loftsman, The Topologist | research/quinn/cr_scratch/step12.1a_loftsman_gears_race_r6.md, research/quinn/cr_scratch/step12.1a_loftsman/bevel_race_r6.json, research/quinn/cr_scratch/step12.1a_intake/psru_gears.json, Double Planetary - Helical Gear Remix.step, CD Bearing Inner Race (Fore).step, CD Bearing Outer Race (Aft).step, research/quinn/cr_scratch/step12.1a_topologist_crossreview.md, supplements/llm_plm_cad.md 2.4 to 2.6, supplements/freecad_api_reference.md, params.yaml te_ sections |
| 12.6.4 | The Engineer | build_parts/step8pd.py, build_parts/common.py, build_parts/te_geometry.py, step12.6.3 files, params.yaml te_ sections, research/sean/cr_scratch/step8.75_engineer_pilot.md |
| 12.6.4 | The Designer | renders under output/topend/renders/, supplements/llm_plm_cad.md 7.6, part list (section A) |
| 12.6.5 | The Engineer | as 12.6.4, plus research/quinn/cr_scratch/step12.6.4_designer_completeness.md |
| 12.6.6 | The Engineer | build_parts/step8_assemble.py, build_parts/step8col.py, parts_cache/step8/*.json, parts_cache/step8/*.FCStd, output/step8/*.step, params.yaml `ring:` |
| 12.6.7 | The Engineer | release/bom.md, release/cut_list.md, release/print_list.md, release/drilling_templates.md, release/basement_hours.md, release/assembly_order.md, release/gen_release.py, research/quinn/cr_scratch/step12.1b_engineer_back_cap.md section 3 |
| 12.6.7 | The Designer | release/topend/, output/topend/renders/ |
| 12.6.8 | The Software Engineer, The Manager | tests/test_topend.py, results/topend/, all 12.6 outputs, research/quinn/accumulator.md |

## C. Steps-row cell (12.6)

Description: "Detailed design of Quinn's drill top end to a shop release in eight sub-steps: test plan red first; te_ params keys, F11 sizes and ratings, with the support-box ring holes fixed; bevel, PSRU and race geometry definition with cross-review; exploratory and production PartDesign builds with STEP and preflight; top-end assembly joined to Sean's jig with a zero-overlap clash sweep; release in release/topend/; check run and close. See detail 12.6."
Assigned To: "The Software Engineer (test plan, signs), The Engineer (params, builds, release), The Loftsman and The Topologist (geometry cross-review), The Designer (completeness and Wave 2 gates, image-capable), The Manager (close)".

## D. Coverage

| Input item | Closed by |
|---|---|
| Detail 12.6 item 1 (12.5 Q3 to Q9) | rows below |
| Item 2, 12.1 basis and R14 | 12.6.2 keys cite it; scope ends at the spider face |
| Item 3, LLM-PLM pattern | 12.6.4, 12.6.5 |
| Item 4, Sean interfaces | 12.6.2 (ring holes), 12.6.6 |
| Item 5, release on Sean's format | 12.6.7 |
| Item 6, shed findings | open ruling: in, non-blocking (M6) |
| Q3 / F7 ring holes | 12.6.2 |
| Q4 / F11, F22 | 12.6.2 (sizes), the step |
| Q5 / F12, F24 print hours | 12.6.7 (own list, M4) |
| Q6 / F23 cutting, hardening, lathe | make-route decisions; outside operations in section F |
| Q7 / F25 | out, open ruling section 4 |
| Q8 / F27 | 12.6.2 keep-out keys, 12.6.6 sweep |
| Q9 / F28 | out, open ruling section 4 |

## E. Note to Sean

1. Quinn's 12.6 now owns the three support boxes, 6 stub shafts, 12 bushings, 6 jaw couplings and motor plates (pending Quinn's gate). This supersedes DN 60 (d) D2 and the handoff (A) line "Sean draws".
2. 12.6.2 sets `ring.support_box_holes` and `ring.support_box_hole_d`. These are the only edits inside your sections. The commit message names them. Hold R34 to R45 until then.
3. Then rebuild `drill_ring` (pd_drill_ring.py) from params. The lobes stay to r 262 at 90 / 210 / 330.
4. Top-end keys are in a te_ block appended at the end of params.yaml. Do not edit them.
5. Top-end parts live in `parts_cache/topend/` and `output/topend/` in z_F, `moves: true`. They join at drill_ring underside + 88 and follow your pose dz.
6. `output/topend/jig_with_topend.FCStd` links your assembly without editing it. Adding one link to `jig_assembly.FCStd` is your call.
7. The clash sweep fails on any overlap with your parts at 5 poses. Results go to `results/topend/clash.json`.
8. Top-end print hours are separate from your 300 h.

## F. Gate items and purchases

**G1. Who designs the motor support boxes on the drill ring.** These are three boxes, one at each of the three ring lobes (90 / 210 / 330 deg). Each box carries one drill motor (NEMA 23), one iris motor (NEMA 17), their shafts and bronze bushings. They bolt to the ring with 4 bolts per lobe.
- Option A: Quinn's step designs them and sets the 12 ring holes. Sean then rebuilds the ring once.
- Option B: they stay in Sean's deferred drive step, which is not scheduled. The ring holes stay as working values until he draws the boxes.

Recommendation: A. The boxes are shaped by the gears and motors this step designs.

**Purchases and outside operations (one line each):**
- 82 steel balls, 12.7 mm, 52100 G25.
- 2 hardened race insert rings (V r 141 to 161 x 9.5; arc r 143 to 159 x 6.92): outside turn, harden 58 to 62 HRC, grind.
- 8 stepped planet pins (5 input, 3 output): outside lathe.
- Ground steel rod Ø12, 700 mm (6 stub shafts).
- Steel hex bar 8 A/F, 100 mm (rod).
- 14 flanged bronze bushings ID 12; 2 flanged sun bushings; bronze thrust washers per BC.
- 6 jaw couplings (3 x 12 to 8, 3 x 12 to 5).
- Dowels Ø4: 6 x 44.5 and 6 x 12; Ø3 x 2.
- PTFE sheet 2 mm; shim stock 0.05 to 0.20.
- M6, M5, M4 and M3 screws, plus 12 M6 heat-set inserts (lengths at 12.6.2).
- CF-PC filament: the top-end print total is computed in 12.6.7; the PSRU alone is about 66 h (DERIVED, FIND).
- NEMA 23 x 2 more and NEMA 17 x 3 (find; 1 NEMA 23 in hand).

Word count: 2757 (whole file); section A 1764
