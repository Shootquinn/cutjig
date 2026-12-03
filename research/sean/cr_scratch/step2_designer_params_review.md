## Corrections to the brief

1. DV-10 foot moment 82.31 N m (three pads at a symmetric 120 deg set) does not stand. No symmetric 120 deg pad set clears the S2-5a operator sector (theta 90 +- 45, r 400): any rotation of a 120 deg set puts one pad in the sector (DERIVED). The pads sit at theta_k = jackscrew.angle[k] + 26 x guide.rail_side[k], rail side away from the sector: b 4 deg, a 176 deg, c 296 deg (DERIVED). The landing is unequal: R_b 884.84 N, R_a 947.33 N, R_c 142.2 N against 658.12 N each for the symmetric set (DERIVED, driven landing, all pads bearing, N5 1974.37 N). The governing foot moment is member a, 119.57 N m (Mx 116.07, My 28.70 N m; offset dx -30.3, dy 122.53 mm) (DERIVED). The one-pad bound is 249.2 N m (DERIVED).
2. The ruled foot joint (addendum 2 (g)) puts the 4 x M8 rows at 80 mm. At 80 mm one bolt lands 0.2 mm inside the tube wall (DERIVED). Rows at +-60 put every bolt >= 17.1 mm outside the tube (DERIVED).
3. The ruled joint names M8. The stock T-nut is M6 (hardware.tnut_thread "M6", DECLARED; PZRT 3030 roll-in, slot 8). M8 needs bought slot-8 M8 nuts.
4. DV-1 W 74.2159 kg (DERIVED) excludes the park-pin lug, gear guard, strike hood, camera and strut end fittings. With them, W is 76.0759 kg (DERIVED; added masses ASSUMED, section 3).
5. Pad set a is absent from the s1_mass_report_r14.json item list (MEASURED). The r14 total 170.77 kg (MEASURED) carries no descent pads.
6. The S2 tip_force_footprint source literal reads "s1_mass_report_r8.json" (s2 spec l.94, MEASURED); the current report is r14.

## 1. Changed and new parts

Status tags on each value. "New key" means a proposed_params.yaml leaf to add; no leaf shadows a params.yaml leaf (K2).

### 1.1 Descent pads a, b, c (R2-1 to R2-9, D5 B)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| descent.pad_count (new) | 3 | - | D5 B | DECLARED |
| descent.pad_offset_deg (new) | 26 | deg | member a geometry, mirrored by guide.rail_side | DERIVED |
| descent.pad_theta (new, expr) | jackscrew.angle[k] + descent.pad_offset_deg x guide.rail_side[k] = [4, 176, 296] (b, a, c) | deg | rule above | DERIVED |
| descent.pad_member_offset (new) | 126.22 | mm | member a centre to pad centre | DERIVED |
| descent.pad_set_mass (new) | 1.12 per set (3.36 for three) | kg | scaled from set a | ASSUMED |
| existing descent_stop / descent_stop_post / descent_arm keys | unchanged; apply per member | - | proposed_params.yaml | as filed |

Representative shape (8.4b): member b is the mirror of a about its own radial plane; c is a rotation of a. Clearances from the a set carry over: 14.43 mm to the ear and 46.62 mm to the housing (DERIVED, symmetry). In plan, the nearest pad is 42.41 mm from a strut axis (18.26 mm to the surface) (DERIVED). That minimum does not occur at the pad z, so the harness re-measures it against the swept 48.3 struts.

Loads: pad bearing is 3.29 MPa (DERIVED). The arm takes 50.0 MPa and the cleat 88.4 MPa at 1974.37 N (DERIVED, scaled from P2 R3). Pad c lifts off only if F_c falls below about 68 % of F_a and F_b (DERIVED). With mu 0.20 on c and 0.15 on a and b, R_c is about 59 N (DERIVED), so pad c still bears.

Part list:

| Part | Row type | Sheets |
|---|---|---|
| descent_stop_a/b/c, descent_stop_post_a/b/c, descent_arm_a/b/c | rows | S1, S2, S6 |

- S3: b and c are not_drawn "off_plane".
- S4: not_drawn "off_plane".

Spec rows that change:
- S1 side_xz: the rows descent_stop (l.931), descent_stop_post (l.1018) and descent_arm (l.1571) each split into _a / _b / _c. Each member is drawn if it falls in the view per the depth rule; the far-side member takes the hidden style.
- S2 plan_xy: three pad sets are added, with a K7 sector check against the S2-5a sector.
- S6 section_yz: rows l.2497–2575 split into _a / _b / _c. Each pad gets a landing chain (pad, member, foot, frame).
- S3: omit entries are added for pads b and c ("off_plane").

### 1.2 Foot joint, members a and b (addendum 2 (g))

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| frame_upper.foot_bolt (new) | M8 8.8 | - | addendum 2 (g) | DECLARED |
| frame_upper.foot_bolt_count (new) | 8 (Decision 1 A) / 4 (B) | - | section 4 | DECLARED on ruling |
| frame_upper.foot_bolt_rows (new) | [+-60, +-90] (A) / [+-60] (B) | mm about the member centre | clears the tube by >= 17.1 | DERIVED |
| frame_upper.foot_plate (new) | 210 (y) x 90 x 10, steel | mm | carries the outer row | DECLARED on ruling |
| frame_upper.foot_plate_thickness (new) | 10 | mm | as above | DECLARED on ruling |
| frame_upper.foot_plate_mass (new) | 1.48 each | kg | 210 x 90 x 10 x 7.85e-6 | DERIVED |
| hardware.tnut_m8 (new) | slot-8 M8 T-nut, bought | - | stock nut is M6 | DECLARED on ruling |
| frame_upper tube length | -10 if the plate sits under the tube | mm | plate thickness | DERIVED |

Slots sit at x +-15 about the end-member centre. Relative to the column a centre they fall at +20.3 / -9.7 mm (DERIVED, frame.end_x 232).

Slot-lip capacity per nut is 1755 N elastic and 2632 N plastic (DERIVED). Slot dimensions are VERIFIED (slot_opening 8.0, neck 2.2575, cavity 16.5). Material and nut assumptions are ASSUMED: 6105-T5 sy 241 MPa, nut length 15, lever 3.5. The M8 8.8 proof load is 21960 N (DECLARED), so the profile lip governs.

The bolt group was taken as elastic about its centroid, ignoring the heel, which gives an upper bound (DERIVED):

| Pattern | Max bolt T at 119.57 N m | SF elastic / plastic | One-pad 249.2 N m | SF elastic / plastic |
|---|---|---|---|---|
| 4 x M8, rows +-40 (ruled 80) | 1203.8 N | 1.46 / 2.19 | not computed: bolt in the tube wall | - |
| 4 x M8, rows +-60 | 962.0 N | 1.82 / 2.74 | 2004.9 N | 0.88 / 1.31 |
| 8 x M8, rows +-60 / +-90 | 462.4 N | 3.79 / 5.69 | 963.7 N | 1.82 / 2.73 |

Representative shape: the foot plate is drawn as a rectangle under the member foot, with bolt heads shown as circles in plan.

Part list: foot_plate_a, foot_plate_b and foot_bolt_a/b (one row per bolt group) appear in S1, S2 and S6.

Spec rows that change:
- S1: frame_upper_a/b z_min rises by 10, and foot_plate_a/b rows are added.
- S2: foot_plate_a/b plan rows and bolt-circle rows are added.
- S6: the member a/b feet change from `fastened` to `fastened` with a moment branch (M 119.57 N m, bolt group, slot lip).

### 1.3 Pad faces coplanar (addendum 2 (h))

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| descent.pad_coplanar_tol (new) | 0.05 | mm | addendum 2 (h) | DECLARED |
| guide.carriage_ktheta (new) | 8e4 | N m/rad | about 200 N/um radial over a 39.4 ball span | ASSUMED |
| guide.carriage_MP (new) | 0.10 | kN m | HGH15CA catalogue class | ASSUMED, to file |
| guide.carriage_C / C0 / MR / MY (new) | 11.38 kN / 16.97 kN / 0.12 kN m / 0.10 kN m | - | as above | ASSUMED, to file |

- At 0.05 mm, the tilt is 0.1606 mrad (0.0099 mm over 61.4 mm) and the carriage moment 12.85 N m, about 13 % of M_P (DERIVED).
- At 0.1 mm, the tilt is 0.321 mrad and the moment 25.7 N m (DERIVED).

Representative shape: no geometry. The value goes on the S6 shim note.

Part list: shim_pack_a/b/c are not_drawn "below drawing resolution (<= 0.5 mm)".

Spec rows: S6 adds a note row on the pad landing chain.

### 1.4 Park pin (D6 C)

All coordinates are member-a local: s radial, t tangential, with -t on the clockwise (sector-facing) face.

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| park_pin.d (new) | 16, hardened | mm | D6 C | DECLARED |
| park_pin.hole_d (new) | 16.5 | mm | running fit | DECLARED |
| park_pin.t (new) | -50 | mm | member a cw face | DERIVED |
| park_pin.z_below_ring (new) | 20 | mm | axis below the ring underside at park | DERIVED |
| park_pin.z_park (derived) | 1780.34 z_A / 1840.34 z_S | mm | ring underside 1860.34 z_S - 20 | DERIVED |
| park_pin.stroke / engagement (new) | 32 / 20 | mm | lift-and-turn spring plunger | DECLARED |
| park_pin.lug_s / lug_t (new) | 195–274 / -40 to -60 | mm | - | DERIVED |
| park_pin.lug_drop (new) | 40 below the ring underside; foot 15 thick under the ring | mm | - | DERIVED |
| park_pin.lug_screws (new) | 2 x M8 countersunk from below, tapped ring holes at s 202 / 220 | - | - | DECLARED |
| park_pin.lug_mass (new) | 0.35 | kg | - | ASSUMED |
| park_pin.block (new) | steel, s 284–304, t -30 to -65, 40 tall, welded to the member a cw face | mm | - | DERIVED |
| park_pin.knob_s (new) | 304–354 (r about 357, theta about 141) | mm | - | DERIVED |
| park_pin.switch (new) | positive-opening NC on the block. A pin collar opens it at engagement >= 15. It opens the lift enable, up and down. | - | - | DECLARED |
| park_pin.flag (new) | two-colour on the knob: green vertical = pin in, red horizontal = pin out | - | - | DECLARED |
| park_pin.fixed_mass (new) | 0.57 | kg | block, pin, plunger, switch | ASSUMED |

Placement:
- Lug corners: theta 132.9–141.7, r 199–281 (DERIVED). The lug enters the sector at r < 205 at 1.82 m z_S, and the S2-5b relief (moving part above the hand band) applies.
- Block corners: theta >= 137.11, outside the sector edge at 135 (DERIVED).

Gaps (DERIVED):

| Pair | Gap (mm) |
|---|---|
| Lug to column face (t -30) | 10.0 |
| Lug to bracket_anchor_a | 10.0 |
| Lug to block | 10.0 |
| Lug to nut housing a | 15 |
| Lug to lift motor a | 19 |

Stresses (DERIVED):

| Item | Value |
|---|---|
| Pin shear | 9.82 MPa |
| Pin bending (lever 20) | 98.2 MPa |
| Lug bearing | 6.17 MPa |
| Lug root | 14.8 MPa |

Load cases (DERIVED):
- Hold: 746.05 N.
- Drive up against the pin: 482.27 N at mu 0.15, 253.93 N at mu 0.20.
- Drive down against the pin: 1974.37 N.

Representative shape: the lug and block are drawn as rectangles, the pin as a cylinder and the knob as a cylinder with the flag shown as a bar.

Part list: park_pin_lug (moving, on the ring), park_pin_block (fixed), park_pin, park_pin_knob and park_pin_switch.
- S1 and S2: all drawn.
- S6: drawn in the chain.
- S3 and S4: not_drawn "off_plane".

Spec rows:
- S1 side_xz: park_pin_lug, park_pin_block and park_pin rows are added.
- S2 plan_xy: the same rows, plus a K7 lug-to-sector check under S2-5b.
- S6: chain rows are added: ring, lug, pin, block, member a, bracket_anchor_a, anchor a, screw a, nut a, ring.

### 1.5 Gear guard (R2-15a, D10 A)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| guard.material (new) | clear polycarbonate 2 | mm | D10 A | DECLARED |
| guard.segments (new) | 3, between the support boxes, band ends fastened to the box side plates | - | - | DECLARED |
| guard.band_r (new) | 172–174 | mm | - | DERIVED |
| guard.band_h (new) | ring top to +120 | mm | - | DERIVED |
| guard.lid (new) | r 140–174 at z_F 44–46 | mm | - | DERIVED |
| guard.bay (new) | raised bays over the mesh zones at the box azimuths: r 140–180, z_F about 98 | mm | - | DERIVED |
| guard.interlock (new) | 3 coded magnetic switches, steel angle mounts | - | - | DECLARED |
| guard.mass (new) | 0.80 | kg | - | ASSUMED |

Clearances (DERIVED):

| Pair | Gap (mm) | Note |
|---|---|---|
| Band to guide block D42 | 10.0 | |
| Band to stop sleeve D50 (r 180) | 6.0 | conflict near park, K7 g_min 10; Decision 2 |
| Band to bevel heel r 168.32 | 3.68 | moving-to-moving, the guard rides on the ring |
| Lid to iris toe | 5.59 | moving-to-moving |

The segments are removed for drill install.

Representative shape: the band is drawn as an annulus sector and the lid as a flat annulus.

Part list: gear_guard_1/2/3 and guard_switch_1/2/3 appear in S1, S2 and S6. S3 has a band section at theta 270 near stop_sleeve_c.

Spec rows: one gear_guard row is added to each of S1, S2, S3 (section) and S6.

### 1.6 NEMA 23 strike hood (R2-15c)

The hood is fitted to the theta 90 motor only (motor23_c).

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| hood.material (new) | 1.5 steel U-hood, 3 gap, rolled R5 edges, 10 foam outboard, hazard stripe | mm | - | DECLARED |
| hood.r_out (derived) | 348.33 | mm | 333.83 + 3 + 1.5 + 10 | DERIVED |
| hood.z_underside (derived) | 1883.2 z_S (was 1887.7) | mm | - | DERIVED |
| hood.mass (new) | 0.31 | kg | - | ASSUMED |

Part list:
- S2 and S6: hood_23c drawn.
- S1: not_drawn "motor at theta 90 not in the S1 view".

Spec rows: S2 adds the hood row and the strike row on motor23_c. S6 adds the hood row on motor23_c.

### 1.7 Coupling sleeves (R2-15b)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| coupling.sleeve (new) | square wrap 42 x 42 x 1 steel, 36 tall, clipped over the four M3 standoffs (standoffs to +-18.7) | mm | - | DECLARED |
| coupling.sleeve_mass (new) | 0.05 each | kg | - | ASSUMED |

The sleeve is a fixed part.

Part list: coupling_sleeve_a/b/c appear in S3 (coupling_c gap row) and S1. S2 marks them not_drawn "under the motor in plan".

### 1.8 Hoist (R2-15e)

There is no hoist eye on the jig; the shop hoist is used.

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| install.hook_height_min (new, expr) | frame top 2097.40 + rod top 960.41 + rigging 250 = 3307.8 z_S | mm | rigging ASSUMED | DERIVED |

The drill flange D336.6 cannot pass the ring bore D260, so the drill enters from above.

Part list: hoist not_drawn "shop equipment, not part of the jig".

### 1.9 Camera (R2-15f)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| camera.theta (new) | 270 | deg | - | DECLARED |
| camera.r (new) | 140–165, on the stabilizer ring underside | mm | - | DERIVED |
| camera.body (new) | about 30 x 25 x 30 | mm | - | ASSUMED |
| camera.mass (new) | 0.15 | kg | - | ASSUMED |

The camera looks down and inward at the head, 51 mm from the head r 88.9. At capture_end it sits 80 mm above the wing-nut sweep (DERIVED).

Part list: camera appears in S6 (x=0 plane) and S1. S2 marks it not_drawn "under the ring in plan".

### 1.10 Hexapod (D9 B)

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| hanger.strut_od | 48.3 | mm | D9 B | DECLARED |
| hanger.strut_wall | 4 | mm | D9 B | DECLARED |
| hanger.mass (derived) | 19.678 | kg | - | DERIVED |
| hanger stiffness | 33.13 N/um; rest of the chain needs 70.1 N/um | - | - | DERIVED |
| hanger.end_fitting_mass (new) | 0.25 | kg | welded end caps, 8 mm tabs, D12 pins k6 in reamed H7 double-shear clevises | ASSUMED |
| hanger.stand_in_owner | removed | - | D9 B | DECLARED |

The A12 gate is at 22.5. Strut-to-lift-motor clearance is about 11.35 mm (DERIVED, re-measure). The roller-carrier plan clearance of 3.11 was taken at the old strut OD; the harness re-measures it.

Spec rows:
- S2: hanger_* OD rows.
- S6: six hanger_* rows, and callout_hanger moves to the A12 gate.

### 1.11 D13 (ii) and D12 A

- liftmotor.stall_torque_up becomes 0.6 as expression liftmotor.holding_torque (DERIVED). The alternative is to retire the key.
- S3-2 cap_key (l.175) inverts: Z "equal to holding", B "0.45".
- S6 stall_torque_up row: same change.
- jackscrew.nut_mass 0.14 kg (DECLARED, D12 A); the S3 nut mass row changes.

### 1.12 R2-18 items

(a) Collet foot key at theta 37 (receiver.key_offset_deg 37, key_slot_width 12):

| Key | Value | Unit | Source | Status |
|---|---|---|---|---|
| collet.foot_key_width (new) | 11.75 | mm | holder.key_width | DERIVED |
| collet.foot_key_r (new) | 66.99–70.04 (3.05 radial) | mm | - | DERIVED |
| collet.foot_key_height (new) | 6 | mm | - | ASSUMED |

- Force: 10 N m / 0.0685 m = 146 N (DERIVED).
- Bearing about 8.0 MPa and root shear 2.1 MPa (DERIVED), giving SF about 6 on a printed polymer (ASSUMED).
- The S6 torque link (l.2726, "declared ... Step 2 bolt / key row") takes its certifier from the new S4 row.
- S4 adds a collet foot key row with a face record.

(b) Press pads:
- params.yaml already holds nut.pad_count 3 at 0/120/240 in the nut frame (VERIFIED).
- New overlay leaf nut.pad_angle [0, 120, 240], with the nut frame aligned to the receiver key (DECLARED).
- The S4 omit stays "off_plane"; the owner field on the retired omits changes to the ruling.

(c) Rear nut shoulder screw: the S3 omit convention (l.278) stays.

(d) Retired to the Engineer.

### 1.13 Mass keys for W

New keys:

| Key | Mass (kg) | Status |
|---|---|---|
| park_pin.lug_mass | 0.35 | ASSUMED |
| guard.mass | 0.80 | ASSUMED |
| hood.mass | 0.31 | ASSUMED |
| camera.mass | 0.15 | ASSUMED |
| hanger.end_fitting_mass | 0.25 | ASSUMED |

The S3 W_kg expression (l.133) adds these five terms. The S6 s6_W itemisation adds the same rows.

## 2. Operator-task rows moved

The re-derived values below feed the gameplan edits in the last section.

| Row (gameplan line) | What moves | Values |
|---|---|---|
| Lift a core (l.215) | W, pin lug, hood, struts | W 76.08 kg on the lead and on the pin (DERIVED). Lug lowest point 1820.34 z_S at the sector right edge (theta 132.9–141.7, r >= 199) (DERIVED). Hood underside 1883.2 z_S, r to 348.33 (DERIVED). Struts D48.3 (DECLARED). |
| Watch during a cut (l.222) | guard, camera | Clear guard with interlock, 1.09 to 1.27 m z_S band visible through the polycarbonate. Camera at theta 270 on the ring underside (DECLARED). |
| Load under the power-off hold (l.223) | W, hold state | W 76.08 kg (DERIVED). Pin flag readable from the stance, 334 mm horizontal at 1.84 m z_S (DERIVED). The pin switch opens the lift enable. |
| Collet beside the couplings (l.224) | sleeves | Couplings sleeved, 42 x 42 x 1, 36 tall (DECLARED). |
| Install or remove the drill (l.225) | hoist, guard | Shop hoist, hook >= 3307.8 z_S (DERIVED). Guard segments off (DECLARED). |
| new | engage or withdraw the park pin | park. Knob at 1.84 m z_S, 334 mm horizontal from the stance (0, 400) (DERIVED). Flag on the knob. Hazard: the pin shears if driven against: 1974.37 N down (DERIVED). The switch blocks the drive. |
| new | remove or refit a gear-guard segment | park, drivers locked out. Ring top 1872 to 1994 z_S overhead (DERIVED). Interlock opens on removal. |
| new | shim the pads coplanar | capture_end, drivers locked out. Pads 1073 to 1085 z_S (DERIVED). Tolerance 0.05 (DECLARED). |

## 3. W change and its effects (reported only)

W rises from 74.2159 kg (DV-1, DERIVED) to 76.0759 kg (DERIVED). That is 746.05 N in total, or 248.68 N per screw (DERIVED).

Keys moved: W_kg (S3 l.133), s6_W, kept_axial, seat_bearing (S4 l.132–133 literals), and the S2 tip_force_footprint.

Margins at mu 0.15 / 0.20 (all DERIVED):

| Quantity | Value |
|---|---|
| S3-2 static | 12.77 |
| S3-2 capture | 11.23 |
| S3-2 retract | 9.11 |
| S3-2 lateral (least) | 6.06 |
| S3-2 stall up | 7.76 |
| 3F+W (kept_axial, N5) | 1974.37 / 1746.03 N |
| 3F-W | 482.27 / 253.93 N |
| Race load | 1629.56 N; rating 0.581 x race / 997.7 = 0.949 |
| Iris inner bushing | 1097.7 N, 9.15 MPa |
| seat_bearing | about 12.5 MPa |
| Static torque | 0.3644 / 0.4476 N m |
| Capture torque | 0.4142 / 0.5088 N m (84.8 % of 0.6) |
| Rapid threshold | 0.448 N m (ruled 0.437) |
| Retract per screw | 348.68 N; torque 0.511 / 0.628 N m |
| mu limit for 300 N freed at T 0.6 | 0.188 (ruled 0.193) |
| Freed at mu 0.20 | 253.93 N |

The S1 mass report at 2.R adds:
- three pad sets, 3.36 kg;
- latch, 0.57 kg;
- sleeves, 0.15 kg;
- foot plates, 2.97 kg;
- the ring additions above.

| Pose | Mass kg | COM z_S | Tip at COM N | Tip at frame top N |
|---|---|---|---|---|
| load | 182.58 | 1195.5 | 455.3 | 259.5 |
| start | 182.58 | 1138.4 | 478.1 | 259.5 |
| capture_end | 182.58 | 867.5 | 627.4 | 259.5 |
| park | 166.98 | 1257.1 | 396.0 | 237.3 |

All values DERIVED. The r14 load case was 170.77 kg, tip 423.1 / 242.8 N (MEASURED).

S2 RPT tip_force_footprint becomes 455 / 478 / 627 / 396 N (DERIVED), with the source literal moved to the current mass report.

## 4. Decisions for Sean

1. Foot joint pattern (addendum 2 (g) rows at 80 mm put a bolt in the tube wall).
   - A (Rec.): 8 x M8, rows +-60 / +-90, foot plate 210 x 90 x 10, bought slot-8 M8 nuts. SF 3.79 elastic at 119.57 N m and 1.82 at the one-pad bound.
   - B: 4 x M8 at +-60. SF 1.82; 0.88 elastic at the one-pad bound.
   - C: 4 x M6 on the stock nuts at +-60, same slot-lip capacity. Bolt proof is lower but does not govern.
2. Gear guard band against stop sleeve c: 6.0 mm near park, against K7 g_min 10.
   - A (Rec.): accept with a K7 relief. Premise: the sleeve is fixed and the band moves on the ring at creep speed near park only.
   - B: notch the band at the sleeve, which leaves an ISO 13857 opening shortfall.
   - C: lid only, with no band.
3. Ruled numbers restated at W 76.08:
   - race rating 0.949;
   - rapid threshold 0.448 (ruled 0.437);
   - N5 1974.37 N;
   - mu limit 0.188 (ruled 0.193);
   - retract band 0.511–0.6, with the model read against 0.628.
   - Rec.: accept the restated values.
4. Landing at full current on every capture (Correction 5, D13 (ii)) loads the pads and feet to N5 each cycle.
   - A (Rec.): a step-count soft limit 1 mm above pad contact, with full-current landing kept for homing only.
   - B: land at full current every cycle as ruled.
5. Is a shop hook height of >= 3.31 m z_S available? Owner: Sean.

## Gameplan lines to change

1. Item 1, operator table, l.215.
Old:
```
| Lift a 0.75 m core (15.6 kg) into the collet under the parked ring | load | S1, S2, S6 | as before: core bottom over the collar top 219.84 z_S, core top at entry 969.84 z_S, 50.00 below the tip 1019.84; stance in the theta 90 +- 45 sector, torso at r >= 304, hands 0.5 to 1.0 m | down the holder bore from the sector, under the stabilizer ring (1098.34 to 1118.34 z_S, r 100 to 140) | stabilizer ring 98 above the hand band; hanger struts from the theta 90 node inside the sector from 1.23 to 1.86 m z_S at r 128 to 235 (face height when leaning in); ring underside 1860.34 z_S, NEMA 23 at theta 90 over the stance at 1887.7 to 1944.9 z_S (r to 333.83): head strike for operators taller than about 1.85 m; highest point 2041.25 z_S (iris pinion tip at theta 90); outer barrel r 76.2 from 1019.84 to 1819.84 z_S idle at load; W about 50 to 70 kg overhead on the self-locking lead | S1-3, S2-5, S2-5b, V10 |
```
New:
```
| Lift a 0.75 m core (15.6 kg) into the collet under the parked ring | load | S1, S2, S6 | as before: core bottom over the collar top 219.84 z_S, core top at entry 969.84 z_S, 50.00 below the tip 1019.84; stance in the theta 90 +- 45 sector, torso at r >= 304, hands 0.5 to 1.0 m | down the holder bore from the sector, under the stabilizer ring (1098.34 to 1118.34 z_S, r 100 to 140) | stabilizer ring 98 above the hand band; hanger struts D48.3 from the theta 90 node inside the sector from 1.23 to 1.86 m z_S at r 128 to 235 (face height when leaning in); ring underside 1860.34 z_S; park-pin lug at the sector right edge (theta 132.9 to 141.7, r >= 199) down to 1820.34 z_S; NEMA 23 at theta 90 over the stance in a foam-faced strike hood, underside 1883.2 z_S (r to 348.33): head strike for operators taller than about 1.85 m; highest point 2041.25 z_S (iris pinion tip at theta 90); outer barrel r 76.2 from 1019.84 to 1819.84 z_S idle at load; W 76.08 kg overhead on the self-locking lead and the park pin | S1-3, S2-5, S2-5b, V10 |
```

2. Item 2, operator table, l.222.
Old:
```
| Stand and watch during a cut | start to capture_end | S1, S2, S6 | r 400, theta 60, eye 1.6 m | the stabilizer ring hides the cutter from any standing eye: axis limit 1.09 m at start, 0.44 m at capture_end; rim 1.22 / 0.57 m (S6 r5 s6_f6) | drill bevel r 168.58 and six pinions turning (drill 30 rpm, pinions 180 rpm) at 1.09 to 1.27 m z_S at capture_end; NEMA 23 / 17 bodies ride with the ring; barrel and rollers turning at the stabilizer; gear guard and interlock (Step 2) | K7 swept case, V10; T2-a camera |
```
New:
```
| Stand and watch during a cut | start to capture_end | S1, S2, S6 | r 400, theta 60, eye 1.6 m | the stabilizer ring hides the cutter from any standing eye: axis limit 1.09 m at start, 0.44 m at capture_end; rim 1.22 / 0.57 m (S6 r5 s6_f6); cutter on the monitor from the camera at theta 270 on the stabilizer ring underside | drill bevel r 168.58 and six pinions turning (drill 30 rpm, pinions 180 rpm) at 1.09 to 1.27 m z_S at capture_end, behind a clear 2 mm polycarbonate gear guard (three segments, band r 172 to 174, coded interlock on each); NEMA 23 / 17 bodies ride with the ring; barrel and rollers turning at the stabilizer | K7 swept case, V10; T2-a camera |
```

3. Item 3, operator table, l.223.
Old:
```
| Load a core under the parked ring held by the power-off hold | load | S3 | as the load row | hold state not visible | ring assembly W 71.32 kg (50.10 without the stabilizer and hanger; S6 r5 s6_W) at 1860.34 z_S and the drill hanging to 1019.84 z_S on the self-locking lead; homing interlock and visible hold state to Step 2 | V10 |
```
New:
```
| Load a core under the parked ring held by the power-off hold | load | S3 | as the load row | hold state on the park-pin knob flag (green vertical = pin in), read from the stance at 1.84 m z_S, 334 mm horizontal | ring assembly W 76.08 kg at 1860.34 z_S and the drill hanging to 1019.84 z_S on the self-locking lead and the park pin; the pin switch (positive-opening NC, opens at engagement >= 15) opens the lift enable up and down | V10 |
```

4. Item 4, operator table, l.224.
Old:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5), 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
```
New:
```
| Change a collet beside the lift motors and couplings | load | S3 | kneel in the sector, hands at r <= 115 | couplings at screws a, b at the sector edges | couplings at 1013.5 to 1033.5 z_S (r 195.5 to 214.5) in 42 x 42 x 1 steel sleeves, 0.8 m above the hand zone: knee-height hazard gone; lift motors at chest height when standing | V10 |
```

5. Item 5, operator table, l.225.
Old:
```
| Install or remove the drill | park, drivers locked out | S6, S1 | drill 35.16 kg (26.51 CF-PC) on a hoist, lowered along the axis through the tie-ring opening D400 (flange D336.6, 31.7 a side), the ring bore D260 (cap D236) and the stabilizer bore D200 (head D177.8, 11.1 a side), with the three support boxes and the three roller carriers off; boxes slid in radially on their lobes at theta 90 / 210 / 330 between the members and dowelled, then the drill lowered onto the drill pinions and the carriers set back straight down past the hanger struts (3.11 plan clearance) on their fitted shoulder screws | flange to pinions from the sector | overhead lift of 35 kg through the frame top at 2097.40 z_S (box tie ring; hoist, Step 2 row); the bevels cannot pass the iris pinions vertically (toe r 137.72 against r 168.32), so the boxes go in after the drill; hanger top nodes on their own bolts | V10 |
```
New:
```
| Install or remove the drill | park, drivers locked out | S6, S1 | drill 35.16 kg (26.51 CF-PC) on the shop hoist (no eye on the jig; hook height >= 3307.8 z_S), lowered along the axis through the tie-ring opening D400 (flange D336.6, 31.7 a side), the ring bore D260 (cap D236) and the stabilizer bore D200 (head D177.8, 11.1 a side), with the three gear-guard segments, the three support boxes and the three roller carriers off; boxes slid in radially on their lobes at theta 90 / 210 / 330 between the members and dowelled, then the drill lowered onto the drill pinions and the carriers set back straight down past the D48.3 hanger struts (plan clearance re-measured at 2.R) on their fitted shoulder screws | flange to pinions from the sector | overhead lift of 35 kg through the frame top at 2097.40 z_S (box tie ring); the bevels cannot pass the iris pinions vertically (toe r 137.72 against r 168.32), so the boxes go in after the drill; hanger top nodes on their own bolts | V10 |
```

6. Item 6, operator table, insertion.
Insert after:
```
| Set the stabilizer rollers | park, drill unpowered, drivers locked out | S6 | stand in the sector; rollers at 1101.34 to 1115.34 z_S, r 92.2, theta 30 / 150 / 270, carriers on the ring top beside the hanger node blocks | rollers through the hanger struts | eccentric studs (±0.5) set with the tip indicated (12.1b); 30 and 150 from the sector edges, 270 from the rear | V10 |
```
New:
```
| Engage or withdraw the park pin | park | S1, S2, S6 | stand in the sector at (0, 400); knob at 1.84 m z_S, 334 mm horizontal (theta about 141, r about 357); lift and turn, stroke 32, engagement 20 | flag on the knob: green vertical = pin in, red horizontal = pin out | driving against the pin loads it to 1974.37 N down / 482.27 N up; the pin switch opens the lift enable at engagement >= 15 | V10 |
| Remove or refit a gear-guard segment | park, drivers locked out | S6, S1 | stand in the sector; ring top 1872 to 1994 z_S, overhead; segment ends on the box side plates | guard band from the sector | 2 mm polycarbonate segment 0.27 kg overhead; the coded interlock opens the drive enable when a segment is off | V10 |
| Shim the descent pads coplanar | capture_end, drivers locked out | S6 | kneel or stand at the members; pads at 1073 to 1085 z_S, theta 4 / 176 / 296 | pad faces from beside each member | pad faces coplanar to 0.05 (addendum 2 (h)); hands between pad and stop only with the drivers locked out | V10 |
```
