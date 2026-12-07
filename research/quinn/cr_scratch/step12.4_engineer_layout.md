## Corrections to the brief

1. The 3a stiffness rows held the column feet rigid. Under a base grillage, the R1 rectangle on its four corner bolt-downs gives foot k_rot 2.5e7 to 9.3e8 N mm/rad and ring-to-frame 0.150 N/um, 0.114 at the low band: fails 0.143 (DERIVED). End-tab pads do no better (0.139). Every candidate below stands on anchored feet (four M8 floor anchors per foot).

## R2-6 sizing

| Option | R | Stroke / capture | Verdict |
|---|---|---|---|
| (a) Manager | 285 | n/a | fails: flange 5.0 from screw |
| (a') two runs | 290 | 704.44 / 579.44 (R1 stack) | adopted at 3g, capture 500 |
| (b) stacks beside rail | 274 | 665.6 / 540.6 | ring notch at every screw |
| (c) a = 0 | 298 | n/a | fails: flange 0.0 from housing |
| (c') | 308 | 721.7 / 596.7 | +17.26 stroke for +18 R |

All DERIVED in `r2_layout.py`; full table in `r2_layout.json` `options`.

## Rails

Inboard face, s [245, 260]. Upper run z_S 1137.94 to 1839.34 (701.4); lower run 169.94 to 932.74 (762.8); six 1200 kit rails (DERIVED).

## Jack screws

The screws are inboard (DECLARED). Gaps to the rail s_min 245 (DERIVED):

| Part | s_max | Gap |
|---|---|---|
| screw | 212 | 33 |
| nut housing | 230 | 15 |
| anchor | 233 | 12 |

## Brackets (R2-8)

**Material.** CF-PC for the top, bottom and node brackets (DECLARED): E_xy 2600, E_z 1470 MPa (ASSUMED, 3b `candidates.pccf`), 1 h factor 0.9203, creep factor 0.80, HDT 114 C.

**Bottom bracket, gusseted.** The 3a crank (101.4-high box in torsion under F b) becomes a torsion box filling the free z band (DERIVED unless marked):
- Feet: two, beside the camera, |t| 35 to 59.7. Each foot is a 5 mm radial blade (DECLARED), thin in s, 32 high, under an 8 mm bolting pad with 4 x M5 through-bolts and a washer plate.
- Body: a closed box 38 (s) x 119.4 (t) with 10 mm walls (DECLARED), z 50 to 92.4 below the stabilizer mid-plane.
- Torsion box: s 125 to 232, t +-59.7, 213.3 high, from 81.2 above the carriage top (g 10 under the lift motor at top_stop) to 20 below the flange (DECLARED). Walls 12 (DECLARED); three 6 mm t-z diaphragms at s 163, 192.5, 222 are the gussets.
- Flange: 10 mm, on both HGH15CA blocks with 8 x M4.

Section properties (DERIVED): body I_t 3.917e6 mm4; torsion-box zone I_t 9.172e6; J 3.634e7 (4 A^2 t / perimeter); L 88; G_zx 490.2 MPa from E_z, since torsion shear crosses the layers (ASSUMED, conservative).

| Term, stabilizer bracket | k, N/mm | Share | Band | 3a (PETG) | Tag |
|---|---|---|---|---|---|
| J1 flange twist, two blocks | 2839.7 | 29.7 % | x0.5 to x1.5 | 2503.4 / 11.6 % | ASSUMED (3b) |
| torsion box G_zx J / L / b^2 | 3664.9 | 23.0 % | x0.5 to x2 | 640.8 / 45.4 % | ASSUMED |
| body bending in t | 4790.6 | 17.6 % | x0.8 to x1.2 | 799.3 / 36.4 % | DERIVED |
| foot blades in t | 7186.1 | 11.7 % | x0.5 to x1.5 | n/a | DERIVED |
| carriage couple | 9723.8 | 8.7 % | x0.7 to x1.3 | same | DERIVED |
| stabilizer foot, through-bolts | 12233.9 | 6.9 % | x0.5 to x1.5 | 10785.3 | ASSUMED |
| rail mounting, carriage lateral | 40000, 200000 | 2.5 % | | same | ASSUMED |
| **per bracket** | **842.1** | | 463.6 to 1269.2 | 291.0 | DERIVED |

- Torsion share 45.4 % to 23.0 % (DERIVED); band 13.0 % (x2) to 37.4 % (x0.5), where it governs again (flange 24.1 %).
- Nominal governor: the J1 flange-on-block twist (3b, ASSUMED); gussets do not touch it.
- Radial flexure: the foot blades give 633.4 N/mm, 625.0 with the body in series (3a: 114.8) (DERIVED).
- At the 1000 h modulus the bracket gives 742.9 N/mm (DERIVED).

**Top bracket.** 3a form in CF-PC, blades 5 to 4 mm (DECLARED); radial 1102.9 N/mm (3a 1150.3) (DERIVED). Terms (DERIVED from 3b ASSUMED J values): J1 flange twist 4883.2 (47.7 %), blades in t 7423.9 (31.4 %), yaw 25785.7 (9.0 %), feet 47094.4 (4.9 %). Per bracket: 2328.3 N/mm (3a: 1897.4).
- Gussets do not pay: the block interface and the thin-in-s blades govern; a rigid top bracket lifts the ring path only 0.2632 to 0.2847 (DERIVED).

| Part | Bounding box (mm) | Print orientation | Material |
|---|---|---|---|
| top_bracket_<x> | 42 x 80.4 x 119.4 | flange face on the bed, s = printer Z | CF-PC |
| bottom_bracket_<x> | 107 x 119.4 x 295.7 | flange face on the bed, s = printer Z; t-z load plane in the layers | CF-PC |
| node_bracket_acute_a/b | 60 x 86.6 x 100 | side on the bed, 60 height along Z | CF-PC |
| node_bracket_obtuse_a/b | 60 x 86.6 x 150 | side on the bed | CF-PC |

All at most 300 (asserted). The clearance check passes at all five poses with the taller box (DERIVED, log).

## Travel (R2)

TRAVEL 625.00 mm, capture 500.00 mm, limited by `carriage_c` against `anchor_c` at `capture_end` (DERIVED; gate 3g stack shift +79.44, `jackscrew.anchor_z` 1042.94 z_A).

## Base re-layout (R2-7)

R 290, 30-6060. R1 as built; STAR_PADS has end-tab pads; the rest have anchored feet. Path k at top_stop, nominal / low band. All DERIVED.

| Candidate | Foot bolts in slots (a, b, c of 8) | Foot variants | Members, cut total | Odd joints, printed brackets | Foot k_rot min, N mm/rad | Stab k | Ring k | Footprint, tip edge |
|---|---|---|---|---|---|---|---|---|
| R1 rectangle | 0, 0, 0 | 2 | 6, 3200 | 0, 0 | 2.47e7 | 0.242 / 0.171 | 0.150 / 0.114 | 644 x 608, 292 |
| STAR_PADS | 8, 8, 8 | 1 | 3, 1495.3 | 2, 4 | 2.34e7 | 0.215 / 0.158 | 0.139 / 0.107 | 818 x 743, 234 |
| ORTHO (front, 2 sides, cross) | 8, 8, 8 | 2 (a, b at 30 deg) | 4, 2024.6 | 0, 0 | 2.26e8 | 0.407 / 0.264 | 0.258 / 0.188 | 712 x 645, 235 |
| **STAR** | 8, 8, 8 | **1** | **3, 1315.3** | 2, 4 | 2.22e8 | 0.386 / 0.251 | 0.263 / 0.193 | 789 x 683, 264 |
| TRI (columns at corners) | 4, 4, 4 | 1 | 4, 2188.2 | 5, 10 | 2.90e8 | 0.389 / 0.257 | 0.253 / 0.191 | 751 x 722, 208 |

**Rule (DECLARED):** eligible if all foot bolts are in slots and both paths reach 0.143 at the low band; rank by foot variants, cut total, odd joints, k. Eligible: STAR, ORTHO. **Pick: STAR**: identical feet, fewest members, least aluminium, a straight member under the axis. ORTHO has no odd joints but two foot weldments.

**Members (STAR).** Stock fit uses kerf 3 (ASSUMED) on `stock.on_hand` (DECLARED). The cuts free one 644 and both 488s.

| Member | Cut | Ends | From stock |
|---|---|---|---|
| C, column c radial, through the node | 559.96 | square both | 644 |
| A, column a radial | 377.68 long point, 343.04 short | 30 deg mitre at C, square out | 468 |
| B, column b radial | 377.68 long point, 343.04 short | 30 deg mitre at C, square out | 468 |

C runs from 164.96 beyond the axis to r 395; A, B mitre faces span s 17.32 to 51.96 on C's sides (DERIVED).

**Column feet.** The three feet are identical (DECLARED):
- Plate: steel, 210 along x 210 across x 10, 3.462 kg (DERIVED), centred on the member at R 290.
- Bolts: 8 x M8 at +-60 and +-90 along, on the member's top slot lines at +-15. All 24 are in slots (DERIVED).
- Anchors: four M8 floor anchors through 60 spacer tubes at the plate corners (+-90 along, +-85 across).
- Corner stiffness: 1.224e4 N/mm. This is the anchor (2e4, ASSUMED, band x0.3 to x3) in series with the plate overhang (3.156e4, DERIVED).
- Grillage: 30-6060 with E 69000, I 3e5 and J 1e5 (ASSUMED), stiffened x10 under the plate (ASSUMED). Joints: 1.7e7 N mm/rad per printed node joint (DERIVED from K_BOLT 5000 N/mm, ASSUMED).
- Foot k_rot (radial / tangential): a, b 5.87e8 / 2.22e8; c 6.48e8 / 2.23e8. Low band 2.2e8 / 7.9e7 (DERIVED).

**Printed CF-PC brackets.** Four wedges, one in each acute (60 deg) and obtuse (120 deg) corner where A and B meet C (DECLARED):
- Legs: 100 along each side face, 60 tall, flush with the member top and bottom.
- Bolts: 4 x M6 roll-in T-nuts per leg in the two side slot lines (z 15, 45), at 30 and 80 from the corner.
- Body: hollow, 5 mm walls, with a mid-height web.
- Corners (DERIVED): acute at (-+30, 51.96), obtuse at (-+30, -17.32).

**Stand node.** C's top face under the drill axis. The collet stand bolts into C's two top slots (x +-15). Its D200 flange footprint (`receiver_shoulder`, Sean) also lands on the A and B tops (DECLARED). The bottom is otherwise open.

**Effect on both paths (DERIVED, worst pose top_stop):**

| Path | Rigid feet (3a basis) | STAR anchored feet | Low / high band | Frame alone, rigid brackets: rigid feet / STAR |
|---|---|---|---|---|
| ring-to-frame | 0.351 | 0.2632 | 0.193 / 0.314 | 390.1 / 284.7 N/mm |
| stabilizer-to-frame | 0.534 | 0.3863 | 0.251 / 0.515 | 925.3 / 556.5 N/mm |

Footprint 789.16 x 683.43 (R1 644 x 608); tip edge to the anchor hull 263.61 (DERIVED). Base parts clear the low solids except the receiver placeholder (Problem 3).

## Frame-path stiffness (R2)

| Path | k (N/um) | Band | Worst pose | Brackets (3), N/mm | Frame alone, N/mm | Drift at 100 N, um | Tag |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.2632 | 0.193 to 0.314 | top_stop | 3492 | 284.7 | 380 | DERIVED |
| stabilizer-to-frame | 0.3863 | 0.251 to 0.515 | top_stop | 1263 | 556.5 | 259 | DERIVED |

- Method: the R1 frame FE with the bracket lever, path factor 1.5, and the column-foot k_rot from the STAR grillage per column and plane. The low band uses the low bracket terms with the low grillage; the high band uses the high terms.
- Both paths pass 0.143 at the low band (DERIVED).
- Per-bracket need for 0.143: stabilizer 128.3, ring 191.5 N/mm (DERIVED).

## Link

Keep 3 x M8, tension only (DECLARED). The link carries the hung stabilizer weight; the printed brackets see lateral cutting load only.

## Receiver seat (item 8)

The seat plate, both seat angles and `receiver_spigot` are deleted (Design Notes 28). T12.4-10 retires.

## Column c foot (for Sean)

Column c stands on member C at R 290 on the same foot as a and b (DERIVED):
- Plate: x +-105, y -395 to -185.
- Bolts: 8 x M8 at y -200, -230, -350 and -380, on slot lines x +-15. All 8 are in slots, with no offset between the column and the bolt group (R1 basis 24.17; 40.17 at R 290 on the R1 base).
- Anchors: at x +-85, y -200 and -380.

Columns a and b use the same part. S6-13 reruns on 8 bolts at zero offset; foot_c keys NO ROLE.

## Candidate files

- `base_layout.py` (new): candidates, grillage, feet, stock, node brackets, low-solid check; `r2_layout.py` imports it and scores the paths (about 1.5 min). Both logs end in SENTINEL.
- `overlay_keys_R2.yaml`: 128 keys; `printed.*` is now CF-PC; `receiver_seat.angle_leg_side` is removed.
- `design_rows_R2.yaml`: 40 rows, including `base_member_a/b/c`, `node_bracket_*` x 4, `foot_plate_<x>` (`replace: true`) and `foot_anchor_<x>`.
- `delete:` lists 20 ids. New entries: `base_frame` (R2-7), `receiver_seat`, `receiver_seat_angle_px/nx` and `receiver_spigot` (Design Notes 28).

## Sean-owned changes

| Key | Was | Now | Effect |
|---|---|---|---|
| `frame_upper.radius` | 274 | 290 | columns out 16 |
| `frame_upper.tie_plate_r_out` | 310 | 326 | box tie ring |
| `guide.*` (type, rail_face, rail_length 701.4, rail_length_low 762.8, stroke 625, offsets 55.7 / 235, stack_clear, block count) | R1 | R2 | rail layout (3a, 3g) |
| `guide.k_frame_ring` / `k_frame_stab` | 391.45 / 534.87 | 284.70 / 556.50 | anchored-foot base |
| `guide.stiffness_ring_frame` / `_stabilizer_frame` | 0.368551 / 0.152047 | 0.263241 / 0.386308 | path k |
| `jackscrew.anchor_z`, `length`, `thread_start_z`, `anchor_bearing_z`, `placement` | R1 | +79.44, 820.56, inboard | 3g stack shift |
| `descent.arm_z` | absent | 1034.48 | arm with the stack |
| `frame.members` | 644 x 2, 488 x 2, 468 x 2 | C 559.96, A/B 377.68 x 2 | star base |
| `frame.joints` | 8 | 2 | printed node joints |
| `frame.end_x`, `support_x`, `notch` | R1 | NO ROLE | |
| `base.layout`, `member_end_r` 395, `node_member_back` 164.96, `node_bracket_leg` 100, `node_brackets`, `node_bracket_material`, `stand_node`, `footprint_tip_edge` 263.61 | absent | new | R2-7 |
| `frame_upper.foot` | a, b on end members; c bridging the notch | identical anchored feet | R2-7 |
| `frame_upper.foot_plate_x` | 90 | 210 | anchors outside the member |
| `frame_upper.foot_plate_mass` | 1.484 | 3.462 | expr |
| `frame_upper.foot_anchor_xy`, `foot_anchor_k`, `foot_krot`, `foot_bolt_slot_x` | absent | [90, 85], 12241.3, grillage, 15 | R2-7 |
| `frame_upper.foot_c_*` (8 keys) | R1 | NO ROLE | |
| `bolt_down.method`, `count` | 4 feet | 12 anchors at the column feet | R2-7 |
| `icd.footprint_x` / `_y` | 644 / 608 | 789.16 / 683.43 | R2-7 |
| `ring.ear_*`, `guide.k_ring_ear`, `k_stab_ear` | R1 | NO ROLE | ears deleted |

Also Sean-owned: the `loadcell.*` z and s keys (+79.44, +16, 3g); the s2 rows `base_plate`, `base_frame`, `base_slots`, `foot_bolt_*`, and the S2 plan; the receiver, collet, holder and stand placeholders.

## Problems

1. Two rail runs per column break T12.3-4, carriage_volume and T12.4-2 `bracket_spec`, which read one `rail_<x>` (Software Engineer, Amendment G2).
2. Column fixity now rests on the floor anchors (2e4 N/mm each, ASSUMED). The ring path low band of 0.193 assumes they hold their preload. No test is planned.
3. The receiver placeholder (z_S 48 to 176.5, r 80) enters member C and all four node brackets by 12 (z_S 48 to 60, DERIVED). Sean re-seats the receiver or stand on the base top (z_A 0). This placeholder sits outside the base and feet.
4. `loadcell_box` (x 130 to 210, y -300 to -270) loses its seat on the R1 rail. It is 25 from foot plate c, and no member lies under it (DERIVED). Sean re-seats it. This placeholder also sits outside the base and feet.
5. At its x0.5 band the torsion box governs the bottom bracket (37.4 %). The nominal governor is the 3b J1 flange twist (ASSUMED).
6. The CF-PC moduli are ASSUMED: the TDS column labels were not read, and E_z is taken as 0.565 E_xy.

## Stiffness with 3b keys

Written by `research/quinn/cr_scratch/step12.4_layout/r2_layout.py` from `3b printed_keys.yaml candidates.pccf (CF-PC, R2-8 pick)` (E_xy 2600, E_z 1470 MPa, 1 h factor 0.9203, material `Prusament PC Blend Carbon Fiber`); column feet from the STAR base grillage (`research/quinn/cr_scratch/step12.4_layout/base_layout.py`). DERIVED.

| Path | k (N/um) | Band | Worst pose | Per bracket, N/mm | Rigid feet, N/um | Drift at 100 N, um | vs 0.143 |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.2632 | 0.193 to 0.314 | top_stop | 2328 | 0.351 | 380 | pass |
| stabilizer-to-frame | 0.3863 | 0.251 to 0.515 | top_stop | 842 | 0.534 | 259 | pass |


## Requirement and acceptance

Gate 3g rulings, 2026-12-07:

| # | Ruling | By |
|---|---|---|
| 1 | R 290, tie ring r_out 326 | human |
| 2 | two rail runs per column | human |
| 3 | capture max 500; stack +79.44; travel 625.00 | human |
| 4 | material: superseded 2026-12-07 (the Engineer picks per part; CF-PC) | human |
| 5 | both paths gate on `stabilizer.stiffness_min` 0.143 | orchestrator |
| 6 | T12.4-5 is an (s, t) footprint check | orchestrator |
| 7 | tests amended for two rails per column | orchestrator |

Acceptance on the 3a2 rerun (DERIVED): capture 500.00, stroke 625.00; no pair below g_min 10; ring 0.2632, stabilizer 0.3863 N/um (low 0.193, 0.251); printed parts at most 300; 24 of 24 foot bolts in slots.
