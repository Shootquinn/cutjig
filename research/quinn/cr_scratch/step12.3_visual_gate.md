## Step 12.3 visual gate (Designer, image-capable spawn, 2026-12-06)

Images read: iso_start, iso_load, iso_park, iso_top_stop, iso_capture_end, section_screw_c, closeup_stab_bracket_a_load (research/quinn/sketch3d/). Run-7 comparison: iso_load and iso_capture_end at f7691c0. Reference: step12.3_engineer_build.md, step12.2_visual_gate.md.

### Pose table (from titles and images)

| Pose | tip z_S | ring / stabilizer ring in image | Read |
|---|---|---|---|
| start | 882.84 | ring ~1790, stab ring ~1050 | ok |
| load | 1007.84 | ring ~1860, stab ring ~1100 | ok |
| park | 1007.84 (= load) | identical to load | ok, title names pose |
| top_stop | 1012.84 (park + 5) | +5 not visible; title carries it | ok |
| capture_end | 407.84 | ring ~1255, stab ring ~480 | ok |

Stroke load to capture_end 600.00; capture start to capture_end 475.00. Run 7 capture_end was 244.84, so the shorter capture shows: the drill stops about 160 mm higher and the stabilizer ring sits at ~480 against run 7's ~790 ring disc under a lower drill. Order and heights read correctly.

### Q1 Base stack without the plate

- The base frame reads as an open rectangle of grey members; the plate is gone in every iso.
- receiver_seat shows as a small purple plate under the blue receiver. In the iso it sits over the open centre with no visible member under it. In the section its two cut bars (y ±82 to ±110, z_S ~50 to 60) hang in air; the nearest base-frame solids are at y -300 and +250.
- The angles that carry it are unmodelled (placeholders.md). As drawn the seat reads as floating. Plausible only with a note.
- Markers G1, G3 to G6 stack on the seat and hide most of it in all five isos.

### Q2 Rails, carriages, brackets, two-block carriage

- Stabilizer moves with the ring across the five poses: brackets, links and stab ring drop 600 between load and capture_end; rails stay fixed at 1045 to 1895 (rail tops visible above the ring at capture_end).
- All Step 12.3 rows share one opaque purple. Fixed rails and moving brackets cannot be told apart; moving brackets are opaque while all other moving parts are orange alpha 0.4.
- At iso scale the rails read as thin purple strips against the grey columns; the lift carriages and the two-block stabilizer carriages are not distinguishable. The largest purple shapes are the descent re-ties (dog-leg arms at 1050 to 1300 at load), which pull the eye away from the R1 path.
- No visible float or interpenetration at iso scale other than the seat (Q1).

### Q3 Bracket close-up (pride test)

- Labels collide: stab_top_a, stab_plate_a and stab_carriage_a overprint at z ~1700 ("...ge_a" is all that shows); rail_a and stab_post_a overprint at z ~1420. The build file notes the first collision.
- The two HGH15CA blocks are not shown as two blocks; the stabilizer carriage is hidden inside stab_plate_a.
- rail_a is hidden behind stab_post_a over its full length.
- L40 cleats are not in the view (not modelled; design rows list plate, top, post, ear). Flexure blades are not drawn (title says so). Two of the three features named in the brief are absent.
- link_210 renders black, a colour not in the legend, and reads as a wavy line from mesh facets.
- descent_stop and descent_arm overlay stab_ear_a in projection; the clash table has stab_post / descent_arm at 14.04 G ok, but the view cannot show the gap.
- Pride test: no. The view reads as a stack of purple boxes with clipped labels. Sean cannot learn the load path (ring ear, link, ear, flexure, post, plate, two blocks, rail) from it.

### Q4 Pose order

PASS. See table. capture_end shows the shorter capture.

### Q5 Render defects

- Section key list: "47?" (47 overprinted by 1 at y ~320, z ~1910) and "346" (34 and 6 overprinted at y ~240, z ~2005); "9" and "58" collide near y -150, z 1080; 52 receiver_seat has no label on the drawing.
- Section x = 0 cuts no rail, carriage or bracket of column c; the only R1 parts in the section are link_90 (42) and the seat. The section says nothing about R1 at screw c.
- Text echo: step12.3_engineer_build.md line 3 says capture_end is +175.00 against run 7 in z_S; the renders give 407.84 - 244.84 = +163.00 z_S. Manager to reconcile (z_A vs z_S basis).

### Fixes

- F1 s3d_render.py: give rails (fixed) a separate colour from brackets/carriages/links (moving); draw moving design rows at alpha 0.4 like other moving parts; add legend rows.
- F2 s3d_render.py: offset G1, G3 to G6 marker leaders away from the receiver_seat footprint.
- F3 design_12.3.yaml / placeholders: model the two seat angles as ASSUMED envelopes (red) so the seat has a visible support in iso and section.
- F4 s3d_render.py close-up: add stab_carriage block 1 and block 2 as separate outlined solids, draw rail_a in front (alpha on stab_post_a 0.3), and place labels with leader lines on a staggered side column.
- F5 s3d_render.py close-up: draw the L40 cleats and flexure blades as ASSUMED envelopes and label them; colour link_210 from the legend.
- F6 s3d_render.py close-up: add a second view (plan or elevation from -x) that shows the ear-to-post gap and descent_arm clearance.
- F7 s3d_render.py section: add a section plane through rail_c / stab bracket c, or a second panel cut at the rail centreline; label 52 receiver_seat; resolve 47/1, 34/6, 9/58 collisions.
- F8 step12.3_engineer_build.md: reconcile the "+175.00 z_S" capture_end delta with 407.84 - 244.84 = 163.00 (Manager, text only).

### Overall

PASS WITH FIXES. Pose order, stroke 600 and capture 475 read correctly, and the stabilizer moves with the ring. The R1 parts are present but do not read: one colour for fixed and moving rows, a floating seat, and a close-up that hides the carriage, rail, cleats and flexure. F1 to F5 are needed before relay to Sean; F6 to F8 are view and text items.
