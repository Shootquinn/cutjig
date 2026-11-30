## Corrections to the brief

none

## 1 Findings

| Item | Verdict | Measurement |
|---|---|---|
| V1 roller stud (S6) | **CLOSED** | Keys `stabilizer.stud_d` 12, `stud_nut_height` 8, `stud_nut_af` 19 in the overlay (ASSUMED). Row roller_stud_c is unsectioned in section_full with two section_u pieces: shank D12 from tip + 81.5 to the carrier top, nut AF 19 x 8 above it. N to roller_c and roller_carrier_c on both sides. The journal and fastened links are in the lateral chain. The part list names the row, and not_drawn reads "eccentric studs a, b". `spec_fixes` is deleted. S6-7-Z is clean on s6_live; S6-7-B1 to B3, Bj, Bs and B6 fire as planted (MEASURED) |
| V2 barrel_socket_end (S3) | **CLOSED** | drill_tube\|back_cap is G 0 (socket mouth). barrel_socket_end\|back_cap is C, and barrel_socket_end\|drill_tube is one_body. K7-Z18 clean (MEASURED) |
| V3 stop-sleeve top plate (S3) | **CLOSED** | Two plate pieces at top_guide_z - guide_allowance - stop_plate_thickness. K7-B35 fires 1 of 1 (MEASURED) |
| V4 home-switch bracket (S3) | **CLOSED** | `liftsync.switch_bracket_thickness` 3 (ASSUMED). not_drawn is omit: hidden with t = switch_width / 2 + bracket thickness, z to top_guide_z. figure_note reads "(hidden; lever drawn)" |
| V5 pinion\|drill_flange N (S1, S2) | **CLOSED** | Read in s1_spec and s2_spec: N on pinion_a, b (S1) and a, b, c (S2), with the mesh as the source |
| V6 S2 ticks_radial | **CLOSED** | s2_spec l.1184: r_in `pinion.r_toe`, r_out `gear.pitch_diameter / 2`, count `gear.tooth_count` |
| V7 strut stand-in | **CLOSED** | Six strut rows carry stand_in, and the shape text reads "node-to-node centreline in section_full ... projected strip in the inset". `stand_in_issue` is reached from `zero_area_issue` only for kind strut with stand_in and a Line2D; it checks the callout kind, the Axes and leaders_to, and needs 2 points. K5SI-Z clean, B1 fires 1, B2 fires 6 (MEASURED) |
| N1 home switch c body (S3) | **CLOSED** | home_switch_c `body_axes: [inset_plan]`. The not_drawn entry "home switch c body (section)" is omit: hidden, body_of home_switch_c, with r and z on the switch body. `body_axes_issues` lints the premise in K9 (main Axes only, body_of entry present). BODYAX-Z clean. B1 (entry removed) fires 1. B2 (entry stretched over the lever) fires h3 "56 of 546 samples ... not occluded", my figure. B3 (body drawn in the section) fires 1 (MEASURED) |
| s3_jackscrew_section.py body skip | **CLOSED** | l.397: `if sc.body_drawn(row, MAIN): draw_section_row(...)`. `draw_subs` runs for every row, so the lever is drawn in the section. Inset rows draw unconditionally, so the body is drawn in the inset. `body_drawn` returns True when body_axes is absent, so no other row changes. BODYAX-Z covers the result |

NOTE 2 (guide_c on guide_block_od) is outside this scope. It is carried to S6 r1 as listed in fix-pass section 4.

No class repeats. No new findings.

Selection: `--controls --only "S6-7-*,S6-VERD*,K7-Z18,K7-B35,BODYAX-*,K5SI-*" --jobs 8`. 19 controls: Z 5/5, B 14/14, 0 mismatches, 47.3 s wall (MEASURED). Log: D:\Unleashed Robotics\_scratch\cutjig\open15\p5gd\sel.log. Partial: docs/sketches/wip/fixtures/controls_results_partial_20261130T130333Z_20148_00c9ae.json.

## 2 Signatures

- R1 (stand-in strut admission) as landed: **SIGNED** (raiser). `sc.STAND_IN_R1` stays "pending Topologist co-sign" until The Topologist signs.
- body_axes rule and premise (N1; K9 `body_axes_issues`, BODYAX-Z, B1 to B3): **SIGNED.**
- V1 to V6 as applied: **SIGNED.**

## Gameplan lines to change

none. The K5 row text is carried by research/sean/cr_scratch/step1.5_engineer_redfirst_fixes2.md item 3, which supersedes my p5 re-check item 1.
