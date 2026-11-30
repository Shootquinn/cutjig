# Step 1.5 (d) Designer inputs to S6 r2 (spawn A, P6i-des)

Source: research/sean/cr_scratch/step1.5_engineer_draw_r1.md (P6), docs/sketches/s6_spec.yaml, docs/sketches/s6_ring_gear.py, docs/sketches/wip/s6_ring_gear_r1.png, research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.py. Dry runs: D:\Unleashed Robotics\_scratch\cutjig\open15\p6ides\dry.py (stack at capture_end, live overlay) and dry2.py (hand geometry). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp. No live file edited.

## Corrections to the brief

1. **TP1.5c-9 (f) as signed puts every tick inside the mating member.** In section the pinion tip line lies inside the bevel polygon (mesh overlap 6.5 at r 153.5, DERIVED). An outward tick of 7.7 from either member ends in the other's hatch. The rule below draws bevel ticks on the -u half only, where no mate is in the plane. Pinion ticks go to count 0. This amends my 1.5 (a) item 3 and needs a Topologist co-sign on (f).
2. **The race is drawn twice.** The `kind: sphere` branch of draw_section_row draws two circles under `race`, and draw_subs draws the same two under `race:balls` (s6_ring_gear.py l.158-162, l.209-213). TP1.5c-9 (g) says the race row draws no body piece.
3. **The figure carries two hatch legends that disagree.** The script note gives aluminium //, steel \\, bronze OO. The spec figure_note gives aluminium ||, steel ++, bronze xx, brass //. The second is stale.
4. **frame_upper_c is stale against Design Note 37.** It is drawn as a solid 30-6060 bar with extrusion hatch, z_A 0 to 1935.5. The columns are steel tube 60 x 60 x 4 to the box ring underside, 1987.40 z_A, the same value RPT reports. The same 30-6060 text is in the S1 spec (shape l.896, l.912; label l.920 "screw frame 30-6060 r") and in the S2 spec (l.390, l.405, l.412, l.421).
5. **anchor_c and liftmotor_c are in the plane, inside the section_full crop, and not drawn.** Their z_S ranges are 1035.5 to 1065.5 and 951.5 to 999.5; the crop runs 214.84 to 1273.34 (MEASURED, dry.py). Screw c ends in nothing.
6. **callout_hanger leads to hanger_90_30, a strut in front of the plane that is not drawn.**

## 1 Values and rules per item

Tags: MEASURED (dry.py / dry2.py or Quinn's file), DERIVED (hand arithmetic), ASSUMED (new working value).

**1.1 Pinion hub (Topologist R1).**
- Value: new key `pinion.hub_d` 30, ASSUMED. Source: Quinn back_cap_section.py `pinion()`, hub piece R(168.83, 177.33, zc - 15, zc + 15) (MEASURED).
- Value: `vertices.hub_to` becomes the expression `pinion.bushing_r[0] - pinion.bushing_length / 2 - pinion.bushing_flange_thickness` (177.33). The place `r_out` of pinion_c and iris_pinion_c uses the same expression, replacing `pinion.r_heel + pinion.hub_length` (177.332).
- Value: `pinion.hub_length` becomes DERIVED (hub_to - r_heel = 8.498).
- Shape text for both rows: "true half-section above and below the D12 bore: toe face r 137.72, toothed flank to the heel tip (167.17), back face r 168.83, hub D30 to r 177.33 on the inner bushing flange".
- Premise: the hub half-height must be at least `pinion.bushing_flange_d / 2`, so that the thrust face covers the flange. The check is 15 >= 11, with its own Z and B: B sets `hub_d` to 20.
- Dry run:
  - The hub face at r 177.33 meets the inner bushing flange face at r 177.33. Distance 0.000.
  - Contact overlap in z is 5.00 per side (axis ±6 to ±11). Drill pinion z_S 1147.34 to 1152.34 and 1130.34 to 1135.34 (DERIVED from the pinion_c z 1108.345 to 1174.335 MEASURED).
  - K7 drill_bush_in_c|pinion_c and iris_bush_in_c|iris_pinion_c go from F 8.498 to C 0.
  - K8 projected_x goes from an error of 4.25 to 0.001.
- Engineer applies:
  - pinion_uz reads hub_h and bore_h (1.2).
  - The K5 TP1.5c-9 (e) admission compares against the new pieces.
  - The inset hub half-width becomes `pinion.hub_d / 2` (15) in place of w/2 (16.50).
  - The scope covers every pinion outline drawn: S1 r11, S2 r12 inset and plan, and S3 r10 iris_pinion_c (shared helper).

**1.2 Bores (pinions, couplings).**
- Pinions: one D12 bore (`pinion.stub_shaft_d`) through, r 137.72 to 177.33. Each pinion is two cut pieces, the upper and lower half from h ±6 outward.
  - Upper half (r, h about the axis): (137.72, 6), (137.72, 27.18), (167.17, 32.995), (168.83, 32.995), (168.83, 15), (177.33, 15), (177.33, 6). The lower half mirrors it.
  - The stub stays unsectioned and is drawn as an outline in the bore.
  - Dry run: pinion|stub C fastened, with contact along h ±6 over 39.61 and overlap 0 (DERIVED).
- Couplings: section_class becomes cut, hatch aluminium. Three pieces about the pinion axis:
  - hub 1, r 220.83 to 230.83, h ±(6 to 12.5): D12 bore for the stub;
  - spider band, r 230.83 to 236.83, h -12.5 to 12.5 (elastomer, drawn with the hub hatch);
  - hub 2, r 236.83 to 250.83, h ±(4 to 12.5): D8 bore for the NEMA 23 shaft. The iris coupling uses h ±(2.5 to 12.5) for the D5 shaft.
- Dry run:
  - The stub ends at 230.83 and both motor shafts start at 236.83 (257.83 - 21). Each shaft end meets the spider band face, with 0 overlap.
  - Coupling to the outer plate is 2.00 and to the motor plate 1.00. Neither is adjacent under the hatch gap 0.5, so the base // is used.
- Engineer applies:
  - The section rows get `section_u` pieces.
  - The spec convention `unsectioned` drops "couplings".
  - The legend follows (1.12).

**1.3 Arc-insert pocket.**
- The iris_bevel rim piece [137, 168.32, z_F 15.91 to 27.91] splits into three pieces:
  - [gear.iris_rim_r_in, race.arc_insert_r_in, underside, rim top];
  - [race.arc_insert_r_in, race.arc_insert_r_out, tip + race.arc_insert_top_above_tip, rim top];
  - [race.arc_insert_r_out, gear.heel_tip_r, underside, rim top].
- This is the same form as the flange V pocket.
- Dry run:
  - The insert faces r 143, r 159 and z_F 22.83 meet the pocket walls at 0, so arc_insert|iris_bevel is C one_body with no overlap.
  - The wall over the pocket is 5.08 (DERIVED).
- v_insert|arc_insert: declare G, g_min 3, measured on the convex hulls of both groove pieces (Topologist N1). The hull distance is a lower bound of the true distance.
  - Z: 3.91 (z_F 15.91 - 12.00, DERIVED).
  - B: arc_insert 1 lower, 2.91.

**1.4 Stabilizer roller pockets in plan.**
- The inset stabilizer_ring is one PathPatch (gid stabilizer_ring) with two loops:
  - outer: circle r 165;
  - inner: bore arc r 100 broken at each `stabilizer.roller_angle` by a straight slot of half-width 18 (`pocket_half_width`) to r 112 (`pocket_r_out`). The slot walls are parallel to the radial.
- K7 roller|stabilizer_ring G 3 is measured exactly: point-to-segment distance from the roller centre to the inner loop, minus 16.
- Dry run (dry2.py, DERIVED):
  - mouth corner r 98.367, t ±18: **3.03** (least);
  - back wall 3.80.
- The spec source text "3.80" becomes "least 3.03 at the slot mouth, 3.80 at the back wall".

**1.5 Hanger node blocks.**
- Three new rows, node_block_30, node_block_150 and node_block_270 (by `stabilizer.roller_angle`):
  - steel;
  - radial r 120 to 160, tangential ±15, z tip + 98.5 to 118.5;
  - new keys `hanger.node_block_radial` 40 and `hanger.node_block_width` 30 (ASSUMED);
  - mass unchanged: 3 x 0.188 = 0.565 kg, inside `stabilizer.mass` 0.57.
- Pairs:
  - block|stabilizer_ring: C fastened (face, block bottom on the ring top);
  - block|the two struts meeting there: C fastened. Block 30 takes 90_30 and 330_30; 150 takes 90_150 and 210_150; 270 takes 210_270 and 330_270;
  - block|roller carrier at the same theta: G g_min 5;
  - stabilizer_ring|hanger_*: C becomes N.
- Top nodes:
  - hanger|ring C becomes hanger|ring_lobe at the top theta: C fastened. Lobe c takes the 90 struts, lobe a the 210 struts, lobe b the 330 struts.
  - hanger|ring becomes N. The top node r 235 lies in the lobe r 230 to 262, not in the plate to r_base 230.
- Dry run (DERIVED):
  - block to carrier: 8.00;
  - block to ring OD: 5.00;
  - block top 363.34 z_S = strut bottom;
  - block 150 corners: x -146.06 to -96.42, u 47.01 to 92.99.
- Engineer applies:
  - Axes: node_block_270 in section_full (in plane, cut, section_u [-160, -120]) and the inset. node_block_150 in section_full beyond (1.6 premise) and the inset. node_block_30 in the inset only (in front of the plane).
  - The chains `lateral` and `weight.stabilizer_weight` gain the block link.
  - S6-11 reads "bottom nodes on the node-block top".
  - The not_drawn entry drops "node blocks".

**1.6 Stand-in struts crossing the plane (K8 conventions 3, 4; Topologist NOTE N2).**
- Adopt N2. In section_full each drawn strut is a four-vertex band:
  - end edges horizontal at the node z;
  - half-width `hanger.strut_od / 2` across the projected centreline. The horizontal half-width is (strut_od / 2) / cos(phi), where phi is the projected angle from vertical.
  - The checks_s6 strut reader takes the end-edge midpoints.
  - K5SI admits one such Polygon per Axes in place of one Line2D. Its Z and B are re-planted.
- Half-space rule: a strut is drawn when both ends have x ≤ 0 + 0.01 (n = +X toward the viewer). Otherwise it is omitted as being in front.
  - A drawn strut, and node_block_150, carries `beyond_depth: full`. That exempts it from the one-profile-width band, with this premise as its own Z and B. B moves one end to x +1.
- Hidden rule: a beyond row is dashed where |u| < R and x < -sqrt(R^2 - u^2), for every uncut far half of an axis-Z round row drawn in that Axes (outer barrel R 76.2). This is the clause (6c) class (Design Note 35 R4).
  - Z: 210_150 dashed over u -76.06 to 70.00.
  - B: the renderer without the far-half occluder draws 210_150 solid across the barrel.
- Dry run (dry2.py, DERIVED):

| Strut | Ends x | u range | State | Horizontal half-width | Hidden behind barrel |
|---|---|---|---|---|---|
| 90_150 | 0.00, -121.24 | 235.00 to 70.00 | drawn | 21.75 | u 70.00 to 76.11 |
| 210_150 | -203.52, -121.24 | -117.50 to 70.00 | drawn | 21.90 | u -76.06 to 70.00 (x -151.96 at u 0) |
| 210_270 | -203.52, 0.00 | -117.50 to -140.00 | drawn | 21.21 | none |
| 90_30, 330_270, 330_30 | max x 121.24 / 203.52 / 203.52 | – | omitted (front) | – | – |

- The 210_270 band at the block (u -161.21 to -118.79) overhangs the 40 block by 1.21 a side: 2 px, stand-in only.
- callout_hanger gets `leaders_to: [hanger_90_150, hanger_210_270]`.

**1.7 TP1.5c-9 (f) ticks.**
- drill_bevel and iris_bevel:
  - 3 ticks each, on the -u half only (theta 270 side, no mating member in the plane);
  - feet at 0.25, 0.5 and 0.75 of the tooth-face edge from the toe corner to the heel corner;
  - direction the outward face normal: drill (-0.1530, -0.9882), iris (-0.1530, +0.9882) at -u;
  - length 2.2 `gear.module` = 7.7;
  - `section` Axes only.
- Spec: `ticks: {count: 3, side: -u, axes: [section], ...}`. pinion_c and iris_pinion_c ticks are count 0, and `ticks` is removed from their sub_artists.
- Premise added to K8 ticks_normal: every foot has u < 0.
  - Z: the faithful ticks.
  - B: one tick mirrored to +u.
- Dry run (z_F, mirrored to -u):
  - drill feet (-146.08, -9.35), (-153.50, -8.21), (-160.91, -7.06), ends z_F -16.96 to -14.67;
  - iris feet (-146.08, 37.26), (-153.50, 36.11), (-160.91, 34.97), ends z_F 44.87 to 42.58;
  - no row drawn at u -147 to -162 over those z: the cap OD is r 118 and the iris flange OD r 126;
  - 7.7 mm = 17.0 px at 2.207 px/mm in `section` (MEASURED from the r1 PNG axis ticks; ≥ 12).

**1.8 TP1.5c-9 (g) race balls.**
- The race row draws no body piece. Delete the `kind: sphere` body branch (Correction 2). Only `race:balls` is drawn.
- Dry run (DERIVED):
  - ball centre (±151, z_F 13.48), radius 6.35;
  - distance from the centre to each 45 deg V flank through (151, z_F 4.5): 8.98 / sqrt 2 = 6.35;
  - arc crown z_F 13.43 + 6.40 = 19.83 = ball top.

**1.9 NOTE 2 (guide_c on guide_block_od).**
- guide_c: `place.half_width` and both `section_u` outer bounds read `jackscrew.guide_block_od / 2`. Drop `jackscrew.nut_flange_od` from its keys.
- bracket_guide_c: `place.r_in` reads `jackscrew.guide_block_od / 2` and its keys list follows.
- Dry run: both values 42 (MEASURED, overlay), so nothing drawn changes. --stale is not affected, since S6 is not accepted.

**1.10 In-band rows drawn in no section Axes (K8).**
- anchor_c and liftmotor_c: one new not_drawn entry, "anchor block c and lift motor c (S3)", omit deferred, owner "S3 r10 section A-A".
- tie_post_c and top_tie_plate: one entry, "box tie ring and tie post c, above Axes 2 (S1; plan inset)", omit deferred. Their z_S starts at 1995.5 and 2047.4, above the crop top 1273.34 (MEASURED).
- roller_carrier_a stays in the rollers entry, with omit changed to deferred, owner inset_plan. Its x range is -112.99 to -55.01 (MEASURED), so it is in the band.
- Premise for K8: the owner named lists the row.
  - Z: the five rows.
  - B: one row removed from its entry.

**1.11 S6 figure note (spec figure_note, exact text).**
```
Not drawn: pinion sets a and b (plan inset); 72 race balls and 10 flange bolts off the plane; support-box side plates and foot bolts; PSRU internals (Quinn 12.1 back_cap_section.png); iris, spider and spider-to-inner-barrel joint (other developer, Quinn note 7); screw a, b sets and members a, b (plan inset); nut shoulder screws, guide bearing and hold callout (S3); rails, carriages, ring ears and box tie ring (plan inset); box tie ring and tie post c above Axes 2 (S1); ear flexures; anchor block c and lift motor c (S3); rollers and roller carriers a, b (plan inset); eccentric studs a, b and carrier shoulder screws; hanger struts in front of the plane (plan inset); hanger clevis tabs and pins (designed hanger); base parts (S3, S4). Hanger: six-strut stand-in (The Designer); struts behind the plane drawn as tube outlines, dashed where hidden.
```
- Rule: one head per not_drawn entry, in entry order. The new entry "hanger struts in front of the plane" lists hanger_90_30, hanger_330_270 and hanger_330_30 (omit front).

**1.12 Hatch legend (one legend, replaces the script note line and the figure_note "Hatch:" tail).**
```
Hatch, cut parts by material: aluminium //, steel \\, brass .., bronze OO, PTFE oo, extrusion xx; second of two touching cut parts of one material: aluminium ||, steel ++, PTFE --, extrusion **. Outline over the hatch, unsectioned: stub and motor shafts, rod, screw, bolts, pins, stud, race balls. Grey fill: motor bodies. Dashed: pitch lines, hidden edges, parts behind the plane where hidden.
```
- Rule: the Engineer generates the legend from the table cut_hatch draws with, listing only materials with a piece inside the saved view limits. The premise is that each legend pattern equals the pattern on every drawn piece of that material.
  - Z: r2 as drawn.
  - B: the legend with bronze xx.
- Motor bodies: grey fill, no hatch. The r1 PNG shows hatch over the grey on both NEMA bodies.
- Motor shafts: outline. r1 fills them dark, which reads as a cut part.

## 2 Engineer's P6 spec edits

| Edit | Ruling |
|---|---|
| S1 drill_flange and back_cap section pieces from S6 | SIGNED |
| S1 drill_tube\|back_cap C to G 0 | SIGNED (the barrel end is in the socket; S1 draws no socket row) |
| S1, S2 column texts | AMEND: shape and label "30-6060" on the screw frame members become "steel tube 60 x 60 x 4" (S1 l.896, l.912, l.920; S2 l.390, l.405, l.412, l.421). Base-frame rails stay 30-6060 |
| S6 race kind sphere | SIGNED with 1.8 (body branch removed) |
| S6 iris_flange z_min to the hub bottom | SIGNED (Quinn hub r 4 to 15 down to z_F 15.91) |
| S6 flange and cap aft-wall pieces split | SIGNED |
| S6 hatch_variant back_cap, iris_flange, support_box_c | SIGNED |
| S6 hatch_variant bracket_guide_c | AMEND: re-run adjacency after frame_upper_c below; drop the entry if it is no longer adjacent to an extrusion cut |
| S6 hatch_alt bronze OO, brass alternate dropped | SIGNED. OO is the one free family. The bushing walls are 2 and 1.5 thick (4.4 and 3.3 px), so the pattern does not resolve, and the bushings need the label in section 3 |
| S6 inset N declarations | SIGNED |
| S6 frame_upper_c | AMEND: steel tube 60 x 60 x 4 cut at its centre. Hatch steel; section_u walls u -304 to -300 and -248 to -244; the far inner face is an outline; z_max `frame_upper.top_tie_z` (1987.40, MEASURED in the overlay) |

## 3 s6_ring_gear_r1.png: what a reader cannot read

1. **No label on any drive part in the close-up.** The drill pinion, iris pinion, NEMA 23, NEMA 17, support box, bushings and couplings carry no text. The two grey boxes cannot be told apart. Labels to add (key, fmt):
   - pinion_c "drill pinion 16 T, axis above ring top" `pinion.axis_above_ring_top` .1f;
   - iris_pinion_c "iris pinion 16 T, axis above ring top" `pinion.iris_axis_above_ring_top` .1f;
   - motor23_c "NEMA 23 (drill), frame" `pinion.motor_body` .1f;
   - motor17_c "NEMA 17 (iris), frame" `pinion.iris_motor_body` .1f;
   - support_box_c "support box on lobe c, top above ring top" `supportbox.top_above_ring_top` .2f;
   - drill_bush_in_c "bronze bushings D12 / D16 x" `pinion.bushing_length` .0f;
   - drill_coupling_c "jaw couplings D25 x" `pinion.coupling_length` .0f.
2. **Six grey leaders run diagonally across the support box, shafts and motors** to targets at u 100 to 150. The drive cannot be read through them (K4 placer, Software Engineer).
3. The "outer barrel OD 152.4" leader ends in white space below the close-up.
4. The pinions are solid with the stub drawn through them, and they have no hub (1.1, 1.2).
5. There are no tooth ticks, so teeth-down against teeth-up shows only in label text (1.7).
6. The two hatch legends contradict each other (Correction 3). The motor bodies are hatched over the grey fill (1.12).
7. **Layout.**
   - The close-up, the subject of S6, takes about 43 percent of the figure width and 17 percent of its height, at 2.2 px/mm.
   - A band of white about 0.25 of the figure height lies between it and section_full.
   - The note block runs as about 950 px lines to the right.
   - Layout value for FIGURE_LAYOUTS["s6"]: the section Axes spans the full width less the label columns, the notes go in a band under it, and section_full and the inset share the lower band. The px/mm figure is then re-measured for 1.7.
8. **section_full.**
   - Member c reads as a solid extrusion bar (Correction 4).
   - The struts are single lines crossing the barrel bore, with their bottoms 20 above the stabilizer in air (1.5, 1.6).
   - Screw c ends in nothing (Correction 5).
9. **Callout stubs.** callout_hanger and callout_cutter_joint each draw a short horizontal Line2D that joins neither the text nor the part. The two floating segments at z_S about 725 and about 281 read as nothing. Rule: a callout row draws no Line2D of its own; the placer leader runs from the text to each leaders_to row's edge.
10. **Callout text.**
    - "Iris and spider-to-inner-barrel joint: other developer (Quinn note" is clipped at the inset edge.
    - "hanger stand-in: struts-only stiffness N/um 28.7" puts the unit before the value. Fix: text "hanger stand-in (six struts): struts-only stiffness", fmt .2f, suffix "N/um against 22.5".
    - "cutter-to-outer-barrel joint: owner open (Quinn asked) 70" prints the head length as if it were the joint. Fix: no key.
    - "stall-down reaction 3 F_stall + W N up" prints no number. Fix: print 1928.02 N at mu 0.15 from the S3 load function that computes it.
11. **Plan inset.**
    - The only label is the box tie ring.
    - The cutting plane C-C is not marked. Add the plane line x = 0 with view arrows toward -X, lettered C-C.
    - The struts are solid where they pass under the ring and the box ring.
    - The stabilizer ring is a plain circle with no pockets (1.4).
    - There are no node blocks (1.5).
12. The race balls are drawn twice (Correction 2). This is invisible at this scale, but every ball check reads two artists.

## Gameplan lines to change

1. Detail 1.5. Insert after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400), and after step1.5_engineer_draw_r1.md item 1 once that item is applied.
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Designer inputs (research/sean/cr_scratch/step1.5_designer_draw_r1_inputs.md): pinion hub D30 to r 177.33 (new key pinion.hub_d 30, Quinn back_cap_section.py) with a D12 bore, K7 thrust faces C 0; couplings cut with D12 / D8 / D5 bores; iris-bevel rim split at the arc-insert pocket, v_insert|arc_insert G 3 on hulls (3.91); stabilizer pockets in plan, least 3.03; node blocks 40 x 30 x 20 at r 140 as three rows, top nodes on the lobes; struts behind the plane as tube bands (Topologist N2), front struts omitted, dashed behind the barrel far half; bevel ticks 3 per bevel on -u only, pinion ticks 0 (amends TP1.5c-9 (f), Topologist co-sign due); race body branch removed; guide_c on guide_block_od; figure note and one generated hatch legend; frame_upper_c and S1 / S2 column texts to steel tube 60 x 60 x 4. P6 spec edits signed except bracket_guide_c hatch_variant (re-run). Twelve reader findings on s6_ring_gear_r1.png, among them no labels on the drive parts and no C-C plane in the inset.
```
