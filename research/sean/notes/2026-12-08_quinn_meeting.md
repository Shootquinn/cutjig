# Notes from Sean's meeting with Quinn, 2026-12-08

Typed by Sean in chat, 2026-12-08; his words as written, then the orchestrator's sorting.

## Sean's notes (as typed)

> I'm like what I'm seeing in the 8.6.1 round there now from the prior conversation the remaining notes on the design are as follows. Not all of them have numbers to go with them.
> 1. The Collet should be a bit taller according to Quinn.
> 2. The bottom frame should use a 'T" frame that allows all 3 columns to be bolted to it instead of the more complicated assembly that is currently depicted.
> 2. We should be using 3/4 PVC pipes instead of the 3 narrow rods to connect the rings. It's what we have to use on hand.
> 3. We need to use the 8020 14089 Qmod Brackets or stock 8020 brackets instead of milled blocks wherever possible.

## Sorted

| # | Item | Kind | Replaces / touches | Open point |
|---|---|---|---|---|
| M-1 | 8.6.1 round 3 layout accepted as the direction: R 311, tie ring at the 1540 column tops in printed segments, printed towers on the column tops (research/sean/cr_scratch/step8.6.1_engineer_layout.md section 8) | Decision (Sean) | Quinn ruling 3 (R 290 to 311, pending Quinn); the 2056.45 tie-ring row | none |
| M-2 | Collet a bit taller (Quinn) | Change | `collet.length` 96 (DN 60 (b), DN 62 (c)); ruling 9 range 3 to 4 x | Sean 2026-12-08: L 112 (midpoint of 96 to 128) |
| M-3 | Base: a "T" frame of 30-6060 to which all three columns bolt, in place of the star with node wedges and foot gussets | Change | ruling 8 (star, node wedges, gussets), 8.5 base parts (star members, node wedges, foot gussets, stand pad on C); ruling 17 (whole lengths) | none; geometry check: at R 311 columns a (150 deg) and b (30 deg) sit on one line y = +155.5 (crossbar, centres 538.6 apart), c (270 deg) on the stem to y = -311 (466.5 from the crossbar), the stand at the axis on the stem |
| M-4 | Rings joined by 3/4 in PVC pipe (on hand) in place of the three M8 link rods | Change | `link.*`, link_rod part, `link.cut_length`; ring and stabilizer link holes | schedule taken as 3/4 in Sch 40 (ASTM D1785: OD 26.67, wall 2.87) unless Sean says otherwise |
| M-5 | 8020 14089 Qmod printed brackets (docs/reference/8020_bracket_v2_good.step) or stock 8020 brackets in place of milled blocks wherever possible | Change | ruling 12, ruling 18; machined parts list (anchor block, top guide, carriers, seats) | each machined part kept only with its reason |

Sean confirmed 2026-12-08: these four notes are the full set. Recorded as Design Note 63 in research/sean/gameplan.md.
