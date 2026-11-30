## Corrections to the brief

1. **The S2 columns already reach the plate underside.** The Loftsman's P2f2 correction 3 measured the frame_upper rows only, which end at 1995.50 z_S. The tie_post_x rows are the upper length of the same tube and run from 1995.50 to 2047.40 z_S, which is the box-ring underside (MEASURED, evaluate_spec on S1, S2 and S6 at park).
   - The member-top chain fixes frame_upper.member_length and member_length_rail to the top guide: sketch_common.EXPR_REQUIRED and the stack ties member_top_x.
   - A first edit extended member_length to the box underside. K2 refused it with "expr altered" (MEASURED), and the edit was reverted.
   - The columns stay member + tie_post. The tie_post shape text now reads "butt-welded to the bottom-flange underside".
   - The 60 x 60 x 4 stubs inside the box are named in the box row's shape. They have no rows of their own.
2. **The S6-8 torque term is 0.071, not 0.058.** checks_s6.guide_lateral (the Systems Engineer N3 FE form) reproduces every lateral value to the third decimal (MEASURED): fixed 0.222; 2.4e8 0.3019; 2.469e8 0.300; 1.066e7 0.6128; free 0.7001; box 5.12e8 0.2632; plate 7.62e6 0.6342; S_j 2e8 (1.62e8) 0.3314. Under 10 N m at the ring it gives ring rotation x pitch radius 205 = **0.071 mm** at the box ring (DERIVED), against the hand value 0.058. The rule sum is therefore 0.335, not 0.321. The torque term is reported only (Sean, "Lateral term only"), so no gate changes. The basis difference goes to the Loftsman and the Systems Engineer.
3. **The signed S6 spec has three links that cannot close in the drawing.** On the faithful fixture, S6-6, S6-7 and S6-9 each read one open link on the live spec (MEASURED):
   - **F1**: the stop_sleeve_c annulus (r 22.5 to 25 from the screw axis) lies outside the drawn top-guide block guide_c (r 13 to 21, jackscrew.nut_flange_od / 2). The gap is 1.50 in u, so the designed stop face seats on nothing drawn.
   - **F2**: roller_c and roller_carrier_c are 3.00 apart. The link runs through the undrawn M12 eccentric stud but is certified "S6".
   - **F3**: motor17_c and iris_coupling_c are 7.00 apart across the motor plate. The NEMA 17 shaft is not drawn (Designer FIX 13 (e)), but the link is certified "S6" and the neighbour is declared C.

   The S6-6, S6-7 and S6-9 Z fixtures apply F1 to F3 (s6_fixtures.spec_fixes). The live spec is unchanged, and the three items are returned (section 3).
4. **The S2-3 premise fails on the live S2 spec.** S2-3-Z fires: the drawn pinion heel edge is at pinion.r_heel 168.83 (the back face), and the gear pitch radius is 168.00, off 0.83 (MEASURED). The premise "heel edge = pitch point" does not hold for the Gleason pinion. This is the one remaining fast-tier mismatch. It goes to the Loftsman and the Designer: either the check text or the drawn pitch point changes. S2-3-B1 fires as planted.
5. **The 62 S3 K8 errors were a harness crash.** The P2f2 switch azimuth "jackscrew.angle[k] + liftsync.switch_theta_offset" raised AttributeError in sketch_common._key_index on every S3 drawing. That accounts for 62 of the 96 K8 mismatches at P2f2. _key_index now evaluates an arithmetic expression (K8AZ-Z, K8AZ-B). The 62 controls now run, but still mismatch on S3 live-spec content (section 4, run 6).
6. **The stub verdicts changed.**
   - Every S6-x check now fails closed with cause absent on the drill-axis stub. S6-10 checks that its constraining rows are drawn, and each chain check reads its own rows first.
   - RPT is red with cause absent: the key-only items now carry values, and only the needs_drawing items read "not drawn".
   - STUB_EXPECT adds SYM-P as a guard.

## 0 Carried (b) items

| Item | Change | Dry run | Result |
|---|---|---|---|
| 1 Box ring (Designer P2f2 R5) | **Overlay:** `frame_upper.top_restraint_plate` 1.07e7 → **5.12e8** (source: 3D FE of the box ring and joint). New keys `tie_box_height` 50, `tie_flange_thickness` 5, `tie_web_thickness` 3, `tie_material`, `tie_joint_stiffness` 1.25e9, `tie_box_mass` 16.85. `tie_plate_thickness` deleted (no file reads it, MEASURED by grep). Sources rewritten: `top_tie_z`, `tie_plate_r_in`, `top_restraint_min`, `guide.type`, `guide.top_support`.<br>**S1, S2, S6 `top_tie_plate`:** now the 50-high box. z_max is top_tie_z + tie_box_height; `section` is four pieces (two flanges, two webs); name and label updated.<br>**tie_post shape and neighbour text** updated in S1, S2, S6.<br>**S6 text:** `s6_highest` frame top 2097.40; `s6_members_stock` box 16.85 kg plus stubs; not_drawn, figure note and part list read "box tie ring". S2 not_drawn part text updated. | K2 pass (721 spec keys, 393 leaves, 68 expr agree). X1 pass, 92 shared rows. SYM pass, 24 pairs. Box 2047.40 to 2097.40 z_S. Least moving row past the r 200 opening at park: the support boxes, **15.00** under the box underside (10.00 at park + overtravel 5). The iris pinions (r <= 177.33) stand inside the opening. S6-8 lateral term **0.263** (guide_lateral at 5.12e8). All MEASURED. | applied |
| 2 S6-8 lateral term only (Sean after P2f2) | **S6-8 `rule`:** delta_lat gates; the torque term and the sum are reported.<br>**`premise` (2):** 2.47e8 on the lateral term; the box ring gives 5.12e8; the Loftsman solve gives 2.469e8.<br>**`models`:** `drawn_tie_plate` replaced by `drawn_box_ring`; `designer_steel_tube` restated on the lateral term.<br>**Z and B text:** Z on the box ring; Bs on the retired plate 7.62e6 and on joint S_j 2e8 (kt_eq 1.62e8).<br>`s6_guide_deflection` and `s6_frame_sway` text, overlay `top_restraint_min` source.<br>**checks_s6.s6_8:** gates the lateral term, asserts premises 1 and 2, reports the torque term and the sum. | S6-8-Z 0.263; S6-8-Z2 0.300 (premise floor). Bs: B1 pinned 1.119; B2 30-6060 1.054; B3 free 0.700; B4 7.62e6 0.634; B5 1.62e8 0.331 (MEASURED). | applied |
| 3 Text items | **Overlay:** `stop_pad_width` source reads theta 176 (Sean, Accept 176).<br>**Systems Engineer N6:** lateral `receiver\|collet` changed to kind face_record, certifier "S4 record collet\|receiver (register bore, radial)"; the `base_plate\|receiver` note now covers the spigot gap.<br>**N7:** S3 hold callout reads "lambda 4.37 < phi 8.83"; S1 screw_a / screw_b shape reads "jackscrew.nominal (14) wide"; the S3 load-case header names torque_up for stall_up.<br>**Loftsman:** S6-2 `apex_estimates` hand values -31.967 / 59.877; `hanger.stiffness_loftsman` source replaced with the N2 text. | LINT-Z: chain lint 0 issues. The lateral chain closes on the S4 record collet\|receiver (C at pose carrier, MEASURED). | applied |
| 4a LINT-Z, LINT-B1 to B4 | Registered in step15c_fixtures.py, as replicas of p2f2/work/lint_zb.py on the live spec. | Z: 0 issues. B1 to B4: 1 / 3 / 1 / 2 issues. The P2f2 backup checks_s6.py reads 0 on each B (red). | done |
| 4b S3-2 cap_key reader | checks_s3.s3_2 asserts `cap_key`: the key is present and below holding_torque. | S3-2-Z clean at 0.45. S3-2-B3 (key absent) and S3-2-B4 (key 0.6) both fire "stall_up cap", and both error on the pre-change code (red). The margin-only form reads 10.34 on stall_up and stays green. | done |
| 4c Duplicate-key lint | sketch_loader.duplicate_keys reads the yaml.compose node tree; Params.duplicates holds the result; K2 reports each as "overlay duplicate key ...". | The six YAML files and params.yaml: 0 duplicates. DUPKEY-B (the deleted triple restored): 3 issues; clean on the pre-change code (red). | done |
| 4d Race-groove section-piece type | sketch_common.groove_section_polys draws `section_poly` (V notch from the top face) and `section_arc` (arc notch, open underside). checks_s6.ball_seat_issue reads it through the S6-4 and S6-5 rolling links. | GROOVE-Z: the ball is tangent to both V flanks and to the arc crown (distance 6.350 = r). GROOVE-B / S6-5-B6 (plain rectangles): distances 1.48 and 2.43, the ball penetrates both seats. Error on the pre-change code (red). | done |
| 4e N1 inset swept K7 B | N1-Z / N1-B: K7 on the S6 inset, strut / fixed-row G entries. | Z: least swept distance 14.23 (14.288 to lift motors a, b). B (bottom nodes at r 145): 12 entries "short" at 9.39 to 9.40, at capture_end and swept capture_end..park; fires on the K7 code. With the strut G-10 neighbours deleted, the same plant reads 0 (red by branch deletion). | done |
| 5 225 mismatches, 10 fast-tier | Traced per family in section 4, run 6. | Fast tier: 1 mismatch (S2-3-Z, correction 4), down from 10. | 23 resolved; 62 changed from error to content; the rest traced |

## 1 Checks written

**checks_s6.py** (the 1.5 (b) lints are unchanged)
- **S6-1** flange-to-cap joint: named face with u overlap; pilot lip in the H7 band; in-plane bolts.
- **S6-2**: three apex estimates per set, from the drawn tooth corners and the pitch sub-artists; tan 96/16; teeth sense.
- **Chain evaluator** `evaluate_chain`, shared by S6-3, -4, -5, -6, -7 and -9.
  - S6 certifiers read this figure's pieces in the named Axes:
    - face: the named face with u overlap;
    - rolling through balls: the ball seat on the groove pieces;
    - all_of: struts closed at both nodes, on the declared node faces;
    - stack park+overtravel: the stop pair.
  - Record certifiers read the latest accepted unstale S1 to S4 record: K7 C states, or the S3-3 verdict for "S3 record S3-3 segment". A stale record certifies nothing.
  - Declared links are listed. An excluded pair on the path fails.
- **Per-check extras on the chain checks:**
  - S6-4: drill pinion below the drill bevel.
  - S6-5: iris pinion above the iris bevel; every short-core link carries an S4 certifier (A5).
  - S6-6: the box-ring premise at park + overtravel.
  - S6-7: roller gaps at least 90 and under 180.
  - S6-9: hex engagement against the key-defined socket mouth; cross pin; callout.
- **S6-8**: guide_lateral FE; premises 1 and 2; the lateral gate.
- **S6-10**: tally. The DOF less the driven DOF must be covered; a redundancy needs a "(shared)" or "(weak)" tag.
- **S6-11**: seven drawn senses plus the hanger nodes.
- **RPT**: key-only items valued (ratio, race fault and W with lift torque from checks_s3.loads, hanger, frame sway, members); needs_drawing items read from the drawing.

**checks_s3.py**
- `loads`: the cut case is gone; added static_lateral (W/n + couple), stall_down, stall_up at torque_up, and the ring-side weight.
- S3-1: stall-down arrow plus the case-flag lint (`case_flag_issues`).
- S3-2: cap_key.
- S3-3: local segment. It reads no record, and an S1, S2, S4 or S6 certifier is a spec error (`local_segment_issues`).
- RPT: wob_max, lift_torque, kept_axial and lift_pullout no longer read loads.axial_design.

**Other code**
- checks_s4.py: kept_axial no longer reads loads.axial_design.
- sketch_common.py: groove_section_polys; K2 duplicate keys; _key_index arithmetic.
- sketch_loader.py: duplicate_keys.

**Admission rule:** none added. The S6 fixture needs no new tick or side admission; the race groove is the one new piece type.

**Fixtures**
- fixtures/s6_fixtures.py: faithful three-Axes S6 drawing. Records are held in memory, so no temporary directory is used.
- fixtures/step15c_fixtures.py: LINT, DUPKEY, N1, K8AZ.
- fixtures/record_tree: byte copies of S1 r10, S2 r11, S3 r9, S4 r2.
- s3_fixtures:
  - S3-1-B2 re-based to load_stall_down.
  - S3-3-B9 and S3-3-B11 re-planted without record certifiers or pre-1.5 literals.
  - New: S3-1-B3, S3-2-B3, S3-2-B4, S3-3-B18, and the S3-3 local Z.
- builders: K2-B4 / B5 and K6-B10 / B11 now take live values.
- step14: DEPS-Z2 expects no S3 certifier (B1).

**Manifest:** 764 controls (Z 182, B 577, smoke 5): 67 new, 4 retired. The retired S3-3-B2, B3, B7 and B8 planted record defects that a local segment no longer reads (Design Note 37 B1).

**Fast tier:** 131 controls, was 100. It adds the least-time Z and B of each new family (S6-1 to S6-11, GROOVE, LINT, N1, K8AZ) plus S6-FULL. S3-3-B18 replaces the retired S3-3-B3.

## 2 Control table

67 new controls. Every new B (49 of 49) is red on the pre-change code:
- 44 in the scratch tree D:\Unleashed Robotics\_scratch\cutjig\open15\p4\rf, which holds the pre-change docs/sketches code with the live specs and fixtures. There every S6-x B reads "S6-x: reader not written".
- LINT-B1 to B4 on the P2f2 backup checks_s6.py.
- N1-B by branch deletion.

The Result column is the selected run on the live code (section 4, run 4).

| ID | Planted | Reason substring (first) | Red on pre-change code | Result |
|---|---|---|---|---|
| S3-1-B3 | 1 | case stall_down: spec error, neither s3_2 nor s3_1 (case-flag lint) | yes: clean (0 issue(s), planted 1) | fires (1 issue(s), planted 1); match |
| S3-2-B3 | 1 | stall_up cap: liftmotor.stall_torque_up absent | yes: error | fires (1 issue(s), planted 1); match |
| S3-2-B4 | 1 | stall_up cap: liftmotor.stall_torque_up 0.6 not below liftmotor.holding_torque 0.6 | yes: error | fires (1 issue(s), planted 1); match |
| S3-3-B18 | 2 | chain c: base_plate\|base_frame spec error, certifier S1 in a local segment (Design Note 37 B1) | yes: read the live record set without reads_live | fires (2 issue(s), planted 2); match |
| S6-1-Z | - |  | n/a (Z) | clean; match |
| S6-1-B1 | 1 | flange on the cap aft face: no pair of a bottom edge and a top edge of drill_flange and back_cap at the face z 1173.34 | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-1-B2 | 1 | pilot lip inner radius 117.500 - cap OD / 2 118.000 = -0.500 outside the H7 band | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-1-B3 | 1 | flange bolt at u +71.00: not drawn | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-2-Z | - |  | n/a (Z) | clean; match |
| S6-2-B1 | 3 | drill_bevel: tan(pitch angle) 0.1667 against 6.0000 | yes: fires, reason "reader not written" | fires (3 issue(s), planted 3); match |
| S6-2-B2 | 2 | iris_bevel: teeth not drawn up | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-2-B3 | 1 | drill_bevel: (i) tip-line apex 1147.05 against 1141.340 | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-3-Z | - |  | n/a (Z) | clean; match |
| S6-3-B1 | 2 | chain torque: rail_c\|carriage_c not certified | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-3-B2 | 2 | chain torque: drill_flange\|flange_bolts not certified | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-4-Z | - |  | n/a (Z) | clean; match |
| S6-4-B1 | 1 | chain weight: support_box_c\|ring_lobe_c not certified (S6 section face | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-4-B2 | 3 | pinion_c centre 1245.34 not below drill_bevel centre | yes: fires, reason "reader not written" | fires (3 issue(s), planted 3); match |
| S6-4-B3 | 2 | chain weight: excluded pair motor23_c\|drill_stub_c on the path | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-4-B4 | 6 | chain weight: all_of hanger_90_30: strut not drawn | yes: fires, reason "reader not written" | fires (6 issue(s), planted 6); match |
| S6-5-Z | - |  | n/a (Z) | clean; match |
| S6-5-B1 | 2 | chain stall_down: v_insert\|race not certified | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-5-B2 | 3 | iris_pinion_c centre 1153.25 not above iris_bevel centre | yes: fires, reason "reader not written" | fires (3 issue(s), planted 3); match |
| S6-5-B3 | 3 | chain stall_down: excluded pair rod\|back_cap on the path | yes: fires, reason "reader not written" | fires (3 issue(s), planted 3); match |
| S6-5-B4 | 1 | route short_core core_seat\|carrier: no S4 record certifier (Design Note 37 A5) | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-5-B5 | 1 | chain stall_down: frame_upper_c\|base_frame not certified (S3 s3_checks_r9.json: frame_upper_c\|base_frame states ['F']; S2 ...) | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-5-B6 | 2 | ball of race (r 6.35) to v_insert: least distance 1.48 (penetrates the seat | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-5-B7 | 13 | chain stall_down: ring\|nut_housing_c not certified (S3 s3_checks_r9.json stale (1 key(s), ...)) | yes: fires, reason "reader not written" | fires (13 issue(s), planted 13); match |
| S6-6-Z | - |  | n/a (Z) | clean; match |
| S6-6-B1 | 4 | chain stall_up: nut_housing_c\|stop_sleeve_c not certified (S6 stack: stop_sleeve_c absent from the park stack) | yes: fires, reason "reader not written" | fires (4 issue(s), planted 4); match |
| S6-6-B2 | 6 | premise: support_box_a top at park + overtravel 2037.40 is 3.85 under the box-ring underside 2041.25 | yes: fires, reason "reader not written" | fires (6 issue(s), planted 6); match |
| S6-7-Z | - |  | n/a (Z) | clean; match |
| S6-7-B1 | 1 | rollers at 150.0, 270.0 deg: largest gap 240.0 >= 180 | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-7-B2 | 1 | chain lateral: all_of hanger_90_30: drawn ... does not run from the top node | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-7-B3 | 6 | chain lateral: all_of hanger_90_30: strut not drawn | yes: fires, reason "reader not written" | fires (6 issue(s), planted 6); match |
| S6-8-Z | - |  | n/a (Z) | clean; match |
| S6-8-Z2 | - |  | n/a (Z) | clean; match |
| S6-8-B1 | 2 | premise 1: column base pinned; lateral term 1.119 mm at park against 0.30 | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-8-B2 | 1 | lateral term 1.054 mm at park against 0.30 | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-8-B3 | 2 | premise 2: top restraint 0 N mm/rad below; lateral term 0.700 | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-8-B4 | 2 | premise 2: top restraint 7.62e+06 N mm/rad below; lateral term 0.634 | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-8-B5 | 2 | premise 2: top restraint 1.62e+08 N mm/rad below; lateral term 0.331 | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-9-Z | - |  | n/a (Z) | clean; match |
| S6-9-B1 | 1 | hex engagement 6.97 below drill.hex_engagement 22.1 | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-9-B2 | 1 | callout_iris (iris and spider-to-inner-barrel joint: other developer) not drawn (K9) | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-9-B3 | 1 | iris_flange:pin (D3 cross pin) not drawn | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-9-B4 | 1 | chain iris: motor23_c\|support_box_c not certified (S6: ... not both drawn) | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-10-Z | - |  | n/a (Z) | clean; match |
| S6-10-B1 | 2 | ring: x covered by 2 members; ring: y covered by 2 members | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-10-B2 | 2 | ring: rx covered by 2 members; ring: ry covered by 2 members | yes: fires, reason "reader not written" | fires (2 issue(s), planted 2); match |
| S6-11-Z | - |  | n/a (Z) | clean; match |
| S6-11-B1 | 1 | motor23_c (centre 1233.25) not below motor17_c (centre 1141.34) | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-11-B2 | 1 | iris_pinion_c (centre 1153.25) not above iris_bevel (centre 1200.50) | yes: fires, reason "reader not written" | fires (1 issue(s), planted 1); match |
| S6-FULL | - |  | n/a (smoke) | runs; match |
| GROOVE-Z | - |  | n/a (Z) | clean; match |
| GROOVE-B | 2 | to v_insert: least distance 1.48; to arc_insert: least distance 2.43 | yes: error | fires (2 issue(s), planted 2); match |
| LINT-Z | - |  | n/a (Z) | clean; match |
| LINT-B1 | 1 | parallel screw_a joins the main path at one end only | yes: clean, 0 issues (P2f2 backup checks_s6.py) | fires (1 issue(s), planted 1); match |
| LINT-B2 | 3 | route long_core joins the branch force at one end only | yes: clean, 0 issues (P2f2 backup) | fires (3 issue(s), planted 3); match |
| LINT-B3 | 1 | branch moment of a closed chain ends at screw_c with no closes_on | yes: clean, 0 issues (P2f2 backup) | fires (1 issue(s), planted 1); match |
| LINT-B4 | 2 | closed chain does not return to its first member | yes: clean, 0 issues (P2f2 backup) | fires (2 issue(s), planted 2); match |
| DUPKEY-Z | - |  | n/a (Z) | clean; match |
| DUPKEY-B | 3 | overlay duplicate key frame_upper.member_E | yes: clean (0 issue(s), planted 3) | fires (3 issue(s), planted 3); match |
| N1-Z | - |  | n/a (Z) | clean; match |
| N1-B | 12 | capture_end/hanger_90_30\|liftmotor_b short 9.39 | by branch deletion (strut / fixed-row G neighbours deleted): 0 issues | fires (12 issue(s), planted 12); match |
| K8AZ-Z | - |  | n/a (Z) | clean; match |
| K8AZ-B | 1 | capture_end/home_switch_c azimuth 270.00 deg vs jackscrew.angle[2] + liftsync.switch_theta_offset = 259.00 | yes: error | fires (1 issue(s), planted 1); match |

**Re-based existing controls** (reason or plant updated, the branch already existed):
- S3-1-B2: load_stall_down.
- S3-2-Z: description.
- S3-2-B1: planted 5, Tr14x3 numbers.
- S3-3-Z: local segment, no records.
- S3-3-B9: no S1 certifier plant.
- S3-3-B11: geometry taken from the keys.
- S3-3-B12: face z 1042.50.
- S1-5b-B1: stabilizer_ring\|collar -6.500; the bearing row is retired.
- S1-6-B1, S2-3-B1, K2-B4, K2-B5, H1-B3: 1.5 numbers.
- S2-5a-B1: planted 14.
- K6-B10, K6-B11: live - 13 / - 15.
- DEPS-Z2: no S3 certifier (B1).

All of these match in runs 4 and 5 except S2-3-Z (correction 4).

## 3 s6 r0 reds by cause

`check_sketch.py s6 --rev 0` on the drill-axis stub with the signed spec (wip/s6_checks_r0.json, 10.1 s, MEASURED):

| Cause | Checks |
|---|---|
| guard, green | K1, K2 (721 keys, 393 leaves, 68 expr agree), K3, K5, X1 (92 shared rows), SYM (24 pairs), SYM-P |
| absent (fail closed: rows not drawn) | K6, K7, S6-1 to S6-11 (each names its first missing row: drill_flange, drill_bevel, pinion_c, support_box_c, v_insert, nut_housing_c, roller_c, rail_c, rod, ring, pinion_c), RPT (needs_drawing items) |
| content | K4 (no label annotations), K8 (section convention 4 converse reads the Axes 1 crop as the whole band; harness item carried from 1.5 (b)), K9 (spec rows without patches) |

`--baseline s6`: run 2 matched 24 of 24 against STUB_EXPECT and STUB_CAUSE. Run 1 is the last full record (2026-11-29, 165/165 Z, 532/532 B), so the 67 new controls enter run 1 at the next run of record.

**Returned spec items** (open; S6 r1 reads them on the live spec):
- **F1, Designer (S6-6, stall-up stop seat):** stop_sleeve_c seats outside the drawn guide_c block, 1.50 in u. Either draw the block to the sleeve OD or change the sleeve bore.
- **F2, Systems Engineer (S6-7):** roller_c\|roller_carrier_c runs through the undrawn eccentric stud. Either declare the link or draw the stud.
- **F3, Systems Engineer and Designer (S6-9):** motor17_c\|iris_coupling_c runs through the undrawn NEMA 17 shaft across the 7 mm motor plate. Either declare the link or add a motor17 shaft row as for motor_shaft_c. The neighbour class C is also wrong for the drawing.
- **S2-3 premise, Loftsman and Designer:** correction 4.
- **S6-8 torque-term basis:** correction 2.

## 4 Runs

TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp in every process. Logs are in D:\Unleashed Robotics\_scratch\cutjig\open15\p4\. No `tmp*` entry newer than this pass exists under C:\Users\UR\AppData\Local\Temp (MEASURED, 0).

1. **Dry runs for the carried items** (section 0): K2, X1, SYM, the stack at park, guide_lateral.
2. **Red-first** on the pre-change code in the scratch tree p4\rf (redfirst_pre.log, redfirst_pre_results.json).
   - Selection: S3-1-B3, S3-2-B3, S3-2-B4, S3-3-B18, S6-*, GROOVE-*, DUPKEY-*, N1-Z, K8AZ-*.
   - Result: Z clean 2/16, B fired 0/44, smoke 0/1. Every B is red.
   - LINT-* on the P2f2 backup (redfirst_lint.log): B fired 0/4.
3. **New families** (controls_new1.log): `--only "S3-*,S6-*,GROOVE-*,LINT-*,DUPKEY-*,N1-*"`, 87 controls. The first pass showed 7 mismatches, all in re-based S3 reasons or in N1-B substrings, and each was fixed.
4. **Selected run of the touched families** (controls_sel3.log, controls_sel3_results.json).
   - Selection: `--only "S6-*,S1-*,S2-*,K2-B4,K2-B5,K8AZ-*,S3-*,S4-*,GROOVE-*,LINT-*,DUPKEY-*,N1-*" --jobs 12`, 149 controls.
   - Why these families: S1 and S2 specs and the overlay changed (box ring); S3, S4 and S6 checks changed; K2 changed through sketch_loader; K8AZ covers _key_index.
   - Result: Z clean 38/39, B fired 105/105, smoke 5/5. Wall 75.3 s, 794.4 control-seconds (MEASURED).
   - The one mismatch is S2-3-Z (correction 4).
5. **Fast tier** (controls_fast.log): `--controls --fast --jobs 12`, 131 controls. Z clean 62/63, B fired 63/63, smoke 5/5. Wall 54.5 s, 484.4 control-seconds (MEASURED). The one mismatch is S2-3-Z.
6. **The 225 P2f2 mismatches, traced.**
   - Runs used: `--only "S3-*,S4-*,S6-*,K2-*,K8-*,GROOVE-*,LINT-*,DUPKEY-*,N1-*,K8AZ-*,X1-*,SYM-*"` (283 controls, controls_sel_results.json, wall 245.8 s) and `--only "DEPS-*,H1-*,K6-*,K9-*,K3-*"` (83 controls, controls_sel4_results.json), plus re-runs of the fixed IDs.
   - **Resolved (23):** S3-1 2, S3-2 4, S3-3 6, S3-FULL 1 (loads rewrite, local segment, re-plants); S1-5b-B1, S1-6-B1, S2-5a-B1, S2-3-B1; K2-B4, K2-B5; K6-B10, K6-B11; H1-B3; DEPS-Z2.
   - **K8, 96, still mismatching.** The 62 AttributeError controls now run (correction 5). All 96 now read content on the live specs:
     - S3 drawing:
       - not_drawn 'home-switch bracket' has no rows or x band (P2f2 R2).
       - The S3 not_drawn rails / tie plate entry names s2 tie_post_c and top_tie_plate inside the section band.
       - iris_bevel `taper` and `face_rises inward` are read on the first piece of a multi-piece row; there is no reader for the new predicate value.
       - ring\|support_box_c share hatch '//' at gap 0.
     - S1 builders drawing: the 1.5 rows drawn without geometry (e.g. "drill_flange above back_cap: centroid z 0.0 vs 0.0").
     - StopIteration in K8-B25, B26, B29, B30, B31, B41, B42 (plants on retired rows gear, bearing, guide_*), and IndexError in K8-B80.
   - **Traced, not run this pass (P2f2 causes, unchanged by this pass):**

     | Family | Count | Cause |
     |---|---|---|
     | K4 | 62 | KeyError 'drill_top_block' in 16 S1 fixtures; StopIteration and ValueError on retired rows; pre-1.5 numbers in 37 reasons |
     | K5 | 22 | retired-row plants; reasons |
     | K7 | 15 | StopIteration in K7-B21 and B33; pre-1.5 numbers |
     | K3 | 4 | KeyError 'drill_top_block' in K3-Z2, B8, Z3, B9 |
     | K9 | 1 | StopIteration in K9-B6 |
     | DEPS-Z4 | 1 | the accepted s2_plan.py stops on the re-based S2 spec before accepted_s1_mass_report records its certifier; closes with the S2 r12 script |

   - **Fixes for the open families:** each plant on a retired row (drill_top_block, gear, bearing, guide_member, guide_tie, motor_mount) moves to its 1.5 successor row (back_cap, drill_flange, drill_bevel, rails, carriages). The S1 / S2 / S3 builders drawers need readers for the 1.5 rows. That is a fixture re-base across builders.py and step14_fixtures.py. It was not done here and needs its own pass before the pre-M2 run of record.
7. **`--stale`** (stale.log, MEASURED):
   - 4 records, 93 key differences: S1 r10 24, S2 r11 25, S3 r9 41, S4 r2 3. The key list equals P2f2's.
   - Deps: 4 records, 0 exempt, **10 differences**:

     | Record | Differing deps | Cause |
     |---|---|---|
     | S1 r10 | spec s1_spec.yaml; script s1_side_poses.py | spec: this pass and P2f2; script: mtime 2026-11-29 16:48, before 1.5 (b) (1.5 (b) correction 7) |
     | S2 r11 | spec s2_spec.yaml | this pass and P2f2 |
     | S3 r9 | spec s3_spec.yaml; script s3_jackscrew_section.py; spec_read s1_spec.yaml, s2_spec.yaml, s4_spec.yaml | spec and spec_read: this pass and P2f2; script: before 1.5 (b) (correction 7); s4_spec.yaml is unchanged this pass, its live SHA differs from the S3 r9 record since 1.5 (b) |
     | S4 r2 | spec s4_spec.yaml; spec_read s3_spec.yaml | s4_spec.yaml: 1.5 (b); s3_spec.yaml: this pass |

   - X1 passes, section_true compared on 7 rows.
8. **s6 --rev 0** (s6_r0.log) and **`--baseline s6`** (baseline.log): section 3.
9. **SHA-256** (12 characters; before = the pass-start copy in p4\pre):

   | File | Before | After |
   |---|---|---|
   | proposed_params.yaml | 8d832efe165b | 1c1d61e8ae45 |
   | s1_spec.yaml | 6df5394a835b | f3bcc5ee9b5f |
   | s2_spec.yaml | 9c26ac15d72d | 83c0b2bb357d |
   | s3_spec.yaml | f472a13cdf57 | d9475a46529f |
   | s6_spec.yaml | c3934c93428b | b81bdf8a4f32 |
   | checks_s3.py | 8f7a14693184 | 7d982423cac1 |
   | checks_s4.py | 1d7a03103ba9 | 5943ee1187a6 |
   | checks_s6.py | 97f0780c6f3b | 328ee0c1d611 |
   | sketch_common.py | 4cc03e41062b | f5d6dedc3c9e |
   | sketch_loader.py | 3e9c16c10093 | 798fe50f21ce |
   | fixtures/builders.py | d327de314355 | 2f7b96f21cca |
   | fixtures/s3_fixtures.py | 566f78d866fd | af2703c42db7 |
   | fixtures/step14_fixtures.py | 671fa7f1512e | 07f7f4629537 |
   | fixtures/manifest.yaml | 693d045601f9 | 44f237a2eda2 |
   | fixtures/fast.yaml | 777fb3eeafe5 | e73132ae0e97 |

   - New files: fixtures/s6_fixtures.py, fixtures/step15c_fixtures.py, fixtures/record_tree/{s1_checks_r10, s2_checks_r11, s3_checks_r9, s4_checks_r2}.json.
   - s4_spec.yaml is unchanged.
   - Every YAML file is LF (0 CR, MEASURED).
   - Nothing was drawn for S1 to S4. No `--accept`. No full `--controls` run (not a run of record).

## 5 Gameplan lines to change

1. Detail 1.5, insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set" (line 375 as read today). Apply after research/sean/cr_scratch/step1.5_engineer_spec.md item 9.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) red-first (research/sean/cr_scratch/step1.5_engineer_redfirst.md): checks_s6 readers S6-1 to S6-11 with one chain evaluator (S6 figure, S1 to S4 record certifiers, declared, all_of struts at both nodes, exclude), fixtures/s6_fixtures.py (Z from the spec, one B per branch; 67 new controls, 49 B all red on the pre-change code), the race-groove section-piece type (GROOVE), the continuity lint (LINT), the overlay duplicate-key lint (DUPKEY, K2), the K7 swept inset rows (N1) and K8 arithmetic azimuths (K8AZ); S3-1 case-flag lint, S3-2 cap_key, S3-3 local segment (record branches B2, B3, B7, B8 retired, Design Note 37 B1). S6-8 gates the lateral term (0.263 at the box ring 5.12e8, premise 2.47e8); the torque term reads 0.071 in the FE against the 0.058 hand value (reported). Returned: stop sleeve off the drawn top-guide block (1.50), roller stud and NEMA 17 shaft links through undrawn parts, S2-3 pitch-point premise (0.83).
```
