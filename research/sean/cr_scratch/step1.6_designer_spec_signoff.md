# Step 1.6 (b) The Designer: S5 spec sign-off (sean, 2026-12-05, spawn p3)

## Corrections to the brief

1. My params review (step1.6_designer_params_review.md, correction 4 and section 1 rows 19, 20, 26) says no hold-list line names the stop sleeves, descent posts or home-switch brackets. That is superseded: block-out l.41 now names all three (MEASURED, docs/blockout/blockout_2026-12-04.md l.41), and the spec cites l.41. Correct as written.
2. My review section 1 row 29 and section 6 put the hexapod node blocks in two places: in the held end-fitting row, and among the ring-mounted parts out of the map. The spec copies both (FIX 2). The error is mine.

## Verdict

**NOT SIGNED.** 3 FIX. Each is a text or field edit on docs/sketches/s5_spec.yaml with no geometry. One fix pass by the Engineer; I re-check the three.

## Checked and matching (MEASURED against s5_spec.yaml at 21fcd42 and my params review)

- **Allocation, 76 entries.** Every member line of my table maps: 9 on-hand, 20 bought raw, 6 bought components, 3 outside, 38 held. That includes the six `hanger_*/end_fittings` and the three `home_switch_<k>/bracket` (no-row members, each with its prefix row). The specs lists per entry match the accepted specs: `hanger_210_*` and `hanger_330_*` are S1 and S6 only, `guide_a/_b` S1 and S2, `bracket_guide_c` S2, S3, S6.
- **Length expressions** against the live keys (DERIVED):
  - `stockmap.column_length` 1965.4; `stub_length` 40; `arm_length` 18.
  - webs 2 pi (200 + 1.5) = 1266.06 and 2 pi (310 - 1.5) = 1938.36; `hanger.strut_length` 750.473.
  - leftover 728 - 3 (18 + 3) = 665.00; rip offcut 60 - 30 - 3 = 27, placed from 33 to 60, above the 30-tall arm fill.
  - tube remnant 6000 - 3 (1965.4 + 3) = 94.80; stub need 3 (40 + 3) = 129.
  - ticks: 3 at pitch 21. Rails are read from the s6_spec rail_k z extent (851.40, Engineer run).
- **Bought table against block-out rows 1 to 9:**
  - Part and stock text equal the sheet cells.
  - Qty is counted from the allocation entries: 3, 3, 2, 1, 1, 2, 1, 1, 6.
  - The size numbers equal the sheet numbers within half a unit: 1965.40; 40; 620, 400, 200, 310; 40, 200, 203, 1266 (0.06 off); 40, 307, 310, 1938 (0.36 off); 210, 90; 220, 130; 644, 608, 70, 65; 750.47.
  - The ignore fragments remove the non-size numbers: "S355", "see 3.1", "(EN 10219)", "centred on x 0", "(held, section 2)".
- **Kerf key.** `stockmap.kerf` 3.0 ASSUMED, together with the other four stockmap leaves, is the dry-run block from my review section 3. The Engineer's K2 run is clean (614 leaves, 94 expr leaves agree).
- **Shape and labels.** Bar order is longest at the top; the bar pitch is `profile.height` + `profile.height` / 2 = 90; unused bars are drawn in outline; whole-length segments are labelled "whole, no cut"; leftover "left 665 (mm)"; kerf callout "kerf 3 (mm) (stockmap.kerf, ASSUMED)"; the bought table sits on its own inset with no scale. This matches my section 6. Placing that inset is H-S5-2, a (c) harness item.
- **Flags.** `simpler_arm` and `simpler_cleat` match my section 7. `reported_items` cover every Reported clause of detail 1.6. The figure note states that no 1540 is used.
- NOTE (no FIX): the bought-table stock numbers for the steel tube (`profile.width`, `profile.height`) read the 30-6060 profile keys. The accepted frame_upper rows draw the tube at the same `profile.width`, so the map agrees with the drawn geometry. A tube section key belongs in the Step 4c promotion.
- NOTE (no FIX): the `rip_oh_728_1` label reads "rip offcut, scrap, tall 27 (mm)". "height" would read better than "tall". Fold it into FIX 1's edit if convenient.

## FIX

1. **Bracket-arm label: the number sits after "(Design Note 53 (6))".**
   - Current: `seg_bracket_guide_a` label text "bracket_guide_a, _b, _c, cut + rip to jackscrew.guide_allowance, flagged (Design Note 53 (6))" followed by `key: stockmap.arm_length` and suffix "(mm) each". It renders as "... flagged (Design Note 53 (6)) 18 (mm) each".
   - The reader sees "(6)) 18" and the key name `jackscrew.guide_allowance` where a word belongs. The rip is already drawn to scale as the half-height fill.
   - Set the text to "bracket_guide_a, _b, _c, flagged (Design Note 53 (6)), ripped to half height; cut length". Key and suffix stay, so it renders as "... cut length 18 (mm) each".
   - Dry run: the Engineer prints the composed label string from the loader on `check_sketch.py s5 --rev 0 --wip-dir <scratch>` and reports the K4 row for this label. K4 judges `key:` labels, so H-S5-1 does not block this one.
2. **Hexapod node blocks are both out of the map and held in the table.**
   - `not_drawn[0]` and `figure_note` list "hexapod node blocks on the ring and stabilizer" as ring-mounted upper parts.
   - `bought_table` `hld_l34` part reads "Hexapod end fittings (tabs, clevis cheeks, node blocks)", and the six `hanger_*/end_fittings` chosen_by texts say "tabs, clevis cheeks, node blocks".
   - The node blocks sit on the stabilizer-ring top and the ring underside (s6_spec rows "hanger node block", l.881, l.903), so they are ring-mounted and out.
   - Set `hld_l34` part to "Hexapod end fittings (tabs, clevis cheeks)" and the end_fittings chosen_by text to "R2-14 B; Design Note 52 (b) (tabs and clevis cheeks in the hanger shape text; node blocks are ring-mounted, not_drawn)". `not_drawn` and `figure_note` are unchanged. Hold l.34 still names node blocks; that sheet edit goes to the Step 4a list (shared file).
   - Dry run: `check_sketch.py s5 --rev 0 --wip-dir <scratch>` gives the same S5-2 and S5-4 key-branch results as the P2 run (neither reads held-row part text), and the four informal B in dry_b.py still fire.
3. **The bought bearings and locknut of the screw supports are named nowhere.**
   - The S3 rows `anchor_bearing_c`, `anchor_locknut_c` and `guide_bearing_c` (back-to-back 7000-class pair, KM 0 locknut, top-guide radial bearing) belong to the screw supports in Design Note 53 (2).
   - The anchored scope pattern `^anchor_[abc]$` leaves them out of S5-2, which is right for bought catalogue parts. But neither `not_drawn` nor `figure_note` names them, so a reader cannot tell whether they were mapped or missed.
   - Add a `not_drawn` entry {part: "anchor and top-guide bearings and locknuts (back-to-back pair, KM 0 locknut, top-guide radial bearing)", omit: outside_map, reason: "bought catalogue parts (overlay jackscrew.anchor_bearing; S3 rows anchor_bearing_c, anchor_locknut_c, guide_bearing_c)"}.
   - Insert in `figure_note` after "(bom_purchased.md);": " anchor and top-guide bearings and locknuts (bought);".
   - Dry run: the figure_note against not_drawn agreement check (detail 1 common (b)) on the rev 0 run passes with the new entry.

## Part list (detail 1 common (b))

| Part | Row id or not_drawn reason |
|---|---|
| On-hand 30-6060 bars, 17 pieces | `oh_1540_1` .. `oh_1540_4`, `oh_980_1` .. `oh_980_4`, `oh_952_1`, `oh_728_1`, `oh_728_2`, `oh_644_1`, `oh_644_2`, `oh_488_1`, `oh_488_2`, `oh_468_1`, `oh_468_2` |
| Base frame pieces, whole lengths (6) | `seg_base_frame_rail_1/_2`, `seg_base_frame_end_1/_2`, `seg_base_frame_plate_support_1/_2` |
| Top-guide bracket arms, cut and ripped (3) | `seg_bracket_guide_a/_b/_c` |
| Cut ticks on 728 #1 | `oh_728_1` sub-artist `ticks` |
| Leftover of 728 #1 | `left_oh_728_1` |
| Rip offcuts | `rip_oh_728_1` |
| Kerf callout | `callout_kerf` |
| Bought stock table (rows bo_1 to bo_9, bc_rail, bc_carriage, out_ear, hld_l32, hld_l34, hld_l36, hld_l38, hld_l40, hld_l41) | inset `bought_table` |
| Figure note | `note:figure_note` |
| Ring-mounted upper parts (ring, ring ears, park-pin lug, stabilizer ring, support boxes, gear guard and end angles, NEMA 23 hood, camera, hexapod node blocks) | not_drawn: upper assembly, Design Note 53 (2); ears in the table as outside, 53 (4) |
| Lead screws and nuts | not_drawn: bought, hold l.37 |
| Lift motors, couplings, coupling sleeves | not_drawn: bought, hold l.38 |
| Park pin, plunger, knob, flag, switch | not_drawn: bought or upper assembly, hold l.39 |
| Load cells | not_drawn: user-fitted, Design Note 48 |
| Fasteners (foot, clamp, cell and carrier bolts, slot-8 T-nuts) | not_drawn: bom_purchased.md |
| Home switch bodies | not_drawn: bought (S3 rows home_switch_a/_b/_c); brackets held in the table |
| Anchor and top-guide bearings and locknuts | **missing**: not_drawn entry per FIX 3 |

## Gameplan lines to change

none
