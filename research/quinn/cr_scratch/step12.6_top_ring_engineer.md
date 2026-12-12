# Step 12.6 top tie ring on the tower tops (Quinn ruling 22): Engineer record

## 1. What was built

Six printed PLA segments in two designs. Every segment is valid and is one solid. Each fits the Prusa XL bed (360 x 360 x 360) with its plate top face on the bed.

| Segment | Instances | Volume mm3 | On-bed extents x, y, z | Spin on bed | Est. print | Est. PLA |
|---|---|---|---|---|---|---|
| top_ring_tower | a, b, c (towers at 150, 30, 270) | 440,270 (MEASURED) | 282.8 x 282.8 x 52.0 (MEASURED) | 165 / 15 / 135 deg (MEASURED, best spin) | 7.6 h (DERIVED) | 294 g (DERIVED) |
| top_ring_bridge | 90, 210, 330 (top-end lobes) | 387,530 (MEASURED) | 283.5 x 283.5 x 42.0 (MEASURED) | 135 / 15 / 75 deg (MEASURED, best spin) | 6.7 h (DERIVED) | 259 g (DERIVED) |

Six segments is the fewest count that fits the bed. A segment spanning 120 deg between two towers has a 539 chord at R 311 (DERIVED, 2 x 311 x sin 60), so three segments do not fit. The plan has three-fold symmetry, which rules out four or five. Each segment spans 67.13 deg (DERIVED: 60 + a 40 lap) and fits only on the bed diagonal.

Print estimates scale Quinn's printed foot saddle by solid volume. His saddle is `Foot Saddle AB.stl`: 775,137 mm3 (MEASURED). PrusaSlicer gave 13 h 24 m 13 s and 517.83 g at 0.6 nozzle, 0.2 layer, PLA, 20 % infill (MEASURED, from the metadata of `Foot Saddle AB_0.6n_0.2mm_PLA_XLIS_13h24m.bgcode`). The ratio is 1.729 h and 668 g per 1000 cm3 of solid (DERIVED). The ring segments have thinner walls than the saddle, so expect the slicer to differ by up to about 20 % either way. Slice to confirm.

Files:
- script: `build_parts/pd_top_ring.py`
- PartDesign: `parts_cache/step8/top_ring_tower.FCStd` (Bodies top_ring_tower_a/b/c) and `parts_cache/step8/top_ring_bridge.FCStd` (Bodies top_ring_bridge_90/210/330)
- part records: `parts_cache/step8/top_ring_tower.json` and `top_ring_bridge.json`, with features, instances, bbox, volume, print_placement and build_info
- STEP exports: `output/step8/top_ring_tower.step` and `top_ring_bridge.step`
- check STEP: `output/step8/top_ring_check.step` holds the six segments, towers a/b/c and top guides a/b/c, at the start pose
- check probe: `tests/probes/probe_top_ring.py`, which writes `results/probes/top_ring_check.json` (sentinel TOP_RING_CHECK_OK)
- renders: `tests/probes/render_top_ring_gui.FCMacro` (FreeCAD GUI), which writes `output/step8/renders/top_ring_*.png`

## 2. Geometry

Frames: each Body has Placement equal to the segment's centre azimuth. Body x is radial (s), y is tangential (t), and z is z_S.

### 2.1 What passes through the ring band over the stroke

These parts were read from Sean's assembly and the top-end ledger at the five poses (dz load 125, start 0, capture_end -500, park 130.16, top_stop 135.16). The plan radius is the tessellated maximum at r > 200 (MEASURED, `plan_pts` dump).

| Part | Plan radius max | Azimuth span | Through the band (z_S 1862.55 to 1926.55)? |
|---|---|---|---|
| te_motor_envelope n23 (90/210/330) | 349.0 | lobe +-6.3 deg | yes: z 1771.8 to 1864.0 at start, + up to 135.16 |
| te_motor_envelope n17 | 341.5 | lobe +-4.7 deg | yes |
| te_fastener_heads n23 (rotating) | 269.3 | at the lobes | yes |
| drill_ring | 265.0 | full | top 1891.6 at top_stop |
| te_support_box 90/210/330 | 264.5 | lobe +-8 deg | yes, top 2051.7 at top_stop |
| top_bracket, bottom_bracket | 259.9 | at the towers | below the band |
| top_guide a/b/c (fixed) | 282.6 at the cap corner (s 281, t 30) | towers | z 1902.55 to 1949.71 |
| rails (fixed) | 288 | at the towers, inboard of s 281 | top 1870.6 |

Only the n23 motor envelopes reach outboard of r 293. The inner outline is r 293 (DECLARED) except at the three lobes. There it detours round the n23 plan rectangle (|u| 28.6, radial to 347.83, MEASURED from `te_motor_envelope.json`), offset by g_min 10 (DECLARED, Sean's floor). The cap corner sits at r 282.6, so an r 293 edge gives 10.4 to the top guides (DERIVED).

### 2.2 Tower piece (top_ring_tower_a/b/c)
- Plate 12 (DECLARED) sits on the tower stop face, z_S 1902.55 to 1914.55. It covers the band r 293 to 350 (DECLARED) over tower azimuth +-33.56 deg (DERIVED: joint 30 + a 40 lap / 2 on the r 321.5 mid arc). A bump outboard of the cup runs to s 382 over |t| 44 (DECLARED). Plan rounds are r 15 concave and r 6 convex (DECLARED, drawn in the sketch).
- U cup hangs down round the 60 x 60 tower head, open inboard (where the rails and guide head are):
  - 0.4 clearance per side (DECLARED); walls 6 (DECLARED); 40 deep, z_S 1862.55 to 1902.55 (DECLARED).
  - Side walls run from s 295 to 348.10. The outer face at s 348.10 puts the cup corner on r 350 (DERIVED), so the skirt ends inside it.
  - Inside corners are left sharp, because the tower's corners seat there.
- Outer skirt 6 x 30 (DECLARED) runs under the arcs outside the cup width.
- 10 triangular gussets, 5 thick (DECLARED), each with a 6 nose at its tip:
  - 2 on the cup side walls (plane s 320, out to |t| 72, 38 tall);
  - 2 on the cup outer wall (t +-20, out to s 377 on the bump, 38 tall);
  - 4 radial on the skirt (azimuth +-15 and +-23 deg, 28 tall, up to 40 long).
- Hold-down: 2 x D9.0 at s 326, t +-15 (MEASURED, tower.rod / tower_cfg ROD_S, ROD_T), over the existing M8 tie-down rods.
  - The rods grow from 300 to 330 (DERIVED: 20 tapped + 281.5 tower + 12 plate + 1.6 washer + 6.5 nut + about 2 proud = 323.6, rounded up).
  - On the plate top: ISO 7093 M8 washer (24 OD) and nut (DECLARED).
  - The existing nut in the stop-face pocket stays as the tower lock nut.
- Lap ends at tower azimuth +-30: 2 x D6.6 per end at r 303 and 330 (DECLARED). Captive M6 hex nut pockets AF 10.2 x 5.5 (DECLARED) are cut into the underside.

### 2.3 Bridge piece (top_ring_bridge_90/210/330)
- Plate 12 at z_S 1914.55 to 1926.55 (DERIVED). It stacks on the tower-piece ends, so the joint is a full-thickness stacked lap and neither part needs a half-lap tongue printed over air.
- Plan:
  - the ring band r 293 to 350 over lobe azimuth +-33.56 deg, joined to a bulge;
  - the bulge is the n23 rectangle offset by 55 (10 g_min + 45 band, DECLARED), reaching radial 402.83;
  - the keep-out (n23 + 10) is cut out of it;
  - concave corners closed at r 25 and convex corners opened at r 4 (DECLARED, drawn in the sketch).
- Outer skirt 6 x 30 under the outer outline, to lobe azimuth +-25.84 deg. It stops 0.6 short of the tower-piece end face (DERIVED).
- 7 triangular gussets, 5 thick:
  - 5 radial (azimuth -20, -12, 0, 12, 20 deg);
  - 2 on the bulge corners (45 deg from the corner centres).
- Lap tabs: 2 x D6.6 per end at r 303 and 330, matching the tower-piece nut pockets. The joint takes 2 x M6 x 30 ISO 4762 + washer per joint (DECLARED), 12 bolts for the ring.

### 2.4 Fillets
Fillets follow Quinn's saddle: r 5 on the junctions between the plate, cup, skirt and gussets, and r 1 edge breaks elsewhere (DECLARED).
- Each design finds its edges once, on a scratch Body. The edges are settled in local groups (8 at r 5, 40 at r 1), and each group becomes one PartDesign Fillet. The three instances then replay those edge lists.
- A group is kept only if OCCT fillets it and the result stays a valid single solid. The validity test runs in the jig frame of all three instances, both transformed and located.

| Design | r 5 junction edges filleted / left sharp | r 1 edges filleted / left sharp |
|---|---|---|
| tower | 49 / 77 (MEASURED) | 30 / 130 (MEASURED) |
| bridge | 26 / 58 (MEASURED) | 0 / 126 (MEASURED) |

The edges left sharp are where OCCT refuses the fillet. Most sit at gusset tips and where three junctions meet at a corner. On the bridge, every r 1 group failed. Its edges print sharp, as the slicer leaves them; this is cosmetic.

## 3. Checks (results/probes/top_ring_check.json)

### 3.1 Clearance
Method:
- Each segment is checked against every Sean instance (271 links of `output/step8/jig_assembly.FCStd`) and every top-end instance near the ring.
- Top-end parts are joined by join_dz 1832.39, the drill ring's z min less te_join.ring_underside_zF (MEASURED). Rotating parts are taken as their revolved envelope.
- The check runs at the 5 poses, plus a sweep of every moving instance over dz -500 to 135.16 in 5 mm steps.
- A pair is read exactly when its box gap is under 50. Rotating top-end parts whose bound radius is under 283 are skipped by bound: 254 instances (DERIVED; the bound is the bbox corner radius, plus the bbox diagonal when the spin axis is not the jig axis).

| Pair | Least distance | Pose |
|---|---|---|
| bridge 90 / 210 / 330 to te_motor_envelope n23 of its lobe | 10.000 (MEASURED; designed to g_min) | load, park, top_stop; sweep minimum at dz 55 (90 deg at 330) |
| bridge to te_motor_envelope n17 | 17.0 (MEASURED) | sweep dz 5; 17.04 at start |
| tower a / b / c to top_guide of its tower | 10.403 (MEASURED) | fixed |
| tower to rail_lift / rail_stab of its tower | 16.075 (MEASURED) | fixed |
| every other Sean and top-end instance | > 17 (MEASURED) | 5 poses + sweep |

Findings under g_min 10: 0 (MEASURED). Pairs read: 357 at the poses and 116 in the sweep (MEASURED). Top-end instances checked exactly: 37 (MEASURED).

Contact by design:
- each tower piece on its own tower: distance 0, common volume 0;
- the stop-face lock nuts head_tower_<x>_2/3, in their pockets under the plate: 1.2;
- tower and bridge laps: distance 0. Common volume is 0.043 mm3 on one lap face of each tower piece and 0 on the other (MEASURED). This is the coplanar contact sliver of the stacked lap, not a part overlap.

### 3.2 Solids and bed
All six are valid single solids in the jig frame (MEASURED, probe and part records). Tower pieces are 440,270 mm3 each and bridge pieces 387,530 mm3 each (MEASURED). Every r 5 and r 1 PartDesign fillet group kept in the search pass passes isValid at all three instance azimuths, both transformed and located, and passes the BOP check. One r 1 group on the tower failed BOP self-intersection and was dropped. All fit the bed (print_placement fits: true).

Set totals (DERIVED): 6 prints, about 43 h, about 1.66 kg PLA.

Renders come from FreeCAD (`tests/probes/render_top_ring_gui.FCMacro`, GUI freecad.exe, saveImage 1600 x 1000 on white):
- `output/step8/renders/top_ring_<id>.png`: iso, underside and top views side by side, one per segment;
- `top_ring_<id>_{iso,under,top}.png`: the single views;
- `top_ring_on_towers.png`, plus `_iso`, `_under` and `_front`: the six segments with towers and top guides.

## 4. Print orientation note
- Both designs print with the plate top face on the bed (flipped), with the cup, skirt and gussets rising from it. There are no supports:
  - the cup, skirt and gussets are vertical walls;
  - the nut pockets and holes are vertical;
  - the lap faces are flat.
- Place each segment on the bed diagonal at the spin in `print_placement`; both designs fit in about 284 x 284.
- Material is PLA (Quinn 2026-12-11), using the same 0.6 nozzle, 0.2 layer, 20 % infill profile as his foot saddle.
- Assembly order:
  1. Seat the three tower pieces over the tower heads. Run the 330 rods up through them, and fit a washer and nut on top.
  2. Lay the three bridge pieces on the tower-piece ends.
  3. Fit the 12 M6 x 30 bolts down into the captive nuts.

## 5. Open items
- The old tie ring (tie_segment, at the riser tops z_S 1609.05 to 1621.05) and the tower wing tongues are still in Sean's model. Retiring them is Sean's (ruling 1).
- The two new part records sit in `parts_cache/step8`, which the 12.6.6 clash probe reads as Sean records. Their instances are not links in `jig_assembly.FCStd`, so the next probe run will write "Sean shape not found" rows for the six ring segments until they are added to the assembly.
- Tower-piece rods: 330 x M8 threaded rod, 6 pieces (DERIVED). Going to Quinn per the hardware rule (any cut or purchase).
