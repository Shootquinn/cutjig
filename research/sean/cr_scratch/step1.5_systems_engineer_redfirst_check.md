## Corrections to the brief

None. F2 reads 3.00 and F3 reads 7.00 on the live spec (MEASURED, S6-7 and S6-9 on s6_fixtures.s6_ctx). Dry runs: D:\Unleashed Robotics\_scratch\cutjig\open15\p5s\dry.py to dry6.py, on the live code with spec mutations only, records from fixtures/record_tree.

## 1 Items

| Item | Verdict | Measurement |
|---|---|---|
| F2 roller_c\|roller_carrier_c | FIX 1 | 3.00 apart in section_full (MEASURED). Stud c sits at u -92.20 (DERIVED, stud_r 92.2 at theta 270, plane x = 0), so it lies in the plane. The not_drawn reason "off_plane" holds for studs a, b only. |
| F3 motor17_c\|iris_coupling_c | FIX 2 | 7.00 apart in section (MEASURED) = 1 clearance + motor plate 6 (DERIVED). Neighbour class C is wrong at 7.00. |
| F3 class, NEMA 23 | FIX 3 | drill_coupling_c\|motor23_c has the same geometry: 250.83 to 257.83, 7.00 (DERIVED), with neighbour class C. motor_shaft_c is drawn with `chain: [torque]` and no link of any chain names it (MEASURED). The torque and iris chains jump from the coupling to the stator in one declared link. |
| S6-6 chain | FIX 4 | The stop pair PASSes once F1 (Designer) is applied: 7 links (MEASURED). frame_upper_c\|screw_c stands for four joints and is certified by "S3 record anchor_c\|anchor_bearing_c". In S3 that joint is the cover-underside face, stall-down sense (s3_spec chain c). Stall-up loads the screw shoulder, then the upper inner race, then the block shoulder, and the chain never reads anchor_bearing_c\|screw_c. |
| S6-7 chain | FIX 1, 4, 5 | Force, moment and stabilizer branches close: 24 links with F2 declared (MEASURED). The moment-branch segment has the FIX 4 defect. collet\|core_750, collet\|carrier and carrier\|core_100 have FIX 5. |
| S6-9 chain | FIX 2, 3 | Closed on support_box_c with F3 declared: 16 links (MEASURED). |
| Evaluator, declared-kind links | FIX 5 | Six links have `kind: declared` with a record certifier: torque core_750\|collet, core_100\|carrier, carrier\|collet; lateral collet\|core_750, collet\|carrier, carrier\|core_100. `evaluate_chain` passes them as declared whatever the record says. With every record stale, S6-3 and S6-7 list all six as "declared" and open no issue on them (MEASURED). In S3 r9, core_750\|collet is `state N, basis declared N` (MEASURED), so the record asserts no contact there. In S4 r2, core_100\|carrier and carrier\|collet are measured C (MEASURED). |
| S3-1 re-base against DN37 A4 | PASS (rule), FIX 6 (controls) | Case stall_down, arrow load_stall_down +Z, nut bottom above the anchor line at four poses, and the case-flag lint: all match A4. The lint has four branches and one B (S3-1-B3). The static_lateral clause reads the segment text. It never compares couple and W / 3 (spec tension_per_screw 42.05, DECLARED). |
| S3-3 re-base against DN37 B1 | PASS (rule), FIX 7 | form local_segment, no record read, and an S1, S2, S4 or S6 head is a spec error (S3-3-B18). S6-5 reads "S3 record S3-3 segment". All match B1. `local = c.get("form") == "local_segment"` falls back to the retired cross_record path when `form` is absent. |

## 2 FIXes

Link form for the class "load link through an in-plane part not drawn": draw the part as a row. A declared link is kept for parts outside the figure's scope: other developer, off plane, no joint on file, or rotor to stator inside a motor. Each motor is a stator row, a shaft row and one declared rotor-to-stator link.

1. **F2, drawn row (Designer adds).**
   - Row `roller_stud_c`: an unsectioned cylinder with axis Z in section_full at stud_r, theta `stabilizer.roller_angle[2]`, half_width `stabilizer.stud_d / 2`. It runs from z `tip + stabilizer.position_above_tip - stabilizer.roller_width / 2` to `tip + stabilizer.position_above_tip + stabilizer.ring_thickness / 2 + stabilizer.carrier_thickness + stabilizer.stud_nut_height`.
   - New keys: `stabilizer.stud_d` 12 (M12, ASSUMED) and `stabilizer.stud_nut_height` (dry run 8, ASSUMED; the Designer sources the KRE32 stud and nut).
   - Neighbours: roller_c N (stud in the bore); roller_carrier_c N (through the carrier).
   - Chain lateral: replace roller_c\|roller_carrier_c with roller_c\|roller_stud_c (kind journal, "S6 roller_c\|roller_stud_c") and roller_stud_c\|roller_carrier_c (kind fastened, "S6 roller_stud_c\|roller_carrier_c").
   - not_drawn: change to "eccentric studs a, b".
   - Delete the F2 line of s6_fixtures.spec_fixes.
   - Dry run: S6-7 Z pass, 25 links (MEASURED). B (stud not drawn) fires with 2 issues, "not both drawn" (MEASURED).
2. **F3, drawn row (Designer adds).**
   - Row `motor17_shaft_c`: a copy of motor_shaft_c on `pinion.iris_axis_above_ring_top`, OD `pinion.iris_motor_shaft_od` 5, r `pinion.motor_r_in - pinion.iris_motor_shaft_length` to `pinion.motor_r_in`.
   - New key: `pinion.iris_motor_shaft_length` (dry run 24, ASSUMED, NEMA 17 common shaft).
   - Neighbours: motor17_c C; support_box_c N; iris_coupling_c N.
   - Chain iris: replace motor17_c\|iris_coupling_c with motor17_c\|motor17_shaft_c (declared: "NEMA 17 stator to rotor, driving torque") and motor17_shaft_c\|iris_coupling_c (fastened, "S6 motor17_shaft_c\|iris_coupling_c").
   - Neighbour motor17_c\|iris_coupling_c, both rows: C to G, g_min 5, source "7.00 through the 6 mm motor plate".
   - Remove "NEMA 17 shaft" from figure_note and delete the F3 line of spec_fixes.
   - Dry run: S6-9 Z pass, 18 links (MEASURED). B (shaft not drawn) fires, "not both drawn" (MEASURED).
3. **NEMA 23, same form.**
   - Chain torque: replace motor23_c\|drill_coupling_c with motor23_c\|motor_shaft_c (declared, holding cap 0.556 N m, R4) and motor_shaft_c\|drill_coupling_c (fastened, S6).
   - Chain iris: replace drill_coupling_c\|motor23_c with drill_coupling_c\|motor_shaft_c (S6) and motor_shaft_c\|motor23_c (declared, H11).
   - Neighbour drill_coupling_c\|motor23_c: C to G, g_min 5.
   - Dry run: S6-3 Z pass, 27 links; S6-9 Z pass, 18 links (MEASURED).
   - B: motor_shaft_c not drawn. It fires on the new form. On the live code it is clean, because no link reads the shaft (red).
4. **Anchor segment split (weight, stall_up, lateral moment).** Replace screw_c\|frame_upper_c in each chain with four record links, each with one certifier:
   - frame_upper_c\|bracket_anchor_c (S3 record bracket_anchor_c\|frame_upper_c);
   - bracket_anchor_c\|anchor_c (S3 record anchor_c\|bracket_anchor_c);
   - anchor_c\|anchor_bearing_c (S3 record anchor_bearing_c\|anchor_c, block shoulder, compression);
   - anchor_bearing_c\|screw_c (S3 record anchor_bearing_c\|screw_c, screw shoulder on the upper inner race, compression).

   The moment branch keeps `branch: moment` on all four. Stall_down keeps the S3-3 segment certifier, which reads the stall-down faces.
   - Dry run: S6-4 pass, 40 links; S6-6 pass, 10 links; S6-7 pass, 28 links; chain lint 0 (MEASURED). All four pairs are present in S3 r9 K7 (MEASURED).
   - B (the screw-shoulder pair missing from the record): fires in S6-4, S6-6 and S6-7 (MEASURED). On the live code it is clean, because the pair is never read (red).
5. **Declared kind with a record certifier.**
   - Lint in checks_s6.chain_spec_issues: `kind: declared` together with any S1 to S6 certifier is a spec error.
   - core_750\|collet (torque, lateral): certifier becomes "declared: collet radial grip on core_750 (S3 K7 declared N, no measured contact)".
   - core_100\|carrier and carrier\|collet (torque, lateral): kind becomes face_record, so the S4 record gates them. This is the same S4 certification as DN37 A5 inside S6-5.
   - Dry run on fresh records: S6-3, -4, -5, -6, -7 and -9 all pass (MEASURED). With stale records, S6-3 opens core_100\|carrier and carrier\|collet, and S6-7 opens collet\|carrier and carrier\|core_100 (MEASURED).
   - B (S4 record without those two K7 entries): fires on the new form and is clean on the live code (red).
6. **S3-1 case-flag lint.**
   - One B per remaining branch: s3_1 without a tension segment; both flags without a compression and a tension segment; a tension segment without s3_1.
   - The static_lateral clause reads `loads()["tension_per_screw"] > 0`, not the segment text.
   - B: `load_cases.lateral.couple_per_screw` below W / 3 with both flags set. It fires on the new form and is clean on the live code (red).
7. **S3-3 form.** An absent `form` or `form: cross_record` is a spec error, and the record branch of s3_3 is deleted.
   - B: form key deleted. It fires on the new form. On the live code it is clean (red), because it runs cross_record.
   - The s3_3 docstring still says "cut case". Rewrite it to stall_down.

NOTE: the row `chain` field is read by no lint. 37 rows carry a chain that no link names, and 24 rows sit on links of chains their field omits (MEASURED). Most are a and b rows under SYM. Report only.

## 3 Signatures

- F2 link form (FIX 1), F3 link form (FIX 2, 3): SIGNED as drawn rows, dry-run green and red as listed. A declared form is NOT SIGNED: both parts are in the plane.
- S6-6, S6-7, S6-9 chains as written: NOT SIGNED. They sign on FIX 1 to 5 and F1 (Designer) applied as dry-run here, with one re-check.
- S3-1 (DN37 A4): rule SIGNED; controls NOT SIGNED until FIX 6.
- S3-3 (DN37 B1): rule SIGNED; NOT SIGNED as coded until FIX 7.

## Gameplan lines to change

1. Detail 1.5, insertion after the note line that begins "Check rows S6-1 to S6-5 above are the pre-12.1 set" (line 376 as read today). Apply after research/sean/cr_scratch/step1.5_engineer_redfirst.md item 1.
Insert after:
```
Check rows S6-1 to S6-5 above are the pre-12.1 set and are rewritten at 1.5 (b) per STOP S6-A item 5
```
New:
```
1.5 (c) Systems Engineer check (research/sean/cr_scratch/step1.5_systems_engineer_redfirst_check.md): a load link through an in-plane part not drawn is drawn as a row (roller_stud_c, motor17_shaft_c; motor_shaft_c joins the torque and iris chains), each motor a stator row, a shaft row and one declared rotor-to-stator link; the anchor segment is four S3 record links in weight, stall_up and lateral (compression faces); a declared-kind link carries no record certifier (lint); S3-1 case-flag lint one B per branch, static_lateral on loads tension_per_screw; S3-3 fails on a missing form.
```
