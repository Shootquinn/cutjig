# Step 22.5b Engineer: production build of concept R (proposal, not approved)

Source: `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.FCStd` (QMOD 2026-12-21 extract, global z, mm). Build: `production/build_gearbox_R.FCMacro`, log `production/build_gearbox_R_log.txt`. Images: `production/render_gearbox_R.FCMacro`, log `production/render_gearbox_R_log.txt`. Pattern probe: `production/probe_pattern.py`, `production/probe_pattern_log.txt`. Tags: MEASURED (from a solid), DERIVED (arithmetic on measured values), DECLARED (set in this build or in the common brief).

## 1. Part table

| Part | Material | Bounding box | Volume, mm³ | Print orientation (face on the bed) | Supports |
|---|---|---|---|---|---|
| `te_sun_in` | CF-PC | D124.0 x 41.50, z 1776.19 to 1817.69 | 219,663.1 | Split face z 1776.19 down, journal up | None |
| `te_sun_out` | CF-PC | D52.0 x 47.73, z 1727.26 to 1774.99 | 55,892.5 | Hex boss top z 1774.99 down, nose up | Ring under the D52 shoulder at z 1767.29 (r 20 to 26, 7.70 high) |
| `te_carrier_in_low` | CF-PC | D188.0 x 41.40, z 1767.29 to 1808.69 | 215,384.6 | Underside z 1767.29 down, posts up | None. The groove roof is a 13.0 bridge, 3.6 above the bed |
| `te_spider_in` | CF-PC | D192.0 x 12.00, z 1806.19 to 1818.19 | 331,380.6 | Top face z 1818.19 down, post recesses up | Ring in the D41.5 x 3.2 bushing recess (r 15.85 to 20.75) |
| `te_ptfe_sun_mid` | PTFE, 1.0 sheet | D60.0 x 1.00, z 1774.99 to 1775.99 | 2,827.4 | Cut from sheet | |

- All volumes and boxes MEASURED on the built solids. Each solid is valid, one closed shell. Largest box side 192.0; printer limit 360 (DECLARED).
- `te_sun_in` is `te_sun_shaft` above z 1776.19, with no other change (60T, hub, journal, 16 A/F socket). Volume difference to the QMOD above the split: 0.000 mm³ (MEASURED, T9).
- `te_sun_out` is `te_sun_shaft` below z 1767.29 plus the hex boss. Teeth, nose and cone are the QMOD faces (T9, 0 of 23 face groups differ). The 0.30 neck between the D52 waist and the 20T teeth is QMOD geometry and stays. The M6 tie thread now ends at z 1767.29 under the solid boss: 39.70 deep (DERIVED; QMOD 47.00).
- Removed: `te_sun_shaft`, `te_planet_pin_in` x5, `te_retainer_in` x5, the PLA `te_spider_in`.

## 2. Pattern numbers from Quinn's output carrier

| Number | Quinn's output carrier (MEASURED) | Input side as built | Tag |
|---|---|---|---|
| Planet post | D20.000 at r 60, integral with `te_spider_out`, z 1729.59 to 1763.79 | D16.000 at r 80 on 18, 90, 162, 234, 306 deg, integral with `te_carrier_in_low`, z 1774.99 to 1808.69 | D16 and r 80 DECLARED (brief); form from Quinn |
| Planet bore on post, radial | 10.150 - 10.000 = 0.150 | 8.150 - 8.000 = 0.150 | MEASURED bores, DERIVED fit |
| Post recess in the opposite plate | D20.000 x 2.50 deep in `te_carrier_out_top` (z 1761.29 to 1763.79), post line to line | D16.000 x 2.50 deep in `te_spider_in` (z 1806.19 to 1808.69), post line to line | same numbers |
| Post top to recess roof | 0.000 | 0.000 | same |
| Screw hole in the plate | D6.20 through the 2.50 web | D6.20 through the 9.50 web | same diameter |
| M6 thread in the post | Modelled thread, minor D4.934, major D6.12, 28.50 deep from the post top (z 1735.29 to 1763.79) | The same thread solid, copied to each post, 28.50 deep (z 1780.19 to 1808.69) | same geometry |
| Post root | Relief below the plate face, 0.50 x 45 deg (z 1729.59 to 1730.09, r 10.0 to 10.5) | Undercut fillet r 0.50 below the plate face (r 8.0 to 9.0, 0.50 deep) | depth from Quinn; radius form DECLARED |
| Cage post root fillet (his D16 posts at r 80) | r 2.50 | Not used: the `in_lo` washer bore is 16.000 on the post, 0.20 above the plate | |
| Planet thrust washers | D60/D22 x 1.0; lower on the plate face, upper 0.20 under `te_carrier_out_top` | Existing D22/D16 and D30/D16 x 1.0; lower 0.20 above the plate face, upper on the spider face | washers MEASURED, unchanged |
| Head seat | 90 deg countersinks at the r 80 holes; plain D6.2 holes at r 60 | 90 deg countersink, D12.6 at the spider top face, 3.20 deep | angle from Quinn; D12.6 DECLARED |

Other features (DECLARED): post top lead chamfer 0.50 x 45 deg; hex boss top chamfer 0.50 and corner radius 1.5; hex bore corner radius 1.5 (22.5d, Designer H1; flats unchanged) and chamfer 0.50 at both ends; plate rim chamfers 0.50; groove mouth chamfers 0.40; spider rim chamfers 0.50; PTFE locating ring on the plate top, r 30.25 to 32.0, 0.60 high. The ring is not in the brief. Without it nothing centres the D60 disc.

## 3. Fits

| Fit | Value | Tag |
|---|---|---|
| Input planet bore on post, radial | 0.150 | DERIVED (8.150 MEASURED, 8.000 built) |
| Plate top to `in_lo` washers (planet axial float) | 0.200 | MEASURED (0.199 with a 0.001 clip) |
| PTFE disc top to `te_sun_in` (sun axial float) | 0.200 | MEASURED |
| Plate underside to `te_carrier_out_top` | 1.000 | MEASURED |
| Hex, bore 40.600 A/F on boss 40.000 A/F | 0.300 per flat, engaged over 6.70 | MEASURED (T5) |
| Hex corners, bore r 1.5 on boss r 1.5 | 0.346 at the corner | DERIVED |
| Plate on the `te_sun_out` shoulder | 0.000 at z 1767.29, shoulder r 20.3 to 26.0 at the flats | DERIVED |
| Underside groove r 53.5 to 66.5 x 3.6 over a 3.3 head at r 60 | 1.25 radial, 1.30 axial | MEASURED (T6), DERIVED |
| Plate rim r 94.0 to housing lip r 97.000 | 3.000 | DERIVED |
| Locating ring top to `te_sun_in` | 0.600 | DERIVED |
| Spider top face (flush heads) to drill bevel at r 80 | 6.200 | MEASURED |
| Lower washer seat on the plate, outside the root fillet | r 9.0 to 11.0 | DERIVED |

## 4. Free-body check of the D16 posts

- Force: the input carrier has T/6 of the inner-barrel torque T. Five posts at r 0.080 m. Tangential force on each post F = (T/6) / (5 x 0.080) = T/2.4: 0.417 N for each N m of T (DERIVED).
- Arm: the planet tooth mid-plane is at z 1784.19. The plate face is at z 1774.99. Arm 9.20 mm from the post root. The spider face is 22.00 mm above the load (DERIVED).
- Supports: the post root is integral with the plate. The post top is in the 2.50 recess, and the M6 screw clamps the spider on the post top. The spider has no torque outlet, so it gives no tangential reaction to five equal post loads. It holds the post-top slope and the post pitch. Each post is a cantilever 9.20 long with a guided top.
- Helical couple (Systems check, section 4): the two helical mesh forces on each planet are opposite and 40 apart (planet pitch diameter). They put a couple of 3.28 N mm on the post for each N m of T, in the radial plane. The planet bore carries it over 28.0 of post length (DERIVED). The result does not change.
- Comparison with Quinn's output planet posts (D20; his carrier also has three D16 cage posts at r 80): force T/0.18 = 5.56 N for each N m, arm 22.00. The input post has 7.5 % of that force at 42 % of that arm, on a D16 section.
- Result: separate spacer posts are not needed. A spacer post adds a tangential reaction at the post top. A 9.20 arm on a D16 post does not need it, and the print adds no other moment arm.

## 5. Screws (counts by size)

| Size | Count | Location |
|---|---|---|
| M6, countersunk | 5 | Down through `te_spider_in` into the posts. New |
| M6 | 1 | Sun tie, from below `te_spider_out` into `te_sun_out`. As QMOD |
| M4 | 0 | The 5 retainer screws are removed |

No screw bodies are in the model (as in the QMOD).

## 6. Assembly order

1. Output stage as now. Put `te_sun_out` on the output spider cone with the tie screw.
2. On the bench, set `te_carrier_in_low` with the posts up.
3. Put the PTFE D60 disc in the locating ring.
4. Put the five `in_lo` washers, the five planets and the five `in_hi` washers on the posts.
5. Put `te_sun_in` in mesh with the planets, on the disc. Put `te_ptfe_washer_sun_upper` on the hub.
6. Put `te_spider_in`, with `te_sun_bushing_upper` in its bore, on the journal and on the five post tops. Install the five M6 screws.
7. Lower the cage into the input ring with a helical turn until the hex bore is on the hex boss and the plate is on the shoulder.
8. Install the rod, `te_ptfe_washer_aft` and the drill bevel as now.

## 7. Assembly and overlap result

- Model: 42 solids, 5 new (coloured), 37 unchanged (grey). The back cap, ring housing and inner barrel are 70 % transparent. The iris flange, iris bevel `SOLID004` and drill bevel `SOLID007` are in the model, unchanged. The inner barrel is clipped to z 1690 to 1720.
- Overlap, build check: each new part against every other solid in the model, the other new parts, and three check-only head envelopes (D10.5 x 3.3 at the r 60 holes). 210 pairs, 0 overlaps over 0.001 mm³ (MEASURED, 100.0 s). `te_carrier_in_low` against `te_sun_out` after the corner radius: 0.000000 mm³.
- Overlap, test T7: 70 neighbour pairs, 0 overlaps.

## 8. Test run (`production/test_gearbox_R.py`, log `production/test_gearbox_R_run2.log`)

- T1 to T9: PASS, 9 of 9, on the 22.5d model. T4CTL OK.
- T1: rod to inner barrel 16.00; input carrier 0.3750 and output sun 0.3750 of rod speed. T2: 17 of 17 fixed parts identical to the extract.
- T4: posts 5 of 5, tapped M6 5 of 5 (thread minor D 4.933), spider clearance holes 5 of 5. The first run of T4 failed on the modelled thread; the Software Engineer replaced the tube-common measure with a face measure (addendum 1), and T4CTL checks that measure on Quinn's output posts in each run.
- T5: bore 40.600, boss 40.000, 0.300 per flat over 6.70. T7: 70 pairs, 0 overlaps.

## 9. Files

| File | Bytes |
|---|---|
| `production/gearbox_R_production.FCStd` | 34,128,615 |
| `production/gearbox_R_production.step` (assembly, 42 named parts, QMOD positions) | 124,920,103 |
| `production/gearbox_R_half_section.png` (3000 x 2000, plane x = -0.29, view from +x; post at 90 deg on its axis) | 156,044 |
| `production/input_carrier_exploded.png` (2400 x 3000) | 267,552 |

Both model files are over 20 MB. In the half section the axial M6 tie thread in `te_sun_out` shows as a plain D6.6 bore: OCCT does not cut that thread on a plane through its axis.

## 10. Sentinel lines

- `CHECK te_carrier_in_low | te_sun_out overlap 0.000000 mm3`
- `CHECK gearbox_R_production: 210 pairs, 0 overlaps, 100.0 s`
- `STEP assembly 124920103 bytes, 13.7 s`
- `SENTINEL gearbox_R_production OK: 42 solids (5 new, 37 grey), 34128615 bytes, bad [], missing [], pins or retainers []`
- `ALL_DONE 196.9 s`
- `IMAGES_DONE 144.4 s`
- `SENTINEL_DONE test_gearbox_R: 9 tests run of 9, 9 PASS, 0 FAIL, 437.1 s`

## 11. Open items

1. `te_sun_out` needs a support ring under the shoulder in the nose-up print. The shoulder is the plate seat; the plate does not turn on it.
2. PTFE locating ring on the plate top: added, not in the brief. The Systems check keeps it.
3. The M6 tie thread in `te_sun_out` is 39.70 deep (QMOD 47.00). The Systems check accepts it.
4. The model has two of the three output lower thrust washers (`te_thrust_washer_out_lo_b`, `_c`). The extract has no solid with the label `te_thrust_washer_out_lo_a`.

SIGNED, The Engineer, 2026-12-21.
