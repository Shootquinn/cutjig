## 0. Findings at open

Inputs read: Notes from Quinn 2026-12-07 (both blocks), header, Steps, Execution order, Detail 1 common, 1.6, 2 to 7, Design Notes 47 to 54, Open Questions, Repository Sync, Progress Log from 2026-12-03; research/quinn/cr_scratch/step12.4_manager_close.md; step12.4_engineer_layout.md (Sean-owned table, 63 rows counted); research/quinn/sketch3d/proposed_overlay_12.4.yaml, proposed_overlay_12.3.yaml, design_12.4.yaml, placeholders.md; research/quinn/gameplan.md Design Notes 26 to 29, Steps 12.3, 12.4; step2_lift_decision.md; step1.6_manager_open.md; docs/blockout/blockout_2026-12-04.md; accepted specs and checks JSON in docs/sketches/; accumulator, The Manager section.

Runs at open (scratch D:/Unleashed Robotics/_scratch/cutjig/open4/replan/, scripts impact.py, impact.json, rows_class.json): `check_sketch.py --stale`: 5 records, 0 differences, deps 0 exempt, X1 137 rows pass. No `--controls`.

| # | Finding | Evidence | Disposition |
|---|---|---|---|
| F-1 | **Block-out rows 3, 5 and 6 are released and wrong against the 12.4 layout.** Row 3 tie flange OD 620 (r 310), row 5 outer web r 307 to 310, row 6 foot plates 210 x 90, qty 2. The layout has r_out 326 (OD 652), outer web r 323 to 326, three identical feet 210 x 210 x 10. An OD 620 flange cannot be grown to 652; a 90-wide foot cannot carry the two gussets at t 30 to 80. | `frame_upper.tie_plate_r_out` 326 (12.4 overlay l.9), `frame_upper.foot_plate_x` 210 (l.22), `frame_upper.foot` "all three columns on identical feet"; blockout_2026-12-04.md rows 3, 5, 6; Design Note 54 (a) "rows 1 to 6 stay released" | Decision 1: hold rows 3, 5, 6 today. Rows 1, 2, 4 check out (F-2) |
| F-2 | Rows 1, 2, 4 survive. Column 1965.40: 12.3 moved the tie underside to 1975.40 z_A when the base plate went (base stack down 12); column = 1975.40 - foot plate 10 = 1965.40. Tie ring r_in 200 is not in either Quinn overlay. | 12.3 overlay `frame_upper.top_tie_z` 1975.4, source "column 1965.40 unchanged"; `base.plate_thickness` 0.0 | Carried into the re-issue unchanged |
| F-3 | **Rail stock shortfall.** Each column takes an upper run 701.4 and a lower run 762.8 (sum 1464.2), so no 1200 kit rail yields two runs. Six runs need six rails; the two kits hold four. Quinn's handoff note item 6 ("6 HGR15 rail runs cut from the 4 kit rails") contradicts his own layout ("six 1200 kit rails (DERIVED)") and design_12.4.yaml (every run "cut ... from a 1200 kit rail"). Leftovers 3 x 498.6 and 3 x 437.2. | step12.4_engineer_layout.md "Rails"; `guide.rail_length` 701.4, `guide.rail_length_low` 762.8; Quinn gameplan DN 26 (2 kits, 2 x 1200 each) | Decision 3: buy two HGR15 rails 1200 |
| F-4 | **One block per stabilizer carriage costs the stabilizer path its low-band margin.** The accepted 0.2504 N/um (low 0.2092) rests on the two-block flange twist. The overlay gives the twist stiffness for one block as 1.515e7 N mm/rad against 1.568e8 for two (ratio 0.097). Scaling the J1 term (2839.7 N/mm, 29.7 % share) by that ratio: per bracket 842.1 to 223 N/mm nominal, 463.6 to 114 low; path 0.162 N/um nominal, 0.109 at the low band, against 0.143 (DERIVED by hand from ASSUMED J values; brackets x 1.5 path factor, frame terms 312.31 nominal and 299 low backed out of Quinn's table). Quinn ruled one block and no rerun (Quinn DN 29). | `printed.k_rot_flange_twist`, `printed.k_rot_flange_twist_2blk`; layout "Bottom bracket" term table and "Frame-path stiffness" | Decision 4. No rerun proposed; the number goes to Quinn as a note |
| F-5 | `--stale` is blind to the whole 12.4 change. It reads params.yaml and docs/sketches/proposed_params.yaml; every 12.3 and 12.4 value sits in research/quinn/sketch3d/. Against Quinn's layered overlays, 199 of 210 keys differ from Sean's values; 49 of them are in the keys_read of the accepted records (S1 38, S2 42, S3 38, S4 33, S6 39). Promoting the keys without first marking the records turns `--stale` and step2_check.py X2-5 red with nothing left to redraw. | impact.py, impact.json | Step 8.2 marks the five records superseded before Step 8.3 edits params |
| F-6 | Quinn's 12.3 deleted things the Step 2 record decided: gear guards (R2-15a), the hexapod (R2-14, strut test Design Note 52 (b)), the base plate (R2-12, R2-16j, R2-16o), the ring ears (R2-4). The 12.3 deletion leaves the mesh pinch points unguarded with Quinn as owner ("operating rule or guard at the build"). | Quinn DN 26; sketch3d/placeholders.md "Not drawn (hazards)" | Section 2 rows; Decision 8 |
| F-7 | W moves. Hexapod struts (block-out row 9: 19.68 kg for six) are gone, the stabilizer is 3.501 kg (was 4.371), the park-pin lug is 0.80 kg (was 0.42), printed brackets and rail carriages are new. The W-dependent ruled numbers (N5 2037.73 N, race 0.986 with 1.4 % headroom, rapid threshold 0.486 N m, retract band 0.542 to 0.6 N m) were set at W 82.51 kg. | `stabilizer.mass`, `park_pin.lug_mass`; Design Note 47 addendum 4 (n) | Restated at Step 8.2 from the 12.4 model masses; a race ratio above 1.0 goes to Quinn |
| F-8 | `tests/test_params_bom.py` LANG_BANNED (l.812) matches "finger". Quinn's collet note asks for a generator with a "finger count". Any generator, spec or test that uses the word turns test_P22 red (already red on 56 hits in docs/sketches/ from 7cc1821). | test_P22_live_files_have_no_banned_language | Step 8.4 work order names the collet leaves "segments" |
| F-9 | Datum change. z_A 0 is now the star top; floor to z_A 0 is 81.05 (60 member + 2 pad + 19.05 plywood, was 60); everything above the base dropped 12 at 12.3 (collar top 159.84 to 147.84 z_A) and rises 21.05 in z_S at 12.4. Every S1 height and the hook height `install.hook_height_min` 3307.8 z_S move. | `jig.datum_a_above_floor`, `stop.collar_top_z`, `receiver.shoulder_z` | Freeze (Decision 2); restated in the Step 8.3 change list |
| F-10 | Stiffness was closed by Quinn on the bare-floor model; the plywood sheet and pads came after (6b). Not rerun. | Quinn DN 29; 12.4 close section 4 | Note only. Fixed by Quinn |
| F-11 | Process: the Manager accumulator shows Steps 1.3 to 2 at dozens of spawns each, M1 control rounds, and record-keeping misses at every close (7, 18, 23, 30 missed gameplan items). The 2D harness carries 1063 controls at about 1192 s. That cost was paid to settle a configuration Quinn has now fixed in 3D. | accumulator, The Manager, cycles 1.2 to 2 | Plan below drops the 2D loop and caps spawns per step |

## 1. Impact table

Row classes (rows_class.json, by spec row id): **Retired** (the 12.3 or 12.4 layout deletes or replaces the part), **Moved** (part stays, geometry changes with R 290, the +79.44 lift stack, the identical feet, the datum), **Sean scope** (placeholder or open item handed to Sean), **Survives** (shape and ring-relative position unchanged; absolute z_S in side views still moves with F-9).

| Sketch (accepted) | Rows | Retired | Moved | Sean scope | Survives | Stale keys read | Checks stale |
|---|---|---|---|---|---|---|---|
| S1 r16 | 108 | 13 | 63 | 10 | 22 | 38 of 346 | S1-1 to S1-8 (heights, park rule, load loop through base plate), K7 pairs on the deleted rows |
| S2 r16 | 131 | 16 | 79 | 5 | 31 | 42 of 313 | S2-1 to S2-11 (footprint, notch S2-6, operator sector S2-5, load-cell S2-8) |
| S3 r14 | 92 | 5 | 62 | 10 | 15 | 38 of 436 | S3-2 (screw 900 to 820.56), S3-3 (axial loop through base plate and receiver) |
| S4 r8 | 20 | 2 | 5 | 12 | 1 | 33 of 336 | S4-1 to S4-3 (kept receiver, collet 32 mm, slice arithmetic) |
| S6 r7 | 136 | 16 | 69 | 2 | 49 | 39 of 419 | S6-3 (torque chain via ears, base plate, receiver), S6-7, S6-8 (ears, tie), S6-12 (hexapod 22.5), S6-13 (feet a, b 8 x M8, c 12 x M8), S6-14 (park pin) |
| Total | 487 | 52 | 278 | 39 | 118 | 49 distinct | |

Per sketch, with the Quinn key or note behind each line:

**S1 r16 (side, four poses).**
- Retired: base_frame, base_plate (`base.plate_thickness` 0.0, Quinn DN 26; `frame.members` star), ring_ear_a/b (design_12.4.yaml delete, "superseded, Detail 12.4 R2"), gear_guard_1 to 3 (Quinn DN 26), hanger_* x 6 (12.3 R1, stabilizer on rails).
- Moved: frame_upper_a/b, rail, carriage, tie_post, top_tie_plate (`frame_upper.radius` 290, `tie_plate_r_out` 326, `guide.rail_length` 701.4 plus a lower run 762.8); screws, nuts, anchors, guides, lift motors, load-cell stacks, descent arms and posts (`jackscrew.anchor_z` 1042.94, `jackscrew.length` 820.56, `descent.arm_z` 1034.48, loadcell z +79.44); foot plates (`frame_upper.foot_plate_x` 210); park pin (`park_pin.lug_*`); all heights (F-9).
- Sean scope: receiver, collet, core_seat, holder, wingnut, washer, collar (Quinn receiver note items 1 to 4; placeholders.md `receiver`, `collet`, `holder`); ring (r 235 at the rails, link holes; 12.4 close section 4); stabilizer_ring (one-block bracket, Quinn note item 6).
- Survives: drill, top end, gears, pinions, motors 23 and 17, support boxes (22 rows).
- Stale keys include `upper.travel_max` 650 to 500, `stop.height_z`, `stop.start_z`, `frame_upper.top_tie_z` 1987.4 to 1975.4, `jig.datum_a_above_floor` 60 to 81.05.

**S2 r16 (plan).**
- Retired: base_plate, base_frame, base_spigot_hole, base_slots, base_key_pockets, base_pin_pocket, slot_line_c, slot_lines (`base.layout` star, `frame.notch` NO ROLE), ring_ear_a/b/c, gear_guard_1 to 3, hanger rows.
- Moved: every column-side row at R 290; foot plates and bolts (`frame_upper.foot_bolts_a/b/c`, all 24 in slots); tray notches (`tray.notch_*_jig`) on a tray that has lost its base plate; `icd.footprint_x/y` 644 x 608 to 789.16 x 683.43.
- Sean scope: receiver_shoulder, collet_axis, loadcell_box (layout Problem 4), ring, stabilizer_ring.
- Survives: top end in plan (31 rows), hood_23c.

**S3 r14 (jack-screw section).**
- Retired: base_frame, base_plate, foot_plate_c as drawn (`frame_upper.foot` identical feet; foot_c keys NO ROLE), gear guards.
- Moved: the whole screw stack +79.44 (`jackscrew.anchor_z`, `anchor_bearing_z`, `thread_start_z`, `length`); load-cell carrier, seat and clamp keys (`loadcell.*` z +79.44, s +16, layout "Also Sean-owned"); couplings, home switches, top guide (`jackscrew.top_guide_z` 1875.5 to 1863.5).
- Sean scope: receiver, collet, core_seat, holder, wingnut, washer, collar, ring, stabilizer_ring; G1 (S3 flange pocket, carried from 12.2).
- Survives: drill top end in section (15 rows).
- S3-2 margins improve on a shorter screw (820.56 against 900); not re-run.

**S4 r8 (base section).**
- Retired: base_plate, receiver_spigot (design_12.4.yaml delete; Quinn DN 28 "seat steel deleted").
- Moved: core_750, line_stop, line_kerf, line_min_core, drill_tube_stub (heights, F-9).
- Sean scope: receiver, collet, collet_105, core_seat, core_seat_105, holder, collar, wingnut, washer, carrier, liner, core_100 (12 of 20 rows): longer collets 3 to 4 x (Quinn receiver note item 4), stand node (`base.stand_node`, `base.stand_node_size` 120 x 120 x 8), G11 washer seat 0.172, G12 holder/receiver gap 0.125 against 0.2.
- Survives: drill_head.

**S6 r7 (section C-C, top end).**
- Retired: node_block_30/150/270, hanger_* x 6, callout_hanger (12.3 R1), ring_ear_a/b/c (12.4 R2), gear guards, foot_plate_c and foot_bolt_c as drawn.
- Moved: rails, carriages, tie posts, top tie plate, anchors, load cells, descent rows, feet, park pin (keys as S1).
- Sean scope: ring, stabilizer_ring.
- Survives: the drive top end (49 rows: back cap, flange, bevels, race, rod, pinions, motors, bushings, couplings, callouts).

**Step 2 record (step2_lift_decision.md).**

| Row | 12.4 effect | Disposition | Key or note |
|---|---|---|---|
| R2-1 sync, homing | none to the method; switch brackets ride the stack | Survives | `jackscrew.anchor_z` |
| R2-2 anchoring | fixed pair survives; block and carrier +79.44 | Moves to 8.6 | `jackscrew.anchor_bearing_z` 1057.94 |
| R2-3 floating nut | none | Survives | |
| R2-4 ring guidance | rails inboard, two runs, printed brackets, ears deleted, one block per carriage | Superseded by 12.4 (fixed by Quinn); bracket detailing to 8.6 | `guide.type`, `guide.rail_face`, `guide.lift_block_count` 1 |
| R2-5 weight and stall path | top end unchanged | Survives; race ratio restated at the new W (F-7) | |
| R2-6, R2-6a screw | Tr14x3 survives; length 820.56 | Survives; bar length re-derived at 8.6 | `jackscrew.length` |
| R2-7, R2-7a motors | none | Survives (model still owed by Sean) | |
| R2-8, R2-9 speed, F_bind | values tied to W | Survives; numbers restated at 8.2 | F-7 |
| R2-10 descent pads | arm rides the stack | Moves to 8.6 | `descent.arm_z` 1034.48 |
| R2-11 park pin | lug moved outboard of top_bracket_a, 0.80 kg | Decision 7 | `park_pin.lug_leg_s_in`, `lug_web_t`, `lug_mass` |
| R2-12 footprint | star 789.16 x 683.43, tip edge 190.0, plywood | Superseded (fixed by Quinn) | `base.footprint_tip_edge`, `base.plywood` |
| R2-13 base carries N5 | base plate and receiver gone; path is stand node, member C, star | Moves to 8.5: the stand is rated to N5 at the new W | `base.stand_node` |
| R2-14 hexapod | deleted (stabilizer on rails, 3 x M8 link) | Superseded; strut test (Design Note 52 (b)) retires | Quinn DN 26 R1; `link.form` |
| R2-15a gear guard | deleted at 12.3 | Superseded; Decision 8 | placeholders.md hazards |
| R2-15b coupling sleeves, c hood, d strap, f camera | positions move with the stack; camera stays between the bottom-bracket feet | Survive | layout "Bottom bracket" feet beside the camera |
| R2-15e hoist | hook height moves +21.05 z_S | Survives; value restated at 8.3 | F-9 |
| R2-16a to o statuses | every ICD text that names the base plate, receiver, ears, feet c or the 644 x 608 footprint | To 8.3 change list, each rewritten on the 12.4 path | 12.4 overlay `icd.*`, `bolt_down.*` |
| R2-17a, b, f | pad clearances, anchor-face fit, KRE32 stud | Move to 8.6 | |
| R2-17c, d, h | process, nut mass, bearing mass | Survive | |
| R2-17e, g, i, j | 2D drawing NOTEs, stale sketch text, `--stale` blind spots, overlay sources | Retire with the freeze | Decision 2 |
| R2-18a torque link collet to receiver | receiver re-seated | Moves to 8.5 | Quinn receiver note |
| R2-18b nut press pads | collet nut on the new stand | Moves to 8.5 | |
| R2-18c nut-housing model | ring side | Moves to 8.6 | |
| R2-18d push-pop | retired | Stays retired | Design Note 34 |

step2_check.py: X2-1, X2-2, X2-4, X2-6 read frozen records and stay true as history; X2-3 (S5 branch) and X2-5 (`--stale` on cited revisions) retire with the freeze.

**Block-out sheet (blockout_2026-12-04.md).**

| Row | 12.4 effect | Disposition |
|---|---|---|
| 1 Columns 1965.40 x 3 | length unchanged (F-2); holes now rail runs, brackets, load-cell clamp | Survives as rough cut |
| 2 Column-top stubs | unchanged | Survives |
| 3 Tie flange OD 620 / ID 400 | r_out 326 | **Stale: OD 652 / ID 400**, 8.17 kg each (was 6.92) |
| 4 Inner web r 200 to 203 | unchanged | Survives |
| 5 Outer web r 307 to 310 | r_out 326 | **Stale: r 323 to 326, about 2039 developed, strip about 2070**, 1.92 kg |
| 6 Foot plates a, b 210 x 90 | identical feet | **Stale: 210 x 210 x 10, qty 3**, 3.46 kg each |
| 7, 8, 9 | retired | On hold (Design Note 54); delete at re-issue |
| Hold list | column holes, load-cell parts, foot holes, tie bores, descent arms, screws, motor mounts, ring parts, park-pin block, sleeves | Foot-plate holes releasable from `frame_upper.foot_bolts_*` (Quinn fixed); hexapod line retires; the rest move to 8.5 / 8.6 |

**S5 (stock map, r2 parked).** Retires unaccepted. Its question (whole on-hand lengths) is answered by the 12.4 stock fit: C 559.96 from a 644, A and B 377.68 from the two 468s; one 644, both 488s, all 1540s and 980s free (`frame.members` source). The S5-1 to S5-3 allocation logic is reused as the cut-list check at 8.7. Design Note 53 rulings lapse except (8) stock unchanged.

## 2. Detailed design Sean now owns

| Item | Source | Step |
|---|---|---|
| Collet stand ("christmas tree") on the stand node pad, bolt pattern into the pad, rated to N5 | Quinn receiver note items 1 to 3; `base.stand_node` | 8.5 |
| Receiver and holder re-seat on the stand (placeholder enters member C and the four wedges, z_S 48 to 68) | 12.4 close section 4; layout Problem 3 | 8.5 |
| Scripted collet generator, collets 3 to 4 x longer (32 to about 96 to 128), segment count, taper, material | Quinn receiver note items 4 to 6 | 8.5 |
| Slice-mode arithmetic on the longer collet (carrier, liner, advance D) | S4 rows carrier, liner; Design Note 34 | 8.5 |
| Stand cross members from the spare 30 x 30 (1 x 600, 5 x 455) if the stand needs them | Quinn note item 5 | 8.5 |
| G11 washer seat 0.172; G12 holder/receiver gap 0.125 against 0.2 | Quinn note item 4 | 8.5 |
| R2-18a torque key collet to stand; R2-18b nut press pads | Step 2 record | 8.5 |
| Load-cell box seat | layout Problem 4; Decision 6 | 8.5 |
| Node wedges and foot gussets: walls, web, T-nut holes, print setup | `base.node_brackets`, `base.foot_gusset*` (envelopes) | 8.5 |
| Drill ring outer edge within r 235 at the three rail azimuths | Quinn note item 4 | 8.6 |
| Ring link holes M8 tapped blind from the underside, helical-coil insert, lock nut under the ring | `link.form`; placeholders.md `ring` | 8.6 |
| Stabilizer bottom bracket for one HGH15CA (flange, torsion box, feet beside the camera) | Quinn note item 6; F-4 | 8.6 |
| Top bracket detailing (flange on one block, blades, M4 counterbores 4.5) | `top_bracket.*`, `guide.block_bolt_cbore` | 8.6 |
| G1 S3 flange pocket; R2-18c nut-housing model | Quinn note item 4; Step 2 | 8.6 |
| Rail mounting to the 60 x 60 x 4 tube (M4 into a 4 mm wall, or rivet nuts), six runs | F-3 | 8.6 |
| Tie ring box at r_out 326: bores, column cut-outs, weld details | `frame_upper.tie_plate_r_out` source "Sean re-draws the box" | 8.6 |
| Anchor block, load-cell carrier and seat at +79.44; R2-17a, b, f; descent arms; screw bar length | Section 1 rows | 8.6 |
| Park pin per Decision 7 | R2-11 | 8.6 |
| The 63 Sean-owned keys: review and sign into params.yaml (61 live, 2 NO ROLE `ring.ear_*` retire) | layout `## Sean-owned changes` | 8.3 |
| Block-out re-issue | Design Note 54 (a) | 8.1 (rough), 8.7 (shop release) |
| BOM, cut list, assembly order | Quinn note item 1 | 8.7 |

## 3. Proposed steps (replace 1.6, 3, 4a, 4b, 5, 4c, 6, 7)

**Geometry of record.** Recommendation: Quinn's 12.4 layout (Step12.4_3D_Handoff.docx, out/jig3d_start.FCStd, proposed_overlay_12.3.yaml plus proposed_overlay_12.4.yaml, design_12.4.yaml) becomes the geometry of record once its keys land in params.yaml at 8.3. The 2D set S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 is frozen as history: records marked `superseded_by: Quinn 12.4 layout (Design Note 55)`, PNGs and summaries stay in docs/sketches/, no new 2D revision. Detail parts are built per part (LLM-PLM, A.14) against params.yaml and checked against the layout; orientation checks use rendered sections from the build.

Rejected alternatives:
- Revise all five sketches to 12.4: 278 moved and 52 retired rows, most checks re-derived, 1063 controls, M1 and M2 per sketch, to redraw in 2D what the 3D layout already holds.
- Revise S4 only, as the stand and collet sketch: the collet generator and stand are 3D parts whose own section render shows the same thing; a 2D spec would carry a second copy of their dimensions.

Spawn budget: about 22 spawns for 8.1 to 8.8 on the straight path. Every step runs red-first before production. Run rule (Quinn note 2026-11-28 item 1): tests on what changed, full suite at 8.3 and 8.8 only.

| Step | Objective | Assigned To | TDD stages | Gate and stops for Sean |
|---|---|---|---|---|
| 8.0 | Re-plan (this file) | The Manager | n/a | STOP RP-0: Decisions 1 to 10 |
| 8.1 | Block-out re-issue r2 (rough cut): docs/blockout/blockout_2026-12-0X.md from the 12.4 layout; rows 3, 5, 6 corrected, 7 to 9 deleted, new rows (base members, floor pads, stand pad blank, plywood sheet, rails per Decision 3); hold list re-based | The Engineer (sheet and check script), The Loftsman (hand-checks every released size and the stock fit) | `blockout_check.py`: each row's size and qty evaluated from params plus Quinn's 12.3 and 12.4 overlays; one run from a stock length per piece. Red-first on the 2026-12-04 sheet (rows 3, 5, 6 fire); Z the new sheet; B planted r 310, planted 210 x 90, planted "6 runs from 4 rails" | Sean releases the sheet. Runs in parallel with 8.2 |
| 8.2 | Freeze and restatement: mark the five accepted records superseded; close S5 r2 unaccepted; Step 2 record section 6 "12.4 dispositions" (section 1 table above, row by row); W and the W-dependent numbers restated from the 12.4 model masses; Open Questions brought to ANSWERED or OWNED (old Step 3) | The Engineer (record, Q3-1, freeze), The Systems Engineer (review: no Step 2 decision lost or silently reversed) | `step3_check.py` Q3-1 per Detail 3 (red on the current table); `step82_check.py`: every R2 row, every Design Note 54 item and every hold-list line has a disposition (red on an empty section 6); `--stale` reports 0 records checked after the marks | Sean confirms the restated record and owners. Stop if the race ratio at the new W exceeds 1.0 (to Quinn) |
| 8.3 | Params and tests (old 4a, 4b, 4c): Quinn's 12.3 and 12.4 keys into params.yaml (fixed keys DECLARED by Quinn, 63 Sean-owned signed by Sean, deleted parts VOID with reason); docs/sketches overlay reduced; R2-16 statuses and ASSEMBLY.md load path rewritten on the stand-node path; tests dispositioned | The Engineer (change list, audit script, edit), The Software Engineer (signs audit and list), The Systems Engineer (ASSEMBLY.md ICD and load path) | Detail 4 audit A4-1 to A4-4, red-first on an empty list; pytest collected / pass / fail before and after (Quinn's 12.4 close: 694 / 55) | Sean approves the list (gate 1), then the execution (gate 2). ASSEMBLY.md ICD rows wait on Quinn's N8, N9 |
| 8.4 | Detailed-design work order and CAD test suite (LLM-PLM 7.2) for 8.5 and 8.6: part list, interfaces to Quinn's fixed items, build location, per-part tests (placement, clearance g_min 10, envelope within the layout, hole callouts, printed parts within 300 mm, orientation), naming (F-8) | The Engineer (work order and suite), The Software Engineer (signs suite), The Designer (params-level completeness review per part, LLM-PLM 8.4) | Suite red on stubs before any part geometry | Sean approves the work order |
| 8.5 | Base and stand package: stand on the node pad, receiver and holder re-seat, collet generator and first collets, slice-mode arithmetic, cross members if needed, load-cell box seat, wedge and gusset detail, G11, G12, R2-13, R2-18a, R2-18b | The Engineer (build), The Loftsman and The Topologist (one combined cross-review with 8.6: placement, core upright, nothing inverted), The Designer (exploratory gate on completeness, production gate on quality; image-capable) | 8.4 suite green; section renders of the stand and collet | M2: Sean checks the stand and collet section renders for orientation (core upright, collet sense); stop on any part that changes a Quinn-fixed item |
| 8.6 | Rings, columns and rail hardware package: ring outline within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket detail, rail mounting, tie ring box at r 326, anchor and load-cell carrier at +79.44, descent arms, park pin per Decision 7, G1, R2-17a/b/f, R2-18c, screw bar length | as 8.5; runs in parallel with 8.5 | as 8.5 | M2 on the ring and bracket renders; stop if a bracket cannot keep g_min 10 inside the layout envelope |
| 8.7 | BOM, cut list, assembly order (document), and the shop-release block-out | 8.7.1 The Software Engineer (suite), 8.7.2 The Engineer (outline and coverage matrix), 8.7.3 The Engineer (write; BOM and cut list generated by script from params), 8.7.4 The Designer (review: assembly order, poka-yoke) and The Engineer (fix) | Suite, outline, write, revise (A.6.2); cut-list check reuses S5-1 to S5-3 logic against `stock.on_hand`; number audit against params | Sean approves; block-out r3 released for shop |
| 8.8 | Manager close: re-run every check of 8.1 to 8.7, pytest, accumulator entries; push for Quinn | The Manager | Re-run with hash comparison | Sean, then push |

Execution order: 8.0, 8.1 with 8.2, 8.3, 8.4, 8.5 with 8.6, 8.7, 8.8.

## 4. What starts at once without Sean, and the first block-out re-issue

Starts at once (no decision needed):
1. 8.1 draft and `blockout_check.py` red-first on the Quinn-fixed rows. Release waits for Sean.
2. W restatement from the 12.4 model masses, and the race ratio at the new W (8.2 input; report only).
3. A draft batch 7 to Quinn, held for Sean to send: rail count (F-3), the one-block estimate (F-4, note only), N8 and N9 (ICD authority, still open, block 8.3 ASSEMBLY.md rows), race ratio if above 1.0.

Waits for Sean: anything that edits params.yaml (8.3), marks records (8.2, Decision 2), buys rails (Decision 3), or releases a cut.

First block-out re-issue (what the shop can cut from the 12.4 layout now; rough, cut long, no holes unless stated):

| # | Part | Qty | Stock | Finished size (mm) | Source |
|---|---|---|---|---|---|
| 1 | Column a, b, c | 3 | Steel tube 60 x 60 x 4 | 1965.40 | 12.3 `top_tie_z` 1975.4 - foot 10 |
| 2 | Column-top stub | 3 | Steel tube 60 x 60 x 4 | 40 | unchanged |
| 3 | Tie ring flange, top and bottom | 2 | S355 plate 5 | annulus OD 652, ID 400 | `tie_plate_r_out` 326, `tie_plate_r_in` 200 |
| 4 | Tie ring inner web | 1 | Steel strip 3 | 40 high, r 200 to 203, about 1266 developed | unchanged |
| 5 | Tie ring outer web | 1 | Steel strip 3 | 40 high, r 323 to 326, about 2039 developed (strip about 2070) | `tie_plate_r_out` 326 |
| 6 | Column foot plate (identical) | 3 | Steel plate 10 | 210 x 210; 8 x M8 clearance holes at +-60, +-90 along on +-15 across, released | `foot_plate_x`, `foot_plate_y`, `foot_bolts_*` |
| 7 | Base member C | 1 | 30-6060 (on-hand 644) | 559.96, square both ends | `frame.members` |
| 8 | Base members A, B | 2 | 30-6060 (on-hand 468 x 2) | 377.68 long point, 30 deg mitre one end, short point 343.04 | `frame.members` |
| 9 | Floor pad | 3 | Steel flat 2 | 210 x 60 | `base.floor_pad` |
| 10 | Stand node pad blank | 1 | Steel plate 8 | 120 x 120, no holes (stand bolt pattern held to 8.5) | `base.stand_node_size` |
| 11 | Plywood sheet | 1 | 3/4 in plywood | 914.4 x 914.4; drill per Decision 10 | `base.plywood` |
| 12 | HGR15 rail, upper runs | 3 | 1200 kit rail | 701.4 | `guide.rail_length` |
| 13 | HGR15 rail, lower runs | 3 | 1200 rail (one kit rail plus two bought, Decision 3) | 762.8 | `guide.rail_length_low` |

Held: column holes, tie ring bores and cut-outs, all printed parts, stand, collets, ring parts, brackets, load-cell parts, descent arms, screws and motor mounts, park-pin parts.

## 5. Decisions for Sean (STOP RP-0)

1. **Block-out rows 3, 5, 6 (docs/blockout/blockout_2026-12-04.md): hold today (Rec.).** They are undersized against the 12.4 layout (F-1). Rejected: keep released (an OD 620 flange cannot become 652).
2. **Geometry of record (Step12.4_3D_Handoff.docx, jig3d_start.FCStd): Quinn's 12.4 layout; 2D set frozen as history (Rec.).** Section 3. Rejected: revise all five; revise S4 only.
3. **Rails (step12.4_engineer_layout.md "Rails"): buy two HGR15 rails 1200 (Rec.).** Six runs need six rails (F-3). Rejected: ask Quinn to re-split the runs (moves travel 625, a Quinn-fixed item).
4. **Stabilizer block count (proposed_overlay_12.4.yaml `printed.k_rot_flange_twist`, layout "Bottom bracket"): build one block as Quinn ruled and send him the hand estimate as a note (Rec.).** Low band 0.109 against 0.143 (F-4). Rejected: two blocks per stabilizer carriage (needs nine blocks, one bought; Quinn ruled against it).
5. **Old Step 5 prose record for Quinn (gameplan Detail 5): drop; the 8.3 change list goes to Quinn on push (Rec.).** Quinn authored the configuration. Rejected: keep the four-stage prose record.
6. **Load-cell box (layout Problem 4; sketch3d/plan_base.png): screw it to the plywood sheet beside foot c (Rec.).** No new member. Rejected: a bracket on member C.
7. **Power-off hold (step2_lift_decision.md R2-11; Design Note 51 (D3)): lead-only hold with an enable lamp, park pin dropped (Rec.).** The Tr14x3 self-locks for mu above 0.0738 against 0.15 ASSUMED; drops the lug, block, flag, switch and a column-a weld. Rejected: keep the park pin as re-placed by Quinn.
8. **Gear guard (sketch3d/placeholders.md "Not drawn (hazards)"): accept Quinn's deletion; a drivers-locked-out rule goes into the 8.7 assembly order (Rec.).** Rejected: redesign a guard now.
9. **Step list (section 3): approve 8.1 to 8.8 and the rosters (Rec.).**
10. **Plywood holes (Step12.4_3D_Handoff.docx section 4.1): match-drill through the assembled star (Rec.).** The holes then match the parts. Rejected: drill from the DOCX template first.

## 6. Gameplan lines to change (orchestrator, at the open save point)

Format as research/sean/cr_scratch/step1.6_manager_open.md section 5. Where a line is long, Old holds a fragment that is unique in the gameplan at this open; replace that fragment only. Items 2 to 10 apply when Sean answers STOP RP-0 (Decision 9); item 12 takes his rulings.

1. Header, l.78.
Old:
```
**Current step:** re-plan from Quinn's 12.4 handoff (Design Note 54, 2026-12-07; 1.6 S5 stopped at r2);
```
New:
```
**Current step:** 8.0 re-plan opened by Manager 2026-12-07 (research/sean/cr_scratch/step_replan_manager_open.md: findings F-1 to F-11, STOP RP-0 Decisions 1 to 10, Steps 8.1 to 8.8 replacing 1.6, 3, 4a, 4b, 5, 4c, 6, 7); Quinn's 12.4 handoff received (Design Note 54; 1.6 S5 stopped at r2);
```

2. Header, l.69.
Old:
```
**Document(s) under work:** cut jig configuration: 2D sketch set (LLM-PLM section 8.4), then the upper assembly and any base redesign it requires
```
New:
```
**Document(s) under work:** cut jig detailed design on Quinn's Step 12.4 layout (geometry of record from Step 8.3, Design Note 55): block-out, params and tests, part design for the stand, collets, rings, brackets and column hardware, BOM, cut list and assembly order; the 2D sketch set S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 frozen as history
```

3. Objectives, insert after the line `8. No extrusion cut, no production CAD for the upper assembly and no 3D sketch assembly this week. Upper-assembly CAD is scoped at the week-close gate (Step 7 placeholder).`
New line:
```
9. (Design Note 55, 2026-12-07) Quinn's 12.4 layout fixes the configuration; Objectives 2, 5, 7 and 8 are superseded. Sean owns the detailed design: block-out re-issue, params and tests on the 12.4 keys, part design (stand, collets, rings, brackets, column hardware), BOM, cut list and assembly order (Steps 8.1 to 8.8).
```

4. Steps row 1, Status cell (fragment).
Old:
```
1.6 (S5) open 2026-12-05 (step1.6_manager_open.md) |
```
New:
```
1.6 (S5) stopped at r2 2026-12-07 and closed unaccepted (Design Notes 54, 55); S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 frozen as history at Step 8.2 |
```

5. Steps row 1.6 (S5), Status cell (fragment).
Old:
```
Open 2026-12-05 (research/sean/cr_scratch/step1.6_manager_open.md); STOP S5-0 pending |
```
New:
```
Superseded 2026-12-07 (Design Note 55): S5 r2 parked in wip/, closed unaccepted at Step 8.2; the stock question is answered by the 12.4 stock fit; S5-1 to S5-3 logic reused at 8.7 |
```

6. Steps rows 3, 4a/4b, 5, 5.1, 5.2, 5.3, 5.4, 4c, 6, 7: in each row beginning `| 3 | Open-question closeout`, `| 4a, 4b | Params and test change list`, `| 5 | Week-close configuration record`, `| 5.1 | Test suite for the record`, `| 5.2 | Topic-sentence outline`, `| 5.3 | Write the record from the outline`, `| 5.4 | Revise; echo-site and fact audit`, `| 4c | Execution after Quinn's review`, `| 6 | Manager week close`, `| 7 | Upper-assembly CAD`, the Status cell.
Old:
```
Not started |
```
New (per row):
```
Superseded 2026-12-07 by Step <n> (Design Note 55) |
```
with <n>: row 3 to 8.2; 4a, 4b to 8.3; 5 and 5.1 to 5.4 to "none (dropped, Decision 5)"; 4c to 8.3; 6 to 8.8; 7 to 8.4 to 8.6.

7. Steps table, insert after the row beginning `| 7 | Upper-assembly CAD: placeholder` the rows:
```
| 8.0 | Re-plan from Quinn's 12.4 handoff | The Manager | n/a | Opened 2026-12-07 (research/sean/cr_scratch/step_replan_manager_open.md); STOP RP-0 pending |
| 8.1 | Block-out re-issue r2 (rough cut) from the 12.4 layout: rows 3, 5, 6 corrected, 7 to 9 deleted, base members, floor pads, stand pad blank, plywood, rails | The Engineer (sheet, blockout_check.py), The Loftsman (hand check of sizes and stock fit) | blockout_check.py red on the 2026-12-04 sheet, Z new sheet, B planted r 310, 210 x 90, 6 runs from 4 rails | Not started |
| 8.2 | Freeze and restatement: five accepted records marked superseded; S5 r2 closed; Step 2 record section 6 (12.4 dispositions); W and W-dependent numbers restated; Open Questions ANSWERED or OWNED | The Engineer, The Systems Engineer (review), Sean | step3_check.py Q3-1 and step82_check.py red-first; --stale 0 records after the marks | Not started |
| 8.3 | Params and tests: 12.3 and 12.4 keys into params.yaml (63 Sean-owned signed), overlay reduced, R2-16 statuses and ASSEMBLY.md on the stand-node path, test dispositions | The Engineer, The Software Engineer (signs audit), The Systems Engineer (ASSEMBLY.md), Sean (list, then execution) | A4-1 to A4-4 red on an empty list; pytest before and after | Not started |
| 8.4 | Detailed-design work order and CAD test suite (LLM-PLM 7.2) for 8.5 and 8.6 | The Engineer, The Software Engineer (signs suite), The Designer (params-level completeness) | Suite red on stubs before geometry | Not started |
| 8.5 | Base and stand package: stand on the node pad, receiver and holder re-seat, collet generator, slice arithmetic, cross members, load-cell box seat, wedge and gusset detail, G11, G12, R2-13, R2-18a, R2-18b | The Engineer, The Loftsman and The Topologist (combined cross-review with 8.6), The Designer (exploratory and production gates, image-capable), Sean (M2 on section renders) | 8.4 suite green; section renders | Not started |
| 8.6 | Rings, columns and rail hardware package: ring within r 235 at the rails, link holes, one-block stabilizer bracket, top bracket, rail mounting, tie ring box at r 326, anchor and load-cell carrier, descent arms, hold per Decision 7, G1, R2-17a/b/f, R2-18c | as 8.5 | as 8.5 | Not started |
| 8.7 | BOM, cut list, assembly order; block-out r3 shop release (8.7.1 suite, 8.7.2 outline and matrix, 8.7.3 write, 8.7.4 revise) | The Software Engineer (suite), The Engineer (outline, write, fix), The Designer (review) | Suite, outline, write, revise; cut-list check on stock.on_hand; number audit | Not started |
| 8.8 | Manager close: re-run every 8.x check and pytest, accumulator, push | The Manager, Sean | Re-run with hash comparison | Not started |
```

8. Execution order line.
Old:
```
**Execution order:** 0, 1.0 (batch 1 to Quinn first, then the harness), 1.1 (S1), 1.2 (S2), 1.3 (S3), 1.4 (S4), 1.5 (S6), 2, 1.6 (S5), 3, 4a, 4b, 5.1 to 5.4, Quinn's review on pull, 4c, 6.
```
New:
```
**Execution order:** 0, 1.0 (batch 1 to Quinn first, then the harness), 1.1 (S1), 1.2 (S2), 1.3 (S3), 1.4 (S4), 1.5 (S6), 2, 1.6 (S5, stopped at r2); from 2026-12-07 (Design Note 55): 8.0, 8.1 with 8.2, 8.3, 8.4, 8.5 with 8.6, 8.7, 8.8.
```

9. Step details: insert after the line beginning `**Detail 7. Upper-assembly CAD.**`
```
**Detail 8. Detailed design on the 12.4 layout (Design Note 55).** Scope, rosters, TDD stages and gates per step: research/sean/cr_scratch/step_replan_manager_open.md sections 2 and 3. Details 1 (common), 1.6, 3, 4, 5 and 6 stand as history; Detail 4's audit A4-1 to A4-4 and Detail 3's Q3-1 carry into 8.3 and 8.2. Run rule: tests on what changed; full pytest at 8.3 and 8.8 only; no check_sketch.py --controls (records frozen).
```

10. Context Recipes: insert after the row beginning `| 6 | The Manager | this gameplan, all Step 1 to 5 outputs`
```
| 8.1 | The Engineer, The Loftsman | blockout_2026-12-04.md, research/quinn/sketch3d/proposed_overlay_12.3.yaml and proposed_overlay_12.4.yaml, step12.4_engineer_layout.md (Rails, Base re-layout, Column c foot), step_replan_manager_open.md section 4 |
| 8.2 | The Engineer, The Systems Engineer | step2_lift_decision.md, step_replan_manager_open.md sections 1 and 2, Open Questions, Design Notes 47 to 55, research/quinn/sketch3d/out/jig3d_start.FCStd (masses) |
| 8.3 | The Engineer, The Software Engineer, The Systems Engineer | params.yaml, docs/sketches/proposed_params.yaml, Quinn's 12.3 and 12.4 overlays, step12.4_engineer_layout.md Sean-owned changes, Detail 4, ASSEMBLY.md, tests/ |
| 8.4 to 8.6 | The Engineer, The Software Engineer, The Designer, The Loftsman, The Topologist | Step12.4_3D_Handoff.docx, jig3d_start.FCStd, design_12.4.yaml, placeholders.md, clash_report.md, params.yaml after 8.3, supplements/llm_plm_cad.md (7.2, 7.6, 8.4), Notes from Quinn 2026-12-07 |
| 8.7 | The Software Engineer, The Engineer, The Designer | params.yaml, bom_stock_allocation.md, 8.5 and 8.6 outputs, method/tdd_method.md, supplements/writing-guides/structure.md |
```

11. Open Questions, row Q11, Owner cell (fragment).
Old:
```
| Sean (contributor making the change), Step 4 |
```
New:
```
| Sean (contributor making the change), Step 8.3 |
```

12. Design Notes, insert after the line beginning `**54. Quinn's Step 12.4 handoff received`
```
**55. Re-plan on the 12.4 layout (Sean, 2026-12-0X; source research/sean/cr_scratch/step_replan_manager_open.md section 5).** [Placeholder for Sean's STOP RP-0 rulings, one per decision: (1) block-out rows 3, 5, 6; (2) geometry of record; (3) rails; (4) stabilizer block count; (5) Step 5 record; (6) load-cell box; (7) power-off hold; (8) gear guard; (9) step list; (10) plywood holes.]
```

13. Progress Log, insert after the line beginning `| 1.6 | 2026-12-07 | Quinn's 12.4 handoff pulled`
```
| 8.0 | 2026-12-07 | Re-plan opened by Manager (`research/sean/cr_scratch/step_replan_manager_open.md`): F-1 to F-11 (block-out rows 3, 5, 6 undersized; six rail runs need six rails; one-block stabilizer low band 0.109 against 0.143 by hand; --stale blind to 12.4); impact 487 accepted rows: 52 retired, 278 moved, 39 to Sean, 118 survive; Steps 8.1 to 8.8 proposed; STOP RP-0 Decisions 1 to 10. --stale 5 records 0 differences. |
```

14. docs/blockout/blockout_2026-12-04.md is a shared file, edited only on Decision 1: append to the HOLD NOTICE paragraph, after "this sheet will be re-issued from the 12.4 layout.":
```
 Rows 3, 5 and 6 are also on hold (Design Note 55): the 12.4 tie ring is r 200 to 326 (OD 652) and the three column feet are identical, 210 x 210 x 10.
```
