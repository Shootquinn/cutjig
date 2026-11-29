# Step 1.5 (a): load-loop architecture after Quinn's Step 12.1 (The Systems Engineer, 2026-11-29)

## Corrections to the brief

1. "The ring guide must carry the 100 N lateral tip load through the stabilizer ring and hanger." The guide carries the lateral force only. The tilting moment at the ring, 83.15 N m about the guide-bushing plane (100 N x 831.5 mm; DERIVED, bushing centre at ring underside - 30 + 21, `guide.bushing_drop`, `guide.bushing_length`), goes to the three screws as an axial couple through the floating nuts: ±270.4 N on the worst screw (M / (1.5 r), r 205; DERIVED, rigid ring ASSUMED). LM20UU bushings take no designed moment.
2. "The 933 N lift-stall fault." 933 N is Quinn's 3 x 311 N at eta 0.33, T 0.45 N m, lead 3 (`research/quinn/cr_scratch/step12.1a_fit_r6.md` l.163, DERIVED, eta ASSUMED there). The accepted S3 load table computes eta from the thread friction: F_stall total 1029.54 N at mu 0.15, 846.64 N at mu 0.20 (S3 r9, DERIVED). 933 lies inside that band; the governing value is 1029.54.
3. 933 N is the motor thrust only. The force at the obstruction and in the kept base parts in a stall-down fault is 3 F_stall + W: 1504.64 N (mu 0.15) / 1321.74 N (mu 0.20) at W 48.43 kg, 475.10 N (DERIVED; W DECLARED Quinn 12.1a, stabilizer and hangers not included). S3 r9 reports 1287.05 / 1104.16 at the old W 26.25 kg (MEASURED, s3_summary_r9.md).
4. "Its record lists s4_spec.yaml in spec_read." True, and the cause is not S3-3. `check_sketch.py` l.745 records every `s*_spec.yaml` in `docs/sketches/` for any spec that has a top-level `chains` field (sym_lint reads all specs; MEASURED). S4 lists `s3_spec.yaml` for a separate reason: `checks_s4.s3_loads` (l.212) reads the S3 load table for the kept_axial report (MEASURED). The S3/S4 spec-read edge already runs both ways. Once `s6_spec.yaml` exists in `docs/sketches/`, S3's next record lists it too.
5. "The ring guide ... Quinn's two Ø20 rods move 1.16 to 4.62 mm against 0.79." The binding limit is the floating-nut radial float, 0.5 mm (Design Notes 31, DECLARED), less any alignment budget. 0.79 is the coaxiality allowance. Above 0.5 the nuts bottom radially and the screws become lateral members, which voids the S3-2 premise (floating nut, column L_t, K 0.7). See section 5.

## 1. The loops under configuration (A)

Certifier codes: S1, S2, S3, S4 = K7 entries of that sketch's latest accepted record, or S3's own section K7 for S3 named faces; S6 = the S6 figure; D = declared and listed. Link kinds: face (with sense), face_record, thread, one_body, fastened, declared, plus four kinds the harness lacks today (`checks_s3.LINK_KINDS`, MEASURED): **mesh** (tooth contact, normal-force sense from the drawn pinion side), **rolling** (race, roller; compression only), **journal** (shaft in a bushing, radial), **interface** (ends at another developer's face). A pair can change kind by case: the support box sits on the ring (face) under weight and pulls on its 4 x M5 (fastened, tension) in the stall-down fault. Kinds are declared per chain, and each chain belongs to one case.

### 1.1 Torque loop (cutting reaction at the core, 10 N m capped by the NEMA 23 drivers, H11)

| # | Pair | Kind | Certifier |
|---|---|---|---|
| 1 | drill_head \| core | declared (torque application at the kerf) | D |
| 2 | core \| collet | friction (radial grip) | S3 (core_750), S4 (100 mm core) |
| 3 | collet \| receiver | key (collet foot key, theta 37, not drawn: S4 figure note) | D, listed for the Step 2 bolt/key row |
| 4 | receiver \| base_plate | fastened (4 x M5, PCD 180, off plane) | D, listed |
| 5 | base_plate \| frame_upper_a, _b; base_plate \| base_frame \| frame_upper_c | fastened / face_record | S1, S2 |
| 6 | frame_upper / top ties \| guide rods (both ends) | fastened (end fixity declared) | S1, S2 |
| 7 | guide rod \| guide bushing | journal (tangential) | S2 |
| 8 | guide bushing housing \| ring | fastened | S2 |
| 9 | ring \| support box | fastened (4 x M5 per box, Engineer 12.1b correction 4) | S6 |
| 10 | support box \| motor plate \| NEMA 23 stator | fastened | S6 |
| 11 | NEMA 23 stator \| rotor | declared (holding cap 0.556 N m per motor, R4) | D |
| 12 | rotor \| jaw coupling \| stub \| drill pinion | fastened (coupling, Ø3 cross pin) | S6 |
| 13 | drill pinion \| drill bevel | mesh | S6 |
| 14 | drill bevel flange \| back cap | fastened (12 x M6, pilot Ø236 H7) | S6 |
| 15 | back cap \| outer barrel | fastened (bond, 6 x Ø4 dowels) | S6 |
| 16 | outer barrel \| drill_head | **no joint on file** | D, owner open (Decision 10) |

Asserted by S6-3. Floor friction is not a member (Design Notes 11).

### 1.2 Weight loop (W; drill 330.5 N steel PSRU, 245.6 N CF-PC)

| # | Pair | Kind | Certifier |
|---|---|---|---|
| 1 | drill_head, outer barrel, back cap, flange with drill bevel | one_body / fastened | S6 |
| 2 | iris bevel \| race \| drill bevel back (iris assembly weight joins) | rolling | S6 |
| 3 | drill bevel \| drill pinion x 3 | mesh (two-flank seat, 110.2 N vertical per pinion, 12.1b) | S6 |
| 4 | drill pinion \| stub | fastened (Ø3 pin) | S6 |
| 5 | stub \| inner and outer bronze bushings | journal | S6 |
| 6 | bushings \| bushing plates \| support box | fastened | S6 |
| 7 | support box \| ring (hub r 183.83, lobe r 254.83) | face (box bottom on ring top) | S6 |
| 8 | stabilizer ring, hangers \| ring lobes | fastened | S6 |
| 9 | ring \| nut_housing | one_body | S3 |
| 10 | nut_housing \| nut shoulder screws \| nut flange | thread (screws in tension) / face (heads on flange top) | S3 |
| 11 | nut \| screw | thread (screw below the nut in compression) | S3 |
| 12 | screw shoulder 288 \| anchor bearing \| block shoulder 272 | face (lifting sense) | S3 |
| 13 | anchor \| bracket_anchor \| frame_upper | fastened | S2, S3 |
| 14 | frame_upper \| base_plate (a, b) / base_frame (c) | fastened | S1, S2 |
| 15 | base_plate \| base_frame | face_record | S1, S2 |
| 16 | base_frame \| floor | declared (N10) | D |

Excluded pairs (must lie on no closed path): NEMA 23 shaft (jaw coupling, H12 "0 N"); rod \| sun shaft (hex axially free, H6); drill bevel \| ring (no bearing under (A), N4). Asserted by S6-4 (rows 1 to 8, excluded pairs) with rows 9 to 16 read from S3, S1, S2; screw compression by S3-2.

### 1.3 Stall-down fault (ring driven down onto an obstruction under the tip; 3 F_stall + W at the obstruction)

| # | Pair | Kind | Certifier |
|---|---|---|---|
| 1 | drill_head \| core or obstruction | declared (fault application) | D |
| 2L | core_750 \| core_seat | face | S3 |
| 2S | core_100 \| carrier \| core_seat (short-core route) | face (rests_on) | S4 (S4-2 (a)) |
| 3 | core_seat \| collet | one_body | S3, S4 |
| 4 | collet \| receiver (foot on the floor) | face | S3, S4 (rests_on) |
| 5 | receiver shoulder \| base_plate | face | S3 |
| 6 | base_plate \| base_frame \| frame_upper_c; base_plate \| frame_upper_a, _b | face_record / fastened | S1, S2 |
| 7 | frame_upper \| bracket_anchor \| anchor | fastened | S2, S3 |
| 8 | anchor cover underside 288 \| anchor bearing \| locknut 272 \| screw | face / face / thread | S3 |
| 9 | screw \| nut | thread (segment below the nut in tension, S3-1) | S3 |
| 10 | nut flange \| counterbore shoulder \| nut_housing \| ring | face / one_body | S3 |
| 11 | ring \| support box | **fastened, tension** (box lifts off the ring face) | S6 |
| 12 | support box \| iris bushings \| iris stub \| iris pinion | journal / fastened | S6 |
| 13 | iris pinion \| iris bevel | mesh (pushes down) | S6 |
| 14 | iris bevel arc insert \| race \| drill bevel V insert | rolling, compression only (H5) | S6 |
| 15 | drill bevel flange \| back cap aft face z_F 0 | face (bolts unloaded) | S6 |
| 16 | back cap socket \| outer barrel end | face if the barrel bears on the socket floor; else bond shear (declared) | S6 |
| 17 | outer barrel \| drill_head | no joint on file | D (Decision 10) |

Excluded pairs: drill pinion mesh (pinions below the bevel push up only; the mesh unloads, H12); rod (hex axially free; the drawn rod-to-socket-floor gap must stay open with the 81.24 rod); PSRU sun thrust stops. A ring-on-pad variant exists if the descent-stop pad is kept (ring, pad, post, base, frame, anchor, screw in tension, nut, ring; drill out of the loop): it belongs to the N7 Step 2 row. Asserted by S6-5 (both base routes, both exclusions); the screw segment and its sense by S3-1 and S3-3 (re-based, section 2).

Race and iris pinions see 3 F_stall plus the ring-side weight (ring, boxes, six motors, iris parts), not 3 F_stall alone. Quinn's F case (311 N per iris pinion, 997.7 N on the race) does not state that weight on file. At 1029.54 N and linear scaling, race 0.581 becomes about 0.64 before ring-side weight and iris inner bushing 0.385 becomes 0.425 (DERIVED). Both still pass. S6 reports the corrected values.

### 1.4 Stall-up fault (ring driven up at the top of travel; every run homes to the top limit, H12)

| # | Pair | Kind | Certifier |
|---|---|---|---|
| 1 | ring \| **top stop** | face | **none: no top stop is named today** |
| 2 | top stop \| top-guide bracket / tie \| frame_upper | fastened | S1, S2 |
| 3 | frame_upper \| bracket_anchor \| anchor | fastened | S2, S3 |
| 4 | block shoulder 272 \| anchor bearing \| screw shoulder 288 | face | S3 |
| 5 | screw \| nut | thread (compression below the nut) | S3 |
| 6 | nut flange \| shoulder-screw heads \| nut_housing \| ring | face / thread | S3 |

The drill stays out of the loop beyond W. Under 12.1 the highest moving bodies are the NEMA 17 bodies (to z_F 81.06), the iris parts and the hanger roots. Without a named stop, the first body to meet the frame at a homing stall is whichever one is drawn highest, not a designed face. Asserted by S6-6 (new); screw compression by S3-2 (stall_up, margin 3.97 MEASURED S3 r9).

### 1.5 Lateral (100 N at the tip with 10 N m torque and W: severing, Quinn gameplan Detail 2 item 3(a))

| # | Pair | Kind | Certifier |
|---|---|---|---|
| 1 | core \| drill_head | declared (load application) | D |
| 2 | drill_head \| outer barrel | no joint on file | D |
| 3 | outer barrel \| band | one_body (bonded, turned in place) | S6 |
| 4 | band \| three eccentric-stud rollers | rolling (108.4 N worst roller, 12.1b) | S6 |
| 5 | rollers \| stabilizer ring \| hangers | fastened | S6 |
| 6 | hangers \| ring lobes | fastened, moment joint (100 x 752 = 75.2 N m at the root, DERIVED) | S6 |
| 7F | ring \| bushing housings \| bushings \| guide rods | fastened / journal | S2 |
| 8F | guide rods \| top ties, base \| frame | fastened (fixity declared) | S1, S2 |
| 7M | ring \| nut_housing \| nut \| screw | one_body / face or thread by sign | S3 |
| 8M | screw \| anchor \| frame | as 1.3 / 1.2 rows 8 to 12 | S3 |

Force branch to the rods, moment branch to the screws, residual 8.8 N ΔV at the meshes (12.1b, reported). Asserted by S6-7 (chain) and S6-8 (displacement gate); the screw couple enters S3-2 as a new case (Decision 7).

### 1.6 Iris-drive reaction (rod hold 10.62 N m, running 7.43 N m, H10)

| # | Pair | Kind | Certifier |
|---|---|---|---|
| 1 | NEMA 17 stator \| motor plate \| support box | fastened | S6 |
| 2 | rotor \| coupling \| iris stub \| iris pinion | fastened | S6 |
| 3 | iris pinion \| iris bevel | mesh | S6 |
| 4 | iris bevel \| iris flange \| Ø3 dowel \| rod | one_body / fastened | S6 |
| 5 | rod \| sun shaft | hex slip joint, torque only, engagement 22.1 (R15) | S6 |
| 6 | sun shaft \| PSRU \| output spider face z_F -114.30 | interface (R14; spider-to-inner-barrel and iris: other developer) | D, K9 callout |
| 7 | PSRU ring gears \| back cap (3 x Ø4 anti-rotation pins each) | fastened | S6 |
| 8 | back cap \| flange \| drill bevel \| drill pinions \| stubs \| support box | as 1.1 rows 12 to 15 | S6 |

The pinion pairs share an azimuth (H4: 90 / 210 / 330), so the loop closes inside each support box and loads neither the ring nor the frame (DERIVED). The leg from the spider through the inner barrel, the iris and the outer barrel is declared at the interface. Asserted by S6-9.

**Count: 6 chains** (stall-down with two base routes and one pad variant; lateral with force and moment branches).

## 2. S3-1 and S3-3

### S3-1: re-base to stall_down

Reason: the cut case is retired, and the stall-down fault loads the screw in the same sense (segment from nut to anchor in tension). The check is geometric (anchor line below the nut at every nut position, arrow sense) and stays valid. Under 12.1 every normal case compresses the screw, so S3-1 now asserts the complement of S3-2: the one case outside S3-2's list is tension. Edit: `s3_checks.S3-1.case: stall_down`; arrow row `load_cut` becomes `load_stall_down` (+Z on the cutter, label 3 F_stall + W from `load_cases`); add a spec lint: every load case carries `s3_2: true` or `segment_below_nut: tension` checked by S3-1. Z: spec as drawn. B: anchor moved to the top guide (kept); arrow drawn -Z (kept); a case with neither flag (new). The `load_cut` row reads `loads.axial_design` and has to change in S3 r10 regardless, so the re-base adds no extra revision.

### S3-3: re-base as a local segment check (recommended)

What survives the retirement: the base links and the screw-set links have the same sense in stall-down as in the cut case (core pushes the base down, screw below the nut in tension, faces 288, 272 and the counterbore shoulder). What dies: the top segment (ring \| bearing \| drill_tube \| drill_head). No bearing exists under (A); the path runs through S6 parts.

Recommended form: S3-3 certifies only the pairs S3's section certifies (core \| core_seat, collet \| receiver, receiver \| base_plate, the anchor/bearing/locknut/screw/nut/housing/ring pairs, a and b by SYM), with the named face and sense, in the stall_down case, without reading any other record. The loop assertion moves to S6-5, which reads the S3 record for that segment. S3 loses its certifier edges and keeps the face-sense test. A K7 state in a record does not carry that test, so retiring S3-3 outright would lose it.

Certifier edges and their cascade cost (times MEASURED at P10f: s1 36.5 s, s2 73.9 s, s3 35.8 s, s4 44.2 s, --stale 6.4 s):

| Edge | Today | Cost per source revision | Order constraint | Under the recommendation |
|---|---|---|---|---|
| S1 record → S3 | certifier | S3 re-run 35.8 s + --stale + re-accept | S1 accepted before S3 | removed; S1 → S6 instead |
| S2 record → S3 | certifier | same | S2 before S3 | removed; S2 → S6 |
| S4 record → S3 | not present | same, plus a ping-pong: an s3_spec edit stales S4 (44.2 s, s3_loads), whose new record stales S3 (35.8 s); two runs and two accepts per S3 spec edit | S3 spec frozen, then S4, then S3 | **out of S3-3**; S4 → S6-5 for the short-core route |
| all s*_spec → S3 (l.745 glob) | spec_read | every spec edit in s1, s2, s4 and, from 1.5 (b), s6 stales S3 (35.8 s) | none, but S6 spec edits recur through (b) to (h) | Decision 4 |
| s3_spec → S4 (s3_loads) | spec_read | S3 load-table edit stales S4 (44.2 s) | S3 spec before S4 run | stays; the 1.5 load-table edit already opens S4 r3 |
| S1, S2, S3, S4 records → S6 | none | S6 re-run (not measured; S2-class, about 74 s ASSUMED) per upstream revision | S6 last, which it already is (Design Notes 5) | new |

S4 in or out: **out of S3-3, in at S6-5.** The short-core route (core on carrier on core seat) exists only in S4; a stall-down fault can happen with the short core loaded, so that route must be asserted. Putting it in S3-3 creates the S3/S4 ping-pong; putting it in S6-5 adds an edge into the sketch that is downstream of everything.

S3 load table at r10 (input to role (b)): retire `cut`; W from the 12.1 masses (drop `bearing.mass`, add boxes, six motors, stabilizer and hangers); `stall_down` kept with kept_parts 3 F_stall + W; add `static_lateral` (W per screw plus the 270.4 N couple). S3-2 margins at W 48.43 kg, P_cr 1363.8 N (L_t 870 unchanged: anchor 975.5, guide 1875.5): static 8.61, capture 7.09, retract 5.28, stall_up 3.97; static + L **3.18**, 3.04 with 6 kg of stabilizer and hangers (ASSUMED); capture + L 2.95, retract + L 2.58 (all DERIVED). The lateral case is the narrowest normal case.

## 3. S6 check set (replaces S6-1 to S6-5)

| ID | Statement | Z | B | Source |
|---|---|---|---|---|
| S6-1 | Flange-to-cap joint: flange underside on the cap aft face at z_F 0 (face overlap in u above 0.05), pilot Ø236 H7 x 4 engaged, 12 x M6 on PCD 142.01 in the plan inset | Spec as drawn | Flange 1 mm above the cap face; 11 bolts in the inset | H8; handoff "S6-1 void, flange bolt joint replaces it" |
| S6-2 | Both bevel sets: pitch lines meet within 0.5 of the axis at apex z_F -32.00 (drill) and +59.91 (iris); tan(gear pitch angle) = 96 / 16 within 0.5 %; drill pinion centroid below the drill bevel, iris pinion above the iris bevel | Spec as drawn | Pitch angles swapped; drill pinion mirrored above its bevel | H1, H2, H3 |
| S6-3 | Torque chain 1.1 closed: every pair class C in its certifier, kinds per chain, D links listed | Fixture from the spec | Both guide bushings removed (anti-rotation member absent) | Design Notes 11; SE-5; H11; 12.1b TORQUE_LOOP |
| S6-4 | Weight chain 1.2 closed; excluded pairs (NEMA 23 shaft, rod, drill bevel \| ring) on no closed path | Fixture from the spec | Support box 1 mm clear of the ring; jaw coupling replaced by a rigid shaft joint (excluded pair enters the path) | H12 (A), R9 |
| S6-5 | Stall-down chain 1.3 closed on both base routes (2L from S3, 2S from S4); ring \| box kind fastened; drill mesh and rod excluded | Fixture from the spec | Iris bevel 1 mm above the race (only path left runs through drill pinions that push up only: open); rod bottomed in the socket (parallel path through the sun thrust stops) | H5, H6, H12; successor of SE-1 |
| S6-6 | Stall-up chain 1.4 closed at a named top-stop face; at the stop contact every other moving body clears fixed parts by at least g_min | Fixture from the spec | Top stop removed (first contact a NEMA 17 body on a top tie) | H12 homing; S3 stall_up |
| S6-7 | Lateral chain 1.5 closed: force branch to the rods, moment branch to the screws, stabilizer branch to the ring lobes | Fixture from the spec | Hangers removed (lateral only through the meshes) | Notes from Quinn item 7; 12.1b findings 3, 6 |
| S6-8 | Ring guide displacement gate: δ_nut = δ_lat(100 N) + δ_rot(10 N m) x r_screw / r_guide at the worst ring position, from the drawn rod length and OD and the declared end fixity, at most min(0.79, `jackscrew.nut_radial_float` - e_align); e_align a spec value with its tag | Fixture with a stiff guide | Drawn S2 r11 rods: Ø20 fixed 1.61 (DERIVED) | 12.1b finding 7; Design Notes 31 floating-nut premise; rule (h) premise check |
| S6-9 | Iris chain 1.6 closed to the spider-face interface; reaction closes in the support box; drawn hex engagement at least 22.1; K9 callout present | Fixture from the spec | Rod 66.11 (engagement 15); callout removed | H10; R14; R15; Notes from Quinn item 7 |
| S6-10 | Constraint tally: spec `constraints` per moving body (ring, drill, iris bevel, stabilizer ring) lists each constraint (member, DOF); covered DOF = 6 minus driven DOF; every redundancy named with its release or with a stated stiffness ratio | Spec tally (section 5) | Nuts rigid (radial float 0): ring x, y over-covered, no release named | Step 0 SE position (rigid nuts overconstrain); Design Notes 11, 31 |

**Size: 10.** One chain evaluator serves S3-3, S6-3 to S6-7 and S6-9. It needs the four new link kinds, per-chain kinds and an `exclude` list, each with its own Z and B in the same revision (rule (h)). S6-3 to S6-7 and S6-9 are instances of it, not separate code.

Reported (S6 summary): drill-pinion vertical, tangential and separating force per case; race and iris-pinion force in stall-down with ring-side weight; hanger root moment and stiffness against 22.5 N/µm; screw couple under L; drill-pinion tangential under T + I against the cap; highest point; W.

## 4. 1000 N retirement list for Step 4 (from Quinn's disposition table and a grep of the tree, 2026-11-29, MEASURED)

| File | Line / item | Use | Disposition | Owner |
|---|---|---|---|---|
| `params.yaml` | l.49 `loads.axial_design` 1000 | axial design load | RETIRE; replaced by W and the stall-down fault from the S3 load table | shared; Sean 4c after Quinn's review |
| `params.yaml` | l.51 `loads.wob_max` 1000 VERIFIED | source value | KEEP as recorded source, no load role | shared |
| `params.yaml` | l.180 `stop.rated_load` 1000 ("equals loads.axial_design") | stop rating | REWRITE to 3 F_stall + W or retire with the N7 row | shared; Sean, Quinn consulted (B5) |
| `params.yaml` | l.424 `icd.stop_rating` 1000 | ICD | REWRITE with `stop.rated_load` | shared; N8 |
| `params.yaml` | l.33 `upper.metal_stop` "rated 1000 N axial" | stop statement | REWRITE on the N7 ruling | shared; Sean, Quinn (B5) |
| `docs/sketches/proposed_params.yaml` | l.53 to 61 `bearing.*` (incl. `axial_rating_up` 2000, `axial_rating_down`, `radial_rating`, `mass` 1.5 in W) | drill-to-ring bearing | RETIRE the group (no role under (A), N4); remove `bearing.mass` from `load_cases.W_kg` | Sean |
| `docs/sketches/s3_spec.yaml` | l.127 case `cut`; l.247 `wob_max`; l.249 `kept_axial`; rows at l.1806 to 1812 (`load_cut`) and l.1821 to 1827 (`T per screw, cut`) | S3 cut case | RETIRE / REWRITE at S3 r10 (section 2) | Sean |
| `docs/sketches/checks_s3.py` | l.104 (`cut` per screw), l.488 (`wob_max`), l.493 to 494 (`kept_axial`) | reads `loads.axial_design` | REWRITE before the key retires | Sean |
| `docs/sketches/checks_s4.py` | l.256 `kept_axial` | reads `loads.axial_design` | REWRITE | Sean |
| `docs/sketches/s4_spec.yaml` | l.123 `kept_axial` "at 1000 N" | report text | REWRITE | Sean |
| `docs/sketches/fixtures/deps_tree/s3_spec.yaml` | l.126, 246, 248, 1715 to 1736 | DEPS control fixture | REWRITE with the live spec, or the DEPS controls break when the key retires (`checks_s3.loads` reads it) | Sean |
| `tests/test_params_bom.py` | l.28 to 31 `REGISTER_STATUS` (`loads.axial_design` ASSUMED, `loads.wob_max` VERIFIED) | status pin | REWRITE (drop `axial_design`) | shared |
| `tests/test_params_bom.py` | l.356 `ICD_FROZEN` `icd.stop_rating` 1000; l.431 `test_P10_stop_ownership_upper_assembly` ("1000" in `upper.metal_stop`) | value pins | REWRITE with the N7 ruling | shared |
| `build_parts/common.py` | l.92 `REQUIRED_KEYS` lists `loads.axial_design` | required key | REWRITE | Quinn |
| `report_assumptions.md` | l.27, l.101 | assumption register | regenerate after 4c | shared |
| `ASSEMBLY.md` | l.109 "1000 N path is cutter, carriage, metal stop, columns, frame ..." | descent load path | REWRITE from S6-5 (stall-down) and S6-3 (torque through the base); N8 ruling first | shared; Quinn rules N8 |
| `context/2026-11-24_cutjig_critical_path.md` | l.208 R14 1000 N | requirement record | KEEP as history; Step 5 record states the retirement | record |
| Sean gameplan | l.308, 311, 314, 319, 323 (S3-1), 325 (S3-3), 327, 329 ("at 1000 N"), 373 (S6-5), 404 (drill-to-ring bearing row), 408 (descent row), 447 (ASSEMBLY.md item), Design Notes 16 (l.691), N5 (l.929), Echo l.873, 875 | cut case, stop rating, bearing | REWRITE per sections 2, 3; four decision-independent lines at the end of this file | Sean |
| Quinn gameplan | Detail 2 item 8; Design Notes rows l.707, 779, 942, 945; echo registry; Detail 12 acceptance "Descend" l.227; Detail 12.1 item 5 l.318 | stop rating, descent path | per Quinn's table | Quinn |
| `tests/test_assembly.py` | `test_A2d_no_cutter_or_lead_in_face_bears_on_the_core_at_the_stop` | axial force 0 at the stop | already on the 4a seed list; criterion becomes the stall-down fault | shared |

## 5. Guidance as architecture

| Member | Carries | Does not carry | Limit that governs |
|---|---|---|---|
| Three floating nuts on three screws | z, rx, ry of the ring: W, lift, stall, the 270.4 N couple from L | lateral, torque (0.5 radial float) | S3-2; float 0.5 |
| Two Ø20 rods with LM20UU (0 / 180 deg, r 230) | x, y and rz of the ring: 100 N lateral, 21.7 N per rod from 10 N m | moment (bushings), axial | δ at the nut under 0.5 - e_align (S6-8) |
| Stabilizer (band, three rollers, ring, three hangers) | drill x, y at tip + 88.5, relative to the ring | ring motion relative to the frame | at least 22.5 N/µm; hanger root 75.2 N m |
| Drill meshes (three) | drill z, rx, ry (two-flank seat), spin | lateral above 28.2 N (12.1b) | — |
| Race | iris bevel down, radial | up-thrust | compression only |

Findings (DERIVED from Quinn's 1.16 mm at 50 N per rod, so 43.1 N/mm per rod, ends fixed; fixity ASSUMED as Quinn's):

1. **Nut float is the binding limit.** Under L and T together, the worst nut moves 1.16 + 0.45 = 1.61 mm (fixed ends) or 6.41 mm (pinned) against 0.5 float. The screws then carry lateral load in bending while compressed, outside S3-2's model. Torque alone moves the nuts 0.45 mm (fixed), almost the whole float.
2. **Rod size, fixed ends required:** Ø30 gives 0.32 mm, Ø35 0.17 mm (d⁴ scaling). Ø35 pinned gives 0.68 mm and fails. At e_align 0.2 (ASSUMED) the limit is 0.30, so Ø35 fixed passes and Ø30 fixed does not. A top tie that flexes counts as a pinned end; its stiffness has to be drawn and stated.
3. **The rod pair carries one redundancy.** Two rods with two bushings give 4 constraints on x, y, rz: rod spacing along the rod-to-rod line is over-constrained. The Ø20 rods are soft enough to absorb it (0.2 mm misalignment gives about 9 N). Stiffening them to meet finding 2 raises that force about 9 times at Ø35. The release (one bushing floating along the rod-to-rod line) and the stiffening are decided together (Decision 6).
4. **Nuts against rods: no conflict while the float holds.** The 0.5 radial float separates the nut constraints (z, rx, ry) from the rod constraints (x, y, rz). The 0.05 axial play lets the ring rock about 0.05 / 355 rad (screw chord 355.1) under the L couple, 0.12 mm at the tip (DERIVED), which counts against the 0.79 coaxiality allowance.
5. **Drill: two designed redundancies.** Meshes and rollers both locate x, y at a stiffness ratio of about 170 (22.5 N/µm against 131.8 N/mm), so the rollers govern once they are set with the tip indicated (12.1b). Three motors drive each bevel on one step clock (rz redundant twice), accepted through tooth compliance (Quinn). Both are named in S6-10, not released.
6. **One reference body.** Meshes and stabilizer both hang from the ring, so the drill is located relative to the ring. Coaxiality to the core then runs ring, rods, frame, base, receiver, collet, core, and the rods are the weak link. The hangers must avoid the theta 90 loading sector (S2 `sector_theta`); Quinn's rollers at 30 / 150 / 270 clear it if the hangers sit at the same azimuths.
7. **Hanger.** 22.5 N/µm over 752 mm as three plain cantilevers needs I of about 5.0e6 mm⁴ each in steel (k L³ / (3 E n), DERIVED): a 100 x 100 x 8 box section. A braced hanger is the only practical form, as Quinn states.

Constraint tally for S6-10 (ring): nuts z, rx, ry (3, exact); rods x, y, rz (4, one redundancy: Decision 6); bushing tilt (weak, absorbed by rod compliance, named). Drill: meshes z, rx, ry plus weak x, y; rollers x, y (one radial redundancy among three rollers, preset by eccentric); spin driven.

## 6. Decisions for Sean

1. **S3-3.** (A) Re-base as a local segment check in stall_down: S3's own named faces and sense only, no record certifiers; loop asserted by S6-5. (B) Re-base the whole loop with S6 as certifier of the top segment: adds S6 → S3 and S3 can no longer be accepted before S6. (C) Retire; S6-5 reads S3 K7 states and the face-sense test is lost. **Recommend A.**
2. **Short-core route certifier.** (A) S4 certifies route 2S inside S6-5. (B) S4 joins S3-3: S3/S4 ping-pong on every S3 spec edit. (C) Leave the short-core route unasserted. **Recommend A.**
3. **S3-1.** (A) Re-base to stall_down, plus the case-flag lint. (B) Retire and let S3-2's case list carry the sign. **Recommend A** (no extra revision; S3 r10 is open anyway).
4. **Spec-read glob (`check_sketch.py` l.745).** (A) Record only the specs a check reads; move sym_lint to the harness lints run by `--stale` (as X1 is). (B) Keep: every S6 spec edit stales S3 through 1.5 (b) to (h). **Recommend A**, Software Engineer at (c).
5. **Ring guide (S2 r12).** (A) Ø35 rods, ends clamped fixed at both ends, gated by S6-8. (B) Supported rails on the inner faces of two frame members (6060 member, about 0.12 mm under 100 N fixed-fixed, DERIVED, I ASSUMED 4.6e5 mm⁴): larger S1/S2/S3 change. (C) Ø30 fixed: fails at e_align 0.2. (D) Accept nut contact and treat the screws as lateral members: S3-2 premise void. **Recommend A**, with B as the fallback if the S6-8 dry run fails on tie stiffness.
6. **Rod redundancy.** (A) One bushing housing floats along the rod-to-rod line (rz and the perpendicular translation kept). (B) Keep both fixed and state the parallelism tolerance with the bind force. **Recommend A**, decided with Decision 5.
7. **Lateral-case coexistence in S3-2.** (A) L coexists with W and T only (severing, Quinn Detail 2 item 3(a)): static + L margin 3.18, 3.04 with 6 kg stabilizer (ASSUMED). (B) L with every lifting case: capture + L 2.95 and retract + L 2.58 fail SF 3. **Recommend A**, stated as a load-case premise in the S3 r10 table.
8. **F_stall source.** (A) The S3 load table governs (1029.54 N at mu 0.15); S6 reads it; Quinn's 933 recorded as inside the band. (B) Adopt 933 N. **Recommend A.**
9. **Top stop.** (A) A designed stop face on the ring meeting a stop on the top-guide bracket, asserted by S6-6. (B) Top limit switch and current cap only; stall_up left without a named contact. **Recommend A** (homing runs into the top limit every run).
10. **Cutter-to-outer-barrel joint.** It carries 1504.64 N in stall-down, 10 N m and 100 N, and no joint is on file. (A) Ask Quinn in batch 2 for the joint and its owner. (B) Declare it the other developer's, listed in every chain. **Recommend A.**
11. **Hanger stiffness.** (A) Report against 22.5 N/µm at S6 r1, gate at the revision that draws the braced hanger. (B) Gate at r1. **Recommend A** (the hanger is not designed; a gate at r1 is red by construction).

## Gameplan lines to change

1. Detail 1.3, Load cases list, line 314.
Old:
```
- Cut: 1000 N up on the ring (`loads.axial_design`, ASSUMED design choice).
```
New:
```
- Cut: retired (precast cores, no drilling; Quinn 12.1 R2a). The stall-down fault (3 F_stall + W at the obstruction) loads the loop in the same sense (research/sean/cr_scratch/step1.5_systems_engineer_loops.md section 2).
```

2. Detail 2, Rows, line 404.
Old:
```
- Drill-to-ring bearing type and source, ratings against the S6 reported loads (S6 pick; N4).
```
New:
```
- Drill weight and stall-fault path: no drill-to-ring bearing under configuration (A) (N4 answered, Quinn R9); drill mesh, stub shafts and bronze bushings carry W; iris pinions, iris mesh and race carry the stall-down fault; ratings against the S6 reported loads (S6-4, S6-5).
```

3. Detail 2, Rows, line 408.
Old:
```
rating against F_stall and 1000 N
```
New:
```
rating against the stall-down fault 3 F_stall + W from the S3 load table
```

4. Echo Site Registry, axial design load row, line 873.
Old:
```
the lift-stall fault (933 N, Quinn; S3 r7 F_stall 846.64 to 1029.54 N, reconciled at 1.5 (a))
```
New:
```
the lift-stall fault (S3 load table governs: F_stall total 1029.54 N at mu 0.15, 846.64 N at mu 0.20, DERIVED; Quinn's 933 N is 3 x 311 at eta 0.33 ASSUMED, inside that band; kept parts see 3 F_stall + W, 1504.64 / 1321.74 N at W 48.43 kg; reconciled at 1.5 (a), research/sean/cr_scratch/step1.5_systems_engineer_loops.md)
```
