# R1: rail-guided stabilizer (The Engineer, 2026-12-06)

## Corrections to the brief

1. **Run-7 stroke is 775.0, not 841.** Ring capture_end to park: 775.0, to top_stop: 780.0 (MEASURED, run-7 solids). The 841.4 figure is the lift carriage's swept span, 780.0 + 61.4 block (MEASURED).
2. **S = 758.0** ring mid-plane to stabilizer mid-plane (MEASURED run 7; DERIVED from keys 840.5 + 6 - 88.5).
3. **The travel formula counts one block too many.** S - 600 is centre to centre, so one block length comes off the rail, not two. On the 939.86 face (descent-arm top + gap 1055.64 to column top 1995.50, MEASURED; the brief's 935): 705.5 by centre count, 649.1 with two blocks (DERIVED).
4. **a = b = 300 does not give 600 on the current face.** The formula sizes the rail length. The rail's position is fixed by the descent arm under it and by park, which sits at the load clearance. With a = b = 300, the stabilizer carriage hangs 458 below the ring. At a 600 stroke its rail bottom must be at z_S 772.64, 283.00 below the run-7 rail bottom (DERIVED). That rail runs through descent_arm_*, loadcell_clamp_* and the lift-motor band. Kept above the arm, a = b = 300 gives 317.0 at most with park fixed (DERIVED).
5. **A 600 stroke raises the descent pads.** The pads are the mechanical lower limit. Leaving them at run-7 height gives 775 of mechanical travel on rails laid out for 615.6, so the stabilizer carriage could run off the rail. Pads go up 175.00 with capture_end.
6. **There is no stabilizer-side flexure to keep.** The run-7 two-blade radial flexure sits between each lift carriage and its ring ear. It stays as is. The same flexure is added at each stabilizer ear root.
7. **Block length.** The listing gives 41.4. The model keeps guide.carriage_length 61.4, the HGH15CA catalogue overall length with seals (DECLARED). The 20.0 difference is margin on every rail in this layout.

## R1 findings

1. **Bracket split a = 0, b = 600 (ruling item).** a + b = 600 as ruled. The lift carriage stays on the run-7 ring ear, and the stabilizer carriage rides 600 above the stabilizer mid-plane. The carriages sit 158.0 centre to centre with 96.6 clear (DERIVED). This split holds the rail above the descent arms at a 600 stroke. 300/300 gives 317 (Corrections 4).
2. **Rail: run-7 face, run-7 position, cut to 850.** It is on the rail-side face of each column, z_S 1057.04 to 1907.04 (run 7: 1055.64 to 1907.04). It is cut from the 1200 kit, with hole ends 35 + 13 x 60 + 35 (DECLARED). The rail's own length does not limit anything: 1200 is available, and the face takes 939.86. Usable length is 850, and the descent arm under the rail bottom sets the bottom: `descent_arm_*`, 10 below.
3. **Travel 600 (ruled); geometric limit 615.6 with park fixed, set by the rail bottom over descent_arm_* (DERIVED).** Margin over 600: 15.6. The top limit is 0.0 spare: the rail top sits at park + top stop + half block + margin, unchanged from run 7. Jackscrew length (900) and nut travel are not binding. The screw and nut cover the run-7 775.
4. **Bracket: steel SHS 50 x 50 x 3 post and top member, 15 mm ear plate, 10 mm carriage plate, all bolted.** Per rail: plate on the block's 26 x 26 M4 face, a top member out along t, and a post down outboard of the descent stop to an ear on the stabilizer top. The ear root carries the radial flexure. The ear root lies between the roller carrier and the link rod, and the post stays outboard of the descent stop and arm. No part enters the lift-train band.
5. **Stiffness at the worst pose (top_stop), frame included (DERIVED, sections 4 to 5):** stabilizer-to-frame **0.117 N/um** (band 0.070 to 0.164), drift 855 um under 100 N. Ring-to-frame **0.369 N/um** (band 0.289 to 0.376), drift 271 um. The frame alone is 0.559 at stabilizer carriage height and 0.391 at ring height. Against the 0.10 placeholder, both pass at nominal; the stabilizer path's lower band fails. Against the Systems Engineer's 0.134, the stabilizer path fails at nominal. Against 0.300, it fails, and the ring path passes at nominal with its lower band below. At b = 300 the stabilizer path is 0.358.
6. **Link: three M8 steel threaded rods at r 150 under the ring at 90 / 210 / 330, in tension.** Each has spherical washers and double nuts at both ends. The rods carry vertical load only and set the stabilizer level. Hung weight is 18.90 kg, 61.8 N per rod, 1.69 MPa (DERIVED). The rods do not buckle because they hang in tension.
7. **Least clearance: 11.00, stab_ear_* to the link rod (new to new).** Least to a run-7 part: 12.00, stab_ear_* to roller_carrier_*. All five poses, exact run-7 prims, g_min 10 (DERIVED).
8. **W changes by -10.80 kg against the run-7 steel hanger set (26.39) (DERIVED).** The R1 set totals 15.59 kg: brackets 14.23, three stabilizer carriages 0.60, links 0.76. Cost delta is about 235 USD. The kits are sunk.
9. **Sean-owned parts changed:** descent_stop_post_* (27.7 to 201.3 tall) and descent_stop_* pads (+175.00, by his own rule) go up with capture_end. descent_arm_* z re-tied to the rail bottom (+1.40). rail_* cut 851.40 to 850. Three Ø9 holes go in the ring and in the stabilizer ring (link rods), plus three ear-root bolt patterns in the stabilizer ring. The lift train, anchors, lift motors, load cells, lift carriages and ring ears are unchanged.

Script: `step12.3_hanger/r1_layout.py` → `r1_layout.json`, `r1_layout.log` (last line `SENTINEL r1_layout.py done`). Candidates for sub-step 4: `step12.3_hanger/design_rows_R1.yaml` (27 rows: 3 rail, 3 stab_carriage, 12 bracket, 3 link, 6 changed descent rows), `step12.3_hanger/overlay_keys_R1.yaml` (leaves plus `pending_stroke_keys`).

## 1. Rail placement

| Item | Value | Tag | Basis |
|---|---|---|---|
| Face | rail-side face of each column (guide.rail_side: a CCW, b CW, c CCW), as run 7 | DECLARED | S6 rail_* rows |
| z_S range | 1057.04 to 1907.04 | DERIVED | top: park_tip + 840.5 + 6 + 30.7 + 5 + 5 (Sean's rule, unchanged); bottom: top - guide.rail_length |
| Length | 850 (kit 1200; offcut 350) | DECLARED | 35 + 13 x 60 + 35 hole ends |
| Usable face | 939.86 (1055.64 to 1995.50) | MEASURED | run-7 descent_arm top + 10 to frame_upper top |
| Band handling | rail stops 10 above descent_arm_*; the arm keeps its run-7 height (+1.40) | DERIVED | the band at z_S 952 to 1085 stays below the rail |
| Mounting | M4 into the 4 mm column wall, 14 holes per rail at 60 pitch (tapped, or M4 blind rivet nuts) | DECLARED | the run-7 mounting |

## 2. Carriages and brackets

Superseded by sub-step 4 (L10): pair centre 719.2 above tip, span 122.8 (two blocks, 719.2 +- 61.4), post 580.7, plate s 249 to 299; capture_end 347.84 z_A (option B). The table below is the R1 candidate.

Column-local frame: s along the column radial, t from the column centre toward the rail side. The column face is at t 30. The rail runs t 30 to 45, and the block body t 34.3 to 58, s 257 to 291. Heights are above the cutter tip.

| Part (id per rail) | Section, material | s | t | z above tip | Joint |
|---|---|---|---|---|---|
| carriage_* (lift) | HGH15CA, run 7 | 257 to 291 | 34.3 to 58 | ring mid ± 30.7 | run-7 ear and two-blade radial flexure, unchanged |
| stab_carriage_* | HGH15CA | 257 to 291 | 34.3 to 58 | 688.5 ± 30.7 | on rail_* |
| stab_plate_* | steel plate 10 x 50 x 61.4 | 248 to 298 | 58 to 68 | 688.5 ± 30.7 | 4 x M4 12.9 into the 26 x 26 block face; 2 x M6 to the top member |
| stab_top_* | SHS 50 x 50 x 3, along t | 249 to 299 | 68 to 175 | 688.5 ± 25 | L40 x 40 x 4 cleat pairs, M6 8.8 through-bolts with crush sleeves |
| stab_post_* | SHS 50 x 50 x 3, vertical, 550 long | 249 to 299 | 125 to 175 | 113.5 to 663.5 | cleats as above, top and bottom |
| stab_ear_* | steel plate 15 thick, two pieces | root 90 to 130 / arm 130 to 299 | root 40 to 135 / arm 125 to 175 | 98.5 to 113.5 | root on the stabilizer top through two 0.5 x 20 spring-steel blades (radial freedom only), 4 x M6 |
| link_90 / _210 / _330 | M8 threaded rod, steel 4.6 zinc | r 150 at the pinion azimuths | | 98.5 to 840.5 | DIN 6319 C/D spherical washer pair and two nuts each end |

The roller azimuth conflict: each ear root sits beside the roller carrier at the same azimuth, at t 40 or more (carrier |t| 28, 12.00 clear). Node blocks are at |t| 15 and 25 clear. The ear arm runs at t 125 and above past the descent stop and post (t 69.7 to 112.2, 12.77 clear). The post stands outboard at t 125 to 175 and clears the descent arm by 14.04. No ear, post or top member enters s 171 to 233 at t 21 or less (the anchor, lift motor and coupling stack). The top member sits at the carriage height. At capture_end that is 1083.3 to 1133.3 z_S, 36.30 above the descent arm.

## 3. Travel (poses)

Superseded by sub-step 4 (L10): capture_end tip 347.84 z_A (option B, stack down 12), not 359.84. The table below is the R1 candidate on the run-7 datum.

| Pose | Tip z_A run 7 | Tip z_A, 600 stroke | Change |
|---|---|---|---|
| load | 959.84 | 959.84 | 0 |
| start | 834.84 | 834.84 | 0 |
| capture_end | 184.84 | 359.84 | +175.00 |
| park | 959.84 | 959.84 | 0 |
| top_stop | 964.84 | 964.84 | 0 |

The poses are DERIVED from the run-7 solids (z_S - 60) and the ruling. The capture length is start to capture_end: 650.00 becomes 475.00, so **175.00 of core capture is lost** (DERIVED). Keys to apply, held under `pending_stroke_keys` in the overlay candidate: `stop.height_z` 184.84 → 359.84, `upper.travel_max` 650 → 475, `stop.height_range` [184.84, 315] → [359.84, 490]. stop.start_z is unchanged. No params expression goes stale under them (checked).

Split trade with park fixed and the rail above the descent arm (DERIVED):

| a / b | Max stroke | Stabilizer path (N/um) |
|---|---|---|
| 300 / 300 | 317.0 | 0.358 |
| 0 / 450 | 467.0 | not run |
| 0 / 600 (candidate) | 615.6 (rail 850; 617.0 on the uncut face) | 0.117 |
| 0 / 690 | 707.0 (blocks 6.6 apart) | not run |

## Travel (R1)

TRAVEL 600 mm, limited by `descent_arm_c`

600 is the ruled stroke. The geometric limit is 615.6, set by the rail bottom 10 above descent_arm_a / _b / _c (the same on all three). Rail length (850 of 1200), jackscrew length and nut travel are not binding.

## 4. Stiffness basis

Each path is three tangential bracket springs in parallel: the sum of cos² over three constraints at 120 deg is 1.5. That stage is in series with a frame finite-element model. The frame is three 60 x 60 x 4 steel columns, I 470,699, E 200,000. The feet are fixed. The tops sit on a tie ring that is rigid in plane, with column-top restraint 5.12e8 N mm/rad per plane (frame_upper.top_restraint_plate). Each bracket is modelled as a spring on a rigid arm of length b below its column node, so the arm moment bends the column. The worst of the five poses is reported. Bands: per-term factors below. The low band adds a foot rotational spring of 5e8 N mm/rad.

Stabilizer bracket, per rail (b = 600):

| Term | k (N/mm) | Share | Basis | Band |
|---|---|---|---|---|
| carriage pitch | 222.2 | 44.4 % | guide.carriage_ktheta 80,000 N m/rad / b² | ASSUMED ×0.7 to ×1.3 |
| post-top and top-plate joints (2) | 416.7 | 23.7 % | 3e8 N mm/rad each / b² | ASSUMED ×0.33 to ×2 |
| post bending | 751.9 | 13.1 % | 3EI/L³, SHS 50 x 3, I 208,492, L 550 cantilever (no moment at the flexure) | DERIVED ×0.9 to ×4 (fixed-guided) |
| top member bending | 1082.5 | 9.1 % | EI / (L_top b²), L_top 107 | DERIVED |
| plate on block | 1138.9 | 8.7 % | 4 x M4, joint closed at 40 N m, 4.1e8 N mm/rad / b² | ASSUMED ×0.5 to ×1.5 |
| ear in-plane | 13,886 | 0.7 % | 15 x 50 plate, cantilever 189 | DERIVED |
| rail mounting | 40,000 | 0.2 % | 2 x M4 in the 4 mm wall | ASSUMED ×0.5 to ×2 |
| flexure blades | 100,000 | 0.1 % | 2 x 0.5 x 20 spring steel in plane | ASSUMED ×0.5 to ×2 |
| carriage radial | 200,000 | 0.0 % | HGH15CA class | ASSUMED ×0.7 to ×1.3 |
| **bracket** | **98.6** (55.1 to 153.9) | | series | |

Ring bracket, per rail (a = 0): ring ear 12 x 12 under tangential load, 5048 (83 %); rail mounting 40,000; flexure 100,000; carriage 200,000. Series: **4200** (2777 to 6519) N/mm.

## Frame-path stiffness (R1)

| Path | k (N/um) | Band | Worst pose | Brackets (3), N/mm | Frame alone, N/mm | Drift at 100 N, um | Tag |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.3686 | 0.289 to 0.376 | top_stop | 6300 | 391.4 | 271 (266 to 346) | DERIVED |
| stabilizer-to-frame | 0.1520 | 0.085 to 0.223 | top_stop | 212.4 | 534.9 | 658 (450 to 1177) | DERIVED |

Sub-step 4 update (The Engineer, 2026-12-06; `step12.3_build/make_layer.py`, `make_layer.json`): stabilizer carriage = two HGH15CA blocks end to end (gate item 3), lower block at the R1 600 position, pair centre b = 630.7, option-B geometry (stack -12), stroke 600. Two-block pitch term (2 k_theta + k_radial p^2 / 2) / b^2 = 1350.0 N/mm (single block at b 600: 222.2); joints 377.1, post (L 580.7) 638.8, top member 979.7, plate (one block credited) 1030.7; bracket 141.6 N/mm (71.0 to 253.9) (DERIVED). The k values are the overlay expressions `guide.stiffness_*` (0.15205, 0.36855); the frame FE gives 0.1520 and 0.3685. The single-block row (0.1169) is superseded.

By pose (N/mm), stabilizer path: load 152.3, start 158.7, capture_end 183.9, park 152.3, top_stop 152.0. Ring path: 369.7, 404.6, 680.2, 369.7, 368.5. The frame sets the ring path (94 % of its compliance). Carriage pitch and the joints set the stabilizer path. The triangle hanger's 0.352 was ring-to-stabilizer only, with no frame term, so it does not compare with these numbers. Raising the stabilizer path to about 0.17 at b = 600 takes a second block per stabilizer carriage: one more block (8 bought, 9 needed) and b 630 (DERIVED, not modelled).

Overlay keys: `guide.stiffness_stabilizer_frame` and `guide.stiffness_ring_frame` are expressions over the term keys (`guide.path_factor`, `guide.k_stab_post`, `guide.carriage_ktheta`, `guide.stab_bracket_offset`, `guide.stab_joint_krot`, `guide.stab_plate_krot`, `guide.stab_top_length`, `guide.stab_section_inertia`, `guide.k_stab_ear`, `guide.k_flexure`, `guide.k_carriage_radial`, `guide.k_rail_mount`, `guide.k_ring_ear`, `guide.k_frame_stab`, `guide.k_frame_ring`). Each recomputes to the table within 0.03 %. `stabilizer.stiffness_min` 0.10 is a placeholder (ASSUMED). `hanger.residual_stiffness_min` is set to NO ROLE (retired).

## 5. Vertical link

| Item | Value | Tag |
|---|---|---|
| Form | 3 x M8 threaded rod, steel 4.6 zinc, r 150 at 90 / 210 / 330, ring underside to stabilizer top, 742.0 long | DECLARED / DERIVED |
| Hung weight | stabilizer 4.371 - clevis cheeks 0.30 + brackets 14.23 + stabilizer carriages 0.60 = 18.90 kg | DERIVED |
| Rod load, stress | 61.8 N, 1.69 MPa on A_s 36.6 (4.6 yield 240) | DERIVED |
| Buckling | not applicable: the rods hang in tension | DERIVED |
| Lateral role | none: spherical washers both ends; pendulum stiffness W / L = 0.25 N/mm in total | DERIVED |
| Levelling | nuts at the ring end; 1.25 pitch gives 1.25 per turn | DECLARED |
| Why not PVC | a 742 PVC tube with printed ends needs bonded sockets and more parts to carry 62 N; the rod also gives levelling | DECLARED |

## 6. Clearance

Exact run-7 prims (plan.json) and new prisms, at all five poses. Moving parts are shifted with the tip (capture_end +175). Deleted ids are out. The descent rows carry their new z. g_min is 10.

| Part | Least clearance | To | Pose |
|---|---|---|---|
| stab_ear_* | 11.00 (new to new); 12.00 | link rod; roller_carrier_* | load; top_stop |
| link_90 / _210 / _330 | 11.00; 18.01 | stab_ear_*; pinion_* (above the ring) | load; top_stop |
| stab_post_* | 14.04 | descent_arm_* | capture_end |
| stab_top_* | 36.30 | descent_arm_* | capture_end |
| stab_plate_* | 13.00; 28.00 | rail_*; frame_upper_* | load |
| stab_carriage_* | 30.00 (and 96.6 to the lift carriage) | anchor_* | capture_end |
| descent_stop_post_* (changed) | 12.00 | ring rim over the post at capture_end (run-7 value) | capture_end |
| descent_stop_* (changed) | 14.43 | ring_ear_* | capture_end |
| descent_arm_* (changed) | 10.00 | rail_* (designed gap) | all |

Designed contacts are not counted: rail to column, blocks on rails, the block body 4.3 over the column face (as run 7), plate to block, plate to top, top to post, post to ear, ear to stabilizer, rods to ring and stabilizer, pad to ring. The run-7 plan gap of 9.00 between descent_arm_c and coupling_sleeve_c stands; the arm moves +1.40 in z only.

## 7. Parts and cost delta

Kits are bought (2 x iMetrx: 4 rails, 8 blocks). Used: 3 rails cut to 850, 6 blocks. Spare: 1 rail, 2 blocks.

| Item | Qty | USD (ASSUMED, retail) |
|---|---|---|
| Steel SHS 50 x 50 x 3, 2 m | 1 | 35 |
| Steel flat 15 x 100 and 15 x 50, ears (cut) | 3 sets | 30 |
| Steel flat 10 x 50, plates | 0.2 m | 8 |
| L40 x 40 x 4 cleats, 24 pieces from 1.2 m | 1 | 15 |
| Spring steel 0.5 shim, blades and clamp bars | 6 blades | 15 |
| M4 12.9 x 12 (block faces), M6 8.8 sets with crush sleeves (about 40) | 1 lot | 30 |
| M8 threaded rod 1 m, zinc | 3 | 12 |
| M8 nuts and DIN 6319 C/D washer pairs | 12 / 6 | 25 |
| M4 tapping or blind rivet nuts on the columns | 42 | 15 |
| Descent posts lengthened (3 x 201.3 tall, Sean's section) | 3 | 20 |
| Rail cutting and end deburr | 3 cuts | 0 (shop) |
| Contingency | | 30 |
| **Total** | | **about 235** |

Deleted with the triangle hanger: PVC pipe, printed Ys and their M8 node sets (2b list).

## Requirement and acceptance

Gate ruling (human, 2026-12-06, "yes accept it"):
1. Bracket split a = 0 (lift carriage on the run-7 ring ear), b = 600 nominal (stabilizer carriage above the stabilizer); 300/300 rejected (317 stroke).
2. Design stroke 600; capture_end tip z_A 184.84 -> 359.84; core capture lost 175.0 (650 -> 475). `pending_stroke_keys` (`stop.height_z`, `upper.travel_max`, `stop.height_range`) applied.
3. Stabilizer carriage takes two HGH15CA blocks in tandem (9 blocks; one more to buy), b about 630. Requirement stabilizer.stiffness_min 0.143 N/um gates both paths; the single-block 0.117 above is superseded.
4. The three stabilizer node blocks are deleted.
5. Vertical link: 3 x M8 rods as section 5.

The sub-step 4 build models the two-block carriage, updates the `## Frame-path stiffness (R1)` table and writes the formatted acceptance line below from that table. Acceptance holds if both paths are >= 0.143; if the stabilizer path is below 0.143, the build stops and reports.

Two-block result (sub-step 4, DERIVED): stabilizer-to-frame 0.1520 >= 0.143 at nominal (6.3 % margin); its low band 0.085 is below 0.143. Ring-to-frame 0.3686.

ACCEPTED (human, 2026-12-06): ring-to-frame 0.3686 N/um, stabilizer-to-frame 0.1520 N/um, drift 658 um at the roller plane; requirement 0.143 N/um (stabilizer.stiffness_min, Systems Engineer R1; both paths at the worst pose top_stop, 100 N; two-block stabilizer carriage per the gate ruling)

# Rejected option (triangle hanger)

Step 12.3 sub-step 2b, superseded by Revision R1 (human, 2026-12-06). Kept as the record.

Original title: Step 12.3 sub-step 2b: PVC hanger with printed PLA Y ends (The Engineer, 2026-12-06)

## Findings

1. **Lateral stiffness at the roller plane: 0.352 N/um, band 0.253 to 0.466 (DERIVED).** Ring or no ring, the same value. Drift under 100 N: 284 um, band 215 to 395 (DERIVED).
2. **No mid-span ring.** The ring's stiffness gain is 1.0000 with pinned nodes and 1.042 with fully fixed nodes (DERIVED, 3D frame). Buckling margin without it is 16.8 (DERIVED).
3. **The pipe sets the stiffness.** It carries 82 percent of strut compliance and the Y ends carry 18 percent (DERIVED). PVC E is the band driver.
4. **Creep and softening pass.** Sustained strut tension is 10.6 N (0.026 MPa in the pipe) (DERIVED). PLA HDT is 55 C against a 35 C maximum environment (ASSUMED / DECLARED).
5. **Clearances grow at every G pair.** Every Y lies inside the run-7 D48.3 strut cylinder (MEASURED, Monte Carlo, 0 points outside). Least: anchor_a/b 14.77 against g_min 10 (DERIVED from run 7 13.52).
6. **W changes by -21.67 kg.** The steel hanger set was 26.39 kg (struts 19.68, ends 5.55, top nodes 0.87, bottom cheeks 0.30). The PVC set is 4.72 kg (DERIVED). S3 `load_cases.W_kg` and every lift-load reader carries the old figure. That is for the orchestrator.
7. **Top node nuts.** The nuts and heads on the ring top sit inside the support box at r 235, t ±12, under the pinion stub and coupling. Their height clearance is not on file. The rebuild measures it.

Scripts: `step12.3_hanger/hanger_pvc.py` → `hanger_pvc.json` (log ends `SENTINEL hanger_pvc.py done`); `overlay_keys.py` → `overlay_keys_candidate.yaml`. Geometry from params + proposed_params via `sketch_loader`; loads from `step12.1b_loads/loads.py` `lateral_solve`.

## 1. Pipe and materials

| Item | Value | Tag | Source |
|---|---|---|---|
| Pipe | 1 in Sch 80 PVC, OD 33.40, min wall 4.55, OD tol ±0.10 | DECLARED | ASTM D1785. CONFIRMED against engineeringtoolbox D1785 table and a PS-21-70 sheet (OD 1.315, min wall 0.179, 630 psi at 73 F) |
| A, I | 412.4 mm2, 43,972 mm4 | DERIVED | nominal section |
| PVC E | 2758 MPa (hot, 35 C: 2480; high 3300) | DECLARED (bands ASSUMED) | ASTM D1784 cell class 12454 min tensile modulus 400,000 psi. NOT CONFIRMED online |
| PVC density, strength, DTUL | 1.40 g/cm3, 48.3 MPa, 70 C | DECLARED | D1784 12454 |
| PLA E (printed, 100 %) | 2800 MPa (band 2000 to 3500) | ASSUMED | raster-direction printed PLA; bulk 3.5 GPa |
| PLA strength XY / Z | 40 / 15 MPa | ASSUMED | printed PLA, layer adhesion about 40 % |
| PLA sustained limit, HDT | 3 MPa, 55 C | ASSUMED | creep threshold at 20 to 35 C; HDT 0.45 MPa 52 to 58 C |
| Epoxy design lap shear | 2.0 MPa | ASSUMED | 2-part structural epoxy on abraded PVC and PLA, catalogue 7 to 15 MPa, derated |
| Bolts | M8 8.8 (As 36.6, proof 580), M5 8.8 | DECLARED | ISO 898-1 |
| Environment | indoor shop, 5 to 35 C, no direct sun | DECLARED | this file |

## 2. PLA Y ends

One Y per node, six in all. Node points are the spec `ends` points (top: ring underside at r 235; bottom: node-block top at r 140). Each Y is the union of two solid cylinders R 22.9 on the two strut axes. Each cylinder runs from the node point to the socket mouth and is trimmed by the node face. The bolt axis passes through the node point, so strut forces put no moment on the joint.

| Item | Top Y | Bottom Y | Tag |
|---|---|---|---|
| Included angle between its struts | 18.63 deg | 31.54 deg | DERIVED |
| Node point to socket bottom (bores 33.8 + web 3 apart) | 114 | 68 | DERIVED |
| Socket bore × depth, wall | 33.8 × 45, 6 (OD 45.8) | same | DECLARED |
| Socket mouth from the node point | 159 | 113 | DERIVED |
| Retention | epoxy bond plus 1 × M5 8.8 cross bolt per socket, through socket and pipe, match-drilled at squaring | same | DECLARED |
| Node bolt (R-b, modelled) | 2 × M8 × 30 8.8, down through the ring at (r 235, t ±12), head and washer on the ring top | 2 × M8 × 60 8.8, up through the stabilizer ring and node block at (r 128, r 152, t 0) | DECLARED |
| Nut plate | steel 5 × 24 × 46, two M8 tapped holes, captured 8 above the node face (print pause) | same | DECLARED |
| Bolt torque | snug, 2 N m, thread-locked; no friction credit | same | DECLARED |
| PLA volume, print time each | 334 cm3, 16.7 h | 223 cm3, 11.2 h | DERIVED (volume Monte Carlo; rate ASSUMED 20 cm3/h) |

Print orientation: the strut plane lies on the bed. Strut axial load and the node-bolt pull both run along the rasters, so no load path crosses the layers in tension. The pad face is 77 deg to the bed and is printed with support. Bolt holes are printed as teardrops.

The joint does not rely on preload. Strut tension pulls the hub PLA onto the far side of the nut plate. Compression pushes the 8 mm clamp layer onto the node face. Both paths load PLA in compression only. Horizontal load goes from bolt shank to nut plate to the plate pocket wall.

The steel node blocks stay, each drilled 2 × Ø9. The clevis cheeks and steel top-node blocks are deleted.

## 3. Mid-span ring

If fitted, the section would be a hexagon of 3/4 in Sch 80 PVC chords (OD 26.67, wall 3.91, DECLARED D1785) bonded into printed split saddles at strut mid-height, 2 × M5 clamps each. Chords alternate 121.2 and 203.5 long, inner chord at r 128.7 (DERIVED, half the opposing node chords).

Not fitted. Frame model (rigid ring joints, upper bound): gain 1.0000 with pinned nodes, 1.042 fully fixed. The hexapod is statically determinate, so the ring works only through strut bending. Buckling does not need it (4 (ii)). `hanger.ring_fitted: false`; no `mid_ring` rows.

## 4. Checks

### Stiffness and drift

| Case | k (N/um) | Drift 100 N at roller (um) | Drift W+T (um) | Drift W+T+I+L (um) | Tag |
|---|---|---|---|---|---|
| no ring | 0.3517 (band 0.253 to 0.466) | 284 (215 to 395) | 0 | 285 (215 to 396) | DERIVED |
| ring | 0.3517 (band 0.253 to 0.466) | 284 (215 to 395) | 0 | 285 (215 to 396) | DERIVED |

(i) Basis: 1 / k_strut = pipe_length / (E A) + C_top + C_bot, k_lat = 3 k_strut (h / L)^2 × 0.9714. The factor is the six-DOF stabilizer tilt with the load at the roller plane, 30 below the bottom-node plane. The 3D frame with pinned nodes agrees within 0.01 %. pipe_length is 568.47 (strut 750.47 less 114 and 68).

Per-end compliance (mm/N): socket 3.05e-5, PLA arm and hub 2.90e-5 (top) / 1.91e-5 (bottom), clamp layer 1.9e-6, bolts 2.0e-6, bond line 4e-8. The mean gives `hanger.stiffness_joints` 17.09 N/um per end. The band varies PVC E (2480 hot to 3300), PLA E (2000 to 3500) and end compliance (×2 to ×0.5) together.

`hanger.stiffness_struts` (full node-to-node pipe, no joints) is 0.338, below 0.352, because the Y arm is stiffer than the pipe it replaces.

W+T and W+T+I put no lateral load on the stabilizer (12.1b: T and I are equal tangential loads). The W+T+I+L roller load is 100.29 N, from `lateral_solve` at k 0.352. At that k the tip moves 0.317 mm, pinion ΔV is 37.5 N against 110.2 N lift-off, and NEMA 23 demand is 0.177 N m (DERIVED). These are for the Systems Engineer's requirement, not judged here.

(ii) Buckling and joints. Statics, load swept over azimuth in 5 deg steps, with W_stab 61.1 N (stabilizer less cheeks, plus bottom hardware and the lower half of the hanger):

| Check | Demand | Capacity | Margin | Tag |
|---|---|---|---|---|
| Strut buckling, no ring, K 1, L 750.47, E hot | 114.0 N compression (W+T+I+L) | 1911 N | 16.8 | DERIVED |
| Strut buckling, ring (L / 2) | 114.0 N | 7644 N | 67.1 | DERIVED |
| Socket bond pull-out | 135.1 N | 9444 N (45 × π 33.4 × 2.0) | 70 | DERIVED; allow ASSUMED |
| Cross bolt alone (bond failed) | 135.1 N | 1200 N (PLA socket bearing governs) | 8.9 | DERIVED; allow ASSUMED |
| Node bolts, tension | 270 N per node | 42.5 kN | 157 | DERIVED |
| Nut plate on PLA pocket | 1.12 MPa | 15 MPa (Z) | 13 | DERIVED; allow ASSUMED |

Slip: the bond is gap-free. A reversing load at the node moves between two PLA compression paths; lost motion is creep under 10.6 N, negligible.

(iii) Creep and softening. Sustained loads are the W tensions only. PVC 0.026 MPa, PLA arm 0.006 MPa, PLA hub 0.013 MPa, bond 0.002 MPa, against a 3 MPa PLA limit (DERIVED). PLA HDT 55 C against 35 C max gives 20 C margin. PVC DTUL is 70 C. Out of limits: direct sun or a closed vehicle (dark PLA reaches above 60 C). PVC E falls about 10 % at 35 C, and that is inside the band.

(iv) Clearances, analytic. Pipe radius drops 24.15 → 16.70 (+7.45). Each Y lies inside the run-7 strut cylinder of R 24.15 (+1.15 or more). Run-7 closest points mapped to strut, Y or pipe:

| Partner (g_min) | Run 7 | PVC (at least) | Where | Pose |
|---|---|---|---|---|
| anchor_a, _b (10) | 13.52 | 14.77 | bottom Y, 22 from node | start |
| descent_arm, _b, _c (10) | 45.04 | 46.29 | bottom Y | start |
| descent_stop, _b, _c (10) | 45.69 | 46.94 | bottom Y | start |
| descent_stop_post, _b, _c (10) | 47.70 | 48.95 | bottom Y | start |
| liftmotor_a, _b (10) | 128.02 | 135.47 | pipe | capture_end |
| roller_carrier_a, _b, _c (5) | 11.43 | 12.68 | bottom node face | all |

Node bolts and nuts lie outside the strut envelope and are not covered here. Bottom heads are under the stabilizer ring at r 128 and r 152; top nuts are on the ring top inside the box. The rebuild measures them. Ring clearances: not fitted.

(v) Cost and print time:

| Item | Qty | Cost USD | Print h | Tag |
|---|---|---|---|---|
| 1 in Sch 80 PVC, 10 ft stick (5 struts per stick at 562.5 cut) | 2 | 40 | | ASSUMED price |
| PLA, 2.07 kg net + 20 % waste | 2.5 kg | 50 | 83.6 | DERIVED mass; price and rate ASSUMED |
| Structural epoxy, 50 ml | 2 | 30 | | ASSUMED |
| M8 8.8 sets (×30 and ×60), M5 8.8 cross bolts | 12 + 12 | 15 | | ASSUMED |
| Steel flat 5 × 25, 0.3 m (6 nut plates) | 1 | 6 | | ASSUMED |
| Total | | about 141 | 83.6 (top 3 × 16.7, bottom 3 × 11.2) | |

Hanger set mass 4.72 kg (PVC 1.95, PLA 2.07, hardware 0.70) (DERIVED).

(vi) Length adjustment for squaring. Cut each pipe 562.47, which is nominal 568.47 less 2 × 3. That leaves a 3 mm seat gap per socket and ±6 mm per strut. To square:

1. Dry-assemble with all twelve sockets unbonded.
2. Set the stabilizer ring level and concentric to the ring axis (dial on the barrel band, rollers backed off).
3. Hold it with three spacer blocks.
4. Match-drill the M5 cross holes through the printed guide holes into each pipe.
5. Withdraw each pipe, bond it, and re-pin it.

After the bond: 0.5 mm steel shims under the bottom Y pad, and the roller eccentrics (±0.5) trim the barrel position.

## 5. Overlay key block

`step12.3_hanger/overlay_keys_candidate.yaml`, evaluated under the 12.3 layer; T12.3-3's failure function on it plus this file returns only "no human acceptance line".

| Key | Value | Unit | Status | Source |
|---|---|---|---|---|
| hanger.form | hexapod, 1 in Sch 80 PVC, PLA Y per node, 2 × M8, no ring | | DECLARED | Design Notes 26; section 2 |
| hanger.strut_od | 33.40 | mm | DECLARED | D1785 |
| hanger.strut_wall | 4.55 | mm | DECLARED | D1785 |
| hanger.youngs_modulus | 2758 | N/mm2 | DECLARED | D1784 12454 |
| hanger.pipe_density (new) | 1.40e-6 | kg/mm3 | DECLARED | D1784 |
| hanger.y_socket_bottom_top / _bottom (new) | 114 / 68 | mm | DERIVED | section 2 |
| hanger.y_socket_depth, y_socket_bore, y_socket_od (new) | 45, 33.8, 45.8 | mm | DECLARED | section 2 |
| hanger.length_adjust (new) | 3 | mm | DECLARED | 4 (vi) |
| hanger.pipe_length (new) | 568.473, expr strut_length - y_socket_bottom_top - y_socket_bottom_bottom | mm | DERIVED | 4 (i) |
| hanger.mass | 1.9484, expr strut_count π (od - wall) wall (pipe_length - 2 length_adjust) pipe_density | kg | DERIVED | no steel literal |
| hanger.end_fitting | PLA Y, bonded sockets + M5 cross bolt, captured nut plate, 2 × M8 | | DECLARED | section 2 |
| hanger.end_fitting_mass | 2.169 | kg | DERIVED | six Ys + M5s |
| hanger.top_node_mass | 0.30 | kg | DERIVED | nut plates + M8s; steel blocks and cheeks deleted |
| hanger.node_bolt (new) | 2 × M8 8.8 per node, positions as section 2 | | DECLARED | R-b |
| hanger.stiffness_joints | 17.086 | N/um | DERIVED | 4 (i) |
| hanger.roller_plane_factor (new) | 0.9714 | | DERIVED | six-DOF / formula |
| hanger.ring_stiffness_gain (new) | 1.00001 | | DERIVED | frame, pinned nodes |
| hanger.ring_fitted (new) | false | | DERIVED | section 3 |
| hanger.stiffness_struts | 0.338447 (expr unchanged) | N/um | DERIVED | re-set, PVC |
| hanger.stiffness_lateral | 0.351665, expr reads pipe_length, strut_od, strut_wall, youngs_modulus, stiffness_joints, roller_plane_factor | N/um | DERIVED | 4 (i) |
| hanger.stiffness_lateral_ring | 0.351669, same × ring_stiffness_gain | N/um | DERIVED | 4 (i) |
| stabilizer.stiffness_min | 0.10 PLACEHOLDER | N/um | ASSUMED | the orchestrator replaces it with the Systems Engineer's k_min; keep it ≠ 0.351665 |
| hanger.residual_stiffness_min | 0.139735 at the placeholder (expr unchanged) | N/um | DERIVED | recompute when stiffness_min is set |

Retired with the steel hanger: `hanger.joint_bolt`, `hanger.clevis_cheek_t`. `stabilizer.mass` 4.371 stands: the bottom M8 sets and nut plates (0.30) replace the bottom clevis cheeks (0.30).

Word count (script, tables excluded): 1187.

## Requirement and acceptance (triangle hanger, superseded)
