# Corrections to the brief

1. Loads. The task lists 409.44 N tension, the 269.8 N static compression and "the stall-down fault per anchor" as the cell reactions. The stall-down fault per anchor is the same 409.44 N: S3 r13 screw_share stall_down 409.44 (MEASURED, s3_summary_r13.md l.90). The 2037.73 N figure is the pad and kept-axial total, 3 F_stall + W, and does not apply per anchor. The anchor also carries larger compression cases than the brief lists. S3 r13 screw_share gives static_lateral 545.09 per screw and 817.63 two-screw, and retract_bind 369.80 / 554.70 (MEASURED, same row). The seat and the cell carry all of these, so the slip check in section 1 covers every case.
2. Problem: the 50 kg option is exceeded in compression. Design Note 48 addendum reports "0.835 of the 50 kg option", which is the tension case only. In compression, static_lateral per screw is 545.09 N, which is 1.11 x 490.3 N (DERIVED). With the about 20 N cartridge tare (ASSUMED) it is 565 N, 1.15 x. The two-screw bound of 817.63 N is 1.67 x, or 1.71 x with tare (DERIVED). The cell choice is the user's, but the reported line has to state both directions. Section 2 gives the replacement text (loadcell.user_load_basis).
3. The torsion on the cell about its long axis is not 19.2 N m at every case. That value is F x 47 at 409.44 N. It is 26.6 N m at static_lateral per screw and 39.4 N m at the two-screw bound (DERIVED, F + 20 N tare). These are reported for the user's selection only.
4. The L0 seat block (36 x 34 x 20, s 268 to 304) cannot take two through-bolts and keep the fixed-end M6 reachable from below. The fixed-end M6 heads sit at s 279 and 292 (DERIVED, hole_from_end 12 and 25 from s 304), directly under the block. The seat is now an L (section 1.1): a leg inboard of the M6 lines carries the clamp, and a shelf carries the cell. Seat set mass goes from 0.192 to 0.662 kg (DERIVED).
5. Not on file, ASSUMED here: the tube steel grade (frame_upper.member_material says only "steel tube 60 x 60 x 4"; S235JRH is taken for the bearing checks, the conservative case) and the tube corner radii (EN 10219 cold-formed class: outer 1.6 t to 2.4 t, so flat faces from 9.6 inside each corner at most).

# 1 Clamped seat (D2 B: clamped through the column tube with M8, no welding)

Local frame per screw as L0: s radial along the screw azimuth, |t| on the cell side, z_A. Column tube 60 x 60 x 4: s 244 to 304, flanks at |t| 30, inner faces s 248 / 300 and |t| 26 (MEASURED, frame_upper.radius 274, profile.width 60, frame_upper.member_wall 4).

## 1.1 Parts

| Part | Plan (s; abs t) | z_A | Values |
|---|---|---|---|
| Seat leg | s 248 to 272, t 30 to 50 | 821.5 to 911.5 | Steel S355J2 or C45, machined in one piece with the shelf (ASSUMED). Bears on the near flank only through the two sleeve ends (1.3). 2 x M8 tapped through the leg along t. |
| Seat shelf | s 272 to 304, t 30 to 64 | 891.5 to 911.5 | Carries the fixed-end spacer (s 272 to 304, t 32 to 62, z 911.5 to 917.5, unchanged from L0). Open below for the fixed-end M6 (1.5). |
| Clamp bolts | 2 x M8 x 80 8.8, ISO 4017, at s 262, z 836.5 and 896.5 (pitch 60) | as stated | Head and ISO 7089 washer (200 HV) on the far flank. Through the far wall (hole 9.0), through the sleeve, into the leg. Engagement 18.4 (DERIVED: 80 - 1.6 washer - 4 wall - 56 sleeve), 2.3 d. The bolt end stops 1.6 inside the leg face at t 50. |
| Crush sleeves | 2 x steel tube 14 OD x 8.5 ID x 56 (ASSUMED E355 precision tube or turned C45) | at the bolts | Enters through a 14.2 hole in the near (cell-side) wall and bears on the far wall's inner face around the 9.0 hole. Faced at fitting to stand 0.1 to 0.3 proud of the near wall's outer face, measured per hole (ASSUMED, to cover the EN 10219 wall tolerance of +-0.4). The leg clamps on the sleeve ends, not on the near wall. |
| Washers and heads, far side | s 254 to 270, t -30 to -36.9 (far flank) | 888.5 to 904.5 and 828.5 to 844.5 | 1.6 washer + 5.3 head (DECLARED, ISO 4017 / 7089 M8). |

The clamp stack is head, washer, far wall (4), sleeve (56), seat leg. The near wall is not in the stack. The sleeve passes through it with 0.1 radial clearance and acts as a shear plug if the joint ever slips. The far wall is clamped between washer and sleeve, so it carries the preload in compression and is not bent.

Bolt line s 262 (DERIVED from the corner radii): the sleeve spans s 255 to 269 and the 14.2 hole s 254.9 to 269.1. The inner flat face starts at s 253.6 or less, and the outer flat face also at 253.6 or less (Correction 5). That leaves 1.3 or more on both. Moving the line inboard puts the sleeve on the corner radius. Moving it outboard lengthens the torsion lever and closes on the M6 line at s 279.

Fabrication (columns already finished): drill both walls 9.0 coaxial from the cell side with a drill jig, then open the near wall to 14.2. Fit and face the sleeve, fit the seat, and torque from the far side. Leave the seat leg ends, sleeve ends and far-wall washer faces bare and degreased, with no paint (friction basis, 1.2).

## 1.2 Clamp force

| Item | Value |
|---|---|
| Tightening torque | 20 N m per bolt (ASSUMED, loadcell.clamp_torque) |
| Nut factor K | 0.16 to 0.25, 0.20 nominal (ASSUMED, unlubricated zinc-plated 8.8) |
| Preload per bolt | 10.0 min / 12.5 nominal / 15.6 max kN (DERIVED, T / (K d)) |
| Total clamp | 20.0 min / 25.0 nominal kN (DERIVED) |
| Bolt stress at max preload plus the prying couple | 438 MPa against proof 580 MPa (proof load 21.2 kN), 0.76 (DERIVED, A_s 36.6 DECLARED) |
| Friction coefficient | mu 0.20 at the leg-to-sleeve faces (ASSUMED, bare degreased steel, EN 1090-2 class D) |

## 1.3 Slip check

Load path: the anchor force F acts on the screw axis at (s 205, t 0) (MEASURED, jackscrew.pitch_radius 205). The carrier and cell carry it to the seat. Taken about the bolt-group centroid (s 262, z 866.5) in the joint plane |t| 30:

- In-plane torsion T = F x 57 (DERIVED, 262 - 205). Each bolt takes T / 60 in s.
- Direct shear: F / 2 per bolt in z.
- Prying moment about s: M = F x 30 (DERIVED, joint plane to the screw axis). The two sleeve contacts react it as a couple, so each bolt changes by M / 60. The clamp at the unloading bolt is reduced by the full amount (conservative; the joint stiffness share is ignored).
- Slip resistance per bolt = mu x (F_p,min - M / 60), with F_p,min 10.0 kN.

| Case (per anchor) | F, N | T, N m | Shear per bolt, N | Clamp loss, N | Slip resistance, N | Slip SF |
|---|---|---|---|---|---|---|
| Capture landing, stall-down F_stall (mu 0.15), tension | 409.44 (MEASURED) | 23.34 | 439.6 | 204.7 | 1959.1 | **4.46** |
| Static compression + tare | 269.80 (MEASURED) + 20 (ASSUMED) = 289.80 | 16.52 | 311.1 | 144.9 | 1971.0 | **6.34** |
| Retract with bind per screw + tare | 369.80 (MEASURED) + 20 = 389.80 | 22.22 | 418.5 | 194.9 | 1961.0 | **4.69** |
| static_lateral per screw + tare | 545.09 (MEASURED) + 20 = 565.09 | 32.21 | 606.6 | 282.5 | 1943.5 | **3.20** |
| static_lateral two-screw + tare (S3 bound) | 817.63 (MEASURED) + 20 = 837.63 | 47.74 | 899.2 | 418.8 | 1916.2 | **2.13** |

All values DERIVED except where tagged. Script: D:\Unleashed Robotics\_scratch\cutjig\open2\l0b_des\clamp.py.

The tension case is evaluated with the tare not subtracted (conservative; net tension is about 389 N). Every per-screw case clears SF 3. The S3 two-screw bound is 2.13. Two-screw is S3's buckling-share convention and not a service case. If the joint slips there anyway:
- Each sleeve bears in its 14.2 hole at 16.1 MPa (DERIVED, 899.2 / (14 x 4)), so nothing fails.
- The seat shifts at most 0.1, the radial clearance. That is a zero shift in the cell reading only, and the re-home and tare step absorbs it (L0 2 (3)).

I accept 2.13 on that basis and do not add a third bolt. A third bolt has no room: the M6 access pocket occupies s 272 to 304 under the shelf.

## 1.4 Tube wall, sleeve and column

| Check | Value |
|---|---|
| Sleeve end on the far wall's inner face (annulus 14 / 9.0, 90.3 mm2) | 138 nominal / 173 max MPa against S235 235 MPa (DERIVED; grade ASSUMED, Correction 5), 0.74 |
| Washer on the far wall's outer face (annulus 16 / 9.0, 137.4 mm2) | 114 MPa max (DERIVED) |
| Sleeve axial (97.2 mm2) | 161 MPa max (DERIVED) against E355 355 (ASSUMED) |
| Near wall | Not clamped. Shear plug bearing 16.1 MPa only after slip at the bound (DERIVED) |
| Column net section at the two hole levels | Hole loss 14.2 + 9.0 across 4 wall: I about s -15.5 %, about t -2.8 % (DERIVED, I 470699 MEASURED, frame_upper.member_I). Taking the foot moment bound 257.19 N m (MEASURED, frame_upper.foot_moment_one_pad, at z 22, larger than at z 836): bending 16.4 gross / 19.4 net MPa (DERIVED). Local to 14 mm of height; the S6-8 column stiffness is not affected to the precision it is carried. |

## 1.5 Fixed-end M6 and swap access (L0 2 (3) restated)

- Fixed end: 2 x M6 x 40 ISO 4762 (socket head, not hex) from below through the shelf (20) and spacer (6), 14 engaged in the cell (DERIVED).
- The heads (D10) at s 279 and 292 clear the leg face s 272 by 2.0 at the inner head (DERIVED). A 5 mm hex key from below; the pocket under the shelf is open down the column flank.
- The clamp is a build-time joint. A cell swap does not touch it.

## 1.6 Clearances of the seat set (DERIVED; clamp.py; strut strip at the 48.3 strut, bottom node r 140, top node r 235)

| Pair | Value |
|---|---|
| Seat leg to lift-motor body and coupling sleeve (corner 226, 21 to 248, 30; z overlap 891.5 to 911.5) | 23.77 |
| Seat leg top (911.5) to the cell's flex zone above it (917.5), s 248 to 272 | 6.0 (as the L0 seat; cell deflection 0.3 or less, ASSUMED) |
| Seat to descent cleat and arm (965.64), a and b (cell on the rail flank) | 54.1 vertical, plan overlap |
| Far-side heads to the descent cleat (965.64), member c (far flank = rail flank) | 61.1 vertical |
| Far-side heads to the rail's bottom end (995.64) and the lowest rail bolt above it, member c | 91.1 or more |
| Far-side heads to the park-pin lug, member a (far flank = clockwise face; lug lowest 985.34 at capture_end) | 80.8 vertical |
| Park-pin block and switch, member a (z_A 1690 and up, MEASURED from park_pin.switch z_S 1750.34 less 60) | 785 or more |
| Tie plate (frame_upper.top_tie_z 1987.4) | 1075 or more |
| Hexapod struts in plan: seat / far-side heads | 86.49 / 92.46 |
| Stabilizer ring (r 165) in plan: seat r_min | 249.81 |
| Operator sector 45 to 135 | Seat corners theta 15.5 to 24.4 (b), 155.6 to 164.5 (a). Far-side heads theta 36.3 to 38.3 (b), 141.7 to 143.7 (a): 6.7 deg and 6.3 deg outside the edges. |
| Cable drop at s 306 or more (L0 2 (4)) | Clear: the shelf ends at s 304, and the leg sits inboard at s 272 or less |

## 1.7 Contribution to the D4 stiffness requirement

- The clamp about s (prying axis): 2 x (k_b + k_m) x 30^2 = 7.74e8 N mm/rad (DERIVED; k_b 107.6 kN/mm, k_m 322.3 kN/mm, sleeve and far wall in series).
- About t, the clamp is friction-locked below slip.
- In series with the L0 chain estimate of 3.7e7, the total is 3.53e7 N mm/rad (DERIVED). That is 6.4 x the 5.49e6 requirement. The clamp does not move the S3-2 credit.

## 1.8 Mass (fixed, outside W)

- Per screw: seat 0.510, sleeves 0.085, bolts and washers 0.067, so the seat set is 0.662 kg (DERIVED, 7850 kg/m3). It was 0.192.
- Per screw with carrier 0.344, spacers 0.090 and filler or cell about 0.232: 1.328 kg (DERIVED).
- Three screws: 3.99 kg. With the transmitter box: about 4.0 kg (DERIVED). This replaces L0's "about 2.6 kg".

# 2 Key list (L0 section 3.1 restated; D1 and D2 set)

Status ASSUMED unless tagged. Arrays by jackscrew.angle index (b, a, c), as guide.rail_side.

Unchanged from L0:
- loadcell.body [130, 30, 22] (DECLARED); loadcell.thread M6-6H (DECLARED); loadcell.hole_from_end [12, 25] (DECLARED); loadcell.hole_across 15 (DECLARED; L0 Correction 2, working layout ASSUMED)
- loadcell.capacity_option 50 kg (DECLARED, reported only)
- loadcell.side_gap 2
- loadcell.s_out 304 (DERIVED); loadcell.s_in 174 (DERIVED); loadcell.t_in 32 (DERIVED); loadcell.t_out 62 (DERIVED)
- loadcell.spacer [30, 32, 6]
- loadcell.cell_z [917.5, 939.5] (DERIVED)
- loadcell.foot_z [945.5, 955.5]; loadcell.foot_s [174, 226]; loadcell.foot_t [23, 62]
- loadcell.web_t [23, 35]; loadcell.web_pad 2; loadcell.web_z_top 998.5
- loadcell.carrier_bolts "4 x M6 8.8, s pitch_radius +- 14, z 980.5, 993.5"
- loadcell.filler "6061-T6 bar 130 x 30 x 22, 4 x M6 tapped as the cell"
- loadcell.carrier_mass 0.344 (DERIVED); loadcell.spacer_mass 0.090 per pair (DERIVED); loadcell.filler_mass 0.232 (DERIVED)
- loadcell.box [80, 50, 30] (DECLARED); loadcell.box_xy [130, 210, -300, -270] (D3 A); loadcell.cable "outer end, down the column flank, plate-top edge route"

Changed:
- loadcell.side: value [-1, 1, -1], status DECLARED. Source: Design Note 48 addendum D1 A: b clockwise, a counter-clockwise, c clockwise. At a and b the cell is on the rail flank; at c on the rail-free flank, drawn beyond in S3.
- loadcell.end_bolts: "fixed 2 x M6 x 40 ISO 4762 from below through shelf and spacer; free 2 x M6 x 30 8.8 from above through foot and spacer". Was: fixed M6 x 40 unspecified head; socket head now required (1.5).
- loadcell.seat_mass: 0.510 (DERIVED). Was 0.192.

Retired:
- loadcell.seat [36, 34, 20] (fillet-welded block). Replaced by seat_leg and seat_shelf.

New (D2 clamp):
- loadcell.seat_attach: "clamped through the column tube: 2 x M8 8.8 with crush sleeves, heads on the far flank, tapped into the seat leg; no welding" (DECLARED, Design Note 48 addendum D2 B)
- loadcell.seat_material: "steel S355J2 or C45, machined L (leg and shelf one piece)"
- loadcell.seat_leg: s [248, 272], t [30, 50], z [821.5, 911.5]
- loadcell.seat_shelf: s [272, 304], t [30, 64], z [891.5, 911.5]
- loadcell.clamp_bolt: "M8 x 80 8.8 ISO 4017, ISO 7089 200 HV washer under the head, far flank"
- loadcell.clamp_bolt_count: 2
- loadcell.clamp_bolt_s: 262 (DERIVED, 1.1)
- loadcell.clamp_bolt_z: [836.5, 896.5]
- loadcell.clamp_torque: 20 N m
- loadcell.clamp_preload: [10.0, 12.5, 15.6] kN, min / nominal / max (DERIVED, K 0.25 / 0.20 / 0.16)
- loadcell.clamp_mu: 0.20
- loadcell.sleeve: [14, 8.5, 56], OD, ID, length
- loadcell.sleeve_proud: [0.1, 0.3], faced at fitting
- loadcell.hole_near: 14.2 (cell-side wall)
- loadcell.hole_far: 9.0
- loadcell.clamp_mass: 0.152 per screw (DERIVED; sleeves 0.085, bolts and washers 0.067)
- loadcell.fixed_mass_total: 4.0 kg, three seats, carriers, spacers, fillers and the box (DERIVED; fixed, outside W)
- loadcell.slip_sf: "4.46 tension at 409.44; 3.20 static_lateral per screw; 2.13 at the S3 two-screw bound (sleeves bear on slip)" (DERIVED)
- loadcell.user_load_basis (reported only, replaces L0's single tension line): "per cell: tension 409.44 N each capture landing, 0.835 of the 50 kg option; compression 269.8 N static, 545.09 N static_lateral (1.11), 817.63 N at the S3 two-screw bound (1.67); torsion about the cell axis up to 39.4 N m; tare about 20 N" (DERIVED)
- loadcell.mount_stiffness_min: 5.49e6 N mm/rad (DERIVED, 10 x 4 E I / L_t; Design Note 48 addendum D4)

Unchanged outside loadcell.*: jackscrew.*, liftmotor.*, frame_upper.*, W 82.51 kg. The seat set is fixed.

Rows and pairs (supersedes L0 3.2 where they differ):

- New per screw: loadcell_seat_k (L-form: leg + shelf). It replaces L0's seat block.
- New per screw: loadcell_clamp_k (two sleeves, two bolts, far-side heads and washers).
- S3, member c: the clamp bolts run along t (x) through column c at s 262. They cross the section plane x = 0, so the section cuts them. Each cuts as a sleeve annulus 14 / 8.5 around the bolt core 8 at u -262, z_A 836.5 and 896.5, steel hatch.
  - The c seat lies beyond (x -30 to -64) and the far-side heads lie in front (x +30 to +36.9).
  - The Engineer either draws the two cut annuli or lists them in not_drawn with that reason.
- Contact pairs per chain:
  - loadcell_seat|frame_upper changes from welded to fastened, certifier "2 x M8 through the tube with crush sleeves, clamp 20.0 kN min, slip SF 3.20 per screw (Designer 2.L L0b)".
  - New: loadcell_clamp|loadcell_seat (fastened, tapped).
  - New: loadcell_clamp|frame_upper (fastened, far wall in the stack; sleeve through the near wall).
- S2 plan adds the seat footprint (s 248 to 304, |t| 30 to 64) and the far-side head footprint (s 254 to 270, |t| 30 to 36.9, on the opposite flank).
- S6 inset and swept rows add the same two footprints. Strut plan clearance is 86.49 or more (DERIVED).

# 3 S3 note text (Design Note 48 addendum D4)

For the S3 figure note, appended after the existing "Not drawn" list:

"Load-cell provision (Design Note 48): a user-fitted cell in the anchor path must give each anchor mount at least 5.49e6 N mm/rad about both horizontal axes (10 x 4 E I / L_t: root d 10.5, E I 1.193e8 N mm2, L_t 870). Below that the anchor is not fixed: K rises toward 1.0 and static_lateral falls to 2.85 against SF 3. The K 0.7 credit with a cell fitted rests on an estimate of 3.5e7 N mm/rad (carrier, cell torsion on an ASSUMED section, clamp; NOTE). The filler bar meets it. Fit three cells or three fillers, never a mix."

For the S3 record NOTE (not on the figure): "K 0.7 credit with cells: carrier web 6.05e7, cell torsion about 9.6e7 (two flexure plates 30 x 2.5 x 20 at 18 apart, ASSUMED section), seat clamp 7.74e8 about s and friction-locked about t; in series 3.53e7 N mm/rad, 6.4 x the requirement (DERIVED, textbook estimate). The user's cell data replaces the ASSUMED section."

Scratch tmp entry count 2 before and 2 after the run (MEASURED).

# 4 Gameplan lines to change

none
