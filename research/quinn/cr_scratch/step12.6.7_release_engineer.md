# Step 12.6.7 sub-step 4: release Engineer

The Engineer, 2026-12-12. Owner of release/topend/gen_topend_release.py. Authority: gameplan line 19 (D1 YES; top ring rebuilt in parallel, its rows script-driven from parts_cache/step8; two Designer render fixes assigned here), step12.6.7_manager_open.md 5.4. Tags: MEASURED, DERIVED, DECLARED, ASSUMED.

## Corrections to the brief

1. The real run could not pass as the generator stood: PLAN listed te_sun_bushing_lower, which has no record (deleted in 12.6.3: the sun cone is the lower bearing, params te_sun.envelope; test PARTS dropped it in Amendments 12.6.4). The run would have stopped with GEN_TOPEND_FAIL. Removed from PLAN and from assembly step 4.
2. Generator text out of step with the records (MEASURED, parts_cache/topend): te_retainer_in is `make: cut` (2 mm steel plate), not bought; te_thrust_washer is 16 (sun washer deleted, cone seat), not 17; te_ptfe_washer has 3 rows (aft, bottom, sun upper 1.0), not 2; te_sun_bushing_upper is plain 25 x 30 x 7 (te_sun.bushing_upper), not flanged. All corrected. The retainer gets a cut row (TC-04), a stock row (TB-47, to buy at 12.6.8 if no plate is on hand, per its record) and basement operations.
3. Assembly text out of step with params: step 4 put the sun on a lower journal and bushing with a sun thrust washer; step 8 put the sun cone on the input spider. The cone seat is the output spider bore (te_sun.seat_d, seat_z -102.3), held by the M5 x 50 tie screw and DIN 985 nut (te_sun.tie_screw, tie_nut). Steps 4 and 8 rewritten; the tie screw and nut added to the Fasteners table (TB-41, TB-42); the tie PTFE washer (te_sun.tie_ptfe D12 x D5.5 x 1) added to the PTFE cut row.
4. Drill ring bore D260 has no numeric params key; it is in the ring.mass source text ("bore 260", Sean's drill_ring). The generator holds it as RING_BORE_D 260.0 (DECLARED) and ISO 7380 M6 k 3.3 as a standard constant. The 1.2 mm drop clearance agrees with the brief: r 125.5 + 3.3 = 128.8 in r 130 (DERIVED).
5. TE-L1 to TE-L7 do not read renders.md (REL_FILES has six files; SE record correction 1). renders.md is still written.

## 1. Generator changes (release/topend/gen_topend_release.py)

| Item | Change |
|---|---|
| S8 | `orientation()` reads record.print_orientation, then a top-level print_orientation, then ORIENT. te_backcap fallback now "skirt foot (z_F -217) on the bed, build Z = z_F + 217". The print list now carries every builder's text (te_backcap skirt foot down, te_spider_out SO-1 support text, te_sun_shaft nose down). |
| S6 | assembly_order.md section "Overnight park rule": drill parked on a wood block overnight and whenever the jig stands, PLA creep (12.6.6a A). |
| S5 | Lowering row TA-15 states the drop clearance from params: te_flange.joint bear_r 125.5 + k 3.3 = r 128.8 in bore r 130, 1.2 mm radial (DERIVED). |
| S7 | 12 renders `git mv` to output/topend/renders/superseded/ (the S7 list). Index reads output/topend/renders/*.png plus 12.6.6a/*.png: 52 rows (MEASURED). Cache-part match takes the longest id first. |
| D1 | print_list.md: "Printed parts" (top end), "Top tie ring" (rows built from every parts_cache/step8 record whose module is build_parts/pd_top_ring.py, read at run time; envelope and bed face from record print_placement; mass = mean instance volume x te_mass.density), "Total" (single TOTAL row). print_time.json gains topend_h, top_ring_h; total_h is their sum; top ring parts carry group "top_ring". Rerun after the top ring rebuild picks up the new records with no code change. |
| housing screw | M6 length read from te_psru.housing_screw.length (16, merge 11). |
| hours cap text | Reads RC.HOURS_CAP (300): Sean's 298.3 h under it; top-end hours outside its scope. |
| basement | print set-up jobs count top end and top ring instances. |

pd_top_ring.py and output/step8/top_ring_* untouched.

## 2. Real run

`python release/topend/gen_topend_release.py` (log `research/quinn/cr_scratch/step12.6.7_release/logs/gen_run.log`):
GEN_TOPEND_OK release/topend records 29 of 29, top end 118.10 h, top ring 39.72 h, total 157.82 h (MEASURED, DERIVED by the script rule; rerun after the top ring rebuild, first run 39.54 h / 157.64 h).

| Table | Rows (MEASURED) |
|---|---|
| bom.md | built 18, bought 9, proxies 2, fasteners and pins 14, stock 4; to buy 12 lines, on hand 17 |
| print_list.md | printed parts 14, top tie ring 2 (6 pieces, 39.72 h after the rebuild), total 1 |
| cut_list.md | 4 (stub shaft, rod, PTFE discs, retainer discs) |
| drilling_templates.md | ring holes 4, hand-drilled 5 |
| assembly_order.md | 19 steps |
| basement_hours.md | rates 6, operations 31; 1274 min (21.2 h) |
| renders.md | 52 (80 after W2-5) |

Top end 118.10 h against the dry run 123.51 h: drill flange 26.87 to 17.46 h (2.068 to 1.341 kg), back cap 23.71 to 27.71 h (2.204 kg one piece) (MEASURED from both print lists). Combined with Sean's jig 298.3 h: 456.1 h on the one printer (DERIVED, rerun values). Hours basis "ratio" on every row: neither results/probes/topend.json nor the step8 top ring records carry area_mm2, so Sean's extruded/solid ratio 0.311 applies (DERIVED).

## 3. Tests (silent, logs in step12.6.7_release/logs/)

- `-m s7`: 16 passed, 1 failed: TE-L8 MISSING step12.6.7_designer_wave2.md (waits for sub-step 6). TE-L1 to TE-L7 green, all ctrl_ green.
- `-m s6a`: 18 passed (TE-6A1 reads the real print_list).
- `-m s2`: 16 passed.

## 4. Render fixes (freecad.exe GUI saveImage, no geometry edits)

Script `research/quinn/cr_scratch/step12.6.7_release/render_seamless.py`; log `research/quinn/cr_scratch/step12.6.7_release/logs/render_seamless_log_r1.txt` (run 1), `render_seamless_log.txt` (run 2).

| Run | PID | Start | Expected | Result |
|---|---|---|---|---|
| 1: three parts, four views each, plus washer view | 30648 | 20:33:22 | under 5 min | 27.9 s, SEAMLESS_RENDER_OK x 4, SEAMLESS_RENDER_DONE |
| 2: washer view only, washer recoloured red for contrast (SEAMLESS_ONLY) | 2948 | 20:34:45 | under 1 min | 4.1 s, SEAMLESS_RENDER_OK te_ptfe_washer_on_backcap |

(a) Seam: each view draws a Part::Feature copy of the Body with LineColorArray, edges owned by one face (closed-surface seams) painted in the face colour. Painted seam edges (MEASURED): te_drill_flange 34 of 3018 (section 12), te_spider_out 27 of 420 (section 6), te_psru_housing 10 of 11073 (section 0). Rewritten: `output/topend/renders/12.6.6a/{te_drill_flange,te_spider_out,te_psru_housing}_{iso,under,section,section_iso}.png`. Looked at with the Read tool: the white radial line is gone from the flange and spider iso views; the housing iso shows no white line. The 12 white ellipses on the old flange lid view are also gone: they were the same artifact on the filled PCD 221 holes (layout B2: "the old PCD 221 holes are filled"), not holes.
(b) `te_ptfe_washer_on_backcap.png`: back cap, output spider and bottom washer each cut to the half y >= 0 after a 22.5 deg turn. In 12.6.6a the y = 0 cut ran through the theta 0 screw rows and the back cap half came back empty. Volumes (MEASURED): back cap half 888,791.3 of 1,777,617.0 mm3, spider half 197,156.8, washer half 5,978.5. Looked at: back cap section (wall, floor, skirt, M6 holes) shown, spider on the floor, red washer between the spider rim and the floor. The file name now matches the picture.

## 5. Files

Changed: release/topend/gen_topend_release.py; release/topend/{bom,cut_list,print_list,drilling_templates,basement_hours,assembly_order,renders}.md (new); results/topend/print_time.json (new); 13 PNGs in output/topend/renders/12.6.6a/; 12 PNGs moved to output/topend/renders/superseded/ (git mv, staged as renames); research/quinn/cr_scratch/step12.6.7_release/ (render script, logs). Not committed.

## 6. Open

- Rerun the generator after the build Engineer's top ring rebuild lands (seconds); then s7, s6a.
- PTFE 1.0 sheet for the sun upper and tie washers: thickness on hand not on file (te_ptfe_washer record, te_sun.thrust_washer_upper). The stock row says so; it is not gated.

## 7. Wave 2 must-fix W2-1 to W2-6 (step12.6.7_designer_wave2.md section 3)

All in gen_topend_release.py; tables regenerated, no hand edits.

| Item | Change |
|---|---|
| W2-1 | Fastener rows also register under `fast:<params key>`; each step names the keys it uses. Bom rows now (MEASURED): TA-01 TB-11, 32; TA-04 TB-16, 20, 23, 14, 17, 18, 36, 37, 41, 42, 46; TA-05 TB-16, 34; TA-06 TB-12, 33; TA-07 TB-15, 22, 19, 23, 13, 25, 38; TA-10 TB-01, 31; TA-12 TB-10, 29, 30, 35; TA-19 TB-28, 37, 39, 40. Matches the Designer's table row for row. |
| W2-2 | Support column on every print row (both tables): "support ..." clause of the record orientation where present (te_spider_out SO-1), else SUPPORT text: te_psru_housing none plus the 100 % fan note on z_F -71.0 (r 97 to 103), -88.3, -56.2 (HS-2); te_support_box none, 45 deg print roofs on the bores and pilots (te_box.roof_form); te_backcap, te_drill_flange, te_iris_bevel none with reason; top ring none (TR-3); every other row none. |
| W2-3 | TD-08 and TO-10 name Quinn's drill guide, repo-root `DRILL GUIDE.step`: bore D153.0 over the outer barrel, stop face on the tube end, 12 x D4.2 at 30 deg on the row 69.93 below the tube end. Dimensions from step12.6.6a_engineer_layout.md C1 (MEASURED from the STEP in 12.6.6a); the STEP was not reopened, moved or edited. Row 69.93 agrees with TD-08's z_F -207.93 from te_backcap.c1. |
| W2-4 | TA-06: housing turned on the way down (planets roll through the mesh) until its 6 threads face the 6 cup-wall counterbores, then seated. TA-10: flange turned until the 12 skirt spot faces line up with the 12 cup-wall threads. |
| W2-5 | renders.md adds output/step8/renders/top_ring_*.png: 28 rows (12 tower, 12 bridge, 4 on_towers as assembly); 80 rows total (MEASURED). |
| W2-6 | Mass column "Solid-model mass kg each (DERIVED; printed mass follows slicer infill)"; header: volume and bbox MEASURED, mass DERIVED, weigh against the slicer estimate. |

Rerun: GEN_TOPEND_OK records 29 of 29, top end 118.10 h, top ring 39.72 h, total 157.82 h (log `step12.6.7_release/logs/gen_run_w2.log`). `pytest tests/test_topend.py -m "s7 or s6a or s2"`: 50 passed, 1 failed, TE-L8 "no Designer Wave 2 PASS" (waits for the re-look) (log `pytest_w2.log`). params.yaml not touched.
