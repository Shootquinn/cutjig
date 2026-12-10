# Step 12.6.4 lane B2: rod, iris flange, carrier ring, pins, dowels, washers, bushings, retainers, heads (The Engineer, 2026-12-10)

## Corrections to the brief

1. **te_cross_pin is a live part.** LR2 F6 deleted the sun cross pin (output sun to shaft). The registry id names the other Ø3 pin: rod to iris-flange hub, te_rod.cross_pin_* Ø3 x 28 at z_F 19.91 (DECLARED). Built. No amendment.
2. **te_sun_bushing_lower is not built.** The PSRU lane (12.6.3 C2) deleted the lower journal, and the Topologist ruled the deletion valid. A first build existed (BC Ø14.8 / Ø20 x 11, z_F -113.30 to -102.30). Its script, FCStd, json and render are deleted. The registry removal is amendment A-B2-1.
3. **The sun thrust washer 1.0 is not built** (BC z_F -102.30 to -101.30; the cone seat is the -Z stop, DN 32 (g)). te_thrust_washer holds the 16 planet thrust washers (BC C1), which stay.
4. **Carrier screw.** M5 x 45 ISO 10642 runs the full post into a nut at te_psru.carrier_nut_z -108.30 in the spider rim (PSRU F-P1; params te_fast.carrier_screw_l 45). The 12.6.2 nut at -75.10 and M5 x 16 are replaced. The ring holes are unchanged.
5. **Upper sun bushing is plain 25 x 30 x 7, with no flange** (te_sun.bushing_upper, ASSUMED, PSRU KP). The +Z stop is a separate PTFE washer Ø25.5 / Ø40 x 1.0. It is built as te_ptfe_washer_sun_upper (te_sun.thrust_washer_upper, ASSUMED). The PTFE sheet thickness is not on file, and this washer needs 1.0.
6. **Washer and pin IDs follow the m6 dowel pins.** BC washers were bored for the Ø14.55 / Ø19.6 journals of the source pins. Built IDs: Ø16 for the input washers and Ø20 for the output washers (DERIVED: te_psru.pin_in_d, pin_out_d).
7. **Exit code 0 is not a pass.** freecadcmd exits 0 on a traceback (first te_rod and te_fastener_heads runs: exit 0, STEP8_PD_FAIL). A build counts only with both sentinels in its log: STEP8_PD_OK and TE_B2_RECORD_OK.
8. **One lane helper file outside the pd_te_ pattern.** `build_parts/te_b2_common.py` holds the reference-solid builders, the feature-label setter, the Hole-with-countersink and sphere features, and the record writer. Each pd_te_ script keeps preflight_check and newDocument in its own main() (F-14). Scratch files are in `research/quinn/cr_scratch/step12.6.4_b2/`: gen_scripts.py, check_b2.py, probe copies, logs.

## Parts built

Every part is on step8pd.PartBuild, one Body per instance, z_F, `moves: true`. At save, each Body is checked against an OCCT reference solid built from the same keys: xor ≤ 1e-5, centre of mass ≤ 1e-3 mm. Every log carries STEP8_PD_OK and TE_B2_RECORD_OK (MEASURED, logs/).

| Part | Inst | Make | Material | Features | Mass kg | z_F band |
|---|---|---|---|---|---|---|
| te_rod | 1 | cut | aluminium | hex bar, cross pin hole (Ø3 at 19.91) | 0.0483 | -49.33 to 31.91 |
| te_iris_flange | 1 | print, round | PETG | disc and hub, hex pocket, cross pin hole, dowel hole | 0.5085 | 15.91 to 31.91 |
| te_carrier_out_top | 1 | print, round | PETG | ring, pin hole (3 x Ø20), countersink (3 x Ø5.5, Ø10.4 x 90) | 0.1442 | -71.10 to -66.10 |
| te_race_ball | 74 | bought | steel | ball | 0.623 | 7.13 to 19.83 |
| te_planet_pin_in | 5 | bought | steel | pin, m4 tap hole (Ø3.3 x 10) | 0.3123 | -57.40 to -17.40 |
| te_planet_pin_out | 3 | bought | steel | pin | 0.3329 | -111.10 to -66.10 |
| te_dowel_barrel | 6 | bought | steel | dowel (radial r 73 to 118) | 0.0266 | z -123.5 |
| te_dowel_ring_pin | 6 | bought | steel | dowel (radial r 106 to 118) | 0.0071 | z -80.3, -48.2 |
| te_dowel_iris_flange | 6 | bought | steel | dowel | 0.0071 | 17.91 to 29.91 |
| te_cross_pin | 1 | bought | steel | pin | 0.0016 | 19.91 axis x |
| te_thrust_washer | 16 | bought | sintered bronze | washer | 0.0501 | out lo/hi, in hi/lo |
| te_ptfe_washer | 3 | cut | PTFE | washer (aft, bottom, sun_upper) | 0.0297 | -116.5 to -12.2 |
| te_sun_bushing_upper | 1 | bought | sintered bronze | bushing | 0.0106 | -26.20 to -19.20 |
| te_retainer_in | 5 | cut | steel | disc | 0.0286 | -59.40 to -57.40 |
| te_fastener_heads | 47 | bought (proxy) | none | 12 M6 flange heads, 12 M6 flange nuts, 12 M6 box heads, 3 M5 CSK heads, 3 M5 carrier nuts, 5 M4 retainer heads | 0.1461 (steel, information only) | -110.65 to 12.00 |

All values are MEASURED from the saved FCStds. Hex clocking: first corner at 30 deg, cross pin on x through the flats (key proposal te_rod.corner_theta0). Nuts are hex prisms with the corners radial, matching the te_backcap cup and the spider-rim pocket clocking. Box-to-ring heads carry the instance field `rotates: false`; every other instance rotates. Lane B1 adds the box pad nuts and the NEMA screws at merge.

## Internal check (MEASURED, check_b2.py, internal_b2.json)

- 177 instances (the run included te_sun_bushing_lower, since deleted) and 15576 pairs. **0 pairs over 0.01 mm3.**
- 39 line-to-line contacts, all with common volume 0.000:
  - rod in the hex pocket
  - cross pin in the rod and in the hub
  - 6 dowels in the flange
  - 3 output pins in the ring
  - 16 washers on their pins
  - 5 retainers on the pin ends
  - 5 M4 heads on the retainers
  - the sun upper PTFE washer under the bushing
- One fit is not line-to-line: the CSK heads (Ø10.0) in the Ø10.4 countersinks, 0.2 radial, head top flush at -66.10.
- Probe copies were run into scratch only. results/probes was not written.
  - probe_step8_fcstd on parts_cache/topend: 16 FCStd found.
  - probe_topend: TOPEND_PROBE_OK.
- Rows against those copies, for my parts:
  - TE-B1, B3, B4, B5, B12, B13: 0 errors.
  - TE-B6: 0 errors on my 15 parts after the DuplicateLabels rebuild (orchestrator, lane B1 method: `te_b2_common.dup_labels()` wraps body build and save; user preference restored). Probe copy rerun: TOPEND_PROBE_OK, 24 parts, 22578 pairs, 0 over 0.01. te_iris_flange and te_carrier_out_top carry their required labels.
  - hole_d: te_rod [3.0]; te_planet_pin_in [3.3]. TE-L6 rows met.
  - Rod: length 81.24, af 16.0. Hub hex af 16.0 over z 15.91 to 31.91.

## Free-body read (LR2 section 3, printed parts)

| # | Part | Real load path | Load the print design adds | Arm | Fix |
|---|---|---|---|---|---|
| F5 (re-read) | te_iris_flange | torque from the bevel ledge through 6 dowels at r 120 into the disc, then to the hex pocket | none; dowel bearing is tangential, in the layer plane (disc on the bed) | 0 | as built |
| F12 (re-read) | te_iris_flange hub | rod torque on the hex flats | the hex pocket runs the full 16 (hub plus disc), so torque enters the disc directly and the hub boss sees only its share | 0 | as built: pocket through disc and hub |
| F13 (new) | te_iris_flange hub, cross-pin hole | rod weight (0.048 kg) on the Ø3 pin, axial; the slip joint is axially free | pin bearing on the hole flanks is vertical: compression across layers, no tension | 0 | none |
| F4 (re-read) | te_carrier_out_top | pin-top share of the planet load into the ring, in plane (ring prints flat) | none in the ring | 0 | as built |
| F4a (new, PSRU F-P1) | te_spider_out posts under te_carrier_out_top | the ring returns the pin-top load to the spider through 3 posts Ø16 x 31.2 | racking bends each post from its root, with tension across the layers; the 12.6.2 M5 x 16 to a nut at -75.10 clamped only the top 4 | 31.2 | ISO 10642 M5 x 45 through the ring and the full post into a nut in the spider rim at z_F -108.30, so the post layers sit in compression (PSRU lane; params merged). The ring side is built to it, and the head and nut proxies sit at the new positions. |
| — | te_sun_bushing_upper, te_thrust_washer, te_ptfe_washer, te_retainer_in | bought, cut steel or PTFE: not printed | — | — | none |

No stress, utilisation or creep arithmetic was made.

## Tests

`python -m pytest tests/test_topend.py -q -k "B1 or B3 or B4 or B5 or B6 or B7 or B8 or B12 or B13"`: **15 passed, 11 failed** (-k B1 also selects B10, B11, B14, B15).

| Red | Reason | Owner |
|---|---|---|
| TE-B1, B4, B5, B6, B7, B8, B12, B10, B15 | MISSING results/probes/topend_fcstd.json and topend.json | shared probe run |
| TE-B7, B15; TE-B6 "not probed" for 13 gear/box/cup/spider parts | parts from other lanes | bevel, PSRU, back-cap and box lanes |
| TE-B14 | Designer completeness file absent | Designer, E1 |
| TE-B11 (s5) | F-14 on pd_te_fastener_heads.py: a proxy has no Body to preflight | A-B2-3; also pd_te_motor_envelope.py (B1), te_assemble.py (lane 3) |
| probe_topend.py | crashes on a one-solid Compound: `sh.CenterOfMass` at line 258 (Part.getShape of a Body). The scratch copy passes with `(sh.Solids[0] if len(sh.Solids) == 1 else sh)` | A-B2-4, blocks the shared run |

Green now: TE-B3, TE-B13 and all 13 ctrl_ functions selected.

## Amendments for the Software Engineer

- **A-B2-1.** Remove te_sun_bushing_lower from PARTS. The lower journal is deleted (PSRU C2, Topologist ruling). TE-B2 otherwise reports it absent. A8 rename rule.
- **A-B2-2.** Dropped: the multi-instance parts were rebuilt with DuplicateLabels on (lane B1 method), and TE-B6 is clean on them.
- **A-B2-3.** TE-B11 / F-14: skip TE_PROXIES (te_fastener_heads, te_motor_envelope). A Part::Feature proxy has no Body, so preflight_check cannot run on it. This matches Sean's proxy rule for FP-4, 10, 11, 12.
- **A-B2-4.** probe_topend.py line 258 (and the other `.CenterOfMass` reads on `Part.getShape` results, e.g. psru, sun): use the solid of a one-solid compound. Without it the probe ends TOPEND_PROBE_FAIL on any Body part.

## Purchase list (listed, not decided)

| Item | Qty | Note |
|---|---|---|
| Steel balls 12.7 G25 | 74 + 8 | unless on hand |
| ISO 2338 m6 Ø16 x 40 (unhardened) | 5 | input pins, tap M4 |
| ISO 8734 m6 Ø20 x 45 | 3 | output pins |
| ISO 2338 m6 Ø4 x 45 / Ø4 x 12 | 6 / 12 | barrel; ring pins + iris flange |
| Ø3 x 28 dowel | 1 | rod cross pin |
| Bronze thrust washers 1.0 thick: Ø40/20, Ø28/20 (3 each), Ø30/16, Ø22/16 (5 each) | 16 | not catalogue sizes |
| Sintered bronze bushing 25 x 30 x 7 | 1 | or 25 x 30 x 10 cut to 7 |
| 2 mm steel plate | for 5 retainers Ø22 | if none on hand |
| PTFE 1.0 sheet | for the sun upper washer | if the sheet on hand is only 2.0 |

Screws and nuts M4 to M6 are on hand (DN 32 (h)).

## Files

- build_parts/pd_te_{rod, iris_flange, carrier_out_top, race_ball, planet_pin_in, planet_pin_out, dowel_barrel, dowel_ring_pin, dowel_iris_flange, cross_pin, thrust_washer, ptfe_washer, sun_bushing_upper, retainer_in, fastener_heads}.py
- build_parts/te_b2_common.py
- parts_cache/topend/<same>.FCStd and .json
- output/topend/renders/b2_<part>.png (15)
- research/quinn/cr_scratch/step12.6.4_key_proposals_b2.md
- research/quinn/cr_scratch/step12.6.4_b2/

## Amendments 12.6.4 record fields (2026-12-10)

- Every B2 record carries `rotates_axis` [[0, 0, 0], [0, 0, 1]] (DECLARED). Rod, iris flange and the race turn with the drill axis. Pins, washers, retainers and the carrier ring orbit with their carrier about the same axis.
- te_fastener_heads carries `mounts_on: ["drill_ring"]` at part level for the 12 box-to-ring heads. Those instances keep `rotates: false` at instance level, while the part-level `rotates` is true.
- All 15 parts were rebuilt, with preflight matching (logs: both sentinels each).
- `python -m pytest tests/test_topend.py -q -m s4 -k "K1 or K2 or B"`: **18 passed, 10 failed.**
  - The only messages naming B2 parts are TE-B12 FP-8: their FCStds are newer than the shared probe, which needs a rerun.
  - Every other red names parts from other lanes or waits on the Designer: bevel, pinion and PSRU parts missing or not probed, B14, B15.

## Sun-tie proxies and the shared probe runs (2026-12-10)

- **te_fastener_heads, 47 to 50 instances (C3 geometry, te_sun.tie_*).** Rebuilt with DuplicateLabels on. Both sentinels present: `STEP8_PD_OK te_fastener_heads 50 Part::Feature`, `TE_B2_RECORD_OK` (MEASURED).
  - te_head_sun_tie: ISO 4762 M5 x 50 head, Ø8.5 x 5.0, z_F -113.30 to -108.30.
  - te_ptfe_sun_tie: 5.5 / 12 x 1.0, z_F -108.30 to -107.30, on the throat face.
  - te_nut_sun_tie: DIN 985 M5, AF 8 x 5.0, z_F -66.45 to -61.45 on the pocket floor, corners along the θ 180 pocket axis.
  - The carrier nuts follow te_psru.carrier_nut_z -107.30.
- **Heads against the whole cache** (check_heads_cache.py, heads_vs_cache.json): 50 heads vs 237 instances, 78 pairs near by bbox, **0 over 0.01 mm3** (MEASURED).
  - PTFE on the te_spider_out throat face: 0.000.
  - Head on the PTFE: 0.000.
  - Tie nut on the te_sun_shaft pocket floor: 0.000.
  - Head to te_spider_out: 1.0 (the PTFE thickness).
  - Flange heads and nuts, carrier nuts and retainer heads: contact at 0.000.
  - Carrier CSK heads: 0.141 from the countersink cone.
- **Shared probes: not completed; results/probes/topend.json and topend_fcstd.json are still the 02:03 files.**
  1. Pre-P4d probe_topend: stopped on the orchestrator's order (unclipped gear commons).
  2. Fcstd probe, chained after it: killed by me after more than 60 min at 20.6 GB RAM, before the no-time-cap instruction arrived.
  3. Post-P4d probe_topend, started 08:55:39 alone, run time logged:
     - Ended after **5302 s wall**, exit 127, with no sentinel and no traceback.
     - At 1 h 08 min CPU it held 1.73 GB RAM, flat.
     - Its log was last written at 08:56, after the FCStd loads. The probe prints nothing in its compute phase (internal sweep, clip_common), so the log does not show the part or pair it was on.
     - The process was ended from outside this lane; I issued no kill on PID 6968.
- s4 not run on fresh probes (the brief orders it after both probes).

## Designer completeness fixes 1 and 2 (2026-12-10)

- **te_cross_pin, 1 to 7 instances.** Added the 6 Ø3 x 28 pinion-to-stub pins.
  - Position: on each stub axis at r 173.08, axis along t, centred (te_pinion.cross_pin_*; z_F te_bevel.apex_z_drill / apex_z_iris).
  - Each instance has a `spin_axis`: z_F for the rod pin, the radial stub axis for the pinion pins.
  - Both sentinels are present (MEASURED).
- **te_fastener_heads, 50 to 98 instances.** All 48 new instances have `rotates: false` at instance level (ring-borne). Both sentinels are present.
  - 12 box-pad M6 nuts on the 4 floor, z_F -72.0 to -66.8, corners on t (B1 slot).
  - 12 NEMA 23 M5 x 20 heads: underside on the flange back at r 262.83 (flange 5.0 ASSUMED), in B1's envelope relief.
  - 12 NEMA 23 M5 nuts on the pocket floor r 251.83, corners on z (B1 fix 3).
  - 12 NEMA 17 M3 heads on the motor wall inner face, r 248.83 to 251.83 (te_fast.m3_head).
- **Against the cache** (291 instances, including the new te_support_box and te_motor_envelope): 105 checked instances, 181 pairs near by bbox, **0 over 0.01 mm3** (MEASURED).
  - Each pinion pin touches its pinion and its stub at 0.000.
  - Each nut and M3 head touches its box at 0.000.
  - Each M5 head touches its envelope at 0.000.
- **Merge 7 key.** te_box.n23_nut_seat [251.83, 90.0] says "corners along t". B1's pocket has corners on z. The build reads the floor radius from the key and keeps the corners on z. The correction is in the key proposals.
- **Renders.** b2_te_cross_pin.png and b2_te_fastener_heads.png were re-rendered.
