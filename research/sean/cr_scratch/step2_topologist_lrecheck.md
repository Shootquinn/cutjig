## Corrections to the brief

1. **TMP and runs.** D:\Unleashed Robotics\_scratch\cutjig\tmp had 2 entries before and 2 after (MEASURED). No check_sketch run, no control run, no write under docs/sketches. Three in-process reads against the live tree: k8dry.py (azimuth senses), webfoot.py (carrier plan extents, S1, S2, S6) and s3depth.py (S3 build, no savefig). Scripts and logs are in D:\Unleashed Robotics\_scratch\cutjig\open2\l4t\. The control results quoted come from the Engineer's l3/logs/sel.log and red_l3.log. No process stopped.
2. **S3 plot frame.** S3 plots z_S = z_A + 60.0 for the member-c rows (as in my 2.L review). The depth pieces below are given in z_A.

## 1 Items I raised

| # | Status | Evidence |
|---|---|---|
| FIX 1 closed-outline occluder | **CLOSED** | sketch_common._depth_hidden clause (iv) matches the specification: x_near >= -TOL_Z, z in band, x <= x_far + TOL_Z. It applies to cut prism and plate rows with an exact outline. S3 live (MEASURED, s3depth.log, z_A): loadcell_c is hidden at u -304 to -244 and -226 to -184 and visible at -244 to -226 and -184 to -174; loadcell_seat_c is hidden over its whole extent; loadcell_seat_leg_c is hidden over its whole extent; loadcell_foot_c is hidden at u -226 to -184 and visible at -184 to -174. All five regions are now dashed, and the visible parts match my dry run. HDEP-B4 fires 4 (four rows), match yes. On the pre-L3 tree it errors (flag absent) (MEASURED, sel.log, red_l3.log). Web c stays omitted: it is hidden over its whole extent and convention (3) omits hidden detail (L3 Correction 6). I accept that. |
| FIX 2 K8 sense predicates | **CLOSED** | S2 has six azimuth entries. The sign in each is written as the ruling: a +, b -, c - (D1 A). The predicates read jackscrew.angle[i] and do not read loadcell.side. Live and flipped (MEASURED, k8dry.log): loadcell_b 18.875 / 41.125, fires 22.251; a 161.125 / 138.875; c 258.875 / 281.125. bracket_anchor_b 22.497 / 37.503, fires 15.006; a 157.503 / 142.497; c 262.497 / 277.503. These match the L2d restatement of 22.497 / 157.503 / 262.497. S1 sets a and b carry 8 entries: bracket below nut, foot above cell, cell above seat, leg below seat. S3 set c carries 3 entries, all axes section. K8-B132 and K8-B133 fire 1 each, match yes, and read clean on the pre-L3 tree (MEASURED, sel.log, red_l3.log). |
| FIX 3 flexure-gap gate | **CLOSED** | checks_s2.s2_11 holds F1 to F10. F1 to F9 are the g1 to g9 sign checks. F3 compares against flex_gap_min 2.0 instead of > 0. F8 adds the across reading with r 3.3. F10 checks the flex box s 206 to 272, \|t\| 32 to 62, z_A 915.5 to 941.5 against every row at every pose. Least measured 2.0, the column flank at \|t\| 30 (DERIVED: 32 - 30). S2-11-Z is clean. B1 fires 8, B2, B3 and B4 fire 1 each, match yes. All error on the pre-L3 tree (MEASURED, sel.log, red_l3.log). |
| NOTE (FIX 3) spacer rows at the next S1/S2 redraw | carried | Not drawn in L3 (0 loadcell_spacer rows). Remains a next-revision NOTE. |
| NOTE TP2L-17 tension sense text | carried | 0 occurrences of "faces unload" in s3_spec and s6_spec. Remains a NOTE. |
| NOTE TP2L-24 web\|sleeve premise | carried | The gap is 2.0 and unchanged (L2d 1). The premise check is still absent. Remains a NOTE. |

## 2 New findings (L2d and L3 values)

**Verdict on new values: FIX (1), NOTE (2).**

| # | Finding | Measurement |
|---|---|---|
| FIX 1 | The tapped holes of the low-head carrier bolts intersect the anchor block's own bores. L2d set "4 x M6 x 20 DIN 7984 ... tapped into the block, 12.5 engaged". The holes run along -t from the block flank at \|t\| 21 to a full-thread end at \|t\| 8.5, at s 205 +- 14. The pattern position (s +- 14, z 980.5 / 993.5) dates from L0. The 12.5 engagement that fixes the thread volume is new in L2d. | Block coordinates: screw axis at s 0, t 0. Bearing bore r 13 (anchor_bearing_od 26) over z_A 982.5 to 998.5 (anchor_bearing_z 990.5 +- 8). Motor standoff M3 holes in the block underside at (+-15.5, +-15.5) (liftmotor.bolt_pattern 31). All ASSUMED, read from the overlay. Results, DERIVED: (a) Upper row, z 993.5, wholly inside the bearing band: the thread envelope's nearest point to the axis is (s 11, t 8.5), at 13.90. That leaves 0.90 of wall to the bearing seat. The Ø5.0 tap drill breaks into the bore once its run-out passes \|t\| 6.06 (sqrt(13^2 - 11.5^2)), which is 2.44 beyond the thread end. A blind M6 tapped hole needs more run-out than that. (b) Lower row, z 980.5: the M3 hole axes sit 1.5 from the M6 axes in s (15.5 - 14), and \|t\| 15.5 lies inside the hole run 8.5 to 21. The two holes meet if the M3 hole is deeper than 2.0 (975.5 to 977.5). Any usable M3 engagement is deeper. Both cell-side standoff holes are cut, at both s. Above z 982.5 the lower row also leaves 1.51 of wall to the bearing bore at the thread end. |
| NOTE 1 | Slot entry and exit legs of cables a and c pass through the T-slot neck. | Rail 30-6060, top at z_A 0, upper outer slot centre z_A -15, opening 8.0, so the neck spans z_A -11 to -19 (profile.*, VERIFIED). The route legs (y -306.5 to -299.24) run at constant z. Cable a at z -12 spans -9.5 to -14.5, 1.5 above the neck top. Cable c at z -18 spans -15.5 to -20.5, 1.5 below the neck bottom. This affects four legs: a at x -295 and 231, c at x -25 and 225. The two cables together need 11.0 of an 8.0 neck. The cavity holds them: z -6.75 to -23.25 in the straight-wall zone, and the 45-degree flank clears by 1.34 (DERIVED). S2-9 cannot see the overlap because base_frame is in its touch list. Remedy (Designer, at the next route-key edit): entry and exit vertices at z -15, with the jog to -12 / -18 inside the cavity. Cable edge depth 2.26 against neck depth 2.2575 leaves 0.0025 under any cover strip that projects below the neck. The plate-edge wraps (edge to face 5) do not hold R 15 in the plane of their polyline corners either. A realizable wrap lifts the cable before the edge or stands it off (8.66 outside at a symmetric R 15 wrap). That stays inside cable_off_footprint 22.5. |
| NOTE 2 | The lower carrier counterbore enters the web free length. | D11 at z 980.5 spans z_A 975.0 to 986.0. The free length is 955.5 to 975.5 (foot top to block bottom). The overlap is 0.5, at a local thickness of 5.5. L2d 1 states that the counterbores "do not enter it". Effect on 3.50e7: local and small. The statement needs correcting, or the counterbore rises 0.5 (lower row z 981.0). |

### FIX 1 remedy (Designer; Engineer carries the keys)

**Specification.** Sign checks, one per carrier hole h at (s_h, z_h), thread end t_e, tap-drill run-out e, drill radius r_d, major radius r_M:
- B1: bearing band. If z_h + r_M > bearing_z0 and z_h - r_M < bearing_z1, then hypot(\|s_h\| - r_d, t_e - e) - anchor_bearing_od / 2 >= w_min.
- B2: standoff holes. For each M3 hole (+-b/2, side*b/2) of depth d_M3: either z_h - r_M - (975.5 + d_M3) >= w_min, or the M6 hole's t run ends at least w_min short of \|t\| b/2 + r_M3.
- B3: block edge. \|s_h\| + r_M <= 21 - w_min.

**Remedy.**
- Split carrier_bolts into numeric keys: carrier_bolt_s 14, carrier_bolt_z [980.5, 993.5], carrier_bolt_engage 12.5, plus new keys carrier_bolt_runout and liftmotor.standoff_thread_depth, all ASSUMED.
- Add B1 to B3 as premise clauses beside S2-11, with one B per clause, shown red.
- The Designer resets the pattern. The live pattern fails B1 (upper row) and B2 (lower row) for any w_min >= 0.
- One candidate for the Designer to dry-run: both rows above the standoff holes, and engagement shortened to M6 x 16 (8.5 engaged, thread end \|t\| 12.5, run-out 3 to \|t\| 9.5). That gives hypot(11.5, 9.5) - 13 = 1.92 to the bearing bore (DERIVED). Whether 8.5 engagement suffices in the block material is the Designer's.
- Owner: the Designer (pattern and w_min); the Engineer (keys and clauses); the Software Engineer (controls).

## 3 New values checked (no finding)

| Value | Check | Result |
|---|---|---|
| web 10 thick | Web side*t 21 to 33, s 184 to 226. Foot side*t 33 to 62 (s 174 to 226) and 23 to 33 (s 174 to 184). Same in S1, S2 and S6, all members (MEASURED, webfoot.log). The web\|foot one_body face is at side*t 33. Overlap area 0. | holds |
| low-head carrier bolt sense | Head in the counterbore on the cell-side web face: \|t\| 28.5 to 32.5, top 0.5 below the face at 33. Shank along -t through web 5.5 and pad 2 into the block flank at 21. Free-end head D10 at \|t\| 34.5 is 1.50 off the web face (DERIVED). | holds (FIX 1 is inside the block) |
| series 2.48e7 | 1 / (1/3.50e7 + 1/9.6e7 + 1/7.74e8) = 2.483e7. Against 5.49e6 that is 4.52. E I / L = 2.0e5 x 3500 / 20 = 3.50e7 (DERIVED). | agrees |
| cable polylines, senses | Route heads at the fixed end: b (286.77, 111.30), a (-286.77, 111.30), c (-47, -304) equal s 304, side*t 47 at theta 30 / 150 / 270. Exit leg along +s to s 324. Column-face leg at s 306.5, side*t 25 (DERIVED). The routes are planar-disjoint on the plate. b on y -277 passes a's rise end at y -285, 3.0 edge to edge. a on y -285 passes c's rise end at y -293, 3.0. Box entries at y -277, -285, -293 lie inside the box face y -300 to -270, at x 212.5 = 210 + 2.5. c is the only cable off the y -304 edge (allow_edge -y). | holds (NOTE 1 on z) |
| flexure check S2-11 | §1 FIX 3 | holds |
| depth clause (iv) | §1 FIX 1 | holds |
| K8-B132, K8-B133 | §1 FIX 2. B132 plants the flip on b alone. The a and c predicates share the code path, and their flips fire in k8dry. | holds |
| HDEP_DZ revert | The live S3 hidden states at HDEP_NZ 5 match my clause-(iv) dry run piece for piece (MEASURED, s3depth.log). The Engineer's probe at HDEP_DZ 1e9 shows the same (probe_s3.log). | holds |
| spacer_hole_d 6.6 | ISO 273 medium for M6, status ASSUMED. F8: 12 - 3.3 = 8.7 >= 0; 25 + 3.3 = 28.3 <= 32; 47 - 7.5 - 3.3 = 36.2 >= 32; 47 + 7.5 + 3.3 = 57.8 <= 62 (DERIVED). | holds |

## 4 Verdict

**NOT SIGNED.** Open: new FIX 1 (carrier-bolt tapped holes against the anchor bearing bore and the motor standoff holes). My three 2.L FIX items are closed.

## 5 Gameplan lines to change

none
