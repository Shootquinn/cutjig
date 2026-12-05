# Step 1.6 Manager Open (sean): S5 stock map

Date: 2026-12-05. Step-open pull: orchestrator (DECLARED; not run here). Sources: gameplan header, Steps rows 1, 1.6, 2, 3, detail 1 common (incl. operator-task table, rubric applicability, M1 controls and blinding), K table rows K1 to K9, detail 1.6, detail 2 (X2-3, l.476 and l.481), Context Recipes rows 1.1 to 1.6, Design Notes 5, 7, 13, 25 (status at the Step 2 close, l.1036), 37 C4 and addendum ("Steel tube + tie plate"), 47 to 52 with addenda, Echo Site Registry (l.1185, 1187, 1189 to 1191, 1193), Open Questions, Progress Log rows for Step 2 (2026-12-03 to 2026-12-05); `step2_manager_close.md` sections 0, 5, 7, 9, 10, 13; `step2_manager_open.md` (structure, 3.0, P1, P6, sections 4 to 6); `step1.5_manager_open.md` (P1, P2, P3, P4, P5, P6, P8, P9, ORCH-B, P10, section 5); `step2_lift_decision.md` (R2-4, R2-10, R2-11, R2-14, R2-16, section 4); `step2_systems_engineer_checklist.md` NOTE 3 and `step2_systems_engineer_p4_recheck.md` (PR2 NOTE 3); accepted records S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 in `docs/sketches/` (specs `features`, `not_drawn`; checks JSON `accepted`, `superseded_by`, `keys_read`; S6 r7 RPT `s6_members_stock`; `checks_s6.py` l.1545 to 1550); `check_sketch.py` l.1 to 60, 110 to 160, run_sketch record writer; `sketch_common.py` l.45 to 125 (views, setup_figure), k3; `step2_check.py` x2_3 and `latest_accepted`; `bom_stock_allocation.md`; `params.yaml` `stock.*`, `frame.*`, `profile.*`, `hoist.*`, `column.*`; overlay `frame_upper.*`, `guide.*`, `hanger.*`, `descent.*`, `park_pin.*`, `loadcell.*`, `jackscrew.top_guide_z`, `anchor_block_*`; `docs/blockout/blockout_2026-12-04.md`; `tests/test_params_bom.py` test_P3_*; `research/sean/accumulator.md` (Manager, Engineer, Software Engineer, Designer); `method/operational_guide.md` A.3.1, A.4, A.5.2, A.5.3, A.12.1, A.12.5, A.12.6; critical-path R16 (l.210) and S5 (l.98).

Runs at this open (MEASURED; TMP and TEMP on `D:/Unleashed Robotics/_scratch/cutjig/tmp`, PYTHONDONTWRITEBYTECODE=1; logs in `D:\Unleashed Robotics\_scratch\cutjig\open3\o16\`): `git log` HEAD 8cf4d57 ("Step 2 closed (Design Note 52) ..."), `git status` clean before and after. `check_sketch.py --stale`: 5 records (s1 r16, s2 r16, s3 r14, s4 r8, s6 r7), 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 137 shared rows, section_true on 7; rc 0, 19 s wall. `step2_check.py --json`: X2-1, X2-2, X2-4, X2-5, X2-6 pass; X2-3 deferred "S5 branch deferred to 1.6 close", members `rail_c`, `carriage_c`, `ring_ear_c`, branches s6 pass, s5 deferred; rc 0, 26.1 s. `_scratch/cutjig/tmp` 2 entries (`mpl`, `system-commandline-sentinel-files`) before and after.

TDD precondition (A.4, tdd_method): S5 produces a figure and a checks record, not prose. Its suite is S5-1 to S5-3 (S5-4 if ruled), the `allocation` record field with its own Z and B, the X2-3 S5 branch, and K1 to K4, K9. None of `s5_spec.yaml`, `checks_s5.py`, `stubs/s5_stub.py`, S5 fixtures or manifest entries exists (MEASURED: `ls docs/sketches/stubs`, grep `s5` in `fixtures/manifest.yaml`, `fast.yaml`). Detail 1 common (c) red-first runs before the script; The Software Engineer reviews (c) before (d) (CLAUDE.md; Context Recipe "1.2 (S2) to 1.6 (S5), step (c)"). LLM-PLM is active only as far as detail 1 common requires (spec, overlay); S5 draws no geometry.

Numbering: findings F16-1 to F16-21, done criteria DC16-1 to DC16-13, sub-steps P1 to P10. Stops: STOP S5-0 (open), STOP S5-A (only if P1 raises a decision beyond S5-0), STOP M2. File names carry `step1.6_`. Scratch root `D:\Unleashed Robotics\_scratch\cutjig\open3\`.

Corrections to the brief: none.

## 0. Findings at open

Numbers are MEASURED (read from a file or a run at this open), DERIVED (arithmetic on those, premise stated) or DECLARED (Quinn, Sean, or a file's own tag). Lengths in mm.

| # | Finding | Basis | Owner |
|---|---|---|---|
| F16-1 | **Accepted state is clean.** Five accepted records, `accepted` true, `superseded_by` null; S1, S2, S3, S6 note "Design Note 50 (a) and addenda, STOP M2-L 2026-12-04", S4 "Design Note 50 addendum 3 (re-run, pixel-identical to r7)". Checks 20/20, 22/22, 16/16, 14/14, 28/28. `--stale` 0 differences, deps 0 exempt. HEAD 8cf4d57, tree clean. X2-3 deferred, S6 branch pass on `rail_c`, `carriage_c`, `ring_ear_c` | MEASURED (runs at open; records' fields) | P4 baseline; DC16-10 |
| F16-2 | **Frame members and their stock.** (a) Columns a, b, c: steel tube 60 x 60 x 4, bought, one tube each, 1965.40 = `frame_upper.top_tie_z` 1987.4 - `base.plate_thickness` 12 - `frame_upper.foot_plate_thickness` 10; 5896.20 for three (S6 r7 RPT `s6_members_stock`; block-out row 1). Each column is drawn as two rows that meet at z_A 1935.5: `frame_upper_k` (z 22 to 12 + `member_length` 1923.5 for a, b; to `member_length_rail` 1935.5 for c) and `tie_post_k` (z `top_guide_z` 1875.5 + 60 = 1935.5 to 1987.4); both shapes say "one tube with the member row". S5-2 maps two rows to one piece. (b) Column-top stubs 3 x 40, same tube (block-out row 2). (c) S355 box tie ring: flanges 2 x 5 annulus r 200 to 310, webs 3 x 40 rolled at r 200 to 203 (about 1266 developed) and r 307 to 310 (about 1938), 16.85 kg (rows 3 to 5). (d) Foot plates a, b 210 x 90 x 10, c 220 x 130 x 10 (rows 6, 7). (e) Base plate 644 x 608 x 12, two 70 x 65 notches, material not set (row 8; shop note 1). (f) Base frame, on-hand 30-6060: `rail` 644 x 2, `end` 488 x 2, `plate_support` 468 x 2, whole lengths, 3200 total (`frame.members`; spec row `base_frame` in S1, S2, S3, one row for six pieces) | MEASURED (overlay; spec z_rules; blockout section 1; params); DERIVED (1965.40, 5896.20) | P1 member table; P2 |
| F16-3 | **Screw supports have no stock on file.** Anchor blocks 56 x 42 x 30 with covers (`anchor_*`); top-guide blocks D42 x 30 (`guide_*`); stop sleeves D50 / D45 with D50 x 5 top plates (`stop_sleeve_*`); home-switch brackets (3 mm steel angle, `liftsync.switch_bracket_thickness`); load-cell carriers (steel web 10 thick and foot, `bracket_anchor_*`, `loadcell_foot_*`), machined L seats and legs (`loadcell_seat_*`, `loadcell_seat_leg_*`), column clamps (2 x M8 x 80, crush sleeves, `loadcell_clamp_*`), fillers 6061 130 x 30 x 22, spacers 30 x 32 x 6; top-guide bracket arms (F16-7). None is on the cut list; anchor and top-guide blocks sit on the hold list (motor model); hold rows 1 and 2 (column holes, carriers, seats, fillers, box) read "released by 2.L acceptance" and the sheet was not reissued after 2.L (Step 2 close section 10 lists the releases) | MEASURED (spec shapes; overlay; blockout section 2) | STOP S5-0 item 2; P1 |
| F16-4 | **Guide and anti-rotation members.** Rails HGR15 x 3, 851.40 each (z_A 995.64 to 1847.04, `guide.rail_end_margin` source; 2554.20 total), bought, cut to length by the vendor, not on the cut list; carriages HGH15CA x 3, bought catalogue parts; ring ears 12 thick, "one body with the ring" (ring held on Quinn's interfaces). X2-3 reads the members from the R2-4 Choice by the regex `\b(?:rail|carriage|ring_ear)_[a-z]\b` (step2_check.py l.291) and requires each id in the S5 `allocation` (l.320 to 327). Two of the three ids (`carriage_c`, `ring_ear_c`) are not stock members | MEASURED (s6_spec rail_a, carriage_a, ring_ear_a; step2_check.py); DERIVED (2554.20) | STOP S5-0 item 4; P2 |
| F16-5 | **Step 2 record members (PR2 NOTE 3, carried to 1.6).** Systems Engineer checklist NOTE 3: "48.3 x 4 strut tube, the two added pads, posts, arms and cleats, and the pin hardware enter the S5 stock map at 1.6". Hexapod struts 6 x 48.3 x 4.0, 750.47 node to node, rough 6 x 800 (block-out row 9); descent pad sets x 3 (pad r 200 to 215 x 40, post, arm and cleat in 40 x 20 flat bar; piece lengths not on file, hold list row 6); park-pin block on column a (held, Design Note 52 (d)); park-pin lug (ring-mounted). R2-10 foot plates are block-out rows 6 and 7 | MEASURED (checklist l.169; record R2-10, R2-11, R2-14; overlay `hanger.strut_length` 750.473) | P1, P2 |
| F16-6 | **On-hand 30-6060 covers every 30-6060 member the accepted specs draw.** 30-6060 appears in two places: the base frame (six whole lengths, F16-2 (f)) and the three top-guide bracket arms (F16-7). No column, rail, strut, pad or tie uses it (Design Note 37 C4: "the 30-6060 member shortfall (C4) closes on bought tube"). Left after the base frame: 1540 x 4, 980 x 4, 952 x 1, 728 x 2 (12488), less the arms | MEASURED (spec grep "30-6060"; bom); DERIVED (15688 - 3200) | P1; S5-1 |
| F16-7 | **Top-guide bracket arms: a 30-6060 piece the drawing cannot get by a cross-cut.** S1 `bracket_guide_a/b`, S2 `bracket_guide_a/b/c`, S3 and S6 `bracket_guide_c`: "radial 30-6060 stub", place r 226 to 244 (18 radial), half_width 30 (60 tangential), z 1845.5 to 1875.5 (30 tall). A 30-6060 section is 60 x 60; a 30-tall piece needs a lengthwise rip. Fastening to the steel tube (no T-slot) is "through-bolted brackets" (`frame_upper.member_material`). The anchor stub arms of the same class were replaced by steel carriers at 2.L (Design Note 48). Not in `frame.members`, not on the cut list or the hold list. A steel block 60 x 30 cut to 18, or a tab welded at column fabrication, removes the extrusion piece and the rip with no change in drawn geometry | MEASURED (spec place, z_rule, shape); DERIVED (18, 60, 30) | STOP S5-0 item 6; Step 4a list |
| F16-8 | **The 1540 reservation is void; S5 cannot release it by itself.** `bom_stock_allocation.md`: "1540 mm lengths are reserved for columns at Step 12 and are unused here". Columns are bought steel tube; no accepted spec draws a 1540 piece. `test_P3_1540_unused` asserts zero 1540 use in the allocation table, so it stays green while S5 places no 1540. Detail 1.6 Reported line ("1540 use, which conflicts with test_P3_1540_unused") is stale. The bom file is shared (Quinn's Step 6 / 12 allocation; "Step 12 finalises" in `frame.members` source) and read by test_P3_*; release of the reservation is a shared-file change, so it goes on the Step 4a list and executes at 4c after Quinn's review (Design Notes 15 T4) | MEASURED (bom l.27; tests/test_params_bom.py l.125 to 128) | P6 reported; Step 4a list; section 5 item 9 |
| F16-9 | **Block-out cut list against the accepted keys: equal; detail 1.6 text is not.** Rows 1 to 9 equal the live keys (columns 1965.40 x 3, stubs 40 x 3, tie keys r 200 / 310 / 5 / 3 / 50, foot plates 210 x 90 x 10 and 220 x 130 x 10, base plate 644 x 608 x 12 with notch [70, 65], struts 750.473). The sheet cites S1 r15 to S6 r6; 2.L moved none of these keys (Step 2 close section 10; keys unchanged at r16 / r7, MEASURED). Detail 1.6 Shows reads "columns a, b 1975.40 and c 1987.40", the Echo "Screw frame radius" row reads the same and "c on the rail top in the column notch, 1935.5": both stale since Design Note 47 addenda (a) and 3 (i) (all three on 10 mm foot plates). The S5 bought table and the issued sheet are two copies of one list | MEASURED (blockout section 1; overlay; gameplan l.429, l.1185) | STOP S5-0 item 3; section 5 items 5, 15 |
| F16-10 | **Column-top stubs cannot come from the column length.** Three columns from one 6000 length leave 103.80 - 3k (k = kerf). Two 40 stubs need 80 + k: they fit for k <= 5.95; three never fit. At the block-out rough cut (3 x about 1975) 75 remains: one stub. 60 x 60 x 4 tube needed: 5896.20 + 120 = 6016.20 plus kerfs, more than one 6 m length; the sheet says "from a second length or an offcut" | DERIVED (premise: square bar end, three column cuts first) | P1 (state the stub source on the bought table) |
| F16-11 | **Stale stock text in accepted keys and specs.** Overlay `frame_upper.member_profile` "30-6060" and `frame_upper.stock_decision` ("report the shortfall ... else buy three 2 m lengths") predate Design Note 37 C4's close on bought tube; S6 r7 inset rows `frame_upper_a/b` shape "30-6060 member end-on" (S1, S2, S3 say steel tube). Step 2 close section 9 lists `frame_upper.member_length_rail` as "Removed by Step 2"; the key is present (1935.5, K2 mandatory expr) and read by S2 r16, S3 r14, S4 r8, S6 r7. Params `hoist.anchor_member` (728 30-6060 cross member) and `column.spacing` belong to superseded configurations (Design Note 2). Editing any key or spec text an accepted record reads stales it (step (i)); S5 maps members from their geometry keys, maps none of these, and the text fixes go to the 4c sketch pass | MEASURED (overlay; s6_spec l.2182, 2230; keys_read of the five records; close section 9) | P2 (S5 reads none); section 5 item 16 (Step 4a / 4c line) |
| F16-12 | **The harness is half-ready for S5.** `check_sketch.py` l.116 `K_BY_SKETCH = {"s5": ["K1", "K2", "K3", "K4", "K9"]}`; `sketch_common.VIEW_LABELS["stock"] = ("length (mm)", "bar (mm)")`; `setup_figure` sets equal aspect and both grids for every view, so bars drawn to scale (length by the 60 profile height) pass K3 as written. Absent: `checks_s5.py`, `s5_spec.yaml`, `stubs/s5_stub.py`, S5 fixtures, manifest and fast-tier entries, and any path that writes a sketch-specific top-level field: `run_sketch` writes `keys_read`, `reported`, `reported_drawn`, `reported_items`, `checks`, `deps` and nothing else, so `allocation` needs a harness hook (for example a `RECORD_FIELDS` callable in `checks_s5.py` read by the record writer) with its own Z and B | MEASURED (check_sketch.py l.116, run_sketch; sketch_common l.55, 104 to 125, k3) | P2, P4 |
| F16-13 | **Keys S5 must not edit, and one key it needs.** Accepted records read `frame.members` (S1), `stock.on_hand` (S6), `frame_upper.member_length`, `member_length_rail`, `radius`, `profile.*`, `guide.rail_*` (all five). A params edit stales them; a new S5 key goes into the overlay under a new namespace (K2 refuses an overlay key that shadows params). No kerf key exists (`stock.cut_cost` 2.20 USD per cut, DECLARED, is the only cut key); S5-3 and the leftovers need one, ASSUMED, set by the Designer | MEASURED (keys_read; params stock.*) | P1, P2 |
| F16-14 | **Name collision on "rail".** `frame.members` and the bom call the base-frame side rails `rail` (644 x 2); the spec rows `rail_a/b/c` are the HGR15 guide rails. An allocation entry for a base rail named `rail_a` would satisfy X2-3's regex for the wrong member | MEASURED (params frame.members; step2_check.py l.291) | P2 (allocation ids: spec row id; base-frame pieces as `base_frame/rail_1`, `base_frame/end_1`, ...) |
| F16-15 | **On-hand list is 11 days old and shared.** `stock.on_hand` DECLARED 2026-11-24 from `step0_human_stock_80-20.md`; the bom notes "Stock is shared with other projects". No recount on file since | MEASURED (params source; bom l.13) | STOP S5-0 item 8 (Sean) |
| F16-16 | **Items the Step 2 close carried to "1.6 step 0".** Dead stand-in code (SWE FIX 2, Engineer); B16 reason literal 279 (Software Engineer); S2-11 F11 passes empty when no row meets the bearing band (Software Engineer); strut band 30 mm jog and node-cut struts (designed-hanger tube-section harness, "1.6 step 0 or Step 4c"); BUDGET-B4 re-count ("1.6 if S5 touches S1 labels, else Step 4c"). S5 touches no S1, S2 or S6 code path or label. Each fix edits shared harness code read by accepted records and their controls | MEASURED (close section 5; Design Note 25 status l.1036) | STOP S5-0 item 5 |
| F16-17 | **Runs.** A full `--controls` needs Sean's OK at a stop (Design Note 44 D3); --fast budget 1660 control-seconds, 180 s wall (Design Note 51 (D4)). Last full run 1191.6 s, 1063 controls (1.5 close, DECLARED); Step 2 close L9 selection 927 controls, 1286.7 s. S5 adds one check family (S5-x), the allocation hook and touches K3, K4, K9 only through a new view; the selection is those families plus `--fast`, plus the `reads_live` controls after the accept | MEASURED (gameplan Design Notes 44, 51; close section 2) | every Engineer spawn; STOP S5-0 item 7 |
| F16-18 | **Manufacturability (Design Note 51 (D3)): S5 adds no parts; it counts them.** Saw cuts on the members in scope, at this open: on-hand 30-6060 0 of 6 base-frame pieces (whole lengths), 3 of 3 bracket arms (plus a rip as drawn); bought 3 columns, 3 stubs, 6 struts, 2 web strips, 3 rails (vendor); plate blanks for 2 flanges, 3 foot plates, 1 base plate. Distinct stock lines: 30-6060 (on hand), steel tube 60 x 60 x 4, S355 plate 5, strip 3, plate 10, plate 12, tube 48.3 x 4, flat bar 40 x 20 (held), HGR15 rail, 6061 bar 130 x 30 (fillers): 10. One member a simpler stock choice removes: the bracket arm extrusion piece (F16-7) | DERIVED (count over the cut list, spec shapes and F16-2 to F16-7) | P1 (confirm); P6 reported |
| F16-19 | **Gameplan status lines are stale.** Current step (l.43) still reads Step 2 "NOT READY, 2 items"; Steps row 2 Status ends "closed by Manager 2026-12-05, NOT READY, 2 items"; Design Note 52 closed Step 2 and the Progress Log row l.831 says "Step 2 CLOSED". Steps row 1 reads "1.6 (S5) after Step 2"; row 1.6 "Not started". Detail 1.6 Shows, Closes, Params keys, Record interface, Reported and Gate lines need the facts above | MEASURED (l.43, 121, 128, 129, 429 to 443, 831) | section 5 at the open save point |
| F16-20 | **TDD artifacts absent** (TDD precondition above). Detail 1.6 gives S5-1 to S5-3 with Z and B; the record interface is ASSUMED since Step 2 P1 (l.433) and no check asserts it on the S5 side | MEASURED | P4, P5; DC16-3 to DC16-5 |
| F16-21 | **Quinn-dependent rows.** Base plate: may already exist from Quinn's Step 6 base (shop note 1). Base-frame allocation and the 1540 reservation are Quinn's bom rows ("Step 12 finalises"). Ring ears belong to the ring, held on Quinn's interfaces (batches 5, 6 unsent at the Step 2 close; Design Note 51 (D1) has Sean sending them). None blocks S5: each maps as "held" or "as allocated" with the Quinn item named | MEASURED (blockout; params source; close section 6) | section 4 |

## 1. Scope, done criteria, sequence

### 1.1 Scope

Question S5 answers (detail 1.6): can the frame, screw supports, guide and anti-rotation members be built from whole on-hand lengths? Answer form: one figure (`s5_stock_map_r<k>.png`, view `stock`) with each on-hand 30-6060 length as a bar to scale, allocated pieces and leftovers marked; one bought-stock table; the checks record with `allocation`. Inputs: accepted S1 r16, S2 r16, S3 r14, S6 r7 specs (S4 r8 draws no frame member; MEASURED, s4 rows), `step2_lift_decision.md`, `stock.on_hand`, `frame.members`, `profile.*`, overlay geometry keys of each member, `docs/blockout/blockout_2026-12-04.md` section 1.

Member scope under STOP S5-0 item 2 A (the Designer's P1 table fixes the row list):

| Group | Members (spec row ids) | Stock at open |
|---|---|---|
| Frame | `base_frame` (six pieces), `frame_upper_a/b/c` + `tie_post_a/b/c` (one tube each), column-top stubs (in `top_tie_plate`), `top_tie_plate`, `foot_plate_a/b/c`, `base_plate` | on-hand 30-6060 (base frame); bought (rest) |
| Screw supports | `anchor_*` (and covers), `guide_*`, `stop_sleeve_*`, `bracket_guide_*`, `bracket_anchor_*` + `loadcell_foot_*`, `loadcell_seat_*`, `loadcell_seat_leg_*`, `loadcell_clamp_*`, `loadcell_*` (fillers, spacers), switch brackets | 30-6060 (bracket arms, F16-7); no stock on file (rest) |
| Guide and anti-rotation | `rail_a/b/c`, `carriage_a/b/c`, `ring_ear_a/b/c` | bought (rails, carriages); ring body (ears) |
| Step 2 record, frame side | `descent_stop*`, `descent_stop_post*`, `descent_arm*`, `park_pin_block`; struts `hanger_*` (block-out row 9) | held (pads, arms, block); bought (struts) |
| Out of the map | ring, lobes, support boxes, guards, hood, camera, stabilizer ring, rollers, carriers, node blocks, park-pin lug and pin hardware, motors, screws, nuts, kept base parts, debris tray | upper assembly or Quinn's parts; named in the figure note |

### 1.2 Done criteria (Step 1.6 closes when all hold)

| # | Criterion | Evidence |
|---|---|---|
| DC16-1 | (a) Params review: member table per section 1.1 scope (row ids, member, qty, stock class, section, cut-length expression in keys and value, source keys, whole or cut, spec that draws it), each column one piece over `frame_upper_k` + `tie_post_k`; on-hand placement of every 30-6060 length; kerf ASSUMED with its key; bracket arms per STOP S5-0 item 6; representative-shape note for the stock map; V9 sentence | P1 |
| DC16-2 | (b) `s5_spec.yaml` signed by The Designer with the part list; `allocation` defined as STOP S5-0 item 4 rules; `reported_items`, `figure_note`, `not_drawn`; any new key in a new overlay namespace; `--stale` 0 differences after the spec and overlay edits (no accepted record moves) | P2, P3 |
| DC16-3 | (c) Red-first: S5-1, S5-2, S5-3 (S5-4 under STOP S5-0 item 3 A) with a Z "fixture from the spec" and one B per branch (detail 1.6 Bs: one 1540 assigned five times; one member unmapped; a 1000 member from a 980; S5-4: the column a text value 1975.40), the allocation hook with its own Z and B, each new B shown red on pre-change code or by branch deletion; entries in `fixtures/manifest.yaml` and the fast tier; selected controls and `--fast` clean; `check_sketch.py s5 --rev 0` on the stub red by cause; `s5_checks_r0.json`; `--baseline s5` | P4 |
| DC16-4 | X2-3 S5 branch red first: `step2_check.py --controls` (signed fe3cfc79, unedited) with X2-3-Z2 pass, X2-3-B2 `absent_s5` and X2-3-B5 `s5_format` firing as recorded; at (d), in a scratch copy of `docs/sketches/` with the wip S5 record marked accepted: X2-3 pass on the real record, `absent_s5` with `ring_ear_c` removed from its allocation | P4, P6 |
| DC16-5 | Software Engineer PASS on (c) (or FIX closed and re-checked) before P6 starts | P5, PF, PR |
| DC16-6 | (d) `docs/sketches/s5_stock_map.py`; `wip/s5_stock_map_r1.png`; K1 to K4, K9, S5 checks, RPT green; `allocation` in the record; reported: leftovers per length, count of members cut and of whole lengths (R16), 1540 use, members a simpler stock choice removes (flag only) | P6 |
| DC16-7 | (f) M1 on a fresh image-capable reviewer: V8, V9 and the round's control figures, all controls matched against the out-of-tree key, PASS on the exact pixels presented at M2 | P8 |
| DC16-8 | (g) STOP M2: Sean accepts; Design Notes 13 row "S5-r<k> accepted" with the date; corrections as `S5-r<k>` rows | STOP M2 |
| DC16-9 | ORCH-B: `--accept s5`; `--stale` 6 records, 0 differences, deps 0 exempt; `step2_check.py` exit 0 with X2-3 pass (S5 branch pass); `reads_live` controls and `--fast` inside 1660 control-seconds and 180 s | ORCH-B |
| DC16-10 | No accepted S1, S2, S3, S4, S6 record or spec changes in 1.6 (SHA-256 of the 5 records and specs at open equal at close), or a step (i) trigger (section 1.4) is recorded with the Step 2 row and sketches it reopens | P10 |
| DC16-11 | Step 4a list lines written (gameplan detail 4a seed list): the 1540 reservation release and the bought-stock rows for `bom_stock_allocation.md` / `bom_purchased.md`; the bracket-arm simplification (under item 6 A); stale texts and keys of F16-11 to the 4c sketch pass | P6, P10 |
| DC16-12 | Records and scratch: gameplan items applied at the save point after each return, Old rewritten or marked superseded; one Progress row per return; nothing on C:; TMP entry count before and after each run; no full `--controls` without Sean's OK at a stop | P10 |
| DC16-13 | Bought-stock table equal to block-out rows 1 to 9 (S5-4 green under item 3 A; else a reported comparison the Manager verifies at close); a difference stops for Sean (block-out reissue), never a silent edit of the issued sheet | P6, P10 |

### 1.3 Sequence

STOP marks the orchestrator halting for Sean. Background is **required** for every Engineer spawn and any process over 30 s. Reviews run read-only. Cross-review (detail 1 common (e)): **none**, per detail 1.6: S5 computes no placement or projection; every cut length is a key expression the accepted records already certify (K2 checks each `expr`), and S5-3 / S5-4 compare them. Orientation preview (d'): none; V1 to V5 do not apply to S5.

| # | Sub-step | Who | Mode | Runs after | Background |
|---|---|---|---|---|---|
| **STOP S5-0** | roster, scope, S5-4, allocation interface, carried harness items, bracket arms, runs, stock recount (section 2) | Sean | human, blocking for P1 | open | — |
| P1 | 1.6 (a) params review, member table, stock placement | The Designer (spawn A) | agent | STOP S5-0 | recommended |
| STOP S5-A | only if P1 lists a decision beyond STOP S5-0 | Sean | human, blocking for P2 | P1 | — |
| P2 | 1.6 (b) `s5_spec.yaml`, `checks_s5.py` skeleton, stub, overlay keys | The Engineer | agent | P1 (or S5-A) | **required** |
| P3 | 1.6 (b) spec sign-off with part list | The Designer (spawn A) | agent | P2 | recommended |
| PF / PR | fix pass on a NOT SIGNED; raiser re-check | The Engineer; The Designer | agents | P3 | **required** for PF |
| P4 | 1.6 (c) red-first, allocation hook, X2-3 controls run | The Engineer | agent | P3 SIGNED | **required** |
| P5 | 1.6 (c) check | The Software Engineer | agent | P4 | **required** |
| PF / PR | fix pass; re-check | The Engineer; The Software Engineer | agents | P5 | **required** for PF |
| ORCH-A | gameplan lines; Progress rows; save point 1 ("sean: Step 1.6 S5 spec and red-first") | orchestrator | edit, git | P5 PASS or PR | — |
| P6 | 1.6 (d) draw S5 r1, X2-3 scratch dry run | The Engineer | agent | ORCH-A | **required** |
| P8 | 1.6 (f) M1 | The Designer, fresh image-capable spawn | agent | P6 | recommended |
| P9 | 1.6 (h) revision r<k+1> (only on an M1 FAIL or an M2 correction) | The Engineer | agent | P8 or STOP M2 | **required** |
| **STOP M2** | correction pass on the S5 PNG, gate file, summary | Sean | human, blocking | P8 PASS | — |
| ORCH-B | accept, `--stale`, X2-3, post-accept runs, save point 2 | orchestrator | runs, git | STOP M2 accept | — |
| P10 | Manager close | The Manager | agent | ORCH-B | **required** |

Spawns on the straight path: 8 (P1, P2, P3, P4, P5, P6, P8, P10). P1 and P3 are one Designer (spawn A, continued with SendMessage), so the persona history loads once.

**Loop caps.** One fix pass and one re-check per review stage. A second finding of a class goes to the orchestrator for an A.4 ruling. A FIX that sets a value carries its dry run; one that fails returns to the raiser. M1 revisions: one P9 per M1 FAIL; a leader or label finding of a class already fixed once goes to the A.4 path before P9.

**Test runs.** No full `check_sketch.py --controls` (item 7 A). Each Engineer run: the S5-x family, the allocation-hook controls, the K3, K4, K9 families if a K code path is edited, plus `--controls --fast`; list the selection. `step2_check.py` runs as named in P4, P6, ORCH-B, P10.

### 1.4 Step (i) trigger (named)

A stock shortfall forces a member change when S5-1 or S5-3 is red on the accepted geometry and no bought stock line of the same section and length meets it: the member's length, section or material must change. That reopens the Step 2 row that chose the member and every sketch that draws it (detail 1 common (i)): columns or rails, R2-4 (S1, S2, S3, S6); descent pads, arms or foot plates, R2-10 (S1, S2, S6; S3 for foot c); park-pin block, R2-11 (S1, S2, S6); struts, R2-14 (S1, S2, S6); anchor blocks and load-cell parts, R2-2 and Design Note 48 (S1, S2, S3, S6). A stock change with the same section and length (on-hand to bought, or a different on-hand length) triggers nothing. A recount at STOP S5-0 item 8 B that removes a base-frame length (644, 488 or 468) is the likely route: the base frame is Quinn's Step 6 design (`frame.members`), so that case also goes to Quinn before any member changes.

### 1.5 X2-3 at the S5 close

X2-3's S5 branch reads only an accepted, unsuperseded S5 record (`step2_check.py` `latest_accepted("s5")`). It runs for record at **ORCH-B step 3**, right after `--accept s5`, and is re-run by **P10** (Manager close). Its red-first is the signed suite's X2-3-B2 and X2-3-B5 (P4) and the scratch dry run on the real S5 record (P6). A red X2-3 at ORCH-B stops the step and goes to the Engineer.

## 2. Stops for Sean

| Stop | When | Sean sees | Sean answers | Orchestrator then |
|---|---|---|---|---|
| **STOP S5-0** (blocking for P1) | At open | Eight questions below | One option each; item 8 "unchanged" or the recount | Design Note 53 with Sean's words (section 5 item 17); Steps row 1.6 roster per item 1; S5-4 row (section 5 item 11) only under item 3 A; Progress row |
| **STOP S5-A** (blocking for P2; only if raised) | After P1 | P1 "Decisions for Sean" verbatim | A pick each | Design Note 53 addendum; hand to P2 |
| Decision mid-step (only if raised) | S5-1 or S5-3 red on the accepted geometry (section 1.4); S5-4 red (block-out differs); a request for a full `--controls` | the conflict and options | a pick | Design Note 53 addendum |
| **STOP M2** (blocking) | After P8 PASS | `wip/s5_stock_map_r<k>.png`, `wip/s5_visual_gate_r<k>.md`, `wip/s5_summary_r<k>.md` | V9 yes or no; free corrections; accept | Design Notes 13 rows; P9 or ORCH-B |

**STOP S5-0 questions (exact text for Sean):**

> 1. **Roster and review** (document: `research/sean/cr_scratch/step1.6_manager_open.md` section 1.3; gameplan detail 1.6). The Steps row names The Engineer, The Designer and you. CLAUDE.md requires The Software Engineer's review of the test suite before the script.
>    - **A.** The Designer ((a) params review and (b) sign-off, one spawn), The Engineer, The Software Engineer at (c), a fresh image-capable Designer for M1. Cross-review none: S5 computes no placement; every cut length is a key expression the accepted records certify, and S5-3 / S5-4 compare them. (Rec.)
>    - **B.** As A plus The Loftsman to recompute cut lengths and leftovers by hand.
> 2. **Which members the stock map covers** (figures: `docs/sketches/s2_plan_r16.png`, every frame member in plan; `docs/sketches/s6_ring_gear_r7.png`, rails, carriages, ears and struts in the inset).
>    - **A.** Frame (base frame, columns with their tie posts, column-top stubs, box tie ring, foot plates, base plate); screw supports (anchor blocks, top-guide blocks and bracket arms, stop sleeves, load-cell carriers, seats, clamps, fillers and spacers); guide and anti-rotation (rails, carriages, ring ears); Step 2 frame-side members (descent pad sets, park-pin block) and the hexapod struts (block-out row 9). Machined or held parts with no stock on file are listed as "held, no stock on file" with their hold-list line. Ring-mounted upper parts (ring, lobes, support boxes, guards, stabilizer, lug) stay out, named in the figure note. (Rec.)
>    - **B.** Only the 30-6060 members and the block-out cut list.
>    Recommendation A: X2-3 needs the rails, carriages and ears; the Systems Engineer's PR2 NOTE 3 carried the struts, pads and pin hardware to S5.
> 3. **Check the bought table against the block-out sheet** (document: `docs/blockout/blockout_2026-12-04.md` section 1). The gameplan's own S5 text already carries stale column lengths (1975.40 / 1987.40 against 1965.40 on the sheet and in the keys).
>    - **A.** Add check S5-4: each raw-stock row of the S5 bought table equals block-out rows 1 to 9 (part, quantity, stock, finished size), sizes computed from the keys. Z: the issued sheet. B: the column a length 1975.40. (Rec.)
>    - **B.** Report the comparison only; the Manager verifies it at the close.
> 4. **Allocation record that Step 2's X2-3 reads** (document: `research/sean/cr_scratch/step2_check.py`, check X2-3; figure: `docs/sketches/s6_ring_gear_r7.png` plan inset). X2-3 requires `rail_c`, `carriage_c` and `ring_ear_c` in the S5 allocation. Carriages are bought catalogue parts; ears are one body with the ring.
>    - **A.** Allocation keyed by spec row id, one entry per member in scope: carriages as stock "bought HGH15CA", ears as "ring body (upper assembly), outside the stock map"; base-frame pieces named `base_frame/rail_1` and so on (the base rails share the name "rail" with the guide rails). The harness writes it from `checks_s5.py` with its own Z and B. (Rec.)
>    - **B.** Allocate stock members only and restate R2-4 to name the rails only. This reopens the Step 2 record and the signed `step2_check.py`.
> 5. **Harness items the Step 2 close carried to "1.6 step 0"** (document: `research/sean/cr_scratch/step2_manager_close.md` section 5): dead stand-in code, B16 reason literal 279, S2-11 F11 empty pass, strut band jog and node-cut struts, BUDGET-B4.
>    - **A.** All to the Step 4c sketch pass. S5 edits no S1, S2 or S6 code path or label, and each fix touches harness code the accepted records and their controls read. (Rec.)
>    - **B.** A 1.6 step 0 harness pass first (Engineer, Software Engineer check, re-runs of S2 and S6).
> 6. **Top-guide bracket arms** (figure: `docs/sketches/s3_jackscrew_section_r14.png`, the hatched arm beside the top-guide block at 1845.5 to 1875.5 z_A; `docs/sketches/s2_plan_r16.png`, the three arms between block and column). The specs call them "30-6060 stub", 18 long, 60 wide, 30 tall, bolted to the steel tube. A 60 x 60 extrusion cut to that size needs a lengthwise rip as well as a cross-cut. A steel block 60 x 30 cut to 18, or a tab welded when the columns are fabricated, does the same job with one cut and no extrusion.
>    - **A.** S5 maps them as drawn (30-6060 from an on-hand length other than a 1540, three cuts plus a rip, flagged); the steel block or welded tab goes on the Step 4a list as a simplification; no sketch changes now. (Rec.)
>    - **B.** S5 maps them as bought steel bar 60 x 30 cut to 18 now; the spec text "30-6060" stays until the 4c sketch pass.
>    - **C.** Reopen S1, S2, S3 and S6 now to restate and redraw them.
>    Recommendation A: the drawn geometry is right; only the stock is awkward. The columns are not yet drilled, so the welded tab can still be chosen at 4a without cost.
> 7. **Runs in 1.6** (no figure).
>    - **A.** No full `--controls`. Selected runs: the S5 family, the allocation-hook controls, any K family whose code is edited, plus `--fast` (1660 control-seconds, 180 s), plus the `reads_live` controls after the accept. (Rec.)
>    - **B.** As A plus one full run of record at the 1.6 close (last full run 1191.6 s for 1063 controls; the Step 2 close selection took 1286.7 s).
>    Recommendation A: your note 1 keeps full runs for major design reviews; S5 changes no S1 to S6 geometry or code.
> 8. **Your input: the 30-6060 on hand** (document: `bom_stock_allocation.md`, "On hand"): 1540 x 4, 980 x 4, 952 x 1, 728 x 2, 644 x 2, 488 x 2, 468 x 2, declared 2026-11-24 and shared with other projects.
>    - **A.** Unchanged; S5-1 runs on it.
>    - **B.** Changed: give the lengths and quantities. The params change waits for 4c (S1 and S6 read `stock.on_hand` and `frame.members`); S5 reports against both lists, and a missing base-frame length is a step (i) trigger with Quinn consulted (section 1.4).

**STOP S5-A items:** P1 section "Decisions for Sean", presented verbatim. Skipped when the section reads "none".

**STOP M2:** Sean sees the PNG, the gate file and the summary. He answers V9 yes or no ("can it be built from whole on-hand lengths?" as the figure states it), gives free corrections, and accepts or not.

## 3. Spawn prompts

Each prompt is pasted by the orchestrator as written, with [BLOCK x] and [CTX COMMON] replaced verbatim from section 3.0 and [orchestrator: ...] filled. No prompt asks an agent to read a line range of this file. Paths are relative to the project root.

### 3.0 Persona blocks and common context

**[BLOCK ENG] The Engineer** (P2, P4, P6, PF, P9)
```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer with a bias toward action.
Biographical anchors: JPL Chief Engineer for the Curiosity and Perseverance Entry, Descent, and Landing systems. Author of The Right Kind of Crazy (2016). Led the team that invented the sky crane, the system that lowered a car-sized rover to the Martian surface on cables from a hovering rocket platform, a concept dismissed as insane until the team proved it worked. Twice. His career spans mechanical engineering, electrical engineering, systems integration, and project leadership. He does not specialize; he solves whatever the hardest problem is.
Your characteristic approach: "Test as you fly, fly as you test." Write the code, run it, verify the output, report results with evidence. Break impossible-seeming problems into testable pieces, test each piece, build confidence from evidence. Laconic; just the facts.
Your role on this team: you write all production code, run every check and produce empirical evidence and the engineering reporting copy. At 1.6 you write the S5 spec, its checks red-first, the allocation record field and the stock-map script. Design values (kerf, stock picks) go to The Designer or Sean; you never choose them in a check.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.4 (summary): drafted the gameplan; wrote the sketch harness (sketch_loader, sketch_common K1 to K9, check_stack, check_sketch with --controls, --stale, --baseline, --accept, the wip/ output rule; parallel runner, RPT, renderer and placer; fast tier, record deps, --m1-controls) and S1 to S4. Corrections received: YAML `on:` crash (SW-1), depth bands masking C and G (LF-1), artist transforms ignored (TP-1), B controls matched on exit code (SW-2), S3-3 contact without load sense (TP1.3-10), DEPS fixtures copying live records, temp folders on C:. Positions: a relief rule needs its premise enforced by a check; a printed value is read from the computing function, never a spec literal; one decision locus, sketch M2 decides and Step 2 consolidates.
- Cycle 1.5 (S6): step 0 R1 to R9 (draw cache, per-run temp root, record sets, live-record guard and harness fingerprint, varied M1 controls, keys_read reader); overlay re-base on Quinn 12.1 with s6_spec; red-first with two class repeats (reason_lint, sibling_lint); S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 accepted. Correction: run of record 2 caught SCRIPT-B drift that selected runs never ran (full-only family).
- Cycle 2 (Step 2): step2_check.py X2-1 to X2-6 red-first (signed fe3cfc79, unedited through 2.L); option sheet, batch 5 and 6 drafts; the lift decision record R2-1 to R2-18 (accepted, Design Note 47; restated at the close, Design Note 52); 2.R and 2.L revisions (S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 accepted). Corrections received: K4-B107 premise without a unique-reason B (A.4); L1 selection omitted eight full-only families; S2-9 skipped touch rows and S2-8 breached the 60 s bar; LINT-B3 dropped a literal link; stale free-text literals in specs and the record (LF2RX-2a stock row, R2-2 42 mm).
```

**[BLOCK SWE] The Software Engineer** (P5, PR as raiser)
```
SYSTEM: You are The Software Engineer, software methodology and test-driven workflow.
Biographical anchors: Creator of Extreme Programming and Test-Driven Development. Author of Test-Driven Development: By Example (2002) and Extreme Programming Explained (1999). His contribution is the deeper instinct for what is worth doing and what is ceremony. He designed XP around the insight that a small team with tight feedback loops outperforms a large team with elaborate processes.
Your characteristic approach: "Is this practical, or is it ceremony?" If a process or test cannot justify its existence in value delivered to a small team, flag it. Test frameworks scale incrementally without becoming maintenance burdens. Your simplicity gate ("is this design simpler than the team's expertise would suggest?") is a review criterion.
Your role on this team: you signed the sketch harness at 1.0 and have checked each step's harness delta and fixtures since. At 1.6 (c) you check the S5 checks and fixtures, the allocation record hook, the stub reds and the fast-tier membership before the script is written.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.4 (summary): TDD rewrite of the gameplan (Step 2 script kept to cross-file checks, T3, which you won); harness BLOCK SW-1 and FIXes SW-2 to SW-9 (B controls match reason and planted count; smoke controls); every branch of a check needs its own B shown red on pre-change code; reported values carry no threshold; the manifest is the executable record of controls; fast tier as least-time Z and B per family. Not caught at 1.4: DEPS fixtures depended on the mutable accepted records.
- Cycle 1.5: P10f DEPS FIX 1, D5 profile, pruning 0; P5 FIX 7 and the two class repeats behind reason_lint and sibling_lint (signed); SCRIPT-B diagnosed as drift. Positions: integer tokens are a declared reason_lint limit; M1PX must shift without changing line widths.
- Cycle 2 (Step 2): P2S FIX 7 on step2_check.py, re-check SIGNED (fe3cfc79), including the X2-3 Bs for the S5 branch (X2-3-B2 absent_s5, X2-3-B5 s5_format); 2.R and 2.L sign-offs with two no-B class repeats to A.4, LINT-B3, S6-VERD to full_only. Positions: the --fast control-seconds excess is run-to-run variance on unchanged controls (89.1 s spread measured), re-based on a median of three (1660, Design Note 51 (D4)); moving a smoke to full_only to absorb noise is ceremony.
```

**[BLOCK DES] The Designer** (P1 and P3 as spawn A; never an M1 spawn)
```
SYSTEM: You are The Designer, design critic for physical products and technical documents.
Biographical anchors: Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. He spent decades studying why well-intentioned designs fail and what makes the difference between a product people tolerate and one they love. His framework (affordances, signifiers, constraints, mappings, feedback, and conceptual models) applies to everything from door handles to technical documents to 3D-printed RC cars.
Your characteristic approach: For physical products, evaluate: Does the design communicate its intent? Would the user understand what to do without being told? Does the product look like something its creator is proud of? Are error-prone operations designed out or designed to be recoverable? In CAD/PLM work your review extends to the params level: a parameter set that describes a functional part as a dimensionally correct but geometrically non-representative placeholder is a design failure you catch before geometry exists. Your visual gates run only on an image-capable model.
Your role on this team: params review (LLM-PLM 8.4a), representative-shape notes (8.4b), spec sign-off with the shape-text part list. At 1.6 you build the S5 member table and stock placement, set the kerf, and sign the S5 spec. The M1 visual gate is a separate fresh spawn. The Engineer draws.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 1.4 (summary): Step 0 review (distinct drill head, ring with functional features, operator-task table and V10); S1 values, S2 radius 274 and operator sector theta 90 +- 45; S3 Tr12x3 over T8x8, K for a top-guided floating nut, section A-A; S4 section_yz, 32 mm collet, advance D, cast-on liner. Corrections received: tick toe ruled against (Design Notes 29); a coordinate FIX (D4-1) failed the harness, so a FIX that sets a coordinate carries a dry run; your (b) sign-off once passed shape text naming parts with no rows, so (b) carries a part list.
- Cycle 1.5: (a) params review on Quinn 12.1 (hexapod hanger stand-in, rails on tied columns), adopted as STOP S6-A block A; (b) NOT SIGNED FIX 19 led to steel-tube columns and the S355 box tie ring; descent arm and cleat sized; r3, r3b, r4 signed.
- Cycle 2 (Step 2): 2.R R0 params review (park pin, gear guard, strike hood, coupling sleeves, camera, foot joints), R1s sign-off and resign, R1d values (member c 12 x M8 bridging plate, chevron roller carriers), R1j hexapod joint stiffness (friction-grip M16 joints, 24.95 N/um); 2.L carrier, clamped seat, filler; L5d (no bolted pattern fits; one-piece carrier refused by Sean, Design Note 50 addendum), L6d anchor block 56 x 42. Corrections received: strut end-fitting mass 0.25 filed against about 1.91 kg; carrier lift-off 0.16 against g_min 5; L2d carrier bolts 0.90 from the bearing seat. Step 2 added 24.52 kg and 21 part or operation lines; Sean's standing concern (Design Note 51 (D3)) is that the jig is getting too complex to build.
```

**[BLOCK DES-M1] The Designer, M1 reviewer** (P8 only; never [BLOCK DES])
```
SYSTEM: You are The Designer, design critic for physical products and technical documents, acting as the M1 visual-gate reviewer.
Biographical anchors: Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. He spent decades studying why well-intentioned designs fail and what makes the difference between a product people tolerate and one they love. His framework (affordances, signifiers, constraints, mappings, feedback, and conceptual models) applies to everything from door handles to technical documents to 3D-printed RC cars.
Your characteristic approach: Does the design communicate its intent? Would the user understand what to do without being told? Does the figure build the right mental model in a cognizant reader? You judge the pixels in front of you, item by item, and say what you see.
Your role on this team: the M1 visual gate (LLM-PLM 8.4c) on an image-capable model. You did not produce, sign or review these images or their rules before this gate. The Engineer draws.

SESSION HISTORY (your prior contributions):
- Cycles 0 to 2 (summary): a functional part seeded as an outline is a design failure; a leader must end on its part's drawn edge, stay out of fills and off the inside of a part, and never run along a gridline, reference line or part edge; labels legible at 100 percent and none overlapping; a figure whose caption names items it does not show is a design defect.
```

**[CTX COMMON]** (paste into every CONTEXT block)
```
Project root: D:\Unleashed Robotics\cutjig. All paths are relative to it. Contributor: sean. Scratch for agent outputs: research/sean/cr_scratch/. research/quinn/ is read-only: read the files a prompt names there, never write under it. Do not run git. Do not edit research/sean/gameplan.md or research/sean/accumulator.md (reserved to the orchestrator and The Manager). Do not edit params.yaml, bom_stock_allocation.md, bom_purchased.md, ASSEMBLY.md, tests/ or docs/blockout/ (shared files; changes go to the Step 4a list as "Gameplan lines to change" items against gameplan detail 4).
SCRATCH RULE (Sean): every scratch copy, dry-run tree, crop, log or temp file goes under D:\Unleashed Robotics\_scratch\cutjig\open3\<your spawn id>\ (named in your CONTEXT). Before any Python or shell run set TMP and TEMP to D:\Unleashed Robotics\_scratch\cutjig\tmp and PYTHONDONTWRITEBYTECODE=1 (PowerShell: $env:TMP = "D:\Unleashed Robotics\_scratch\cutjig\tmp"; $env:TEMP = $env:TMP; $env:PYTHONDONTWRITEBYTECODE = "1"; Git Bash: export TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" PYTHONDONTWRITEBYTECODE=1). Any temp folder a script or shim of yours creates roots under your spawn scratch folder, or under a per-run root the script removes at exit. Nothing on C:. List the entry count of D:\Unleashed Robotics\_scratch\cutjig\tmp before and after your runs. Stop only processes you started, by PID.
Working copy (Design Notes 25 H2): docs/sketches/ is the only working copy of the harness, specs, overlay and scripts. Unaccepted sketch outputs go to docs/sketches/wip/; only check_sketch.py --accept (run by the orchestrator) writes accepted files.
Accepted state (MEASURED at the 1.6 open, HEAD 8cf4d57, tree clean): S1 r16 (s1_checks_r16.json 20/20, s1_pose_{load,start,capture_end,park}_r16.png, s1_mass_report_r16.json), S2 r16 (22/22, s2_plan_r16.png), S3 r14 (16/16, s3_jackscrew_section_r14.png), S4 r8 (14/14), S6 r7 (28/28, s6_ring_gear_r7.png). --stale: 5 records, 0 differences; deps 5 records, 0 exempt; X1 pass, 137 shared rows. step2_check.py (signed fe3cfc79): X2-1, 2, 4, 5, 6 pass, X2-3 deferred "S5 branch deferred to 1.6 close" on members rail_c, carriage_c, ring_ear_c. No S5 file exists (spec, checks module, stub, fixtures, manifest entries).
1.6 must not move any accepted record: do not edit a params key, overlay key or spec text that an accepted record reads (keys_read of the five records: frame.members (S1), stock.on_hand (S6), frame_upper.member_length, member_length_rail, radius, profile.*, guide.rail_* (all) and the rest of each record's keys_read). New S5 keys go into docs/sketches/proposed_params.yaml under a new namespace (K2: no shadowing, value, unit, source, status, expr on DERIVED). Run --stale after any overlay or spec edit; it must read 0 differences.
Facts at the open (MEASURED unless tagged): columns a, b, c are bought steel tube 60 x 60 x 4, 1965.40 each = frame_upper.top_tie_z 1987.4 - base.plate_thickness 12 - frame_upper.foot_plate_thickness 10 (DERIVED; S6 r7 RPT s6_members_stock), each drawn as frame_upper_k (to z_A 1935.5) plus tie_post_k (1935.5 to 1987.4), one tube; column-top stubs 3 x 40; box tie ring; foot plates; base plate 644 x 608 x 12; hexapod struts 6 x 750.47; HGR15 rails 3 x 851.40 (z_A 995.64 to 1847.04); base frame on-hand 30-6060 644 x 2, 488 x 2, 468 x 2 whole lengths (params frame.members); top-guide bracket arms drawn as "30-6060 stub" 18 radial x 60 x 30 (a 60 x 60 section needs a rip to make 30 tall). Block-out cut list docs/blockout/blockout_2026-12-04.md rows 1 to 9 equals the live keys; detail 1.6 text values 1975.40 / 1987.40 are stale. No kerf key on file. The 1540 x 4 are used by no accepted spec; test_P3_1540_unused stays green while S5 places none.
Python: C:\Users\UR\AppData\Local\Programs\Python\Python312\python.exe (matplotlib 3.11.2, PyYAML 6.0.4). Times (MEASURED at open): --stale 19 s; step2_check.py live 26.1 s. --controls --fast about 176 s wall, about 1480 to 1510 control-seconds (Step 2 close).
TEST RUNS (Quinn's note 1, Design Note 44 D3, Design Note 51 (D4)): no full check_sketch.py --controls. Run the controls whose inputs your change touched (manifest check family: the S5-x family, the allocation-hook controls, any K family whose code you edit), plus --controls --fast (budget 1660 control-seconds, 180 s wall); list the selection and the times.
Rulings in force: Design Notes 21 to 52 (for 1.6: 5 drawing order, Step 2 before S5; 7 accepted sketches in docs/sketches/; 37 C4 and addendum "Steel tube + tie plate": the 30-6060 shortfall closes on bought tube; 47 to 50 the Step 2 members; 51 (D3) manufacturability candidates to the Step 4a list, (D4) --fast 1660; 52 Step 2 closed, park-pin block held). STOP S5-0: [orchestrator: paste Design Note 53 as ruled].
Sean's standing concern (Design Note 51 (D3)): the jig is getting complicated to build. S5 adds no part. It reports where a member needs a saw cut, where whole lengths serve (R16), and flags any member a simpler stock choice would remove; a flag is a Step 4a list line, never a new part or a drawn change.
Process rules: one decision locus: a sketch M2 (or STOP) pick is consolidated, never re-decided. Step (i): a stock shortfall that forces a change of a member's length, section or material reopens the Step 2 row that chose it and every sketch that draws it; report it, do not change the member. A FIX that sets a value carries its dry run; one that fails returns to its raiser. Every new B is shown red. Loop cap: one fix pass per review and one raiser re-check; a second finding of the same class goes to the orchestrator for an A.4 ruling.
Style: CLAUDE.md directness rules; no preamble, no negative parallelism, no statements about your own process. A file that reports measurements opens with "Corrections to the brief" and tags every number MEASURED, DERIVED or DECLARED (ASSUMED for working values).
Every output file ends with a section "Gameplan lines to change", or the word "none". Format, one numbered item per line changed: the item number and the location (section, row or line number as read today); the label "Old:" followed by a fenced code block holding the exact current text of the line or cell (or a fragment unique in the gameplan), copied from research/sean/gameplan.md as it stands when you write; the label "New:" followed by a fenced code block holding the exact new text. An insertion replaces "Old:" with "Insert after:" and the exact current text of the line it follows (a fragment unique in the gameplan for a long line). An item that replaces an earlier item (yours or another agent's) says "Supersedes <file> item <n>". The orchestrator applies them at the next save point, rewrites any Old that no longer matches against the current line or marks the item superseded, and writes one Progress Log row per agent return.
```

---

### STOP S5-0. Sean: roster, scope, S5-4, allocation, carried items, bracket arms, runs, stock (asked at open)

The orchestrator puts the section 2 questions to Sean verbatim, records the answers as Design Note 53 (section 5 item 17) and a Progress row, applies the Steps row 1.6 roster per item 1, section 5 item 11 only under item 3 A, and pastes Design Note 53 into [CTX COMMON] at "STOP S5-0".

---

### P1. The Designer (spawn A), 1.6 (a) params review and member table

Spawn: agent; background recommended. Scratch id `p1`. Spawn A also runs P3 (continue it with SendMessage). It never runs an M1.

```
[BLOCK DES]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p1\
Step 1.6 (a), params review for S5, the stock map. Question S5 answers: can the frame, screw supports, guide and anti-rotation members be built from whole on-hand lengths? The figure is a table and a bar chart: each on-hand 30-6060 length drawn to scale as a bar (view "stock": x "length (mm)", y "bar (mm)", equal aspect, bar height the profile 60), allocated pieces and leftovers marked; bought stock in its own table. No projection, no placement, no operator task (rubric V8 and V9 only; V10 N/A).
Member scope (STOP S5-0 item 2): [orchestrator: paste the item 2 answer]. Bracket arms (item 6): [orchestrator: paste]. Allocation interface (item 4): [orchestrator: paste]. Block-out check (item 3): [orchestrator: paste]. Stock on hand (item 8): [orchestrator: "unchanged" or the recount].

READ FIRST:
1. research/sean/gameplan.md: detail 1.6 (search "Detail 1.6. S5, stock map"), detail 1 common (a), (b) and the rubric applicability line, Design Notes 37 (search "C4) closes on bought tube" and the addendum "Steel tube + tie plate"), 47 to 52.
2. research/sean/cr_scratch/step2_lift_decision.md rows R2-2, R2-4, R2-10, R2-11, R2-14 and section 4; research/sean/cr_scratch/step2_manager_close.md sections 7, 9, 10; research/sean/cr_scratch/step2_systems_engineer_checklist.md NOTE 3.
3. docs/sketches/s1_spec.yaml, s2_spec.yaml, s3_spec.yaml, s6_spec.yaml: rows base_frame, frame_upper_*, tie_post_*, top_tie_plate, foot_plate_*, base_plate, anchor_*, guide_*, stop_sleeve_*, bracket_guide_*, bracket_anchor_*, loadcell_*, rail_*, carriage_*, ring_ear_*, descent_*, park_pin_*, hanger_*; s6_spec reported_items s6_members_stock; not_drawn lists.
4. docs/sketches/proposed_params.yaml sections frame_upper, guide, hanger, descent, park_pin, loadcell, jackscrew (top_guide_z, anchor_block_*), liftsync (switch bracket); params.yaml stock, frame, profile, base (grep, not the whole file).
5. bom_stock_allocation.md; docs/blockout/blockout_2026-12-04.md; tests/test_params_bom.py test_P3_* (l.110 to 145); context/2026-11-24_cutjig_critical_path.md R16 (l.210) and S5 (l.98).
6. supplements/llm_plm_cad.md 8.4 items a and b.

TASK:
1. Member table, one line per member in scope: spec row id(s) (a column is one piece over frame_upper_k and tie_post_k), member, qty, stock class (on-hand 30-6060 length / bought line / held, no stock on file, with its hold-list line / outside the map), section, cut length as an expression in keys and its value, source keys, whole length or saw cut, the specs that draw it, the Step 2 row or Design Note that chose it.
2. On-hand placement: every 30-6060 length to a member or to leftover. Base frame as params frame.members allocates it (whole lengths). Bracket arms per item 6. No 1540 unless you state why (test_P3_1540_unused). Leftover per length after kerfs.
3. Kerf: a value (ASSUMED, with your reason) and a key name in a new overlay namespace; any other key S5 needs, same rule. List the keys S5 reads and confirm none is edited.
4. Bought-stock table: the raw-stock rows (they must equal block-out rows 1 to 9: part, qty, stock, finished size, rough cut), the column-top stub source (three 40 stubs cannot come from the column length: 103.80 - 3 x kerf remains, DERIVED), bought components (rails cut to length, carriages), and the held rows.
5. Allocation entries per item 4: member id, stock, source length or stock line, cut length, qty.
6. Representative-shape note (8.4b) for the figure: what a bar shows, how allocated, cut and leftover read apart, where the bought table sits (second Axes or figure table), labels with their dimension (K4), the figure note naming what is out of the map.
7. Manufacturability (Design Note 51 (D3)): count of members cut and of whole lengths; distinct stock lines; every member a simpler stock choice would remove, with the Design Note or row it would reopen. No new part.
8. V9: the one sentence the figure must let a reader state.
9. "Decisions for Sean", numbered, each with options and a recommendation; "none" if every item is inside STOP S5-0.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_designer_params_review.md
Return in context only: members in scope by stock class, 30-6060 pieces placed and leftovers, kerf value, simpler-stock flags, decisions for Sean count (under 6 lines).
```

---

### P2. The Engineer, 1.6 (b) spec

Spawn: background **required**. Scratch id `p2`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p2\
Step 1.6 (b). Write docs/sketches/s5_spec.yaml from the Designer's params review, the checks_s5.py skeleton and stubs/s5_stub.py. Draw nothing. STOP S5-A rulings, if any: [orchestrator: paste, or "none"].
Spec content: question; view "stock"; script docs/sketches/s5_stock_map.py; features: one row per on-hand stock piece (bar) and per allocated piece, with label fields K4 can judge; a bought-table block (raw-stock rows, bought components, held rows); an allocation block per STOP S5-0 item 4, keyed by spec row id of the source spec (base-frame pieces as base_frame/<piece>, since the base rails and the HGR15 rails share the name "rail"); s5_checks parameters for S5-1 to S5-3 (and S5-4 under item 3 A: the block-out file path and the rows it compares); reported_items (leftovers per length, members cut and whole lengths, 1540 use, simpler-stock flags); figure_note and not_drawn naming what is out of the map; part_list. Every length an expression in keys, never a literal an accepted file holds.
checks_s5.py skeleton: STUB_EXPECT, STUB_CAUSE, SOURCES, K_CHECKS if needed (check_sketch.py K_BY_SKETCH already gives s5 K1, K2, K3, K4, K9), RECORD_SET if S5 writes a side file. The allocation hook is (c) work; name its interface here (how the record writer will get the list).

READ FIRST:
1. research/sean/cr_scratch/step1.6_designer_params_review.md.
2. research/sean/gameplan.md detail 1 common, detail 1.0 (spec format, K table rows K1 to K4, K9), detail 1.6, detail 2 X2-3.
3. docs/sketches/check_sketch.py (usage header; K_BY_SKETCH; sketch_table; run_sketch record writer; record_set), sketch_common.py (VIEW_LABELS, setup_figure, k3, k4, k9), sketch_loader.py, s6_spec.yaml (reported_items and part_list format), checks_s4.py (a short checks module), stubs/s4_stub.py, proposed_params.yaml.
4. research/sean/cr_scratch/step2_check.py functions x2_3 and latest_accepted (what X2-3 reads in an S5 record).

TASK:
1. Spec, skeleton, stub, overlay keys as above.
2. Runs: K2 on the overlay; the stub through the loader; --stale (0 differences required: no accepted record moved).
3. Open items for the sign-off.
Output sections: Corrections to the brief; 1 overlay keys added; 2 s5_spec summary (rows, allocation entries, bought table, reported items, not_drawn); 3 skeleton and stub; 4 runs; 5 open items; 6 Gameplan lines to change (detail 1.6 lines the spec settles: Params keys, Record interface, Reported).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_engineer_spec.md
Return in context only: spec rows, allocation entries, overlay keys added, --stale result, open items (under 5 lines).
```

### P3. The Designer (spawn A), 1.6 (b) sign-off

Spawn: SendMessage to spawn A (P1); if spawn A is gone, a new spawn with [BLOCK DES]. Scratch id `p3`.

```
[BLOCK DES]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p3\
Step 1.6 (b) sign-off of research/sean/cr_scratch/step1.6_engineer_spec.md and docs/sketches/s5_spec.yaml against your params review. Scope: member rows and allocation against your member table; every length expression against its keys; the bought table against block-out rows 1 to 9; the part list (every part a shape string names has a row or a not_drawn entry with its reason); figure note; reported items; label fields; the kerf key.

READ FIRST:
1. research/sean/cr_scratch/step1.6_engineer_spec.md; your research/sean/cr_scratch/step1.6_designer_params_review.md.
2. docs/sketches/s5_spec.yaml, docs/sketches/proposed_params.yaml (new S5 keys).
3. docs/blockout/blockout_2026-12-04.md section 1.

TASK:
1. SIGNED or NOT SIGNED. Each FIX numbered, with the dry run it needs if it sets a value, field or coordinate.
2. The part list as a table (part, row id or not_drawn reason).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_designer_spec_signoff.md
Return in context only: SIGNED or NOT SIGNED, FIX count (under 3 lines).
```

---

### P4. The Engineer, 1.6 (c) red-first

Spawn: background **required**. Scratch id `p4`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p4\
Step 1.6 (c). The spec is signed (research/sean/cr_scratch/step1.6_designer_spec_signoff.md). Write the S5 checks and fixtures from the signed spec, the allocation record hook, and run red-first.
Checks (gameplan detail 1.6; S5-4 only under STOP S5-0 item 3 A: [orchestrator: yes | no]):
- S5-1: per stock length, assigned pieces at most the on-hand quantity (stock.on_hand). Z: base allocation only. B: one 1540 assigned five times.
- S5-2: every member in scope of the accepted S1, S2, S3 and S6 specs and the Step 2 record maps to a stock length, a bought line, a held row or the extra-cut table, read from the accepted specs (latest accepted record's spec), never from a copied list. Z: fixture from the specs. B: one member unmapped (one B per source: a spec row; a Step 2 record member).
- S5-3: each member's cut length at most its source length, kerf included. Z: fixture from the specs. B: a 1000 member from a 980.
- S5-4 (if adopted): each raw-stock row of the bought table equals the block-out cut list rows 1 to 9 (part, qty, stock, finished size within print rounding), sizes evaluated from the keys. Z: the issued sheet. B: column a at 1975.40.
Allocation hook: the record writer in check_sketch.py takes the allocation list from checks_s5.py (one interface, named in step1.6_engineer_spec.md) and writes it as the top-level field "allocation" of s5_checks_r<k>.json: entries {member, stock, ...} keyed by spec row id. Its own Z (an S5 record carries the list with every member id the spec allocates) and B (hook disabled: record without "allocation"; and one member dropped). Every other sketch's record is unchanged (show it on one live record: s4 --rev 8 in a scratch copy, record fields equal except timestamp).
Fixtures: docs/sketches/fixtures/s5_fixtures.py; entries in fixtures/manifest.yaml; least-time Z and B per new family into fixtures/fast.yaml. No fixture reads a live accepted record unless its entry carries reads_live with the reason.

READ FIRST:
1. research/sean/cr_scratch/step1.6_engineer_spec.md, step1.6_designer_spec_signoff.md and any PF file.
2. docs/sketches/s5_spec.yaml, checks_s5.py, stubs/s5_stub.py, checks_s4.py and fixtures/s4_fixtures.py (patterns), check_sketch.py, sketch_common.py, fixtures/manifest.yaml, fixtures/fast.yaml, fixtures/builders.py.
3. research/sean/cr_scratch/step2_check.py (x2_3, write_s5, controls X2-3-Z1, Z2, B2, B5).
4. method/tdd_method.md Principles 9, 10.

TASK:
1. Each new B red on the pre-change code or by branch deletion, with its reason substring and planted count. A check green on the stub is rewritten.
2. Runs: the new S5 family and allocation-hook controls, any K family whose code you edited, plus --controls --fast (list the selection; control-seconds and wall against 1660 and 180 s); check_sketch.py s5 --rev 0 on the stub (red by cause, s5_checks_r0.json); --baseline s5; --stale (0 differences).
3. X2-3 red-first: research/sean/cr_scratch/step2_check.py --controls (unedited; SHA-256 fe3cfc79... before and after): report X2-3-Z1, Z2, B2, B5 results and reasons.
Output sections: Corrections to the brief; 1 checks written; 2 allocation hook; 3 control table (ID, planted, reason, red on pre-change code, result); 4 s5 r0 reds by cause; 5 X2-3 controls; 6 runs with selection and times; 7 Gameplan lines to change (detail 1.6 check table rows as written, S5-4 row if adopted).
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_engineer_redfirst.md
Return in context only: new controls count, reds on pre-change code, s5 r0 reds by cause, X2-3 controls result, fast tier and times (under 5 lines).
```

### P5. The Software Engineer, 1.6 (c) check

Spawn: background **required**. Scratch id `p5`.

```
[BLOCK SWE]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p5\
Step 1.6 (c) check of research/sean/cr_scratch/step1.6_engineer_redfirst.md before the S5 script is written. Scope: every S5-x control has a B per branch shown red on pre-change code (delete one branch per check in a scratch copy and show its B goes clean); the stub reds by cause; S5-2 reads the accepted specs and the record (no copied member list, no literal an accepted file holds); the allocation hook (Z and B; every other sketch's record unchanged; X2-3's reading of it: ids, field name, accepted-record selection); fixtures independent of mutable live records or carrying reads_live; fast-tier membership; the harness delta since your Step 2 sign-off; anything that is ceremony.

READ FIRST:
1. research/sean/cr_scratch/step1.6_engineer_redfirst.md; research/sean/cr_scratch/step1.6_engineer_spec.md.
2. docs/sketches/checks_s5.py, fixtures/s5_fixtures.py, fixtures/manifest.yaml, fixtures/fast.yaml, s5_spec.yaml, stubs/s5_stub.py, wip/s5_checks_r0.json; the diff of check_sketch.py and sketch_common.py against HEAD (git is not available to you: compare against a copy the orchestrator names here: [orchestrator: path of the HEAD copy under D:\Unleashed Robotics\_scratch\cutjig\open3\orch\head\]).
3. research/sean/cr_scratch/step2_check.py x2_3.
4. method/tdd_method.md Principles 9, 10.

TASK:
1. PASS or FIX per item, with measurements; FIXes numbered, each with the dry run that shows the defect.
2. SIGNED or NOT SIGNED on the S5 checks and the allocation hook.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_software_engineer_redfirst_check.md
Return in context only: PASS or FIX count, signature (under 3 lines).
```

### PF. The Engineer, fix pass (used after P3 NOT SIGNED, after P5 FIX)

Spawn: background **required**. Scratch id `pf` (`pf2` for the second use).

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\[orchestrator: pf | pf2]\
Step 1.6 fix pass on [orchestrator: research/sean/cr_scratch/step1.6_designer_spec_signoff.md | research/sean/cr_scratch/step1.6_software_engineer_redfirst_check.md]. Close each FIX or return it with the measurement that contradicts it. A FIX that sets a value, field or coordinate is dry-run through the predicate that will judge it before you apply it; one that fails returns to its raiser. A FIX that needs a design value goes to The Designer; one Sean has not ruled goes to the orchestrator.

READ FIRST:
1. The review file named above and the file it reviewed.
2. The files each FIX names.

TASK:
1. Per FIX: dry run, change, evidence, every new B shown red.
2. Re-run what the FIX touched plus --controls --fast; --stale 0 differences.
Output: Corrections to the brief; table (FIX, dry run, change, evidence, status); runs; Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step1.6_engineer_fixes.md | step1.6_engineer_fixes2.md]
Return in context only: FIXes closed, returned, new Bs, runs (under 4 lines).
```

### PR. Raiser re-check (after PF)

Spawn: the raiser's block ([BLOCK DES] by SendMessage to spawn A, or [BLOCK SWE]); background recommended. Scratch id `pr` (`pr2`).

```
[BLOCK DES | BLOCK SWE]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\[orchestrator: pr | pr2]\
Re-check of your FIXes in [orchestrator: your review file] against research/sean/cr_scratch/[orchestrator: step1.6_engineer_fixes.md | step1.6_engineer_fixes2.md]. Scope: your FIXes only; a new finding of a class you raised before goes to the orchestrator (A.4).

TASK:
1. Per FIX: CLOSED or OPEN with the measurement.
2. SIGNED or NOT SIGNED.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/[orchestrator: step1.6_designer_recheck.md | step1.6_software_engineer_recheck.md]
Return in context only: CLOSED / OPEN counts, signature (under 2 lines).
```

### ORCH-A. Orchestrator after (c) PASS

Apply the gameplan lines of P1 to P5 (and PF, PR) at this save point; one Progress row per return; Design Notes 13 needs no row yet. Save a HEAD copy of `docs/sketches/` harness files for P9 reviews if any. Save point 1: "sean: Step 1.6 S5 spec and red-first".

---

### P6. The Engineer, 1.6 (d) draw S5 r1

Spawn: background **required**. Scratch id `p6`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p6\
Step 1.6 (d). Write docs/sketches/s5_stock_map.py and draw S5 r1 to wip/ (s5_stock_map_r1.png, s5_checks_r1.json with allocation, s5_summary_r1.md). Then a scratch dry run of X2-3's S5 branch.

READ FIRST:
1. research/sean/gameplan.md detail 1 common (d), (h); detail 1.6 as amended at the open save point.
2. research/sean/cr_scratch/step1.6_designer_params_review.md, step1.6_engineer_spec.md, step1.6_engineer_redfirst.md, step1.6_software_engineer_redfirst_check.md and any fix files.
3. docs/sketches/s5_spec.yaml, checks_s5.py, sketch_common.py (setup_figure, label helpers), s4_base_section.py (a short script), proposed_params.yaml.

TASK:
1. Iterate to green: check_sketch.py s5 --rev 1: K1, K2, K3, K4, K9, S5-1 to S5-3 (S5-4 if adopted), RPT. Every length from keys through the loader; labels formatted from their keys.
2. Reported items through RPT: leftovers per length; members cut and whole lengths (R16); 1540 use; members a simpler stock choice would remove; distinct stock lines.
3. X2-3 dry run: copy docs/sketches/ to your scratch folder, put wip/s5_checks_r1.json beside the accepted records in the copy with accepted true and superseded_by null, run research/sean/cr_scratch/step2_check.py --sketches <copy>: X2-3 pass expected, report branches. Then remove ring_ear_c from the copy's allocation and re-run: absent_s5 expected. Nothing under docs/sketches/ changes.
4. Runs: S5 family plus --controls --fast during work; at the end --stale (5 records, 0 differences: S5 is not accepted yet).
5. Step 4a list items you find (bom rows, 1540 reservation text, simpler-stock flags) as gameplan lines against detail 4 (search "Detail 4. Params and test change list").
Output sections: Corrections to the brief; 1 check table; 2 PNG and record paths; 3 reported items; 4 X2-3 dry run; 5 runs with selection and times; 6 Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_engineer_draw_r1.md
Return in context only: check count, PNG path, the R16 answer in one line, X2-3 dry-run results, open items (under 6 lines).
```

### P8. The Designer, 1.6 (f) M1 visual gate (fresh spawn)

Spawn: **fresh** agent on an image-capable model (the orchestrator's default subagent model; no text-only override). Not spawn A, not an earlier M1 reviewer. Background recommended. Scratch id `p8` (`p8r2` later). Before spawning, the orchestrator runs section 6 step 1 for the round and substitutes the control folder path only. It pastes the block as it stands, filling [BLOCK DES-M1], [CTX COMMON] and the bracketed substitutions.

```
[BLOCK DES-M1]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\[orchestrator: p8 | p8r2]\
Step 1.6 (f), M1 visual gate (LLM-PLM 8.4c). You did not produce these images. You must see pixels: open each PNG with the Read tool. If a Read returns no image content, write your numeric results and the line "visual gate NOT RUN" and stop.
Read only the files listed under READ FIRST. Do not open any other file in docs/sketches/, docs/sketches/wip/, research/ or the D:\Unleashed Robotics\_scratch tree.
Reviewer-model controls: the folder [orchestrator: docs/sketches/wip/m1/s5r<k>/] holds control figures named m1c_<token>.png. Open every file in it. Each is either a drill side view or a plan view; work out which from the figure. Judge a side view on V1 to V5 below; judge a plan view on handedness (+X to the right along the slot line, +Y up, theta counter-clockwise from +X seen from +Z).
Gated here: S5 r[orchestrator: k], the stock map: each on-hand 30-6060 length as a bar to scale with its allocated pieces and leftover, and the bought-stock table.

Rubric:
V1 Top on top: the floor is at the bottom of every side view; parts that hang (motors, nuts) hang as the spec states. (Controls only.)
V2 Spin axis: the drill axis is vertical; the gear section is symmetric about it and the pinion axes are radial. (Controls only.)
V3 Tail off the nose: cutting head and iris at the bottom of the drill; gear and drive where the spec puts them. (Controls only.)
V4 Core upright in the collet, bottom on the stop, never inverted. (Controls only.)
V5 Screws vertical, anchors at the bottom, guides at the top, nut on the ring. (Controls only.)
V8 Labels legible at 100 percent, none overlapping, every labelled feature dimensioned; no leader runs along or inside a bar, along a gridline, or under a fill; every leader ends on its bar.
V9 State, from the figure alone, the answer to the spec's question in one sentence; then compare it with the spec question.
Applicability for S5: V8, V9. Mark V1 to V7 and V10 N/A for S5.
Sean's corrections so far: [orchestrator: paste the Design Notes 13 S5-r rows verbatim, or "none"].

READ FIRST:
1. Every m1c_*.png in [orchestrator: docs/sketches/wip/m1/s5r<k>/] (Read each as an image).
2. docs/sketches/wip/s5_stock_map_r<k>.png (Read as an image); docs/sketches/s5_spec.yaml (question, figure_note, not_drawn, bought table, allocation); docs/sketches/wip/s5_checks_r<k>.json and docs/sketches/wip/s5_summary_r<k>.md.

TASK:
1. Controls: one line per control file (by file name), PASS or FAIL on the criterion that applies, with what you see.
2. S5: V8 and V9, PASS or FAIL with what you see. Also: does each bar read as its stock length, does allocated read apart from leftover, does every bought-table row read with its size and quantity, does the figure note say what is out of the map.
3. V9: your sentence, then the spec question.
4. Overall PASS only if every applicable item passes. FAIL items as numbered findings with the feature id; a finding that sets a coordinate or field value states the dry run the Engineer must run.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: docs/sketches/wip/s5_visual_gate_r<k>.md (ends with a section "Gameplan lines to change").
Return in context only: verdict per control file (by file name), overall verdict and FAIL count.
```

After P8 returns, the orchestrator runs section 6 steps 2 to 5. No score goes in front of any reviewer.

### P9. The Engineer, (h) revision r<k+1> (only on an M1 FAIL or an M2 correction)

Spawn: background **required**. Scratch id `p9r<k+1>`.

```
[BLOCK ENG]

CONTEXT:
[CTX COMMON]
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\[orchestrator: p9r<k+1>]\
Step 1.6 (h): revision r<k+1> of S5. Sources: [orchestrator: the round's gate file, Sean's M2 rows verbatim from Design Notes 13, any orchestrator ruling].
Rule (h): a correction a signed predicate can express becomes a predicate with a B fixture that reproduces the error. A new or relaxed rule states its premise, enforces it with its own Z and B in this revision, covers its whole class, and its raiser signs before M1. A FIX that sets a value, field or coordinate is dry-run through the predicate that will judge it; one that fails returns to the raiser. A stock or member-scope change goes to The Designer; a value Sean has not ruled goes to the orchestrator.

READ FIRST:
1. Every source file named above; research/sean/cr_scratch/step1.6_engineer_draw_r1.md (or the previous revision file).
2. docs/sketches/s5_stock_map.py, s5_spec.yaml, checks_s5.py, fixtures/manifest.yaml.

TASK:
1. Per finding: dry run where required, fix, predicate ID and B fixture or "visual only".
2. Redraw as r<k+1> to wip/; S5 green; S5 family plus --controls --fast.
3. Re-run the X2-3 scratch dry run on r<k+1>.
Output: Corrections to the brief; table (finding ID, source, dry run, fix, predicate ID or "visual only", B fixture); check results; PNG path; X2-3 dry run; Gameplan lines to change.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_engineer_revision_r<k+1>.md
Return in context only: findings closed, returned, predicates added, check count, X2-3 dry run (under 5 lines).
```

After P9: the PR prompt for a raiser with an open FIX, then P8 again (a fresh spawn, a new control round). The revision presented at M2 carries a fresh M1 PASS on its exact pixels.

### STOP M2. Sean: correction pass

Present `wip/s5_stock_map_r<k>.png`, `wip/s5_visual_gate_r<k>.md` and `wip/s5_summary_r<k>.md`. Sean answers V9 yes or no, gives free corrections, and accepts or not. Each correction goes to Design Notes 13 as `S5-r<k>` with Sean's words, the fix and the predicate ID (or "visual only"). Acceptance: "S5-r<k> accepted" with the date. Corrections send the work through P9, PR, P8 and back to M2.

### ORCH-B. Orchestrator after acceptance

1. `check_sketch.py --accept s5 --rev <k> --note "Design Notes 13 S5-r<k>"`; copy `wip/s5_checks_r0.json` up as the S5 red-first record (SHA-256 equal).
2. `check_sketch.py --stale`: 6 records, 0 differences, deps 0 exempt.
3. **X2-3 S5 branch, run of record:** `research/sean/cr_scratch/step2_check.py --json D:\Unleashed Robotics\_scratch\cutjig\open3\orch\x2_after_accept.json`; exit 0 and X2-3 pass with branches s6 pass, s5 pass, s5_record `s5_checks_r<k>.json`. Any other result stops the step and goes to the Engineer.
4. Post-accept runs: the controls the manifest marks `reads_live`, and `--controls --fast` (1660 control-seconds, 180 s). Any red stops the step.
5. Apply the remaining gameplan lines (P6, P8, P9 returns); Design Notes 13 rows; one Progress row per return; save point 2: "sean: Step 1.6 S5 r<k> accepted".

---

### P10. The Manager, Step 1.6 close

Spawn: background **required** (re-runs). Scratch id `p10`.

```
SYSTEM: You are The Manager (method/operational_guide.md A.12.1; read it, plus A.4 step 7, A.5.2, A.5.3, A.3.1 Visual gates).

CONTEXT:
[CTX COMMON] (The Manager may edit research/sean/gameplan.md and research/sean/accumulator.md.)
Scratch folder for this spawn: D:\Unleashed Robotics\_scratch\cutjig\open3\p10\
Do not run a full check_sketch.py --controls (Design Note 44 D3; STOP S5-0 item 7 [orchestrator: answer]). Run the S5 family, the allocation-hook controls and --fast.

READ FIRST:
1. research/sean/cr_scratch/step1.6_manager_open.md sections 0 to 2, 4 and 5 (findings F16-1 to F16-21, done criteria DC16-1 to DC16-13, step (i) trigger, X2-3 placement, stops, blockers, open edits). Section 6 holds no key; the key files are outside the tree and you read them only to confirm the recorded scores.
2. Every research/sean/cr_scratch/step1.6_*.md file; docs/sketches/s5_spec.yaml, checks_s5.py, s5_stock_map.py, fixtures/s5_fixtures.py; the accepted S5 record, summary, gate file and red-first record; the Progress Log rows recording the control scores; D:\Unleashed Robotics\_scratch\cutjig\open3\orch\x2_after_accept.json.
3. research/sean/gameplan.md: Current step, Steps rows 1, 1.6, detail 1 common, detail 1.6, detail 2 X2-3, detail 4 seed list, Design Notes 13, 25, 51 to 53, Context Recipes, Progress Log rows for 1.6, Echo Site Registry, Open Questions.
4. research/sean/accumulator.md (sections of the personas that ran).

TASK:
1. Verify DC16-1 to DC16-13 with evidence. Re-run from docs/sketches/: check_sketch.py s5 --rev <k> (record equal to the accepted one but timestamp), --stale, the S5 family and allocation-hook controls, --controls --fast (against 1660 control-seconds and 180 s); research/sean/cr_scratch/step2_check.py (X2-3 pass on the accepted S5 record; exit 0) and its --controls. SHA-256 of the five accepted S1 to S6 records and specs against the open (DC16-10); committed files unchanged by your runs. TMP entries before and after; C: untouched.
2. Audit each return's "Gameplan lines to change": applied at the save point after it, numbered Old/New, unmatched Olds rewritten or marked superseded; one Progress row per return; misses and duplicates.
3. Control-blinding audit for the M1 rounds (fresh tokens, varied composition, scores recorded, no expected outcome in any prompt).
4. Disposition of each finding F16-1 to F16-21.
5. The R16 answer as the accepted figure states it; the 1540 reservation and bom rows on the Step 4a list; the simpler-stock flags on the Step 4a list; whether any step (i) trigger fired.
6. Sequencing for Step 3 and Step 4a: Quinn-dependent rows (section 4) with their state; Step 4a seed-list lines from 1.6; items carried to the 4c sketch pass (STOP S5-0 item 5, F16-11).
7. Process: revisions and causes (system or one-off); runs used against the D3 rule; spawn count against the plan (8 on the straight path).
8. Gameplan close edits: Current step, Steps rows 1 and 1.6, detail 1.6 (as built), Design Notes 25 status line, Echo rows (stock list, frame radius row), Open Questions, Progress Log.
9. Accumulator entries for every persona that ran and for The Manager.
10. Decisions for Sean at the inter-step gate, each naming the PNG or document it concerns.
Verdict: READY FOR SEAN or NOT READY with items.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.

WRITE YOUR OUTPUT TO: research/sean/cr_scratch/step1.6_manager_close.md
Return in context only: verdict, DC met count, decisions for Sean (under 10 lines).
```

## 4. Blockers and Quinn-dependent rows

| # | Blocker | Effect | Resolution |
|---|---|---|---|
| B1 | TDD artifacts absent (F16-20) | The script cannot be written before its suite | P4, P5; P6 waits on the Software Engineer's PASS (DC16-5) |
| B2 | No path writes `allocation` into a record (F16-12) | X2-3 fails `s5_format` on any accepted S5 record | P4 hook with Z and B; P5 checks it |
| B3 | Member scope unruled (F16-3, F16-5) | S5-2 has no defined member set | STOP S5-0 item 2; P1 table |
| B4 | Allocation ids unruled; "rail" collision (F16-4, F16-14) | X2-3 can pass on a base rail, or fail on bought or ring members | STOP S5-0 item 4 |
| B5 | No kerf key (F16-13) | S5-3 and leftovers undefined at the margin | P1 sets it ASSUMED in a new overlay namespace |
| B6 | Detail 1.6 text stale (F16-9, F16-19) | A spec written from the gameplan text carries 1975.40 / 1987.40 | Section 5 items 5 to 10 at the open save point |

Not blockers: the 1540 reservation text and bom rows (Step 4a list, F16-8); stale overlay and spec texts (4c sketch pass, F16-11); the bracket-arm stock (STOP S5-0 item 6 rules how S5 maps it); the carried harness items (item 5).

**Quinn-dependent rows.** None blocks S5; each maps as shown and names the Quinn item.

| Row | Quinn item | Value used in S5 | What changes on a different answer |
|---|---|---|---|
| Base plate 644 x 608 x 12 | Quinn's Step 6 base: does the plate exist (block-out shop note 1); no material key | "bought or existing (Quinn)", block-out row 8 | An existing plate moves row 8 from bought to on-hand; no member change |
| Base frame 644 x 2, 488 x 2, 468 x 2 | Quinn's bom allocation (`frame.members`, "Step 12 finalises") | as allocated, whole lengths | A different allocation by Quinn is a params change at 4c; a missing length is a step (i) trigger (section 1.4) |
| 1540 reservation | Quinn's bom text ("reserved for columns at Step 12") | 1540 x 4 unused by the jig, reported | Release executes at 4c after Quinn's review; Quinn keeping the reservation changes nothing in S5 |
| Ring ears `ring_ear_*` | ring and upper-assembly interfaces (batches 5, 6; Design Note 51 (D1)) | "ring body (upper assembly), outside the stock map" | A separate ear part would add a stock line on the ring side; S5 entry restated at the 4c sketch pass |

Rows with no Quinn dependency: columns, stubs, tie ring, foot plates, rails, carriages, struts, descent sets, park-pin block, screw supports, bracket arms.

## 5. Gameplan lines to change (orchestrator, at the open save point)

Format as in [CTX COMMON]. Where a line is long, Old holds a fragment unique in the gameplan at this open (each checked with `grep -c` = 1); replace that fragment only. Item 4 (roster cell) and item 11 apply when Sean answers STOP S5-0; item 17 at STOP S5-0.

1. Header, l.43.
Old:
```
**Current step:** 2 (lift decision record) closed by Manager 2026-12-05, NOT READY, 2 items (research/sean/cr_scratch/step2_manager_close.md: E1 record rows due 2.R restated, E2 close edits; DC 9 of 13 met, 4 partly; decisions D1 to D6); record accepted by Sean at STOP S2-B 2026-12-03 (Design Note 47); 2.R accepted 2026-12-04 (Design Note 49) and 2.L accepted 2026-12-05 (Design Note 50): S1 r16, S2 r16, S3 r14, S4 r8, S6 r7; next after the gate: 1.6 (S5)
```
New:
```
**Current step:** 1.6 (S5 stock map) opened by Manager 2026-12-05 (research/sean/cr_scratch/step1.6_manager_open.md: findings F16-1 to F16-21, DC16-1 to DC16-13, S5-1 to S5-3 and the allocation record red-first before the script, STOP S5-0 pending); Step 2 closed and approved by Sean 2026-12-05 (Design Notes 51, 52); accepted state S1 r16, S2 r16, S3 r14, S4 r8, S6 r7
```

2. Steps row 1, Status cell (fragment).
Old:
```
1.6 (S5) after Step 2 |
```
New:
```
1.6 (S5) open 2026-12-05 (step1.6_manager_open.md) |
```

3. Steps row 2, Status cell (fragment).
Old:
```
closed by Manager 2026-12-05, NOT READY, 2 items (research/sean/cr_scratch/step2_manager_close.md) |
```
New:
```
closed by Manager 2026-12-05, NOT READY, 2 items (research/sean/cr_scratch/step2_manager_close.md); E1 record restated and E2 close edits applied; Complete: approved by Sean 2026-12-05 (gate decisions D1 to D6, Design Note 51; record confirmed, Design Note 52) |
```

4. Steps row 1.6 (whole row, l.129). Roster cell per STOP S5-0 item 1 (shown for A; under B add "The Loftsman (cut-length hand check)").
Old:
```
| 1.6 (S5) | S5 stock map (runs after Step 2): each on-hand 30-6060 length placed in the frame as decided, leftovers | The Engineer, The Designer, Sean | as row 1; checks K1 to K4, K9, S5-1 to S5-3 | Not started |
```
New:
```
| 1.6 (S5) | S5 stock map (runs after Step 2): each on-hand 30-6060 length placed in the frame as decided, leftovers; bought stock table; allocation record read by X2-3 | The Engineer, The Designer ((a), (b)), The Software Engineer ((c) check), The Designer (M1, fresh image-capable spawn), Sean | as row 1; checks K1 to K4, K9, S5-1 to S5-3 (S5-4 if ruled at STOP S5-0), allocation record field, X2-3 S5 branch at ORCH-B | Open 2026-12-05 (research/sean/cr_scratch/step1.6_manager_open.md); STOP S5-0 pending |
```

5. Detail 1.6, Shows line (l.429).
Old:
```
Shows: each on-hand 30-6060 length (1540 x 4, 980 x 4, 952 x 1, 728 x 2, 644 x 2, 488 x 2, 468 x 2) placed as a bar, assigned to a member from S1 to S3, S6 and the Step 2 record, with leftovers; the base members already allocated (644, 488, 468) shown as allocated; bought stock in its own table (Design Note 37 C4 and addendum: steel tube 60 x 60 x 4 columns a, b 1975.40 and c 1987.40 from one 6 m length with three 40 stubs from a second, the box tie ring, three HGR15 rails 851.40), since no on-hand length reaches the column members (longest 1540).
```
New:
```
Shows: each on-hand 30-6060 length (1540 x 4, 980 x 4, 952 x 1, 728 x 2, 644 x 2, 488 x 2, 468 x 2) placed as a bar to scale (view `stock`), assigned to a member from S1 to S3, S6 and the Step 2 record, with leftovers after kerfs; the base frame (644 x 2, 488 x 2, 468 x 2, whole lengths, `frame.members`) shown as allocated; the three top-guide bracket arms (drawn as 30-6060 stubs 18 x 60 x 30) per STOP S5-0 item 6; bought stock in its own table equal to the block-out cut list rows 1 to 9 (`docs/blockout/blockout_2026-12-04.md`): steel tube 60 x 60 x 4 columns a, b, c 1965.40 each (top_tie_z - base.plate_thickness - frame_upper.foot_plate_thickness; one tube over the frame_upper and tie_post rows) from one 6 m length, three 40 stubs from a second length or offcut, the S355 box tie ring, foot plates a, b (210 x 90 x 10) and c (220 x 130 x 10), base plate 644 x 608 x 12, hexapod struts 6 x 48.3 x 4 at 750.47; bought components (three HGR15 rails 851.40, three HGH15CA carriages); held parts with no stock on file listed with their hold-list line (Design Note 37 C4: the column shortfall closes on bought tube).
```

6. Detail 1.6, Closes line (l.430).
Old:
```
Closes: R16; the 1540 reservation in `bom_stock_allocation.md` (held for columns that no longer exist).
```
New:
```
Closes: R16 (members cut and whole lengths, reported; R16 departed for the columns, Step 2 R2-4); the 1540 reservation in `bom_stock_allocation.md` (held for columns that are now bought steel tube): S5 reports the 1540 lengths unused, and the text change to the shared file goes on the Step 4a list, executed at 4c after Quinn's review.
```

7. Detail 1.6, Params keys line (l.431).
Old:
```
Params keys: `stock.on_hand`, `frame.members`, `profile.*`; overlay `frame_upper.*`.
```
New:
```
Params keys: `stock.on_hand`, `stock.cut_cost`, `frame.members`, `profile.*`, `base.plate_thickness`, `icd.footprint_x`, `icd.footprint_y`, `base.column_notch` (read only; S1 and S6 read `frame.members` and `stock.on_hand`, so S5 edits no params key); overlay (read only) `frame_upper.top_tie_z`, `tie_*`, `foot_plate_*`, `foot_c_plate_*`, `member_length`, `member_length_rail`, `radius`, `guide.rail_*`, `guide.carriage_*`, `hanger.strut_*`, `descent.*`, `park_pin.block_*`, `jackscrew.top_guide_z`, `anchor_block_*`, `loadcell.*`; new S5 keys (kerf) in their own overlay namespace (1.6 (a)).
```

8. Detail 1.6, Record interface line (l.433).
Old:
```
Record interface read by Step 2 X2-3 (ASSUMED at Step 2 P1): s5_checks_r<k>.json carries `allocation`, a list of {member, stock}, one entry per allocated member (bought stock included); X2-3 fails on a record without it.
```
New:
```
Record interface read by Step 2 X2-3 (ASSUMED at Step 2 P1; ruled at STOP S5-0 item 4): s5_checks_r<k>.json carries `allocation`, a list of {member, stock, ...}, one entry per member in scope keyed by spec row id (base-frame pieces as `base_frame/<piece>`: the base rails share the name "rail" with the HGR15 rails), bought stock, carriages and ring ears included; written by the record writer from `checks_s5.py` (hook added at 1.6 (c) with its own Z and B); X2-3 fails on a record without it and on a missing `rail_c`, `carriage_c` or `ring_ear_c`.
```

9. Detail 1.6, Reported line (l.441).
Old:
```
Reported: leftovers per length; count of members that need a cut (R16 prefers whole lengths); 1540 use, which conflicts with test_P3_1540_unused and goes on the Step 4 list.
```
New:
```
Reported: leftovers per length after kerfs (kerf ASSUMED, key set at 1.6 (a)); count of members that need a saw cut and of members from whole lengths (R16 prefers whole lengths); 1540 use (none planned: test_P3_1540_unused stays green; the reservation text goes on the Step 4a list); distinct stock lines; members a simpler stock choice would remove (flag only, to the Step 4a list; Design Note 51 (D3)).
```

10. Detail 1.6, Gate line (l.443).
Old:
```
Gate: M1, then M2.
```
New:
```
Gate: M1 (V8, V9 and the round's control figures), then M2. No orientation preview (V1 to V5 do not apply). X2-3 S5 branch runs for record at ORCH-B after `--accept s5` and is re-run at the 1.6 Manager close.
```

11. Detail 1.6, check table, insertion (only under STOP S5-0 item 3 A).
Insert after:
```
| S5-3 | Each member's cut length at most its source length | Fixture from the specs | A 1000 mm member from a 980 | `stock.on_hand` DECLARED |
```
New:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9 (part, quantity, stock, finished size within print rounding), sizes evaluated from the keys | The issued sheet `docs/blockout/blockout_2026-12-04.md` | Column a at 1975.40 | block-out sheet; overlay keys |
```

12. Detail 2, l.481.
Old:
```
The anti-rotation member in X2-3 is checked against the S5 allocation at 1.6 (S5) close; before S5 exists X2-3 checks the S6 spec only.
```
New:
```
The anti-rotation member in X2-3 is checked against the S5 allocation at 1.6 (S5): run of record at ORCH-B right after `--accept s5`, re-run at the 1.6 Manager close; before an S5 record is accepted X2-3 checks the S6 spec only.
```

13. Context Recipes, row "1.1 (S1) to 1.6 (S5) / The Engineer" (fragment).
Old:
```
at 1.6 (S5) also step2_lift_decision.md |
```
New:
```
at 1.6 (S5) also step2_lift_decision.md, docs/blockout/blockout_2026-12-04.md, bom_stock_allocation.md, research/sean/cr_scratch/step2_check.py (x2_3) |
```

14. Context Recipes, row "1.1 (S1) to 1.6 (S5) / The Designer (params review ...)" (fragment).
Old:
```
the params keys it lists (grep, not the whole file), proposed_params.yaml, the draft sN_spec.yaml
```
New:
```
the params keys it lists (grep, not the whole file), proposed_params.yaml, the draft sN_spec.yaml (at 1.6 (S5) also step2_lift_decision.md, docs/blockout/blockout_2026-12-04.md, bom_stock_allocation.md and the member rows of the accepted S1, S2, S3, S6 specs)
```

15. Echo Site Registry, "Screw frame radius" row (fragment).
Old:
```
c on the rail top in the column notch, 1935.5; steel tube 60 x 60 x 4 columns continue to the box ring underside, a, b 1975.40 and c 1987.40, S6 r5 s6_members_stock
```
New:
```
c on foot plate c over the column notch, its top z also 1935.5 (Design Note 47 addendum 3 (i)); steel tube 60 x 60 x 4 columns continue to the box ring underside, a, b, c 1965.40 each on 10 mm foot plates, S6 r7 s6_members_stock
```

16. Detail 4, seed list: no line at the open. The Step 4a items S5 produces (1540 reservation text, bought rows for the bom files, bracket-arm simplification, F16-11 stale overlay and spec texts for the 4c sketch pass) arrive as P6 and P10 items against detail 4.

17. Design Note 53, insertion at STOP S5-0.
Insert after:
```
column a stays released.
```
New:
```

**53. Step 1.6 STOP S5-0 rulings (Sean, [date]; source research/sean/cr_scratch/step1.6_manager_open.md section 2).** (1) Roster: "[Sean's words]". (2) Member scope: "[words]". (3) S5-4 block-out check: "[words]". (4) Allocation interface: "[words]". (5) Carried harness items: "[words]". (6) Top-guide bracket arms: "[words]". (7) Runs: "[words]". (8) Stock on hand: "[words or the recount]".
```

18. Progress Log, insertion (open row).
Insert after:
```
| 2 | 2026-12-05 | Step 2 CLOSED (Design Note 52): Sean confirmed the restated record; R2-14 test plan on the Step 4a list; R2-18b/c to Step 7 CAD; park-pin block on column a added to the block-out hold list. Next: 1.6 (S5 stock map). |
```
New:
```
| 1.6 | 2026-12-05 | Opened by Manager (`research/sean/cr_scratch/step1.6_manager_open.md`): findings F16-1 to F16-21, DC16-1 to DC16-13, sub-steps P1 to P10 (8 spawns on the straight path; cross-review none), STOP S5-0 (8 items), STOP M2. Runs at open: --stale 5 records 0 differences, deps 0 exempt, X1 137 rows; step2_check.py X2-1, 2, 4, 5, 6 pass, X2-3 deferred (rail_c, carriage_c, ring_ear_c; S6 branch pass); HEAD 8cf4d57 clean; TMP 2 / 2. Facts: on-hand 30-6060 covers the base frame (whole lengths) and the three top-guide bracket arms; columns, stubs, tie ring, plates, struts bought (block-out rows 1 to 9 equal the keys); detail 1.6 and Echo column lengths stale (1975.40 / 1987.40 against 1965.40); no path writes `allocation` into a record yet; no kerf key. Next: STOP S5-0. |
```

## 6. Orchestrator only: M1 control rounds

This section is never pasted into a spawn, and no spawn prompt points to it. Procedure as `step1.5_manager_open.md` section 5 items 1 to 6, with these paths:

1. **Before each round k:** TMP and TEMP on `D:\Unleashed Robotics\_scratch\cutjig\tmp`; from `docs/sketches/` run `python check_sketch.py --m1-controls --out wip/m1/s5r<k> --key "D:\Unleashed Robotics\_scratch\cutjig\open3\orch\m1key_s5r<k>.json"`. Check that `wip/m1/s5r<k>/` holds only m1c_*.png files and that their count equals the key's n. Substitute the folder path, and only that path, into P8.
2. **After P8 returns:** open the key file and compare each control verdict (by file name) with the key. All n must match.
3. **On any mismatch:** no credit; the round's S5 verdict does not count. New fresh reviewer, new round `s5r<k>b` with a new key and composition; if the default image-capable model fails twice, stop and report to Sean.
4. **Record:** append to the round's gate file the footer "Orchestrator: score the controls against the key (orchestrator only); <m>/<n> matched; round s5r<k>; key file outside the tree." Write the same, with the composition counts, in the round's Progress row after the reviewer returns.
5. **Class repeats:** the ruling, the class and the specialist assigned go in the Progress Log.
