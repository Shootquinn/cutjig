# Step 12.6.7 Designer Wave 2 (sub-step 6, 2026-12-12)

Designer Wave 2: PASS (after the re-look in section 6; the first pass was a FAIL on W2-1 to W2-6, recorded below as it stood)

The Designer, image-capable run. Read: release/topend/{bom,cut_list,print_list,drilling_templates,basement_hours,assembly_order,renders}.md, results/topend/print_time.json, step12.6.7_release_engineer.md, step12.6.7_build_engineer.md. Looked at with the Read tool: the rebuilt top ring renders (output/step8/renders/top_ring_tower_a_{iso,under}, top_ring_bridge_90_{under,top}, top_ring_bridge_330_under), and the seam-free re-renders (te_drill_flange_iso, te_ptfe_washer_on_backcap). Tags: MEASURED, DERIVED, DECLARED, ASSUMED.

The parts verdicts are all accepted. The release tables carry six must-fix items, all owned by the release Engineer and all text changes in gen_topend_release.py. There is no geometry item.

## 1. Parts verdicts (carried from step12.6.7_designer_parts.md, with the re-look of the rebuild)

| Part | Verdict | Basis |
|---|---|---|
| te_drill_flange | accepted | DF-1 built: 24 cells, scallops, 1.341 kg. Seam line gone in the re-render (MEASURED, image). |
| te_backcap | accepted | BC-1/BC-2 built: 45 deg web, prints skirt foot down. |
| te_spider_out | accepted | SO-1/SO-2 built: post roots r 2.5, support text in the record. |
| te_psru_housing | accepted | HS-1 built; plain gear band. |
| Top tie ring, tower (x3) | accepted on re-look | See 1.1. |
| Top tie ring, bridge (x3) | accepted on re-look | See 1.1. |

### 1.1 Top ring re-look against the TR-4 to TR-7 pass criteria

Images:
- Tower under view: the bump is a closed box with 6 walls and a filleted floor, and the cup-outer gussets are gone.
- Bridge under views: the gussets meet their walls square, gussets 2 and 4 included, and every gusset nose is rounded.
- Plan views: the lobed outline is unchanged apart from the 1.6 narrowing of the tower bump.

Criteria:
- Convex sharp edges 3.0 or longer: 0 on the tower, 0 on the bridge.
- Concave: every residual falls in a table class, and the longest outside the skirt-foot step is 5.59.
- BoxFloor and FilletJoinA each built as one feature.
- Bridge gussets 2 and 4 at r 5 with the nose edge.
- TOP_RING_MOTORS_OK: n23 10.000, n17 17.0.
- TOP_RING_NEIGH_OK 24 pairs.

(All MEASURED, build record.)

The six departures from my spec are accepted:
1. PlateBreak runs after FilletJoinA: a tangent outline chain cannot be broken in part on the bare plate.
2. Cup arm ends get plan chamfers 0.8 x 45 inside and 0.4 x 0.8 outside in place of r 1. These are hidden ends, and they keep the end-cap line at 5.59.
3. GussetBreak (r 1 on the nose face) runs before FilletJoinB. This removes the nose-crease class.
4. Bridge tips limited by the plate edge sit 8 off it.
5. The TR-5 cup rectangle starts at s 300.
6. `union2()` replaces `Face.fuse` for the TR-5 plan.

The arm-end chamfer and the GussetBreak are both better than what I specified.

Mass: tower 0.555 kg, bridge 0.486 kg each (DERIVED). Print time: 39.72 h for the six pieces (print_list.md, MEASURED from the table).

## 2. Release review: can a shop reader build, print and assemble without asking?

What already works:
- Loading order TA-01 to TA-10 follows the 12.6.6a layout B2 order. The sun sits on the output spider cone with the tie screw, with no shim.
- TA-15 states the drop clearance: r 128.8 in r 130, 1.2 mm radial (DERIVED from params).
- The pinch-point rule and the overnight park rule are both present.
- Orientation text appears on every print row and matches the records. te_backcap reads skirt foot down; te_spider_out carries the SO-1 support text; the top ring is plate top on the bed.
- print_time.json agrees with the print list: top end 118.10, top ring 39.72, total 157.82 h, combined with Sean's jig 456.12 h (MEASURED).
- The renders index covers every top-end part. The washer-on-backcap view now shows what its name says.

The six must-fix items below are the questions a shop reader would still have to ask.

## 3. Must-fix (owner: release Engineer, gen_topend_release.py)

**W2-1. Hardware per assembly step.** Every step that uses fasteners lists the whole fastener table, TB-30 to TB-42 (MEASURED: TA-01, 04, 05, 06, 07, 10, 12, 19). The reader cannot pull the hardware for a step. Each step should list only what it uses:

| Step | Rows |
|---|---|
| TA-01 | TB-11, TB-32 |
| TA-04 | TB-16, TB-20, TB-23, TB-14, TB-17, TB-18, TB-36, TB-37, TB-41, TB-42, TB-46 (tie PTFE washer) |
| TA-05 | TB-16, TB-34 |
| TA-06 | TB-12, TB-33 |
| TA-07 | TB-15, TB-22, TB-19, TB-23, TB-13, TB-25, TB-38 |
| TA-10 | TB-01, TB-31 |
| TA-12 | TB-10, TB-29, TB-30, TB-35 |
| TA-19 | TB-28, TB-37, TB-39, TB-40 |

The non-fastener rows are as the table has them now; check them against the records when making the change.

**W2-2. Support text on every print row.** Only te_spider_out says anything about support. Add a Support column. Give "none" where no support is needed, or the region where it is:
- te_spider_out: its SO-1 text.
- te_psru_housing: none, plus "100 % part fan on the ledge layers: mid-band underside z_F -71.0 (r 97 to 103) and the tooth-band starts z_F -88.3 and -56.2" (12.6.6a HS-2).
- te_support_box: the support decision for the bore and pilot roofs toward +t, read from te_box.print_orientation if the record has it.
- top_ring_tower and top_ring_bridge: none (TR-3).
- te_backcap: none (the 45 deg web and a 3.1 lip ledge).
- te_drill_flange and te_iris_bevel: none (cells open upward; race face on the bed).
- Every other row: none, unless its record says otherwise.

**W2-3. Name the drill guide.** TD-08 and TO-10 say "D4.2 pilot through the DRILL GUIDE template" and do not say what or where that is. Name it and say how it locates: Quinn's guide, repo root `DRILL GUIDE.step`. Bore D153.0 slides over the outer barrel, the stop face sits on the tube end, and it has 12 x D4.2 at 30 deg on the hole row 69.93 below the tube end (MEASURED, step12.6.6a_engineer_layout.md line 77).

**W2-4. Line-up text for the radial screws.** TA-05 says to turn the barrel to line up its holes; TA-06 and TA-10 do not.
- TA-06: turn the housing as it goes down, which rotates the output planets through the mesh, until its 6 threads face the 6 cup-wall counterbores, then seat it.
- TA-10: turn the flange until the 12 skirt spot faces line up with the 12 cup-wall threads.

**W2-5. Top tie ring renders in the index.** renders.md points at output/step8/renders/ but has no rows, so TP-15 and TP-16 have no render row. Add rows for:
- `top_ring_tower_{a,b,c}{,_iso,_under,_top}.png`;
- `top_ring_bridge_{90,210,330}{,_iso,_under,_top}.png`;
- `top_ring_on_towers{,_iso,_under,_front}.png`.

The Cache part for each row is top_ring_tower, top_ring_bridge or assembly.

**W2-6. The mass column reads as a printed weight.** The print_list "Mass kg each" column carries solid-model volume x density. Examples: te_backcap 2.204, te_drill_flange 1.341, top_ring_tower 0.555. The header labels the records MEASURED. A printed part at 15 or 25 % infill weighs much less, so a reader with a scale will see a mismatch (DERIVED). Fix:
- relabel the column "Solid-model mass kg each (DERIVED; printed mass follows slicer infill)";
- tag the mass in the header DERIVED.

## 4. Notes (no action)

- The release Engineer record shows the first-run numbers: top ring 39.54 h, total 157.64 h. The tables and print_time.json come from the rerun after the rebuild: 39.72 h and 157.82 h (MEASURED). Update the record when W2-1 to W2-6 land.
- Visual-element audit: every hour is labelled ASSUMED rate with ratio basis, and the Real hours column is blank for the slicer. Masses are covered by W2-6. No render shows a dimension as a reading.

## 5. Must-fix list

1. W2-1: assembly Bom rows per step name only the hardware that step uses (table in section 3).
2. W2-2: Support column on every print row, including the housing ledge fan note.
3. W2-3: TD-08 and TO-10 name the drill guide (`DRILL GUIDE.step`: bore D153.0, stop face on the tube end, 12 x D4.2).
4. W2-4: line-up text in TA-06 and TA-10.
5. W2-5: top tie ring render rows in renders.md.
6. W2-6: mass column labelled solid-model, DERIVED.

Owner of all six: the release Engineer. After the fixes: generator rerun, then `-m s7` (TE-L1 to TE-L7), `-m s6a`, and a short re-look by this Designer of the changed tables.

## 6. Re-look (2026-12-12, after release Engineer record section 7)

The tables were regenerated by the generator (GEN_TOPEND_OK, 29 of 29). Each item was checked against release/topend/*.md and print_time.json. All MEASURED from the tables.

| Item | Check | Status |
|---|---|---|
| W2-1 | The assembly_order Bom column per step equals the section 3 table row for row: TA-01 TB-11, 32; TA-04 TB-16, 20, 23, 14, 17, 18, 36, 37, 41, 42, 46; TA-05 TB-16, 34; TA-06 TB-12, 33; TA-07 TB-15, 22, 19, 23, 13, 25, 38; TA-10 TB-01, 31; TA-12 TB-10, 29, 30, 35; TA-19 TB-28, 37, 39, 40. No step lists the whole fastener table. | closed |
| W2-2 | Support column on all 16 print rows in both tables. te_spider_out carries the SO-1 regions. te_psru_housing reads none plus the 100 % fan on z_F -71.0, -88.3 and -56.2. te_support_box reads none, with 45 deg print roofs on the bores and pilots. te_backcap, te_drill_flange and te_iris_bevel read none with a reason. Top ring reads none (TR-3). | closed |
| W2-3 | TD-08 and TO-10 name the drill guide: a print of repo-root `DRILL GUIDE.step`, bore D153.0 over the outer barrel, stop face on the tube end, 12 x D4.2 at 30 deg on the row 69.93 below the tube end. This agrees with z_F -207.93. | closed |
| W2-4 | TA-06: the housing is turned through the planet mesh until its 6 threads face the 6 cup-wall counterbores, then seated. TA-10: the flange is turned until the 12 skirt spot faces line up with the 12 cup-wall threads. | closed |
| W2-5 | renders.md has 28 top_ring rows (12 tower, 12 bridge, 4 on_towers), 80 rows in total. | closed |
| W2-6 | Mass column header reads "Solid-model mass kg each (DERIVED; printed mass follows slicer infill)" in both tables. The source line tags mass DERIVED and says to weigh against the slicer estimate. | closed |

- Totals did not change: top end 118.10 h, top ring 39.72 h, total 157.82 h, combined with Sean's jig 456.12 h. print_time.json and print_list.md agree.
- Section 4 note 1 (stale record numbers) is closed by the record's rerun line.

All six items are closed, and no must-fix remains.
