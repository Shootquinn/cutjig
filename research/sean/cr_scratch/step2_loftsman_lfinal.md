# Corrections to the brief

1. L9 section 1 cites probe1.log for the bolted-case issue text "a free M6 at s 186, |t| 39.5: M4 carrier-bolt head ...". The live checks_s2.py writes "<letter> free end, M4 carrier-bolt head at s ... (carrier bolted)" (l.536 to 537, MEASURED). The probe predates the final text. The manifest reason for S2-8-B3 matches the live text, and the B2 substring "a free M6 at s 186, |t|" does not occur in it. The numbers are the same.

Frame as in my 2.L confirmation: s radial, t on the cell side, z in z_A. Reads are against docs/sketches/checks_s2.py, s2_spec.yaml, s3_spec.yaml, proposed_params.yaml and wip/s2_checks_r16.json, diffed against the pre-L9 copies in _scratch/cutjig/open2/l9/orig (MEASURED). The control run was made on a copy of docs/sketches (wip PNGs excluded) at D:/Unleashed Robotics/_scratch/cutjig/open2/l10l/tree. The log is in l10l/logs/s28.log.

## 1 Items

| Item | Status | Basis |
|---|---|---|
| LF2L-C1, inner M4 heads in the free-end M6 withdrawal column (Design Note 50 addendum 2 (c), assembly-order ruling) | **CLOSED** | **Model.** s2_8 now builds the 4 heads from loadcell.carrier_bolt_s 23.5, carrier_bolt_z [980.5, 993.5], carrier_bolt_head [7, 2.8] (new key, DIN 7984 dk and k, ASSUMED) and web_t[1] 33 (MEASURED, overlay l.636; checks_s2.py l.519 to 539). Each head is a cylinder with its axis along t. Its s half-width at the column band's nearest z is sqrt(3.5² - dz²), and its t extent is 33 to 35.8. Intrusion = D/2 less the plan distance from the column axis to that s x t box. This is the construction of my hand values. **Hand check against the code.** Lower inner head: dz 0, box s 178 to 185, distance hypot(186 - 185, 39.5 - 35.8) = 3.833, intrusion **1.17** (DERIVED). Upper inner head: dz 993.5 - 991.5 = 2.0, half-width sqrt(12.25 - 4) = 2.872, box to s 184.37, distance hypot(1.628, 3.7) = 4.042, intrusion **0.96** (DERIVED). The outer heads at s 228.5, and every column at s 199 or at \|t\| 47 / 54.5, clear by 11.2 or more. Count: 2 heads x 3 screws = **6** (DERIVED). **Premise.** s2_spec S2-8 carries `free_end_carrier: unbolted` with the Design Note 50 addendum 2 (c) source (l.83, MEASURED). Any other value, or none, turns each intrusion into an issue. **Report.** The live S2-8 reason in wip/s2_checks_r16.json ends "free end with the carrier unbolted from the anchor block (assembly order, Design Note 50 addendum 2 (c)): 6 M4 carrier-bolt head intrusion(s), up to 1.17 mm, out with the 4 x M4". The least distances are unchanged at fixed 2.00 and free 1.50 (MEASURED). keys_read includes loadcell.carrier_bolt_head (MEASURED). **Controls** (--controls --only S2-8-Z,S2-8-B1,S2-8-B2,S2-8-B3, on the copy): Z clean; B1 9/9, B2 12/12, **B3 6/6**, all reasons match; sibling lint 0 over 6 pairs; 28.5 s wall (MEASURED). Red first for B3 on the pre-L9 tree: 0 of 6 (L9 red_l9.log, MEASURED). **Figure notes.** S2 figure_note is the pre-L9 text with ". Assembly order: each cell is fitted or removed with its carrier unbolted from the anchor block (4 x M4)" appended (prefix comparison, MEASURED). S3 figure_note carries the same sentence (l.308). Both sentences are printed: s2_plan_r16.png, last note line (l9/crop_s2.png); s3_jackscrew_section_r14.png, note block above the last line (l9/s3_small.png) (visual). |
| Cable a length NOTE (my 2.L confirmation N2: note reads a 2.2 against its own 2024 x 1.1 = 2.23 m) | **No change; NOTE stands** | L9 did not change the text. plan_figure.cable_note is identical to the pre-L9 copy (YAML compare, MEASURED), and so is overlay loadcell.cable (l.676, line shift only). The 0.03 m shortfall is inside the estimate class (lengths are estimates, Design Note 50 (b)). No re-check is due. |

## 2 New findings

None introduced by L9. Read and found consistent:
- The N11 prune gap (checks_s2 l.551 to 552) now uses the circumscribed radius D / 2 / cos(pi / PLAN_NGON). The prune keeps more candidates, so it cannot drop a real hit. The S2-8 results and least distances are the same as at L7 (MEASURED).
- The head intrusion is taken against the true radius D/2, the same basis as the least-distance report. The two are consistent.
- S2-9 is out of STUB_EXPECT["red"] (l.435). The S2-8 source line in the check registry names the premise (l.439).

## Verdict

**SIGNED.** LF2L-C1 CLOSED: S2-8 models the M4 heads, reports 6 intrusions up to 1.17 under the carrier-unbolted assembly order, S2-8-B3 fires 6/6 with the premise withdrawn, and the S2 and S3 figure notes state the order. Hand 1.17 / 0.96 equals the code. The cable note text is unchanged, so NOTE N2 stands with no action.

Scratch: D:/Unleashed Robotics/_scratch/cutjig/open2/l10l/ (tree/ copy, logs/s28.log). Nothing was written under docs/sketches/. TMP D:/Unleashed Robotics/_scratch/cutjig/tmp had 2 entries before my run and 2 of my own after (mpl, system-commandline-sentinel-files) (MEASURED). A third entry, cutjig_run_jqv2nb3w, belongs to a concurrent --only S2-8/LINT run, parent PID 9968, which I did not start. It was left alone.

## Gameplan lines to change

none
