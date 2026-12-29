# Step 25.5b build record: 16 to 1 Wolfrom gearbox, herringbone
Files. Root: `wolfrom_gearbox_16to1.FCStd` (16 bodies, QMOD coordinates, colours), `wolfrom_gearbox_16to1.step` (24.7 MB), `wolfrom_gearbox_16to1_section.png`, `wolfrom_gearbox_16to1_iso.png`. Step folder: `build_wolfrom_16.FCMacro` (46 s, `build_wolfrom_16.log`), `render_wolfrom_16.FCMacro` (25 s, `render_wolfrom_16.log`), `check_wolfrom_16.py` (312 s, `check_wolfrom_16.log`). FreeCAD 1.1 `freecadcmd.exe`; images from `freecad.exe`, `saveImage`.

## Parts (9 printed, 1 washer, 6 screws)
| Body | Count | Description |
|---|---|---|
| `wg_sun_upper`, `wg_sun_lower` | 1 + 1 | 20 teeth, split at the vee z 1756.19; 16.000 A/F socket through both, z 1726.39 to 1772.49; hubs D34 |
| `wg_planet_000/120/240` | 3 | one piece: rim A 40 teeth z 1748.19 to 1764.19, neck D34, rim B 20 teeth z 1730.69 to 1746.69; bore D16.3 |
| `wg_ring_housing` | 1 | OD 220.00, z 1715.89 to 1773.00; 100 teeth z 1747.69 to 1764.69; lip D197 above the teeth with 6 radial M6 at z 1767.49 |
| `wg_output_ring` | 1 | one piece, no split: 80 teeth z 1724.59 to 1747.19, wall OD 190, floor plate D204 z 1718.09 to 1724.59, spigot OD 133.15, bore 112.0, 6 radial M6 at z 1708.39 |
| `wg_carrier_upper` | 1 | plate D160 z 1764.49 to 1770.49 with three integral D16 pins down through the planets |
| `wg_carrier_lower` | 1 | plate D152 z 1725.39 to 1730.39 with three integral D22 posts at r 65, 60/180/300 deg, M6 tapped; three D16 bores for the pin ends |
| `wg_ptfe_washer_bottom` | 1 | D204/162 x 2.0, z 1715.89 to 1717.89, the present part |
| `wg_screw_m6_carrier_a/b/c` | 3 | M6 x 20 countersunk, upper plate into the posts |
| `wg_screw_m3_sun_a/b/c` | 3 | M3 x 25 cap screw, sun upper half into the lower half |

Carrier: located by the three planets on the pins; no pilot on the sun or the rings (centre bores D46, sun tip D43.72). Each pin is integral with the upper plate and its end sits line to line in a D16 bore of the lower plate; the three post screws clamp the plates. Herringbone teeth set the axial position of the planets, the sun and the output ring; no planet thrust washers.

## Checks
- C1 PASS. Teeth counted on sections: sun 20, rim A 40, rim B 20, fixed ring 100, output ring 80. Ratio 16.000000. Planet axes 60.0000 from the sun, fixed ring and output ring axes, at 0, 120, 240 deg.
- C2 PASS. 9 meshes: common volume 0.000000 mm3; flank gap 0.131 each side (backlash 0.30 circular per mesh).
- C3 PASS. 45 neighbour pairs, common volume 0 except the declared thread fits (M6 in the posts 146.5 mm3, M3 in the sun lower half 25.7 mm3). Gaps: planet to planet 20.22; pin in planet bore 0.150 radial; post to rim A 9.84; planet to carrier plates 0.30 each side; lower plate to floor plate 0.80; output ring top to rim A 1.00; output ring plate to housing bore 1.00 radial; plate to washer 0.20; spigot in barrel 0.100 radial; housing line to line in the D220 bore; housing top to drill bevel underside 51.39.
- C4 PASS. Housing OD 220.000. Axial stack, bore floor z 1717.89 to housing top z 1773.00: 55.11 against 102.50. z saved 47.39.
- C5 PASS. Sun turned 137 deg, carrier 22.8333, planet spin -34.25, output ring 8.5625 (sun / 16.0000): 9 meshes, common volume 0, flank gap 0.131.
- C6 PASS. Largest common volume on any path 0.000000 mm3.

## Assembly order (on the bench, then into the cap)
1. Output ring on a stand ring, spigot down.
2. Housing down over the output ring (tooth tips r 98.139 over the wall r 95.0).
3. Carrier lower plate with posts down into the output ring (r 76.0 inside the tips r 78.139).
4. Planets one at a time: down at centre radius 55.5, then 4.5 outward into both rings at once. Rim A and rim B clear their ring tips at the same radius, 56.278, so the output ring needs no split.
5. Carrier upper plate down: pins through the planets into the lower plate, posts into the recesses, three M6.
6. Sun lower half up from below through the spigot bore, turning on its helix.
7. Sun upper half down from above, turning on its helix; three M3.
8. Washer on the cap floor; gearbox into the D220 bore; radial M6 in the housing and the spigot.

## Dimensions chosen here
- Teeth: addendum 1.0 and dedendum 1.25 on the normal module 1.8608, profile shift 0, backlash 0.30. Tip/root radii: 20 teeth 21.861/17.674; 40 teeth 41.861/37.674; 100 teeth 98.139/102.326; 80 teeth 78.139/82.326. The fixed ring is a new tooth form (present ring tip D194.994, root D203.992).
- Rim B tooth centre on a rim A tooth centre (offset 0 deg), all planets. Gap between the rims 1.50.
- Floor plate 6.50 thick (present spider plate 12.0); carrier plates 5.00 and 6.00; all z values above except those from the intake.
- Pins D16 (0.15 radial in the bore); posts D22, recess 2.0 deep; M6 minor bore D4.934, 25 deep; D6.2 holes, 90 deg countersink D12.6; M3 at r 13 on the hex flats, D3.4 holes, D6.0 x 3.2 counterbores, D2.5 x 14 pilots.
- Housing bore D206 below the teeth, lip D197, top z 1773.00. Spigot OD runs to z 1717.09, then a 1.0 chamfer.

## Did not fit the brief
- Radial M6: 6 at each interface, on the 6 holes measured in the cap wall and in the inner barrel. The brief says 3.
- Rod: QMOD rod bottom is z 1783.06, 10.57 above the socket top. A rod 33 longer (bottom at z 1750) engages both sun halves; the socket is open down to z 1726.39.
- Sun lower half goes in from below, so the gearbox is built on the bench and lowered into the cap as one unit.
- The present spider chamfer overlaps the inner barrel top corner (chamfer r 66.875 at z 1716.89, barrel bore r 66.675). The new spigot clears it by 0.20.
- STEP file is 24.7 MB (over 20 MB).
- Iso image: output ring near quarter removed and carrier upper plate transparent, to show rim B and the sun.
