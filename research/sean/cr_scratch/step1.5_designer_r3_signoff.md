## Corrections to the brief

1. CONTEXT says "Do not run git"; the orchestrator note names `git show 925823d`. One read-only `git show` of 925823d was run for the diff. Nothing else touched git.
2. The items listed for this spawn are M1 s15r2 findings (S1 F4, S3 F4, S3 F5, S4 F2, S4 F3, S6 F1, F4, F6) routed to the Designer for sign-off. They are not findings raised in step1.5_designer_r2c_signoff.md. Every finding in that file (D1, D2, S2 F3, P9d-1) was closed or ruled there, and P9r3 does not touch them.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9r3des\ holds crops (s6_note.png, s4_note.png, s3_note.png, *_small.png), py\txcl_patch.py with txcl_patch.log, the dry-run tree tree\ (a copy of docs/sketches plus params.yaml), and s4_dry.log, s4_dry2.log, s4_dry3.log. TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, with PYTHONDONTWRITEBYTECODE=1, python -B and MPLBACKEND=Agg. No live file was written except this sheet. No process was left running.

## 1 Findings

| Finding | State | Evidence |
|---|---|---|
| S1 F4 stabilizer label 3 to 4 px under the bracket arm | **CLOSED** by TXCL | s1_spec stabilizer_ring text on three lines; tube label "tube\nOD" at x 96. s1_checks_r13.json 19/19, K4 pass with TXCL live (MEASURED, P9r3 section 4). Crop p9r3\crops\s1_start_13.png: the text sits clear of the bracket arm and the keep-out line. |
| S3 F4 label column 10 px from the S3-2 span line | **CLOSED** by TXCL | nut_c and load_comp_c at x -145, anchor_c at x -181 (diff 925823d). s3_checks_r12.json 16/16, K4 pass (MEASURED). |
| S6 F4 jaw couplings without a leader, 4 px off the motor plate | **CLOSED** | Key marks "2" and "3" each have their own leader (crop p9r3\crops\s6b_coupling.png). Live s6_ring_gear_r3.png note (crop s6_note.png, MEASURED) has "2: jaw coupling (drill) D25 x 30" and "3: jaw coupling (iris) D25 x 30" on their own lines after "1:" and before "Not drawn:". |
| S6 F1 iris callout cut by the inset; leader across strut 90_150 | **CLOSED** | Live S6 r3: the four-line callout sits in the barrel / strut triangle and its leader runs to the cap underside at u 91.2 (= 76.2 + 15, DERIVED). It crosses no strut (crop s6b_callout.png; full-sheet s6_full_small.png). K3, K4 and S6-9 pass, per s6_checks_r3.json and P9r3 section 1. |
| S6 F6 box tie ring inner edge r 200 | **CLOSED** | Inset annulus r 200 to 310 from `frame_upper.tie_plate_r_in` / `_r_out` (crop s6b_inset.png; diff s6_ring_gear.py draw_inset_row). These match Design Note 37 (box ring r 200 to 310). |
| S6 Not-drawn list (my r2c observation; P9r3 item 5) | **CLOSED** | `figure_note` ends "base parts (S3, S4)." `figure_note_drawn` prints as its own entry with the hidden-node line (crop s6_note.png, MEASURED). |
| S3 F5 "-X wing" leader through the core | **CLOSED** | The wing label is removed. The S3 r12 note ends "-X wing of the wing nut: dashed, behind the plane, span 230" (crop s3_note.png, MEASURED). See FIX W1. |
| S4 F2 "-X wing" leader inside the carrier | **CLOSED** | The same note line is in s4_base_section_r5.png (crop s4_note.png, MEASURED). label_poses and label_poses_note are removed from the wing block (diff). See FIX W1. |
| S4 F3 core label / kerf line against the 70 head | **CLOSED** (Design Note 38 R3, 39) | line_kerf at z_A 254.84 = 184.84 + 70 (DERIVED; kerf_dry.log "head top z_S 314.84 kerf z_S 314.84"). Core label "(dashed, inside the drill head and outer barrel)". s4_checks_r5.json 14/14, S4-2 margin 6.29 (MEASURED). See FIX K1 and K2. |
| S1 F3, S2 F2, S2 F3 (returned on failed dry runs) | **Ruled**, Design Note 39: M2 NOTEs | Not re-argued. |

No class repeats.

### New findings introduced by P9r3

**FIX W1 (sub-artist note form has no reader).** Before P9r3, K4 sub_label_issues read the wing label through sub_label_rows (s1 exists, s2 template text). sub_label_rows lists only blocks that carry `label`. After P9r3 the wing block carries `note`, and only the S3 and S4 scripts call `sub_note_lines` (grep, MEASURED). Nothing in K4 reads the note line. If the `+ [... sc.sub_note_lines(...)]` append is deleted from s3_jackscrew_section.py or s4_base_section.py, the wing stays drawn with no text naming it and every check stays green (DERIVED from the code paths). In S3 the figure legend does not name the wing, so the note line is the only identification.
Fix: extend label_rule_issues (K4) the same way as its label_poses note check. For each sub-artist block with `note`, in each pose where the row applies and the figure note is drawn, the figure texts contain `label_template_text(note, P)` exactly once. Controls: SUBNOTE-Z on live S3 r12 and S4 r5 (clean). SUBNOTE-B is the S3 build with the append deleted (fires 1), shown by branch deletion, plus an S4 figure-2 plant. This is a check addition with no value, field setting or coordinate, so no dry run is attached. The Engineer shows B red on the pre-change form.

**FIX K1 (S4 reported item `advance`: text contradicts its value).** P9r3 changed the item's `source` to `drill.kerf_standoff_jig` and left its text numbers from the 106.369 standoff. s4_summary_r5.md (MEASURED) prints both in one record:
- Item text: "56.02 at r 50", "197.69 (surface)", "37.69 (surface)".
- Computed value: "92.39 (r 50)", "161.32 (surface)", "1.32 (surface)".

A reader of the record gets two answers to one question.
Fix: replace the item text with the wording that follows, which holds no numbers. The values come from slice_numbers in the Value column. New text: "advance per slice and slices per core for the drawn option D: the lift lowers the drill one slice per cut; least slice under F4 on the axis and at r 50, slices, removed length and stubs of the 0.75 m core on the stop and the carrier, least core that takes a cut on the stop and on the carrier, slices and stub of the 100 mm core on the carrier (Loftsman P3b FIX 5); values from checks_s4.slice_numbers at drill.kerf_standoff_jig 70 (Design Note 38 R3); the surface values read params drill.dome_pole_offset 34.93 (from the 106.369 standoff) until the Loftsman re-check". `source` stays as P9r3 set it.
Dry run (MEASURED, tree\, s4_dry.log): `check_sketch.py s4 --rev 5` exits 0 with 14/14 (K2 pass, K4 pass, S4-2 6.29, RPT "11 reported item(s) declared, every one has a value").

**FIX K2 (`drill.kerf_standoff_jig` is a second copy of `drill.head_length`).** Design Note 38 R3 sets the kerf "at the head top". The overlay holds two independent leaves of 70: `drill.head_length` (Design Note 37 C1, ASSUMED) and the new key. If the head length changes again (Quinn's iris / cutter envelope is still open, Design Note 37 C1), the kerf line stays at 70 above the tip with no check firing. The new key's own source says "= drill.head_length 70".
Fix: add `expr: "drill.head_length"` to the leaf. Value 70, status ASSUMED and source stay unchanged. K2 then holds the two keys equal, as it does for the other 69 expr leaves.
Dry run (MEASURED, tree\, with K1 applied): s4_dry2.log shows 14/14 and K2 "410 overlay leaves sourced, legal status, no shadow; 70 expr leaves agree within 0.05" (69 before). B (s4_dry3.log, value set to 71 with the expr kept): K2 fail, "overlay drill.kerf_standoff_jig: value 71 vs expr drill.head_length = 70.00, 1.00 apart". On the P9r3 form without the expr, the same edit passes K2 (DERIVED: no expr leaf names the key). This is red on the pre-change form.

### NOTEs

**N1 (kerf arithmetic, for the Loftsman re-check already routed in P9r3 section 3 (b)).** At the 70 standoff the drawn quantities no longer describe one cutter. A sphere of radius `iris.face_radius_core` 71.4375 centred 70 above the tip has its pole 1.44 below the tip (DERIVED: 70 - 71.4375). slice_numbers places the pole at tip + 34.93 (params, from 106.369) and the r 50 surface at tip + 18.98 (DERIVED: 70 - sqrt(71.4375^2 - 50^2)). That puts the surface 15.95 below the axis pole, an inverted dome. It is the source of "stub 177.27 (axis) to 161.32 (surface)" and "17.27 to 1.32" in s4_summary_r5.md. Under Design Note 38 R3 the values are reported, never asserted, and S4-2 does not read them (its margin of 6.29 is unchanged). They are non-representative until the Loftsman re-bases `dome_pole_offset` or rules the face radius. Not a FIX here: the ruling stands and the arithmetic belongs to the Loftsman.

**N2 (S6 note wording).** The hidden-node line prints the row id "hanger_90_150", the only snake-case id in the S6 note (crop s6_note.png). A reader-facing form would be "strut 90-150". This is visual only. The text is generated by `hidden_nodes()`, so a change there is a script string. It goes to M1 s15r3 if that gate scores it.

## 2 Signatures

| Rule / item | Signature |
|---|---|
| TXCL, rule (l) 12 px text clearance in K4 (i3), placer pad 12 px (raiser class S1 F4, S3 F4, S6 F4) | **SIGNED**. Class scope probe (py\txcl_patch.py, txcl_patch.log, MEASURED): a stroked Rectangle outline (patch, the S1 F4 / S6 F4 artist kind) 6 px below a label text fires 1 in section_yz and in plan_xy, 20 px is clean, and TEXT_LABEL_CLEAR_PX 0 is silent. The shipped TXCL-B plants only a Line2D in plan. Recommended, not required for the signature: add the patch / section_yz plant as TXCL-B2. |
| Sub-artist note form (`note {template, keys}`, `sub_note_lines`) for S3 F5 and S4 F2 | **NOT SIGNED** until FIX W1 lands with SUBNOTE-Z and SUBNOTE-B. The form is right. The reader is missing. |
| S6 key marks 2 and 3 (R3 form) | **SIGNED** (note lines on their own entries, leaders to their own couplings; KEYMARK and K4 pass) |
| callout_iris `label_at` (110, 900) and `stub_at` (tube_od / 2 + 15, drill_top) | **SIGNED** |
| `figure_note` split and `figure_note_drawn` | **SIGNED** |
| Inset annulus r 200 to 310 | **SIGNED** |
| `STRUT_HIDDEN_LS` long dash and the hidden-node line (S6 F5; listed for the Designer in P9r3 section 7) | **SIGNED** from my side, with N2 on the wording. The Topologist signs the HDEP convention. |
| `drill.kerf_standoff_jig` 70 ASSUMED, S4 line_kerf, core label, checks_s4.slice_numbers | **SIGNED** subject to FIX K1 and FIX K2 (both dry-run clean above). The slice arithmetic goes to the Loftsman (N1). |

## Gameplan lines to change

1. Progress Log, insert after line 706.
Insert after:
```
| 1.5 | 2026-12-02 | Sean on the P9r3 returned findings (S1 F3, S2 F2, S2 F3): "All three to M2 NOTEs (Rec.)". Design Note 39. Next: sign-offs (Topologist, Software Engineer, Designer A, Loftsman), M1 s15r3, run of record. |
```
New:
```
| 1.5 | 2026-12-02 | P9r3 Designer A re-check (`step1.5_designer_r3_signoff.md`): closed S1 F4, S3 F4 (TXCL), S6 F1, F4, F6, S6 Not-drawn split, S3 F5, S4 F2, S4 F3; no class repeats. Signed TXCL (patch outline in section_yz fires 1 at 6 px, probe MEASURED), key marks 2 and 3, callout_iris label_at / stub_at, figure_note_drawn, inset annulus, STRUT_HIDDEN_LS, kerf_standoff_jig with K1, K2. FIX W1: K4 reads the sub-artist note line (SUBNOTE-Z, -B); note form not signed until it lands. FIX K1: S4 `advance` item text without the stale 106.369 numbers (dry run 14/14). FIX K2: `drill.kerf_standoff_jig` expr `drill.head_length` (dry run 14/14, 70 expr leaves; B at value 71 K2 fails). NOTE N1 to the Loftsman: at kerf 70 the pole sits 1.44 below the tip and the reported surface stubs are an inverted dome; N2: hidden-node line prints the row id. |
```
