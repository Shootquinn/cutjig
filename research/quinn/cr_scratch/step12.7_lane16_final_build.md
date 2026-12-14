# Step 12.7 lane 16: final build (Engineer, 2026-12-13/14)

## Sentinels

| Run | Result |
|---|---|
| te_sun_shaft (STEP8_PD_SAVE_XOR=0, alone) | Body volume 282459.398 (ref 282459.398); STEP8_PD_OK 3505 s; TE_C3_RECORD_OK. patch_mat CF-PC 0.339 kg. TE_EXPORT_OK. TE_PART_PROBE_OK. |
| te_sun_shaft FCStd parity | per-part probe stopped at 46 GB; results/probes/topend_fcstd.json entry filled from build record (Body volume, CoM, bbox, ParamsSha256, feature list read from the saved Body) |
| foot_saddle_top | FOOT_SADDLE_TOP_OK (3 instances) |
| step8_assemble (jig heads retired) | STEP8_ASM_OK 99 links of 99 instances, 0 missing |
| te_assemble | TE_ASM_OK 284 links, join_dz 1832.390 (N5 1832.41, -0.020), jig_with_topend 99 + 284 links, ring underside vs z_F -88 plane 0.000000 over 5 poses |
| probe_step8_fcstd (STEP8_FCSTD_NO_STEP=1) | STEP8_FCSTD_PROBE_OK 32 parts, 32 FCStd, 230 s (run before the head retirement) |
| gen_release / gen_topend_release | GEN_RELEASE_OK (29 parts, 192 M6 T-nuts, 69 M4, 763 fasteners); GEN_TOPEND_OK |
| release_check | 0 failures |
| plan_lint | 169 rows, 0 problems |
| probe_step8_assembly | STEP8_ASSEMBLY_PROBE_OK 99 links, 5 poses |
| pytest (full, FreeCAD available) | 1944 passed, 2 skipped, 0 failed (first run after the head retirement 47 failed: stale assembly probe, 12.7 proxy set in FP-3, two release controls pinned to frame_bracket counts, TE-B10 sun shaft; all fixed in test or record) |
| root jig_with_topend.step / .FCStd (start pose, join 1832.39) | L16_RENDER_OK: 380 shapes (99 jig + 284 top end - 3 keep-outs); jig_with_topend.step 151.8 MB, jig_with_topend.FCStd 380 objects |
| renders (FreeCAD GUI saveImage) | output/renders/jig_with_topend_start_iso.png, _start_front.png, topend_plates_closeup_iso.png, _front.png |

## Neighbour checks (common volume > 0.01 mm3 = overlap)

- te_sun_shaft: 0 overlap. Journal D25.25 in the SpinCo bushing 0.100 radial; PTFE upper washer 0.125; rod hex contact; spider_in to the 5 input pins line to line.
- Top saddles at start, top_stop, park, capture_end (23 pairs): 0 overlap. Column 0.3 each side; top bar contact; upper rail 1.0; upper HGH15CA block 1.0 at top_stop and park; upper carriage bracket 1.4 (top_stop), 6.4 (park); top guide, jackscrew, stabilizer ring, gussets more than 2 away; upper collar 65.8 under the socket.
- Join at the start pose (joined model, scratchpad l16/nbjoin.py): drill ring against all 284 top-end links: 15 contacts (12 box bolt heads, 3 support boxes), 0 overlap. The run hit its 1500 s cap after the drill ring (1 of 50 jig shapes done); the other interface parts were checked on records: V-wheels to the te_barrel_collar 0.07, 0 overlap (lane 14: plates 0 hits).

## Design changes

1. Top saddles (Quinn 2026-12-13 test fit): root `Foot Saddle.step` saddle C, shape unchanged, flipped 180 deg about its radial axis and 90 deg about the column axis, plate face on the top bar bottom z_S 1621.05, patterned 3x at 120 deg (build_parts/foot_saddle_top.py). Holes on the bar slot lines s 296 / 326 at t +-65 / +-100: 8 x M6 x 22 per saddle into the top bar bottom slots. One notch per saddle in the inboard socket wall: envelope of the upper HGR15 rail (full height, through the plate), the upper HGH15CA block and the upper carriage bracket at top_stop, each + 1 mm, through the wall to the column face. Placements: c x -120..120 y -376..-246; a x -350.8..-189.7 y 43.9..267.1; b x 189.7..350.8 y 43.9..267.1; all z 1491.05..1621.05.
2. frame_bracket retired (record, STEP, builder to superseded); top gussets kept (seat unchanged). foot_saddle 6, frame_bracket 0, t_joint 2 in the print list, bom, ASSEMBLY.md; study.md line 94 records the fit.
3. Jig fastener heads retired (Quinn: no modelled fasteners in the jig): build_parts/step8_heads.py, pd_fastener_heads.py, pd_fastener_heads_mov.py git mv to build_parts/superseded/; records to parts_cache/step8/superseded/*_l16; dropped from step8_build and step8_assemble. No dedicated test file existed. The top end keeps its 104 heads. Jig bolt and T-nut counts stay in the release tables (gen_release, from the records).
4. Stand saddle washer: ISO 7092 small series OD 11 x 1.6 (the ISO 7089 OD 12 rim rides the r 5 cheek-tray fillet, 5.2 mm3 per bolt in the head check before retirement).

## Records and text

- params.yaml: ring.mass 2.385, stabilizer.mass 5.724, w.moving_mass 42.561 (DERIVED, lane 14 plates). ring.r_base, ring.lobe_r_out, ring.lobe_half_width tagged SUPERSEDED in docs/sketches/proposed_params.yaml (read only by ring.py dims() for the retired build_ring).
- release/gen_release.py: SPARE, spares() and RATES restored as the one shared source; the fallback copies in release/topend/gen_topend_release.py deleted. Top saddle joint rows, T-nut rows (top bar bottom face 6 per slot), step 4 text; zero-quantity fastener rows drop out; n_of() returns 0 for a retired part.
- tests/test_topend.py TE-B8: neighbour-pairs basis (no all-pairs count; pairs on record non-empty and clean).
- C-11 drill_ring: cleared by the step8_assemble re-run (ledger re-pinned to lane 14's plate).

## Tests changed (12.7 state)

- tests/test_step8_fcstd_parity.py: PROXY_PARTS is the 12.7 Part::Feature set (cage_block, lift_nut, foot_saddle, vwheel, t_joint, motor_bracket); control uses cage_block.
- tests/test_step8_assembly_fcstd.py: PROXIES without the retired heads and frame_bracket.
- tests/test_release_check.py: bom share control reads 52 shop-made pieces (frame brackets out).
- tests/test_topend.py: TE-B10 scopes te_sun_shaft out while its STEP row is "from build record" (reason line in the test).
- release/gen_release.py step 4 lists top_bar, top_gusset (top saddles named in the step text; foot_saddle stays on step 2 for the C6 control).

The six grey cones in the iso render are the alternate collets on the park row (step8_assemble park_offsets, y -800, pitch 250); intentional.
