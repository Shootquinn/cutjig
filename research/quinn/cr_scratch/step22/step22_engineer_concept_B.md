# Step 22.1 Engineer B: series path concepts, iris gearbox 16 to 1

Source: intake extract `qmod_topend.FCStd` (QMOD 2026-12-21 17:24), global z, mm, drill axis = Z. Scripts and logs: `concept_B/build_b.py`, `save_b.py`, `section_b.FCMacro`, `*_log.txt`. MEASURED = from the extract; DERIVED = arithmetic on MEASURED values; DECLARED = my choice. Quinn's 2026-12-21 correction applies: the sun nose rides the output spider cone as a conical bushing, and the M6 tie is snugged and backed off half a turn.

## 1. Coupling problem

- The input spider (`te_spider_in`, z 1806.19 to 1818.19) is above the input stage. The output sun (z 1744.09 to 1760.09) is below the input stage. The 60T input sun (z 1776.19 to 1792.19) and the rod (r 9.238 over corners) fill the axis between them. MEASURED.
- The input-carrier torque cannot go down the axis: the rod is there, and the rod must drive the input sun. It cannot go around the outside: the 100T rings (`SOLID010`, fixed) fill r 97.5 to 110 from z 1715.89 to 1793.19. MEASURED.
- It cannot go up and over: the input spider top is 2.20 below the drill bevel at the axis (PTFE aft washer 2.0 in the gap). MEASURED.
- The only open path is the five input planet pins (r 80). They pass through the input stage between the planets. Below the planets, the band from the output carrier plate top (z 1766.29) to the input planet thrust washers (z 1775.19) is open inside the housing lip (r 97.0). It now holds only the five 2 mm retainers. MEASURED.
- So a second input-carrier plate in that band, on the pin ends, takes the input-carrier torque down to the output sun. The rod and the input sun stay at the top, and the rod ends in the input sun (rod bottom z 1783.06, 7.04 above the split plane z 1776.19). The rod does not change.

## 2. Concepts

### B1: lower input-carrier plate integral with the 20T output sun (pick)

Members:
- `te_sun_in` (new, CF-PC, reprint of the top of `te_sun_shaft`): `te_sun_shaft` cut at z 1776.19. It keeps the top journal, the input hub, the 60T input sun and the 16 A/F hex socket (floor z 1781.06). Driven by the rod. Turns at rod speed.
- `te_sun_out_carrier` (new, CF-PC): the lower part of `te_sun_shaft` (z 1727.26 to 1767.29: nose, output hub, 20T output sun, waist D52, M6 tapped bore) and a plate D190 x 7.70 (z 1767.29 to 1774.99). The plate has 5 blind holes D16 x 5.0 deep at r 80 (z 1769.99 to 1774.99) for the pin ends. It has an annular groove on the underside, r 53.5 to 66.5, 3.60 deep (to z 1770.89), for the carrier screw heads. One print, plate face down on the bed, sun up. Height 47.73 (DERIVED), inside the XL envelope.
- Input pins `te_planet_pin_in` x5: ISO 2338 D16 x 45 (was D16 x 40, not ordered yet). The top end stays pressed in the input spider (z 1806.69 to 1814.99). The bottom end goes 5.00 into the plate. The pins straddle the planets between the two plates.
- `te_spider_in`, input planets, `te_sun_bushing_upper`, all 16 planet thrust washers, ring housing, output planets, `te_spider_out`, `te_carrier_out_top`, back cap, rod, iris flange, iris bevel: no change.
- Removed: `te_retainer_in` x5 and their M4 x 10 screws. The plate keeps the input planets on the pins.

Relative motion and the part at each joint (speeds as fractions of rod speed, DERIVED from 60/20/100 and 20/40/100, ring fixed):

| Joint | Speeds | Relative | Part |
|---|---|---|---|
| Input sun journal in input spider | 1 / 0.375 | 0.625 | `te_sun_bushing_upper`, no change (same relative speed as now) |
| Input sun bottom on plate top | 1 / 0.375 | 0.625 | new PTFE washer D60/D20 x 1.0, z 1774.99 to 1775.99, 0.20 float to the sun bottom (z 1776.19) |
| Input planets on pins and on plate | planet spin | | existing PTFE `in_lo` washers (z 1775.19 to 1776.19) now bear on the plate top; 0.20 float, same as on the retainers |
| Plate underside over output carrier plate | 0.375 / 0.0625 | 0.3125 | new PTFE washer D100/D62 x 1.0, z 1766.29 to 1767.29, inside the screw-head groove |
| Waist D52 in output carrier bore D60 | 0.375 / 0.0625 | 0.3125 | 4.00 radial gap, no contact |
| Sun nose on output spider cone | 0.375 / 0.0625 | 0.3125 | existing conical bushing and backed-off M6 tie, no change. Sliding speed falls from 0.833 rod speed (6 to 1 build) to 0.3125 |

Axial location (each member, DERIVED from the stack):
- `te_sun_out_carrier`: down on the spider cone (as now). Up through the plate, the `in_lo` washers and the planets to the input spider. The M6 tie limits lift as now.
- `te_sun_in`: down on the new washer on the plate. Up through `te_ptfe_washer_sun_upper` to the input spider (as now).
- Input spider: up through `te_ptfe_washer_aft` to the drill bevel (as now).

Assembly order (changes only):
1. Output spider, output planets, output carrier plate and its screws: no change.
2. PTFE washer D100/D62 on the output carrier plate. Lower `te_sun_out_carrier` sun first through the carrier bore D60 (sun tip D43.99). Turn it into the output planets. Snug the M6 tie from below and back it off half a turn.
3. PTFE washer D60/D20 on the plate centre. Lower `te_sun_in` onto it.
4. Subassembly: input spider with the 5 pins pressed, the bushing, the planets and the `in_lo` and `in_hi` washers on the pins. Lower it. Turn it so the planets mesh the input sun and the ring, and so the pin ends find the plate holes. The plate turns with the output sun in its planets, so it can be turned to the pins.
5. Rod, drill bevel and iris flange: no change.

Numbers that make it fit (MEASURED unless tagged):

| Fit | Value |
|---|---|
| Plate rim r 95.0 to housing lip r 97.0 | 2.00 radial (DERIVED; check below) |
| Plate top z 1774.99 to `in_lo` washer bottom z 1775.19 | 0.20 axial float, same as the retainers now |
| Input sun bottom z 1776.19 to new washer top z 1775.99 | 0.20 axial float (DERIVED) |
| Pin bottom z 1769.99 in plate hole, engagement | 5.00 (DERIVED: plate top 1774.99, D16 x 45 from 1814.99) |
| Pin hole bottom z 1769.99 to groove top z 1770.89 | radial separation: groove r 53.5 to 66.5, pins r 72 to 88: 5.5 radial (DERIVED) |
| Carrier screw heads at r 60 (holes D6.2, z 1763.79 to 1766.29, no counterbore) | ISO 7380 M6 head 3.3 high (DECLARED, heads not in the model) reaches z 1769.59; groove top z 1770.89: 1.30 clear. An ISO 4762 head (6.0 high) does not fit |
| Waist r 26.0 to output carrier bore r 30.0 | 4.00 radial |
| Rod bottom z 1783.06 to split plane z 1776.19 | 6.87; socket floor z 1781.06 stays in `te_sun_in` (4.87 floor) |

### B2: split suns, separate PLA plate keyed to a CF-PC output sun

- Same arrangement as B1. The plate is a PLA print. The output sun part ends at the plate bottom with a hex key (about 40 A/F, inside the D52 waist) that goes into a hex pocket in the plate.
- Changes against B1: one more part and one more joint in the T_b/6 torque path. The hex pocket in the 7.70 plate is the shorter key. Plate print is flat and simpler. Gear stays CF-PC.
- Same fits, same pins, same washers, same assembly order (key the plate onto the sun before step 2).

### B3: input sun driven from above, output sun on a central shaft (not workable)

- The output sun would need a shaft up the axis to the input spider. The rod is on the axis and must drive the input sun, so the rod would have to drive the input sun from above the input spider. The gap there is 2.20 (MEASURED). There is no room in the fixed back cap. Listed for completeness, not carried.

## 3. Pick: B1

Torque path (DERIVED, steady state, no losses; T_b = inner barrel torque; speeds as fractions of rod speed):

| Member | Speed | Torque / T_b |
|---|---|---|
| Rod, `te_sun_in` (60T) | 1 | 1/16 = 0.0625 |
| Input ring (reaction, fixed) | 0 | 5/48 = 0.104 |
| Input carrier: 5 pins total, input spider + plate | 0.375 | 1/6 = 0.167 |
| One input pin (at r 80) | | 1/30 = 0.0333; tangential force 0.417 N per N m of T_b |
| `te_sun_out_carrier` plate and 20T output sun | 0.375 | 1/6 = 0.167 |
| Output ring (reaction, fixed) | 0 | 5/6 = 0.833 |
| `te_spider_out` and inner barrel | 0.0625 | 1 |

- Ratio: (1 + 100/60) x (1 + 100/20) = 2.667 x 6 = 16.00. All members turn in the rod direction.
- At a given T_b, the output stage carries the same loads as the 6 to 1 build. The input stage and the five pins take load for the first time.
- Free-body note: the pin force on the plate acts 5.0 mm deep in the hole, at r 80 in a 7.70 plate. The pin is held at both ends (spider and plate), so the plate takes a shear load, no added moment arm on a print.

Tightest fit: 5.00 mm pin engagement in the plate (D16 x 45 is the longest pin that fits: the plate bottom cannot go below z 1767.29 over the output carrier plate). Tightest clearances: 0.20 axial float at the plate top and at the input sun washer.

Parts that change: `te_sun_shaft` (split into `te_sun_in` and `te_sun_out_carrier`, both CF-PC reprints); `te_planet_pin_in` D16 x 40 to D16 x 45 (not ordered); 2 new PTFE washers (D60/D20 x 1.0, D100/D62 x 1.0, from the 1.0 sheet on hand). Removed: 5 retainers, 5 M4 x 10 screws. Output carrier plate screws: ISO 7380 button head.

Risks:
1. Pin engagement 5.00 in the printed plate carries T_b/6 at r 80. A loose hole lets the plate turn on the pins and load one pin first. Print the holes as a press fit.
2. Input planets now load for the first time: the pin, planet bore and PTFE washer wear at the input stage are new at 16 to 1.
3. Five pins entering five blind holes at assembly step 4, with the planets meshing two gears at the same time. Chamfer the hole tops.
4. The output carrier screw heads are not in the model. A head over 3.3 high hits the plate groove roof.

## 4. Neighbour check and image

`concept_B/build_b.py` (new solids against input and output planets, 16 thrust washers, ring housing, output carrier plate, output spider, rod, bushing, sun upper washer; clipped to z 1726 to 1810) and `save_b.py` (`te_sun_out_carrier` with the nose against output spider, sun tie washer, output carrier plate). MEASURED:

| Pair | Overlap mm³ | Min distance |
|---|---|---|
| Any new solid to any neighbour | 0.0000 | |
| `te_sun_out_carrier` plate rim to ring housing | 0 | 2.000 |
| `te_sun_out_carrier` waist to output carrier bore | 0 | 4.000 |
| `te_sun_out_carrier` 20T to output planets | 0 | 0.131 (existing mesh backlash) |
| `te_sun_in` 60T to input planets | 0 | 0.132 (existing mesh backlash) |
| `te_sun_in` journal to bushing | 0 | 0.100 (as now) |
| D16 x 45 pins to input planet bores | 0 | 0.150 (as now) |
| `te_sun_out_carrier` to output spider, sun tie washer, output carrier plate | 0.0000 | |

- `build_b.py` stopped after the pair pass: `distToShape` of `te_sun_out_carrier` to the clipped output spider raised `BRepExtrema_DistShapeShape failed`. `save_b.py` replaced that line with the overlap volume (0.0000).
- The section macro returns an empty common when the cut plane crosses the M6 thread; it cuts the sun band (to z 1774.99, above the thread end z 1774.59) and the plate band separately.

Image: `concept_B/concept_B_section.png` (`section_b.FCMacro`, 3000 x 1800, cut y = 0.05, half y < 0.05 removed, front view). New parts: magenta (`te_sun_out_carrier`), orange (`te_sun_in`), yellow (new PTFE). The pins are off the cut plane (nearest at y 24.72), behind the input planets.

SIGNED, The Engineer (B), 2026-12-21.
