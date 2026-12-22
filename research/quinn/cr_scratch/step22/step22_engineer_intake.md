# Step 22.0 The Engineer: QMOD intake, iris gearbox

Source: `CUT JIG - QMOD.step` (repo root, 147,873,630 bytes, STEP time stamp 2026-12-21T17:24:50-08:00, sha256 458d7746...762b). Comparison export: 2026-12-16 QMOD at `C:\Users\QUINNM~1\AppData\Local\Temp\qmod19\CUT JIG - QMOD.step` (sha256 1a831e6d...6e6). FreeCAD 1.1.4 `freecadcmd`, `Import.insert`, global placements.

Frame: drill axis = global Z through x 0, y 0 (rod and all coaxial faces centred at 0, 0 within 0.05 mm, MEASURED). z is global, mm, up positive. z_F = z - 1832.39 (back cap top face = release z_F 0, `join_dz` 1832.390). All values MEASURED unless tagged.

Scripts and logs: `step22/intake/` (`tree.py`, `read22.py`, `slice22.py`, `extract22.py`, `gearbox_section.FCMacro`, `*_log.txt`, `read22_new.json`, `read22_1216.json`, `tree_new.txt`, `tree_1216.txt`).

## 1. Product tree, drill top end

From the STEP text (PRODUCT / NEXT_ASSEMBLY_USAGE_OCCURRENCE). Unnamed bodies take their FreeCAD label (SOLIDnnn); the role is from geometry.

- DRILL
  - IRIS BEVEL GEAR: `te_iris_flange`; `SOLID004` (iris bevel, 96T teeth up)
  - INNER BARREL; TEFLON BARREL SLEEVE; IRIS WORKINGS (103 bodies, z 901 to 1000, not in the top end)
  - OUTER BARREL: `te_backcap`; `te_barrel_collar_a` (`te_barrel_collar_b`, `SOLID005`); `SOLID006` (outer barrel tube)
  - DRILL BEVEL GEAR: `te_race_ball_00`; `SOLID007` (drill bevel, teeth down)
  - MOTOR BOX: 3 stub shafts, 2 motor envelopes, 4 bushings, 2 jaw couplings, 2 pinions, `SOLID008` (support box). Out of scope.
  - PSRU UNIT: `te_sun_shaft`; `te_spider_in`; `te_spider_out`; `te_carrier_out_top`; `SOLID010` (ring housing, both 100T rings); `te_planet_in_` 018, 090, 162, 234, 306 (5); `te_planet_out_` 030, 150, 270 (3); `te_planet_pin_in_` a to e (5); `te_retainer_in_` a to e (5); `te_rod`; `te_sun_bushing_upper`; `te_ptfe_washer_sun_upper`; `te_ptfe_washer_aft`; `te_ptfe_washer_bottom`; `te_ptfe_sun_tie`; 16 planet thrust washers (`te_thrust_washer_in_lo_` a to e, `in_hi_` a to e, `out_lo_` a to c, `out_hi_` a to c).

Bodies with no occurrence in the export: output planet pins, sun tie screw head and sun tie nut (see 5). No separate bearings: every rotating joint is a PTFE washer, a sintered bronze bushing (`te_sun_bushing_upper`) or a printed bore on a pin or post.

## 2. Member table

z bands of gear teeth are DERIVED from the ends of the adjacent cylinder faces; they agree with release `te_psru.ring_in_z` and `ring_out_z`. Tooth counts by section (count of radius crossings on one slice at mid band).

| Member | z (global) | z_F | OD / tip | ID / root | Hex A/F | Teeth | Fixed to | Turns with |
|---|---|---|---|---|---|---|---|---|
| `te_rod` (16 hex) | 1783.06 to 1884.30 | -49.33 to +51.91 | corners 18.476 | | 16.000 | | iris flange by D3 cross pin at z 1852.30 (hole axis X) | iris flange |
| `te_iris_flange` | 1847.30 to 1864.30 | | 270.0 | hex pocket | 16.250 (z 1847.95 to 1863.59) | | `SOLID004` (contact 0.000) | iris bevel |
| `te_sun_shaft`, top journal | 1805.19 to 1817.19 | | 25.250 | clear bore 19.50 (to 1817.69) | | | | rod |
| `te_sun_shaft`, input hub | 1793.69 to 1804.19 | | 65.00 | | | | | rod |
| `te_sun_shaft`, input sun | 1776.19 to 1792.19 | -56.20 to -40.20 | 123.994 | root 114.836 | | 60 | | rod |
| `te_sun_shaft`, hex socket | 1781.06 to 1805.19 | -51.33 to -27.20 | | | 16.000 | | | |
| `te_sun_shaft`, waist | 1760.39 to 1776.19 | | 52.00 | | | | | rod |
| `te_sun_shaft`, output sun | 1744.09 to 1760.09 | -88.30 to -72.30 | 43.992 | root 34.564 | | 20 | | rod |
| `te_sun_shaft`, output hub and nose | 1727.26 to 1743.09 | | 32.00; nose 22.82 at z 1729 | M6 tapped bore z 1727.59 to 1774.59 (minor 4.934, major 6.12) | | | | rod |
| `te_planet_in_` x5 | 1775.19 to 1805.19 | | tip 42.672 | root 33.526; bore 16.30 | | 20 | | input spider (orbit r 80.000) |
| `te_planet_pin_in_` x5, D16 | 1774.99 to 1814.99 | | 16.00 | | | | `te_spider_in` holes D16 z 1806.69 to 1814.99 | input spider |
| `te_retainer_in_` x5 | 1772.99 to 1774.99 | | 22.0 | | | | pin bottom | input spider |
| `te_spider_in` | 1806.19 to 1818.19 | -26.20 to -14.20 | 192.00 | bore 31.70; recess 41.50 (z 1814.99 to 1818.19) | | | nothing (see 4) | input planets' orbit |
| `te_sun_bushing_upper` | 1806.37 to 1818.17 | | 31.70; flange 41.275 | 25.450 | | | `te_spider_in` bore | input spider |
| `SOLID010` ring housing | 1715.89 to 1793.19 | -116.50 to -39.20 | 220.00 | input ring tip 194.994, root 203.992; output ring same | | 100 and 100 | back cap: bore D220 fit (0.000 radial) and 3 radial M6 at z 1767.5 (tapped in housing, D6.6 clearance and D11.5 counterbore in the cap) | fixed |
| `te_planet_out_` x3 | 1731.09 to 1761.09 | | tip 82.320 | root 73.274; bore 20.30; hub 58.80 at bottom | | 40 | | output spider (orbit r 60.000) |
| `te_spider_out` | 1699.39 to 1764.12 | -133.00 to -68.27 | plate 204.00 (z 1719.09 to 1729.09); spigot 133.15 (z 1699.89 to 1716.59) | spigot bore 112.0; centre hole D6.2, counterbore D13.0 | | | inner barrel (spigot in barrel ID 133.35, 3 radial M6 tapped at z 1705.9 to 1710.9) | inner barrel |
| `te_spider_out` posts | 3 x D20 at r 60 (z 1729.59 to 1763.79, M6 tapped); 3 x D16 at r 80 (z 1732.59 to 1760.29, M6 tapped) | | | | | | integral | output spider |
| `te_carrier_out_top` | 1761.29 to 1766.29 | | 184.00 | 60.00; D20 post recesses at r 60, D6.2 and D5.5 screw holes | | | post tops (screws not modelled) | output spider |
| `te_backcap` | 1609.89 to 1832.39 | -222.50 to 0 | 236.00 (z 1702.46 to 1831.39) | bore 220.00 (z 1717.89 to 1831.39); 162.0 (z 1698.09 to 1714.89); skirt bore 152.60 on the outer barrel | | | outer barrel (skirt, radial tapped M6 at z 1624.5) | fixed |
| INNER BARREL top | top 1716.89 | -115.50 | 139.70 | 133.35 | | | output spider spigot | output spider |
| `SOLID006` outer barrel top | top 1694.39 | -138.00 | 152.40 | 146.05 | | | back cap skirt (0.100 gap) | fixed |
| `te_ptfe_washer_bottom` | 1715.89 to 1717.89 | | 204.0 | 162.0 | | | between cap floor and output spider plate | |
| `te_ptfe_sun_tie` | 1721.09 to 1722.09 | | 12.0 | 5.5 | | | under the spider counterbore floor (z 1722.09) | |
| `te_ptfe_washer_sun_upper` | 1805.19 to 1806.19 | | 60.0 | 26.5 | | | sun hub top to input spider | |
| `te_ptfe_washer_aft` | 1818.19 to 1820.19 | | 60.0 | 20.5 | | | input spider top to drill bevel (0.200 gap to `SOLID007`) | |

Stage order and rod entry (DERIVED from the table):
- The rod enters from the top through the iris flange (z 1864.3), the drill bevel bore D20 (z 1820.89 to 1843.89, 0.762 radial over the rod corners) and the sun clear bore D19.50.
- The input stage (60T sun, 20T planets, 100T ring) is the upper stage, nearer the rod entry. The output stage (20T sun, 40T planets, 100T ring) is the lower stage, next to the output spider and the inner barrel.
- The rod engages the hex socket at the top of the sun shaft. The socket runs z 1781.06 to 1805.19 (24.13 deep), inside the input hub and the input sun. Rod bottom z 1783.06: engagement 22.13 mm, rod end 2.00 above the socket floor. The rod end is 6.87 above the bottom of the input sun teeth and 22.97 above the top of the output sun teeth. Socket and rod are both 16.000 A/F in the model (line to line).

## 3. Back cap envelope and free space

- Back cap: OD 236.00, length 222.50 (z 1609.89 to 1832.39). Gearbox bore D220.00, z 1717.89 to 1831.39 (113.50 deep). Floor bore D162.0, z 1698.09 to 1714.89. Skirt bore D152.60 on the outer barrel (OD 152.40).
- Ring housing fills r 97.5 to 110.0 from z 1715.89 to 1793.19. Between the stages the housing has a lip at r 97.0, z 1761.39 to 1774.19.

Free space (DERIVED):

| Location | Radial | Axial |
|---|---|---|
| Input spider OD (r 96.0) to cap bore (r 110.0) | 14.00 | spider z 1806.19 to 1818.19 |
| Housing top (z 1793.19) to input spider bottom (z 1806.19), r 97.5 to 110 | | 13.00 |
| Input spider top (z 1818.19) to drill bevel underside, at the axis | | 2.20 (PTFE aft washer 2.0 in it, 0.20 gap) |
| Retainer bottom (z 1772.99) to output carrier plate top (z 1766.29) | | 6.70 |
| Sun waist (r 26.0) to output carrier plate bore (r 30.0) | 4.00 | carrier plate z 1761.29 to 1766.29 |
| Sun waist (r 26.0) to housing lip (r 97.0) between stages | 71.00 | z 1766.29 to 1772.99 clear of carrier and retainers (6.70) |
| Sun nose bottom (z 1727.26) to output spider face (z 1727.09) | | 0.17 |
| Sun journal (r 12.625) in bushing bore (r 12.725) | 0.100 | 11.8 |
| Input planet bore (r 8.15) on pin (r 8.00); output planet bore (r 10.15) on post (r 10.00) | 0.150 | |
| Output spider spigot (r 66.575) in inner barrel (r 66.675) | 0.100 | |

Free annulus, hex rod to sun root (DERIVED; rod across corners r 9.238, across flats r 8.000):

| Sun | Root r | To rod corners | To rod flats |
|---|---|---|---|
| Input 60T | 57.418 | 48.180 | 49.418 |
| Output 20T | 17.282 | 8.044 | 9.282 |

The output sun has a 32.0 hub below its teeth (r 16.0, z 1731.59 to 1743.09): 6.762 over the rod corners. The M6 tapped bore takes the centre of the sun from z 1727.59 to 1774.59; the rod does not reach it now.

## 4. Kinematics as exported

- Rod: driven by the iris flange (cross pin, hex pocket). Drives `te_sun_shaft` through the 16 A/F socket.
- `te_sun_shaft`: one body. Input sun 60T and output sun 20T turn together at rod speed.
- Input ring and output ring: one body (`SOLID010`), fixed to the back cap.
- Input spider: carries the 5 input planets on pins. It turns on the sun journal through `te_sun_bushing_upper`. Nothing else connects it. It idles at 60/160 = 0.375 of rod speed and carries no output torque (DERIVED).
- Output spider: carries the 3 output planets on integral posts. Joined to the carrier top plate and to the inner barrel spigot. Output stage ratio 1 + 100/20 = 6.000 (DERIVED).
- Ratio rod to inner barrel: 6.000 to 1 (DERIVED). The input stage meshes and turns but does not take part in the output path. Same path as the release top end (`te_sun.suns_integral` True).
- Sun axial retention: the release M5 tie screw and nut are not in the export. The sun has an M6 tapped bore and the output spider has a D6.2 hole and D13 counterbore, so the export implies a screw from below the spider into the sun (DECLARED, no screw body). `te_ptfe_sun_tie` still has the release D5.5 bore; an M6 screw does not pass it. Problem: a screw tightened into the sun clamps the sun (rod speed) to the output spider (1/6 rod speed) through a PTFE washer. The tie must be set with axial float, or the joint is a brake.

## 5. Gearbox changes

Against the 2026-12-16 export:

| Item | 2026-12-16 | 2026-12-21 |
|---|---|---|
| Output planet pins `te_planet_pin_out_` a to c | D20 x 45 at r 60, z 1721.29 to 1766.29 | removed. `te_spider_out` has 3 integral D20 posts, z 1729.59 to 1763.79, each with an M6 tapped bore |
| `te_spider_out` | plate OD 184, top z 1761.29 | plate OD 204, top z 1764.12 (post tops), +113,268 mm³. Centre counterbore D13 shortened to z 1718.09 to 1722.09, hole D6.0 to D6.2. Spigot top 1718.09 to 1716.59 |
| `te_carrier_out_top` | | +2,130 mm³: D20 post recesses, depth 2.50 at r 60, D6.2 screw holes |
| Sun tie | M5 screw head z 1719.09 to 1724.09, nut z 1765.94 to 1770.94, D5.5 bore in the sun | head and nut removed. Sun bore M6 tapped z 1727.59 to 1774.59, no nut pocket. Sun bottom 0.33 lower (z 1727.26) |
| `te_ptfe_sun_tie` | z 1724.09 to 1725.09 | z 1721.09 to 1722.09 (moved down 3.00, same size) |
| `te_ptfe_washer_bottom` | D184/162 | D204/162 |
| `te_ptfe_washer_sun_upper` | D40/25.5 | D60/26.5 |
| Output thrust washers (6) | lo D40/20, hi D28/20 | all D60 outside |
| `SOLID010` ring housing | OD face from z 1716.89 | OD face from z 1718.30; -1,655 mm³, cause not resolved |
| `te_backcap` | lip D146.4 z 1694.39 to 1696.09; bottom z 1610.39; bore D220 from z 1715.89 | lip removed; bottom z 1609.89; bore D220 from z 1717.89; +1,176 mm³ |
| INNER BARREL | top z 1712.89 | top z 1716.89 (+4.00) |

The tree diff otherwise shows sled and screw-support renames outside the gearbox. The rod, both suns' teeth, input spider, input planets, input pins, retainers and iris flange did not change (bbox and volume identical).

Against the release top end (`release/topend/bom.md`, `params.yaml`):
- TB-20 output planet pins (ISO 8734 D20 x 45, buy) are replaced by printed posts on TB-16.
- The release M5 sun tie (screw, DIN 985 nut, nut pocket) becomes the M6 tapped bore above.
- TB-21 `te_rod` is 101.24 long in both QMOD exports (DERIVED, z 1783.06 to 1884.30). The release saw length is 81.24.
- Tooth counts 60/20/100 and 20/40/100, orbit radii 80 and 60, spider z bands, socket z -51.33 to -27.20 and A/F 16 agree with `te_psru` and `te_sun`.

## 6. Collet holder rotary mount

No. CHRISTMAS TREE STAND has the same 14 occurrences as on 2026-12-16 (stand_saddle_plus/minus, washer, wingnut, holder, 7 collets, saddle_bar_minus/plus, SOLID002). No body named or shaped as a rotary mount, 50 mm arm or load cell lies below z 350 within 300 of the axis.

## 7. Extract and image

- Top-end extract: 55 bodies (DRILL group, without IRIS WORKINGS and MOTOR BOX; barrels and sleeve cut at z 1600). Global coordinates and labels are kept. Both files are over 20 MB, so they are outside the repo:
  - `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.step` (121,246,174 bytes, sha256 f4d9097a...a1f5c)
  - `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.FCStd` (33,264,447 bytes, sha256 0e5f163d...2a5a1)
- Section image: `step22/intake/qmod_gearbox_section.png` (3000 x 1800, GUI `saveImage`, cut plane y = 0.05, half at y < 0.05 removed, front view, z window 1675 to 1905). The plane is offset 0.05 because the OCCT common returns an empty solid at y = 0 for `te_sun_shaft` and `SOLID010`.

## Check runs

| Run | Time | Sentinel |
|---|---|---|
| `read22.py`, new and 2026-12-16 exports (parallel) | 96.9 s, 87.2 s | SENTINEL_DONE |
| `slice22.py` slices, flats, cylinders | about 4 min | stopped in the contact pass after 11 pairs. The next pair after `SOLID007` went over budget at 6.7 GB. Fits in 2 to 4 come from face radii and z, not distToShape |
| `extract22.py` | 68.4 s | SENTINEL_DONE |
| `gearbox_section.FCMacro` | 34.2 s | SECTION_OK |

SIGNED, The Engineer, 2026-12-21.
