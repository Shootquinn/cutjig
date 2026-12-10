# Step 12.6.3 geometry definition, back-cap lane (The Loftsman, 2026-12-10)

Code: `build_parts/te_geo_backcap.py`, `backcap(p)`, called by `build_parts/te_geometry.py`. Lane samples: `results/topend/geometry_samples_backcap.json`, top-level key `backcap`, no `members`. Self-check: `research/quinn/cr_scratch/step12.6.3_backcap/backcap_check.py`, log `step12.6.3_backcap/run.log` ending `SENTINEL backcap_check done`. Key proposals: `step12.6.3_key_proposals_backcap.md`.

Frame z_F (M3): 0 = cup aft face = drill flange underside, +Z aft (up), tip down. r is radius, d is diameter, PCD is diametral. Each z is the face named. Tags: MEASURED, DERIVED, DECLARED, ASSUMED. BC = `step12.1b_engineer_back_cap.md` and `step12.1b_back_cap/back_cap_section.json`.

## Corrections to the brief

1. **The te_ block exists.** 12.6.2 has written te_backcap, te_rod, te_flange, te_fast and te_psru into params.yaml (working tree). All 30 keys read resolved; no FALLBACK fired. The fallback path works: with `te_backcap.nut_z` deleted, the code prints `FALLBACK te_backcap.nut_z = -25.0`.
2. **"Nut pockets at z_F -25" is the nut top face.** `te_backcap.nut_z` -25.0 is the bearing face (nut top). Nut z_F -30.2 to -25.0. Pocket z_F -30.4 to -25.0 (height 5.4), roof line-to-line with the nut top.
3. **The gameplan sets no printed minimum wall for the top end.** The only printed wall floor in the gameplan or params is `collet.min_wall` 1.2 (formerly `print.min_wall`). The self-check uses it. Key `te_backcap.wall_min` 1.2 ASSUMED (now in params).
4. **Barrel dowel inner end is r 73.0.** The 12.6.2 keys give `dowel_barrel_l` 45 (stock) and hole depth 45 from r 118. The inner end sits at r 73.0, 0.025 past the barrel ID (r 73.025) into the OD skin of the bonded PTFE sleeve. The sleeve keeps 3.15 of its 3.175 wall. BC had r 73.5.
5. **Bottom PTFE washer ID moved from Ø141 to Ø152.6** (FBD B5): r 76.3 to 84.0. The washer sits wholly over the plate socket wall, so the 2.0 floor ledge (r 70.5 to 76.3) carries no thrust. Spider contact band 7.7 wide. Proposed key `te_backcap.ptfe_bottom_d`.
6. **Shims deleted, gaps as drawn (DN 32 (g), Detail 12.6).** BC placed the aft PTFE on the input spider top and the bottom PTFE on the plate top. The shim space becomes a 0.20 running gap at each end: aft PTFE top z_F -12.20 to the aft-wall underside at -12.00, and bottom PTFE top z_F -114.50 to the output spider underside at -114.30.
7. **Ring bands come from BC.** params has no te_psru ring z keys. Spacers mate to an output ring at z_F -88.3 to -72.3 and an input ring at -56.2 to -40.2, both OD 220. The PSRU lane must hold these values, or the spacer keys and ring-pin z move with it.
8. **te_ptfe_washer is in this lane** (2 instances, `#aft`, `#bottom`) because it is part of the back-cap stack. te_thrust_washer, the sun bushings and te_retainer_in stay with the PSRU lane.
9. **LO 4 text is superseded by LR2 F1.** "Heat-set on PCD 142.01" is replaced by PCD 221.0, hex nuts in pockets, no inserts.
10. **Aft wall rod bore is Ø20.5.** BC drew Ø12 (r 6) for the old Ø8 rod. The aft PTFE ID follows at Ø20.5.

## 1. Revolve profiles

Each profile is closed, a line polygon with no arcs, and counter-clockwise in the (r right, z up) half-plane, so its signed area is positive. Material lies to the left of each directed edge, the outward normal points to the right, and the profile revolves 360 deg about +z_F. Points are corner points (r, z_F) in order. The closing edge runs from the last point back to the first.

**te_backcap_cup** (PETG, print, aft face z_F 0 on the bed; round part printed whole, HR). Signed area 2422.40.

| # | r | z_F | Edge to next: face after revolve | Tag, basis |
|---|---|---|---|---|
| 1 | 110.00 | -128.50 | rim, plane z -128.5, annulus r 110 to 118, normal -Z | DECLARED (BC; te_backcap.length 128.5) |
| 2 | 118.00 | -128.50 | OD, cylinder r 118 (Ø236), normal +r | DECLARED (te_backcap.od 236) |
| 3 | 118.00 | 0.00 | aft face, plane z 0, annulus r 10.25 to 118, normal +Z, mates the flange underside | DECLARED (te_flange.z_mount) |
| 4 | 10.25 | 0.00 | rod bore, cylinder r 10.25 (Ø20.5), normal -r | DECLARED (te_rod.clear_bore_d) |
| 5 | 10.25 | -12.00 | aft wall underside, plane z -12, annulus r 10.25 to 103, normal -Z | DECLARED (BC aft wall 12) |
| 6 | 103.00 | -12.00 | upper bore, cylinder r 103 (Ø206), normal -r | DECLARED (te_backcap.upper_wall_r[0]) |
| 7 | 103.00 | -40.20 | shoulder, plane z -40.2, annulus r 103 to 110, normal -Z, seats the input ring top | DECLARED (BC) |
| 8 | 110.00 | -40.20 | lower bore, cylinder r 110 (Ø220), normal -r, back to #1 | DECLARED (BC) |

**te_backcap_plate** (PETG, print top face z_F -116.5 on the bed, socket opening up). Signed area 416.00.

| # | r | z_F | Edge to next | Tag |
|---|---|---|---|---|
| 1 | 76.30 | -128.50 | bottom face, plane z -128.5, r 76.3 to 110, normal -Z, flush with the cup rim | DECLARED (BC) |
| 2 | 110.00 | -128.50 | OD, cylinder r 110, line-to-line in the cup Ø220 bore | DECLARED (BC) |
| 3 | 110.00 | -116.50 | top face, plane z -116.5, r 70.5 to 110, normal +Z | DECLARED (BC; plate 12) |
| 4 | 70.50 | -116.50 | floor bore, cylinder r 70.5 (Ø141) | DECLARED (BC) |
| 5 | 70.50 | -118.50 | socket floor underside, plane z -118.5, r 70.5 to 76.3, normal -Z, barrel top end | DECLARED (BC; floor 2) |
| 6 | 76.30 | -118.50 | socket bore, cylinder r 76.3 (Ø152.6), back to #1 | DECLARED (BC) |

**te_ring_spacer_lower** (PETG, print flat). Points (103.0, -116.5), (110.0, -116.5), (110.0, -88.3), (103.0, -88.3). The face classes are a bottom plane at z -116.5 on the plate top, an OD cylinder at r 110 against the cup bore, a top plane at z -88.3 under the output ring, and a bore cylinder at r 103. Signed area 197.40. DECLARED (BC).

**te_ring_spacer_mid** (PETG, print flat). Points (103.0, -72.3), (110.0, -72.3), (110.0, -56.2), (103.0, -56.2). Its faces are the bottom plane at z -72.3 on the output ring top, the OD cylinder at r 110, the top plane at z -56.2 under the input ring, and the bore cylinder at r 103. Signed area 112.70. DECLARED (BC).

**te_ptfe_washer#aft** (PTFE sheet on hand, DN 32 (f)). Points (10.25, -14.2), (30.0, -14.2), (30.0, -12.2), (10.25, -12.2). It is Ø20.5 / Ø60 x 2.0, sits on the te_spider_in top, and leaves a 0.20 gap to the aft wall. DECLARED (BC; te_backcap.ptfe_t; ID te_rod.clear_bore_d).

**te_ptfe_washer#bottom** (PTFE sheet on hand). Points (76.3, -116.5), (84.0, -116.5), (84.0, -114.5), (76.3, -114.5). It is Ø152.6 / Ø168 x 2.0, sits on the plate top, and leaves a 0.20 gap to the te_spider_out underside. DECLARED (correction 5; OD = te_psru.spider_out Ø168).

## 2. Feature table

| Part | Feature (REQ label) | Count | Position (basis) | Size | Depth | z_F | Tag |
|---|---|---|---|---|---|---|---|
| cup | bore: rod clearance | 1 | axis | Ø20.5 | through aft wall | -12.0 to 0 | DECLARED |
| cup | bore: upper | 1 | axis | Ø206 | shoulder to aft wall | -40.2 to -12.0 | DECLARED (BC) |
| cup | bore: lower | 1 | axis | Ø220 | rim to shoulder | -128.5 to -40.2 | DECLARED (BC) |
| cup | bolt hole, axis Z | 12 | PCD 221.0 (centres, diametral), theta 0 + 30n | Ø6.6 | blind from the aft face to z -34.4 (passes through the pocket) | -34.4 to 0 | DECLARED (LR2 F1); bottom DERIVED (nut_z - 5.4 - 4.0) |
| cup | nut pocket, radial | 12 | on each bolt axis, theta 0 + 30n | slot 10.2 wide (= A/F) x 5.4 high; open at the OD r 118; inner end half hex about the bolt axis, corners radial, inner corner r 104.611 | r 104.611 to 118 | -30.4 to -25.0; bearing face (roof) -25.0 | DECLARED (te_backcap.nut_pocket, nut_z); r DERIVED (110.5 - 10.2/√3) |
| cup | dowel hole: ring pin, radial | 6 | theta 90/210/330 at each z (centres) | Ø4 | r 118 to 106: through the cup wall (118 to 110), then 4 into the ring OD (PSRU lane cuts that part) | axes -80.3, -48.2 | DECLARED (BC, LO 4) |
| cup | dowel hole: barrel, radial | 6 | theta 30 + 60n (centres) | Ø4 | through the cup wall r 118 to 110 | axis -123.5 | DECLARED (HO Joints, BC) |
| plate | bore: floor | 1 | axis | Ø141 | through floor | -118.5 to -116.5 | DECLARED (BC) |
| plate | bore: barrel socket | 1 | axis | Ø152.6 | 10.0 from the bottom face | -128.5 to -118.5 | DECLARED (BC) |
| plate | dowel hole: barrel, radial | 6 | theta 30 + 60n | Ø4 | through the socket wall r 110 to 76.3 | axis -123.5 | DECLARED (BC) |
| outer barrel (R14) | dowel hole, drilled at assembly through the printed holes | 6 | theta 30 + 60n | Ø4 | through the barrel wall r 76.2 to 73.025, stop at r 73.0 | axis -123.5 | DECLARED (te_backcap.dowel_barrel_hole_depth) |

Horizontal Ø4 holes print round with a bridged roof and no teardrop (see B7).

**Bought pins and dowels (positions)**

| Part | Count | Axis | theta (deg) | z_F | r span | Size | Tag |
|---|---|---|---|---|---|---|---|
| te_dowel_barrel | 6 | radial | 30, 90, 150, 210, 270, 330 | -123.5 | 73.0 to 118.0, flush at the cup OD | Ø4 x 45 | DECLARED (te_backcap.dowel_barrel_*) |
| te_dowel_ring_pin | 3 + 3 | radial | 90, 210, 330 | -80.3 (output ring mid-face), -48.2 (input ring mid-face) | 106.0 to 118.0, flush at the OD | Ø4 x 12 | DECLARED (te_backcap.dowel_ring_pin_*, ring_pin_*) |
| flange bolt, ISO 4762 M6 x 40 | 12 | Z | 0 + 30n on PCD 221.0 | head underside 6.0 (counterbore 11 x 6 in te_drill_flange, bevel lane); tip -34.0 | r 110.5 | M6 | DECLARED (te_fast.flange_bolt_l); thread past the nut 3.8, tip 0.4 above the hole bottom DERIVED |
| M6 hex nut ISO 4032 | 12 | Z | as bolts | -30.2 to -25.0 | r 110.5 | s 10, m 5.2 | DECLARED (te_fast.m6_nut) |

## 3. Stack order and mates (z ascending)

| Order | Member | z_F band | r band | Lower face mates | Gap |
|---|---|---|---|---|---|
| 1 | te_backcap_plate | -128.5 to -116.5 | 70.5 to 110 | bottom flush with the cup rim -128.5; OD in the cup bore r 110 | 0 |
| 2a | te_ring_spacer_lower | -116.5 to -88.3 | 103 to 110 | plate top -116.5 | 0 |
| 2b | te_ptfe_washer#bottom | -116.5 to -114.5 | 76.3 to 84 | plate top -116.5 | 0 |
| 3 | te_spider_out (PSRU) | -114.3 to -102.3 | to 84 | bottom PTFE top -114.5 | 0.20 running |
| 4 | te_ring_out (PSRU) | -88.3 to -72.3 | 97.5 to 110 | lower spacer top -88.3 | 0 |
| 5 | te_ring_spacer_mid | -72.3 to -56.2 | 103 to 110 | output ring top -72.3 | 0 |
| 6 | te_ring_in (PSRU) | -56.2 to -40.2 | 97.5 to 110 | mid spacer top -56.2; its top on the cup shoulder -40.2 | 0, 0 |
| 7 | te_spider_in (PSRU) | -26.2 to -14.2 | to 96 | (PSRU lane) | |
| 8 | te_ptfe_washer#aft | -14.2 to -12.2 | 10.25 to 30 | input spider top -14.2; aft wall underside -12.0 | 0; 0.20 running |
| 9 | te_backcap_cup | -128.5 to 0 | 10.25 to 118 | aft face 0 on the te_drill_flange underside; OD Ø236 in the flange pilot Ø236 H7 x 4 (z -4 to 0) | 0 |

Stack extent is z_F -128.5 to 0 = 128.5 = te_backcap.length, with the aft face at 0 (TE-M6). Every radial mate is line-to-line at r 110 (plate, both spacers, both rings in the cup bore). The barrel top end seats on the socket floor underside at -118.5 (R14).

## 4. Mesh senses and face classes (for the Topologist)

- Mesh sense: each solid is the revolve of a CCW profile. The outward normal of a profile edge is its right-hand normal: +Z on top faces, -Z on bottom faces, +r on OD cylinders, -r on bores. Each cut tool (hole cylinder, pocket prism) is a closed solid with outward normals and is subtracted. After the cut, the hole faces point into the void, away from the material.
- Face classes, cup: 4 planes (rim, aft face, aft-wall underside, shoulder) and 4 cylinders (OD Ø236, Ø20.5, Ø206, Ø220) from the profile. Per bolt: 1 cylinder Ø6.6. Per pocket: the roof and floor planes (z -25.0, -30.4), 2 side planes (tangential ±5.1 from the radial line through the bolt axis), 2 inner-end planes of the half hex meeting at r 104.611, and an opening on the OD cylinder. Per radial hole: 1 cylinder Ø4 with its ends on the OD and on the bore.
- Face classes, plate: 3 planes (bottom, top, socket floor underside) and 3 cylinders (OD Ø220, Ø141, Ø152.6). Plus 6 radial Ø4 cylinders.
- Spacers and washers: 2 planes and 2 cylinders each.
- No cones, no arcs, no tangent-continuous blends. Every edge is a circle (revolve) or a line, plus the hole intersections: Ø6.6 with the planes, Ø4 with the cylinders r 118, 110 and 76.3 (saddle curves), and the pocket prism with the OD cylinder.
- Seams: the revolve seam goes at theta 15 deg, clear of every hole and pocket. Bolts and pockets sit at 0 + 30n, ring pins at 90/210/330, barrel dowels at 30 + 60n, so theta 15 deg sits at least 15 deg from each.

## 5. Free-body read of the printed back-cap parts

Loads in scope: the dead weight of the hanging barrel and internals; ring reaction torque and axial thrust (BC); sun +Z thrust through the input spider. Drilling loads are excluded (M8). There is no arithmetic on printed parts (DN 32 (d)). An arm here is the distance the printed attachment adds between a load line and its support.

| # | Part | Real load path | What the printed design adds | Arm, cross-layer | Fix / status |
|---|---|---|---|---|---|
| B1 | te_backcap_cup, flange joint | barrel and internals → cup wall → nut → bolt → flange | Nut pocket roof (z -25.0) takes the nut in bearing. In the print orientation (aft face on the bed, build Z = -z_F), the roof is the pocket's build-floor and prints on solid layers below it. The bridged pocket face is z -30.4, which carries no load. | Arm 0: the bolt sits on the upper-wall centreline r 110.5 (wall r 103 to 118). The roof is in compression across layers. | LR2 F1 in place: 12 x M6 on PCD 221.0 into hex nuts. No inserts. |
| B2 | te_backcap_cup, nut pocket inner web | none: the nut reacts wrench torque on the slot side flats (tangential, in the layer plane); no radial load | web 1.611 between the pocket inner corner and the Ø206 bore | none | Passes 1.2 floor. Unloaded. |
| B3 | te_backcap_cup side wall | hang load in axial tension down the tube, r 110 to 118 below the shoulder and r 103 to 118 above it | nothing; a hanging tube carries this in any material; the 3.5 step from the lower-wall centreline (r 114) to the bolt circle (r 110.5) lies inside the 15-wide shoulder section | across layers, axial, along the part's own FBD axis | No attachment adds to it. Recorded for the Topologist. |
| B4 | te_backcap_cup aft wall | sun +Z thrust → bushing flange → te_spider_in → aft PTFE (r 10.25 to 30) → aft wall → drill flange | the aft wall is backed over its whole face by the flange underside at z 0 (flange solid from r 10.25) | Arm 0. Compression through the wall thickness. | none |
| B5 | te_backcap_plate floor ledge | te_spider_out -Z → bottom PTFE → plate → dowels | BC's PTFE ID Ø141 put the spider thrust partly on the 2.0 floor ledge r 70.5 to 76.3, cantilevered off the socket wall (the barrel hangs and does not back it) | 5.8 ledge in bending | Fixed: bottom PTFE ID set to Ø152.6, so the washer lands only over the solid socket wall r 76.3 to 110. Arm 0. The ledge carries nothing. |
| B6 | te_backcap_cup ↔ PSRU rings, ring pins | ring torque → radial Ø4 pins → cup wall | the pin load is tangential on a horizontal hole, so it lies in the layer plane | Arm 0: the ring OD meets the cup bore line-to-line at r 110 | none (LR2 F8) |
| B7 | te_backcap_plate, cup ↔ barrel dowels | barrel → dowel shear at r 76.2 and r 110 → cup wall | z bearing on horizontal Ø4 holes. Plate: its hole's bearing half (z_F upper) prints on solid layers. Cup: its bearing half (z_F lower) is the build-top of the hole (bridged roof), in compression across layers. | Arm 0: every interface is line-to-line | Holes print round, no teardrop: a teardrop would move the cup bearing onto two 45 deg flats. (LR2 F7) |
| B8 | te_ring_spacer_lower, _mid | ring axial thrust, +Z to the shoulder, -Z to the plate | full annulus in compression, line-to-line | none | none (LR2 F8) |
| B9 | te_backcap_plate in the cup | spacer -Z load and ring thrust → plate → 6 dowels | the plate spans between 6 point supports; the bending stresses lie in the layer plane (plate prints flat) | none added | none |

No tabs, bosses, ears, clips or hinges exist on the back-cap parts.

## 6. Self-check results (`step12.6.3_backcap/run.log`)

| Check | Result | Numbers | Control (fired) |
|---|---|---|---|
| K1 closed, simple, CCW | PASS, 6 profiles | areas 2422.40, 416.00, 197.40, 112.70, 39.50, 15.40 | bow-tie spacer |
| K2 stack mates line-to-line | PASS, 15 mates | 13 at 0.000; 2 running gaps at 0.200 where the shims were; extent 128.500; 0 mm² section overlap across 10 members including the PSRU ring and spider bands | spacer top 0.5 off; spacer 1.0 into the ring |
| K3 hole walls ≥ 1.2 | PASS | nut pocket inner web 1.611 (least); bolt hole radial walls 4.200 / 4.200; bolt hole floor 5.800 over the shoulder; pocket floor web 9.800; barrel dowel holes 3.000 to the rim (cup) and 3.000 to the plate bottom; ring pin to bolt-hole bottom on the same theta 11.800; pocket ligament 43.951 | bolt PCD 212 |
| K4 rod bore | PASS | 16 A/F corners Ø18.4752 in Ø20.5: radial clearance 1.0124; cup and aft PTFE bores both Ø20.5 | bore Ø18 |
| K5 flange bolt | PASS | M6 x 40: thread past the nut 3.8 (≥ 1 pitch), tip -34.0 against a hole bottom of -34.4, 0.4 clear | tip past the hole |

## 7. Keys read (45, all present; r2 after the Topologist sign)

te_backcap.length, od, upper_wall_r, lower_wall_r, shoulder_z, aft_t, plate_t, plate_floor_t, plate_bore_d, socket_d, socket_depth, spacer_r, spacer_lower_z, spacer_mid_z, ptfe_aft_d, ptfe_bottom_d, ptfe_t, bolt_pcd, bolt_n, bolt_theta0, bolt_hole_d, bolt_hole_z_bottom, nut_z, nut_pocket, nut_pocket_r_in, dowel_barrel_d, dowel_barrel_l, dowel_barrel_hole_depth, dowel_barrel_z, dowel_barrel_theta, dowel_ring_pin_d, dowel_ring_pin_l, dowel_ring_pin_hole_depth, ring_pin_z, ring_pin_theta, wall_min; te_rod.af, clear_bore_d; te_flange.z_mount, t, bolt_cbore; te_fast.flange_bolt_l, m6_nut; te_psru.spider_in_z, spider_out_z. The self-check also reads te_psru.spider_in and spider_out for the overlap bands.

Values in code with no key: `PSRU_HELD` (ring bands z_F -88.3 to -72.3 and -56.2 to -40.2, ring OD 220, held by the PSRU lane in `step12.6.3_key_proposals_psru.md`) and `M6_PITCH` 1.0. `DETAIL` holds the fallback copies only. r2 output matches r1 to 1e-6 (JSON and run.log). The only differences are in source text.

## 8. r2 notes

- Topologist ruling: the two 0.20 running gaps are the 0.40 end float the spider chain needs (`step12.6.3_topologist_crossreview.md`).
- `step12.6.3_key_proposals_psru.md` read. The sun upper stop is a PTFE washer, Ø25.5 / Ø40 x 1.0, between the input sun hub (z_F -27.20) and the input spider underside (-26.20). It changes no back-cap profile. The rings stay at the held bands, the spider bands are unchanged, and the aft PTFE and aft wall are untouched.
