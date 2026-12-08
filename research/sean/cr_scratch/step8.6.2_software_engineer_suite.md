# Step 8.6.2 Software Engineer suite

Files edited: `tests/test_step8_parts.py`, `tests/probes/probe_step8_parts.py`, `tests/test_params_bom.py`, `research/sean/cr_scratch/step83_change_list.md` section 5 (T-072 to T-116). Baseline (before): 438 collected, 394 pass, 44 fail (MEASURED). After: 448 collected, 350 pass, 98 fail (MEASURED, after the holds below).

## Corrections to the brief

1. Tie segments: the 8.6.1 close report quotes a 291.7 chord. That is the chord at the mean radius. The outer chord of six equal arcs at r 347 is 347.0, and of the 303 arc at the layout split 317.9 (DERIVED). Both exceed 300. Row `test_T2` is red on params alone; nine arcs give 237.4. The Engineer picks nine arcs or a smaller r_out.
2. `test_P10_working_stroke_per_core_class` was tagged for a float fix. A float tolerance went in (822.84 - 322.84 is 500.00000000000006), and the row stays red on park 947.84 against the class start 953 (T-005 EXPECTED-RED, Quinn park rule U13).
3. `icd.coaxiality_chain`: params carries [0.27, 0.25, 0.283, 0.022] (Loftsman F5, sum 0.825). No numbered ruling names it. The pin stays [.., 0.15] and two rows stay red, listed under unexplained reds.
4. Quinn solids sit at R 290, the columns at R 311 (ride_dr 21, DERIVED from `frame_upper.radius`). Rows that read Quinn boxes for column-carried parts grow outward by 21 only; the inboard side keeps Quinn's value.
5. Under ruling 17 the column carries no rail holes. The five old column rail-hole rows are RETIREd and the rail instances carry the hole rows.
6. `link_pvc_buckling`, tower inserts, cap bolts and the socket keys need four new params keys (`tower.insert_hole`, `tower.cap_bolts`, `link.socket_bolts`, `link.socket_bore`). Until written they are red in W10, W4 and the L1 row.

## 1 Retired rows (54 collected ids; every id has a T row)

| Retired | Reason | Replacement | T |
|---|---|---|---|
| star_member_c / star_member_ab (W0 W1 W2 W3) | cut 8020 star void, T frame whole stock (DN 63 (c), ruling 17) | t_stem, t_crossbar | T-076, T-077 |
| node_wedge_acute / node_wedge_obtuse (W0 W1 W3 W4-0 W5) | one T joint only | t_joint (Qmod v2) | T-078, T-079 |
| foot_gusset (W0 W1 W2 W3 W4-0 W5), head_gusset, nut_gusset, head_gflange | printed foot saddle replaces six gussets (DN 63 (f)) | foot_saddle | T-080 |
| stand_node_pad (W0 W1 W3 W4-0) | no pad plate; flange bolts to the stem | stand_receiver W4-0 (8 bolts) | T-081 |
| tie_ring (W0 W1 W2 W3) | welded box void; printed arcs (DN 63 (a)) | tie_segment, T2 | T-082 |
| link_rod (W0 W1 W3), nut_linktop, nut_linkbot | PVC pipes (DN 63 (d)) | link_pipe, link_socket, L1, head_linksocket | T-083 |
| coupling_sleeve (W0 W1 W2 W3), control_keepout_ids_exclude_the_seated_sleeve (id kept, body re-pinned) | sleeve deleted (8.6.1 close section 4) | none | T-084, T-109 |
| W3 [bottom_bracket, rail] | Quinn boxes describe the old bracket and cut rails | W1 height / flange face, R2, R4 | T-085 |
| W4 column-0, column-1 | rail holes live in the rail (ruling 17, 4) | rail-0, rail-1 | T-086 |
| W4 column-3, -4, -5 | foot plate / gusset holes void | foot_saddle-0 | T-087 |
| W4 column-7, top_guide-0 | top guide through the column void | top_guide-1, tower-0, tower-1 | T-088 |
| W4 drill_ring-0, stabilizer_ring-0 | link M8 / D9 holes void | drill_ring-5, stabilizer_ring-2 | T-089 |

## 2 Re-pins (rule named)

| Row | New pin | Rule | T |
|---|---|---|---|
| rail (W0 to W4) | ids rail_lift_x, rail_stab_x; length 1200; hole 4.5 / 7.5 | ruling 4, 17 | T-090 |
| column W1 / W3 | length 1540, R 311 box | DN 63 (a), ruling 17 | T-091 |
| W2 clear lists, W11 | built ids replace Quinn ids | ruling 4, 17, DN 63 (a), (d) | T-092 |
| zone filter, W3 ride | outward growth 21 | DN 63 (a) | T-093 |
| top / bottom bracket W1 | flange_face_s 232, bottom height 230.7 | DN 63 (a), flip | T-095 |
| stand_receiver W4-0, wingnut, loadcell_box | 8 M6, clear T frame | DN 63 (c) | T-096 |
| W9 column_foot | 285.7, basis states N5 credit | DN 63 (f) | T-104 |
| rail hole count control | 1200 gives 20 | ruling 4 | T-107 |
| test_params_bom: column_foot_moment 285.7, footprint 952 / 704, collar_top_z 227.84 | | DN 63 (f), (c), (b) | T-072 |
| register_bore_radius 81.7488, register_depth 128, washer_pocket_od 172.7176, arrow_length 7.4, tommy_bar_length 107.7512 | | DN 63 (b) | T-073 |
| collar_top_z_min 220.75, recomputed collar top 199.84, park rule collar_top_z + L_install - bore_feed | | DN 63 (b), DN 62 (c) | T-074 |

## 3 New rows (red on the current build, messages name the part)

| Row | Check | Control (good passes, bad fires) |
|---|---|---|
| t_crossbar, t_stem W0 to W3 + T1 | whole lengths 952 / 644 (DECLARED stock) | whole_stock |
| foot_saddle W0 W1 W2 W4-0 W5 | print bbox <= 300; 12 M6 at 55 / 95 / 135 on both slot lines; socket axis R | saddle_points swapped-axis pattern |
| tower W0 to W5, head_tower | rail-top and top-guide seats, inserts, cap bolts | tower_insert_count moves with column top |
| tie_segment x6 W0 W1 W2 W5, T2 | bbox, r 290 to 347, clearance to the drill ring >= 10 at top_stop | tie_chord (nine pass, six fire) |
| link_pipe x6, link_socket x6, L1, W9 buckling | OD 26.67, two per position, bore window, capacity >= 805.2 N | socket_fit both ways |
| R1 | six uncut rails, t -15 / +15 | rail_set (good, cut short, same side) |
| R2 | block end margin >= 0 at five poses | block_margin |
| R3 | stroke >= 625, capture >= 500 on built positions | stroke_position |
| R4 | block centres follow ring offsets | block_margin |
| bracket W5, anchor block, load-cell carrier and seat, top guide W5 | print bbox | W5 loop control |
| W9 foot 285.7 with N5 basis, cleat 266.7 | | rating_basis |
| W4 column-frame zone | near-wall pair found at R 311, far-wall bore stays out | zone_filter_grows_outward |
| Z superseded-Quinn row | clear lists name no Quinn solid | planted id fires |
| M1 to M9 pairs for the new ids | existing pair tests iterate the PARTS table and pick up the new ids | |
| Collet L 112 | W1 length ge 112 (red: build holds 32) | |

New collected ids: 67.

## 4 Runs (current build)

| Run | Collected | Pass | Fail |
|---|---|---|---|
| Baseline | 438 | 394 | 44 (24 step8, 20 params_bom) |
| test_step8_parts.py | 235 | 145 | 90 |
| test_params_bom.py | 213 | 205 | 8 |
| Total | 448 | 350 | 98 |

Collect-only diff: 55 baseline ids removed, each covered by a RETIRE row (section 1); no other baseline id lost. Probe smoke run on the current STEPs: PROBE_OK, 210 instances, 555 s, into the scratch dev directory. Datum code reads column length 1975.4, bracket flange_face_s 232.0, block_zc 1694.69 and stop_face_z 1897.39 from the old build; the code for new parts runs on the first rebuild.

Step8 reds by cause: 41 name a part that does not exist yet (module, STEP or probe entry absent); 14 rows name an absent params key or ratings entry; the rest follow a ruling on the old build (collet length 32 against 112 DN 63 (b); column axis_r 290 against 311 DN 63 (a); stand receiver 4 holes against 8 DN 63 (c); column_foot rating 255.3 against 285.7 DN 63 (f); W1 flange face and rail ids).

Params_bom 8 reds: P7 x3, P10_height_soft (report_assumptions.md stale), P22 x2 (banned language in params.yaml and sketches), P7_keys (four new keys), working stroke (T-005).

### Unexplained reds (no ruling explains them; part or test defects)

| Row | Value | Status |
|---|---|---|
| W1 / W3 [descent_arm] bottom_z | built 1085.5 against layout 1115.53; params 1034.48 against built 1004.45 | red at baseline; part defect |
| W4 [column-6] cleat bolts | 0 holes of d 14.2 against 2 | red at baseline; part defect |
| M8 [nut_cleat] | 13.4 mm3 clash with loadcell_c at load | red at baseline; part defect |
| W3 [roller_carrier], [top_guide] | outside the layout box (z 1002.39; x -240.17) | red at baseline; part defect |
| W1 [roller_carrier] stud_r | probe selector read D12; now stabilizer.stud_d 15 (test defect fixed, value 92.2 read) | fixed in T-108 |
| T2 tie chord | params carries 6 arcs; ruling is 9 | red until params carries 9 (section 7) |
| Load-cell seat against lift rail, t gap 7.5 at R 311 | not verified by the layout report | open, no row until built |
| Tower skirt 80 against margin 23.66 | print height 356.34 against 300 may fail | open; W5 [tower] fires on the build |

## 5 Simplicity gate

Rows that are ceremony for a basement build; drop proposals:

1. `test_W4_hole_callouts[t_joint-0]`: the Qmod joint is a bought pattern; W0 and W5 cover it.
2. W5 [link_socket] x6 instances: sockets are 45 tall; keep one row on the tallest.
3. Per-instance W2 on six tie segments: one row on the closest segment suffices.
4. Separate rail-count row inside R1 duplicates W1 length plus instance count.
5. head_tie group (not added).
6. Not added: M8 head groups for saddle and T joint, pipe-span arithmetic, install-core arithmetic (duplicates P18 and P6d).

Net effect of the proposals: 9 fewer collected ids. Held until Sean decides.

## 6 Gameplan lines to change

none

## 7 Holds ruled (orchestrator, T-110 to T-116)

1. Simplicity gate applied: t_joint W4-0, W5[link_socket], head_tie retired (3 ids, RETIRE rows T-111 to T-113); tie segment W2 reduced to one clearance check (T-114); R1 rail-count assert removed (T-116). Net: 3 collected ids fewer.
2. Coaxiality chain re-pinned to [0.27, 0.25, 0.283, 0.022], sum 0.825 (O8; T-110). Both coaxiality rows are green.
3. Tie ring is 9 printed arcs (round 3, DN 63 (a)). T2 asserts 9 segments and outer chord <= 300 (237.4); TIE_IDS has 9 ids. T2 is red until params carries tie_segments 9 (T-115).
4. Remaining reds stay for the rebuild: descent_arm z, column-6 cleat bolts, nut_cleat clash, roller_carrier and top_guide W3.
