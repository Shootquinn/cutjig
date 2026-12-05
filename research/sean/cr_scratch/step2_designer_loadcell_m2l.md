# Corrections to the brief

1. **No carrier-bolt pattern fits the anchor block.** The task offers the bolt reset first. The 42 block (half-width 21) around a D26 seat (r 13) leaves 8.0 of flank wall (DERIVED). A tapped hole of major radius r at s offset s_h clears the seat by w and the block side by e only if 13 + w + r <= s_h <= 21 - e - r, so w + e <= 8 - 2r: 2.0 for M6, 3.0 for M5 and 4.0 for M4 (DERIVED). Every s_h that meets this lies at s 15 to 19. The M3 standoff axes are at s +-15.5, |t| 15.5 (liftmotor.bolt_pattern 31, plan_rot 0, ASSUMED), so the hole crosses them in plan. A centre hole clear of the M3 (s_h <= 6.5 for M6 at 4.5) stops at |t| 15.6 for w 3. That leaves 5.4 from the flank, drill point included, and no usable thread (DERIVED). Section 1 changes the joint.
2. **The tray hole does not clear the receiver shoulder.** params tray.hole_r 81.2 (ASSUMED, Quinn's tray around the r 80 spigot) lies inside receiver.shoulder_od / 2 = 100 (ASSUMED, Design Note 32 / Sean OD 200). The shoulder stands on the plate top at z_A 12 to 20 (MEASURED, S2 row receiver_shoulder). A tray on the plate top overlaps it by 18.8 radially (DERIVED). Section 2 gives an overlay hole key. params tray.hole_r stays as filed (K2: the overlay does not shadow a params key).
3. **The tray rectangle also overlaps foot plate c.** L2d Correction 4 named foot plates and columns a, b only. Foot plate c (x -110 to 110, y -304 to -174, z_A 12 to 22) and its bolt heads (to z_A 27.3) lie inside the 560 x 520 rectangle: 18920 mm2 of overlap (MEASURED, tray.py). The overlaps for foot plates a and b are 18418.9 each, and 1352 for each bolt set (MEASURED).

Frame: s radial along jackscrew.angle [30, 150, 270] (b, a, c), |t| on the cell side (loadcell.side [-1, 1, -1]), z_A. Block coordinates have the screw axis at s 0, t 0. Dry runs are in D:\Unleashed Robotics\_scratch\cutjig\open2\l5d_des\: clamp.py (clamp_out.txt) evaluates the S1, S2 and S6 rows at every pose through check_stack.evaluate_spec against the live docs/sketches; tray.py evaluates the S2 rows in the z_A 12 to 37 band; fu.py and fu2.py read local extents. All are read-only. No check_sketch run. TMP D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before, 2 after (MEASURED).

## 1 Carrier bolts

**Pick: the carrier is made integral with the anchor block, as one machined steel part (S355J2 or C45, ASSUMED). There are no carrier-to-block fasteners.** The geometry is the same as L2d:
- web |t| 23 to 33, s 184 to 226, z_A 945.5 to 998.5;
- pad strip |t| 21 to 23 over z_A 975.5 to 998.5, now the web root;
- foot s 174 to 226, |t| 23 to 62, z_A 945.5 to 955.5.

The block body (975.5 to 998.5), the D26 / D20 / D16 bores and the separate bolted cover (998.5 to 1005.5) are unchanged. The bearings still enter from the top with the cover off.

| Item | L2d (bolted) | L5d (integral) |
|---|---|---|
| Carrier to block | 4 x M6 x 20 DIN 7984 tapped 12.5 into the flank, s +-14, z 980.5 / 993.5 | none: one part |
| Wall, D26 seat to the cell-side flank (web root) | 0.90 at the upper-row thread end (Loftsman LF2L-R2, Topologist FIX 1) | **8.00** (21 - 13), the block flank as accepted (DERIVED) |
| M3 standoff holes to carrier holes | 1.5 axis to axis, holes crossing | **no carrier holes**. M3 hole wall to the flank 4.00 at the major diameter (21 - 15.5 - 1.5), 4.25 at the 2.5 tap drill; M3 hole to the D26 seat 7.42 (21.92 - 1.5 - 13). These are the accepted block values (DERIVED) |
| Counterbores in the web | D11 x 4.5 at z 980.5 / 993.5; the lower one 0.5 into the free length 955.5 to 975.5 | **none**. The free length is plain web (Loftsman N1, Topologist NOTE 2 close) |
| M3 standoff holes | depth not stated | **M3 tapped through the block body** (2.5 drill, 23 long), tapped from the top with the cover off. The web 7.5 outboard of the cell-side holes does not obstruct the tap |

Load path: anchor bearings, block, web root, web, foot, free-end spacer, cell or filler, fixed-end spacer, seat, clamp, column. The joint that carried the per-anchor loads in L0 to L2d is gone:
- 409.44 N tension per capture landing;
- 817.63 N at the S3 two-screw bound;
- torsion up to 39.4 N m about the cell axis (loadcell.user_load_basis, DERIVED).

Bolted options checked and refused (DERIVED; clamp parts MEASURED in clamp_out.txt):
- **Tapped flank bolts, any size:** Correction 1.
- **Radial through-bolts (along s):** the same arithmetic in t. M5 in a 5.5 hole leaves 1.75 to the seat and 0.75 to the flank.
- **Straddle clamp:** M6 bolts beside the block faces at s offset +-25.5, ears s 172 to 238, a 12 clamp plate on the far flank. At block a the ring-mounted park_pin_lug (s 195 to 274, far |t| 40 to 60, z_A 985.3 to 1025.3 at capture_end) comes 7.0 from the plate and 1.0 from the bolt heads, against K7 g_min 10.
- **Lug over the block top through the cover:** the nut housing is 10.84 above the block top at capture_end, so any lug thickness takes that below g_min 10.

Web stiffness 3.50e7 and series 2.48e7 N mm/rad (4.52 x mount_stiffness_min) do not move. The free length, section and E are those of L2d, and the removed joint was never counted (DERIVED). loadcell.carrier_mass 0.316 stands: L2d deducted no holes.

NOTEs:
- N1. The anchor cover fasteners are not keyed in any spec. At the S3 redraw the cover screws share the four M3 through holes from the top: 4 x M3 x 10, the standoff male thread from below (ASSUMED). The cover carries the stall-down fault on the upper outer race, at most 2037.73 / 3 = 679.2 N per anchor, about 170 N per M3 (DERIVED). M3 8.8 proof load is about 2.9 kN (DECLARED standard).
- N2. Spec texts that change with the joint (Engineer):
  - the neighbour class anchor_k | bracket_anchor_k, now one_body at the |t| 21 face in S1, S2, S3 and S6 (was C, "plan faces touch");
  - the carrier shape text (no counterbores);
  - the S3 anchor_c shape text (steel, carrier integral).
  - The Topologist's B1 to B3 carrier-hole clauses and the keys carrier_bolt_s / _z / _engage / _runout have no object and are not added.
- N3. This departs from the Design Note 48 addendum text "bolted to the block flank (4 x M6)". Sean confirms it at the M2-L acceptance (gameplan item 1).

## 2 Tray outline

The tray sits on the base-plate top. Its band is z_A 12 to 37: base.plate_thickness to + tray.depth 25 (DERIVED from params keys). Plan is the 560 x 520 rectangle (tray.length, tray.width, ASSUMED, centred on the axis) less three notches. Each notch stands tray.clear_jig 3 off a foot plate (ASSUMED; equal to Quinn's 3 relief clearance at the column inner face, step6_loftsman_definition.md C4). The column tubes lie inside their foot plates in plan, so the notches clear them too (DERIVED).

Polygon (x, y), counter-clockwise, DERIVED:

(-280, -260) > (-113, -260) > (-113, -171) > (113, -171) > (113, -260) > (280, -260) > (280, 29.00) > (189.29, 29.00) > (189.29, 260) > (-189.29, 260) > (-189.29, 29.00) > (-280, 29.00)

| Vertex value | Expression |
|---|---|
| 280, 260 | tray.length / 2, tray.width / 2 |
| 189.29 | frame_upper.radius * cosd(jackscrew.angle[0]) - frame_upper.foot_plate_x / 2 - tray.clear_jig |
| 29.00 | frame_upper.radius * sind(jackscrew.angle[0]) - frame_upper.foot_plate_y / 2 - tray.clear_jig |
| 113 | frame_upper.foot_c_plate_x / 2 + tray.clear_jig |
| -171 | -(frame_upper.radius + profile.width / 2) + frame_upper.foot_c_plate_y + tray.clear_jig |
| hole r 103 | receiver.shoulder_od / 2 + tray.clear_jig (Correction 2) |

- The a and b notches run to the tray corners. The 15 strip at y 245 to 260 beyond foot plates a and b is dropped. Quinn's 72 x 19 reliefs are not used here: the c notch covers the -y relief, and no column stands at +y.
- S2-10: the box (x 130 to 210, y -300 to -270) sits 10.00 below the tray edge y -260 over x 130 to 210. Box corner (130, -270) to notch corner (113, -260) is 19.72, so the least stays 10.00, as L0 had it (DERIVED). The S2-10 polygon replaces the rectangle at checks_s2.py l.747 to 748. Every row in the z_A 12 to 37 band was read in tray.py. With the notches and the r 103 hole, none of them overlaps the polygon: base_slots 25.5, the box 10.0 (DERIVED from the MEASURED extents).

## 3 Cable text

S2 figure note (Design Note 50 (b)):

> Cables not drawn: each cell's cable leaves its outer (fixed) end and runs down the column to the transmitter box, routed and tied by the user; the upper outer T-slot of the y -304 base-frame rail is available. Lengths are estimates: b 1.6, a 2.2, c 1.45 m with a 10 % service loop (Designer 2.L L2d).

## 4 Key changes (docs/sketches/proposed_params.yaml)

| Key | Old | New |
|---|---|---|
| loadcell.carrier_bolts | "4 x M6 x 20 DIN 7984 8.8 low-head socket in counterbores D11 x 4.5 in the web ..., s pitch_radius +- 14, z 980.5, 993.5, tapped into the block, 12.5 engaged" | "none: carrier integral with the anchor block (loadcell.carrier_joint); no carrier-to-block fasteners or counterbores (Designer 2.L L5d 1)" ASSUMED |
| loadcell.carrier_joint (new) | none | "integral: anchor block body, pad (\|t\| 21 to 23 over z_A 975.5 to 998.5), web and foot one machined steel part, S355J2 or C45; bores and bolted cover as jackscrew.anchor_*; liftmotor M3 standoff holes tapped through the block body from the top (cover off); wall D26 seat to the flank 8.0 (Designer 2.L L5d 1)" ASSUMED |
| loadcell.carrier_mass | 0.316, "(holes and counterbores not deducted)" | 0.316 DERIVED, source "web 22260 + pad 1932 + foot 16080 mm3 x 7.85e-6, the carrier portion of the integral block (Designer 2.L L5d 1)" |
| loadcell.cable | route text with points in cable_route_b, _a, _c | "not drawn: from each cell's outer end down the column to the transmitter box, routed by the user, base-frame rail upper outer T-slot available; lengths b 1.6, a 2.2, c 1.45 m with service loop (Design Note 50 (b); Designer 2.L L5d 3)" ASSUMED |
| loadcell.cable_route_b, _a, _c, cable_face, cable_off_footprint | L2d values | retire with the polylines and S2-9 (Design Note 50 (b)) |
| tray.clear_jig (new) | none | 3 mm ASSUMED, "tray notch to foot plates and hole to the receiver shoulder; Quinn's relief clearance (Designer 2.L L5d 2)" |
| tray.notch_ab_x_jig (new) | none | 189.29 DERIVED, expr "frame_upper.radius * cosd(jackscrew.angle[0]) - frame_upper.foot_plate_x / 2 - tray.clear_jig" |
| tray.notch_ab_y_jig (new) | none | 29.0 DERIVED, expr "frame_upper.radius * sind(jackscrew.angle[0]) - frame_upper.foot_plate_y / 2 - tray.clear_jig" |
| tray.notch_c_x_jig (new) | none | 113 DERIVED, expr "frame_upper.foot_c_plate_x / 2 + tray.clear_jig" |
| tray.notch_c_y_jig (new) | none | -171 DERIVED, expr "-(frame_upper.radius + profile.width / 2) + frame_upper.foot_c_plate_y + tray.clear_jig" |
| tray.z_min_jig (new) | none | 12 DERIVED, expr "base.plate_thickness" |
| tray.z_max_jig (new) | none | 37 DERIVED, expr "base.plate_thickness + tray.depth" |
| tray.hole_r_jig (new) | none | 103 DERIVED, expr "receiver.shoulder_od / 2 + tray.clear_jig"; source "params tray.hole_r 81.2 lies inside the receiver shoulder r 100; promote at Step 4c (as drill.kerf_standoff_jig)" |

Scalar keys only: the K2 expr lint evaluates scalar exprs. S2-10 builds the polygon from them.

## 5 Gameplan lines to change

1. Design Notes, 48 addendum (line 1088): carrier joint.

Old:
```
stub arm replaced by a steel carrier bolted to the block flank (4 x M6);
```
New:
```
stub arm replaced by a steel carrier bolted to the block flank (4 x M6; at the M2-L fix pass no bolt pattern clears the D26 seat and the M3 standoff holes, so the carrier is integral with the anchor block, one machined steel part, Designer 2.L L5d 1, for Sean's confirmation at the M2-L acceptance);
```
