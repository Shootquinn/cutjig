## Corrections to the brief

1. NEW 1 is larger than 22 rows. Under the SW-2 test (every reason substring in the sibling's firing, and the sibling's issue count equal to the planted count), the P5f3 manifest has 108 cross-matches on 77 B rows (MEASURED, work\red_p5f3_manifest.log).
   - 16 of the 22 rows cross-match at the planted count.
   - The other 6 (K4-B62, K5-B54, S1-4-B2, S4-2-B2, S6-2-B3, S6-8-B2) are already apart by count.
   - 61 rows outside the 22 cross-matched under their P5f2 reasons too.
   - SIBL covers all 77.
2. 33 of the 77 rows cannot be separated by any reason. Each one's own observed firing is contained in a sibling's firing at an equal issue count: two construction paths reach one firing, as in K8-B1 / B8 (data flip, transform flip) or K4-B73 / B89 / B90 / B93. These rows get an admission, `same_firing`, which is a new rule under rule (h). Its premise is enforced, with its own B (SIBL-B2), and it needs the Software Engineer's signature.
3. K4-B36 mismatches (4 issues, planted 1) in the P5f2 full record and in this pass. The mismatch predates the rewrite, and the rewrite does not change it.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p5f4\.
- pre\: start-of-pass copy.
- rf\: pre plus the new fixture module.
- scripts\sibl_rewrite.py: the manifest rewrite. It asserts that every new piece is in the row's own record firing, that reason_lint is clean and that sibling_lint is clean.
- work\: logs, rewrite_report.json and selection.txt.

TMP and TEMP were exported separately to D:/Unleashed Robotics/_scratch/cutjig/tmp. C: Temp holds 67 tmp/sel/lock entries before and after the pass (MEASURED).

## 1 Items

| Item | Status | Change | Controls |
|---|---|---|---|
| NEW 1 | closed, pending signature on `same_firing` | `check_sketch.sibling_lint(man, rows)`: every B is compared against every other B of the same `check` that has a record firing (record: find_output, wip first). It is an issue when the entry's reason and planted count would pass on the sibling's firing. Admission `same_firing: [ids]`, premise: own firing contained in the sibling's at an equal count. A declared sibling that fails the premise, is no B of the check, or has no firing is a stale issue. Manifest: 55 reasons rewritten and 33 rows given same_firing (14 groups), 88 rows in all (work\rewrite_report.json) | SIBL-Z, SIBL-B1, SIBL-B2 |
| NEW 2 | closed | The five live counts are relativised: the reason is split at the count, and every piece is a substring of the old one. K8-B118 "203 of 203", K8-B119 "19 of 53", K8-B109 "18 of 18", K4-B29 "210" and K8-B37 "boundary 12" are now cut out. K8-B37 keeps "outline has 4 vertices", the plant (the 4-vertex rectangle) | (selected run) |

**Integer-token limit:** it stays declared. Count-shaped integer tokens ("N of M", "N candidate", "boundary N", "N samples") fall from 5 to 0 (the one regex hit, K8-B27 "boundary 0.00", is a decimal). Integer tokens rise from 159 to 163, on 132 rows (MEASURED).

The new integers are:
- plant literals: ", 500]", "E 69000, I 300000", "2 drawn edge(s)", "4 drawn edge(s)" and "literal 251";
- one live band bound: S1-1-B2 ", 650]", which is upper.travel_max, of the same kind as the signed key values 940 and 1350.

Closing the limit would need a tag on each of the 163 tokens.

## 2 Dry run, the 22 rows (MEASURED)

Columns:
- P5f2: the reason before P5f3.
- P5f3: the reason now in force.
- added: the piece added in this pass, with its tag.
- own: the selected run (work\sel.log).
- swap: the entry run on its sibling's fixture, with the P5f3 reason / with the P5f4 reason (work\swap_old.log, swap_new.log; yes = the entry passes on the wrong plant).

| Row | P5f2 | P5f3 | added (tag) | own | swap (sibling) |
|---|---|---|---|---|---|
| K6-B2 | core_500; off 60.00 | core_500 | off 60.00 (plant) | yes | yes / NO (K6-B2b) |
| K6-B2b | core_500; off 100.00 | core_500 | off 100.00 (plant) | yes | yes / NO (K6-B2) |
| S1-1-B1 | 650.00 mm against [534.93, 500] | mm against [ | ", 500]" (plant, integer) | yes | yes / NO (S1-1-B2) |
| S1-1-B2 | 533.93 mm against [534.93, 650] | mm against [ | ", 650]" (live band bound, integer) | yes | yes / NO (S1-1-B1) |
| S2-3-B1 | ...167.49 vs ...168.00 | pitch point r; vs gear pitch radius | (off -0.51) (plant) | yes | yes / NO (S2-3-B2) |
| S2-3-B2 | ...167.17 ... (off -0.83) | ...; (off | (off -0.83) (plant) | yes | yes / NO (S2-3-B1) |
| K5-B12 | trapezoid z [90.00, 95.00]; collet z [100.00, 132.00] | ... z [; ... z [ | trapezoid z [90.00, 95.00] (plant) | yes | yes / NO (K5-B6) |
| K5-B60 | r_out <= 83.14; (iii) | r_out <=; (iii) | 4 drawn edge(s) ... r_out <= 83.14 (threshold); same_firing K5-B70 | yes | yes / NO (K5-B71) |
| K5-B69 | r_out <= 83.14; (iii) | r_out <=; (iii) | 2 drawn edge(s) (plant, integer) | yes | yes / NO (K5-B60) |
| K5-B70 | r_out <= 83.14; (iii) | r_out <=; (iii) | as K5-B60; same_firing K5-B60 | yes | yes / NO (K5-B71) |
| K5-B71 | r_out <= 70.00; (iii) | r_out <=; (iii) | r_out <= 70.00 (plant) | yes | yes / NO (K5-B60) |
| K8-B27 | 34.86 outside; spec boundary 0.00 outside | outside; spec boundary | spec boundary 0.00 outside (plant) | yes | yes / NO (K8-B23) |
| K8-B40 | ...dashed; (-33.70, -302.75) | ...dashed | e.g. (-33.70, -302.75) (plant) | yes | yes / NO (K8-B34) |
| K4-B79 | passes 0.56 mm; ... least 1.0 mm | passes; ... least 1.0 mm | passes 0.56 mm (plant: the as-drawn S4 r2 value) | yes | yes / NO (K4-B66) |
| S6-8-B4 | top restraint 7.62e+06 ...; lateral term 0.634 | split | top restraint 7.62e+06 N mm/rad below (plant) | yes | yes / NO (S6-8-B3) |
| S6-8-B5 | top restraint 1.62e+08 ...; lateral term 0.331 | split | top restraint 1.62e+08 N mm/rad below (plant) | yes | yes / NO (S6-8-B3) |
| K4-B62 | ... within 22.86 mm (K4 collinear) | split | along gridline z (number-free) | yes | NO / NO (K4-B10) |
| K5-B54 | open top end at z 126.52 ... | split | open top end at z 126.52 (plant: 66.52 z_A) | yes | NO / NO (K5-B53) |
| S1-4-B2 | park/screw a; high margin -155.00 | ...; high margin | high margin -155.00 (plant) | yes | NO / NO (S1-4-B1) |
| S4-2-B2 | exposure 139.41 (x2) | exposure (x2) | exposure 139.41 (x2) (plant) | yes | NO / NO (S4-2-B1) |
| S6-2-B3 | apex 1147.05 against 1141.340 | apex; against | apex 1147.05 (plant) | yes | NO / NO (S6-2-Bw) |
| S6-8-B2 | lateral term 1.054 ... against 0.30 | split | E 69000, I 300000 (plant, integer) | yes | NO / NO (S6-8-B1) |

- Sibling cross-match on the record firings: 108 issues on 77 rows before, 0 after, with 37081 pairs tested and 42 admitted pairs (MEASURED).
- Swap: 16/22 entries passed on the sibling plant with the P5f3 reasons; 0/22 pass with the P5f4 reasons.

**Rows outside the 22 (NEW 2 rows in section 1):**
- 12 rows split on text and take a number-free piece: K7-B4 and B8 "G: swept hull" / "G: swept outline"; K8-B3 "plan:"; K4-B50 to B52 by part; K4-B86 "(label:block)"; K4-B36 and K7-B37 "| [inset_plan]"; K7-B38 "[section] core_seat"; S6-5-B1 "not both drawn"; S6-3-B4 "pair core_100|carrier absent"; RPT-B1 and B5 "cause content". K7-B3 is a twelfth row of this kind; its piece is the frozen fixture value "a|b G: distance 9.000".
- 17 rows split on numbers only and take a tagged value:
  - frozen fixture: K4-B71, B72, B81, B84;
  - plant: K5-B6, B11, B13, K8-B23, B25, B26, B34, K4-B54, B55, B66, B105, S4-3-B3, B8.
- 33 rows carry same_firing, in these groups: K8-B1 / B8, K7-B31 / B34, K3-B8 / B9, K8-B39 / B49, RPT-B1 / B5, DEPS-B1 / B10, K4-B35 / B48, K4-B53 / B56, K5-B49 / B63, K5-B60 / B70, K4-B73 / B89 / B90 / B93, FPR-B / B2, K4-B85 / B101, K4-B102 / B104; K9-B1 to B3 (its firing is a prefix of B3's); K7-B36 to B37 and B38; K7-B38 to B37.

**Live-coupled plant tags.** Some printed values the plant produces are absolute values, and the check prints no delta. A key edit moves them, and the row goes red with nothing planted:
- K5-B6 and B12: collet z.
- K5-B11 and B13: pinion heel and half-width.
- K8-B25 and B26: ring radii.
- K8-B34 and B40: the rail sample point.
- K4-B54 and B55: run length.
- K4-B66 and K4-B79: drawing scale.
- K5-B54: z_A offset.
- S1-4-B2, S2-3-B1 and B2 (pinion.addendum), S4-2-B2, S6-2-B3, S4-3-B3 and B8, K4-B105.

This is the cost of the ruling, and the alternative is a B passing on a sibling plant. K5-B60 and B70 carry 83.14 tagged threshold: it is the wingnut r_out bound that the reason compares against, and their only difference from K5-B71's firing.

## 3 Controls added

| Control | Fixture input | Result | Pre-change (red) |
|---|---|---|---|
| SIBL-Z | live manifest, record firings | clean, "no sibling cross-match over 37081 tested pair(s)" | 108 issues on 77 rows (P5f3 manifest, work\red_p5f3_manifest.log); the fixture errors on the rf tree (no sibling_lint, work\red_rf.log) |
| SIBL-B1 | K6-B2 reason cut back to ["core_500"] | fires 1: "K6-B2: reason and planted count match sibling K6-B2b's observed firing (SW-2 ..." | errors (rf) |
| SIBL-B2 | K6-B2 given same_firing K6-B2b | fires 1: "K6-B2: same_firing K6-B2b: own firing not contained in the sibling's firing at an equal issue count (... stale admission)" | errors (rf) |

SIBL-Z and SIBL-B1 are in fast.yaml. Manifest: 853 controls (850 + 3).

## 4 Runs (MEASURED)

| # | Run | Result |
|---|---|---|
| 1 | `--controls --only "<88 touched rows>,SIBL-*,RSN-*" --jobs 12` (work\selection.txt) | 94 controls; Z 2/2, B 88/92; 63.6 s. Mismatches: K4-B29, K8-B119 and K4-B36 (count; S3 base noise, red in the P5f2 record) and SIBL-B2 (reason piece "(stale admission)" against the text "...; stale admission)", fixed in the manifest). work\sel.log |
| 2 | `--controls --only "SIBL-*,RSN-*" --jobs 6` (after the fix) | 6 controls; Z 2/2, B 4/4; 10.6 s. work\sibl.log |
| 3 | `--controls --fast --jobs 12` | 150 controls; Z 72/72, B 73/73, smoke 5/5; 0 mismatches; 66.6 s. work\fast.log |
| 4 | `--controls --manifest swap\manifest.yaml` and `swap_old\manifest.yaml` (22 entries on sibling fixtures) | P5f4 reasons: 0/22 pass on the sibling plant; P5f3 reasons: 16/22 pass (yes = wrong plant accepted). work\swap_new.log, swap_old.log |

- No full `--controls` run, no --stale run and no sN run: no spec or script changed.

SHA-256 (first 12; before = p5f4\pre):

| File | Before | After |
|---|---|---|
| check_sketch.py | a9ad8d3cfc35 | ac4ecbbfa66d |
| fixtures/manifest.yaml | 6ea37f0035c6 | c088ccb013f7 |
| fixtures/fast.yaml | 893dc0c31c41 | 8b78ddcba554 |
| fixtures/step15f5_fixtures.py | new | 3798b1edeb82 |
| sketch_common.py, step15f4_fixtures.py | bf6e327d5990, 4d67e0081342 | unchanged |

- `diff -rq` against pre lists only these four files (wip and __pycache__ excluded); params.yaml is identical.
- All four files are LF.
- Nothing was drawn or accepted, and no git command was run.

## 5 Open and to whom

1. **Software Engineer:** sign sibling_lint (SIBL-Z, B1, B2), the `same_firing` admission and its premise (33 rows), and the live-coupled plant tags listed in section 2.
2. **Orchestrator:** the integer-token limit stays declared (section 1). S1-1-B2's ", 650]" is the one live key integer added.
3. **S3 r10 (P6):** K4-B29, K4-B36 and K8-B119 stay in the base-noise residue.

## 6 Gameplan lines to change

1. Section "Harness checks" / tools paragraph (line 155 as read today), fragment. Supersedes research/sean/cr_scratch/step1.5_engineer_redfirst_fixes3.md item 2.
Old:
```
an `--only` that selects nothing exits 1 (RUN-B3);
```
New:
```
an `--only` that selects nothing exits 1 (RUN-B3); `--controls` refuses (exit 2) a manifest whose B reason substrings carry a decimal number not tagged in the entry's `reason_values` as plant, threshold or frozen (reason_lint: no live absolute measurement in a B reason; 1.5 (c) P5f3, Software Engineer P5f2 FIX 5; RSN-Z, RSN-B1, RSN-B2); a B matches its own plant only: no B's reason and planted count pass on a sibling B's recorded firing in the same check, and two B whose firings no reason can tell apart (own firing contained in the sibling's at an equal count) declare `same_firing` (sibling_lint; 1.5 (c) P5f4, Software Engineer P5f3 NEW 1; SIBL-Z, SIBL-B1, SIBL-B2);
```
2. Detail 1.5, insertion after the Cross-review line (line 377 as read today). Apply after research/sean/cr_scratch/step1.5_software_engineer_p5f3_signoff.md item 1.
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) pass P5f4 (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes4.md): NEW 1 class closed by sibling_lint (SIBL-Z, B1, B2; 108 cross-matches on 77 B rows of the P5f3 manifest; 55 reasons restored with their plant value tagged or a number-free piece, 33 rows declared same_firing in 14 groups; swap of the 22 rows onto sibling fixtures 16/22 accepted before, 0/22 after); NEW 2 closed (five live counts relativised; integer-token limit stays declared). Selected 94 controls, 3 base-noise mismatches; --fast 150/150. same_firing pending the Software Engineer's signature.
```
