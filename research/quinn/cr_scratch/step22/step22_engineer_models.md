# Step 22.3 Engineer: one FreeCAD model per concept

Source: `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.FCStd` (QMOD 2026-12-21 extract, global z, mm). Build, check and sentinel: `models/build_models.FCMacro`, log `models/build_models_log.txt` (ALL_DONE 635.1 s). Geometry per `step22_engineer_concept_{A,B,C}.md` and `step22_systems_recommendations.md` section 3.

## 1. Files

| File | Size, bytes | Solids | New or changed | Grey |
|---|---|---|---|---|
| `models/concept_A.FCStd` | 30,784,282 | 49 | 14 | 35 |
| `models/concept_B.FCStd` | 30,774,653 | 44 | 9 | 35 |
| `models/concept_C.FCStd` | 30,791,615 | 54 | 15 | 39 |
| `models/concept_R.FCStd` | 30,787,190 | 49 | 15 | 34 |

- Contents: back cap, ring housing `SOLID010`, rod, both spiders, output carrier plate, all planets, pins, the 16 planet thrust washers, `te_sun_bushing_upper`, the four PTFE washers, `te_ptfe_sun_tie`, and the inner barrel clipped to z 1690 to 1720. The drill bevel, iris flange, iris bevel, barrels, sleeve, collar and frame are not in the files.
- All parts are at their QMOD positions. Two groups in the tree: `new or changed` and `unchanged (grey)`. The back cap, ring housing and inner barrel are grey at 70 % transparency, so the gearbox shows through. The camera is set to isometric.
- The helical gear faces make up most of the 30 MB in each file (Orchestrator ruling: no size trim).

## 2. Parts and colours

Colours are the same in all four files. Unchanged parts: grey (0.72, 0.72, 0.74).

| Solid | Colour | A | B | C | R |
|---|---|---|---|---|---|
| `te_sun_in` (`te_sun_shaft` above z 1776.19) | orange | x | x | x | x |
| `te_sun_out` (`te_sun_shaft` below z 1767.29, plus a 40 A/F hex boss) | yellow | hex z 1767.29 to 1772.29 | | hex z 1767.29 to 1774.99 | hex z 1767.29 to 1774.99 |
| `te_sun_out_carrier` (sun and plate in one part) | yellow | | x | | |
| `te_carrier_in_low` | magenta | D190 x 7.70, hex socket 40.6, pockets D16 x 5.0, groove 4.0 deep, M4 countersinks | | D188, hex bore 40.2, 5 posts D20 to z 1806.19, M4 counterbores, no groove | D188, hex bore 40.2, 5 posts D20 to z 1806.19, pockets D16 x 5.0, groove r 53.5 to 66.5 x 3.6 |
| `te_planet_pin_in_a` to `e (D16x45)`, z 1769.99 to 1814.99 | cyan | x | x | (D16 x 40 grey) | x |
| `te_spider_in (reprint)`, 5 countersunk D6.6 holes at the post angles | purple | | | x | x |
| `te_ptfe_sun_mid`, z 1774.99 to 1775.99 | green | D60/D20 | D60/D20 | D60 | D60 |
| `te_ptfe_plate`, D100/D62, z 1766.29 to 1767.29 | light blue | | x | | |
| `te_screw_m4_csk_a` to `e` (ISO 10642, from below) | blue | x | | | |
| `te_screw_m4_shcs_a` to `e` (ISO 4762, from below) | blue | | | x | |
| `te_screw_m6_csk_a` to `e` (down through the spider into the posts) | dark red | | | x | x |

- Removed from all four: `te_sun_shaft`, `te_retainer_in_a` to `e`. A, B and R also remove the D16 x 40 pins. C and R also remove the PLA `te_spider_in`.
- Each D16 x 45 pin is the exported pin moved down 5.00 with its top end extended, so the M4 tapped bore stays in the bottom end.
- Hex clearances (DECLARED): A 0.30 per flat (concept A text); C and R 0.10 per flat (concept C value; the R text does not give one).

## 3. Neighbour check (new parts only)

Method: the overlap volume (boolean common) of each new part against every part in its file, against the drill bevel `SOLID007`, and against each other new part. Each neighbour is clipped to the new part's box plus 0.5 mm before the common. The check also includes three check-only ISO 7380 M6 head envelopes (D10.5 x 3.3) on the output carrier plate top at the r 60 holes, because the screws are not in the QMOD. Threshold 0.001 mm³.

| File | Overlap outside threads | Thread pairs (by intent) | Time |
|---|---|---|---|
| A | 0 | 5: M4 screw in the pin tapped end, 29.30 mm³ each | 99.4 s |
| B | 0 | 0 | 106.1 s |
| C | 3: `te_carrier_in_low` into the r 60 M6 button heads, 199.16 mm³ each | 10: M6 in the post tap drill 112.31 each; M4 in the pin 25.28 each | 122.1 s |
| R | 0 | 5: M6 in the post tap drill, 112.31 mm³ each | 111.2 s |

- The C overlap is Systems finding 3: the C2 plate has no underside groove, so even a 3.3 high button head at r 60 enters the plate underside. R and B have the 3.6 deep groove, and the heads have 1.30 clearance (DERIVED). A has the 4.0 deep groove, so the clearance is 1.70.
- Sentinel per file: the file was opened again after the save, every new solid was found by label and is valid. A, B, C, R: OK.

## 4. Problems

- None in A, B and R. C has the screw-head clash shown above; it stays in the C model as the concept defines it.

SIGNED, The Engineer, 2026-12-21.
