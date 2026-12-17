# Step 12.8: saw cut jigs (outer and inner barrel)

## Corrections to the brief

1. The lane 5 collar is two halves with two 1.0 splits. A two-half jig can step axially at the splits and break the reference face, and it does not slide on. The cut jigs are one-piece rings with one axial slit; the clamp hardware, offsets, counterbore and nut pocket are copied from the collar.
2. Slit gap 2.0, not 1.0. One slit takes up the whole bore clearance: closing 0.3 of diametral clearance uses 0.94 of the gap (DERIVED, 0.3 x pi). A 1.0 gap would be nearly closed before the bore grips the tube; 2.0 leaves about 1.0 of clamp travel.
3. Use note: added after the TD-09 edit landed, as TJ-01/TJ-02 in a "Saw cut jigs" table in release/topend/cut_list.md via gen_topend_release.py (GEN_TOPEND_OK; release_check 0 failures).

## Parts

| | OUTER CUT JIG | INNER CUT JIG |
|---|---|---|
| Tube OD | 152.4 (DECLARED) | 139.7 (DECLARED) |
| Bore | D152.700 (MEASURED) | D140.000 (MEASURED) |
| Ring OD | D164.700 (MEASURED) | D152.000 (MEASURED) |
| Radial wall | 6.00 (MEASURED) | 6.00 (MEASURED) |
| Height | 40.00 (MEASURED) | 40.00 (MEASURED) |
| Slit gap | 2.000 (MEASURED) | 2.000 (MEASURED) |
| Screw axis x | 85.15 (MEASURED) | 78.80 (MEASURED) |
| Footprint | 174.5 x 164.7 x 40.0 (MEASURED) | 161.8 x 152.0 x 40.0 (MEASURED) |
| PLA mass | 0.162 kg (DERIVED, solid) | 0.150 kg (DERIVED, solid) |

- Bore = tube OD + 0.3 diametral (DECLARED): slides on with the screws loose, clamps when tightened.
- Clamp boss on the slit: y +-18, out to screw axis + 7. 2 x ISO 4762 M5 x 35 + 2 x ISO 4032 M5 nuts, tangential (axis along y) at z 11 and 29, screw axis 8.8 outside the bore (DECLARED, from te_barrel.collar). Clearance D5.5, head counterbore D10 from y +14 out, hex nut pocket AF 8.4 from y -14 out.
- Reference face z 0: one planar face, tilt to the bore axis 0.00 deg (MEASURED). Bore edge sharp. Top bore edge 1.5 x 45 lead-in (DECLARED).
- Print: reference face down on the bed, no supports, PLA. Fits the XL (largest footprint 174.5).

## Checks

- Sentinel: `CUT_JIG_OK` on both parts; STEP reread volume equals the model volume (130562 / 121112 mm3, MEASURED).
- Clamp hardware: M5 shank, head (D8.5 x 5) and nut (8.0 AF x 4.7) solids against each jig: overlap 0 mm3 (MEASURED). Shank to bore 6.30 (MEASURED). Screw tip 2.3 past the nut (DERIVED).

## Files

- `build_parts/pd_cut_jig.py` (both jigs). Run from the repo root: `freecadcmd -c "exec(open('build_parts/pd_cut_jig.py').read())"`.
- `OUTER CUT JIG.FCStd`, `OUTER CUT JIG.step`, `INNER CUT JIG.FCStd`, `INNER CUT JIG.step` (repo root).

## Use note (in release/topend/cut_list.md)

| Id | Part | Jig | Use |
|---|---|---|---|
| TJ-01 | outer_barrel | OUTER CUT JIG (repo-root `OUTER CUT JIG.step`), 2 x M5 x 35 + nuts | Mark the cut line with the 1 m scale. Slide the jig over the tube end, lead-in (chamfered) end first, screws loose. Set the flat reference face (the bed-down face) on the line, tighten both M5. Saw along the reference face, blade flat on it. File the end square to the face. |
| TJ-02 | inner_barrel | INNER CUT JIG (repo-root `INNER CUT JIG.step`), 2 x M5 x 35 + nuts | Same, on the 5.500 in tube. |
