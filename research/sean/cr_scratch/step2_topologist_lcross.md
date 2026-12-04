## Corrections to the brief

1. **S6-5 link count.** The brief cites "36 lines" (L1 Correction 2). That is the pre-change count: 18 carrier-to-member and 18 block-to-carrier lines. After L1, s6_spec.yaml holds 90 load-cell or carrier link lines: 18 chain occurrences x 5 links (MEASURED, scripts/chains.py). S3 holds 15: chains c, a and b, 5 links each (MEASURED).
2. **S3 plot frame.** S3 plots z_S. The member-c rows draw at z_A + 60.0: cell envelope z_A 911.5 is drawn at 971.5 (MEASURED, artist bbox). Section values below are given in z_A.
3. **TMP and runs.** D:\Unleashed Robotics\_scratch\cutjig\tmp had 2 entries before and 2 after (mpl, system-commandline-sentinel-files) (MEASURED).
   - No check_sketch run, no control run, no write under docs/sketches.
   - One in-process S3 build ran, with no savefig: scripts/s3depth.py, 105 s.
   - The scripts sense.py, chains.py, k8dry.py and s3depth.py, and the crops, are in D:\Unleashed Robotics\_scratch\cutjig\open2\l2t\. MPLCONFIGDIR was that folder's mpl\.
   - No process stopped.

## 1 Verdict

**FIX (3).**

| # | Finding | Measurement |
|---|---|---|
| FIX 1 | S3 r14 draws five regions of the member-c rows solid where they are hidden: behind the far flank of cut column c, and behind the far wall of cut coupling sleeve c. Depth rule (i) counts a sample hidden only inside a drawn cut piece. The interior of a cut hollow body (tube, wrap, bore) therefore reads as see-through. This is the defect L1 Correction 6 names for the carrier web, and it is present in four more rows. | Artists marked _sc_depth False, solid (MEASURED, s3depth.log), in z_A: loadcell_c u -300 to -248, 911.5 to 945.5; loadcell_seat_c u -300 to -248, 891.5 to 911.5; loadcell_seat_leg_c u -272 to -248, 821.5 to 891.5 (the whole row); loadcell_c u -225 to -185, 939.5 to 945.5; loadcell_foot_c u -225 to -185, 945.5 to 955.5. Occluders (DERIVED): the column c far wall at x -26 to -30 spans u -304 to -244, and every cell, seat and leg front face is at x -30 or deeper. The sleeve far wall at x -20 to -21 spans u -226 to -184, and the cell and foot front faces are at x -32 and -35. |
| FIX 2 | L1 deleted the K8 sense predicates of bracket_anchor_a, _b, _c and wrote none on the new rows. Nothing now checks the D1 flank sense of sets a and b, or the stack order of any set. | Pre-change (l1/pre): S1 bracket_anchor_a, _b had [below nut_k, outboard of anchor_k] (4 entries); S2 bracket_anchor_a, _b, _c had azimuth jackscrew.angle[k] (3); S3 bracket_anchor_c had [below nut_c, outboard of anchor_c] (2). Live: 9 entries removed. All 61 load-cell and carrier rows in S1 (14), S2 (22), S3 (13) and S6 (12) carry `sense: []` (MEASURED). Set c's side is caught only by S3 section convention (3) (beyond row in front of the plane). |
| FIX 3 | Nothing checks the two flexure gaps that make the cell measure (Design Note 48 item (1), "the end spacers the beam needs to flex"). The 130 x 30 x 34 envelope row merges cell and spacers. Every drawing shows the foot and the leg top touching the cell over its flex zone. Both pairs are declared C, g_min 0. The fixed-end and free-end senses of the beam are not represented. | Real gaps, DERIVED: foot bottom 945.5 to cell top 939.5 over s 206 to 226 is 6.0; leg top 911.5 to cell bottom 917.5 over s 248 to 272 is 6.0. Drawn: 0 (C, g_min 0, all four sketches). L0 3.2 listed loadcell_spacer_k (two pieces) as a drawn member; L1 Correction 3 folded them into the envelope. A beam drawn reversed (fixed end inner) is the same symmetric envelope and passes every check. |

### FIX 1: closed-outline occluder for cut hollow bodies (S3 section, member c)

**Specification (sign check).** Let a sample (x, u, z) of a beyond row have x < 0. Let R be a cut row whose closed plan outline (outer boundary, bores and tube interiors ignored) meets the line u = const in the depth chord [x_far,R(u), x_near,R(u)]. The sample is hidden by R when all three hold:
- x_near,R(u) >= 0 (R is cut by the plane);
- z lies in R's z band;
- x <= x_far,R(u) + TOL_Z.

A ray from the viewer at +X to such a sample enters R's closed outline and leaves it through R's far face, so it passes through material whatever R's interior holds. This adds clause (iv) to _depth_hidden. Clauses (i) to (iii) stay.

**Dry run** (DERIVED from the stack; plan outlines in the view frame, x = side_c * t, u = -s):

| Row | Front face x | Hidden under (i) + (iv) | Hidden as filed | Change |
|---|---|---|---|---|
| loadcell_c | -32 | u -304 to -244 (column); u -226 to -184 (motor, then sleeve to 945.5) | u -304 to -300, -248 to -244, -226 to -184 below 939.5 | u -300 to -248 (52 x 34 mm) and u -225 to -185, 939.5 to 945.5 (40 x 6) become dashed |
| loadcell_seat_c | -30 (shelf and leg top) | all (u -304 to -248, inside column u) | u -304 to -300 | u -300 to -248 dashed (52 x 20) |
| loadcell_seat_leg_c | -30 | all | none | whole row dashed (24 x 70) |
| loadcell_foot_c | -35 (s 184 to 226), -23 (s 174 to 184) | u -226 to -184 (sleeve) | u -226 to -225, -185 to -184 | u -225 to -185 dashed (40 x 10); u -184 to -174 stays solid |
| bracket_anchor_c (web) | -21 | all (sleeve 939.5 to 975.5, block 975.5 to 1005.5) | deferred, not drawn | can be drawn dashed; closes the L1 Correction 6 deferral |

Visible parts that stay solid: loadcell_c at u -244 to -226 (between column and motor) and u -184 to -174 (inboard of motor and sleeve); loadcell_foot_c at u -184 to -174.

**Remedy.**
- Add clause (iv) to sketch_common._depth_hidden and the HDEP check, applied to the section_class cut rows that have a plan outline (frame_upper_c, coupling_sleeve_c, anchor_c, liftmotor_c).
- Re-run S3 r14. S6 r7 is unaffected: set c is deferred to S3.
- If the harness edit waits, list the five regions in the S3 not_drawn entry with their cause and draw only the visible parts, as was done for the web.
- Controls:
  - Z: S3 at the live tree, the five regions dashed.
  - B: clause (iv) off. It fires on the five regions.
  - Red-first: on the pre-change code the B reads clean, because HDEP checks the drawing against the same rule (i).
- Owner: The Engineer; the Software Engineer reviews the clause and the control.

### FIX 2: K8 sense predicates for the load-cell sets

**Specification.**
- Flank sense (D1 A: b clockwise, a counter-clockwise, c clockwise) as a plan azimuth: the drawn centroid azimuth equals jackscrew.angle[k] + d_k atand(t_c / s_c), with d_b = -1, d_a = +1, d_c = -1 written as the literal sign of the ruling. The predicate does not read loadcell.side, so it checks the key against the ruling.
- Stack order as z senses: web above foot, foot above cell, cell above seat, seat above leg.

**Rows (S2, every member):**
- loadcell_k: `{pred: azimuth, expr: "jackscrew.angle[i] <d_k> atand((loadcell.t_in + loadcell.t_out) / (loadcell.s_in + loadcell.s_out))", tol_deg: 0.1, source: 'cell flank, Design Note 48 addendum D1 A'}`
- bracket_anchor_k: `{pred: azimuth, expr: "jackscrew.angle[i] <d_k> atand((loadcell.web_t[0] - loadcell.web_pad + loadcell.web_t[1]) / (loadcell.web_s[0] + loadcell.web_s[1]))", tol_deg: 0.1}`

**Rows (S1 a, b; S3 c with `axes: section`):**
- bracket_anchor_k: `{pred: below, of: nut_k}` (restores the deleted S1 entry; S3 has no web in the section).
- loadcell_foot_k: `{pred: above, of: loadcell_k}`
- loadcell_k: `{pred: above, of: loadcell_seat_k}`
- loadcell_seat_leg_k: `{pred: below, of: loadcell_seat_k}`

**Dry run.** The azimuth predicates were evaluated on the spec plan polygons with sketch_common.centroid and _key_index (MEASURED, scripts/k8dry.py):

| Row | Centroid azimuth | Expression | Live | loadcell.side flipped in the row |
|---|---|---|---|---|
| loadcell_b | 18.875 | 18.875 | pass | 41.125, fires (22.251) |
| loadcell_a | 161.125 | 161.125 | pass | 138.875, fires (22.251) |
| loadcell_c | 258.875 | 258.875 | pass | 281.125, fires (22.251) |
| bracket_anchor_b | 22.222 | 22.222 | pass | 37.778, fires (15.555) |
| bracket_anchor_a | 157.778 | 157.778 | pass | 142.222, fires (15.555) |
| bracket_anchor_c | 262.222 | 262.222 | pass | 277.778, fires (15.555) |

The z senses (DERIVED from the z_rules, centroid z_A): web 972.0 > foot 950.5 > cell envelope 928.5 > seat 901.5 > leg 856.5.

- Controls:
  - B1 flips loadcell.side[0] in the loadcell_b row. It fires 1.
  - B2 swaps the loadcell_c and loadcell_seat_c z_rules. It fires in S3.
  - Red-first: on the live specs both B rows read clean, because no predicate exists.
- The clamp head's far-flank sense (head pieces at side*t -36.9 to -30) needs a piece-level selector for plan pieces, which K8 has only for section_true pieces. The clamp rows declare N against frame_upper_k and the seat leg, so K7 also allows a head drawn inside the leg. NOTE, harness item; no FIX.
- Owner: The Engineer (rows), the Software Engineer (controls).

### FIX 3: flexure-gap and beam-end premise gate

**Specification.** These are sign checks on the overlay, DERIVED. The gate is the formal statement of "single-point beam: load in at the free end, out at the fixed end, flexure unsupported between".

| Clause | Expression | Live value |
|---|---|---|
| g1 free spacer fills foot to cell | loadcell.foot_z[0] - loadcell.cell_z[1] - loadcell.spacer[2] = 0 | 945.5 - 939.5 - 6 = 0 |
| g2 fixed spacer fills cell to shelf | loadcell.cell_z[0] - loadcell.seat_shelf_z[1] - loadcell.spacer[2] = 0 | 917.5 - 911.5 - 6 = 0 |
| g3 flex gaps exist | loadcell.spacer[2] > 0 | 6 |
| g4 free end inner, under the foot | foot_s[0] <= s_in and s_in + spacer[1] <= foot_s[1] | 174 <= 174; 206 <= 226 |
| g5 foot clear of the fixed end | (s_out - spacer[1]) - foot_s[1] > 0 | 272 - 226 = 46 |
| g6 fixed end outer, on the shelf | seat_shelf_s[0] <= s_out - spacer[1] and s_out <= seat_shelf_s[1] | 272 <= 272; 304 <= 304 |
| g7 seat clear of the free end | seat_leg_s[0] - (s_in + spacer[1]) > 0 | 248 - 206 = 42 |
| g8 end holes inside their spacers | s_out - max(hole_from_end) >= s_out - spacer[1]; s_in + max(hole_from_end) <= s_in + spacer[1] | 279 >= 272; 199 <= 206 |
| g9 cable at the fixed end | cable_s >= s_out | 306 >= 304 (S2-9 already reads this) |

Free flexure length (s_out - spacer[1]) - (s_in + spacer[1]) = 66, which matches L0 2 (1) (DERIVED).

- **Remedy.** Add the gate as a check in checks_s2.py beside S2-8 to S2-10, or as a K2 premise, with the reason naming each clause.
  - B1: foot_z[0] 939.5 (gap closed). Fires g1, g3-path.
  - B2: foot_s [174, 280] (foot over the fixed end). Fires g5.
  - B3: seat_shelf_s [174, 206] (beam reversed). Fires g6, g7.
  - Red-first: the check is absent.
- **NOTE, next S1/S2 revision.** Draw the two spacers as rows, as L0 3.2 listed. Then K7 measures foot to cell body and seat to cell body at 6.0, with G g_min set by the Designer (cell deflection 0.3 ASSUMED, L0 2 (2)). The S6-5 chains then gain the spacer links: 18 occurrences x 2 lines.
- **Owner.** The Engineer (check), the Software Engineer (controls), the Designer (g_min at the redraw).

## 2 TP rows for the changed parts

Frame: ASSEMBLY.md, right-handed. theta is counter-clockwise from +X seen from +Z. Per screw k, the screw frame is s radial along jackscrew.angle[k], with t-hat = (-sin theta, cos theta), so +t is counter-clockwise. The plan point is s (cos, sin) + t t-hat, which is the form every row expression uses. The index map is b 0 (30 deg), a 1 (150), c 2 (270). Values are MEASURED by evaluating the live row expressions (scripts/sense.py) unless tagged.

| TP | Part(s) | Sense / half-space statement | Sign check and value | Result |
|---|---|---|---|---|
| TP2L-1 | all load-cell rows, S1, S2, S3, S6 | Every jackscrew.angle[i] and loadcell.side[i] index in a row equals its member letter | 0 mismatches over the 61 load-cell and carrier rows | holds. NOTE: a K2 lint for this would make an index slip unrepresentable |
| TP2L-2 | loadcell.side vs D1 A | side[k] x guide.rail_side[k] = (+1, +1, -1) for (b, a, c): a and b on the rail flank, c on the rail-free flank | [-1, 1, -1] x [-1, 1, 1] = [+1, +1, -1] (DERIVED) | holds |
| TP2L-3 | sets a, b vs operator sector (45 to 135) | side[k] x sign(90 - theta_k) < 0 (cell away from the sector) | b: -1 x +1 = -1; a: +1 x -1 = -1 (DERIVED). Cell corner azimuths b 10.42 to 23.99, a 156.01 to 169.58 | holds. NOTE: L0's table gives b up to 24.4; that value belongs to the seat corner (s 304, \|t\| 30). The cell reaches 23.99 |
| TP2L-4 | carrier web bracket_anchor_k | Pad face on the block flank of the cell side: side*t in [21, 35], s 184 to 226 = block s 205 +- 21 | side*t 21.0 to 35.0, s 184.0 to 226.0 for a, b, c (S1, S2, S3 inset, S6) | holds |
| TP2L-5 | carrier foot loadcell_foot_k | Foot on the cell side and above the cell: side*t in [23, 62]; z 945.5 to 955.5 | two pieces: side*t 35 to 62 at s 174 to 226; 23 to 35 at s 174 to 184 (web notch excluded); z 945.5 to 955.5 | holds |
| TP2L-6 | web\|foot one_body | Pieces share faces and do not overlap | faces t = side*35 (s 184 to 226) and s = 184 (side*t 23 to 35); overlap area 0 (the foot polygon excludes the web region) | holds |
| TP2L-7 | cell envelope loadcell_k | side*t in [t_in, t_out] = [32, 62], 2 off the column flank at 30; s 174 to 304, outer end flush with the column outer face | side*t 32.0 to 62.0, s 174.0 to 304.0, all members; c at x -62 to -32 | holds (envelope; FIX 3) |
| TP2L-8 | seat loadcell_seat_k + leg | Leg face on the near flank: side*t = 30 (cell side); shelf side*t 30 to 64 | leg side*t 30 to 50, s 248 to 272, z 821.5 to 891.5; seat top band (leg top + shelf s 272 to 304) z 891.5 to 911.5 | holds. The seat clamps to the cell-side (near) flank of column k. For a and b that is the rail flank, below the rail start 995.64 (84.14 clear). For c it is the clockwise, rail-free flank |
| TP2L-9 | seat\|leg one_body | Leg top band of the seat row over the leg row, face at z 891.5 | same plan (s 248 to 272, side*t 30 to 50), z touch 891.5 | holds |
| TP2L-10 | clamp rows (upper, lower) | Head and washer on the far flank, -side*t in [30, 36.9]; shank through the far wall (-side*t 26 to 30); sleeve from the far wall inner face to the near face (side*t -26 to 30); bolt end in the leg (side*t 30 to 48.4 = 80 - 30 - 1.6, 1.6 inside the leg face at 50) | as stated for a, b, c (DERIVED: under-head -31.6 + 80 = 48.4) | holds. NOTE (FIX 2): no predicate guards the head sense, and the N entries admit a flipped head |
| TP2L-11 | clamp z bands | Upper bolt 896.5 in the seat top band (leg top), lower 836.5 in the leg | upper washer band 888.5 to 904.5 against the seat 891.5 to 911.5 and the leg to 891.5 (both N, declared); lower 828.5 to 844.5 inside the leg | holds |
| TP2L-12 | far-flank heads vs neighbours | a: heads on the clockwise face, the park-pin lug face; b: counter-clockwise face; c: counter-clockwise (rail) face | a heads top 904.5 to lug bottom 985.34 at capture_end, 80.84; c heads to descent cleat 965.64, 61.14; c heads to rail bottom 995.64, 91.14 (DERIVED) | holds |
| TP2L-13 | anchor cartridge isolation | The only C/N pair from {anchor, lift motor, coupling, sleeve} to a frame part is via bracket_anchor_k | 0 other C/N pairs in S1, S2, S3, S6 (MEASURED). The top guide is radial only (S3 label) | holds: the cell is the sole vertical path (Design Note 48 purpose; item (5) lateral location by the cell bolts) |
| TP2L-14 | S6-5 chains, 18 occurrences | Path anchor_k > web > foot > cell > seat > frame_upper_k, contiguous, each link's second id = the next link's first, joined to the neighbouring links | weight a, b, c; stall_down a, b; stall_up c; lateral c (moment); landing_a/_b/_c a, b; park_pin_down a, b; park_pin_up a, b, c: all contiguous and continuous; ends join anchor_bearing_k or screw_k and frame_upper_k > foot_plate_k (or ring for the landing parallels) | holds (90 lines) |
| TP2L-15 | S6-5 certifiers | a, b: S1 and S2 record pairs; c: S2 only (S1 does not draw set c) | as filed; S6 r7 28 / 28 against the dry-run accept folder | holds |
| TP2L-16 | link senses, compression chains (weight, stall_up, park_pin_up, lateral) | Anchor pushed down: foot on the free spacer, cell on the fixed spacer, faces bear; clamp and carrier bolts in shear | kind fastened (sense-neutral by construction) | holds |
| TP2L-17 | link senses, tension chains (stall_down a, b; landing_*; park_pin_down) | Anchor pulled up: free-end 2 x M6 x 30 (heads on the foot top) and fixed-end 2 x M6 x 40 (heads under the shelf) in tension, faces unload; clamp friction and carrier bolts in shear | kind fastened; the link notes and neighbour sources describe the compression faces only | holds. NOTE: add "stall down: the end M6 in tension, faces unload" to the two cell links in the S3 chains and the S6 tension chains (the anchor\|anchor_bearing link already states its sense) |
| TP2L-18 | S6 stall_down member c | screw_c > frame_upper_c is one face_record certified by "S3 record S3-3 segment anchor_locknut_c to frame_upper_c" | the S3 chain c holds the five load-cell links (declared off-plane) inside that segment | holds |
| TP2L-19 | S3 section handedness and depth | Viewer at +X: right = (-X) x Z = +Y; set c at x = side_c*\|t\| < 0 is beyond; heads at x +30 to +36.9 in front, omitted | u = y; cell x -62 to -32; sleeve and clamp bolts cross x = 0 (x -30 to 26), cut square to their axis (L1 Correction 6 holds) | holds |
| TP2L-20 | S3 hidden/visible, member c | Hidden by a closed cut outline in front | five regions drawn solid where hidden | FIX 1 |
| TP2L-21 | S3 carrier web c deferral | Wholly hidden: web u -226 to -184, z 945.5 to 998.5 inside sleeve (939.5 to 975.5) plus block (975.5 to 1005.5) | covered in full (DERIVED) | holds; drawable dashed after FIX 1 |
| TP2L-22 | S2, S3 inset, S6 inset plan handedness | Seen from +Z: +X right, +Y up, theta counter-clockwise | S2 title and the inset axes; set c at x < 0 below the axis, b set clockwise of 30 (toward lower right), a mirror | holds |
| TP2L-23 | a / b mirror | Set a = set b reflected in x = 0 (theta 150 = 180 - 30, side_a = -side_b) | every a vertex x = -(b vertex x), y equal (MEASURED, all rows) | holds |
| TP2L-24 | carrier web \| coupling sleeve (S1, S3) | Real web face at side*t 23, 2.0 off the sleeve face 21 | drawn 0 (pad envelope over the full web height), relieved G g_min 0 | NOTE: premise unchecked. Premise check: loadcell.web_t[0] - liftmotor.coupling_sleeve_side / 2 = 2.0 > 0, or a pad row split at z 975.5 |
| TP2L-25 | foot \| cell, leg top \| cell flex zone | 6.0 gaps at both ends; free end inner under the foot, fixed end outer on the shelf | drawn 0, C g_min 0 | FIX 3 |
| TP2L-26 | transmitter box | Plate top, theta 270 side: x 130 to 210, y -300 to -270, z_A 12 to 62 | evaluated polygon as stated; S2-10 20.00 to the nearest through feature (record) | holds |

## 3 K8 predicates the changes touch

1. **Removed.** bracket_anchor sense in S1 (below nut, outboard of anchor), S2 (azimuth jackscrew.angle[k]) and S3 (below nut_c, outboard of anchor_c): 9 entries. The carrier no longer satisfies "outboard" or the screw azimuth, so the old predicates had to go. Their replacements are missing (FIX 2).
2. **Generic extent checks added.** The K8 totals rose (S1 602 to 634, S2 370 to 433, S3 inset 100 to 144, S6 inset 357 to 396; MEASURED, records). These are per-row projected-extent checks. They compare the drawing with the row, and they cannot see a row that disagrees with the D1 ruling.
3. **Section convention (3) for set c.** "Beyond row reaches in front of the plane" fires if side[2] flips. It is the only live sign check on a load-cell flank.
4. **Depth convention (HDEP).** This is K8's depth rule. It judges the drawing by rule (i), the same rule the renderer uses, so it cannot see FIX 1.

## 4 Hand values checked (my value beside the source)

| Quantity | Mine | Source |
|---|---|---|
| foot top to descent-arm bottom | 965.64 - 955.5 = 10.14 (DERIVED) | 10.14 (L0 2 (5)) |
| carrier top to nut-housing bottom, capture_end | 1016.34 - 998.5 = 17.84 | 17.84 (L0) |
| cell to motor body | 32 - 21 = 11.0 | 11.0 (L0) |
| seat leg corner to motor/sleeve corner | hypot(22, 9) = 23.77 | 23.77 (L0b 1.6) |
| free flexure length | 272 - 206 = 66 | 66 (L0 2 (1)) |
| clamp bolt end inside the leg face | 50 - 48.4 = 1.6 | 1.6 (L0b 1.1) |
| cell centroid azimuth offset | atand(94 / 478) = 11.126 deg | drawn 18.875 / 161.125 / 258.875 (k8dry) |
| cell corner azimuth max, b | 30 - atand(32 / 304) = 23.99 | 24.4 (L0 table; seat corner 24.36) |
| load-cell link lines, S6 | 18 x 5 = 90 | 36 (brief, pre-change) |

## 5 Gameplan lines to change

none
