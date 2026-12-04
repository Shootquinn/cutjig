## Corrections to the brief

1. Ruling (C) says "drawn withdrawn at non-park poses if K7 dry run clean". My FIX 2 did not ask for the withdrawn pin. It asked for the S6-VERD identity line to be removed and its cause restated. The dry run of option (b) failed on the K7 one-figure premise ("plan outline at start differs from load by 32.00 mm", rrevision item 5.2), so the condition in (C) is not met and the pin stays engaged. The pin's withdrawn sense is carried by the S6-14 sign check (TP2R-8). Both parts of (C) are satisfied.
2. step2_engineer_rdraw.md still carries the 46.582 mm2 line and the "pin drawn engaged" cause (l.3, l.109, l.198). The restatement is in rrevision Correction 5 (cause: the fixture's r 262 ring disk) and item 5.2. rdraw is a superseded return; I read the restatement in rrevision as the closing text.
3. TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before, 2 after (mpl, system-commandline-sentinel-files) (MEASURED). One run: check_sketch.py --controls --only 'PLANCVX-*,RINGI-*,S2-7' (9 controls, wall 38.2 s, PARTIAL, MEASURED; log _scratch/cutjig/open2/r4r_top/only.log). Inline scripts under _scratch/cutjig/open2/r4r_top/ (lug.py, lint.py). I stopped no process.

## 1 Per-FIX disposition

| FIX | Status | Control or measurement | Mine | JSON / record |
|---|---|---|---|---|
| FIX 1 (A.4 (H)), lug split and lint | **CLOSED** | park_pin_lug in S1, S2, S6 is now two pieces in member-a local (s, t): leg (195, -40) (274, -40) (274, -60) (195, -60), area 1580.000; foot (195, -60) (225, -60) (225, -80) (195, -80), area 600.000. Both have the same winding (MEASURED, check_stack.evaluate_spec, lug.py). Non-convex plan pieces over S1 to S6 at every pose: 0. plan_convex_issues on the live stacks: [] (MEASURED). On the filed 6-vertex L it returns 1, "park_pin_lug plan piece 0 not convex at park (6 vertices; split it in the spec, PLANCVX)". With PLAN_CONVEX_LINT False it returns [] (MEASURED, lint.py). PLANCVX-Z clean, PLANCVX-B fires 1 of planted 1 (MEASURED, only.log). Red-first: both error on the pre-R4 code (redfirst.log). | area 2180.000 = 1580 + 600 (DERIVED); lug\|block 10.000 | lug\|park_pin_block plan 10.000 (MEASURED, live) |
| FIX 2 (A.4 (C)), S6-VERD ring\|park_pin line | **CLOSED** | fixtures/s6_verd_issues.json: K4 24, K5 0, K6 0, K7 0, K8 394, with no ring\|park_pin entry. The four park_pin strings left are K8 cover lines under top_tie_plate (MEASURED). s6_fixtures.RING_DISK False draws the ring annulus to r_base (l.229). RINGI-Z clean; RINGI-B (r 262 disk) fires 1 of planted 1 (MEASURED, only.log). The K7 of record is unchanged: wip/s6_checks_r6.json swept capture_end..park ring\|park_pin F, 27.449, overlap 0.0, exact (MEASURED). Option (b) was dry-run and refused by K7 (Correction 1). The pin stays engaged. | 27.449 (DERIVED, R3) | 27.449 (MEASURED) |
| FIX 3 (A.4 (B)), pad texts | **CLOSED**; raiser confirms | s2_spec l.825 / s6_spec l.2682: "pad a of three, Design Note 46 D5 B". l.845 / l.2698: "descent.pad_theta[0] 4 (pad b, member b ...)". l.865 / l.2714: "descent.pad_theta[2] 296 (pad c, member c ...)". s2_spec l.833, 853, 873: label "descent stop pad r". No "one pad" text is left in a pad row of s1, s2 or s6 (MEASURED, grep). The remaining hits are the S2 header history "was one pad, Design Notes 27" and the S6 one-pad bound load, both correct. S2-7-Z clean, S2-7-B1 to B4 fire 1 each (MEASURED, only.log). | pad_theta 30 - 26 = 4; 270 + 26 = 296 (DERIVED) | overlay [4, 176, 296] (MEASURED) |

No finding is open, so there are no class repeats.

## 2 New findings from the revision

None in my scope.

- **SIDEHID sense (renderer co-owner check).**
  - side_hidden_cells hides the farther row of each pair: st = O if dL < dO, else L, where d is the front y. S1 views along +Y with the viewer at -Y (TP2R-22). Smaller y is nearer, so the sign is right.
  - _sh_strut_front intersects the tube with the plane z as an ellipse: semi-axis R / (|dz| / L) along the horizontal axis direction h, R along h rotated +90 deg. It returns the smaller of the two silhouette y values at x, which is the front surface for that viewer. The form is correct.
- **NOTE, pre-existing (in the r2/pre copy).** s1_spec l.970 and l.985: pads at theta 4 and 296 cite "Accept 176", which is the pad-a pick. The text gives no wrong value. It is a source tag cloned from pad a. Suggested text: "(Design Note 46 D5 B, pad b)" and "(pad c)". Text only, for the next spec edit.

## 3 Section 5 items: NOTE or FIX

| Item | Agree NOTE | Basis |
|---|---|---|
| 5.1 S6 node-cut strut section form | yes | The R3 4.2 form (truncated elliptical annulus, depth-split beyond) needs renderer support that does not exist. The dry run measured K5 5, K7 11, K8 6. The not_drawn entry records the cause. TP2R-18 senses hold for the plan inset. |
| 5.2 park pin option (b) | yes | Refused by the K7 one-figure premise (32.00 mm). The S6-14 sign check is the specification of the withdrawn sense (TP2R-8, R3 4.3). |
| 5.3 M16 hardware, member c bolt bound, guard-1 beyond rows | yes | Named deferrals with their cause. TP2R-19: re-certify the strut-end K7 pairs when the joint rows land. |
| 5.4 labels returned to the Designer | yes | K4 placement, no sense content. The open K4 checks are counted in the tallies. |
| 5.5 raisers confirm | yes | This file confirms FIX 3. |
| 5.6 Loftsman N2 re-run order | yes | Order of runs. |
| 5.7 my K8 side predicates and TP2R-19 | yes | Both were raised as NOTEs at R3. hood_23c +u holds while pinion.angle[0] is 90 (MEASURED unchanged). |
| 5.8 SWE NOTE 1 literals | yes | Not in my class. |
| 5.9 dead stand-in functions | yes | No valid spec reaches them. S6-12 refuses the stand_in field. |

## 4 Verdict

**SIGNED.** FIX 1, FIX 2 and FIX 3 are closed. Nothing is open and there are no class repeats.

## 5 Gameplan lines to change

none
