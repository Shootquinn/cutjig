# Step 12.7 lane 10: iris D8 stubs, couplings, drill-tube screws, lane 8 closeout

## Corrections to the brief

1. The D3 pinion cross pins were modelled on all six stubs: `te_cross_pin` had 3 iris pin instances and `te_pinion_iris` had a cross pin hole. Both are removed (te_cross_pin 7 to 4 instances; release dowel row 6 to 3). Driven by `te_pinion.torque_iris` "ground flat only, no cross hole".
2. Drill NEMA 23 shaft: D6.00, DECLARED (Quinn 2026-12-13: the motors ran on 6 mm couplers before). This replaces the D6 from the brief and the later 6.35 listing value. It is one key, `te_box.coupling_bores_drill[1]`, which feeds the coupling motor bore and the te_motor_envelope shaft. `te_box.n23_shaft` was changed to [6.0, 21.0] to match.
3. Iris coupler position: `te_box.coupling_r_iris` [220.83, 245.83] DERIVED. Stub end r 230.83 is 10 into the coupler; NEMA 17 shaft tip r 233.83 (24 long, ASSUMED) is 0.5 inside the 12.5 motor bore; 12.0 to the motor face.
4. Without the cross pin, the iris pinion is located against the +r bevel pinion thrust by two features: the D-bore step at the stub flat end (r 168.83) and the hub face on the inner bushing flange (r 177.33). The stub is held axially by the coupler clamp.
5. `release/gen_release.py` was rewritten by another lane at 20:10 and no longer has `spares()` or `RATES`, so `gen_topend_release.py` failed. HEAD b47c530 definitions added there as fallbacks.
6. tests/test_topend.py TE-B6 now accepts a per-instance `features` list in the record row (drill stubs have 3 features, iris stubs 2).
7. Lane 8: te_spider_in (D31.70) and te_sun_bushing_upper were already rebuilt by lane 8. Here they were only exported and probed. `te_sun.bushing_upper_bore` [31.7, 41.5, 3.2] was already in params.

## Params (te_* only; source "Quinn ruling 2026-12-13")

te_pinion: shaft_d_iris 8.0 DECLARED, bore_d_iris 8.0 DECLARED, shaft_flat_depth_iris 0.666667 DERIVED (d/12), bore_across_flat_iris 7.333333 DERIVED, torque_iris DECLARED. Drill keys unchanged.
te_box: bushing_id/od/l_iris 8 / 10 / 12 DECLARED, bushing_flange_iris [14, 1.5] ASSUMED (not on file), bushing_r_iris [184.83, 212.83] DERIVED, coupling_d/l_iris 19 / 25 ASSUMED, coupling_split_iris 12.5 ASSUMED, coupling_r_iris DERIVED, coupling_bores_iris [8, 5] DECLARED, coupling_bores_drill [12, 6] DECLARED.
te_race.spares source: all 82 balls (74 + 8) come from Quinn's 100 on hand.
No te_* key has a "MEASURE:" source. The remaining ones are in drill, washer, base, tnut, guide and jig2.
Formulas for the 4 DERIVED keys are added to build_parts/te_keys.py.

## Parts (sentinel, MEASURED)

| part | result |
|---|---|
| te_stub_shaft | RECORD_OK; drill D12 10306.292 mm3 each (flat 1.0 + D3 hole), iris D8 4617.978 mm3 each (flat 0.67, no hole) |
| te_pinion_iris | RECORD_OK; 69484.459 mm3 each, bore D8, D flat at q 3.33, no cross hole, CF-PC |
| te_bushing | RECORD_OK; drill 12 x 16 x 15 flange 22 x 1.5, iris 8 x 10 x 12 flange 14 x 1.5 (ASSUMED) |
| te_jaw_coupling (id kept) | RECORD_OK; drill D25 x 30 bores 12 / 6, iris D19 x 25 bores 8 / 5, aluminium |
| te_support_box | RECORD_OK; iris tube OD 22, bore D10 line to line with the same lead-ins and roofs; drill tube D16 / OD 28 unchanged; CF-PC kept |
| te_motor_envelope | RECORD_OK; NEMA 23 shaft D6 |
| te_cross_pin | RECORD_OK; 4 instances (rod + 3 drill) |
| te_fastener_heads | RECORD_OK; 104 instances, adds 12 C1 (ISO 7380 M6 x 16, back-cap skirt to outer barrel, z_F -207.93, head r 88.875) and 6 C2 (M6 x 12, inner barrel OD r 69.85 to spigot, z_F -124) |

Iris pinion wall (DERIVED): toe whole depth 7.708 x 137.72 / 167.17 = 6.35; toe root about r 20.8. Root to bore is 16.8 at D8 against 14.8 at D12, so the iris pinion gains 2.0 of wall. Hub D30 around D8 leaves an 11.0 wall.

## Cut lengths (DERIVED)

- Iris stubs: 3 x 93.11 from Quinn's D8 case-hardened chrome rod. That is 279.33 plus 2 abrasive-disc kerfs, about 282.3 total. The rod length is not on file.
- Drill stubs: 3 x 93.11 from ONE of the 2 x 300 D12 rods. That is 279.33 plus 2 x 3 kerf (ASSUMED) = 285.33, leaving a 14.67 offcut; the second 300 rod is spare.

## Join and checks

- All 11 parts exported (TE_EXPORT_OK). results/probes/topend.json refreshed (TE_PART_PROBE_OK). topend_fcstd.json merged for the 11 parts with each part's 'fcstd' field kept (STEP8_FCSTD_PROBE_OK).
- TE_ASM_REBUILD=1 te_assemble: TE_ASM_OK, 284 links (269 + 18 heads - 3 iris pins). probe_te_asm_only: TE_ASM_SECTION_OK 284.
- Neighbour checks (nb10 for lane 10 parts; l8/nb.py for lane 8): common volume 0.0000 on every pair checked. Iris pinion to iris bevel 0.116 gap, as before; bushing outer flange to coupler 0.5 on both sets. Spider_in, sun bushing and 5 input pins are line to line. Sun shaft to bushing 0.325 and to PTFE 0.35, but the sun shaft is still the Dec 10 geometry. The nb10 run hit its 580 s watchdog only after every pair involving lane 10 parts had been checked; the unfinished pairs were proxy against proxy.
- release/topend regenerated (GEN_TOPEND_OK). Race balls: 74 + 8 on hand. release_check.py: "steel ball" added to ON_HAND; 0 failures in 7 families.
- pytest test_topend + test_step8_assembly_fcstd: 829 passed, 2 failed.
  - TE-B8 needs 38503 swept pairs and has 34453. The instance count grew, and refreshing it takes the all-pairs clash sweep, which is not run (no clash sweeps).
  - C-11 drill_ring: the ledger bbox is 45 mm off the JSON. That is a jig part this lane did not touch.

## Open: te_sun_shaft (lane 8 closeout)

The te_sun_shaft rebuild has not completed. Run 5 (lane 8, PID 28060) died at the tooth stage under memory pressure. Run 6 (this lane, STEP8_PD_SAVE_XOR=0, journal folded into the base revolution profile, 60-min watchdog) was killed at the tooth stage when Claude Code reaped background shells for low memory at about 21:40.

The record and FCStd still date from 2026-12-10/11, and patch_mat CF-PC has not been run on it. build_parts/pd_te_sun_shaft.py holds the base-profile change (FEATS without "journal fit"); the original is at scratchpad/l10/pd_te_sun_shaft.pre_l10.py.

To finish it: run it once, in the foreground, with no other heavy process running. Then run patch_mat te_sun_shaft:CF-PC:CF_PC, then export, both probes and te_assemble.
