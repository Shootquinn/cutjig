## Corrections to the brief

1. The orchestrator note sets the kerf at z_S 314.84 = 244.84 + 70. The live tree draws it at z_A 254.84 (stop.height_z 184.84 + `drill.kerf_standoff_jig` 70), which is z_S 314.84 at the 60 offset (DERIVED; MEASURED in the Engineer's logs\kerf_dry.log). They agree.
2. The fix pass changes more than the kerf line. `checks_s4.slice_numbers` l.90 now takes the kerf centre from the 70 key, while l.91 still takes the dome pole from params `drill.dome_pole_offset` 34.9315 (= 106.369 - 71.4375). The S4 r5 RPT item `advance` therefore mixes two kerf positions (finding LF1.5r3-1).
3. Diff source: the Engineer's pre-change copies (D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3\pre\checks_s4.py, s4_spec.yaml) against the live tree. The diff is l.90 of checks_s4.py and s4_spec l.127 (advance source), l.601 (core label suffix), l.698 to 705 (kerf line) and l.715 (min core top shape text).

Keys read (DECLARED unless tagged otherwise): params `stop.height_z` 184.84 (DERIVED), `drill.kerf_standoff` 106.369 (ASSUMED), `drill.dome_pole_offset` 34.9315 (DERIVED), `iris.face_radius_core` 71.4375 (VERIFIED, 7 in model), `core.diameter_nominal` 100, `core.min_exposed` 143.12 (DERIVED), `collar.top_above_plate` 6.75, `stop.g_stop` 25, `stop.margin` 5 (ASSUMED), `stop.collar_top_z` 159.84; overlay `drill.kerf_standoff_jig` 70 (ASSUMED), `drill.head_length` 70 (ASSUMED), `carrier.length` 160 (ASSUMED).

## 1 Findings carried from the r2 re-check

| Item | State | Measurement |
|---|---|---|
| FIX 1, 3, 4, 5, 6 | CLOSED at r2, untouched by P9r3 | none of their files is in the P9r3 change list |
| FIX 2, S2 mass-report read | OPEN (orchestrator, M2 acceptance order; not a class repeat) | S2 r14 tip_force_footprint still reads s1_mass_report_r10.json (MEASURED, wip/s2_checks_r14.json). Gameplan l.387 still names S1 r11, S2 r12, S3 r10, S4 r3, S6 r1 (MEASURED). Item 1 below restates it for the r3 revision numbers |

## 2 Section 3 dry run, recomputed by hand

Hand values (DERIVED). sqrt(71.4375^2 - 50^2) = sqrt(5103.32 - 2500) = 51.023.

| Quantity | Hand | Engineer table / r5 record (MEASURED) | Agree |
|---|---|---|---|
| kerf centre at the stop, z_A | 184.84 + 70 = 254.84 | 254.840 | yes |
| head top, z_A | 184.84 + 70 = 254.84 = kerf line | 254.84 | yes |
| sphere at the core surface | 254.84 - 51.023 = 203.817 | 203.817 | yes |
| nut-plate top | 159.84 - 6.75 = 153.09 | 153.09 | yes |
| minimum core top | 153.09 + 143.12 = 296.21 | 296.210 | yes |
| F4 core top at kerf 70 | 254.84 + 5 = 259.84; F4 core.min_exposed = 70 + 25 + 5 + 6.75 = 106.75 | 259.84; 143.12 - 36.37 = 106.75 | yes |
| excess of the datum over F4 | 296.21 - 259.84 = 36.37 | 36.37 | yes |
| S4-2 drawn exposure (100 core on the carrier) | core top 202.5 + 100 = 302.50; 302.50 - 153.09 = 149.41; margin 149.41 - 143.12 = 6.29 | S4-2 pass, measured 6.29 (s4_checks_r5.json) | yes |
| S4-2 margin against the F4 value at 70 | 149.41 - 106.75 = 42.66 | not computed by the code | |

S4-2 reads `core.min_exposed` and the drawn core and nut-plate pieces. No kerf key enters it. Its result at r5 is correct and unchanged.

## 3 Answers to the Engineer's three questions

(a) `core.min_exposed` stays 143.12 in the sketches. It is a params key, params stays fixed to Step 4c (Design Notes 6), and an overlay leaf would shadow it (K2). 143.12 is 36.37 above F4 at the 70 kerf, so S4-2 is conservative: margin 6.29 against 143.12, 42.66 against 106.75. At 4c, 106.75 is promoted together with the 70 kerf, if the 70 kerf survives (b).

(b) `dome_pole_offset` does not close at 70. The pole is the kerf centre minus the sphere radius. At the head top that is 70 - 71.4375 = -1.4375 (DERIVED): on the axis the kerf sphere reaches 1.44 below the drill tip. The 7 in sphere radius 71.4375 is longer than the 70 standoff. In the 7 in model the head length and the kerf standoff were both 106.369, so the pole sat 34.93 above the tip. Shortening the head (Design Note 37 C1) and putting the kerf at its top (Design Note 38 R3) without a 6 in sphere radius leaves no pole inside the head. The sphere radius belongs to the iris / cutter envelope that Quinn was asked for at C1. The radius is for Sean or Quinn to set.

(c) The 1.32 mm surface stub is a product of the mixed code. With the pole from the same kerf centre (FIX below), the 100 mm core on the carrier gives 1.32 at r 50 and -19.10 on the axis (183.40 - 202.50): the cut would go 19.10 into the carrier top on the axis. With the r5 code it reads 17.27 on the axis and 1.32 at the surface. A sphere surface cannot sit below its own pole, so the r5 pair is impossible.

## 4 New finding

**LF1.5r3-1 (FIX, to the Engineer). `slice_numbers` mixes two kerf positions; the S4 r5 RPT `advance` reports an impossible dish.** checks_s4.py l.90 reads `drill.kerf_standoff_jig` 70. l.91 reads `drill.dome_pole_offset`, which derives from 106.369. The r5 record (MEASURED, wip/s4_checks_r5.json) prints "least slice 76.44 (axis), 92.39 (r 50)", "stub on the stop 177.27 (axis) to 161.32 (surface)" and "stub 17.27 (axis) to 1.32 (surface)". On a spherical kerf the surface point lies above the pole, so the slice at r 50 is smaller than the slice on the axis, and the stub at the surface is longer than the stub on the axis. All three pairs are inverted. The spec text s4_spec l.127 names `drill.kerf_standoff_jig` as its source and still prints the 106.369 numbers (56.02, 197.69, 37.69), so the text disagrees with the record. No check asserts these values, so every gate is green.

Fix: l.91 `pole = kc - g("iris.face_radius_core")`. This is the identity `dome_pole_offset = kerf_standoff - face_radius_core` written once, so pole and surface share one kerf centre. The spec advance text and its source drop `drill.dome_pole_offset` and are re-stated from the record.

Dry run (MEASURED; patched copy D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3lof\dry\checks_s4.py, probe py\lof.py, log dry\lof_dry.log):

| Item | 106.369, live | 70, live (r5) | 70, fixed | 106.369, fixed |
|---|---|---|---|---|
| dome pole z_A | 219.772 | 219.772 | 183.403 | 219.772 |
| sphere at surface z_A | 240.186 | 203.817 | 203.817 | 240.186 |
| least slice axis / r 50 | 76.439 / 56.024 | 76.439 / 92.393 | 112.808 / 92.393 | 76.439 / 56.024 |
| 0.75 m slices / removed | 7 / 572.728 | 7 / 572.728 | 5 / 609.097 | 7 / 572.728 |
| 0.75 m stub on the stop axis / surface | 177.272 / 197.686 | 177.272 / 161.317 | 140.903 / 161.317 | 177.272 / 197.686 |
| that stub on the carrier: top / exposure / slices | 379.772 / 226.681 / 2 | same | 343.403 / 190.313 / 1 | 379.772 / 226.681 / 2 |
| 100 core on the carrier stub axis / surface | 17.272 / 37.686 | 17.272 / 1.317 | -19.097 / 1.317 | 17.272 / 37.686 |

Hand checks (DERIVED): pole 254.84 - 71.4375 = 183.4025; slice 296.21 - 183.4025 = 112.8075; slices floor(496.29 / 112.8075) + 1 = 4 + 1 = 5; removed 792.50 - 183.40 = 609.10; stub 183.40 - 42.50 = 140.90. At 106.369 the fixed code returns the accepted r2 numbers to 0.001, so the formula change alone moves nothing. At 70 it reports a pole below the tip and a negative stub on the carrier (the (b) conflict). The dry run runs, and the geometry it reports does not close. Under rule (h), the formula change goes to the Engineer with this dry run. The value conflict (sphere radius 71.4375 against the 70 standoff) goes to the orchestrator for Sean, alongside the C1 iris / cutter envelope request to Quinn. Until that ruling, the other admissible state keeps l.90 on params `drill.kerf_standoff` for the slice arithmetic only, with the kerf line as the only reader of the 70 key. That reverses part of the P9r3 change and is the orchestrator's to choose. It is not a class repeat: no earlier Loftsman finding of this class (one kerf datum read from two keys) was raised in Step 1.5.

No other geometric or arithmetic error in the P9r3 S4 change. The kerf line z_rule (tip + 70), the label key and the l.715 shape text (296.21 = 153.09 + 143.12, 36.37 above the kerf line) agree with the hand values.

## 5 Signatures

| Rule or change | State |
|---|---|
| `drill.kerf_standoff_jig` 70 as an overlay key (no shadow of params, K2) | SIGNED |
| S4 line_kerf at tip + 70 (z_A 254.84, z_S 314.84) and its label | SIGNED |
| S4-2 exposure under the 70 kerf (margin 6.29 against 143.12, conservative by 36.37) | SIGNED |
| `checks_s4.slice_numbers` reading `drill.kerf_standoff_jig` | NOT SIGNED: LF1.5r3-1 (pole and surface from two kerf positions; RPT `advance` inverted; spec l.127 text stale) |

## 6 Runs

The only run was the slice_numbers probe above: Params() from the live docs/sketches, checks_s4 imported from the patched scratch copy, and a second module load of the live checks_s4 for comparison. No --controls, no --only. LF1.5r3-1 touches only the RPT advance item, which no control asserts. When the fix lands, the touched selection is `--only "RPT*" "S4-*"` plus --fast. TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, python -B. No process left running.

## Gameplan lines to change

1. Detail 1.5, line 387 (acceptance order). Supersedes step1.5_loftsman_r2_recheck.md item 1.
Old:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r11, S2 r12, S3 r10, S4 r3 first, S6 is re-run on those records, then S6 r1 is accepted; M1 rounds on S6 run on wip records with record links reported "pending accept".
```
New:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r13, S2 r14, S3 r12, S4 r5 first, S6 is re-run on those records, then S6 r3 is accepted; S2 r14 is re-run after S1 r13 is accepted and before its own `--accept` (its tip_force_footprint reads the latest accepted S1 mass report: 351 / 379 / 563 / 269 N on r10; Loftsman 1.5 (e) FIX 2, r3 sign-off); M1 rounds on S6 run on wip records with record links reported "pending accept".
```
