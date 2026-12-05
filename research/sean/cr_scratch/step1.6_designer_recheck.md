# Step 1.6 (b) The Designer: re-check of the S5 spec fix pass (sean, 2026-12-05, spawn pr)

## Corrections to the brief

none

## Per FIX (docs/sketches/s5_spec.yaml at eeeb058; research/sean/cr_scratch/step1.6_engineer_fixes.md)

| FIX | Status | Measurement |
|---|---|---|
| 1 Bracket-arm label | CLOSED | l.304 text reads "bracket_guide_a, _b, _c, flagged (Design Note 53 (6)), ripped to half height; cut length", with key `stockmap.arm_length` and suffix "(mm) each". It renders as "... cut length 18 (mm) each" (Engineer dry run through `label_text`; the K4 text-and-number rule passes, wanting 18). The rip note is also applied: l.308 renders "rip offcut, scrap, height 27 (mm)" (MEASURED). |
| 2 Node blocks | CLOSED | `hld_l34` part (l.160) reads "Hexapod end fittings (tabs, clevis cheeks)". In s5_spec.yaml, "node block" now appears only at l.253 (not_drawn, ring-mounted) and l.130, where the chosen_by text says they are ring-mounted and not drawn (MEASURED, grep). The S5-2 and S5-4 key branches and the four informal B match the P2 run (Engineer dry run). Hold l.34 on the sheet goes to the Step 4a list (Engineer gameplan item 1). |
| 3 Bearings and locknut | CLOSED | not_drawn entry at l.260; `figure_note` (l.261) carries "anchor and top-guide bearings and locknuts (bought);" after "(bom_purchased.md);". `figure_note_issues` returns none. With the insertion removed it reports "spec figure_note lacks not_drawn part 'anchor and top-guide bearings and locknuts'", so the new B fires red (Engineer dry run). |

CLOSED 3, OPEN 0. s5_spec.yaml holds 0 CR bytes (MEASURED).

Engineer correction 2 (`label_text` KeyError on expr-only labels) is new harness work for H-S5-1 at (c). It is not one of my FIX classes, and no item of mine stays open on it.

## Signature

**SIGNED.** The Designer signs docs/sketches/s5_spec.yaml at eeeb058 for 1.6 (b), with the part list of step1.6_designer_spec_signoff.md plus the bearings and locknut row (now the not_drawn entry at l.260).

## Gameplan lines to change

none
