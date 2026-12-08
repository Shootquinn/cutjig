## Corrections to the brief

1. **Line-length rule against "Repository Sync kept as is".** Sync item 6 is 619 characters in the archive. It is copied byte-for-byte (diff empty), so it is the one line over 600.
2. **Bracket direction reverses Quinn's 12.4 stabilizer hang.** In params, the stabilizer carriage hangs 235 below the stabilizer ring (`guide.stab_hang_offset`). Ruling 5 stands it about 300 above. The keys are listed in section 5.
3. **Drive top end step.** Design Note 60 (d) D2 gives the bevels, pinions and support boxes their own step after 8.6. The brief's open steps stop at 8.8, so it is carried as a design note and left unscheduled. `ring.support_box_holes` stays ASSUMED until that step runs.
4. **test_P10 rewrite (B7-3 (b)).** The test is in shared tests/test_params_bom.py, so 8.6 does the rewrite. The "no tests/ edits" rule covered this compaction only.
5. **N6** is closed by the 8.5 arithmetic: 625.0 clear against 500 (step8.5_engineer_exploratory.md 3.4).

## 1 Counts

| File | Before lines / bytes | After lines / bytes |
|---|---|---|
| research/sean/gameplan.md | 1368 / 606397 | 294 / 34749 |
| research/sean/archive/gameplan_2026-12-08.md | (new) | 1368 / 606397, byte-identical (cmp) |
| cr_scratch/step1_quinn_batch7.md | 21 / 6133 | 21 / 6319 |
| cr_scratch/step1_quinn_batch8.md | 15 / 3735 | 15 / 3910 |

## 2 Rulings carried

| Gameplan ruling | Source |
|---|---|
| 1 Sean owns detailed design; model is a layout, sizes are envelopes | Notes from Quinn 2026-12-07 (12.4) item 1; Quinn DN 29 |
| 2 Package: DOCX + jig3d_start.FCStd | same, item 2; Quinn DN 29 |
| 3 Columns R 290, tie ring r_out 326, screws inboard of rails | item 3; Quinn DN 27 |
| 4 One uncut 1200 rail per column, both carriages; fourth spare; buy two only on a one-line numeric case | item 6; Quinn DN 29; B7-1 answer; brief |
| 5 Brackets about 300 / 300, each within 300 print; travel 625, capture 500 | item 6; Quinn DN 27, 29 |
| 6 One HGH15CA per carriage, 6 used, 2 spare | item 6; Quinn DN 29 |
| 7 Stiffness closed | item 3; Quinn DN 29 |
| 8 Free-standing star on plywood | item 3; Quinn DN 29 |
| 9 Receiver and collets | Notes 2026-12-07 receiver items 1 to 6; Quinn DN 28 |
| 10 No qualification testing | Quinn 2026-12-08 (brief) |
| 11 Minimise welding | Quinn 2026-12-08 (brief) |
| 12 High printed share, report by part count | Quinn 2026-12-08 (brief) |
| 13 Questions to Quinn: rare, design intent only | Notes 2026-11-28 item 5; memory rules |
| 14 Spare extrusion 1 x 600, 5 x 455 | item 5; Quinn DN 28 |
| 15 Drill top end background | Notes 2026-11-28 items 2 to 5, 7 |
| 16 Test runs on what changed | Notes 2026-11-28 item 1 |

## 3 Items removed

| Item | Where it stood | Reason |
|---|---|---|
| PZRT T-nut pull test "after the design closes" | DN 61 (b); 8.5 Progress row | Ruling 10; the T-nut stays ASSUMED at its arithmetic rating |
| Rail seat straightness dialled along each run before fitting | 8.6 row; `guide.rail_seat_straightness` source; work order 6.2 row 14, 7.1; Engineer 8.6 section 3 | Ruling 10 |
| Rail straightness and parallelism against coaxiality [2], [3] | 8.6 row | Ruling 10; allocations stay as arithmetic |
| Dial each rail on both faces in 8.7 inspection | Loftsman F5 | Ruling 10 |
| Re-torque step for bolts clamping printed parts | 8.7 row | Ruling 10 |
| Re-shim and re-check pads after any full-stall stop; 8.7 inspection list | Designer 3(a), P-10 | Ruling 10; pads shimmed once at fitting |
| T-032 strap clearance measured at 8.7 assembly | DN 60 (d) D6 | Ruling 10 (hardware check gate) |
| R2-14 strut-and-joint test; "Step 4 strut test certifies" | DN 52 (b), DN 47 add. 4 (m) | Ruling 10; hexapod already retired |
| 8.7 prose TDD stages 8.7.1 to 8.7.4 and number audit | 8.7 row | Brief: tables plus a script check |
| Two rail runs per column | Notes 2026-12-07 item 3; `guide.type`; N2 | Ruling 4 |
| Buy two rails; runs 3 x 701.4, 3 x 762.8 | DN 55 (3); work order row 16; Designer section 4 rails row | Ruling 4 |
| Block-out r2 rows 12, 13 (cut rail runs) | DN 56; docs/blockout/blockout_2026-12-07.md | Ruling 4; r3 at 8.7 drops them (shared file not edited) |
| All six runs at 701.4 option | Loftsman F8; B7-1 (b) | Ruling 4 |
| N17 rail-run question | Open Questions | Closed by ruling 4 |
| One-block stiffness estimate 0.162 / 0.109 against 0.143; "note Quinn" | N18, B7-2, DN 55 (4) clause, replan F-4 | Ruling 7 |
| Bracket stiffness change figures (-1.8 %) | DN 60 (d) D1 | Ruling 7; the keep-out clearance is carried |
| "No stiffness rerun" reminders in step text | Notes item 6 | Folded into ruling 7 |
| Sketch-era echo values (travel 650, screws 800 to 900, 911 bar) | Echo Site Registry | Superseded by 12.4; archive |

## 4 Welded and machined parts in the 8.x plan

Printed share today, by instance (work order 1.1 and the 8.6 build): 26 printed of 77 with three rails, 33.8 % (DERIVED). The 8.6.3 targets reach up to 47 of 77, 61 %, if every conditional printed target passes its arithmetic (DERIVED).

| Part (qty) | Step | Make now | 8.6 conversion target |
|---|---|---|---|
| column (3) | 8.6 | welded tube + foot plate + top stub (M-7) | bolted foot (printed socket or through-bolted angles), bolted top; no weld |
| tie_ring (1) | 8.6 | welded S355 box, rolled webs (M-8) | flat laser-cut ring bolted to the column tops, or printed segments <= 300 |
| descent_arm (3) | 8.6 | flat-bar weldment (M-5) | bolted flats or printed arm, rated at N5 1852.90 N, 233.9 N m |
| `frame_upper.weld_sequence` | 8.6 | weld plan | VOID if the three above hold |
| drill_ring (1) | 8.6 | 6061 plate 12, profile-cut, tapped | stays metal: drill load, stall-up 402.61 N on tapped M5, OD over 300 |
| stabilizer_ring (1) | 8.6 | 6061 plate 20 | stays metal: KRE32 studs, link rods, OD over 300 |
| roller_carrier (3) | 8.6 | steel 10, machined | printed after the KRE32 collar is set |
| anchor_block + cover (3 + 3) | 8.6 | 6061 machined | printed |
| loadcell_carrier (3) | 8.6 | steel machined | printed |
| loadcell_seat (3) | 8.6 | steel L | printed, 2 x M8 through the tube |
| top_guide (3) | 8.6 | 6061 machined (M-4) | printed body, steel washer at the stop face |
| descent_pad (3) | 8.6 | steel, machined | stays steel: N5 landing every capture, wear face |
| coupling_sleeve (3) | 8.6 | bent 1 mm sheet | printed or deleted |
| washer plates (6) | 8.6 | steel 3 x 40 x 40 | stay steel: bolt heads on printed flanges |
| jackscrew (3) | 8.6 | Tr14x3 bar, ends turned | stays: bearing journals |
| stand_node_pad (1) | 8.5 closed | steel plate 8, drilled | drilled only; reopen only if Sean reopens 8.5 |

## 5 Params keys 8.6 must change (params.yaml not edited here)

| Key | Now | 8.6 change |
|---|---|---|
| `guide.type` | two runs per column, two stabilizer blocks | one uncut 1200 rail per column, both carriages, one block each |
| `guide.rail_length` | 701.4 cut run, expr on stroke | kit length 1200, uncut (or VOID in favour of `guide.kit_rail_length`) |
| `guide.rail_length_low` | 762.8 lower run | VOID |
| `guide.stab_carriage_span` | 61.4; feeds the `rail_length_low` expr; source "two blocks" | one-block carriage length only; cut-run use void |
| `guide.stab_block_pitch` | 61.4 | VOID (one block) |
| `guide.ring_bracket_offset` | 55.7; expr reads VOID `ring.nut_housing_height` | about 300, new expr |
| `guide.stab_hang_offset` | 235 below the stabilizer | replaced by about 300 above |
| `guide.stab_lower_block_offset`, `guide.stab_bracket_offset` | 600 (Quinn 12.3) | VOID or set to the new offset |
| `guide.stroke` | 625, expr reads `ring_bracket_offset` | re-derived on the new layout |
| `guide.rail_bolt_end` | cut ends 21.4 / 22.8 | factory ends |
| `guide.rail_seat_straightness`, `icd.coaxiality_chain` source | "dial before fitting, 8.7 inspection" | allocation only, no dial step |
| `guide.k_stab_couple`, `guide.stiffness_stabilizer_frame` | source "one-block estimate open as B7-2 (N18)" | clause deleted; values stand |
| `top_bracket.*`, `bottom_bracket.*` | 12.4 envelopes; `bottom_bracket.flange_half` "both blocks" | redesigned brackets |
| `frame_upper.weld_sequence`, `descent.cleat_bolts`, `top_guide.column_bolts` | weldment, cleat sf 1.68, [2, 9.0, 9.0] | per 8.6.2 and 8.6.3 |
| `link.cut_length`, `top_guide.stop_face_z` | absent | NEW |
| `chain.H`, `collet.slit_length` and the D5 B set | Step 7 values | one atomic write (Loftsman F3) |
| `icd.mass_target` | 40 kg | VOID (B8-3 retired) |
