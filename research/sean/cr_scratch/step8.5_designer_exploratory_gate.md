# Step 8.5 exploratory gate (The Designer, 2026-12-07)

## Corrections to the brief

1. **The pad T-nut is not an 80/20 part.** The brief calls it "a standard 8020 30-series part" with catalogue pull-out data. The part on file is `hardware.tnut_sku` (params.yaml line 396, DECLARED): "PZRT 3030 Series Roll-in Spring M6 T Nut, roll-ball elastic, 8 mm T-slot European standard, 12-pack (Amazon)". This is also the bom_purchased.md line 13 entry. The repo holds no pull-out rating for it. The 80/20 candidates in research/quinn/cr_scratch/step1_engineer_foundation.md line 81 (40-3914, 13031; 13092 is 80/20's 30-series self-aligning roll-in nut) were superseded by the PZRT ruling, and none of them has a rating on file either. The 2000 N stays ASSUMED until a value is obtained (item 3(b)).
2. **The receiver "floor hole" is the opening in an upper floor.** The plinth stacks as follows (build_parts/receiver.py `step8_stand_receiver`; probe holes d 88 at z_S 99.05 and d 80 at z_S 106.05, MEASURED):
   - flange 6, z_S 89.05 to 95.05, carrying the 4 x 6.6 holes
   - bolt cavity r 44, z_S 95.05 to 103.05
   - upper floor 6, z_S 103.05 to 109.05, with the 80 hole
   
   The M6 heads sit on the flange inside the cavity and are reached through the 80 hole. R1 draws this correctly but does not label the three layers.
3. **The collet ledge bears on 1.25 mm at the governing core.** The ratings code (build_parts/step8_ratings.py line 95) uses the smallest core a collet holds: d - 1.5, so 88.5 in the d 90 collet. The ledge runs from bore r 46.0 inward by `collet.core_seat_width`. Contact widths (DERIVED):

   | Seat width | Contact | Width |
   |---|---|---|
   | 3 | r 43.00 to 44.25 | **1.25** |
   | 5 | r 41.00 to 44.25 | **3.25** |

   The work order and the Engineer's file give the ledge only as "3 wide".

## 1 Completeness per part (LLM-PLM 7.6 Pass 1)

Basis: the renders R1 to R5 (read), the probe holes and datums in results/probes/step8_parts.json (MEASURED), and the feature code in build_parts/receiver.py and base_print.py. FreeCAD is not installed on this machine (the `freecadcmd_path()` candidates in build_parts/common.py are absent), so no STEP files were re-sliced. Where a feature is not visible in a render or a probe hole, its presence rests on the code.

| Part | Load path | Location | Holes both sides | Retention | Print orientation | Other functional features | Result |
|---|---|---|---|---|---|---|---|
| star_member_c | 30-6060 member | 559.96 cut, placed (C export fixed, Engineer 6.4 item 4) | pad T-nuts in top slots x ±15; wedge T-nuts in side slots z_S 36.05 / 66.05 | T-nuts | n/a (stock) | none needed | PASS |
| star_member_ab | 30-6060, 30 deg mitre on C's side faces | 377.68 long point | side slots for the wedges | T-nuts | n/a | none needed | PASS |
| node_wedge_acute / obtuse | 8 leg bolts as a group, SF 2.52 | flush top and bottom, holes on slot lines | 4 x 6.6 per leg on both legs (R5 section) | open top and bottom for the driver; D11 counterbore from the outside where the void has no room | key present | hollow, leg walls 8 / hypotenuse 5 / web 5 | PASS. Driver room is a production item (4.3) |
| foot_gusset | V plate, ribs, flange | Quinn envelope | 2 x 8.5 in the tube side, 2 x 8.5 in the foot flange | through-bolts with sleeves `base.foot_gusset_sleeve` | key present | l / r mirrored | PASS. W4 mate waits on the 8.6 column |
| stand_node_pad | steel 8 plate, bearing on C's top wall | dialled to the drill axis, then clamped (chain [0] 0.27) | 4 x 6.6 at `base.stand_node_bolts`, coaxial with the stand flange holes (probe, MEASURED) | 4 x M6 into T-nuts | n/a | none needed | PASS |
| stand_receiver | floor and plinth, SF 3.78 path | axis_r 0.000 (MEASURED) | 4 x 6.6 in the flange | M6 heads in the cavity; holder key slot at 37 deg; collet torque-key slot at -53 deg | flange on the bed | drain pockets 4 x 14 x 8 at 0 / 90 / 180 / 270 open cavity to outside (receiver.py lines 264 to 266; no render shows them); thread drawn as its major cylinder | PASS |
| collet (7) | ledge, then base on the floor | in the register bore, torque key | n/a | torque key at -53 deg | large end on the bed | 12 segments; slits with D8 reliefs; rim size notches; core seat ledge | PASS on features. **FAIL on rating** core_axial_n5 1.79 (FIX 1) |
| holder | cone onto the collet | key 11.56 in the 12.0 slot, gap 0.22 (MEASURED) | n/a | key | flange on the bed | flange carries the washer | PASS |
| wingnut | thread to the stand, pocket onto the washer | on the thread | n/a | press pads key + 60 / 180 / 300 (1.305 mm3 class P, intended) | skirt on the bed | wings, tommy bosses, tab, skirt, washer pocket | PASS |
| washer | PTFE between nut pocket and holder flange | r 80.04 to 83.24, inside the seat edge r 83.68 | n/a | key notch | n/a (cut sheet) | none | PASS. G11 zero float stays a production item |
| loadcell_box | 4 x 4.5 wood screws to the plywood | 25.0 from foot_plate_c in plan (MEASURED) | 4 x 4.5 in the floor at (140 / 200, -292.5 / -277.5) | screws | n/a (bought) | lamp hole D16 in the lid. **No cable entry**: the probe lists 5 holes (lamp plus 4 screws, MEASURED). The load-cell leads and the supply have no way in | **FAIL** (FIX 2) |

The carrier is arithmetic only (`carrier.length` 224, DERIVED) and needs no solid.

## 2 Renders for Sean's M2 check

All five label the view direction and the up axis in the jig frame z_S. The three things Sean must judge are covered:

- core upright: R2
- collet sense: R2 and R3
- stand bolting reach: R1

| Render | Shows what Sean judges | Misleading or unreadable |
|---|---|---|
| R1 | Reach is straight down through the 80 hole: head edge r 34.15 against r 40.0. | (a) The dashed tool path stops at z_S 240, below the rim at z_S 261.55, so it understates the reach. The head top is at z_S 101.05 (DERIVED: 95.05 + ISO 4762 M6 head 6, DECLARED), which puts it 160.5 below the rim (DERIVED). A standard 5 mm L-key long arm does not reach that far (ASSUMED, ISO 2936 class, not on file). Sean needs the tool named: a 5 mm hex driver or bit extension with at least 165 below the rim. (b) Flange, cavity and upper floor are not labelled (Correction 2). (c) The title's first characters and the right end of the head callout are clipped. |
| R2 | Core upright on the seat; collet wide at the floor and narrow at the top; holder key in the slot; collar limit line. | The callout "holder pulls down" has the wrong mechanism: the wingnut pushes the holder down through the washer and the flange, and the holder cone closes the collet. The 3 mm ledge contact cannot be seen at this scale. |
| R3 | Collet sense "large end down"; cone, bore and ledge dimensioned. | The text block overprints the plot frame and the title is cut at the right. A segment-centre section shows no slit, relief hole or 7 mm ligament, so Sean cannot judge Engineer item 6.4-5 from it. |
| R4 | Box position, lamp hole, plywood top. | The blue flanges in the plan are not labelled (gussets c). No cable entry is shown, which matches the part. |
| R5 | Wedge hole pattern on the slot lines (section view). | In the plan, A and B are drawn only as slot-wall line pairs and the hole gaps read as wall breaks. It is readable with the caption. Driver access to the bolt heads is not shown (4.3). |

None of the renders blocks the M2 check. The R1 reach number and the R2 callout must be fixed before Sean reads them (FIX 3).

## 3 The Engineer's open items

### (a) core_axial_n5 at 1.79. Pick: `collet.core_seat_width` 3 to 5

Width 5 works:

- capacity 8411.7 N, SF 4.54 at the 10 MPa working value (DERIVED, results/step8_ratings.json `with_seat_width_5`)
- it holds SF 2 for any core strength of at least 4.41 MPa (DERIVED: 2 x 1852.90 / 841.2 mm2)
- the change is one printed-part number, with no purchase and no new step

Two further reasons:

- **Bearing land.** It raises the land on the governing core from 1.25 to 3.25 (Correction 3). A 1.25 land under a square, saw-cut end (`core.top_chamfer` source: bottom end square, DECLARED) is smaller than a typical edge chip. That land is weak whatever the strength figure is.
- **Bore and floor hole stay clear.** Ledge ID at d 90 becomes 82.0 (DERIVED), still 1.0 radial over the 80 floor hole. The bore stays open and the ledge stays fully supported by the upper floor.

Side effects (DERIVED):

- The ledge ring under the 7 mm ligament grows from 7.5 to 12.5 mm2, against about 174 mm2 of base ring (7 x 24.8). The added closing stiffness is about 3 % and needs no check of its own.
- The `receiver.floor_hole_dia` source text cites "ledge ID 81.0 at d 85". The family now starts at d 90, so the production pass rewrites that text with 82.0 at d 90.

**Rejected alternative:** ask Sean for the core strength. It leaves W9 hanging on an outside answer, and the 1.25 land remains.

### (b) Pad T-nut pull-out

No catalogue value exists in the repo, and the part is not an 80/20 part (Correction 1). The Engineer must get it from outside the repo, in this order:

1. The PZRT listing or vendor data sheet. If a figure is found, mark it DECLARED and cite the listing.
2. If the listing gives none, run one pull test of a PZRT nut in a 30-6060 offcut with an M6 bolt. Record it as MEASURED.

The joint needs at least 2045 N (DERIVED, Engineer 3.6). Until one of these is done, `TNUT_PULL` stays ASSUMED and the case stays marginal at 1.96 outside W9.

### (c) Wedge leg walls 8 against the work order's 5

Accept 8. A 5 mm wall gives SF 1.58 in M6 bearing, and 8 gives 2.52 (Engineer Correction 5, DERIVED). Quinn's envelope is unchanged (W3 green), the cost is a little print time, and the wall count stays the same. The work order's "5 mm walls" line should read "leg walls 8, hypotenuse and web 5". Inform Quinn as a detail change.

The thicker leg walls do reduce driver room inside the void (4.3).

### (d) Collet / holder overlap of 17,100 mm3

The choice is sound for the exploratory pass. The volume is about what a 0.5 radial closure gives over the cone: roughly 2π x 67 x 97.5 x 0.49, less 4 % for the slits, which is about 19,000 mm3 (DERIVED, mean cone r about 67). It is a closure drawn as overlap, not a clash.

As a blanket pair exemption in the 8.6 cross-review, it would hide a real clash of the same order. Examples are the holder cone bottom on the collet base, or the holder bottoming on the floor (the gap is about 9 in R2). The 8.6 rule should declare the pair a clamp contact with three measured bounds:

1. Overlap lies only between the cone faces, within the z band of the collet cone, z_S 109.05 to 205.05.
2. Maximum overlap depth is no more than the closure 0.5 plus 0.05.
3. Holder bottom to floor gap is greater than zero at the clamped pose.

Any overlap outside those bounds is a clash. Modelling the closed collet would also work, but it adds a generator state. The bounds do the same job with less.

## 4 Findings the production pass must address, per part

### 4.1 stand_receiver
1. Model the thread as a helix, and check its fit against the wingnut.
2. Write the re-derived keys under D5 B to params (Engineer 6.4 item 7).
3. Label flange, cavity and upper floor on R1.
4. Add an M6 washer (ISO 7089) under each head on the printed flange, or give the bearing stress under the head against creep. The head bears on CF-PC.
5. Add one render, or a plan section at z_S 99, that shows the drain pockets.

### 4.2 collet
1. Set `collet.core_seat_width` to 5 (FIX 1) and update the `receiver.floor_hole_dia` source text.
2. Check the 7 mm ligament against layer count and clamp closure (Engineer 6.4 item 5).
3. Add an exterior elevation that shows the slits and relief holes.

### 4.3 node_wedge_acute / obtuse: driver room
`CB_ROOM` 12 (head 6 plus driver 6) is too short for an L-key, whose short arm is about 25 (ASSUMED). The room needed is about 6 + 25 = 31 (ASSUMED).

Room along the bolt axis from the leg wall to the far wall, plan estimate with walls 8 / 8 / 5 (DERIVED; the production pass measures it on the solid):

| Wedge | Hole from the corner | Far wall | Room |
|---|---|---|---|
| acute | 30 | the other leg, which is clamped to its member | about 28 |
| acute | 80 | hypotenuse | about 16.6 |
| obtuse | 30 | hypotenuse | about 26.6 |
| obtuse | 80 | (code already counterbores) | none |

At 16.6 the head can be placed but not driven. The fix is two rules:

- Where the far wall is the hypotenuse, set `CB_ROOM` to the tool length so the hole becomes a counterbore from the outside.
- Where the far wall is the other leg, the outside face is blocked by the member. Move the hole to at least 32 from the corner (DERIVED: s√3 - 24 ≥ 31), say 35.

Then every bolt is either driven from the outside or has key room in the void. Tabulate the room per hole.

Assembly order also matters:

- Lower-row heads are reached through the open bottom, which sits 2 above the plywood. They are driven before the plywood is fitted, which matches Design Note 55 (10).
- Heads under the pad footprint (x up to ±60) are driven before the pad goes on.

Write both into the assembly order.

### 4.4 stand_node_pad
1. Close the pad joint pull-out per 3(b).
2. State the clamp torque that holds the dialled position (friction only, 6.6 holes on M6).

### 4.5 wingnut / washer
1. Set the `nut.washer_pocket_depth` allowance to 0.1 to 0.2 for G11 zero float (Engineer 6.4 item 3).
2. Set the press-pad interference against PTFE creep (R2-18b).

### 4.6 holder
1. In the 8.6 cross-review, apply the collet pair contact rule of 3(d).

### 4.7 loadcell_box
1. Add the cable entry (FIX 2).
2. Check the lamp body depth inside the 45 internal height (DERIVED: 66.55 - 21.55) once the lamp part number is chosen.

### 4.8 foot_gusset
1. Close W4 against the 8.6 column holes.

### 4.9 star members
1. Keep the built-record to STEP re-import bbox cross-check in the production suite (Engineer 6.4 item 4).

## Verdict: FIX

1. **collet.core_seat_width 3 to 5.**
   - Basis: core_axial_n5 SF 1.79 against 2.0 (results/step8_ratings.json, DERIVED), and a 1.25 bearing land on the governing core (Correction 3).
   - Edit: in params.yaml `collet.core_seat_width` set value 5, status ASSUMED, source "Designer 8.5 gate 3(a): SF 4.54 at 10 MPa; holds SF 2 down to 4.41 MPa". Rebuild the 7 collets, re-probe, re-run step8_ratings.py. Expected: W9 core_axial_n5 green, which makes the 8.5 suite 51/52.
2. **loadcell_box has no cable entry.**
   - Basis: probe lists 5 holes, lamp plus 4 screws (MEASURED). The load-cell leads and the supply cannot enter. This is a missing functional feature, so the part fails Pass 1.
   - Edit: add NEW key `loadcell.cable_entry`, value [1, 20.5, "+x wall, centred y -285, z_S 44"], status ASSUMED. That is one M20 cable gland, clearance 20.5 (DECLARED, EN 60423 M20), sized for 3 load-cell leads plus 1 supply (ASSUMED until Sean confirms the count).
   - Put it on the x 210 wall. The x 130 wall is 25.0 from foot_plate_c (MEASURED), which is too short for a gland body plus a cable bend.
   - Cut the hole in `stand.py` loadcell_box and add a W4 one-hole entry. This adds one W10 key.
3. **Two render fixes before Sean's M2.**
   - Basis: R1 understates the tool reach, which is 160.5 below the rim (DERIVED), and does not name the tool. R2's callout gives the wrong clamp mechanism.
   - Edit in build_parts/step8_render.py:
     - R1: extend the dashed path to the rim, and annotate "5 mm hex driver, at least 165 below the rim; head top z_S 101.05". Label flange, cavity and upper floor, and unclip the title and the callout.
     - R2: replace "holder pulls down" with "wingnut drives the holder down through the washer; holder cone closes the collet".
     - R3: move the text block inside the frame.
   - Re-render R1 to R3.

Items 3(b), 3(c), 3(d) and section 4 go to the production pass and do not block Sean's M2.

## Gameplan lines to change

1. Steps table, row 8.5, status cell (line 181).

Old:
```
| 8.4 suite green; section renders | Not started |
```
New:
```
| 8.4 suite green; section renders | Exploratory pass built (research/sean/cr_scratch/step8.5_engineer_exploratory.md, 50/52); Designer gate FIX (research/sean/cr_scratch/step8.5_designer_exploratory_gate.md): collet.core_seat_width 5, load-cell box cable entry, R1/R2 render fixes; then Sean's M2 on renders R1 to R5 |
```
