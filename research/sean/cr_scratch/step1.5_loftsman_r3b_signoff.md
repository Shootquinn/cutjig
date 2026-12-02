## Corrections to the brief

1. The fix pass names S4 r6 as a record revision. The S4 r6 RPT `advance` (wip/s4_checks_r6.json) and s4_spec l.127 carry the same text, word for word (MEASURED). The S4 r5 record named in my r3 file is superseded by r6.
2. The pre-change tree for the red checks is D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3b\pre_tree. My copies: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3blof\pre (pre_tree sources with the live step15r2b_fixtures.py dropped in) and ...\p9r3blof\live (live sources). Probes py\probe.py and py\k2.py; logs probe.log and k2.log in the same folder.

Keys read (DECLARED unless tagged otherwise): params `stop.height_z` 184.84 (DERIVED), `drill.kerf_standoff` 106.369 (ASSUMED), `drill.dome_pole_offset` 34.9315 (DERIVED, stored value), `iris.face_radius_core` 71.4375 (VERIFIED), `core.diameter_nominal` 100, `core.min_exposed` 143.12 (DERIVED), `core.length_install` 750, `collar.top_above_plate` 6.75; overlay `drill.kerf_standoff_jig` 70, expr `drill.head_length` (ASSUMED), `drill.head_length` 70 (ASSUMED), `carrier.length` 160 (ASSUMED).

## 1 Findings

| Item | State | Measurement |
|---|---|---|
| LF1.5r3-1 (slice_numbers mixed two kerf data; RPT `advance` inverted) | CLOSED under Design Note 40 R2 | checks_s4.py l.90 `kc = tip + drill.kerf_standoff`, l.92 `pole = tip + drill.dome_pole_offset` (MEASURED, live). kerf centre - pole = 291.209 - 219.772 = 71.437 = `iris.face_radius_core` (MEASURED, probe). Control: SLICE-Z clean live, fires 4 on the pre-change code; SLICE-B fires 4 live (MEASURED, probe.log) |
| r3 FIX 2 (S2 mass-report read, acceptance order) | OPEN (orchestrator, M2 acceptance order; not a class repeat) | wip/s2_checks_r14.json still reads s1_mass_report_r10.json (MEASURED). Gameplan l.387 still names S1 r11, S2 r12, S3 r10, S4 r3, S6 r1 (MEASURED). The gameplan item below restates it at S4 r6 and S6 r4 |

No class repeat.

## 2 Hand recomputation of slice_numbers on the 106.369 basis (DERIVED; code value MEASURED, live probe)

sqrt(71.4375^2 - 50^2) = sqrt(5103.316 - 2500) = 51.023. Cores stop at z_A 42.50, carrier top 202.50, nut-plate top 153.09.

| Quantity | Hand | Code |
|---|---|---|
| kerf centre | 184.84 + 106.369 = 291.209 | 291.209 |
| dome pole | 184.84 + 34.9315 = 219.7715 | 219.772 |
| sphere at the core surface | 291.209 - 51.023 = 240.186 | 240.186 |
| minimum core top | 153.09 + 143.12 = 296.21 | 296.21 |
| least slice axis / r 50 | 296.21 - 219.7715 = 76.4385 / 296.21 - 240.186 = 56.024 | 76.439 / 56.024 |
| 0.75 m sliceable, tip span | 42.50 + 750 - 296.21 = 496.29; first tip 792.50 - 111.37 = 681.13 | 496.29; 681.13 |
| slices / removed | floor(496.29 / 76.4385) + 1 = 6 + 1 = 7; 792.50 - 219.77 = 572.73 | 7 / 572.728 |
| 0.75 m stub on the stop axis / surface | 219.77 - 42.50 = 177.27 / 240.19 - 42.50 = 197.69 | 177.272 / 197.686 |
| that stub on the carrier: top / exposure / slices / removed | 202.50 + 177.27 = 379.77 / 379.77 - 153.09 = 226.68 / floor(83.56 / 76.44) + 1 = 2 / 379.77 - 219.77 = 160.00 | 379.772 / 226.681 / 2 / 160.0 |
| least core on the stop / carrier | 296.21 - 42.50 = 253.71 / 296.21 - 202.50 = 93.71 | 253.71 / 93.71 |
| 100 core on the carrier: slices, stub axis / surface | top 302.50, 6.29 above 296.21: 1 slice; 219.77 - 202.50 = 17.27 / 240.19 - 202.50 = 37.69 | 17.272 / 37.686 |

Every pair reads the right way round: slice at r 50 (56.02) below the axis slice (76.44); surface stubs (197.69, 37.69) above the axis stubs (177.27, 17.27). The spec l.127 text and the r6 RPT carry these numbers to 0.01. They equal the accepted S4 r2 numbers and the "106.369, fixed" column of my r3 dry run.

## 3 Red on the pre-change code (MEASURED, my run)

| Control | Pre-change tree | Live tree |
|---|---|---|
| SLICE-Z | fires 4: "kerf centre 254.840 - dome pole 219.772 = 35.069, not iris.face_radius_core 71.4375 (two kerf data)" plus three "(dish inverted)" pairs | clean: kerf centre 291.209, pole 219.772, 76.44 / 56.02 |
| SLICE-B | fires 4 (same reasons) | fires 4 (same reasons; manifest planted 4) |
| K2-B8 | clean: "69 expr leaves agree within 0.05" (the 71 plant passes; red) | fires 1: "overlay drill.kerf_standoff_jig: value 71 vs expr drill.head_length = 70.00, 1.00 apart" |
| K2-Z2 | clean, 69 expr leaves | clean, 70 expr leaves |

SLICE-B is identical on both trees because it plants the P9r3 mixed form itself. Its red evidence is SLICE-Z firing on the pre-change code with the same four reasons.

## 4 K2 expr `drill.head_length` on `drill.kerf_standoff_jig`

The overlay leaf now reads value 70, expr "drill.head_length" (MEASURED, proposed_params.yaml l.16). Its only reader is the S4 kerf line (s4_spec l.702 keys, l.703 z_rule tip + 70 = z_A 254.84). A head-length edit that leaves the 70 behind now fails K2 (K2-B8). The leaf does not shadow params `drill.kerf_standoff` (K2 "no shadow" live). The source text states that the slice arithmetic stays on params until Step 4c. Correct.

## 5 New findings

None that block. One note, no gate:

LF1.5r3b-N1 (NOTE). SLICE-Z asserts one kerf datum (kerf centre - pole = face radius) and the dish orientation. It does not pin the basis to params `drill.kerf_standoff`. A slice_numbers that took both kerf centre and pole from `drill.kerf_standoff_jig` 70 (the r3 FIX form I proposed, which Design Note 40 R2 declined) passes SLICE-Z: pole 183.40, slices 112.81 / 92.39, stubs 140.90 / 161.32 and -19.10 / 1.32, all in order (DERIVED, r3 dry-run table). The 106.369 basis is held by the code and the spec text, and no check reads the advance values. Design Note 40 R2 sets a value; it is not a new rule under (h). The basis changes at Step 4c in any case. Recorded for the 4c promotion of the kerf key.

## 6 Signatures

| Rule or change | State |
|---|---|
| `checks_s4.slice_numbers` wholly on params kerf and pole (106.369 basis), Design Note 40 R2 | SIGNED |
| S4 r6 RPT `advance` and s4_spec l.127 text and source | SIGNED (hand values in section 2 agree to 0.01) |
| SLICE-Z / SLICE-B | SIGNED (SLICE-Z red on the pre-change code, section 3) |
| `drill.kerf_standoff_jig` expr `drill.head_length`, K2-B8 | SIGNED (K2-B8 red on the pre-change overlay, section 3) |
| S4 kerf line at tip + 70 (z_A 254.84), S4-2 exposure 6.29 | signed at r3; S4 r6 pixels = r5 (Engineer cmp), unchanged |

## 7 Runs

Two probes, no `--controls`, no `--only`: py\probe.py (SLICE-Z, SLICE-B and slice_numbers on the pre and live copies) and py\k2.py (sketch_common.k2 on k2_b8 and k2_z2, pre and live copies). TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, MPLBACKEND=Agg, python -B. Each process ran to exit; none left running.

## Gameplan lines to change

1. Detail 1.5, line 387 (acceptance order). Supersedes step1.5_loftsman_r3_signoff.md item 1.
Old:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r11, S2 r12, S3 r10, S4 r3 first, S6 is re-run on those records, then S6 r1 is accepted; M1 rounds on S6 run on wip records with record links reported "pending accept".
```
New:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r13, S2 r14, S3 r12, S4 r6 first, S6 is re-run on those records, then S6 r4 is accepted; S2 r14 is re-run after S1 r13 is accepted and before its own `--accept` (its tip_force_footprint reads the latest accepted S1 mass report: 351 / 379 / 563 / 269 N on r10; Loftsman 1.5 (e) FIX 2, r3 and r3b sign-offs); M1 rounds on S6 run on wip records with record links reported "pending accept".
```
