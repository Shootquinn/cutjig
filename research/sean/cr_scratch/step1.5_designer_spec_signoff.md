# Step 1.5 (b) sign-off: S6 spec, overlay re-base, S1 to S4 spec edits (The Designer, spawn A, 2026-11-29)

Read: `research/sean/cr_scratch/step1.5_engineer_spec.md`, `step1.5_designer_params_review.md` (my 1.5 (a)), `docs/sketches/s6_spec.yaml`, `proposed_params.yaml`, `s1_spec.yaml` to `s4_spec.yaml`, `research/quinn/step12.1_feasibility.md`, `research/quinn/cr_scratch/step12.1a_s6_handoff.md`. Arithmetic: `D:\Unleashed Robotics\_scratch\cutjig\open15\p3a\calc.py`. No harness run was made in this spawn; every FIX that sets a value names its dry run.

## Corrections to the brief

1. **Top-tie resolution in the orchestrator note.** "Tie to at least 2015.41 z_A" keeps the three-chord tie. The chords run at r 137 from the drill axis (274 cos 60, DERIVED), so the inscribed clear radius of the tie triangle is 107 (DERIVED) against the drill flange r 168.32 (MEASURED from the spec, `gear.heel_tip_r`). With any chord tie the drill cannot be lowered into the machine. FIX 3 replaces the chords with a tie plate and lowers the frame top to 2057.40 z_S (DERIVED), against 2111.24 (Engineer) and 2135.41 (the note).
2. **My 1.5 (a) install row and stabilizer mass are wrong.** The rollers ride on the barrel at r 76.2 and the head is r 88.9 (`drill.head_od` 177.8, ASSUMED): the drill head cannot pass rollers that are "backed off on their eccentrics" (±0.5, ASSUMED). The roller centre r 92.2 (DERIVED) also lies inside the ring bore r 100 (`stabilizer.ring_id` 200), so the stud has no ring material to sit in, and the roller band r 76.2 to 108.2 overlaps the ring section r 100 to 140 by 8.2 at the same z (DERIVED). `stabilizer.mass` 2.0 (ASSUMED) is below the steel ring alone, 4.74 kg (DERIVED). FIX 1.
3. **Addendum basis (Engineer correction 6).** Quinn's drawn gear heel tip, r 168.32 (MEASURED, `gear.heel_tip_r`), is the Gleason gear OD 336.64 (DERIVED: 336 + 2 x 1.936 x cos 80.538), not the equal-addendum 337.15. The mixed set in the overlay sums the addenda to 8.564 against a whole depth of 7.7 (DERIVED): the gear tip would cut the pinion root. FIX 7.

## Verdict

**NOT SIGNED. 19 FIX.** The S6 rows read as the parts they name in most places. They fail in four places: the stabilizer does not assemble (FIX 1), the frame tie blocks the drill (FIX 3), the race balls and bushings overlap their seats in section (FIX 8, FIX 10), and 30 shape strings carry pre-12.1 numbers or name rows S6 does not have (FIX 13, FIX 14).

## Rulings on the Engineer's section 7 items for the Designer

| Item | Ruling | FIX |
|---|---|---|
| 4 Rail and carriage sizes | HGR15 rail (15 x 15) and HGH15CA carriage (34 wide, 61.4 long, 28 high) adopted as the Designer pick, ASSUMED catalogue class. Load per carriage under 100 N lateral is at most 66.7 N, and torque reaction at the 10 N m driver cap is 12.2 N (DERIVED). Rail length 851.40 (DERIVED, FIX 2), three off | 2, 5 |
| 4 Ear crossing the rail | Ear redrawn as a tangential plate behind the carriage top face; rails on the member face away from the operator sector | 5 |
| 5 Top stop against the tie | Stop sleeve, overtravel 5.00; tie plate underside 1987.40 z_A | 2, 3 |
| 6 Descent pad | Pad theta 170, 40 wide, gap to nut housing a 25.11; arm under rail a | 6 |
| G5 column form | Steel tube 60 x 60 x 4, 0.227 / 0.232 mm against 0.30 | 4 |
| 10 W item values | Loftsman values stand (ring 2.97, pinion 0.5, support box 1.084, ASSUMED). My 4.2 / 0.4 / 1.2 are withdrawn | none |
| 10 Pinion hub on the inner bushing flange | C, thrust face (Loftsman 1.5 (a) 4.4). The bevel pinion's axial thrust points away from the apex (radially outward), so the hub must bear on the flange. My 1.5 (a) 2.5 item 3 G 10 seed is withdrawn for that pair. G 10 stays on the heel tooth corner to the inner plate (10.00, DERIVED) | none |
| 10 Addendum basis | Gleason for both members | 7 |
| 10 Hanger node detail | not_drawn at r1 (stand-in, A12) | 1, 13 |
| 10 Stabilizer ring and roller brackets | Brackets replaced by removable roller carriers | 1 |
| 10 S6 crop extents | Signed as carried. Axes 1 (z_F -150 to +100, u ±340) holds the iris pinion top z_F 92.9 and the NEMA 23 heel r 333.83 (DERIVED); Axes 2 crops screw c and member c above tip + 1028.5, which is acceptable | none |

## FIX list

**FIX 1. Stabilizer ring, rollers and drill install path.** The rollers stay at `stabilizer.position_above_tip` 88.5 on the barrel (Quinn R12).
- Ring: 6061-T6, `stabilizer.ring_id` 200 kept, `stabilizer.ring_od` 280 to 330, thickness 20 kept. New keys `stabilizer.pocket_r_out` 112 and `stabilizer.pocket_half_width` 18 (ASSUMED): three full-depth bore pockets at `stabilizer.roller_angle`. Roller to pocket wall 3.8 (DERIVED). Row `stabilizer_ring`: hatch aluminium. Section: the -u side (theta 270, roller c) reads r 112 to 165, the +u side r 100 to 165.
- New rows `roller_carrier_a` to `_c`: removable steel block, r 82 to 122, 40 wide, 10 thick, on the ring top (tip + 98.5 to 108.5), located by 2 x D6 dowels and held by 2 x M6. Each carries the M12 eccentric stud vertical at r 92.2 with the roller hanging into the pocket. `roller_carrier_c` sits in section_full and the inset; a and b sit in the inset only. Carrier to barrel 5.8 (DERIVED). The carriers come off for drill install and go back on their dowels; the eccentric keeps the ±0.5 trim.
- `hanger.bottom_node_r` 125 to 145 (ASSUMED) moves the clevis clear of the carriers (carrier r 122, clevis r 130 to 160). The expr keys then read `hanger.strut_horizontal` 205.37, `hanger.strut_length` 779.54, `hanger.stiffness_struts` 25.78 N/µm, `hanger.mass` 17.72 kg (all DERIVED).
- `stabilizer.mass` 2.0 to 3.85 (ASSUMED: ring 2.85, carriers 0.38, rollers 0.30, clevis lugs 0.30, DERIVED / ASSUMED). W rises from 69.81 to 71.66 kg (DERIVED). The S3-2 static_lateral margin then reads 1363.77 / 509.61 = 2.68 (DERIVED), already red and open with Sean (Engineer section 7 item 2).
- Shape strings for `stabilizer_ring` (S1, S2, S3, S6), `roller_a` to `_c` and the hanger rows take these values.
- K7 pairs: drill_tube|stabilizer_ring F to G 10 (23.80), roller_carrier_c|drill_tube G 5 (5.80), roller_c|stabilizer_ring G 3 (3.80), hanger strut|roller_carrier G 5.
- Dry run: K2 expr agreement on the hanger and stabilizer keys (values above within 0.05); `check_stack.evaluate_spec` on s1, s2, s3 and s6; X1 on `stabilizer_ring`; K7 on the listed pairs in section_full and the inset at capture_end; S2-5b sector lint at load (ring OD r 165 at 1098.34 to 1118.34 z_S).

**FIX 2. Designed top stop (A10, S6-6).** New row `stop_sleeve_c` (and a, b in S1 and S2): a steel sleeve D50 / D45 coaxial with the screw. It hangs from a D50 x 5 plate under the top-guide block, and its lower face sits on the nut-housing top annulus r 22.5 to 25 from the screw axis. That clears the nut flange (r 21) and the shoulder-screw heads (r ≤ 21) by 1.5. New key `jackscrew.top_stop_overtravel` 5.0 (ASSUMED). Stop face at park nut-housing top + 5 = 1826.34 z_A, sleeve 19.16 long (DERIVED). Rail z_max becomes park ring mid-plane + carriage_length / 2 + overtravel + 5. Rails then run 995.64 to 1847.04 z_A, length 851.40 (DERIVED). The S6-6 stall-up chain closes at this face: stall_up runs screw to nut to housing to sleeve to block to arm to member.
- Dry run: S6-6 at park + 5. Every moving row clears every fixed row by G 10, the tie plate included (FIX 3). Also run S3 K7 home_switch_c lever against the sleeve (lever tip r 227, sleeve outer r 230 on the screw radial).

**FIX 3. Tie plate replaces the three chords (B2 "member tops tied").** Rows `top_tie_ab`, `_bc`, `_ca` are deleted. New row `top_tie_plate`: 6061-T6 annulus r 200 to 310, 10 thick, bolted to the three column tops. The drill passes the opening r 200 with 31.7 a side (DERIVED). `frame_upper.top_tie_z` expr becomes park tip + `supportbox.top_above_tip` + `jackscrew.top_stop_overtravel` + `frame_upper.top_tie_clear` = 959.84 + 1012.56 + 5 + 10 = 1987.40 z_A (DERIVED). The support-box tops (r 178.83 to 257.83) are the highest moving part under the annulus. The iris pinions (r ≤ 177.33, top 1981.25 at park) stay inside the opening. Plate top 1997.40 z_A = **2057.40 z_S**, 57.40 over the soft 2000 (DERIVED). Plate mass 4.76 kg (DERIVED). The premise that every moving body under the plate footprint clears it is enforced by the S6-6 check of FIX 2 (rule (h)), with B: plate underside at 1981.25 z_A.
- Dry run: K2 expr (1987.40); S1 and S2 highest point and outline; S2 plan (annulus over nothing that moves above it); S6-6 as FIX 2.

**FIX 4. Column form (G5): steel tube 60 x 60 x 4.** E 200000, I 4.707e5 mm⁴ (DERIVED, corner radii not counted). The tube runs from the existing feet to the plate underside: a, b 1975.40, c 1987.40 (DERIVED). In the spec it stays as the member row plus the tie_post row (one body, shape note "one steel tube"), so K6 stack_ties member_top stays at top_guide + 60.
- Deflection under 100 N on the Designer model (three fixed-guided columns, tops tied): 0.227 / 0.232 mm against min(0.79, 0.5 - 0.2) = 0.30 (DERIVED). Rail and carriage compliance are not counted (HGH15CA class: under 0.001 mm at 66.7 N, ASSUMED stiffness).
- Mass 41.8 kg fixed, outside W (DERIVED). Stock: one 6 m length cuts all three with kerf, 5938.2 + 2 cuts (DERIVED).
- Paired 30-6060 is declined. It gives 0.26 mm (Engineer, DERIVED) at 31.6 kg, but its 120 radial footprint moves the feet, the plate edge and base.column_notch (S4).
- Premise (rule (h)): a moment-fixed column base (welded foot plate, 4 x M8 into the base frame). S6-8 states the premise; the base-fixity check is the S6-8 B "column base pinned" (4x deflection).
- New keys: `frame_upper.member_material` steel tube 60 x 60 x 4, `frame_upper.member_I` 470699 and `member_E` 200000 for the governing model (Loftsman values kept as reported). Brackets and rails are through-bolted or tapped into the tube.
- Dry run: S6-8 fixture with these keys (0.23 passes); S6-8 B on the overlay as it stands (1.10 fails); K2 on the new keys; `s6_members_stock` reads one 6 m tube plus the plate.

**FIX 5. Ring ears, rail sides and the radial release.**
- Rails sit on the member face away from the operator sector: a (theta 150) and c (270) on the counter-clockwise face, b (30) on the clockwise face. New key `guide.rail_side` [−1, +1, +1] (b, a, c by `jackscrew.angle` index, ASSUMED).
- `ring_ear_*` change from a radial strip to a `plan_poly` in the member frame: s 215 to 291 (`frame_upper.radius` + `guide.carriage_width` / 2), t from `profile.width` / 2 + `guide.carriage_height` = 58 to 70 on the rail side. New key `ring.ear_thickness` 12 (ASSUMED); `ring.ear_theta_offset` retires. Clearances (DERIVED): ear to rail 13.0, ear to member 28.0, ear to the theta 45 sector edge 26.3 deg (ear b now at 12.0 to 18.7 deg), ear a 161.3 to 168.0 deg.
- Release for S6-10: a radial flexure in each ear. Two spring-steel blades 1.5 thick, normal radial, 40 long, 30 tall, 20 apart, between the ear and a carriage adapter. They are stiff tangentially and vertically and compliant radially, so the three carriages constrain only the three tangential directions (x, y, rz, exactly determined). S6-10 tally text: "three carriages, tangential only through radial flexures". The flexure is not_drawn (below the inset scale).
- Dry run: K7 inset ear|rail G 10, ear|carriage C, ear|member G 10; S2-5b sector lint; S6-10 tally (B: flexure removed reads redundancy unnamed).

**FIX 6. Descent pad (C3).** `frame_upper.stop_pad_theta` 168 to 170 and `stop.pad_width` 60 to 40 (ASSUMED). Pad to nut housing a: 25.11 against G 10 (DERIVED).
- `descent_arm` becomes a steel flat bar 40 wide, 20 thick, under rail a. z_A from rail-a z_min - 10 - 20 to rail-a z_min - 10 = 965.64 to 985.64 (DERIVED from FIX 2). Strip from member a's counter-clockwise face at s 294 (`frame_upper.radius` + 20), t +30 to the post centre (r 207.5, theta 170). Its lower edge passes s 244 at t 33.4 and s 226 at t 42.7 (DERIVED), so it clears bracket_anchor_a (t ≤ 30) and anchor_a (t ≤ 21) in plan; at the shared z band (975.5 to 985.64 z_A) the 3.4 margin is the dry-run item; at 20 thick it carries 2057.54 N on 90 mm at 69 MPa (DERIVED).
- Post from 985.64 to 1013.34 z_A. Moving parts above the arm clear by at least 30.7 (housing a bottom 1016.34 at capture_end, DERIVED).
- Dry run: S1 and S2 K7 pad|nut_housing_a G 10; arm against bracket_anchor_a, anchor_a, liftmotor_a, rail_a (fixed set, no overlap); S2 plan.

**FIX 7. Gleason basis for both bevel sets.** `gear.addendum` 1.936 (DERIVED, 2m - `pinion.addendum`), `gear.od` 337.151 to 336.637 (DERIVED). `pinion.outer_diameter` 65.99 kept. The shared pinion `place.r_in` changes in S1, S2, S3 and S6 together from `pinion.r_toe - pinion.pitch_diameter / pinion.tooth_count * sind(pinion.pitch_angle)` to `pinion.r_toe - pinion.addendum * sind(pinion.pitch_angle)` = 137.58 (DERIVED; handoff MEASURED 137.72). Drill pinion toe to cap: 19.58 (DERIVED).
- Dry run: K2 expr on `gear.od`; X1 on every pinion and stub-shaft row; S6-2 (pitch lines unchanged, tan 6.000); S2-3 on the new OD; K7 back_cap|pinion_c G 10.

**FIX 8. Race grooves and insert pockets in section.**
- The ball (r 151, z_F 13.48, D12.7) overlaps the V insert rectangle by 4.87 and the arc insert by 3.92 in z (DERIVED).
- `v_insert` section: a polygon with the 90 deg V, floor z_F 4.5 at r 151 and flanks to z_F 12 at r 143.5 / 158.5. The ball is tangent to both flanks: (13.48 - 4.5) sin 45 = 6.35 (DERIVED).
- `arc_insert` section: the R 6.40 arc centred on the ball centre. New keys `race.v_floor_above_tip` 932.98, `race.arc_r` 6.40 (D, Quinn section).
- `drill_flange` section piece 1 and `iris_bevel` exclude the insert pockets (r 141 to 161, z_F 2.5 to 12; r 143 to 159, z_F 15.91 to 22.83).
- Dry run: K7 race|v_insert and race|arc_insert C with overlap ≤ 0.01 mm²; drill_flange|v_insert and iris_bevel|arc_insert C, no area overlap.

**FIX 9. Iris bevel body.** The row draws only the tooth trapezoid, while the shape names a ledge and a rim. Add `section` pieces: ledge [`gear.iris_ledge_r_in`, `gear.iris_rim_r_in`, underside, `gear.iris_ledge_top_above_tip`] and rim [`gear.iris_rim_r_in`, `gear.heel_tip_r`, underside, `gear.iris_rim_top_above_tip`], with the trapezoid on top. Same check on `drill_bevel`: its body is `drill_flange`, which passes.
- Dry run: K7 iris_flange|iris_bevel C on the ledge top z_F 23.91; K3 / K8 face_rises inward on the drawn tooth face.

**FIX 10. Bushings, plate holes, side plates.**
- Each bushing row draws a D22 x 11.5 block over the D16 bore in a 10 plate. Replace it with `section_u` pieces either side of the shaft axis: sleeve u 178.83 to 188.83 (inner) / 208.83 to 218.83 (outer), radius 6 to 8; flange u 177.33 to 178.83, radius 6 to 11.
- `support_box_c` plate pieces split at the D16 holes (drill axis z_F -32, iris axis z_F 59.91) in the bushing plates and at the motor pilot holes in the motor plate: D38.1 at the NEMA 23 axis, D22 at the NEMA 17 axis (ASSUMED catalogue).
- Strike "side plates at ±30 beyond as an outline; two bolt verticals per plate foot" from the four support-box shapes (S1, S2, S3, S6). New not_drawn: "support-box side plates (both) and 4 x M5 foot bolts per plate".
- Dry run: K7 bushing|support_box_c C with no area overlap; bushing|pinion hub C (thrust face); stub|bushing journal.

**FIX 11. K7 g_min values (S6).**
- drill_head|stabilizer_ring: G g_min 0 to 8 (8.50, Design Note 37 C1, DERIVED).
- Add drill_bevel|support_box_c G 10 and iris_bevel|support_box_c G 10 (heel r 168.32 to inner plate r 178.83: 10.51, DERIVED).
- Add iris_pinion_c|iris_flange G 10 (11.58 at the Gleason toe, DERIVED).
- inner_barrel|back_cap: C to G 0.5 (0.65, FIX 12). The iris-chain interface link to the spider stays declared (Systems Engineer's chain).
- Dry run: K7 section at capture_end on these five pairs.

**FIX 12. Back-cap bottom-plate bore.** The shape says D141; piece 5 uses `drill.inner_barrel_od` / 2 = 69.85. New key `drill.cap_plate_bore` 141 (D, Quinn section MEASURED); piece 5 r_in = 70.5.
- Dry run: K2; K7 inner_barrel|back_cap G 0.5.

**FIX 13. S6 part list: rows named and not drawn.**
- (a) `drill_head` names `load_stall_down`: copy the S3 row (X1 shared) into section_full.
- (b) `nut_housing_c` and `nut_c` name `nut_screws_c`, `guide_c` names `guide_bearing_c`, `screw_c` names `hold_callout`. New not_drawn entry: "nut shoulder screws, guide bearing, hold callout: drawn in S3 r10 at the S3 scale". Rewrite the S6 `screw_c` shape without the S3 step literals and sub-artist names, since S6 draws no root lines.
- (c) `pinion_a`, `pinion_b`, `motor23_a`, `motor23_b` name `pinion_axis_a/_b` and `motor_shaft_a/_b`. Rewrite them as inset shapes that name no row.
- (d) `back_cap` claims "Quinn's section in Axes 1" and no artist draws it. Strike it; the PSRU block is drawn in both Axes, internals not_drawn as carried.
- (e) `motor17_c` names a D5 shaft with no row: not_drawn "NEMA 17 shaft inside the coupling hub".
- (f) Rollers' eccentric studs and lock nuts, hanger clevis tabs, pins and node blocks: not_drawn "stand-in, node detail at the designed-hanger revision (A12)".
- (g) `screw_c` is in the inset rows but not in its axes: add inset_plan. Add `nut_housing_c` and `frame_upper_c` to the inset, which today draws housings and members a, b only.
- (h) `callout_iris` leads to the iris flange, which is not in section_full: retarget the leader to the `back_cap` psru block.
- Dry run: K4 on the three Axes (callout leaders land on drawn ink); the part-list lint (every row a shape names exists or has a not_drawn entry) returns zero.

**FIX 14. Pre-12.1 literals in shape strings (class, every spec).** Rewrite in key names or 1.5 (b) values (MEASURED by grep on the edited specs):
- S1: anchor_a/_b, bracket_anchor_a/_b, bracket_guide_a/_b (r 181, 265, 1135, 1165), pinion_axis_a/_b (95.2).
- S2: anchor, bracket_anchor and bracket_guide a to c (r 181), pinion_a to _c (95.2, r 140), motor23_a to _c (142 to 218), pinion_axis_a to _c (95.2).
- S3: screw_c (265, 300, 1120, 1135, 1165), anchor_c, anchor_bearing_c (280), guide_bearing_c (1150), bracket_anchor_c, bracket_guide_c, frame_upper_c (1225), span_lt, pinion_axis_c, not_drawn "pinions a and b" text.
- S6: pinion_a/_b, motor23_a/_b, pinion_axis_c, screw_c, frame_upper_c, bracket_guide_c, nut_housing_c (u -185 to -135; now -230 to -180).
- Dry run: grep of the literal set returns zero on shape fields; X1 unaffected (shape is not compared).

**FIX 15. Hatch and legend.**
- `drill_tube` shape says "steel hatch"; the row hatches aluminium, and Quinn's barrel is aluminium (handoff Barrels row, DECLARED). Correct the shape in S1 to S4 and S6.
- `nut_c` hatches brass, but S6 `hatch_alt` and the figure-note legend have no brass: add brass to both.
- Stabilizer aluminium (FIX 1).
- Dry run: K5 hatch legend agreement.

**FIX 16. S2 and S3 text.**
- S2 reported "tight spots" quotes ring rim to member 34.00, guide rod 10.00 and pinion toe to gear hub 5.22, all retired. New text: ring rim to member 14.00, ear to rail 13.00, lift motors to the sector edge 23.36, pad to housing a 25.11 (DERIVED).
- The S2 `fixed_g10` sources quote 34.00: change to 14.00.
- S2 part_list "LM20UU bushing ... inside the housing": delete.
- S2 and S3 part lists and not_drawn: add "race inserts" beside race (drill_flange shape names v_insert).
- Dry run: none (text).

**FIX 17. S6 reported_items text.**
- s6_highest: frame top 2057.40 z_S (tie plate), moving 2041.25 (+5 at the stop).
- s6_W: stabilizer 3.85, hanger 17.72, W 71.66 kg.
- s6_clearances: add bevel heel to inner plate 10.51, ear to rail 13.00, pad to housing a 25.11, stop overtravel 5.00 and plate clearance at the stop 10.00.
- s6_guide_deflection and s6_frame_sway: steel tube, I 4.707e5, E 200000, 0.227 / 0.232.
- s6_members_stock: one 6 m tube plus the plate; the 30-6060 on hand is not needed for columns.
- s6_hanger_stiffness: 25.78 struts only.
- Figure note: "top tie" becomes "tie plate"; add carriers and brass.
- Dry run: RPT key list reads every new key (K2).

**FIX 18. Operator rows for S6 (V10).** Add the two rows the S6 rubric names. They are absent from the gameplan table (Gameplan lines item 1). The install row states the sequence the parts force:
- drill (35.16 kg) hoisted and lowered through the tie-plate opening D400 with the three support boxes off and the three roller carriers off;
- boxes slid in radially on their lobes at 90 / 210 / 330 between members and dowelled, so the drill pinions move under the drill bevel and the iris pinions over the iris bevel;
- drill lowered onto the drill pinions; carriers refitted.
- The iris bevel and the drill bevel cannot pass the iris pinions vertically: toe r 137.58 against r 168.32 (DERIVED). The hanger top nodes therefore take their own bolts, not the box-foot bolts.
- Dry run: none (table); the S6 M1 judges V10 on the drawn parts.

**FIX 19. Hanger top-node bolting in shape strings.** "bolted through the lobe with the box feet" (six hanger rows, three lobe rows) becomes "own bolts through the lobe; box feet removable" (FIX 18 sequence). Dry run: none (text).

## Part list (S6, after the FIXes)

| Part named in a shape string | Row id, or not_drawn reason |
|---|---|
| drill axis | drill_axis |
| head, cutter ticks | drill_head (sub-artist ticks) |
| stall-down reaction arrow | load_stall_down (FIX 13 a) |
| outer barrel | drill_tube |
| PTFE sleeve | sleeve |
| inner barrel (other developer above the spider joint) | inner_barrel |
| back cap: cup wall, shoulder, aft wall with rod bore, bottom plate D141, barrel socket | back_cap (section pieces 1 to 5) |
| cap dowels 6 x D4 (two in plane) | back_cap (sub-artist dowels) |
| PSRU block | back_cap (sub-artist psru) |
| PSRU internals, input spider bore, sun-shaft socket | not_drawn: deferred to Quinn 12.1 back_cap_section.png |
| drill flange, pilot lip | drill_flange |
| drill bevel, tooth ticks, pitch line | drill_bevel (sub-artists ticks, pitch) |
| V insert with V groove | v_insert |
| flange bolts, two in plane | flange_bolts |
| ten flange bolts off the plane | not_drawn: off plane |
| race balls, two in plane | race (sub-artist balls) |
| 72 race balls off the plane | not_drawn: off plane, label "74 x D12.7 on D302" |
| arc insert with R 6.40 groove | arc_insert |
| iris bevel: ledge, rim, tooth rim, ticks, pitch line | iris_bevel (FIX 9) |
| iris flange, hub, cross pin | iris_flange (sub-artist pin) |
| rod with hex | rod |
| drill pinion c | pinion_c (sub-artists ticks, pitch) |
| iris pinion c | iris_pinion_c (sub-artists ticks, pitch) |
| stub shafts c | drill_stub_c, iris_stub_c |
| bronze bushings (four, theta 90) | drill_bush_in_c, drill_bush_out_c, iris_bush_in_c, iris_bush_out_c |
| jaw couplings (two) | drill_coupling_c, iris_coupling_c |
| support box c: inner, outer and motor plates | support_box_c |
| support-box side plates, foot bolts | not_drawn: side plates cut away / beyond, bolts below the scale (FIX 10) |
| NEMA 23 c and its shaft | motor23_c, motor_shaft_c |
| NEMA 17 c | motor17_c |
| NEMA 17 shaft | not_drawn: inside the coupling hub (FIX 13 e) |
| pinion axis c | pinion_axis_c |
| lobed ring, lobe c | ring, ring_lobe_c |
| nut housing c | nut_housing_c |
| nut c | nut_c |
| nut shoulder screws, guide bearing, power-off hold callout | not_drawn: drawn in S3 r10 (FIX 13 b) |
| screw c | screw_c |
| member c (steel tube, with its tie-post segment) | frame_upper_c, tie_post_c (inset) |
| top-guide block c, top-guide arm c | guide_c, bracket_guide_c |
| top stop sleeve c | stop_sleeve_c (FIX 2) |
| stabilizer ring with pockets | stabilizer_ring (FIX 1) |
| roller c in section, rollers a, b in the inset | roller_c, roller_a, roller_b |
| roller carriers | roller_carrier_a, _b, _c (FIX 1) |
| eccentric studs, lock nuts | not_drawn: inside the carrier at the Axes 2 scale (FIX 13 f) |
| hanger struts (six, stand-in) | hanger_90_30, hanger_90_150, hanger_210_150, hanger_210_270, hanger_330_270, hanger_330_30 |
| hanger clevis tabs, pins, node blocks | not_drawn: stand-in, detail at the designed-hanger revision (A12) |
| pinion sets a, b (pinions, boxes, motors, lobes) | inset rows pinion_a/_b, iris_pinion_a/_b, support_box_a/_b, motor23_a/_b, motor17_a/_b, ring_lobe_a/_b; stubs, bushings, couplings a, b not_drawn: off plane |
| screws a, b, nut housings a to c, members a, b | inset rows screw_a/_b, nut_housing_a/_b/_c, frame_upper_a/_b |
| rails, carriages, ring ears (three each) | inset rows rail_a/_b/_c, carriage_a/_b/_c, ring_ear_a/_b/_c |
| ear flexures | not_drawn: below the inset scale (FIX 5) |
| tie posts, tie plate | inset rows tie_post_a/_b/_c, top_tie_plate (FIX 3) |
| iris, spider, spider-to-inner-barrel joint | not_drawn: deferred, other developer (Quinn note 7); callout_iris |
| cutter-to-outer-barrel joint | callout_cutter_joint |
| hanger stand-in note | callout_hanger |
| base parts (core, collet, receiver, plate, frame) | not_drawn: deferred, S3 r10 and S4 r3 records (S6-5) |

## Gameplan lines to change

1. Detail 1 common, Operator tasks table, insertion after the row at line 224.
Insert after:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5), 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
```
New:
```
| Install or remove the drill | park, drivers locked out | S6, S1 | drill 35.16 kg (26.51 CF-PC) on a hoist, lowered along the axis through the tie-plate opening D400 (flange D336.6, 31.7 a side), the ring bore D260 (cap D236) and the stabilizer bore D200 (head D177.8, 11.1 a side), with the three support boxes and the three roller carriers off; boxes slid in radially on their lobes at theta 90 / 210 / 330 between the members and dowelled, then the drill lowered onto the drill pinions and the carriers refitted on their dowels | flange to pinions from the sector | overhead lift of 35 kg through the frame top at 2057.40 z_S (hoist, Step 2 row); the bevels cannot pass the iris pinions vertically (toe r 137.58 against r 168.32), so the boxes go in after the drill; hanger top nodes on their own bolts | V10 |
| Set the stabilizer rollers | park, drill unpowered, drivers locked out | S6 | stand in the sector; rollers at 1101.34 to 1115.34 z_S, r 92.2, theta 30 / 150 / 270, carriers on the ring top | rollers through the hanger struts | eccentric studs (±0.5) set with the tip indicated (12.1b); 30 and 150 from the sector edges, 270 from the rear | V10 |
```

2. Echo Site Registry, highest point row, line 894. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 17.
Old:
```
| Highest point **1969.84 mm** z_S at load and park (+30.16 under 2000); 2219.84 with the 1 m class | S1 r4 reported | DERIVED |
```
New:
```
| Highest point **2041.25 mm** z_S of a moving part at load and park (iris pinion OD top, +41.25 over 2000, accepted by Quinn R9; 2046.25 at the top stop, overtravel 5); frame top (tie plate) **2057.40** z_S | S6 spec s6_highest; S1 r11 reported | DERIVED (Designer 1.5 (b) sign-off FIX 2, FIX 3) |
```

3. Echo Site Registry, moving mass row, line 896. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 18.
Old:
```
| Moving mass **W 26.25 kg** (257.51 N; per screw 85.84) with the drill top-end block (24.25 kg without it, Designer 1.3 (a)) | overlay ring, drill, drill.top_block_mass, gear, pinion, bearing, jackscrew nut, guide bushing masses | ASSUMED; S3 r7 load table and loads() (Loftsman LF1.3-2, Designer r2 pick 7) |
```
New:
```
| Moving mass **W 71.66 kg** (702.98 N; per screw 234.33) with the 17.72 kg hexapod hanger and the 3.85 kg stabilizer ring with carriers and rollers (50.10 kg without them; drill 35.16 kg steel PSRU) | S3 r10 load_cases.W_kg (overlay drill, ring, supportbox, pinion, motors, nuts, carriages, stub shafts, bushings, couplings, stabilizer, hanger) | ASSUMED / DERIVED; Design Note 37 A2, B3; Loftsman 1.5 (a) 2.1; Designer 1.5 (b) sign-off FIX 1 |
```

4. Echo Site Registry, bracket arms row, line 914. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 20.
Old:
```
| Bracket arms **r 181 to 244** (63 long) at frame_upper.radius 274; one descent-stop pad r 200 to 215 at jackscrew.angle[1] | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `jackscrew.*` | ASSUMED (S1 r5, S2); accepted in S1 r7 and S2 r5, Design Notes 13) |
```
New:
```
| Bracket arms **r 226 to 244** (18 long) at frame_upper.radius 274, screws at r 205; one descent-stop pad r 200 to 215, 40 wide, at theta 170 (`frame_upper.stop_pad_theta`, 25.11 clear of nut housing a) on a steel flat bar 40 x 20 from member a's counter-clockwise face, 10 below rail a | overlay `frame_upper.radius`, `frame_upper.stop_pad_*`, `stop.pad_width`, `jackscrew.*` | ASSUMED (Design Note 37 C3; Designer 1.5 (b) sign-off FIX 6); S1 r11, S2 r12 |
```

5. Echo Site Registry, guide bushing row, line 916. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 22.
Old:
```
| Guide bushing **LM20UU 32 x 42** in an OD 40 housing hanging 30 below the ring | overlay `guide.bushing_*`, `ring.guide_lug_half_width` | ASSUMED (Designer 1.2 (a)) |
```
New:
```
| Ring guide **HGR15 rails on the three steel columns, HGH15CA carriages on ring ears** (rail on the column face away from the operator sector: a and c counter-clockwise, b clockwise; rails 851.40 long, 995.64 to 1847.04 z_A); each ear joins its carriage through a radial flexure, so the carriages constrain x, y, rz tangentially only; LM20UU rods retired | overlay `guide.rail_*`, `guide.carriage_*`, `guide.rail_side`, `ring.ear_*` | ASSUMED (Design Note 37 B2; Designer 1.5 (b) sign-off FIX 2, FIX 5) |
```

6. Echo Site Registry, guide rod top tie row, line 917. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 23.
Old:
```
| Guide rod top tie **30-6060, z_A 1165 to 1225** on the top-guide arm, rod top 1212 in the tie, end at the member's near corner (125.69 x 60) | overlay `guide.top_support`, `jackscrew.top_guide_z`, `profile.*`, `frame_upper.radius` | ASSUMED (Designer 1.2 (b) sign-off FIX 1; Step 2 decides) |
```
New:
```
| Columns **steel tube 60 x 60 x 4** (I 4.707e5, E 200000; a, b 1975.40, c 1987.40 long, one 6 m length, 41.8 kg), tops tied by a **6061 tie plate**, annulus r 200 to 310 x 10, underside **1987.40 z_A** (support-box tops at park + top-stop overtravel 5 + 10; drill passes the D400 opening); frame top 2057.40 z_S; sway 0.227 / 0.232 mm under 100 N against 0.30 (S6-8, Designer model, fixed column bases) | overlay `frame_upper.top_tie_z` (expr), `frame_upper.top_tie_clear`, `jackscrew.top_stop_overtravel`, `frame_upper.member_*`, `guide.top_support` | DERIVED / ASSUMED (Design Note 37 B2 G5; Designer 1.5 (b) sign-off FIX 3, FIX 4) |
```
