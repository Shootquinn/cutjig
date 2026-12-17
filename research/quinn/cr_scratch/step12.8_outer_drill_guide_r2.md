# Step 12.8: outer barrel drill guide r2

Files: repo root `DRILL GUIDE r2.step`, `DRILL GUIDE r2.FCStd`; builder `build_parts/pd_outer_drill_guide_r2.py` (sentinel OUTER_GUIDE_R2_OK). Source `DRILL GUIDE.step` untouched.

| Item | Value | Tag |
|---|---|---|
| Source OD / bore / relief | D200.0 / D153.0 z 899.5..988.5 / D154.18 z 988.5..990.5 | MEASURED |
| r2 OD | D195.0 (common with cylinder) | MEASURED |
| Lip | ID D140.0, 2.0 thick, z 988.5..990.5 (fills the relief); underside z 988.5 = stop face | MEASURED |
| Lip cover on outer barrel wall | barrel ID 146.05, OD 152.4: lip spans R70.0..R76.5, covers the full wall, 3.0 radial inside the tube ID | DERIVED |
| Hole pattern | 12 x D4.2 radial, 0 + 30n deg, row z 918.57 | MEASURED |
| Hole row to stop face | 69.93 | MEASURED |
| Guide hole length (bore wall to OD) | 21.0 (was 23.5), 5.0 x D4.2 | DERIVED |
| Height / footprint | 91.0 / D195 on the XL 360 bed | MEASURED |
| Volume / PLA mass | 1047110 mm3 / 1.30 kg solid (source 1181304 mm3) | MEASURED |
| Model check | one valid solid; xor vs primitive reference 0 (fuzzy 1e-3); STEP re-read volume within 3 mm3 | MEASURED |

Print: lip face (z 990.5) down on the bed, no supports. The lip is the first 2.0 of the print, the bore walls rise from it, the D4.2 holes are horizontal and bridge without support. 

Release: TD-08 (release/topend/drilling_templates.md) and the te_barrel_out row in release/drilling_templates.md name `DRILL GUIDE r2.step`; release_check 0 failures.
