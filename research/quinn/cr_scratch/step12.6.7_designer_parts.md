# Step 12.6.7 Designer parts look (sub-step 3, 2026-12-12)

The Designer, image-capable run. Spec re-looked: `step12.6.6a_designer_wave2.md` (DF-1, BC-1/2, SO-1/2, HS-1, TR-1/2). Evidence: `output/topend/renders/12.6.6a/*.png` (iso, under, section, section_iso per part; te_ptfe_washer; joined_*), `output/step8/renders/top_ring_*.png`, `step12.6.6a_style_engineer.md`, `step12.6.6a_style/top_ring_sharp.json`, `step12.6.6a_style/logs/top_ring.log`, `build_parts/pd_top_ring.py`, `parts_cache/topend/<part>.json` `print_orientation`. Frames: z_F as in the builders; top ring body frame x = s (radial at the piece azimuth), y = t. Tags: MEASURED (read from a file or image), DERIVED, DECLARED.

## Corrections to the brief

1. Sharp-edge counts. `top_ring_sharp.json` lists every non-tangent edge (tower 116 concave, 153 convex; bridge 51 concave, 112 convex; MEASURED). The 63 / 50 and 51 / 39 figures are what remains after the builder's `excl` (hole and nut-pocket zones within 9, cup interior) and the bed-chamfer cut-off. With `excl` replayed on the JSON the tower gives 63 concave (MEASURED, matches). The nut-pocket hex corners all sit inside the 9 mm hole zone; none count in the 63.
2. The tower's 12 open-channel edges are all on the +t side, with 3 small leftovers on -t (MEASURED). The geometry is mirror-symmetric, so the refusal comes from the coincident corner at (s 348.1, t +-36.4), not from the radius. Three things coincide there: the cup outer corner is placed on r 350, the skirt strip cut is at t 36.4 (coplanar with the cup side outer face), and the skirt r 344 face. Three r 5 blends meet inside 5 mm. TR-4 and TR-5 remove the coincidence in the sketches.
3. The bridge gussets 2 and 4 (rays from the origin at -12 / +12 deg) land on the Oi concave round. That round joins the r 344 arc to the bulge corner arc: centre about (x 358.9, y +-108.6), r 31 = closing r 25 + skirt 6 (DERIVED from `bridge_plan()`: kb = keep-out + 55, closing r 25). A ray from the origin meets that round 116 / 156 deg off the wall on the two gusset faces (MEASURED, JSON edge angles). The r 5 and r 3 blends then have to wrap a skewed cylinder and the FilletJoinA torus. Gussets 1, 3, 5, 6 and 7 meet their walls square and landed. TR-6 re-aims 2 and 4.
4. `te_ptfe_washer_on_backcap.png` shows te_spider_out above the bottom washer, with the back cap hidden (MEASURED, image). The file name does not match the content. This is a render-index item for sub-step 4 / Wave 2, not a part item.

## Verdicts

| Part | Verdict | Must-fix |
|---|---|---|
| te_drill_flange (CF-PC) | PASS | none |
| te_backcap (PLA) | PASS | none |
| te_spider_out (PLA) | PASS | none |
| te_psru_housing (CF-PC) | PASS | none |
| top tie ring, tower (x3) | FAIL | TR-4, TR-5, TR-7 |
| top tie ring, bridge (x3) | FAIL | TR-6, TR-7 |

## te_drill_flange: PASS

- DF-1 landed as specified (under, section, section_iso). 24 cells sit between 12 radial ribs and the ring rib, with rounded cell corners. The pocket floor is filleted and the rib tops at z_F -12 are broken. The skirt is scalloped between 12 screw pads with U profiles. In race-face-down print the cells open upward and need no support (record: "race face on the bed").
- Mass 1.341 kg CF-PC against the 1.34 estimate and the 1.358 target (MEASURED, style record).
- DF-2: the 12 bolt-hole fills read as circles in the iso view. No change.
- Render note R-1 (should-fix, renders, not geometry): a white radial line runs from the bore to the rim in the iso view. The same line shows on te_spider_out iso and te_psru_housing iso/under. It is the revolve seam edge drawn in the highlight colour, and a shop reader will take it for a crack. Fix in the render script: draw seam edges in the edge colour, or hide them.

## te_backcap: PASS

- BC-1 landed. The section shows the revolved 45 deg web from the wall OD (118, -132) to the skirt OD (86, -164), with both arcs at r 5. The 12 gussets are gone.
- In skirt-foot-down print the web face leans outward at 45 deg, which needs no support. The floor ring (r 81 to 110) sits on the web and the skirt tube, so no flat underside is left. The step from the skirt bore to the r 81 floor bore faces up.
- Record `print_orientation`: "skirt foot (z_F -217) on the bed, build Z = z_F + 217" (MEASURED).
- BC-2 landed. The lobe-junction fillet is deleted and the lobes run into the cone. The lobe-to-cone intersection lines are sharp (under view). They are obtuse concave edges, and they stay as they are. The skirt-foot r 1 breaks show white in the under view.
- The C2 ports sit above the web, and the hex-key path is straight (section_iso).

## te_spider_out: PASS

- SO-2 landed. The r 2.5 post roots and the r 1 post-top breaks are visible on all three posts (iso, section_iso). r 2.5 is accepted in place of r 3: the post OD at r 88 sits against the rim break at r 91.
- SO-1 landed. The record names support under the full disc underside, r 6.5 to 56 and r 66.6 to 92, with interface layers on both seats (MEASURED).

## te_psru_housing: PASS

- HS-1 landed: 1.0 x 45 at the bed OD, r 1 at the top OD, 0.5 x 45 at the bottom bore. The top bore edge is the tooth tips, which are gear geometry and get no break (style record correction 2, accepted).
- Plain band, as a gear housing should be. The six anti-rotation holes read as through holes.

## Top tie ring: FAIL

### Residual ruling: what stays sharp (no change)

| Class | Tower | Bridge | Why it stays |
|---|---|---|---|
| Gusset toe: hypotenuse foot to wall | 30 on the 6 gussets left after TR-4 (MEASURED today: 38 on 8) | 25 today, 35 after TR-6 | Obtuse notch (included angle 114 to 132 deg, from the JSON face angles 48 to 66), at most 5 long (= gusset thickness), at the toe of a triangle under the plate. Hidden in use, free in print. |
| Cup side-wall end to plate underside, s 295 | 4 (5.0 and 6.0 long) | n/a | End of a 6 wide wall, 4.3 outboard of the plate inner edge. |
| Skirt foot to cup outer face (the cup is 10 deeper than the skirt) | the step edges at z_S -30 beside the cup | n/a | Free top face in plate-down print. |
| Gusset nose creases (two FilletJoinB blends meeting at the nose, 60 deg, about 9.6 long) | yes | yes | Blend-to-blend seams under the plate. |
| Cup interior, nut pockets, hole mouths | excl | excl | Functional: head seat, nut capture. |
| Edges under 3.0 long, faces under 2.5 wide | rule | rule | TR-2 rule, as built. |

Everything else that is still sharp is fixed below.

### TR-4 (must-fix, tower): close the bump channel as a filleted box, delete the cup-outer gussets

Today the bump (s 320 to 382, t +-44) is a solid skirt block outboard of r 344. A t +-36.4 strip is cut out of it, which leaves an open channel under the bump with gussets 3 and 4 (t +-20) inside. Change it as follows, all in sketches:

1. Constant `BUMP = (320.0, 382.0, 42.4)`. Half width 44 becomes 42.4 = cup outer half width 36.4 + SKIRT_W 6. This makes the box side walls 6.0, the same as the skirt. The plate shrinks by 1.6 per side; the r 15 / r 6 plan rounds are recomputed by `tower_plan()`.
2. SkirtProfile: drop the strip cut `.cut(poly(|t| < two))`. TR-5 gives the full profile.
3. New feature **BumpBox** (PartDesign Pocket), after Skirt. Sketch on z_S = zt - 30 (skirt foot plane):
   - rectangle s 348.1 (= `so`, the cup back outer face) to s 376.0, t -36.4 to +36.4;
   - all four corners r 8 in the sketch;
   - pocket up to the plate underside (z_S = zt, length 30).
   - Left standing: side walls t 36.4 to 42.4 (6.0) and an end wall s 376.0 to 382.0 (6.0), both 30 deep, matching the skirt.
   - The near edge at s 348.1 lies inside material (cup back wall s 341.4 to 348.1 fused with the block from r 344), so no tool face coincides with an existing face.
4. New feature **BoxFloor** (PartDesign Fillet), right after BumpBox: r 5 on the closed loop where the box walls meet the plate underside (4 lines and 4 r 8 arcs, tangent-continuous), all in one fillet. Corner r 8 is larger than floor r 5, the same ratio that landed on the flange cells (r 5 corners, r 3 floor).
5. Delete Gusset3, Gusset4 (cup outer, t +-20) and their FilletJoinB. The box walls carry the bump plate on four sides. Tower gussets go from 8 to 6.
6. FilletJoinA runs after BoxFloor and excludes edges inside the box rectangle (s 348.1 to 376, |t| <= 36.4, z_S >= zt - 30).
7. FilletBreak r 1 includes the box rim at z_S zt - 30, which is the wall feet and the top in print.
8. Print: an open-top tray on the plate. Vertical walls, no overhang.
9. Material change, all DERIVED:
   - added: end wall about +13,100 mm3, corner fills about +600;
   - removed: two gussets about -7,000, bump narrowing about -2,400;
   - net about +4,300 mm3, +0.005 kg PLA per tower piece.
10. Local check (new material: the end wall s 376 to 382, |t| < 36.4, zt - 30 to zt, and the r 8 corner fills). Run probe_top_ring against towers, top guides, rails and motor envelopes at the poses where they meet. Gap at least G_MIN 10 to any moving part. Static tower contact must be face contact or clearance, with no overlap.
    - Fallback if the end wall fails: extend the pocket rectangle to s 383 (open end, U channel) and keep the r 8 back corners. BoxFloor becomes an open tangent chain ending on the end faces, which is still one fillet. The open end gets the r 1 break.

### TR-5 (must-fix, tower): round the skirt-to-cup junction in the plan

The skirt r 344 face meets the cup side outer face (t +-36.4) at a vertical concave edge 24 long (MEASURED, JSON: s 342.1, t 36.4). That corner is where FilletJoinA's chain breaks. Fix it in the SkirtProfile sketch:

```
S = closing( (P - disc(344)) U rect(s 295..348.1, |t| <= 36.4), 5 )
    - rect(s 294..341.4, |t| <= 30.4)        # cup interior stays open and sharp
```

- The skirt pad (30 deep) overlaps the cup arms (40 deep) and fuses with them.
- With TR-4, FilletJoinA on each side becomes one tangent chain: skirt r 344 face, then the r 5 plan round, then the cup side outer face, ending on the cup end face at s 295.

### TR-6 (must-fix, bridge): gussets 2 and 4 square to their wall

Replace the rays at -12 / +12 deg from the origin:

- Origin: the centre of the Oi concave round between the r 344 arc and the bulge corner arc. Take it from the Oi cylindrical face in `bridge_plan()`, not from these numbers: about (x 358.9, y -108.6) for gusset 2 and (x 358.9, y +108.6) for gusset 4.
- Direction: through the round's angular midpoint, into the plate region. About ang = +130.4 deg for gusset 2 and -130.4 deg for gusset 4 (DERIVED). Mid-arc landing point about (x 338.8, y +-85.0).
- Wall leg at d1 = 31 (the Oi round radius); `gusset()` puts the pad 1.0 into the wall at d1 - 1.
- Tip at d0 = d1 + min(40, distance to the plate edge - 6). Along this line the k10 cut-out edge is about 61 from the wall, so the tip is 40 from the wall (DERIVED).
- Height SKIRT_D - 2, thickness 5, nose 10, as the other gussets.
- Plan clearance: tip to the k10 edge about 16, so tip to the n23 envelope about 26 (DERIVED). Rerun `check_top_ring_motors.py` (TOP_RING_MOTORS_OK, n23 >= 10.000, n17 >= 17.0).
- Acceptance: gusset plane within 1 deg of the wall normal at the landing point, logged. FilletJoinB r 5 on 7 edges, with the r 3 retry kept and logged.

### TR-7 (must-fix, both): move the refused r 1 breaks to where they build

The long convex leftovers are all free outline edges that end in r 5 blends. The r 1 there is refused with BOPAlgo SelfIntersect at the vertices (MEASURED, log). The longest:
- tower: plate inner arc underside 2 x 165.8, lap-end underside 2 x 40.1, cup arm end verticals 2 x 39.0 and 2 x 34.0, skirt end verticals 2 x 24.0;
- bridge: inner arc 2 x 125.5, k10 notch underside 57.2 + 2 x 53.9 + 2 x 15.7, lap ends 2 x 49.0, outer arc past the skirt end 2 x 38.2, skirt end verticals 4 x 24.0.

1. **PlateBreak** (new PartDesign Fillet, right after Plate, both designs): r 1 on the Plate pad's underside outline edges that no later pad touches. Selection rule: the edge's midpoint is more than 0.5 outside every later pad's sketch footprint (Cup, Skirt, the gusset footprints).
   - This covers the inner r 293 arc, the lap-end edges, the bridge k10 notch and the bridge outer arc past the skirt end.
   - On a plain slab whose plan rounds are r 4 or more, this builds as one feature.
2. **Sketch r 1** on the convex free corners in the plan:
   - CupOutline at (295, +-30.4) and (295, +-36.4);
   - SkirtProfile at each skirt end (tower lap ends; bridge ends at the 0.6 gap);
   - BumpBox rim corners come from the box sketch as built.
3. **FilletBreak fallback**: where r 1 is refused on a face loop, retry that loop as a 0.8 x 45 chamfer before leaving it sharp. Log each one.

### TR-1 / TR-2 carried

Feature order per tower Body: Plate, PlateBreak, Cup, Skirt, BumpBox, BoxFloor, FilletJoinA, Gusset1..6, FilletJoinB1..6, RodHoles, LapHoles, NutPockets, BedChamfer, FilletBreak.

Bridge: Plate, PlateBreak, Skirt, FilletJoinA, Gusset1..7 (2 and 4 per TR-6), FilletJoinB1..7, LapHoles, BedChamfer, FilletBreak.

Update `TOWER_FEATS` / `BRIDGE_FEATS` and the record feature text to match: 6 tower gussets, box, PlateBreak.

### Acceptance after the rebuild (top_ring_sharp.py, per design)

- Concave: every remaining sharp edge falls in a class of the residual table, and each one is at most 6.0 long except the skirt-foot-to-cup step edges.
- Convex: no remaining sharp edge 3.0 long or longer outside `excl` and below the bed chamfer. A chamfer counts as a break.
- Box (tower): BoxFloor lands as one feature with 0 sharp edges in the box loop.
- FilletJoinA (tower): lands as one feature, with no "local groups" log line.
- Bridge: FilletJoinB for gussets 2 and 4 at r 5 or a logged r 3.
- Clearances: TOP_RING_MOTORS_OK; probe_top_ring against towers, top guides, rails and motor envelopes (neighbours only); renders `top_ring_tower_*` and `top_ring_bridge_*` (iso, under, top) rerun.

### New builder constants (PARAMS-PENDING, for merge 12)

All DECLARED by this pass:
- top_ring.bump [320.0, 382.0, 42.4]
- top_ring.box [376.0, 8.0, 5.0]: end-wall inner s, plan corner r, floor fillet r
- top_ring.cup_skirt_round 5.0
- top_ring.plate_break 1.0
- top_ring.break_chamfer_fallback 0.8
- top_ring.bridge_gusset_round_aim: rule text for TR-6, tip reach 40

## Must-fix list

1. TR-4 tower:
   - BUMP half width 42.4.
   - BumpBox pocket s 348.1 to 376.0, |t| <= 36.4, from z_S zt - 30 up to the plate, plan corners r 8.
   - BoxFloor r 5 on the loop, one feature.
   - Delete cup-outer gussets 3 and 4.
   - Local check on the new end wall; fallback is an open U to s 383.
2. TR-5 tower: SkirtProfile = closing((P - disc 344) U cup outer rect, 5) - cup interior rect. One tangent FilletJoinA chain per side.
3. TR-6 bridge: gussets 2 and 4 from the Oi concave round centre (about x 358.9, y +-108.6), aimed through its midpoint (about +-130.4 deg). Wall leg at 31, tip 40 inward, square to the wall within 1 deg. Motor check rerun.
4. TR-7 both designs:
   - PlateBreak r 1 after Plate on the untouched underside outline edges;
   - sketch r 1 on the cup-arm and skirt-end free corners;
   - FilletBreak chamfer 0.8 x 45 fallback, logged.

Should-fix R-1 (renders, sub-step 4 or the render script): draw revolve seam edges in the edge colour. Note: rename or re-shoot `te_ptfe_washer_on_backcap.png` (Corrections item 4).
