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

| Bracket | Governing term | Share (%) | Section property | Tag |
|---|---|---|---|---|
| bottom_bracket | J1 flange twist, two blocks (torsion box next, 23.0) | 29.7 | torsion box J 3.634e7 mm4, I_t 9.172e6 mm4 | DERIVED section; J1 value ASSUMED (3b) |
| top_bracket | J1 flange twist | 47.7 | blades 4 mm in t, 7423.9 N/mm | DERIVED from 3b ASSUMED J values |
| foot_gusset | not in the path stiffness | 0 | web 130 x 100, 50 across | DECLARED |

The clearance check passes at all five poses with the taller box (DERIVED, log).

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
| node_bracket_acute_a/b | 100 x 86.6 x 60 | side on the bed, 60 height along Z | CF-PC, printed (Rerun: floor contact; 6b L4) |
| node_bracket_obtuse_a/b | 173.2 x 50 x 60 | side on the bed, 60 height along Z | CF-PC, printed (Rerun: floor contact; 6b L4) |
| foot_gusset_l/r_<x> | 130 x 50 x 100 | web face on the bed, 50 width along Z | CF-PC |

All at most 300 (asserted).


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

### Amendment: free-standing (2026-12-07)

User ruling 2026-12-07: the jig cannot bolt to the floor. The 12 floor anchors and the 60 mm spacer tubes are deleted. The text above stays as the R2-7 record; this block governs. Script: `research/quinn/cr_scratch/step12.4_layout/free_base.py` (log `free_base.log`, numbers `free_base.json`).

**Model.** The cutting load closes drill → ring → brackets → columns → feet → base → stand node → collet → core. The floor carries weight only. A 3D beam FE of the whole jig holds one point, the stand node on member C under the drill axis (6 dof). Nothing touches the floor; there is no floor term. The model has the three steel columns, the rigid top tie with the plate rotation spring, the bracket chain per column (low band from 3b), the column-foot joints and the base members as 3D beams. Path k is the worst of x and y, worst pose. The 2D frame model of R2 had no column axial or foot vertical freedom, so it cannot see base tilt; it is retired for the base.

**The R2-7 base without anchors (DERIVED):**

| Base, no floor term | Ring-to-frame, nominal, N/um |
|---|---|
| STAR, 30-6060, printed node wedges (1.7e7 N mm/rad) | 0.0084 |
| STAR, 30-6060, rigid node joints | 0.0318 |

The overturning moment of the ring load crosses the node as bending and torsion of 60-deep aluminium. Joints, gussets and knee braces do not reach it: with rigid joints the 6060 star stays at 0.032, and knee braces from the columns to the members add under 0.002 (the braces and arms meet at the node, so they carry no moment about it). The members are the limit, so they change.

**Base, free-standing (DECLARED unless marked):**
- Arms: steel SHS 60 x 60 x 5 on the R2-7 plan and cut lengths (C 559.96 through the node, A and B 377.68 mitred 30 deg). The outline is the 6060 outline, so the plan, the foot positions and the clash envelope stay.
- Node: A and B fully welded to C's side faces; a steel pad 120 x 120 x 8 (`stand_node`) welded across the three tops under the axis. The collet stand bolts to the pad (4 x M8 tapped).
- Section (DERIVED): A 1100 mm2, I 5.592e5 mm4, J 8.319e5 mm4 (Bredt). E 200000, G 77000 (ASSUMED, x0.9 at the low band).
- Feet: the column's welded 210 x 210 x 10 foot plate sits on the arm top and on two steel flat bars 210 x 75 x 10 welded to the arm sides, tops flush (`foot_flange_<x>`). 8 x M8 8.8 through plate and bars at +-60, +-90 along, on bolt lines +-67.5 across, nuts under the bars.
- Foot joint (DERIVED): flange bar cantilever to the bolt line 1.991e5 N/mm per side; rocking k 2 k d^2 = 1.814e9 N mm/rad; band x0.5.
- Printed CF-PC gussets, two per column on the tube side faces (`foot_gusset_l/r_<x>`): leg up the tube (2 x M8 through, one bolt clamps both), leg on the plate on the outer foot bolts, web between; envelope s 260 to 390, 50 across, 100 tall; web face on the bed. Not counted in k.
- Floor: the arms rest on the floor. No anchors, spacer tubes or bolt-down feet; `bolt_down.count` 0.
- Tip edge: the arm-end hull, 197.5 from the axis (DERIVED).
- Spare 30 x 30 extrusion (1 x 600, 5 x 455, DECLARED; 8020 30-3030 class, A 360 mm2, ASSUMED): as closing ties a-b-c with printed end brackets they move the ring path 0.1952 to 0.1954. Not used; no piece is cut.

**Paths, free-standing (DERIVED, no floor term):**

| Path | Nominal, N/um | Low band, N/um | Worst pose | vs 0.143 at the low band |
|---|---|---|---|---|
| ring-to-frame | 0.1952 | 0.1726 | top_stop | pass |
| stabilizer-to-frame | 0.3518 | 0.2717 | top_stop | pass |

Low band: bracket chain low (3b), steel E and G x0.9, foot joint x0.5. Rigid feet give 0.345 (ring) and 0.533 (stabilizer) on the same model. Series-equivalent frame terms for the overlay exprs: `guide.k_frame_ring` 206.76, `guide.k_frame_stab` 487.6 N/mm (DERIVED).

### Rerun: floor contact (2026-12-07)

Orchestrator ruling on sub-step 4: the welded steel SHS base is withdrawn; the base stays the R2-7 30-6060 star with printed CF-PC brackets. The free-standing amendment above held the jig at the stand node only, so the overturning couple had to cross the hub in arm bending and torsion. The jig stands on the floor: the feet react the couple as changes in floor compression. This block governs; the SHS text above is superseded. Script: `research/quinn/cr_scratch/step12.4_layout/floor_base.py` (log `floor_base.log`, numbers `floor_base.json`), patch `floor_patch.py`.

**Model (DERIVED).** Same 3D beam FE (columns, top tie, bracket chain, 30-6060 star with the printed node wedges at K_JPR, foot plates on the arm tops). Supports: under each foot, three vertical compression-only floor points under the arm bottom (s -90, 0, +90 about the column, 1e6 N/mm each, ASSUMED, x0.3 at the low band), preloaded by the jig weight; Coulomb friction mu 0.3 (ASSUMED) at each foot centre. Points leave and feet slip by active set. The stand node stays a node of member C. The side load is a pair, +F on the ring (stabilizer) body and -F at the stand node. Path k is the secant at F = 100 N from the weight-only state, worst direction (30 deg over every pose, then 5 deg over 360 at the worst pose), worst pose.

**Weight (DERIVED lower bound, no core, printed parts or fasteners).** 132.8 kg: axis 66.0 (drill 35.16, tie box 16.85, ring, stabilizer, gear, bearing, pinion motors), per column 19.7 (tube 13.82, rails, lift motor, foot plate), hub 7.7. Preload per foot 432 to 438 N.

**Paths, on the floor (DERIVED):**

| Path | Nominal, N/um | Low band, N/um | Worst pose | Full contact, linear, nominal | vs 0.143 at the low band |
|---|---|---|---|---|---|
| ring-to-frame | 0.1738 | 0.1535 | top_stop | 0.2116 | pass |
| stabilizer-to-frame | 0.2504 | 0.2092 | top_stop | 0.2684 | pass |

Low band: bracket chain low (3b), node joints x0.3, member J x0.5, floor contact x0.3. No triangulation is needed; the spare 30 x 30 extrusion (1 x 600, 5 x 455) is not used and no piece is cut.

**Uplift (DERIVED).** No foot lifts at any pose, both paths, worst direction. Least foot load 31.6 N (foot b, ring path, nominal, top_stop, load at 210 deg), against a preload of about 435 N. Under the ring load at top_stop the inner two contact points of the most-unloaded foot leave the floor and that foot slips (friction carries mu N). The secant values above include both. No ballast.

**Base (DECLARED).** R2-7 plan, members and cut lengths unchanged; four printed node wedges; foot plates 210 x 210 x 10 on the arm tops, 8 x M8 roll-in T-nuts at +-60, +-90 along in the top slot lines +-15; two printed CF-PC gussets per column (`foot_gusset_l/r_<x>`, not counted in k); stand node pad 120 x 120 x 8 bolted with M6 T-nuts across the node tops. No anchors, spacer tubes, flange bars or welds. Tip edge: hull of the outer foot contact points, (R + 90) x 0.5 = 190.0 from the axis.

## Frame-path stiffness (R2)

| Path | k (N/um) | Band | Worst pose | Brackets (3), N/mm | Frame alone, N/mm | Drift at 100 N, um | Tag |
|---|---|---|---|---|---|---|---|
| ring-to-frame | 0.1738 | 0.1535 low | top_stop | 3492 | 182.9 | 575 | DERIVED |
| stabilizer-to-frame | 0.2504 | 0.2092 low | top_stop | 1263 | 312.31 | 399 | DERIVED |

- Rerun: floor contact (2026-12-07): the 3D jig FE with the feet on the floor (compression-only, friction), load pair body / stand node, the R2-7 30-6060 star with printed node wedges; secant at 100 N. Replaces the free-standing SHS values 0.1952 and 0.3518 (low 0.1726, 0.2717).
- Free-standing (Amendment, 2026-12-07, superseded): the 3D jig FE held at the stand node, no floor term, welded steel SHS star base. Replaced the anchored-foot values 0.2632 and 0.3863 (band 0.193 to 0.314, 0.251 to 0.515). Frame alone is the series-equivalent term.
- Method (anchored R2, superseded): the R1 frame FE with the bracket lever, path factor 1.5, and the column-foot k_rot from the STAR grillage per column and plane. The low band uses the low bracket terms with the low grillage; the high band uses the high terms.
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
- Amendment: free-standing (2026-12-07): `free_base.py` runs after `r2_layout.py` and patches both files: floor-anchor keys and rows out, `bolt_down` free-standing, base arms steel SHS, `foot_plate_<x>` role `column_foot` with `bolts` keys, `foot_flange_<x>`, `foot_gusset_l/r_<x>` (printed), `stand_node`; printed node brackets removed (welded node). 43 rows.
- Rerun: floor contact (2026-12-07): `floor_base.py` then `floor_patch.py` (inputs `ovl_R2_pre_free.yaml`, `rows_R2_pre_free.yaml`, the R2-7 state) patch both files back to the 30-6060 star: SHS, weld and flange-bar keys and rows out, `node_bracket_*` x 4 back, foot bolts in the top slot lines, `base.floor_contact` and `base.uplift_check` added, guide path keys from the floor model. 44 rows. `r2_layout.py` now reads R1 solids from `out/`; `floor_base.py` points it at `out_r1/`.

## Sean-owned changes

Generated from the 12.4 overlay against params + proposed + 12.3 (one key per row; Owner names who signs the change).

| Key | Was | Now | Effect | Owner |
|---|---|---|---|---|
| `base.floor_contact` | absent | the jig stands on a loose 3/4 in plywood sheet (base.plyw... | base layout (R2-7, Amendment: free-standing; 6b T5, plywood) | Sean |
| `base.floor_pad` | absent | [210.0, 60.0, 2.0] | floor pad under each member at its foot, on the plywood (6b T5) | Sean |
| `base.plywood` | absent | [914.4, 914.4, 19.05] | plywood base sheet under the star, loose on the floor (6b user addition) | Sean |
| `base.plywood_bolt` | absent | M6 x 25 SHCS ISO 4762 8.8 from below, M6 fender washer 18... | M6 plywood bolts, counterbored flush (6b user addition) | Sean |
| `base.plywood_bolts` | absent | [[-63.79, 19.51], [-178.7, 120.49], [-243.65, 157.99], [-... | plywood bolt positions, 19 (6b user addition) | Sean |
| `base.plywood_centre` | absent | [33.78, -19.5] | plywood sheet placement (6b user addition) | Sean |
| `base.plywood_rot` | absent | 15.0 | plywood sheet placement (6b user addition) | Sean |
| `base.foot_gusset` | absent | two printed CF-PC gussets per column, one on each side fa... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.foot_gusset_height` | absent | 100.0 | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.foot_gusset_material` | absent | printed.material | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.foot_gusset_print_orientation` | absent | web face on the bed: the 100 tall leg and the 130 long le... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.foot_gusset_s` | absent | [260.0, 390.0] | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.foot_gusset_t` | absent | [30.0, 80.0] | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.footprint_tip_edge` | absent | 190.0 | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.layout` | absent | star: member C (30-6060) along column c's radial from bas... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.member_end_r` | absent | 395.0 | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.node_bracket_leg` | absent | 100.0 | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.node_bracket_material` | absent | printed.material | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.node_bracket_print_orientation` | absent | side face on the bed: the 60 member height along printer ... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.node_brackets` | absent | four printed CF-PC wedge brackets, one in each acute (60 ... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.node_member_back` | absent | 164.961524 | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.spare_extrusion` | absent | not used: the 30-6060 star on the floor meets 0.143 at th... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.stand_node` | absent | member C top face under the drill axis: steel pad base.st... | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.stand_node_size` | absent | [120.0, 120.0, 8.0] | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.stand_node_tol` | absent | 1.0 | base layout (R2-7, Amendment: free-standing) | Sean |
| `base.uplift_check` | absent | least foot load 31.6 N (foot b, ring path, top_stop, side... | base layout (R2-7, Amendment: free-standing) | Sean |
| `descent.arm_z` | absent | 1034.48 | descent arm rides with the stack (3g) | Sean |
| `frame_upper.foot` | members a, b (theta 150, 30) on foot plates frame_upper.f... | all three columns on identical feet on their base member'... | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_bolts_a` | absent | [[-165.705, 112.99], [-180.705, 87.01], [-191.686, 127.99... | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_bolts_b` | absent | [[180.705, 87.01], [165.705, 112.99], [206.686, 102.01], ... | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_bolts_c` | absent | [[-15.0, -200.0], [15.0, -200.0], [-15.0, -230.0], [15.0,... | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_c_plate_mass` | 2.245 | 2.2451 | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_krot` | absent | {'a': [586605000.0, 222300000.0], 'b': [586672000.0, 2223... | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_plate_mass` | 1.484 | 3.46185 | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.foot_plate_x` | 90 | 210.0 | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.radius` | 274 | 290.0 | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `frame_upper.tie_plate_r_out` | 310 | 326.0 | column / foot geometry (R2-6, R2-7, free-standing) | Sean |
| `guide.block_bolt_cbore` | absent | 4.5 | M4 block-bolt heads counterbored in the printed flanges (6b L5) | Sean |
| `guide.k_frame_ring` | 391.45 | 182.9 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.k_frame_stab` | 534.87 | 312.31 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.k_lift_yaw` | absent | 25785.739841 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.k_ring_ear` | 5048.22791 | 2457.6 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.k_stab_couple` | absent | 9723.784518 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.k_stab_ear` | 13886.278269 | 10882.024347 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.lift_block_count` | absent | 1 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.rail_face` | absent | inboard | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.rail_length` | 850.0 | 701.4 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.rail_length_low` | absent | 762.8 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.ring_bracket_offset` | 0.0 | 55.7 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.stab_hang_offset` | absent | 235.0 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.stack_clear` | absent | 10.0 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.stiffness_ring_frame` | 0.368551 | 0.1738 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.stiffness_stabilizer_frame` | 0.152047 | 0.2504 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.stroke` | 600.0 | 625.0 | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `guide.type` | profile rail on the side face of each frame member (jacks... | HGR15 profile rail on the inboard face of each column (R2... | rail, carriage and path stiffness (R2-1, R2-8, free-standing) | Sean |
| `jackscrew.anchor_bearing_z` | 978.5 | 1057.94 | jack screw stack (R2-5, 3g +79.44) | Sean |
| `jackscrew.anchor_z` | 963.5 | 1042.94 | jack screw stack (R2-5, 3g +79.44) | Sean |
| `jackscrew.length` | 900 | 820.56 | jack screw stack (R2-5, 3g +79.44) | Sean |
| `jackscrew.placement` | absent | inboard | jack screw stack (R2-5, 3g +79.44) | Sean |
| `jackscrew.placement_reason` | absent | inboard holds at R 290: screw s_max 212 + g 10 + printed ... | jack screw stack (R2-5, 3g +79.44) | Sean |
| `jackscrew.thread_start_z` | 998.5 | 1077.94 | jack screw stack (R2-5, 3g +79.44) | Sean |
| `ring.ear_s_out` | 291.0 | 307.0 | NO ROLE: not used by this layout (ring ears superseded, Detail 12.4 R2; 6b L3) | Sean |
| `ring.ear_theta_offset` | 11.95 | 11.309932 | NO ROLE: not used by this layout (ring ears superseded, Detail 12.4 R2; 6b L3) | Sean |

Also Sean-owned: the `loadcell.*` z and s keys (+79.44, +16, 3g); the s2 rows `base_plate`, `base_frame`, `base_slots`, `foot_bolt_*`, and the S2 plan; the receiver, collet, holder and stand placeholders.

## Problems

1. Two rail runs per column break T12.3-4, carriage_volume and T12.4-2 `bracket_spec`, which read one `rail_<x>` (Software Engineer, Amendment G2).
2. Superseded 2026-12-07: no floor anchors. Column fixity comes from the welded steel base and the bolted foot flanges (k 1.814e9 N mm/rad, DERIVED from an ASSUMED flange model, x0.5 at the low band). The base is a weldment; the arms are not stock.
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

ACCEPTED (human, 2026-12-07): ring-to-frame 0.1738 N/um, stabilizer-to-frame 0.2504 N/um, drift 575 um at the roller plane; requirement 0.143 N/um; material `Prusament PC Blend Carbon Fiber`

