## Corrections to the brief

1. Tip force at the frame top 242.82 N against the hand 242.70 of the (e) review: the hand value used the r11 mass 170.691 kg, which carried the short column mass. With FIX 1's column mass the jig is 170.775 kg (MEASURED, s1_mass_report_r12.json). 170.775 x 9.81 x 304 / 2097.40 = 242.82 N; park 155.175 kg gives 220.64 N (DERIVED). Both agree with the record.
2. FIX 2 is not applied. S2 r13 tip_force_footprint still reads s1_mass_report_r10.json (351 / 379 / 563 / 269 N). Gameplan detail 1.5 line 387 still names S1 r11 and S2 r12 with no re-run clause (MEASURED, s2_checks_r13.json, gameplan.md l.387). This is the expected state before M2, because the item is an acceptance-order line.

Records read (wip, P9c state): s1_checks_r12.json, s1_mass_report_r12.json, s2_checks_r13.json, s6_checks_r2.json; live s1_mass_report.py l.69 to 73 and l.107, checks_s6.py l.1211 to 1251, s6_spec.yaml l.148 and the tie_post shapes, the s1 and s2 spec shapes.

## 1 Findings

| Item | State | Record value (MEASURED) | Hand (DERIVED) |
|---|---|---|---|
| FIX 1 tip force at the frame top | CLOSED | h_top = top_tie_plate z_max 2097.40; 242.82 N (load, start, capture_end), 220.64 N (park); CoM 423.15 / 444.40 / 582.36 / 364.19 N | 242.82 / 220.64 at M 170.775 / 155.175; CoM values unchanged within 0.1 N on the +0.084 kg |
| FIX 1 column mass | CLOSED | "steel-tube columns x3" 41.767 kg; length (2 x (1987.40 - 12) + 1987.40) = 5938.20 | 5938.20 x 7.0336 g/mm = 41.767 kg |
| FIX 2 S2 mass-report read | OPEN (orchestrator, M2 order; not a class repeat) | S2 r13 reads r10: 351 / 379 / 563 / 269 N | on S1 r12: 423 / 444 / 582 / 364 N. Gameplan item 1 below restates the line for r2 |
| FIX 3 reaction arm | CLOSED | "12.17 N per carriage at arm 274.00"; code takes cr = cx cos theta + cy sin theta (radial component on the column azimuth) | 10000 / (3 x 274.00) = 12.165 N |
| FIX 4 pinion forces | CLOSED | vertical 114.97, axial thrust 19.16, cone normal 116.56, tangential 21.76 (mean pitch r 153.20); iris 527.70 / 87.95, 451.59 / 75.26 | V / tan 80.5377 = 19.16; V / sin 80.5377 = 116.56; 10000 / (3 x 153.20) = 21.76; 527.70 / 6 = 87.95, 451.59 / 6 = 75.26 |
| FIX 5 s6_f6 text | CLOSED | "axis 1.09 / 0.44 m z_S, rim 1.22 / 0.57 m; S2 f6_eye_limits rule" | 1.09 / 0.44, 1.22 / 0.57 (review 1.11); S2 r13 0.44 / 0.57 |
| FIX 6 stock text | CLOSED | spec l.148: "5938.20 ... (41.8 kg, columns only ...) from one 6 m length (61.80 left before kerfs), three ... stubs 40 long (120) from a second length or offcut"; tie_post shapes in s1, s2, s6 carry "the three stubs from a second length or offcut" | 6000 - 5938.20 = 61.80 < 120 |

Bushing loads that P9b added beside FIX 4 (k_lever, Systems Engineer): k = (213.83 - 153.20) / 30 = +2.021 and (183.83 - 153.20) / 30 = 1.021. Inner 2.021 x 114.97 = 232.3 N, outer 117.4 N; iris 1066.4 / 538.7 and 912.6 / 461.0 N (DERIVED). All agree with the record.

The other (e) values still hold on r2 (MEASURED, s6_checks_r2.json): W 71.325 kg, 699.70 N, 233.23 per screw; highest moving point 2041.25 z_S, frame top 2097.40 z_S; S6-8 lateral 0.263 against 0.30, torque 0.071, sum 0.335; race 1583.10 / 1354.76 N; hanger 28.72 N/µm. The pad clearances are 14.43 / 46.62 against the hand 14.42 / 46.61, inside 0.01.

r2b Correction 2: the torque term is 0.0714 mm by the independent closed form of the (e) review, section 1.7 (k_t 5.12e8, 10 N m at r 205; DERIVED). The record's 0.071 is right. The 0.058 in the Design Note 37 addendum after P2f2 predates the box ring and is stale. It is the orchestrator's to note in the Progress Log; the ruling text stays Sean's.

## 2 Signatures

| Rule or change raised | State |
|---|---|
| FIX 1 (s1_mass_report.py h_top, column length) | SIGNED |
| FIX 3 (arm = radial coordinate) | SIGNED |
| FIX 4 (pinion force components) | SIGNED |
| FIX 5 (s6_f6 text, S2 rule values) | SIGNED (Designer re-sign of the text is still due) |
| FIX 6 (stock text) | SIGNED (Designer re-sign of the text is still due) |
| FIX 2 | not landed; no signature |

## 3 New findings

None. The fix pass introduced no geometric or arithmetic error in the items above.

## 4 Runs

`check_sketch.py --controls --only "RPT*" --jobs 4` on the live tree: Z 3/3, B 6/6, sibling_lint 0 over 28 pairs, wall 9.3 s (MEASURED). Log: D:\Unleashed Robotics\_scratch\cutjig\open15\p7rl\only_rpt.log; partial file wip/fixtures/controls_results_partial_20261202T151638Z_9852_67d5a5.json (PARTIAL, not a record). FIX 1 and 3 to 6 change only RPT items and spec text, so RPT is the only family touched. No full --controls. TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1.

## Gameplan lines to change

1. Detail 1.5, line 387 (acceptance order). Supersedes step1.5_loftsman_crossreview.md item 1.
Old:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r11, S2 r12, S3 r10, S4 r3 first, S6 is re-run on those records, then S6 r1 is accepted; M1 rounds on S6 run on wip records with record links reported "pending accept".
```
New:
```
Acceptance order in the one batch (Design Note 36; Systems Engineer 1.5 (b) FIX 12): S6 record certifiers resolve to the latest accepted, unstale S1 to S4 records, so at M2 `--accept` runs S1 r12, S2 r13, S3 r11, S4 r4 first, S6 is re-run on those records, then S6 r2 is accepted; S2 r13 is re-run after S1 r12 is accepted and before its own `--accept` (its tip_force_footprint reads the latest accepted S1 mass report: 351 / 379 / 563 / 269 N on r10, 423 / 444 / 582 / 364 N on r12; Loftsman 1.5 (e) FIX 2, r2 re-check); M1 rounds on S6 run on wip records with record links reported "pending accept".
```
