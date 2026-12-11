# Step 8.75 Designer: saddle for the christmas tree stand (gameplan ruling 21)

**Pick: Concept A, pocket hooks.** Two printed CF-PC hooks, one each side of the base member (`t_stem`), mirror images. Each bolts to the member's side slot and puts a tab in the stand's own drain pocket. The stand needs no change. Concept B (insert arms) is the rejected alternative.

Files (D: drive, scratch):
- Solids: `_scratch/cutjig/saddle/saddle_A_pocket_hook.step`, `saddle_B_insert_arm.step`, `stand_receiver_B_inserts.step` (jig coordinates, hooks plus bolts).
- Viewer: `_scratch/cutjig/view3d/cutjig_3d_8.75_saddle.html` (data `saddle_875.json`): pick, B, present design; stand translucent.
- Numbers: `saddle/saddle_measure.json` (overlaps, distances, print geometry), `saddle_sf.json`, `saddle_hours.json`. Scripts `build.py`, `sf.py`, `hours.py` in the same folder.

## What the geometry allows
- The stand plinth (r 98, z 81.05 to 108.05) overhangs the stem by 68 each side. Above the plinth the holder (r 90.66) and collet move; the floor top is z 109.05. No lip can go over the plinth top: holder at its lowest pose (dz -11.63) is at z 106.5.
- The stand has 4 drain pockets (14 wide, z 95.05 to 103.05, through the plinth wall). The two on the x axis are the only grip the stand offers without a change: a tab above the pocket floor stops the flange rising.
- The tipping pivot is the stem edge x 30. A fastener only helps in x if its lever beats 45 mm, so the grip must sit outboard of the stem: under the overhang (z 27 to 79 is free beside the stem) and in the pocket mouth (r 91.5 to 99).

## Concept A: pocket hooks (pick)
- Grips the member: a 16 thick cheek on each stem side face (x 30.005 to 46, y +-28, z 27 to 79), 2 x M6 x 16 + washer into drop-in T-nuts in the lower side slot (z 36.05, y +-21.5). Cheek holes are 3 mm tall slots so the hook is set down until the tab rests on the pocket floor, then snugged. The upper side slot (z 66.05) stays free for the cell cables.
- Grips the stand: tab 13 wide x 7.6 tall x 7.5 long (x 91.5 to 99, z 95.25 to 102.85) in the +-x drain pocket, above the pocket floor. A 16 thick web (arm z 44 to 79, post x 99 to 111) joins tab and cheek under the overhang.
- Fasteners: 4 M6 x 16, 4 washers ISO 7089, 4 M6 drop-in T-nuts. BOM adds those; no insert, no new tool.
- 4 floor bolts: stay. They locate the stand and carry the y axis.
- Tipping SF at 100 N on the core top (lever 1030.5, M 103.05 N m, rigid pad, pivot x 30 / y 98):
  - x axis: tab 639 N, floor bolt worst 230 N (SF 8.9), hook bolts 486 N tension + 320 N shear (SF 4.2 on tension, 2.2 with shear). Governing 2.21 (present 1.984).
  - y axis: tabs 168 N each, floor bolt worst 211 N (SF 9.7), hook bolts SF 8.4. Governing 8.4 (present 6.60).
  - Tab bearing on the pocket floor 6.6 MPa (SF 3.1 on yield_z 20), tab bending 19 MPa (SF 2.3 on yield_xy 45), arm root 12 MPa (SF 3.7).
- Print: lying on the y face, 81 x 56 x 76 mm, 3 walls, 10 percent infill; 58.8 cm3 solid each.
- Changes to `stand_receiver`: none. The tab fills most of the +-x pocket mouth; the +-y pockets stay open and drain the cavity.
- Side effect: the tabs also key the stand against the 10 N m collet torque.

## Concept B: insert arms (rejected alternative)
- Grips the member: same cheek and the same 2 bolts. Grips the stand: an arm under the overhang, 2 x M6 x 25 up into 2 M6 heat-set inserts per side.
- Changes to `stand_receiver`: 4 blind holes D8.0 x 12 deep in the flange underside at (+-68, +-16); BOM M6 heat-set insert 12 to 16.
- Floor bolts stay. SF: x governing 2.13 (insert 426 N, SF 2.35 on an ASSUMED 1000 N pull-out; hook bolts 2.13), y governing 6.84.
- Bolt heads sit under the arm and are reached with a ball-end key from outboard.
- Rejected: lower margin, rests on an insert pull-out with no figure on file, and edits the printed stand.

## Measured fit (FreeCAD, jig coordinates, against `jig_assembly.step`)
| neighbour | A distance mm | B distance mm | overlap mm3 |
|---|---|---|---|
| t_stem (cheek on face, 0.005 gap) | 0.0 | 0.0 | 0 |
| stand_receiver | 0.2 (tab in pocket) | 1.0 (bolt in hole) | 0 |
| holder, lowest pose | 10.65 | 15.35 | 0 |
| holder, base pose | 18.3 | 26.8 | 0 |
| collet 100p0 | 14.3 | 17.5 | 0 |
| head_stand bolts | 22.3 | 22.3 | 0 |
| corner brackets t_joint | 40.2 | 40.2 | 0 |
| plywood top (not modelled) | 7.95 | 7.95 | 0 |
| DN 63 (x) block (box) | 197.6 | 205.8 | 0 |
Wingnut and washer at their lowest poses, foot saddles a, b, c, columns and the cell box are over 80 mm away (the script lists only parts within 80 mm). Plywood bolts are under the plywood; plywood is static.

## Print hours (build_parts/print_plan.py estimator, 20 cm3/h, walls 3, infill 0.10)
- A: +4.0 h (part 3.3, support 0.5, brim 0.2) gives 300.9 of 300. B: +4.2 h gives 301.1. Both are 0.9 to 1.1 h over.
- Where to find it, same estimator: tie_seg solid zone 25 to 10 cm3 (-4.3 h), foot_saddle infill 0.10 to 0.05 (-3.5 h), foot_saddle solid zone 70 to 35 cm3 (-3.2 h), tower zone 55 to 30 cm3 (-3.0 h), or one collet size less (-9.2 h).
- The hook zone (15 cm3 solid, the cheek bolt bosses) is my working value.

## Assembly order (A)
1. Step 3: no change. Drop-in T-nuts go into the lower side slot of both stem faces at any time (4 nuts, y +-21.5).
2. Step 8 as now (stand bolted, 4 M6 x 22).
3. New 8a: slide a hook in along x with the stand in place, tab into the pocket, set it down until the tab rests on the floor, 2 x M6 x 16 with washers snug (5 mm ball-end key along x, beside the web). Same on the other side.
4. Step 21 (holder, collet) follows; the post tops at z 102.85, 10.65 under the holder at its lowest pose.

## Open
- T-nut pull-out 2045 N and the 110 MPa lip bearing (shank 1490 N) are ASSUMED as in DN 61 (b). The pull test of the T-nut covers the saddle bolts too.
- Tab fit: 0.2 mm each face in a 14 x 8 pocket at print tolerance; sleeves not needed if the tab is seated at assembly. Check on the first print.
- Cable route (step 22) loses the lower side slot over y -28 to 28; the leads use the upper slot and are clipped outside that span.
- The hours total goes over 300 unless one saving above is taken (Sean's call).
