# Step 12.5 Designer gate: shopping list 2026-12-10

Verdict: PASS WITH FIXES. 9 major, 5 minor. Visual gate NOT RUN.

## Major

| No | Line | Defect | Fix |
|---|---|---|---|
| D1 | H2s | No page breaks. | Before each `## ` from 8020 to Legend: `<div style="page-break-before: always"></div>` |
| D2 | items | No write-in space. | Under each item, unbulleted: `  Found ____ Size ____ Where ____` |
| D3 | items | Status buried or missing. | Capitals ON HAND, FIND, BUY UNLESS FOUND, BUY, sorted in that order, in Legend; top-end lines BUY UNLESS FOUND. |
| D4 | 24, 68, 30, 84, 122 | Doubles. | 24: `- [ ] 3 x Lead screw bar: same bars as above (sub: none)`. 68: `- [ ] 108 (+12) x Roll-in T-nut: same nuts as above (sub: none)`. 30: `- [ ] 2 x top-end bevel plate: same as Bevel blank (sub: none)`; 26 size adds `25 thick, 345 x 345 (ASSUMED)`. 84: `- [ ] 6 x M8 threaded rod x 300: cut from the 2000 rod (sub: none)`. Move 122 under 49. |
| D5 | 3, 8-20, 47, 107, 117, 119 | Quantities ambiguous. | Line 3: "108 (+11) = 108 plus 11 spare." 8-20 lead with the minimum: `1 x S235 flat 110 x 35, one piece 140 long or more (3 cuts of 42)`. 47: `6 x PVC pipe ... 722 long each`. 107: `74 (+8) x`. 117: `3 x NEMA 23 stepper (drill): 1 in hand, find 2`. 119: `2 x motor cable, 4-core: 8 m 18 AWG (drill), 16 m 20 AWG (lift, iris)` |
| D6 | 59/65/87, 62/64, 77/79, 80/82, 54-55/85 | Repeated screws, no use. | Append `for <Feeds>`. Section end: "Totals: M6 x 16 socket 26 (+2); M6 x 25 48 (+5); M5 x 20 24 (+4); M5 x 30 30 (+4); M8 nut 18 (+2); M8 washer D16 18 (+2)." |
| D7 | 124-164 | Needs the review file; no write-in. | 127, 141, 155 tail: "still do the last three boxes." Before 124: "Pairs: a few ohms = one pair; open = different pairs. Six wires: end wires of each three. Weigh each motor." Add register `Motor / Label / Flange / Torque / Body / Shaft / Ohm A / Ohm B / kg / Set`, nine rows. Lift before Iris. |
| D8 | 113, 116-118 | Cites other files. | 116: `2 x M2.5 holes 11 apart`. 113, 117, 118: "lift / drill / iris checklist below". |
| D9 | 27, 93 | Contradict gap list. | 27: `- [ ] 1 x Pinion bar 4140 QT, round 70 dia x 300 for all 6 pinions; ASSUMED; BUY UNLESS FOUND (sub: alloy steel round 70 to 75)`. 93: `20 x Dowel pin D4 (count ASSUMED)` |

## Minor

| No | Line | Defect | Fix |
|---|---|---|---|
| d1 | 3 | Units unstated. | "Sizes in mm; 25.4 mm = 1 in." |
| d2 | 40-42 | 80/20 30-6060 measures 60 x 60; release says "30 x 60 profile". Owner Sean. | `30-series 6060, 60 x 60` |
| d3 | Legend | Missing A/F, Sch, AWG, m, r, bbox, 8.8/10.9/12.9, #6. | One entry each. |
| d4 | 3, 36 | No walk order; 2 mm PTFE in Steel. | "Walk: yard, shed bins, bench." Move PTFE beside 48. |
| d5 | 23-122 | Parameter and ruling names. | Cut. |

Word count: 595
