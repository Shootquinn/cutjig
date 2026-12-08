# Step 8.6 exploratory build: rings, columns and rail hardware (the Engineer, 2026-12-08)

Work order `research/sean/cr_scratch/step8.4_engineer_work_order.md` rows 14 to 31, merges M-3, M-4, M-5, M-7, M-8. Suite `tests/test_step8_parts.py`.
Result: every 8.6 part built, 176 of 179 tests green, 8.5 at 60 of 60. Three reds: one rating (descent cleat joint, sf 1.68 against 2.0) and two hole groups on the rotated columns, which come from a suite zone defect (section 4). The motor works at mu 0.15 and is 3.7 percent short on capture lift at mu 0.20 (section 1).

Tags: MEASURED (read from a solid, a probe or a document), DERIVED (computed here), DECLARED (catalogue or standard), ASSUMED (working value).

## Corrections to the brief

1. **D1 box drop is 47.0, not 37.0.** Dropping the torsion-box top 37.0 leaves 0.00 to the keep-out at top_stop (DERIVED). W11 needs a gap above 0, and D1's own text calls for g_min 10. The box top is built at z_S 852.99, 47.0 below Quinn's 899.99. The section render shows 10.00 at top_stop (MEASURED, V2).
2. **`ring.material` is renamed `ring.material_grade`.** A key whose leaf is `material` is a printer key to `common._PRINTER_KEY` / `validate_params`. Writing it back fired test_params_bom P1 and P20 ("printer key ring.material", e86/bom_after.txt). The suite NEW_KEYS entry is renamed to match: `tests/test_step8_parts.py` line 346, `"ring.material": "8.6"` became `"ring.material_grade": "8.6"`. This is a test-defect fix. Backup: `_scratch/cutjig/open4/e86/test_step8_parts_before.py`.
3. **The stop face is the nut body top.** M-3 voids the nut housing. The brass flange nut hangs under the plate, and its body comes up through the D25 pass hole to z_S 1765.39 at start (Quinn nut_a, MEASURED). At top_stop that top reaches 1895.39, which is the face of the top guide's stop boss. The stop sleeve's D45 counterbore has no housing to take, so the stop sleeve is dropped and the boss is solid D50.
4. **Motor curve source.** StepperOnline's current curve (DM320T, 24 V, 1600 microsteps) returns 403 and was not read. The values used come from the sister-store copy of the 17HS19-2004S curve (2 A, 24 V, half step; 2017, modified 2019). It carries no revision.
5. **Gusset sleeve does not fit the tube.** `base.foot_gusset_sleeve` [14, 8.5, 56] gives a sleeve length of 56, but the tube is 52 inside and 60 outside (DECLARED, 60 x 60 x 4). The sleeve fits neither between the walls nor through them. Section 6, item 6.
6. **"G1" here is Quinn's G2** (the work order's own correction 2). It is the S3 drill-flange pocket, and no 8.6 part carries it. It closes with the S3 freeze.

## 1 Params write-back (motor keys first)

Every line below is tagged `[Step 8.6 write-back, Design Note 61]`. Written as LF bytes; backup at `_scratch/cutjig/open4/e86/params_before.yaml`.

**Motor: StepperOnline 17HS19-2004S1.** NEMA 17, 0.59 N m, 48 long. Drawing DWG A0842 REV 0, 2025-08-01 (distributor copy https://static.maritex.eu/file/display/5sXxpHH1SP-JwnhJEZ0lhfX-xdYKZRi3/17HS19-2004S1_Full_Datasheet.pdf). Pull-out curve from https://www.oyostepper.com/images/upload/File/17HS19-2004S1_Torque_Curve.pdf. Notes in `_scratch/cutjig/open4/e86/motor_datasheet.md`.

| Key | Value | Status |
|---|---|---|
| `liftmotor.model` | 17HS19-2004S1 | DECLARED |
| `liftmotor.holding_torque` | 0.59 N m | DECLARED (DWG A0842 REV 0) |
| `liftmotor.pullout_150rpm` | 0.42 N m (1000 pps, half step) | DECLARED (curve, plotted point) |
| `liftmotor.pullout_500rpm` | 0.37 N m (3333 pps, read between 3000 and 4000, +-0.01) | DECLARED (curve, read) |
| `liftmotor.rated_current` | 2.0 A | DECLARED |
| `liftmotor.body`, `bolt_pattern`, `pilot`, `shaft_od` | 42.3, 31.0, [22.0, 2.0], 5 | DECLARED (NEMA ICS 16) |
| `liftmotor.length` | 48 | DECLARED (drawing, max) |
| `liftmotor.rear_keepout` | 95 | ASSUMED |
| `liftload.f_stall_up` | 402.61 N | DERIVED: 2 pi T eta / lead at T 0.59, mu 0.15, eta 0.3258 (409.44 at 0.6 reproduces) |

Motor margins. Demands are DERIVED from step2_lift_decision.md 6.2; the formulas reproduce its 0.375, 0.436 and 0.555.

| Case | Demand | Motor | Result |
|---|---|---|---|
| Capture lift at 150 rpm, mu 0.20 | 0.436 N m | pull-out 0.42 | **short 3.7 percent** (96.3 percent of demand) |
| Capture lift at 150 rpm, mu 0.15 | 0.355 N m | pull-out 0.42 | passes, 84.5 percent used |
| Rapid at 500 rpm | 0.375 N m | pull-out 0.37 | short 1.3 percent, inside the +-0.01 reading; 450 rpm reads 0.39 (passes, 22.5 mm/s) |
| Retract bind (static) | 0.555 N m | holding 0.59 | passes, 94.0 percent used |
| Bind at mu 0.15 | 0.452 N m | holding 0.59 | passes, 76.6 percent used |

The curve dips to 0.30 N m at 60 rpm (400 pps, MEASURED). Keep every lift ramp clear of 60 rpm. Closures: R2-7a (model named, 0.59 is above the 0.45 class), R2-9 and DN23-a close on the table above. R2-8 and Q8 close with the 3.7 percent capture-lift shortfall at mu 0.20 named. Sean picks one of two holds: mu 0.15 is the capture value (lubricated Tr14x3 bronze), or capture runs at 450 rpm max with a 2.2 A driver (the current-sheet test current). The rejected alternative is a 0.65 N m 60-long body. It fits, since body length is open behind the 95 keep-out, but it costs a new curve read.

**8.6 keys** (all with source and status in params.yaml):
- `guide`: block_bolt_hole 4.5, block_bolt_pattern [26, 26] DECLARED; rail_bolt_pitch 60, rail_bolt_end 20, rail_bolt_tap_drill 3.3; rail_seat_straightness 0.283 DERIVED.
- `jackscrew.bar_length` 831.56 DERIVED.
- `descent`: cleat_bolts [2, 14.2, 9.0], cleat_moment 233.9 N m DERIVED, pad_bolts [2, 6.6], shim_set [0.1, 0.2, 0.5] ASSUMED.
- `frame_upper.weld_sequence`.
- `link`: ring_hole_drill 8.3 (through the 12 plate, insert from the underside), stab_hole 9.0 DECLARED.
- `top_bracket.washer_plate` and `bottom_bracket.washer_plate`.
- `ring`: r_max_at_rail 235 DECLARED, nut_screw_tap_drill 4.2, bracket_bolt_hole 5.5, bracket_insert_hole 6.4, material_grade 6061-T6, screw_pass_hole 25 DERIVED, support_box_holes and support_box_hole_d 6.6 ASSUMED.
- `top_guide.column_bolts` [2, 9.0, 9.0].

**Rating write-backs:**
- `icd.column_foot_moment`: 100 ASSUMED becomes **255.3 N m DERIVED**. That is the one-pad N5 at the pad about the column axis: 191.8 radial, 168.5 tangential.
- `stop.rated_load` stays at 1852.9 N. Its source now names the 8.6 component ratings.

`report_assumptions.md` was regenerated via `bom_tools.gen_assumptions_md`. Counts: DECLARED 111, ASSUMED 344, VERIFIED 38, DERIVED 186, total 679.

## 2 Parts built

Run `freecadcmd build_parts/step8_build.py` with STEP8_PARTS=frame_upper,ring,ring_brackets,stabilizer,lift_stack. Output: STEP8_BUILD_OK in 11.0 s, every instance valid and one solid (MEASURED). STEPs are in `output/step8/`, metadata in `parts_cache/step8/`.

| Part (instances) | Module | Make | Mass each, kg (MEASURED) | Function features |
|---|---|---|---|---|
| column (3) | frame_upper.py (M-7) | tube 60 x 60 x 4, foot plate 210 x 210 x 10, weldment | 17.18 | rail M4 taps: upper run 12 at 60, lower run 13 at 60; seat M8 near 14.2 / far 9.0; gusset 2 x 8.5 both walls; cleat near 14.2 / far 9.0; top-guide 2 x 9 radial; plate 8 x D9 on the slot lines, 4 x D9 gusset flange |
| tie_ring (1) | frame_upper.py (M-8) | steel box r 200 to 326, 50 tall, flanges 5, webs 3 | 20.30 | 3 internal stubs over the columns, 3 x D6 vents, welds and weld sequence in features |
| rail (6) | frame_upper.py | HGR15 cut | 1.26 avg | D4.5 / cbore 7.5 x 5.3 at pitch 60, end 20 |
| drill_ring (1) | ring.py (M-3) | flat 6061-T6 plate 12 | 3.84 | base r 230 (r 230 at the rails, MEASURED), lobes r 262 at 90 / 210 / 330, bore D260, 3 x D25 pass holes, 9 x M5 tap 4.2 on PCD 32, 12 x D5.5 top-bracket bolts, link 3 x D8.3, 12 x D6.6 drive support box |
| link_rod (3) | ring.py | M8 rod, D8 x 742 | 0.29 | r 150 at 90 / 210 / 330 |
| top_bracket (3) | ring_brackets.py | printed CF-PC | 0.127 | flange 10 on the HGH15CA face, 4 x D4.5 on 26, washer slot 40 x 3, bar halves at abs(t) 17.5 to 59.7, blades 4, 4 x D6.4 inserts; print bbox 75.7 x 119.4 x 42 |
| bottom_bracket (3) | ring_brackets.py | printed CF-PC | 1.42 | one HGH15CA (centre z_S 788.09), torsion box walls 12 and 2 diaphragms 6, box top 852.99, body to 942.39, 2 feet with 8 x D6.4 inserts, 4 x D10 driver holes, washer pocket; print bbox 240 x 119.4 x 107 |
| stabilizer_ring (1) | stabilizer.py | 6061 plate 20 | 2.80 | 3 roller pockets, 3 x link D9, 6 x D5 H7 shoulder, 24 x D5.5 bracket bolts |
| roller_carrier (3) | stabilizer.py | steel 10 | 0.108 | KRE32 stud D12 at r 92.2, 2 x M4 tap |
| anchor_block / anchor_cover (3 + 3) | lift_stack.py | 6061 | 0.154 per pair | D26 seat 16 deep for the 7000 pair, D20 shoulder, D16 cover bore, 4 x M4 cover, 4 x M3 motor standoffs, 4 x M4 carrier taps |
| loadcell_carrier (3) | lift_stack.py | steel | 0.363 | web, pad, foot 10; 4 x D4.5, 2 x D6.6 on the cell centre |
| loadcell_seat (3) | lift_stack.py | steel L | 0.488 | leg z_S 969.99 to 1039.99, shelf to 1059.99; 2 x M8 tap 6.8 through the leg; 2 x D6.6 |
| top_guide (3) | lift_stack.py (M-4) | 6061, one body | 0.352 | guide block and column bracket, 6000-2RS seat D26 x 8 at z_S 1929.55, D50 stop boss to 1895.39, 2 x D9 radial, home-switch tab with 2 x M2.5 |
| descent_arm (3) | lift_stack.py (M-5) | steel flat weldment, bolted | 1.49 | cleat and arm 40 x 20, post 40 x 15 to z_S 1232.39, 2 x D9 along t, 2 x M6 tap in the post top; welds a6 |
| descent_pad (3) | lift_stack.py | steel 40 x 15 x 12 | 0.050 | face z_S 1244.39, 2 x D6.6, shims under it |
| jackscrew (3) | lift_stack.py | Tr14x3 bar, ends turned | 0.960 | 831.56: D8 coupling end, D10 journal, D14 thread drawn as major cylinder, D10 top journal |
| coupling_sleeve (3) | lift_stack.py | bent sheet 1 | 0.046 | 42 x 42 x 36 with a 1 mm seam |
| liftmotor (3) | lift_stack.py | bought 17HS19-2004S1 | 0.35 (`liftmotor.mass` override; drawing gives "--") | face 42.3 chamfered, pilot D22 x 2, shaft D5 x 24, 4 x M3 x 4.5 on 31.0, face z_S 1087.99 |
| motor_keepout (3) | lift_stack.py | probe prism, not a part | 0 | 42.3 square from the face down 95 |

**8.5 carry, foot_gusset W4: green.** The probe now splits coaxial same-radius bores that are not contiguous along their axis, which gives two holes for the two tube walls. All six W tests on foot_gusset pass (MEASURED, run2v).

**Retired.** `build_parts/stop.py` (the column-face stop) is replaced by descent_pad and descent_arm. Its RETIRED header now names them. The other modules in 1.5 (`base.py`, `frame.py`, `frame_profiles.py`, `bracket.py`, `foot.py`) were retired at 8.5 with headers in place. No test imports `stop.py` (grep of tests/).

**Probe rewrite** (`tests/probes/probe_step8_parts.py`, backup at e86/probe_before.py):
- Loads 8.5 and 8.6 STEPs.
- Moving parts (meta `moves`) are offset per pose. The offsets are checked against Quinn's ring: +125 / 0 / -500 / +125 / +130.
- Quinn ids are measured to the true Quinn solids from `jig3d_start.step`, translated per pose, when the box gap is 25 or less. Otherwise the box gap is recorded as a lower bound.
- Distance cache is keyed on (other id, offset).
- The collet skip lets motor_keepout through.
- Non-contiguous coaxial bores split into separate holes.
- HGH15CA catalogue M4 holes are added on carriage_x and stab_carriage_x (upper block).
- 8.6 datums are added; column and part masses come from the build.

Run: PROBE_OK, 89 instances, 718 s.

## 3 Ratings (`results/step8_ratings.json`, `build_parts/step8_ratings.py` ratings_86)

Allowables: S235 at 235 MPa (ASSUMED); fillet throat 94 MPa (ASSUMED, 0.4 x 235); 6061-T6 at 240 MPa (ASSUMED); 8.8 bolts at 640 MPa yield (DECLARED, ISO 898-1); printed values from params. sf_min is 2.0.

| Rating | Load | Capacity | sf | Governing element |
|---|---|---|---|---|
| descent_pad_post_arm | 1852.9 N | 7505.0 N | 4.05 | arm bending at the cleat end, 40 x 20 flat, lever 83.5 (weld a6 7523 N close behind) |
| **descent_cleat_joint** | 233.9 N m | 392.8 N m | **1.68 (fails 2.0)** | 2 x M8 8.8 at pitch 20: worst shear 10515 N (twist 191.8 N m over 20 mm) and tension 5648 N, interaction |
| column_foot | 255.3 N m | 1278.8 N m | 5.01 | foot weld a4 all round; tube 2612.6, bolts 5788.3 |
| top_guide_stall_up | 402.61 N | 1182.3 N | 2.94 | far column wall under the M8 nuts (strip 30 x 4 over span 52); bolt tension 738 N per bolt |
| bottom_bracket_one_block | 100 N | 406.6 N | 4.07 | two feet blades 5 x 34.7 x 32, radial, yield_xy; HGH15CA moment 489 (MP/MY 100 N m ASSUMED catalogue) |

Cases: column foot T-nut pull-out is 843 N worst, with 1685 N required (ASSUMED, no vendor figure; same open pull test as 8.5). The cleat joint friction grip is 6000 N (2 x 15 kN preload, mu 0.2, ASSUMED) against a 21030 N shear demand. The cleat slips into bearing before N5, so pad coplanarity at 0.05 is a fitting setting that does not hold under N5.

**Rail straightness and parallelism.** Coaxiality entry [2] 0.283 is now `guide.rail_seat_straightness`: each rail seat is dialled along the run on the welded column before fitting, an 8.7 inspection value. Entry [3] 0.15 is the HGH15CA on HGR15 running parallelism. The HIWIN C-grade figure is about 0.02 over 1 m (ASSUMED, catalogue not read here), inside 0.15. Upper and lower runs on one column share the same dialled seat face, s 245. The chain sum stays at 0.953 against the 1.0 budget (DERIVED).

**R2-17a.** Re-measured on the 8.6 solids (MEASURED, probe). Descent arm a to load-cell carrier a: 14.31 (load). Descent arm a to top bracket a: 10.11 (capture_end). Descent pad a to top bracket a: 10.11 (capture_end). Descent arm a to bottom bracket a: 15.54 (top_stop). The ring lands on the pads at capture_end (contact 0.00, the designed stop). Columns b and c match a to within 0.01.

**R2-17b.** Cover bore D16 (r 8.0) clears the inner ring; locknut OD 18 (r 9.0) clears the outer ring. That holds if d1/2 <= 8 and D1/2 >= 9. For the 7000 pair, SKF 7000 BECBP gives d1 about 14.9 and D1 about 21.1 (ASSUMED, sheet not read): margins 0.55 and 1.55. The shoulder bore D20 (r 10) stays inside D1/2 10.55, so the lower outer race is carried. R2-17b closes on the sheet values.

**R2-17f.** Stays open. The carrier hole is drawn at D12, the M12x1.5 stud. If the KRE32 eccentric collar (D18 class, ASSUMED) seats in the carrier, the wall to r 82 drops from 4.2 to 1.2. Sean reads the INA KRE32 sheet. Collar in the carrier means the stud moves to r 95.2 (the apex has room to r 110.3) or the eccentric seats in the ring.

**R2-18c.** Closes as drawn. The nut-housing model is VOID under M-3: 3 shoulder screws on PCD 32, M5 tapped through the plate (D4.2), with the nut flange under the plate. Float 0.5 and play 0.05 sit on the shoulder screws (ring.nut_mounting).

**G1 (Quinn G2).** Closes with the S3 freeze (correction 6).

**Controller I/O list (R2-1):**

| # | Signal | Dir | Count | Device | Note |
|---|---|---|---|---|---|
| 1 | Home switch a, b, c | in | 3 | microswitch on the top-guide tab (2 x M2.5) | one per screw at park; each screw re-homes on its own switch |
| 2 | Load cell a, b, c | in | 3 | load cell under each anchor, via its amplifier | existing loadcell_box |
| 3 | Step / dir / enable a, b, c | out | 3 x 3 | driver per lift motor, 17HS19-2004S1 at 2.0 A | drivers locked out at 8.7 (Design Note 55 (8)) |
| 4 | Enable lamp | out | 1 | lamp at the load cell box (`loadcell.lamp_hole_d`) | R2-11 |
| - | Park-pin switch, gear-guard interlocks | deleted | 0 | | Design Note 55 (7) |

## 4 Suite runs (`tests/test_step8_parts.py`)

Run 0 (before): 179 collected, 79 passed, 100 failed. Run 2 (after): 179 collected, **176 passed, 3 failed**, 12.5 s. Collect ids are unchanged: the one edit renamed a NEW_KEYS key, which is not a parametrize id.

| Group | Pass | Fail |
|---|---|---|
| 8.5 parts and ratings | 60 | 0 (foot_gusset W4 green) |
| 8.6 parts and ratings | 93 | 3 |
| General (W6, W7, W8, W10) | 23 | 0 |

8.6 by part (pass / fail):

| Part | Pass / fail | Part | Pass / fail |
|---|---|---|---|
| column | 9 / 2 | tie_ring | 4 / 0 |
| rail | 3 / 0 | drill_ring | 9 / 0 |
| link_rod | 3 / 0 | top_bracket | 7 / 0 |
| bottom_bracket | 7 / 0 | stabilizer_ring | 6 / 0 |
| roller_carrier | 3 / 0 | anchor_block | 4 / 0 |
| loadcell_carrier | 3 / 0 | loadcell_seat | 4 / 0 |
| top_guide | 5 / 0 | descent_arm | 5 / 0 |
| descent_pad | 4 / 0 | jackscrew | 4 / 0 |
| coupling_sleeve | 4 / 0 | liftmotor | 2 / 0, plus W11 a, b, c 3 / 0 |
| ratings | 4 / 1 (descent_cleat_joint) | | |

The three reds:
1. **W9 descent_cleat_joint** (design, section 6).
2. **W4 column-4 and column-5 on columns a and b.** These come from a suite defect. Column c passes. `zone_filter` takes the world AABB of the Quinn gusset. On the rotated columns (150 and 30 degrees) that box spans the tube, so it catches the far-wall bore of the same through-bolt (4 holes against 2). Fix: build the zone in the column frame, with the hole centre rotated by -theta before the test. That is a test edit; it is not made here.

Existing tests that touch a changed key or a retired module (`tests/test_params_bom.py`):
- Before: 4 failed (P10 working stroke, P22 x2, P7 with 22 keys missing).
- After: 5 failed. P10 working stroke and P22 x2 are unchanged. P7 drops to 12 missing keys; the remaining keys are overlay keys that the suite reads. One is new: `test_P10_icd_frozen_keys_exist_with_source_and_status`, "icd.column_foot_moment: value 255.3, frozen 100".
- **Re-pin:** `tests/test_params_bom.py` line 359, `"icd.column_foot_moment": 100` becomes `255.3` (Step 8.6 write-back, R2-16g).
- P10 stop-ownership (line 432) still passes; stop.rated_load is unchanged at 1852.90.

## 5 Renders (`docs/renders/step8.6/`, `build_parts/step86_render.py`): RENDER_OK

| File | View | Up | Shows |
|---|---|---|---|
| V1_ring_at_rails_plan.png | -z | +y | ring plan at z_S 1750.39 with columns, upper rails, r 235 circle |
| V2_stabilizer_bottom_bracket_keepout.png | -t, column a radial plane | +z | bottom bracket, stabilizer, carrier, motor and keep-out at top_stop; box top to keep-out 10.00 |
| V3_top_guide_stop.png | -t, column a | +z | top guide, stop face 1895.39, screw, ring and top bracket at top_stop, tie ring |
| V4_column_foot_tie_ring.png | -t, column c | +z | column top in the tie-ring box; foot plate and tube |
| V5_descent_arm_pad.png | left -z, right -t on the arm line | left +y, right +z | arm plan at the bolt plane; arm, post, pad elevation |
| V6_lift_stack_axial.png | -t, column a | +z | motor, keep-out, sleeve, anchor, screw, guide, ring, brackets, stabilizer |

Parts the plane misses are logged and skipped: the foot gussets at abs(t) 30 to 80 are noted on V4, and the link rods are off the arm plane on V5.

## 6 Findings

**g_min pairs** (MEASURED, probe, worst pose). Every suite clearance pair is at or above 10 (W2 green). Pairs under 12 that are not designed contacts:

| Pair | Gap | Pose | Disposition |
|---|---|---|---|
| drill_ring to top_guide boss | 9.00 | top_stop | not in a suite clear list; set by Quinn's nut protruding 9 above the plate. Holds while the nut top is the stop face. Raising it to 10 moves the nut 1 down on its shoulder screws (ring side) or shortens the boss (W3 envelope). Sean picks. |
| loadcell_carrier to liftmotor | 6.28 | all (both fixed) | static, bolted parts; fit-up clearance |
| drill_ring to jackscrew | 5.50 | all | D25 pass hole on D14, by design |
| anchor_cover to jackscrew | 1.00 | all | D16 bore on D14 thread, running clearance |
| bottom_bracket box to motor keep-out | 10.00 | top_stop | meets g_min (correction 1) |

Designed contacts (0.00): bracket and carrier on stabilizer; columns with rails, seat, top guide, cleat, tie ring and star members; anchor block with carrier and sleeve; pad on the ring at capture_end (the descent stop); link rods in the ring inserts (0.15).

**Mass rollup** (DERIVED, W6 green): W 63.668, less the record 13.216 (ring 2.97, stabilizer 2.85, carriers 0.354, top brackets 0.447, bottom brackets 6.595), plus built 11.615 (3.843, 2.802, 0.323, 0.380, 4.267) = **62.07 kg**, 1.60 under W. Link rods are outside W_ITEMS: built 0.878 against `link.mass` 0.737 for rods plus hardware. Swapping them in adds about 0.24 with nuts (ASSUMED 0.10 hardware), giving 62.31.

**Design issues:**
1. **Descent cleat joint fails at sf 1.68.** Two M8 at pitch 20 on a 40 x 20 cleat take 191.8 N m of in-plane twist; worst bolt shear is 10.5 kN. Pick: lengthen the cleat to the full tube face, s 262 to 318, with bolts at s 268 / 312 (pitch 44). That takes worst shear to 5.3 kN and sf to 2.74 (DERIVED, same method). Rejected alternative: 3 bolts at pitch 20, which still leaves the twist on a 40 lever.
2. **Top-guide and column through-bolts have no crush sleeve.** M8 preloaded through a 4-wall tube crushes the far wall. The rating covers the external load only. Add 14 OD sleeves inside the tube (the seat and cleat bolts carry near-wall 14.2 holes for the same reason) and change `top_guide.column_bolts` to [2, 14.2, 9.0].
3. **Cleat slip.** Friction grip is 6.0 kN against 21.0 kN at N5. The pads drop into bolt bearing (9.0 holes on M8, 0.5 radial) under a full-stall stop. Pad coplanarity is a fitting value.
4. **Motor capture lift is 3.7 percent short at mu 0.20** (section 1).
5. **R2-17f collar** (section 3).
6. **Gusset sleeve length 56 against tube 52 / 60** (correction 5). The 8.5 key owner restates it: 52 between the walls, with the walls drilled 8.5.
7. **Loadcell seat upper clamp hole** sits on the zone edge (z_S 1044.99 = 1039.99 + 5). It passed in this run; a float change of 0.01 moves it out of the zone.
8. **No Quinn-fixed item changes.** The stop at top_stop is Quinn's nut against Quinn's stop-sleeve plane; the pose offsets are unchanged.

## 7 Gameplan lines to change

1.
```
Old: | 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 409.44 N per screw; controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` | as 8.5 | as 8.5 | Not started |
New: | 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c; top stop and top-guide block rated to stall up 402.61 N per screw (17HS19-2004S1, T 0.59 N m); controller I/O list (R2-1); rail straightness and parallelism against coaxiality entries [2] 0.283 and [3] 0.15; pad, post, arm and foot ratings and foot moments written back to `stop.rated_load`, `icd.column_foot_moment` (255.3 N m) | as 8.5 | as 8.5 | Exploratory pass built (step8.6_engineer_exploratory.md): 176 / 179 green; open: descent cleat joint sf 1.68, column W4 zone defect on a / b, R2-17f collar, capture lift 3.7 percent short at mu 0.20 |
```
