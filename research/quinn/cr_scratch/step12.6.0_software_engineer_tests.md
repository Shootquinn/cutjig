# Step 12.6.0 Software Engineer: tests per sub-step and test plan specification (The Software Engineer, 2026-12-10)

Deliverable under test: the released top end (te_ params block, per-part FCStds and STEPs in `parts_cache/topend/` and `output/topend/`, the top-end assembly and clash sweep, `release/topend/`). One plan, one file: `tests/test_topend.py`. 63 tests, 1 invariant, 58 scripted checks each with at least one `ctrl_` control.

## A. Sub-step line changes

**12.6.1**
- Quote: "Done: `step12.6.0_software_engineer_tests.md` signed; `tests/test_topend.py` collects, every test red for its stated reason; every control fires. Outputs: `tests/test_topend.py`, `results/topend/red_run.log`."
- New: "Done: `tests/test_topend.py` collects the 63 TE tests and their `ctrl_` functions; 62 tests red for the reason in the plan table; TE-P4 passes and is labelled invariant (no edit exists yet); every `ctrl_` fires; signature line in section D filled. Outputs: `tests/test_topend.py`, `tests/probes/probe_topend.py`, `tests/probes/probe_topend_clash.py`, `tests/probes/make_topend_controls.py`, `results/topend/red_run.log`."

**12.6.2**
- Quote: "Done: params loads; te_ keys green; ratings file has every member at ≤ 1.0."
- New: "Done: `-m s2` green: TE-P1 to TE-P7, TE-F1, TE-H1. `build_parts/te_keys.py` lands here: `DERIVED` (formula per DERIVED te_ key) and `SOURCES` (te_ key to 12.1 file and field) registries, read by TE-P6 and TE-P7. `ring.support_box_holes` and `_hole_d` keep their BASE_SHA values, carry status DERIVED, a source naming the te_box keys, and no 'working values' text. The box-to-ring hole set is `ring.support_box_holes` plus every `te_box.ring_holes_*` key 12.6.2 records (G2); TE-H2, TE-H3, TE-L6 and TE-K5 read that set."

**12.6.3**
- Quote: "Done: the definition file gives each curve as equations with sample points; the scripted checks pass (pitch apex coincidence, tooth thickness at the heel, involute base radius, helix lead); the Topologist signs mesh senses and face classes."
- New: "Done: `-m s3` green: TE-G1 to TE-G8 and TE-G10, pure python on `build_parts/te_geometry.py` (no FreeCAD), sample points written to `results/topend/geometry_samples.json`; TE-G9 Topologist SIGN line."

**12.6.4**
- Quote: "One Body per instance in `parts_cache/topend/<part>.FCStd` with a `<part>.json` (`moves: true`)."
- New: "One Body per instance in `parts_cache/topend/<part>.FCStd` with a `<part>.json` carrying `moves: true`, `rotates`, `mass_kg`, `frame: "z_F"`, `make` (print, cut, bought), `print_round` (true only for round printed parts, Design Notes 32), `features` (the PartBuild labels), and per instance volume and bbox in z_F. Bought parts that occupy space (balls, bushings, couplings, dowels) get solids. Proxies are Part::Feature records with `material: none`: `te_motor_envelope` (NEMA 23 and 17 bodies, rear keep-outs, NEMA 23 side lead box, F27), `te_fastener_heads`."
- Quote: "Top-end internal sweep at zero tolerance."
- New: "Top-end internal sweep: every top-end instance pair at its z_F position, common volume ≤ 0.01 mm3 (LLM-PLM 7.4). Press and transition fits are modelled line-to-line at nominal; gear pairs at their backlash."
- Quote: "Done: all parts build valid; internal sweep 0 overlaps; Designer PASS on completeness."
- New: "Done: `-m s4` green: TE-H2, TE-H3, TE-B1 to TE-B8, TE-B12, TE-B13, TE-B15; TE-B14 Designer PASS."

**12.6.5**
- Quote: "Done: parity FCStd against STEP (volume 1e-5, bbox 1e-3); preflight match on rerun; suite green for these ids."
- New: "Done: `-m s5` green: TE-B9 to TE-B11 (Sean's FP-5, FP-6, FP-9 by import: symmetric difference ≤ 1e-5 of the STEP volume, centre of mass and bbox minimum within 1e-3 mm), and the `-m s4` set rerun on the production FCStds."

**12.6.6**
- Quote: "`build_parts/te_assemble.py` writes `output/topend/topend_assembly.FCStd` (App::Link per instance)."
- New: "`build_parts/te_assemble.py` writes `output/topend/topend_assembly.FCStd` (App::Link per instance, LinkTransform False), `output/topend/topend_assembly.step` exported from it, and the ledger `results/topend/assembly_ledger.json`. `tests/probes/probe_topend.py` imports `rows` from `probe_step8_assembly.py`; that probe hard-codes `jig_assembly.FCStd` and is not run on the top end."
- Quote: "The sweep runs `Part.common` between every top-end solid (motor envelopes and keep-outs included, F27) and every Sean solid at 5 poses."
- New: "`tests/probes/probe_topend_clash.py` runs `Part.common` between every top-end instance (proxies included; `rotates: true` instances as their revolved envelope about z_F) and every instance of every `parts_cache/step8/*.json` record (proxies included) at the 5 poses. Moving-against-moving pairs (drill_ring, stabilizer_ring, link_socket and the other `moves: true` records) are swept with the rest. A pair skips the boolean only when its bounding boxes are disjoint; there is no distance prefilter and no named pair list. Top-end against fixed Sean instances: least gap ≥ G_MIN with its named exceptions, both imported from `probe_step8_sweep.py`, at the poses and sampled over dz from capture_end to top_stop at 5 mm with the 8.6.5 Lipschitz rule (sampling by import). Top-end against ring-borne Sean instances: least gap ≥ `te_join.min_gap_moving`. clash.json records the pair count, the Sean commit sha, the pair class (fixed, ring-borne), the envelope flag and the least clearance per pair, and per box-to-ring fastener driven end at the start pose `head_clear_radius_min`, `key_sector_deg_min` and `key_arm_reach_mm` (TE-K5)."
- Done appended: "`-m s6` green: TE-A1 to TE-A5, TE-M1 to TE-M7, TE-K1 to TE-K5."

**12.6.7**
- Quote: "Done: every part id in bom and in exactly one of print, cut or outside operation; Designer PASS."
- New: "Done: `-m s7` green: TE-L1 to TE-L7; TE-L8 Designer PASS. Every release table carries an `Id` column (bom TB-nn, cut TC-nn, print TP-nn, drilling TD-nn, basement_hours TO-nn, assembly TA-nn) and a `Cache part` column (Sean's name); tests key on those two columns, names are free text. `release/release_check.py` is not run on `release/topend/` (step8 paths and PRINT_MAX 300 are hard-coded there); its `read_tables` is imported."

**12.6.8**
- Quote: "Done: suite green or each failure dispositioned;"
- New: "Done: the three probes rerun, then `python -m pytest tests/test_topend.py` in full; 63 green or each failure dispositioned; every `ctrl_` fires; signed in `step12.6.8_check_results.md`;"

## B. Test plan specification

Values are read from params at run time; the numbers in the Source column state the current key value and its basis, the tests do not pin them. A = automated, M = manual. Sub-step = where the test turns green.

| ID | What is tested | Pass criterion | Evidence | A/M | Green | Source (tag) | Known-bad control |
|---|---|---|---|---|---|---|---|
| TE-P1 | te_ sections present | te_bevel, te_flange, te_pinion, te_race, te_box, te_backcap, te_psru, te_sun, te_rod, te_fast, te_join all present; params loads and `common.validate_params` passes | pytest | A | 12.6.2 | M2 (DECLARED) | te_race removed fires |
| TE-P2 | te_ leaf form | every te_ leaf has value, unit, non-empty source, status in MEASURED/DERIVED/DECLARED/ASSUMED | pytest, per key message | A | 12.6.2 | M2 | leaf with empty source fires; status "TBD" fires |
| TE-P3 | block position | te_ sections are one contiguous block (no non-te_ section between two te_ sections); sections Sean appends after it pass | pytest | A | 12.6.2 | M2, SE 6 | non-te_ section inserted inside the te_ block fires; Sean section appended after the block passes |
| TE-P4 | Sean's sections untouched | over the `quinn:` commits since BASE_SHA (the 12.6.1 commit) touching params.yaml, each commit's diff outside te_ changes only `ring.support_box_holes`, `ring.support_box_hole_d`; Sean's commits are not read. Invariant at red | `git log BASE_SHA..HEAD --grep '^quinn:'`, per-commit `git show` compare | A | 12.6.1 | M2, SE 6 | synthetic `quinn:` commit editing `ring.thickness` fires; synthetic Sean commit editing `ring.thickness` passes |
| TE-P5 | F11 sizes are keys | keys present, numeric, status set: bevel blank thickness (drill, iris), pinion section, race groove keys (lower and upper V apex z, ball d, n), barrel and ring-pin dowel lengths, PSRU ring count | pytest | A | 12.6.2 | FIND F11 | dowel key missing fires |
| TE-P6 | DERIVED keys recompute | every DERIVED te_ key in `te_keys.DERIVED` recomputes within 1e-3 (pitch dia m z, cone angles, cone distance, Z_v, race web_min from the root cone and V apex, dowel lengths from radii, stack sum) | pytest | A | 12.6.2 | LR6, BC (DERIVED) | te_bevel pitch dia +0.1 fires |
| TE-P7 | values equal their 12.1 source | every key in `te_keys.SOURCES` equals the cited file field (VAL, LR6, BC section JSON, proposed_params `pinion.*`) to its stated decimals; `te_rod.af` cites the human ruling 2026-12-10 (DECLARED); `te_sun.seat_*` cite the PSRU source STEP (MEASURED) | pytest | A | 12.6.2 | VAL, LR6, BC (DECLARED); DN 32 (e), (g) | one value perturbed 0.01 fires |
| TE-F1 | free-body fixes present | params carry `te_backcap.bolt_pcd` on the cup side-wall centreline (r 103 to 118), `te_backcap.nut_z`, `te_box.nut_pockets`, `te_box.bushing_tube`, `te_psru.carrier_*`, `te_bevel.iris_flange_dowel_*`, te_sun suns integral and no te_psru sun member; exactly one of `te_box.ring_holes_inner` (inner pair used) or `te_box.pad_r_out` (inner pair not used); no te_ key names an insert | pytest | A | 12.6.2 | LR2 F1 to F6 (DECLARED); DN 32 (d) | bolt PCD 142.01 fires; a key `*insert*` fires; both inner-pair keys present fires |
| TE-H1 | ring hole key fixed | `ring.support_box_holes`, `_hole_d` values equal their BASE_SHA values (existing pattern, Ø6.6); status DERIVED; source names te_box keys; no "working values"; hole_d ≥ te_fast box bolt d + 0.4 | pytest, `git show BASE_SHA:params.yaml` | A | 12.6.2 | M1, F7, SE 1 | ASSUMED status fires; one hole coordinate moved 1 fires |
| TE-H2 | box holes match the hole set | te_support_box probed bolt-hole axes in the lobe frame equal the box-to-ring hole set (`ring.support_box_holes` plus every `te_box.ring_holes_*` key present) within 0.01, one hole per set entry; diameter equals te_box bolt hole key | probe topend.json | A | 12.6.4 | M1; G2 (human, DN 32) | hole shifted 0.5 fires; `te_box.ring_holes_inner` in params and absent from the box fires |
| TE-H3 | Sean's ring matches box | drill_ring FCStd lobe hole axes (Sean probe) equal te_support_box holes over the TE-H2 hole set within 0.01; a `te_box.ring_holes_*` hole reads Sean's ring after he adds it (red until then, dispositioned at 12.6.8) | step8_fcstd probe | A | 12.6.4 | F7, SE 1; G2 | ring hole shifted 0.5 fires; inner pair in the box and absent in the ring fires |
| TE-G1 | pitch apex coincidence (definition) | bevel and pinion pitch cones meet at the apex key per set (drill, iris) within 0.01 | te_geometry | A | 12.6.3 | LR6 apex z_F -32.00 / 59.91 (DERIVED) | apex +0.1 fires |
| TE-G2 | cone angles | δ_p + δ_g = Σ within 1e-6 deg; δ = atan(z1/z2) | te_geometry | A | 12.6.3 | LR6 16/96, Σ 90 (DECLARED) | 16/95 fires |
| TE-G3 | back-cone involute | heel and toe sample points on the involute of r_b = (Z_v m / 2) cos α within 1e-3; Z_v = z / cos δ | samples JSON | A | 12.6.3 | LR6 Z_v 16.221 / 583.945 (DERIVED) | α 25 fires |
| TE-G4 | heel tooth thickness | heel pitch circular thickness = value from the addendum keys and `te_bevel.K` (s_G = p/2 − (a_P − a_G) tan α + K), less `te_bevel.backlash` / 2, within 0.005 | te_geometry | A | 12.6.3 | LO 1: s_P 6.637, s_G 4.359 (DERIVED), K 0 (DECLARED), backlash 0.30 (ASSUMED) | unmodified addendum fires; backlash not subtracted fires; K 0.1 with thickness unchanged fires |
| TE-G5 | taper to apex | toe section = heel section scaled (A − F) / A about the apex within 1e-3 | samples JSON | A | 12.6.3 | LR6 face 30 (DERIVED) | toe unscaled fires |
| TE-G6 | PSRU helix | lead = π d / tan β, d = z m_t; per-segment twist ≤ 2 acos(1 − 0.005 / r_tip); segment ends on the helix within 1e-3 | samples JSON | A | 12.6.3 | LO 3: m_t 2.000, β 21.5 (DECLARED), m_n 1.86084 (DERIVED) | β 20 fires; one-segment sun (twist 20°) fires |
| TE-G7 | PSRU counts and source parity | per stage z_r = z_s + 2 z_p; (z_s + z_r) / n integer; centre distance (z_s + z_p) m_t / 2 equals the planet centre key within 1e-4; per member tooth count, tip_r, root_r and hand equal PG within 0.01 | te_geometry, PG | A | 12.6.3 | VAL counts; LO 3 r 60.000 / 80.000, tip_r, root_r, hand (MEASURED, PG) | 3 planets on 60/100 fires; centre distance from m_n 1.8608 (59.999) fires; one planet hand L fires |
| TE-G8 | race groove and balls | both grooves V 90, flanks ±45° through their apex keys (z_F 4.50, 22.46); ball centre at ball radius from each contact surface within 1e-3; chord gap 2R sin(π / n) − d_ball > 0 | te_geometry | A | 12.6.3 | H5 74 x 12.7 on Ø302 (DECLARED); CD (MEASURED, 45.00 deg cone); LR2 1; G3 A; LO 7 gap +0.117 (DERIVED) | n = 75 fires (−0.053); upper groove drawn as an arc fires |
| TE-G9 | Topologist cross-review | `step12.6.3_topologist_crossreview.md` SIGN line; mesh senses and face classes listed | file | M | 12.6.3 | M7 | none (manual) |
| TE-G10 | race web | least web from the root cone to each groove surface recomputes to `te_race.web_min` within 0.01 and web_min > 0 | te_geometry | A | 12.6.3 | LR2 1: 6.05 drill side, 7.00 iris side (DERIVED) | lower apex at z_F -2.0 fires; web_min 2.03 fires |
| TE-B1 | FCStd and Body | FP-1 to FP-4 by import on `topend_fcstd.json`: FCStd exists, Label = instance id, one PartDesign::Body, feature and Tip; Part::Feature only for te proxies | probe | A | 12.6.4 | LLM-PLM 2.4 | Sean ctrl_nofile, ctrl_type, ctrl_nofeat reused |
| TE-B2 | part-id set | `parts_cache/topend/*.json` stems equal the PARTS registry (section A part list ids) | pytest | A | 12.6.4 | plan section A | te_spider_out absent fires |
| TE-B3 | record fields | frame z_F, moves true, `rotates` boolean, `mass_kg` > 0, make in the three words (print, cut, bought), material, features, instances; print_round only on make print | pytest | A | 12.6.4 | M3, M5, SE 4, SE 7 | moves false fires; mass_kg absent fires; rotates "yes" fires; make outside fires |
| TE-B4 | solid health | FP-7, FP-11, FP-12 by import: valid, one solid, sketch DoF 0, Revolution axes named | probe | A | 12.6.4 | LLM-PLM 2.4 | ctrl_solids reused |
| TE-B5 | feature direction | FP-10 by import | probe | A | 12.6.4 | Step 8.75.8c | Reversed Pad fires |
| TE-B6 | functional features | probed feature labels equal the record `features` labels; each part's required labels (teeth, bore, torque feature, bolt and dowel holes, groove, nut pocket, dowel hole; te_support_box: printed motor mount per motor with pilot bore and NEMA 23 or NEMA 17 bolt pattern from `te_box.n23_*`, `n17_*`) present | probe | A | 12.6.4 | LLM-PLM 7.6; G1 A | deleted hole fires; motor mount without its bolt pattern fires |
| TE-B7 | tooth count, one tool | teeth counted on a section at the heel pitch radius = z key (96, 16, PSRU counts); te_sun_shaft counted at both sun sections (60 and 20); teeth come from one PartDesign::Boolean | probe | A | 12.6.4 | LLM-PLM 2.6; LR2 F6 | 95-tooth bevel fires; te_sun_shaft with one tooth set fires |
| TE-B8 | internal sweep | every top-end pair common ≤ 0.01 mm3 | probe | A | 12.6.4 | LLM-PLM 7.4 (DECLARED) | two te solids 5 mm into each other fire; line-to-line pair reads ≤ 0.01 |
| TE-B9 | volume and bbox | FP-5, FP-6 by import | probe | A | 12.6.5 | records | ctrl_vol, ctrl_bbox reused |
| TE-B10 | STEP parity | FP-9 by import, STEP folder `output/topend` | probe | A | 12.6.5 | LLM-PLM 5.2.1 | 0.5 mm sketch shift fires |
| TE-B11 | preflight | every `pd_te_*.py` and `te_assemble.py` calls preflight before newDocument (AST); stored ParamsSha256 equals the current slice | pytest | A | 12.6.5 | LLM-PLM 5.2.1 | call after newDocument fires; slice edit fires |
| TE-B12 | probe fresh | FP-8 by import | pytest | A | 12.6.4 | | stale probe fires |
| TE-B13 | print envelope | make print: every bbox extent ≤ 300; print_round parts ≤ 360 and x, y extents within 1 % | probe | A | 12.6.4 | Design Notes 32 (DECLARED) | 310 x 200 plate fires; Ø361 round fires; round at `te_bevel.od` (336.64) passes |
| TE-B15 | tooth surfaces | every `geometry_samples.json` point (bevel heel, mid, toe; three z per PSRU member) lies within 0.01 of the built tooth face (distToShape) | probe topend.json | A | 12.6.4 | LO 1, LO 3, LO 7 | planar pinion section (0.36) fires; one-segment sun (0.27) fires |
| TE-B14 | completeness | Designer PASS file; the file lists the LR2 section 3 free-body rows re-read on the built parts and any new row with its fix | file | M | 12.6.4 | LLM-PLM 7.6 | none (manual) |
| TE-A1 | links | F-09 by import: one link per instance, count = instance sum, LinkTransform False | probe | A | 12.6.6 | LLM-PLM 2.7 | missing link fires |
| TE-A2 | join | link base z at start = drill_ring.json bbox z min − te_join.ring_underside_zF within 0.01 | probe | A | 12.6.6 | HO z_F −88 (DECLARED); ring.position_above_tip | offset +1 fires; ring top used fires |
| TE-A3 | poses | F-11 by import: every te link moves by the drill_ring dz at the 5 poses (step8col.POSE_DZ + park_dz) | probe | A | 12.6.6 | step8col (MEASURED) | one te link left behind fires |
| TE-A4 | assembly STEP | F-12 by import on topend_assembly.step | probe | A | 12.6.6 | | STEP older fires |
| TE-A5 | ledger match | C-11 logic with the join offset: link placement = ledger row within 0.01 mm, 0.01 deg | probe | A | 12.6.6 | | link displaced 0.5 fires |
| TE-M1 | pinion axes | each pinion bore axis radial, ⟂ drill axis within 0.01 deg, crosses the axis at its bevel apex key within 0.05; azimuths = te_pinion keys | probe | A | 12.6.6 | LR6 (DERIVED) | iris pinion at drill apex fires |
| TE-M2 | bevel face-cone apex | tip-edge lines of 3 teeth meet the axis at the face-cone apex from keys within 0.05; bevel axis on z within 0.01 | probe | A | 12.6.6 | LR6 | bevel tilted 0.1 deg fires |
| TE-M3 | mesh engaged | per gear pair common ≤ 0.01 and least flank distance ≤ backlash key + 0.05 | probe | A | 12.6.6 | te_bevel.backlash | pinion out 1 mm radial fires |
| TE-M4 | PSRU layout | planet centres on the centre-distance circle within 0.01, spacing 360 / n within 0.01 deg; sun and ring coaxial | probe | A | 12.6.6 | VAL psru | one planet 2 deg off fires |
| TE-M5 | race assembly | ball count = te_race.n_balls; centres on D_pitch / 2 within 0.01 at the centre z key; ball-to-ball distance > 0; each ball within 0.01 of both V groove surfaces (te_drill_flange, te_iris_bevel) | probe | A | 12.6.6 | H5 (DECLARED) | 73 balls fires |
| TE-M6 | back cap stack | z extent of cup, plate and spacers = te_backcap.length within 0.01; aft face at z_F 0 | probe | A | 12.6.6 | BC 128.5 (DECLARED) | plate 13 fires |
| TE-M7 | rod and socket | rod length = te_rod.length within 0.01; rod lower end at `te_sun.socket_floor` + `te_sun.floor_gap` within 0.01; rod z overlap with the sun-shaft hex ≥ `te_sun.engagement` − 0.01; rod across flats = `te_rod.af` = `te_sun.socket_af` = iris hub pocket A/F within 0.01; sun shaft cone in contact with the spider cone at `te_sun.seat_*` (least distance ≤ 0.01, common ≤ 0.01); socket floor read from the seated sun; no shim instance in the assembly | probe | A | 12.6.6 | R15 81.24 (DECLARED); Detail 12.6 rod and socket rows: rod top z_F 31.91, end −49.33, floor −51.33, gap 2.0 (BC), engagement 22.13 = −27.20 − (−49.33) (DERIVED); 16 A/F DN 32 (e); cone seat DN 32 (g) | rod 5 short fires; socket floor 1 high fires; rod bottomed on the floor (gap 0) fires; 8 A/F socket fires; sun lifted 0.2 off its seat fires |
| TE-K1 | sweep coverage | clash.json pair count = N_te × N_sean × 5; every Sean instance and every te proxy present; envelope flag set on every `rotates: true` instance and only those; no distance prefilter field | clash.json | A | 12.6.6 | M3, SE 4 | one Sean instance dropped fires; prefiltered run fires; flange swept as plain solid fires |
| TE-K2 | no overlap, gap floor at poses | every pair common ≤ 0.01 mm3 at all 5 poses; fixed pairs least gap ≥ G_MIN (imported, named exceptions imported); ring-borne pairs least gap ≥ `te_join.min_gap_moving` | clash.json | A | 12.6.6 | LLM-PLM 7.4; anchor top 1148.99 DN 63 (o) (DECLARED); G_MIN 10 (`probe_step8_sweep.py`); SE 3 | DN 63 (r) plant: 5 mm interpenetration, 5,435 mm3, in a relative-fixed pair (te solid into drill_ring) fires; same plant against a fixed Sean solid fires; fixed box 9.9 from a te solid fires; ring-borne pair at min_gap_moving − 0.1 fires; named-exception pair under G_MIN passes; zero control reads 0 |
| TE-K3 | no overlap, gap floor between poses | te vs fixed Sean: every sample least distance ≥ G_MIN + h / 2, or refined least distance ≥ G_MIN (exceptions: common ≤ 0.01) | clash.json | A | 12.6.6 | 8.6.5 Lipschitz rule; SE 3 | fixed box on the path at dz −250, clear at the 5 poses, fires; fixed box 9 from the path at dz −250 fires |
| TE-K4 | sweep fresh | clash.json newer than every te FCStd and every Sean FCStd and STEP read; Sean sha recorded | pytest | A | 12.6.6 | | stale file fires |
| TE-K5 | proxies sized; box-bolt access | te_motor_envelope length = body + rear keep-out keys; NEMA 23 side lead box present at the lead-box keys over the rear of the body. Each box-to-ring fastener in the TE-H2 hole set, at its driven end (head; a nut only where no pocket holds it), start pose, top end and Sean solids in place: `head_clear_radius_min` ≥ `access.head_clear_radius`; an arm of `access.key_arm_length` swept about the fastener axis in the head plane clears every solid over a contiguous `key_sector_deg_min` ≥ `access.key_sector_deg`; one access row per fastener | clash.json | A | 12.6.6 | R5 76 / 48, rear keep-out 14.0 (DECLARED), F27, SE 2; `access:` keys 25 / 60 / 150 (ASSUMED, Sean); G2 (human, DN 32) | keep-out 0 fires; lead box absent fires; solid planted 20 from one head axis fires; arm sector blocked to 50 deg fires; a `te_box.ring_holes_*` fastener with no access row fires |
| TE-L1 | release files | bom, cut_list, print_list, drilling_templates, basement_hours, assembly_order in `release/topend/`, each table with `Id` and `Cache part` columns; no TBD, TODO, XXX | pytest | A | 12.6.7 | 12.6.7, SE 10 | missing `Cache part` column fires; `operations.md` in place of basement_hours fires |
| TE-L2 | bom | every te part id in bom; qty = instance count (built) or record qty (bought) | pytest | A | 12.6.7 | | row dropped fires; qty off fires |
| TE-L3 | one route | each built id in exactly one of print_list, cut_list, agreeing with record `make`; every `bought` id has a bom buy row; zero outside rows | pytest | A | 12.6.7 | M5; DN 32 (b) | id in print and cut fires; an outside row fires |
| TE-L4 | print hours | total = Σ hours × qty within 0.1 h and equals `results/topend/print_time.json` | pytest | A | 12.6.7 | M4 | edited total fires |
| TE-L5 | make reason, no welds | every built row that is not PETG carries a reason (bevels and pinions CF-PC, DN 32 (b); steel and aluminium parts by route); zero weld rows | pytest | A | 12.6.7 | M5, build philosophy | empty reason fires |
| TE-L6 | drilling templates | lobe pattern rows equal the TE-H2 hole set and `_hole_d`, with `te_box.ring_holes_*` rows marked for Sean's ring when present; te hole rows equal probed diameters | pytest | A | 12.6.7 | M1; G2 | one coordinate off fires; `te_box.ring_holes_inner` in params and absent from the template fires |
| TE-L7 | assembly order | steps contiguous; cite bom row ids only; every te id in a step | pytest | A | 12.6.7 | BC order | unknown row id fires |
| TE-L8 | visual gate | Designer Wave 2 PASS | file | M | 12.6.7 | M7 | none (manual) |
| TE-X1 | red run | `results/topend/red_run.log` shows 62 red with reasons, TE-P4 invariant, controls fire | log | M | 12.6.1 | TDD rule 10 | none (manual) |
| TE-X2 | check run | `step12.6.8_check_results.md` signed | file | M | 12.6.8 | M7 | none (manual) |

## C. Location, runner, subsets

- Tests: `tests/test_topend.py`, pure python on JSON; pytest never launches FreeCAD (Sean's pattern). Markers `s2` to `s7` per sub-step.
- Probes under `freecadcmd` from the repo root:
  - `STEP8_FCSTD_CACHE=parts_cache/topend STEP8_FCSTD_STEP=output/topend STEP8_FCSTD_OUT=results/probes/topend_fcstd.json freecadcmd tests/probes/probe_step8_fcstd.py` (Sean's probe, unedited).
  - `freecadcmd tests/probes/probe_topend.py` writes `results/probes/topend.json` (holes, axes, teeth, mesh, race, stack, rod, links, join; sentinel TOPEND_PROBE_OK).
  - `freecadcmd tests/probes/probe_topend_clash.py` writes `results/topend/clash.json` (sentinel TOPEND_CLASH_OK).
  - `freecadcmd tests/probes/make_topend_controls.py` builds the planted shapes at test time in tmp.
- Runner: `python -m pytest tests/test_topend.py -m s<n>` per sub-step after the probes that sub-step touches (Design Notes 24: run what changed). 12.6.2 and 12.6.3 run no probe. Full run at 12.6.8: all three probes, then `python -m pytest tests/test_topend.py`.
- Tally by green sub-step (63): 12.6.1 2 (TE-P4, TE-X1); 12.6.2 8; 12.6.3 10; 12.6.4 14 (TE-H2, TE-H3, TE-B1 to TE-B8, TE-B12 to TE-B15); 12.6.5 3; 12.6.6 17; 12.6.7 8; 12.6.8 1 (TE-X2).
- Sean machinery by import: FP-1 to FP-12 comparison functions from `test_step8_fcstd_parity.py` (te allowlist passed in), F-09, F-11, F-12, F-14 functions from `test_step8_assembly_fcstd.py`, `read_tables` from `release/release_check.py`, sampling from `probe_step8_sweep.py`. No Sean file is edited.

Cut as ceremony:
- Per-id parametrization: one test per ID loops over ids and names each failing id in its message (12.2 lesson).
- Render, prose and readability tests: the Designer gates (TE-B14, TE-L8) catch reader defects; structural tests passed all 9 majors at 12.5.
- Reproducibility rebuild tests: TE-B11's stored build record covers rerun identity.
- Fastener length and print-hour cap tests: bought hardware; hours go to the human as one line (M4).
- `release_check.py` rerun on the top end: its paths and the 300 cap do not fit; TE-L1 to TE-L7 replace it.

- Utilisation, allowable, creep and contact-stress tests on printed parts: none (DN 32 (c), (d)); the free-body read is TE-F1 (keys) and TE-B14 (built parts).

Problems in the plan:
1. "zero tolerance" internal sweep: a boolean on touching faces returns noise above 0; the gate is 0.01 mm3 (LLM-PLM 7.4).
2. The 12.6.6 sweep text names no pair rule. The DN 63 (r) overlap went unreported in a sweep that worked from named pairs; TE-K1 makes coverage a counted output and TE-K2 plants the case in a pair that never moves relative to itself.
3. Closed: the stop sleeve input is deleted (SE 8); no proxy.
4. Sean's `probe_step8_sweep.py` carries Quinn's sketch3d hood and motor solids (hood_23c, motor23_x, motor17_x) as movers; once the top end is released those stand for parts that now exist. One line to Sean.
5. Closed: the box is drawn to Sean's existing holes (SE 1); TE-H3 green at 12.6.4.

## D. Signature

Signed: The Software Engineer, 2026-12-10. Red run `results/topend/red_run.log` (`python -m pytest tests/test_topend.py -v -rf`): 126 collected, 63 TE tests and 63 `test_ctrl_` controls; 62 TE tests red, each on the MISSING input of the sub-step that owns it (12.6.2 8, 12.6.3 10, 12.6.4 14, 12.6.5 3, 12.6.6 17, 12.6.7 8, TE-X1 1, TE-X2 1); TE-P4 passed (invariant); 63 of 63 controls fire, 4 of them (TE-B8, TE-K2, TE-K3, TE-K5) on shapes built by `make_topend_controls.py` under freecadcmd. `tests/` collects 5412 (5286 before). Commit ________ (orchestrator).

## Amendments 2026-12-10

Source: `step12.6.0_engineer_revision.md` section G (SE = Systems Engineer review, LO = Loftsman review).

| Amendment | Result | Change |
|---|---|---|
| TE-B15 new (LO 7) | applied | 12.6.4; controls planar pinion section 0.36, one-segment sun 0.27; count 62 to 63 |
| TE-P3 (SE 6) | applied | one contiguous block; control: section inside the block fires, Sean section appended after passes |
| TE-P4 (SE 6) | applied | `quinn:` commits since BASE_SHA only; control: Sean commit on `ring.thickness` passes |
| TE-H1 (SE 1) | applied | values equal BASE_SHA; control: coordinate moved 1 fires |
| TE-H3 (SE 1) | applied | green at 12.6.4 on the existing ring; 12.6.8 red-close clause removed |
| TE-B3 (SE 4, SE 7) | applied | `rotates`, `mass_kg`; controls: mass_kg absent, rotates non-boolean |
| TE-B13 (LO 2) | applied | passing control reads `te_bevel.od` (336.64) |
| TE-G4 (LO 1) | applied | reads K and backlash; control: backlash not subtracted fires |
| TE-G6 (LO 3) | modified | β DECLARED, d = z m_t; quarter-turn criterion replaced by the LO 3 twist rule; control: one-segment sun |
| TE-G7 (LO 3) | applied | centre distance from m_t within 1e-4; PG parity on count, tip_r, root_r, hand; controls: m_n value, flipped hand |
| TE-G8 (LO 7) | applied | chord gap; n = 75 gives −0.053 |
| TE-G10 (LO 8) | applied | reads `te_race.web_min`; control: web_min 2.03 fires |
| TE-K1 (SE 4) | applied | envelope flag on `rotates` instances; control: flange as plain solid fires |
| TE-K2 (SE 3) | applied | G_MIN on fixed pairs, `min_gap_moving` on ring-borne; controls at 9.9 and floor − 0.1; exception pair passes |
| TE-K3 (SE 3) | modified | G_MIN floor carried between poses (G_MIN + h / 2 sample rule); control: box 9 from the path |
| TE-K5 (SE 2, SE 8) | applied | NEMA 23 lead box added, `te_stop_sleeve_env` dropped; control: lead box absent |
| TE-L1 (SE 10) | applied | `Id`, `Cache part`, basement_hours.md; TE-L3 and 12.6.7 text follow |
| TE-M7 (LO 6) | applied | rod lower end at `te_sun.socket_floor`; control: floor 1 high |

Applied 16, modified 2, rejected 0.

Signed: The Software Engineer, 2026-12-10 (12.6.1); coded in `tests/test_topend.py`.

## Amendments r2 2026-12-10

Source: `step12.6.0_engineer_revision_r2.md` section D, `step12.6.0_manager_close.md` C2, Design Notes 32 (gate answers G1 A, G2, G3 A; ruling (d)).

| Amendment | Result | Change |
|---|---|---|
| Section A 12.6.2 | applied | TE-F1 for TE-R1; box-to-ring hole set defined as `ring.support_box_holes` plus `te_box.ring_holes_*` |
| Section A 12.6.4 | applied | `make` words print, cut, bought |
| Section A 12.6.6 | applied | clash.json carries the access rows for TE-K5 |
| TE-P5 | applied | race groove keys replace the insert sections |
| TE-P6 | applied | race web_min replaces insert sections |
| TE-P7 | applied | `te_rod.af` (DECLARED) and `te_sun.seat_*` (MEASURED) sources |
| TE-R1 to TE-F1 | modified | free-body keys per section D; G2 key labels read "inner pair used / not used" (G2 is the Engineer's access call); "every input names a te_ key" dropped, TE-F1 has no inputs |
| TE-G8 | applied | V 90 both grooves, source CD and LR2 1; control added for G3 A: upper groove as arc fires |
| TE-G10 | applied | race web; controls lower apex z_F -2.0, web_min 2.03 |
| TE-B3 | applied | three make words; control: make outside fires |
| TE-B6 | modified | recess dropped, nut pocket and dowel hole added; G1 A: printed motor mount labels and NEMA bolt pattern on te_support_box; control: mount without bolt pattern fires |
| TE-B7 | applied | te_sun_shaft counted at 60 and 20; control: one tooth set fires |
| TE-B14 | applied | Designer file lists the LR2 section 3 free-body rows re-read |
| TE-H2 | modified | reads the recorded hole set (`ring.support_box_holes` plus every `te_box.ring_holes_*`); control: inner pair in params, absent from the box fires |
| TE-H3 | modified | reads the same hole set; a new hole red until Sean's ring carries it; control: inner pair absent in the ring fires |
| TE-K5 | modified | G2 access check folded in: per box-to-ring fastener driven end, `access.head_clear_radius`, `access.key_sector_deg`, `access.key_arm_length` at the start pose; controls: planted solid 20 from a head, sector blocked to 50 deg, fastener with no access row; count stays 63 |
| TE-M5 | applied | ball within 0.01 of both V groove surfaces |
| TE-M7 | applied | C2 (floor + floor_gap, engagement, rod bottomed control) plus section D (A/F chain, cone seat, no shim; controls 8 A/F, sun lifted 0.2); Source re-derived from the Detail 12.6 rod and socket rows |
| TE-L3 | applied | zero outside rows; control: an outside row fires |
| TE-L5 | applied | reason on every built row that is not PETG |
| TE-L6 | modified | reads the TE-H2 hole set; control: inner pair absent from the template fires |
| Section C cut list | applied | ratings line struck; DN 32 (d) line added: no utilisation, allowable, creep or contact-stress tests |
| Section C tally | applied | unchanged, 63 (TE-F1 green 12.6.2 for TE-R1) |
| Amendments, TE-G10 row | applied | control reads web_min 2.03 |

Applied 18, modified 6, rejected 0.

Signed: The Software Engineer, 2026-12-10 (12.6.1); TE-M7 carries the C2 amendment (rod lower end = `te_sun.socket_floor` + `te_sun.floor_gap` within 0.01; overlap >= `te_sun.engagement` - 0.01; control: rod bottomed on the floor fires) and the section D additions; all coded in `tests/test_topend.py`.

## Amendments 12.6.1 2026-12-10 (suite build)

| Amendment | Result | Change |
|---|---|---|
| A1 BASE_SHA | applied | `b579149` (12.6.1 open commit; params.yaml is the same at 12.6.1); TE-P4 and TE-H1 read it |
| A2 TE-P1 and MEASURED | modified | `common.STATUSES` has no MEASURED, so `validate_params` rejects `te_sun.seat_*`; TE-P1 drops that one message on te_ keys and TE-P2 holds te_ statuses to the four tags; `common.py` unedited |
| A3 Sean probes by AST | modified | `probe_step8_sweep.py` and `probe_step8_assembly.py` run main() at import; `G_MIN`, `named_exception`, `sweep` and `rows` load from their AST without the main() call (`probe_topend_clash.sean_sweep_ns`, `probe_topend.sean_rows`); no Sean file edited |
| A4 te proxies in FP-3 and F-09 | modified | Sean's allowlists name his proxies only; TE-B1 and TE-A1 accept a Part::Feature (link) for `te_motor_envelope` and `te_fastener_heads` and run FP-3 / F-09 by import for every other part |
| A5 TE-M2 measure | modified | face-cone apex from the tip radius on two sections across the tooth band (the envelope of every tooth); criterion unchanged: axis crossing within 0.05 of `te_bevel.face_apex_z_<set>`, axis within 0.01 deg of z |
| A6 TE-G8 control | modified | n = 75 gives -0.0536 (prints -0.054); the control asserts the chord gap below 0 |
| A7 labels and markers | applied | TE tests: discriminator, green_at_12, s<n>; TE-P4 and every control: invariant, green_at_4 (conftest label rule), s<n>; s1 to s8 registered in `conftest.py`; controls are named `test_ctrl_TE_<id>_...` so pytest collects them |
| A8 key and part-id contract | applied | the te_ key names and the PARTS registry the checks read are listed in the `tests/test_topend.py` docstring; 12.6.2 and 12.6.4 add keys freely, a rename comes back as an amendment |
| A9 TE-X1 | applied | red in the run that writes the log (the log is written after it); green on every later run; it is one of the 62 |

Applied 4, modified 5, rejected 0.

Signed: The Software Engineer, 2026-12-10.

Word count: 1425 excluding the test and amendment tables (63 test rows)

## Amendments 12.6.2 2026-12-10 (params regression)

| Amendment | Result | Change |
|---|---|---|
| A10 test_params_bom scoped to jig sections | applied | `tests/test_params_bom.py` gets a module `params` fixture = `jig_scope(load_params())`, the te_ top-level sections dropped (conftest `mutated` resolves to it in that module). P1, P2, P7, P10, P20, P23 and the envelope guard read Sean's sections as before; te_ statuses and provenance stay with TE-P1, TE-P2, TE-P7 and `build_parts/te_keys.py` SOURCES. `common.STATUSES` unchanged: adding MEASURED would loosen `validate_params` for Sean's sections and still leave P7 red on 159 te_ register rows and the counts line. Control `test_P0_jig_scope_drops_only_te_sections`: a bad status planted in `core` fires after scoping; one planted in a te_ section fires unscoped and is dropped scoped. `report_assumptions.md` regenerated from `bom_tools.gen_assumptions_md(jig_scope(p))`: the 12.6.2 status change of `ring.support_box_holes` and `ring.support_box_hole_d` (ASSUMED to DERIVED) removes their two rows; counts line ASSUMED 396, DERIVED 209, total 785. Open: `bom_tools.main()` reads the full params; a rerun writes te_ rows and te_ counts into `report_assumptions.md` and turns P7 red until it applies the same scope |
| A11 te_geometry.py lane aggregator | recorded | `build_parts/te_geometry.py` aggregates the three 12.6.3 lane modules; until all three land, TE-G tests stop on ModuleNotFoundError in place of MISSING; clears when the lanes land; no test change |
Applied 1, recorded 1, modified 0, rejected 0.

Signed: The Software Engineer, 2026-12-10 (12.6.2).

## Amendments 12.6.4 2026-12-10 (lane batch)

| Amendment | Result | Change |
|---|---|---|
| A-B2-4 probe Body shape | applied | `tests/probes/probe_topend.py` `open_bodies`: a one-solid Compound (FreeCAD 1.1.4 `Part.getShape` of a Body) is replaced by its solid, so every `.CenterOfMass` read in the probe gets a Solid. Run: TOPEND_PROBE_OK, 24 parts, 22578 internal pairs |
| A-B2-1 te_sun_bushing_lower | applied | removed from PARTS (lower journal deleted by PSRU C2, Topologist ruling; `te_sun.bushing_lower_id` dropped from params). A8 rename rule. TE-B2 control unchanged |
| A-B2-3 TE-B11 proxies | applied | `te_b11` skips F-14 on `pd_<proxy>.py` for TE_PROXIES; `b11_inputs` drops proxy instances from the ParamsSlice set. Control: bad F-14 source on `pd_te_fastener_heads.py` passes, the same source on `pd_te_support_box.py` fires |
| 12.6.6 P1 TE-K2 mount contact | applied | record field `mounts_on: [Sean instance ids]`; `mounts_of(records())` feeds `te_k2`. A mount pair (ring-borne) skips `te_join.min_gap_moving` and keeps common <= 0.01; `mounts_on` naming a fixed part fires. Controls: box on drill_ring at 0 passes with the field and fires without it; same box 6.9 from link_socket fires; mount pair common 1 mm3 fires; `mounts_on` tower fires. Lanes set `mounts_on: ["drill_ring"]` on `te_support_box` and `te_fastener_heads` |
| 12.6.6 P2 floor tolerance | applied | TE-K2 and TE-K3 compare `least < floor - 1e-6` (FLOOR_TOL). Controls: 6.999999999999968 against 7.0 passes; G_MIN - 1e-9 between poses passes; 6.9 and 9.9 still fire |
| 12.6.6 P3 TE-A2 base z | modified | TE-A2 reads every link: base = link z at start - `source_z` (source Body Placement z), each within 0.01 of the join; probe writes `source_z` per link and `join.base_z_start` as link z - source z. Controls: Bodies at z 5 with links carrying it pass; one link without the offset fires; missing `source_z` fires |
| 12.6.6 P4 rotation axis | applied | record field `rotates_axis` [[point], [dir]] (z_F axis when absent); TE-K1 compares it with the clash row `envelope_axis` (z_F when absent) within 1e-6. Control: radial axis in the record, z envelope fires; matching `envelope_axis` passes. Driver (`probe_topend_clash.py`) writes `envelope_axis` and revolves about it: lane 3 |
| 12.6.7 TE-L2 fastener heads | applied, plan text | the `te_fastener_heads` bom row carries the proxy record's `qty` or instance count; fastener sizes and counts sit in rows with Cache part `te_fast`, outside the per-part sums. No test change |
Applied 7, modified 1, rejected 0.

Signed: The Software Engineer, 2026-12-10 (12.6.4).

| Amendment | Result | Change |
|---|---|---|
| 12.6.4 P4a instance spin axis | applied | instance field `spin_axis` [[point], [dir]] (z_F) overrides record `rotates_axis`, which overrides the z_F axis. A record with any instance `spin_axis` must be `rotates: true`, and then every instance carries one. TE-K1 compares the resolved axis with the clash row `envelope_axis` within 1e-6. `probe_topend_clash.spin_axis` reads instance `spin_axis` (was instance `rotates_axis`). Planets: `rotates: true`, no axis; the z_F orbit envelope contains the own-axis spin. Controls: two instances with own axes pass; wrong envelope axis fires; a spinning instance with no `spin_axis` fires; instance axes on `rotates: false` fire |
Applied 1. Signed: The Software Engineer, 2026-12-10 (12.6.4 P4a).

| Amendment | Result | Change |
|---|---|---|
| 12.6.4 P4a TE-B7 instance teeth | applied | `probe_topend.teeth_entries(rec, ins)` = instance `teeth` list, else record `teeth`; `count_teeth` shells use it, so pinions 210 and 330 are counted on their own axes (lane C2: 16 / 0 / 0 on the record axis). Control `test_ctrl_TE_B7_instance_teeth_axis_used`: instance list wins, record list without one. Shared probe rerun deferred to the orchestrator after C3 |
Applied 1. Signed: The Software Engineer, 2026-12-10 (12.6.4 P4a, TE-B7).

| Amendment | Result | Change |
|---|---|---|
| 12.6.4 P4b TE-M3 flank gap | applied | `probe_topend.flank_gap(a, b, margin=3)`: the larger shape clipped to the smaller's bbox enlarged by 3, then `distToShape`; full call when the clip is empty. `gear_pairs.least_flank` uses it (lane C2: full-gear call reads a false 0 at a toe vertex 69 to 268 from each drill pinion; clipped 0.1161). Control `test_ctrl_TE_M3_flank_gap_clipped` (shape controls `m3_flank_0_2`, `m3_flank_5`): cube 0.2 over a 400 plate reads 0.2, 5 over reads 5 in either argument order. Shared probe rerun deferred to the orchestrator |
Applied 1. Signed: The Software Engineer, 2026-12-10 (12.6.4 P4b).

| Amendment | Result | Change |
|---|---|---|
| 12.6.4 P4c TE-M4 sun axis from geometry | applied | `probe_topend.axis_xy(sh)`: z-parallel cylindrical faces grouped by centre xy (0.005), the group with the largest area gives the axis; centre of mass only when no such face exists. `psru.<stage>.sun_axis` uses it (lane C3: tie nut pocket at theta 180 moves the centre of mass about 0.05). TE-M4 criterion unchanged. Control `test_ctrl_TE_M4_sun_axis_from_geometry` (shape controls `m4_sun_pocket`, `m4_sun_shift`, `m4_sun_pocket_com`): pocketed sun reads [0, 0] and passes while its centre of mass is 0.227 off; the sun translated 0.05 fires "sun and ring axes 0.050 apart" |
| 12.6.4 P4a TE-B7 planets | confirmed | `pd_te_planet_out.py` (planets in and out) writes per-instance `teeth` with the shell axis at each planet centre (`instance_extra`); `teeth_entries` reads them. No change |
Applied 1, confirmed 1. Signed: The Software Engineer, 2026-12-10 (12.6.4 P4c).

| Amendment | Result | Change |
|---|---|---|
| 12.6.4 P4d clipped gear booleans | applied | one helper `probe_topend.clip_near(a, b, margin)` (bigger shape clipped to the smaller's bbox grown by margin) serves `flank_gap` (P4b) and new `clip_common`. The common lies inside the smaller's bbox, so the clipped volume equals the full common. Uses: `gear_pairs.common` (grow 3, `clip_box` written per entry; lane C3: full helical common about 500 s per pair, 22 pairs); `internal_sweep` pairs with a gear instance (record or instance `teeth`; grow 1); `rod.seat.common` sun to seat (grow 1). Overlap limit 0.01 and box-gap tolerance 1e-6 unchanged. Control `test_ctrl_TE_M3_clip_common_keeps_planted_overlap` (shape controls `p4d_push`, `p4d_clear`, `p4d_sweep`): planet stand-in pushed 0.2 radially into a ring reads nonzero clipped, equal to the full common within 1e-6, clip box 46 wide; 0.2 short reads 0; the pushed pair fires TE-B8 through the gear path. Shared probe not run |
Applied 1. Signed: The Software Engineer, 2026-12-10 (12.6.4 P4d).

| Amendment | Result | Change |
|---|---|---|
| 12.6.4 P4e probe speed | applied | `probe_topend.py`: stage log (`TOPEND_STAGE <name> <s>`, every 50 sweep booleans); touch-only bbox pairs skipped (common 0); `GearTree` (gear split once into axis-aligned leaves; common = sum over leaves, exact; distance over near leaves with the grow rule, full call otherwise; a point inside reads 0 through `isInside` on its leaf); tooth_surface and race distances on the tree; `flank_gap` falls back to the full call at a clipped distance of margin or more. Control `test_ctrl_P4e_gear_tree_matches_full_calls` (shape control `p4e_tree`, 24T and 96T stand-ins, LEAF 20): common equal to the full call within 1e-6 or 1e-5 relative, 0.2 push nonzero, distances equal to the full call for on-face, 0.05 out, 0.05 in, balls 3 and 10 clear; flank_gap reads 3.5 where the clip alone read 4.33. Runs and timings: `step12.6.4_P4e_probe_speed.md` |
| 12.6.4 P4f contact guard | applied | gear against gear and every GearTree pair: distance first (`near_dist`, capped at grow 1, no full-gear call); common only at a least distance of 1e-6 or less; the pair test runs in a separate freecadcmd (`guarded_pair`, `tests/probes/topend_common_worker.py`, BREP hand-off, 180 s, env TOPEND_GUARD_S); a timeout records the pair in `internal.unresolved`. gear_pairs: `mesh_pair` (clipped distance first, common at contact). Cause: mesh flanks in line contact (`te_pinion_iris_210` / `te_iris_bevel`) and the D12 stub in the D12 pinion bore hung the in-process boolean and distToShape. Controls (`p4f`): 0.2 tooth push reads nonzero through tree, mesh, guarded and in-process paths; 0.13 flank gap reads 0 with the gap; a 0.01 s guard reads unresolved; TE-B8 fires on an unresolved pair |
| 12.6.4 P4g declared fits | applied | `tests/probes/topend_fits.json` (74 fits): cyl by coaxial cylinder faces at the params diameters (6 stub shafts in the pinion bores, rings in the cup D220 bore), face by seat faces at a params z (input ring under the cup shoulder), clip by the lane C3 method in the guarded worker (65 C3 fits). Fit pairs get no sweep boolean; `internal.fits` rows carry gap and ok. TE-B8 fails on undeclared unresolved pairs and on fits outside their stated gap (tol 0.005). Ruling 2026-12-10 (human agrees): shaft-in-bore and ring-in-cup are designed fits. Control `test_ctrl_TE_B8_declared_fit_by_geometry` (`p4g_fits`): D12 in D12 passes; shaft pushed 0.2 past line-to-line fails with gap -0.2; a 0.13 gap passes as declared and fails as line-to-line; seat pushed 0.2 fails; C3 clip method seat passes and push fails with common > 0.01 |
Applied 3. Controls 69 passed. Signed: The Software Engineer, 2026-12-10 (12.6.4 P4e, P4f, P4g).
