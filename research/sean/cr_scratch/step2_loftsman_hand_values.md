## Corrections to the brief

Tags: MEASURED (read from the named record or file), DERIVED (my arithmetic, premise stated; script `D:\Unleashed Robotics\_scratch\cutjig\open2\p2l\hand.py`), DECLARED (Quinn, Sean, or a file's own tag), ASSUMED (working value).

1. Quinn's race line names no basis and no load distribution: "worst 0.581 at the 997.7 N fault", source "Loftsman 3d" (MEASURED, step12.1_feasibility.md l.17). Neither scaling premise can be reproduced from what is on file (section 4).
2. The S6 r5 bushing and stub figures (`s6_pinion_forces`, k_lever +2.021 / -1.021) take the vertical mesh force alone. The axial thrust acts at the pinion mean pitch radius 25.53 off the stub axis and opposes the vertical-force moment for both sets (section 5). The S6 values are upper bounds, 7.5 percent high on the iris inner bushing and 16 percent high on the stub stress.
3. Constants used: g 9.81; lambda = atan(3 / (pi 12.5)) = 4.3686 deg; phi_n = atan(mu / cos 15); W 71.3252 kg = 699.70 N (s1_mass_report_r14.json `W_kg`, MEASURED); nut radius 205, angles a 150, b 30, c 270; pad mid-radius 207.5 at theta 176 (overlay, ASSUMED).
4. Temp: `D:\Unleashed Robotics\_scratch\cutjig\tmp` held 2 entries at first listing and 1 immediately before and after my one Python run (MEASURED). No `check_sketch.py` run.

## 1 Lift, stall and torque

| Sheet value | Mine | Inputs | Result |
|---|---|---|---|
| eta 0.15 / 0.20 (implied) | 0.32582 / 0.26525 | tan lambda / tan(lambda + phi_n) | DERIVED |
| F_stall 409.44 / 333.33 per screw (T 0.6) | 409.44 / 333.33 | 2 pi T eta / lead, T 0.6 (`liftmotor.holding_torque`), lead 3 | agree |
| F_stall at T 0.45: 307.08 / 250.00; band 749.99 to 921.24 | 307.08 / 250.00; 750.0 to 921.24 | `stall_torque_up` 0.45 | agree |
| 3 F_stall + W 1928.02 / 1699.68 | 1928.02 / 1699.68 | W 699.70 | agree |
| at T 0.45: 1620.94 / 1449.69 | 1620.94 / 1449.69 | | agree |
| Quinn 933 N +11.76 over 921.24 | 11.76 | | agree |
| Against 1000 N: 1.93 / 1.70 / 1.62 / 1.45 x | same | | agree |
| Correction 2: arm.py 1927.77 | 1927.77 | arm.py uses g 9.80665 and W 71.324 kg | agree; difference is g, 0.013 percent |
| Lift torque static 0.342 / 0.420, capture 0.392 / 0.481 N m | 0.342 / 0.420; 0.392 / 0.481 | F lead / (2 pi eta); F 233.23, 267.24 (W + `liftload.core_mass_capture` 10.4 kg, 0.5 m capture core, params `core.length_capture` 500) | agree |
| 80.2 percent; rapid 57 / 70 percent of 0.6 | 80.2; 57.0 / 70.0 | | agree |
| 150 rpm, 500 rpm | 150, 500 | v 60 / lead | agree |
| Correction 9: 106.9 / 93.3 percent of 0.45 | 106.9 / 93.3 | | agree |
| Pull-out 40 to 60 percent of 0.6 at 500 rpm: 0.24 to 0.36 below 0.420 | 0.24 to 0.36 | Designer ASSUMED range | agree; at mu 0.15 the 60 percent end (0.36) clears 0.342 |
| Descent drive 0.114 / 0.187; with core 0.130 / 0.215 N m | 0.114 / 0.187; 0.130 / 0.215 | F (d2 / 2) tan(phi_n - lambda), d2 12.5 | agree |
| Back-drive -1.021 / -1.684 | -1.0207 / -1.6837 | tan(lambda - phi_n) / tan lambda | agree |
| Self-lock mu 0.0738; 2.03 to 2.71 x | 0.07379; 2.03 / 2.71 | tan lambda cos 15 | agree |
| One step 0.015 mm | 0.015 | 3 / 200, 1.8 deg ASSUMED | agree |
| P_cr 3175.6 (K 0.7, 870); rigid 7077.9 (K 0.5, 815.84) | 3175.5; 7077.9 | E 200000, I = pi 10.5^4 / 64 = 596.66 | agree |
| Margins 13.62, 11.88, 9.53, 6.24, 10.34 | 13.62, 11.88, 9.53, 6.245, 10.34 | shares 233.23, 267.24, 333.23 (F_bind 300), 508.52, 307.08 | agree |
| n_crit 2577 / 1650 rpm, 5.15 x | 2578 / 1650, 5.16 | rho 7850, A 86.59, L 870, lambda^2 15.42 / pi^2 | agree |
| L_min 885.00 + 4.55 = 889.55; 1139.55 | same | | agree |
| Flank 1.09 MPa at 642.67 N | 642.67 = 1928.02 / 3 | area 589 mm2 (Designer R4) | agree |
| Nut mass 0.14: W 71.60, 1930.67 N | 71.595 kg, 1930.67 | +3 x 0.09 kg | agree |
| Race at 0.45 cap 1276.02 | 921.24 + 354.78 = 1276.02 | ring-side 36.165 kg | agree |

## 2 Single pad: moment, nuts, carriages

Support model (motors stopped, leads self-locking): rigid ring; W on the axis; pad reaction R = 3 F_stall + W, vertical, at r 207.5, theta 176; three nut forces vertical at r 205; carriages free vertically (they take only tangential force through the ear flexures, S6 r5 `s6_reaction_torque` basis). Three equations (sum Fz, two moments) in three nut forces: determinate. Positive = nut pushes the ring down.

| Case | M = R x 0.2075 | Screw a (150) | Screw b (30) | Screw c (270) | Sheet | Result |
|---|---|---|---|---|---|---|
| T 0.6, mu 0.15 | 400.06 N m | +1578.79 | -669.16 | +318.68 | 400.06; +1578.79 / -669.15 / +318.69 | agree |
| T 0.6, mu 0.20 | 352.68 | +1364.19 | -617.53 | +253.32 | same | agree |
| T 0.45, mu 0.15 | 336.34 | +1290.18 | -599.72 | +230.78 | same | agree |
| T 0.45, mu 0.20 | 300.81 | +1129.24 | -561.01 | +181.76 | 300.81; nuts not stated | DERIVED (added) |

Check: moment about the pad-to-nut-a line closes to 0.0 N mm in every case. Carriages: 0 vertical, 0 tangential (no torque in this case) by the premise.

Screw a at 1578.79 N: root 18.23 MPa on 86.59 mm2 (sheet 18.2), 3.856 x the stall share (sheet 3.86), flank 2.68 MPa on 589 mm2 (sheet 2.68). Agree.

Pad bearing 15 x 40 = 600 mm2: 3.213 / 2.833 / 2.702 / 2.416 MPa. Agree. Premise checked: theta 176 is 34 deg from the lobe at 210 (lobe half-width 40 at r 230, about 10 deg), so the ring base r 130 to 230 covers r 200 to 215 there.

### Over-run: the ring under continued drive (sheet asks for the Loftsman's value)

Pad contact P (-206.99, 14.47), nut a A (-177.54, 102.50); line P-A 92.82 long. Perpendicular distances from that line (DERIVED): axis 200.89, nut b 336.71, nut c 265.95.

With motor a stalled at the pad and motors b and c stepping on, side b and c descend and the ring turns about line P-A. The rotation stops when motors b and c stall, each nut then pushing down at F_stall. The couple about P-A that the binding must carry is

M_ov = F_stall (336.71 + 265.95) + W x 200.89

| Case | M_ov (DERIVED) |
|---|---|
| T 0.6, mu 0.15 | **387.3 N m** |
| T 0.6, mu 0.20 | 341.4 |
| T 0.45, mu 0.15 | 325.6 |
| T 0.45, mu 0.20 | 291.2 |

The W term alone is 140.6 N m, so a current cap removes at most 16 percent of the couple.

What carries it. The floating nut tilts with the ring beyond the flange axial play (0.05 on PCD 32, 0.09 deg), so the three screws bend. At capture_end the nut sits 40.84 above the fixed anchor line (S3 r12 `tension_segment`, MEASURED); rotational stiffness per screw 4EI / 40.84 + 3EI / 829.16 = 12.12e6 N mm/rad (DERIVED, E 200000, I 596.66). Three screws, 387.3 N m: tilt 0.61 deg, root bending stress 1136 MPa elastic. Plastic capacity of three d3 10.5 roots: 3 x d3^3 / 6 x sigma_y = 578.8 sigma_y N mm, so the screws alone hold M_ov only for sigma_y at or above 669 MPa (T 0.6) or 563 MPa (T 0.45). Screw material is not on file. The carriages hold the remainder only if the ears are moment-stiff, and the S6 basis makes them tangential-only; HGH15CA moment ratings are not on file.

Geometric bound: housing b lands on anchor block b after 10.84 of descent (housing bottom 1016.34 z_A, block top 1005.5, overlay `jackscrew.anchor_z` source, MEASURED), a tilt of 10.84 / 336.71 = 1.84 deg. The screws yield first.

Finding: the tilt is bounded by geometry at 1.84 deg, and the screws yield before it reaches that. No designed member carries the 387.3 N m binding couple, and option D does not change that (325.6 N m). Option B puts the over-run reaction centroid on the axis, and M_ov falls to about 0 with all three pads bearing. The sheet's D5 rule ("B if the Loftsman finds the tilt unbounded") applies on this value: the tilt is bounded only by yielding (FIX 1).

## 3 Arm and cleat at R

Geometry (Designer R3, member-a coordinates): post centre s = 207.5 cos 26 = 186.50, t = 207.5 sin 26 = 90.96; arm cantilever from the cleat edge s 254; cleat on the member face s 274, from t 30 to the post line. Flat bar 40 x 20, vertical load, Z = 40 x 20^2 / 6 = 2666.7 mm3; torsion tau = T / (0.246 b h^2), alpha 0.246 at b/h 2.

| Quantity | Mine at 1928.02 N | Sheet | Result |
|---|---|---|---|
| Arm M = F x 67.50 | 130.14 N m, 48.80 MPa | 48.8 | agree |
| Cleat bending F x 60.96 | 117.53 N m, 44.08 MPa | | DERIVED |
| Cleat torsion F x 87.50 | 168.70 N m, tau 42.86 MPa | | DERIVED |
| Cleat von Mises | 86.34 MPa, 2.72 on S235 | 86.3, 2.72 | agree |
| Scaled 1699.68 / 1620.94 / 1449.69 N | 43.0, 76.1 / 41.0, 72.6 / 36.7, 64.9 | same | agree |

Not on file and not computed by the sheet: the cleat weld and the column a section under the 168.7 N m torsion from the cleat.

## 4 Race at 1583.10 N on Quinn's basis

| | Mine | Sheet | Result |
|---|---|---|---|
| Load ratio 1583.10 / 997.7 | 1.58675 | 1.5867 | agree |
| P1, contact stress proportional to F^(1/3): 0.581 x 1.58675^(1/3) | 0.678; 0.643 at 1354.76 | 0.678; 0.643 | agree |
| P2, linear in F: 0.581 x 1.58675 | 0.922; 0.789 at 1354.76 | 0.922; 0.789 | agree |
| Per ball, uniform over 74 | 21.39 N (13.48 at 997.7) | | DERIVED |

Premises. P1 holds if 0.581 is a peak Hertz stress over an allowable at fixed contact geometry. P2 holds if it is any quantity linear in load (static rating, substrate or bond stress under the pressed and bonded inserts, per-ball load against a per-ball limit). Hand check against both: a ball Ø12.7 on a flat steel insert at 13.48 N gives p0 about 950 MPa (E* 115400 MPa), which would need an allowable of about 1640 MPa for 0.581, well below the 4200 MPa static limit for hardened 52100. A full ISO 76 thrust rating for 74 x Ø12.7 at 90 deg (220 Z Dw^2, about 2.6 MN) makes any 1 kN load ratio negligible. Neither premise reproduces 0.581, so the basis is unknown. The arithmetic of both rows stands. With the basis unknown, P2 is the bound to carry: 0.922, 8 percent left (FIX 2). Three pinion point loads also do not spread uniformly over 74 balls, and Quinn's figure may already contain that factor.

## 5 Bushings, stubs, mesh

Mesh (S6 r5, MEASURED; my values DERIVED): drill pinion vertical 344.92 / 3 = 114.97 N (35.16 x 9.81 = 344.92; 3 x 114.97 = 344.91); axial thrust 114.97 tan 9.462 = 19.16; cone normal 116.56; tangential 10000 / (3 x 153.20) = 21.76. Iris thrust 527.70 / 6 = 87.95, 451.59 / 6 = 75.27 (S6 75.26). Quinn 330.5 = 33.69 x 9.81. Agree.

Bushing reactions, load at u 153.20, bushings at 183.83 / 213.83 (overlay `pinion.bushing_r`), projected area 12 x 10 = 120 mm2:

| Member | Sheet (vertical force only) | Mine with the thrust couple (thrust x 25.53) | Result |
|---|---|---|---|
| Iris inner, mu 0.15 | 1066.4 N, 8.89 MPa | 991.6 N, 8.26 MPa | sheet agrees on its premise; bound 7.5 percent high |
| Iris outer, mu 0.15 | 538.7 | 463.9 | same |
| Iris inner, mu 0.20 | 912.6, 7.61 (S6 7.60) | 848.6, 7.07 | 7.606 exact; S6 truncates |
| Drill inner / outer, static | 232.3 / 117.4, 1.94 MPa | 216.0 / 101.1, 1.80 MPa | bound |
| Drill PV at 180 rpm D12 | 0.113 m/s, 0.219 MPa m/s | 0.113, 0.219 (0.204 with couple) | agree |
| Stub, iris mu 0.15: 527.70 x 30.63 | 16163 N mm, 95.3 MPa | 13918 N mm, 82.0 MPa | bound |
| Stub, iris mu 0.20 / drill | 81.5 / 20.8 MPa | 70.2 / 17.9 | bound |

Couple sense: the separating force on each pinion acts along the pitch-cone normal, outward and away from the gear. For the iris set (contact 25.53 below the stub axis, pushed up) and the drill set (contact above, pushed down), the outward thrust turns the stub opposite to the vertical force. The S6 figures are conservative. Not a FIX: the ratios against the ASSUMED allowables move from 0.64 / 0.32 to 0.59 / 0.30. Allowables are not on file.

## 6 Overturning and S1 tip forces

Lever 304 (`icd.footprint_y` / 2); COM on the axis (columns at 30, 150, 270 sum to y 0); tip z_S = tip z_A + 60 (`jig.datum_a_above_floor`); tip z_A 959.84 / 834.84 / 184.84 / 959.84 (S3 r12, MEASURED).

| Pose | Restoring m g 0.304 | 100 N x z_tip | Ratio | Force at tip | At COM | At frame top 2097.40 | Sheet | Result |
|---|---|---|---|---|---|---|---|---|
| load (170.775 kg, COM 1203.58) | 509.29 N m | 101.98 | 4.99 | 499.4 N | 423.15 | 242.82 | 509.3, 102.0, 4.99, 499, 423, 243 | agree |
| start (COM 1146.01) | 509.29 | 89.48 | 5.69 | 569.1 | 444.40 | 242.82 | 89.5, 5.69, 569, 444 | agree |
| capture_end (COM 874.53) | 509.29 | 24.48 | 20.80 | 2080.1 | 582.36 | 242.82 | 24.5, 20.8, 2080, 582 | agree |
| park (155.175 kg, COM 1270.67) | 462.77 | 101.98 | 4.54 | 453.8 | 364.19 | 220.64 | 462.8, 4.54, 454, 364, 221 | agree |

Correction 1 of the sheet (100 N and 10 N m close inside the jig) is correct: the core is clamped in the collet on the base, so the cutter-to-core pair has no net external moment.

## 7 Hanger options and W

Strut area pi (OD - t) t: 42.4 x 4 482.55 mm2; 48.3 x 4 556.69 mm2 (ratio 1.15364). Strut 750.47 = sqrt(722^2 + 204.756^2); 204.756 = sqrt(235^2 + 140^2 - 235 x 140).

| Option | Hanger mass | dW | W | Stiffness | 3 F_stall + W (0.15 / 0.20) | Capture lift mu 0.20 | Sheet | Result |
|---|---|---|---|---|---|---|---|---|
| A | 17.057 kg | 0 | 71.325 | 28.72 (3 EA / L sin^2, sin 0.27284); rest of chain 103.9 | 1928.02 / 1699.68 | 0.481, 80.2 % | same | agree |
| B Ø48.3 x 4 | 19.678 | +2.621 | 73.946 | 33.13; rest 70.1 | 1953.73 / 1725.39 | 0.496, 82.7 % | same | agree |
| C skirt about 12 kg | 12 | -5.057 | 66.268 | 22.5 (Designer) | 1878.41 / 1650.07 | 0.451, 75.2 % | same | agree |
| D cantilevers over 50 kg | 50 | +32.94 | 104.268 | | 2251.19 / 2022.85 | 0.675, 112.5 % | same | agree |

## 8 Quoted record values (no recompute)

Quoted from accepted records and matching them: S6-8 0.263 / 0.071 / 0.335; `s6_coax_a` 0.0498 / 0.047; basis (b) 0.570; `s6_reaction_torque` 12.17 N = 10000 / (3 x 274.00), hand 12.165, agree; `s6_spin`; `s6_f6` 1.09 / 0.44 / 1.22 / 0.57; `s6_iris_torque` 0.590 / 0.556; operator-table heights (DECLARED); S2 r14 extents (s2_summary_r14 l.90 to 92, MEASURED, match sheet Correction 12 and section 7 item 1).

R2-17 T2-b / LF1.1-11 (descent post against block a): the post at t 90.96 +- 20 against anchor block a at t +- 21 leaves 49.96 in t (premise: post plan = pad plan, 40 wide). S6 r5 `s6_clearances` gives arm | bracket_anchor_a 10.00 and pad | housing a 46.62, and Designer R3 gives arm | anchor_a 29.41 (DECLARED from the dry run). Closed on S1 r14 / S6 r5.

## 9 Stale sources

No option-sheet number traces to a superseded record (S1 r7 to r13, S2 r5 to r13, S3 r7 to r11, S4 r2 to r5, S6 r1 to r4). The sheet already flags the S2 r5 echo row, the W 49.90 operator row, the Tr12x3 N7 back-drive text, the S4 r6 item literals and the old `icd.tipover_statement`. Stale source texts in overlay keys these computations read (values unchanged unless stated):

1. `frame_upper.stop_pad_r_in`: "15 clear of the nut housing (r 185)". Housings now sit at r 205, OD 50 (r 180 to 230), so the pad lies inside the housing radial band; clearance is angular (pad | housing a 46.62).
2. `frame_upper.stop_pad_r_out`: "ring.od / 2 210 + 5". `ring.od` has NO ROLE; the ring base is r 230.
3. `jackscrew.lead`, `jackscrew.starts`: "Tr12x3 single start". The screw is Tr14x3 (2E); lead 3 is unchanged.
4. `jackscrew.length`: "L_min 885.84 at anchor_z 265". anchor_z is 975.5 since the ring shift; L_min at the anchor is 885.84 (S3 r12), so the value stands and the anchor figure is stale.
5. `frame_upper.descent_arm_thickness`: "1928.01" (sheet Correction 2; live 1928.02, arm.py 1927.77).
6. Quinn's 933 N in `wob_max` and `s6_race_fault`: recorded on purpose (Design Note 37 A9). No stale use.

## Verdict: FIX

1. **R2-10 / D5, over-run hand value.** Binding couple about the pad-to-nut-a line 387.3 N m (T 0.6, mu 0.15); 341.4 (mu 0.20); 325.6 / 291.2 at T 0.45. The three Tr14x3 roots carry it plastically only at sigma_y at or above 669 MPa (563 at T 0.45). The geometric bound is 1.84 deg (housing b on anchor block b at 10.84), and the screws yield first. Replace "the Loftsman's hand value is needed (P2L)" and the D5 Rec "A + D ... B if the Loftsman finds the tilt unbounded" with these values. By the sheet's own rule the Rec becomes B. A + D stays as an option only with a firmware soft limit above contact and screw yield accepted as the over-run failure mode, Sean's call. Add the nut-force row at T 0.45, mu 0.20 (+1129.24 / -561.01 / +181.76).
2. **R2-5 item 1 / D1 / B5-4, race.** Carry 0.922 (P2, linear) as the governing ASSUMED value until Quinn states the basis; 0.678 is reported beside it. Neither premise reproduces 0.581 from per-ball Hertz (13.48 N, p0 about 950 MPa) or from an ISO 76 rating. Ask Quinn in B5-4 for the quantity, the allowable and the ball-load distribution behind 0.581.
3. **R2-17, stale overlay texts.** Add section 9 items 1 to 4 (`stop_pad_r_in`, `stop_pad_r_out`, `jackscrew.lead` / `starts`, `jackscrew.length`) to the carried list beside the `descent_arm_thickness` text. Owner: the Engineer, at 2.R if S1, S3 or S6 opens, else Step 4c.

NOTE (no change required): S6 bushing and stub values omit the thrust couple and are upper bounds (iris inner 8.26 MPa, stub 82.0 MPa with it). LF1.1-11 closed by hand (49.96 in t).

Every other number in the option sheet agrees with my hand value within tolerance.

## Gameplan lines to change

1. Detail 2, descent-end row (l.453). Supersedes research/sean/cr_scratch/step2_engineer_options.md item 4.
Old:
```
and the off-axis moment of the one pad at theta 176, Design Notes 27, 37)
```
New:
```
and the off-axis moment of the one pad at theta 176 (400.06 N m at the pad mid-radius 207.5, DERIVED; under continued drive a binding couple of 387.3 N m about the pad-to-nut-a line, 325.6 N m at the 0.45 cap, which the three Tr14x3 roots carry only at sigma_y >= 669 MPa, Loftsman P2L, DERIVED) with the landing loop ring, pad, arm, cleat, member a, base frame, which no check asserts (S6-5 is the cutter-obstruction loop), Design Notes 27, 37)
```
