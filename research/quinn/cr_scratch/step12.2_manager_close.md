# Step 12.2 close: 3D sketch assembly (The Manager, 2026-12-05)

## 1. Re-run
`python -m pytest research/quinn/sketch3d/test_sketch3d.py -q`: `34 passed in 4.26s` (HEAD 95bc0f4, run 7 outputs). `git log 482566d..HEAD -- docs/sketches params.yaml research/sean`: empty; no sketch, params or Sean-side change from this step.

## 2. Designer fixes landed (six PNGs read: iso_load, iso_start, iso_capture_end, iso_park, iso_top_stop, section_screw_c)
- I1 azimuth -40: three columns and three screws visible in all five isos. Landed.
- I2 screw a, b, c labels and slot line C (+X) arrow on the base plate in all five. Landed; "screw c" sits under the G2 marker at load, park, top_stop.
- I3 yellow G1 to G6 markers keyed to the table in all five. Landed; G1/G4 and G3/G5 labels overlap at the receiver (table locations disambiguate).
- I4 moving parts alpha 0.4, green rotated copies, legend box; red envelopes now visible inside the drill. Landed.
- I5 top_stop title reads "top_stop = park + 5 (jackscrew.top_stop_overtravel)". Landed.
- S1 7 pt numbered labels keyed to a 77-row side list. Landed; top-end numbers still touch ("39 4 51", "19 2 53", 52 clipped at the right box edge).
- S2 hatched cut faces; title says "seen from +X". Landed.
- S3 chain lines at y 0 (drill axis) and y -205 (screw c axis), labelled. Landed.
- S4 floor z_S 0 and tip lines (1019.84, 244.84) labelled. Landed.
- S5 second panel at capture_end. Landed. Section also shows core_750 (13) at load, z 161 to 911 (A3-1), and hangers as inclined ellipse cuts (B1).
Residual overlaps are cosmetic; no re-gate.

## 3. Geometry findings and cross-sketch rows, as stated for Sean
The six G rows have an empty Note column; the report header does not say what any of them is. Judgement:

| # | Pair | What it is | Kind | Owner |
|---|---|---|---|---|
| G1 | receiver / receiver_spigot | Step 7 receiver includes the spigot S4 draws as its own row; one body twice | model-source | none (build) |
| G2 | drill_flange / v_insert | S3 flange section is solid where the S6 insert sits; no pocket drawn in S3 | sketch-source | Sean (S3 section) |
| G3 | collar / holder | Step 7 holder carries the collar S4 draws as collar; one body twice | model-source | none (build) |
| G4 | collet / core_seat | S4 core_seat is the ledge of the Step 7 Kd1 collet; one body twice | model-source | none (build) |
| G5 | washer / wingnut | S4 washer face 0.172 into the Step 7 nut seat; unchanged after B2 | S4 vs Step 7 stack mismatch | Sean |
| G6 | holder / receiver | Step 7 Kd1 holder to Step 7 receiver 0.125 against S1 declared G 0.2 | declared clearance not met by Step 7 models | Sean |

None is a design interference between two distinct parts. G6 is the only row where modelled parts miss a declared clearance.

Cross-sketch: 16 rows x 5 poses = 80 pose rows, all Step 7 model against its S1 r16 row; 0 between specs. The table states field and delta, no cause. The receiver z_max +12.000 row cleared and the z_min -12.000 (spigot) row appeared, as the cross-review predicted for B2.

Edits to `clash_report.md` (make them in `s3d_report.py` so a rebuild keeps them, or by hand; no rebuild):
1. G1 Note: "One body twice: the Step 7 receiver includes the spigot that S4 draws as receiver_spigot. Model-source; no design action."
2. G2 Note: "S3 drill_flange section is solid where the S6 v_insert sits (no insert pocket drawn in S3). Sketch-source; Sean: S3 section only."
3. G3 Note: "One body twice: the Step 7 holder carries the collar that S4 draws as collar (holder z_max +6.00 below). Model-source; no design action."
4. G4 Note: "One body twice: S4 core_seat is the ledge of the Step 7 Kd1 collet. Model-source; no design action."
5. G5 Note: "S4 washer face 0.172 into the Step 7 wing-nut seat; unchanged after the receiver re-placement. Sean: which stack governs."
6. G6 Note: "Step 7 Kd1 holder to Step 7 receiver 0.125 at r 70, z_S 109; S1 declares G 0.2. Sean: confirm g_min or the register fit."
7. B63 Note: "common raised: Null shape at every pose; this C pair is unchecked."
8. Under the cross-sketch table: "All 16 rows (80 pose rows) are Step 7 models against S1 r16 rows. receiver radial -20.0: S1 row includes the D200 shoulder (receiver_shoulder), Step 7 receiver has none; receiver z_min -12.0: Step 7 receiver includes the spigot (G1). holder radial +4.16, z_max +6.0: Step 7 holder envelope with its collar (G3). collet radial -0.30: Step 7 clamped Kd1 file against the S1 row diameter. wingnut y -19.86: S1 row span 230.00, Step 7 nut 190.28; Sean: which governs. Model-source; no design interference."
9. Under the geometry table: "Cross-review note for Sean: the S2 back_cap / hanger_90_30, _90_150 N source figure 0.32 mm2 is stale; the 3D strut clears the cap by 81.14 (N table)."

## 4. Done line
| Item | Status |
|---|---|
| T3D-0 to T3D-5 green | Met: 34 passed. A4 exempts the six hanger rows from T3D-2 x/y (z band checked; Engineer's ellipse-hull formula matched the built boxes to 9e-14). |
| Controls fire | Met: keys_read, drop_row, shift_band, move_part, push_c all pass in the suite. |
| One Loftsman and Topologist cross-review | Met: SIGNED WITH EDITS on run 5; edits applied as A3-1 to A3-5, B1 to B5 in run 7; no second round (ruling c). |
| Designer visual gate PASS, image-capable | Met: PASS WITH FIXES; all ten fixes landed (section 2). |
| Manager close | This file. Gameplan progress row and the save point stay with the orchestrator. |
| Findings to Sean as clash_report.md; no change to his sketches or params.yaml | No change made (section 1). Report content: gap below. |

Verdict: NOT READY. Gap: `clash_report.md` gives Sean six geometry findings with empty notes and 80 cross-sketch rows with no cause, so he cannot tell that G1, G3, G4 are one body modelled twice or that G5, G6 are his items. Apply edits 1 to 9 above; then READY with no re-review, rebuild or re-test.

## Orchestrator note (2026-12-05)
The nine report edits are in `s3d_report.py`; `clash_report.md` and `not_modelled.md` were regenerated from run 7 (G1 to G6 carry cause and owner); pytest 34 passed. One render pass staggered the labels; the section was checked by eye and is legible at sketch level. By the close's own condition the verdict is READY. Step 12.2 closed; the human relays `research/quinn/sketch3d/clash_report.md` to Sean.
