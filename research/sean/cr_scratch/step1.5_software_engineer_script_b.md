# Step 1.5 Software Engineer: SCRIPT-B 14 against 17 (run of record 2)

Source: `_scratch/cutjig/open15/orch/run2_log.txt` l.1037, HEAD 8a475ee (tree at d00517f is the same in docs/sketches). Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\scriptb\`.

## 1. Cause (MEASURED)

SCRIPT-B compares the S3 judge-off control (`SCRIPT_JUDGE_ALL_OFF`) with the live judge-on S3 script build, label by label. Label dumps per tree (`dump.py`; per label: build anchor and text, control anchor and text, max difference):

| Tree | Issues | drill_head | stabilizer_ring | wingnut:wing | Log |
|---|---|---|---|---|---|
| pre-P9r3 (`p9r3\pre_tree`) | 17 | 282.16 | 56.05 | 463.12 | dump_pre_p9r3.json |
| pre-P9r3b (`p9r3b\pre_tree`, post-P9r3) | 14 | 0 | 0 | no label | dump_pre_r3b.log |
| pre-P9r4 (`p9r4\pre_tree`) | 14 | 0 | 0 | no label | dump_pre_r4.log |
| live | 14 | 0 | 0 | no label | dump_live.json, probe_now.txt |
| live, LABEL_FREE_PAD_PX 3 | 14 | 0 | 0 | no label | dump_live_pad3.log |
| live, pad 3 and TEXT_LABEL_CLEAR_PX 0 | 14 | 0 | 0 | no label | dump_live_p3_t0.log |
| live, pad 12 and TEXT_LABEL_CLEAR_PX 0 | 14 | 0 | 0 | no label | dump_live_p12_t0.log |
| live, S3 r11 label_at x (nut_c -150, anchor_c -183, load_comp_c -150) | 14 | 0 | 0 | no label | dump_at.log |
| live, S3 r11 `wing` block (label, no note) | **17** | 278.27 | 56.05 | 466.79 | dump_wing.log |

The three that stopped firing are drill_head, stabilizer_ring and wingnut:wing. The other 14 are the same labels in all trees.

The cause is the P9r3 S3 F5 fix, signed under Design Note 38. The `wing` sub-artist label "-X wing (behind), span" became a note line (`s3_spec.yaml` wing `note`, `sub_note_lines`). That removes wingnut:wing from both drawings. In the r11 judge-on build the wing label pushed drill_head (anchor z 264.28, text 92.0 / 264.3) and stabilizer_ring (text z 389.39) off their default places. Without it, the S3 r12 build draws both at their judge-off place: drill_head anchor (88.9, 307.06), text (374.18, 307.06); stabilizer_ring anchor (165.0, 333.34), text (374.18, 333.34). That is exactly where the control draws them, so the difference is 0.

The other changes do not explain the drop:
- Putting the wing label back on the live code gives 17 again.
- The 12 px pad, TXCL and the label_at moves each leave the count at 14.
- P9r3b `label_rules` and the P9r4 code do not change it: the pre-r3b and pre-r4 trees give the same 14 at the same distances.
- The SCRIPT check reads only the label annotation xy and xyann of both figure sets, not LABEL_WITH or LABEL_POSES.

Not a SCRIPT regression. Legitimate drift from signed P9r3 changes.

## 2. Fix

Re-plant only. `docs/sketches/fixtures/manifest.yaml` l.1141 SCRIPT-B: `planted: 17` to `planted: 14`. The desc now ends: "(Step 1.5 run of record 2: 17 to 14 since P9r3 S3 F5; with the -X wing label moved to the note, the S3 r12 build draws drill_head and stabilizer_ring at their judge-off place)". The reason strings are unchanged: guide_c still fires at 575.28 mm. No code changed.

## 3. Controls

| Control | Result | Log |
|---|---|---|
| SCRIPT-B, live rule | fires 14 | redfirst.log |
| SCRIPT-B, compare branch deleted from `script_draw_issues` (the `d > SCRIPT_TOL` branch; the label-set branch kept) | 0 issues, pass: red-first holds | redfirst.log |
| SCRIPT-Z | clean | only.log |

## 4. Rows outside `--fast` touched since P9r3

The full_only families of `fast.yaml` were cross-checked against every partial results file written after 2026-12-02 12:26 (P9r3 start, after Design Note 38). Three had no run between P9r3 and the run of record: SCRIPT, CUTC and RHUB. The rest (BLOCK, BUDGET, DET, DETT, FREE, HDEP, HDPX, KEYMARK, LAT, LPOSES, LWITH, NODE, ONEB, S4-3, SCORE, SIDEXT, SUBH, SUBNOTE, SUBP, WFRAC, YLAB) ran in the P9r3, r3b or r4 `--only` passes. CUTC and RHUB matched in run 2 and in the run below.

## 5. Runs

| Run | Result | Wall | Log |
|---|---|---|---|
| `--controls --only "SCRIPT-*,CUTC,RHUB" --jobs 12` | Z 3/3, B 4/4 (SCRIPT-B 14 planted 14); sibling_lint 0 over 2 pairs | 132.8 s, 611.4 control-seconds | only.log |
| `--controls --fast --jobs 12` | Z 104/104, B 106/106, smoke 4/4, 0 mismatches; sibling_lint 0 over 631 pairs | 147.0 s against 180; 1245.0 control-seconds against 1400 | fast.log |

No full `--controls` run, no `--accept`. Live tree change: manifest.yaml l.1141 only (LF). Scratch tree copies `tree_wing`, `tree_at` hold the two spec variants.

| 1.5 | 2026-12-02 | SCRIPT-B (Software Engineer, `step1.5_software_engineer_script_b.md`): run of record 2 mismatch 14 against 17 is drift from P9r3 S3 F5 (MEASURED: wing label to note; the S3 r12 build draws drill_head and stabilizer_ring at their judge-off place; the r11 wing block on live code gives 17; pad, TXCL, label_at, P9r3b label_rules and P9r4 leave it at 14). Re-planted SCRIPT-B 17 to 14, no code change; red-first: 0 with the compare branch deleted. full_only families not run since P9r3: SCRIPT, CUTC, RHUB; `--only SCRIPT-*,CUTC,RHUB` Z 3/3, B 4/4; `--fast` 147.0 s, 1245.0 control-seconds, 0 mismatches. Next: run of record 2 re-run. |
