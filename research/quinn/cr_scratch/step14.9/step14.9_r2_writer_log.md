# Step 14.9 r2 Writer log, phase A

The Writer, 2026-12-20. Input: `report_outline.md` (Editor r2), backed up unchanged to `step14.9/report_outline_pre_writer_r2.md`. Output: `report_outline.md` in place. Governing files: `step14.9_prompt_writer.md`, `step14.9_r2_delta.md` (overrides), `step14.9_r2_editor_change_log.md`.

7 sentence edits in 6 paragraphs, all in sections 2 to 4. Thesis: no change. No paragraph added, cut or moved; no claim, number or citation added or removed; Quinn's terms (leadscrew, sled base, drill mounting ring, stabilizer collar) and his paragraph and sentence order kept. Covers and facts lists unchanged; a short r2 Writer note added to each changed paragraph's comment.

## Changed sentences

| Id | Before | After | Principle |
|---|---|---|---|
| P2.2 | The frame material is 30-6060 aluminum extrusion with 3D-printed bracketry. | The frame is 30-6060 aluminum extrusion with 3D-printed brackets. | Rule 26: brackets are not a material; rule 9 "bracketry" to "brackets" (FR-02 wording) |
| P3.1 | The linear motion system moves the sled, and with it the drill, down into core-cutting position. | The linear motion system lowers the sled and the drill into core-cutting position. | Structure.md: parenthetical wedged between verb and path; "moves ... down" to "lowers" |
| P3.2 | Linear rails attach to the three vertical columns. | A linear rail attaches to each of the three vertical columns. | r2 rule 1 clarity: one rail per column (LM-01, F-17), parallels the leadscrew sentence |
| P3.3 s2, s3 | Three NEMA 17 gearmotors with 100-to-1 gearing turn the leadscrews. The lift motors hold the sled with the power off. | Three 100-to-1 geared NEMA 17 lift motors turn the leadscrews and hold the sled with the power off. | Rule 4: three short same-cadence sentences; one subject, two verbs; "lift motors" named at first use (used in PA.7, PA.8); CHAIN flag (with, with) cleared by the house form of PA.8 |
| P4.2 s1 | The sled structure consists of a lower plywood sled base on six brackets attached to the bearing blocks of the linear rails. | The bottom of the sled is a plywood sled base on six brackets attached to the bearing blocks of the linear rails. | Rule 26: "consists of" named one part of three; "lower" to "bottom", paired with "top of the sled" in s2 |
| P4.2 s2 | The sled base is connected to the drill mounting ring, an aluminum plate at the top of the sled, by six lengths of 3/4 in Schedule 40 PVC pipe. | Six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring, an aluminum plate at the top of the sled. | Structure.md energy: passive with the actor last to active |
| P4.2 s3 | The sled base also has provisions for a stabilizer collar to limit drill runout during core capture and carries the lead nuts of the linear motion system. | The sled base also carries the lead nuts of the linear motion system and a provision for a stabilizer collar that limits drill runout during core capture. | Structure.md stress: the collar ends the paragraph and leads into P4.3; one verb |
| P4.3 s2, s3 | The ring gear connects to a large back cap, which attaches to the outer barrel, the main structure of the drill. The 12 mm shafts of the pinion gears carry most of the drill weight, and the stabilizer collar carries some. | The ring gear connects to a large back cap, and the back cap attaches to the outer barrel, the main structure of the drill. The 12 mm pinion shafts carry most of the drill weight, and the stabilizer collar carries some. | Rules 1 and 2: which-clause opened, noun repeated; "12 mm pinion shafts" is Quinn's term (r2 delta) |

## Thesis (P1.1)

No change. The r1 composition stands; "1-meter-long leadscrews" is Quinn's wording and F-19 records it.

## Fact flags for Quinn (open, not rewritten)

- F1 (P1.1): gearbox "attached to the inner drill barrel"; the gearbox sits in the back cap on the outer barrel.
- F2 (P1.1): materials list omits aluminum plate, plywood, barrel tube, PVC pipe.
- F3 (P4.3): "the stabilizer collar carries some" of the drill weight; the collar V-wheels steady the barrel radially.
- F5 (P2.1): "1.5 m columns", "1 m top bars" against 1540 mm and 980 mm; F-12 and F-13 accept the rounding.

## Light AI-tell recount (reader text, comments stripped)

| Category | Count |
|---|---|
| P-BANNED | 0 |
| P-NEGPAR (signs 2) | 0 |
| P-PROC, signs 1.7 words | 0 |
| P-PUFF, signs 3 and 6.1 vocabulary | 0 |
| P-ING (signs 3.3) | 0 |
| P-COPULA (signs 6.2) | 0 |
| P-DASH (signs 8.1) | 0 |
| P-HEDGE | 0 |
| CLAUDE.md trick-sentence forms 1 to 8 (read) | 0 |

## Checks (repo root, final text)

- `validate_outline.py report_test_plan.md report_outline.md`: exit 0, RESULT PASS; detector hits []; kept P-TORQUE and P-STALE hits are the standing SR-05 and CS-02 dispositions. Output in `validate_outline_out.txt`.
- `tally_report_tests.py report_test_plan.md`: exit 0, suite checks PASS (0 problems), INV 52, R 119.
- `citation_watch.py report_outline.md`: exit 0; citations 5 in 5 paragraphs; flags 0.
- `scripts/check_plain_order.py report_outline.md`: FLAG 0 before; CHAIN 1 after the first P3.3 edit; FLAG 0 final. Report: `step14.9_check_plain_order_report_outline.md`.
- `scripts/check_outline_openers.py report_outline.md report_outline.md --identical`: 68 of 68 matched; NOTSAME 0; PUNCT 1, the Prusa URL colon in References, kept by ruling. Report: `step14.9_check_outline_openers.md`.

No kept FLAG rows; nothing routed to the Editor.

## Cold reader input

`step14.9/cold_read_input.txt` regenerated from the final `report_outline.md`: title, byline, headings, paragraphs, captions and References in document order; HTML comments, ids and source tags stripped. 157 lines.

# Phase B (cold reader marks)

Input: `step14.9_r2_cold_reader_marks.md` (13 marks: R 11, N 2, T 0; 7.5 of 8 questions). Pre-phase-B copy: `step14.9/report_outline_pre_writer_r2b.md`. 11 marks fixed in text, 2 answered by standing ruling. Each changed paragraph's comment carries an "r2 Writer B" note; covers and facts unchanged.

| # | Id | Mark | Fix or reason |
|---|---|---|---|
| 1 | P1.1 | R: Section 1 states no purpose for the jig | No change: the thesis is Quinn's text (R4). New flag F6 for Quinn: the thesis states no purpose for the jig. |
| 2 | P2.2 | N: repeats thesis materials | "The frame is 30-6060 aluminum extrusion with 3D-printed brackets." to "3D-printed brackets join the 30-6060 aluminum extrusion at every frame joint." The specific fact (brackets at the joints) comes from FR-02. Clarity fix to Quinn's sentence. |
| 3 | P4.1 | R: "capture stroke" undefined | ", the drill's travel down over the core" added after "500 mm capture stroke". Quinn's term kept. |
| 4 | P4.2 s3 | R: "provision for" reads as not fitted | "and a provision for a stabilizer collar that limits" to "and supports the stabilizer collar that limits". |
| 5 | P5.1 | R: "top end" undefined; "top end" and "head" overlap | "The top end at the head of the drill" to "The top end, the drive assembly at the head of the drill,". |
| 6 | P5.11 | R: "planet attachments" undefined | Split. "...prints in one piece with its planet pins. M6 screws hold the five input planets on their pins." Planet attachments are the planet retention (gameplan Q-R5). "retain" left out (P-PROC). |
| 7 | P5.16 | R: drive chain hard to follow | "Three NEMA 17 motors turn the iris bevel through pinions. The iris bevel's own flange carries a steel rod down inside the drill flange to the gearbox input sun." Path follows the gameplan iris linkage; IR-03 order kept. |
| 8 | P5.17 | R: "at idle" ambiguous | "At idle the iris motors run in step with the drill, so..." to "The iris motors run in step with the drill while the iris holds its position, so...". |
| 9 | P5.21 | R: "drill guides" reads as core-drill guides | "Printed drill guides" to "Printed drilling guides"; "saw cut jigs" to "saw-cut jigs". |
| 10 | P6.3 | R: wing nut and clamp sleeve not introduced | "The wing nut drives the clamp sleeve" to "A threaded wing nut drives a clamp sleeve". |
| 11 | P6.4 | N: "enough" gives no figure | No change: standing ruling on the wing nut load figure (SR-05, P-TORQUE). |
| 12 | PB.7 | R: three numbers in one sentence; per motor or total; citation on the hold | Split in three. "The drill pull-out torque at the lowest DM556 current step is 10.1 N m, above the 10 N m collet hold. The lowest step is 2.1 A peak (Leadshine, 2009), and 10.1 N m is the combined torque of the three drill motors at the drill. So the logger stops all motors when the core holder torque reaches 9.0 N m." The citation now sits on the 2.1 A step it supports (F-56). Combined at the drill: instrumentation plan, 4.81 N m per A peak at the drill. |
| 13 | PB.9 | R: cause and effect needed a second read | "The iris close takes at least 94 s to hold the depth of cut at 0.3 mm or less each time a leaf crosses the cut." to "Each leaf crossing cuts 0.3 mm deep or less because the iris close takes at least 94 s." |

Standing rulings applied: the iris throat against the collet range gets no change and drew no mark. The wing nut load figure gets no change (mark 11). The thesis content gets no change (F1, F2, F6).

## Fact flags for Quinn (open)

F1, F2 (P1.1), F3 (P4.3), F5 (P2.1) as listed above; F6 (P1.1): the thesis states no purpose for the jig.

## Phase B checks (final text)

- Recount greps (P-BANNED, P-NEGPAR, P-PROC, P-PUFF and 6.1 vocabulary, P-ING, P-COPULA, P-DASH, P-HEDGE): 0 each. The first P5.11 fix ("retain") fired P-PROC in the validator; it was reworded to "hold".
- `validate_outline.py`: exit 0, RESULT PASS; detector hits []; external-citation problems []. The first run flagged 7 comments where the B note had been joined into the facts field; field separator fixed.
- `tally_report_tests.py`: PASS (0 problems).
- `citation_watch.py`: citations 5 in 5 paragraphs, flags 0.
- `check_plain_order.py`: FLAG 0.
- `check_outline_openers.py --identical`: 68 of 68 matched; NOTSAME 0; PUNCT 1, the Prusa URL colon, kept by ruling.
- `cold_read_input.txt` regenerated from the final text (157 lines).
