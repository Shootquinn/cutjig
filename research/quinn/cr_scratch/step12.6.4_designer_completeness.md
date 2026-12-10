# Step 12.6.4 Designer completeness pass (The Designer, 2026-12-10)

Basis: Detail 12.6 part list and make routes; 35 records in `parts_cache/topend/*.json`; 41 PNGs in `output/topend/renders/` (each opened and read); LR2 section 3 (F1 to F12); lane notes B1, B2, C1, C2, C3 with their free-body rows; LLM-PLM 7.6 (exploratory pass: every functional feature present, simplified form allowed). Frame z_F. No FreeCAD run. Render dates compared with FCStd dates by file mtime.

## 1. Completeness (a)

Each row lists the features the design calls for, then what the record and the render carry.

| Part | Called-for features | Record | Render | Missing |
|---|---|---|---|---|
| te_drill_flange (CF-PC) | rod bore Ø20.5, lower V race, 12 x M6 Ø6.6 with Ø11 x 6 counterbore on PCD 221, pilot skirt r 118 to 124, 96 teeth down, bed face | all; orientation "race face on the bed" | teeth, bore; bolt holes faint; race and counterbore shown in c2_race_section | none |
| te_iris_bevel (CF-PC) | bore r 114, upper V race, ledge r 114 to 126 with 6 x Ø4 x 6 dowel holes, r 126 locating wall, 96 teeth up, bed face | all | teeth, bore; ledge, dowel hole and V in c2_race_section and c2_mesh_iris_090 | none |
| te_pinion_drill, _iris (CF-PC, 3 + 3) | Ø12 bore, D-bore flat (C2-1), Ø3 cross-pin hole, hub face, 16 teeth, bed face | all; "axis vertical, hub face on the bed" | teeth only; renders date 02:18, D-bore rebuild 02:41/02:43: flat not shown; c2_mesh_iris_090 shows the round pre-flat bore | render (fix 5); **the Ø3 pinion cross pins themselves have no solid** (fix 1) |
| te_stub_shaft (6) | Ø12 journal, flat 1.0 deep r 137.72 to 168.83 facing +z_F, Ø3 cross hole | Shaft, Flat, Cross pin hole | cross hole shown; render 01:54, Flat added 02:37: flat absent | render (fix 4) |
| te_bushing (12) | flange, sleeve, flange orientation | yes | inner flange inboard, outer flange outboard | none |
| te_jaw_coupling (6) | hub envelope, stub bore 12, motor bore 8 / 5 | yes | envelope and bores | none (set screws belong to the bought part; windows give access) |
| te_motor_envelope (6) | pilot boss, shaft, body, rear keep-out, NEMA 23 lead box | yes | yes | none |
| te_support_box (PETG, 3) | pad with 4 x Ø6.6 and M6 nut pockets with entry slots, side walls, bulkhead, tubes and bores, ribs, motor wall with pilots and bolt patterns, coupling windows, print orientation | all 15 features; "on a side wall, layers r-z" | box, tubes, windows, pad holes and slots legible | **NEMA 23 M5 nut provision.** B1-5 puts the 4 M5 nuts loose on the motor wall inner face. Nut centres sit at t ±23.57, z_F -8.43 and -55.57, r 247.83 to 251.83. The coupling window spans z_F -47 to -17 and ends at r 247.83, so both nut rows lie 8.6 outside it. The nut flats sit 2.4 from the side wall. No wrench reaches the lower pair. Fix 3 |
| te_backcap_cup (PETG) | aft wall with rod bore Ø20.5, bore r 103 / shoulder z_F -40.2 / bore r 110, 12 x Ø6.6 on PCD 221, 12 radial M6 nut pockets roof z_F -25 opening at the OD, 6 ring-pin holes, 6 barrel dowel holes, bed face | all 8 features; "aft face on the bed" | from below: rim and bore; holes and pockets are specks | none |
| te_backcap_plate (PETG) | bore Ø141, socket Ø152.6, OD r 110, 6 barrel dowel holes, bed face | all | ring; dowel holes faint, socket step not visible | none |
| te_ring_spacer_lower, _mid (PETG) | annulus r 103 to 110, heights to the ring bands | yes, "flat" | plain rings | none |
| te_planet_out (3), te_planet_in (5) (PETG) | bore Ø20 / Ø16, hub, helical teeth, bed face | all | teeth, hubs, bores | none |
| te_ring_out, te_ring_in (PETG) | 100 internal teeth, 3 radial Ø4 ring-pin holes with flat floor at r 106, bed face | all | teeth; pin hole as a dot | none |
| te_spider_in (PETG) | rod bore Ø20.5, bushing counterbore Ø30 z_F -26.2 to -19.2, 5 blind Ø16 pin holes, bed face | all | disc, bore, pin openings | none |
| te_spider_out (PETG) | female seat cone, throat web and Ø13 counterbore for the tie head, 3 blind Ø20 pin holes, 3 posts to the underside, Ø5.5 screw holes through posts, rim nut pockets, bed face | all 5 features; "underside on the bed, posts up" | disc, posts, throat from below; cone and nut pockets not visible | none |
| te_carrier_out_top (PETG) | ring r 30 to 92, 3 x Ø20 pin holes, 3 x Ø5.5 with 90 deg countersink, bed face | all | all three features | none |
| te_sun_shaft (PETG) | both suns, journal Ø25, hex socket 16 A/F with floor gap, Ø19.5 clearance, male seat cone, tie screw hole, tie nut pocket θ 180, bed face | all 5 features; "nose on the bed" | nose, output and input suns; socket, journal and pocket not visible | none |
| te_iris_flange (PETG) | disc on the ledge, hub r 15, hex pocket 16 A/F through disc and hub, Ø3 cross-pin hole at z_F 19.91, 6 x Ø4 dowel holes on r 120, bed face | all 4 features; "disc on the bed, hub up" | top of the disc only; hub, hex and cross-pin hole not visible | none |
| te_rod | hex 16 A/F, 81.24, Ø3 cross hole at 19.91 | yes | yes | none |
| te_race_ball (74) | Ø12.7 on Ø302, centre z_F 13.48 | yes | yes | none |
| te_planet_pin_in (5), _out (3) | Ø16 x 40 with M4 tap; Ø20 x 45 to z_F -66.10 | yes | yes | none |
| te_retainer_in (5), te_thrust_washer (16), te_ptfe_washer (3), te_sun_bushing_upper | as BC with the B2 corrections | yes | yes | none |
| te_dowel_barrel, _ring_pin, _iris_flange (6 each), te_cross_pin (1) | Ø4 x 45 radial, Ø4 x 12 radial, Ø4 x 12 vertical, Ø3 x 28 rod pin | yes | yes | te_cross_pin covers the rod pin only (fix 1) |
| te_fastener_heads (proxy) | Detail 12.6: 24 M6 hex nuts in pockets; motor screws per box | 50 instances: 12 flange heads, 12 flange nuts, 12 box heads, 3 + 3 carrier, 5 M4, 3 sun tie | 47 dots, render 01:54 before the sun-tie rebuild (07:51) | **12 box-pad M6 nuts; NEMA 23 4 x M5 screws and nuts per box; NEMA 17 4 x M3 screws per box** (B2 note: "Lane B1 adds the box pad nuts and the NEMA screws at merge", not done). Fix 2 |

**Assembly access (read across parts).**
- Back-cap flange bolts: heads at r 105 to 116 can be reached with a hex key through the iris bevel bore (r 114) once the iris flange is lifted.
- Cup nuts: they enter from the cup OD at z_F -25, above the ring top.
- Box nuts: they slide in along t through the pad side face.
- Carrier CSK screws: a key reaches them from above at r 80, past the input sun (r 62), before the input stage goes in.
- Sun tie nut: it enters through the 9.9 gap between the carrier top (-66.10) and the input-sun underside (-56.20) and sits on the axis inside the waist.
- Pinion cross pins: they insert along t at the hub, which sits inboard of the box (r ≤ 177.33).
- Iris flange: the hub sits closed in under the disc, inside the r 114 bore and above the drill flange, so the rod must be pinned to the flange before the flange goes onto its dowels (12.6.7 assembly_order).
- NEMA 23 nuts are the one access gap (fix 3).

**Lubrication.** Grease goes in at assembly for the race, the PSRU meshes, the planets on their pins and the sun cone. The bushings are sintered bronze. The design calls for no port.

## 2. Free-body re-read (b), LR2 section 3 against the built parts

| Row | Built state | Re-read |
|---|---|---|
| F1 cup ↔ drill flange | 12 x Ø6.6 axes at r 110.5; nut roofs z_F -25.0 print on solid layers (aft face on the bed); counterbore floors z_F 6.0 | as built; arm 0. C1-1 (torque through shanks and the pilot, in plane) and C2-3 accepted |
| F2 box base | option (ii): pad to r 262, four existing holes, nuts on a 4 floor | as built. B1-4 (slot along t, floor strip bends along r in the layers) accepted |
| F3 bushing tube | one tube, both bushings, rib | B1-1 bulkhead accepted: the F3 rib alone bent across layers under z; the bulkhead carries z and t in its own plane. B1-2, B1-3, B1-5, B1-6 accepted |
| F4 output straddle | carrier ring, 3 posts to the underside, M5 x 45 through the full post into a rim nut | F4a / F-P1 and C3-1 accepted: post layers in compression, steel screw in tension, post base on the bed |
| F5 iris torque | 6 x Ø4 on r 120, ledge holes 6 deep, disc holes through | as built; C2-5 accepted (2.0 floor carries no axial load) |
| F6 sun one piece | te_sun_shaft, both suns integral | as built; F-P3, F-P4, C3-3 accepted |
| F7 barrel dowels | 6 radial Ø4 in cup and plate, line to line | as built; see D-2 |
| F8 spacers, ring pins | spacers line to line; pins in flat-floored holes | as built |
| F9 input stage | pins cantilevered from te_spider_in, retainers M4 | as built; F-P7 accepted |
| F10 bevel teeth | flat print forced by Ø336.64 on the 360 bed | row stands as written; bevel-lane R4 is the same item and stays recorded under F10 |
| F11 pinion | superseded: torque now enters through the stub flat and the D bore over the tooth band (C2-1); the pin locates axially | C2-1 and C2-2 accepted |
| F12 iris flange hub | hex pocket runs through disc and hub | as built; F13 (rod weight on the Ø3 pin, compression) accepted |

Lane rows C3-2 (throat web), F-P2 (seat cone hoop), F-P5/F-P8, F-P6 and C2-4/C2-6 are accepted as written. New rows from this re-read:

| # | Part, feature | Where the load enters / leaves | Print-added arm or cross-layer path | Fix |
|---|---|---|---|---|
| D-1 | te_spider_out rim nut pockets (carrier M5) | Screw preload pulls the nut up onto the pocket roof z_F -104.85. The roof passes it into the rim and post above. | Printed underside-down, so the roof is an 8.2 bridge. The load is compression across the layers above it, with no tension and no arm. | none |
| D-2 | te_backcap_cup and te_backcap_plate barrel-dowel holes (horizontal Ø4) | Barrel weight goes into the dowels, and the dowels bear on the -z_F side of each hole. | Both parts print with build Z = -z_F, so the loaded side is the hole's print roof. The load is compression into the layers above, arm 0. | none; hole form at 12.6.5 |
| D-3 | te_support_box motor wall, NEMA 23 nut pockets (after fix 3) | Screw tension pulls the nut outward (+r) onto the pocket floor in the motor wall. | Layers are r-z planes, so the load lies in the layer plane. Arm 0. | built with fix 3 |

The pinion cross pins (fix 1) and the proxy hardware (fix 2) are steel and add no printed load path.

## 3. Render quality (c)

| Render | Shows function |
|---|---|
| b1_all_lobes | yes: three boxes, stubs and motors at their lobes |
| b1_lobe90_set | yes: stub, bushing, coupling, motor line through the translucent box; stale for the stub flat |
| b1_te_bushing | yes: flanges inboard and outboard |
| b1_te_jaw_coupling | yes as an envelope with bores |
| b1_te_motor_envelope | yes: NEMA 23 low, NEMA 17 high, lead box |
| b1_te_stub_shaft | partial: cross hole shown, Flat absent (stale) |
| b1_te_support_box | yes: walls, tubes, windows, motor-wall holes; facet streaks on the walls |
| b1_te_support_box_under | yes: pad, 4 holes, nut entry slots |
| b2_te_carrier_out_top | yes: pin holes and countersinks |
| b2_te_cross_pin | yes, alone with no context |
| b2_te_dowel_barrel | yes: 6 radial |
| b2_te_dowel_iris_flange | yes: 6 vertical, small at this scale |
| b2_te_dowel_ring_pin | yes: two levels |
| b2_te_fastener_heads | no: unlabelled dots; stale (47 of 50) |
| b2_te_iris_flange | no: top of the disc only; hub, hex pocket, cross-pin hole hidden |
| b2_te_planet_pin_in | yes: tap holes faint |
| b2_te_planet_pin_out | yes |
| b2_te_ptfe_washer | yes |
| b2_te_race_ball | yes: full complement on Ø302 |
| b2_te_retainer_in | yes |
| b2_te_rod | yes: hex and cross hole |
| b2_te_sun_bushing_upper | yes |
| b2_te_thrust_washer | yes: four levels |
| c1_te_backcap_cup | partial: rim and bore; bolt holes, nut pockets and dowel holes are specks |
| c1_te_backcap_plate | partial: dowel holes faint, socket step hidden |
| c1_te_ring_spacer_lower | yes |
| c1_te_ring_spacer_mid | yes |
| c2_mesh_drill_090 | yes: sector and pinion in mesh |
| c2_mesh_iris_090 | yes for mesh and ledge dowel hole; pinion bore is pre-D (stale) |
| c2_race_section | yes: best of the set; both V grooves, four ball contacts, counterbore, dowel hole, ledge |
| c2_te_drill_flange | partial: teeth legible, dark; bolt holes faint, skirt indistinct |
| c2_te_iris_bevel | yes: teeth up and bore; dowel holes too small to read |
| c2_te_pinion_drill | partial: teeth at small scale; D bore absent (stale), cross-pin hole not visible |
| c2_te_pinion_iris | partial: as the drill set |
| c3_te_planet_in | yes |
| c3_te_planet_out | yes |
| c3_te_ring_in | yes |
| c3_te_ring_out | yes |
| c3_te_spider_in | yes: disc, bore, pin openings |
| c3_te_spider_out | partial: posts and throat; seat cone and nut pockets hidden |
| c3_te_sun_shaft | partial: suns and nose; socket, journal, tie pocket hidden |

The partial and "no" renders that are not stale go to Wave 2 (12.6.7). Each needs one section view through its functional features, in the form of c2_race_section: iris flange (hub, hex, cross pin, dowel), cup (bolt, nut pocket, dowels), sun shaft (socket, journal, cone, tie pocket), spider_out (cone, throat, post screw, nut pocket).

## 4. Notes carried to 12.6.5 (no gate)

- The stub record makes the Ø3 cross hole at the shop. Lane C2 says it is drilled by hand at assembly through hub and stub together. 12.6.5 states one make route.
- Horizontal holes in printed parts: cup and plate Ø4 holes (D-2), box tube bores Ø16 and motor pilots Ø38.1 / Ø22. Each needs a hole form for its print roof in the production fit pass.
- Dowels and the rod and pinion cross pins are held by a line-to-line press fit only. This is the project's dowel practice. No feature is added.

## Initial verdict (superseded by the Recheck below): FAIL

1. **te_cross_pin (B2).** Add 6 instances for the pinion-to-stub pins: Ø3 x 28 (te_pinion.cross_pin_d, _l), axis along t at te_pinion.cross_pin_r 173.08 on each pinion's spin axis. They are the same stock as the rod pin, so the registry needs no new id. Rerun the internal sweep for the pin against the pinion hub and the stub hole.
2. **te_fastener_heads (B2, data from B1).** Add the 12 box-pad M6 nuts in the pad pockets (Detail 12.6: 24 M6 nuts). Add per box: 4 M5 NEMA 23 heads on the motor flange back face with 4 M5 nuts in the fix-3 pockets, and 4 M3 NEMA 17 heads on the motor wall inner face. Re-render b2_te_fastener_heads at 50 + 48 instances.
3. **te_support_box (B1).** Add 4 hex M5 nut pockets on the motor wall inner face at the NEMA 23 bolt pattern. Back each with a local boss so the pocket floor keeps wall under the nut. The bosses sit at t ±23.57, clear of the couplings at t ±12.5. The screws go in from the motor side, so no tool enters the box. Record row D-3.
4. **b1_te_stub_shaft, b1_lobe90_set (B1).** Re-render with the Flat (feature added 02:37, render 01:54).
5. **c2_te_pinion_drill, c2_te_pinion_iris, c2_mesh_drill_090, c2_mesh_iris_090 (C2).** Re-render with the D-bore flat (rebuild 02:41/02:43, renders 02:18). Show the bore and the cross-pin hole at a scale where they can be read, and add the fix-1 pin.

## Recheck (2026-12-10)

All 8 new renders were opened. Records re-read: te_support_box, te_motor_envelope, te_cross_pin, te_fastener_heads. Render times: 12:55 to 12:57. FCStd times: box 12:55, stub 02:37, pinions 02:41.

1. **te_cross_pin (B2): holds.** 7 instances: te_cross_pin (rod) plus te_cross_pin_drill_090/210/330 and _iris_090/210/330. Each is Ø3 x 28 at r 173.08, axis t, z_F -32.00 / 59.91. b2_te_cross_pin shows all 7. The pinion renders draw the pin through the hub and the stub hole (axis plane u, w2).
2. **te_fastener_heads (B2): holds.** 98 instances. The added groups:
   - te_nut_box 12
   - te_head_n23 12 and te_nut_n23 12
   - te_head_n17 12

   The other 50 are unchanged. The NEMA 23 heads sit on the motor flange back face (r 262.83 to 267.83). The nuts sit in the box pockets (r 247.13 to 251.83, lane B1 table). b2_te_fastener_heads shows 98, z_F -113.30 to 78.16. As a function picture it is still a dot cloud (Wave 2).
3. **te_support_box (B1): holds.** New features "N23 nut bosses" and "N23 nut pockets". The bosses span t ±16.57 to ±30 and are fused to the side wall, 4.07 clear of the coupling. The pockets are M5 hex, 8.2 x 4.9, with the floor on the motor wall inner face and a 2.1 cap on the box side. The nut drops in from +z. The bolt holes run through the boss. Free-body row D-3 is recorded in step12.6.4_engineer_lane_b1.md: load along r in the layer plane, arm 0, cap unloaded. In print, the bridge is 4.9 in r and the corners point along z: no support needed. b1_lobe90_set is titled for the bosses, but at that scale they cannot be told from the motor wall. Wave 2 note only.
4. **b1_te_stub_shaft, b1_lobe90_set (B1): holds.** The stub render shows the flat facing +z_F over r 137.72 to 168.83 and the Ø3 cross hole at r 173.08 on both stubs. b1_lobe90_set shows the motor-side shafts with the clearance-cut envelopes.
5. **c2 pinion and mesh renders (C2): holds.** Both pinion sheets show four views:
   - the toe view
   - a section at a 155.04: D bore, flat q 5.00, bore r 6.00, stub D
   - the axis plane (u, w1): flat from a 141.253 to 168.83 and the hub to 177.33
   - the axis plane (u, w2): Ø3 pin at a 173.08 through hub and stub

   The drill flat is on the +w1 side and the iris flat on the -w1 side, both facing +z_F. c2_mesh_drill_090 and c2_mesh_iris_090 show the D-bore pinion with stub and pin, least flank 0.1161.

All 5 fixes hold. No item in (a) or (b) remains open. The notes in section 4 and the Wave 2 render requests in section 3 do not gate 12.6.5.

Verdict: PASS
