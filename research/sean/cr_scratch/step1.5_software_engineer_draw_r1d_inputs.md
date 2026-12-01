# Step 1.5 (d) Software Engineer inputs to the S6 r1 iteration, round 4 (P6l-swe)

## Corrections to the brief

1. **The S3 base group needed the drawing and six re-plants.** Drawn judge-on, 10 of the 16 match as they stand. The other 6 fail on values that the judge-off drawing had set: B29 planted 10 to 13, B30 7 to 1, K8-B119 1 to 2, B27 frac branch, B52 reason, B38 sibling (MEASURED, logs\new16.log, fix8.log).
2. **The rule moves S4 as well, and live S4 fails K4.** S4 drawn judge-on with no other change: K4-Z14, B57, B58, B59 and B61 fire 18 to 19 (MEASURED, logs\full.log). S4 is held judge-off until detail D lands (item 1.2).
3. **A numbered key does not move S4 K4.** The bore labels as balloons with key lines: K4 17, the same issue list as without the key (MEASURED, judge-off (n) to (p), logs\s4key_base.log, s4key_key.log). Detail D reaches 0. I withdraw the key rule and do not propose it.
4. **The Designer's ONE_BODY_OF is a module dict filled at draw time.** A control that loads S4 from the disk cache judges with the dict empty: detail D K4 3, (p) 0.00 mm on collar and core_seat (MEASURED, logs\oneb_cache_des.log). Amended in item 2.2.
5. **SUBLABEL_HOME drops a label with no firing.** With the slits drawn outside their home Axes, K4, K5, K8 and K9 all pass (MEASURED, logs\subh_hole.log). Amended in item 2.1.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p6lswe\ pre (live copy), root (item 1), droot (Designer tree + item 2), desroot (Designer tree as given), tools\script_rebase.patch, tools\detail_d_amend.patch, logs\. TMP and TEMP were on D:. PYTHONDONTWRITEBYTECODE=1. The machine was shared with Designer dbg.py processes for every run. C:\...\Temp has 208 entries, and no Python tmp* folder is dated this session (MEASURED).

## 1 S3 base group re-base

| # | Value or rule | Dry run (MEASURED) | Engineer applies |
|---|---|---|---|
| 1.1 | **A script-drawn control draws the way the script's main does.** `builders.script_judge_off(s)` is true only for RECORD_SCRIPTS sketches (s1, s2) and SCRIPT_JUDGE_HOLD. Any other sketch draws through `step15e._script_live(s)`: one judge-on build per run, the same cache key that SCALE and OWNCALL use. `SCRIPT_JUDGE_ALL_OFF` restores the P6b form. | Pre: 0/16 match (logs\pre16.log). Root: 16/16 after 1.3 (logs\new16.log, fix8.log). | tools\script_rebase.patch, builders.py. |
| 1.2 | **SCRIPT_JUDGE_HOLD = ("s4",)** until the live S4 passes K4. Drop it in the detail D revision. | droot (detail D + item 2, hold ()): K4-Z14, B59, B61, SCRIPT-Z and SCRIPT-B match. K4-B57 and B58 raise StopIteration: their fixtures read the slit label in the main Axes, and detail D moves it to detail_d (logs\hold_drop.log). | Re-plant B57 and B58 on detail_d (B58: the -u line against `on: +u`). Then set hold (). |
| 1.3 | **Re-plants on the judge-on drawing.** K4-B27: label_anchor_frac 0.88 on the copy's anchor_c spec (P6d deleted the live one), planted 4. K4-B29 planted 13. K4-B30 planted 1. K8-B119 planted 2 (the patch undoes the split of both anchor_bearing_c:line and home_switch_c:lever). K4-B52 reason `capture_end/load_stall_down: label leader runs`, `along leader of plant_leader` (it matched B50 and B51). K4-B38 `same_firing: [K4-B36]` (the same quad and leader, clipped). | All match. sibling_lint 0 (logs\fix8.log, full2.log). | manifest rows; step14r2_fixtures.k4_frac_record_b. |
| 1.4 | **Premise SCRIPT** (fixtures\step15h_fixtures.py). Every label of a script-drawn control of a sketch out of the hold and RECORD_SCRIPTS sits at the live script build within 1e-6 mm, with the same label set. | SCRIPT-Z clean (1.8 s). SCRIPT-B (SCRIPT_JUDGE_ALL_OFF, the P6b form) fires 13 (14.8 s): the judge-off drawing moves 13 S3 labels, guide_c among them. | Two manifest rows; fast.yaml SCRIPT-Z, SCRIPT-B. |

Tree runs, not runs of record: full --controls Z 228/228, B 719/719, smoke 5/5, wall 713.7 s, 7705.4 control-seconds, sibling_lint 0 over 37689 pairs (MEASURED, logs\full2.log). --fast Z 95/95, B 97/97, smoke 5/5, wall 128.1 s, 1022.2 control-seconds (MEASURED, logs\fast2.log; P6d 170.3 s). S3 now draws once per run where it drew twice (DERIVED).

## 2 The Designer's S4 rules (P6l-des items 2 to 7)

Amended tree: droot, which is the Designer's tree plus tools\detail_d_amend.patch. On it: S1 19/19, S2 18/18, S3 16/16, S4 14/14 (K4 0), S6 19/24 with S6-3 to S6-7 stale certifiers only, as at P6d (MEASURED, logs\dz2_s*.log).

| # | Rule | Ruling | Dry run (MEASURED) | Hides a real overlap? |
|---|---|---|---|---|
| 2.1 | SUBH: a sub-artist label follows its row's home Axes | **Signed with a premise lint.** In a split Axes context, when the parent row is drawn there and the labelled sub-artist is not, K4 reports "labelled sub-artist not drawn in its row's label home (K4 sub home)". `SUBH_DRAWN` is the deletion flag. | Z: S4 K4 0. SUBH-B2 (collet:slits and collet_105:slits removed from detail D): 2 issues. With SUBH_DRAWN False: 0 (logs\subh_hole2.log, subh_hole2_off.log). | Yes, as given (Correction 5). Closed by the lint. |
| 2.2 | ONEB: the group outline counts as ink of each member | **Amended.** The relief applies at the (p) leader end only (`_p_relief`). The end-on-own-ink test reads the member's own pieces. The group map is per Axes (`ax._sc_one_body`) and is pickled with the drawing. ONE_BODY_OF is deleted. | S4 14/14, K4 0 (logs\d_amend.log). Cached-copy judge: K4 0 (oneb_cache_amend.log); the Designer form gives 3. ONEBODY_OWN False: 3 (oneb_off_amend.log). Collar leader planted through the holder: the o2 and hatch-end issues fire in both forms (oneb_hide*.log). | No overlap measured with the Designer form. The amended relief is narrower: (n1), (n2), (o) and hatch still judge the group outline. |
| 2.3 | SUBP: (p) relief at the parent's lines for a sub-artist label | **Signed.** | Without the relief, every mid-slit candidate ends in collet hatch: 148 + 64 + 27 + 6 rows "end in hatch / collet...". 12 rows end on the bore face at (p) 0.00 mm (logs\subp_tab.log). Slit ink keeps runs of 18 to 22 mm at least 0.75 mm from every parent line, all inside the hatched wall (logs\slitgap.log). The open end on the bore face is the only clear landing. | No. The end must still lie on the slit ink. Hatch and (n) keep the parent as another row. |
| 2.4 | SCALE4: K3 scale premise in a named Axes, gap from a params key | **Signed.** | Designer Z 38.893 px/mm, B 28.031 (44 x 26). K6 holds drawn z extents to the spec within 0.05. The drawn slot is therefore at least 0.75 mm, 29.2 px at 38.893 px/mm, against the 24 px needed (DERIVED). | No. |
| 2.5 | WFRAC: washer label_anchor_frac 0.69 | **Signed** (a value). anchor_record_issues judges it, so the frac branch again has a live S4 row. | Designer B 4. | No. |

Engineer applies: p6ldes\detail_d.patch, then tools\detail_d_amend.patch (sketch_common only). Controls: SUBH-B, ONEB-B, SUBP-B, WFRAC-B, SCALE4-Z and B as the Designer gives them. New: SUBH-B2 (the plant in logs\subh_hole.log; planted 2; 0 with SUBH_DRAWN False). Then item 1.2 (hold (), K4-B57 and B58 re-planted). Re-run S4 and the S4 fixtures, K3, K4, SCRIPT and --fast.

## Gameplan lines to change

1. Detail 1.5, after the line beginning "1.5 (c) Software Engineer P5f4 sign-off" (line 400; after the P6 to P6d and P6l-des lines once applied).
Insert after:
```
1.5 (c) Software Engineer P5f4 sign-off (research/sean/cr_scratch/step1.5_software_engineer_p5f4_signoff.md): NEW 1 and NEW 2 closed; sibling_lint (SIBL-Z, B1, B2), the same_firing admission (42 pairs on 33 rows, premise met on all, SIBL-B2 red by branch deletion), the 21 live-coupled plant tags (declared cost) and the 200-row rewrite signed. Selected 30 controls, 30/30; swap 0/22 on the sibling plant.
```
New:
```
1.5 (d) Software Engineer inputs round 4 (research/sean/cr_scratch/step1.5_software_engineer_draw_r1d_inputs.md): script-drawn controls draw as the live script's main (judge on; S1, S2 record scripts judge-off; S4 held until detail D), premise SCRIPT-Z / SCRIPT-B (13); S3 base group 16/16 after six re-plants (B29 13, B30 1, K8-B119 2, B27 frac on the copy, B52 reason, B38 same_firing); tree full --controls 228/228, 719/719, 713.7 s; --fast 128.1 s, 1022.2 control-seconds. Numbered key withdrawn (S4 K4 unchanged, 17). Designer P6l-des rules: SUBP, SCALE4, WFRAC signed; SUBH signed with a sub-home premise lint (SUBH-B2 2); ONEB amended to the (p) end with a per-Axes group map (the module dict left K4 3 on a cached drawing); S4 14/14, S1, S2, S3 pass on the amended tree.
```
