## Corrections to the brief

1. **"Red: error on pre-change code" is not a red.** The revision files PLANCVX-B, SIDEHID-B, PLANCVX-Z, SIDEHID-Z and RINGI-B red as "error on pre-change code" (rrevision section 1 and section 4, redfirst.log). An error proves the function is new. It does not prove the pre-change harness accepted the defect. My R3 Correction 1 said the same: an erroring fixture is no red. The project form for this is a PRE-Z with the flag off (Q-PRE-Z, TXL-PRE-Z, STUBE-PRE-Z and others, manifest l.1155 to 1197). The flags are already in the code: PLAN_CONVEX_LINT (sketch_common l.3421, its comment says "PLANCVX-B by deletion") and SIDEHID_CHECK (l.9724, its comment names "SIDEHID-PRE"). No such control is in the manifest (MEASURED, grep). See NEW 2.
2. **The FIX 2 remainder is wider than rrevision Correction 3 says.** stand_in_issue has no caller. node_issues and strut_px_issues are called only by orphan fixture functions whose controls are retired: step15r2b_fixtures.py l.691 to 710 (NODE) and step15r4_fixtures.py l.26 (HDPX). STAND_IN_CENTRELINE is still planted False by the R-ST B3 fixture, step15d_fixtures.py l.591, and that control is retired (MEASURED, grep). stand_in_x and stand_in_class are still called (l.10861, 11193, 11293) and return None on every valid spec.

Runs were made on a scratch copy of docs/sketches, params.yaml and ASSEMBLY.md at D:/Unleashed Robotics/_scratch/cutjig/open2/r4r_swe/sk/. Logs are in r4r_swe/logs/ and scripts in r4r_swe/scripts/. Each mutant was restored and checked byte-equal against the live file (cmp). TMP held 2 entries before the runs and 2 after; a per-run root, cutjig_run_*, appeared during the controls run and was removed at exit (MEASURED). No process was stopped. docs/sketches was not written.

## 1 FIX status

| FIX | Status | Control or measurement (all MEASURED unless tagged) |
|---|---|---|
| FIX 1 (S6-14 window, NEW 1 open half, A.4 (A)) | **CLOSED** for the window | See section 2. B15 fires 1, window 2.00, matching my hand value 279 - 277 = 2.00 (DERIVED). The pre-R4 expression (trip = band[1] + clear) passes 0 on the B15 plant, so the red is by behaviour. B12 fires 1, window 3.00, matching my hand value 274 - 271 = 3.00 (DERIVED). The withdrawn-tip branch change has no B: see NEW 3. |
| FIX 2 (retire stand-in and strut-depth controls) | **CLOSED** for the controls; the code remainder is carried as a NOTE | All 14 ids are absent from manifest.yaml and fast.yaml (grep count 0 each). They are filed in r4/retired/R4_retired.yaml, as K4-B107 was. The call sites are gone from K5 and K8. The dead functions and orphan fixture functions are listed in Correction 2. They can produce no verdict on a valid spec, so I carry them as NOTE 2 and do not hold the signature for them. |
| FIX 3 (S6-7 section_full strut refused) | **CLOSED** | checks_s6 l.503 to 505 returns the refusal. S6-7-B7 fires 1 (live_sel.log); the revision shows the pre-change code passing 0. RST-B2: the "top node" substring is gone, and it fires 6, planted 6 (sel9r.log). |
| FIX 4 (HDEP-B) | **CLOSED** | Fires 1, planted 1, match (sel9r.log). |
| FIX 5 (CALL-B1, CALL-B3, STUB-B, STUB-B2) | **CLOSED** | CALL-B1 fires 2 (planted 2). CALL-B3 fires 1. STUB-B and STUB-B2 fire 1 each. All match (sel9r.log). |
| FIX 6 (whole-drawing re-counts) | **CLOSED** | RCV1-B 11, RSP-B3 129, K8-B54 176, K4-B26 5, all match (sel9r.log). RSP-B3 129 is my R3 count of 128 plus the K7 verdict line the revision explains. K8-B54 176 equals my R3 count. The added-row list for K8-B54 could not be recovered from a stored issue list. The count and reason match, so I do not hold it. |
| FIX 7 (K7-B13, K7-B20) | **CLOSED** | K7-B13 fires 1. K7-B20 fires 52 (planted 52, my R3 value 52). Both match (sel9r.log). |
| FIX 8 (BUDGET) | B3, B5 **CLOSED**; B4 **OPEN by dependency** | B3 fires 4, B5 fires 1, both match. B4 reads 3 against planted 10, reason mismatch (sel9r.log). B4 waits on the label picks returned to the Designer (rrevision 5.4), as my FIX 8 stated. It is not an Engineer repeat. It stays a known mismatch in any full --controls run until the picks land. |
| FIX 9 (LWITH, LPOSES premise filter) | **CLOSED** | LWITH-Z clean, LWITH-B 6, B2 1, B3 4; LPOSES-Z clean, LPOSES-B 8, B2 4, B3 2. All match (sel9r.log). |
| FIX 10 (selection) | **CLOSED** | r4/logs/selection.txt holds STUB, N1, N1F, NF and OWNCALL, plus every full_only family. HDPX and NODE are retired. --controls --fast ran: 238 controls, 0 mismatches (rrevision section 4). |
| NOTE 1 (literal plants B8, B9, B11) | carried | Unchanged. Agreed as a NOTE (rrevision 5.8). |

## 2 S6-14 under the R4 code (probe.log, dry614.log)

trip = park_pin.lug_s_out + park_pin.switch_withdrawn_clear (checks_s6 l.1346). The window is max(0, min(band[1], tip_w) - max(band[0], trip)), with band read from the park stack. band[1] no longer cancels.

| Plant | R4 code | Pre-R4 expression (trip = band[1] + clear) |
|---|---|---|
| live (clear 10) | pass, trip 284.00, window 0 | pass |
| clear 0 / 3 / 12 | pass, window 0 each | |
| clear -3 (B12) | fires 1, window 3.00 | fires 1, window 3.00 |
| lug drawn +5, clear 3 (B15) | fires 1, window 2.00 | **pass 0** |
| lug drawn +15, live keys | fires 2: withdrawn tip -3 outside the drawn outer s 289; window 2.00 | fires 1 (withdrawn tip only) |
| lug drawn +3, clear 3 | pass, window 0 (band end 277 = trip 277) | |
| lug drawn -10 | fires 1: engagement 10.00 below 20 (pin-at-park branch) | |

The lug drawn past its key now opens the window, which is the case NEW 1 was about. B12 remains the B for the negative-clear domain, as R3 ruled. Its red by reason is acceptable there, because the pre-R4 code computes the same window and only the message changed.

## 3 New findings (introduced by R4)

**NEW 2 (class repeat: a B not red by behaviour on the pre-change code; R3 NEW 1 and R3 Correction 1).** PLANCVX and SIDEHID are wired into K2 (sketch_common l.3471) and K8 (l.8578). Their Bs call plan_convex_issues and side_hidden_issues directly, never through K2 or K8. Measured effect:

| Mutant | PLANCVX-Z, -B, SIDEHID-Z, -B, K2-* (14 controls) | K2 on the filed-L S6 spec | K8 on S1 load, SIDE_HIDDEN False, script_paths set |
|---|---|---|---|
| live | all match | fail, 1 PLANCVX issue | fail, 22 SIDEHID issues |
| both call lines deleted | **all match** (mut_wiring.log, Z 4/4, B 10/10) | pass | pass, 0 |
| PLAN_CONVEX_LINT False, SIDEHID_CHECK False | not run as controls (no PRE-Z exists) | pass | pass, 0 |

(dry.log, mut_wiring.log)

Deleting either call leaves the whole suite green. No other fixture sets SIDE_HIDDEN or calls either function (grep). K8 controls built on the builders' S1 drawing carry script_paths [] and stop at the new gate (DERIVED from l.9930). The suite does not show that the two checks run in K2 and K8, and the gate's on side (a drawing of record) has no B through K8.

**FIX, smallest form.** Each step is shown by dry.log.
- PLANCVX-B runs sc.CHECKS["K2"] on the filed-L S6 context and keeps the issues containing "PLANCVX". SIDEHID-B runs sc.CHECKS["K8"] on the SIDE_HIDDEN False load figure, with script_paths [s1_side_poses.py], and keeps the "(side depth, SIDEHID" issues. Planted counts stay 1 and 22.
- Add PLANCVX-PRE-Z (PLAN_CONVEX_LINT False on the B plant: silent) and SIDEHID-PRE-Z (SIDEHID_CHECK False on the B plant: silent), to the PRE-Z form.
- Red: with the call deleted or the flag off, K2 passes and K8 shows 0 SIDEHID issues on the plants (MEASURED, dry.log).
- Cost: two controls and two fixture edits. SIDEHID-PRE-Z is full_only, like SIDEHID. PLANCVX-PRE-Z can sit in --fast.

RINGI is a control of a fixture. Its RING_DISK branch exists for the B alone, and its red is "error". It costs two fast-tier controls and guards S6-VERD against the r 262 disk coming back. I do not hold it, but its Z checks no equality with s6_ring_gear.py, so it guards the one old state only.

**NEW 3 (S6-14 withdrawn-tip branch reads the drawn lug with no B; same class as NEW 1; under A.4 (A) it goes to Sean).** FIX 1 bullet 2 had the branch read lug_out = max(band[1], s_out) (l.1328). I specified no B for it. The gap is in my FIX text, not in the Engineer's application.

Measured with the mutant lug_out = s_out (probe.log, dry614.log):
- Z, B8 to B15 all still match.
- Lug drawn +5 at live keys: R4 fires 1, "withdrawn tip s 286 only 7 outside the lug (drawn outer s 279), want park_pin.switch_withdrawn_clear 10". The mutant passes 0.
- In that domain (lug drawn 0 to 10 past its key at live keys), the window is 0 and this branch is the only detector.

**FIX.** Add S6-14-B16: park_pin_lug drawn 5 past park_pin.lug_s_out, live keys, planted 1, reason "outside the lug (drawn outer s 279)". It is one row on the existing step2r4 `_s6_14` mutator. The red is by behaviour: the mutant passes 0. This is mechanical. I recommend Sean rule it applied as written rather than send it back for a fix pass.

## 4 Rrevision section 5: NOTE or FIX

| Item | My position |
|---|---|
| 5.1 S6 node-cut strut section form | Agree, NOTE. S6-7-B7 now refuses any strut in section_full, so no undrawn form passes a check. |
| 5.2 park pin option (b) | Agree, NOTE. The K7 one-plan-figure premise refuses it (measured). S6-14 reads the withdrawn tip from the keys, and B8 and B9 cover that branch. |
| 5.3 deferred not_drawn entries (4.1, 4.5, 4.6) | Agree, NOTE. Each carries its cause, and the converse re-judges them (RCV1-B 11). |
| 5.4 labels returned to the Designer | Agree, NOTE: a design convention pick, not a harness defect. Condition: the M2-R record lists BUDGET-B4 as a known mismatch tied to these picks, and S1 K4 (19/20) and S2 K4 (18/19) as open. |
| 5.5 raisers confirm the text corrections | Agree; process only. |
| 5.6 Loftsman N2, S2 tip_force re-run after S1 r15 acceptance | Agree, NOTE (order). |
| 5.7 Topologist K8 side predicates, TP2R-19 | No measurement from me. Agree as a NOTE from the harness side, subject to the Topologist's re-check. |
| 5.8 SWE NOTE 1 | Agree, NOTE. |
| 5.9 SWE FIX 2 remainder | Agree, NOTE (my NOTE 2). Delete at the next harness edit: stand_in_issue, node_issues, strut_px_issues, the orphan fixture functions (step15r2b l.691 to 710, step15r4 l.26 and its callers, step15d R-ST B3 at l.591), and STAND_IN_CENTRELINE with its branch. Keep stand_in_x and stand_in_class only while the converse and the not_drawn class rule call them. |

**NOTE 2.** This is the FIX 2 code remainder (Correction 2), carried, and it does not hold the signature.

## 5 Runs

| Run | Result | Wall |
|---|---|---|
| `--controls --only 'PLANCVX-*,SIDEHID-*,K2-*,S6-14-*,S6-7-B7'` (live_sel.log) | Z 6/6, B 26/26, sibling_lint 0 over 320 pairs | 80.3 s |
| same families, both call lines deleted (mut_wiring.log) | Z 4/4, B 10/10: all still match | 75.7 s |
| `--controls --only` with the 23 FIX 4 to 9 controls (sel9r.log) | Z 2/2, B 20/21. BUDGET-B4 mismatches: 3 against 10, reason. sibling_lint 0 over 402 pairs | 503.6 s |
| probe.py (S6-14 values and mutants) | section 2 | under 60 s |
| dry.py (K2 and K8 entry points: live, call deleted, flag off) | NEW 2 | about 3 min |
| dry614.py (B16 candidate and mutant) | NEW 3 | under 60 s |

Every result in the table is MEASURED. No full --controls run was made.

## Verdict: NOT SIGNED

- FIX 1 to FIX 10 are closed, except BUDGET-B4, which is open by dependency on rrevision 5.4.
- Open: NEW 2 (class repeat, goes to the orchestrator for A.4) and NEW 3 (same class as NEW 1, goes to Sean under A.4 (A); mechanical, one row).
- I sign when PLANCVX-B and SIDEHID-B run through K2 and K8, PLANCVX-PRE-Z, SIDEHID-PRE-Z and S6-14-B16 are filed, and each is shown red as given in section 3.

## Gameplan lines to change

none
