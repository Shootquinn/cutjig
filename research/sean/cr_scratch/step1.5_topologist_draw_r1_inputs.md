# Step 1.5 (d) Topologist inputs to the S6 r1 iteration (P6i-top)

Sources: research/sean/cr_scratch/step1.5_engineer_draw_r1.md (all sections), step1.5_designer_draw_r1_inputs.md (orchestrator note: co-sign or amend its ticks and hub), gameplan detail 1.5, Design Notes 36, 37, docs/sketches/s6_spec.yaml, s6_ring_gear.py, sketch_common.py (omitted_row_issues l.7444, not_drawn_band_issues l.7661, cropped_entry_issues l.7620, hidden_entry_issues l.7508), checks_s6.py (_s6_cert, _strut_issue, _node_issue), research/quinn/cr_scratch/step12.1b_back_cap/back_cap_section.py, wip/s6_ring_gear_r1.png. Issue lists: D:\Unleashed Robotics\_scratch\cutjig\open15\p6itop\k78.log (live tree, K7 71, K8 22, MEASURED). Dry runs: ...\p6itop\dry.py, dry.log (live stack at capture_end, proposed pieces through sc.pair_measure). TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp. No live file edited.

## Corrections to the brief

1. **The K7 71 and K8 22 fall in nine families, not two.** K7: bore 2, coupling 2, hub thrust face 2, race inserts 3 (section); hanger 14 (section_full); hanger 32 and roller pocket 16 (inset, four poses). K8: converse rows 5 and the roller-carrier entry 1, not_drawn entries without a band 6, pinion projected_x 4, stand-in struts 6 (MEASURED, k78.log).
2. **`pinion.hub_length` 8.5 leaves the hub 0.002 into the bushing flange.** Hub end r_heel + 8.5 = 177.332 against the flange face 177.330; overlap area 0.020 mm2 against TOL_AREA 0.01, a K7 overlap even with the hub drawn (MEASURED, dry.log A). The thrust face holds only as a key identity.
3. **The S6 inset hub half-width is pinion.outer_diameter / 4 = 16.497; Quinn's hub is D30 (half 15).** One body of revolution about the pinion axis has one half-extent in every plane through that axis (MEASURED, dry.log A; back_cap_section.py l.334).
4. **The hanger top nodes are on the lobes.** Top node r 235 against ring r_base 230 and lobe r 230 to 262; the section_full distance 4.874 is the corner (230, ring underside) to the strut line (DERIVED). The declared partner `ring` is the wrong row.
5. **Four of the six struts lie wholly in front of the plane or past the band; the strip plan x includes the tube half-width, so every in-front strut also reads as in the band.** hanger_90_30 strip x -17.08 to 138.33, centreline 0.00 to 121.24 (MEASURED, dry.log E).

## 1 Rules and values

Each rule: premise, Z, B, every view. The Engineer shows each B red on the pre-change code or by branch deletion.

### R-SP. Section-piece sense (K7 bore 2, coupling 2, race inserts 2)

Rule: a cut row's section pieces exclude every body inside it. A bore splits the pieces at the bore line; an insert pocket splits the rim piece at the pocket walls. The body inside (unsectioned shaft or cut insert) is drawn whole. Precedent in the tree: support-box plates split at the shaft holes, drill_flange split at the V pocket and bolt holes.

| Row | Pieces | Dry run (dry.log) |
|---|---|---|
| pinion_c, iris_pinion_c | toothed piece (137.72, ±6) to (137.72, ±27.18), (167.17, ±32.995), (168.832, ±32.995), (168.832, ±6); hub piece r 168.832 to hub_to, h ±6 to ±15 | pinion\|stub d 0.000, area 0.000 (was area 373.344) |
| drill_coupling_c, iris_coupling_c | cut, Designer 1.2 pieces (bores D12 / D8 / D5, spider band) | coupling\|stub d 0, area 0; coupling\|NEMA 23 shaft d 0, area 0 (was area 120) |
| iris_bevel rim | Designer 1.3 three pieces | rim\|arc_insert d 0, area 0 (was area 110.72) |

Pieces stay convex (four or five vertices); K7 measures them as drawn. K5: the pinion section admission (TP1.5c-9 (e)) reads the vertex outline cut at |h| >= stub_shaft_d / 2 plus one hub rectangle per side on the back face. Premise: hub half-height h_hub = pinion.hub_d / 2 with bushing_flange_d / 2 <= h_hub <= 32.995 (heel half). Z: live S6 (15). B1: hub 1 off the back face. B2: hub_d 70 (35 > 32.995). B3: pieces not split (bore filled).

### R-CT. Contact types

| Pair | Class | Rule | Dry run |
|---|---|---|---|
| pinion\|stub, coupling\|stub | C fastened | shaft in a cut bore: line contact on the bore lines, d 0, area 0 | as R-SP |
| motor_shaft_c\|drill_coupling_c, motor17_shaft_c\|iris_coupling_c | N to C fastened | same relation as stub in coupling, same class (converse) | d 0, area 0 |
| drill_bush_in_c\|pinion_c, iris_bush_in_c\|iris_pinion_c | C (thrust face) | identity: vertices.hub_to and place r_out = `pinion.bushing_r[0] - pinion.bushing_length / 2 - pinion.bushing_flange_thickness`; `pinion.hub_length` DERIVED 8.498 | 177.330: d 0, area 0; with 8.5: area 0.020, fails (Correction 2) |
| arc_insert\|iris_bevel | C one_body | pocket walls | d 0, area 0 |
| v_insert\|arc_insert | G, g_min 3 | measured on the convex hulls of both groove pieces; the hull distance is a lower bound of the true distance (premise holds for any two point sets) | Z 3.91 (1189.25 - 1185.34 z_S); B arc_insert 1 lower, 2.91 |

K8 projected_x on pinion_c and iris_pinion_c closes with the hub drawn: drawn centre 157.525 against r_c 157.526 (dry.log A; tolerance 0.05).

### R-HUB. Pinion hub (R1, co-ordinated with the Designer)

Value: `pinion.hub_d` 30 (Designer 1.1, Quinn D30). Rule: one key for the hub in every view. Section half-height and inset half-width both read `pinion.hub_d / 2`; the inset `w / 2` goes. Scope: every pinion outline drawn by the shared helper (S1 r11, S2 r12, S3 r10 iris_pinion_c, S6). Z: S6 section and inset, 15 in both. B: inset hub at w / 2 (16.497) against the section 15, refused by a cross-view lint reading both. Dry run: dry.log A. **Co-signed: Designer 1.1**, with the upper bound of R-SP added.

### R-HN. Hanger nodes and the K7 multi-Axes converse (K7 hanger 46)

Rules:
1. A strut's top-node partner is the lobe at its top theta (hanger_90_* to ring_lobe_c, 210_* to ring_lobe_a, 330_* to ring_lobe_b), C fastened. hanger\|ring becomes N.
2. The bottom node sits on a node-block row. Strut\|block is C fastened; block\|stabilizer_ring is C fastened (face, block bottom on the ring top); stabilizer_ring\|hanger becomes N.
3. K7 converse: a declared C pair is judged in every Axes where both rows are drawn. At least one such Axes must exist; a C pair drawn together in no Axes is an issue. Z: hanger_210_270\|ring_lobe_a (inset only). B: a C pair between two rows that share no Axes.

Values: blocks per Designer 1.5 (r 120 to 160, ±15, 20 high). **Co-signed: Designer 1.5, amended**: node_block_150 is inset only. Block 150 x -146.06 to -96.42 lies wholly past the band (-60). node_block_270 is drawn cut in section_full and in the inset; node_block_30 is inset only. Dry run: block top 363.34 z_S = strut bottom end; top node (235, 1085.34) on the lobe c underside u 230 to 262 (Correction 4); block to carrier 8.00, to ring OD 5.00 (Designer, DERIVED).

### R-ST. Stand-in struts (K8 conventions 3, 4; converse)

Rule: for a stand_in row, conventions 3 and 4, the omitted-row converse and the not_drawn band read the centreline end depths x_top, x_bot (half-width 0). Premise: the drawn form is centred on the node-to-node centreline (STAND_IN_R1, or the N2 band). Sign classes on lo = min x, hi = max x, viewer at +X:

- front: lo >= -0.05, omitted;
- past: hi < -profile.width - 0.05, omitted;
- crossing: lo < -0.05 and hi > 0.05, drawn clipped at x = 0;
- beyond: otherwise, drawn.

Retires with the stand-in. At the designed-hanger revision the tube outline is judged, and a tube through an in-plane node draws its cut end.

| Strut | x top / bottom | Class | section_full |
|---|---|---|---|
| 90_30 | 0.00 / 121.24 | front | omit |
| 90_150 | 0.00 / -121.24 | beyond | draw |
| 210_150 | -203.52 / -121.24 | past | omit |
| 210_270 | -203.52 / 0.00 | beyond | draw |
| 330_270 | 0.00 / 203.52 | front | omit |
| 330_30 | 203.52 / 121.24 | front | omit |

Dry run: dry.log E; the six K8 strut issues close (two by the centreline depth, four by omission).

- Z: live S6.
- B1: centreline end moved to x +1, which reads crossing and is refused when drawn whole.
- B2: 210_150 drawn in section_full, past the band.
- B3: the converse fed the strip band (90_30 x -17.08) fires.

S6-7 reads the four omitted struts from the inset strips (_strut_issue, inset-only branch).

**Designer 1.6 amended.**
- N2 bands are co-signed.
- `beyond_depth: full` is not adopted, because it relaxes convention 4 for one row class. 210_150 and node_block_150 are omitted from section_full.
- The hidden run of 90_150 behind the barrel far wall (u 70.00 to 76.11, Designer) is the existing revolve-chord occluder (hidden_occluders, TP1.4-4). The Engineer shows it dashed as a Z. A solid result is a renderer finding of the TP1.4-4 class to me.
- Head of the not_drawn entry: "hanger struts in front of the plane or past the band (plan inset)", omit off_plane, rows [hanger_90_30, hanger_330_270, hanger_330_30, hanger_210_150], judged on the centreline band.

### R-CV. Converse on the multi-Axes figure (K8 rows 5 + 1)

Rules:
1. omitted_row_issues skips a row named in a not_drawn entry. That entry's own clauses judge it, once.
2. cropped k3 runs over every declared section Axes (today fig.axes[0] only).
3. A deferred entry whose owner is a sketch is judged:
   - (d1) the owner spec has the same view (section_yz, plane x = 0);
   - (d2) every named row is declared in the owner's main section Axes.
   A deferred entry with a person as owner stays listed.

Z and B per rule:
- Rule 1: Z live S6; B a named row also listed bare, fires once.
- Rule 2: Z S6 with both Axes; B section_full drawn above the crop.
- Rule 3: Z anchor_c, liftmotor_c in S3 r10; B1 owner S2 (plan view); B2 a row S3 does not draw in its section.

| Row | z_S, x (dry.log F) | Ruling | Designer 1.10 |
|---|---|---|---|
| tie_post_c, top_tie_plate | 1995.50+, above crop 1273.34 | omit: cropped, z_above `stop.height_z + drill.cap_top_above_tip + 100` (S3 l.268 precedent) | amended (deferred to cropped) |
| anchor_c, liftmotor_c | 1035.50 to 1065.50, 951.50 to 999.50, in window, cut by the plane | deferred, owner S3 r10 section A-A, judged by (d1), (d2) | co-signed with the premise |
| roller_carrier_a | x -112.99 to -55.01 (in band by 4.99), z 343.34 to 353.34 | drawn beyond in section_full, hidden parts dashed by the renderer (convention 4) | amended (deferred to inset not adopted) |

### R-PT. not_drawn entries without a band (K8 spec errors 6)

New omit kind `pattern`: a conventional representation of repeated features (ASME Y14.3). The entry is {of: parent row, count, r, phase (key or `free` for a rotating set)}. Premise:
- (q1) the parent row is drawn in a section Axes;
- (q2) the parent draws exactly the pattern positions with |r cos theta| <= 0.05, at u = r sin theta;
- (q3) `free`: exactly one instance per side at u = ±r.

Z: race, flange_bolts. B1: one in-plane instance removed. B2: bolt phase 15 (no position in plane, one drawn). B3: no `of`.

| Entry | Ruling | Dry run (dry.log G, H) |
|---|---|---|
| 72 race balls | pattern {of: race, count race.ball_count, r race.ball_circle_d / 2, phase free} | 2 in plane; next ball \|x\| 12.81, in band (conventional) |
| 10 flange bolts | pattern {of: flange_bolts, count drill.flange_bolt_count, r drill.flange_bolt_pcd / 2, phase 0} | 2 in plane at 90 / 270; next \|x\| 35.50 |
| support-box side plates, foot bolts | far plate drawn: beyond row support_box_side_c, x [-supportbox.half_width, -supportbox.half_width + supportbox.side_plate_thickness] = [-30, -24], outline (its top edge shows between the cut plates); near plate in front; foot bolts deferred, owner The Designer (box detail) | far plate in band |
| nut shoulder screws, guide bearing, hold callout | screws deferred to S3 r10 (R-CV 3); guide bearing cropped (top guide 1905.5 z_S above 1273.34); hold callout dropped (a callout, K9 in S3) | |
| ear flexures | off_plane rows [ring_ear_a, ring_ear_b, ring_ear_c] | bands of the ear rows |
| eccentric studs a, b; carrier shoulder screws | studs and screws a, b off_plane, x over keys (`stabilizer.stud_r * cosd(stabilizer.roller_angle[k]) +- stabilizer.stud_nut_af / 2`); carrier c screws: x +25 front; x -25 head above the carrier top, in band, drawn beyond (head size, Designer) | studs a -89.35 to -70.35, b +70.35 to +89.35; screws a -79.30, -104.30; b front; c ±25.00 |

### R-PK. Stabilizer pockets in plan (K7 inset 16)

Rule: the inset stabilizer ring is its plan silhouette, a bore r 100 and OD r 165 with three slots to r 112, half-width 18, at stabilizer.roller_angle. It is drawn as convex pieces: trapezoids between the bore and OD on chords of at most 5 deg, ending at the slot corners, plus the slot-side pieces. These come from a new plan_poly form `annulus_slots`, measured by the existing convex pair_measure.

- Z: live S6.
- B1: slot half-width 15, roller overlap.
- B2: no slots (disc), K7 overlap 804.41.

**Designer 1.4 amended**: the PathPatch needs a new K5, K7 and renderer branch; the chord pieces need one plan_poly form.

Dry run: roller to the slot end wall 3.800; to the mouth corner (98.367, 18) **3.027**; to the 5 deg chords 3.027. G 3 holds with 0.027 margin (Designer).

### R-TK. Tooth ticks (TP1.5c-9 (f))

**Co-signed: Designer 1.7** (bevel ticks 3 each on -u, section only; pinion ticks 0). The premise is widened from "foot u < 0" to the whole class: every tick segment lies outside every other row's drawn pieces in its Axes (a sign check per segment sample). -u is the S6 instance.

- Z: faithful ticks.
- B1: one tick mirrored to +u, ending in pinion_c.
- B2: iris tick normal reversed (sign of n_z).

Normals checked: drill (-0.1530, -0.9882), face rising outward with teeth down; iris (-0.1530, +0.9882), face rising inward with teeth up (DERIVED from the face slopes). Pinion ticks removed from sub_artists.

### R-RB. Race body (TP1.5c-9 (g))

**Co-signed: Designer 1.8.** The race row draws no body piece; the race balls are the only artists.

## 2 What the Engineer applies

| Item | Drawing | Check |
|---|---|---|
| R-SP, R-CT, R-HUB | pinion pieces split with hub; couplings cut; rim pocket; hub_to expression, hub_length DERIVED, pinion.hub_d 30; inset hub from hub_d | K5 pinion section admission with the hub bound; v\|arc hull measure; motor shaft pairs C; cross-view hub lint |
| R-HN | three node-block rows (150 and 30 inset only); lobe partners | K7 C-pair converse |
| R-ST | struts 90_30, 210_150, 330_270, 330_30 out of section_full | centreline depth for stand_in rows in conventions 3, 4, converse, band |
| R-CV | roller_carrier_a beyond in section_full | converse skips entry rows; cropped k3 per section Axes; deferred-to-sketch (d1), (d2) |
| R-PT | support_box_side_c, carrier c screw head beyond | omit kind pattern |
| R-PK | inset ring as annulus_slots pieces | plan_poly form annulus_slots |
| R-TK, R-RB | Designer 1.7, 1.8 | tick premise over every row |

Expected on the S6 r1 issue set: K7 71 to 0, K8 22 to 0 (DERIVED from the per-family closures above; the run is the Engineer's). New rows bring new pairs; the Engineer reports them.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the Designer inputs line if applied first).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Topologist inputs (research/sean/cr_scratch/step1.5_topologist_draw_r1_inputs.md): S6 r1 K7 71 and K8 22 in nine families. Section-piece sense: a cut row's pieces exclude every body inside it (pinion bore and hub, cut couplings, iris-bevel pocket). Pinion hub thrust face as the identity hub_to = bushing flange face (hub_length DERIVED 8.498; 8.5 overlaps 0.020 mm2), hub_d 30 in every view. Strut top nodes on the lobes, bottom nodes on node-block rows, K7 C-pair converse (one shared Axes). Stand-in struts judged on centreline depths: 90_30, 330_270, 330_30 front, 210_150 past, omitted from section_full. Converse: entry rows judged by their entry, cropped per section Axes, deferred-to-sketch with same view and drawn rows. not_drawn kind pattern (race balls, flange bolts). Stabilizer slots in plan as convex pieces, least 3.027 against g_min 3. Co-signed: Designer 1.1 hub, 1.7 ticks (premise widened), 1.8 race; amended: 1.4 PathPatch, 1.6 beyond_depth, 1.10 deferrals.
```
