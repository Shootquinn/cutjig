## Corrections to the brief

1. The wip PNGs of r2 predate the P9b edits (MEASURED, file times): s1_pose_*_r12.png 2026-11-30 21:03, s2_plan_r13.png 21:01, s3_jackscrew_section_r11.png 21:04, s4_*_r4.png 21:06, s6_ring_gear_r2.png 21:03; s4_spec.yaml 2026-12-01 12:52, s1_spec.yaml 12:57, s6_spec.yaml 12:58, sketch_common.py 14:14; the check records 15:11 to 15:13. The records were re-run and the PNGs were not. Fresh renders of the live specs differ in size (MEASURED): S1 load 4047 x 3717 against 3665 on wip, S4 carrier 7131 x 5083 against 6822, S4 liner 6822 x 5173 against 5083, S6 4590 x 4233 against 4347. P8r on these files would review the drawings before the Designer patches, R1 to R4 and detail T. Finding D2 below.
2. Records as read (MEASURED, wip json): S1 r12 19/19, S2 r13 18/18, S3 r11 16/16, S4 r4 14/14, K4 pass on all four; S6 r2 19/24, K4 pass, S6-3 to S6-7 on the stale certifiers.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p7rd\ (tree\ = live docs/sketches, every .py and .yaml and fixtures\ equal by cmp at 2026-12-02 15:15; tree_k\ = tree plus patch_s6_D1.diff; params.yaml copy, cmp equal; png\, logs\). TMP and TEMP D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1, python -B. No live file written.

## 1 The three P9b deviations

| Item | State | Evidence (MEASURED unless tagged) |
|---|---|---|
| S4 carrier: `label_poses: [carrier]` plus note "carrier: labelled in figure 1 (in figure 2 it lies inside the cast-on liner)", in place of my label_with [drill_head, liner] | **SIGNED** | My R1 value failed its own premise (carrier sides free of both outlines in figure 1). Render png\s4_carrier.png: "carrier 160 (cast-on liner in figure 2; top inside the drill head)" in the left column, leader to the carrier side at u -50. png\s4_liner.png: both note lines present ("carrier: ...", "-X wing: see figure 1"). LPOSES-Z, B, B2, B3 match. |
| S1 anchor_b: key mark '1' at label_at (136, 1043) plus note line, in place of my label_with [bracket_anchor_b] | **SIGNED** | My R1 value failed its premise (block x 148.85 to 184 outside the bracket box, P9b). Render png\s1_load_mark.png: '1' in the white column left of the block, leader ends on the block's left face at the bearing line. Note line at all four poses: "1: anchor block b (in bracket b), z_A 976" (jackscrew.anchor_z 975.5 z_A, ASSUMED in the overlay). KEYMARK-* match. |
| S6 pinion_c key-mark line inside the figure note | **NOT SIGNED: FIX D1** | The line prints as the last line of the "Not drawn:" list, after "struts behind the plane drawn as node-to-node centrelines." (png\s6_note.png). A reader takes pinion c as not drawn; it is the part the mark points at. |

**FIX D1** (s6_ring_gear.py l.406, code): the key-mark lines go in as their own note entries, before the figure note, as S1 does (s1_side_poses.py l.257).

```
    ] + [(None, t) for t in sc.key_mark_notes(spec, P)] + [
        (None, spec["figure_note"].replace("; ", ";\n"), sc.NOTE_GID),
    ]
```

Dry run on tree_k (logs\s6_D1.log, logs\only_D1.log, png\s6D1_note.png): S6 --rev 98 19/24, K1 to K9 pass, the five fails are S6-3 to S6-7 (stale certifiers, as the record); "1: drill pinion 16 T, axis above ring top 44.0" stands on its own line between the hatch legend and "Not drawn:"; KEYMARK-Z, B, B2, PRE-Z match (4/4, 131.1 s at 4 jobs). Same class as KEYMARK-B (note line absent from the figure); no new control.

## 2 Rules raised (as landed)

`--controls --only "LWITH-*,LPOSES-*,KEYMARK-*,BLOCK-*,DETT-*,LAT-*"` on tree\ (logs\only_live.log; PARTIAL, not a record): Z clean 8/8, B fired 12/12, 20 controls, sibling_lint 0 over 16 pairs, 343.9 s at 8 jobs.

| Rule | Signature | Controls (planted / observed) |
|---|---|---|
| label_with (R1) | **SIGNED** | LWITH-Z clean; LWITH-B 6/6 (deletion); LWITH-B2 1/1 (premise, a named row that does not enclose); LWITH-B3 4/4 ((q2) relief by deletion) |
| label_poses (R2) | **SIGNED** | LPOSES-Z clean; B 8/8; B2 4/4 (moving row); B3 2/2 (note absent) |
| key mark (R3) | **SIGNED**, with FIX D1 on the S6 placement | KEYMARK-Z clean; B 1/1 (note line); B2 2/2 (one character); PRE-Z clean |
| block sub-artist (R4) | **SIGNED** | BLOCK-Z clean; B 2/2 (admission off); B2 2/2 (block across the cup wall, u +-112) |
| detail T (F7) | **SIGNED** | DETT-Z clean; DETT-B 3/3 (rows dropped); detail_t K5 to K9 pass in the D1 dry run |
| label_at kept with LAT | **SIGNED** | LAT-Z clean; LAT-B 1/1; LAT-PRE-Z clean |

## 3 Findings of step1.5_designer_r2_inputs.md

| Finding | State | Evidence |
|---|---|---|
| S1 values (tube label_at, drill_head budget, guide_b R2, ring) | CLOSED | S1 r12 19/19, K4 pass; LPOSES-Z |
| S2 values (budgets, R1 rows, theta deleted, slot line +-337) | CLOSED | S2 r13 18/18; LWITH-Z |
| S3 values (label_at cluster, anchor_c, tension on load_comp_c) | CLOSED | S3 r11 16/16; LAT-Z |
| S4 values (holder home detail D, core_100 R1, wing R2, note per clause) | CLOSED | S4 r4 14/14 (K1 pass); LWITH-B3 |
| S6 race label_at, pinion_c mark | CLOSED (placement of the note line: FIX D1) | S6 r2 K4 pass |
| S6 F3, F4, F7, F8 | CLOSED | S6 r2 K4, K5 pass; DETT-*, BLOCK-* |
| S2 F3 ring note line | CLOSED | S2 r13 K3, K4 pass |
| S2 F3 dashed union outline of ring and lobes | **OPEN** | not in s2_plan.py (union_boundary only on base_plate, l.278); no Z, no B. The note line already printed (l.331 to 332) says "its outline dashed under the nearer parts", so the note reads ahead of the drawing until the outline lands. First raise; Engineer at the next pass. |
| S2 F4 struts | CLOSED | S2 r13 18/18 |
| S4 F1 kerf label text | CLOSED | S4 r4 S4-1 to S4-3 pass |
| Loftsman FIX 5, 6 text (one word change) | CLOSED | live s6_spec and checks_s6 text (r2b section 1) |

## 4 New finding from the fix pass

**D2. wip PNGs stale against the r2 records** (Correction 1). Before P8r: run each script at its revision on the live tree (s1_side_poses.py --rev 12, s2_plan.py --rev 13, s3_jackscrew_section.py --rev 11, s4_base_section.py --rev 4, s6_ring_gear.py --rev 2, after FIX D1) and confirm every PNG time is later than the last spec, script and sketch_common edit. The M1 PASS must sit on those pixels (process rule: fresh M1 on the exact pixels Sean accepts).

## Gameplan lines to change

1. Progress Log, insert after line 699.
Insert after:
```
| 1.5 | 2026-12-01 | Paused (Sean: "Wait for tokens"). Resume point: P7r re-checks (Designer A on the three P9b deviations and its rules, Topologist, Systems Engineer, Software Engineer incl. VEC-Z, LEAST-Z, K4-B38 tag; Loftsman on its FIX 1 to 6) on `step1.5_engineer_revision_r2.md` and `_r2b.md`; then P8r fresh M1 (new control round, `--m1-controls` into a new wip/m1 folder, key outside the tree) on S6 r2, S1 r12, S2 r13, S3 r11, S4 r4; then the pre-M2 full `--controls` of record (run 2 of 3) and STOP M2. |
```
New:
```
| 1.5 | 2026-12-02 | P7rd (Designer A re-check, `step1.5_designer_r2_recheck.md`): P9b deviations S4 carrier label_poses and S1 anchor_b key mark signed; S6 key-mark line inside the "Not drawn" list not signed, FIX D1 (own note entry before the figure note, s6_ring_gear.py l.406; dry run S6 19/24 as the record, K1 to K9 pass, KEYMARK 4/4). Rules signed: label_with, label_poses, key mark, block sub-artist, detail T, label_at with LAT (`--only` Z 8/8, B 12/12). Open: S2 ring dashed union outline (not landed). New D2: the r2 wip PNGs (2026-11-30 21:01 to 21:06) predate the P9b specs and records; re-draw all five at their revisions before P8r. |
```
