## Corrections to the brief

1. **Five of the six returned items have values below. The sixth, home-switch bracket extents, is answered, but it exposes N1.** With the S3 stop plate drawn, K8 sees home switch c behind the stop sleeve. The switch body is hidden detail in S3, and the lever below the sleeve stays visible (MEASURED, dry run).
2. **The strut item is settled by a rule (R1), and the drawing stays as it is.** I dry-ran the projected-outline form and it is worse: K7 +4, K8 +15 (MEASURED).
3. **The `--wip-dir` flag does not redirect the partial results.** My selection run wrote them to docs/sketches/wip/fixtures/controls_results_partial.json (MEASURED).

## 1 Findings

| Item | Verdict | Measurement |
|---|---|---|
| FIX 1 stop-sleeve top plate (S6) | **CLOSED** | Applied as raised: keys, two plate pieces, shape, guide_c / screw_c sources, F1 spec_fix deleted. S6-6-Z clean on s6_live, 10 links. S6-6-B1 to B4, Be and Bp fire (MEASURED, p5rd\sel.log) |
| FIX 2 NEMA 17 shaft (S6) | **CLOSED** | Values applied: 21 for the shaft length and G 6 on both motors (the Systems Engineer had 24 and 5). S6-9-Z clean, 18 links, stator-to-rotor link declared. S6-9-B1 to B5 and Bk fire (MEASURED) |
| FIX 3 S2-3 premise | **CLOSED** | Landed in the Loftsman's form: pitch point = heel edge - a_p sin(gamma_p), against R. Algebraically this is my rule. S2-3-Z clean on 6 pinions; B1 and B2 fire 6 of 6 (MEASURED) |
| NOTE 1 top_restraint_min text | **CLOSED** | Overlay reads 0.071 / 0.335 (MEASURED) |
| NOTE 2 guide_c on guide_block_od | **OPEN** (NOTE) | guide_c and bracket_guide_c still draw with `jackscrew.nut_flange_od` (MEASURED). Both are 42, so nothing drawn changes. Apply at the S6 r1 spec edit |

Selection: `--controls --only "S2-3-*,S6-6-*,S6-9-*" --jobs 6`. Z 3/3, B 14/14, 40.3 s (MEASURED). Dry-run tree and scripts: D:\Unleashed Robotics\_scratch\cutjig\open15\p5rd\ (apply_dry.py, apply_standin.py, apply_standin2.py, apply_s3.py, apply_hsb.py; logs live6, dry6, dry6s, live3, dry3).

## 2 Values returned to me, each with its dry run

**V1. F2 roller stud (S6). Adopt the Systems Engineer's drawn-row form with these values.**
- Overlay keys (all ASSUMED):
  - `stabilizer.stud_d` 12: KRE32 M12x1.5 shank. Confirm on the KRE32 sheet at Step 2.
  - `stabilizer.stud_nut_height` 8: thin M12x1.5 lock nut 7, plus 1 of thread past it.
  - `stabilizer.stud_nut_af` 19.
- Row roller_stud_c: unsectioned, axes [section_full]. Two section_u pieces:
  - shank: D12 from the roller underside (tip + 81.5) to the carrier top (tip + 108.5);
  - nut: AF 19 from tip + 108.5 to tip + 116.5.
  - The nut is drawn at its flats width, so the stud reads as a stud and nut, and not as a pin.
- Neighbours: roller_c N, roller_carrier_c N, added on both sides.
- Lateral chain: roller_c|roller_stud_c (journal), then roller_stud_c|roller_carrier_c (fastened).
- Text:
  - not_drawn and figure_note read "eccentric studs a, b".
  - The part-list row adds roller_stud_c.
  - spec_fixes is now empty: the Engineer deletes it, and S6-7-Z moves to s6_live.
- Dry run (MEASURED, dry6s.log):
  - S6-7 pass, 28 links (live: fail, "roller_c|roller_carrier_c 3.00 apart").
  - K7 226, unchanged.
  - K8 279 to 284. The +5 are: stud zorder ×2 (convention 2), roller and carrier solid under the stud outline (6a), and the convention-4 converse in the multi-Axes figure. All five classes were already open on the S6 r0 fixture renderer (fix-pass item 9).
  - S6-VERD's S6-7 entry moves from fail to pass.

**V2. S3 drill_tube|back_cap 0.100. Use the S6 form.**
- New S3 row barrel_socket_end: the barrel wall from drill_top to the socket floor, `drill.barrel_socket_floor_above_tip`.
- drill_tube|back_cap becomes G 0 ("socket mouth").
- barrel_socket_end|back_cap is C, with a face at the socket floor; the source names the 0.10 radial bond line.
- barrel_socket_end|drill_tube is one_body.
- The 0.10 is the H9 socket over the barrel. It is a bond line, so it is not a contact error.

**V3. S3 stop-sleeve top plate.** Same two pieces, keys, shape text and screw_c source as S6 FIX 1. guide_c gains stop_sleeve_c C fastened.
- Dry run of V2 and V3 together (MEASURED, live3.log against dry3.log):
  - S3 K7 goes from fail 3 (drill_tube|back_cap 0.100 both ways; stop_sleeve_c|guide_c 1.500) to pass 0.
  - K4, K5, K6 and K9 are unchanged.
  - K8 goes from 0 to 1. That one is N1.
- K7-Z18 (cba_z, S3 K7 clean) then matches. K7-B35 counts 1 against its planted 1.

**V4. Home-switch bracket extents (S3).**
- New key: `liftsync.switch_bracket_thickness` 3 (ASSUMED).
- The bracket is a 3 mm steel angle:
  - switch leg on the switch's screw-side face, t +3 to +6 of the switch line, r 190 to 210;
  - block leg to the guide-block clockwise side;
  - top at the block top, 1875.50 z_A;
  - plan x -21.00 to -43.01 (DERIVED).
- not_drawn entry changes from `deferred` to `omit: hidden`:
  - rows [stop_sleeve_c, guide_c]
  - theta `jackscrew.angle[2] + liftsync.switch_theta_offset`
  - r [`liftsync.switch_r_in`, `liftsync.switch_r_out`]
  - z [`jackscrew.top_guide_z - jackscrew.guide_allowance - liftsync.switch_height`, `jackscrew.top_guide_z`]
  - t `liftsync.switch_width / 2 + liftsync.switch_bracket_thickness`
  - The figure_note text "(beyond, deferred)" becomes "(hidden)".
- Dry run: the entry raises no K8 issue, so every sample is occluded (MEASURED). The same check fires (h3) on samples left in the open: 56 of 546 lever samples below the sleeve bottom (MEASURED). That run is the B evidence that the entry is judged.

**V5. pinion|drill_flange N (S1, S2): SIGNED.**
- At the heel (all DERIVED; whole depth 2.25 m ASSUMED):
  - pinion tip: 929.495 z_A, 0.995 above the flange underside (928.50);
  - gear root: 930.36, 1.86 above the flange underside;
  - tip clearance: 0.875 along the tooth normal.
- The integral bevel's tooth spaces cut 1.86 into the nominal flange disc at the heel. The overlap in the drawing is the mesh: N is right, and C or F would be wrong.

**V6. S2 drill_bevel ticks_radial radii: SIGNED.** The radii run from `pinion.r_toe` 138.41 (toe pitch point, Design Notes 29) to `gear.pitch_diameter / 2` 168.00, count `gear.tooth_count` 96.

**V7. Strut Line2D against K5 TP1.1-9: rule R1 (raised and signed here, rule (h)).**
- The hexapod is a stand-in until the designed-hanger revision (Design Note 37 A12). Its centreline is the honest drawing.
- The projected-outline form was dry-run: K7 +4 (strut-to-strut overlaps up to 31402 mm2, struts over back_cap) and K8 +15 (beyond pieces partly behind cut parts, projected extent off by up to 13.38) (MEASURED, dry6.log). Rejected.
- **R1.** TP1.1-9 admits one two-point Line2D under a strut row's own id when the row carries `stand_in {callout, owner, retires}`.
- **Premise:** the named row is a callout in the same Axes spec whose leaders_to names a stand-in strut. Else the existing TP1.1-9 issue stands.
- Spec changes:
  - Add `stand_in: {callout: callout_hanger, owner: The Designer, retires: 'designed-hanger revision (Design Note 37 A12): the strut drawn as its projected tube outline'}` to the six strut rows.
  - The shape text "the strut drawn as its projected outline" becomes "stand-in drawn as its node-to-node centreline in section_full and as its projected strip in the inset".
- Code: sketch_common.stand_in_issue, called from zero_area_issue(row, a, rows).
- Dry run (MEASURED, runsi.py):
  - Z: S6 K5 goes from fail 6 to pass 0. S6-7 passes.
  - B1 (stand_in dropped on hanger_90_30) fires 1.
  - B2 (callout_hanger removed) fires 6.
  - Red: on the pre-change code the Z fires 6.
- S6-VERD's K5 entry moves from fail to pass. The Topologist co-signs (renderer convention).

## 3 New finding

**N1 (S3, exposed by V3). Home switch c lies behind the stop sleeve in the S3 section.**
- The switch body is 39.1 from the screw axis, outside the sleeve (r 25). Its u span lies inside the sleeve's u span, -230 to -180, and its z (1832.50 to 1845.50) lies inside the sleeve band (DERIVED).
- With the plate drawn, K8 convention 3 fires: "beyond piece partly behind a cut part (51 of 244 samples)" (MEASURED, dry3.log).
- Dry run of the body as a hidden entry (rows [stop_sleeve_c, guide_c], body r and z): every sample is occluded, no issue (MEASURED).
- The lever below the sleeve bottom is visible: 56 of 546 lever samples are open (MEASURED).
- **Fix, to The Engineer: in the S3 section draw the lever only, body as not_drawn hidden.** The lever is the homing signifier, and the inset keeps the body.
  - Spec side: S3 home_switch_c draws its lever sub-artist in the section and its body in the inset only.
  - Add a not_drawn hidden entry "home switch c body (section)" with the keys above.
  - Mirror the entry in figure_note.
- Moving the row to the inset alone drops the lever and adds a K8 convention-4 converse (MEASURED). That route is refused.
- This is the first finding of its class from me.

## 4 Signatures

- S2-3 as landed (Loftsman expression, my geometry): **SIGNED.**
- S6-6 stall_up chain with FIX 1 and the anchor split: **SIGNED.**
- S6-9 iris chain with FIX 2: **SIGNED.**
- R1 (stand-in strut admission): **SIGNED** (raiser). The Topologist co-signs before M1.

## Gameplan lines to change

1. Section "Harness checks", K5 row (line 170 as read today), fragment.
Old:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1);
```
New:
```
a Line2D or Collection under the row's own id fails (TP1.1-9; Topologist P0T FIX 1); 1.5 (c) R1: a strut row carrying stand_in {callout, owner, retires} admits one two-point Line2D (its node-to-node centreline), premise the named row is a callout in the same Axes leading to a stand-in strut, retired at the designed-hanger revision (Design Note 37 A12) (Designer 1.5 (c) re-check R1; Z S6 K5 hanger rows clean, B stand_in dropped, B callout removed);
```
