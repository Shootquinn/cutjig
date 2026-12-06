# Step 12.3 sub-step 2a: side-stiffness requirement, deletion effects, receiver seat (The Systems Engineer, 2026-12-06)

Script: the 12.1b model `cr_scratch/step12.1b_loads/loads.py` (`lateral_solve`, `term_values`, ST), imported unchanged and solved for k_s at z_F -840 by bisection on e_b = 1.29. Refs in the effects table are the test's `effects_set` (97 base_plate, 17 gear_guard), computed from the five specs.

## 1. Side-stiffness requirement (test jig)

Frame: the stabilizer spring k_s acts between the rollers and the ring (`stabilizer.stiffness_min` is roller-to-ring). The mesh spring and the stabilizer both ground on the ring, so ring-to-frame translation is a separate series term (see Problems 1).

| Term | Value | Tag, source |
|---|---|---|
| Side load L at the tip | 100 N | ASSUMED, Detail 2 item 3(a) (core lateral 100 N at 106.4 above the holder), applied at the tip in 12.1b |
| Gating budget, basis (b) | e_b <= 1.29 at the tip | DERIVED, R10 (U12 lead-in form) |
| r_lead | 0.50 | DERIVED, R10 |
| Fixed terms 2(e_rot_s + top translation) | 2(0.0244 + 0.0057) = 0.0603 | DERIVED: bevel axial runout 0.146 x 88.5/896.5 + band roundness 0.010 (ASSUMED); top translation 0.110 x (0.0267 + 0.025), 12.1b check corr. 4 |
| Dynamic allowance at the tip | 1.29 - 0.50 - 0.0603 = 0.730 | DERIVED |
| Lever, roller plane to tip | -840 - (-928.5) = 88.5 | DERIVED (loads.py Z_TIP) |
| Mesh lateral spring k_m | 128.6 N/mm at running torque 3.15 N m | DERIVED; 50-tooth holding model ASSUMED |
| Three-point tilt spring k_theta | 2.42e7 N mm/rad | DERIVED, 12.1b ST |
| Roller share of L at k_min | 89.3 N (mesh 10.7 N) | DERIVED |
| Allowed drift at the roller plane u_allow | 0.666 mm | DERIVED |
| **k_min = F_roller / u_allow** | **89.3 / 666 = 0.134 N/um** | DERIVED |

At k_min (DERIVED): e_b 1.290 (zero margin); basis (a) 0.770 against 0.047, reported only (R10); pinion ΔV 76.0 N against W/3 110.2 N steel and 81.9 N CF-PC, no pinion unloads (ratio 0.93 CF-PC); NEMA 23 demand 0.263 N m against the 0.556 cap. Stiffness sweep at 100 N: 0.1 N/um gives e_b 1.48 (fail); 0.2 gives 1.08; 0.5 gives 0.79; 22.5 gives 0.573.

The 22.5 N/um figure came from basis (a) <= 0.047 (loads.py `k_s_req_840`). R10 makes (b) the gate, so (a) no longer sets the requirement. Proposed `stabilizer.stiffness_min` 0.134 N/um. The hanger's stated stiffness must meet it at the low end of its error band, with roller radial, stabilizer-ring flex and ring-lobe compliance in series.

**Alternative case (the human decides).** The jig runs precast cores with no drilling and no WOB. In that case the only side load while cutting is unbalanced cutter engagement: running torque 3.15 N m (DERIVED, 12.1a H11, 0.5 pull-out margin) over the cutter radius 76.2 (tube OD/2; cutter OD ASSUMED) gives 41.3 N at the tip. On the same budget, k_min = 0.038 N/um (DERIVED), with roller share 25.6 N and u_allow 0.670 mm. The 100 N case is a core-holder assumption from Detail 2 that 12.1b moved to the tip. It stays the conservative case if iris closure or severing can happen while the drill is not seated.

## Deletion effects

Under option A (section 3): z effects are z_A; base.plate_thickness goes to 0 and the receiver reads a new `receiver_seat.thickness` 12.

| Ref | Deleted id | Loses | Proposed change | z effect |
|---|---|---|---|---|
| `s1:base_plate` `s2:base_plate` `s3:base_plate` `s4:base_plate` | base_plate | 6061 plate 12 x 644 x 608 with column notches | deleted (not_modelled, Deleted heading) | band 0 to 12 empty outside the seat |
| `s2:base_spigot_hole` | base_plate | datum B fit: spigot in Ø160.4 (chain entry 0.20) | hole moves to receiver_seat (`receiver_seat.spigot_hole_dia` 160.4); row dropped | none |
| `s2:base_key_pockets` `s2:base_pin_pocket` `s2:slot_line_c` | base_plate | datum C: two keys on the +Y rail slot line y 259, end-member stop pin (chain entry 0.32) | keys and stop move to the seat, in the plate-support slot lines x ±127; rows dropped | none |
| `s2:base_slots` | base_plate | 8 M6 plate-to-frame slots | dropped; seat 4 x M6 into support slot nuts | none |
| `s1:receiver` `s3:receiver` `s4:receiver` | base_plate | z_min base.plate_thickness | design rows, z_min receiver_seat.thickness | 0 |
| `s4:receiver_spigot` | base_plate | spigot band 0 to 12 in the plate hole | band 0 to receiver_seat.thickness in the seat hole | 0 |
| `s2:receiver_shoulder>base_plate` | base_plate | shoulder seat (Design Notes 32), 4 x M5 PCD 180 into the plate | seat on receiver_seat, class C; M5 tapped in the seat | 0 |
| `s1:foot_plate_a` `s1:foot_plate_b` `s2:foot_plate_a` `s2:foot_plate_b` `s2:foot_plate_c` `s3:foot_plate_c` `s6:foot_plate_a` `s6:foot_plate_b` `s6:foot_plate_c` | base_plate | z_min base.plate_thickness | z_min 0, on the base_frame top | -12 |
| `s1:foot_plate_a>base_plate` `s1:foot_plate_b>base_plate` `s2:foot_plate_a>base_plate` `s2:foot_plate_b>base_plate` `s2:foot_plate_c>base_plate` `s3:foot_plate_c>base_plate` | base_plate | foot plate on the plate top, through-bolted | C on base_frame: a, b on the end members; c on the -Y rail and supports, inner 70 (y -244 to -174) now unsupported over the frame opening; its 12 M8 stay on rail and support slots | -12 |
| `s1:foot_bolt_a` `s1:foot_bolt_b` `s2:foot_bolt_a` `s2:foot_bolt_b` `s2:foot_bolt_c` `s6:foot_bolt_a` `s6:foot_bolt_b` `s6:foot_bolt_c` | base_plate | grip through plate + foot plate (22) | grip 10; bolts 12 shorter | -12 |
| `s1:frame_upper_a` `s1:frame_upper_b` `s2:frame_upper_a` `s2:frame_upper_b` `s3:frame_upper_a` `s3:frame_upper_b` `s6:frame_upper_a` `s6:frame_upper_b` | base_plate | z_min plate + foot plate 22 | z_min 10; member_length 1923.5 → 1935.5; column 1965.40 → 1977.40 (tie held at 1987.40) | bottom -12, top 0 |
| `s2:frame_upper_c` `s3:frame_upper_c` `s6:frame_upper_c` | base_plate | z_min 22; column notch keys | z_min 10; notch keys unused; tube 1913.5 → 1925.5 | bottom -12, top 0 |
| `s2:loadcell_box` `s2:loadcell_box>base_plate` | base_plate | box on the plate top, 2 x M4 into the plate | on the -Y rail top (x 130 to 210 over the rail), 2 x M6 roll-in T-nuts in slot y -289; C on base_frame | -12 |
| `s1:base_frame` `s1:base_frame>base_plate` `s3:base_frame>base_plate` | base_plate | frame top = plate underside; plate-on-frame contact | frame top = datum A = seat and foot-plate underside; pairs base_frame / receiver_seat and base_frame / foot plates, C | none |
| `s1:carriage_a>base_plate` `s1:carriage_b>base_plate` `s1:drill_bevel>base_plate` `s1:iris_pinion_a>base_plate` `s1:iris_pinion_b>base_plate` `s1:motor17_a>base_plate` `s1:motor17_b>base_plate` `s1:motor23_a>base_plate` `s1:motor23_b>base_plate` `s1:nut_housing_a>base_plate` `s1:nut_housing_b>base_plate` `s1:pinion_a>base_plate` `s1:pinion_b>base_plate` `s1:ring>base_plate` `s1:ring_ear_a>base_plate` `s1:ring_ear_b>base_plate` `s1:ring_lobe_a>base_plate` `s1:ring_lobe_b>base_plate` `s1:stabilizer_ring>base_plate` `s1:support_box_a>base_plate` `s1:support_box_b>base_plate` `s3:drill_bevel>base_plate` `s3:iris_pinion_c>base_plate` `s3:motor17_c>base_plate` `s3:motor23_c>base_plate` `s3:nut_housing_c>base_plate` `s3:nut_screws_c>base_plate` `s3:pinion_c>base_plate` `s3:ring>base_plate` `s3:ring_lobe_c>base_plate` `s3:stabilizer_ring>base_plate` `s3:support_box_c>base_plate` | base_plate | S1-5b capture_end floor clearance G 10 to the plate top | pairs dropped; floor is the base_frame top or the seat top (x ±142, y ±110, top z 12); the build adds seat pairs at G 10 | gap +12 outside the seat footprint, 0 over it |
| `s1:@neighbour_groups` `s3:@neighbour_groups` | base_plate | S1-5b group member base_plate | replace with receiver_seat (sketch edit, Sean) | none |
| `s1:@notes` | base_plate | fit receiver_spigot / base_plate G 0.10 | receiver_spigot / receiver_seat G 0.10 | none |
| `s2:@s2_checks` | base_plate | S2-6 seats frame_upper_a, b on base_plate; tray band on the plate top | seats on foot plates over base_frame; tray band z 0 to 25 | -12 (tray) |
| `s3:@chains` `s6:@chains` | base_plate | receiver / base_plate face and fastened links; foot plates through the plate | receiver / receiver_seat; seat / base_frame; foot plates direct to base_frame | none |
| `s2:@part_list` `s3:@part_list` `s4:@part_list` `s3:@section_figure` | base_plate | base plate entries and section label | receiver seat entries (sketch edit, Sean) | none |
| `s4:@reported_items` | base_plate | spigot gap 0.20 in the plate hole; axial path through the plate | gap in the seat hole; path receiver → seat → supports | none |
| `s6:@reported_items` | base_plate | s6_members_stock: columns 1965.40, 5896.20 of tube | 1977.40 each, 5932.20 of tube (41.72 kg); leftover from 6000 after 3 kerfs 94.8 → 58.8 | none |
| `key:base.plate_thickness` `key:icd.floor_above_datum_a` `key:icd.stop_height` `key:icd.datum_a` `key:frame_upper.top_tie_z` `key:frame_upper.member_length_rail` | base_plate | option B only: 0; 40 → 28; 184.84 → 172.84; text; 1987.40 → 1975.40; 1935.5 → 1923.5 | option B only; with every z_A literal above the receiver floor (upper.park_z, stop.height_z, collar_top_z, jackscrew anchors) -12 | -12, stack |
| `s1:gear_guard_1` `s1:gear_guard_2` `s1:gear_guard_3` `s2:gear_guard_1` `s2:gear_guard_2` `s2:gear_guard_3` `s3:gear_guard_1` `s3:gear_guard_2` `s3:gear_guard_3` `s6:gear_guard_1` `s6:gear_guard_2` `s6:gear_guard_3` | gear_guard_1 to _3 | PC bands r 172 to 174, ring top to +120, return walls, end angles, lid, bays, three coded interlock switches on drive enable; 0.80 kg moving, in W | deleted; guard.* retired; W -7.8 N where guard.mass is counted | none |
| `s2:@part_list` `s3:@part_list` `s6:@part_list` `s3:@not_drawn` `s6:@not_drawn` | gear_guard_1 to _3 | part-list and not-drawn entries | entries dropped (sketch edit, Sean) | none |

No neighbour entry names a gear guard. The guards had one function: covering the three drill and iris mesh pinch points between the support boxes, with a drive-enable interlock. That function now has no part. Placeholder row: "mesh pinch points unguarded, no interlock; Owner: Quinn (operating rule or guard at the build); step: handoff note to Sean". hood_23c stays.

## 3. Receiver seat (R-a, for the human at the sub-step 3 gate)

The plate supports span x 82 to 142 (centre 112, width 60), so the D200 shoulder overlaps each support top by 18 at |x| 82 to 100. The spigot (r 80) clears the support inner faces by 2. The receiver carries core weight with retention, the 204 N pull-out, up to 1029.5 N uplift on 4 x M5 (Design Notes 32) and the cutter reaction torque (drive loop: receiver → base plate → frame).

| Option | Part | Heights and datums | Chain | Tests touched |
|---|---|---|---|---|
| A, seat plate | `receiver_seat`: 6061-T6, 284 x 220 x 12 at z_A 0 to 12 on both supports; Ø160.4 spigot hole; 4 x M5 tapped on PCD 180; 4 x M6 into support slot nuts; two keys in slot lines x ±127 plus one along-slot stop | every stack z held; datum A = frame top (text only); floor 40 held | 0.20 and 0.32 entries held in form, on the seat | T12.3-1 A branch: design row role receiver_seat, receiver_shoulder / receiver_seat C ok; T3D-4 unchanged |
| B, drop 12 | new member under the shoulder flush with the frame top | whole stack -12: floor_above_datum_a 28, stop 172.84, tie 1975.40, park and anchors -12; column stays 1965.40 | as A, on the new member | T12.3-1 B branch: a key: row per moved key; T3D-4 ECHO 1987.40, 2047.40, 2097.40, 2041.25, 2046.25 each -12 (amend at the gate); T3D-0/2 stack expectations move |
| C, no seat part | shoulder straight onto the two support tops at z_A 0; receiver body +12 below the floor; shoulder_z 12 → 0 | stack held; floor 40 held | datum B and C lost: the spigot floats 2 in x and is free in y. Located by indicating and clamping. The M5 on PCD 180 do not reach the slots at x ±97, so the shoulder needs OD about 210 or holes drilled in the profile | T12.3-1 with seat_id base_frame; T3D-2 receiver rows replaced; receiver (S4) redesigned |

Seat bending, A: 1029.5 N mid-span on the 164 clear span, M 42.2 N m, Z 5280 mm3, 8.0 MPa against 138 (6061-T6 Sy/2, ASSUMED) (DERIVED).

**Recommendation: A.** It holds every datum, every ICD key and both chain entries, adds one plate, and needs no test amendment. B moves S1 datums and poses for no gain. C saves a part but gives up datum B and C location.

## 4. Key block (for the sub-step 4 overlay; option A)

| Key | Value | Status, source |
|---|---|---|
| stabilizer.stiffness_min | 0.134 N/um (alt. 0.038 at 41.3 N) | DERIVED, section 1 |
| base.plate_thickness | 0 | DECLARED, Design Notes 26 (plate deleted) |
| base.slot_centres, slot_length, slot_width, key_pocket_xy, key_pocket_size, pocket_depth, pin_pocket_xy, pin_pocket_size, drain_xy, drain_hole_dia, column_notch, column_notch_x | retired, no reader | DECLARED, Design Notes 26 |
| base.spigot_hole_dia, key_width, pin_dia | move to receiver_seat.spigot_hole_dia 160.4, key_width 8.0 (slot opening), stop at x 127 along slot | DERIVED (profile.slot_opening VERIFIED) |
| receiver_seat.thickness | 12 | DECLARED (holds datum A heights) |
| receiver_seat.size | [284, 220] | DERIVED: 2 x (frame.support_x 112 + 30); shoulder_od 200 + 20 |
| receiver_seat.key_x | 127 | DERIVED: frame.support_x + profile.slot_offset |
| receiver_seat.material | 6061-T6 | ASSUMED |
| receiver.shoulder_z | expr receiver_seat.thickness = 12 | DERIVED |
| frame_upper.member_length | 1935.5 (expr unchanged, re-set) | DERIVED |
| stockmap.column_length | 1977.4 | DERIVED, Detail 12.3 |
| tray.z_min_jig, tray.z_max_jig | 0, 25; tray cutout clears the seat [290, 226] | DERIVED (tray.clear_jig 3) |
| icd.datum_a | "frame top plane (base-frame top, receiver-seat underside, z = 0); receiver floor 40 above" | DECLARED |
| icd.datum_c | "two seat keys in the plate-support slot lines x ±127, one along-slot stop" | DECLARED |
| guard.* | retired | DECLARED, Design Notes 26 |

## Problems

1. **Ring-to-frame lateral compliance draws on the same 0.730 tip allowance.** The drill and stabilizer both hang from the ring, so ring translation reaches the tip 1:1. Sean's guide rods give 1.16 to 4.62 mm at 100 N (12.1b item 7), more than the whole allowance. If half is reserved for that path (0.365), k_min rises to 0.300 N/um and the ring-to-frame path needs >= 0.274 N/um (DERIVED). The hanger requirement does not close the coaxiality budget while S2 is open. Owner Sean (S2).
2. k_min carries zero margin on e_b. The PLA Y and socket compliance are textbook estimates, so the acceptance should compare the hanger's low-band stiffness.
3. Foot plate c: 70 of its 130 width overhangs the frame opening once the plate is gone. The member c moment goes to the rail and support bolts only. Recheck at the build or by Sean.
4. Mesh guarding has no owner after the deletion (section 2 placeholder).

Word count (script, non-table lines, headings included): 734.

## R1: budget on the rail-guided paths

Model: 12.1b `lateral_solve` at z_F -840, fixed terms 0.0603, e_b <= 1.29; mesh spring k_m (128.6 N/mm) in series with ring-to-frame k_r; k_s runs roller to frame. k_r infinite reproduces 0.134 N/um, 89.3 N, 0.666 mm.

Paths (Detail 12.3 R1):
- Stabilizer-to-frame: tip → rollers → stabilizer → 300 bracket → stabilizer carriage → rail → column. Carries the roller share.
- Ring-to-frame: drill top → bevel mesh → ring → 300 bracket → lift carriage → rail → column. Carries the mesh share only.

Split of the 0.730 tip allowance. The stabilizer no longer hangs from the ring, so ring translation no longer reaches the tip 1:1 (Problems 1 superseded). Ring drift sits in series with the mesh spring and reaches the tip through the roller-plane pivot at 88.5/896.5 = 0.099; a softer ring path only moves load from the mesh to the rollers. Allocation: the whole 0.730 goes to the stabilizer-to-frame path, sized with no credit from the ring path (k_r = 0, all 100 N on the rollers). The ring-to-frame path then draws 0 of the tip allowance. The 0.300 / 0.274 half split is retired.

| Path | Requirement | Tag, basis |
|---|---|---|
| Stabilizer-to-frame | >= 0.143 N/um (100 N on rollers, 0.697 mm at the roller plane, e_b 1.290) | DERIVED, k_r = 0 bound; 100 N load ASSUMED (Detail 2) |
| Ring-to-frame | >= 0.134 N/um | DECLARED: tip-budget need is 0 (DERIVED); 0.134 holds ring drift under the mesh share (8.2 N) to 0.061 mm, 0.006 at the tip |
| Alternative, 41.3 N cutter case | stabilizer-to-frame >= 0.058 N/um | DERIVED, k_r = 0 bound |

At 0.143 stabilizer and 0.134 ring together: e_b 1.257, margin 0.033 (DERIVED).

**Single gating key.** `stabilizer.stiffness_min` = **0.143 N/um** (DERIVED), the larger of the two; T12.3-3 compares both `guide.stiffness_stabilizer_frame` and `guide.stiffness_ring_frame` against it. The ring path is then held 7 % above its own requirement.

**`hanger.residual_stiffness_min`: NO ROLE (retired).** Under R1 the ring-to-stabilizer link carries vertical load only; no lateral load passes through it, so no residual lateral stiffness is owed by it. Its expr reads a hanger stiffness that no longer exists (test plan Amendment R1 Problems 1). Source text: "NO ROLE under Detail 12.3 R1: link carries vertical load only; lateral path is stabilizer, bracket, carriage, rail, column".
