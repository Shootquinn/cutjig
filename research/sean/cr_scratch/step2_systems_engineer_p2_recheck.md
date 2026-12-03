## Corrections to the brief

Tags: MEASURED (read from the named file or record field), DERIVED (arithmetic on MEASURED values, premise stated), DECLARED (Sean, Quinn or a file's own tag), ASSUMED (working value).

1. My FIX 7 premise was wrong: batch 2 B2-3 to B2-6 carry owner "Sean" (fix pass Correction 1, step1_quinn_batch2.md l.9 to 12). Accepted. The Sean-owned rows in section 4 and the batch 5 header close the item.
2. Two W values sit on the accepted records: 71.3252 kg (s1_mass_report_r14 `W_kg`; S3 r12 `wob_max` prints 71.33) and 71.321 kg (S6 r5 `s6_W`) (MEASURED). The sheet prints 71.33 in R2-1, section 5 and section 6, 71.32 in R2-11 and R2-14; batch 5 header 71.33, B5-2 and B5-3 71.32. The 0.004 kg gap is 0.04 N (DERIVED); NOTE 1.
3. `D:\Unleashed Robotics\_scratch\cutjig\tmp`: 1 entry before and after (MEASURED). No `check_sketch.py` or `step2_check.py` run; one arithmetic run (`python -I -c`).

## Findings

| Item | Status | Control or measurement |
|---|---|---|
| FIX 1 R2-10 closure | CLOSED | Closure condition per option (sheet R2-10 "Closure condition of each option"); nut table headed "stopped-driver case"; member a 126.2 mm, 243.3 / 214.5 / 204.6 / 183.0 N m; landing-loop chain for 2.R; C path to the collet nut collar after 25 in the table, D5 C and B5-2 (c) (MEASURED, step2_engineer_options.md l.245 to 275, 483; batch 5 l.14). Driven couple 387.3 N m added from P2L |
| FIX 2 R2-1 homing capacity | CLOSED | R2-1 table 76.0 / 93.3 / 87.0 / 106.9 percent of 0.45 (0.481 / 0.45 = 1.069, DERIVED); conflict with the re-home stated; D13 (i), (ii), no Rec; pin-in switch inhibits both directions in R2-11 and D6 C (MEASURED, l.136 to 146, 286, 490, 527 to 530) |
| FIX 3 R2-5 undesigned joint | CLOSED | R2-5 item 6 names `drill_head|drill_tube` and the socket face, 1583.10 to 1928.02 N and 344.92 N; section 4 R2-5 / B4-2; B5-4 (e); batch 5 header (MEASURED, l.189, 423; batch 5 l.5, 16) |
| FIX 4 one W | CLOSED | Second route drafted: section 6 and the batch 5 header carry the per-kg slopes; sequencing route to Sean at S2-A (MEASURED, l.458; batch 5 l.7). Residue in NOTE 1 |
| FIX 5 R2-16 statuses | CLOSED, with new FIX A | Rows d to i added; b names the flag's fate per option; i names the jam-force limit's replacing function or drop; m rewritten to the S6-5 route with a, b on the plate and c on the base frame (MEASURED, l.352 to 366). Row g as written is wrong under B (FIX A) |
| FIX 6 unflagged reopens | OPEN, class repeat | R2-11 B, D6 B, R2-8 (b), D4 B, R2-10 D, R2-5 (b), D5 D labelled; R2-7 (b) dropped. D1 B, "Accept, and add a descent current cap (R2-10 D)", is the decision line of R2-5 (b) and carries no "Reopens Design Note 37 addendum 1A" label (MEASURED, l.462; same text in the pre-change copy pf/pre/step2_engineer_options.md l.402) |
| FIX 7 section 4 and batch 5 | CLOSED | R2-4 / B5-7, R2-8 / B5-1, R2-5 / B4-2 in section 4; B2-3 to B2-6 as Sean's rows (Correction 1); B2-6 bearing mass withdrawn (R2-17h, batch 5 header); B5-2 carries the stopped-driver premise and the 387.3 N m couple, ASSUMED value "Sean's STOP S2-A pick"; B5-1 states the on-hand class unconfirmed (MEASURED, l.423 to 437; batch 5 l.5, 13, 14) |
| FIX 8 checklist and row split | CLOSED | R2-15a to f, R2-16a to o, R2-17a to j one item per line (MEASURED). Checklist wording rides on my options-review gameplan item 3, unapplied, not superseded by the fix pass |
| NOTE 1 to 4 | applied | R2-1 l.134; R2-4 l.162; R2-16m l.364; D5 B l.482 (MEASURED) |

## New finding (introduced by the fix pass)

**FIX A. R2-16 statuses do not follow the D5 Rec change to B.** The fix pass moved the D5 Rec from A + D to B (P2L FIX 1). The status rows it added or rewrote still describe A:

1. R2-16g: "about 0 by symmetry under B with all pads bearing". Symmetry zeroes the moment about the ring axis, not the moment into each member. Each pad force enters its member off the member axis. Driven landing under B, per pad F_stall + W g / 3 = 409.44 + 233.23 = 642.67 N; at the A-geometry offset 126.2 mm, 81.1 N m into each of members a, b, c (DERIVED; offset ASSUMED until the B pad azimuths are set, NOTE 4 of my review). `icd.column_foot_moment` under B is about 81 N m per member, not 0; under the stopped-driver case with three pads and three nuts the split is indeterminate by three and the per-pad value is a premise.
2. R2-16a gives replacing text for A and C only; B (the Rec) has none ("three metal descent pads on members a, b, c, each rated to ...").
3. R2-16m's descent-end loop names the member a route only ("ring, pad, post, arm, cleat, member a, ..., parallels through b and c"); under B the loop is one closed chain per pad. State the text per R2-10 pick.

Fix: R2-16a, g and m carry one text per R2-10 option (A, B, C, D), with g at about 81.1 N m per member under B (DERIVED, azimuth pending). Dry run: hand arithmetic above.

## NOTE

1. Batch 5 cites W 71.32 kg in B5-2 against S3 r12 `wob_max`, which prints 71.33 (MEASURED); the header says every value is at 71.33. Batch 5 header omits the member a slope 1.238 N m per kg that section 6 lists, while B5-2 sends the 243.3 N m.

## Verdict

**OPEN: 2 items.** FIX 6 (D1 B unlabelled reopen of Design Note 37 addendum 1A), class repeat, to the orchestrator for an A.4 ruling. FIX A (R2-16a, g, m track option A after the Rec moved to B; R2-16g "about 0" under B is about 81.1 N m per member), new. FIX 1 to 5, 7, 8 closed.

## Gameplan lines to change

none
