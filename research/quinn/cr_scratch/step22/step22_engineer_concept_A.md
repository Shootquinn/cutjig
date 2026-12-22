# Step 22.1 Engineer A: series path for 16 to 1

Pick: **A1, lower input carrier plate on the input pins, output sun as a separate part with a hex drive into the plate.** Rod, back cap, ring housing, input spider, all planets, output spider and output carrier plate stay. Tightest new fit: **0.20 mm axial**, input sun bottom face to the new PTFE washer on the plate.

Frame and sources: global z, mm, from the intake (`step22_engineer_intake.md`) and `step22/intake/read22_new.json`. New face reads from `qmod_topend.FCStd`: `concept_A/probe_a.py`, `concept_A/probe_a_log.txt`. MEASURED = model; DERIVED = arithmetic on MEASURED values; DECLARED = my design value.

## 1. Coupling problem

- The rod enters from the top and ends in the 16 A/F socket of `te_sun_shaft` at z 1783.06 (MEASURED). The 60T input sun (z 1776.19 to 1792.19) and the 20T output sun (z 1744.09 to 1760.09) are one body. Both turn at rod speed. Ratio 6 to 1.
- For the series path the two suns must turn at different speeds, so `te_sun_shaft` must be cut in two.
- The input carrier must drive the output sun. The input spider `te_spider_in` is above the input stage (z 1806.19 to 1818.19). The output sun is below the input stage. A torque member from the spider to the output sun must pass the input sun band (z 1776.19 to 1792.19), and the only free path there is the input sun bore, which the rod and the rod-to-sun drive occupy.
- The input pins (`te_planet_pin_in`, D16, r 80, z 1774.99 to 1814.99, MEASURED) already pass the input sun band outside the sun. Their bottom ends are free, with only the 2.0 retainers (z 1772.99 to 1774.99) on M4 tapped ends (M4 bore r 1.65, z 1774.99 to 1784.99, MEASURED). The input carrier torque can be taken out at the pin bottoms, below the input stage, directly above the output stage.

## 2. Concepts

### A1 (pick): lower input carrier plate, floating output sun with hex drive

Member arrangement:
- `te_sun_in` (60T input sun): the top of `te_sun_shaft` cut at z 1776.19 (bottom of the input sun teeth). Keeps the top journal, input hub, input sun teeth and the 16 A/F socket (floor z 1781.06, 4.87 floor under the socket, DERIVED). The rod drives it as now.
- `te_carrier_in_low` (new): disc D190 x 7.70, z 1767.29 to 1774.99. Five pin pockets D16 x 5.0 deep at r 80 (z 1769.99 to 1774.99). Blind hex socket 40.6 A/F from below, z 1767.29 to 1773.29 (roof 1.70). Annular underside groove r 53.5 to 66.5, 4.0 deep, for the M6 heads on the output carrier plate at r 60 (see fits).
- `te_planet_pin_in`: ISO 2338 D16 m6 x 45 (was x 40, still on the to-buy list, not ordered). Top end unchanged at z 1814.99 in the spider blind hole; bottom z 1769.99 in the plate pocket. One M4 x 10 ISO 10642 countersunk screw from under the plate into each tapped pin end. The five `te_retainer_in` discs and their 2.0 steel plate buy line go.
- `te_sun_out` (20T output sun, new): the lower part of `te_sun_shaft` (cone nose, hub, 20T teeth, M6 tie bore) unchanged from z 1727.26 to 1760.09, plus a tube D52 (z 1760.09 to 1767.29) and a male hex 40 A/F (z 1767.29 to 1772.29) into the plate socket. The nose rides on the output spider cone and the M6 tie stays as set now.
- New PTFE washer D60/D20 x 1.0 on the plate top under the input sun (z 1774.99 to 1775.99).

Relative motions (DERIVED, rod speed w):

| Joint | Speeds | Bearing |
|---|---|---|
| Input sun journal in `te_sun_bushing_upper` | w to 0.375 w | unchanged; same 0.625 w slip as the idle spider has now |
| Input sun bottom to plate | w to 0.375 w | new PTFE D60/D20 x 1.0, 0.20 float |
| Plate bottom to output carrier plate | 0.375 w to 0.0625 w | 1.00 gap, no contact |
| Output sun tube in carrier plate bore r 30 | 0.375 w to 0.0625 w | 4.00 radial gap, no contact |
| Output sun nose on output spider cone | 0.375 w to 0.0625 w | existing conical bushing and tie; slip falls from 0.833 w to 0.3125 w |
| Output sun hex in plate socket | 0 | 0.30 per flat; output sun floats radially on its cone and three planets, the plate rides on the input pins |

Axial location:
- Input sun: down on the new washer, up on `te_ptfe_washer_sun_upper` to the spider. 0.20 float.
- Plate and pins: pins between the spider blind-hole roof (z 1814.99) and the pocket floors; plate screwed to the pin ends. The plate hangs on the input carrier; 1.00 under it to the output carrier plate.
- Output sun: cone nose and M6 tie on the output spider, as now. Hex top 1.00 under the socket roof, so the output sun takes no axial load from the plate.

Fits (MEASURED neighbour, DECLARED new part, gap DERIVED):

| Fit | Value |
|---|---|
| Input sun bottom (z 1776.19) to PTFE washer top (z 1775.99) | 0.20 axial |
| Plate top (z 1774.99) to input planet low washers (z 1775.19) | 0.20 axial (same as the retainers now) |
| Hex 40 A/F in socket 40.6 A/F | 0.30 per flat |
| Plate OD r 95.0 to ring housing lip r 97.0 (z 1761.39 to 1774.19) | 2.00 radial |
| Plate OD r 95.0 past the input ring tips r 97.497 at assembly | 2.50 radial |
| Plate bottom (z 1767.29) to output carrier plate top (z 1766.29) | 1.00 axial |
| Groove roof (z 1771.29) to M6 head top at r 60 | 1.70 for ISO 7380 button head k 3.3; the export has plain D6.2 holes, no counterbore, screws not modelled |
| Output sun hex corners r 23.09 and tube r 26.0 to carrier plate bore r 30.0 | 6.91 and 4.00 radial |
| Tube r 26.0 to output planet high washers ID r 30.02 | 4.02 radial |
| Pin pocket wall, r 88 to plate OD r 95 | 7.0 |
| Countersunk head k 2.48 in pocket floor 2.70 | 0.22 under the pin end |
| M4 x 10 thread into pin (tapped 10) | 7.30 |

Changed parts: `te_sun_shaft` replaced by `te_sun_in` (reprint, CF-PC, same geometry above z 1776.19) and `te_sun_out` (new print, CF-PC, same geometry below z 1760.09 plus tube and hex). `te_carrier_in_low` new print, CF-PC (pin pockets are shaft supports). `te_planet_pin_in` x 45 in place of x 40. Retainers out. M4 x 10 ISO 4762 x 5 become M4 x 10 ISO 10642 x 5. One PTFE disc D60/D20 x 1.0 from the 1.0 sheet on hand.

Stay: back cap, `SOLID010`, rod (101.24, socket engagement 22.13 unchanged), iris flange and bevel, drill bevel, `te_spider_in`, `te_sun_bushing_upper`, 5 input and 3 output planets, `te_spider_out`, `te_carrier_out_top`, all thrust washers, tie screw.

Assembly order:
1. Ring housing into the back cap; output spider, output planets and output carrier plate as now.
2. Output sun down through the carrier plate bore (tip D44.0 in bore D60.0) onto the spider cone; set the M6 tie as now.
3. Bench: five pins into the plate pockets, countersunk M4 from below. Lower plate and pins in through the input ring (D190 in D195.0), hex socket onto the output sun hex.
4. PTFE D60 washer on the plate centre. Input sun in. Low washers on the pins, input planets down the pins into mesh, high washers.
5. Input spider with bushing over the pin tops and the sun journal. Then the aft washer, drill bevel and rod as now.

### A2: as A1, output sun integral with the plate

One CF-PC print, plate face on the bed, tube and 20T sun up, 47.73 tall. Removes the hex joint. The output sun is then fixed to the input carrier, and the input carrier is centred by the input sun bushing and five planets. The output sun is also centred by the spider cone and three output planets. Two centring paths on one rigid body; any offset between the input and output stage axes loads the cone and the output meshes. Rejected for A1.

### A3: spider tube through the input sun bore

A tube from `te_spider_in` down through the input sun bore to the output sun. The rod must drive the input sun inside the same bore, so the rod drive crosses the tube. Not possible with the rod entering from the top. Rejected.

Stage swap (output stage on top) puts the output carrier above the input stage, away from the inner barrel at the bottom. Rejected.

## 3. A1 torque path

T = inner barrel torque. Fractions DERIVED from 60/20/100 and 20/40/100, rings fixed.

| Member | Torque / T | Speed / w |
|---|---|---|
| Rod, `te_sun_in` | 1/16 = 0.0625 | 1 |
| Input ring reaction into `SOLID010` | 5/48 = 0.1042 | 0 |
| Input pins, `te_carrier_in_low`, hex, `te_sun_out` | 1/6 = 0.1667 | 0.375 |
| Output ring reaction into `SOLID010` | 5/6 = 0.8333 | 0 |
| `te_spider_out`, inner barrel | 1 | 0.0625 |
| Total ring reaction into the back cap | 15/16 = 0.9375 | |

- Input pin tangential load, each: (T/6) / (5 x 0.080 m) = 0.417 T (N, T in N m). The input spider has no torque output, so it takes no net tangential pin load. Each pin is a cantilever from the plate pocket.
- Free body, plate (moment arm added by this change): pin load at the input planet face centre z 1790.69, pocket top z 1774.99. Arm 15.70 into a 5.0 deep pocket in CF-PC. The pocket wall reacts the couple as two opposed bearing loads about 3.1 times the pin load. Plate torque passes the groove web at r 53.5 to 66.5, 3.70 thick.
- Output stage tooth loads per N m of barrel torque are the same as the 6 to 1 build. Per N m of rod torque they are 2.667 times higher.

## 4. Risks

1. Input pin moment at the 5.0 pocket in the printed plate (arm 15.70). The pocket depth is set by the output carrier plate (z 1766.29) under the plate and the planet low washers (z 1775.19) above it. If the pocket wall gives, the input planets lean and the input mesh edge-loads.
2. M6 head type on the output carrier plate at r 60 is not in the export. The groove clears button heads (k 3.3); socket heads (k 6.0) hit the groove roof by 1.0.
3. Output stage teeth (20T sun, 40T planets) see 2.667 times the rod-torque-based load of the 6 to 1 build at the same motor torque.
4. Input stage carries load for the first time (it idled in the 6 to 1 build): five input planets on pins, 20T planet bores r 8.15 on pins r 8.00.

## 5. Image

`concept_A/concept_A_section.png`: half section through the drill axis and the input pin at theta 18 deg, existing parts from `qmod_topend.FCStd`, changed parts as simple solids. The output sun teeth are cut at theta 0 deg: the OCCT common of the turned gear body returned empty. Run 60.2 s, SECTION_OK. Macro `concept_A/concept_A_section.FCMacro`, log `concept_A/concept_A_section_log.txt`.

SIGNED, The Engineer (A), 2026-12-21.
