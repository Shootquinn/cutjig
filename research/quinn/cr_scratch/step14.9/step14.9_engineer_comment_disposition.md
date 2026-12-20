# Step 14.9.1 Engineer: comment disposition and change record

The Engineer, 2026-12-20. Input: `report_outline_review.docx` (master, byte-identical to the step14.9 backup, `cmp` 0). Outputs: `report_outline.md`, `report_test_plan.md`, `report_outline_validation.md`, `step14.9/validate_outline.py`, `step14.9/validate_outline_out.txt`, `step14.9/validate_outline_red_pre14.9.txt`, `step14.9/tally_report_tests.py`, `step14.9/citation_watch.py`, pre-edit copies `step14.9/report_outline_pre14.9.md` and `step14.9/report_test_plan_pre14.9.md`. Tags per A.3.5: MEASURED (read from a file or model), DERIVED (computed here), DECLARED (ruling or design value).

## (a) Comment disposition

| # | Comment | What changed | Where |
|---|---|---|---|
| C0 | Quinn, on "7. Propeller Speed Reduction Unit": one section for top end, barrels and gearbox; describe the mechanism, drop the old name | Sections 6 to 9 merged into "5 Drill" in DOCX order (top end, gearbox, iris drive, barrels). The old name replaced by "compound planetary gearbox", short form "gearbox", in every paragraph; P-OLDNAME reads 0 | P5.1 to P5.21 (gearbox P5.2, P5.7 to P5.12, P5.16, P5.17) |
| C1 | Guest, on P7.1: add "with a gear reduction ratio of 16 (in) to 1 (out)" | Gearbox lead paragraph states the ratio in those words | P5.7 |
| C2 | Guest, on P7.1: ratio = (1 + Zr1/Zs1)(1 + Zr2/Zs2); link gearmfc.com/planetary-gear-ratio-calculation | Arithmetic run on the tooth counts, item (f). Ratio is an own-design claim (Manager routing, pass (a)); no citation added | P5.7, P5.9, P5.10; F-36, AN-03 |
| C3 | Quinn, on "8. Iris Drive": part of the monolithic drill section | Iris drive paragraphs sit in section 5 after the gearbox | P5.13 to P5.18 |
| C4 | Quinn, on "2. Christmas Tree Stand, Collets and Wing Nut": core holder; one component is the collet holder | Section "6 Core Holder" after the drill. Assembly: core holder. BOM `stand_receiver`: collet holder. BOM and QMOD `holder`: clamp sleeve (the sleeve the wing nut drives down the collet cone). Figure 1 caption, P2.1, PB.3 and Table B1 caption carry the new names; no hedge or "formerly" note | P2.1, P6.1 to P6.5, PB.1, PB.3, Figure 1, Table B1; WD-A4 term list |

## (b) Thesis edits (R4)

Before (Quinn's DOCX): "The core cutter test jig is built from 30-6060 aluminum extrusion and 3D printed parts. A collet holder and family of collets was developed to hold cores ranging in diameter from 90 to 105 mm. The drill is attached to a sled which is comprised of custom fixturing to hold an actuate the drill/iris mechanism, and is attached to a linear motion system. The linear motion system is comprised of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 pinions turn the drill through a 96-tooth bevel ring, which represents the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring, which transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1."

| # | Before | After | Reason |
|---|---|---|---|
| 1 | family of collets was developed | a family of collets were developed | compound subject agreement; article |
| 2 | a sled which is comprised of | a sled, which consists of | nonrestrictive clause comma; "is comprised of" |
| 3 | hold an actuate | hold and actuate | typo |
| 4 | drill/iris mechanism, and is attached | drill and iris mechanism and is attached | slash; comma splits the compound predicate |
| 5 | The linear motion system is comprised of | The linear motion system consists of | "is comprised of" |
| 6 | Three NEMA 23 pinions turn the drill through a 96-tooth bevel ring | Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring | the motors turn the pinions |
| 7 | which represents the drill flange | which is part of the drill flange | the bevel ring is part of the flange (P-COPULA) |

Content and order unchanged. "leadscrews" kept (first use; WD-A4 allows it once in P1.1). Fact check against the design: 30-6060 extrusion, 90 to 105 mm, three rails, three geared NEMA 17 lift motors, 1000 mm Tr10x8 screws, three NEMA 23, 96-tooth bevel on the flange, three NEMA 17 iris motors, second bevel, gearbox output to the inner barrel: all match (DECLARED, release/bom.md, params.yaml te_psru). No fact error found.

## (c) Old-to-new id map

| Old | New | Old | New | Old | New |
|---|---|---|---|---|---|
| P0.1 | P0.1 | P6.1 | P5.1 | P8.4 | P5.16 |
| P1.1 to P1.8 | cut (Quinn); thesis is new P1.1 | P6.2 to P6.6 | P5.2 to P5.6 | P8.5 | P5.17 |
| P2.1 to P2.5 | P6.1 to P6.5 | P7.1 | P5.7 | P8.6 | P5.18 |
| P3.1 to P3.5 | P2.1 to P2.5 | P7.2 to P7.6 | P5.8 to P5.12 | P9.1 | folded into P5.19 |
| P4.1 to P4.6 | P3.1 to P3.6 | P8.1 | P5.13 | P9.2 to P9.4 | P5.19 to P5.21 |
| P5.1 to P5.5 | P4.1 to P4.5 | P8.2 | P5.14 | P10.1 to P10.5 | cut (Quinn) |
| P11.1 (DOCX P10.1) | P7.1 | P8.3 | P5.15 | P11.2, P11.3 | P7.2, P7.3 |
| P12.1, P12.2 | cut (Quinn) | PA.1 to PA.9 | PA.1 to PA.9 | PB.1 to PB.10 | PB.1 to PB.10 |

Captions: Table 2 is Table 1 (Table 1 was cut). Figure 1 caption: production note ("FreeCAD render with its macro named") moved to the comment.

## (d) Folds

| Paragraph | Disposition |
|---|---|
| P6.1 (now P5.1) | Kept as the Drill section lead (AU-01). |
| P7.1 (now P5.7) | Kept as the gearbox lead with the 16 to 1 ratio. Its clause "so that the three NEMA 17 motors turn the inner barrel slowly against the outer barrel" folded into P5.18 ("turns the inner barrel slowly against the outer barrel"); it restated P5.16 and P5.18. |
| P8.1 (now P5.13) | Kept: states what the iris does (IR-01); no other paragraph does. |
| P8.4 (now P5.16) | Kept: the only statement of the iris drive path (IR-03). "Three NEMA 17 pinions" fixed to "Three NEMA 17 motors turn the iris bevel through pinions" (same defect as thesis edit 6). |
| P9.1 | Folded into P5.19. "Carry the iris at the drill tip" is P5.14; "take the drill and iris drives down from the top end" is P5.1 and P5.18. Covers DB-01 and F-42 sit on P5.19. |

Other wording changes for one name per part (R2, R3, R4): P5.2, P5.12, P5.17 gearbox; P7.1 "lead screws" to "jackscrews" (body term); PB.3 and Table B1 "holder" to "core holder". No new claims.

## (e) Test plan changes

Retired (Quinn cut section N, 2026-12-20), listed in the plan's "Retired tests" section: TH-03, RES-01, RES-02, RES-03 (section 12); SUM-01, SUM-02, SUM-03 (section 1); AN-01, AN-02, F-04 (section 10).

Re-pointed: AN-03 to the gearbox paragraphs P5.7, P5.9, P5.10 (16 to 1 from tooth counts; the bevel-ratio part retired with section 10); F-36 to P5.7 (required: 16 (in) to 1 (out), R); AN-04 to WD (no stress numbers on prints anywhere); WD-C2 to Quinn's thesis claims (questions 3, 5, 6 and the subsystems the thesis names).

Amended text: thesis statement (Quinn's, fixed); Inputs table (breadth row, R1 to R7 rows); section codes (FR, LM, DL, DR, CH, FAB, APXA, APXB; IDs keep Step 13 prefixes); legend lines Primary source and Verification status; TH-01, TH-04, TH-05; AU-03 (term list for jargon); WD-A2, CA-02 (FreeCAD schematics, no screen grabs); WD-A4 (leadscrew once in P1.1); CA-05; CS-01 (gearbox counts, 16 to 1); CS-02 (X mode, PB.7 disposition); CS-04, CS-05 (Appendix A counts), CS-07, CS-08; SR-03 (core hold in Appendix B), SR-04, SR-05 (Appendix B dispositions); FB-11 (group authors, n.d., APA density); ST-01 to ST-04; TE-01; PS-01 (ratio stated); PS-03; IR-03; FAB-01 (Table 1); FAB-03 (cites F-45); F-09 (collet holder sits in its saddle; the bolted-stand wording conflicted with F-10 and Sean's ruling 21); F-10, F-33, F-34, F-35, F-39. Cold-read key questions 2 and 6. Controls table: core holder and clamp sleeve wording; new rows P-OLDNAME, P-INTCITE, external citation check, citation_watch.py. Detector block: P-OLDNAME and P-INTCITE added; P-CITE takes group authors and n.d.; P-STALE drops "load cell" (Appendix B measurand). P-ABBR list: PSRU removed; RAMPS, DM556, ULN2803A, LRS-350-36, HX711, INA228, S1, DB1, PSU1, U1 added. Term list: core holder, collet holder, clamp sleeve, compound planetary gearbox rows; jackscrew row allows leadscrew once.

R5 on FACT rows: all 44 Step 13 FACT rows lose their file:line and QMOD sources and their status; criteria read against the design. External FACT rows name the References entry and a status: F-45 Prusa Research (n.d.) READ; F-49 Leadshine (2009) p. 4 VERIFIED; F-54 Avia Semiconductor (n.d.) VERIFIED; F-55 Texas Instruments (2022) VERIFIED; F-56 Leadshine (2009) p. 10 VERIFIED; F-58 Zhang et al. (2022) Table 2 READ; F-59 Zhou et al. (2017) Eqs. 24-25 READ (VERIFIED = Step 21.4 Fact-Checker; READ = Step 21.2 summaries, Prusa page read 2026-12-20).

Added (33): CS-09 retired names zero; CS-10 no internal citations; CW-01 to CW-03 citation watch; EA-01 to EA-06 (PA.1 to PA.9, Figure A1, Table A1); EB-01 to EB-07 (PB.1 to PB.10, Table B1, Figure B1); F-45 to F-59. New plan section "Citation explosion watch".

Tally rule interpretation: the copy rejects an internal-file source on every FACT row. Non-FACT rows keep their ruling and method sources (gameplan lines with Q-R anchors); they set requirements and are never fact sources for the report.

Counts: 149 tests before, 10 retired, 33 added, 172 after (DERIVED, tally).

## (f) 16 to 1 arithmetic

Tooth counts read (MEASURED): params.yaml te_psru z_sun_in 60, z_planet_in 20, z_ring_in 100, n_in 5, z_sun_out 20, z_planet_out 40, z_ring_out 100, n_out 3 (lines 910 to 917); release/topend/bom.md TB-18 sun shaft 60T and 20T, TB-13 input planet 20T x 5, TB-14 output planet 40T x 3, TB-12 housing with two 100T rings. Outline P5.9 and P5.10 match.

Stage ratio with the ring fixed, sun in, carrier out: 1 + Z_ring/Z_sun.
Input stage 1 + 100/60 = 8/3 = 2.6667 (DERIVED). Output stage 1 + 100/20 = 6 (DERIVED). Overall (8/3)(6) = 16.000 (DERIVED, Python: 16.0). Mesh check: 60 + 2(20) = 100; 20 + 2(40) = 100 (DERIVED).

## (g) Validator, tally and watch output

Validator (`python -X utf8 research/quinn/cr_scratch/step14.9/validate_outline.py report_test_plan.md report_outline.md`, exit 0):
- tests 172, paragraphs 66, numbered sections 7, appendices 2, references 6, citations 7
- orphan tests []; orphan paragraphs []; unknown IDs []
- external-citation problems []; detector hits []; P-OLDNAME hits []; P-INTCITE hits []
- kept with disposition: P1.1 P-TORQUE, PB.1 P-TORQUE, PB.3 P-TORQUE, PB.7 P-TORQUE (x3), PB.7 P-STALE "10 N m"
- 15 of 15 controls PASS; RESULT PASS
- Red run on `report_outline_pre14.9.md`: exit 1 (28 orphan tests, 10 unknown IDs, P-OLDNAME and P-INTCITE hits)

Tally (`python -X utf8 research/quinn/cr_scratch/step14.9/tally_report_tests.py report_test_plan.md --write`): Total tests 172; SEC 100, WD 72; Suite checks: PASS (0 problems). `--controls`: 7 of 7 PASS (own-design zero, external zero, file:line fires, QMOD fires, external with no status fires, own-design DECLARED fires, length limit fires). `scripts/tally_report_tests.py` unchanged.

Citation watch (`python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_outline.md`): controls 4 of 4 PASS; citations 7 in 7 paragraphs, 1 per sentence; flags 0. Nothing for a Manager root-cause entry.

## Notes for the Editor and for Quinn's pass

1. PB.9 and PB.10 rest on rock-cutting papers (Zhang et al., 2022; Zhou et al., 2017). The Step 21 cores ruling took that literature out of `release/instrumentation_plan.md`; Quinn's DOCX keeps both sentences, so they stay with APA citations under R5a.
2. PB.7 states the 10 N m core hold. Q-R8 ruled no wing nut torque figure and P-STALE lists "10 N m"; the sentence is in Quinn's DOCX and stays, dispositioned under CS-02 and SR-05.
3. The release BOM driver row reads "1.0 to 5.6 A peak" for the ACEIRMC clone; PB.7's "lowest DM556 current step, 2.1 A peak" follows the Leadshine manual p. 10 (Step 21.4 Fact-Checker: below 2.1 A only the software mode).
4. The Prusa product page now lists the XL+ and states the 360 x 360 x 360 mm build volume carries over from the XL; the References entry names that page.

## DOCX layout for phase 2 (MEASURED, word/document.xml and styles.xml)

- Page: Letter 12240 x 15840 twips, margins 1440, header and footer 708. Default font Times New Roman 12 pt (docDefaults sz 24). All paragraphs use style Normal with direct formatting.
- Title: centered, bold, 14 pt (sz 28), spacing after 80, line 259 auto. Byline: centered, after 240.
- Headings: keepNext, before 240, after 80, line 259; run bold, small caps, single underline; text "N. Title", "Appendix A. Electronics", "References".
- Body: spacing after 80, line 259 auto, no indent; run starts with a literal tab, then "P3.1. " and the sentence. Thesis paragraph has the tab and no id prefix. Quinn's P7.2 line lacks the tab (DOCX anomaly).
- Captions: no tab, italic run, after 80: "Figure 1. ...", "Table 2. ...".
- One empty paragraph before section 10 and one after References. No tables, no images. Comments 0 to 4 anchored as in (a) (comment 2 carries the gearmfc.com hyperlink).
