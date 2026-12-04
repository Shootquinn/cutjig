## Corrections to the brief

1. S4 r7 has no changed part (step2_engineer_rdraw.md 1.3; S4 spec unchanged since the pre-redraw copy, 0 diff lines MEASURED). The TP rows below cover S1 r15, S2 r15, S3 r13, S6 r6.
2. Scope read: every row added or changed since the accepted specs (2.R R1, R1b and the redraw), from the pre-2.R copies in _scratch/cutjig/open2/r1/pre/ and the pre-redraw copies in r2/pre/. Values come from check_stack.evaluate_spec on the live overlay (MEASURED, scripts under _scratch/cutjig/open2/r3t/scripts/) and from the wip records.
3. TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before, 2 after (mpl, system-commandline-sentinel-files) (MEASURED). No check_sketch run and no control run. No process stopped.

## 1 Verdict

**FIX (3).**

| # | Finding | Measurement |
|---|---|---|
| FIX 1 | park_pin_lug plan piece is non-convex in S1, S2 and S6. The plan K7 path and the K8 plan extents read every plan_poly piece as convex. | is_convex False; the cross product changes sign at the vertex (s 225, t -60). The convex half-plane test sc._inside puts the foot point (s 200, t -70) outside the lug, and the ray cast puts it inside (MEASURED). |
| FIX 2 | The S6-VERD identity line "[inset_plan] swept capture_end..park/ring\|park_pin F ... overlap 46.582 mm2" records an overlap that does not exist. step2_engineer_rdraw.md Correction 1 and item 4.3 give the wrong cause ("pin drawn engaged"). | For the same swept pair, the K7 of record gives F at 27.449 mm, exact (MEASURED, wip/s6_checks_r6.json). The engaged pin tip is at r 257.449 (DERIVED). That is outside the ring rim r_base 230, 27.449 clear, and inside lobe_r_out 262. A disk of r 262 overlaps the pin by 50.27 mm2 (DERIVED); the recorded 46.582 is that disk drawn as a polygon. |
| FIX 3 | The pad b and pad c texts contradict the overlay. Three drawn S2 labels read "descent stop (one pad) r 200". | descent.pad_theta [4, 176, 296] (MEASURED, overlay). s2_spec l.845 and s6_spec l.2698 have descent_stop_b "at descent.pad_theta[0] 176 (one pad ...)", but the value is 4. s2_spec l.865 and s6_spec l.2714 have descent_stop_c "pad_theta[2] 176", but the value is 296. s2_spec l.833, 853 and 873 have the label "descent stop (one pad) r" (MEASURED; drawn three times in wip/s2_plan_r15.png). |

### FIX 1: split the park-pin lug into convex pieces

The lug plan_poly has 6 vertices, in member-a local coordinates (s, t): (195, -40), (274, -40), (274, -60), (225, -60), (225, -80), (195, -80). That is an L: the leg plus the widened foot (lug_foot_s_out 225, Designer R1d 2). It is the only non-convex plan piece in the five specs at any pose (S1, S2, S6: park_pin_lug piece 0; S3, S4: none; MEASURED, scripts/convex.py).

- **What the code assumes.** sketch_common.plan_outline says its pieces are convex. The side-view _assess_pair refuses a non-convex piece (l.3191, "split it in the spec"). The plan-view _plan_judge / outline_measure has no such guard. min_distance and _inside are convex-only.
- **Today's values are right by luck.** lug|ring z-contact area 1069.563 mm2 (MEASURED, S2 K7) equals L ∩ (r <= 230) 1068.6 mm2 on a 0.25 mm grid (DERIVED). No neighbour sits in the notch (s 225 to 274, t -60 to -80).
- **New rows (S1, S2, S6 park_pin_lug plan_poly).** Two pieces:
  - leg: (lug_s_in, lug_t_in), (lug_s_out, lug_t_in), (lug_s_out, lug_leg_t_out), (lug_s_in, lug_leg_t_out);
  - foot: (lug_s_in, lug_leg_t_out), (lug_foot_s_out, lug_leg_t_out), (lug_foot_s_out, lug_t_out), (lug_s_in, lug_t_out).

  Each is mapped through jackscrew.angle[1] as the filed expressions are.
- **Dry run** (sketch_common functions on the split pieces; MEASURED, inline script):

| Quantity | Split pieces | Filed L |
|---|---|---|
| is_convex | True, True | False |
| area (mm2) | 2180.000 | 2180.000 |
| lug\|park_pin_block distance, overlap | 10.000, 0.000 | 10.000, 0.000 (pair_measure_nonconvex) |
| lug\|frame_upper_a distance, overlap | 10.000, 0.000 | 10.000, 0.000 |
| lug\|park_pin overlap (declared N: engagement 20 x D16) | 320.0 mm2 | — |

- **Make it unrepresentable.** Add a premise lint: every plan_poly piece outside groove_rows is convex (K2 or a K7 premise). Z: the live specs after the split. B: the filed 6-vertex lug, which fires 1. It must show red first: on the pre-change code it reads clean.
- **Owner.** The Engineer (rows and lint); Software Engineer (control).

### FIX 2: the S6-VERD ring|park_pin identity line and its cause

- **Run of record.** wip/s6_checks_r6.json K7 swept capture_end..park:
  - ring|park_pin: F, 27.449, exact;
  - ring|park_pin_block: F, 55.616, exact.

  S2 r15 gives the same 27.449 and 55.58 (MEASURED).
- **Hand value.** The engaged tip is at s 254, t -42 to -58 (park_pin.t -50, d 16). It sits at r 257.449 to 260.538 and theta about 139.8, with no lobe there (DERIVED). The ring plate edge at that azimuth is ring.r_base 230, so the plan clearance is 27.449 (DERIVED). This matches the record to the third decimal.
- **The identity line.** It reads an outline about r 262, which is ring.lobe_r_out. The s6_spec ring row carries `depth: [-ring.lobe_r_out, ring.lobe_r_out]` and no plan section. s6_ring_gear.py draws the ring in the inset as the annulus to r_base (l.346). The fixture path that writes s6_verd_issues.json judges a circumscribing r 262 disk.
- **What follows.**
  - The pin drawn engaged at every pose is not what causes the overlap.
  - The withdrawn-pin sense is carried by S6-14: tip s 286 >= lug_s_out 274 + 10 at every pose, and inside the block (284 < 286 < 304) (DERIVED).
  - rdraw item 4.3 options (a) and (b) are not needed to clear this line.
- **Remedy.**
  - The s6_live / S6-VERD path reads the ring's plan outline from the row as the K7 of record reads it (annulus to r_base, lobes as ring_lobe_a/b/c rows).
  - Re-write s6_verd_issues.json without the line.
  - Restate rdraw Correction 1 and item 4.3 with the 27.449 measurement.
  - B, red first: the ring outline replaced by the r 262 disk brings back the overlap at about 46.6 mm2.
- **Owner.** The Engineer with the Software Engineer.

### FIX 3: pad texts

New text:
- s2_spec l.833, 853, 873 label: `descent stop pad r`.
- descent_stop_b shape (s2 l.845, s6 l.2698): "at descent.pad_theta[0] 4 (pad b, member b; Design Note 46 D5 B)".
- descent_stop_c shape (s2 l.865, s6 l.2714): "at descent.pad_theta[2] 296 (pad c, member c; Design Note 46 D5 B)".
- descent_stop (pad a) shape (s2 l.825, s6 l.2682): replace "(one pad, Sean STOP S2-A, Design Notes 27 ...)" with "(pad a of three, Design Note 46 D5 B)".

These are text only. No value or geometry moves. Owner: The Engineer.

## 2 TP rows for the changed parts

Frame: ASSEMBLY.md, right-handed. theta is counter-clockwise from +X seen from +Z. Member-a local frame for the park pin: s radial along theta 150; t tangential, positive counter-clockwise; -t is the clockwise (sector-facing) face (overlay park_pin comment). Values are MEASURED from the live stack unless tagged.

| TP | Part(s) | Sense / half-space statement | Sign check and value | Result |
|---|---|---|---|---|
| TP2R-1 | descent_stop_b, _c (+ posts, arms) | Pad azimuth = jackscrew.angle[k] + descent.pad_offset_deg x guide.rail_side[k], index map b 0, a 1, c 2 | b 30 - 26 = 4; a 150 + 26 = 176; c 270 + 26 = 296 (DERIVED); drawn centroid azimuths on the keys (S2-7 pass, wip/s2_checks_r15.json) | holds |
| TP2R-2 | descent_arm, _b, _c | Arm on the member face toward its pad: sign(t of the arm cleat) = sign(pad theta - member theta) | cleat t +30 to +80.9 for a (pad +26); mirror, t -30 to -80.9, for b (pad -26); +30 to +81 for c (pad +26) (DERIVED from stack corners) | holds |
| TP2R-3 | pad stack, all three | Each upper part on the lower face; ring underside on the pad top at capture_end | arm top 1045.64 = post bottom; post top 1073.34 = pad bottom; pad top 1085.34 = ring underside at capture_end (z_S) | holds |
| TP2R-4 | pad set | Axis inside the pad triangle ("closes by geometry"): the three edge cross products have one sign | holds. Axis to the a–b chord 14.474 mm, to b–c 172.03, to c–a 103.75. Static shares with the resultant on the axis: a 0.480, b 0.448, c 0.072 (DERIVED). NOTE: c carries 7.2 % of a centred landing. The one-pad bound (S6-13) governs the ratings | holds |
| TP2R-5 | ring\|descent_stop_c (S1) | No S1 C entry: pad c projects into the cut-away bore band | pad c x 69.698 to 112.226 against ring pieces \|x\| >= 130: 17.774 (DERIVED; rdraw 17.77) | landing asserted in S2 (ring C), S1-8 and S6 landing_c; accepted |
| TP2R-6 | foot_plate_a, _b, _c; frame_upper_a, _b, _c; foot bolts | Plate on the base plate top; member on the plate top; heads on the plate top | base plate top 72 = plate bottom; plate top 82 = member z_min = head bottom (z_S). Member c over the notch (\|x\| < 35, y < -239): plate c y -304 to -174 bridges it; bolts c at \|x\| >= 53.5, 18.5 outside the notch edge | holds |
| TP2R-7 | foot bolt groups a, b | Rows +-60 / +-90 about the member centre y; columns +-15 about the end-member centre x -232 / +232 (5.29 off the member centre x 237.29, filed) | heads y 70.5 to 83.5 and 190.5 to 203.5 against tube corners y 96 / 178: 12.5 clear (DERIVED) | holds |
| TP2R-8 | park_pin, park_pin_lug, park_pin_block | Pin axis radial along s on the -t face. Engaged tip inward of the lug outer face; withdrawn along +s | pin s 254 to 304, t -42 to -58 (theta 139.8, clockwise of 150). Engagement 274 - 254 = 20. Withdrawn tip 254 + 32 = 286. Lug band s 195 to 274, block 284 to 304: 274 < 284 < 286 < 304. Enable trip 274 + 10 = 284 > lug band, window 0 (S6-14 MEASURED) | holds |
| TP2R-9 | park pin z | Pin band inside the lug and block bands at park | pin 1832.34 to 1848.34 inside lug 1820.34 to 1860.34 and block 1820.34 to 1860.34; lug top = ring underside 1860.34 at park | holds |
| TP2R-10 | park_pin_lug | Lug plan piece convex | is_convex False | FIX 1 |
| TP2R-11 | park_pin_lug, operator sector | Lug foot corner azimuth against the sector edge 135 | corner (s 195, t -80) at theta 127.69 (DERIVED), 7.31 inside the sector. The lug moves; it is in the S2-5b strike list at load (1820.34 to 1860.34). The block corners are at theta >= 137.11 (fixed) | NOTE, covered by S2-5b |
| TP2R-12 | gear_guard_1, _3 \| stop_sleeve_a, _b; gear_guard_2 \| stop_sleeve_c (K7 relief, DN 47 addendum (b)) | Relief premise as a per-pose sign check: lower bound >= seed 10 at every pose except where the ring stands at the park height | load 6.655, park 6.655 (ring at park at both); start z gap 19.0; capture_end 669; swept capture_end..park 6.655 / 6.662 (S2 exact). The plan distance is the same at every pose, so the bound never drops below 6.655 (S1, S2 records) | holds. NOTE: the premise text says "only at park". It also applies at load, where the ring is parked |
| TP2R-13 | gear_guard_2 \| ring (S1) | C changed to F in S1 (projection: band x +-124.518 over the cut bore band, open 5.482 = 130 - 124.518) | C fastened in S2 (z-contact 548.106 mm2) and S6 (548.106) | accepted; certified in plan |
| TP2R-14 | hood_23c (S6 section_full) | U cut on the theta 90 radial, open inboard; u = +r at theta 90 | section_u u 257.83 to 338.33, inside the x = 0 plan chord 257.83 to 348.33. Top wall 1172.94 to 1174.44 z_S = motor top + 3 + 1.5; end wall 336.83 to 338.33 = motor r_out 333.83 + gap 3 | holds. NOTE: the outboard foam (r 338.33 to 348.33) is omitted without a not_drawn entry |
| TP2R-15 | camera (S6) | On the stabilizer underside, u < 0 at theta 270 | z 293.34 to 323.34 z_S (top = stabilizer underside); u -165 to -140 | holds |
| TP2R-16 | gear_guard_2 cut (S6, S3) | Chord section at theta 270, u < 0 | section_u -173.338 to -171.345 = the x = 0 chord of the plan pieces (exact); z ring_top to ring_top + 120 | holds |
| TP2R-17 | coupling_sleeve_c, foot_plate_c, frame_upper_c (S3) | u < 0 at theta 270. Member c stands on plate c | sleeve walls u -226 to -225 and -185 to -184, inside the circumscribed chord -234.70 to -175.30. Plate c u -304 to -174, z_A 12 to 22. Member c walls from z_A 22 | holds |
| TP2R-18 | hanger struts (S6 Axes 2) | Front / beyond / crossing x = 0, viewer at +X | 330_30 x 99.129 to 225.631 (front, omitted); 210_150 x -225.631 to -99.129 (past -60, omitted); 90_30, 90_150 cross at the top node (x to +-19.461); 210_270, 330_270 cross at the bottom node (+-2.654) | holds. NOTE: the not_drawn reason text gives "97 to 228" and "-228 to -102", 2.13 / 2.37 off the stack |
| TP2R-19 | hanger struts (S1 polygon outline) | Projected tube band of half-width OD/2 about the projected axis, clipped to the plan x band by the node z band | The clip is not a containing outline at the ends. The true end-disc x half-extent is R sqrt(1 - u_x^2): 23.83 (90_x), 24.00 (210_150, 330_30), 23.25 (x_270). The plan-strip x half-extent is 19.46, 22.11, 2.65. Deficit 4.37, 1.89, 20.59 mm. z overrun of the square-cut end disc 6.59 mm (DERIVED) | NOTE: the node regions are deferred (clevis tabs not drawn). Re-certify the strut-end K7 pairs when the joint rows land |
| TP2R-20 | landing_a, _b, _c chains | Link senses | Pad member pushed down: foot plate \| base plate face_record (compression). Far member pulled up through its screw: foot bolts in tension (declared slot nuts). Parallels end on the main path; moment branch biaxial (_bolt_tmax Mx, My) | holds |
| TP2R-21 | park_pin_down, park_pin_up chains | Link senses | down: member a pushed at the block, foot a compression; members b, c pulled up, bolts in tension. up: member a pulled up, foot a bolts in tension; members b, c pushed down, feet in compression; base plate \| frame compression on both paths. lug\|pin and pin\|block are pose park | holds |
| TP2R-22 | plan and section handedness | S2 plan +X right, +Y up, theta counter-clockwise (screw a at 150 upper left). S6 C-C and S3 A-A viewer at +X: right = d x up = (-X) x Z = +Y. S1 viewer at -Y: (+Y) x Z = +X | hood (theta 90) at u > 0; screw c, camera, guard 2 at u < 0 | holds |

## 3 K8 predicates the changes touch

1. **section_u agreement (S6 hood_23c, gear_guard_2, camera; S3 gear_guard_2, coupling_sleeve_c, foot_plate_c).**
   - Every cut piece agrees in sign and in band with the x = 0 chord of the row's plan outline (TP2R-14 to -17; scripts/secu2.py).
   - These rows carry `sense: []`. K8 section_u_issues compares the drawing with section_u only. The hood's section_u writes r as +u, which holds only while its place theta (pinion.angle[0]) is 90.
   - NOTE: add K8 side predicates: hood_23c sign +1; camera, gear_guard_2 (S6, S3), coupling_sleeve_c and foot_plate_c sign -1. That brings these rows to the S3 practice (frame_upper_c side -1).
2. **Struts leave S6 section_full (deferred).** Convention (4) omitted is satisfied for 330_30 and 210_150. The four crossing struts are a named deferral (TP2R-18).
3. **gear_guard_1 beyond rows (S3, S6) deferred** behind the sloped pinion c cut edges (rdraw item 4.1).
4. **S1 strut polygons.** The K8 projected extent and the drawn band use the same clip, so K8 cannot see TP2R-19.

## 4 Inputs to the Engineer's items 4.1 to 4.3

- **4.1 (beyond rows behind sloped cut edges).**
  - Specification: a point p = (u, z) of a beyond piece is hidden iff it lies inside some occluder piece O whose depth band is nearer the viewer. For a convex occluder O this is a sign check: cross(q_i - p_i, p - p_i) has the orientation sign of O for every edge.
  - The exact region split is hidden = piece ∩ (∪ O) and visible = piece \ (∪ O). Clip the beyond piece by each convex occluder (Sutherland-Hodgman with a convex clipper is exact). The visible part is the complement within the piece.
  - HDEP samples then agree by construction.
  - Z: S3 and S6 gear_guard_1 drawn as beyond. B: one hidden region drawn solid.
- **4.2 (tube strut cut at a node).**
  - The plane x = 0 cuts a hollow tube of axis unit u (u_x != 0) in an elliptical annulus: outer semi-axes R and R / |u_x|, inner R - 4 and (R - 4) / |u_x|. It is truncated by the end-disc plane at the node.
  - For 90_30: u_x 0.1615. The cut region runs 147.5 mm along the axis from the node, R sqrt(1 - u_x^2) / u_x (DERIVED).
  - Section form: that truncated half-annulus is cut (steel hatch). The tube beyond is split by depth as in 4.1.
- **4.3 (park pin at park only).**
  - Neither (a) nor (b) is needed for the recorded line (FIX 2).
  - The drawn engaged pin with lug|pin N carries no K7 test. The withdrawn sense is S6-14's sign check (tip s - lug_s_out >= switch_withdrawn_clear at every pose, tip inside the block). That is the formal specification.
  - Keep the pin drawn engaged.

## 5 Hand values checked (my value beside the source)

| Quantity | Mine | Source |
|---|---|---|
| pad c to the S1 ring pieces | 17.774 (DERIVED) | 17.77 (rspec, R1) |
| guard 2 band end to the ring bore band (S1) | 130 - 124.518 = 5.482 (DERIVED) | 5.482 (rdraw) |
| lug\|ring contact area | 1068.6 at 0.25 grid (DERIVED) | 1069.563 (S2 K7) |
| ring\|park_pin swept plan distance | 27.449 (DERIVED) | 27.449 (S6, S2 K7) |
| pin \| r 262 disk overlap | 50.27 (DERIVED) | 46.582 (S6-VERD line) |
| enable trip / lug band / window | 284 / 195 to 274 / 0 (DERIVED) | 284 / 195 to 274 / 0 (S6-14) |
| withdrawn tip | 286 (DERIVED) | 286 (overlay switch_cam text) |
| pad_member_offset | sqrt(122.5^2 + 30.3^2) = 126.19 (DERIVED) | 126.22 (overlay, ASSUMED) |
| relief pair least distance | 6.655 / 6.662 | 6.655 / 6.662 (S2 K7); Sean's ruling text "6.0" |
| strut node x reach | 19.461 / 2.654 | 19.46 / 2.65 (S6 not_drawn reason) |

## 6 Gameplan lines to change

none
