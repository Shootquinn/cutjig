# Keys merged (params merge 10, 12.6.6a wrap-up step 1)

Sources: the `# PARAMS-PENDING` constants in build_parts/pd_te_backcap.py, pd_te_drill_flange_6a.py, pd_te_psru_housing.py, pd_te_spider_out_6a.py, plus their shared module build_parts/te_6a_common.py (te_c0 thread, PLA density). Values copied from the builder constants (DECLARED unless noted). Each source field cites its builder constant and "12.6.6a merge 10". All writes are inside the te_ block; no non-te_ leaf changed (TE-P3, TE-P4).

| Key | Value | Status |
|---|---|---|
| te_flange.joint | {n 12, theta0 15.0, z -14.0, clr_d 6.6, spot_d 11.5, bear_r 125.5} | DECLARED |
| te_flange.plug | [10.25, 109.0, -12.0, 0.0] | DECLARED |
| te_flange.skirt | [118.0, 126.5, -24.0] | DECLARED |
| te_flange.skirt_fillets | [1.0, 5.0] | DECLARED |
| te_backcap.wall_r | [110.0, 118.0] | DECLARED |
| te_backcap.floor_z | [-132.0, -116.5] | DECLARED |
| te_backcap.floor_ir | 81.0 | DECLARED |
| te_backcap.skirt_r | 86.0 | DECLARED |
| te_backcap.skirt_bot_z | -217.0 | DECLARED |
| te_backcap.skirt_bore_d | 152.6 (builder SKIRT_BORE_R 76.3) | DECLARED |
| te_backcap.tube_end_z | -138.0 | DECLARED |
| te_backcap.lip | [73.2, 1.7] | DECLARED |
| te_backcap.lobe | [7.5, 5.0] | DECLARED |
| te_backcap.style | [5.0, 1.0] | DECLARED |
| te_backcap.lobe_junction_fillet | 3.0 | DECLARED |
| te_backcap.gusset | [24.0, 35.0, 4.0] | DECLARED |
| te_backcap.c1 | {n 12, theta0 0.0, below_end 69.93, bear_r 88.875, cb_d 11.5} | DECLARED |
| te_backcap.c2_port | {n 6, theta0 30.0, z -124.0, d 11.0} | DECLARED |
| te_psru.housing_screw | {n 6, theta0 0.0, z -64.9, r [99.0, 110.0], bear_r 114.2, clr_d 6.6, cb_d 11.5} | DECLARED |
| te_psru.housing_z | [-116.5, -40.2] | DECLARED |
| te_psru.housing_band_r | 103.0 | DECLARED |
| te_psru.housing_blank_r | 90.0 | DECLARED |
| te_psru.housing_thick | [97.0, -71.0, -58.2] | DECLARED |
| te_psru.spider_out_rim | [83.5, 92.0, -114.3, -102.3] | DECLARED |
| te_psru.spigot | [56.0, 66.575, -133.0, -114.3] | DECLARED |
| te_psru.spigot_fillets | [5.0, 0.5] | DECLARED |
| te_psru.spigot_gusset | [14.0, 16.0, 4.0, 6, 60.0] | DECLARED |
| te_psru.spigot_screw | {n 6, theta0 30.0, z -124.0} | DECLARED |
| te_style.edge_break (new section) | 1.0 | DECLARED |
| te_c0.rmin / rmaj / pitch / crest (new section) | 2.46662 / 3.05968 / 1.0 / 0.125 | MEASURED (CD Bearing Outer Race.step) |
| te_mass.pla | 1.24 g/cm3 | ASSUMED |
| te_mass.print_material | {default PLA, CF-PC [te_drill_flange, te_iris_bevel, te_psru_housing, te_pinion_drill, te_pinion_iris, te_planet_in, te_planet_out, te_sun_shaft, te_support_box]} | DECLARED (ruling A) |

That is 35 new keys. One existing key was changed and one existing value was extended:
- te_backcap.seam_deg went from 15.0 to 7.5. The old value belonged to the retired te_backcap_cup, so the builder value wins. Its only other readers are the retired cup, plate and spacer builders.
- te_mass.density gained PLA 1.24 (ASSUMED, catalogue).

Shared keys: te_flange.joint and te_psru.housing_screw are each named by two builders. The overlapping fields (n, theta0, z) agree, so each key holds the union of both builders' fields. No conflicts.

## Orphaned keys (not deleted)

These keys are read only by retired builders (pd_te_backcap_cup/plate, pd_te_ring_spacer_lower/mid, pd_te_dowel_barrel/ring_pin) or by build_parts/te_geo_backcap.py. te_geo_backcap.py builds the old cup, plate and spacer profiles and is still imported by te_geometry.py.

- te_backcap: bolt_hole_d, dowel_barrel_theta, dowel_ring_pin_d, dowel_ring_pin_hole_depth, lower_wall_r, shoulder_z, aft_t, plate_t, plate_floor_t, plate_bore_d, socket_d, socket_depth, spacer_lower_z, spacer_mid_z, wall_min, tool_overrun, bed_chamfer, bolt_csk.
- Still live through the release generator's hand-drill row and fastener table: dowel_barrel_d, dowel_barrel_z, dowel_barrel_hole_depth, bolt_n. See code hits.

## Records removed

`git rm` (already in HEAD fadb14c, which the orchestrator committed while this ran):
- parts_cache/topend/{te_ring_spacer_lower, te_ring_spacer_mid, te_backcap_cup, te_backcap_plate, te_dowel_ring_pin, te_dowel_barrel}.FCStd and .json
- parts_cache/topend/{te_ring_out, te_ring_in}.json
- output/topend/ STEPs of all eight

Also deleted: 8 untracked .FCBak files.

Deviations from the work order:
- **te_ring_out.FCStd and te_ring_in.FCStd are kept.** pd_te_psru_housing.py `cutter()` opens `parts_cache/topend/te_ring_out.FCStd` and `te_ring_in.FCStd` and copies their `teethTool` shapes; R-6A-1's gear rule compares the housing against them. Removing them breaks any housing rebuild (Designer Wave 2 may pocket or restyle the housing). te_assemble and TE-6A1 read only *.json, so these two FCStd without a json stay out of the assembly and the tests.
- **te_spider_in is kept.** The gameplan's 12.6.6a BUILD line says "B3 no merge (spiders turn at 0.375 and 1/6 of the sun), C2 folds into te_spider_out". C2 folds the inner barrel aft plate into te_spider_out, not te_spider_in. tests/probes/topend_6a_spec.json `merged` also omits te_spider_in. Its record, FCStd, STEP and fits are untouched.
- **te_dowel_ring_pin and te_dowel_barrel are removed.** topend_6a_spec.json `merged` lists them under te_psru_housing and te_backcap: the ring pins and the barrel dowels go away with B1 and C1.

## Material (coordinator addendum)

- Ruling A is now in params as te_mass.print_material.
- The release generator now reads te_mass.print_material for every printed part.
- Record-only edits; FCStd untouched, same as R-B6-7. Seven records changed their material field; mass_kg (part and instances), density_g_cm3 and mass_basis were recomputed (DERIVED):

| Record | Was | Now | mass_kg |
|---|---|---|---|
| te_carrier_out_top | PETG | PLA | 0.1408 |
| te_iris_flange | PETG | PLA | 0.4963 |
| te_spider_in | PETG | PLA | 0.4116 |
| te_planet_in | PETG | CF-PC | 0.1343 |
| te_planet_out | PETG | CF-PC | 0.3724 |
| te_sun_shaft | PETG | CF-PC | 0.3376 |
| te_support_box | PETG | CF-PC | 1.3305 |

- te_backcap and te_spider_out (PLA) and te_drill_flange, te_iris_bevel, the pinions and te_psru_housing (CF-PC) already matched the ruling.
- The builders still hard-code PETG: pd_te_carrier_out_top.py, pd_te_iris_flange.py, pd_te_planet_*, pd_te_sun_shaft.py, pd_te_support_box.py and pd_te_spider_in.py. A rebuild rewrites PETG into the record. Proposed fix (builder owner): read te_mass.print_material.

## Code hits and fixes

Grep excluded research/, results/ and .git. Fixes were applied to data lists only.

| Hit | Proposed fix | Applied |
|---|---|---|
| tests/probes/topend_fits.json: 24 fits on retired parts (cup and ring cyl/face 3, ring-spacer clips 3, ring-pin clips 6, planet-ring mesh_c3 8, sun-shaft bore 4) | Remove. Replacements for the Software Engineer: 8 planet / te_psru_housing mesh fits, sun-shaft bores through the housing tip circles and the te_backcap bore, housing OD in the te_backcap wall | Removed: 95 to 71 fits |
| release/topend/gen_topend_release.py PLAN | Retired ids out (6 prints, 2 dowels); te_backcap and te_psru_housing in; materials per ruling A; REASON/ORIENT/lead text updated; part() reads te_mass.print_material | Yes |
| gen_topend_release.py assembly steps A (cup, plate, spacers, rings, ring pins, barrel dowels), fasteners() (12 x M6 x 40 on PCD 221 and 12 cup nuts), hand-drill barrel dowel row | Rewrite for the one-piece cap, housing and radial printed-M6 joints: 12 flange, 12 C1, 6 housing and 6 spigot screws, ISO 7380. Process and geometry content, 12.6.7 owner | No |
| build_parts/te_assemble.py line 89 globs *.json, including *.build_log.json (te_backcap, te_drill_flange, te_psru_housing, te_spider_out) | Skip stems containing ".", as tests/test_topend.py records() now does | No (code) |
| gen_topend_release.py records() same glob ("records 33 of 30") | Same filter; cosmetic, since part() looks up PLAN ids only | No |
| tests/probes/probe_topend.py:741 cup/plate/spacer id tuple | Swap for te_backcap / te_psru_housing (Software Engineer) | No |
| tests/probes/probe_te_6a_local.py:31,33 neighbour lists | te_spider_in is a live part; no change | — |
| build_parts/pd_te_fastener_heads.py:49 and its record: te_nut_flange_* proxies "in te_backcap_cup" | Flange nuts retired by the radial joint; proxy list rebuild (geometry) | No |
| build_parts/te_geo_backcap.py, te_geometry.py: profiles for the cup, plate and spacers | Retire, or point at te_backcap (geometry) | No |
| pd_te_planet_out.py, pd_te_sun_shaft.py, pd_te_sun_bushing_upper.py: text references only | None | — |

## Release regenerated

- Sean's release/gen_release.py fails on import: KeyError 'top_ring_bridge'. Pre-existing since 50ae326 — the parts_cache/step8/top_ring_* records have no group in results/step8_print_time.json. Sean's file was not edited.
- Run through the scratch wrapper C:/Users/Quinn Morley/AppData/Local/Temp/claude/s/548801345784/scratchpad/run_gen_topend.py, which drops top_ring_* from RC.built_parts() in-process.
- `--dry-run` result: GEN_TOPEND_OK release/topend/_dryrun. There is no release/topend/print_list.md yet, so TE-6A1/6A2 read _dryrun. The real run still waits on missing records such as te_sun_bushing_lower.
- print_list.md: 14 printed parts, including te_backcap (PLA, 23.71 h) and te_psru_housing (CF-PC, 7.33 h). No retired id appears as a cache part. Top end 123.51 h (DERIVED).
- bom.md: built parts 18. te_backcap and te_psru_housing are in; te_dowel_ring_pin and te_dowel_barrel are out.
- The other _dryrun tables regenerated in the same run; TB ids shifted.

## Tests (silent)

- `pytest tests/test_topend.py -m s2 -q`: 16 passed.
- `-m s6a -k "6A1 or 6A2"`: 4 passed (TE-6A1, TE-6A2 and their controls).
- tests/test_params_bom.py: 211 passed, 2 failed. Both are P22 banned-language hits on "finger" in tests/probes/probe_topend_clash.py lines 21 and 396 (Software Engineer's file, not this merge).

## Follow-ups (Software Engineer code hits, step12.6.6a_se_tests.md)

- te_fast.box_nut_count: 24 -> 12 (DECLARED). The 12 flange nuts went with the radial printed-M6 flange joint (te_flange.joint). No script or test reads the key; the generator's fastener table now counts nuts on its own (Software Engineer item 3).
- te_backcap.ptfe_bottom_d is NOT changed (still [152.6, 168.0]); listed instead. The layout (step12.6.6a_engineer_layout.md line 72) gives [162.0, 184.0], r 81 to 92. Readers:
  - build_parts/pd_te_ptfe_washer.py line 33: live builder, and te_ptfe_washer is not a 12.6.6a part, so its bottom washer geometry would change on rebuild.
  - build_parts/te_geo_backcap.py lines 44 and 140: retired cup, plate and spacer path.
  - release/topend/gen_topend_release.py lines 293 and 363: cut-list text.
  Set the key when te_ptfe_washer is rebuilt in the same step, and re-export its STEP and record then.
- Orphaned, not deleted: the generator no longer reads te_backcap.bolt_n, te_backcap.dowel_barrel_d, dowel_barrel_z, dowel_barrel_l, dowel_barrel_hole_depth, dowel_barrel_theta and te_fast.flange_bolt_l. Their remaining readers are retired builders (pd_te_backcap_cup/plate, pd_te_dowel_barrel) and te_geo_backcap.py.
- release/topend/_dryrun/renders.md is left as it is until the style Engineer's re-render ends.
- Tests (silent): `pytest tests/test_topend.py -m s2 -q` 16 passed; `tests/test_params_bom.py` 213 passed.
- Ruled (orchestrator, 2026-12-11): te_backcap.ptfe_bottom_d set to [162.0, 184.0] (layout C2, DECLARED; was [152.6, 168.0]). The te_ptfe_washer FCStd, record and STEP stay stale until the style Engineer rebuilds it. `-m s2` 16 passed.
