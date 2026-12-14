# Step 12.7 lane 8: top end, planet thrust washers PTFE, SpinCo sun bushing

## Corrections to the brief

1. You can't seat the flange on the spider TOP face. The aft PTFE washer (te_ptfe_washer_aft, ID 20.5, OD 60, z_F -14.20 to -12.20) sits on that face, with the te_drill_flange underside above it. A trial flange solid D41.275 x 3.175 on -14.20 overlapped the aft washer by 1658.6 mm3 and te_drill_flange by 808.6 mm3 (MEASURED, scratchpad l8/nb_flange.py). The fix is a flange recess D41.5 x 3.2 cut into the spider top face (floor -17.40). The flange top lands at -14.225, 0.025 under the face, so the aft washer stays on the spider.
2. The sleeve can't be cut to the full spider thickness of 12. With the flange in the recess, 12 overall would put the sleeve end at -26.225, which is into the upper PTFE washer (top -26.20). The cut is overall 11.8 (DERIVED): flange 3.175 + sleeve 8.625. The sleeve end sits at -26.025, 0.175 above the spider underside, so a +/-0.15 hacksaw/file error stays clear.
3. The journal can't run to the spider top. Its top is -14.70 (DERIVED), 0.5 (te_sun.journal_top_gap) under the aft PTFE washer underside. Running it to -14.20 would make it rub the washer. Engaged length is 11.3 of the 11.8 bore.
4. The press bore D31.85 (DECLARED) is 0.02..0.05 larger than the catalogue OD 31.80..31.83 (DECLARED), so as drawn it is a slip fit. It becomes a press only if the PLA hole prints undersize, as printed holes usually do. The bore was kept at D31.85.
5. The bushing now presses in from the top, so the press lead-in moved from the underside mouth to the bore mouth on the recess floor (-17.40). Spider print orientation flipped to underside down: the recess and bore open upward and the pin-hole roofs bridge D16.

## What changed

| Item | Result |
|---|---|
| te_thrust_washer (16) | make cut, material PTFE, stock "PTFE sheet on hand", no purchase. Rebuilt; STEP8_PD_OK, TE_B2_RECORD_OK. Volume 7156.548 mm3 (MEASURED), mass 0.0157 kg at PTFE 2.2 g/cm3 (DERIVED; was sintered bronze). Geometry unchanged. |
| te_sun_bushing_upper | SpinCo SAE 841 flanged 1 x 1-1/4 x 1 in. Modelled ID 25.45 (catalogue min), OD 31.815 (mid), flange 41.275 x 3.175, overall 11.8, z_F -26.025..-14.225. Rebuilt; volume 5102.180 mm3 (MEASURED), mass 0.0357 kg (DERIVED, 7.0 g/cm3). The record includes the cut instruction: Quinn cuts the 25.4 sleeve to 8.625 under the flange (overall 11.8) with a hacksaw, files the end square and deburrs the bore. |
| te_spider_in | Bore D31.85 runs through the spider. Recess D41.5 x 3.2 in the top face. The old D30 x 7 counterbore and D20.5 rod bore are gone (the D31.85 bore clears the rod). Lead-in on the recess-floor mouth. Rebuilt; volume 327203.910 = reference (MEASURED). The record material was re-patched to PLA after the build (the c3lib record writes PETG): mass 0.4057 kg at 1.24 (DERIVED). |
| te_sun_shaft | Builder changed: "journal fit" is now an additive Revolution (Refine off) with journal D25.25 = 25.45 - 0.2 (DERIVED), from inside the hub below -27.20 up to -14.70, bore D19.5 carried up, 0.5 x 45 lead-in at the top. Running clearance in the bushing is 0.20..0.23 diametral (DERIVED). The c3lib additive path removes material only, so this change needs STEP8_PD_REBUILD=1. Standalone OCCT check on the base profile: journal tool 2536.584 mm3 valid, fused body 1 solid (MEASURED). **NOT REBUILT, see blocker.** |
| params.yaml | te_psru.thrust_washers: source string only (PTFE from sheet). te_sun.bushing_upper_id 25.0 -> 25.45. te_sun.bushing_upper [25,30,7] -> [25.45, 31.815, 11.8]. New keys te_sun.bushing_upper_flange [41.275, 3.175], te_sun.bushing_upper_bore [31.85, 41.5, 3.2] and te_sun.journal_roof_z -14.2. journal_clear (0.2) and journal_top_gap (0.5): value unchanged, sources rewritten. These keys were left alone: te_sun.journal_top_d 25.0 and clear_z_top -19.20 are stored in the planet and spider_out slices, and changing them would force gear rebuilds. |
| tests/probes/topend_fits.json | The face fit now pairs the aft PTFE washer with the sun shaft (te_ptfe_washer_aft over te_sun_shaft) at te_sun.journal_roof_z, gap 0.5. Two clip-fit notes updated. |
| release/topend/gen_topend_release.py | PLAN rows for the bushing and the thrust washers updated (the dry-run basis). The release tables are not regenerated. |
| STEP | te_thrust_washer, te_sun_bushing_upper, te_spider_in re-exported (TE_EXPORT_OK). results/probes/topend.json refreshed for those three (TE_PART_PROBE_OK). |

## Neighbour checks

- Flange-on-top trial: overlaps listed in correction 1. The recess design comes from that result.
- Journal extension D25.25 x (-19.20..-14.20) against neighbours (MEASURED): te_rod 0.512 clear, te_drill_flange 2.2 clear, aft PTFE washer touching only at the trial top -14.20. The design top at -14.70 gives 0.5.
- The post-build neighbour run (scratchpad l8/nb.py: spider_in, bushing and sun shaft against PTFE washers, drill flange, rod, input pins, thrust washers, backcap, retainers) was not run: it needs the rebuilt sun shaft.

## Blocker

The te_sun_shaft rebuild (STEP8_PD_REBUILD=1, about 5+ min, gear lofts) did not complete twice:
1. Run 1 was killed by the jig lane's freecadcmd kill (coordinator notice).
2. Run 2 was killed by Claude Code's low-memory reaper.

Both died after the tooth-set lofts, before save. parts_cache/topend/te_sun_shaft.FCStd is the 12-10 file (old D24.8 journal to -19.70).

Until it is rebuilt:
- TE-B11 fails on te_sun_shaft, because its stored slice holds journal_clear and journal_top_gap with changed sources only. The values are unchanged, so the slice values may still match.
- The face fit and the journal clip fit read the old geometry.
- Steps 1-5 of the procedure are open for te_sun_shaft: export, part probe, fcstd probe merge (all four parts), te_assemble, then pytest.

Rerun when memory allows:
1. `STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_te_sun_shaft.py` (sentinel TE_C3_RECORD_OK)
2. `python scratchpad/l8/patch_mat.py te_sun_shaft:CF-PC:CF_PC` (restores the CF-PC record)
3. Export, probes, fcstd merge for te_thrust_washer, te_sun_bushing_upper, te_spider_in and te_sun_shaft; then te_assemble, then pytest.

TE-L3 will also flag te_thrust_washer (make cut, not in cut_list.md) until the release tables are regenerated (gen_topend_release.py, after NEXT (1)).

## Addendum 2026-12-13 late (Orchestrator ruling and sun shaft runs)

- Ruling applied: te_sun.bushing_upper_bore is now [31.7, 41.5, 3.2], source "Orchestrator ruling 2026-12-13: press fit in PLA". That is 0.10..0.13 interference on the 31.80..31.83 OD (DERIVED). te_sun.bushing_upper OD is modelled line-to-line on the bore at 31.7 (the project's press-fit convention, same as the pins). The spider|bushing clip fit stays at want 0.
- te_sun_bushing_upper rebuilt: STEP8_PD_OK, volume 5052.701 mm3 (MEASURED), 0.0354 kg.
- te_spider_in rebuilt with the D31.70 bore: STEP8_PD_OK, volume 327269.852 mm3 (MEASURED). Record patched back to PLA, 0.4058 kg. Not re-exported; lane 10 owns the export.
- te_sun_shaft run 3 (STEP8_PD_REBUILD=1, alone): printed "Body volume 282459.398 (ref 282459.398)" (MEASURED). Then the process died silently inside PartBuild.save(), during the reference XOR boolean. No sentinel and no traceback; FreeCAD exits 0 on failure.
- R-6A-1 save XOR was skipped for te_sun_shaft: STEP8_PD_SAVE_XOR=0. Reason: the XOR boolean between the PartDesign Body and the reference solid, which share coincident helical tooth faces, kills freecadcmd in save() (run 3). Under SAVE_XOR=0 the check compares volume to 1e-6 relative, plus centre of mass and bbox minimum.
- te_sun_shaft run 5 (STEP8_PD_SAVE_XOR=0 STEP8_PD_REBUILD=1, alone): killed by Claude Code's low-memory reaper before "Body volume". No sentinel, no TE_C3_RECORD_OK.
- State: parts_cache/topend/te_sun_shaft.FCStd is still the 2026-12-10 19:54 file (old D24.8 journal to -19.70). No freecadcmd process is running. Rerun command for lane 10: `STEP8_PD_SAVE_XOR=0 STEP8_PD_REBUILD=1 freecadcmd build_parts/pd_te_sun_shaft.py` (expect Body volume 282459.398, then STEP8_PD_OK and TE_C3_RECORD_OK), then `python scratchpad/l8/patch_mat.py te_sun_shaft:CF-PC:CF_PC`.
