## Corrections to the brief

1. **The --fast excess comes from run-to-run variance across the controls the two runs share. The smokes are only the controls listed over 60 s.** The L7 --fast record holds 244 controls. The L9 record holds 242, and they are the same set less S6-VERD and S6-VERD-B (MEASURED, the two partial JSONs in docs/sketches/wip/fixtures, 024117Z and 042553Z). Over the 242 shared controls, L7 sums 1341.8 control-s and L9 sums 1430.9 (MEASURED), so +89.1 s on unchanged controls (6.6 %, DERIVED). 120 of 242 controls ran slower. The largest rises are in families that L9 did not touch: ARROWV-Z 10.9 to 23.0 s, PLC-Z 24.2 to 34.8, PREM-B 5.4 to 15.8, K4UNPL-Z/B +9.8 each (MEASURED). The N13 prediction of 1341.8 was correct for the set it priced.
2. **An --only run writes a partial JSON under wip/fixtures/ in the tree it runs in.** So the runs below were made on a copy of docs/sketches and params.yaml (PNGs excluded) at _scratch/cutjig/open2/l10s/live/. Nothing was written under docs/sketches.

Scratch: D:/Unleashed Robotics/_scratch/cutjig/open2/l10s/ (live/ copy, logs/ctl_only.log). TMP D:\Unleashed Robotics\_scratch\cutjig\tmp had 2 entries before (mpl, system-commandline-sentinel-files) and 2 after, with the same names. During the run a cutjig_run_* root that I did not start was present, and its owner removed it (MEASURED).

## 1 Items

| Item | State | Control or measurement |
|---|---|---|
| FIX 7 (a) to-ground link read from the spec | CLOSED | step15c_fixtures.lint_b3 l.70 to 76: ground = the moment branch closes_on (base_frame, s6_spec l.3924). The drop predicate is branch moment and pair[1] == ground. It matches exactly one link, [foot_bolt_c, base_frame] (s6_spec l.3936). foot_moment_a/b/c are separate branch names, so the predicate does not match them. No pair literal remains. |
| FIX 7 (b) `_drop` raises on zero matches | CLOSED | l.35 to 43 raise ValueError when keep has the same length as the chain. L9 drop.log shows the as-filed predicate raising (read). A missing closes_on makes `next()` raise StopIteration, which is also an error (DERIVED). |
| FIX 7 (c) LINT-B3 re-based, red first | CLOSED | Manifest l.937: reason "branch moment of a closed chain ends at foot_bolt_c with no closes_on", planted at the default of 1. Live: fires 1 of 1, match yes, and the observed reason is the dry-run text from lconfirm (MEASURED, ctl_only.log). The substring "of a closed chain ends at" occurs once in the manifest (grep -cF 1, MEASURED). Red: on l9/red (as-filed fixture) it fires with "ends at base_frame", a reason mismatch (L9 red_l9.log, read). LINT-Z and B1, B2, B4 to B7 all match (MEASURED). |
| N13 S6-VERD to full_only | CLOSED (fix); remainder NOTE to P6 | fast.yaml l.35 carries the S6-VERD entry in full_only with the reason as proposed. The fast list has no S6-VERD (grep). FAST-Z clean and FAST-B4 45 of 45 (MEASURED). **Rule on the remainder: NOTE to P6, no fix.** Wall is 168.0 s, inside 180 (L9, read). Control-seconds is a reported value: check_sketch.py l.1249 to 1274 lists the controls over 60 s and the exit code ignores the figure (read). The two listed controls are smokes, and the rule keeps them. The 30.9 s over 1400 is less than the 89.1 s variance on the unchanged set (Correction 1). Moving a smoke to full_only would trade S1 or S6 build coverage in every (d) iteration to absorb timing noise. That is ceremony. P6 should price the budget against a repeat-run spread before it moves anything. |
| N12 stale S2-9 in STUB_EXPECT | CLOSED | checks_s2.py l.434 to 437: no S2-9 in STUB_EXPECT or STUB_CAUSE. grep "S2-9" in checks_s2.py returns 0 lines (MEASURED). |
| N11 prune radius | CLOSED | checks_s2.py l.552 subtracts D / 2 / cos(pi / sc.PLAN_NGON). Live S2-8 least distances: fixed 2.00, free 1.50 (MEASURED, S2-8-Z reason), unchanged from lconfirm. |
| S2-8 head model | CLOSED | The model reads loadcell.carrier_bolt_s, _z, _head, web_t, jackscrew.pitch_radius and the spec key free_end_carrier, with no literals (l.519 to 539). Hand check (DERIVED), inner head at s 205 - 23.5 = 181.5, column D10 at s 174 + 12 = 186, \|t\| 47 - 7.5 = 39.5, head \|t\| 33 to 35.8. Row 980.5 lies inside the band: half-width 3.5, ds 1.0, dt 3.7, intrusion 5 - 3.833 = 1.17. Row 993.5 sits 2.0 above the band top at 955.5 + 30 + 6 = 991.5: half-width 2.872, ds 1.628, intrusion 0.96. The other heads and columns stand clear, which gives 2 per screw and 6 in all. This matches the live reason "6 ... up to 1.17 mm" and the Loftsman values. The branch fails closed: any free_end_carrier value other than "unbolted", including none, makes each intrusion an issue. |
| S2-8-B3 red first, unique reason | CLOSED | Live: fires 6 of 6 and lists the six expected issues (a, b, c x 980.5 / 993.5 at 1.17 / 0.96, MEASURED). Red on l9/red: clean 0 of 6 (L9 red_l9.log, read). The substrings "free end, M4 carrier-bolt head at s" and "(carrier bolted)" each occur once in the manifest (grep -cF, MEASURED). The B3 text does not contain the B2 reason "a free M6 at s 186, \|t\|". sibling_lint finds 0 issues over 68 pairs in this run (MEASURED) and 0 over 38598 in L9's selected run (read). The fixture mutates only the spec key and reads live params, with no record dependence. If the heads move, B3 goes red. S2-8-Z, B1 (9) and B2 (12) still match (MEASURED). |

Run (ctl_only.log, on the copy): --controls --only S2-8-Z, B1 to B3, LINT-Z, B1 to B7, FAST-Z, B1 to B5. Results: 18 controls, Z 3 of 3, B 15 of 15, sibling lint 0 over 68 pairs, exit 0. Wall 34.8 s, 147.5 control-s (MEASURED).

## 2 New findings (L9)

none

## Verdict

SIGNED. FIX 7 (a) to (c), N13 (with the remainder ruled NOTE to P6), N12, N11, the S2-8 head model and S2-8-B3 are CLOSED. NOTEs carried: N13 remainder (P6: price the 1400 budget against a repeat-run spread before moving any smoke), N14 (Designer minimums), NOTE 1 and NOTE 2 from the re-check.

## Gameplan lines to change

none
