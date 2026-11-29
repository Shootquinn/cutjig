# Corrections to the brief

1. **The Engineer names no firing-table PNGs or crops.** The firing table is text: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0\dry_np.txt` / `dry_np.json` (and `dry_np_remedy.*` at shrink 0). I cropped the accepted PNGs myself, using the drawn leader paths mapped to PNG pixels through the saved tight bbox. The crops are in `D:\Unleashed Robotics\_scratch\cutjig\open15\p0d\crops\`.
2. **One px-per-mm figure holds on all four sheets.** S1 r10, S2 r11, S3 r9 and S4 r2 all save at 150 dpi (PNG metadata, MEASURED), so 1 paper mm = 5.906 px everywhere (DERIVED). The data scales differ (S1 0.525 px per data mm, S3 2.45; gate files, MEASURED). The clauses are written in paper mm, so those scales do not enter.
3. **All 129 drawn leaders are one stroke: grey 0.35, 0.4 pt (0.83 px)** (MEASURED from the artists). Any contrast clause rests on this.
4. **The S3 F1 "vanish" has two mechanisms, and neither is occlusion.**
   - Over motor23_c (face 0.6, DECLARED in `s3_jackscrew_section.py` GREY), the leader ink reads 0.44 against 0.60: contrast 0.16. On white paper the same leader reads 0.45 to 0.55: contrast about 0.5 (pixel read along `load_comp_c`, MEASURED).
   - Inside pinion_c (hatch "++", 12.5 px pitch, MEASURED), the leader runs 7 deg off the hatch's 0-deg rows and merges with them (crop `s3_F1_pinion_10x.png`, MEASURED). This confirms the Engineer's Correction 1 (the leader renders above both) and adds the hatch case.
5. **The S1 tube-to-keep-out gap is about 7 px on the sheet.** The S1 keep-out line lies 0.89 paper mm (5.3 px) from the tube wall in the harness model (DERIVED, 10 data mm at 0.525 px/mm). Rendered, it is 7 px centre to centre (tube ink x 811 to 813, keep-out ink x 819, S1 load row y 300, MEASURED). Any p threshold above 0.89 mm therefore fires on every leader that ends exactly on the S1 tube wall.

## 1 Signatures per clause

All values are paper mm at 150 dpi; px = mm × 5.906.

| Clause | Item | Engineer value | Verdict | Signed value |
|---|---|---|---|---|
| n1 | reach past u = 0 | 0.5 mm, 3.0 px | SIGNED | 0.5 mm, 3.0 px |
| n1 | scope | section_yz, section_xz | **FIX N1-1** (scope) | section_yz, section_xz, side_xz, side_yz |
| n2 | vertex distance | 0.5 mm, 3.0 px | **FIX N2-1** | 1.0 mm, 5.9 px |
| n2 | own-end exception radius | NP_VERTEX_MM | **FIX N2-1** (same item) | NP_OTHER_MM (0.75 mm) |
| n2 | corner turn | ≥ 30 deg | SIGNED | — |
| n3 | angle | 5 deg | SIGNED | — |
| n3 | least inside run | 2.0756 mm, 12.3 px | SIGNED | — |
| n3 | straight edge | end turn ≥ 15 deg, merge 0.5 deg | SIGNED | — |
| n3 | distance | "at any distance" | **FIX N3-1** | run within 8.0 mm (47 px) of that parallel edge (median sample distance to the edge segment) |
| o | sample step | 0.25 mm, 1.5 px | SIGNED | — |
| o | occlusion by zorder and later Axes | as written | SIGNED | — |
| o2 | contrast | none | **FIX O-1** (new clause) | below |
| p | end to own ink | 0.5 mm, 3.0 px | SIGNED | — |
| p | other row's line near the end | 1.0 mm, 5.9 px | **FIX P-1** | 0.75 mm, 4.4 px |

**FIX count: 5** (N1-1, N2-1, N3-1, O-1, P-1).

### Basis per clause, read at 100 percent

- **n1, 0.5 mm.** The drawn centreline of the drill axis is ink. A leader that runs 3 px past it has crossed it. Every n1 firing in the table is 13 px or more past u = 0 (S3 wingnut:wing 2.20 mm, 13.0 px, the least; MEASURED). The value separates nothing marginal.
- **n2, 1.0 mm.** The clause measures to the geometric vertex, but the part outline is drawn about 3 px wide (S1 tube wall ink 3 px, S4 spigot outline 3 px, MEASURED). The ink-to-ink gap is therefore about d − 1.9 px. Crops at 6x:
  - `s4_corestop_n2_0555.png`: 0.555 mm, 3.3 px from the spigot corner. The leader ink touches the corner ink. The gate read it as "through the corner".
  - `s4_washer_n2_0731.png`: 0.731 mm. Touches.
  - `s1_guideb_n2_0802.png`: 0.802 mm. Touches.
  - `s2_descent_n2_0821.png`: 0.821 mm. Touches the hatched corner.
  - `s1_anchorb_n2_1083.png`: 1.083 mm. A visible gap of about 4 px; reads separate.
  - `s3_nutc_n2_1099.png`: 1.099 mm. Reads separate.

  The edge between touching and separate lies between 0.82 and 1.08 mm (MEASURED). 1.0 mm also matches the routing rule the S4 r2 gate wrote ("does not lie within 1 mm of a part vertex"). The own-end exception moves to NP_OTHER_MM: p already owns the zone around the end, so one radius now governs that zone. With n2 at 1.0, a vertex between 0.75 and 1.0 mm of the end would otherwise be checked by neither clause or by both.
- **n3, 5 deg / 2.0756 mm / straight edge.** These read correctly:
  - S3 F2 (0.0 deg, 63.0 mm) and S4 F1 (a) (0.0 deg, 67.8 mm) fire.
  - The S3 N1 crossing at 7.6 deg (gate NOTE) does not fire, as the gate intended.

  "At any distance" fails (section 3).
- **o, 0.25 mm and the zorder test.** The step is finer than the leader stroke, and the zorder premise is correct as far as it goes. It cannot see a leader that renders above a fill of its own value, or above a hatch that runs with it (O-1).
- **p, end 0.5 mm.** At shrink 0 no "off its part" firing remains on any sheet (dry_np_remedy, 0 lines, MEASURED). The 4.2 px default gap fires everywhere, as the S1 F1 gate saw it. Signed.
- **p, other line 0.75 mm.** Correction 5 above. At 1.0 mm, a leader ending exactly on the S1 tube wall fires because the keep-out line lies 0.89 mm (rendered 7 px) away, and two lines 7 px apart read as two lines at 100 percent. 0.75 mm (4.4 px) is 1.5 times the p own-end tolerance and above the 4 px gap the S1 F1 gate read as visible. Every gate case still fires: S1 r10 tube OD 0.21 mm from keep-out, top-end block 0.19 mm (MEASURED, dry run).

## 2 Rulings on the four open questions

**(a) n2 at 0.5 mm misses the S4 core stop at 0.555 mm.** Ruling: value change, n2 = 1.0 mm (5.9 px), own-end exception radius = NP_OTHER_MM (FIX N2-1).
- Dry run (section 5): core_seat fires at 0.56 mm (3.3 px) on S4 r2 as drawn.
- n2 firings, shrink as drawn: 34 → 51 (S1 21 → 29, S2 5 → 12, S3 7 → 8, S4 1 → 2; MEASURED).
- K4-B66 can be re-planted on the as-drawn S4 r2 leader. The planted 0.25 mm move is no longer needed; keep it as a second B if the Engineer wants one.

**(b) n3 "at any distance" fires on every S2 plan leader inside the base plate or base frame.** Ruling: scope change, add a distance band (FIX N3-1).
- n3 fires when the inside run's median distance to the parallel straight edge (segment distance, so a run beside the extension of an edge does not count) is 8.0 mm (47 px) or less.
- True cases the band must keep (MEASURED, `an.json`):

  | Case | Distance to the parallel edge |
  |---|---|
  | S3 span_lt in drill_top_block (F2) | 3.67 mm |
  | S4 receiver_spigot in base_plate (F1 a) | 5.47 mm |
  | S4 collet in receiver | 6.16 mm |
  | S2 frame_upper_c ("member c on the rail top") in base_frame | 6.09 mm; base_plate 7.27 mm |
  | S2 operator_sector in base_frame | 6.12 mm; base_plate 7.29 mm |

  The two S2 leaders run between the rail dash-dot lines and read as one more rail line (`s2_frameupperc_n3_61.png`). They are true positives.
- Cases the band must drop: every other S2 base_plate and base_frame firing, at 25.7 to 50.4 mm. In `s2_drillhead_n3_49.png` the leader lies 290 px from the nearest parallel plate edge and reads as a leader. The S1 frame_upper_b firings at 10.7 to 52.1 mm, S3 core_750 at 32 to 100 mm, and S4 carrier at 40 and 95 mm drop the same way.
- The nearest dropped case is 9.70 mm (S4 collet in holder; that leader fires n1 anyway). The nearest kept case is 7.48 mm. 8.0 mm sits between them.
- Dry run: n3 106 → 40 (S1 42 → 20, S2 21 → 5, S3 11 → 5, S4 32 → 10; MEASURED).

**(c) (o) does not catch the S3 F1 contrast loss.** Ruling: yes, a contrast clause is needed. FIX O-1 adds (o2). It is a K4 clause in every view and every Axes:
- **(o2-fill)** A run of 2.0756 mm or more of the drawn leader lies over a filled area of another row, the topmost area drawn below the leader at those samples, whose face grey differs from the leader's stroke grey by less than 0.40. Grey = 0.299 R + 0.587 G + 0.114 B, with the face alpha composited over white paper.
- **(o2-hatch)** A run of 2.0756 mm or more lies over a hatched area of another row, the topmost area below the leader, within 15 deg of one of its hatch directions:
  - / is 45, \ is 135, | is 90, - is 0;
  - + is 0 and 90; x is 45 and 135;
  - dot and circle hatches (. o O *) carry no direction.

Value basis:
- Rendered contrast ≈ 0.77 × grey difference for the 0.4 pt leader. This is DERIVED from two measurements: on white, difference 0.65 reads 0.45 to 0.55; on 0.6, difference 0.25 reads 0.16.
- At 0.40 the rendered contrast is about 0.31, three times the minor-grid contrast of 0.10 (S1 grid pixel 230 on 255, MEASURED). This places the leader clearly above the grid.
- With the 0.35 leader, any face darker than 0.75 fails.
- Hatch angle: the pinion leader at 7 deg off the "++" rows merges with them (`s3_F1_pinion_10x.png`). The leader crossing the "//" motor mount at 38 deg reads (`s3_F1_fan_3x.png`). 15 deg is DECLARED between those two points.

Dry run of the value (prototype `o2.py` on the drawings of record; MEASURED): 13 firings, S1 0, S2 0, S3 8, S4 5.
- S3: the four F1 fan leaders, exactly the four the gate named:
  - load_comp_c and nut_c over motor23_c (fill) and pinion_c (++);
  - load_tension_c over motor23_c, pinion_c and bearing;
  - anchor_c over bearing (++).
- S4 liner figure: five horizontal leaders over the "--" liner band, 2.5 to 3.25 mm. In `s4_liner_collet105_o2.png` and `s4_liner_carrier_o2.png` the leader reads as one more rung of the liner hatch. These are true positives; S4 r3 reroutes them.

Premise (rule h): K4 reads the leader stroke colour and the face colour and hatch of the area beneath, as drawn. The premise lint refuses:
- a leader whose arrow_patch edge colour or linewidth differs between leaders of one figure;
- a hatch character outside the table above.

**(d) n1 has no plan-view meaning.** Ruling: agreed for plan, so K4-Z16 stays a Z. But n1 has a side-view meaning the Engineer's scope leaves out (FIX N1-1, section 3).
- In plan the drill axis is a point. The across-the-drill class there is a leader that reaches a far-side part through the drill. S2 r11 and the S3 inset have none: no plan leader crosses x = 0 (MEASURED).
- Plan leaders that cross the drill are judged by n2, n3 and o2.

## 3 Scope (task 2)

- **n1, side views (FIX N1-1).** S1 is side_xz. The drill, tube, core, screws a/b and guides draw mirrored about x = 0 there, as in a section. S1 screw_a ("Tr12x3 screw L 900") runs horizontally from u 371.7 to −124.6 at z 775 in all four poses (11.08 mm, 65 px past the axis on the shorter side; MEASURED). It crosses the screw-b side, the tube walls and the core to reach the −x screw (`s1_screwa_n1_side.png`). It reads as a reference level, and its anchor is ambiguous: the S4 F1 (b) class. n1 runs on side_xz and side_yz with u = the view's horizontal coordinate. Dry run: S1 +4 firings (screw_a, 4 poses).
- **n2, n3, o, p:** every Axes and every view, as the Engineer wrote. Checked:
  - S3 inset_plan is judged (3 p firings in the table).
  - S2 is judged on its one Axes, S4 on both figures, S1 on all four poses.
- **o2:** every Axes, including later Axes (an Axes drawn after the leader's own counts as the area beneath none: (o) already owns that case).
- **Gap left as a NOTE, not ruled here:** right-column leaders in S2 run horizontally through the plate tint parallel to the major gridlines (`s2_full.png`, the gear PD, tube OD, keep-out and ring OD leaders). The grid is not a row, so n3 and (l) do not see it. At 100 percent they read as leaders because they are darker than the grid (0.35 against about 0.8). No clause needed now.

## 4 False positives in the firing table (task 3)

| Clause | Firings | Why false | Pixel evidence | Closed by |
|---|---|---|---|---|
| n3 | 66 of 106 (S1 22, S2 16, S3 6, S4 22) | the run lies 9.7 to 166.9 mm from the parallel edge; it reads as a leader through the part, not as an edge or step of it | `s2_drillhead_n3_49.png`: S2 drill_head leader at y 607.8 px, nearest parallel base-plate edge 49.2 mm (290 px) away (MEASURED) | N3-1 |
| p (other line) | at shrink 0: S1 13, S2 5, S3 1, S4 3 between 0.75 and 1.0 mm (S1 drill_tube, drill_top_block, ring to guide_member, keep-out to gear at 0.87 to 0.90 mm; S2 gear 0.94, drill_tube 0.93, ring 0.87; S4 washer 0.89) | an end exactly on its own line with the neighbour 5 to 7 px away reads as on its own part | Correction 5: S1 tube wall ink x 811 to 813, keep-out x 819 (MEASURED) | P-1 |

No n1, n2 or (o) firing is false.
- The n2 cases under 0.5 mm all touch at 100 percent: S1 gear at 0.12 mm and S3 anchor_c at 0.10 mm put the leader on the corner.
- The (o) column is 0.
- The p "off its part" firings (0.53 to 0.71 mm) are the default 2 pt shrink, which the gate failed.
- The p firings at 0.00 mm against another row's line are anchors on a shared edge. They are true and must move to a free edge of the part. Examples:
  - S4 receiver and receiver_spigot;
  - S1 bore_ceiling with drill_top_block and drill_tube;
  - S2 drill_tube with bearing and gear_hub (concentric circles).

## 5 Dry run of N1-1, N2-1, N3-1, P-1 (harness copy)

Tree: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0d\tree\sketches\` (byte copy of docs/sketches without wip/). Patch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0d\fix_patch.diff`. It changes:
- NP_VERTEX_MM 1.0, NP_OTHER_MM 0.75;
- new NP_EDGE_BAND_MM 8.0 with the band test in n3;
- n1 views plus side_xz and side_yz;
- n2 own-end radius NP_OTHER_MM.

The run used the Engineer's `dryrun_np.py` unchanged. Logs: `dry_fix.txt`, `dry_fix_s0.txt`. TMP and TEMP were on D:.

| Sketch | Engineer as drawn | FIX as drawn (n1 / n2 / n3 / p) | Engineer shrink 0 | FIX shrink 0 |
|---|---|---|---|---|
| S1 r10 | 173 | 159 (4 / 29 / 20 / 106) | 115 | 91 |
| S2 r11 | 53 | 41 (— / 12 / 5 / 24) | 43 | 29 |
| S3 r9 | 55 | 49 (11 / 8 / 5 / 25) | 31 | 25 |
| S4 r2 | 78 | 57 (7 / 2 / 10 / 38) | 51 | 28 |

All MEASURED. Every named B still fires on the FIX tree:
- K4-B65 S4 collet n1;
- core_seat n2 as drawn (0.56 mm);
- K4-B67 S4 spigot n3;
- K4-B68 S3 span_lt n3;
- K4-B70 S1 tube OD p (0.21 mm from keep-out);
- S1 screw_a n1 (new).

Dry-run limit: the band test in the copy takes the median over the inside samples of the whole segment, not of the single run. This makes no difference on these sheets: the n3 counts equal the per-run analysis in `an.json`, 40 and 40. The Engineer implements it per run.

O-1 (o2) is a new clause. Its value dry run is the prototype `D:\Unleashed Robotics\_scratch\cutjig\open15\p0d\o2.py` (`o2.txt`, 13 firings, section 2 (c)). The clause lands with its Z and B under rule (h) before M1.

### Controls each FIX needs (rule h; every B shown red on the pre-change code)

| FIX | Z | B (red on pre-change) |
|---|---|---|
| N1-1 | a live S1 side leader wholly at u > 0 clean; K4-Z16 plan stays | S1 r10 screw_a crosses x = 0 (pre-change: n1 not run on side_xz, clean) |
| N2-1 | K4-Z18 re-run at 1.0 mm on the remedied S4 carrier | S4 r2 core_seat as drawn, 0.555 mm (pre-change at 0.5: clean) |
| N3-1 | S2 r11 drill_head inside base_plate at 49.2 mm clean (pre-change: fires) | K4-B67, K4-B68 unchanged; K4-B72 re-checked inside 8.0 mm; plant a run at 8.5 mm to show the band edge |
| P-1 | S1 r10 load drill_tube at shrink 0, end on the tube with keep-out at 0.89 mm, clean (pre-change: fires) | K4-B70 unchanged (0.21 mm) |
| O-1 | planted plan leader over a 0.87 plate tint clean; live S3 with the four fan leaders routed above the gear clean | S3 r9 load_comp_c over motor23_c (fill) and pinion_c (++) as drawn (pre-change: (o) clean, Engineer Correction 1); planted plan leader over a 0.6 grey face; planted leader within 10 deg of a "//" hatch; premise lint B on two leader colours in one figure |

Every Z and B in this table is still to be landed. K4-Z17 to Z20 and K4-B71 to B74 are re-run on the new values by the Engineer.

## 6 Gameplan lines to change

1. K table, K4 row (line 169), B column: the 1.5 step 0 clause text. Signed values and the five FIXes.

Old:
```
(n1) section views: a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 0.5 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, its own end excepted; (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, at any distance; (o) a sample of the drawn leader lies under a filled or hatched artist of another row that renders above it, or under a later Axes; (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 1.0 mm of it; thresholds in paper mm at the figure dpi, px printed (DECLARED, Designer to sign at P0D);
```
New:
```
(n1) section and side views (section_yz, section_xz, side_xz, side_yz; Designer P0D FIX N1-1): a leader crosses u = 0 (reaches 0.5 mm past it); (n2) a leader passes within 1.0 mm of a drawn vertex (corner turn 30 deg or more, or a line end) of another row, a vertex within 0.75 mm (NP_OTHER_MM) of its own end excepted (P0D FIX N2-1); (n3) a leader runs inside a drawn part of another row over 2.0756 mm or more within 5 deg of one of that part's straight edges, the run's median distance to that edge segment 8.0 mm or less (P0D FIX N3-1); (o) a sample of the drawn leader lies under a filled or hatched artist of another row that renders above it, or under a later Axes; (o2) over 2.0756 mm or more the topmost area of another row below the leader has a face grey (0.299 R + 0.587 G + 0.114 B, alpha over white) within 0.40 of the leader's stroke grey, or a hatch direction (/ 45, \ 135, | 90, - 0, + 0 and 90, x 45 and 135) within 15 deg of the leader; premise lint: one leader colour and linewidth per figure, hatch characters from that table or dot hatches (P0D FIX O-1); (p) the drawn end lies within 0.5 mm of its row's ink and no other row's drawn line within 0.75 mm of it (P0D FIX P-1); thresholds in paper mm at the figure dpi (150 dpi on S1 to S4, 5.906 px per mm), px printed (Designer P0D `step1.5_designer_step0_signoff.md`: n1 0.5, n2 corner 30 deg, n3 5 deg, 2.0756 mm and the straight-edge rule, o step 0.25 mm, p end 0.5 mm SIGNED; FIX N1-1, N2-1, N3-1, O-1, P-1, controls to land per its section 5);
```
