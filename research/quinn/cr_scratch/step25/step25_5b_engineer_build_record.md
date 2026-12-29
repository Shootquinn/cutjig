# Step 25.5b / 25.5c build record: 16 to 1 Wolfrom gearbox, herringbone, wide teeth
Files. Root: `wolfrom_gearbox_16to1.FCStd` (16 bodies, QMOD coordinates, colours), `wolfrom_gearbox_16to1.step` (25.1 MB, no threads modelled), `wolfrom_gearbox_16to1_section.png`, `wolfrom_gearbox_16to1_iso.png`. Step folder: `build_wolfrom_16.FCMacro` (46 s, `build_wolfrom_16.log`), `render_wolfrom_16.FCMacro` (25 s, `render_wolfrom_16.log`), `check_wolfrom_16.py` (402 s, `check_wolfrom_16.log`). FreeCAD 1.1 `freecadcmd.exe`; images from `freecad.exe`, `saveImage`.
Teeth (25.5c): width 32.0 per band (two halves of 16.0), helix 15.0 deg, transverse module 2.0, normal module 1.9319, pressure angle 20 deg. `FACE_W` and `BETA` are the first two parameters of the macro. Overlap ratio per half 0.68.

## Parts (9 printed, 1 washer, 6 screws)
| Body | Count | Description |
|---|---|---|
| `wg_sun_upper`, `wg_sun_lower` | 1 + 1 | 20 teeth z 1770.69 to 1802.69, split at the vee z 1786.69; 16.000 A/F socket through both, z 1760.69 to 1810.99; hubs D34 |
| `wg_planet_000/120/240` | 3 | one piece: rim A 40 teeth z 1770.69 to 1802.69, neck D34, rim B 20 teeth z 1737.19 to 1769.19 (vee z 1753.19); bore D16.3 |
| `wg_ring_housing` | 1 | OD 220.00, z 1715.89 to 1803.19; 100 teeth z 1770.19 to 1803.19 (the top face); land below the teeth, bore D189, z 1762.00 to 1770.19, with 6 blind radial M6 at z 1767.49 |
| `wg_output_ring` | 1 | one piece, no split: 80 teeth z 1730.09 to 1769.69, wall OD 186, floor plate D204 z 1718.09 to 1730.09 (12.0), spigot OD 133.15, bore 112.0, 6 radial M6 at z 1708.39 |
| `wg_carrier_upper` | 1 | plate D160 z 1802.99 to 1808.99 with three integral D16 pins down through the planets to z 1730.89 |
| `wg_carrier_lower` | 1 | plate D152 z 1730.89 to 1736.89 with three integral D22 posts at r 65, 60/180/300 deg, to z 1804.99, M6 tapped; three D16 bores for the pin ends |
| `wg_ptfe_washer_bottom` | 1 | D204/162 x 2.0, z 1715.89 to 1717.89, the present part |
| `wg_screw_m6_carrier_a/b/c` | 3 | M6 x 30 countersunk, upper plate into the posts |
| `wg_screw_m3_sun_a/b/c` | 3 | M3 x 35 cap screw, sun upper half into the lower half |

Carrier: located by the three planets on the pins; centre bores D46 pass the sun tips (D43.86). Each pin is integral with the upper plate and its end sits line to line in a D16 bore of the lower plate; the three post screws clamp the plates. Herringbone teeth set the axial position of the planets, the sun and the output ring; no planet thrust washers.

## Checks
- C1 PASS. Teeth counted on sections: sun 20, rim A 40, rim B 20, fixed ring 100, output ring 80. Ratio 16.000000. Planet axes 60.0000 from the sun, fixed ring and output ring axes, at 0, 120, 240 deg.
- C2 PASS. 9 meshes: common volume 0.000000 mm3; flank gap 0.136 each side (backlash 0.30 circular per mesh).
- C3 PASS. 45 neighbour pairs, common volume 0 except the declared thread fits (M6 in the posts 238.0 mm3, M3 in the sun lower half 30.0 mm3). Gaps: planet to planet 20.08; pin in planet bore 0.150 radial; post to rim A 9.80; planet to carrier plates 0.30 each side; lower plate to floor plate 0.80; lower plate rim to output ring tips 2.07 radial; output ring wall to housing land 1.50 radial; output ring top to rim A 1.00; rim A to land top 0.50; plate to housing bore 1.00 radial; plate to washer 0.20; spigot in barrel 0.100 radial; housing line to line in the D220 bore.
- C4 PASS. Housing OD 220.000. Axial stack, bore floor z 1717.89 to sun hub top z 1810.99: 93.10 against 102.50. Margin to the drill bevel underside (z 1820.39): 9.40. Housing top to the bevel underside at r 33 to 108.5 (z 1824.39): 21.20.
- C5 PASS. Sun turned 137 deg, carrier 22.8333, planet spin -34.25, output ring 8.5625 (sun / 16.0000): 9 meshes, common volume 0, flank gap 0.136.
- C6 PASS. 8 steps, largest common volume on any path 0.000000 mm3.

## Assembly order (on the bench, then into the cap)
1. Output ring on a stand ring, spigot down.
2. Housing down over the output ring (land r 94.5 over the wall r 93.0).
3. Carrier lower plate with posts down into the output ring (r 76.0 inside the tips r 78.068).
4. Planets one at a time: down at centre radius 55.5, then 4.5 outward into both rings at once. Rim A and rim B clear their ring tips at the same radius, 56.136, so the output ring is one piece.
5. Carrier upper plate down: pins through the planets into the lower plate, posts into the recesses, three M6.
6. Sun lower half up from below through the spigot bore, turning on its helix.
7. Sun upper half down from above, turning on its helix; three M3.
8. Washer on the cap floor; gearbox into the D220 bore; radial M6 in the housing and the spigot.

## Dimensions chosen here
- Teeth: addendum 1.0 and dedendum 1.25 on the normal module, profile shift 0, backlash 0.30. Tip/root radii: 20 teeth 21.932/17.585; 40 teeth 41.932/37.585; 100 teeth 98.068/102.415; 80 teeth 78.068/82.415.
- Rim B tooth centre on a rim A tooth centre (offset 0 deg), all planets. Gap between the rims 1.50.
- Carrier plates 6.00 thick. Pins D16 (0.15 radial in the bore); posts D22, recess 2.0 deep; M6 minor bore D4.934, 35 deep; D6.2 holes, 90 deg countersink D12.6; M3 at r 13 on the hex flats, D3.4 holes, D6.0 x 3.2 counterbores, D2.5 x 16 pilots.
- Housing bore D206 below the land, 45 deg chamfer under the land; M6 holes blind to r 97.0. Spigot OD runs to z 1717.09, then a 1.0 chamfer.

## Did not fit the brief
- Housing M6 at z 1767.49: the hole tops (z 1769.96) are 0.23 below the fixed ring teeth (z 1770.19). The 25.5b lip above the teeth is removed.
- Radial M6: 6 at each interface, on the 6 holes measured in the cap wall and in the inner barrel. The 25.5b brief says 3.
- Rod: the present 101.24 rod (bottom z 1783.06) engages 27.93, 3.63 of it in the sun lower half. A 119.61 rod (bottom z 1764.69) engages 46.30, 22.00 of it in the lower half.
- Sun lower half goes in from below, so the gearbox is built on the bench and lowered into the cap as one unit.
- The present spider chamfer overlaps the inner barrel top corner (chamfer r 66.875 at z 1716.89, barrel bore r 66.675). The new spigot clears it by 0.20.
- Iso image: output ring near quarter removed and carrier upper plate transparent, to show rim B and the sun.
