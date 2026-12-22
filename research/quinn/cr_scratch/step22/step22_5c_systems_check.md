# Step 22.5c Systems Engineer: system check of the concept R production build (proposal)

Model: `production/gearbox_R_production.FCStd`. Reference: `qmod_topend.FCStd` (QMOD 2026-12-21 extract). Global z, mm. Tags: MEASURED (faces of the built solids, 2026-12-21), DERIVED, DECLARED.

Verdict: SIGN. No FIX items. Three record notes in section 7.

## 1. Test run

`production/test_gearbox_R.py` on the production model, log `production/test_gearbox_R_run1.log`: `SENTINEL_DONE test_gearbox_R: 9 tests run of 9, 9 PASS, 0 FAIL, 436.9 s`. Exit code 0.

| Test | Result | Numbers |
|---|---|---|
| T1 kinematics | PASS | rod to inner barrel 16.00; teeth 60/20/100 and 20/40/100; input carrier 0.3750, output sun 0.3750 |
| T2 fixed parts | PASS | 17 of 17, largest dV 0.0000 mm³ |
| T3 no dowel pins | PASS | 0 pins, 0 retainers, 0 D16 cylinder solids |
| T4CTL | OK | Quinn's three output posts pass, plain and clearance posts fail |
| T4 M6 pattern | PASS | posts 5 of 5, tapped 5 of 5 (minor D 4.933), spider holes 5 of 5 (D 6.20) |
| T5 hex backlash | PASS | 40.600 - 40.000 = 0.600; 0.300 per flat over 6.70 |
| T6 running fits | PASS | a 0.150 x5; b 0.200; c 1.000; d 0.000 mm³, 1.250 clear |
| T7 overlap | PASS | 5 new parts, 70 pairs, 0 overlaps |
| T8 envelope | PASS | largest side 192.00; 42 solids valid, closed |
| T9 sun split | PASS | 0 of 20 and 0 of 23 face groups differ; volume differences 0.000 mm³ |

The T4 FAIL in the Engineer's record (section 8) was a test defect: the tube-common measure read 0.000 on Quinn's own tapped posts. Addendum 1 replaced it with a face measure, and the T4CTL line proves the new measure on each run.

## 2. Kinematics and torque path as built

Speeds are fractions of rod speed against the back cap (both rings fixed). Torques are fractions of the inner-barrel torque T. All members turn in the rod direction. DERIVED from the T1 tooth counts.

| Member | Turns with | Speed | Torque |
|---|---|---|---|
| `te_rod` | iris flange | 1 | 1/16 |
| `te_sun_in` (60T) | rod, 16 A/F socket | 1 | 1/16 |
| Input ring (`SOLID010`) | back cap | 0 | 5/48 reaction |
| `te_planet_in_` x5 | orbit with the input cage; spin on the posts at 1.875 | 0.375 | |
| Input cage: `te_carrier_in_low`, five posts, `te_spider_in`, `te_sun_bushing_upper` | each other (posts in recesses, five M6) | 0.375 | 1/6 |
| `te_sun_out` (20T) | input cage, 40 A/F hex | 0.375 | 1/6 |
| Output ring (`SOLID010`) | back cap | 0 | 5/6 reaction |
| `te_planet_out_` x3 | orbit with the output spider; spin on the posts at 0.156 | 0.0625 | |
| `te_spider_out`, `te_carrier_out_top`, inner barrel | each other | 0.0625 | 1 |

- Torque sum on the housing and rod: 1/16 + 5/48 + 5/6 = 1.
- Torque leaves the input stage on the five D16 posts at r 80, crosses the plate to the hex bore, and enters `te_sun_out` on six flats 6.70 high.
- Hex free rotation: 1.65 deg each way at the output sun, 0.55 deg total at the inner barrel (DERIVED: 0.300 per flat, boss corner radius 1.5).

## 3. Bearing surfaces

| Relative motion | Speed | Surface | Fit (MEASURED) |
|---|---|---|---|
| Input planet on post | 1.875 | printed bore r 8.150 on printed post r 8.000, z 1776.69 to 1804.69 | 0.150 radial, Quinn's output value |
| Input planet ends | 1.875 | `in_lo` washer on the plate face (seat r 9.0 to 11.0), `in_hi` washer on the spider face | 0.200 axial float; tooth band 1.00 above the plate with the planet down |
| `te_sun_in` journal in the cage | 0.625 | `te_sun_bushing_upper`, r 12.625 in r 12.725 | 0.100 radial, as QMOD |
| `te_sun_in` hub top to spider | 0.625 | `te_ptfe_washer_sun_upper` D60/26.5 x 1.0 | 0.000, as QMOD |
| `te_sun_in` bottom to plate and boss top | 0.625 | `te_ptfe_sun_mid` D60 x 1.0 on the plate top and the boss top, both z 1774.99 | 0.200 axial float |
| Spider top to drill bevel | 0.375 | `te_ptfe_washer_aft` D60/20.5 x 2.0 | 0.200 to the bevel face z 1820.39, as QMOD |
| `te_sun_out` nose on the output spider | 0.3125 | cone bushing and backed-off tie (ruling 4) | QMOD faces, T9 |
| Plate underside over `te_carrier_out_top` | 0.3125 | no contact | 1.000 gap; groove 1.25 radial and 1.30 axial over a 3.3 head at r 60 |
| Plate on the `te_sun_out` shoulder | 0 | static seat, 626 mm² inside r 26 | 0.000 |
| Plate hex bore on the boss | 0, backlash only | printed flats | 0.300 per flat |
| Plate rim in the housing lip | 0.375 | no contact | 3.000 radial |

Every relative motion has a surface or a gap. The input sun is centred by the bushing and five planet meshes. The cage is centred by five planet meshes in the ring. `te_sun_out` is centred by the cone and three planet meshes. The 0.300 hex clearance keeps the two stage axes from loading each other.

Helical thrust (helix 21.5 deg, DECLARED in `params.yaml`): 0.41 N on `te_sun_in` and 3.28 N on `te_sun_out` for each N m of T (DERIVED). Planet thrust cancels inside each planet.
- Down: `te_sun_in` to the PTFE disc, to the boss top and plate, to the `te_sun_out` shoulder, to the cone on the output spider, to `te_ptfe_washer_bottom` and the cap floor. A compression stack; the disc lands inside r 30 over the shoulder at r 20.3 to 26.
- Up: `te_sun_out` shoulder to the plate, posts and spider; the cage rises 0.200 and `te_ptfe_washer_aft` meets the drill bevel. `te_sun_in` goes up through `te_ptfe_washer_sun_upper` into the spider and the same washer. A second path is 0.200 from contact: boss top, disc, `te_sun_in`, upper washer, spider. It limits the dish of the plate between the shoulder and the posts to 0.200.
- The hex stays engaged over 6.50 with the cage up.

## 4. Free-body check of the printed posts

Confirmed: no spacer posts.

- Post force: (T/6) / (5 x 0.080 m) = 0.417 N for each N m of T. Correct.
- Arm: tooth band z 1776.19 to 1792.19 (MEASURED on `te_planet_in_090`), mid-plane 1784.19, plate face 1774.99: 9.20. Correct. My 22.2 figure of 15.7 used the mid height of the whole planet body and is withdrawn.
- Spider: no torque outlet, so five equal post loads get no tangential reaction at the post tops. The spider holds post-top slope and pitch (recess D16.000 x 2.50, M6 clamp). Correct. Root moment with a free top, the upper bound: 3.83 N mm for each N m of T.
- Addition to the Engineer's section 4: the two helical mesh forces on each planet are opposite and 40 apart (planet pitch diameter). They put a couple of 3.28 N mm for each N m of T on the post, in the radial plane. The bore carries it over 28.0 of post length. The record omits it. It does not change the result.
- Comparison with Quinn's D20 output post (force 5.56 N, arm 22.5, couple 87.5 N mm for each N m of T): combined root moment 5.0 against 153 N mm, 3.3 %, on a D16 section with 51 % of the D20 section modulus.
- Post section: solid D16 from the plate face to the thread bottom at z 1780.19 (5.20), then D16 with the M6 thread (major D 6.12). Quinn's output post has the same form (thread bottom 5.70 above its root).
- Plate: the up-thrust in section 3 is the only other load with a print-added arm (shoulder r 26 to posts r 80, groove web 4.10). The second thrust path bounds it at 0.200 of deflection.

## 5. Hard constraints

- Unchanged parts: 36 of 37 grey solids have dV 0.0000 mm³, box difference 0.0000 and the same face count as the extract solid of the same label (MEASURED). The 37th, the inner barrel, is the extract solid clipped to z 1690 to 1720; T2 reads it identical over z 1700 to 1720.
- Changed or new: `te_sun_in`, `te_sun_out`, `te_carrier_in_low`, `te_spider_in`, `te_ptfe_sun_mid`. Removed: `te_sun_shaft`, five `te_planet_pin_in`, five `te_retainer_in`. Nothing else.
- Ruling 1: back cap, drill bevel `SOLID007`, iris flange, iris bevel `SOLID004`, ring housing, rod, both planet sets, `te_spider_out`, `te_carrier_out_top`: identical. Tooth counts 60/20/100 and 20/40/100. Sun teeth, nose and cone are the QMOD faces (T9).
- Ruling 2: no pin solids. Posts integral with the plate, M6 tapped 28.50 deep, recesses D16.000 x 2.50 in the spider, D6.20 holes: Quinn's output-carrier numbers.
- Ruling 3: 0.300 per flat.
- Ruling 5: largest box side 192.0 against 360. No metal inserts.
- Spider top to drill bevel at r 80: 6.20 (bevel underside z 1824.39, spider top z 1818.19, countersunk heads flush).

## 6. The Engineer's two additions

- PTFE locating ring on the plate top (r 30.25 to 31.4 flat, 0.60 high, outer chamfer to r 32.0): keep. The disc has no bore and no spigot, so the ring is its only centring. Disc to ring 0.25 radial. Ring top to `te_sun_in` 0.60, 0.40 with the sun seated on the disc. The `te_sun_in` bottom face is flat from the axis to r 61.5, so the ring meets nothing. It is on the up side of the plate in the print and needs no support.
- Tie thread in `te_sun_out`, 39.70 deep (z 1727.59 to 1767.29; QMOD 47.00, to z 1774.59): accept. 39.70 is 6.6 thread diameters. The thread ends under the solid hex boss, and the boss top is a whole face under the PTFE disc.

## 7. Record notes (no model change)

1. `step22_5b_engineer_build_record.md` section 4: add the planet couple (section 4 above).
2. `step22_5b_engineer_build_record.md` section 8 lists T4 as FAIL; the current result is PASS (addendum 1, run1 log).
3. The model and the STEP assembly have two of three output lower thrust washers (`te_thrust_washer_out_lo_b`, `_c`). The extract has no body labelled `te_thrust_washer_out_lo_a`; the QMOD export uses that name for the washer group. Six other extract bodies outside the gearbox are left out of the model (`SOLID005`, `SOLID006`, `SOLID009`, `TEFLON BARREL SLEEVE`, `te_barrel_collar_b`, `te_race_ball_00`).

SIGNED, The Systems Engineer, 2026-12-21.
