# Step 1.5 (d) Designer inputs to r2 revision (spawn A, P9i-des)

Sources: step1.5_engineer_revision_r2.md, M1 gate files s6 r1, s1 r11, s2 r12, s3 r10, s4 r3, step1.5_loftsman_crossreview.md FIX 5 and 6, step1.5_topologist_r2_inputs.md (items 2, 4, 5), the r2 wip PNGs. Dry runs on scratch copies of docs/sketches (byte-equal to live at 2026-12-01 11:24, MEASURED by cmp) under D:\Unleashed Robotics\_scratch\cutjig\open15\p9ides\ (tree\ base copy; v_s1b, v_s2k, v_s3d, v_s4e, v_s6i final copies; logs\, out\, png\). Runners: k4only.py (K4 per Axes through sc.CHECKS["K4"]), fullchk.py (check_sketch.py sN --rev 98 with live params.yaml). Patches against the live files: p9ides\patches\s1b.patch, s2k.patch, s3d.patch, s4e.patch, s6i.patch. TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, python -B. No live file written. No control run.

## Corrections to the brief

1. Residual K4 on the scratch copy (MEASURED): S1 22, S2 4, S3 8, S4 17, S6 7, as the r2 records.
2. The amended (q1) of step1.5_topologist_r2_inputs.md item 2 is stated "inside, or within TOL_Z of, the outer boundary"; its dry-run code tests at radius 1e-6. My S2 runs use the amended clause at TOL_Z. Under it, my S2 anchors leave only slot_line_c, which no tolerance admits: the chain line ends on the plate edge x +-322 (icd.footprint_x / 2), so every end lies on or inside the plate fill (item S2 below).
3. The residual table names enclosed targets on all five sketches. No anchor or text alone reaches K4 0 on S1, S2, S4 and S6. Four harness rules are needed (section 1). Each ran as a scratch patch with its own Z and a B by deletion. Code, controls and the premise lints are the Engineer's.
4. LABEL_AT (r2 live, no control) carries 8 of the values below. Its Z and B stay with the Software Engineer (r2 section 5).
5. Process note: one Stop-Process on command lines matching "k4only.py s3" ended PIDs 3400, 7844 and 11040 at about 11:50. Two were this spawn's S3 runs. The owner of the third is not known.

## 1 Rules for enclosed targets (premise, Z, B)

| Rule | Form | Premise (lint) | Z (MEASURED) | B (MEASURED) |
|---|---|---|---|---|
| R1 label_with | spec `label_with: [rows]`. The named rows are the target's own ink for K4 (p) end relief and (q3); a named row that is an uncut outline (no hatch, no fill in the Axes) is crossed with no (q2). The label text names the enclosing part. | every ink sample of the target lies inside the named row's outline or within TOL_Z (the npq_nested test), or both rows have equal `place` after normalisation; the (q2) relief only on an uncut named row | S1 0, S2 0, S4 0 (rows below) | deletion: S1 6 (anchor_b, drill_head at load and park), S2 6 (frame_upper_b, descent_stop unplaceable, (p) 0.00 mm; pre-amendment q1), S4 3 (core_100 x 2, carrier); (q2) relief deleted: S4 2 (core_100 "inside its own part drill_head 62.25 mm") |
| R2 label_poses | spec `label_poses: [poses]` on a fixed row (sub-artist labels included). The label is placed and judged at those poses only. The figure note at the other poses names the poses that carry it. | row `moves: false`; its z_rule reads no pose term | S1 0, S4 0 | deletion: S1 8 (guide_b at load and park: n2 0.20 mm motor_shaft_b, p 0.57 frame_upper_b, q3 in frame_upper_b, q1 motor23_b fill) |
| R3 key mark | a target with no white route carries a one-character mark at a label_at point beside it, with its leader. The figure note carries "<mark>: <label text and key value>", and K4 reads the value there. | mark box white ((i3), (i4)); the note line present with the key value (K4 text check moved to the note) | S6 section 0 (pinion_c mark '1') | label_at deleted: r2 3 (pinion_c unplaceable, n1, q1 back_cap hatch). Note-line B not run (code). |
| R4 block sub-artist | `<sub>: {u: [a, b], z: [c, d], hatch}`: one closed hatched rectangle under gid <row>:<sub>, K5-admitted as a rectangle | the block lies inside its parent's bore at every z (no overlap with the parent's section pieces) | S6 F8 below | admission off: K5 2 ("sub-artist psru has no admission rule", section and section_full, s6g) |

Scope: every view and every Axes. The four r2 premise rules ((q1) underlay as amended, (q3) nested, white-space placer, stub end) stand.

## 2 Residual K4 per sketch: values, dry run, Engineer applies

**S1 (22 to 0; full 19/19, logs\s1b_full.log).**
- drill_tube: label suffix "(keep-out basis)" deleted (the keepout row labels the keep-out); label_anchor_frac 0.45 deleted; `label_at: {x: 93, dz: 328.5, ref: z_min}`. The text "tube OD 152.4" sits in the white column between the keep-out line r 86.2 and screw b (x 170.5).
- anchor_b: text "anchor block in bracket b," (prints "anchor block in bracket b, z_S 1036 (...)"); R1 label_with [bracket_anchor_b]; label_budget 4096.
- drill_head: label_budget 4096 (start, (p) 0.69 mm to keepout).
- guide_b: R2 label_poses [start, capture_end]. Figure note at load and park: "top guide: labelled at start and capture_end (at load and park it stands behind the drive)". The note line is not dry-run.
- ring: as r2 (placed at every pose).

**S2 (4, 8 under amended (q1), to 0; full 18/18 with F3 and F4, logs\s2k_full.log).**
- label_budget 4096 on drill_tube, frame_upper_b, descent_stop, slot_line_c, top_tie_plate (spec field, P6d precedent).
- frame_upper_b and descent_stop: label_anchor centroid deleted. R1 [tie_post_b] and [descent_stop_post] (equal footprints).
- top_tie_plate: label_theta 300 deleted.
- slot_line_c: plan_poly ends at +-(icd.footprint_x / 2 + profile.slot_pitch / 2), i.e. +-337.00 (DERIVED). The chain line runs past the plate edge, as a centre line runs past an outline.
- operator_sector closes under the amendment (Topologist).

**S3 (8 to 0; full 16/16, logs\s3d_full.log).**
- `label_at`: load_comp_c {x: -150, z: 1440}, nut_c {x: -150, z: 1410}; the texts sit right of screw c in the white band z_S 1300 to 1460.
- anchor_c: text "fixed anchor, block" (prints "fixed anchor, block 42"; the bearing pair reads from the drawn balls); `label_at: {x: -183, z: 1015}`, the white band under the anchor block.
- load_tension_c: label null. Its arrows lie inside screw c; no leader reaches them. load_comp_c label carries it: text "screw c per screw:", cases [static "compression static", capture_lift "capture", retract_bind "retract (F_bind {liftload.f_bind})", stall_up "stall up", stall_down "tension stall down (opposed arrows under the nut)"]. The stall-down value prints 409 (fmt .0f of load_comp_c).

**S4 (17 to 0 on K4; full 13/14, K1 fires on the scratch literal only, logs\s4e_full.log).**
- holder: `axes: [detail_d, section]` (label home detail D, where the flange OD face is open).
- core_100: suffix "(dashed, inside the drill head)"; R1 [drill_head, drill_tube_stub].
- carrier: suffix "(cast-on liner in figure 2; top inside the drill head)"; R1 [drill_head, liner] (liner cast on, one body).
- wingnut:wing: R2 label_poses [carrier]; liner figure note "-X wing: see figure 1" (not dry-run).
- First note of each figure on one clause per line (break at "; "). s4_spec section_figures liner note rewritten with clause separators: "figure 2: cast-on liner OD 105 nominal; drawn 106 x 2.50 at K d+1; gripped by the d 105 collet; carrier d 101 inside; the same 100 mm core (Sean STOP S4-A 'Cast-on liner', second figure)". The script writes the break as "\n" (the scratch copy used chr(10), hence K1). This closes the slits (i1), (i2) on the section note.
- line_kerf: item 4.

**S6 (7 to 0; K4 clean in all four Axes with detail T; full 18/24, logs\s6i_full.log).**
- race: `label_at: {x: -201, z: 1190.3}`. The leader enters the 4 mm slot between the iris-bevel rim and the flange to the left ball.
- pinion_c: R3 mark '1', `label_at: {x: 128, z: 1156}`, in the 19.72 channel between the cap OD (u 118) and the toe face, 15 above the axis (clear of the stub shaft). Note line "1: drill pinion 16 T, axis above ring top 44.0" (from pinion.axis_above_ring_top).
- callout_iris, callout_cutter_joint, drill_tube: F3 and F4 (section 3).

## 3 F items

| Item | Value or row | Dry run (MEASURED) |
|---|---|---|
| S6 F3 | callout_cutter_joint: stub_at drill_tube ['drill.tube_od / 2', 'tip + drill.head_length + 6'] (76.20, 320.84 z_S: 6.00 above the head top, 2.50 under the stabilizer underside 323.34); `label_at: {x: 345, z: 292}`; label_side left deleted. Leader 6.1 deg, 4.64 over the head corner (88.9, 314.84), 5.0 under the ring corner (100, 323.34) (DERIVED). callout_iris: stub_at back_cap ['drill.cap_od / 2', 'drill_top + 20'] (118.00, 1064.84), label_side left deleted. | stub end 0 on both (r2: 390.93, 237.75); K4 0 (out\s6c.txt) |
| S6 F4 | drill_tube `axes: [section_full, section]` (label home Axes 2; the barrel in Axes 1 is the 22 mm stub at the crop foot) | K4 0 (s6a, s6c) |
| S6 F5, F6 | Topologist P9i-top item 4 (hidden by depth, (h3) chord) and item 5 (ring far-bore underside edge to the strut node) adopted. Node marker declined: the partner edge shows the landing. | Topologist f56.log |
| S6 F7 | detail T (fourth Axes, section_yz, capture_end): insets entry `detail_t`, extent u -320 to -130, z_S 1845 to 1945; crop `detail_t: {u: [-320, -130], z_A_expr: [jackscrew.top_guide_z - 90, jackscrew.top_guide_z + 10]}`; FIGURE_LAYOUTS s6 `detail_t: (0.70, 0.13, 0.22, 0.16)` (3.47 px/mm; at (0.62, 0.05, 0.24, 0.13) two Axes 2 labels overlap its tick labels, K4 (i2) 5, s6h). Title "detail T: top stop (A10) at screw c, plane x = 0; the nut-housing top meets the sleeve face at park + overtravel". Rows in it: screw_c, frame_upper_c, guide_c, bracket_guide_c, stop_sleeve_c (axes [detail_t, section_full], label home detail T). stop_sleeve_c label {text: 'top stop (A10): nut-housing top stops on the sleeve face at park + overtravel', key: jackscrew.top_stop_overtravel, fmt: .0f}. not_drawn crop entry: part "box tie ring and tie post c above detail T (S1)", z_above jackscrew.top_guide_z + 10 (z_S 1945.50; tie post 1995.50). Script: section loops over every section Axes, hatch legend over every section Axes. Stack (DERIVED): sleeve 1886.34 to 1905.50, housing top at park 1881.34, gap 5.00. | K4 0 in all four Axes; detail T K5 to K9 pass; K8 legend passes with detail T in the legend Axes (s6i). The nut housing is not drawn in detail T; the label states the contact (S6-6 certifies it). |
| S6 F8 | back_cap psru: `u: ['-(drill.cap_shoulder_bore / 2 - 3)', 'drill.cap_shoulder_bore / 2 - 3']` (+-100), `z: ['drill_top + drill.cap_wall + 5', 'tip + drill.rod_top_above_tip - drill.rod_length + drill.hex_engagement']` (1061.84 to 1146.11), hatch steel, R4. Clear of the cup wall r 110 by 10, the shoulder bore r 103 by 3, the plate top by 5; the rod's lower 22.10 inside the block reads as the hex in the sun socket. back_cap label {text: 'back cap D236 x', key: drill.cap_length, fmt: .1f, suffix: '(PSRU double planetary inside, hatched block; Quinn 12.1)'}. rod label_anchor_frac 0.37 (z_S 1154.07, between the block top 1146.11 and the aft-wall underside 1161.34). | K4 0 (s6f); K5 2 until R4 lands; K7 pass |
| S2 F3 | Ring label: not placeable. In plan the ring shows only as fill (r 168 to 200); its edges lie under the drill bevel and the box tie ring. (s2h: 17400 candidates, none passes.) Figure-note line computed in s2_plan: "lobed ring (pale fill between the drill bevel and the box tie ring): base r {ring.r_base}, lobes to r {ring.lobe_r_out} under the support boxes; its outline dashed under the nearer parts". One dashed union outline of ring and ring_lobe_a to _c: the plan form of the one_body outline (draw_cut_outlines), not dry-run, Engineer code with Z and B. | note line: K3, K4 pass (s2k) |
| S2 F4 | rows hanger_90_30, hanger_90_150 in s2_spec: kind strut, projection rectangle, keys, z_rule and plan_poly as s6_spec (X1 shared), label null, moves true, `plan_style: stand_in`, `stand_in_owner: S6`; neighbours each other N (shared top node), back_cap N (plan strip end touches the cap circle, 0.32 mm2; in the cap z band the strut runs at r 225.9 to 235, DERIVED). s2_plan: stand_in rows phantom brown; legend line "phantom, brown: S6 stand-in hanger struts 90-30 and 90-150 (the load-sector pair)". not_drawn and figure note: "stabilizer rollers and hanger struts 210-150, 210-270, 330-270, 330-30". | 18/18; X1 95 rows; S2-5b 17 moving parts, least 19.84 above the hand band (drill_head); struts lowest 1138.34 z_S at load (s2k) |
| S1 F3 | ring: as r2. guide_b: R2. | S1 0 |

## 4 Signatures

- **Loftsman FIX 5 (s6_f6 text): SIGNED.** Axis 1.09 / 0.44 m, rim 1.22 / 0.57 m agree with the hand values (DERIVED: 244.84 + 400 x 78.5 / 165 = 435.1; 244.84 + 311.1 x 78.5 / 76.1 = 565.7; +650 at start). Engineer: checks_s6 basis string "S2 f6_eye_limits rule (Loftsman 1.5 (e) FIX 5); DECLARED text".
- **Loftsman FIX 6 (s6_members_stock, tie_post shape in s1, s2, s6): SIGNED** with one word change: "(41.8 kg, fixed)" to "(41.8 kg, columns only; fixed frame, outside W)". Check (DERIVED): 2 x 1975.40 + 1987.40 = 5938.20; 6000 - 5938.20 = 61.80; (60^2 - 52^2) mm2 x 7850 kg/m3 x 5.9382 m = 41.77 kg. Engineer: the RPT value of s6_members_stock (checks_s6.py l.1208) prints no stock line. Append "; columns {2 (top_tie_z - plate_thickness) + top_tie_z:.2f} from one 6 m length, three 60 x 60 x 4 stubs 40 long from a second length or offcut".
- **K4 (i3): SIGNED** (raiser, S2 F1). S2 tags and datum texts are clear in every S2 run (i3 0).
- **K4 (q) anchors of r2: SIGNED** where they stand in the final copies. Superseded: S6 rod frac 0.1 (0.37, F8); S1 drill_tube frac 0.45 (label_at); S2 centroid anchors on frame_upper_b and descent_stop.

## 5 S4 F1 label text

line_kerf label {text: "kerf centre at stop + kerf standoff, ASSUMED", key: drill.kerf_standoff, fmt: .2f, suffix: "(drill.kerf_standoff, own key; not the head length)"}. Prints "kerf centre at stop + kerf standoff, ASSUMED 106.37 (drill.kerf_standoff, own key; not the head length)". Dry run: K4 0, S4-1 to S4-3 pass (s4e).

## 6 Dry-run summary (MEASURED, final copies)

| Sketch | K4 before | K4 after | Full run | Log |
|---|---|---|---|---|
| S1 | 22 | 0 | 19/19 | s1b_full.log |
| S2 | 4 (8 amended q1) | 0 | 18/18 | s2k_full.log |
| S3 | 8 | 0 | 16/16 | s3d_full.log |
| S4 | 17 | 0 | 13/14 (K1: scratch chr(10)) | s4e_full.log |
| S6 | 7 | 0 | 18/24: K5 2 (psru until R4), S6-3 to S6-7 | s6i_full.log |

S6-3 to S6-7 fail on the stale S2 r11, S3 r9 and S4 r2 certifiers, as r2.

**Engineer applies:** patches\s1b, s2k, s3d, s4e, s6i .patch (spec values; scratch harness forms of R1, R2, R4, the R1 (q2) relief and the detail T loops). These go into code with these flags and controls: LABELWITH-Z, B (deletion), B2 (premise: a named row that does not enclose); LABELPOSES-Z, B, B2 (moving row refused); KEYMARK-Z, B (note line deleted); BLOCK-Z, B (admission off), B2 (block crossing the cup wall, u +-112); DETT-Z (S6 with detail T), DETT-B (detail T rows dropped: the top-stop clause unanswered, K9 on stop_sleeve_c label). Re-run S1, S2, S3, S4 and S6. Select the controls whose inputs these touch: K3, K4, K5, K8, K9, X1, BUDGET, PLC, CALL, STUBE, Q-*, TXL-*, FREE-*, every fixture drawn on S1 to S6, and the "s2 script" and "s6 script" prebuilds. Add --fast.

## Gameplan lines to change

1. Progress Log, insert after line 695 (after the P9i-top row once applied).
Insert after:
```
| 1.5 | 2026-11-30 | Paused (Sean: weekly token budget). The four r2 input passes (Designer A, Software Engineer, Topologist, Systems Engineer; briefs `_scratch/cutjig/open15/p9i{des,swe,top,sys}/brief.md`) were stopped before writing; no partial output. Resume point: re-spawn those four from their briefs, then P9b (Engineer) on their files to green, then P7r re-checks and P8r (fresh M1, new control round), then the pre-M2 run of record and STOP M2. |
```
New:
```
| 1.5 | 2026-12-01 | P9i-des (Designer r2 inputs, `step1.5_designer_r2_inputs.md`): scratch dry runs to K4 0 on S1 (22), S2 (4; 8 under the amended q1), S3 (8), S4 (17), S6 (7). Rules for enclosed targets: label_with (enclosing or equal-footprint row named, one ink for K4; B S1 6, S2 6, S4 3), label_poses (fixed row labelled where unenclosed; B S1 8), key mark with a note line (S6 pinion_c), block sub-artist (S6 PSRU; B K5 2). Values: label_at on S1 tube, S3 cluster, S6 race and cutter callout; label_budget on five S2 rows; slot line C past the plate edge (+-337); S3 tension carried by the compression label; S4 holder home detail D, note one clause per line. F3 stub (76.20, 320.84) and iris stub (118.00, 1064.84); F4 barrel label in Axes 2; F5, F6 per Topologist P9i-top; F7 detail T (top stop, u -320 to -130, z_S 1845 to 1945, layout (0.70, 0.13, 0.22, 0.16)); F8 PSRU block +-100 x 1061.84 to 1146.11; S2 F3 ring note line (label not placeable), F4 struts 90-30 and 90-150 phantom (18/18). Loftsman FIX 5, 6 text signed (one word change); K4 (i3) signed. S4 F1 label "kerf centre at stop + kerf standoff, ASSUMED 106.37 (...not the head length)". Full runs: S1 19/19, S2 18/18, S3 16/16, S4 13/14 (scratch literal), S6 18/24 (K5 psru until the block admission; S6-3 to S6-7 stale certifiers). |
```
