## Corrections to the brief

1. The R1b section (8.4) carries the K7 relief lint under the control id K7R (check K2). The brief's "the K7 relief lint in K2" is K7R-Z, K7R-B1 to B3.
2. S6-14 controls do not run the S6-14 check. They call `checks_s6.chain_spec_issues`, the 1.x chain lint. See FIX 6.
3. The Engineer's statement that every new control matches in selected 2 leaves out the runner's sibling_lint line in r1/r1b_sel2.log l.940: 2 issues, K4-B37 and K4-B107 (MEASURED). See FIX 3.

Verdict: **NOT SIGNED**, 6 FIX. All runs were made on a scratch copy of docs/sketches under _scratch/cutjig/open2/r1s_swe/sk/ (MEASURED: checks_s3.py restored, cmp equal to live). TMP held 2 entries before and 2 after (MEASURED). No process was stopped. Runs:
- `--controls --only 'K4-B37,K4-B107'`, 2 controls, 11.0 s.
- `--controls --manifest <scratch> --only 'K4-B37,K4-B10*,S3-2-B5'`, 9 controls, 44.6 s.
- One s3 `--rev 0` stub, 18.4 s.

All three are in the 2.R block. They are listed here as the selection.

## 1 Per-control review

| Control | Red on pre-change | Reason substring | Live-record dependency | Disposition |
|---|---|---|---|---|
| S1-8 Z/B1/B2 | S1-8 absent from pre-change checks_s1 CHECKS (r1b_redfirst.log; the first line of that log names the live checks_s1.py, the last line the pre copy) | own plant, planted 2 each | none (builders S1 context, no records) | pass |
| S2-7 Z/B1 to B4 | error on pre-change (red_pre.log) | one branch per B; planted 1 each (r1b_sel2) | none | pass |
| S6-12 Z/B1/B2 | error on pre-change | pass | s6_ctx frozen record_tree, S6-12 reads no record | pass |
| S6-13 Z/B1 to B3 | AttributeError s6_13_spec_issues (MEASURED, reproduced) | pass | none (live spec and overlay) | pass. The drawn half (evaluate_chain per landing chain) has no Z or B until the redraw; FIX 5 applies to it |
| S6-14 Z/B1/B2 | **not red**: on pre-change modules with the live spec, Z is clean and B1, B2 fire with their reasons (MEASURED) | B1 and B2 give the same closure message | none | FIX 6 |
| KRS Z/B | error on pre-change | pass | none | FIX 1, FIX 2 |
| S3-2-B5 | clean on pre-change, match NO (red_pre.log) | pass | none | pass. The retirement of S3-2-B4 leaves a branch live: FIX 4 |
| K4-B106 | clean on pre-change, "exempt" (red_pre.log) | pass | live S4 drawing, the same as its sibling K4-B76 (1.5 class, accepted) | pass |
| K4-B107 | pass on pre-change (b107_red.log) | **same reason and count as K4-B37** | none | FIX 3 |
| K7R Z/B1 to B3 | K2 passes all three on pre-change (r1b_redfirst.log) | pass | none | pass |
| PGAP Z/B | B by deletion (PGAP_PIECES False) | pass | none | pass, NOTE 1 |
| K4-Z22, K4-B105, S3-2-B4 retired | K4-Z22 fires post-change (retired.log); K4-B105 premise withdrawn | — | — | pass. S3-2-B4: FIX 4 |
| K5SI re-based | old fixtures: Z fired, B1 error (fast run 1); re-based Z clean, B 3/3 (k5si.log) | unchanged | none | pass, NOTE 3 |
| K4NP_EXEMPT `{}` | K4-B106 | — | — | pass |

Selection: accepted. check_sketch.py changed only in run_sketch (keys_read). DEPS is in the selection, and DEPS-Z4 (step14_fixtures.deps_run_s2) runs `cs.main(["s2", ...])` through run_sketch. The families outside the selection whose fixtures call check_sketch are ACC, RUN, SEL, H1, M1C, M1PXK, RSN, SIBL, TMP, DRAW, HELP, PLC and R7. They ran at their --fast members (MEASURED by fixture scan). None of them reaches run_sketch's keys_read lines. RSN-Z and SIBL-Z are clean in r1b_fast.log.

Open mismatches the Engineer lists for the redraw or the Designer: accepted (S6-VERD, K5 S1 struts, K8 guard 1, K4-Z8, labels, guard band ends). One exception: S6-4 and S6-5 (FIX 5).

## 2 FIX

**FIX 1. KRS-B reads clean when KRS-Z ran first in the same process.**
- Cause: `_krs` takes `s3_fixtures.s3_live()`, one shared context per process (`_LIVE["c"]`). `sc.keys_read_of` calls `P.get` on the reported() keys after `P.accessed` is restored, so the shared context keeps them.
- Measured:
  - order B, Z, B in one process: fail 2, pass, **pass** (MEASURED).
  - After one KRS-Z, `liftload.lift_speed_loaded` and `liftload.rapid_speed` are in `s3_live().P.accessed`: True, True (MEASURED).
  - The --fast and selected runs matched because KRS-B went to a worker where KRS-Z had not run first.
- Fix: in `step2r_fixtures._krs`, `c = _s3().s3_ctx()`, a fresh pickled copy for each call.
- Dry run (scratch): order Z, B, Z, B gives pass 0, fail 2, pass 0, fail 2 (MEASURED).

**FIX 2. KRS does not test the call site it was raised for (R2-17i: the record's keys_read).**
- The fixture copies run_sketch's lines 1568 to 1572 and 1580 and never imports check_sketch.
- Measured: with check_sketch.py l.1580 changed to pass `set()` for rpt_acc (scratch), KRS-Z reads clean (MEASURED).
- Fix:
  - Move those lines into `check_sketch.reported_split(ctx, smod, P)` -> (rd, rpt_acc) and `check_sketch.record_keys_read(spec, P, rpt_acc)`.
  - run_sketch calls both. `_krs` calls both on the S3 context with `checks_s3`.
- Dry run (scratch copy, with FIX 1):
  - Z, B, Z, B gives pass, fail 2, pass, fail 2.
  - With `record_keys_read` dropping rpt_acc, KRS-Z fails 2, "keys_read lacks liftload.lift_speed_loaded, liftload.rapid_speed" (MEASURED). That is the call-site B, shown by deletion.
  - The s3 `--rev 0` stub on the patched check_sketch writes keys_read with 390 keys, the same as the live stub wip/s3_checks_r0.json (390), and both lift-speed keys are present (MEASURED).

**FIX 3. Retire K4-B107: it cross-matches K4-B37 (class SW-2, repeat).**
- Both plant the stall_up second number (mu 0.2) and fire the same rule (j) branch (`sc.load_literal_issues`) with the same reason list. K4-B37's 2.R reword made the reasons identical.
- Measured:
  - `--only 'K4-B37,K4-B107'`: sibling_lint 2 issues, "K4-B37: reason and planted count match sibling K4-B107's observed firing" and the converse (MEASURED; also r1/r1b_sel2.log l.940 to 942).
  - Observed reasons: "literal 250 at mu 0.2 against loads() F_stall 333.3273 N" (B107) and "literal 334.33 at mu 0.2 ..." (B37) (MEASURED).
- The D13 (ii) premise is held by S3-2-B5 (stall_torque_up 0.45 not equal to holding) and by K2 expr agreement on liftmotor.stall_torque_up. K4-B107 adds no branch.
- Fix: remove K4-B107 from manifest.yaml (copy to r1/retired/). K4-B105 stays retired with no replacement.
- Dry run (scratch manifest without the row; `--only 'K4-B37,K4-B10*,S3-2-B5'`): B fired 9/9, all match yes, sibling_lint 0 issues over 833 pairs (MEASURED).
- This is the second SW-2 finding after P5f3 NEW 1. It goes to the orchestrator for the A.4 class ruling.

**FIX 4. S3-2 keeps the withdrawn "below holding" branch with no B, and a spec without `relation` re-admits the 0.45 N m cap.**
- checks_s3.py l.252: `elif not ctx.P.get(k) < hold:` is the 1.5 form. S3-2-B4, its B, is retired.
- Measured on the live code (scratch):
  - `cap_key.relation` removed, stall_torque_up 0.45: S3-2 **pass**, "least margin 6.06".
  - relation removed, 0.6: fail, "not below".
  - (MEASURED)
- Deleting one spec line restores the cap that D13 (ii) withdrew, and no control sees it.
- Fix: replace the `elif` branch with:

  `else: issues.append(f"stall_up cap: spec error, cap_key relation {ck.get('relation')!r} (D13 (ii): only 'equal')")`

  Re-plant S3-2-B4 as `s3_ctx(spec_mut=<pop cap_key.relation>, values={"liftmotor.stall_torque_up": 0.45})`, with reason ["stall_up cap: spec error, cap_key relation"].
- Red on the pre-change code: pass (above).
- Dry run (scratch checks_s3.py, restored after):
  - Z pass, least margin 6.06.
  - B5 fail 1.
  - relation removed at 0.45: fail 1 "spec error, cap_key relation None".
  - relation removed at 0.6: fail 1.
  - (MEASURED)

**FIX 5. The 20 S6-4 and S6-5 mismatches do not clear at re-accept of S1 and S2.**
- The S6 fixtures read frozen copies: `s6_fixtures.RECORDS = ("s1_checks_r10.json", "s2_checks_r11.json", "s3_checks_r9.json", "s4_checks_r2.json")` (l.38), loaded from fixtures/record_tree by `_records_mem` (l.318 to 333) into `ctx.records_mem`. `checks_s6._records` reads records_mem before docs/ (l.401 to 402).
- Measured: r1b_sel2 observed reasons on S6-4-Z and S6-5-Z name "S1 s1_checks_r10.json: pair foot_plate_a|base_plate absent; S2 s2_checks_r11.json: ..." (MEASURED).
- An --accept of S1 r15 and S2 r15 writes docs/sketches only, so these 20 controls stay red. The drawn halves of S6-13 (foot_plate|base_plate face_record, S1 and S2 certifiers) and S6-14 read the same frozen set at the redraw.
- Fix:
  - Move the item from "Records (clear at re-accept)" to the redraw harness scope: after S1 r15 and S2 r15 are accepted, add frozen copies to fixtures/record_tree and point RECORDS (S1, S2 entries) at them. The fixtures then still read no mutable record.
  - Re-show the S6-4 and S6-5 Bs on the new set: the r1b_sel2 B counts carry +2 foot_plate issues each.
  - Show one B red: the new frozen S1 record without foot_plate_a|base_plate.
- No value set; no dry run.

**FIX 6. S6-14 red evidence is wrong in kind, and the S6-14 check body has no control.**
- The fixtures `_s6_14` call `chain_spec_issues` (1.x). On pre-change modules (r1/pre_mods) with the live spec:
  - s6_14_z pass, "chain park_pin lint clean, closed".
  - s6_14_lug fail 1, "closed chain does not return to its first member (park_pin_lug)".
  - s6_14_housing fail 1, "closed chain does not return to its first member (ring)".
  - (MEASURED; the Engineer's own r1b_redfirst.log line 6 shows the same for B1.)
  - With the pre-R1b s6_spec.yaml: Z KeyError 'S6-14', B1 and B2 KeyError 'park_pin' (MEASURED).
- The red is the spec, not "S6-14 absent from pre-change CHECKS". The new code under S6-14 is the `CHAIN_NEED` entry ("park_pin_lug", PLAN_AXES) and the `_chain_check("S6-14")` registration. Neither is run by any control.
- Fix:
  - Restate the red in section 8.4 as "pre-change spec: KeyError 'park_pin'".
  - Add S6-14 to the redraw harness scope next to S6-13: a drawn Z through the CHECKS entry on the redrawn S6, and a B with park_pin_lug removed from the inset (fails closed, cause absent).
- No value set; no dry run.

## 3 NOTE

1. PGAP fixture: `f"... {g:.3f} mm"` raises TypeError when `g` is None, so the `bad = g is None` branch returns an error, not a firing. Guard the format when the S1 redraw lands.
2. S6-13-B3 and the Designer's bolt table:
   - Centroid method 479.2 N at 249.2 N m. The Designer's 462.4 N at 119.57 N m scales to 963.7 N at 249.2 N m (DERIVED).
   - Both are below 1755 N, so S6-13-Z holds on either method. B3 (3115.0 N) fires on either.
   - The method is the Designer's call (rspec 8.7 item 3). It does not block this sign-off.
3. K5SI: the four re-based controls test the stand-in admission code, which no live spec row uses now. Retire the controls and the admission code in the same S6 drawing-pass edit, the drawing pass as the Engineer states. Neither goes without the other.
4. S6-14-B2 plants the same closure issue class as B1 (different link). Keep it in the manifest; it is not in fast.yaml.

## Gameplan lines to change

none
