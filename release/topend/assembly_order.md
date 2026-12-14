# Assembly order, top end (Step 12.6.7)

Back-cap stack on the bench first, cup upright and loaded from the open top (12.6.6a layout B2 loading order: barrels, floor washer, output stage, PSRU housing, input stage, aft washer, flange lid; the sun seats on the output spider cone, DN 32 (g)); then onto Sean's drill ring per Detail 12.6.7: boxes, drill pinions and shafts; stack, flange, race and iris bevel lowered as one (through bore D260); iris pinions radially; rod and iris flange on its 6 dowels; couplings and motors. Minutes ASSUMED.

## Steps

| Id | Cache part | Step | Operation | Bom rows | Min |
|---|---|---|---|---|---|
| TA-01 | te_backcap outer_barrel te_fast | 1 | Outer barrel (R14 part, PTFE sleeve bonded in, C1 holes drilled: drilling_templates.md) into the back cap skirt bore D152.6, tube end on the lip at z_F -138.0; 12 M6 x 16 button heads (C1) through the barrel holes into the skirt threads. | TB-11, TB-32 | 20 |
| TA-02 | inner_barrel | 2 | Inner barrel (R14 part, C2 holes drilled) into the outer barrel's PTFE sleeve. |  | 5 |
| TA-03 | te_ptfe_washer | 3 | Bottom PTFE washer on the back cap floor. | TB-24 | 3 |
| TA-04 | te_spider_out te_planet_pin_out te_thrust_washer te_planet_out te_carrier_out_top te_sun_shaft te_fast | 4 | Output stage on the bench: 3 output pins D20 into the output spider pockets; washers, 3 output planets, washers; 3 M5 nuts into the post pockets; carrier top ring on the pin tops and posts, 3 M5 x 45 countersunk, heads flush. DIN 985 M5 nut into the sun waist side pocket; sun shaft (both suns, one part) lowered through the carrier ring bore, its male 90 deg cone on the spider's female seat (no lower bushing: the cone is the lower bearing, te_sun.envelope), planets meshed; tie washer and M5 x 50 up through the spider counterbore and throat into the nut, snug (the nylon insert holds it). | TB-16, TB-20, TB-23, TB-14, TB-17, TB-18, TB-36, TB-37, TB-41, TB-42, TB-46 | 30 |
| TA-05 | te_spider_out inner_barrel te_fast | 5 | Output stage down the cup onto the bottom PTFE washer, spigot into the inner barrel; turn the barrel to line up the 6 holes; 6 M6 x 12 button heads (C2) through the 6 floor access ports and the barrel holes into the spigot threads. | TB-16, TB-34 | 20 |
| TA-06 | te_psru_housing te_fast | 6 | PSRU housing down the cup over the output stage, output ring twisted onto the output planets (turning the housing rotates the planets through the mesh) until its 6 threads face the 6 cup-wall counterbores, then seated on the floor (z_F -116.5); 6 M6 x 16 button heads through the cup wall counterbores into the housing threads. | TB-12, TB-33 | 20 |
| TA-07 | te_spider_in te_sun_bushing_upper te_planet_pin_in te_thrust_washer te_planet_in te_retainer_in te_fast | 7 | Input stage on the bench: upper sun bushing (25 x 30 x 7) into the input spider counterbore; 5 input pins pressed into the spider underside (tapped ends down); thrust washers, 5 input planets, washers, 5 retainers, 5 M4 x 10. | TB-15, TB-22, TB-19, TB-23, TB-13, TB-25, TB-38 | 30 |
| TA-08 | te_spider_in te_ptfe_washer | 8 | Sun upper PTFE washer (D40 x D25.5 x 1.0) on the input sun hub top; input stage down into the housing, planets twisted into the input ring and onto the input sun, upper bushing over the sun top journal D25. No shim, no float measurement (the sun sits on its cone seat, DN 32 (g)). | TB-15, TB-24 | 15 |
| TA-09 | te_ptfe_washer | 9 | Aft PTFE washer on the input spider, centred on the D20.5 rod bore. | TB-24 | 3 |
| TA-10 | te_drill_flange te_fast | 10 | Drill flange lid plug into the cup bore, skirt over the cup OD; turn the flange until the 12 skirt spot faces line up with the 12 cup-wall threads; 12 M6 x 16 button heads through the skirt spot faces into the cup wall threads. | TB-01, TB-31 | 20 |
| TA-11 | te_bushing te_support_box | 11 | Bushings: 2 flanged bronze per tube pressed into each box tube, 4 per box. | TB-08 | 15 |
| TA-12 | te_support_box te_fastener_heads te_fast | 12 | Support boxes onto the three lobes: 4 M6 nuts into each pad's pockets, 4 M6 x 25 from under the lobe through Sean's existing holes; snug. | TB-10, TB-29, TB-30, TB-35 | 30 |
| TA-13 | te_pinion_drill te_stub_shaft te_pinion.cross_pin | 13 | Drill pinions and shafts: each stub shaft through the lower tube from the inner end, drill pinion on the toe end, D3 hole drilled through the hub into the shaft (drilling_templates.md), D3 x 28 cross pin pressed. | TB-05, TB-07, TB-43 | 40 |
| TA-14 | te_race_ball te_iris_bevel | 14 | 74 balls into the lower V groove of the drill flange; iris bevel set on the balls, upper V groove down. | TB-04, TB-02 | 20 |
| TA-15 | te_drill_flange te_iris_bevel te_backcap | 15 | Back cap stack, flange, race and iris bevel lowered as one group through the ring bore D260 until the drill bevel meshes the 3 drill pinions. Drop clearance: the largest radius below the bevel is the flange skirt button heads, r 128.8 (te_flange.joint bear_r 125.5 + ISO 7380 M6 k 3.3), in the bore r 130: 1.2 mm radial. Keep the group on axis; lower it level. | TB-01, TB-02, TB-11 | 20 |
| TA-16 | te_pinion_iris te_stub_shaft | 16 | Iris pinions radially: each D8 hardened stub through the upper tube (8 x 10 x 12 bushings), iris pinion D bore onto the ground flat at the toe end until the bore step meets the flat end; no cross pin (hardened rod, Quinn 2026-12-13); pinion meshed with the iris bevel. | TB-06, TB-07 | 40 |
| TA-17 | te_rod te_cross_pin te_dowel_iris_flange te_iris_flange | 17 | Rod pinned in the iris flange hub with the D3 x 28 cross pin; 6 dowels D4 x 12 into the iris bevel ledge; rod dropped through the D20.5 bores into the sun-shaft hex socket; iris flange onto the ledge on its 6 dowels. | TB-21, TB-27, TB-26, TB-03 | 20 |
| TA-18 | te_jaw_coupling | 18 | Flexible couplings on the stub shaft outer ends: 12-to-6 on the drill shafts, 5-to-8 on the iris shafts; clamp the iris coupler on the stub (it locates the D8 stub axially). | TB-09 | 15 |
| TA-19 | te_motor_envelope te_jaw_coupling te_fast | 19 | Motors: NEMA 23 on the lower mounts (pilot in the D38.1 bore, 4 M5 x 20 with nuts), NEMA 17 on the upper mounts (4 M3 x 10), leads to +z_F; coupling couplings clamped on the motor shafts. | TB-28, TB-37, TB-39, TB-40 | 40 |

## Pinch-point operating rule

The three drill and three iris meshes between the support boxes are unguarded and have no interlock (12.3 placeholder, SE 5). Rule: unplug the motor supply before a hand goes into a box sector, onto a bevel or onto a pinion. With the supply connected, hands stay out of the mesh band at every lobe (r 137 to 178, z_F -11 to 39). Turn the bevels by hand only with the supply unplugged.

## Overnight park rule

Park the drill on a wood block overnight and whenever the jig is left standing, so the printed parts do not carry the drill weight for hours (PLA creep; 12.6.6a material ruling A, Quinn 2026-12-11).
