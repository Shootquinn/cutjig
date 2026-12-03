## Corrections to the brief

none

Verdict: **NOT SIGNED**. FIX 1 to 6 CLOSED. One new finding, NEW 1, a class repeat (branch with no B; the class of R1s FIX 4). It goes to the orchestrator for an A.4 ruling.

Runs were on a scratch copy of docs/sketches and params.yaml under _scratch/cutjig/open2/r1r_swe/sk/. The copy was taken from the live tree as it stands. Logs are in r1r_swe/logs/ and scripts in r1r_swe/scripts/. TMP held 2 entries before the runs and 2 after (MEASURED). No process was stopped.

Selection (2.R block, Design Note 44 D3): `--controls --only 'K4-B37,K4-B108,S3-2-Z*,S3-2-B5,S3-2-B6,KRS-*,S6-14-*'`, 16 controls, wall 23.6 s, Z clean 4/4, B fired 12/12, sibling_lint 0 issues over 262 pairs (MEASURED, sel.log). The other probes call the fixture functions in process (probe.py, probe2.py) and run no --controls.

## 1 FIX status

| FIX | Status | Control or measurement |
|---|---|---|
| 1 KRS order | CLOSED | `_krs` builds `_s3().s3_ctx()` for each call. Order Z, B, Z, B in one process gives pass 0, fail 2, pass 0, fail 2 (MEASURED, probe.log). |
| 2 KRS call site | CLOSED | `check_sketch.reported_split` and `record_keys_read` are called from run_sketch (l.1586, l.1594) and from `_krs`. With `record_keys_read` patched to drop rpt_acc, KRS-Z fails with 2 issues, "keys_read lacks liftload.lift_speed_loaded, liftload.rapid_speed". Restored, it passes (MEASURED, probe.log). |
| 3 K4-B107 | CLOSED | K4-B107 is absent from manifest.yaml and fast.yaml (MEASURED). The retired row is at pf_r/retired/K4-B107.yaml. K4-B108 is the only B row carrying "stall_up uplift literal" or "against loads() n F_stall_up - W" (MEASURED). Live, it fires 1: "uplift literal 111.83 at mu 0.15 against loads() n F_stall_up - W 418.9104 N" (MEASURED). On the pre-change tree, rule (j) gives 0 issues (pf_r/logs/redfirst_pre.log, read). sibling_lint is 0 with K4-B37 in the same run (MEASURED). This meets the orchestrator's A.4 terms. |
| 4 S3-2 relation | CLOSED | The `else` branch is now a spec error (checks_s3.py l.252 to 253). S3-2-B6 fires 1, "cap_key relation None" (MEASURED). Two plants outside the manifest also fail 1 each, as the fix requires (MEASURED): relation removed at 0.6, and relation 'below' at 0.45. Pre-change: pass, least margin 6.06 (redfirst_pre.log). |
| 5 S6-4/S6-5 frozen records | CLOSED | step2_engineer_rspec.md 8.5 item 1 moves the item to the redraw harness scope. That scope covers four things: frozen S1 r15 and S2 r15 copies in record_tree, RECORDS re-pointed, B counts re-shown, and one B red on a frozen S1 record without foot_plate_a\|base_plate. s6_fixtures.RECORDS still names r10/r11 until then, which is expected. |
| 6 S6-14 evidence and body | CLOSED | 8.4 restates the red as "pre-change spec: KeyError 'park_pin'". S6-14-Z and S6-14-B1 to B7 now call `checks_s6.s6_14_spec_issues`, the spec half that the `s6_14` CHECKS body calls (l.1353). All eight match (MEASURED, sel.log). The drawn half (`CHAIN_NEED` park_pin_lug, `evaluate_chain` per chain) is in the 8.5 item 1 redraw scope: a drawn Z, and a B with park_pin_lug removed from the inset. |

## 2 New finding

**NEW 1 (class repeat: branch with no B, the class of R1s FIX 4). Four S6-14 spec-half branches added by the fix pass (Systems Engineer FIX 5, 6) have no B. The enable-window branch computes a constant.**

Every plant below reads clean on the pre-change code: pre-change S6-14 reads neither the pin geometry nor the switch keys (redfirst_pre.log). No S6-14 B row in manifest.yaml carries "withdrawn tip", "engagement " or "not through the block" (MEASURED).

| Branch (checks_s6.py) | Plant | Observed (MEASURED, probe.log, probe2.log) | B in manifest |
|---|---|---|---|
| withdrawn tip outside the lug by switch_withdrawn_clear (l.1333) | park_pin.switch_withdrawn_clear 40 | fail 1, "withdrawn tip s 286 only 12 outside the lug (s 274), want park_pin.switch_withdrawn_clear 40" | none |
| withdrawn tip inside the block (l.1335) | park_pin.stroke 51 | fail 1, "withdrawn tip s 305 outside the block s 284 to 304" | none |
| stack_pin_issue, engagement (l.700) | park_pin row start shifted +5 in plan_poly (spec_mut) | fail 1, "engagement 15.00 (lug outer s 274.00 less pin tip s 259.00) below park_pin.engagement 20" | none |
| stack_pin_issue, pin through the block (l.702) | park_pin.block_s_in 250 | fail 1, "pin s 254.00 to 304.00 not through the block s 250.00 to 304.00" | none |

- **Keys alone cannot fire the engagement branch.** The park_pin row starts at `park_pin.lug_s_out - park_pin.engagement`, so the stack engagement equals the key. Planting park_pin.engagement 30 does not fire it; it fires the two withdrawn-tip branches instead (MEASURED). The B has to plant the row, as above.
- **The window branch on its no-leaf path computes a constant.** Line 1337 reads `max(0.0, s_out - (s_out + clear))`, which is `max(0, -clear)`: 0 for every filed value. switch_withdrawn_clear 0 still reports "window 0" (MEASURED). S6-14-Z prints "window 0" as if it were a result, but no filed key moves it.
- **Where addendum 2 (g) is actually held.** The latched-out enable rests on the withdrawn-tip clearance branch, and that branch has no B.

Fix:
1. Add four B rows to manifest.yaml through `_s6_14` with the plants above, one per branch. The reasons are:
   - "withdrawn tip", "outside the lug", "want park_pin.switch_withdrawn_clear"
   - "withdrawn tip", "outside the block"
   - "pin at park: engagement", "below park_pin.engagement"
   - "pin at park:", "not through the block"

   Each B is planted 1 and shown red on pf_r/sk_pre.
2. Replace the no-leaf window expression with 0 and the text "no trip leaf (latched-out enable)". This drops a computed-looking constant.
3. Run sibling_lint on the S6-14 family after the edit.

No value is set, so no dry run is needed beyond the plants above.

## 3 NOTE

1. The rfixes table row for SWE FIX 2 says "KRS-B by deletion at the call site". The manifest KRS-B plants KEYS_READ_RPT False, which sits in sketch_common and not at the call site. The call-site deletion is a dry run (redfirst_post.log; probe.log), not a manifest control. A run_sketch edit that bypassed `record_keys_read` would read clean. That is accepted as scoped in FIX 2, and does not block.
2. step2_engineer_rspec.md 8.4, S6-14 row, still has the R1b rule text ("chain park_pin lint clean and closed", B1 and B2 only). The live chains are park_pin_down and park_pin_up, with B1 to B7. The row should be restated when NEW 1 is fixed.
3. uplift_literal_issues has two spec-error branches with no B: "no '= <value> ... at mu <m>' form" and "mu not a thread_mu value". Both fail closed, so deleting either cannot admit a wrong literal silently. No B is asked.

## Gameplan lines to change

none
