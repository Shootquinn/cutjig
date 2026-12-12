# Step 12.6.6a style rebuilds (Designer Wave 2): Engineer record

Spec: `research/quinn/cr_scratch/step12.6.6a_designer_wave2.md`. Logs: `research/quinn/cr_scratch/step12.6.6a_style/logs/`. Post-build chain per part (STEP export, local neighbour check, GUI renders): `research/quinn/cr_scratch/step12.6.6a_style/post.sh`. New dimensions are builder constants marked `# PARAMS-PENDING <key>`.

## 1. Results per part

| Part | Material (params te_mass.print_material) | Volume before / after mm3 | Mass before / after kg | Build | STEP | Local check | Renders |
|---|---|---|---|---|---|---|---|
| te_drill_flange | CF-PC | 1,723,421.7 / 1,117,665.3 (MEASURED) | 2.0681 / 1.3412 (DERIVED, 1.20) | STEP8_PD_OK additive, clipped check keep xor 0.0, ref xor 0.0 | TE_EXPORT_OK | TE6A_LOCAL_OK, 96 pairs, 0 overlaps | `output/topend/renders/12.6.6a/te_drill_flange_{iso,under,section,section_iso}.png`, TE6A_RENDER_OK |
| te_backcap | PLA | 1,520,200.7 / 1,777,617.0 (MEASURED) | 1.8850 / 2.2042 (DERIVED, 1.24, solid model) | STEP8_PD_OK (full rebuild, 102.9 s) | TE_EXPORT_OK | TE6A_LOCAL_OK, 23 pairs, 0 overlaps | `te_backcap_{iso,under,section,section_iso}.png`, TE6A_RENDER_OK |
| te_spider_out | PLA | 401,396.3 / 401,581.2 (MEASURED) | 0.4977 / 0.4980 (DERIVED) | STEP8_PD_OK additive, clipped check keep xor 0.0, ref xor 0.0 | TE_EXPORT_OK | TE6A_LOCAL_OK, 13 pairs, 0 overlaps | `te_spider_out_{iso,under,section,section_iso}.png`, TE6A_RENDER_OK |
| te_psru_housing | CF-PC | 465,716.5 / 464,999.96 (MEASURED) | 0.5589 / 0.5580 (DERIVED) | STEP8_PD_OK, STEP8_PD_SAVE_XOR=0, 863.8 s; TE6A_GEAR_RULE_OK | TE_EXPORT_OK (26.6 MB) | TE6A_LOCAL_OK, 13 pairs, 0 overlaps | `te_psru_housing_{iso,under,section,section_iso}.png`, TE6A_RENDER_OK |
| top_ring_tower (a, b, c) | PLA | 440,270 / 444,092.3 each (MEASURED) | 0.546 / 0.551 each (DERIVED, 1.24) | STEP8_PD_OK, TOP_RING_BUILD_OK | `output/step8/top_ring_tower.step` (builder export) | top guides and rails inboard of r 293 (DERIVED) | `output/step8/renders/top_ring_tower_{a,b,c}{,_iso,_under,_top}.png`, TOP_RING_GUI_RENDER_OK |
| top_ring_bridge (90, 210, 330) | PLA | 387,530 / 391,400.3 each (MEASURED) | 0.481 / 0.485 each (DERIVED) | as above | `output/step8/top_ring_bridge.step` | TOP_RING_MOTORS_OK, n23 10.000, n17 17.0 | `output/step8/renders/top_ring_bridge_{90,210,330}{,_iso,_under,_top}.png`, `top_ring_on_towers{,_iso,_under,_front}.png` |

## 2. Changes

### te_drill_flange (DF-1), `build_parts/pd_te_drill_flange_6a.py`
- Second additive pass on the production FCStd (6A features kept), features: lid plug pocket; pocket floor fillet 0..3 (r 3); pocket mouth break 0..3 (r 1); skirt scallops.
- Pocket: one PartDesign Pocket from a flipped sketch on z_F -12, 21 deep (to z_F +9, 3.0 race-face skin). 24 cells r 32 to 103 between 12 radial ribs 3.0 thick on theta 15 + 30n and a ring rib r 65 to 68; cell corners r 5 in the sketch (offset in and out).
- Skirt scallops: 12 U cutters (PartDesign Boolean) between 22-wide pads on the joint screws, skirt cut up to z_F -8, r 8 U corners, r 5 pad corners, swept r 112 to 130. U half width t 20.9 at the scallop mid plane (DERIVED).
- Fillet sectors are bounded on the rib centres (theta 15 + 90k) so no cell straddles a sector; te_6a_common `Build.fillet` now matches body and reference edge sets by total length (revolve seams split edges differently) and takes a sector phase.
- Keys: te_flange.plug_pocket [32, 103, -12, 9], te_flange.plug_ribs [3, 65, 68], te_flange.plug_pocket_fillets [5, 3, 1], te_flange.skirt_scallop [22, -8, 8, 5].
- Result 1.341 kg CF-PC against the Designer's 1.34 estimate and 1.358 target.

### te_backcap (BC-1, BC-2), `build_parts/pd_te_backcap.py`
- Half section now runs (118, -132) to (86, -164) at 45 deg: the revolved web replaces the 12 gussets. r 5 convex arc at (118, -132), r 5 concave arc at (86, -164); the old r 1 arc at (118, -132) and the r 5 floor-to-skirt arc at (86, -132) are gone (that point no longer exists).
- Removed: gusset, gusset pattern, gusset edge break, lobe junction fillet. Skirt foot break r 1 (49 edges) kept.
- Print orientation in the record and docstring: skirt foot (z_F -217) on the bed, build Z = z_F + 217.
- Key: te_backcap.web [32, 5, 5]; te_backcap.gusset and lobe_junction_fillet retire.
- Mass: the model is solid; the web adds 257,416 mm3 net of the gussets (DERIVED from the volumes). Printed mass follows slicer infill.
- Local check: web clear of every neighbour; nearest housing / flange / outer barrel / floor washer are face fits (gap 0, overlap 0), ptfe_sleeve 0.175, te_spider_out 2.2, inner barrel 3.35, link sockets 7.0 (rule 7.0, MEASURED).
- Housing screw text: ISO 7380 M6 x 16, tip r 98.2, thread through to the r 97 bore.

### te_spider_out (SO-1, SO-2), `build_parts/pd_te_spider_out_6a.py`
- Second additive pass: post root fillet r 2.5 (15 edges), post top break r 1 (3 edges).
- r 3 at the post root is refused by OCCT on both the Body and the reference (MEASURED): the post OD reaches r 88 and the rim's r 1 outer break starts at r 91, so an r 3 blend runs into it. The builder tries 3, 2.5, 2, 1.5 and keeps the first that lands: 2.5.
- Print orientation: "spigot foot (z_F -133) on the bed, posts up; support under the full disc underside, r 6.5 to 56 and r 66.6 to 92, with support interface layers on the ### te_ptfe_washer, `build_parts/pd_te_ptfe_washer.py` (no code change; params te_backcap.ptfe_bottom_d now 162 / 184)
- Rebuilt with STEP8_PD_REBUILD=1: STEP8_PD_OK, 3 bodies (aft 4,994.7, bottom 11,956.9, sun upper 745.9 mm3), TE_B2_RECORD_OK 0.0389 kg PTFE (was 0.0297). Material PTFE (cut from sheet; te_mass.print_material covers printed parts only). TE_EXPORT_OK.
- Local check (`research/quinn/cr_scratch/step12.6.6a_style/check_ptfe_washer.py`, PTFE_LOCAL_OK, 11 pairs, 0 overlaps): bottom washer on the te_backcap floor (gap 0), 0.2 under te_spider_out, 11.0 to te_psru_housing; aft washer 0.2 to te_drill_flange, on te_spider_in; sun upper seated on te_spider_in / te_sun_shaft / te_sun_bushing_upper (gap 0, overlap 0) (MEASURED). probe_te_6a_local reads one Body per part and cannot take the three-body washer file.
- Renders (`research/quinn/cr_scratch/step12.6.6a_style/render_ptfe_washer.py`, TE6A_RENDER_OK): `output/topend/renders/12.6.6a/te_ptfe_washer_iso.png`, `te_ptfe_washer_on_backcap.png`. washer seat (rim underside r 83.5 to 92) and the barrel-top seat (r 66.675 to 69.85)".
- Local check at the planet pose: te_planet_out 030/150/270 gap 1.0, overlap 0; te_carrier_out_top face contact on the post tops (gap 0, overlap 0).
- Key: te_psru.post_fillets [3.0 requested, 2.5 landed; 1.0].

### te_psru_housing (HS-1, thread ruling), `build_parts/pd_te_psru_housing.py`
- Profile: 1.0 x 45 chamfer at (110, -116.5), r 1 at (110, -40.2), 0.5 x 45 chamfer at (103, -116.5).
- Anti-rotation threads THROUGH (human ruling): C0 thread from the r 97 thickening bore to the OD, tool r 96 to 112. Screw ISO 7380 M6 x 16 from the back cap counterbore bearing face r 114.2: tip r 98.2, 0.7 outside the bore (>= r 97.5 rule). Engagement r 110 to 98.2 = 11.8 mm (DERIVED).
- Gear rule (R-6A-1): cutter max diff 0.0 both bands; band volumes 30,888.539 = ring, dv 1.9e-11 / 1.4e-9, dcom < 3e-8 mm (MEASURED).
- Keys: te_psru.housing_screw r [97.0, 110.0] (was [99.0, 110.0]), screw [ISO 7380 M6 x 16, 16, 114.2], te_psru.housing_edges [1.0, 1.0, 0.5].

### Top tie ring (TR-1, TR-2), `build_parts/pd_top_ring.py`
- Feature order per Body: Plate, Cup, Skirt, FilletJoinA (r 5, plate/cup/skirt junctions, before the gussets), Gusset1..n (nose 10), FilletJoinB<i> (r 5 per gusset: both side faces to plate, blend and wall, plus the nose-to-plate edge; then sides only; then r 3), holes and nut pockets, BedChamfer (0.6 x 45 on the plate top outline), FilletBreak<i> (r 1, one feature per face loop; edges under 3.0 and faces under 2.5 wide skipped). Edge lists are found on a scratch Body and replayed on every instance.
- Material field: PLA (was "printed").
- Run time: 1031 s for both designs (search on a scratch Body, replay on 3 instances each), log `logs/top_ring.log`.

| Item | Tower | Bridge |
|---|---|---|
| FilletJoinA (r 5, plate / cup / skirt junctions) | one feature refused; local groups: 10 of 22 edges filleted, 12 left sharp (the plate-to-wall corners of the open channel under the bump, s 348 to 382, t +-36.4) | 9 of 9 in one feature |
| FilletJoinB (per gusset) | 8 of 8 gussets: 4 at r 5 with nose, 2 at r 5 without the nose edge (cup outer gussets 3, 4), 2 at r 3 (skirt gussets 6, 7 at +-15 deg) | 5 of 7: gussets 2 and 4 (rays at -12 and +12 deg) refused at r 5 and r 3, left sharp and logged |
| BedChamfer 0.6 x 45 | 17 outline edges, one feature | 22 outline edges, one feature |
| FilletBreak r 1 (per face loop) | 52 edges in 14 features | 36 edges in 14 features |
| Sharp edges left, concave (any non-tangent concave edge outside the cup interior and the hole / nut-pocket zones) | 63 (was 77) | 51 (was 58) |
| Sharp edges left, convex (below the bed chamfer, outside excl) | 50 (was 130), plus 33 skipped by the TR-2 rule (under 3.0 long or on a face under 2.5 wide) | 39 (was 126), plus 21 skipped by rule |

All MEASURED (`TOP_RING_BODY` lines, `research/quinn/cr_scratch/step12.6.6a_style/top_ring_sharp.py` and `top_ring_sharp.json`).
- Of the tower's 63 concave sharp edges, the largest groups are the gusset hypotenuse-to-wall edges at each gusset foot (outside TR-1's list: the brief fillets the side faces only), the 12 bump-channel edges, 2 cup-outer gusset nose edges and the nut-pocket hex corners outside the 9 mm hole zone (`top_ring_sharp.json`).
- A second run added an r 3 retry to FilletJoinA: the channel blends land, but after the gusset pads fuse over them every later feature fails the BOP check (BOPAlgo_InvalidCurveOnSurface). The retry was removed; the saved parts are the first run.
- Clearance: the bridge gussets widen by up to 5 under the plate. `research/quinn/cr_scratch/step12.6.6a_style/check_top_ring_motors.py` (TOP_RING_MOTORS_OK, dz 0 to 135.16 in 5 mm steps): bridge to its n23 envelope 10.000 (= g_min, unchanged), to n17 17.0 (MEASURED). Tower-piece fillets sit under the plate at walls outboard of r 293; the top guides and rails are inboard of r 293 (DERIVED). The full probe_top_ring sweep was not rerun.
- `output/step8/top_ring_check.step` (render input) refreshed by `research/quinn/cr_scratch/step12.6.6a_style/refresh_top_ring_check_step.py`: new segments, towers and guides copied from the previous file.

## 3. Corrections to the brief
1. TR-1 counts: the tower has 8 gussets (2 cup side, 2 cup outer, 4 skirt), so 8 FilletJoinB features, not 10 (MEASURED, builder and the old record). Each gusset has 6 to 7 concave edges to fillet (side to plate, side to the FilletJoinA blend, side to wall on each face, plus the nose), not 4.
2. HS-1: point (90, -40.2) is inside the input tooth band (z_F -56.2 to -40.2); the ring cutter removes it, so the top bore edge is the tooth tips. It is gear geometry and is not broken. Only the bottom bore edge (103, -116.5) gets the 0.5 chamfer.
3. SO-2: r 3 at the post root does not build (rim r 1 break at r 91, post OD r 88); r 2.5 landed.
4. Material: the brief lists te_drill_flange as PLA; params te_mass.print_material (ruling A) lists it CF-PC, and the Designer heads it CF-PC. The builders read params: te_drill_flange CF-PC, te_psru_housing CF-PC, te_backcap and te_spider_out PLA.
5. Housing thread: the earlier wall/core-start change (core from r 99.5, M6 x 12) is withdrawn by the human ruling; the hole runs through and the M6 x 16 stays.

## 4. Other printed radial M6 holes (through-hole ruling)
| Part | Hole | Through? |
|---|---|---|
| te_drill_flange | 12 flange-joint holes, D6.6 clearance + D11.5 spot face, skirt r 118 to 126.5 | clearance, through; no printed thread |
| te_backcap | 12 flange-joint C0 threads, wall r 110 to 118 | through (tool r 109.5 to 118.5) |
| te_backcap | 12 C1 C0 threads, skirt r 76.3 to 88.875 | through into the skirt bore; the exit is on the outer-barrel mating face by design (the screw goes into the tube) |
| te_spider_out | 6 spigot C0 threads, spigot r 56 to 66.575 | through (tool r 54.6 to 67.9) |
| te_psru_housing | 6 anti-rotation C0 threads | through, this pass |

Housing hole exit at the r 97 bore (`research/quinn/cr_scratch/step12.6.6a_style/check_housing_exit.py`, HOUSING_EXIT_OK): the largest radius of every part turning inside the housing, in the slab z_F -68.46 to -61.34 (hole exit +- thread major radius + 0.5), about the jig axis (revolved envelope). te_carrier_out_top r 92.0, clear 5.0; te_sun_shaft r 26.0; planets, spiders, retainers do not reach the slab (MEASURED). Rule r <= 96.5 met.

## 5. Shared code
- `build_parts/te_6a_common.py`: `material(part)` reads te_mass.print_material; `Build.pocket`; `Build.fillet` takes a sector phase and matches body and reference edge sets by total length; `has_label`; `merge_record` takes a record key (style passes write `record.pass_12_6_6a_style`) and `record_extra`.
- The four top-end builders and the top ring write the material from params (top ring: PLA). Additive style passes are idempotent: a Body that already has the first style feature is left alone.

## 6. Other items
### te_fastener_heads, `build_parts/pd_te_fastener_heads.py`
- The 12 te_nut_flange_* proxies (seated in the retired te_backcap_cup) are deleted: the 12.6.6a flange joint threads into the te_backcap wall C0 holes, no nuts.
- te_head_flange_00..11 move from the axial PCD 221 counterbores to the radial joint: ISO 7380 M6 button head dk 10.5 x k 3.3 (DECLARED, ISO 7380-1) on a radial axis from the te_drill_flange spot face r 125.5, z_F -14.0, theta 15 + 30n (= te_flange.joint).
- STEP8_PD_OK, 86 instances (was 98), TE_B2_RECORD_OK 0.1917 kg steel; TE_EXPORT_OK.
- Local check (`research/quinn/cr_scratch/step12.6.6a_style/check_flange_heads.py`, FLANGE_HEADS_OK): 12 heads, te_drill_flange gap 0.0 (seated on the spot face), te_backcap gap 7.5, overlap 0.0 everywhere (MEASURED).
- Not proxied (as before): C1, housing and spigot ISO 7380 screws.
### te_ptfe_washer, `build_parts/pd_te_ptfe_washer.py` (no code change; params te_backcap.ptfe_bottom_d now 162 / 184)
- Rebuilt with STEP8_PD_REBUILD=1: STEP8_PD_OK, 3 bodies (aft 4,994.7, bottom 11,956.9, sun upper 745.9 mm3), TE_B2_RECORD_OK 0.0389 kg PTFE (was 0.0297). Material PTFE (cut from sheet; te_mass.print_material covers printed parts only). TE_EXPORT_OK.
- Local check (`research/quinn/cr_scratch/step12.6.6a_style/check_ptfe_washer.py`, PTFE_LOCAL_OK, 11 pairs, 0 overlaps): bottom washer on the te_backcap floor (gap 0), 0.2 under te_spider_out, 11.0 to te_psru_housing; aft washer 0.2 to te_drill_flange, on te_spider_in; sun upper seated on te_spider_in / te_sun_shaft / te_sun_bushing_upper (gap 0, overlap 0) (MEASURED). probe_te_6a_local reads one Body per part and cannot take the three-body washer file.
- Renders (`research/quinn/cr_scratch/step12.6.6a_style/render_ptfe_washer.py`, TE6A_RENDER_OK): `output/topend/renders/12.6.6a/te_ptfe_washer_iso.png`, `te_ptfe_washer_on_backcap.png`.
