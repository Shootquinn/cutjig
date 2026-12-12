# Step 12.6.6a Designer Wave 2 (visual gate run, 2026-12-11)

Renders viewed: `output/topend/renders/12.6.6a/` (iso, under, section, section_iso for te_backcap, te_drill_flange, te_spider_out, te_psru_housing); `output/step8/renders/top_ring_tower_{a,b,c}*.png`, `top_ring_bridge_{90,210,330}*.png`, `top_ring_on_towers*.png`. Builders and records read: `build_parts/pd_te_backcap.py`, `pd_te_drill_flange_6a.py`, `pd_te_spider_out_6a.py`, `pd_te_psru_housing.py`, `pd_top_ring.py`; `parts_cache/topend/<part>.json`; `research/quinn/cr_scratch/step12.6_top_ring_engineer.md`.

Frames: z_F as in the builders. "Print up" means the build direction of the part's stated print orientation.

## Verdicts

| Part | Verdict | Must-fix |
|---|---|---|
| te_drill_flange | FAIL (style item open) | DF-1 lid plug pocketing |
| te_backcap | FAIL | BC-1 floor overhang in the stated print orientation |
| te_spider_out | PASS with should-fix | none |
| te_psru_housing | PASS with should-fix | none |
| top tie ring (tower, bridge) | FAIL (style item open) | TR-1 r 5 junctions, TR-2 r 1 breaks |

## te_drill_flange (CF-PC)

**DF-0 (note): the "was 1.132 kg" figure is a volume.** The record gives `volume_pre_mm3` 1,131,938.7 (MEASURED). At the record density 1.2 g/cm3 that is 1.358 kg (DERIVED). The 1.132 in the gameplan is litres. Target for DF-1: at or under 1.358 kg.

**DF-1 (must-fix): pocket the lid plug and flange web; scallop the skirt.** The plug (r 10.25 to 109, z_F -12 to 0) sits on the flange web (z_F 0 to 12), so r 10.25 to 109 is now a 24 mm solid slab (887,900 mm3, DERIVED). Print orientation is race face (z_F 12) on the bed, so pockets opening on the plug underside (z_F -12) open upward in print and need no support.

Spec (one Pocket feature from a sketch on the z_F -12 face, plus fillets):
1. Hub kept solid: r 10.25 to 32.0. The aft PTFE washer (ID 20.5, OD 60, z_F -14.2 to -12.2) seats on it with 2.0 radial margin.
2. Plug rim kept solid: r 103.0 to 109.0 (6 wall).
3. Pocket region: annulus r 32.0 to 103.0, from z_F -12.0 up to z_F +9.0 (depth 21). This leaves a 3.0 skin on the race-face side (z_F 9 to 12). The top face inside r 133 touches nothing (iris flange hub at z_F 15.91, gap 3.91).
4. Ribs left standing in the pocket, full depth:
   - 12 radial ribs, 3.0 thick, on theta 15 + 30n (in line with the 12 flange-joint screws), hub to rim.
   - 1 ring rib, r 65.0 to 68.0.
   - This makes 24 cells: 12 inner, 12 outer.
5. Fillets:
   - r 5 on the vertical cell corners (rib to hub, rib to ring, rib to rim).
   - r 3 on the pocket floor edges (skin to walls).
   - r 1 on the rib and rim top edges at z_F -12.
6. Skirt scallops (Quinn's lobed language): the skirt (r 118 to 126.5, z_F -24 to 0) stays full depth only on a pad 22 wide tangentially (+-11), centred on each of the 12 screw axes (theta 15 + 30n; the D11.5 spot face leaves 5.25 each side). Between the pads, cut the skirt up to z_F -8.0. Use a U profile with r 8 inner corners and r 5 sketch fillets where each pad meets the scallop. The continuous band from z_F -8 to 0 keeps the pilot on the cup OD. In print the U opens upward, so there is no overhang.
7. Unchanged:
   - keep region r >= 133 (teeth, race groove);
   - 12 x D6.6 flange-joint holes and D11.5 spot faces;
   - rod bore and its 0.5 bed chamfer;
   - bolt-hole fills (r 104.9 to 116.1, z_F 0 to 12; outside the pocket).

Mass estimate (DERIVED; volumes include r 3 fillet area 1.93 mm2 per metre run):

| Change | Volume | Mass at 1.2 g/cm3 |
|---|---|---|
| pocket gross, r 32 to 103 x 21 | -632,350 mm3 | |
| ribs left (12 radial + ring) | +77,730 mm3 | |
| fillets | +10,000 mm3 | |
| skirt scallops, 12 x 41.9 x 16 x 8.5 less corners | -64,000 mm3 | |
| **Result** | **about 1,114,800 mm3** | **about 1.34 kg**, against 1.358 old and 2.068 now |

Leaving out the ring rib saves another 26,300 mm3 (0.03 kg).

Interference: material is only removed, so no new contact. The local neighbour check runs on the new volume only, as a record refresh.

**DF-2 (note):** the 12 bolt-hole fills (D11.2 plugs) show as circles in the iso render. They are honest and need no change.

## te_backcap (PLA)

**BC-1 (must-fix): floor overhang in the stated print orientation.** The record prints the aft face (z_F 0) on the bed (build Z = -z_F). In that orientation the floor ring (z_F -132 to -116.5) starts at build Z 116.5 and reaches inward from the wall r 110 to the floor bore r 81. Nothing is under it, so it is a 29 mm flat ring overhang over the cup interior. Its upper face (z_F -116.5) is the housing seat, so it cannot be chamfered. Printing it as stated needs a 116-tall support ring inside a 220 bore.

Fix:
1. Print skirt foot (z_F -217) on the bed, cup opening up. The tallest dimension (217) fits the XL.
2. In that orientation the floor's outer underside (z_F -132, from the skirt OD r 86 to the wall OD r 118) faces down. Today the 12 gussets carry it (4 thick, reach r 110, 62 mm apart at r 118). Replace the 12 gussets with one revolved 45 deg web in the BackcapProfile half section:
   - triangle (86, -132), (118, -132), (86, -164), solid in the model;
   - the slicer's 20 % infill sets the printed mass (about 0.12 kg PLA, DERIVED: 311,000 mm3 solid at about 30 % effective fill);
   - r 5 concave arc at (86, -164), where the web meets the skirt OD;
   - r 5 convex arc at (118, -132), where the web meets the wall OD;
   - the old r 1 profile arc at (118, -132) goes away.
3. The 12 skirt lobes (r 7.5 at r 86) fuse through the web. The C1 screws at z_F -207.93 sit 44 below its foot.
4. The C2 ports (z_F -124, D11) are above the web top (z_F -132). The hex-key path stays straight in.
5. Then remove the features "gusset", "gusset pattern" and "gusset edge break".
6. In skirt-down print:
   - the tube-end lip (r 73.2 to 76.3 at z_F -138) is a 3.1 inward ledge, acceptable;
   - every radial hole stays horizontal, the same as today.
7. Update `print_orientation` in the record and the builder docstring to "skirt foot (z_F -217) on the bed, build Z = z_F + 217".
8. Check the web volume r 86 to 118, z_F -164 to -132 against its declared neighbours at the poses where they meet (rotating part, revolved envelope). This is a local check only.

**BC-2 (should-fix): the 2 refused lobe-junction fillet sectors.** In the under render these show as sharp edges at the lobe roots on the skirt top. With BC-1 the lobe tops end inside the 45 deg web, so the r 3 lobe-junction fillet at z_F -132 (`lobe junction fillet`) is no longer needed. Delete it. Add r 1 to the lobe foot edges at z_F -217 (the "skirt foot break" selector already does this).

**BC-3 (note): wall ribs not needed.** The wall is r 110 to 118 (8 thick), 116.5 tall, D/t 28. It carries the outer barrel in axial tension between the flange-joint row (z_F -14) and the floor. It takes no bending: the drill hangs from the ring gear only. Ribs would add print time and nothing else.

**BC-4 (note): the inside corner at (110, -116.5) stays sharp.** The housing's bottom outer edge seats there. HS-1 gives the housing a chamfer that clears it.

## te_spider_out (PLA)

**SO-1 (should-fix): the support instruction misses the inside of the spigot.** The record's print_orientation says "spigot foot (z_F -133) on the bed; support under the disc ring r 66.6 to 92". The disc underside inside the spigot (r 6.5 to 56) spans 112. The 6 internal gussets (14 radial) only reach in to r 42. Change the instruction to: "support under the full disc underside, r 6.5 to 56 and r 66.6 to 92, with support interface layers on the PTFE washer seat (rim underside r 83.5 to 92) and the barrel-top seat (r 66.675 to 69.85)". The geometry stays as it is.

**SO-2 (should-fix): sharp post roots.** The three posts are D16 x 31 at r 80. Each base meets the disc top (z_F -102.3) with a sharp edge, and each post top has no break.
- Add r 3 at each post root. r 5 is not used because the output planets mesh between the posts. Run the local check against te_planet_out at its pose before keeping it.
- Add r 1 on each post top OD edge.

**SO-3 (note):** the rim nut-pocket windows on the OD (8.2 x 4.9) read as functional and are left as they are.

## te_psru_housing (CF-PC)

Gear-part style: a plain band with no lobes is correct for a gear housing. The teeth are the ring builders' cutters (R-6A-1) and are not touched.

**HS-1 (should-fix): edge breaks on the plain band.** The profile has every corner at 0 (`fillet_wire_xy(pts, [0] * len(pts))`). Change:
- point (110, -116.5), the OD at the bed face: 1.0 x 45 chamfer. This relieves elephant foot and clears the cup's sharp inside corner (BC-4).
- point (110, -40.2), the OD at the top: r 1.
- points (103, -116.5) and (90, -40.2), the bore edges at the two ends: 0.5 x 45. These are outside the tooth bands, so the gear-rule band volumes do not change.

**HS-2 (note): ledges in print.**
- The bottom face of the mid-band thickening (z_F -71.0, r 97 to 103) is a 6 mm flat ledge in bottom-down print.
- The tooth bands start with 5 to 5.5 mm tooth ledges at z_F -88.3 and -56.2.
- A 45 deg bevel under either would enter the output-planet install path (planet reach r 101.16) or the anti-rotation thread core (z_F -67.96 at r 98). Leave both and print with a 100 % fan on those layers.

Topologist face sign for the housing: not part of this Designer file.

## Top tie ring (PLA; tower x 3, bridge x 3)

Visual: the plan outlines carry the lobed language (r 15 / r 6 tower, r 25 / r 4 bridge). The bridge bulge round the n23 keep-out reads well. What remains is the 3D finish.

**TR-1 (must-fix): r 5 junctions (77 sharp on the tower, 58 on the bridge).** Most refusals sit at gusset tips and at corners where three junctions meet. Change the order and the gusset nose. Fillet groups are chosen by feature, not by the greedy 8-edge locality.

Order per Body:
1. Plate, Cup, Skirt.
2. FilletJoin A, r 5, all in **one** PartDesign Fillet, before any gusset exists:
   - plate underside to skirt inner face (the full arc, both designs);
   - plate underside to cup outer faces: back wall at s 348.10 and the two side-wall outer faces (tower);
   - the vertical concave edges where the skirt meets the cup side walls (tower);
   - at each of these corners the vertical edge and the two horizontal edges go in the same call, so OCCT builds the corner as one blend.
3. Gussets padded after FilletJoin A. The pad already runs 0.5 into the plate and 1.0 into the wall, so it fuses over the blend.
   - Raise the gusset nose from 6 to 10 (`gusset(..., nose=10.0)`), so a r 5 blend ending at the tip has a vertical face (10 > 5 + 1 + margin) to end on.
4. FilletJoin B, r 5, one PartDesign Fillet **per gusset**: the 4 edges where the gusset's two side faces meet the plate underside and the wall. 10 features on the tower, 7 on the bridge.
   - If one refuses, retry that gusset at r 3. Log it; do not drop it.
5. Left sharp on purpose:
   - the inside of the U cup (the tower head's corners seat there);
   - the nut pockets and lap holes (the current `excl`).

**TR-2 (must-fix): r 1 edge breaks (130 sharp on the tower, all 126 on the bridge).** Assign by face:
- r 1:
  - skirt foot edges (inner and outer, the top in print);
  - cup wall free edges (foot and ends);
  - gusset hypotenuse edges and nose edges;
  - plate outline edges on the underside (z_S plate bottom);
  - lap-end vertical edges.
- 0.6 x 45 chamfer in place of r 1: the plate top-face outline edges. That face is on the bed, so the chamfer relieves elephant foot and needs no support.
- None: hole and nut-pocket mouths. These are already in `excl`.
- Groups: one PartDesign Fillet per face loop, not 40-edge groups.
- Leave out edges shorter than 3.0. Leave out edges that bound a face narrower than 2.5, such as the 0.6 skirt-end gap face on the bridge. That gap face is the likely cause of the all-groups failure on the bridge.

**TR-3 (note):** each segment prints plate down with no support (vertical walls, flat laps), and the stacked lap is a full-thickness joint. No change.

## Must-fix list
1. DF-1 te_drill_flange: pocket r 32 to 103, z_F -12 to +9 (3.0 race-face skin). Ribs: 12 radial 3.0 thick on theta 15 + 30n, ring rib r 65 to 68. Hub r 10.25 to 32 and rim r 103 to 109 stay solid. Skirt scalloped to z_F -8 between 22-wide screw pads. About 1.34 kg (DERIVED) against 1.358 old (1.132 was litres).
2. BC-1 te_backcap: print skirt foot down. Replace the 12 gussets by a revolved 45 deg web (86, -132), (118, -132), (86, -164) with r 5 arcs. Delete the lobe-junction fillet. Local neighbour check on the web.
3. TR-1 top ring: FilletJoin A (plate to skirt and cup, corner edges in one call) before the gussets. Gusset nose 10. Then r 5 per gusset, with a logged r 3 retry.
4. TR-2 top ring: r 1 on the named free edges. 0.6 x 45 on the bed-face outline. Groups per face loop, skipping edges under 3.0 and faces under 2.5 wide.
