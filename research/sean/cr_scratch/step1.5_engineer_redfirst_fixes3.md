## Corrections to the brief

1. The FIX 5 class is larger than the three named rows. The new lint reads 330 undeclared decimal numbers on 200 B rows of the pre-change manifest (MEASURED, p5f3\work\red_pre_manifest.log). All 200 rows are rewritten or tagged in this pass.
2. GROOVE-B's text also appears in S6-5-B6 ("least distance 1.48 / 2.43"). It is rewritten with GROOVE-B.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p5f3\. Trees and files:
- pre: start-of-pass copy of docs/sketches and params.yaml.
- rf: pre plus the new fixture module.
- scripts\rewrite_reasons.py: the manifest rewrite.
- work\: logs, rewrite_report.json (old and new reason per row), selection.txt.

TMP and TEMP were exported one at a time to D:/Unleashed Robotics/_scratch/cutjig/tmp in every shell. New tmp*, sel_* or lock_* entries on C: from this pass: 0 (MEASURED).

## 1 Items

| Item | Raiser | Status | Change | Controls |
|---|---|---|---|---|
| FIX 5 (class repeat) | SWE | closed | `check_sketch.reason_lint(man)`: every decimal number in a B reason substring must be declared in the entry's `reason_values {"<token>": plant \| threshold \| frozen}`. An undeclared number, an unknown tag or a stale tag is an issue. `controls()` refuses the manifest (exit 2) before any control runs. GROOVE-B3, K7-B20, GROOVE-B and S6-5-B6 are rewritten as relative text. The other 196 rows are tagged or split into number-free pieces (section 2) | RSN-Z, RSN-B1, RSN-B2 |
| TP-P5f2-1 | Topologist | closed (landed; `sc.STAND_IN_R1` left "pending Topologist co-sign") | `stand_in_issue`: after the two-point test, it counts Line2D under the row id in the Axes. Any count other than 1 is the issue "stand-in {id}: {n} Line2D in Axes {aid} (the admission is one centreline)". This is the dry-run code (p5gt\dr) | K5SI-B3 |
| TP-P5f2-2 | Topologist | closed (landed) | `body_axes_issues`: an omit: hidden body_of entry is compared with the row's `place.theta`, `[place.r_in, place.r_out]`, `[z_rule.z_min, z_rule.z_max]` and `place.half_width`. Expressions are compared whitespace-normalised (`_body_expr`, None-safe); on a difference the issue is "... body_of entry [fields] differ from the row's place / z_rule (body_axes premise: the hidden entry is the body)". The TOL_Z value form is not implemented, so the rule is stricter than the text; the dry run used the expression form only | BODYAX-B4 |

## 2 Dry-run tables (MEASURED)

**FIX 5. Lint premise.**
- A B reason substring carries no value read off the live spec, params or drawing.
- The harness prints measurements in fixed-point or exponent form. The token regex is `(?<![\w.])[-+]?\d+\.\d+(?:e[-+]?\d+)?(?![\w.])`, so finding ids such as TP1.1-9 and TP1.4r2-1 are not read as numbers.
- Limit: integer tokens are not linted. "hand band top 940" (S2-5b-B1, B2) and "gridline z 1350" (K4-B43) are integer key values and stay as written.

| Control | Fixture input | Result | Pre-change (red) |
|---|---|---|---|
| RSN-Z | live manifest | clean, 0 issues | 330 issues on 200 rows (live lint on pre manifest) |
| RSN-B1 | GROOVE-B3 given back "v_insert\|race C: distance 3.130 mm" | fires 1, "GROOVE-B3: B reason ... carries 3.130 with no reason_values tag (a live absolute measurement ..." | errors (no reason_lint), rf |
| RSN-B2 | `--controls --manifest <tmp>` on K1-Z and the planted GROOVE-B3 | fires: "exit 2; manifest refused: 1 B reason issue(s) (reason_lint); results written False" | clean on rf: "exit 0 ... results written True" |

**FIX 5. Named rows rewritten as relative text.**

| Row | Old | New |
|---|---|---|
| GROOVE-B3 | "v_insert\|race C: distance 3.130 mm", "race\|v_insert C: distance 3.130 mm" | "capture_end/v_insert\|race C: distance", "capture_end/race\|v_insert C: distance", "state F" (C pair past TOL_C) |
| K7-B20 | ..., "overlap 154.416 mm2 (plan-contact" | ..., "(plan-contact needs <= 0.05, <= 0.01)" (TOL_C, TOL_AREA; tagged threshold) |
| GROOVE-B, S6-5-B6 | "... least distance 1.48", "... least distance 2.43" (S6-5-B6 also "(r 6.35)") | "to v_insert: least distance", "to arc_insert: least distance", "(penetrates the seat; groove not drawn as its section piece)" |

**FIX 5. The other 196 rows.**
- Tagged and kept (68 rows; 69 with K7-B20): plant deltas or plant literals, e.g. K4-B31 -10.00, K8-B15 20.00, K2-B4 50.00, K8-B90 -144.05 / 65.09, K8-B131 1995.5. Check constants and gated limits as threshold: 0.05 cover band; K4 least 1.0, 0.75, 0.4; K8-B50 0.5 / 0.75; S6-8-B1 and B2 0.30.
- Tagged frozen: synthetic `fixture/` and `plan/boss` geometry (K7-B1 to B11, B16, B17, B22 to B27; K4-B82, B85, B94, B97, B99 to B101), and H1-B3's frozen r4 record value.
- Split: every other number was read off live geometry or a key value. Examples: K6-B1 / K6-B8 6.75 (= collar.top_above_plate, read live); S1-1 534.93; S3-1 1851.34 / 1920.50; S6-1-B3 +71.00; S4 exposures; K4 collinear runs and within-mm. Each of these substrings is split at the number into its number-free pieces. Every piece is a substring of the old one (asserted in the script), so the match status cannot change. Per-row old and new text: work\rewrite_report.json.

**TP-P5f2-1** (dry run p5gt dr.log; landed code):
- K5SI-B3, second Line2D 60 off under hanger_90_30, fires 2: "capture_end/hanger_90_30: stand-in hanger_90_30: 2 Line2D in Axes section_full (the admission is one centreline)", once for each line.
- Pre-change (rf): 0, "no strut issue".
- K5SI-Z, B1 and B2 match in run 1.

**TP-P5f2-2:**
- BODYAX-B4, entry z each - 300, fires 1: "[section] home_switch_c: body_of entry ['z'] differ from the row's place / z_rule (body_axes premise: the hidden entry is the body)".
- Pre-change (rf): 0.
- BODYAX-Z, B1, B2 and B3 match in run 1. B2 keeps its registered K8 (h3) reason.

## 3 Runs (MEASURED)

| # | Run | Result |
|---|---|---|
| 1 | `--controls --only "<the 200 rewritten rows>,K5SI-*,BODYAX-*,RSN-*,K5REF-*,K9-*,S6-VERD*" --jobs 12` (work\selection.txt) | 232 controls; Z 11/11, B 215/221; 141.2 s; 1543.7 control-seconds. The 6 mismatches are K4-B27, B28, B31 and K8-B92, B96, B113. All six are in the S3 base-noise set. Their observed text equals the P5f2 full run's (wip controls_results.json); the lacking K8-B92 and B113 substrings are cut by the 8- and 9-issue summary. work\sel.log |
| 2 | `--controls --fast --jobs 12` (RSN-Z, RSN-B1 added to fast.yaml) | 148 controls; Z 71/71, B 72/72, smoke 5/5; 0 mismatches; 67.2 s. work\fast.log |
| 3 | rf fixture calls (pre-change code and manifest) | RSN-Z and RSN-B1 error; RSN-B2, K5SI-B3 and BODYAX-B4 read clean. work\red_rf.log |

- No full `--controls` run, no --stale run, no sN run: no spec or script changed.
- The manifest holds 850 controls (845 + 5).

SHA-256 (first 12; before = p5f3\pre):

| File | Before | After |
|---|---|---|
| check_sketch.py | 3616ab4f121c | a9ad8d3cfc35 |
| sketch_common.py | 790b2731d600 | eaabc4286731 |
| fixtures/manifest.yaml | dd4d1819bced | 6ea37f0035c6 |
| fixtures/fast.yaml | 7f14672232d1 | 893dc0c31c41 |
| fixtures/step15f4_fixtures.py | new | 4d67e0081342 |

- `diff -rq` against pre lists only these five files (wip, __pycache__ and the frozen trees excluded).
- Line endings: all five files are LF, and every YAML stays LF.
- Nothing was drawn or accepted, and no git command was run.

## 4 Open and to whom

1. **Topologist:** flip `sc.STAND_IN_R1` on signing (K5SI-B3 matches).
2. **Software Engineer:** sign the reason rule (RSN-Z, B1, B2).
   - The tag set is plant, threshold and frozen.
   - Integer tokens are outside the lint (see the limit in section 2).
3. **S3 r10 (P6):** the base-noise residue is unchanged. Those rows already satisfy the lint.

## 5 Gameplan lines to change

1. Section "Harness checks", K5 row (line 170 as read today), fragment. Supersedes research/sean/cr_scratch/step1.5_topologist_p5f2_signoff.md item 1 (which superseded research/sean/cr_scratch/step1.5_engineer_redfirst_fixes2.md item 3).
Old:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1);
```
New:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1); 1.5 (c) R1, pending the Topologist's co-sign: a strut row carrying stand_in {callout, owner, retires} admits exactly one two-point Line2D per Axes (its node-to-node centreline; a second Line2D under the id fails each, Topologist TP-P5f2-1), premise the named row is a callout declared in that Axes leading to a stand-in strut, retired at the designed-hanger revision (Design Note 37 A12) (K5SI-Z, K5SI-B1 to B3); K5 on a section context whose record is not reflected returns one issue (Topologist 1.5 (c) N1, signed; K5REF-Z, B); a row's body_axes leave its body out of the main Axes only, with a not_drawn omit: hidden body_of entry whose theta, r, z and t expressions equal the row's place.theta, [r_in, r_out], [z_rule.z_min, z_max] and half_width (Designer 1.5 (c) N1; Topologist TP-P5f2-2; BODYAX-B1, B4);
```
2. Section "Harness checks" / tools paragraph (line 155 as read today), fragment.
Old:
```
an `--only` that selects nothing exits 1 (RUN-B3);
```
New:
```
an `--only` that selects nothing exits 1 (RUN-B3); `--controls` refuses (exit 2) a manifest whose B reason substrings carry a decimal number not tagged in the entry's `reason_values` as plant, threshold or frozen (reason_lint: no live absolute measurement in a B reason; 1.5 (c) P5f3, Software Engineer P5f2 FIX 5; RSN-Z, RSN-B1, RSN-B2);
```
3. Detail 1.5, insertion after the Cross-review line of detail 1.5 (line 377 as read today). Apply after research/sean/cr_scratch/step1.5_software_engineer_p5f2_signoff.md item 1.
Insert after:
```
Cross-review: The Loftsman (bevel apex, gear ratio arithmetic, pinion force resolution), The Topologist (pinion side and spin sense; up-thrust and torque loop order).
```
New:
```
1.5 (c) closing pass P5f3 (research/sean/cr_scratch/step1.5_engineer_redfirst_fixes3.md): FIX 5 class closed by reason_lint (RSN-Z, B1, B2; 330 numbers on 200 B rows of the pre-change manifest rewritten as key names, plant offsets or threshold comparisons, or tagged plant / threshold / frozen; GROOVE-B3, K7-B20, GROOVE-B, S6-5-B6 relative); TP-P5f2-1 landed (one stand-in centreline per Axes, K5SI-B3; STAND_IN_R1 pending the Topologist's flip); TP-P5f2-2 landed (body_of entry equals the row's place and z_rule, BODYAX-B4). Selected 232 controls, 6 mismatches (S3 base noise); --fast 148/148.
```
