## Step 12.2 visual gate (Designer, image-capable spawn, 2026-12-05)

Images read: iso_load, iso_start, iso_capture_end, iso_park, iso_top_stop, section_screw_c (research/quinn/sketch3d/). Compared against S2 plan r16 and S1 pose load r16 (docs/sketches/), solids_<pose>.json, clash_report.md, s3d_render.py.

### Common checks (all five isometrics)

Orientation:
- z up, z_S ticks 0 to 2000, shop floor at 0; base plate on the floor, box tie ring (top_tie_plate) on top at about 2047 to 2097. Correct.
- Screws at 30 / 150 / 270, pinions, ring lobes and support boxes at 90 / 210 / 330, frame columns at r 274 on the screw angles (solids_load.json centroids). Matches the S2 r16 plan and its handedness note.
- Drill on axis: drill_tube bbox x, y = +/-76.2 about 0 at every pose.
- Occlusion: view_init(elev=25, azim=-60) projects column a and column c to the same screen x (-137 mm), and screw a onto screw c (-103 mm). Only two columns and one screw are visible in every iso. The third column reads as missing.

Pose (iris_envelope, the drill's lowest solid, from solids_<pose>.json; drill travels down, so the heights run load > start > capture_end):

| Pose | tip / iris_envelope z_S | ring z_S | Image |
|---|---|---|---|
| load | 1019.84 to 1089.84 | 1860.34 to 1872.34 | orange bottom at the 1000 tick |
| start | 894.84 to 964.84 | 1735.34 to 1747.34 | orange bottom about 900 |
| capture_end | 244.84 to 314.84 | 1085.34 to 1097.34 | orange bottom at 250; ring disc at about 1100 |
| park | 1019.84 (= load) | 1860.34 | identical to load; the title names the pose |
| top_stop | 1024.84 (park + 5) | 1865.34 | +5 mm, not visible at this scale; the title tip value carries it |

The images match the pose table and the bbox numbers.

Legibility:
- Axes labelled x, y, z_S (mm); the title names the pose and tip. Nothing cropped.
- Colour key in the title: blue Step 7 parts show only as a sliver at the base, red ASSUMED envelopes (iris_envelope, 1019.84 to 1089.84 at load) are hidden inside the orange drill, and green-grey rotated copies cannot be told from grey.
- No screw, column or slot-line labels; Sean cannot tell a, b, c apart in the iso.
- Clash findings: none marked. The 8 geometry rows (back_cap / hanger x4, back_cap / drill_tube, nut_housing / stop_sleeve x3) can only be located from the table coordinates.

Wrong-side / mirrored / floating / phantom: none seen. Anchor blocks, load-cell feet and lift motor sit at 950 to 1050 on the columns, as in S1 load.

### Per image

| Image | Verdict |
|---|---|
| iso_load.png | PASS WITH FIXES (I1 to I4) |
| iso_start.png | PASS WITH FIXES (I1 to I4) |
| iso_capture_end.png | PASS WITH FIXES (I1 to I4) |
| iso_park.png | PASS WITH FIXES (I1 to I4) |
| iso_top_stop.png | PASS WITH FIXES (I1 to I4, I5) |
| section_screw_c.png | PASS WITH FIXES (S1 to S5) |

### Section through screw c

- Plane stated: "Section x = 0 through the drill axis and screw c, pose load". s3d_fc.py takes a true slice (shape.slice along +X at 0). +y is plotted to the right, so the view is from +X; the title does not say so.
- Screw c at y -205, tie_post_c / frame_upper_c at y -304 to -244, receiver, holder and collet (blue) at z 60 to 230, iris_envelope (red) at 1019.84 to 1089.84, ring at 1860 to 1872. All consistent with S1 load and the S2 angles.
- The two small grey squares at y -269 to -255, z 888 to 904 and 948 to 964 are loadcell_clamp_low_c and loadcell_clamp_c. They have no label because the area is under the 400 mm2 cutoff. They sit inside the column outline, so they are not floating.
- Cut faces are flat colour fills at alpha 0.8 with no hatch. Labels are 4 pt and stack on each other at z 1880 to 1990 (drill_bevel, flange, race, pinion, coupling, support_box) and z 1020 to 1110, so they are unreadable at 110 dpi.

### Fixes

- I1 Set view_init azim to -40 (columns a, c, b at screen x -47, -210, 257 mm) so all three columns and screws show.
- I2 Label screws a, b, c (or columns a, b, c) and slot line C with its +X arrow on the base plate in each iso.
- I3 Add numbered markers at the location column of every clash_report geometry row, keyed by number to the table.
- I4 Draw moving (orange) solids at alpha 0.4, change the rotated-copy colour to one distinct from grey, and add a legend patch box in place of the title key.
- I5 Add "top_stop = park + 5 (jackscrew.top_stop_overtravel)" to the top_stop title.
- S1 Raise label font to 7 pt and key the crowded labels by number to a side list (top end 1880 to 2000, iris zone 1020 to 1110).
- S2 Hatch the cut faces (the slice is a true cut) and state "seen from +X" in the title.
- S3 Draw chain centre lines at y 0 (drill axis) and y -205 (screw c axis) with labels.
- S4 Label the floor (z_S 0) and the tip line (1019.84) on the section.
- S5 Show the screw c section at capture_end as well (the second end of travel), or state why load alone.

### For the Loftsman / Topologist cross-review (geometry content, outside the visual gate)

- Hangers are vertical plates z 1138 to 1860 (section: hanger_210_270 / 330_270 at y -140 to -116; hanger_90 pair at 194 to 235). S1 r16 draws them as inclined struts, from about r 190 at the top to r 120 at the bottom. The four back_cap / hanger geometry F rows (t 2.075, z 1840) sit where the plate's bottom radius runs up into the back cap (r 118). They may be a build simplification, not a design clash. Confirm before relay to Sean.
- The load section shows core_100 at z 262 to 362 and no core_750. S1 load r16 draws core 750 in the holder up to about z 900. Confirm the pose list of core_750 (present at capture_end only, per the solid counts).

### Overall

PASS WITH FIXES. Orientation, pose heights and frame match S1 r16 / S2 r16 and the bbox data; the fixes are view and labelling changes, and none needs a geometry change. Before relay, resolve the hanger item in cross-review: as built it puts four geometry findings in front of Sean.
