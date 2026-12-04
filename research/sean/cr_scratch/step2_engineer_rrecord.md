# Step 2 ORCH-R record restatement (The Engineer, spawn r7, 2026-12-04)

Target: research/sean/cr_scratch/step2_lift_decision.md, section 2 restated against S1 r15, S2 r15, S3 r13, S4 r7, S6 r6 (all `accepted` true, `superseded_by` null, accepted_note "Design Note 49 (d), STOP M2-R 2026-12-04", MEASURED); the ORCH-R line added under the headings of sections 1, 3 and 4. Values read from the JSON with step2_check.py's own resolver (`_field_value`, anchors as filed); script `D:\Unleashed Robotics\_scratch\cutjig\open2\r7\work\recite.py`; pre-change copy `D:\Unleashed Robotics\_scratch\cutjig\open2\r7\work\step2_lift_decision.pre_orchr.md`.

## Corrections to the brief

1. N5 ruled at 2037.73 N (Design Note 47 addendum 4 (n), DERIVED) against 2037.72 N on S3 r13 `wob_max` and S4 r7 `kept_axial` (MEASURED). 0.01 N rounding; the record prints the MEASURED value.
2. Quinn-side residual stiffness ruled "228.9 N/um or more" (Design Note 47 addendum 4 (m), DERIVED) against "rest of chain needs 229.13 N/um" in the S6 r6 S6-12 reason and `s6_hanger_stiffness` (MEASURED). Not cited in section 2; batch 6 should carry the record's 229.13.
3. The record preamble (line 3) still reads "Accepted state: S1 r14, S2 r14, S3 r12, S4 r6, S6 r5". Outside this pass's edit scope (sections 1 to 4 only); no X2 check reads it. Orchestrator call.
4. `s1_mass_report_r15.json` carries no `accepted` field (none of the mass reports do); X2-5 certifies it through `s1_checks_r15.json`.
5. A per-run root `cutjig_run_xcb7y_8d` (check_sketch.py controls fixtures S1-*, K4UNPL-*, PLC-B2, created 02:54:35, before this spawn's first run) is live in the shared tmp. Not started here; not touched.

## 1 Moved values

Every row below: old record to new record per the map s1_mass_report_r14 to r15, s1_checks_r14 to r15, s2_checks_r14 to r15, s3_checks_r12 to r13, s4_checks_r6 to r7, s6_checks_r5 to r6. All values MEASURED.

| Row (Quantity) | Old | New | Record | Field |
|---|---|---|---|---|
| S3-2 least buckling margin | 6.245 | 5.826 | s3_checks_r13.json | checks[S3-2].measured |
| Per-screw margins, floating (static, capture lift, retract with bind, static lateral, stall up) | 13.62, 11.88, 9.53, 6.24, 10.34 | 11.77, 10.45, 8.59, 5.83, 7.76 | s3_checks_r13.json | pcr_margin:per screw static |
| Nut mass (overlay) | 0.05 kg | 0.14 kg | s3_checks_r13.json | keys_read.jackscrew.nut_mass.value |
| Lift torque per screw, mu 0.15 | 0.342, 0.392 N m | 0.395, 0.445 N m | s3_checks_r13.json | lift_torque:mu 0.15: static |
| Lift torque per screw, mu 0.20 | 0.420, 0.481 N m | 0.486, 0.547 N m | s3_checks_r13.json | lift_torque:mu 0.2: static |
| Required pull-out | 0.481 N m, 80.2 percent | 0.547 N m, 91.1 percent | s3_checks_r13.json | lift_pullout:required pull-out |
| Empty-ring rapid | 0.342 N m 57 percent; 0.420 N m 70 percent | 0.395 N m 66 percent; 0.486 N m 81 percent | s3_checks_r13.json | lift_pullout:empty-ring rapid |
| Stall-down force 3 F_stall + W | 1928.02 / 1699.68 N | 2037.72 / 1809.39 N | s3_checks_r13.json | wob_max:mu 0.15: |
| Kept-part load, stall-down fault (S3) | 1928.02 / 1699.68 N | 2037.72 / 1809.39 N | s3_checks_r13.json | kept_axial:mu 0.15: |
| Per-screw share, static | 233.23 N | 269.80 N | s3_checks_r13.json | screw_share:static |
| Per-screw share, static lateral | 508.52 N | 545.09 N | s3_checks_r13.json | screw_share:static_lateral |
| Descent pad count (drawn) | 1 | 3 | s6_checks_r6.json | keys_read.frame_upper.stop_pad_count.value |
| W | 71.325 kg, 699.70 N, 233.23 N per screw | 82.508 kg, 809.41 N, 269.80 N per screw | s6_checks_r6.json | s6_W:W |
| Race and iris mesh, stall-down fault | 1583.10 N (527.70); 1354.76 N (451.59) | 1692.80 N (564.27); 1464.47 N (488.16) | s6_checks_r6.json | s6_race_fault:mu 0.15: |
| Ring-side weight in the race load | 36.17 kg | 47.35 kg | s6_checks_r6.json | s6_race_fault:ring-side weight |
| Iris pinion stall-down vertical, axial thrust, mu 0.15 | 527.70 N, 87.95 N | 564.27 N, 94.04 N | s6_checks_r6.json | s6_pinion_forces:iris pinion stall-down mu 0.15 vertical |
| Iris inner and outer bushing, mu 0.15 | 1066.4 N (8.89 MPa), 538.7 N | 1140.3 N (9.50 MPa), 576.0 N | s6_checks_r6.json | s6_pinion_forces:iris pinion stall-down mu 0.15 inner |
| Tip force at the COM, four poses | 364 to 582 N | 417 to 665 N | s1_mass_report_r15.json | *.tip_force_at_com_N |
| Tip force at the frame top, four poses | 221 to 243 N | 249 to 272 N | s1_mass_report_r15.json | *.tip_force_frame_top_N |
| Jig mass at load and at park | 170.77, 155.17 kg | 190.96, 175.36 kg | s1_mass_report_r15.json | load.mass_kg, park.mass_kg |
| W in the mass report | 71.33 kg | 82.51 kg | s1_mass_report_r15.json | load.W_kg |
| Parts above the plate, plan extents | x -310.09 to 310.00, y -310.00 to 333.83 | x -310.09 to 310.09, y -310.00 to 348.33 | s2_checks_r15.json | outline_extents_above_plate:x |
| Carrier annulus bearing, stall-down fault | 12.21 MPa | 12.91 MPa | s4_checks_r7.json | seat_bearing:annulus r 50.00 to 50.50: |
| Kept-part load (S4) | 1928.02 / 1699.68 N | 2037.72 / 1809.39 N | s4_checks_r7.json | kept_axial:3 F_stall + W |

Re-cited with no value change (34 rows): screw nominal and lead, d3, anchor block width, buckling SF, floating and rigid K, L, P_cr, F_bind, holding torque, core mass, top-stop overtravel, loaded lift speed, F_stall, lead angle, both friction-angle rows, L_min, drawn bar, critical speed, tension segment, pad azimuth 176 (label now "pad a"; one `stop_pad_theta` key on both records), S6-8, drill pinion vertical, drill pinion bushings, coaxiality basis (a), NEMA 23 hold, firmware direction, three clearance rows, footprint, `upper.metal_stop` text (1000 N; REWRITE at 4c per R2-16a), lift stroke, base plate thickness, spigot hole.

## 2 Retired rows

Each retired quantity stays in the table, marked "retired at 2.R" with its Design Note, and cites the field that replaces it.

| Old row | Old value | Retired by | Replacing row: value, record, field |
|---|---|---|---|
| Homing current cap | 0.45 N m (s3_checks_r12 keys_read.liftmotor.stall_torque_up) | Design Note 46 addendum (a) (homing at full current) | Lift stall torque up, full current: 0.6 N m, s3_checks_r13.json, keys_read.liftmotor.stall_torque_up.value |
| Stall-up band at the homing cap | 749.99 to 921.24 N | Design Note 46 addendum (a) | Stall-up band at full current, T 0.6: 999.98 to 1228.32 N, s3_checks_r13.json, wob_max:stall-up band |
| Hanger strut OD (stand-in) | 42.4 mm | Design Note 46 D9 B; Design Note 47 addendum 4 (m) | Hanger strut OD, designed hexapod: 48.3 mm, s3_checks_r13.json, keys_read.hanger.strut_od.value |
| Hanger mass (stand-in) | 17.057 kg | Design Note 47 addendum 4 (m) | Hanger strut mass, designed hexapod: 19.678 kg, s3_checks_r13.json, keys_read.hanger.mass.value |
| Hanger stiffness and mass (stand-in) | struts only 28.72 N/um, Loftsman 13, against 22.5, strut mass 17.057 kg | Design Note 47 addendum 4 (m); gate Design Note 37 A12 | two rows: S6-12 gate 24.95 N/um against 22.5 (s6_checks_r6.json checks[S6-12].measured, .threshold); struts only 33.13 N/um, Loftsman 13, against 22.5 (s6_hanger_stiffness:struts only) |

Added row: hanger end fittings 5.546 kg and top-node cheeks 0.865 kg (s6_checks_r6.json keys_read.hanger.end_fitting_mass.value, keys_read.hanger.top_node_mass.value; Design Note 47 addenda 2 (h), 4 (m)). Section 2: 65 rows (63 before).

## 3 step2_check.py result

step2_check.py SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 (MEASURED; unedited). Logs and JSON in `D:\Unleashed Robotics\_scratch\cutjig\open2\r7\work\` (x2_pre.*, x2.*).

| Check | Pre-change record | Restated record |
|---|---|---|
| X2-1 | pass (margins from S3 r13: 11.77, 10.45, 8.59, 5.83, 7.76 against SF 3) | pass |
| X2-2 | pass | pass |
| X2-3 | deferred (S5 branch, 1.6 close) | deferred (S5 branch, 1.6 close) |
| X2-4 | pass | pass |
| X2-5 | fail: S1 r14, S2 r14, S3 r12, S4 r6, S6 r5 superseded_by 15, 15, 13, 7, 6 | pass (cited S1 r15, S2 r15, S3 r13, S4 r7, S6 r6; --stale exit 0, 27.3 s) |
| X2-6 | pass (pinned to the r14 / r12 / r6 / r5 files) | pass |

Exit 0 on the restated record, 34.3 s (MEASURED); exit 1 on the pre-change copy, 22.9 s. Shared tmp D:\Unleashed Robotics\_scratch\cutjig\tmp: 2 entries before, 3 after; the third is the other process's live root (Correction 5).

## 4 Gameplan lines to change

none
