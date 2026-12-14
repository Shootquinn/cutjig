# Step 12.7 lane 12: jig text closure (Engineer, 2026-12-13)

Work list: research/quinn/cr_scratch/step12.7_lane11_closure_audit.md, jig buckets A, C, D, E. No FreeCAD, no commits.

## Counts

| | Before | After |
|---|---|---|
| params.yaml leaves | 1177 | 942 |
| ASSUMED, jig | 396 | 11 |
| ASSUMED, te_ | 37 | 36 (lane 10's change; no te_ key edited here) |

The 11 jig ASSUMED left: 10 MEASURE items (step12.7_measure_sheet.md) plus `drill.kerf_standoff`. tests/test_thread_clamp.py F4 asserts that key's status is ASSUMED (applicability to the new 6 in drill); it stays ASSUMED until that test is updated.

## Freshness

Stored params slices (Body ParamsSlice in each FCStd, compared by common._slice_now and TE-B11) hold values only: `common.get` returns `leaf["value"]`. Status and source edits leave every record fresh. A deleted key reads "<absent>" and goes stale, so every key named in a stored slice was kept. Slice keys came from the Document.xml of all parts_cache/step8 and parts_cache/topend FCStd files (472 keys).

## params.yaml

- A (5 + 1): `guide.block_bolt_hole`, `guide.rail_bolt_pitch`, `guide.carriage_length`, `jackscrew.thread_half_angle`, `ring.bracket_bolt_hole` DECLARED with catalogue sources; `jackscrew.lead` 3 to 8 (RZ028 Tr10x8). The only reader is dead code (step8_ratings.py) and the key is in no slice.
- C: `link.socket_bore` DERIVED (ASTM D1785 26.67 + 0.30); `ring.mass` 2.97 to 3.899 DERIVED (drill_ring record volume x 2.70). No geometry reads either one.
- D: 154 grouped keys DECLARED, with source "Design decision, as built and fitted (Step 6 to 12.7; 12.7 closure 2026-12-13). Basis: <old source>". `stop.margin` DECLARED. `loads.axial_design` set to 0, DECLARED VOID (no WOB); the key stays because common.py REQUIRED_KEYS lists it. `bottom_bracket.washer_plate` DECLARED and left where it is (pd_cage_bracket.py reads it and the cage_bracket slice names it).
- D, live readers lane 11 missed (15): `access.*` (test_topend), `caddy.socket_clear/depth` (collet_family), `collet.web_strain_allow/chamfer_floor/file_name_pattern`, `fit.min_contact_patch/c_r_min/g_a_min`, `seat.min_contact_area`, `thread.min_engage_pitches`, `printed.envelope_max` (release_check P-04), `saddle.arc_gap` (saddle.arc_r expr). These are DECLARED design values, not deleted.
- B (10): status stays ASSUMED and the source starts "MEASURE: <what> (step12.7_measure_sheet.md, Mn)". The MEASURE text goes in the source because validate_params accepts only DECLARED/ASSUMED/VERIFIED/DERIVED as a status. Keys: `drill.tube_od`, `drill.tube_id`, `washer.thickness`, `tnut.body/hole/chamfer`, `guide.rail_bolt_end`, `jig2.drive.motor_bracket`, `jig2.vwheel.profile`, `jig2.vwheel.ecc_spacer`.
- E deleted: 235 leaves with no live reader, no stored slice and no surviving expr dependent. They cover rest 24, printed 19 + printed_pla 6, tray 19, tower 15, bracket 11, loadcell 10, plug 10, hardware 10, top_bracket 9, descent 9, base 8, saddle 7, guide 7, bottom_bracket 7, caddy 7, stop 6, top_guide 5, jackscrew 5, and smaller groups. Empty sections were removed (plug, gauge, bracket, top_guide, rating). Live readers = modules reached from records and the assemble/release scripts, collected tests and the probe modules they import. Orphan probes (probe_step6_parts, probe_step8_parts, probe_top_tie and others) count as dead.
- E kept, tagged (35): a live builder, ICD_FIELDS, release_rows_lib or a stored slice still reads these keys. A move to a superseded block would break those dotted-path reads, so they stay in place: DECLARED, source "SUPERSEDED (12.7 closure): <why>. Kept in place only because <reader> reads it; delete with that reader." Keys: base.key_pocket_xy/pin_pocket_xy/key_pocket_size/pocket_depth, base.t_foot_bolts/t_foot_saddle/t_foot_bolt_rows, column.spacing, foot.m6_hole, hardware.tnuts_per_bracket, hoist.anchor_member, link.ring_hole_drill, loadcell.cell_shift/hole_near, descent.cleat_bolt_s, rest.* (5, ICD), strap.* (2), tower.skirt_bolts, upper.manual_raise/raise_fuse, jackscrew.pitch_radius/nut_flange_od/nut_flange_thickness/nut_length/nut_body_od, ring.nut_screw_pcd/nut_screw_tap_drill, stabilizer.carrier_boss/ring_od/stud_d.
- E text: `upper.park_lock` (Tr10x8 back-drives, power loss onto the rail stops), `base.t_joint` (Quinn's printed bracket), `base.plywood_bolt` (lip and T-nut point to M3), `jig2.frame.rail_hole_pitch` and `rail_low_holes` (E rule), `jig2.drive.lift_stack_z` (uxcell L25 x D19 inside the D20 x 25 envelope), `jig2.drive.support_block` (z 420 row M6 x 25), `w.moving_mass` 44.476 to 44.472 (brass 8.50 and POM Delrin sources). Lane 11 gave -0.026 kg; 3 nuts x 4587 mm3 x 0.30e-6 = -0.004 kg.
- `liftload.f_stall_up` (DERIVED, Tr14x3) stays: the expressions in stop.rated_load and link.fault_load reference it.

## Records (parts_cache/step8)

liftmotor make and coupling feature (uxcell 5-to-10 L25 x D19); motor_bracket make "bought: Anndason", feature 0 points to M12, z 420 M6 x 25; screw_support feature z 420 M6 x 25; cage_block make "on hand: HIWIN HGH15CA"; vwheel make "on hand: CR-10 S5 kit", `purchase` removed. Text fields only; no geometry change.

## Release (release/gen_release.py, regenerated)

- Rail cut (cut_list.md, assembly_order.md cut table and frame step 1): "cut at E+20, E+220, E+260, E+460, E+500, E+700 measured from the end with the smaller end distance E (first hole centre to the bar end; measure sheet M2; E = 20 gives 40, 240, 280, 480, 520, 720)".
- Fasteners: screw supports z 420 M6 x 25 (C2); bracket M6 x 16 DERIVED (C1); link sockets M5 x 25 at the stabilizer ring and M5 x 16 at the drill ring (C3); M5 nylock DECLARED (D-J1); minutes labelled planning estimates (D-J2).
- Bought table (E-J12 to E-J14): 6000-2RS, Anndason, uxcell 12 x 16 x 15 (drill side, 6) and SpinCo (cut 11.8) move to "bought". Iris 8 x 10 x 12 bushings, 5-to-8 couplers and 8 mm rod are on hand. To buy: uxcell 5-to-10 4-pack, uxcell 12-to-6 x 3 (hold until M1), 12 mm x 300 rod 2-pack, the two plates (Quinn to size). bom_purchased.md has a new "Bought" section.
- release/release_check.py BUYS changed to the final cart: "5 to 10", "12 to 6", "chrome rod 12", "plate 20", "plate 12".
- report_assumptions.md (E-J17) is now written by gen_release.assumptions_md(): jig counts, the open MEASURE list, every jig leaf.
- ASSEMBLY.md (E-J16): new "Jig 12.7" section (parts, interfaces, load path, interface values). The core stand Poses, Parts, Relations and Feature pairs tables sit below it, unchanged, because tests/probes/gates.parse_assembly reads them (45 relations, 6 feature pairs parse). Load path and ICD text no longer describe the descent path, manual raise or strap.

## Results

- `python release/release_check.py`: 0 failures in 0 of 7 families.
- `pytest tests/test_release_check.py tests/test_release_plan.py tests/test_step8_assembly_fcstd.py`: 725 passed.
- Full suite: 625 failed / 1790 passed after, against 624 / 1791 before. The one new failure was test_thread_clamp F4 (kerf_standoff status); reverted. test_thread_clamp is back to its baseline 4 failures. The rest predate this lane (test_step8_fcstd_parity 537, test_exports 30, test_collet_family 20, test_topend 7, and others).

## Needs a rebuild (FreeCAD, after lane 10)

- R-1 step8 fastener heads (build_parts/step8_heads.py): M6 x 25 heads at z 420, DIN 705 collars and DIN 988 shims (D-J5), drop the cleat/pad/post/EBFM heads (E-J18).
- R-2 pd_motor_bracket after M12. R-3 pd_vwheel, R-8 te_barrel_collar, R-9 te_barrels, R-10 PTFE washers: only if M4, M5 or M6 differ from the model.
- No params value this lane changed is read by part geometry or held in a slice.

## Not done here (outside this lane's files)

- Builders: E-J19 (stand_saddle.py and link.py exports of pre-12.7 records). Dead builders (tower.py, tray.py, plug.py, rest.py, gauge.py, foot.py, frame.py, bracket.py, tie_ring.py, lift_stack.py) stay in build_parts/. No record reaches them, and they read keys deleted here. step8_build.py, step8_heads.py and stop.py import them, so moving them is a builder-cleanup pass. The 35 SUPERSEDED keys go in that same pass, together with common.py ICD_FIELDS/REQUIRED_KEYS (upper.manual_raise, upper.raise_fuse, strap.*, rest.*, hoist.*, column.spacing).
- E-J15 / E-T7: 82 x 1/2 in G25 steel balls. The gameplan's final BUY line names three cart items and says everything else is bought or on hand, so the balls were not added. Orchestrator ruling.
- D-J3 (HGH15CA grease nipple, 8 above the stop wrap) and D-J4 (2 sharp stand-saddle corners): accepted per lane 11; nothing changes.
- validate_params flags status MEASURED on te_ keys and on `jig2.cage.nut_dims` (MEASURED is outside STATUSES). Left as it is.

## For lane 10 / after lane 10 (te_)

- A: te_box.bushing_id, bushing_od, coupling_d, coupling_l, n17_shaft, n17_mass (0.39 to 0.40), te_fast.n17_screw, te_mass.pla.
- C: te_box.coupling_r, coupling_split, coupling_split_iris, n17_tap_relief_depth, te_fast.n23_screw; C5 (topend bom TB-39/40 motor screws).
- D: te_barrel.tube_stock, te_bevel.backlash/iris_flange_hex_lead_in/iris_flange_edge_chamfer/bed_chamfer, te_box.n23_mass/n23_head_relief, te_mass.density/cf_pc, te_pinion.bore_lead_in, te_psru.backlash/planet_bore_clear, te_sun.journal_clear; D-T1 (kerf, hours labels), D-T2 (placeholder text), D-T3 (te_bctj2 vs barrels neighbour check).
- E: delete te_backcap.wall_min, te_mass.petg, te_backcap.dowel_barrel_* (E-T1); E-T2 sources; records E-T3 to E-T9; gen_topend_release.py E-T10 to E-T24.
- B for the sheet: te_box.n23_shaft/n23_flange_t (M1), coupling_*_iris (M8), bushing_flange_iris (M9), bushing_flange (M11), PTFE washers (M5): lane 10 writes the "MEASURE: ..." source text on its keys.
