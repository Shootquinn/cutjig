# Step 1.5 (b) sign-off: The Loftsman on research/sean/cr_scratch/step1.5_engineer_spec.md (2026-11-29)

Scope: every coordinate, z_rule and expression against research/sean/cr_scratch/step1.5_loftsman_arithmetic.md; the X1-shared rows; the S6-2 expressions; the S3 load table. Read: docs/sketches/s6_spec.yaml, proposed_params.yaml, s1_spec.yaml to s4_spec.yaml as edited; research/quinn/step12.1_feasibility.md; research/quinn/cr_scratch/step12.1a_s6_handoff.md. Scratch (dry-run tree, scripts, logs): D:\Unleashed Robotics\_scratch\cutjig\open15\p3b\ (signoff_arith.py, plan_pairs.py, apply_fixes.py, tree\).

## Corrections to the brief

1. "S6-8 Designer-model 1.10 mm": 1.10 puts the 100 N at the member top (a = L = 1923.5) and leaves out the delta_rot term the S6-8 rule names. At the worst cut station (ring mid-plane 1527.63 z_A) with both terms the Designer model reads **1.117** (L 1923.5) / **1.208** (L 2039.25) mm (DERIVED). Fails 0.30 either way.
2. "G5 0.13 to 0.26 mm": lateral term only, at the member top. With the torque term at the worst cut station: **0.132 to 0.242** (all pass 0.30); at the member top with the torque term: 0.165 to 0.333 (DERIVED). Section 1, row 5.
3. "W 69.81 kg with the B3 hexapod": `hanger.drop` 752 runs from the ring underside to the stabilizer mid-plane; the drawn struts (`ends`, z_rule) run to the stabilizer top, 742. On the drawn geometry the hanger is **17.49 kg** and W **69.59 kg** (DERIVED). FIX 1.
4. "Quinn's 933 N against the stall-thrust band": 933 N is eta 0.33 at T 0.45. The same formula at T 0.6 gives **1244.07 N**, inside the T 0.6 band 1128.86 to 1372.72 N (DERIVED). The A9 statement holds in form; the number recorded must carry its T.
5. Engineer correction 6 (addendum basis open): the drawn gear corners are already Gleason (`gear.heel_tip_r` 168.32 = 336.64 / 2, `gear.toe_tip_r` 138.67, z_F -5.91 / -10.505, DERIVED from a_g 1.936), as is `pinion.outer_diameter` 65.99. Two values depart: `gear.od` 337.151 (equal addendum) and the pinion toe `place.r_in` 137.83 (unscaled m sin gamma, neither basis). FIX 2.
6. "Loftsman geometry 13.0" (s6 callout, figure note "Loftsman estimate open"): 13.0 is my 1.5 (a) geometry (top r 170, bottom r 130, struts D40 x 4). The drawn stand-in (top r 235, bottom r 125, 42.4 x 4) reads **26.32 N/µm** in a full six-DOF solve at the drawn drop 742 (25.36 at 752), against struts-only 26.36 / 25.39 (DERIVED, signoff_arith.py). On the drawn geometry the two models agree within 0.2 percent; the stand-in passes 22.5 with roller, node and ring compliance not counted.

## Verdict

**NOT SIGNED. 12 FIXes.** FIX 1, 2, 4 (a, b) and 5 carry a passing dry run in the scratch tree (K1, K2, K3, K5, X1, SYM, SYM-P pass; `checks_s6.chain_spec_issues` empty). The rest name the dry run they need.

## 1 Conflict numbers (orchestrator list)

| Item | Engineer | Loftsman | Verdict |
|---|---|---|---|
| F_stall at T 0.6 N m | 457.57 / 376.29 N per screw, 1372.72 / 1128.86 total | 457.57 / 376.29, 1372.72 / 1128.86 (eta 0.36413 / 0.29944) (DERIVED) | agrees |
| S3-2 stall_up | 1363.77 / 457.57 = 2.98 < SF 3 | 2.980 (DERIVED). SF 3 holds at T_hold <= **0.5961 N m** (99.35 percent of 0.6) (DERIVED) | agrees; a driver current cap at 0.596 N m equivalent clears it |
| Stall band against Quinn's 933 N | 933 below the band | below at T 0.45; 1244.07 inside the band at T 0.6 (correction 4) | number agrees, statement needs its T |
| W with the B3 hexapod | 69.81 kg, 684.82 N | 69.81 on the keyed drop 752; **69.59 kg, 682.64 N** on the drawn drop 742 (DERIVED) | FIX 1 |
| A8 static_lateral | 503.56 N, 2.71 < SF 3; 3.11 at W 50.10 | 503.56, 2.708; 3.106 at W 50.10; 502.83, 2.712 at W 69.59 (DERIVED). SF 3 needs W <= 54.83 kg, so the stabilizer plus hanger <= 4.73 kg (DERIVED) | agrees; fails on either W |
| Credit the carriages with the tilt couple (Engineer item 2 option) | open | carriage share of the couple, rotational stiffness of three columns (fixed foot, tied top) against the three screws: **0.6 percent** at capture_end, **9.2 percent** at the worst cut station on 30-6060 (I 2.6e5); 3.1 / 34.6 percent on the G5 steel 60 x 60 x 4 tube (DERIVED) | the option is not available on the drawn columns; 2.71 overstates the worst screw by at most 9 percent |
| S6-8 Designer model | 1.10 (1.31 with tie posts) | 1.102 / 1.313 at the member top, lateral only; worst cut station both terms 1.117 / 1.208 (DERIVED) | values reproduce; the gate value is the worst-cut one (FIX 8) |
| G5 | 0.13 to 0.26 | lateral at the top: paired 30-6060 0.220 / 0.263, 6063 I 2.2e6 0.130 / 0.155, steel tube 0.210 / 0.250; worst cut station both terms 0.223 / 0.242, 0.132 / 0.143, 0.213 / 0.230 (L 1923.5 / 2039.25) (DERIVED) | all G5 options pass 0.30 at every cut station |
| Frame top | 2111.24 z_S | top_tie_z = 959.84 + 988.41 + 32.995 + 10 = 1991.245 z_A; + 60 + 60 = **2111.245** z_S (DERIVED) | agrees |

S3 load table, every other number reproduced (DERIVED, W 69.81): static 228.27 / 5.97; capture lift 262.28 / 5.20; retract 328.27 / 4.15; lever 846.5, couple 275.28; kept parts 3 F_stall + W 2057.54 / 1813.68; iris mesh and race 1712.62 / 1468.76, 570.87 per iris pinion; race ratio 0.704; iris bushing 0.707; uplift 687.90 steel, 772.7 CF-PC; lift torque at capture lift 0.344 / 0.418 N m. The lever and the couple formula are right for a rigid ring with the screws taking the moment (row above). The play dead band: the couple 275.28 exceeds the static share 228.27, so the 0.05 nut play opens on the unloading screw in the opposite orientation (screw at -47.0 N elastic); the worst screw there is 365.9 N, so 503.56 governs (DERIVED).

## 2 Coordinates that agree

Hand values against the Engineer's moved-rows table and `check_stack.evaluate_spec` on the edited specs (z_S at capture_end unless stated; DERIVED by hand, MEASURED by evaluate): ring 1085.34 to 1097.34; drill pinion 1108.35 to 1174.33; NEMA 23 1112.74 to 1169.94; screw 1035.50 to 1935.50; anchor and guide bearing lines 1050.50 / 1920.50, L_t 870.00; member tops 1995.50; nut stations 1741.34 (start) / 1866.34 (park); keepout 1044.84; head top 314.84; stabilizer ring 323.34 to 343.34 (tip + 78.5 to 98.5); highest point 2041.245 at load and park (iris pinion OD top); top-stop overtravel 1845.50 - 1821.34 = 24.16 z_A; `pinion.axis_above_ring_top` 44.00; `pinion.iris_axis_above_ring_top` 135.91; `supportbox.top_above_ring_top` 160.06; pinion hub r 177.33 on the bushing flange face 183.83 - 5 - 1.5 = 177.33 (0.00); motor shaft in the coupling 14.0, stub in the coupling 10.0; race: V apex 13.48 - 6.35 / sin 45 = 4.50 (= the groove floor), arc-groove centre 19.83 - 6.40 = 13.43; flange-bolt heads (top z_F 18) to the iris flange disc (z_F 23.91) 5.91; hanger strut paths clear screws (52.8), anchor blocks (37), lift motors and the descent post at load, start and capture_end. X1: 90 shared rows pass (MEASURED). Bevel angles 80.5377 / 9.4623, R 168, r_p 28, k_toe 0.82386, apex identity R / tan Gamma = r_p (DERIVED, 1.5 (a) 4.1).

## 3 FIXes

**FIX 1. Hanger drop to the drawn nodes.** The strut rows draw the bottom nodes on the stabilizer top (`ends.bottom` z = tip + stabilizer.position_above_tip + stabilizer.ring_thickness / 2; `hanger.form` "bottom nodes on the stabilizer ring top"); `hanger.drop` reads to the mid-plane. Set `hanger.drop` expr `ring.position_above_tip - stabilizer.position_above_tip - stabilizer.ring_thickness / 2` = **742.0**; `strut_length` 769.44, `mass` 17.49, `stiffness_struts` 26.36 (DERIVED). Cascade (W 69.59 kg, 682.64 N; DERIVED): S3 `load_cases.cases` static 227.55 / two-screw 341.32, capture_lift 261.55 / 392.33, retract_bind 327.55 / 491.32, static_lateral 502.83 / 754.25, stall_down kept parts 2055.35 / 1811.50, iris_mesh_race 1710.43 / 1466.58 (570.14 / 488.86 per iris pinion), stall_up uplift 690.07 steel / 774.93 CF-PC; ring side 34.43 kg; `S3-2.expected` margins static 5.99, capture_lift 5.21, retract_bind 4.16, static_lateral 2.71, stall_up 2.98; comments on `W_kg` and `ring_side_kg`; `s6_W`, `s6_hanger_stiffness`, `callout_hanger` texts and the figure note (struts only 26.4; six-DOF on the drawn geometry 26.3; Loftsman (a) geometry 13.0, correction 6); race ratio 0.704, bushing 0.706. Dry run (done): K2 65 expr leaves agree within 0.05, X1, SYM pass.

**FIX 2. One addendum basis per bevel set (Gleason, as drawn).** (a) `gear.od` expr `gear.pitch_diameter + 2 * (2 * gear.module - pinion.addendum) * cosd(gear.pitch_angle)` = 336.637. (b) `gear.heel_tip_r` expr `gear.pitch_diameter / 2 + (2 * gear.module - pinion.addendum) * cosd(gear.pitch_angle)` = 168.318, `gear.toe_tip_r` expr `pinion.r_toe + (2 * gear.module - pinion.addendum) * (1 - gear.face_width * sind(gear.pitch_angle) / (gear.pitch_diameter / 2)) * cosd(gear.pitch_angle)` = 138.670, both DERIVED (values on file agree). (c) New `pinion.r_toe_tip` expr `pinion.r_toe - pinion.addendum * (1 - gear.face_width * sind(gear.pitch_angle) / (gear.pitch_diameter / 2)) * sind(pinion.pitch_angle)` = **137.72**, used for `place.r_in` in the 28 pinion, stub and axis rows of S1 (6), S2 (9), S3 (4), S6 (9) in place of `pinion.r_toe - pinion.pitch_diameter / pinion.tooth_count * sind(pinion.pitch_angle)` (137.83). (d) `pinion.r_heel` 168.832 = R + a_p sin gamma is a gear-side formula: on the pinion back cone the heel tip corner sits at R - a_p sin gamma = **167.17** (new `pinion.r_heel_tip`). Keep `pinion.r_heel` as the blank back face (hub start; hub to 177.33 unchanged) and relabel its source. (e) Declare the pinion section vertices in pinion_c and iris_pinion_c (offsets from the pinion axis): toe tip (137.72, +-27.18), heel tip (167.17, +-32.995), back face at 168.83, hub to 177.33 at the hub radius. (f) Gleason puts the drill pinion heel tip at z_F +0.995 and the gear root at z_F +1.64, above the flange underside (tooth spaces cut into the flange rim): declare pinion_c|drill_flange (and a, b) N with that reason, or the K7 F test reads about 2.6 mm² of overlap. If the Designer picks equal addendum instead: gear OD 337.15, heel tip (168.58, z_F -7.45), toe tip (138.88, -11.78), pinion OD 62.90, toe tip 137.93, heel tip 167.42, highest point 2039.70 z_S, no flange overlap (pinion heel tip z_F -0.55) (all DERIVED). Dry run (done, Gleason): K2 (`pinion.r_toe_tip`, `r_heel_tip` added), X1 90 rows, SYM pass; pinion_a evaluates r_in 137.720.

**FIX 3. S6-2 must read geometry that can be wrong.** Today the gear `pitch` sub-artist takes both its heel z and its apex from `gear.apex_above_tip`, the pinion axis z comes from the same key through `pinion.axis_above_ring_top`, and pinion_c / iris_pinion_c list `pitch` in `sub_artists` with no `pitch` block. S6-2 then passes on every overlay. Rule: (i) the gear tip line through the drawn tooth corners (`gear.toe_tip_r`, `gear.heel_tip_r`, `gear.toe_tip_above_tip`, `gear.heel_tip_above_tip`; iris keys likewise) extended to r = 0; (ii) the gear pitch line through (gear.pitch_diameter / 2, heel pitch z) at `gear.pitch_angle`; (iii) a pinion `pitch` block from pinion keys: heel point (gear.pitch_diameter / 2, axis z +- pinion.pitch_diameter / 2), slope tan(`pinion.pitch_angle`) to the pinion axis. S6-2 compares the three apex estimates with `gear.apex_above_tip` and `gear.iris_apex_above_tip` (0.5) and tan from (ii) with 96 / 16 (0.5 percent). Hand values: tip-line apex z_F **-31.997** (drill) and **59.906** (iris) on the rounded corner keys (DERIVED); pitch apex -32.00 / 59.91; tan 6.000. Add B: `gear.toe_tip_above_tip` moved 1 mm (apex miss 5.68, DERIVED); `gear.pitch_angle` swapped keeps its 0.1667 reading. Dry run: Z and B at (c) on the S6 fixture.

**FIX 4. Rail, carriage and ear placement.** (a) Rail z_max reaches only park + one half carriage; at the S6-6 stop contact the carriage runs 24.16 off the rail end. Set rail z_max `jackscrew.top_guide_z - jackscrew.guide_allowance - ring.nut_housing_height / 2 + guide.carriage_length / 2` (rail top 1861.20 z_A, 1921.20 z_S; DERIVED) in S1, S2, S6 (8 rows, keys added). (b) The ear as placed overlaps rail a by 35.12 mm² and carriage a by 521.62 mm² in plan (MEASURED, plan_pairs.py; red under fixed_g10 ear|rail G 10 and carriage|ear C). Place each ear member-local on the carriage mounting face: new DERIVED keys `ring.ear_face_offset` = profile.width / 2 + guide.carriage_height = 58.0, `ring.ear_r_along_in` = sqrt(r_base² - (offset + 2 ear_half_width)²) = 212.47, `ring.ear_r_along_out` = frame_upper.radius + guide.carriage_width / 2 = 291.0; `place: {r_in: 'sqrt(AC² + EC²) - HL', r_out: 'sqrt(AC² + EC²) + HL', theta: 'jackscrew.angle[k] + atand(EC / AC)', half_width: ring.ear_half_width, footprint: radial, rot: '-atand(EC / AC)'}` with EC = ear_face_offset + ear_half_width, AC = (r_along_in + r_along_out) / 2, HL = (r_along_out - r_along_in) / 2 (full text in apply_fixes.py). Result (MEASURED): ear|carriage 0.00 (C), ear|rail 13.00, ear|member 28.00, ear|anchor and guide arms 28.00, ear|carriage b 0.00. `ring.ear_r_out` and `ring.ear_theta_offset` go NO ROLE. The ear on member b then spans theta 41.3 to 52.5 (inner corner at r 230 at 52.5), inside the theta 45 sector edge: the Designer sets rail b on the clockwise face (mirror, ear at theta 7.5 to 18.7) or accepts the strike; the ear needs a vertical flange for the carriage bolt pattern (shape). (c) S1 / S2 carriage rows declare rail N and frame_upper G 0 and also inherit `fixed_g10` (rail G 10, frame_upper G 10): two classes per pair. The drawn carriage starts on the member face (distance 0.00, MEASURED). Drop `fixed_g10` for the carriage's own rail and member, draw the carriage body from the H1 offset (new `guide.carriage_h1` 4.3, HGH15CA class, ASSUMED; centre offset profile.width / 2 + (H1 + carriage_height) / 2 = 46.15, half 11.85), carriage|frame_upper G g_min 4.3. Dry run (a), (b) done (K2, X1, SYM pass); (c) needs the overlay key and K7 at (d).

**FIX 5. Outer barrel end in the cap socket.** drill_tube ends at drill_top (tip + 800, the socket mouth); the S6-5 face link is at the socket floor (tip + 810) and the socket wall sits 0.10 radial off the barrel (76.30 against 76.20), so drill_tube|back_cap can be neither C nor the named face. drill_tube is X1-shared, so add an S6-only row `barrel_socket_end` (z drill_top to tip + drill.barrel_socket_floor_above_tip, section tube_id / 2 to tube_od / 2, one_body with drill_tube, face on back_cap at the floor) and route stall_down through it; route the torque and weight links back_cap|drill_tube through it too (the six dowels at tip + 805 cross the barrel end). Same row: drill_tube shape says steel hatch, row says aluminium; back_cap shape says bore D141, its section piece uses `drill.inner_barrel_od / 2` 69.85. Dry run (done for the row and the stall_down links): K2 585 keys, X1, SYM pass, `chain_spec_issues` empty.

**FIX 6. Race grooves drawn.** v_insert and arc_insert are plain rectangles; the in-plane ball circle enters them by segment heights 4.87 (V) and 3.92 (arc), so race|v_insert and race|arc_insert C (rolling) fail on overlap. Draw the V groove (apex (151, z_F 4.50), flanks to (143.50, 12.00) and (158.50, 12.00)) and the arc groove (centre (151, z_F 13.43), R 6.40, open on the underside z_F 15.91); the ball then touches the V flanks at (146.51, 8.99) and (155.49, 8.99) and the arc at its crown z_F 19.83 (DERIVED). Harness item (polygon or notch section piece). Dry run: K7 on the S6 fixture at (d).

**FIX 7. Stabilizer ring against its rollers and struts.** Rollers (r 76.2 to 108.2, z tip + 81.5 to 95.5) sit inside the ring material (r 100 to 140, tip + 78.5 to 98.5): 8.2 radial, declared N, drawn as overlap in the theta 270 section. Strut bottom nodes at r 125 sit on the roller azimuths; the strut edge at the node reaches r 103.8, over the roller bracket and stud nut (plan overlap 38.73 mm² with each roller footprint, MEASURED). Designer value: `stabilizer.ring_id` >= 220.4 (r 76.2 + 32 + 2) with the rollers on brackets hung from the ring, or a drawn pocket per roller (the theta 270 section cuts it); bottom nodes clear of the brackets by radius or azimuth. Dry run: evaluate and K7 at the chosen values.

**FIX 8. S6-8 model values.** Replace the `models` values with the rule's own quantity, worst cut station, both terms, Designer model (fixed foot, tied tops guided in rotation, free in translation): `designer_tied_columns` 1.117 (L 1923.5) / 1.208 (L 2039.25), of which delta_rot 0.235 / 0.254 (10 N m on three carriages at r 277.51, 12.01 N each, scaled 205 / 277.51); member-top values 1.395 / 1.663 reported for the frame sway item; G5 at the worst cut station 0.223 / 0.242 (paired 30-6060), 0.132 / 0.143 (I 2.2e6), 0.213 / 0.230 (steel tube) (DERIVED; carriage and rail compliance not counted). `loftsman_tied_tops` stays reported only (the tie triangle is not braced to ground). Dry run: stub rerun, S6-8 red as STUB_EXPECT states.

**FIX 9. S6-10 tally and the A8 premise.** A profile-rail carriage resists rx and ry as well as two translations. Ring entry for the carriages: dof [x, y, rz, "rx (weak)", "ry (weak)"], note: share of the tilt couple 0.6 percent at capture_end, 9.2 percent at the worst cut station on 30-6060, up to 34.6 percent on a G5 steel tube (DERIVED, section 1). The `load_cases.lateral.couple_per_screw` comment ("carriages take no moment") cites that share as its premise; the premise becomes the S6-10 entry, with its Z and B under rule (h). Dry run: stub rerun.

**FIX 10. `liftload.core_mass_capture` status.** 10.4 is DERIVED with no expr. `core.density` 2400 gives 9.42 kg for D100 x 500 (DERIVED); 10.4 implies 2648 (rock, Quinn register). Set status ASSUMED, source naming both; 10.4 governs the capture-lift case. Dry run: K2.

**FIX 11. Stale coordinates in shape strings.** Old geometry in text read by the visual gate: pinion "r 95.2 to 125 ... hub to r 140" (s2 x3, s6 x2), NEMA 23 "r 142 to 218" (s2 x3, s6 x2), pinion axis "r 95.22 ... r 218" (s1 x2, s2 x3, s3, s6), bracket arms "r 181 ... r 244" (s1 x4, s3 x2, s6), screw_c "265 to 288 ... 300 ... 1120 ... 1135 ... 1165" (s3, s6), anchor block "265 to 288 ... 295" (s3), frame_upper_c "z_A 0 to 1225" (s3, s6), guide arm "1135 to 1165" (s3, s6). New values: pinion toe 137.72, heel tip 167.17, hub to 177.33; NEMA 23 r 257.83 to 333.83; axis r 137.72 to 333.83; arms r 226 to 244; screw 975.5 / 998.5 / 1010.5 / 1830.5 / 1845.5 / 1875.5 z_A; anchor block 975.5 to 998.5, cover to 1005.5; member c z_A 0 to 1935.5. No dry run (text).

**FIX 12. Descent pad and arm (S1, S2).** Pad at theta 168, 60 wide: plan gap to nut housing a 8.75 (MEASURED) at overlapping z, against G 10. Keeping theta 168 (C3), the pad half width must be <= 28.71: width 56 gives 10.71 (new overlay key `frame_upper.stop_pad_width`; params `stop.pad_width` 60 belongs to the column-face pads). The arm strip from the member a inner face to the pad overlaps anchor_a 771.12, bracket_anchor_a 657.87 and screw_a 38.25 mm² (MEASURED; its centreline passes 1.57 from the screw axis). A route from the inner-face counter-clockwise corner (r 245.8, theta 157.0) to the pad passes 47.3 from screw a: half width <= 12.3 keeps G 10 to housing a; anchor-block corner 5.6 clear (DERIVED). Designer route. Dry run: S1 evaluate and plan pairs.

## 4 Notes for the Designer and Sean (no FIX)

1. The top-tie triangle has an inscribed opening of r 107 (chord inner face, 274 cos 60 - 30), smaller than the cap (r 118) and the bevels (r 168.6). The drill cannot leave upward through the tie. The V10 operator row (install or remove the drill) needs a stated route: removable chord, or downward / sideways.
2. Engineer items 3 and 5 stand on my numbers: G5 enters on a fail of the Designer model; the stop overtravel 24.16 exceeds the 10 tie clearance (tie underside >= 2015.41 z_A, frame top 2135.41 z_S, or the stop engages within 0).
3. Two-screw static_lateral 755.34 adds M / r (412.93) to W / 2; the two-screw couple rule is not stated anywhere in s3_spec. Systems Engineer to state it.

## Gameplan lines to change

1. Detail 1.3, Load cases, Static line, line 315. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 10.
Old:
```
- Static: W down, W = ring + drill + gear + three NEMA 23 + nuts + drill-to-ring bearing + three pinions + gear hub + two guide bushings with housings + the drill top-end block (drill.top_block_mass, moving; Loftsman 1.3 (e) LF1.3-2, Designer 1.3 (h) r2 pick 7) (overlay masses, ASSUMED until Q2, DN23-d and batch 2 B2-6 are answered; 24.25 kg at the 1.3 (a) values, Designer 1.3 (a) Correction 1; 26.25 kg with the block from S3 r3: WOB max 1287.05 N, S3-2 least margin 3.97 unchanged).
```
New:
```
- Static: W down, W = drill (35.16 kg steel PSRU) + lobed ring + three support boxes + three NEMA 23 + three NEMA 17 + six pinions + nuts + three rail carriages + six stub shafts + twelve bronze bushings + six jaw couplings + stabilizer ring + hexapod hanger (17.49 kg on the drawn drop 742, Design Note 37 B3) (S3 r10 load_cases.W_kg; 69.59 kg, 50.10 kg without stabilizer and hanger; overlay masses ASSUMED; Loftsman 1.5 (a) 2.1 term list, 1.5 (b) sign-off FIX 1).
```

2. Detail 1.3, paragraph after the load cases, line 319. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 12.
Old:
```
Every lifting case (static, capture lift, retract, stall up at the top of travel) puts the screw below the nut in compression; S3-2 covers them. With the overlay T8x8 the cut case cannot be driven: the largest WOB at holding torque is F_stall + W = 874 N (Designer 1.3 (a) Correction 6).
```
New:
```
Every lifting case (static, capture lift, retract, static lateral, stall up) puts the screw below the nut in compression (flag s3_2, S3-2); the stall-down fault puts it in tension (flag s3_1, S3-1); a case with neither flag fails the S3-1 case-flag lint (Design Note 37 A4). On the 1.5 (b) overlay (W 69.59 kg, T 0.6 N m) S3-2 reads static 5.99, capture 5.21, retract 4.16, static_lateral 2.71, stall_up 2.98 against SF 3 (DERIVED; two reds returned for a ruling; stall_up clears SF 3 at T_hold <= 0.596 N m; the rail carriages take 0.6 to 9.2 percent of the tilt couple on 30-6060 columns, Loftsman 1.5 (b) sign-off).
```

3. Echo Site Registry, moving mass row, line 896. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 18.
Old:
```
| Moving mass **W 26.25 kg** (257.51 N; per screw 85.84) with the drill top-end block (24.25 kg without it, Designer 1.3 (a)) | overlay ring, drill, drill.top_block_mass, gear, pinion, bearing, jackscrew nut, guide bushing masses | ASSUMED; S3 r7 load table and loads() (Loftsman LF1.3-2, Designer r2 pick 7) |
```
New:
```
| Moving mass **W 69.59 kg** (682.64 N; per screw 227.55) with the 17.49 kg hexapod hanger (drop 742, ring underside to the stabilizer top) and the 2.0 kg stabilizer ring (50.10 kg without them; drill 35.16 kg steel PSRU) | S3 r10 load_cases.W_kg (overlay drill, ring, supportbox, pinion, motors, nuts, carriages, stub shafts, bushings, couplings, stabilizer, hanger) | ASSUMED / DERIVED; Design Note 37 A2, B3; Loftsman 1.5 (a) 2.1, 1.5 (b) sign-off FIX 1 |
```

4. Echo Site Registry, WOB row, line 897. Supersedes research/sean/cr_scratch/step1.5_engineer_spec.md item 19.
Old:
```
| Largest WOB at holding torque **F_stall + W**: 874 N at T8x8 (superseded); **1104.16 to 1287.05 N** at Tr12x3 (mu 0.20 to 0.15, W 26.25 kg); F_stall 846.64 to 1029.54 N total | overlay liftmotor.holding_torque, jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r7 reported wob_max, f_stall; kept-part force for N5 (B2-7) |
```
New:
```
| Stall-down force at holding torque **3 F_stall + W**: **1811.50 to 2055.35 N** at Tr12x3, T 0.6 N m (mu 0.20 to 0.15, W 69.59 kg); F_stall 1128.86 to 1372.72 N total (846.64 to 1029.54 at T 0.45; Quinn's 933 N is eta 0.33 at T 0.45, 1244.07 at T 0.6); iris mesh and race 1466.58 to 1710.43 N | overlay liftmotor.holding_torque (Design Note 37 C2), jackscrew.lead, jackscrew.thread_mu | DERIVED; S3 r10 reported wob_max, f_stall, kept_axial; open: C2 against A9 (1.5 (b) correction 1) |
```

5. Detail 1.5, Reported line, line 375, hanger fragment. Amends research/sean/cr_scratch/step1.5_engineer_spec.md item 8 New; apply after it.
Old:
```
hanger stiffness struts only 25.4 and Loftsman 13.0 N/µm against 22.5
```
New:
```
hanger stiffness on the drawn stand-in, struts only 26.4 and six-DOF 26.3 N/µm, with the Loftsman 1.5 (a) geometry 13.0, against 22.5
```

6. Detail 1.5, check row S6-8. Amends research/sean/cr_scratch/step1.5_engineer_spec.md item 7 New, S6-8 row; apply after it.
Old:
```
both models reported (Loftsman tied tops 0.112 / 0.169; Designer tied columns 1.10, governing)
```
New:
```
both models reported (Loftsman tied tops 0.112 / 0.169; Designer tied columns at the worst cut station with the torque term 1.117 at L 1923.5, 1.208 at L 2039.25, governing; G5 0.132 to 0.242, Loftsman 1.5 (b) sign-off FIX 8)
```

7. Detail 1.5, check row S6-2. Amends research/sean/cr_scratch/step1.5_engineer_spec.md item 4 New; apply after it.
Old:
```
| Fixture from the spec | Pitch angles swapped (tan 0.1667); iris bevel drawn teeth down |
```
New:
```
| Fixture from the spec | Pitch angles swapped (tan 0.1667); iris bevel drawn teeth down; gear toe corner moved 1 mm (apex miss 5.68); apex compared three ways: gear tip line through the drawn corners, gear pitch line at gear.pitch_angle, pinion pitch line from the pinion axis (Loftsman 1.5 (b) sign-off FIX 3) |
```
