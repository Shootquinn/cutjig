# Step 12.8: inner barrel C2 joint ligament and inner drill guide (Engineer, 2026-12-15)

## Corrections to the brief

1. The r 5 spigot junction fillet is on the spigot bore side (r 51 to 56), not on the barrel side. The spigot OD (r 66.575) meets the disc underside at a sharp corner. MEASURED on the pre-12.8 te_spider_out: 0.000 mm3 of spider inside r 66.6 to 70, z_F -119.5 to -114.31. So the barrel top could have reached z_F -114.3 without touching the fillet. The ruled change is built as ruled: junction r 0.5 (Quinn, superseding the brief's r 0.8), barrel top z_F -115.0.
2. The saw length in the brief (702.5) is stale. Since the BCTJ2 change, the inner barrel down end is at z_F -851.91 and params gave length 732.41. New length is 736.91 (MEASURED, model bbox), not 706.7.
3. Quinn's `DRILL GUIDE.step` has no stop face (MEASURED). It is an open ring OD D200, 91 tall, bore D153.0 through, with a 2.0 deep D154.18 relief at the top end. The 12 x D4.2 row is 69.93 below the relief floor (z 988.5) and 71.93 below the top face. The inner guide has a real stop: a 2.0 lip, ID D128, over the tube end.
4. Root drilling_templates.md (gen_release.py) also carried the C2 row ("4.5 below the top end ... 1.3 ligament", paper wrap). It is updated along with TD-09.

## Design change

| Item | Value | Tag |
|---|---|---|
| te_psru.spigot_fillets [0] junction r | 5.0 -> 0.5 | DECLARED (Quinn) |
| fillet foot | z_F -114.8 | DERIVED |
| inner barrel top | z_F -119.5 -> -115.0 (bbox ZMax -115.000) | MEASURED |
| inner barrel down end | z_F -851.91 (unchanged) | MEASURED |
| inner barrel length / saw | 732.41 -> 736.91 (29.01 in) | MEASURED |
| C2 hole row | z_F -124.0, D6.4, theta 30 + 60n (unchanged) | DECLARED |
| hole centre below barrel top | 4.5 -> 9.0 | DERIVED |
| end ligament (hole edge to tube end) | 1.3 -> 5.8 | MEASURED (bbox ZMax - (-124 + 3.2)) |
| barrel top to spider disc underside (z_F -114.3) | 0.7 axial | DERIVED |
| spider bore to barrel | 0.100 radial (distToShape) | MEASURED |
| te_spider_out volume / mass | 401581.19 -> 399877.445 mm3, 0.4958 kg PLA | MEASURED |
| te_barrel_in volume / mass | 996765.95 -> 1002893.939 mm3, 2.7078 kg | MEASURED |
| post root fillet landed | r 2.5 (as before) | MEASURED |

## Inner drill guide (new printed part)

Files: repo root `INNER DRILL GUIDE.step` and `INNER DRILL GUIDE.FCStd`. Builder: build_parts/pd_inner_drill_guide.py, a PartDesign Body made of a Revolution and 6 SubtractiveCylinders. Sentinel INNER_GUIDE_OK.

| Item | Value | Tag |
|---|---|---|
| OD | D187.2 (wall 23.5, as Quinn's D200 / D153 guide) | DECLARED |
| bore | D140.2 x 40 over the 139.7 tube (0.25 radial) | DECLARED |
| stop lip | 2.0 thick, ID D128; its underside (z 40) is the stop face on the barrel top end | DECLARED |
| guide holes | 6 x D4.2 radial, theta 30 + 60n, centres 9.0 below the stop face (z 31.0) | MEASURED (model faces) |
| size | 187.2 x 187.2 x 42.0, fits the XL 360 cube | MEASURED |
| volume / mass | 510788.6 mm3, 0.633 kg solid PLA | MEASURED / DERIVED (1.24 g/cm3) |
| reference xor | 0 mm3 (PartDesign Body against the OCCT reference) | MEASURED |
| STEP re-read volume | 510796.9 mm3 | MEASURED |

Print the lip face down on the bed, no supports. Use: slide the ring onto the barrel top end until the end touches the lip. Clamp, pilot D4.2 through the 6 holes, remove the ring, and open the holes to D6.4. The tube has no seam, so the clocking is free. The holes clock to the spider C0 threads at assembly.

## Records and text

- params.yaml: te_psru.spigot_fillets [0.5, 0.5]; te_barrel.in z [-851.91, -115.0], length 736.91; te_barrel.in_holes from_top 9.0. Each has its source string.
- build_parts/pd_te_spider_out_6a.py SPIGOT_F (0.5, 0.5), docstring; build_parts/pd_te_barrels.py text -119.5 -> -115.0.
- release/topend/gen_topend_release.py: C2_TUBE_HOLE_D 6.6 -> 6.4. TD-09 position is read from te_barrel.in, with method D4.2 pilot through INNER DRILL GUIDE opened to D6.4. Operations row updated to match.
- release/gen_release.py: C2 template row text (ligament from params, guide method).
- Regenerated: release/topend/* (TD-09, print_list TP-12 6.31 h, basement_hours), release/cut_list.md 736.91, release/bom.md and bom_purchased.md saw 736.91, release/drilling_templates.md.
- The lane 5 cut list text in research/quinn/cr_scratch/step12.7_lane5_drill_tubes.md item 24 is superseded by this report (saw 736.91, 9.0 below the top end, guide).

## Checks

| Run | Result |
|---|---|
| pd_inner_drill_guide | INNER_GUIDE_OK (single valid solid, 6 holes on z 31.0, xor 0) |
| pd_te_spider_out_6a (saved FCStd moved to parts_cache/topend/te_spider_out.20261215-pre12.8.FCBak, so the parent full build ran, then the 6a and style passes) | STEP8_PD_OK x3, TE_C3_RECORD_OK, TE6A_RECORD_OK x2, clipped checks keep_xor 0.0 / ref_xor 0.0; 157 s |
| pd_te_barrels (STEP8_PD_REBUILD=1) | STEP8_PD_OK x3, TE_B2_RECORD_OK x3 (out and sleeve volumes unchanged) |
| te_export_step | TE_EXPORT_OK te_spider_out, te_barrel_in, te_barrel_out, te_barrel_sleeve |
| neighbour check (common > 1e-3 mm3 = overlap) | te_spider_out and te_barrel_in against te_backcap, te_ptfe_washer (aft, bottom, sun_upper), te_barrel_sleeve, te_barrel_out, te_psru_housing, 6 C2 screw solids (ISO 7380 M6 x 12 heads D10.5 x 3.3 on the barrel OD, shanks D6 to r 57.85), and each other: 33 pairs, 0 overlap (MEASURED). C2 shank in the spider C0 threads: 0.000 mm3 |
| te_assemble (TE_ASM_REBUILD=1) | TE_ASM_OK 284 links, join_dz 1832.390, jig_with_topend 99 + 284 links, ring underside plane 0.000000 over 5 poses. Preflight divergences were only te_barrel_in (volume, length 736.91) and te_spider_out (volume) |
| root jig_with_topend.FCStd / .step (start pose) | ROOT_PATCH_OK: te_spider_out and te_barrel_in shapes replaced at z + 1832.39 (barrel z_S 980.48 to 1717.39), 380 objects, STEP 151.8 MB re-exported |
| gen_release / gen_topend_release | GEN_RELEASE_OK; GEN_TOPEND_OK (TD-09 D6.4, 9.0 below z_F -115, guide method) |
| release_check | 0 failures, exit 0 |
| pytest tests/test_topend.py -k "TE_L or TE_6A or TE_B2 or barrel or spider" | 39 passed |
| pytest tests/test_release_check.py tests/test_release_plan.py | 49 passed |

No all-pairs sweep was run. No renders were made.
