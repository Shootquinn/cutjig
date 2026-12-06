# Step 12.2 cross-review: clash classes and findings (The Loftsman and The Topologist, 2026-12-05)

Inputs: Detail 12.2 T3D-3, test plan (A1, A2), `clash_report.md`, `not_modelled.md`, Engineer build log (deviations), `out/clash_*.json`, `out/solids_*.json`, `out/manifest.json`, specs S1, S2, S3, S6, `sketch_loader.expand_neighbour_groups`, `s3d_plan.py` (pose table line 90), `s3d_fc.py` (`nested`, `tag_of`), `build_parts/assemble_lib.py` (Step 7 placements).

## 1. 3D class mapping

### 1a. back_cap / hanger_330_30, _210_270, _330_270, _210_150 (F, 3,803.7 mm3, t 2.075, all poses)
Class F is correct by rule: no view declares these four pairs (S6 hanger rows list no back_cap entry; S2 draws only hanger_90_30 and hanger_90_150, whose back_cap entries are N). The overlap is a form artefact.
- Hanger source: S6 `plan_poly` strip from (235, pinion.angle) to (140, stabilizer.roller_angle), half_width hanger.strut_od / 2 = 24.15, extruded over z_rule `tip + 78.5 + 10 + 20` (node top) to `ring_bottom` (rule 2 (b)). The strut is inclined (plan run 204.76, rise 722.0, 15.8 deg from vertical); the prism puts its bottom-node square end (r 140) at full height.
- Back cap source: S3 section, cup wall r 110 to 118 (drill.cap_od 236) from `drill_top` upward.
- Plan overlap: the strip end corners reach r 115.00, 3.00 inside the cap circle r 118 (inside the cup wall r 110 to 118); sliver area 93.92 mm2 (shapely, this review).
- z overlap: ring_bottom - drill_top = 1860.34 - 1819.84 = 40.50 at park and load (both move with tip, so every pose).
- V = 93.92 x 40.50 = 3,803.7 mm3; A (common-solid area) 3,666.3 mm2; t = 2V/A = 2.075. Dimensions that set it: hanger.strut_od 48.3, hanger.bottom_node_r 140, hanger.top_node_r 235, drill.cap_od 236, and the ring_bottom - drill_top band 40.5.
- True strut in the cap band: centreline r 225.85 at drill_top to 235.0 at ring_bottom; horizontal half-width 25.1 at 15.8 deg; clearance to the cap about 83 mm. No design interference.
- S2 back_cap N source on hanger_90_30/_150 states "touches the cap circle r 118 (0.32 mm2)". That figure is the 42.4 stand-in (half-width 21.2 gives 0.21 mm2, corner r 117.95); at 48.3 it is 93.9 mm2. The N conclusion (clear in the cap band) stands; the number is stale. Note to Sean.

### 1b. back_cap / drill_tube (C, open 0.100, all poses)
Real designed gap. drill_tube ends at drill_top (r 76.20); the cap bottom plate has the socket D152.60 x 10 (r 76.30) from drill_top up. Closest points: tube top outer edge to socket wall, (152.60 - 152.40) / 2 = 0.100 radial, location r 76.25 at drill_top. The barrel end in the socket is the separate row `barrel_socket_end` (S3 section, r 76.2, 1819.84 to 1829.84), and back_cap / barrel_socket_end and barrel_socket_end / drill_tube are both C, dist 0.000, ok. S1, S3, S6 declare back_cap / drill_tube G g_min 0 (socket mouth, joint delegated to barrel_socket_end); S2 declares C ("outer barrel in the socket") because S2 has no barrel_socket_end row. The "C if any view" rule promotes the part-level S2 entry. Geometry correct; finding is a view disagreement.

### 1c. nut_housing / stop_sleeve (park C open 5.000; top_stop G 5 dist 0.000)
Pose of the contact: top_stop. Evidence:
- S6 nut_housing_c neighbour stop_sleeve_c: `class: C, poses: [park], stop_overtravel: true`, source "housing top on the stop-sleeve face at park + jackscrew.top_stop_overtravel (S6-6 ...)". The flag moves the entry to park + overtravel.
- S6 stop_sleeve_c z_min = park nut-housing top + jackscrew.top_stop_overtravel; S6-6 stop face and the S6 load path entry `pose: "park + overtravel"`.
- Every G entry (S1, S2 a/b; S2, S3, S6 c) reads "housing top to sleeve face 5.00 at park; contact at park + overtravel is S6-6".
The builder carried both ways: `s3d_plan.py` maps park to [park, top_stop] for every neighbour entry and ignores `stop_overtravel`, so the C entry lands at park, and G entries with no poses land at top_stop. Correct classes: park G 5 for a, b, c (dist 5.000, ok); top_stop C for c (dist 0.000, ok, as built) and C for a, b (S6-6 by symmetry, the test plan's `_a/_b` read as `_c` rule; dist 0.000, ok). Geometry is right at both poses; the three findings are class carry-over, not geometry.

## 2. Build-artefact tag rule
`tag_of`: stand-in flag, else on overlap `nested()` (one bbox inside the other on any of the axis pairs xy, xz, yz, tol 0.05). The box test cannot tell whether the outer form omits the bore. Sound when the outer solid is a full-fill form (place_round, place_radial, plan_poly, depth, stand-in). Unsound when the outer is a Step 7 `base_part` (bores modelled) or a section that draws the bore: there the overlap is real in the model and its cause must be named.

Spot check (all 98 rows listed by outer form; 19 checked):
| Pair | Class | Outer form | Verdict |
|---|---|---|---|
| holder / receiver | G 0.2 | base_part / base_part | geometry (build error, see 3.4) |
| collet / receiver | C | base_part / base_part | geometry (build error, see 3.4) |
| core_seat / receiver | C | section / base_part | geometry (build error, see 3.4) |
| receiver / wingnut | C | base_part / base_part | geometry until rebuilt (see 3.4) |
| washer / wingnut | C, 6.3 mm3, t 0.17 | section / base_part | geometry (minor): S4 washer face against the Step 7 nut seat; re-check after 3.4 |
| carrier / receiver | F | depth / base_part | artefact (depth stand-in); re-check after 3.4 |
| collar / holder | C | section / base_part | artefact, reason edit: one body (Step 7 holder carries the collar; holder z_max +6.00 cross row) |
| collet / core_seat | C | base_part / section | artefact, reason edit: one body (core seat is the collet ledge) |
| receiver / receiver_shoulder | F | base_part / place_round | artefact, reason edit: one body (S1 receiver shape names the D200 x 8 shoulder; Step 7 receiver lacks it) |
| drill_flange / v_insert | C | section / section | artefact: S3 flange section has no insert pocket (S3 shape: insert outline is row v_insert in S6) |
| iris_flange / race, arc_insert / race, race / v_insert, race / rod | F, C, C, F | place_round race | artefact; race is the balls (S6 kind sphere, D12.7 on r 151) built as a full disc r 157.35: rule 4 leaves balls out |
| roller_a, b, c / stabilizer_ring | G 3 | place_round / section | artefact: roller pockets r 100 to 112 are not in the revolved section |
| roller_stud_c / stabilizer_ring | F | place_round / section | artefact (same pockets) |
| base_plate / receiver_spigot | G 0.1 | plan_poly / section | artefact: plate hole is annotation row base_spigot_hole |
| nut_c / nut_housing_c | C | place_round / place_round | artefact: housing disc has no bore |
| drill_bush_in_c / support_box_c | C | place_radial (xz) | artefact: box has no bore |
| frame_upper_a, b, c / ring | G 10 | place_radial / depth r 262 | artefact: depth disc fills the lobe gaps (plate r 230) |
| drill_flange / flange_bolts (and 5 more flange_bolts rows) | C, F | place_round r 76 disc | artefact, but 12 x M6 SHCS are fasteners: rule 4 / A2 leave them out |
| nut_screws_a, b, c (15 rows) | C, F | place_round / rotated_copy | as flange_bolts: shoulder screws are fasteners, rule 4 / A2 |
| core_100 / core_750, carrier / core_750 | F | depth / depth | artefact, reason edit: one core drawn under S4 and S3 ids at capture_end |

Rule edit: apply `nested()` only when the outer solid's form is place_round, place_radial, plan_poly, depth or a stand-in; base_part or section outers stay geometry unless a named one-body or pocket reason is recorded.

## 3. Engineer deviations
- 3.3 (S4 `section_true` revolved): SIGN. core_seat r 50.5 matches its depth band; the plain section gave 50.0.
- 3.4 (Step 7 parts placed z-only, model z_min on S1 row z_min): FIX. The receiver model origin is its floor and its z_min (-40) is the spigot bottom; the S1 receiver row starts at base.plate_thickness (z_S 72) because S1 does not draw the spigot. Place by the floor datum: receiver dz +100.000 (model 0 on receiver_floor 100 z_S, span 60 to 188.5), collet +100.000, holder +109.090, wing nut +157.090 unchanged. Check against Step 7 (`assemble_lib.base_shape`, `placements`): receiver and collet both at +floor offset (relative 0; build has -12), holder at floor + seat.holder_bottom_R - (stroke_gap_R - zone_high) = floor + 9.09 (build has -2.91). Use `collet_100p0_clamped_Kd1.FCStd` with the Kd1 holder (collet / holder t 0.47 is the R collet in the Kd1 holder). Expected: receiver step7_z_max +12.000 row clears and a step7_z_min -12.000 row (spigot) appears.
- 3.5 (six pinions from S6 c vertices): SIGN. S6 governs the top end (precedence 2); T3D-4 axis theta and the M re-check (pitch_r_3d within 0.05, 9 pairs per pose) pass.

## 4. Finding rows
| Pair | Pose | Ruling |
|---|---|---|
| back_cap / hanger_330_30 | all | EDIT: tag build_artefact, reason "rule 2 (b) vertical prism of an inclined strut; strut r 225.9 to 235 in the cap band, about 83 clear" |
| back_cap / hanger_210_270 | all | EDIT: as above |
| back_cap / hanger_330_270 | all | EDIT: as above |
| back_cap / hanger_210_150 | all | EDIT: as above |
| back_cap / drill_tube | all | EDIT: verdict ok, note "0.100 = socket D152.60 over tube D152.40; joint on barrel_socket_end (C, 0.000); S2 C is part-level"; stays in the view-disagreement table |
| nut_housing_c / stop_sleeve_c | park | EDIT: class G 5 (S6 C entry is stop_overtravel, top_stop only); dist 5.000 ok; drop the row |
| nut_housing_a / stop_sleeve_a | top_stop | EDIT: class C (S6-6); dist 0.000 ok; drop the row |
| nut_housing_b / stop_sleeve_b | top_stop | EDIT: class C (S6-6); dist 0.000 ok; drop the row |
| 98 build_artefact rows | | SIGN except the section 2 edits (four receiver pairs and washer / wingnut retag geometry until rebuilt; flange_bolts, nut_screws_a/b/c and race to not_modelled per rule 4) |

Builder and plan edits (one line each):
- `s3d_plan.py` pose map: a neighbour entry with `stop_overtravel: true` applies at top_stop only; an entry whose g_min is jackscrew.top_stop_overtravel applies at park only. Test plan rule "park includes top_stop" gets the same exception.
- EXCLUDE: flange_bolts, nut_screws_a, nut_screws_b, nut_screws_c "fastener (Detail 12.2 rule 4)"; race "balls (Detail 12.2 rule 4)".
- Receiver placement per 3.4; `tag_of` per section 2; hanger cylinder form and core_750 / S4 pose scope per section 5.

## 5. Designer visual gate questions (`step12.2_visual_gate.md`)

### Q1. Vertical hanger plates: cause of the four back_cap / hanger F findings?
Yes (section 1a). The six hanger rows (S1 and S6, kind strut) carry both `plan_poly` (a plan strip) and `ends` (top xyz at ring_bottom, bottom xyz at the node-block top). Rule 2 (b) takes the strip and extrudes it over the whole z band, so each hanger is a vertical plate 48.3 thick whose plan is the strut's shadow. The plate's bottom-node end (r 140) stands at full height and cuts the cap wall (corners r 115.00, 3.00 deep) over ring_bottom - drill_top = 40.5. The inclined strut is at r 225.9 to 235 in that band, about 83 clear. Retag the four rows build_artefact, reason "form simplification: rule 2 (b) plate for an inclined strut".
Hanger form fix: for a row with `ends` (only the six hangers in all five specs), build a cylinder D hanger.strut_od from `ends.bottom` to `ends.top` (`Part.makeCylinder(strut_od / 2, |top - bottom|, bottom, top - bottom)`; length 750.5 matches hanger.strut_length), ahead of `plan_poly` in the form order. T3D-2 expected box for these rows: ends +- (strut_od / 2) * sqrt(1 - d_k^2) on each axis k (d = unit axis). The hanger / hanger N rows (573,055.6 mm3 at t 13.66, and 46,553.8) are the same plate artefact; after the fix only the shared-node overlaps remain. The hanger G entries (roller carriers 5, lift motors 10, anchors, descent members) then run against the true strut.

### Q2. core_100 at load and no core_750: rule 6 / source-order error?
Yes, two errors.
1. Source-order pose scope. core_750 has two rows: S1 `poses: [load, start, capture_end]` (shape: mid-insertion at load, on the seat at start and capture_end, absent at park) and S3 `poses: [capture_end]` (S3 draws only capture_end). Rule 1 takes geometry from the first row in S4, S3, S6, S2, S1 order, and the build also took that row's pose scope. Rule 6 is per row ("a row whose poses omits a pose is absent there"), and "a part drawn in more than one sketch is built once", so the solid exists at the union of its rows' poses. Fix: core_750 at load (S1 var capture_core_bottom = core_stop + 0.5 (collar_top - core_stop) = 101.17 z_A, 161.17 to 911.17 z_S), start (core_stop, 102.50 to 852.50 z_S) and capture_end; absent at park and top_stop. core_750 is the only id whose rows disagree on poses (checked over all ids in the five specs). The test plan line "core_750: S3, capture_end only" changes with it.
2. S4 figure rows at jig poses. core_100 (Q10 core, 100 tall, d 101.0) and carrier (riser rod 160) exist only in S4, whose poses are figures (`carrier`, `liner`) at the stop. The test plan maps `carrier` rows to every jig pose, which puts a core at park, where S1 draws none ("the 0.75 m core ... absent at park; no 0.5 m core is drawn"), and puts two cores in the collet at capture_end (core_100 / core_750 and carrier / core_750 F rows, 785,398 and 1,256,637 mm3). Fix, as A2 item 1 ruled drill_tube_stub: core_100 and carrier to not_modelled, reason "S4 figure configuration (Q10 core on the carrier), not a jig-pose part". S4 rows shared with S1 (collet, core_seat, collar, washer) keep their S1 pose scope. Removes core_100 / drill_head N, carrier / drill_head N, carrier / receiver F and the two capture_end F rows; adds core_750 pairs at load and start (collet, holder, wingnut, collar, receiver N; core_seat C at start).
This is a ruling for the orchestrator (test plan rule change, same class as A2).

After the edits the report carries no design interference. Items for Sean: S2 back_cap N figure 0.32 mm2 stale (93.9 at OD 48.3, still clear in the cap band); S2 back_cap / drill_tube C against S1/S3/S6 G 0.

Verdict: SIGNED WITH EDITS. The Loftsman, The Topologist.
