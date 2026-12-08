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

## 8 Production pass

Result: S1 and S2 are built and rated, and no rating is below SF 2. The S3 flat ring was built, but Sean's ruling B (basement build, no outside services) voids its laser-cut blank. The bolted replacement is picked and rated below but not yet built. S4 is dropped under Quinn's item 6.

Quinn's item 6 (one uncut rail per column, both carriages on it) fails the stroke check, so I stopped there, as the instruction requires (8.A). O1 to O9 are built, with one new clash: a cleat nut on column c against Quinn's load cell (8.3).

Suite results are in 8.6. The red tests that need re-pins are in 8.7, the basement build plan in 8.B.

### 8.0 Inputs and changed files

**Inputs**
- production.txt (S1 to S4, O1 to O9)
- the coordinator's STOP-AND-ADJUST:
  - A: Quinn's "Notes from Quinn" item 6
  - B: Sean's basement-build ruling
- the three 8.6 reviews

**Changed files**
- params.yaml (all writes tagged [Step 8.6 write-back, Design Note 61])
- build_parts:
  - frame_upper.py
  - lift_stack.py
  - ring.py
  - stabilizer.py
  - ring_brackets.py
  - base_print.py
  - nut.py
  - step8_ratings.py
  - step8_build.py
  - step86_render.py
  - new: step8_heads.py
- tests/probes/probe_step8_parts.py
- tests/test_step8_parts.py
- tests/test_params_bom.py (line 359 only)
- report_assumptions.md (regenerated by gen_assumptions_md; DECLARED 124, ASSUMED 360, VERIFIED 38, DERIVED 189, total 711)
- step83_change_list.md:
  - section 5: T-069 to T-071
  - section 7: items 11 to 14

### 8.1 S1: short collet (reverses Design Note 60 D5 B)

**Writes (one script, one write)**

| Key | New value | Was |
|---|---|---|
| `collet.length` | [32, 32] | [96, 128] |
| `collet.cone_length` | 32 | 96 |
| `stand.envelope_r` | 89 | 100 |
| `carrier.length` | 160 | 224 |

**Re-derived Step 7 keys**
- No other key changes. The D5 B write was never applied to params: `chain.H` 30, `collet.slit_length` 25, `holder.length` 88, `thread.*`, `receiver.*`, `washer.*` and `wingnut.body_od` still carry their Step 7 values (Loftsman section 3).
- `step8lib.derived()` now gives:
  - dL = 32 - (25 + 3 + 4) = 0
  - dr = (32 - 30) tan 10 = 0.353 radial (DERIVED)
- The 0.353 is the holder cone running the full 32 collet cone, where the Step 7 cone ran H 30 above the K-max plane. It puts the holder bore top at the Step 7 cone-top radius 56.75. It is not a double count.
- Built radii:
  - register 67.64
  - thread major 75.14
  - wingnut body 83.49
  - wing arm 31.51 at span 230 (D7)
- `stand.envelope_r` 89 = thread major 75.14 + the 8.5 wall 13.57, rounded up.

**8.5 stack rebuilt** (STEP8_BUILD_OK; stand_receiver, collet x7, holder, washer, wingnut)
- Kept from 8.5 production: M6 x 22, helical threads, seat width 5.
- The thinnest collet wall at the cone top is 5.35 (d 90). Seat width 5 holds.
- The wingnut thread ridge is trimmed to the skirt bed plane (O6, Topologist S6).

**Ratings** (results/step8_ratings.json, DERIVED)

| Case | Load | Capacity | SF | Note |
|---|---|---|---|---|
| core_axial_n5 | 1852.9 N | 8411.7 N | 4.54 | annulus 841.2 mm2; SF 2 needs core sigma_c >= 4.41 MPa; unchanged by L |
| stand_path_n5 | | | 3.78 | |
| node_wedge_n5 | | | 2.58 | |
| N5 axial | | | | on the seat ledge, grip friction not credited |
| 10 N m, d 90, mu 0.25 | | | | grip pressure 0.0982 MPa (0.0327 at L 96) |
| collet key | 144.7 N | | 5.41 on yield_xy | 8.32 MPa |
| 100 N lateral at the core top | moment 97.05 N m | | 9.5 on yield_xy | couple over 2/3 L: 4549 N; contact on L/3 x d: 4.74 MPa |

The short collet passes every case at SF 2.

**G11, G12, W12** (probe datums, MEASURED; numbers in 8.6)
- The washer seat and the holder key are radius-shifted by dr only. The G12 key width stays 11.56 in the 12.0 slot.
- The W12 contact band is now z_S 109.05 to 141.05 (cone_length 32).

**N6 and park rule S1-3**
- The holder collar top drops 64, to z_S 228.89 (Quinn's).
- Park rule: `stop.collar_top_z` 147.84 + `core.length_install` 750 + `upper.load_clearance` 50 = 947.84 = `upper.park_z`. Margin 0.00: the 0.75 m install core fits under the parked tip z_S 1028.89 with the 50 clearance (Loftsman F1 closed).
- 500 core removal: parked tip 1028.89 - stub top 339.89 = 689.0 against 500, margin 189.0.
- Collar top to `stop.height_z - g_stop` (z_S 378.89): margin 150.0.

**Renders**
- 8.5 R1 to R6 re-rendered from the S1 build: docs/renders/step8.5/ (step8_render.py, RENDER_OK).

**Test pins**
- test_params_bom lines 525 / 526 (67.29, 48.0) already hold the S1 values and stay green. No re-pin.

### 8.2 S2: motor 17HS19-2004S1 kept

| Key | Value | Status / source |
|---|---|---|
| `liftload.capture_mu` | 0.15 | DECLARED, Sean S2 |
| `liftmotor.rapid_rpm_max` | 450 | DECLARED |
| `liftmotor.pullout_450rpm` | 0.39 N m | read off the curve |
| `jackscrew.lube_rule` | KP2K-30 grease to DIN 51502 (NLGI 2, EP, mineral oil; a lithium or lithium-complex NLGI 2 EP grease meets it); relubricate every 500 lift cycles; clean and regrease yearly, and at once when dirty | DECLARED, Dold Mechatronik datasheet "Trapezoidal screws and thread nuts" v2023_04_17 p. 7 |

- Capture lift at mu 0.15: 0.355 N m against pull-out 0.42 (84.5 percent used).
- The condition the lubrication rule controls: at mu 0.20 the demand is 0.436 N m, 3.7 percent short.
- Rapid at 450 rpm: pull-out 0.39 N m against a demand of 0.375 N m.
- The rule is listed for The Systems Engineer in change-list section 7, item 11.

### 8.3 O1 to O9

**O1: descent cleat**
- Vertical plate 12 x 40 x 80, |t| 30 to 42, s 270 to 310, z_S 1085.5 to 1165.5. A 40 x 20 web joins it to the arm.
- 2 x M8 at s 290, z_S 1100.5 / 1150.5.
- Column holes: 14.2 near, 9.0 far.
- `descent_cleat_joint` sf 3.42, governed by the web-to-plate weld a6.
  - The bolts alone give 4.60: shear 3946 N (vector sum of direct 926 and twist 3836), top-bolt tension 1738 N on lever 65.
  - The Designer's 3.88 adds the two shears linearly.
- **New clash:** the far-flank nut of the lower bolt on column c overlaps Quinn's `loadcell_c` (top z_S 1093.99), 13.4 mm3 (MEASURED, head proxy).
  - Fix options for the orchestrator:
    - (a) head on the far flank and nut on the plate side: 0.01 gap, too small;
    - (b) raise the lower bolt to z_S >= 1111.2: clashes the web, so the web has to move up with it;
    - (c) cut the load-cell box corner.
  - Not changed: the O1 numbers are a ruling.

**O2: top guide**
- Column bolts [2, 14.2, 9.0]:
  - the inboard wall has D14.2 for a 14 OD x 56 crush sleeve (s 260 to 316);
  - the outer wall has D9.0, with the heads on the outer face;
  - the bracket is tapped M8 (D6.8) blind, s 225 to 260.
- The switch tab is at |t| 53 to 56, with 2 x M2.5 vertical slots 10 long on 10 standoffs. The switch arm runs at s >= 217, 10.3 from the switch.
- Trip face: the top of the top-bracket washer plate (`liftsync.trip_face`, `lever_free_gap` 1.16 at park, z_S 1885.55; `lever_tip_t_max` 36).
- The top guide's closest approach to Quinn's switch is the stop boss, 8.3. That is the same as Quinn's own stop_sleeve; the M4 test bounds it.
- `top_guide_stall_up` sf 28.76, governed by the crush sleeve. Thread strip in the 6061 bracket 32.6 kN; M8 tension 12.8 kN.

**O3: nut and ring screws**
- Vendor nut: Dold EBFM14x3, gunmetal DIN 103 (DECLARED, Dold datasheet pp. 28 to 29). Flange 48 x 12, body 28, L 35, 6 x D6 on PCD 38.
- Ring:
  - pass hole D29;
  - 3 of the 6 flange holes with ISO 7379 d 5 / M4 shoulder screws, tapped D3.3 on PCD 38;
  - ligament 19.0 - 14.5 - 2.0 = 2.5.
- The nut stands 35 - 12 - 12 = 11.0 above the plate, which is neither 10.0 nor 9.0.
  - Applying the F2 rule: the boss bottom moves to the nut top at top_stop, z_S 1897.39.
  - `top_guide.stop_face_z` 1816.34 z_A, DERIVED.
- Stop set (MEASURED, scratch check e86/nutcheck.json):
  - the nut lands on the boss (gap 0.000) when the ring top is at 1886.39;
  - ring to boss 11.00 on a, b and c.
- New finding: the nut flange (r 24) sits 7.0 from the top bracket and 7.6 from Quinn's carriage.
  - Both ride in the same moving group (zero relative motion), so this is a static fit gap.
  - The MISUMI MTSFR14 (flange 44 x 5, PCD 31) fails the ligament at 2.0.

**O4: link rod**
- Drawn as 791.5 from the ring top through the stabilizer.
- Stack: 12 in the ring + 742 span + 20 stabilizer + 17.5 below (DIN 6319 pair, nut, jam nut).
- `link.cut_length` 791.5 DERIVED governs the cut and the BOM. `link.length` 742 stays the span and governs the stabilizer position.

**O5**
- Pad counterbore D11 x 6.5: the heads sit 0.5 under the contact face.
- Gusset inner chamfer 6 x 45 (`base.foot_gusset_inner_chamfer`).
- DIN 7984 M4 heads on the top bracket. `guide.block_bolt_cbore` restated to 3.3 (head envelope, no counterbore cut).
- Roller stud: carrier bore D15 H7 for the KRE32-PP eccentric collar (de 15, Be 11, e 0.5; Schaeffler medias datasheet).
  - Resolved with a **shoulder**: D26 x 2 boss, so the bore is 12 long against the 11 collar.
  - Quinn's D19 stud is a placeholder envelope.

**O6: print orientation**
- Brackets: Ry(+90).
- Gussets: Rx(+sg 90).
- Wingnut ridge trimmed.

**O7: fastener heads**
- `build_parts/step8_heads.py` adds 148 head, nut and washer-stack proxies at standard sizes. The probe measures their overlap with every neighbour.
- Joints covered:
  - cleat, top guide, seat clamp, gusset (web and flange), tie ring, pad, top / bottom bracket M4, ring and stabilizer M5, nut shoulder screws, roller stud nut, link nuts;
  - the 8.5 stand flange M6.
- Not covered: rail M4 (inside the rail counterbore), the anchor and load-cell carrier screws, and the 8.5 star and wedge bolts.
- Contact with a part's seats (including Quinn's envelope solids of the same hardware) is the joint. Anything else fails M8.
- New tests:
  - M1 to M9, a head-overlap control, the ordered stop-set test with its control, and the W4 column-frame control (T-069 to T-071).
  - M9: the stabilizer to Quinn's camera is declared a face mount (camera top = stabilizer underside), with no volume.

**O8: coaxiality**
- [3] restated to 0.022 from the HIWIN "Linear Guideway Technical Information", 25th ed., Feb 2026, Table 2-1-11, C grade, 700 to 900 row (DECLARED).
- Sum 0.27 + 0.25 + 0.283 + 0.022 = 0.825.
- With print tolerance on [1] (stand bore +0.10 / 0, holder 0 / -0.10, giving 0.35 radial worst): 0.925 against 1.0.
- "Dial both rail faces (s and t) along each run to 0.283" is listed for The Systems Engineer (change-list section 7, item 12).
- [2] and [3] are re-opened by 8.A.

**O9: renders** (docs/renders/step8.6/, RENDER_OK)
- One idea per panel, axis labels on every panel, font 11.

| File | Content |
|---|---|
| V1 | ring at the rails |
| V2 | bottom bracket on its carriage, lower rail and stabilizer |
| V3 | stop set with the Dold nut |
| V4 | flat ring on the cap |
| V4b | gusset chamfer |
| V5 | arm plan in the column frame |
| V5b | cleat plate |
| V6 | lift stack with the nut and both carriages |
| V7 | rail, carriage and bracket plan |
| V7b | bracket to the ring |
| V8 | stabilizer plan |

### 8.4 S3: tie ring

`tie_ring_compare` (results/step8_ratings.json): one-pad N5 moment 255.3 N m at the cleat. The column is a 60 x 60 x 4 tube with H 1953.4. The ring ties the top to the other two columns.

| Tie | Top deflection mm | Top rotation mrad | Loaded-column foot moment N m |
|---|---|---|---|
| none (cantilever, value of record) | 4.03 | 2.81 | 255.3 |
| flat 12 ring bolted on caps | 1.08 | 0.50 | 42.1 |
| welded box | 0.52 | 0.03 | 3.1 |
| bolted chord triangle (pinned, 8.B pick) | 1.34 | n/a | 56.5 |

- The flat ring passes on strength.
  - `tie_ring_flat`: worst M8 118.8 N against 14054 N.
  - `column_foot` stays rated on the cantilever bound, sf 5.01.
- The flat ring was built: 12 thick, on a 12 cap plate per column, 4 x M8 tapped, 2 dowels reamed at fit-up.
- Under B the laser blank is void (8.B).

### 8.5 S4: dropped

S4 is superseded by Quinn's item 6. The params write `guide.rail_length_low` 701.4 stays in the file until the 8.A ruling. Its S4 check passed: lower block margin 5.00 at capture_end and 5.00 at top_stop, 12 holes.

### 8.A Quinn item 6: one uncut 1200 rail per column, both carriages on it (STOP)

**The stroke cannot be met as laid out.** Both carriages pass through the z band of the fixed lift stack:

| Part | s range (column frame) | z_S band |
|---|---|---|
| motor | <= 226.15 | 1039.99 to 1111.99 |
| anchor block and cover | <= 233.00 | 1123.99 to 1153.99 |
| load-cell carrier | <= 233.00 | 1093.99 to 1146.99 |
| HGH15CA block on the inboard rail | 232.0 to 255.7 | |

(all MEASURED, probe column c)

- Against the block the anchor overlaps by 1.0 in s, and the motor sits 5.85 away, under g_min 10.
- **Carriage positions** (DERIVED from the 300 print limit):
  - Lift carriage centre at start: <= 1744.39 - 280 = 1464.4 (bracket 300 including the lower bolt row); at capture_end 964.
  - Stabilizer carriage centre: 1002.39 + 280 = 1282.4 at start, 1412 at top_stop, 782 at capture_end.
  - Each crosses 1040 to 1154.
- **Ways out:**
  - Keep the carriages out of that band. The lift carriage would have to stay within 50 of the ring underside (the present layout), and the stabilizer carriage below z_S 1030, which is below the stabilizer itself (the present two-run layout).
  - Or move the lift stack inboard. `jackscrew.pitch_radius` 205 to <= 194 puts the anchor at s <= 222 and the motor at s <= 215, 10 from the block face. That moves the ring pass holes, the nut, the top guide, the anchor and the screw (Quinn and Sean ruling).
- **Print limit:** each bracket fits 300 only if the carriage centre sits <= 280 from its ring face. "About 300" holds at 280.
- **Rail span** (ignoring the lift-stack band): stabilizer carriage bottom at capture_end 751.7 to lift carriage top at top_stop 1625.1 = 873.4 < 1200. The rail top must stay <= 1887.39 (top guide), which fits.
- **Not done until ruled:**
  - the one-rail re-lay, the bracket redesign, and the keep-out, [2] / [3] and W re-checks;
  - S4 is dropped.

### 8.B Build in a basement in a month (Sean)

**Voids**
- S3 laser-cut ring: void. The drill_ring flat plate (r 230 with lobes, profile-cut) and the stabilizer ring (OD 330 x 20) are also outside-service blanks. Both need a basement form (below).

**Tie ring pick: three bolted chords**
- 30-6060 extrusion or 40 x 10 steel bar.
- Saw-cut to about 442.
- Each end on an 8020 corner bracket or a drilled angle. M8 through the column side walls with 14 OD crush sleeves: no cap plate, no weld.
- Rated as a pinned tie (above): top deflection 1.34, foot moment 56.5 N m, top force 101.8 N.
- Chord axial stiffness 2.2e5 N/mm against the column's 37.9.
- Not yet built: the built tie_ring is the flat ring.

**Welds in the current build, and the bolted conversions**

| Weld | Bolted conversion | Status |
|---|---|---|
| column foot plate to tube, a4 | 4 drilled steel angles (L 50 x 50 x 6, saw-cut), 2 x M8 through the tube and 2 x M8 through the plate each | rate the angle leg in bending at 255.3 N m: about 6.4 kN per angle pair, open |
| cap plate | deleted by the chord pick | |
| descent arm, web, plate and post | flat bar arm bolted to an angle cleat (2 x M8) and the post bolted to the arm (2 x M8 into a tapped post end) | open |

- No weld is left that cannot be removed.

**Machined parts** (mill and lathe, prismatic or turned)

| Part | Work | Est. hours |
|---|---|---|
| anchor block and cover (6061) | squared block, bored | 3 x 1.5 |
| top guide (6061) | block, seat bore, boss turned, tapped | 3 x 3 |
| load-cell carrier and seat | bar, drilled and tapped | 3 x 1 |
| descent pad | bar, counterbored | 3 x 0.3 |
| roller carrier | plate, bored D15 H7 with a boss; or bar plus a turned collar | 3 x 1.5 |
| jackscrew ends | turned D8 / D10 journals | 3 x 1 |

**Two parts need a basement method**
- **drill_ring:** a rotary-table or trepanned 12 plate, or printed CF-PC segments bolted to a bar-stock spider. A print needs a re-rating at N5 1852.9 N through the pads. Flagged.
- **stabilizer ring:** printed segments or a bar-stock triangle. Flagged.

**Hours** (one person)

| Work | Hours |
|---|---|
| prints | 45 machine (about 10 hands-on) |
| drill press / saw | 25 |
| mill / lathe | 30 |
| assembly and dialling | 20 |
| **total hands-on** | **about 85** |

- Four weeks of evenings and weekends is about 80 to 100 hours.
- **Critical path:** ring forms (needs the 8.A ruling), then the rail and bracket re-lay, then the drill ring and top guide machining, then the dial-in (O8 item 12).

### 8.6 Runs

**tests/test_step8_parts.py** (final run after the probe, logs e86/t8_final2.log and pprobe4.log): 225 collected, **214 passed, 11 failed**, 18.1 s.

| Group | Pass | Fail |
|---|---|---|
| 8.5 parts and ratings | 51 | 0 |
| 8.6 parts, ratings and the new M / O3 tests | 125 | 11 |
| General (W6, W7, W8, W10) | 38 | 0 |

8.6 fails by part:

| Part | Fail |
|---|---|
| column | 1 |
| descent_arm | 2 |
| link_rod | 2 |
| roller_carrier | 2 |
| top_guide | 2 |
| rail control | 1 |
| nut_cleat (M8) | 1 |

All are listed in 8.7.

**Collect diff** against the pre-pass ids (e86/collect_after.txt, e86/collect_final.txt):
- 0 existing ids removed or renamed.
- 46 new ids:

| New test | Ids |
|---|---|
| M1 to M7, parametrized a / b / c | 21 |
| M8, head groups | 18 |
| M9 | 1 |
| O3 stop order, a / b / c | 3 |
| controls: head overlap, stop set, column-frame zone filter | 3 |

**tests/test_params_bom.py** (213 collected; params swapped by e86/dev/run_existing.sh and restored):
- Before (pre-pass params): 205 passed, 8 failed.
- After: 207 passed, 6 failed.
- Turned green: 4.
  - test_P10_height_soft and the three test_P7 register tests, from the regenerated report_assumptions.md.
- Turned red: 2, both O8 (8.7).
- Red before and after (pre-existing, outside this pass):
  - test_P10_working_stroke_per_core_class
  - test_P22_control_planted_iso_string_fires
  - test_P22_live_files_have_no_banned_language
  - test_P7_keys_the_cad_tests_read_exist_or_are_declared_gaps

**Probe:** PROBE_OK, 237 instances, 714.8 s.

**Renders:**
- step86_render.py: RENDER_OK, 11 panels in docs/renders/step8.6/.
- step8_render.py: RENDER_OK, R1 to R6 in docs/renders/step8.5/.

### 8.7 Red tests and re-pins (need your authorization; not edited)

Every red below follows from a ruled design change; none is edited. One line each, with the re-pin.

**tests/test_params_bom.py**

| Test | Red because | Re-pin |
|---|---|---|
| `test_P10_icd_frozen_keys_exist_with_source_and_status` | O8 [3] 0.15 to 0.022 | ICD_FROZEN line 355 `icd.coaxiality_chain` to [0.27, 0.25, 0.283, 0.022] |
| `test_P10_coaxiality_chain_sums_inside_budget` | sum 0.953 to 0.825 | `pytest.approx(0.953)` to 0.825 |

**tests/test_step8_parts.py**

| Test | Red because | Re-pin |
|---|---|---|
| W1 and W3 `descent_arm` | O1 cleat plate bottom z_S 1085.5 against the layout 1115.53 | layout bottom_z to `descent.cleat_bolt_z`[0] - 15 (1085.5) |
| W1 and W3 `link_rod` | O4: drawn 791.5 (z_S 964.89 to 1756.39) against span 742 | W1 length to `link.cut_length`; W3 envelope from the ring top - cut_length |
| W1 and W3 `roller_carrier` | O5 boss: z top 1014.39 against 1012.39 | add `stabilizer.carrier_boss`[1] (2) to the layout envelope |
| W3 `top_guide` | O2 switch tab at abs(t) 56: 4.9 past the envelope | layout envelope to `top_guide.switch_tab`[1] |
| W4 `column-6` | O1 cleat holes at z_S 1100.5 / 1150.5 sit outside Quinn's arm zone in z | zone_axes "xy" for this record |
| W4 `top_guide-0` | O2: tapped D6.8 blind in the bracket, D9.0 / 14.2 in the column | d to `top_guide.bolt_tap_drill` |
| `test_control_rail_hole_count_arithmetic` | S4 lower run gives 12 holes | 13 to 12; void if 8.A rules one rail |
| M8 `nut_cleat` | real clash: cleat lower nut on column c against Quinn's loadcell_c, 13.4 mm3 | design fix (8.3 O1 options a to c), no re-pin |

## 9 Gameplan lines to change (supersedes section 7)

1. Steps table, row 8.6, status cell (gameplan.md line 182).

Old:
```
| as 8.5 | Not started |
```
New:
```
| as 8.5 | Production pass built (research/sean/cr_scratch/step8.6_engineer_exploratory.md section 8). S1 short collet: ratings all >= SF 2. S2 motor kept, with a lubrication rule. O1 to O9 built. 8.6 tests 214/225, 11 red with re-pins listed. Open: Quinn item 6 one-rail layout fails the stroke (8.A, pitch radius <= 194 or two runs); basement build (8.B) needs the drill-ring and stabilizer-ring forms and bolted foot / arm conversions; cleat nut against load cell c |
```

2. Notes from Quinn, item 6: add "Engineer 8.6 section 8.A: the one-rail carriages cross the lift-stack band z_S 1040 to 1154 (anchor s 233 against block face s 232; motor 5.85 from the block). Ruling needed: `jackscrew.pitch_radius` <= 194, or keep two runs."
