# Step 1.5 P0S-b, The Software Engineer: step 0 check (R1 to R9)

Scratch: `D:\Unleashed Robotics\_scratch\cutjig\open15\p0sb\`.
- `live\` is a byte copy of `docs/sketches/` with `params.yaml` one level up. Every run below ran from a scratch tree. Nothing under `docs/sketches/` was written.
- Branch-deletion trees are under `del\<name>\` (built by `mkdel.py`), logs `del_<name>.txt`.
- Full run: `full.txt`. TMP listings: `tmp_before.txt`, `tmp_after.txt`. Fast run: `fast.txt`. Comparison script: `cmp2.py`.
- TMP and TEMP were set to `D:\Unleashed Robotics\_scratch\cutjig\tmp` in every process.

## Corrections to the brief

1. **The wall is 305.2 s on my run, against 289.7 s in the Engineer's.** The harness is the same (`harness_sha256` 4def57c38a4e…), and so are the rows (0 field differences). Control-seconds are 3449.7 against 3272.5. Both runs are over 200 s (MEASURED).
2. **The machine has 8 physical cores** (2 x Xeon E5620, 4 cores and 8 threads each) and 12 GB RAM. "16 logical CPUs" is the hyperthread count. At the default 12 jobs, workers already outnumber the physical cores 1.5 to 1 (MEASURED, `Win32_Processor`).
3. **The selector selects 534 to 642 of the 642 controls for a drawing-script, params, `deps_exempt.json` or harness edit** (MEASURED, section 2.6). Every row records the sources of every project module loaded in its worker. P0S-a section 5 expected scripts and params to select narrowly, and that does not hold.

## 1 R1: rulings applied, row equality, wall

**Rulings** (P0S-a section 6, by code read and runs):

| Item | As ruled | Note |
|---|---|---|
| b1 (i) one `builders` module | yes (`builders_module`) | |
| b1 (ii) disk cache, key, under run root | yes (`disk_key`, `_disk_blob`) | |
| b1 (iii) patch guard | functions only | `sc.LEADER_SHRINK_PT` (a constant) is patched by `_live_draw`. Only the hand-written `spec_mut=lambda sp: None` keeps the patched drawing out of the shared blob. FIX 1 |
| b1 (iv) prebuild first, then by warm seconds | yes (7 keys; all 7 prebuilds ok in my run) | the `.failed` wait-exit branch has no B. FIX 1 |
| b2 (i), (ii), (iv) | yes | (iii) not applied (Engineer section 13 item 3; orchestrator addendum) |
| b3 `build_seconds` | yes | |
| 4 eq_norm, K1-B3 copy | yes | `wip/fixtures/k1/` holds 5 files before and after my full run (MEASURED) |
| 5 DEPS-Z7 | yes | red with the swap deleted (`p0\del_swap.txt`, MEASURED) |
| 6 selector | yes | two branches have no B (FIX 2); scope NOTE 1 |
| 8 no deletion | yes | |

**Row equality** (my own full run against the run of record and P10f; `cs.row_diffs` on CONTROL_EQ_FIELDS id, expected, observed, reason, match; MEASURED):
- **My run against the Engineer's run of record:** 642 rows, 0 field differences. This is the whole set run again, b1 to b3 all live.
- **My run against P10f** (596 old rows): 5 differ. They are the planned 5: H1-Z1 message count, FAST-Z tier count, and the M1C-Z, Z2, B4 count-free reasons. The other 591 are equal. That covers b1 and b2 together on every live-S2, S3 and S4 control, the 25 controls of 50 s or more included.
- **b1 alone:** DRAW-Z (cache off against on, at --jobs 2) is clean in my run. The b1-only run `run1\` (Engineer) also matched.

**Wall** (12 jobs, MEASURED unless tagged):

| Run | Controls | Control-seconds | build_seconds in rows | Wall |
|---|---|---|---|---|
| P10f | 596 | 5242.9 | — | 471.5 s |
| Engineer run of record | 642 | 3272.5 | 840.8 | 289.7 s |
| mine (`full.txt`) | 642 | 3449.7 | 891.2 | 305.2 s |

**The gap to 200 s, without b2 (iii)** (orchestrator addendum):
- The wall is throughput-bound. 3449.7 / 12 = 287.5 s, against 305.2 s measured (DERIVED).
- Suppose every drawing build inside a row took 0 s. The floor would then be (3272.5 − 840.8) / 12 = 202.6 s on the Engineer's run and (3449.7 − 891.2) / 12 = 213.2 s on mine (DERIVED). That is above 200 s in both runs.
- So no row-equal drawing speedup closes the gap, b2 (iii) included. P0S-a priced the placer left after b1 at about 700 control-seconds.
- What remains is the checks themselves: K8 1493.6, K4 737.8, K7 283.3, S3-3 172.1, DEPS 161.5 (MEASURED, my run).
- More jobs is not a candidate: 12 workers already run on 8 physical cores (Correction 2).
- **No measured candidate other than (iii) can close the gap to 200 s, and (iii) cannot close it alone.** STOP S6-W option B (accept the measured wall, three full runs per step) stands on the measurement. That is about 15 minutes of full runs per step, against about 24 at P10f (DERIVED).

**FIX 1 (DRAW guard class).**
- (a) Extend the patch guard to module-level constants. Snapshot the UPPER_CASE names of `sketch_common`, `check_stack` and each drawing module at import, and compare them at the call. A changed constant bypasses the disk with "bypass: patched sketch_common.LEADER_SHRINK_PT".
- (b) DRAW-B3: set `sc.LEADER_SHRINK_PT = 0`, then call `disk_status` on `script s4`. It fires on that reason. Show it red with the constant branch deleted.
- (c) DRAW-B4: plant `<key>.lock` and `<key>.failed` in a temporary cache folder, then call `_disk_blob` with a trivial `make`. DRAW_LOG must read "built here: lock holder failed". Show it red with the `.failed` break deleted (it then waits PREBUILD_WAIT; set PREBUILD_WAIT to 2 s in the fixture).

**FIX 2 (selector branches without a B).**
- SEL-B5: a recorded read whose file is absent in the tree. It is selected with cause "sha changed <path>" (the `q.is_file()` branch).
- SEL-B6: `--changed` with a FILE outside the project root gives exit 2. Contract item 4 of P0S-a section 5 names both.
- Show each red by branch deletion.

**Verdict R1: FIX 2** (FIX 1, FIX 2).

## 2 R2 to R8

### 2.1 R2: K4 (n) to (p)

**Red on pre-change.**
- Every new K4 control errors on the pre-change tree (`p0\prered.txt`), because the functions are absent there.
- An error shows the control is new. It does not show that the control's branch is the one that fires. So I deleted branches.

**Branch deletions** (scratch trees under `del\`, the 20 controls K4-Z15 to Z22 and K4-B65 to B76 at 12 jobs; MEASURED):

| Tree | Branch deleted (`sketch_common.py`) | Result |
|---|---|---|
| `olater` | (o) under a later Axes (background and its artists): `for ax2 in later` loop emptied | 20/20 match |
| `premb` | premise (b): a `label:` text that is not an annotation | 20/20 match |
| `premc` | premise (c): text off its anchor without a drawn leader | 20/20 match |
| `ppatch` | (p) other row's line, Patch-edge sub-branch (rings emptied) | 20/20 match |
| `n2line` | (n2) vertices of Line2D and Collection artists (Patch only kept) | 20/20 match |
| `n2own` | (n2) own-end exception removed | 20/20 match |

- Six branches have no control red by deletion.
- Covered by a B or Z: n1 (K4-B65; the section gate by K4-Z16); n2 Patch vertices (B66, B71); n3 (B67, B68, B72); (o) same Axes (B69, B73); (p) own end (B70, B74); (p) other row's Line2D (B70); premise (a) (B75); exemption (Z22, B76). Each reason substring names its clause ("(K4 n1)" and so on), so deleting the clause turns its B clean.

**Premise lint:** enforced by K4-Z21 and K4-B75 on branch (a) only. Branches (b) and (c) are in the table above.

**FIX 3.** Add a planted plan B for each of the six branches, on `_plan` (seconds each):
- (o) a later Axes with a filled background over the leader;
- (b) a `label:` Text drawn with `ax.text`;
- (c) an annotation off its anchor with no arrowprops;
- (p) the leader end 0.5 mm from an edge of another row's unfilled Rectangle;
- (n2) an open Line2D of another row whose interior corner lies 0.3 data mm off the leader;
- (n2 own end) a Z: another row's vertex at the leader's own end, clean. Show it red with the exception deleted.

Each B must be shown red by deleting its branch.

**Verdict R2: FIX 1** (FIX 3). The thresholds go to The Designer at P0D. That is outside this check.

### 2.2 R3: temporary folders

- **TMP entry count** (`D:\...\_scratch\cutjig\tmp`): 143 before my full run and 143 after. The name lists are identical (`diff` empty).
- It is still 143 after the 8 deletion runs and the fast run. The run root `cutjig_run_*` appears during the run and is gone at the end (MEASURED).
- The run reported 68 "temp left by" lines. The runner removed every one. TMP-B is red on the pre-change code (no report).

**Verdict R3: PASS.**

### 2.3 R4: accept record set

- ACC-B1 is the declared-absent branch. ACC-B2 is the undeclared-plus-downstream branch. Both are red on the pre-change code (accept exit 0).
- **Gap:** `record_set_issues` checks downstream deps only when the declaration is None. S2, S3 and S4 declare `()`, and S1 declares only the mass report. A downstream deps entry naming a side file outside a declared set passes. That is the ORCH-B class: a file a downstream record reads was not carried by the accept.

**FIX 4.**
- Always compute `downstream_side_files(s, ...)`. Refuse every named side file that matches no declared pattern, with or without a declaration.
- ACC-B3: s7 with `RECORD_SET = ()`, and an accepted s8 whose deps names `s7_side_r1.json`. Expect it refused. Show it red on the current code (accept exit 0).

**Verdict R4: FIX 1** (FIX 4).

### 2.4 R5: live-record guard, by-design list, fingerprint

**Guard.**
- LIVE-B fires and LIVE-Z is clean. The runner-hashing exclusion was red before its fix (RUN-B4, B5; Engineer section 6).
- With the import-time exception deleted (`del\imp`, fast tier), 9 of 100 rows go red on "read the live record set without reads_live": S3-3-Z, S3-3-B3, M1C-Z, S4-3-Z, S4-3-B2, S4-FULL, SPEC-B1, DRAW-Z, TMP-Z (MEASURED). Cause: each worker re-imports `check_sketch` under its own name, and that import loads DEPS_EXEMPT during a control.
- So the branch is red by deletion in every run. Which ids go red depends on scheduling.
- Unmarked live reads in my run: 0.

**By-design list** (manifest `reads_live`; my run's `live_reads` agrees; MEASURED):

| Control | Live reads | Justified |
|---|---|---|
| S3-FULL | 14 records (s1 r0/r4/r7/r8/r10, s2 r0/r5/r9/r11, s3 r0/r7/r9, s4 r0/r2) | yes. It is a smoke control with expected "runs", and `compare` judges only error or absent. Its reason text ("S3-3 pass") follows the live records, so row equality between two runs (reason is in CONTROL_EQ_FIELDS) holds only across an unchanged record set |
| DEPS-B15 | s3_checks_r7.json | yes: the open is the plant |
| LIVE-Z | s2_checks_r11.json | yes: plant |
| LIVE-B | s2_checks_r11.json | yes: plant |
| SEL-B3 | deps_exempt.json | yes: the live import-time read is the subject of the B |

**Fingerprint.**
- `harness_files` covers the manifest, fast.yaml, the fixtures, check_sketch, sketch_common, sketch_loader, check_stack and `checks_s*.py`.
- It does not cover the inputs the controls read: specs, params.yaml, the overlay, the four drawing scripts, `deps_tree/` and `record_tree/`.
- A results file stays "current" after an edit to `s2_spec.yaml` or `s2_plan.py`, though 266 and 550 rows read those files (MEASURED from the recorded reads, section 2.6). R8 edited two drawing scripts, and the fingerprint did not change for it.
- The rows already carry every read with its SHA-256.
- On my unchanged tree after the full run, `select_changed` with no FILE reports 0 rows "sha changed" and 0 "unrecorded" (MEASURED). A reads-based currency test is therefore exact today.

**FIX 5.**
- `controls_current` is true only when (1) `harness_sha256` is equal and (2) no row's recorded read has a changed or absent SHA-256. Reads of live-record-set files by `reads_live` rows are excluded, because an accept sets superseded_by on the old record.
- FPR-B2: a results file current on the harness, with one byte of `s2_spec.yaml` changed in a temporary tree. Expect "controls record not current" and nothing copied. Show it red on the current code (copied True).

**Verdict R5: FIX 1** (FIX 5). Guard and by-design list PASS.

### 2.5 R6: composition per round

- Variety: M1C-Z3 is clean. M1C-B6 (pinned generator) fires at 1 of 40 runs.
- **Redraw branch:** I deleted the side, plan, pass and fail condition (`if True:`, tree `del\m1redraw`). All 10 M1C controls match (MEASURED). No control holds the branch. With it deleted, an n = 4 round lacks a kind or a verdict about 23 % of the time (DERIVED: 2(1/2)^4 + 2(1/2)^4 − overlap).
- **Key lint:** six branches, and M1C-B7 holds one (counts). These have no B: n against figure count, n outside {4, 5, 6}, tokens not distinct, unknown role, expected verdict against role.

**FIX 6.**
- M1C-B8: `draw` returns four (side, PASS) on its first call and a valid composition on its second. Expect two draws, read from a call counter. Show it red with the condition deleted.
- M1C-B9 to B13: one key per lint branch. Each reason is the lint message.
- Each B is a two-line fixture.

**Verdict R6: FIX 1** (FIX 6).

### 2.6 R1 item 6 / R5: selector in practice

Selection on my tree, from my full results (MEASURED):

| Input | Selected (of 642) | Beyond the fast tier |
|---|---|---|
| none (unchanged tree) | 100 | 0, all cause "fast" |
| `s4_spec.yaml` | 189 | 99 |
| `s2_spec.yaml` | 266 | 186 |
| `s2_plan.py` | 550 | 543 |
| `params.yaml` | 567 | 534 |
| `deps_exempt.json` | 642 | 642 |
| `sketch_common.py` | 642 | 642 |

**NOTE 1 (amends my P0S-a section 5 ruling).**
- The selector fails safe and is exact on an unchanged tree.
- It earns its keep for spec and record edits.
- For drawing-script, params, overlay, `deps_exempt.json` and harness edits it selects 85 to 100 % of the set. Those edits go by family selection under Quinn's note 1. The selector's printed causes serve as the check that nothing outside the family was touched.
- No change to the code. A reused worker gives no signal when a control uses a module that is already loaded, and under-selection is the failure that matters.

### 2.7 R7: s3 keys_read

R7-Z is clean and was red on the pre-change code (the leak). R7-B plants the pre-1.5 call and fires. The premise "certifier keys reach S3 through deps.certifiers" is a code read of `checks_s3._records`, and it holds. **Verdict R7: PASS.**

### 2.8 R8: draw_gear_section

- K1-B4 was clean on the pre-change code (no `helper_default_issues`) and fires now. K1-Z2 is clean.
- `GEOM_HELPERS` is a hand list of one helper. I scanned the 25 `sketch_common` helpers that the four scripts call for numeric parameter defaults (AST). It finds only `poly_chord(tol=1e-09)`, `union_boundary(tol=1e-06)` and `sector_boundary(step=1.0)`. These are tolerances and a sampling step, not geometry (MEASURED).

**Verdict R8: PASS.**

## 3 Fast tier

- `fast.yaml` holds 100 ids. My `--controls --fast` run gave 100/100 at a 40.1 s wall and 329.3 control-seconds. The Engineer measured 39.8 s (MEASURED).
- New families: DRAW (Z, B2), SEL (Z, B2), TMP (Z, B), ACC (Z, B1), LIVE (Z, B), FPR (Z, B), R7 (Z, B). Each has a Z and a B. DEPS-Z7, the new K1, K4 and M1C controls belong to families already in the tier.
- Least-time deviations (Engineer run seconds): SEL-Z 1.65 s against SEL-Z2 0.13 s, and DRAW-B2 0.07 s against DRAW-B1 0.06 s. Both are under 2 s, so they stand.
- DRAW-Z (29.8 s, the only DRAW Z) is the longest new member. The fast wall is set by S4-FULL (38.2 s), so DRAW-Z does not move it.
- The FIX 1 to 6 Bs are sub-second planted fixtures. A family's least-time member changes only if one of them undercuts it, and the tier stays at 100 unless a new family is added (none is).

## 4 Pruning

New controls total 186.6 control-seconds in my run: DRAW-Z 30.0; K4-Z17 to Z20 15.6 to 19.1 each, mostly a fresh remedied build (10.7 to 15.2 s build); every other new control 12.7 s or less (MEASURED).

**Ruling: 0 pruned.**
- No two new controls hit the same branch on the same reason. K4-Z17, Z18 and Z19 each build the remedied S4 once and judge one clause each.
- Merging them saves two S4 builds, about 24 control-seconds and about 2 s of wall (DERIVED). The wall is throughput-bound and over 200 s either way, so that merge is ceremony.

## 5 Verdicts

| Item | Verdict | Measurement |
|---|---|---|
| R1 | FIX 2 (FIX 1 DRAW guard constants and `.failed` B; FIX 2 SEL-B5, B6) | rows 642/642 equal to the run of record, 591/596 to P10f (5 planned); wall 305.2 s, floor 202.6 to 213.2 s with zero build time |
| R2 | FIX 1 (FIX 3: six branches without a control) | 6 deletion trees, 20/20 match each |
| R3 | PASS | TMP 143 to 143, names equal |
| R4 | FIX 1 (FIX 4: declared sets unchecked against downstream deps) | code read; ACC-B3 to be shown red |
| R5 | FIX 1 (FIX 5: fingerprint misses specs, params, overlay, scripts, frozen trees) | 266 / 550 rows read s2_spec / s2_plan; currency by reads exact on unchanged tree (0 changed) |
| R6 | FIX 1 (FIX 6: redraw and five key-lint branches) | redraw deletion, 10/10 match |
| R7 | PASS | |
| R8 | PASS | helper scan: 3 tolerance or step defaults, 0 geometric |

FIX count 6, NOTE 1. Wall 305.2 s (mine) / 289.7 s (run of record) against 200 s. No candidate closes the gap to 200 s, (iii) included (section 1). Fast tier 100 controls, 40.1 s.

**Runs this pass** (Quinn's note 1):
- One full `--controls` on `live\`. It was the step-0-close measurement of R3 and the wall, named in my prompt.
- `--controls --fast` on `live\`.
- `--only "K4-Z15,K4-Z16,K4-Z17,K4-Z18,K4-Z19,K4-Z2[0-2],K4-B6[5-9],K4-B7[0-6]"` on each of the 6 K4 deletion trees.
- `--only "M1C-*"` on `del\m1redraw`.
- `--fast` on `del\imp`.

## 6 Gameplan lines to change

none
