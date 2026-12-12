# Step 8.75 Designer: saddle for the christmas tree stand, ruling 21 (second pass)

**Pick: two printed saddle halves with sliding hold-down bars.** One half bolts to each side face of the base member (`t_stem`, 3 M6 bolts per half). Each half has a tower that wraps the stand's round plinth, and a hand-slid printed bar in the tower that enters the stand's own drain pocket above the flange. With the bars pushed in the stand cannot lift or tip; with the bars pulled out 9 mm the stand lifts straight off. No tool, no loose part. The 4 floor bolts (`base.stand_node_bolts`, heads `head_stand_0` to `head_stand_3`) go. Rejected alternatives: B (hinged hooks over the plinth ledge) and C (bayonet twist of the stand).

Files (D: drive, scratch):
- Solids, jig coordinates: `_scratch/cutjig/saddle2/saddle2_pick_assembly.step` (halves, bars, bolts, screws), `saddle2_pick_half_plus_x.step`, `saddle2_pick_half_minus_x.step`, `saddle2_pick_bar_plus_x.step`, `saddle2_pick_bar_minus_x.step`, `stand_receiver_notched.step` (stand with its one new hole), `saddle2_altB_hinged_hooks.step`.
- 3D page: `_scratch/cutjig/view3d/cutjig_3d_8.75_saddle2.html` at http://localhost:8765/cutjig_3d_8.75_saddle2.html. Scenes: pick (stand seated), pick with stand lifted off, alternative B.
- Numbers: `saddle2_measure.json`, `saddle2_sf.json`, `saddle2_hours.json`. Scripts: `build2.py` (FreeCAD, solids, fit, viewer data), `sf2.py`, `hours2.py` in the same folder.

## What the geometry allows
- The stand plinth is round, r 98.0, z 81.05 to 109.05 (rim chamfer from z 108.05). Flange z 81.05 to 95.05 is full disc. Above it a ring (r 45 to 98, z 95.05 to 103.05) is cut by four 14 wide drain pockets at 0, 90, 180, 270 deg, open to the outside. The stand sits on the 60 wide stem top only.
- Free space: beside the stem under the overhang (x 30 to 98, z 21 to 79), and outside r 98.3 up to z 109 (holder at its lowest pose is inside r 81.5 there; the first 90.66 radius sits above z 200).
- The corner bracket leg end is at y 68.15 on each stem face; foot saddle c starts at y -166 and sits on the stem top. The side faces from y -166 to 68 are free.

## The pick
- **Halves** (printed CF-PC, +x half and -x half are mirror prints, 53.4 cm3 each): cheek 7 thick on the stem side face (y -30 to 30, z 28 to 79) with a top rail out to y 67.65, which stops 0.5 short of the bracket leg end and sets the saddle's y position. Two gusset ribs (6 thick) carry a tower at x 98.3 to 115.5. Tower inner faces follow a cylinder r 98.3 (0.3 radial gap to the plinth). Guide for the bar through the tower: 13.8 wide, z 95.1 to 103.0. Roof slot for the retaining screw.
- **Bolts**: 3 per half, M6 x 16 ISO 4762 with M6 ISO 7089 washer, in roll-in T-nuts in the lower side slot (z 36.05) at y -20, 0, 20. The +x half carries a 5 mm key peg (x 70, y 10, z 78.5 to 84.6).
- **Bars** (2, 7.6 x 13.4, 6.6 cm3 each, printed lying on the y face): tip at x 90 when engaged, 99 when retracted (travel 9 mm). Knob 28 x 23 outside the tower. One M4 x 12 ISO 4762 screw per bar runs in the roof slot and retains it (fitted once, tapped into the CF-PC, never removed in service). Detent: 0.6 mm bump on the guide floor, two dimples under the bar.
- **Stand location**: x by the two tower arcs (0.3 per side), y by the bars in the 14 wide pockets (0.3 per side), z by the stem top, yaw by the bars and the peg in its hole (0.8 radial). Play: x +-0.3, y +-0.3, lift 0.15 before the bar bears (1.25 mm of sway at the core top), yaw 0.18 deg.
- The stand is seated to the same place every time because the two towers and the stem top fix all six directions; the bars only close the lift.

## How the stand goes off and on
Off:
1. Take the collet and holder out of the bore (as now, they rise with the ring group).
2. Pull the two orange knobs outward until the detent clicks (9 mm). Bar tips are then at x 99, clear of the plinth (r 98).
3. Lift the stand straight up. It clears the tower tops (z 108.5) after 28 mm.

On:
1. Bars pulled out. Lower the stand between the towers; turn it until the key peg in the +x half meets its hole in the flange underside (only one of the four 90 deg positions fits).
2. Push both knobs in until they stop at the towers; the detent clicks; each bar sits over the flange top in the +x and -x drain pocket.
3. Put the holder and collet back.

## Tipping safety factor (100 N sideways on the core top, same method as `saddle/sf.py`)
Moment 103.05 N m (lever 1030.5), rigid stand, pivot at the stem edge x 30 for the cross-stem axis and at the plinth rim y 98 for the along-stem axis, bar contact centre at x 94. T-nut pull-out 2045 N (ASSUMED, DN 61 (b)), shank bearing on the slot lip 1490 N, CF-PC yield_z 20 MPa, yield_xy 45 MPa (the figures `saddle/sf.py` uses).

| item | x axis (cross-stem) | y axis (along stem) |
|---|---|---|
| bar force | 656 N far bar, 339 N near bar | 526 N each bar |
| bar bearing on flange top (8 x 13.4) | 6.1 MPa, SF 3.27 | 4.9 MPa, SF 4.08 |
| bar bending at the guide edge | 21.9 MPa, SF 2.06 | 17.5 MPa, SF 2.57 |
| bar shear | SF 4.0 | SF 5.0 |
| guide roof bearing | 10.2 MPa, SF 4.41 | 8.2 MPa, SF 5.51 |
| tower walls tension | SF 17 | SF 22 |
| gusset rib root bending | 17.9 MPa, SF 2.52 | 14.3 MPa, SF 3.14 |
| cheek bolt tension (3 per half) | 357 N, SF 5.74 on the T-nut | 286 N, SF 7.16 |
| cheek bolt tension with shear | SF 3.11 | SF 3.89 |
| **governing** | **2.06** (bar bending) | **2.57** (bar bending) |

Present design: 1.98. Margin on the x axis is small; it sits on the bar's 7.6 mm thickness (the pocket is 8.0 high) and on the contact centre assumed at x 94.

10 N m collet torque: couple on the two bars 53 N each, bearing on the pocket walls 0.87 MPa (SF 51); the peg is a second key. 100 N shear on the plinth: 0.07 MPa on the tower arcs.

## Fit (FreeCAD, `jig_assembly.step`, jig coordinates; distance mm, overlap mm3)
| neighbour | distance | overlap |
|---|---|---|
| stand_receiver (bar tops 0.15, tower arcs 0.3, peg 0.8) | 0.15 | 0 |
| t_stem (cheek on face, 0.005 gap) | 0.0 | 0 |
| t_joint_0, t_joint_1 (corner brackets, y 68.15) | 0.5 | 0 |
| holder, base pose | 17.4 | 0 |
| holder, lowest pose (dz -11.63) | 9.97 | 0 |
| collet 100p0 | 13.8 | 0 |
| plywood top (z 19.05, not modelled) | 8.95 | 0 |
| DN 63 (x) block (box x 227 to 447, y -390 to -170) | 187.2 | 0 |
| wingnut, washer (lowest poses), foot saddles, columns, cell box | over 80 | 0 |
| stand lifted 30 mm, bars retracted, to towers and bars | 2.67 | 0 |

The cheek stops short of the cable run: cables ride the upper side slot (z 66.05), which the cheek covers from y -30 to 67.65, so they lie inside the slot behind it. Bolts and T-nuts use the lower slot only.

## Print hours (build_parts/print_plan.py estimator, 20 cm3/h, 3 walls, 10 percent infill)
- Halves: 2 x 53.4 cm3, 5.3 h (part 3.7, support 1.4, brim 0.2). Bars: 2 x 6.6 cm3, 0.8 h. **Added 6.1 h, total 302.6 of 300.**
- Stand: no change in hours.
- Over by 2.6 h. Same estimator, any one of: tie_seg solid zone 25 to 10 cm3 (-4.3 h, total 298.3), foot_saddle infill 0.10 to 0.05 (-3.5 h, 299.1), foot_saddle solid zone 70 to 35 cm3 (-3.2 h, 299.4), tower solid zone 55 to 30 cm3 (-3.0 h, 299.6), one collet size less (-9.2 h). Sean's call.
- The halves are the cost. Their volume is the two gusset ribs and the cheek (cheek 21 cm3, ribs 24 cm3, tower 8 cm3). The zone value (10 cm3 per half) is my working value.

## Manufacturability
One CF-PC printer at 300 mm per axis: half bbox 85.5 x 97.7 x 80.5, printed lying on the y face so the bolt, rib and bar loads sit in the layer plane. Hand tools: 1 x M4 tap (or self-cut) per bar, a 4 mm hex key, a 5 mm hex key. No welding, no outside service, no assembly tool. Standard parts are declared from the standard: M6 ISO 4762, washer ISO 7089, M4 ISO 4762.

## BOM changes
- Remove: 4 x M6 x 22 ISO 4762 (stand floor bolts), 4 x M6 roll-in T-nuts in the stem top slots.
- Add: 6 x M6 x 16 ISO 4762, 6 x washer ISO 7089 M6, 6 x M6 roll-in T-nuts (lower side slot), 2 x M4 x 12 ISO 4762.
- Printed CF-PC, new: saddle half (2, mirror prints), bar (2).
- Assembly order: step 8 becomes "set the stand on the stem top, fit the two saddle halves against the bracket leg ends with a 0.5 mm shim, 3 bolts each, fit the bars, M4 screws through the roof slots"; the stand then comes off and on by hand.

## Changes to stand_receiver
- One blind hole, D6.6 x 6 deep, in the flange underside at x 70, y 10 (key peg). Volume change -0.2 cm3.
- The four D6.6 flange holes at x +-15, y +-25 stay and drain; they hold nothing.
- The +x and -x drain pockets carry a bar when the stand is on; the +y and -y pockets drain the cavity.

## Rejected alternatives
- **B, hinged hooks** (`saddle2_altB_hinged_hooks.step`, scene B): a hook on each tower swings over the plinth ledge (x 88 to 98, z 109.05). The ledge leaves a 5 mm hook neck: bending SF 0.83 on the x axis, 1.03 on the y axis. It needs a hinge pin and a return spring per side (4 more bought parts) and two key holes in the stand. Holder at its lowest pose is 6.5 mm from the hook tab.
- **C, bayonet twist of the stand**: lugs added to the plinth rim engage hooks on the saddle after a 20 deg turn. The 10 N m collet torque acts about the same axis as the twist and drives the lock open or shut with every cut; the lugs add print volume to the stand (25.4 h part). No solid built.

## Open items
- T-nut pull-out 2045 N and the 110 MPa lip bearing are ASSUMED as in DN 61 (b).
- Bar pocket fit (13.4 in 14.0 wide, 0.15 above the flange top, 0.25 below the pocket roof) and detent drag at print tolerance: first print.
- x-axis governing SF 2.06 depends on the contact centre at x 94 and the 7.6 mm bar thickness.
- Cables: the upper side slot is covered by the cheek over y -30 to 67.65; the cable lies in the slot and the 150 mm clips sit outside that span.
- The holder and collet leave the bore before the stand lifts, as they do for the bolted stand.
- Hours 302.6 of 300 until one saving above is taken.
