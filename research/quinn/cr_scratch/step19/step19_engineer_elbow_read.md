# Step 19.4 ruling 1: Carlos elbow screw holes (QMOD read)

Source: `C:\Users\QUINNM~1\AppData\Local\Temp\qmod19\CUT JIG - QMOD.step` (19.1b extract, sha256 1a831e6d...6e6, outside the repo). FreeCAD 1.1.4 `freecadcmd`, `Import.insert`, global placements. Script `C:\Users\QUINNM~1\AppData\Local\Temp\qmod19_scripts\elbow.py`; log `qmod19\elbow_log.txt`, sentinel `SENTINEL ELBOW_READ_DONE 48.6`, exit 0. Body: `CUT JIG - QMOD/FRAME/Carlos' Elbow`, 1 body in the model (the other two corners carry no copy), bbox x -126.47 to 121.47, y 447.94 to 609.69, z 1611.05 to 1691.05, 123 faces. All values MEASURED unless tagged.

## Result

VERIFIED, no text change to `report_draft_final.md` line 34. Every through hole in the elbow is 6.600 mm diameter (M6 clearance, inside 6.4 to 6.8), and every hole axis passes into top_bar_a or top_bar_b.

## Holes

| Hole set | Dia (mm) | Count | Axis | Bar on axis | Face of bar |
|---|---|---|---|---|---|
| Top plate, z 1681.05 to 1691.05 | 6.600 | 8 (4 per bar) | global Z | top_bar_a 4, top_bar_b 4 | top face, z 1681.05 |
| Bottom plate, z 1611.05 to 1621.05 | 6.600 | 8 (4 per bar) | global Z | top_bar_a 4, top_bar_b 4 | bottom face, z 1621.05 |
| Side wall | 6.600 | 8 (4 per bar) | horizontal, normal to the bar: (0.866, -0.5, 0) for bar a, (-0.866, -0.5, 0) for bar b | top_bar_a 4, top_bar_b 4 | inner side face (elbow wall contact face area 7443 mm² on bar a, 7437 mm² on bar b) |
| Counterbore, top plate | 8.600 | 4 | global Z, coaxial with 4 of the top holes, at z 1681.3 | top_bar_a 2, top_bar_b 2 | top face |

Total M6 clearance holes: 24 (DERIVED, 8 per face, three faces).

## Hole positions against the slots

- Side holes: z 1635.0 and 1665.0. Bar z 1621.05 to 1681.05, centre z 1651.05; holes at centre ±15.0 (DERIVED, 30-6060 slot centres at ±15 from the bar centre).
- Top and bottom holes, top_bar_a pair (-60.54, 481.42) and (-86.52, 496.42): separation across the bar normal (0.866, -0.5) is 30.0 mm (DERIVED), the 30-6060 slot pitch.
- Top and bottom holes, top_bar_b pair (62.14, 490.08) and (88.12, 505.08): separation 30.0 mm across the bar normal (DERIVED).

## Citation (ruling 2)

`research/quinn/gameplan.md` holds the Carlos elbow text ("Carlos elbow x3 replaces the 6 top gussets") at line 1387 at this read (the ruling names 1385; the gameplan gained two lines since 19.3b). Addendum item 15 now cites line 1387. `step19_approved_numbers.md` rebuilt as 19.1b built it: `step17/step17_approved_numbers.md` (198 lines) followed by the addendum, 309 lines, sha256 da69a7f39fbc7f014be4ac49d365133cd3b64539da3409e823128f546a289548. Diff against HEAD: that one line in each file.
