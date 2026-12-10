# Step 12.6.0 Systems Engineer review (The Systems Engineer, 2026-12-10)

SIGN WITH EDITS

Sources: plan = `step12.6.0_engineer_plan.md`; tests = `step12.6.0_software_engineer_tests.md`; Sean bboxes from `parts_cache/step8/*.json` (start pose, MEASURED); Sean sweep `results/probes/step8_sweep.json`.

1. **FIX. Ring hole pattern (plan A line 47, E items 2 and 3; TE-H1, TE-H3).** The 12.6.2 commit fixes new hole values and sends them to Sean before the box is built (12.6.4) or swept (12.6.6). A later move costs a second drill_ring rebuild. The existing pattern [[238, ±25], [252, ±25]], Ø6.6, sits inside the 80-wide lobe (11.7 to the lobe edge) and the box span r 178.83 to 257.83. Sean's preflight slice holds key values only (`step8pd.py` line 41), so a status or source edit leaves his FCStd valid. Line 47 replacement: "The box base flange is drawn to the existing `ring.support_box_holes` and `_hole_d`. 12.6.2 sets their status to DERIVED and their source to the te_box keys. Values change only if the box rating fails, and then once, after 12.6.6." E items 2 and 3: "R34 to R45 stand as drawn; no drill_ring rebuild unless 12.6.6 moves them." TE-H3 turns green at 12.6.4. Owner: Quinn.

2. **FIX. NEMA 23 keep-out against Sean's bridge arcs (line 47).** tie_seg_2, 5 and 8 clear the 12.4 NEMA 23 back (r 257.83 + 76 = 333.83) by 24.5 at dz -210 (sweep json), so the bridge span is at r 358.3 (DERIVED). The plan's envelope reaches 257.83 + 76 + 35 = 368.83 and overlaps the span by 10.5 between start and capture_end. Replacement: "12.6.2 reads the bridge span radius at 90 / 210 / 330 from the tie_segment FCStd and sets `te_box.n23_rear_keepout` ≤ span − 10 − motor back radius (14.5 today). If the cable bend needs more, the D5 note asks Sean to move `frame_upper.tie_bridge` out by the difference." NEMA 17: 340.83, 17.5 clear. Owner: Quinn; Sean if the bridge moves.

3. **FIX. Clearance floor (line 59; TE-K2, TE-K3).** The top-end sweep fails only on overlap. Sean's sweep fails moving-against-fixed pairs under G_MIN 10 with named exceptions (`probe_step8_sweep.py`); handoff H4 sets least clearance 10.00. Replacement: "Top end against fixed Sean solids: least gap ≥ G_MIN, imported, exceptions in its form. Against Sean solids that move with the ring: least gap ≥ `te_join.min_gap_moving`, set in 12.6.2 with its basis." First case: back cap r 118 runs 7.0 inside the link_socket_*_top inner faces (r 125, z_F -133 to -88) over z_F -128.5 to -88. Owner: Quinn.

4. **FIX. Rotating parts (line 59).** Flange, bevels, iris flange, back cap and PSRU rings turn; a sweep at one drill angle misses bolt heads, pins and teeth. Add: "Parts with `rotates: true` enter the Sean sweep as their revolved envelope about z_F; TE-K1 counts them." Owner: Quinn.

5. **FIX. hood_23c and the mesh guard (part list; D).** tie_seg_2 is drawn 10.0 outboard of Quinn's 12.4 `hood_23c` (tie_segment.json). The part list has no hood. The 12.3 placeholder "mesh pinch points unguarded, no interlock; Owner: Quinn" has no row. Add to 12.6.2: "hood_23c dropped; bridge 2 sets from te_motor_envelope (D5 line)." Add to D: "Pinch points: operating rule in `release/topend/assembly_order.md`." Owner: Quinn.

6. **FIX. Params tests against Sean's concurrent edits (TE-P3, TE-P4).** Sean's 8.75 commits change params (9d77c89); TE-P4 fires on them. TE-P3 fails when Sean appends a section. Replacements: "TE-P4: over `quinn:` commits since BASE_SHA, the only non-te_ lines changed are the two `ring.support_box_*` keys." "TE-P3: te_ sections are one contiguous block." Owner: Quinn (Software Engineer).

7. **FIX. Note to Sean (E).** Add: "(9) `probe_step8_sweep.py` moves Quinn's 12.4 solids (hood_23c, motor23_x, motor17_x, `jig3d_start.step`); from 12.6.6 use `output/topend/topend_assembly.step`. (10) Re-roll W (F18) from the `mass_kg` in each `parts_cache/topend/<part>.json`. (11) Retire DN 60 (d) D2 in your rulings." TE-B3 adds `mass_kg`. Owner: Quinn writes; Sean acts.

8. **FIX. Stop sleeve proxy (line 59 "stop sleeve envelope 11.68"; TE-K5).** DN 63 (p) leaves the stop sleeve a layout envelope only; the ring group rests on wood blocks. The top-stop limit is ring to boss 11.0 (`top_guide.stop_face_z`), swept through top_guide. Delete the input and `te_stop_sleeve_env`. Owner: Quinn.

9. **NOTE. Join (line 59).** State "x_jig = x_F, y_jig = y_F; pure translation; lobes 90 / 210 / 330 in both frames." Check: drill_ring z min 1744.4 + 88 = 1832.4 against Sean's N5 1832.41. Pose dz from Sean's ledger, park_dz 5.16 included (TE-A3 has it; line 59 does not). clash.json records FCStd or STEP per Sean part; 12 of 34 lack an FCStd. Owner: Quinn.

10. **NOTE. Release format (line 61; TE-L1).** Sean keys part ids in "Cache part" and keeps operations in `basement_hours.md`. Use those names plus the Id column. Owner: Quinn.

11. **NOTE. Assembly order onto the ring (line 61).** Boxes, drill pinions and shafts; drill, race and iris bevel lowered as one (cap Ø236 through bore Ø260); iris pinions and shafts inserted radially (toe r 137.72 sits over the bevel stack); rod and iris flange; couplings and motors. The box keeps a radial shaft path with motors off. Owner: Quinn.

12. **NOTE. Planet pins (line 36).** Ground dowel pins remove 8 outside lathe items (F23); 12.6.2 checks the fits. Owner: Quinn.

Coverage: Q3 to Q9 and items 1 to 6 mapped; findings 5 and 7 add the pinch-guard placeholder and F18.

Word count: 863
