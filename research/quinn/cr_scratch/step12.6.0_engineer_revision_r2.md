# Step 12.6.0 Engineer revision r2: Detail 12.6 under DN 32 (a) to (d) (The Engineer, 2026-12-10)

Sources: LR2 = `step12.6.0_loftsman_materials_r2.md`; close = `step12.6.0_manager_close.md`; tests = `step12.6.0_software_engineer_tests.md`.

## A. Replacement "Detail 12.6"

```
**Detail 12.6. Top-end detailed design (added 2026-12-10, the human's word; Design Notes 32). Step 0 closed 2026-12-10 (`research/quinn/cr_scratch/step12.6.0_manager_close.md`); revised 2026-12-10 for the DN 32 materials and load-math rulings (a) to (d) (`step12.6.0_loftsman_materials_r2.md`, `step12.6.0_engineer_revision_r2.md`); production opens on the human's word.**
Human: "create a gameplan step in my gameplan to finish the detailed design. do it like a step 0, where the team will populate the full step."
Step 0 record: `research/quinn/cr_scratch/step12.6.0_manager_open.md` (scope, rulings M1 to M8), `_engineer_plan.md`, `_software_engineer_tests.md` (test plan), `_systems_engineer_review.md`, `_loftsman_review.md`, `_engineer_revision.md`, `_manager_close.md`, `_loftsman_materials_r2.md`, `_engineer_revision_r2.md`. Every production prompt carries M8 (excluded classes) from the open and DN 32 (d): no utilisation, allowable, creep or contact-stress arithmetic on printed parts; the structural review of a printed part is a free-body read for moment arms and out-of-plane loads the print adds, each designed out.

Tags: MEASURED, DERIVED, DECLARED, ASSUMED. Frame z_F (M3). Sources: HO = `step12.1a_s6_handoff.md`; VAL = `step12.1a_values.yaml`; BC = `step12.1b_engineer_back_cap.md`; MAT = `step12.1b_loftsman_materials.md` (geometry and mass only; its ratings are void under DN 32 (d)); LR6 = `step12.1a_loftsman/bevel_race_r6.json`; PG = `step12.1a_intake/psru_gears.json`; FIND = `step12.5_buildability.md`; LO = `step12.6.0_loftsman_review.md`; SE = `step12.6.0_systems_engineer_review.md`; LR2 = `step12.6.0_loftsman_materials_r2.md` (race, materials, free-body fixes F1 to F12); CD = the human's printed PC bearing (CD Bearing STEPs at the repo root); HR = Design Notes 32 (360 cube; round parts print whole; 300 for non-round).

**Objective.** Turn the 12.1 values into a released top end (back cap lower face to the motor mounts on Sean's drill ring): per-part PartDesign FCStds, STEPs, one top-end assembly joined to Sean's jig with zero overlap and his clearance floor, and shop files in `release/topend/`.

**Inputs.** `step12.1_feasibility.md`; HO; VAL; BC; MAT; LR6; PG; LR2; CD; R1 to R15; Design Notes 24, 29, 31, 32 (a) to (d); FIND (Findings 7, 11, 12, 18, 22 to 28); motor acceptance file; `step8pd.py`, `step8_assemble.py`; `params.yaml` `ring:`; M1 to M8; LO 1, 3 to 6.

**Make-route decisions.**
- Bevels (OD 336.64) and pinions print in CF-PC (DN 32 (b)). Every other printed part prints in PETG. Bevels print whole, race face on the bed (HR, LR2 1). Printed parts are net shape. No outside operations.
- Race grooves integral in the CF-PC bevel bodies, no inserts, no recesses: CD bearing 90 deg V form on both sides (lower apex z_F 4.50, upper apex z_F 22.46, r 151.00), 74 x Ø12.7 steel balls on Ø302 (DECLARED, human, proven in use; LR2 1). Web from the root cone: 6.05 drill side, 7.00 iris side.
- Back cap cup PETG (Ø236, round, HR). Flange bolts 12 x M6 on PCD 221.0 (cup side-wall centreline) through the cup wall into hex nuts in radial pockets at z_F -25; heads counterbored flush at z_F 12.00 (LR2 F1).
- Rod: 16 A/F aluminium hex bar from stock (DECLARED, human 2026-12-10), 81.24 (R15), corners Ø18.48. Iris flange hub (r ≤ 15): hex pocket 16 A/F plus Ø3 cross pin at z_F 19.91. Iris flange to iris bevel: 6 x Ø4 x 12 dowels on r 120 at 30 + 60n deg, 6 deep into the bevel ledge (LR2 F5). Sun shaft socket (LO 6, BC): hex 16 A/F from the floor z_F -51.33 to -27.20 (24.13 deep), inside the integral input sun; rod end z_F -49.33 (31.91 - 81.24), floor gap 2.0, engagement 22.13 (slip joint axially free: the rod is located by the iris flange cross pin, the sun by its cone seat); round Ø19.5 clearance from -27.20 to -19.20 through the shaft top journal, journal OD Ø25 (wall 2.75), upper sun bushing ID 25. Rod clearance bores Ø20.5 (1.0 radial over the corners) through the drill flange, the cup aft wall, the aft PTFE washer and the input spider (DERIVED).
- Sun axial location: the sun's cone seats on the spider's cone, by design (DECLARED, human 2026-12-10). Cone angle, seat diameter and seat z come from the PSRU source STEP (MEASURED in 12.6.3). The BC sun float, the 0.20 bottom and 0.15 aft shims and their grinding at assembly are deleted; the PTFE thrust washers stay at 2.0 and the back-cap stack gaps stay as drawn, since the stack does not position the sun.
- Sun shaft and both suns (60T input, 20T output) print as one PETG part, Ø124 x 94; bond and sun cross pin deleted (LR2 F6).
- Planet pins: ground dowels m6, output Ø20, input Ø16; journals and lengths set in 12.6.2 (SE 12). Output stage straddled: te_carrier_out_top (PETG ring r 30 to 92, z_F -71.10 to -66.10) holds the three output pin tops; 3 posts Ø16 at r 80 integral with te_spider_out; ring held by 3 countersunk M5 into nuts in side pockets in the posts, heads flush; output pins run to z_F -66.10; the 3 output retainers and their M5 are deleted (LR2 F4).
- Support box base drawn to Sean's existing `ring.support_box_holes` [[238, ±25], [252, ±25]] Ø6.6 (SE 1). M6 from under the lobe into hex nuts in base-pad pockets, pad ±36 (lobe ±40). Inner-end pair r 190, ±25 through the ring hub: pending the human's word (gate G2) (LR2 F2). If G2 is no: the pad runs from the box inner end to the lobe outline (r 262 on the lobe centreline), heel outboard of both hole rows, the four existing holes only, nuts in pockets; the 54.2 lift arm stays and is carried by the side walls and the bushing-tube rib, all in the layer plane with the box printed on a side wall; no load crosses a layer and no insert is pulled. Bushing seats: one tube per stub, r 178.83 to 218.83, both bushings in one bore, fused to both side walls by a rib on the stub axis; box prints on a side wall (LR2 F3).
- NEMA 23 keep-out (SE 2). Bridge span r 358.33 (tie_seg_2 bbox 388.33 less 30, MEASURED); motor back r 333.83; G_MIN 10 limits the envelope to r 348.33. Design: motor turned on its axis, lead exit to +z_F; the lead allowance becomes a side box over the rear 20 of the body; rear keep-out 14.0 (DECLARED). Envelope r 347.83, gap 10.5. Bridge stays. NEMA 17: r 340.83, gap 17.5.

**Part list.** Records also carry `rotates` and `mass_kg`. Owner Quinn for all (boxes, shafts, bushings, couplings under M1, pending gate G1).

| Part id | Qty | Material | Make route | Size basis | Keys |
|---|---|---|---|---|---|
| te_drill_flange (96T bevel, teeth down) | 1 | CF-PC | print whole, race face on the bed (HR) | OD 336.64 DERIVED (LO 2); blank 22.5, z_F -10.50 to 12.00 DERIVED (BC); V groove integral, apex z_F 4.50, r 151.00 (LR2 1); 12 x M6 counterbored on PCD 221.0 (LR2 F1) | te_bevel, te_flange, te_race |
| te_iris_bevel (96T, teeth up) | 1 | CF-PC | print whole, race face on the bed (HR) | OD 336.64; z_F 15.91 to 38.41 DERIVED (H2); V groove integral, apex z_F 22.46, r 151.00; ledge with 6 x Ø4 dowel holes on r 120 (LR2 1, F5) | te_bevel, te_race |
| te_iris_flange | 1 | PETG | print | disc r ≤ 126, z_F 23.91 to 31.91; hub r ≤ 15, z_F 15.91 to 23.91; pin axis z_F 19.91 DECLARED (BC); 6 x Ø4 dowels on r 120 (LR2 F5) | te_bevel.iris_flange_* |
| te_race_ball | 74 (+8) | steel ball, grade G25 | bought | Ø12.7 on Ø302 DECLARED (CD ball, H5) | te_race |
| te_pinion_drill, te_pinion_iris | 3 + 3 | CF-PC | print | 16T m 3.5, OD 65.99, r 137.72 to 177.33 DERIVED (LR6) | te_pinion |
| te_stub_shaft | 6 | ground steel Ø12 | saw (journal wear) | 93.11 DERIVED (BC) | te_pinion.shaft_* |
| te_bushing | 12 (+2) | flanged bronze | bought | 12 x 16 x 10 ASSUMED (VAL); two per tube (LR2 F3) | te_box.bushing_* |
| te_jaw_coupling | 6 | Al / elastomer | bought | D25 x 30, r 220.83 to 250.83 ASSUMED | te_box.coupling_* |
| te_support_box | 3 | PETG | print on a side wall, 79 x 72 x 160.06 | r 178.83 to 257.83, z_F -76 to 84.06 DECLARED (VAL); pad ±36; bushing tube r 178.83 to 218.83 per stub; nut pockets; base per G2 (LR2 F2, F3) | te_box; ring.support_box_* status/source |
| te_backcap_cup, _plate, te_ring_spacer_lower, _mid | 1 each | PETG | print | BC DECLARED; cup: 12 radial M6 nut pockets at z_F -25, bolt holes on PCD 221.0 (LR2 F1) | te_backcap |
| te_psru planets 20T x 5, 40T x 3; rings 100T x 2 | 10 | PETG | print | m_t 2.000, β 21.5 DECLARED; tip_r, root_r, hand MEASURED (PG); suns move to te_sun_shaft (LR2 F6) | te_psru |
| te_spider_in Ø192 x 12, te_spider_out Ø168 x 12 | 1 + 1 | PETG | print | DECLARED (BC); te_spider_out with 3 integral posts Ø16 at r 80, z_F -102.30 to -71.10 (LR2 F4) | te_psru.spider_* |
| te_carrier_out_top | 1 | PETG | print | r 30 to 92, z_F -71.10 to -66.10; 3 M5 countersunk (LR2 F4) | te_psru.carrier_* |
| te_sun_shaft | 1 | PETG | print (R15), one piece | socket 16 A/F and Ø19.5 clearance as above DERIVED; top journal Ø25; output sun 20T and input sun 60T integral, Ø124 x 94 (LR2 F6); cone seat on the spider cone (source STEP) | te_sun |
| te_planet_pin_in, _out | 5 + 3 | dowel m6 | bought | Ø16 in; Ø20 out, top at z_F -66.10 in te_carrier_out_top; lengths set in 12.6.2 (LR2 F4) | te_psru.pin_* |
| te_rod | 1 | aluminium hex 16 A/F, from stock | saw 81.24, drill Ø3 | 81.24 DECLARED (R15); 16 A/F DECLARED (human 2026-12-10) | te_rod |
| sun bushings (lower ID 14.8, upper ID 25), washers, input retainers, PTFE washers | per BC | bronze, steel, PTFE | bought / cut; PTFE cut from sheet on hand | BC; output retainers deleted (LR2 F4); shims deleted (sun on its cone seat) | te_backcap, te_psru, te_sun |
| dowels Ø4 barrel, Ø4 ring pin, Ø4 iris flange, Ø3 cross | 6, 6, 6, 1 | steel | bought | 44.5 (set to stock 45 in 12.6.2), 12, 12 DERIVED (BC, LR2 F5); sun cross pin deleted (LR2 F6) | te_backcap.dowel_*, te_bevel.iris_flange_dowel_* |
| fasteners M6, M5, M4, M3; 24 M6 hex nuts in pockets (+6 if G2 yes); 3 M5 countersunk + 3 M5 nuts (carrier) | as bom | steel | on hand | lengths in 12.6.2 | te_fast |
| NEMA 23, NEMA 17 | 3 + 3 | | on hand / found | R5 76 / 48 DECLARED | te_box.n23_*, n17_* |

**Sub-steps.** Test plan specification: `research/quinn/cr_scratch/step12.6.0_software_engineer_tests.md` section B, with its amendments table, the TE-M7 amendment of the Step 0 close (C2) and the r2 amendments (`step12.6.0_engineer_revision_r2.md` section D). Each sub-step commits and pushes.

**12.6.1 Test plan and suite, red first.** Assigned To: The Software Engineer. Stage: params keys. Work: apply the TE-M7 amendment (rod lower end = `te_sun.socket_floor` + `te_sun.floor_gap` within 0.01; overlap ≥ `te_sun.engagement` - 0.01; control: rod bottomed on the floor fires) and the r2 amendments, and sign them in the amendments table; then write the suite. Done: `tests/test_topend.py` collects 63 TE tests and their `ctrl_` functions; all red for their stated reason except TE-P4 (invariant); every `ctrl_` fires; signature filled. Outputs: `tests/test_topend.py`, `tests/probes/probe_topend.py`, `tests/probes/probe_topend_clash.py`, `tests/probes/make_topend_controls.py`, `results/topend/red_run.log`.

**12.6.2 Params keys, F11 sizes, free-body fixes.** Assigned To: The Engineer. Stage: params keys. One appended te_ block (M2). F11 keys: bevel blank 22.5; pinion 39.61 x 65.99; race groove keys (lower and upper V apex z, ball d, n, web_min 6.05 / 7.00); dowels 44.5 and 12, each set to a stock length with the hole depth to match; PSRU rings 2; allowance 0 (net shape). Also: pinion torque feature, coupling bores, fastener lengths, planet dowels (output to z_F -66.10), motor keep-outs, `te_rod.af` 16 (DECLARED, human 2026-12-10), `te_sun.socket_af` = `te_rod.af`, `te_sun.clear_d` 19.5, `te_sun.journal_top_d` 25, rod clearance bore Ø20.5, `te_sun.seat_*` (cone angle, seat diameter, seat z, MEASURED from the source STEP at 12.6.3), `te_sun.socket_floor` -51.33 measured from the seated sun, `te_sun.floor_gap` 2.0 (DECLARED, BC), `te_sun.engagement` 22.13 (DERIVED); no shim or float key, `te_join.ring_underside_zF`, `te_join.min_gap_moving` with basis (first case back cap r 118 to link_socket top r 125, 7.0), te_bevel.backlash 0.30 and K 0 (LO 1). `ring.support_box_*` keep values; status DERIVED, source te_box keys. Free-body fixes as keys, LR2 F1 to F6: `te_backcap.bolt_pcd` 221.0 and `te_backcap.nut_z` -25 (F1); `te_box.nut_pockets`, and `te_box.ring_holes_inner` [[190, ±25]] if G2 is yes or `te_box.pad_r_out` at the lobe outline if G2 is no (F2); `te_box.bushing_tube` and print orientation (F3); `te_psru.carrier_*` and post keys (F4); `te_bevel.iris_flange_dowel_*` (F5); `te_sun` suns integral (F6). No te_ key names an insert. Done: `-m s2` green: TE-P1 to TE-P7, TE-F1, TE-H1; `build_parts/te_keys.py` holds `DERIVED` and `SOURCES`. Outputs: `params.yaml`, `research/quinn/cr_scratch/step12.6.2_params.md`, `build_parts/te_keys.py`.

**12.6.3 Geometry definition and cross-review.** Assigned To: The Loftsman (definition), The Topologist (cross-review). Stage: geometry definition and cross-review. Before any build:
- Straight bevel 16/96 per LO 1: all cones through the apex (z_F -32.00 / +59.91); Tredgold heel involute on Z_v 16.221 / 583.945, x ±0.447; s_P 6.637, s_G 4.359 less backlash / 2; pinion sections wrapped on back and front cones; ruled-loft tooth-space tool extended past the ends; seam on a tooth centre line; one fused tool, one cut (LLM-PLM 2.5, 2.6).
- PSRU per LO 3: m_t 2.000, β 21.5, m_n 1.86084, α_n 20, x 0, member values from PG; segment twist ≤ 2 acos(1 − 0.005 / r_tip); planet phase rule; source STEP parity on count, tip_r, root_r, hand. Both sun tooth sets defined on te_sun_shaft (LR2 F6). Sun cone and spider cone read from the source STEP (angle, seat diameter, seat z); the sun is drawn seated.
- Race: V 90 lower (apex z_F 4.50) and V 90 upper (apex z_F 22.46), revolved into the bevel bodies; te_race.web_min from the root cone, 6.05 drill side, 7.00 iris side (LR2 1).
- Back cap per LO 4: profiles from `back_cap_section.json`; holes, ring pins, barrel dowels as listed there; flange bolt holes on PCD 221.0 and nut pockets at z_F -25 (LR2 F1); rod clearance bores Ø20.5; shims deleted.
Done: `-m s3` green: TE-G1 to TE-G8, TE-G10 (pure python, `build_parts/te_geometry.py`, `results/topend/geometry_samples.json`); TE-G9 Topologist SIGN. Outputs: `research/quinn/cr_scratch/step12.6.3_loftsman_geometry.md`, `build_parts/te_geometry.py`, `results/topend/geometry_samples.json`, `research/quinn/cr_scratch/step12.6.3_topologist_crossreview.md`.

**12.6.4 Exploratory build.** Assigned To: The Engineer; The Designer (completeness, image-capable). Stage: exploratory build with the Designer completeness pass. One `build_parts/pd_te_<part>.py` per part on `step8pd.PartBuild`; one Body per instance in `parts_cache/topend/<part>.FCStd`; `<part>.json` with `moves: true`, `rotates`, `frame: "z_F"`, `make` (print, cut, bought), `print_round`, `features`, `mass_kg`, volume, bbox. Bought parts that occupy space get solids. Proxies (`material: none`): `te_motor_envelope` (bodies, keep-outs, NEMA 23 lead box), `te_fastener_heads`. Internal sweep: every pair ≤ 0.01 mm3; fits line-to-line; gears at backlash. The completeness pass re-reads the LR2 section 3 free-body table against the built parts: a printed feature that carries load and is missing from the table (tab, boss, clip, ear, cross-layer path) gets a row and a fix before 12.6.5. Done: `-m s4` green: TE-H2, TE-H3, TE-B1 to TE-B8, TE-B12, TE-B13, TE-B15; TE-B14 Designer PASS. Outputs: `build_parts/pd_te_*.py`, `parts_cache/topend/*.FCStd` and `*.json`, `results/probes/topend_fcstd.json`, `results/probes/topend.json`, `output/topend/renders/`, `research/quinn/cr_scratch/step12.6.4_designer_completeness.md`.

**12.6.5 Production build, STEP, preflight.** Assigned To: The Engineer. Stage: production build; STEP export and preflight. Fits, counterbores, chamfers, nut pockets, dowel holes; STEP per FCStd in `output/topend/`; preflight (LLM-PLM 5.2.1). Done: `-m s5` green: TE-B9 to TE-B11; `-m s4` rerun. Outputs: `parts_cache/topend/*.FCStd` (production), `output/topend/*.step`, refreshed probe JSON.

**12.6.6 Assembly join and clash sweep.** Assigned To: The Engineer. Stage: assembly join and clash sweep. `build_parts/te_assemble.py` writes `output/topend/topend_assembly.FCStd` (App::Link, LinkTransform False), its STEP and `results/topend/assembly_ledger.json`. Join: pure translation, x_jig = x_F, y_jig = y_F; z_jig = drill_ring z min + 88 + z_F (1832.4 against Sean N5 1832.41); pose dz from Sean's ledger incl. park_dz 5.16. `output/topend/jig_with_topend.FCStd` links Sean's assembly when it exists, else his FCStds and STEPs. `probe_topend_clash.py`: `Part.common` between every top-end instance (proxies; `rotates` parts as revolved envelopes) and every Sean instance at 5 poses, bbox skip only. Fixed Sean parts: overlap ≤ 0.01 mm3, gap ≥ G_MIN imported with its exceptions, sampled between poses at 5 mm (8.6.5 rule). Ring-borne Sean parts: gap ≥ `te_join.min_gap_moving`. Done: `-m s6` green: TE-A1 to TE-A5, TE-M1 to TE-M7, TE-K1 to TE-K5. Outputs: `build_parts/te_assemble.py`, `output/topend/topend_assembly.FCStd`, `output/topend/topend_assembly.step`, `output/topend/jig_with_topend.FCStd`, `results/topend/assembly_ledger.json`, `results/topend/clash.json`.

**12.6.7 Release.** Assigned To: The Engineer; The Designer (Wave 2, image-capable). Stage: release. `release/topend/`: bom, cut_list, print_list (hours summed by script, material column PETG / CF-PC), drilling_templates (the G2 inner pair for Sean's ring if G2 is yes), basement_hours (operations), assembly_order, renders. Tables carry `Id` and `Cache part`. Order onto the ring: boxes, drill pinions and shafts; flange, race and iris bevel lowered as one (Ø236 through bore Ø260); iris pinions radially; rod and iris flange (on its 6 dowels); couplings and motors. Back-cap stack per BC with the shim steps (BC assembly 1 and 8) removed; the sun goes onto its spider cone. Pinch-point operating rule in assembly_order. Done: `-m s7` green: TE-L1 to TE-L7; TE-L8 Designer PASS. Outputs: `release/topend/*.md`, `results/topend/print_time.json`, `output/topend/renders/`, Designer Wave 2 file.

**12.6.8 Check run and close.** Assigned To: The Software Engineer (signs); The Manager. Stage: check run and close. Done: three probes rerun, full `python -m pytest tests/test_topend.py`: 63 green; a red test returns to the sub-step that owns it and that sub-step reruns; every `ctrl_` fires; `step12.6.8_check_results.md` signed; `step12.6_manager_close.md`. Outputs: `research/quinn/cr_scratch/step12.6.8_check_results.md`, `research/quinn/cr_scratch/step12.6_manager_close.md`.
```

## B. Steps-row 12.6 (Description | Assigned To | Status)

```
| 12.6 | Detailed design of Quinn's drill top end to a shop release in eight sub-steps: test plan red first; te_ keys, F11 sizes and free-body fixes (CF-PC bevels and pinions with the race printed in them, PETG elsewhere, DN 32), support boxes on Sean's existing ring holes; bevel, PSRU, race and back-cap geometry with cross-review; PartDesign builds with STEP and preflight; top-end assembly joined to Sean's jig, swept for overlap and his clearance floor; release in release/topend/; check run and close. See detail 12.6. | The Software Engineer (test plan, signs), The Engineer (params, builds, release), The Loftsman and The Topologist (geometry), The Designer (completeness and Wave 2, image-capable), The Manager (close) | Step 0 closed 2026-12-10, revised for DN 32 (a) to (d); production 12.6.1 opens on the human's word (gate G1, G2, G3) |
```

## C. Purchase list

Buy:
- 82 steel balls Ø12.7 (1/2 in), grade G25 (74 plus 8 spares): the race; none on hand.
- 8 ground dowel pins m6: 5 x Ø16 x 40 (input), 3 x Ø20 with length set in 12.6.2 to reach z_F -66.10 (output): planet journals, ground surface.
- Ground rod Ø12, 700 mm: 6 pinion stub shafts, ground journals in bronze.
- 14 flanged bronze bushings ID 12 (12 plus 2 spares): stub shaft journals, two per box tube.
- 2 sun bushings, bronze: lower ID 14.8; upper ID 25 (grows with the 16 A/F socket).
- Bronze thrust washers per the back cap stack: planet and sun thrust faces.
- 6 jaw couplings D25 x 30 (3 x 12-8, 3 x 12-5): motor shaft to stub shaft.
- 6 dowel pins Ø4 x 45: barrel joint.
- 12 dowel pins Ø4 x 12: 6 ring pins, 6 iris flange to iris bevel (LR2 F5).
- 1 dowel pin Ø3: rod cross pin in the iris flange hub; pinion-to-stub torque feature set in 12.6.2.
- 2 NEMA 23: 3 needed, 1 in hand.
- 3 NEMA 17: iris motors, 3 needed.

On hand:
- 16 A/F aluminium hex bar: rod, 81.24 (human 2026-12-10).
- PTFE sheet: thrust washers (human 2026-12-10).
- M3 to M6 screws and nuts (human 2026-12-10): 12 M6 flange to cup (F1); 12 M6 box base (+6 if G2 yes); 24 M6 hex nuts (+6 if G2 yes); 3 M5 countersunk and 3 M5 nuts (carrier, F4); 5 M4 (input retainers); M3 per BC.
- Print hours: totalled in `release/topend/print_list.md` at 12.6.7, separate from Sean's 300 h.

Deleted: 2 race insert rings and their outside turn, harden and grind; 24 M6 heat-set inserts; 3 output planet retainers and 3 M5 socket head screws (F4); 1 Ø3 sun cross pin and the sun-to-shaft adhesive (F6); 8 A/F steel hex bar; shim stock and the 0.20 / 0.15 shims.

## D. Test changes for the Software Engineer

Count stays 63 (TE-R1 becomes TE-F1). File: `step12.6.0_software_engineer_tests.md`.

| Test / place | Current text (names) | Replacement |
|---|---|---|
| Section A 12.6.2 New | "TE-P1 to TE-P7, TE-R1, TE-H1" | "TE-P1 to TE-P7, TE-F1, TE-H1" |
| Section A 12.6.4 New | "`make` (print, cut, outside, bought)" | "`make` (print, cut, bought)" |
| TE-P5 | "V and arc insert sections" | "race groove keys (lower and upper V apex z, ball d, n)" |
| TE-P6 | "insert sections from radii" | "race web_min from the root cone and V apex" |
| TE-R1 | ratings.json rows, each ratio ≤ 1.0 | **TE-F1 free-body fixes present.** Params carry `te_backcap.bolt_pcd` on the cup side-wall centreline (r 103 to 118), `te_backcap.nut_z`, `te_box.nut_pockets`, `te_box.bushing_tube`, `te_psru.carrier_*`, `te_bevel.iris_flange_dowel_*`, te_sun suns integral and no te_psru sun member; exactly one of `te_box.ring_holes_inner` (G2 yes) or `te_box.pad_r_out` (G2 no); no te_ key names an insert; every input names a te_ key present. Controls: bolt PCD 142.01 fires; a key `*insert*` fires; both G2 keys present fires. Green 12.6.2. Source LR2 F1 to F6. |
| TE-G8 | "V flanks ±45° through apex key; arc radius and centre keys"; source "MAT R 6.40" | "both grooves V 90, flanks ±45° through their apex keys (z_F 4.50, 22.46)"; source "CD (MEASURED, 45.00 deg cone); LR2 1" |
| TE-G10 | "insert recess and web: each groove profile inside its insert section ... web_min 2.03"; control "V insert r_in 145 fires; web_min 4.21 fires" | "race web: least web from the root cone to each groove surface recomputes to `te_race.web_min` within 0.01 and web_min > 0 (6.05 drill side, 7.00 iris side, LR2 1)"; controls "lower apex at z_F -2.0 fires; web_min 2.03 fires" |
| TE-B3 | "make in the four words" | "make in the three words (print, cut, bought)"; control adds "make outside fires" |
| TE-B6 | required labels "recess, groove" | "groove, nut pocket, dowel hole" (recess dropped) |
| TE-B7 | "teeth counted ... = z key (96, 16, PSRU counts)" | adds "te_sun_shaft counted at both sun sections (60 and 20)"; control adds "te_sun_shaft with one tooth set fires" |
| TE-B14 | "Designer PASS file" | "Designer PASS file; the file lists the LR2 section 3 free-body rows re-read on the built parts and any new row with its fix" |
| TE-H2, TE-H3 | hole set `ring.support_box_holes` | hole set `ring.support_box_holes` plus `te_box.ring_holes_inner` when present (G2 yes); TE-H3 reads Sean's ring after he adds the pair; control adds "inner pair in the box and absent in the ring fires" |
| TE-M5 | "each ball within 0.01 of both inserts" | "each ball within 0.01 of both V groove surfaces (te_drill_flange, te_iris_bevel)" |
| TE-M7 | rod length, lower end at `te_sun.socket_floor` + `te_sun.floor_gap`, overlap ≥ `te_sun.engagement` - 0.01 (C2 amendment) | adds: rod across flats = `te_rod.af` (16) = `te_sun.socket_af` = iris hub pocket A/F within 0.01; sun shaft cone in contact with the spider cone at `te_sun.seat_*` (least distance ≤ 0.01, common ≤ 0.01); socket floor read from the seated sun; no shim instance in the assembly. Controls add: 8 A/F socket fires; sun lifted 0.2 off its seat fires |
| TE-P7 | `te_keys.SOURCES` lists 12.1 files | adds `te_rod.af` (human ruling 2026-12-10, DECLARED) and `te_sun.seat_*` (PSRU source STEP, MEASURED) |
| TE-L3 | "each built id in exactly one of print_list, cut_list, basement_hours outside rows ...; every `outside` and `bought` id has a basement_hours or bom buy row" | "each built id in exactly one of print_list, cut_list, agreeing with record `make`; every `bought` id has a bom buy row; zero outside rows"; control adds "an outside row fires" |
| TE-L5 | "every non-CF-PC built row carries a reason" | "every built row that is not PETG carries a reason (bevels and pinions CF-PC, DN 32 (b); steel and aluminium parts by route)" |
| TE-L6 | "lobe pattern rows equal `ring.support_box_holes`, `_hole_d`" | adds "plus `te_box.ring_holes_inner` rows when present (G2 yes)" |
| Section C "Cut as ceremony" | "Rerating tests inside ratings.json: TE-R1 checks the ratio ..." | struck (no ratings file, DN 32 (d)) |
| Section C tally | 12.6.2 8 | unchanged (TE-F1 for TE-R1) |
| Amendments, TE-G10 row | "control: MAT 4.21 fires" | "control: web_min 2.03 fires" |

## E. Gate items for the human

**G1. Who designs the motor support boxes on the drill ring.** The drill ring has three lobes, at 90, 210 and 330 deg. Each lobe gets one printed PETG box. A box holds a drill motor (NEMA 23) and an iris motor (NEMA 17), and carries their short pinion shafts in bronze bushings with the jaw couplings between motor and shaft. Each box bolts to the 4 holes already in its lobe of Sean's ring.
- A: Quinn's step 12.6 designs the boxes, shafts, bushings and couplings now, sized to the gears and motors it designs. They are swept for clashes against Sean's jig and released with the rest of the top end.
- B: they stay in Sean's drive step, which is not yet scheduled. The top end releases with no motor mounts until he draws them.
Recommendation: A.

**G2. Two new holes per lobe in Sean's drill ring.** Each support box sits on its lobe and is bolted down through the 4 holes already there, all at the outer end of the box (r 238 and 252 mm from the drill axis). The pinion shafts sit at the inner end (r 184 and 214). If a motor stalls against the iris, the shaft pushes the inner end of the box up, 54 mm inboard of the nearest bolt, and the box pries on its outer bolts.
- A: drill 2 more M6 holes per lobe (6 in all) through the solid part of Sean's ring at r 190, 25 mm either side of the lobe centreline, clear of his jack-screw and bracket holes. The inner end is bolted down where the push comes in. Sean drills them from the top-end drilling template; his ring model gets the 2 holes per lobe.
- B: no new holes. The box base becomes a longer pad running out to the lobe tip on the existing 4 holes, with the nuts in pockets in the pad. The prying load stays; the box prints on its side so the walls carry it along the layers.
Recommendation: A. Six holes in an aluminium plate, no change to anything else on Sean's ring.

**G3. Race groove shape: V on both sides of the ball.** The big bevel gear on the drill and the iris bevel gear above it run on a ring of 74 half-inch steel balls, with the ball grooves printed straight into the two CF-PC gears (your ruling). Your PC bearing had a V groove on one race and a rounded (arc) groove on the other. Both gears print teeth up, which puts both grooves face down on the bed. The V prints face down cleanly at 45 deg. The arc does not: its top is a flat bridge across about 9 mm that sags.
- A: V on both sides, the same 90 deg V as your bearing's inner race. Each ball touches at four points and centres itself.
- B: keep your arc on the iris gear and print that gear with support in the groove, then clean the groove by hand.
Recommendation: A.
