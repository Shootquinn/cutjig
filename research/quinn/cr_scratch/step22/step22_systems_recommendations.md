# Step 22.2 Systems Engineer: series path review and recommendations

Sources: intake `step22_engineer_intake.md`; concepts A, B, C and their logs; spot probe of `qmod_topend.FCStd` (ring housing lip, planet thrust washers, drill bevel underside), 2026-12-21. Global z, mm. Quinn's 2026-12-21 sun-tie ruling applies: the nose on the output spider cone is a designed conical bushing, the M6 tie is backed off.

## 1. Strategy check

- Ratio: (1 + 100/60) x (1 + 100/20) = 2.667 x 6 = 16.00. All three concepts give it with the same members: rod to 60T input sun only, input carrier to 20T output sun, rings fixed, output spider to inner barrel. Torque fractions of the inner-barrel torque T agree in all three: rod 1/16, input carrier and output sun 1/6, ring reactions 5/48 and 5/6. All members turn in the rod direction.
- Coupling: all three find the same single path. The input carrier torque passes the input stage on the five D16 pins at r 80 and comes out on a new lower input-carrier plate in the free band z 1767.29 to 1774.99, under the input planets and inside the ring housing lip. Confirmed in the model: lip r 97.000, z 1761.39 to 1774.19; `in_lo` washers z 1775.19 to 1776.19 (0.20 above the plate top); output carrier plate top z 1766.29.
- Split: all three cut `te_sun_shaft` at z 1776.19. The rod keeps its 22.13 engagement in the socket of the input sun. Rod length, back cap, ring housing, tooth counts, iris flange and iris bevel stay. All four hard constraints hold in A1, B1 and C2.
- Bearing surfaces for new relative motions: input sun to input carrier (0.625 rod speed) on the existing bronze bushing, the existing upper PTFE washer and a new PTFE D60 x 1.0 under the input sun. Output sun to output spider (0.3125, down from 0.8333 at 6 to 1) on the existing cone bushing and tie. Plate to output carrier plate: 1.00 gap in A1 and C2. All new motions are covered.
- Tightest fit, checked: 0.20 axial float under the input sun and at the `in_lo` washers (all three, MEASURED faces at z 1775.19 and 1776.19). Plate rim to lip: 2.00 (A, B) and 3.00 (C), MEASURED lip r 97.000.

## 2. Where they agree and where they differ

1. Output sun to plate. A1 and C2 use a separate output sun keyed to the plate by a 40 A/F hex. B1 prints them as one part. A1 and C2 are right. In B1 one rigid body is centred twice: by the output spider cone with three output planets, and by the input pins with the input planets. An offset between the two stage axes then loads the cone and the meshes. The hex clearance lets each stage centre itself.
2. Pin load path. In A1 and B1 the input spider has no torque outlet, so the net tangential reaction at each pin top is zero. The 5.0 deep printed pocket in the plate takes the full pin shear and the couple of the planet force (arm about 15.7). B1 states "shear only, no moment arm"; that is wrong. A1 states the cantilever correctly. C2 joins the spider to the plate with five D20 posts at the mid angles (54, 126, 198, 270, 342 deg). The input carrier is then one rigid cage with the pins held at both ends, the same form as the output carrier (posts on `te_spider_out` plus `te_carrier_out_top`). C2 is right.
3. Screw heads under the plate. A and B are right; C is wrong. The output carrier plate has countersinks only at the three r 80 holes (D5.5). The three r 60 holes are plain D6.2, z 1763.79 to 1766.29, no counterbore (C's own probe log, `probeC_log.txt` lines 2 to 20). Any M6 head at r 60 stands above z 1766.29 and hits the C2 plate underside at z 1767.29. The C2 overlap check reported 0 because those screws are not modelled. Fix: the A/B underside groove, r 53.5 to 66.5, 3.6 deep, with low-head (ISO 7380, 3.3 high) screws at r 60: 1.30 clear.
4. Plate support. B1 adds a PTFE D100/D62 washer on the output carrier plate (sliding at 0.3125). In C2 the plate sits on the output sun shoulder, both at 0.375, so no sliding joint is needed there. Helical thrust is carried in both directions: down through the output sun to the cone, up through the cage and the aft washer to the drill bevel.
5. Pin bottom. C2 keeps D16 x 40 pins butted on the plate face with M4 screws from below; the pin bottom is then located only by the M4 shank. A/B seat D16 x 45 pins 5.0 deep in plate pockets. Pockets in the C2 plate give the pin a seat at both ends. TB-19 is not ordered, so the length change costs nothing.

## 3. Recommendation

Arrangement: C2 post cage, with the A/B pin pockets and screw-head groove.
- `te_sun_in`: `te_sun_shaft` geometry above z 1776.19 (60T, hub, journal, 16 A/F socket). Rod drives it.
- `te_sun_out`: `te_sun_shaft` geometry below z 1767.29 (nose, 20T, waist D52, M6 tie bore) plus a 40 A/F hex boss z 1767.29 to 1774.99. Cone bushing and backed-off tie as Quinn set them.
- `te_carrier_in_low`: plate D188 x 7.70, z 1767.29 to 1774.99, sits on the `te_sun_out` shoulder; 40 A/F hex bore; five D16 x 5.0 pin pockets at r 80 (18, 90, 162, 234, 306 deg); five integral D20 posts at r 80 on the mid angles, z 1774.99 to 1806.19, M6 tapped; underside groove r 53.5 to 66.5, 3.6 deep.
- Pins D16 x 45, pressed in the spider (blind hole roof z 1814.99), bottom 5.0 into the plate pocket (floor z 1769.99). The pins are captured axially between the spider and the plate. No M4 screws, no retainers.
- `te_spider_in` with five countersunk M6 through holes on the post angles; heads flush, 6.20 under the drill bevel at r 80 (MEASURED bevel underside between z 1824.0 and 1825.0).
- PTFE D60 x 1.0 under the input sun, z 1774.99 to 1775.99.
- Assembly: output stage and output sun as now. Cage built on the bench (pins into spider, planets and washers on pins, input sun and PTFE in mesh, spider onto posts and pockets, five M6 down). Cage lowered into the input ring with a helical turn onto the hex boss. One 60 deg index of the hex is under 10 deg of inner-barrel turn.

Parts changed and printed (CF-PC): `te_sun_in`, `te_sun_out`, `te_carrier_in_low` (new), `te_spider_in` (reprint; made in PLA, now carries T/6). Buy line change: TB-19 D16 x 40 to D16 x 45. Removed: `te_retainer_in` x5 (TB-25, TB-47), their M4 x 10 x5. New: 5 M6 countersunk, 1 PTFE disc from the 1.0 sheet.

Parts that stay: rod (101.24), iris flange, iris bevel, drill bevel, back cap, ring housing `SOLID010`, input and output planets, all 16 planet thrust washers, `te_sun_bushing_upper`, upper, aft, bottom and tie PTFE washers, `te_spider_out`, `te_carrier_out_top` and its screws (low heads at r 60), inner barrel.

Quinn's open choices:
1. `te_sun_in` source. The top of the made CF-PC sun shaft (TB-18) above z 1776.19 is `te_sun_in` unchanged. Sawing and facing the made part at z 1776.19 saves one CF-PC print of the 60T gear. The other option is a fresh print. The lower half of the made part is scrap either way (it carries the release M5 tie, and the new output sun needs the hex boss).
2. Carrier form. The cage reprints `te_spider_in`. A1 keeps the made PLA spider, with the five pins held only in the 5.0 deep pockets of the printed plate. The cage is recommended.

Blockers: none.

SIGNED, The Systems Engineer, 2026-12-21.
