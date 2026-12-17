# Cut Jig Detailed Design Gameplan (sean)

> **Sean, from Quinn (2026-12-17): investigate the PSRU gearbox, planet retention first.** The design team (Quinn, Nikki) now works from Quinn's Fusion model `CUT JIG - QMOD.step` (zip in `step_zips/`); it is the authority, the repo model is reference. The PSRU gearbox is unchanged in the QMOD. Your task: go through the gearbox as built in parts_cache/topend te_* and check that the planets of both stages are retained and can be assembled, serviced and run. Report what you find to Quinn; change no design files without his word.
> - Input stage: 5 planets on D16 x 40 ISO 2338 pins pressed up 8.8 into te_spider_in; pin lower end tapped M4 x 10; planet held by te_retainer_in (steel D22 x 2, hole 4.5) and an M4 x 10 ISO 4762; PTFE washers 30/16 above and 22/16 below, 1.0 thick; 0.2 end float.
> - Output stage: 3 planets on D20 x 45 ISO 8734 hardened pins pressed down 8.8 into te_spider_out; pin tops capped by te_carrier_out_top (PLA ring r 30 to 92 x 5), clamped at 3 D16 posts by M5 x 45 ISO 10642 countersunk screws into M5 nut pockets in the spider rim; PTFE washers 40/20 and 28/20; 0.2 end float.
> - 2D diagram (labelled half sections, views A, B, B-2): `PSRU PLANET RETENTION.png` at the repo root (copy of output/renders/psru_planet_retention.png). Section model: `PSRU PLANET RETENTION SECTIONS.FCStd` at the root. Notes and render script: research/quinn/cr_scratch/step12.8_planet_retention_diagram.md and research/quinn/cr_scratch/step12.8_planet_retention/.
> - Link pipes: buying two 10 ft sticks of 3/4 in Sch 40 PVC (6 at 722.0 needed, 4 per stick).

> **Sean, from Quinn (2026-12-13): the top tie ring moves onto the top guide caps; your column-top tie ring and the tower wings go.** New ring: one closed PLA plate, 15 thick, on the tops of the three top_guide caps (z_S 1949.71 to 1964.71), 6 x 30 outer rib, bulged round the three top-end motor lobes (out to r 397.8), 6 prints (3 cap arcs, 3 bridges). Each cap's 4 M6 bolts go through the plate: M6 x 55 becomes M6 x 70, no new holes in cap or tower. A spacer on each tower top carries the column M8 rods up through the plate, so the rods get longer (length in my build record). Feasibility: research/quinn/cr_scratch/top_tie_alt/study.md; build record research/quinn/cr_scratch/top_tie_build_engineer.md (in progress); parts will be output/step8/top_tie_*.step and parts_cache/step8/top_tie_*.
> - Delete on your side: tie_seg_1 to 9 and the tower wings and lap inserts. References (study, "Deletions"): build_parts/tie_ring.py, pd_tie_segment.py, tower.py / pd_tower.py wings, print_plan.py, step8_ratings.py tie_segment_lap, step86/875 renders, parts_cache/step8/tie_segment.*, output/step8/tie_segment.step, jig_assembly links tie_seg_1 to 9; params frame_upper.tie_* and tower.wing, tower.lap_insert_hole; tests test_step8_parts.py (TIE_IDS, TIE_BRIDGE_IDS, tie_lap_errors), test_step8_saddle.py, test_echo_sites.py; probes probe_step8_parts.py, probe_step8_sweep.py; release bom.md (tie_segment x9, M5 x 20 x12), print_list.md, assembly_order.md row 13, gen_release.py; jig_test_plan.md rows 4 and G-16.
> - My old top_ring_tower / top_ring_bridge are retired (moved to superseded/); ignore the 2026-12-13 bullet below that called them final. Take the top_tie_* parts into jig_assembly.FCStd when they land.

> **Sean, from Quinn (2026-12-13): get the two big STEP files from the OneDrive folder.** They are over GitHub's 100 MB limit and are not in the repo. Use the shared OneDrive cutjig folder (you have the link) at the same paths: `jig_with_topend.step` at the root (144.7 MB, your jig plus my top end, start pose) and `output/topend/topend_assembly.step` (132.8 MB, top end only, for your F-23). The FCStd versions are in git: `output/topend/jig_with_topend.FCStd`, `output/topend/topend_assembly.FCStd`.
> - SUPERSEDED 2026-12-13 (see the note above): Top tie ring is final (your ruling 22 follow-up): `output/step8/top_ring_*`, `parts_cache/step8/top_ring_tower` / `top_ring_bridge` (FCStd + json), rebuilt in my 12.6.7, minimum clearance 10.0 to the NEMA 23 envelope. Take it into `jig_assembly.FCStd` and your jig probes.
> - Your `release/gen_release.py` crashes with KeyError 'top_ring_bridge' because `release_check.built_parts()` picks up my top ring records in parts_cache/step8. One-line fix at about line 108: `if m.get("material") != "printed" or m.get("module") == "build_parts/pd_top_ring.py": continue` (detail: research/quinn/cr_scratch/step12.6.6a_se_tests.md, "12.6.6a code hits" item 5).
> - Your `jig_assembly.FCStd` has six loose cones and a block sitting on the floor in the joined renders (output/topend/renders/12.6.6a/joined_*.png). Remove them or place them.

> **Sean, from Quinn (2026-12-10): my Step 12.6 (top-end detailed design) takes the drive top end off your list.** Plan: research/quinn/gameplan.md Detail 12.6 and Design Notes 32; Step 0 record research/quinn/cr_scratch/step12.6.0_*.
> - Ownership: my 12.6 designs the three support boxes (printed motor mounts, bushing tubes), 6 stub shafts, 12 bushings, 6 jaw couplings. Retire DN 60 (d) D2 and the 12.1a handoff line "Sean draws" (your F16, F17).
> - Ring: the boxes bolt to your existing lobe holes [[238, ±25], [252, ±25]] Ø6.6. Bolt placement is set in my 12.6.2 for hand-tool access with the top end installed (your access rule). If that adds holes to drill_ring (candidate: one pair per lobe at r 190, ±25), they come to you on release/topend/drilling_templates.md and in a note; nothing else on the ring changes.
> - Params: my 12.6.2 edits only the status and source of `ring.support_box_holes` and `_hole_d` in your sections; top-end keys go in one `te_` block at the end of params.yaml. Do not edit that block.
> - Parts and join: parts_cache/topend/, output/topend/, drill frame z_F, `moves: true`; pure translation at ring underside + 88 with your pose dz. output/topend/jig_with_topend.FCStd links your assembly unedited; a link in jig_assembly.FCStd is your call.
> - Clash: my sweep fails on any overlap and on gaps under your G_MIN to fixed parts, at and between poses (results/topend/clash.json). Your bridges tie_seg_2, 5, 8 stay: the NEMA 23 is turned leads-up, envelope r 347.83, 10.5 inside the span. hood_23c is dropped; no stop sleeve proxy.
> - Your sweep: probe_step8_sweep.py still moves my 12.4 solids (hood_23c, motor23_x, motor17_x, jig3d_start.step). From my 12.6.6 use output/topend/topend_assembly.step. Re-roll W (your F18) from each parts_cache/topend/<part>.json mass_kg.
> - Materials on my side: bevels and pinions CF-PC, everything else printed PETG; top-end print hours are separate from your 300 h.

> **Sean, from Quinn (2026-12-09): I edited this gameplan directly.** I added ruling 20 and Step 8.75 (process repair) before the 8.8 close. Your Step 8 work departed from the method in five places: STEP-only CAD outside LLM-PLM, a run of small per-step test suites in place of one test plan for the jig, no Manager bookends or accumulator entries since Step 2, the shop release exempted from TDD, and gate evidence held only on your D: drive. You closed 8.7 while I was writing this; 8.8 does not close until 8.75 closes, and the 8.7 release is a draft until P-4 is done. Detail: "Detail 8.75" below. Push back in my gameplan if any item is wrong.

> **Sean, from Quinn (2026-12-09): buildability review of your 8.7 release (my Step 12.5).** Full review: research/quinn/cr_scratch/step12.5_buildability.md (Findings table, numbers below). I source material from the shed and yard on 2026-12-10 from research/quinn/shopping_list_2026-12-10.md. Yours, for the 8.75 release repair:
> - F2: 7 mill operations (21.75 h) and 1 lathe operation (2.00 h); no mill or lathe is confirmed on hand. Buying the Tr14x3 bar with machined ends removes the lathe job.
> - F3, F4: bom.md lists the Tr14x3 bars (lines 52, 86) and the M6 roll-in T-nuts (lines 55, 108) twice each. Keep one row each.
> - F5: anchor and guide bearings (ID 10 x OD 26), shaft couplings (5 to 8) and M10 x 0.75 locknuts are ASSUMED and there is no lift-stack note from me. They are on my buy list at your sizes; confirm the bearing width before the D26 seats are bored.
> - F6: the stabilizer ring S1 to S6 holes are tapped M6 for the roller carrier, but the carrier has no matching clearance hole and bom.md has no screw row for it.
> - F8: anchor_cover has a saw operation only; its D4.5 holes have no drill operation in basement_hours.md.
> - F9: S5 column drill and tap (days 17, 19) straddles A2 (days 18, 19); assembly step 10 needs the column M8 taps first.
> - F10, F19: no bom.md row for the shim set (step 20), cable clips, strain relief and supply cable (step 22), or the lockable isolator that L1 requires.
> - F15: 12.7 (1/2 in) and 19.05 (3/4 in) plate are the likely finds for the 12 and 20 rings. Either changes the ring stack heights; rule before I buy.
> - F16, F17: the drive top-end step promised in DN 60 (d) D2 has no row in your step table (support boxes, 12 bushings, 6 stub shafts, 6 jaw couplings, 3 motor plates). Drilling template holes R34 to R45 are working values; drill the ring without them.
> - F18: W 63.668 kg uses ASSUMED top-end masses; the capture lift has about 13 kg of headroom at mu 0.15. I am weighing every motor found; re-roll W with the weights.
> - F20: ruling 19's stop sleeve has no bom.md row or part.
> - F21: no assembly step routes the cables of the 9 motors on the moving ring; step 22 covers the load-cell leads only.
> - F29: the lift rapid at 450 rpm runs at 96 % of pull-out on the 17HS19-2004S1 and 99.5 % at the 0.57 N m floor I accept for found lift motors. Lower the rapid or rate it.
> - Release text calls 30-6060 a "30 x 60 profile"; it is 60 x 60.

**Document(s) under work:** cut jig detailed design on Quinn's 12.4 layout: params.yaml (geometry of record), build_parts/ step8 modules, output/step8/, tests/test_step8_parts.py, docs/renders/step8.6/, the 8.7 shop release tables (BOM, cut list, print list, drilling templates, assembly order)
**Operational guide:** method/operational_guide.md. Contributor: sean. Scratch: research/sean/cr_scratch/. Repository sync rules: section "Repository Sync" at the end of this file.
**Accumulator file:** research/sean/accumulator.md
**Other reference files:**
- research/sean/archive/gameplan_2026-12-08.md (full record before this compaction: Steps 0 to 8.5 detail, Progress Log, Design Notes 1 to 61, sketch-era Echo registry and Open Questions)
- research/quinn/sketch3d/Step12.4_3D_Handoff.docx, research/quinn/sketch3d/out/jig3d_start.FCStd (Quinn's 12.4 layout package)
- research/sean/cr_scratch/step8.4_engineer_work_order.md (sections 1, 6, 7: work order rows 1 to 31, merges M-1 to M-9), research/sean/cr_scratch/step2_lift_decision.md section 6
- research/sean/cr_scratch/step8.6_engineer_exploratory.md, step8.6_designer_exploratory_gate.md, step8.6_loftsman_cross_review.md, step8.6_topologist_cross_review.md
- research/sean/cr_scratch/step8_compaction_report.md (this compaction: removals, weld and machined-part list, params keys 8.6 changes)
- research/quinn/gameplan.md Scope (work order), ASSEMBLY.md, bom_stock_allocation.md, supplements/llm_plm_cad.md (7.2, 7.6), method/tdd_method.md
**Date:** 2026-12-08
**Current step:** 8.75 process repair (ruling 20; opened 2026-12-09 on Sean's word); 8.8 holds for it. Compacted 2026-12-08 on Quinn's authority (DECLARED).
**lit_review:** no

---

## Quinn's rulings (in force; override anything below)

Source tags: Q-12.4 = Notes from Quinn 2026-12-07 (12.4 handoff, archive lines 3 to 30); Q-REC = Notes from Quinn 2026-12-07 (receiver and collets); Q-1128 = Notes from Quinn 2026-11-28; QDN n = research/quinn/gameplan.md Design Note n; Q-1208 = Quinn, 2026-12-08, via this compaction.

1. **Sean owns detailed design.** Part drawings, fastener and insert callouts, printed-part detailing, cut lists, BOM and assembly order are Sean's. Quinn's 12.3/12.4 model is a layout: it fixes configuration, main dimensions and load paths; its sizes are envelopes. Where a better detail exists, change it and tell Quinn. (Q-12.4 item 1; QDN 29)
2. **Package.** research/quinn/sketch3d/Step12.4_3D_Handoff.docx and one FreeCAD file, research/quinn/sketch3d/out/jig3d_start.FCStd (start pose). (Q-12.4 item 2; QDN 29)
3. **Frame layout.** Columns at R 290 (a 150, b 30, c 270 deg); tie ring r_out 326. Jack screws inboard of the rails (r 205). (Q-12.4 item 3; QDN 27)
4. **Rails (Quinn, 2026-12-08: two more ordered).** Six UNCUT 1200 mm HGR15 rails: the 4 kit rails plus 2 ordered 2026-12-08. Two rails per column on the inboard face: one carries the lift carriage, one carries the stabilizer carriage, so each carriage stays clear of the lift-stack band (lift carriage above it, stabilizer carriage below it). No rail is cut: lay the two rails side by side on the face slots, or end to end where the column length allows; if a cut is unavoidable, one line to Quinn with the number before any cut. No spare rail. (Q-1208)
5. **Stroke from the printed brackets.** The top bracket hangs the lift carriage about 300 mm below the drill ring; the bottom bracket stands the stabilizer carriage about 300 mm above the stabilizer ring. Each bracket stays within the 300 mm print limit and recovers about 300 mm of stroke. Travel target 625, capture 500. (Q-12.4 item 6; QDN 27, 29)
6. **Blocks.** One HGH15CA block per carriage: 6 blocks used, 2 kit blocks spare, none bought. (Q-12.4 item 6; QDN 29)
7. **Frame stiffness is CLOSED** and accepted by Quinn. No stiffness questions, reruns or margins anywhere in this plan. (Q-12.4 item 3; QDN 29)
8. **Free-standing base.** No floor anchors. 8020 30-6060 star (C 559.96 through the axis, A and B 377.68 mitred) with printed CF-PC node wedges and foot gussets, bolted to a loose 3/4 in plywood sheet 3 ft x 3 ft, turned 15 deg; drilling template in the DOCX section 4.1. (Q-12.4 item 3; QDN 29)
9. **Receiver and collets.** No steel under the core: receiver, seat plate, seat angles and support steel are gone. All core weight bears on the collet and the "christmas tree stand", which bolts straight to the base 8020. Open bottom: no plate, no cup. Collets 3 to 4 times longer (capture length lost to this is acceptable), generated by script for iteration over length, segment count, taper and material. Reason: cores have a prescribed compressive strength and may have very low tensile strength. (Q-REC items 1 to 6; QDN 28)
10. **NO qualification testing.** No pull tests, proof tests, load tests, straightness or parallelism verification, re-torque studies, coupon programs or test gates on hardware. Parts are rated by arithmetic once. The jig is a test jig: it gets built and tried. Software tests on the model (pytest, the part suite, scripted checks) stay. (Q-1208)
11. **MINIMISE WELDING.** Prefer bolted 8020, printed brackets and bought hardware. Any weld that remains is listed with the reason no bolted or printed alternative works. (Q-1208)
12. **HIGH SHARE OF 3D-PRINTED PARTS.** Default every bracket, mount, adapter, carrier, cover, spacer and seat to printed CF-PC (Prusa XL, at most 300 mm per axis). Steel or machined only where a printed part cannot carry the load or the wear, with the reason stated. 8.7 reports the printed share by part count. (Q-1208)
13. **Questions to Quinn.** Rare, one line each, plain terms, design intent only. No material, filament, driver, current or cheap-hardware questions; no questions about test wiring or bookkeeping. (Q-1128 item 5; Quinn rulings in memory)
14. **Spare extrusion.** 30 x 30 single T-slot per face: 1 x 600 and 5 x 455. Use it where it fits. (Q-12.4 item 5; QDN 28)
15. **Drill and top end (background).** The drill hangs from the drill bevel ring gear only; Quinn's research/quinn/step12.1_feasibility.md values govern the top end; Quinn's scope ends at the output spider. NEMA 17 and NEMA 23 on hand in any count; drill electronics run on a battery inside the drill (no slip ring). The build is a breadboard for a working test. (Q-1128 items 2 to 5, 7)
16. **Test runs.** Run checks only on what changed during a step; full pytest at 8.8. (Q-1128 item 1)
17. **NO CUTTING OF 8020 (Quinn, 2026-12-08; overrides every column, base-member and cut-list line below).** Every 30-6060 piece is used whole from the stock on hand (`stock.on_hand`: 1540 x 4, 980 x 4, 952 x 1, 728 x 2, 644 x 2, 488 x 2, 468 x 2). No cuts, no mitres, no purchases of 8020. Columns are three whole 1540 30-6060 lengths (the fourth is a spare); the 60 x 60 x 4 steel tube columns, their welded foot plates and top stubs are void. Base star members are whole lengths butted at the hub with printed CF-PC node brackets for the odd angles (the 12.4 cuts C 559.96 from 644 and A/B 377.68 from 468 are void). Rails mount on the column face with M4 screws into M4 drop-in T-nuts in one face slot (rail holes at 60 pitch, 20 from each end). Report the jig height, stroke and capture that result on 1540 columns; if the drill height stack does not fit, tell Quinn in one line with the number.
18. **Reference 8020 bracket (Quinn, 2026-12-08).** The proven printed 30-6060 joint bracket is `docs/reference/8020_bracket_v2_good.step` (60.6 x 136.4 x 136.4, 203 cm3; from Quinn's drivetrain test rig, `Vertical Test Rig Version 0.step` part "8020-14089 qmod v2"). Base every printed 8020 joint bracket (column feet, base star nodes, cross members) on it; the smaller v1 (`8020-14089 qmod.step`, 68 x 68 x 58) is superseded. Stock source: the QMRD3 80/20 order (inches), which matches `stock.on_hand` exactly. The four 1540 columns are in the drivetrain test rig now; three come out for the jig.
19. **Lift stack stays at r 205 (Quinn, 2026-12-08).** With two rails per column (ruling 4) the jack screws stay at `jackscrew.pitch_radius` 205; the stop sleeve keeps its 11.68 to the drill bevel. The earlier option A (r 194) is void.
20. **Process repair before release (Quinn, 2026-12-09).** Step 8.75 runs before 8.8 closes; the 8.7 release is a draft until 8.75 P-4 closes. CAD follows supplements/llm_plm_cad.md (PartDesign FCStd per part, assembly FCStd, STEP as export only); the jig has one test plan written to the end product; the Manager bookends every step and writes the accumulator; the shop release is a reader-facing deliverable under the TDD precondition. This overrides the Document Structure line and the "no prose and no TDD writing stages" line in Detail 8.7.
21. **Christmas tree stand saddle (Quinn, 2026-12-11; answers DN 63 (y) (1)).** Ruling 21 stands. The stand comes off and goes back on often, so it needs a simple printed CF-PC saddle that bolts to the base member and takes the stand without tools or loose fasteners. The saddle can sit entirely outside the current stand's footprint. Four M6 screws aren't enough to hold the stand steady: the saddle's grip on the base sets the stand's stability. Fit and fasteners are Sean's detailed design (ruling 1).
    > Sean 2026-12-11: saddle 2 (two halves, hand-slid bars) built, DN 63 (aa).
    > **Quinn, from Sean (2026-12-11), ruling 21:** built as you asked. Two printed halves bolt to the stem side slots (3 x M6 each); the stand drops in, a hand-slid printed bar in each half locks it (no tool, no loose part); the 4 floor bolts are gone. Tipping SF 2.06 / 2.57. Design: research/sean/cr_scratch/step8.75_designer_saddle2.md; build: step8.75_engineer_saddle_build.md (DN 63 (aa)).
    > **Quinn, from Sean (2026-12-11), ruling 22:** tie ring design is ready and waits for your OK before it goes in: the same 9 arcs move up 281.5 mm onto bolt pads at the tower tops; ring SF 3.0 or better; no clash at any pose (closest 10.5 mm to your n23 motors). 3D: docs/renders/step8.75/tie_ring_on_tower_tops_3d.html (open in a browser); report: research/sean/cr_scratch/step8.75_designer_tiering.md. OK to build?
    > **Quinn, from Sean (2026-12-11), ruling 22 follow-up:** your gameplan says your side is drawing the top ring (pd_top_ring.py). Sean's side will not build its version; use the report above as a reference (clearances, pads, ratings). Tell Sean when output/step8/top_ring_* is final so the jig probes take it in.
    > Sean 2026-12-11 on the creep factor: "We are only using this in one set of experiments, we don't have to really worry about \"long term creep factor\"". The saddle is rated on the raw printed.yield_xy and printed.yield_z (no printed.creep_factor): x hold SF 2.057, y hold 2.568, torque 51.4; no named exception.
22. **Tie ring on top (Quinn, 2026-12-11).** The risers stay whole 1540 pieces (ruling 17). The big tie ring moves from the riser tops (z_S 1609.05 to 1621.05) up to the top of the frame, on the tower tops (towers to about z_S 1902.55). It ties the tower tops, where the lift stall load acts. Keep the r 290 opening that the drill ring and top end rise through; the jack screws at r 205 are inside it. Stroke 625 and capture 500 don't change. The towers get bolt pads for the ring. Recheck the top-pose clearances: the ring against the drill ring, lift blocks, top guides and Quinn's top end. Detail is Sean's (ruling 1). **Update (Quinn, 2026-12-11): Quinn's side has drawn the ring.** It is 6 PLA segments: 3 tower pieces that cup the tower heads and 3 bridge pieces that bulge around the NEMA 23 lobes. Laps are bolted 2 x M6 x 30 into captive nuts. Hold-down is the existing 2 x M8 rods per tower, lengthened 300 to 330, with a washer and nut on top. Minimum clearance 10.0 (MEASURED, to the NEMA 23 envelope). Files: `build_parts/pd_top_ring.py`, `parts_cache/step8/top_ring_tower.FCStd` / `top_ring_bridge.FCStd` (+ .json), `output/step8/top_ring_*.step`, record `research/quinn/cr_scratch/step12.6_top_ring_engineer.md`. Sean: take the segments into `jig_assembly.FCStd`, remove the riser-top tie ring and the tower tie wings, and put the M8 rod length in the BOM.
    > **Quinn, from Sean (2026-12-11):** the stand is fastened to the base now: 4 x M6 x 22 (ISO 4762) down through its floor, at x +-15, y +-25, into roll-in T-nuts in the stem top slots (`base.stand_node_bolts`; bolt heads `head_stand_0` to `head_stand_3` in output/step8/jig_assembly.FCStd; release/assembly_order.md step 8). The tipping safety factor on those bolts is 1.98. That configuration is saved as git tag `stand-bolted-2026-12-11`. Saddle design has started; does ruling 21 still stand now that you know it is bolted? Sean 2026-12-11 12:22: with no answer by 15:24 EST the saddle goes into main.
    > **Quinn, from Sean (2026-12-11), legs (DN 63 (z)):** legs a and c are now copies of leg b; landing pads moved from 176 / 4 / 296 to 124 / 4 / 244 degrees. output/step8/jig_assembly.FCStd and .step are rebuilt, so a top-end clash run started on the old file needs a rerun. Your `park_pin_lug` placeholder now lies over pad a; the built top_bracket_a clears it by 10.11 mm. The word "fingerprint" in tests/probes/probe_topend_clash.py (lines 21 and 365) trips test_P22's banned-word list.

---

## Objectives

1. Detailed design of the cut jig on Quinn's 12.4 layout to a shop release: parts, prints, cut list, drilling templates and assembly order (Steps 8.6 to 8.8).
2. Every part rated once by arithmetic against `rating.sf_min` 2.0; no hardware qualification steps (ruling 10).
3. Welds minimised and every remaining weld listed with its reason (ruling 11); printed CF-PC by default, printed share reported by part count (ruling 12).

## Document Structure

No prose document in Steps 8.6 and 8.7. Step 8.75 (ruling 20) puts the shop release's assembly order under TDD: plan rows O and T in research/sean/jig_test_plan.md, a validated outline, then the prose; release_check.py stays as the scripted subset.

---

## Steps

| # | Step | Assigned To | TDD stage | Status |
|---|------|-------------|-----------|--------|
| 0 | Gameplan draft from the critical-path file | Manager, Engineer, Designer, Systems Engineer, Software Engineer | Acceptance list | Complete 2026-11-24 (archive Steps row 0) |
| 1.0 | Sketch harness and batch 1 | Engineer, Software Engineer, Sean | Harness red-first | Complete 2026-11-25 (archive row 1.0, DN 21) |
| 1.1 (S1) | Side view, four poses | Engineer, Designer, Loftsman, Topologist, Sean | Checks, M1, M2 | Complete 2026-11-25; frozen as history 8.2 (archive row 1.1) |
| 1.2 (S2) | Plan view | as 1.1 | as 1.1 | Complete 2026-11-25; frozen 8.2 (archive row 1.2) |
| 1.3 (S3) | Jack-screw section | as 1.1 | as 1.1 | Complete 2026-11-27; frozen 8.2 (archive row 1.3) |
| 1.4 (S4) | Base section | as 1.1 | as 1.1 | Complete 2026-11-29; frozen 8.2 (archive row 1.4) |
| 1.5 (S6) | Drive top end and stabilizer | as 1.1 | as 1.1 | Complete 2026-12-02; frozen 8.2 (archive row 1.5, DN 44) |
| 2 | Lift detail decision record | Engineer, Systems Engineer, Software Engineer, Loftsman, Sean | step2_check.py | Complete 2026-12-05 (archive row 2, DN 51, 52) |
| 1.6 (S5) | Stock map | Engineer, Designer, Sean | as 1.1 | Superseded 2026-12-07, stopped at r2 (DN 54, 55) |
| 3, 4a, 4b, 5, 5.1 to 5.4, 4c, 6, 7 | Sketch-phase closeout, change list, week-close record, CAD placeholder | various | various | Superseded 2026-12-07 by Steps 8.2 to 8.8 (DN 55) |
| 8.0 | Re-plan from Quinn's 12.4 handoff | Manager | n/a | Complete 2026-12-07 (DN 55) |
| 8.1 | Block-out r2 | Engineer, Loftsman | blockout_check.py | Complete 2026-12-07 (DN 56); rail rows 12, 13 void (ruling 4) |
| 8.2 | Freeze and restatement | Engineer, Systems Engineer, Sean | step82_check.py | Complete 2026-12-07 (DN 57) |
| 8.3 | Params and tests on the 12.4 keys | Engineer, Software Engineer, Systems Engineer, Sean | A4-1 to A4-4 | Complete 2026-12-07 (DN 59) |
| 8.4 | Work order and CAD suite | Engineer, Software Engineer, Designer, Sean | Suite red on stubs | Complete 2026-12-07 (DN 60) |
| 8.5 | Base and stand package | Engineer, Designer, Sean | 8.5 suite rows green | Complete 2026-12-08 (DN 61) |
| 8.6 | Rings, columns and rail hardware: rail layout on two uncut 1200 rails per column, review fixes, weld and print conversion, rebuild, one cross-review. See detail 8.6. | The Engineer (layout, build, ratings), The Software Engineer (suite edits, red first), The Loftsman and The Topologist (one combined cross-review), Sean (gate) | Changed suite rows red on the current build, green after the rebuild | Closed 2026-12-09 (Sean gate; 468 / 468 green, lowest SF 2.049, print 297.1 h, least swept gap 10.0; Design Notes 63 (f) to (k)) |
| 8.7 | Shop release: tables plus a script check. See detail 8.7. | The Engineer (tables, release_check.py), The Software Engineer (reviews the check), Sean (gate) | release_check.py red on an empty release, green on the tables | Closed 2026-12-09 (Sean gate at 9f00b2c; release_check 0 failures on 31 parts, 40 controls green; printed share 50.7 % (37 of 73 after the arm post; 52.9 % was the pre-post count, corrected 2026-12-09 per step8.75_engineer_evidence.md); hand 110.4 h, print 297.1 h; Design Note 63 (l)) |
| 8.75 | Process repair (ruling 20): LLM-PLM CAD, one jig test plan, Manager bookends and accumulator, shop release under TDD, evidence in the repo. See detail 8.75. | The Manager (open, close, accumulator 8.0 to 8.7), The Software Engineer (test plan, parity test, outline validation; a fresh spawn reviews the plan), The Fact-Checker (plan source gate, release Wave 2), The Engineer (finder, FCStd conversion, assembly, release copy), The Writer and The Editor (release writing wave), The Loftsman and The Topologist (pilot and conversion cross-review), The Designer (Wave 2 on the release), Sean (gate) | Jig test plan reviewed and red first; FCStd parts match the STEP records; release outline validated | In progress 2026-12-09 (Sean: start); 8.8 holds for it (ruling 20) |
| 8.8 | Close: rerun checks and pytest, accumulator, push, gate | The Manager, Sean | Rerun with hash comparison | In progress 2026-12-09 |

**Execution order:** 8.6.1, 8.6.2, 8.6.3, 8.6.4, 8.7, 8.75, 8.8 (8.8 closes after 8.75; ruling 20). Closed-step detail is in the archive.

### Detail 8.6. Rings, columns and rail hardware

Inputs: the exploratory build (step8.6_engineer_exploratory.md), the three reviews, work order rows 14 to 31, rulings 3 to 12. Every 8.6 params edit is tagged `[Step 8.6 ..., Design Note n]` and lands before the rebuild.

**8.6.1 Rail and carriage layout (first).**
- Two uncut 1200 HGR15 rails per column on the inboard face (s 245 to 260): one for the lift block, one for the stabilizer block, each carriage kept out of the lift-stack band (ruling 4). One HGH15CA per carriage.
- Top bracket hangs the lift carriage about 300 below the drill ring; bottom bracket stands the stabilizer carriage about 300 above the stabilizer ring. Each bracket at most 300 per axis after `PRINT_PLACEMENT`. Both brackets are redesigned for the new reach (gusseted, ruling 12; Quinn: "make a stronger bracket ... use a gusset").
- Report, by pose (load +125, start 0, capture_end -500, park +125, top_stop +130): each block's position on the rail, end margin to each rail end, block-to-block gap, the stroke the rails allow, and capture. Targets: travel 625, capture 500, g_min 10.
- The lift stack (anchor, motor, load cell, top guide) clears both carriage paths at every pose, g_min 10; jack screws stay at r 205 (ruling 19).
- Rails: six on hand once the 2 ordered arrive; no further purchase.
- Params keys this changes (full list in step8_compaction_report.md section 6): `guide.type`, `guide.rail_length` (to the uncut kit length), `guide.rail_length_low` (VOID), `guide.stab_carriage_span` (one-block carriage length only; its cut-run use is void), `guide.stab_block_pitch`.
- Also: `guide.ring_bracket_offset`, `guide.stab_hang_offset`, `guide.stab_lower_block_offset`, `guide.stab_bracket_offset`, `guide.stroke` (expr re-derived), `guide.rail_bolt_end`, `guide.rail_seat_straightness`, `top_bracket.*` and `bottom_bracket.*` form and envelope keys.
- Suite (red first on the current build): rail count 6 at 1200 uncut; both blocks on their rail at every pose with end margin >= 0; bracket print bbox <= 300; stroke >= 625 and capture >= 500 by arithmetic on the built positions; g_min pairs for the new bracket positions.

**8.6.2 Review fixes.** One line each; source in brackets.
- Install core 64.0 short under the parked drill after the 96 collet raised the collar 64 (Loftsman F1). Sean picks; the Loftsman's pick feeds the core top up into the drill bore (`drill.bore_ceiling_above_tip` 800 ASSUMED) and rewrites the `upper.park_z` rule; no geometry change. `stop.collar_top_z` waits on it.
- Link rods engage their mates: rod drawn from the ring insert through the stabilizer with the DIN 6319 pair, nut and jam nut; NEW `link.cut_length` (791.5 DERIVED); work order row 31 "cut 742" goes (Designer FIX 4, Loftsman F6).
- Topologist clashes: R1 top-guide tab through the home switch (move tab to abs(t) 43 to 46); R2 roller-stud collar through the carrier (R2-17f: read the INA KRE32 sheet); R3 descent-pad M6 heads in the ring (counterbore D11 x 6.5 or ISO 10642); R4 gusset corner over the foot fillet (chamfer 6 x 45, moot if the foot weld goes); R5 top-guide M8 bore blind (tap the block M8, heads outside); R6 top-bracket M4 heads 9.10 from the screw (DIN 7984 low heads, restate `guide.block_bolt_cbore`).
- Weld access S7, S8 (tie-ring stub and top-flange welds): removed by the bolted tie ring in 8.6.3; if a weld stays, three-face stub fillets and slot welds.
- Print orientation: S4 brackets Ry(+90) (flange face on the bed); S5 foot gusset Rx(+sg 90); S6 wingnut thread ridge trimmed to the skirt plane.
- Column a/b/c handedness: three near-wall patterns become one drilling pattern (mirror the seat and cleat side so all three columns drill alike), stamped a/b/c (Designer P-1).
- Capture lift 3.7 % short at mu 0.20 on the 17HS19-2004S1 (0.42 against 0.436 N m at 150 rpm): named for Sean to rule at the 8.6 gate; Designer pick is the 0.65 N m 60-long body of the same frame with its sheet values read, fallback capture at mu 0.15 with a grease interval. Arithmetic only; no motor test.
- Descent cleat joint sf 1.68 (Designer FIX 1): redesign bolted under ruling 11 (vertical plate on the tube centreline, 2 x M8 at pitch 50 gives sf 3.88 by the Designer's method) with no weld between plate and arm where a bolted joint carries it.
- Top-guide crush sleeves: `top_guide.column_bolts` [2, 14.2, 9.0], 14 OD sleeves (Designer FIX 2).
- Drill-ring nut-screw ligament 1.0 to the thread major: set `ring.nut_screw_pcd` and thread to the vendor Tr14x3 flange nut with ligament >= 2.5 (Designer FIX 3).
- Stop face 1.0 into the declared nut: boss bottom to z_S 1896.39, NEW `top_guide.stop_face_z` (Loftsman F2); this closes the 9.0 ring-to-boss item at 10.00.
- D5 B Step 7 keys written as one atomic set with `chain.H` 96 and `collet.slit_length` 89; re-pin tests/test_params_bom.py lines 525 / 526 (Loftsman F3).
- Home-switch trip face on the top-bracket washer plate; switch on slotted M2.5 set at fit-up; rewrite `liftsync.lever_free_gap`, `lever_r_tip` (Loftsman F4; Designer P-5).
- Coaxiality: draw the register tolerance (stand bore +0.10/0, holder 0/-0.10 dia) and restate entry [3] to the HIWIN catalogue figure (Loftsman F5). Entry [2] stays an allocation; no dial step.
- Smaller items: gusset sleeve 52 between walls (Engineer 6.6); load-cell seat upper hole 0.5 inside its zone (P-8); jackscrew M10x0.75 locknut drawn (P-4); 4 x M3 x 36 standoffs on the BOM (P-7); coupling sleeve printed or deleted (P-6); `frame_upper.top_tie_z` source text 2056.45; link-hole test name.
- Suite edits (tests/test_step8_parts.py): W4 `zone_filter` in the column frame (Topologist section 4 code); stop-set pair drill_ring | top_guide_x; head proxies for every mated hole (Topologist M1 to M9).
- Renders R-1 to R-7 (Designer section 2), including V7 rail-carriage-bracket-ring stack and V8 stabilizer plan.
- ASSEMBLY.md ICD rows (R2-16f, l, m, o) land and test_P10_every_key_in_concept_icd_table_exists is rewritten to read ASSEMBLY.md (B7-3 answered yes).

**8.6.3 Weld and print conversion (rulings 11, 12).** Each part gets its make method and, where metal stays, the reason. Rate each converted part once by arithmetic (W9) against its load.

| Part (qty) | Now | 8.6 target | Metal stays only if |
|---|---|---|---|
| column (3) | 60 x 60 x 4 tube, welded foot plate and top stub (M-7) | tube cut to length; foot bolted (printed CF-PC foot socket or through-bolted angles with crush sleeves, on the existing 8 x M8 slot-line pattern); top bolted to the tie ring | foot moment 255.3 N m exceeds a printed foot by arithmetic; then a bolted steel angle, still no weld |
| tie_ring (1) | welded S355 box, rolled 3 mm webs (M-8) | flat laser-cut plate ring 10 to 12 bolted to the column tops (Designer P-3), or printed segments each <= 300 | plate stays metal (OD 652 exceeds the print volume in one piece) |
| descent_arm (3) | flat-bar weldment arm, cleat, post (M-5) | bolted arm, cleat plate and post, or printed if N5 1852.90 N and 233.9 N m pass | N5 at the pad fails a printed arm; then bolted steel flats |
| drill_ring (1) | 6061-T6 plate 12, profile-cut, drilled, tapped | stays metal; profile-cut and drilled only | carries the drill and stall-up 402.61 N per screw on tapped M5; OD over 300 |
| stabilizer_ring (1) | 6061 plate 20 | stays metal; profile-cut and drilled | KRE32 M12 studs and link rods; OD over 300 |
| roller_carrier (3) | steel 10 | printed CF-PC after the KRE32 sheet sets the collar | stud bearing fails printed |
| anchor_block + cover (3 + 3) | 6061 machined, 7000 pair seat | printed CF-PC block and cover | stall-up 402.61 N or the bearing seat fails printed |
| loadcell_carrier (3) | steel, machined | printed CF-PC | N5 / 3 through the cell path fails printed |
| loadcell_seat (3) | steel L | printed CF-PC, 2 x M8 through the tube with sleeves | as above |
| top_guide (3) | 6061 one body (M-4) | printed CF-PC body, steel washer at the nut stop face | stall-up 402.61 N at the stop fails printed |
| descent_pad (3) | steel 40 x 15 x 12 | stays steel, cut and drilled flat bar | ring lands on it at N5 every capture (DN 47 add. (d)); wear face |
| coupling_sleeve (3) | bent 1 mm sheet | printed, or deleted under the drivers-locked-out rule | none |
| washer plates (6) | steel 3 x 40 x 40 | stay steel, cut flat bar | bolt heads bear on printed flanges |
| jackscrew (3) | Tr14x3 bar, ends turned | stays; buy with machined ends if offered | bearing journals |

`frame_upper.weld_sequence` goes VOID if the column and tie-ring targets hold; any weld left is listed in 8.7 with its reason.

**8.6.4 Rebuild, tests, cross-review, gate.** Rebuild the 8.6 parts (`freecadcmd build_parts/step8_build.py`), rerun the probe and the changed suite rows plus the 8.5 rows they touch, ratings in results/step8_ratings.json. One combined Loftsman + Topologist cross-review of the rebuilt package (placement, interference with head proxies, sidedness, print placement, rail-carriage stack). Gate to Sean: the M2 renders and the two Sean picks (install-core rule, motor), each self-contained in plain terms.

### Detail 8.7. Shop release

Tables plus one script check (8.7). The assembly order is rewritten under TDD in Step 8.75 P-4 (ruling 20). No qualification, inspection or verification-test steps.
- **8.7.1** `release_check.py` red first on an empty release: every built part in the BOM; cut list holds extrusion and stock cuts only (no rail rows; rails uncut); cut list fits `bom_stock_allocation.md` stock on hand; every printed part has orientation, bbox <= 300 and mass; printed share computed by part count; every drilled member has a template; every remaining weld has a reason line.
- **8.7.2** Tables: BOM (bought, cut, printed, with counts and spares: 0 rails, 2 blocks); cut list (30-6060 star members C 560, A/B 378, spare 30 x 30, tube, flat bar); print list (part, qty, orientation, bbox, mass, printed share); drilling templates (one column pattern, plywood per DOCX 4.1 match-drilled through the assembled base, star members); weld list (expected empty or each with its reason).
- **8.7.2 assembly order:** the build sequence with the load and unload sequence under the lead-only hold (drivers locked out, enable lamp off, before any reach under the ring or into the mesh), load-cell cable route from the three anchors to the box beside foot c, descent pads shimmed coplanar at fitting.
- Block-out r3 replaces block-out r2 (docs/blockout/blockout_2026-12-07.md); r2 rows 12, 13 (cut rail runs) are dropped.

### Detail 8.75. Process repair (Quinn, 2026-12-09; ruling 20)

The Manager opens this step. Each item states what the record shows and what closes it.

**P-1 CAD under LLM-PLM.**
- Record: build_parts/step8lib.py builds each part from Part primitives (makeBox, makeCylinder, extrude, cut), `export_part` writes output/step8/<part>.step and closes the document unsaved. parts_cache/step8/ holds JSON only. step8_build.py builds all 33 parts in one script. No PartDesign Body, no per-part FCStd, no preflight_check, no assembly FCStd. The step8lib docstring cites LLM-PLM 7.6, but 7.6 relaxes feature detail in the exploratory pass, not the toolchain, and 8.6 was the production pass. Step 7 had assembly FCStds (output/jig_assembly.FCStd, parts_cache/assembly/).
- Likely root cause: step8.5_designer_exploratory_gate.md line 23 says "FreeCAD is not installed on this machine (the `freecadcmd_path()` candidates in build_parts/common.py are absent)". `freecadcmd_path()` (common.py line 26) checks two hard-coded folders only. Measured 2026-12-09: FreeCAD 1.1.4 is at D:/Program Files (x86)/bin/freecadcmd.exe (flat install layout, not on PATH); neither candidate matches it. After that run, STEP-only became the habit even where freecadcmd was found.
- Fix the finder first: `freecadcmd_path()` also checks `shutil.which("freecadcmd")`, the FREECADCMD environment variable, and the winget and Program Files install folders for any FreeCAD 1.x, on every drive, including the flat "Program Files*/bin" layout; it raises with the folders it searched rather than returning None. A test covers the miss. No agent writes "FreeCAD is not installed" without listing the folders it searched.
- Convert every released part to a PartDesign::Body in its own FCStd (one script, one part, one FCStd; step8lib stays as the shared helper), with preflight_check before any rebuild (LLM-PLM 5.2). FCStd files live on the D: scratch drive behind a junction (LLM-PLM section 4, cloud-synced roots) if OneDrive size is a problem.
- Write an assembly script that builds output/step8/jig_assembly.FCStd from App::Links with placements checked against a ledger, plus the poses Quinn needs to review (load, start, capture_end, park, top_stop). STEP is exported from it.
- Done when: each converted part's volume and bbox match its parts_cache/step8/<part>.json within 0.1 %; Quinn can open the assembly FCStd, change a sketch dimension in one part, and the next build's preflight reports the divergence instead of overwriting it. The Loftsman and The Topologist cross-review the converted parts (geometry cross-review rule, A.4 step 2).

**P-2 One test plan for the jig.**
- Record: since Step 2 there is no test plan written to the end product. Contracts were step-scoped and rewritten at each step: A4-1 to A4-4 (8.3), a 170-test CAD suite on stubs (8.4), "8.5 suite rows", 54 ids retired with 11 re-pin groups and 67 new ids (8.6.2), re-pins again at 8.6.4 and 8.6.5, and 468 ids by the 8.6 close. Checks are spread across eleven pytest files, blockout_check.py, step2_check.py, step82_check.py, step83_audit.py, release_check.py and its own 40-case test file. method/tdd_method.md "On Test Count": "Avoid creating 5 tests for this document and 10 for this document ... it should be dedicated to the support of that single deliverable."
- Write research/sean/jig_test_plan.md, one plan for the released jig: geometry and interfaces, clearances at every pose, ratings, stroke and capture, print budget, stock use, the release tables and the assembly order. Each test traces to research/quinn/gameplan.md Scope (work order), a Quinn ruling, a Design Note or a cited source (A.10 item 2).
- Map every existing check id and pytest id to a plan row, or retire it with its reason. Step scripts stay as the means of running plan rows, not as separate contracts.
- The Software Engineer reviews the plan; it runs red first on stub parts. From then on, step closes report plan rows. Re-pinning a plan value needs a Design Note naming who ruled.

**P-3 Manager bookends and accumulator.**
- Record: no Manager open or close file for 8.1 to 8.7 (last bookends: step2_manager_open.md, step2_manager_close.md; step_replan_manager_open.md for 8.0). research/sean/accumulator.md was last updated 2026-12-05 at the Step 2 close and has no entries for 8.0 to 8.7.
- The Manager opens and closes 8.75 and every later step (A.4 steps 1 and 7). At the 8.75 close the Manager writes accumulator entries for 8.0 to 8.7 from the cr_scratch record, per persona.

**P-4 Shop release under TDD.**
- Record: Document Structure and Detail 8.7 exempt the release ("no prose and no TDD writing stages"). The release carries an assembly order and a load and unload sequence under the lead-only hold that a person follows at the bench. That is a reader-facing deliverable (A.4 TDD precondition; A.10 item 7).
- The release tests sit inside the P-2 plan, including comprehension tests: someone who knows the shop but not this design can build from the release cold; every internal code (W4, S6, DN numbers, part ids) is defined or removed. Outline the assembly order and validate it against the plan before it is written. The Designer and The Fact-Checker review it in Wave 2. release_check.py stays as the scripted subset.

**P-5 Evidence in the repo.**
- Record: the 8.6 close and 8.7.3 cite logs on D: only (D:/Unleashed Robotics/_scratch/cutjig/open4/e867, e871). Quinn's checkout cannot verify those claims.
- Copy the summary lines each gate claim rests on into the cr_scratch report or a results/ JSON. Raw logs stay on D:.

**Gate:** Sean, with a one-line note to Quinn's gameplan when 8.75 closes, naming the release files changed (Quinn's Step 12.5 reads release/ at 9f00b2c) and the FCStd paths.

### Detail 8.8. Close

The Manager reruns every 8.x check (step8 suite, release_check.py, ratings) and full pytest from the D: venv; Quinn's EXPECTED-RED rows (T-057, T-058, T-061 to T-064) stay rowed until Quinn's session lands B8-1 and B8-2. Accumulator entries, push, gate to Sean.

---

## Context Recipes

| Step | Agent | Files / Excerpts |
|------|-------|-----------------|
| 8.6.1 | The Engineer | this gameplan (rulings, detail 8.6), params.yaml `guide.*`, `top_bracket.*`, `bottom_bracket.*`, `jackscrew.*`, `ring.position_above_tip`, `stabilizer.position_above_tip`; build_parts/ring_brackets.py, frame_upper.py, lift_stack.py; research/quinn/sketch3d/out/solids_<pose>.json; QDN 27 (research/quinn/gameplan.md, grep "^\*\*27\.") |
| 8.6.1 | The Software Engineer | detail 8.6.1 suite list, tests/test_step8_parts.py, tests/probes/probe_step8_parts.py, method/tdd_method.md |
| 8.6.2, 8.6.3 | The Engineer | detail 8.6, step8.6_designer_exploratory_gate.md sections 3 to 6, step8.6_loftsman_cross_review.md section 5, step8.6_topologist_cross_review.md sections 1, 2, 4, 6, step8.4_engineer_work_order.md section 1.2 rows 14 to 31, build_parts/step8_ratings.py, params.yaml keys named in detail 8.6 |
| 8.6.4 | The Loftsman, The Topologist | rebuilt output/step8/ STEPs, parts_cache/step8/, results/probes/step8_parts.json, results/step8_ratings.json, params.yaml keys the parts read, jig3d_start.step, this gameplan detail 8.6 |
| 8.6.4 | Sean (gate) | docs/renders/step8.6/ PNGs, the gate list (two picks), ratings table |
| 8.7 | The Engineer, The Software Engineer | params.yaml, bom_stock_allocation.md, parts_cache/step8/, results/step8_ratings.json, docs/blockout/blockout_2026-12-07.md, Step12.4_3D_Handoff.docx section 4.1, ASSEMBLY.md, this gameplan detail 8.7 |
| 8.75.1 | The Engineer | build_parts/common.py lines 20 to 36, supplements/llm_plm_cad.md 5.2.1, method/tdd_method.md principle 9, step8.5_designer_exploratory_gate.md line 23 |
| 8.75.2, 8.75.3, 8.75.6 | The Software Engineer | this gameplan (rulings, Details 8.6 to 8.75, Echo Site Registry), method/tdd_method.md, operational guide A.10, step8.4_engineer_work_order.md, params.yaml, results/*.json, release/, tests/ (names and docstrings), step8.75_se_inventory.md, step8.8_test_triage.md |
| 8.75.4, 8.75.10 | The Software Engineer | jig_test_plan.md rows F, O, T; parts_cache/step8/*.json; tests/probes/probe_step8_parts.py, probe_lib.py; LLM-PLM 2.4, 2.5, 7.1 |
| 8.75.5 | The Engineer | closes 8.6 and 8.7 (step8.6.4_engineer_review_close.md, step8.6.6, step8.7_engineer_release.md), D: logs open4/e867, e871, results/*.json |
| 8.75.7 | The Software Engineer (fresh), The Fact-Checker | jig_test_plan.md, primary sources named in its Source column, tdd_method.md, operational guide A.10 |
| 8.75.8, 8.75.11, 8.75.12 | The Engineer | LLM-PLM 2.1 to 2.7, 5.2, 7.4, 7.5; parity test; step8lib.py and the part module; parts_cache/step8/<part>.json; assemble_lib.py; results/probes/step8_sweep.json |
| 8.75.9, 8.75.17 | The Loftsman, The Topologist | converted FCStds, `pd_*.py`, results/probes/step8_fcstd.json, output/step8/*.step, jig_assembly.FCStd, jig3d_start.step |
| 8.75.13 to 8.75.15 | The Engineer, The Software Engineer, The Writer, The Editor | jig_test_plan.md rows O and T, release/*.md, release_check.py, step8.7_engineer_release.md, supplements/writing-guides/*, signs_of_ai_writing.md (Editor) |
| 8.75.17 | The Designer, The Fact-Checker | rewritten release/, jig_test_plan.md, params.yaml, bom_stock_allocation.md, STEP/FCStd |
| 8.75.19, 8.75.20 | The Manager | this gameplan, research/sean/cr_scratch/step8.75_manager_open.md, all step8.75_* reports, step8.* reports, research/sean/accumulator.md |
| 8.8 | The Manager | this gameplan, 8.6 and 8.7 outputs and checks, research/sean/accumulator.md |

---

## Progress Log

| Step | Date | Notes |
|------|------|-------|
| 0 | 2026-11-24 | Gameplan drafted and approved by Sean (archive Progress Log). |
| 1.0 | 2026-11-25 | Harness and batch 1 closed; approved (DN 21). |
| 1.1 | 2026-11-25 | S1 r4 accepted; closed and approved (DN 24, 26). |
| 1.2 | 2026-11-25 | S2 r5, S1 r7 accepted; closed and approved. |
| 1.3 | 2026-11-27 | S3 r7, S1 r8, S2 r9 accepted; closed and approved. |
| 1.4 | 2026-11-29 | S4 r2 accepted; closed and approved. |
| 1.5 | 2026-12-02 | S6 r5 with S1 r14, S2 r14, S3 r12, S4 r6 accepted; approved (DN 43, 44). |
| 2 | 2026-12-05 | Lift decision record accepted; 2.R and 2.L done; closed and confirmed (DN 47 to 52). |
| 1.6 | 2026-12-07 | S5 stopped at r2 and superseded by the 12.4 handoff (DN 54, 55). |
| 3 to 7 | 2026-12-07 | Superseded by Steps 8.2 to 8.8 (DN 55). |
| 8.0 | 2026-12-07 | Re-plan from Quinn's 12.4 handoff; STOP RP-0 answered (DN 55). |
| 8.1 | 2026-12-07 | Block-out r2 released for rough cut (DN 56). |
| 8.2 | 2026-12-07 | Five sketch records frozen; W restated 63.67 kg; batch 7 sent (DN 57). |
| 8.3 | 2026-12-07 | params.yaml promoted (274 key rows); pytest 740 / 670 / 70, every new red rowed; batch 8 drafted (DN 59). |
| 8.4 | 2026-12-07 | Work order 31 rows, merges M-1 to M-9, suite 170 collected red on stubs; D1 to D7 ruled (DN 60). |
| 8.5 | 2026-12-08 | Base and stand closed: renders R1 to R6 accepted, ratings stand 3.78, wedges 2.58, core 4.54 (DN 61). |
| 8.6 | 2026-12-08 | Exploratory build 176 / 179 green; motor 17HS19-2004S1 DECLARED; Designer, Loftsman, Topologist reviews FIX (step8.6_*). |
| 8.6 close | 2026-12-09 | Gate passed by Sean at 93550ae: suite 468 / 468, lowest SF 2.049 (column foot), print 297.1 h of 300, swept least gap 10.0 mm; Design Notes 63 (f) to (k). |
| 8.7 | 2026-12-09 | Shop release passed by Sean at 9f00b2c: release/ tables, release_check red then green, Software Engineer review FIX applied, descent arm as plate + bolted post (DN 63 (l)); suite 489 + 40 green. |
| 8.75 open | 2026-12-09 | Manager open step8.75_manager_open.md; W1 six spawns; C-1 finder cause is a non-PATH D: install, not winget. |
| 8.75 close | 2026-12-11 | Manager close step8.75_manager_close.md: NOT READY, five items open (plan source gate re-grade, outline validation sign-off, evidence refresh, F-16 and F-17 tests, post-fix re-checks); gate pending Sean. |
| compaction | 2026-12-08 | Gameplan compacted and re-planned on Quinn's authority: rulings consolidated; one uncut 1200 rail per column; no qualification testing; welding minimised; printed share high; batches 7 and 8 answered; archive research/sean/archive/gameplan_2026-12-08.md; report step8_compaction_report.md. |

---

## Design Notes

Rulings in force, one line each. Number in brackets is the archive Design Note. Superseded notes are in the archive only.

- [24 Quinn / Q-1128] Test runs: checks only on what changed; full pytest at the close.
- [31] Lift nut floats on three shoulder screws on the drill ring (float 0.5, play 0.05; `ring.nut_mounting`).
- [45 (6)] At least six NEMA 17 and three NEMA 23 on hand.
- [46 D4] Loaded lift 7.5 mm/s; rapid only with the ring unloaded.
- [46 D5 B] Three descent pads, frame-mounted; capture ends on the pads.
- [46 add. (a)] Homing runs at full current.
- [46 add. (c), (e)] Firmware retract current limit, checked against F_bind 300 N; powered retract frees 300 N.
- [46 add. (f)] A retract never carries the core.
- [47 add. (d)] Every capture lands on the pads at full current; pads and feet rated to N5 each cycle.
- [47 add. (e)] Shop hook height ruled by Sean; current value `install.hook_height_min` 3316.86 z_S.
- [48] Load-cell mounting provision only: one cell under each anchor; cell, electronics and signal processing are the user's; fillers for running without cells.
- [48 add. D2, 50 add.] Load-cell seat bolted through the column tube (2 x M8, sleeves), no welding; carrier bolted to the anchor block flank; cells fitted with the carrier unbolted.
- [55 (2)] Quinn's 12.4 layout is the geometry of record; S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 frozen as history.
- [55 (4)] One HGH15CA per stabilizer carriage (now ruling 6).
- [55 (6)] Load-cell box screwed to the plywood beside foot c.
- [55 (7)] Power-off hold: self-locking lead screws plus an enable lamp; park pin, block, flag and switch dropped.
- [55 (8)] Gear guard deleted; drivers-locked-out rule in the assembly order.
- [55 (10)] Plywood holes match-drilled through the assembled base.
- [56] Block-out r2 released for rough cut, except rail rows 12, 13 (void under ruling 4).
- [58 (e)] pytest runs from the D: venv.
- [58 K-2, K-3] `material` leaves are `material_grade`; saw cuts C 560, A/B 378 in whole mm.
- [59 (a)] params.yaml carries the 12.3 and 12.4 keys and is the geometry of record.
- [60 (a)] Work order (31 rows, merges M-1 to M-9) and tests/test_step8_parts.py govern 8.6; merges M-5, M-7, M-8 re-opened by ruling 11.
- [60 (b) D5] Collet: full-length cone at `cone.alpha` 10, `collet.length` 96, `collet.cone_length` 96.
- [60 (c) D7] Wingnut span 230 governs; clamp torque from the tommy bar.
- [60 (d) D1] Bottom-bracket box top lowered to clear the 95 motor keep-out (built 47.0 down); the 8.6.1 bracket redesign keeps the keep-out clear.
- [60 (d) D2] Drive top end (bevels, pinions, support boxes) gets its own step after 8.6; `ring.support_box_holes` stay ASSUMED until it runs.
- [60 (d) D3, D4] Tray and drain plug deleted; G2 flange pocket closed as a sketch item.
- [60 (e)] Lift motor frame to NEMA ICS 16, body length open, rear keep-out 95; model 17HS19-2004S1 DECLARED at 8.6.
- [61 (b)] PZRT 3030 M6 roll-in T-nut ASSUMED to meet the >= 2045 N pull-out on the stand pad joint; no pull test (ruling 10).
- [61 (c)] Load-cell cable entry: 3 cell leads + 1 supply, one M20 gland.
- [61 (d)] Stand bolts M6 x 22, wedge bolts M6 x 16; `collet.core_seat_width` 5 (core axial SF 4.54 at 10 MPa ASSUMED).
- [62 (a), Sean 2026-12-08] Build constraint: Sean builds the jig in a basement in about one month. Processes: 3D printing (CF-PC, 300 mm), drill press and hand tools, a mill or lathe. Welding very difficult (ruling 11). No outside services: no laser, waterjet or profile cutting, no vendor machining. Every part is printed, bought off the shelf, or simple drill-press / mill / lathe work from buyable stock; per-part process, stock, tools and hours reported against the month.
- [62 (b), Sean 2026-12-08] Drill ring and stabilizer ring: saw-cut, drilled bar-stock spiders or triangles, with printed segments only where shape matters (no profile-cut plate); drill ring rated at N5. Tie ring: bolted members or printed segments, no laser-cut plate. Overrides the 8.6.3 targets for tie_ring, drill_ring and stabilizer_ring.
- [62 (c), Sean 2026-12-08] Collet stays L 96 (DN 60 (b), ruling 9); the 64.0 install shortfall closes by feeding the core top up into the drill bore at load (S-2); `upper.park_z` rule rewritten, no geometry change. A round-1 short-collet (L 32) build is withdrawn.
- [62 (d), Sean 2026-12-08] Lift motor 17HS19-2004S1 kept (S-1): capture lift rated at mu 0.15, held by a grease rule on the Tr14x3 nuts (KP2K-30, every 500 cycles); unloaded rapid capped at 450 rpm. Arithmetic only (ruling 10).
- [62 (e), Sean 2026-12-08] Gland count 3 + 1 DECLARED; PZRT T-nut ASSUMED (DN 61 (b)). 3D model shown with every geometry decision (viewer: _scratch/cutjig/view3d/).
- [63 (a), Sean and Quinn meeting 2026-12-08] 8.6.1 round 3 layout is the direction (research/sean/cr_scratch/step8.6.1_engineer_layout.md section 8): columns at R 311 (pending Quinn's one-line confirmation, ruling 3), tie ring at the 1540 column tops in printed segments with an r 290 opening, printed towers on the column tops carrying the lift rail top and the top guide; stroke 625, capture 500.
- [63 (b)] Collet `collet.length` 112 ("a bit taller", Quinn; Sean picks 112); supersedes 96 in DN 60 (b) and DN 62 (c); core still fed into the bore at load.
- [63 (c)] Base: a T frame of whole 30-6060 that all three columns bolt to (crossbar through columns a and b, stem to column c, stand on the stem at the axis), replacing the star, node wedges and foot gussets (ruling 8 form).
- [63 (d)] Rings joined by 3/4 in Sch 40 PVC pipe on hand (Sean confirmed; ASTM D1785 OD 26.67, wall 2.87) in place of the three M8 link rods.
- [63 (e)] Joints use the printed 8020-14089 Qmod bracket (docs/reference/8020_bracket_v2_good.step) or stock 8020 brackets in place of milled blocks wherever possible; each machined part kept only with its reason. Source: research/sean/notes/2026-12-08_quinn_meeting.md.
- [63 (f), Sean 2026-12-08] 8.6.1 close (research/sean/cr_scratch/step8.6.1_engineer_close.md): T frame crossbar 952, stem 644, whole; column foot on a printed saddle rated SF 2.40 with the N5 axial credit (1.93 moment only; the moment exists only under N5); PVC ring links two 3/4 in Sch 40 pipes per position (SF 3.07); foot moment 285.7 N m and cleat moment 266.7 N m at R 311.
- [63 (g), Sean 2026-12-08] One CF-PC printer for the build. Print budget about 300 machine hours including collets, which leaves time in the month for reprints.
- [63 (h), Sean 2026-12-08] Upper park raised 5.16 mm: park_z 947.84 to 953.00 (z_A), equal to the class 2 start (stop.start_z max 953); capture_end 322.84 and capture 500 unchanged; stroke 625 to 630.16; bore feed 30 to 24.84. Clears P10 (D-3). Quinn may veto; Sean handles it then.
- [63 (i), Sean 2026-12-09] 8.6.4 review close (research/sean/cr_scratch/step8.6.4_engineer_review_close.md): tie arcs 2, 5, 8 become printed bridge arcs outboard of Quinn's motors and hood (B1 (ii); 10.0 mm clearance, 50.3 N/mm); descent cleat on the hollow 30-6060 becomes a 60 mm steel cleat block on the arm plate with 4 M8 through-bolts at 40 pitch (B3; built 8.6.5 as 110 tall from 110 x 35 flat bar, 4 M8 on one line at s 311 clear of the T-slot openings, z_S 1106 / 1146 / 1176 / 1196, SF 2.286 DERIVED); t_joints bought as stock 8020 joining hardware in place of printed parts (-17.0 h). B2 (Sean 2026-12-09): rail layout as built (stabilizer block on the t +15 rail, lift block on t -15, one HGH15CA per carriage, ruling 4 and 6 unchanged); the stabilizer-block conflicts with the arm, load cell and cleat nuts are cleared by moving those parts.
- [63 (j), Sean 2026-12-09] Load cell, seat and carrier shifted 41 mm outboard in t on all three columns (`loadcell.cell_shift` [41, 41, 41]) to clear the stabilizer block, bottom bracket and cleat block >= 10 with the rails as built; Quinn's cell box moves with them. Sean accepts; one line to Quinn (research/sean/cr_scratch/quinn_message_2026-12-09.md).
- [63 (k), Sean 2026-12-09] 8.6 Designer gate (research/sean/cr_scratch/step8.6.5_designer_gate.md): rings: a bar-triangle redraw per DN 62 (b) was tried and withdrawn by Sean the same day; the annular plates stay (drill ring OD 460 x 12 with D260 bore, stabilizer ring OD 330 x 20 with D200 bore), a departure from DN 62 (b) that Sean accepts; t_joint is the bought 8020-14089 corner bracket (Sean confirms the SKU, DECLARED).
- [63 (l), Sean 2026-12-09] 8.7 shop release (research/sean/cr_scratch/step8.7_engineer_release.md): descent arm becomes a 20 plate with a separate bolted post (was one piece with a 96.86 tall post milled from a 120 x 70 x 165 blank, about 6.5 h each); redraw, rerate, rebuild, and the release tables follow.
- [63 (m), Sean 2026-12-09] Triage defects (research/sean/cr_scratch/step8.8_test_triage.md): D-1 holder collar r 76.2 is inside the wingnut plate hole r 82.5, so the wingnut cannot lift the holder off its 10 deg cone; collar.od grows 152.4 to 181.3176 (the +2 dr growth the 8.6.1 write gave nut.plate_hole_dia), holder rebuilt in the 8.75 conversion, test_A1 rewritten. D-2 collets are built to the params rule (chamfer 4.15 to 10.5 by size, bore lip 1.0), not the 2.5 clamp in step8_collet; all 7 collets regenerate and the print plan reruns.
- [63 (n), Sean 2026-12-09] 8.75 defects answers (research/sean/cr_scratch/step8.75_engineer_defects.md; 3D _scratch view cutjig_3d_8.75_tight_gaps.html): S-1 bottom-bracket bolt heads 6.0 / 6.95 mm to the anchor block and cover accepted as a named exception to g_min 10 (rail-guided path); S-2 jack screw 7.5 mm to its own D29 ring pass hole and 8.0 mm to the nut shoulder-screw heads accepted as built (named exception); S-3 tower skirt 18.5 to 17.5, tower prints 299.0; S-4 capture room (500.00 against 500) and lift-block rail-end margin (5.00 against 5) get positive margin, options to Sean with numbers; S-5 the four N5 descendants (icd.stop_rating, icd.column_foot_moment, descent.cleat_moment, descent.post_tip_moment) and the upper.metal_stop band text re-roll to N5 1832.41 (arithmetic from DN 63 (m)/8.75 item 3).
- [63 (o), Sean 2026-12-09] S-4 and release gaps (research/sean/cr_scratch/step8.75_engineer_capture_margin.md, step8.75_engineer_outline.md): capture margin by lowering the jack-screw anchor stack 5 mm (jackscrew.anchor_z 1042.94 to 1037.94, bar 836.72 to 841.72, new guide.capture_margin 5; capture 505.00; park, stroke 630.16, bore feed and stop pads unchanged; Quinn's anchor top 1153.99 to 1148.99, one line to Quinn); rail-end margin by raising the lift rails only 5 mm (guide.lift_rail_z [589.5, 1789.5] z_A, tower.rail_overrun 249.5; end gap 10.00); OPEN-1 the ring group rests on the stop sleeves between the blocks going onto the rails and the lead screws engaging; OPEN-2 isolator, lockout tag, three motor drivers and their supply go into the BOM as bought parts with standard or model declared.
- [63 (p), Sean 2026-12-09] Plan-revision questions (research/sean/cr_scratch/step8.75_se_plan_revision.md): collet top wall floor 2.0 mm (five 0.4 perimeters); where the D-2 rule chamfer would thin the wall below 2.0 the chamfer is cut back to hold 2.0, the rule stands elsewhere. BOM electrics (K-17): three of Sean's step-stick drivers (model named at the bench, Vref 0.75 V, owned), a 24 V DC supply sized for 3 x 2.0 A, a 2-pole DC-rated isolator with a lockout hasp, and a lockout tag. New key descent.pad_coplanar_tol 0.05 mm (straightedge and feeler check at fitting). Hand-tool access rule kept (access.head_clear_radius 25, key_sector_deg 60, key_arm_length 150) and checked on the 8.x fastener heads; failures come back to Sean as a named list. OPEN-1 corrected: the stop sleeve is only Quinn's OD 50 layout envelope at the top stop (finding F20), so the ring group rests on three cut wood blocks on the base, one per column, from the blocks going onto the rails until the lead screws engage (supersedes the stop-sleeve answer in 63 (o)). Orchestrator note: C-07 ring-to-boss is 11.0 per params top_guide.stop_face_z and the sweep; the 10.00 in Detail 8.6.2 is the older figure.
- [63 (q), Sean 2026-12-09] Assembly instructions are not the priority. Assume two people handle the heavy pieces by hand when needed; no assembly fixture, prop design or special tool is required beyond ordinary shop items. The release assembly order stays a short numbered sequence: it keeps the safety sequence (drivers locked out, enable lamp off before reaching under the ring or into the lead-screw zone), the T-nuts-before-brackets order, and the wood blocks under the ring group; the plan's assembly-order rows (O, T) and cold-read questions shrink to that scope, and gaps outside it close as not required.
- [63 (r), Sean 2026-12-10] Load cell after the S-4 apply (3D: _scratch/cutjig/view3d/cutjig_3d_8.75_loadcell.html): the carrier went down 5 with the anchor stack and ran 5 mm into Quinn's load cell (5,435 mm3) and foot (7,690 mm3). Sean: raise the carrier back 5 so it sits on the cell top (z 1093.99) as before; the load-cell seat, cell, foot and clamp strip stay. The anchor stays 5 lower (capture 505.00). The carrier-to-anchor joint is re-fitted to the 5 mm shift by the Engineer (named in the report). Rebuilds of PartDesign FCStds whose params slice carries loadcell.carrier_bolt_z or the moved jackscrew keys are authorized (STEP8_PD_REBUILD=1, logged). Orchestrator finding: the sweep did not report this interference; the cause is to be found and fixed so the sweep fails on any solid overlap between our parts and Quinn's.
- [63 (s), Sean 2026-12-10] Load-cell seat upper clamp bolt (z_S 1044.99, 3D: _scratch/cutjig/view3d/cutjig_3d_8.75_seat_bolt.html): the M8 tap hole sits at shelf height, so it is blind, 21 deep (20 leg plus the 1.0 tool overshoot into the shelf). Sean: keep 21. Geometry unchanged; the lower bolt (z_S 984.99) stays through the leg.
- [63 (t), Sean 2026-12-10] Plan revision questions (research/sean/cr_scratch/step8.75_se_plan_revision2.md section 6): (1) the lift-block rail-end gap minimum 10.00 stays the test constant `LIFT_END_GAP_MIN` (no params leaf); (2) no tower print margin: P-12 tests fit within `printed.envelope_max` 300 only; (3) overlap tolerance stays 1.0 mm3 (`overlap_rules.TOL`) until the Loftsman review of the top-guide relief overlap (+0.848 mm3) and slivers, then tighten toward 0.01 mm3; (4) T-06 and T-07 (drilling templates as fixtures) stay retired under DN 63 (q); (5) the 7 ratings outside `RATINGS_DUE` get tests (Orchestrator default under TDD).
- [63 (u), Sean 2026-12-10] The three home switches (Quinn's microswitch on top_guide.switch_tab) and a padlock for the isolator hasp are on hand: bom.md lists both owned, buy 0; open items OI-3 and OI-4 closed. The isolator still has no mount in the model (assembly step 23 places it beside the cell box).
- [63 (v), Sean 2026-12-10] Wave 2 decisions (3D: _scratch/cutjig/view3d/cutjig_3d_8.75_decisions.html). (1) Wood blocks: three blocks about 60 x 60 x 470 on the plywood under the stabilizer ring at 210, 330 and 250 deg, trimmed in place; the ring group sits on them with the stabilizer ring underside 489 above the floor (minimum 482.4, the capture-end height; drill ring 6.6 over the descent pad tops); step 15 sets the ring group down on them (Designer BLOCK-1). (2) Electrics: one shop board wood-screwed to the base plywood beside the load-cell box (free area x 225 to 440, y -330 to -250); isolator, 24 V supply and the three drivers screw to it; BOM gains the board and screws (Designer BLOCK-2). (3) STEP/DIR source: Sean's own controller, listed owned, not modelled. (4) Stand flange bolts: the 4 outer bolts at (+-15, +-65) are buried in the receiver; `base.stand_node_bolts` drops to the 4 inner positions, BOM 8 to 4, tipping check re-run at 4 bolts (Loftsman B-1).
- [63 (w), Sean 2026-12-10] Stand-bolt tipping at the 4 inner bolts: SF 1.88 accepted as a named exception to `rating.sf_min` 2.0 (row R-17). The T-nut pull-out 2045 N under it is ASSUMED. The exception covers SF 1.88 and above.
- [63 (x), Sean 2026-12-11] Electrics: "Quinn and I will handle the electric boards and power supply, leave bocks and BOM for them but don't include them in 3d Design for now." The release keeps the BOM rows and a reserved block 220 x 220 on the plywood (x 227 to 447, y -390 to -170); the 3D design carries none of it. Wire, cable and connectors are on hand (BOM row, buy 0).
- [63 (y), Sean 2026-12-11] (1) Ruling 21: tell Quinn the stand is fastened, save the bolted configuration (git tag `stand-bolted-2026-12-11`), and work on a saddle until Quinn answers. (2) Wing nut pads stay as printed; the `nut.pad_overlap_min` floor drops to the built value 1.3 mm3. (3) 8.75 gate not passed: Sean asked why the load cell and descent arm on leg c differ from legs a and b.
- [63 (z), Sean 2026-12-11] All three legs are copies of leg b (column azimuth 30): every handed part on legs a and c is leg b's part rotated 120 and 240 degrees about the jig axis (load cell, seat, carrier, descent arm, post, pad, cleat block, bottom bracket, anchor block, drilling). Landing pads move to azimuths 124, 4, 244 (120 degrees apart); `step8col.SIDE_SEAT`, `SIDE_CARRIER`, `SIDE_ARM`, `ARM_SIDE` are -1 / -1 / -1 / +1 on every column. Supersedes the Quinn layout sides for these parts (research/sean/cr_scratch/step8.75_engineer_symmetry.md).
- [63 (aa), Sean 2026-12-11] Saddle and print hours. (1) Saddle: "Build it". Saddle 2 (two printed CF-PC halves on the stem side faces, a hand-slid hold-down bar in each tower, key peg in the +x half) goes into the design as `research/sean/cr_scratch/step8.75_designer_saddle2.md` has it; the 4 x M6 x 22 floor bolts, their 4 T-nuts and the heads `head_stand_0` to `head_stand_3` go; the stand comes off and on by hand with no tool and no loose part. (2) Print hours: "Tie segment fill": `tie_seg` solid zone 25.0 to 10.0 cm3 in `build_parts/print_plan.py`; the 300 h cap stays at 300 (not raised). Saddle halves and bars go on the print plan (research/sean/cr_scratch/step8.75_engineer_saddle_build.md).
- [63 (ab), Sean 2026-12-11] PLA material. Quinn's design direction (research/quinn/gameplan.md, current-step line, 2026-12-11: material PLA default, CF-PC on all gears and the 3 support boxes) applies to the jig parts: asked "Does Quinn's PLA-default material direction apply to our jig parts too?", Sean answered "Ours too". Every printed part on Sean's side (12 part types, no te_ part) moves from CF-PC to Prusament PLA on the Prusa XL; no CF-PC part stays on Sean's side. Properties are the Prusament PLA datasheet v1.1 values in `printed_pla.*` (E_xy 2300, yield_xy 51, yield_z 17 interlayer adhesion, density 1240, HDT 55 C, 25 C over the 30 C design temperature); E_z 1300.4 is ASSUMED at the CF-PC Z/XY ratio; the CF-PC `printed.*` keys stay for Quinn's gears. Creep is out of scope (DN 63 (aa)); ratings use short-term properties (creep and load duration factors 1.0). Reruns: every rating still reaches 2.0 (lowest new SF 2.331); print plan 298.3 h (unchanged, cap 300); BOM filament line Prusament PLA 1 kg spools. Report: `research/sean/cr_scratch/step8.75_engineer_pla.md`.
- [N3, 60 (d)] No literature review for detailed design.
- [compaction] Batch 7: B7-2 stiffness closed, one block; B7-3 ASSEMBLY.md is the ICD authority, test_P10 rewritten to read it; B7-5 "segments". Batch 8: B8-1, B8-2 fixed on Quinn's side; B8-3 `icd.mass_target` retired.

---

## Echo Site Registry

Values on the built 8.75 state (2026-12-11). Authority is params.yaml unless stated. z_S = z_A + 81.05. Rows marked RETIRED are kept one line so a reader meets the old figure and its replacement together.

| Value | Authority | Status |
|---|---|---|
| Travel **630.16** built (park to capture_end), **625** minimum (load to capture_end); capture **500**, room **505.00** | `guide.stroke`, `upper.park_stroke` 630.16 (DN 63 (h)); `core.length_capture` 500; `guide.capture_margin` 5 (DN 63 (o)); ruling 5 | DECLARED / DERIVED |
| Pose ring offsets built: load **+125**, start **0**, capture_end **-500**, park **+130.16**, top_stop **+135.16** (Quinn's solids hold park +125, top_stop +130) | `step8col.POSE_DZ`; `step8lib.park_dz` = `upper.park_z` 953.00 - 947.84 = 5.16; `results/probes/step8_sweep.json` `dz_range` [-500, 135.16] | MEASURED |
| Datum A **81.05** above the floor | `jig.datum_a_above_floor` | DERIVED |
| Columns **R 311** at a **150**, b **30**, c **270** deg; whole 30-6060 **1540**, top z_S **1621.05**; towers to z_S 1902.55 (tower total **299.0**, skirt **17.5**) | `frame_upper.radius`, `frame_upper.column_length`, `frame_upper.column_top_z` 1540 z_A, `tower.height_total`, `tower.skirt`; azimuths `step8col.COL` (no `jackscrew.angle` key); ruling 17; DN 63 (a), (n) | DECLARED / DERIVED |
| RETIRED: columns R 290, 60 x 60 x 4 tube, top z_S 2056.45 | ruling 3 text; ruling 17 and DN 63 (a) replace them | RETIRED |
| Tie ring **r 290 to 347**, 12 thick, **9** printed CF-PC arcs, z_S 1609.05 to 1621.05 | `frame_upper.tie_plate_r_in`, `tie_plate_r_out`, `tie_ring_thickness`, `tie_segments` | DECLARED / DERIVED |
| RETIRED: tie ring r 200 to 326, z_S 2056.45 to 2106.45 | DN 63 (a), (i) | RETIRED |
| Jack screws **r 205**, Tr14x3, bar **841.72**, anchor stack `anchor_z` **1037.94** | `jackscrew.pitch_radius`, `jackscrew.bar_length`, `jackscrew.anchor_z` (DN 63 (o)) | DECLARED / DERIVED |
| Rails: **six** uncut HGR15 1200 (4 kit + 2 ordered 2026-12-08), two per column on the inboard face, s **266 to 281** at R 311; lift rail t -15, stabilizer rail t +15; lift rails z_A [589.5, 1789.5]; rail-end gap 10.00; 0 spare | ruling 4; `guide.rail_count`, `guide.rail_length`, `guide.lift_rail_t`, `guide.stab_rail_t`, `guide.lift_rail_z`, `tower.rail_overrun` 249.5 | DECLARED / DERIVED |
| Blocks: **one HGH15CA** per carriage, **6** used, 2 spare | ruling 6; `guide.lift_block_count`, `guide.stab_block_count` | DECLARED |
| Brackets: ring offset **55.7** (DERIVED), stabilizer stand offset **200** (ASSUMED), bottom bracket **230.7** high; each <= **300** per axis | `guide.ring_bracket_offset`, `guide.stab_stand_offset`, `bottom_bracket.stand_height`, `printed.envelope_max` | DERIVED / ASSUMED |
| RETIRED: carriages "about 300" from the rings | ruling 5 is the layout figure; the built offsets above govern | RETIRED |
| Drill ring: underside **840.5** above the tip, annular plate OD 460 x 12 with lobes to r 262 (bbox 493.8 x 492.0), r <= **235** at the rails; lobes and links at **90 / 210 / 330** | `ring.position_above_tip`, `ring.r_max_at_rail`, `link.angle`; `parts_cache/step8/drill_ring.json` | DECLARED / MEASURED |
| Stabilizer ring OD 330 x 20 (bbox 330 x 330 x 20), **88.5** above the tip (layout figure; no params key) | `parts_cache/step8/stabilizer_ring.json`; Quinn's 12.4 layout | MEASURED / DECLARED |
| Ring links: two 3/4 in Sch 40 PVC pipes per position at **r 150**, gap **742**, pipe cut **722.0** | `link.radius`, `link.length`, `link.pipe_cut_length`; DN 63 (d), (f) | DECLARED / DERIVED |
| RETIRED: link rods, cut 791.5 | `link.cut_length` remains as a record; DN 63 (d) replaces the rods | RETIRED |
| Lift motor **17HS19-2004S1**, holding **0.59 N m** (pull-out 0.42 at 150 rpm), rear keep-out **95**; motor bbox z_S 1034.99 to 1106.99 | `liftmotor.holding_torque`, `liftmotor.pullout_150rpm`, `liftmotor.rear_keepout`; `parts_cache/step8/liftmotor.json` | DECLARED / MEASURED |
| Moving mass W **63.668 kg** (the PVC links add 1.64 kg and Quinn's top end about 11.10 kg, neither re-rolled) | `w.moving_mass` | DERIVED |
| N5 **1832.41 N**; stall up **402.61 N** per screw | `stop.rated_load`, `liftload.f_stall_up` | DERIVED |
| RETIRED: N5 1852.90 N | retired F_stall 409.44 at T 0.6; DN 63 (n) S-5 | RETIRED |
| Column foot moment **282.5 N m**; descent cleat moment 263.76 N m | `icd.column_foot_moment`, `descent.cleat_moment` | DERIVED |
| RETIRED: foot moment 255.3 N m (285.7 in DN 63 (f)) | R 311 and N5 1832.41 re-roll | RETIRED |
| g_min **10**; sf_min **2.0**; named exceptions: bracket and jack-screw gaps (DN 63 (n) S-1, S-2), capture lift motor SF 1.183 (DN 62 (d)), stand tipping SF 1.88 (DN 63 (w)) | `layout.g_min`, `rating.sf_min`; `results/step8_ratings.json` | DECLARED / ASSUMED |
| Base: T frame of whole 30-6060, crossbar **952** through columns a and b, stem **644** to column c; stand saddle bolts **3** per half | `base.t_crossbar`, `base.t_stem`, `frame.members`, `saddle.bolts_per_half`; DN 63 (c), (v), (aa) | DECLARED |
| RETIRED: star C 559.96 and A/B 377.68, 30 deg mitre, node wedges, foot gussets | ruling 17 and DN 63 (c) | RETIRED |
| Plywood **914.4 x 914.4 x 19.05**, not turned (`base.plywood_rot` 0.0), **42** x M6 x 25 | `base.plywood`, `base.plywood_rot`, `base.plywood_bolts` | DECLARED |
| RETIRED: plywood turned 15 deg, 19 bolts | ruling 8 text and DOCX 4.1 older than params | RETIRED |
| Collet **L 112** (seven sizes), cone **10 deg** full length, top wall floor **2.0**; thread major **178.4976**; wingnut span **230**; stand envelope **r 103** | `collet.length`, `collet.cone_length`, `cone.alpha`, `collet.top_wall_floor`, `thread.major`, `wingnut.span`, `stand.envelope_r`; DN 63 (b), (m), (p) | DECLARED / DERIVED |
| RETIRED: collet L 96, thread major 172.86 | DN 63 (b) | RETIRED |
| Coaxiality allocations **[0.27, 0.25, 0.283, 0.022]**, sum **0.825** of 1.0 | `icd.coaxiality_chain` | DERIVED (allocations; no verification step) |
| Park **953.00** z_A (equals the class 2 start), start z_A [822.84, 953] | `upper.park_z`, `stop.start_z` (DN 63 (h)) | DECLARED |
| Print plan **298.3 h** of 300 (margin 1.7); hands **115.42 h**, finish day 23, printer day 15 | `results/step8_print_time.json` `total_machine_h`; `release/basement_hours.md` Totals | DERIVED |
| Assembly: **271** links in `output/step8/jig_assembly.FCStd`, 34 part FCStds in `parts_cache/step8/` | `results/step8_assembly_ledger.json`; `results/probes/step8_fcstd.json` | MEASURED |
| Drill **35.16 kg** steel PSRU / **26.51 kg** CF-PC; bevel 96 T, module 3.5, OD **337.15** (Quinn's 12.6 `te_` block governs the top end) | research/quinn/step12.1_feasibility.md | DECLARED (Quinn) |
| Hook height >= **3154.96** z_S | `install.hook_height_min` | DERIVED |
| RETIRED: hook height 3316.86 | DN 47 add. (e) value; params carries 3154.96 | RETIRED |

---

## Open Questions

Only open rows. Closed rows (Q1 to Q11, DN23-a to e, N1 to N19, batches 1 to 8) are in the archive; N8, N9, N17, N18, N19 and B8-1 to B8-3 closed at this compaction (Design Notes, last line); N6 closed by the 8.5 arithmetic (625.0 clear against 500).

| # | Question | Status | Owner / closes in |
|---|---|---|---|
| Q2, N15 | Cutter OD, bore ceiling, iris and cutter envelope below the 70 head | OWNED: sent with batch 4; `drill.bore_ceiling_above_tip` 800 ASSUMED feeds the 8.6.2 install-core pick | Quinn; needed by the 8.6 gate |
| N13 | Core face radius 71.4375 against the 70 head (sphere pole 1.44 below the tip) | OWNED: sent with batch 4; slice arithmetic on the params basis | Quinn |
| N14 | Cutter-to-outer-barrel joint form and owner | OWNED: sent with batch 4; drill side, no Sean part reads it | Quinn; recorded at 8.8 |

---

## Repository Sync

Repo: https://github.com/Shootquinn/cutjig (public, all rights reserved). Contributors: quinn, sean. Each contributor has `research/<name>/` holding their gameplan, accumulator and `cr_scratch/`. The design files are shared: research/quinn/gameplan.md Scope (work order), params.yaml, ASSEMBLY.md, bom_*.md, report_assumptions.md, build_parts/, tests/, output/, parts_cache/, docs/, context/, reference/. Either contributor may change any shared file; a change to the other contributor's design runs through LLM-PLM like any other change (FCStd wins, sync params first, re-run the tests). Never edit files in the other contributor's `research/<name>/`.

Every step in this gameplan carries these sync points:

1. **Step open:** `git pull --ff-only` before the Manager is spawned. If the fast-forward fails, stop and report to the human. If the pull brought changes to shared design files, the Manager open reads `git log --stat` since the last sync and names what changed.
2. **Save point** (each wave close and the step close, before the inter-step gate):
   ```
   git add -A
   git commit -m "sean: Step N <what finished>"
   git pull --rebase
   git push
   ```
   The rebase lands this machine's commits on top of the other contributor's, so the next `git pull --ff-only` on their machine fast-forwards.
3. **Conflicts:** a rebase conflict in a shared design file (params.yaml, a part script, a test, an FCStd, STEP or STL, ASSEMBLY.md) stops the session; `git rebase --abort` and report to the human. No agent resolves a design conflict.
4. **Background builds:** push a save point before launching a FreeCAD build; push the build's outputs as their own save point when the build finishes. Never commit a half-finished build.
5. **Never** force-push, amend or rebase a pushed commit, or skip hooks. Undoing the other contributor's work is a new change.
6. Scratch files go to `research/sean/cr_scratch/`. Agent working copies, dry-run trees, crops and temp files go under `D:\Unleashed Robotics\_scratch\cutjig\<spawn id>\`, with TMP and TEMP set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` for every run; nothing on C: (C: filled to 100 percent mid-Step 1.3 from agent scratch; Sean's rule, recorded at the 1.3 close).
