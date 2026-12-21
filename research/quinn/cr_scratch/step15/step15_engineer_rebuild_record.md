## Corrections to the brief

None. Every count in the brief and the open matches the run. One flag outside the brief's list: `check_outline_openers.py --identical` reads PUNCT 1 (MEASURED) on the Prusa Research References entry; the colon is in its URL, Quinn's locked text.

## Rebuild

| Item | Value |
|---|---|
| Script | `research/quinn/cr_scratch/step15/rebuild_outline_from_docx.py` (`--docx-text` also writes `docx_text.md`) |
| Script output | `research/quinn/cr_scratch/step15/rebuild_out.txt` |
| DOCX SHA-256 | 7141b89c26f14e0e596a3be77b82f10c3e6c13c10abbca991e80f39f784d957c (MEASURED; equal to the open) |
| HEAD outline SHA-256 | cb2a005a1582f0876ff6a10983ead1cb19a19f0e81bcf88b846540e8002142bd (MEASURED) |
| `report_outline.md` SHA-256 | 8a47e0ab8474457676011769678f0ef6f9b3dc63d6df572d8b4cea99bc257dbb (MEASURED) |
| Locked spans | 51 (MEASURED): byline 1, thesis 1, id paragraphs 39, captions 6, References 4 |
| Verify-pass mismatches | 0 of 51 (MEASURED) |
| Script exit | 0 (MEASURED) |
| "(Claude:" paragraph in the outline | absent (MEASURED) |
| Id comments | 41 (DERIVED: 58 HEAD ids less 17 cut); notes field "DOCX f9b7200, locked" |
| Caption comments | 6 (MEASURED); Table 1 "Body claim P7.1." removed (P7.1 cut) |

## Checks

| Check | Result |
|---|---|
| `python -X utf8 scripts/lockspans.py report_outline.md` | exit 0, PASS 51 spans (MEASURED); report `step15/step15_engineer_lockspans_report_outline.md` |
| `lockspans.py --strip report_outline.md step15/outline_stripped.md` | exit 0 (MEASURED) |
| `check_outline_openers.py step15/outline_stripped.md step15/docx_text.md --identical` | 51 matched of 51 (MEASURED); NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0, PUNCT 1 (MEASURED; Prusa Research URL colon) |
| grep "Table 1" in `outline_stripped.md` reader text | 1 line (MEASURED), the caption; the second hit on that line is its HTML comment |

## Cut ids (17, MEASURED), for the Software Engineer

| Id | HEAD covers |
|---|---|
| P5.7 | PS-01, F-37 |
| P5.8 | F-34, PS-03, AN-03 |
| P5.9 | F-35, PS-03, AN-03 |
| P5.10 | PS-02, F-38 |
| P5.11 | F-39, PS-03 |
| P5.12 | IR-01, TH-04 |
| P5.14 | F-11 |
| P5.15 | IR-03, F-40, F-41, F-30 |
| P5.16 | IR-02 |
| P5.17 | IR-02, F-40 |
| P5.19 | DB-01, DB-02 |
| P5.20 | DB-03, F-44, F-43 |
| P6.1 | ST-01, F-09, AU-01, TH-04 |
| P6.4 | F-08, F-06, SR-05 |
| P6.5 | ST-04, F-10, CS-07 |
| P7.1 | FAB-01, WD-A3, CA-05 |
| PB.9 | EB-05, F-58 |

P5.8 and P5.9 text now sits inside P5.6 (sentences 2 and 3, DOCX). Table 1 caption comment keeps FAB-01 with no body claim.

## Changed-text ids (19, MEASURED): HEAD text, then DOCX text

| Id | HEAD | DOCX |
|---|---|---|
| P2.2 | 3D-printed brackets join the 30-6060 aluminum extrusion at every frame joint. | 3D-printed brackets join the 30-6060 aluminum extrusion at frame joints. |
| P3.3 | ... hold the sled with the power off. | ... hold the sled when the power off. |
| P4.1 | ... through a 500 mm capture stroke, the drill's travel down over the core. | ... through a 500 mm capture stroke. |
| P4.2 | The sled base also carries the lead nuts ... | The sled base also provides attachment locations for the lead nuts ... |
| P4.3 | The drill hangs from the sled by the bevel ring gear on its flange. The ring gear connects to a large back cap, and the back cap attaches to the outer barrel, the main structure of the drill. The 12 mm pinion shafts carry most of the drill weight, and the stabilizer collar carries some. | The drill hangs from the sled by the bevel ring gear, on its flange. The 12 mm pinion shafts carry most of the drill weight, while the stabilizer collar carries some of the load. |
| P5.1 | The top end, the drive assembly at the head of the drill, turns the drill and carries a separate drive for the iris. | The top end is the drive assembly at the head of the drill, with one drive for the drill and a separate drive for the iris. |
| P5.2 | The back cap holds the gearbox, and the flange bolts to the back cap's top face. | The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap. |
| P5.3 | The drill bevel is a 96-tooth ring gear on the flange with its teeth facing down. | The drill bevel is a 96-tooth ring gear with an integral flange, with the gear teeth facing down. |
| P5.4 | Three NEMA 23 motors drive the drill bevel through 16-tooth pinions that mesh from below at 120-degree spacing. | Three NEMA 23 motors drive the drill bevel gear with 16-tooth pinion gears. |
| P5.5 | The iris bevel is a second 96-tooth ring gear that faces up and turns about the flange on a ball race between the two bevels. | The iris bevel gear is a second 96-tooth ring gear that faces up. Vertical reaction forces are carried by an integral ball bearing connecting the drill bevel gear and iris bevel gear. |
| P5.6 | ... a gear reduction ratio of 16 (in) to 1 (out). | ... a gear reduction ratio of 16 (in) to 1 (out), in addition to the 6-to-1 gearing from the ring and pinion. The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring. The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring. |
| P5.13 | The inner barrel turns against the outer barrel to open and close the iris at their tip ends. | The inner barrel turns against the outer barrel to open and close the iris. This is achieved by using the iris motors to rotate the inner barrel at a different rate than the outer barrel. The input sun turns relative to the back cap, and the output spider turns the inner barrel slowly against the outer barrel with a high amount of torque. |
| P5.18 | ... aluminum tubes of 6.00 in and 5.5 in OD with 1/8 in walls and a PTFE sleeve between them. | ... aluminum tubes of 6.0” and 5.5” OD with 1/8” walls and a PTFE sleeve in the interstitial space. |
| P6.2 | The core holder takes cores from 90 to 105 mm in diameter with seven collets, one for each 2.5 mm step. | The core holder takes cores from 90 to 105 mm in diameter, using an appropriately sized collet. Custom collets can easily be fabricated, while seven have been designed already to cover the size spread in 2.5 mm increments. |
| P6.3 | A threaded wing nut drives a clamp sleeve down the collet's 10-degree cone to compress the collet on the core. | A threaded wing nut drives a clamp sleeve down to compress the collet and apply an even clamping pressure to core. |
| PB.1 | ... reads the cut torque, and its integral over drill rotation is the primary energy measurement. | ... measures the cut torque, and the logger integrates this torque over the drill rotation angle to get the load-cell cut energy. |
| PB.6 | The electrical cut energy is the core-run trunk energy less the mean of the two air closes that bracket it. | The electrical cut energy is the 36 V trunk energy drawn during a core cut, minus the mean trunk energy of the air close before the cut and the air close after it. |
| PB.7 | The drill pull-out torque at the lowest DM556 current step is 10.1 N m, above the 10 N m collet hold. The lowest step is 2.1 A peak (Leadshine, 2009), and 10.1 N m is the combined torque of the three drill motors at the drill. So the logger stops all motors when the core holder torque reaches 9.0 N m. | The logger stops all motors when the core holder torque reaches 9.0 N m. |
| PB.8 | The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through the 100 mm core, between leaf faces at radii 67.58 and 70.75 mm. | The kerf is the 29,500 mm3 of spherical shell that the leaves sweep through. |

Full texts of each pair are in `step15/rebuild_out.txt`.

## Defects in Quinn's text (locked; text unchanged)

- P3.3: "hold the sled when the power off" has no verb after "power".
- P6.3: "apply an even clamping pressure to core" has no article before "core".

## Outline check_ste counts

Unlocked run: `check_ste.py step15/outline_stripped.md`, report `step15/step15_engineer_check_ste_outline.md`, no project file. Locked run: `check_ste.py report_outline.md`, report `step15/step15_engineer_check_ste_outline_locked.md`. All counts MEASURED.

| Rule | Unlocked run, FLAG rows | Locked run, FLAG rows | Locked run, locked-span flags |
|---|---|---|---|
| NOTAPPROVED | 65 | 0 | 65 |
| UNLISTED | 406 | 0 | 406 |
| POS | 3 | 0 | 3 |
| ING | 18 | 0 | 18 |
| CONTRACTION | 0 | 0 | 0 |
| CLUSTER | 9 | 0 | 9 |
| SEMICOLON | 0 | 0 | 0 |
| LENGTH | 9 | 0 | 9 |
| PARAGRAPH | 1 | 0 | 1 |
| Total | 511 | 0 | 511 |

Spans with at least 1 hit: 51 of 51 (MEASURED). PARAGRAPH 1 is the thesis, 11 sentences (MEASURED).

## Group squawk

`step15/step15_ste_squawks.md`, table "Group squawk (project term list)": 107 rows (MEASURED), G1 to G107.

| Item | Count |
|---|---|
| Term-list rows (WD-A4, all 21 terms) | 21 (MEASURED) |
| Other technical nouns and verbs | 86 (DERIVED: 107 less 21) |
| Rows not in the outline (Carlos's elbow, foot saddle) | 2 (MEASURED) |
| Part of speech: n / n (unit) / adj / v | 98 / 6 / 2 / 1 (MEASURED) |
| Rows that hit UNLISTED | 94 (MEASURED) |
| Rows that hit NOTAPPROVED | 16 (MEASURED) |
| Rows that hit CLUSTER | 9 (MEASURED) |
| Rows that hit ING | 3 (MEASURED) |
| Rows that hit POS (arm, torque, cut as nouns) | 3 (MEASURED) |
| Rows that name an approved alternative that does not work | 19 (MEASURED); the other 88 give "None" |

A row can hit more than 1 rule. Irregular plurals "teeth" (G51) and "leaves" (G77) need their own entries in `ste_project.json`: the checker matches only -s, -es and -ies plurals. Torque and arm (POS) do not fire in check_ste.py; the dictionary approves them only as verbs (STE 1.2). Not squawked: ordinary words in Quinn's text, number words, proper nouns and brand names, and NOTAPPROVED words whose alternative works in the copy (rotation: TURN; threaded: THREAD; integral: PART; stroke: TRAVEL; integrates: CALCULATE).
