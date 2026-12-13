# Top tie ring on the guide caps: feasibility (The Engineer, 2026-12-13)

**Answer.** Feasible: a 15 mm PLA plate sitting on the three top_guide cap tops (z_S 1949.71 to 1964.71), clamped by the existing 4 x M6 cap bolts made 15 mm longer. It needs no new holes in the cap or tower.
It cannot be a plain ring. The three NEMA 23/17 lobes at 90/210/330 sweep through every z at r up to 349.0, so the plate has to bulge out round each lobe to r 397.8. This is the same plan logic as the current pd_top_ring bridges.
Six pieces (3 cap arcs 300.1 x 100.9 x 45, 3 bridges 300.1 x 198.7 x 45) fit the XL. Minimum plan gap to the top end is 10.00 at every pose. The jackscrew vertical path stays open (11.00), and the top end still lifts straight out.

Files: `concept.py` (geometry), `measure.py` -> `measure.txt` (sentinel MEASURE_OK), `bb.py` -> `bb.txt`, `render.py` -> `render_log.txt` (TOPTIE_RENDER_OK), `concept_ring.step`, `top_tie_alt_iso_top_stop.png`, `top_tie_alt_top_top_stop.png`.

## 0. Which ring is where (MEASURED, parts_cache/step8 records and jig_with_topend.FCStd)

| Ring | Builder | z_S | Plan | In joined model |
|---|---|---|---|---|
| Sean's tie ring, tie_seg_1 to 9 | tie_ring.py / pd_tie_segment.py | 1609.0 to 1621.1 | r 290 to 347, laps on tower wings (tower.wing, z 1603.55 to 1621.05) | yes, both jig_assembly.FCStd and jig_with_topend.FCStd |
| Quinn's ruling-22 ring, top_ring_tower_a/b/c + top_ring_bridge_90/210/330 | pd_top_ring.py | tower pieces 1862.5 to 1914.5 (plate on the stop face 1902.55, cup down the tower head); bridges 1884.5 to 1926.5 | r 293 to 350, bridges out to r 402.8 round the lobes | no, it exists only as STEP/FCStd records |

The brief places pd_top_ring at the column tops. That is wrong: the column-top ring is Sean's tie_seg ring, and pd_top_ring already sits at the tower tops.

## 1. Caps and towers (MEASURED; s radial, t tangential, tower frame)

| Item | Azimuth | s | t | z_S |
|---|---|---|---|---|
| top_guide_a / b / c (6061 cap) | 150 / 30 / 270 | 180.00 to 281.00 | -20.80 to 30.00 | 1902.55 to 1949.71 |
| tower_a / b / c (PLA) | 150 / 30 / 270 | 240.00 to 355.00 (body 281 to 341, head to 240, skirt to 355) | -80 to 80 (wings at the bottom), body +-30 | 1603.55 to 1902.55 |

- Cap corner (s 281, t 30) is at r 282.6, and the cap's inner edge is at r 180.1.
- Cap holes (MEASURED):
  - 4 x D6.6 vertical through at s 255 / 276, t +-15, z 1902.6 to 1949.7, into tower-head M6 inserts. The inserts are D8.0: those at s 255 run z 1894.5 to 1902.5, those at s 276 run z 1890.5 to 1902.5.
  - Screw bore: D18 (z 1902.6 to 1930.7), then the D26 bearing seat (1930.7 to 1938.7), then the D28 relief open to the top (1938.7 to 1949.7), all at s 205.
  - 2 x D2.1 (M2.5) on the t -20.8 side face at s 191 / 202 for the switch.
- The cap has **no M8 holes**. `top_guide.bolt_tap_drill` 6.8 is the tube-era M8 tap for the column bolts, VOID since 8.6.3 (`top_guide.column_bolts`).
- The cap M6 heads are at z 1949.71 to 1955.71 (head_topguide_*).
- Tower top face: 2 x D16 nut pockets at s 326, t +-15, z 1892.5 to 1902.5, for the M8 tie-down rods (bores D9).
- Jackscrew tops are at 1949.71, flush with the cap top (vertex r 209 to 212).

## 2. Keep-out (MEASURED unless tagged)

Poses (Poses sheet): load +125, start 0, capture_end -500, park +130.16, top_stop +135.16. At top_stop the drill ring top is 1891.55.

**Sean's moving parts** (drill ring, top/bottom brackets, link pipes and sockets, lift nut via top_bracket) all stay below 1902.55 at top_stop: drill ring 1891.6, link pipes 1869.5, top brackets 1879.6. The lift motors and load cell are at the bottom of the frame. Cables are not modelled.

**Fixed parts above 1902.55:** the three caps (to 1949.71), their M6 heads (to 1955.71) and the jackscrews (to 1949.71). Nothing else.

**Top end (moving).** Every te_ part sweeps from below 1320 (capture_end) to its top-stop height, so each one crosses any band at the cap level at some pose. Top z at top_stop and plan r max:

| Part | Top z at top_stop | Plan r max |
|---|---|---|
| te_support_box_* | 2051.61 | 264.46 |
| te_motor_envelope_n17_* | 2048.61 | 341.49 |
| te_motor_envelope_n23_* | 1999.15 | 349.00 |
| te_pinion_iris_* | 2060.92 | 177.96 |
| te_jaw_coupling_iris_* | 2039.96 | 251.14 |
| te_stub_shaft_iris_* | 2033.46 | 230.91 |
| te_backcap | 1967.55 | 118.0 |
| te_drill_flange | 1979.55 | 168.32 |
| te_iris_bevel | 2006.29 | 168.32 |

**Plan keep-out by azimuth** (max r of the sweeping parts):

| Azimuth band | Keep-out r | Set by |
|---|---|---|
| Lobe +-10 deg (80 to 100, 200 to 220, 320 to 340) | 349.00 | n23 motor envelope (lead exit included) |
| Lobe 10 to 20 deg | 182.42 | support box |
| Everywhere else, including all three cap azimuths | 168.32 | drill flange / iris bevel |

**Free band:**
- Full-circle annulus (DERIVED, g 10): inner r 359.0, outer unbounded. Nothing fixed lies outboard above z 1902.55.
- At the cap azimuths and between the lobes, the free band is r 178.3 to unbounded. Only the caps and jackscrews stand in it.
- z band above the towers: 1902.55 to 2061 is shared with the sweeping top end. The band above the whole top end at top_stop starts at 2070.9 (DERIVED: 2060.92 + 10).

**What sticks up through a cap-level band:**
- At every lobe: the support box, motors, couplings and nut boxes. In the lobe frame these occupy |u| <= 36, v up to 349.0.
- The caps with their bolt heads.
- The jackscrew tops.

Consequence: a ring through the caps at r 180 to 300 must leave a slot round each lobe and bulge outboard to r >= 359.

An over-the-top ring (z >= 2071 on posts about 115 tall from the caps) was ruled out. It would block the top end from lifting out (support boxes reach r 264) and needs three tall printed posts.

## 3. Concept (geometry in concept.py; all DECLARED unless tagged)

**Plan**
- Cap band r 230 to 300 all round.
- Each lobe gets a slot |u| <= 46, v <= 357.83 (support box |u| 36 + 10; motor v 347.83 + 10).
- Each lobe gets a U bridge with outer edges |u| 86 and v 397.83, so the band is 40 wide.
- One closed, trefoil-like loop.

**Section**
- Plate 15 thick at z 1949.71 to 1964.71, sitting directly on the three cap tops.
- Outer downstand rib 6 wide x 30 deep (z 1919.71 to 1949.71) along the whole outer edge.
- The rib clears the cap corner by 11.4 (DERIVED: r 294 against 282.6) and the tower top by 17.2.

**Fixing to each cap**
- Through the plate at the 4 existing cap holes (s 255 / 276, t +-15), D6.6.
- Cap bolts change from M6 x 55 to M6 x 70: same thread engagement in the tower-head inserts, with the plate added to the clamp stack.
- No new holes in the cap or tower.
- The cap-to-ring joint is the cap's existing 4-bolt joint. The aluminium cap spreads the load onto the PLA head.
- Joints between pieces fall at tower azimuth +-30. Use stacked or half-laps, 2 x M6 each, as in pd_top_ring (LAP_LEN 40, captive nuts).

**Load path note (FBD only, per the printed-part rule).**
- The current pd_top_ring holds down on the M8 rods into the column cell bores.
- This concept loads only the 4 M6 heat-set inserts in the tower head (8 and 12 deep), 47.16 above the stop face. That height is a new moment arm on the insert joint.
- Option if wanted: a 47 tall aluminium or printed spacer at s 311 to 341 on the tower top, carrying the M8 rods (lengthened about 62) up through the plate. The ring then also bears on the column rods.

**Pieces (MEASURED, bb.txt)**

| Piece | Own-frame size | Solid volume | Fits XL 360 bed |
|---|---|---|---|
| 3 x tie_cap_030/150/270 | 300.1 x 100.9 x 45 | 345 cm3 | yes |
| 3 x tie_bridge_090/210/330 | 300.1 x 198.7 x 45 | 471 cm3 | yes; 300-class only diagonally |

- Whole ring: 2448 cm3 solid (DERIVED: 3.0 kg at 1.24 g/cm3 solid; printed mass about 35 to 45 percent of that at 3 walls / 15 percent, ASSUMED).
- PLA, printed flat with the plate on the bed and the rib up.

**Clearances (MEASURED, measure.txt).**
- Ring plan as a prism against each moving part, which gives the gap at every pose:

| Part | Gap |
|---|---|
| te_support_box_* | 10.00 |
| te_motor_envelope_n23_* | 10.00 |
| te_motor_envelope_n17_* | 17.00 |
| te_head_n23_* | 18.18 |
| all others | larger |

- Against fixed parts: sits on top_guide a/b/c (contact by design). The cap M6 heads are replaced by the longer bolts.

**Access**
- Jackscrew: a vertical D28 cylinder over the screw axis (r 205) has 11.00 clearance to the ring at all three caps (MEASURED). The top journal, bearing pull and upward screw removal stay open.
- The cap and the home switch (s 186 to 207) are uncovered inboard of r 230.
- Taking a cap off means taking out its 4 bolts and lifting that cap piece (2 lap joints).
- The top end still lifts straight out through the lobe slots: support box |u| 36 inside 46, motors v 349 inside 357.83.

**Compared with pd_top_ring.**
- Same lobe bulge, same 6-piece count, same 10.0 minimum gap.
- Difference: the plate sits on the cap tops through the cap bolts, so there is no cup, no skirt round the tower head, no gussets and no M8 rod hold-down.

## Deletions if this goes ahead (references found by grep)

**Sean's column-top ring and the tower wings can be deleted.** Ruling 22 already moved the ring to the tower tops. These items carry them:

- Builders and records:
  - build_parts/tie_ring.py, pd_tie_segment.py
  - tower.py / pd_tower.py (wing boxes, lap inserts)
  - print_plan.py (tie_seg)
  - step8_ratings.py (tie_segment_lap)
  - step86_render.py, step875_render.py
  - parts_cache/step8/tie_segment.*, output/step8/tie_segment.step
  - jig_assembly.FCStd and jig_with_topend.FCStd (tie_seg_1 to 9)
- params:
  - frame_upper.tie_form, tie_segments, tie_plate_r_in/out, tie_ring_thickness, tie_lap, tie_bridge
  - tower.wing, tower.lap_insert_hole
- Tests and probes:
  - tests/test_step8_parts.py (TIE_IDS, TIE_BRIDGE_IDS, tie_segment row, tie_lap_errors)
  - test_step8_saddle.py (tie_segment_lap rating)
  - test_echo_sites.py (frame_upper.tie_plate_r_in)
  - probes probe_step8_parts.py, probe_step8_sweep.py
- Release:
  - bom.md (tie_segment x9; M5 x 20 x12)
  - print_list.md
  - assembly_order.md row 13
  - gen_release.py
- Sean's research/sean/jig_test_plan.md rows 4 and G-16.

All of these except the jig_with_topend links are Sean's files (ruling 1).

**pd_top_ring would be retired:**
- build_parts/pd_top_ring.py
- tests/probes/probe_top_ring.py and render_top_ring_gui.FCMacro
- tests/test_step8_pla.py QUINN_TOP_RING
- release/topend/print_list.md TP-15 / TP-16 and gen_topend_release.py (TOP_RING_MODULE filter)
- output/step8/top_ring_*.step and parts_cache/step8/top_ring_*
- the gameplan entry E and the note to Sean in research/sean/gameplan.md

**New hardware:** 12 x M6 x 70 replace the 12 x M6 x 55 cap bolts.

## Not done
No production build, params, tests or Sean files touched. Cables are not modelled, so the motor lead exit is covered only by the envelope's rear keep-out (te_box.n23_rear_keepout 14, n17 35).
