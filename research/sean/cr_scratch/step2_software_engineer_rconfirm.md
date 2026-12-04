## Corrections to the brief

1. **"Red on the pre-change code" for B8 to B11.** On t0a (the R1s tree, branches present, no B) all four fire, so they are not red there. On t0b (before the R1s fix pass) every fixture errors, which is no red. Each one's red is its own branch deleted: S6-14 then reads pass 0 under the plant (r2/logs/t0_redfirst.log, read; re-run here, MEASURED, r3s/logs/delete.log). That is the right red for a B added to cover a branch that was already there.
2. **The R2 section 4 item 9 list is incomplete.** Six more controls mismatch on the live tree. They are in families R2's selection C did not run, and those families read the S6 struts or callout_hanger: STUB-B, NODE-B, HDPX-B, HDPX-B2, HDPX-B3, HDPX-PRE-Z (MEASURED, r3s/logs/selX.log). They are dispositioned in FIX 2 and FIX 5, and FIX 10 covers the selection.
3. **The item 9 controls are all still open.** The brief and rdraw section 3 D read as if some item 9 controls had been cleared after selection C. All 22 still mismatch on the tree as it stands (MEASURED, sel9.log): Z 0/2, B 0/20.

Runs were made on a scratch copy of docs/sketches and params.yaml at D:/Unleashed Robotics/_scratch/cutjig/open2/r3s/sk/. Logs are in r3s/logs/ and scripts in r3s/scripts/. TMP held 2 entries before the runs and 2 after (MEASURED). No process was stopped.

## Verdict on NEW 1: NOT CONFIRMED

The four-branch half is closed: B8 to B11 exist, each is red by deletion, and each is green now. The window half is open. Its value can be non-zero only when park_pin.switch_withdrawn_clear is negative. That was already true of the expression NEW 1 named. In the new expression the drawn lug band cancels out, so the "read against the lug band" claim reads nothing (section 2). B12's red rests on the reason text alone. That is not an acceptable red for an expression that claims new behaviour.

## 1 S6-14: the four branch Bs

| B | Branch (checks_s6.py) | In manifest | Red | Green now |
|---|---|---|---|---|
| S6-14-B8 | withdrawn tip outside the lug by switch_withdrawn_clear (l.1337) | l.1309, planted 1 | branch deleted: pass 0 | fires 1 |
| S6-14-B9 | withdrawn tip inside the block (l.1339) | l.1310, planted 1 | branch deleted: pass 0 | fires 1 |
| S6-14-B10 | stack_pin_issue engagement (l.703) | l.1311, planted 1, the row is planted (the key cannot fire it) | branch deleted: pass 0 | fires 1 |
| S6-14-B11 | stack_pin_issue pin through the block (l.705) | l.1312, planted 1 | branch deleted: pass 0 | fires 1 |

Every cell is MEASURED: delete.log for the red column, s614.log for the green column. Each reason is unique: sibling_lint 0 issues over 182 pairs (MEASURED).

**S6-14 family tally** (`--controls --only 'S6-14-*'`, MEASURED, s614.log): Z clean 2/2, B fired 14/14, every row match yes, sibling_lint 0 over 182 pairs, wall 26.8 s.

**Fixtures.** The spec-half fixtures (`_s6_14`) read the live s6_spec.yaml and params.yaml. A spec check is meant to read those. The drawn half (Z2, B13) reads the frozen records in fixtures/record_tree, not docs/sketches. Neither depends on a mutable accepted record. NOTE 1 covers the plant literals.

## 2 The enable window

The code (checks_s6.py l.1356 to 1360) computes:

- trip = band[1] + clear
- window = max(0, min(band[1], tip_w) - max(band[0], trip))

band[1] is the outer s of the drawn lug, read from the park stack. Since trip sits at band[1] + clear, the term min(band[1], tip_w) - trip is at most -clear. The window is therefore max(0, -clear), clipped by the band width. That is the old expression.

**Values (MEASURED, probe.log):**

| park_pin.switch_withdrawn_clear | Window |
|---|---|
| 0 | 0 |
| 1e-6 | 0 |
| 3 | 0 |
| 6 | 0 |
| 10 (live) | 0 |
| 12 | 0 |
| -0.5 | 0.50 |
| -3 | 3.00 |
| -80 | 79.00 |
| -100 | 79.00 (clipped at the band width 79) |

**Can it be non-zero?** Yes, but only with a negative clear. The plant -3 fires: "enable trip s 271.00 ... enable window 3.00" (MEASURED). No value in the filed domain (0 to 12, Design Note 47 addendum 2 (g)) moves it.

**The lug band is read but cancels.** Two plants draw the lug past its key, park_pin.lug_s_out (274), by editing the park_pin_lug plan_poly (MEASURED, probe.log):

| Plant | Live code | With trip = park_pin.lug_s_out + clear |
|---|---|---|
| Lug drawn to s 279, clear 3 | pass 0: "enable trip s 282.00 against the lug band s 195.00 to 279.00, window 0" | fires 1, window 2.00 |
| Lug drawn to s 289, live keys | pass 0. The withdrawn tip (s 286) never leaves the drawn lug, and no S6-14 branch sees it. | fires 1, window 2.00 |

The switch is set from the key, so a lug drawn past the key leaves the lift enabled with the pin still in the lug. The live check passes both plants. With the one-line mutant, the Z still passes and B12 and B14 still fire.

**B12 red by reason.** Reverted to the old expression, B12 fires 1 with the same window 3.00, and the Z is unchanged (MEASURED, probe.log, mutant 1; rdraw Correction 3 agrees). The reason substring "enable trip s" separates old from new only because the message was reworded.

**Ruling.** A reason-only red is acceptable when the change under test is the message. Here the change claimed a new computation, so its B has to fail on the old computation by behaviour. B12 does not. B12 stays as the B for the negative-clear domain. It is not the red for the window replacement. FIX 1 gives the window a computation that reads the drawn lug, and a B whose red is behavioural.

## 3 FIX items (applied by The Engineer at R4)

**FIX 1 (S6-14 window, NEW 1 open half).** In checks_s6.s6_14_spec_issues:

- Set the trip from the key: trip = park_pin.lug_s_out + park_pin.switch_withdrawn_clear. Hold it against the drawn lug band [band[0], band[1]] from the park stack.
- The withdrawn-tip clearance branch reads the drawn outer s: tip_w - max(band[1], s_out) >= clear.
- The message names the key, for example "enable trip s 277.00 (park_pin.lug_s_out 274.00 + park_pin.switch_withdrawn_clear 3) inside the drawn lug band s 195.00 to 279.00".
- New B S6-14-B15: park_pin_lug plan_poly drawn 5 past park_pin.lug_s_out, with park_pin.switch_withdrawn_clear 3, planted 1. Live: pass 0 (red, MEASURED). Mutant: fires 1, window 2.00 (MEASURED).
- B12 reason re-based to the new message and kept as the negative-clear B.
- The Z desc and the rspec 8.4 S6-14 row say "trip from park_pin.lug_s_out against the drawn lug band".

**FIX 2 (retire: stand-in admission and strut-in-section_full depth forms).** Retire these controls with the code they exercise (sketch_common.stand_in_issue, stand_in_x, stand_in_class and their call sites, STAND_IN_CENTRELINE, sc.node_issues and sc.strut_px_issues on section_full struts):

- K5SI-Z, K5SI-B1, K5SI-B2, K5SI-B3
- RST-B1, RST-B3
- NODE-Z, NODE-B, NODE-PRE-Z
- HDPX-Z, HDPX-B, HDPX-B2, HDPX-B3, HDPX-PRE-Z

**Reason.** S6-12 already refuses any stand_in field on the six hanger rows (S6-12-B2, Design Note 46 D9 B). FIX 3 refuses a strut in section_full. After both, no valid spec reaches this code. Its controls survive only by fixtures that restore a retired spec state, which is ceremony.

**Measured state (sel9.log, selX.log):**

- K5SI-B1, K5SI-B2: clean
- K5SI-B3: error, KeyError hanger_90_150
- RST-B1, RST-B3: clean
- NODE-B: clean
- HDPX-B, B2, B3 and HDPX-PRE-Z: error, StopIteration
- K5SI-Z, NODE-Z, HDPX-Z: pass, because nothing is drawn

**Filing.** Retired rows go to a retired file, as K4-B107 (pf_r/retired). The tube section form (R2 item 4.2) brings its own Z and B when it lands.

**FIX 3 (S6-7, checks_s6 l.506 to 519).** Retire the section_full Line2D branch of `_strut_issue`. A strut row whose axes include section_full returns "{sid}: strut in section_full has no tube section form (R2 item 4.2)".

- New B: hanger_90_30 axes [section_full, inset_plan], planted 1.
- Red on the live code: S6-7 pass 0. The renderer draws the retired centreline and the branch accepts it (MEASURED, probe3.log). K5 refuses the same artist ("Line2D on a strut row draws no area", RST-B2 firing, sel9.log), so the two checks disagree today.
- RST-B2 is kept. Drop its "hanger_210_150: top node" substring (NODE retired) and re-count at R4 after this FIX. It reads 8 today (MEASURED), and the S6-7 verdict flip adds to it.

**FIX 4 (HDEP-B, re-base).** Set planted 1 and reason ["capture_end/roller_carrier_a:", "hidden drawn solid", "(section convention (3) by depth, HDEP)"]. Live: fires 1, "capture_end/roller_carrier_a: 868 sample(s) hidden drawn solid" (MEASURED). The two strut substrings name rows that are no longer in section_full.

**FIX 5 (callouts, retarget and re-base).**

- **CALL-B1:** planted 2 (callout_iris, callout_cutter_joint), reason unchanged. MEASURED 2. callout_hanger is now an in-Axes inset label and draws no own artist under CALLOUT_STUB_B.
- **CALL-B3:** retarget `_two_targets` to callout_cutter_joint with leaders_to [drill_tube, back_cap]. Reason "callout_cutter_joint: 1 leader for 2 targets", planted 1.
  - CALLOUT_LEGS True: 0 issues. CALLOUT_LEGS False: 1 issue (MEASURED, probe2c.log).
  - The legs branch runs for margin callouts only (sketch_common l.2106), and callout_hanger left the margin, so the current fixture reads clean (MEASURED).
- **STUB-B and STUB-B2:** planted 1, reason ["off drill_tube's drawn ink (stub_at premise)"]. MEASURED 1 each: "capture_end/callout_cutter_joint: stub_at point ... 10.00 off drill_tube's drawn ink".

**FIX 6 (whole-drawing plants, re-count).** Each of these plants re-lays every row, so its count is absolute and follows the 2.R rows:

| Control | Planted, old to new | Cause |
|---|---|---|
| RCV1-B | 6 to 11 | the converse now re-judges the new not_drawn rows: anchor_c, foot_bolt_c, foot_plate_c, gear_guard_1, hanger_210_270, hanger_330_270 and five more |
| RSP-B3 | 122 to 128 | |
| K8-B54 | 166 to 176 | |
| K4-B26 | 4 to 5 | the fifth is rule (j), "stall_up uplift literal 418.91 at mu 0.15 against loads() n F_stall_up - W 379.6704 N". The ring.mass +4 plant moves W, so this is the same plant, not a sibling |

All counts are MEASURED (sel9.log). K4-B26's reason stays as filed. Adding "stall_up uplift literal" would break the A.4 condition that K4-B108 alone carries it. At R4, The Engineer lists the added rows for RSP-B3 and K8-B54 from a diff of the issue lists.

**FIX 7 (K7, retarget and re-count).**

- **K7-B13:** reason "load/frame_upper_a|foot_plate_a C". Since 2.R the member stands on foot plate a. reason_values 1.000 is unchanged. Live: fires 1, "load/frame_upper_a|foot_plate_a C: distance 1.000 mm" (MEASURED).
- **K7-B20:** planted 35 to 52 (MEASURED, probe2a.log), reason unchanged.
  - 52 = 12 pairs at each of the four poses, plus 4 swept capture_end..park pairs. The 2.R rows park_pin_lug, park_pin_block and park_pin are among them. The full list is in probe2a.log.
  - 20 of the 52 carry the plan-contact clause (MEASURED).
  - The plan-contact clause the B exists for is carried by the bracket_anchor_a, bracket_guide_a, rail_a, descent_arm and park_pin_block pairs at each pose.

**FIX 8 (BUDGET).**

- **BUDGET-B3:** planted 2 to 4, reason unchanged. drill_head is judged at all four poses since its label_angles row: 3689 / 2230 / 245 / 3689 judge calls (MEASURED).
- **BUDGET-B5:** retarget. The fixture takes the first label the load placer record flags free, not a named row. Today that is drill_tube: fires 1, "load/drill_tube: budget label flagged free, not at its free_space text" (MEASURED, probe2b.log). stabilizer_ring's free_space text is None (unplaced, K4 open), hence the TypeError today.
- **BUDGET-B4:** re-base at R4 after the Designer's label_at picks for S1 ring, stabilizer_ring and S2 screw_b (rdraw item 4.4) are drawn. Today it reads 7 against planted 10, without stabilizer_ring (MEASURED). A count taken now would freeze an open K4 failure.

**FIX 9 (LWITH and LPOSES: Zs on the live drawing).**

- LWITH-Z and LPOSES-Z run the full K4 of the live S2 and S1 drawings. They are red on K4 issues outside their premise:
  - S2: screw_b unplaceable, the screw_b / descent_stop_b leader cross, and the leader 0.11 mm from a foot_bolt_b vertex.
  - S1: ring at four poses and stabilizer_ring at load (MEASURED, sel9.log).
- This is the class I missed at 1.4: a fixture tied to a mutable live record.
- **Fix:** each Z keeps only the issues naming its premise rows, as LPOSES-B already does:
  - LWITH: frame_upper_b, tie_post_b, descent_stop, descent_stop_post (word-bounded, so descent_stop_b is excluded).
  - LPOSES: guide_b.
- LWITH-B takes the same premise filter. A `base:` field does not fix it: plant-only against LWITH-Z leaves 12, because the deletion also moves descent_stop_b, descent_stop_c and keepout.
- Filtered results (MEASURED, probe2a.log):

| Control | Unfiltered | Premise rows only |
|---|---|---|
| LWITH-Z | 3 | 0 |
| LPOSES-Z | fires | 0 |
| LWITH-B | 14 | 6, matching planted 6; all three reason substrings present, including "from a drawn line of tie_post_b (K4 p" |

**FIX 10 (selection, Design Note 44 D3).** R2's selection C left out families that read the rows R2 moved: STUB, NODE, HDPX, N1 and NF read the S6 struts or callout_hanger. Run here (MEASURED, selX.log): 17 controls, Z 8/9, B 2/8, 6 mismatches (Correction 2).

The R4 selection lists, by name, every family whose fixture names a moved row: hanger_*, callout_hanger, gear_guard_1, park_pin*, foot_plate_*, anchor_*. The family list can come from `grep -l` over fixtures/*.py and manifest reasons for those ids. It adds HDPX, NODE, STUB, N1, NF and OWNCALL to C's list, plus --controls --fast.

**NOTE 1.** The B8, B9 and B11 plants are literals sized against the live keys:

- B8: switch_withdrawn_clear 40 against a 12 mm withdrawn tip.
- B9: stroke 51 against block outer s 304.
- B11: block_s_in 250.

A Designer change to stroke or the block bounds can silence them. Deriving each plant from the keys it beats would remove that (for example stroke = block_s_out - tip_in + 1). This is not required for sign-off.

## 4 Runs

| Run | Result | Wall |
|---|---|---|
| `--controls --only 'S6-14-*'` | Z 2/2, B 14/14, sibling_lint 0 over 182 pairs | 26.8 s |
| `--controls --only` with the 22 item 9 controls | Z 0/2, B 0/20, sibling_lint 0 over 448 pairs | 505.7 s |
| `--controls --only 'HDPX-*,N1-*,NF-*,NODE-*,STUB-*,K5SI-Z,CALL-Z2'` | Z 8/9, B 2/8 | 145.0 s |
| probe.py (S6-14 window values, mutants) | section 2 | under 60 s |
| t0_delete_r3s.py (deletion reds) | section 1 | under 60 s |
| probe2.py (re-base candidates), probe3.py (S6-7 strut plant) | FIX 5, 7, 8, 9; FIX 3 | about 45 min (the S2 builds dominate) |

Every result in the table is MEASURED. No full --controls run was made.

## Gameplan lines to change

none
