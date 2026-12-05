# Corrections to the brief

1. **S1 r16 was re-run as well.** Item 1 adds one overlay key, loadcell.carrier_bolt_head (S2-8 reads it). Every record's K2 reason counts overlay leaves: 608 before, 609 after (MEASURED). S1 r16 was re-run so that all four wip records state the same tree. Its keys_read and reported blocks are unchanged (MEASURED, l9/logs/compare.log).
2. **S6 r7 inputs moved.** The S6 deps read s2_spec.yaml and s3_spec.yaml by SHA-256, and the S1 r16, S2 r16 and S3 r14 records as certifiers (MEASURED, wip/s6_checks_r7.json deps). S6 r7 was re-run with --docs-dir l9/acc. As at L7, its certifier hashes are those of the l9/acc dry-run copies (all 4 match, MEASURED). After --accept of S1, S2 and S3 the orchestrator re-runs S6 r7 against the accepted records before accepting it.
3. **--fast is still over 1400 control-seconds after the S6-VERD move.** N13 predicted 1341.8 from the L7 times. Measured today: 1430.9 control-s and 168.0 s wall (MEASURED). The run time varies from run to run: S1-FULL 74.0 s (78.5 at L7), S6-FULL 72.9 s (70.2), S6-VERD 79.3 s in the selected run (71.4) (MEASURED).

Scratch: D:/Unleashed Robotics/_scratch/cutjig/open2/l9/ holds scripts/, logs/, acc/ (dry-run accept folder), red/ (pre-L9 tree), orig/ (pre-L9 copies of the files edited) and crops.

## 1 Items

| Item | Change | State |
|---|---|---|
| (c) S2-8 premise | S2-8 now models the 4 x M4 carrier-bolt heads from loadcell.carrier_bolt_s, _z, web_t and the new key loadcell.carrier_bolt_head [7, 2.8] (DIN 7984 M4 dk, k; ASSUMED, read from loadcell.carrier_bolts). Each head is a cylinder with its axis along t, standing on the web face. Its intrusion into a free-end column is the column radius less the plan distance to the head's s x t box, taken at the head's half-width inside the column's z band. s2_spec S2-8 carries `free_end_carrier: unbolted` (the assembly order, Design Note 50 addendum 2 (c)): the heads are out and the reason reports them. Any other value, or none, makes each intrusion an issue. Live reason ends "free end with the carrier unbolted from the anchor block (assembly order, Design Note 50 addendum 2 (c)): 6 M4 carrier-bolt head intrusion(s), up to 1.17 mm, out with the 4 x M4" | CLOSED. Matches the Loftsman's hand values: lower inner head 1.17, upper 0.96 at s 186, \|t\| 39.5 (MEASURED, probe1.log, S2-8-B3 reason). Least distances unchanged: fixed 2.00, free 1.50 (MEASURED) |
| (c) Z and Bs | S2-8-Z desc re-based (premise). S2-8-B1 (9) and B2 (12) unchanged. New S2-8-B3, `step2l_fixtures.s2_8_bolted`: the premise withdrawn (free_end_carrier: bolted); reason ["free end, M4 carrier-bolt head at s", "(carrier bolted)"], planted 6 (2 heads x 3 screws) | CLOSED. B3 fires 6 of 6 (MEASURED). Red on l9/red, the pre-L9 checks_s2: clean, 0 of 6 (red_l9.log, MEASURED). The B3 text does not contain the B2 reason "a free M6 at s 186, \|t\|"; sibling_lint 0 issues over 38598 pairs |
| (c) figure notes | S2 figure_note and S3 figure_note end with "Assembly order: each cell is fitted or removed with its carrier unbolted from the anchor block (4 x M4)" | CLOSED. Both texts are printed on s2_plan_r16.png and s3_jackscrew_section_r14.png (visual, l9/crop_s2.png, s3_small.png). K4 passes in S2 and S3 (MEASURED) |
| (e) FIX 7 (a) | lint_b3 reads the to-ground link from the spec: the moment-branch link whose pair[1] equals the branch closes_on (today foot_bolt_c\|base_frame) | CLOSED |
| (e) FIX 7 (b) | `_drop` raises ValueError when its predicate matches no link | CLOSED. The as-filed predicate [frame_upper_c, base_frame] now raises (drop.log, MEASURED) |
| (e) FIX 7 (c) | LINT-B3 reason re-based to "branch moment of a closed chain ends at foot_bolt_c with no closes_on"; planted stays 1 | CLOSED. Matches live (1 of 1). Red on l9/red, which runs the as-filed fixture: fires with "ends at base_frame", reason mismatch (red_l9.log, MEASURED) |
| (e) N13 | fast.yaml: S6-VERD removed from the fast list and added to full_only, reason "least-time Z 71.4 s at 12 jobs (faithful S6 build); the 2.R selection rule picks it for any S6 input and runs of record carry it". FAST-B4 re-count 43 to 45 (S6-VERD Z and B) | CLOSED. FAST-Z clean; FAST-B4 45 of 45 (MEASURED). Budget in section 2 |
| (e) N12 | S2-9 deleted from checks_s2.STUB_EXPECT["red"] | CLOSED |
| N11 (Software Engineer, "next checks_s2 edit") | The S2-8 prune gap uses the drawn column radius D / 2 / cos(pi / PLAN_NGON) | CLOSED. Same S2-8 results and least distances (MEASURED) |
| (d) batch 6 | Row B6-11 added to research/sean/cr_scratch/step1_quinn_batch6.md. It covers the tray notched 3 off each foot plate (a and b from x +-189.29, y 29.00 to the corners; c at \|x\| 113 to y -171) and the hole from r 81.2 to r 103. The overlaps that force it: foot plate c 18920 mm2, a and b 18418.9 each, each bolt set 1352 (L5d Correction 3); hole inside the shoulder r 100 by 18.8 (L5d Correction 2). Value used until answered: the notched tray with the r 103 hole as drawn (tray.*_jig keys, ASSUMED). Owner Quinn | CLOSED (draft; Sean sends) |
| record_tree | fixtures/record_tree s1_checks_r16, s2_checks_r16, s3_checks_r14 refreshed from the new wip records (as at L7); pre-L9 copies in l9/orig/record_tree | done |

Files edited: docs/sketches/checks_s2.py, s2_spec.yaml, s3_spec.yaml, proposed_params.yaml, fixtures/step2l_fixtures.py, fixtures/step15c_fixtures.py, fixtures/manifest.yaml, fixtures/fast.yaml, fixtures/record_tree (3 records); research/sean/cr_scratch/step1_quinn_batch6.md.

## 2 Runs (MEASURED; logs in _scratch/cutjig/open2/l9/logs)

| Run | Result | Wall |
|---|---|---|
| S1 r16 | 20 / 20 pass | 330 s (r1_s1.log) |
| S2 r16 | 22 / 22 pass | 434 s (r1_s2.log); PNG 368 s (png_s2.log) |
| S3 r14 | 16 / 16 pass | 132 s (r1_s3.log); PNG 88 s (png_s3.log) |
| S6 r7, --docs-dir l9/acc | 28 / 28 pass | 175 s (r1_s6.log) |
| Moved values (compare.log) | K2 608 to 609 leaves in all four records; S2-8 reason gains the premise clause; S2 keys_read + loadcell.carrier_bolt_head. Nothing else moved in checks, reported, reported_drawn or reported_items | |
| Red first, l9/red (pre-L9 checks_s2.py and step15c_fixtures.py, new manifest), --only S2-8-B3,LINT-B3 | S2-8-B3 clean 0 / 6; LINT-B3 reason mismatch ("ends at base_frame"); both red | 29 s (red_l9.log) |
| --controls --only, selection (l9/sel.txt): K1 to K9, X1, RPT, HDEP, PLANCVX, RCV2, SUBNOTE, TXCL, TXL, TXA, LAT, FREE, KEYMARK, LWITH, YLAB, LEGEND, STUB, STUBE, H1, DEPS, SIBL, RSN, LINT, FAST, SEL, SPEC, NF, ALL (smokes), S2-\*, S3-\*, S6-\*, S6-VERD, BLOCK, DETT, SCRIPT, SYM, SYM-P, SYMOF, ZHULL, Q, LEG, PGAP, SUPS, SUPSP, TMP. Full-only families included: SCRIPT, HDEP, SUBNOTE, LAT, FREE, YLAB, LWITH, KEYMARK, BLOCK, DETT, S6-VERD. 927 controls | Z 216 / 216, B 706 / 706, smoke 5 / 5; sibling lint 0 over 38598 pairs. S2-8-Z 10.8 s, B1 20.8, B2 17.3, B3 20.7 s | 1278.2 s, 14824.9 control-s (ctl_sel.log) |
| --controls --fast (242 controls) | Z 117 / 117, B 121 / 121, smoke 4 / 4; sibling lint 0 over 790 pairs. Over 60 s: S1-FULL 74.0, S6-FULL 72.9 (both smokes, which the rule keeps) | 168.0 s wall (inside 180), 1430.9 control-s (over 1400) (ctl_fast.log) |
| --stale | 5 records, 0 key differences. deps: 14 differences, the same 14 as at L7 (specs and scripts since the accepted r15 / r13 / r6 records; S4 r7 reads s3_spec), pending acceptance. X1 pass, 137 shared rows | 17 s (stale.log) |
| wip deps | S1 r16, S2 r16, S3 r14, S6 r7: spec, script and spec_read hashes equal the live files (0 stale) | |

TMP D:\Unleashed Robotics\_scratch\cutjig\tmp: before the runs 2 entries (mpl, system-commandline-sentinel-files); after, 2, same names. During the selected run a per-run root cutjig_run_* existed and was removed by the runner at exit.

Manufacturability: no added part or operation. Item (c) is an assembly-order note. The new key describes the M4 head already specified in loadcell.carrier_bolts. B6-11 records Quinn's tray cuts (three notches, hole opened to r 103), already listed by the Software Engineer in the 2.L confirmation. L9 adds none.

## 3 Items to Sean

1. **--fast control-seconds 1430.9 against 1400 (wall 168.0 s, inside 180).** The S6-VERD move took off about 150 s (S6-VERD 79.3 s and S6-VERD-B 73.4 s in today's selected run). What remains over 60 s is the two smokes, S1-FULL 74.0 and S6-FULL 72.9, which the rule keeps. Control-seconds is a reported value with no threshold, and the run lists the controls over 60 s. To reach 1400, a smoke would have to go full_only (as S4-FULL is), which is your ruling. This is the L3 NOTE 3 class and goes to P6.
2. **S6 r7 acceptance order.** S6 r7 certifies on the l9/acc copies. Re-run S6 r7 after S1 r16, S2 r16 and S3 r14 are accepted, then accept it (Design Note 50 addendum 2 (e) order).
3. **Loftsman and Software Engineer confirmations.** These are due per Design Note 50 addendum 2 (e). LINT-B3 needs a manifest-row read and one --only LINT run (Software Engineer lconfirm verdict). LF2L-C1 can be checked against S2-8-B3 (1.17 / 0.96 per screw) and the live S2-8 reason.

## 4 Gameplan lines to change

none
