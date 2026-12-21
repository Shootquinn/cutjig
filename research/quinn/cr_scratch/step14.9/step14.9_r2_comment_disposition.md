# Step 14.9 r2, Engineer phase 1: comment disposition and change record

The Engineer, 2026-12-20. Master: `step14.9/report_outline_review_quinn_2026-12-20_1651.docx` (Quinn, 16:51). Overrides: `step14.9/step14.9_r2_delta.md`. Outputs: `report_outline.md`, `report_test_plan.md`, `report_outline_validation.md`, `step14.9/validate_outline.py`, `step14.9/validate_outline_out.txt`. Pre-r2 copies: `step14.9/report_outline_pre_r2.md`, `step14.9/report_test_plan_pre_r2.md`, `step14.9/report_outline_validation_pre_r2.md`. Tally and citation watch scripts unchanged. Tags per A.3.5: MEASURED (read from a file), DERIVED (computed here).

16:51 master against the 01:21 master (text diff, MEASURED): only sections 3 to 5 differ. Comments 0 to 4 are the same five. Sections 6 to 9, the core holder section, section 10 and the appendices match the 01:21 text, so the r1 outline stands there (PB.10 keeps the r1 cores-ruling wording).

## (a) Comment disposition (final text, phase 2)

Ids are the final sequential ids (phase 2 renumber; map in (i)). Text is the final `report_outline.md` and the built `report_outline_review.docx`. The DOCX carries no Word comments (r2 rule 4).

| # | Comment | Disposition | Final text | Paragraph ids |
|---|---|---|---|---|
| C0 | Quinn, on "7. Propeller Speed Reduction Unit": one section for the top end, drill barrels and gearbox; describe the mechanism (a compound planetary gearbox); drop the PSRU name everywhere | One "5. Drill" section in DOCX order: top end P5.1 to P5.5, gearbox P5.6 to P5.11, iris drive P5.12 to P5.17, barrels P5.18 to P5.20. PSRU, propeller: 0 in the outline and the DOCX | Heading "5. Drill". P5.6: "The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out)." P5.7: "The gearbox has two helical planetary stages whose ring gears turn with the back cap and the outer barrel." | P5.1 to P5.20 |
| C1 | Guest, on P7.1: add "with a gear reduction ratio of 16 (in) to 1 (out)" | Gearbox lead paragraph states the ratio in those words | P5.6 as above | P5.6 |
| C2 | Guest, on P7.1: ratio = (1 + Z_ring1/Z_sun1)(1 + Z_ring2/Z_sun2) = 16 | Tooth counts match the design; arithmetic in (f); own-design claim, no citation | P5.8: "The input stage has a 60-tooth sun, five 20-tooth planets and a 100-tooth ring." P5.9: "The output stage has a 20-tooth sun, three 40-tooth planets and a 100-tooth ring." | P5.6, P5.8, P5.9 |
| C3 | Quinn, on "8. Iris Drive": the iris drive is part of the monolithic drill section | Iris drive paragraphs in section 5 after the gearbox, before the barrels | P5.12: "The iris at the drill tip severs the core and holds it in the drill during the lift." through P5.17: "The iris closes when the iris motors slow, the input sun turns against the back cap and the output spider turns the inner barrel slowly against the outer barrel." | P5.12 to P5.17 |
| C4 | Quinn, on "2. Christmas Tree Stand, Collets and Wing Nut": the part is a core holder; one component is the collet holder (the former stand); no hedging | Heading "6. Core Holder". Names: core holder (assembly), collet holder (BOM `stand_receiver`), clamp sleeve (BOM `holder`). No "formerly" note. Christmas, xmas, stand as a part name: 0 | P6.1: "The core holder holds the core vertical through the cut cycle and carries its weight through the collet to the base." P6.3: "A threaded wing nut drives a clamp sleeve down the collet's 10-degree cone to compress the collet on the core." P6.5: "The collet holder lifts out of two printed saddle halves on the base without tools." Figure 1 caption: "...with the core holder, frame, linear motion system, sled and drill labelled." Table B1 caption: "Core holder reaction torque against 36 V trunk power..." | P6.1 to P6.5, PB.1, PB.3, PB.7, Figure 1, Table B1 |

## (b) Quinn's sections 3 to 5 (outline sections 2 to 4): edits

The table records the Engineer phase 1 text. Final text after the Editor and Writer passes is in `report_outline.md` P2.1 to P4.3 and in `step14.9_r2_editor_change_log.md` and `step14.9_r2_writer_log.md`; "jackscrew" in this table became "leadscrew" by Orchestrator ruling 1.

Multi-sentence paragraphs (his P4.3, P5.2, P5.4) sit whole on one line, the P1.1 form; the first sentence is the topic sentence, the rest are support sentences. Nothing he cut is restored.

| New id | Quinn's text | Outline text | Edits |
|---|---|---|---|
| P2.1 | The frame consists of a free-standing base, three 1.5 m columns and three 1 m top bars that form the top triangle. | unchanged | none |
| P2.2 | The material is 30-6060 aluminum extrusion with 3D printed bracketry. | The frame material is 30-6060 aluminum extrusion with 3D-printed bracketry. | "The material" names the frame (the line stands alone as a topic sentence); compound adjective hyphen |
| P2.3 | The top triangle comes off for servicing the sled and drill. | unchanged | none |
| P3.1 | ...down into core cutting position. | ...down into core-cutting position. | compound adjective hyphen |
| P3.2 | Linear rails are attached to the three vertical columns. | unchanged | none |
| P3.3 | Attached to the side of each column are three leadscrews. The leadscrews are powered by three NEMA 17 gearmotors (100:1 gearing). NEMA 17 lift motors hold the sled with the power off. | Attached to the side of each column is one jackscrew. The jackscrews are powered by three NEMA 17 gearmotors with 100-to-1 gearing. The NEMA 17 lift motors hold the sled with the power off. | one screw per column (delta rule 1); body term jackscrew (R4, WD-A4); 100-to-1 house form; parenthesis to a with-phrase; article |
| P4.1 | ...on the linear motion system, through a 500 mm capture stroke. | ...on the linear motion system through a 500 mm capture stroke. | comma splitting the verb phrase cut |
| P4.2 | The structure of the sled consists of a lower structural plywood base attached to six brackets which attach to the bearing blocks of the linear rails. The sled base is connected to the drill mounting ring (aluminum plate) at the top of the sled by six length of 3/4" sched. 40 PVC pipe. The sled base also has provisions for a stabilizer collar to limit drill runout during core capture, and serves as the mounting bracket for the leadnuts of the linear motion system. | The sled structure consists of a lower structural plywood sled base attached to six brackets that attach to the bearing blocks of the linear rails. The sled base is connected to the drill mounting ring, an aluminum plate at the top of the sled, by six lengths of 3/4 in Schedule 40 PVC pipe. The sled base also has provisions for a stabilizer collar to limit drill runout during core capture and carries the lead nuts of the linear motion system. | "sled base" named at first use; "which" to "that" (restrictive); parenthesis to appositive; "length" to "lengths"; 3/4" and sched. to the house unit form; comma splitting the compound predicate cut; "serves as the mounting bracket for" (P-COPULA) to "carries"; "leadnuts" to "lead nuts" |
| P4.3 | The drill hangs from the sled by the flange-bevel-ring gear. This ring gear connects to a large back cap which attaches to the outer barrel (main structure of the drill). The majority of the weight of the drill is carried by the 12 mm shafts of the pinion gears, with some support coming from the lower support collar. | The drill hangs from the sled by the bevel ring gear on its flange. The ring gear connects to a large back cap, which attaches to the outer barrel, the main structure of the drill. Most of the drill weight is carried by the 12 mm shafts of the pinion gears, with some support from the stabilizer collar. | stacked hyphen compound opened; nonrestrictive comma; parenthesis to appositive; "the majority of the weight of the drill" to "most of the drill weight"; "lower support collar" to "stabilizer collar" (one name, delta rule 2) |

Other text changed for the r2 names: P7.2 "drill ring" to "drill mounting ring", "stabilizer ring" to "sled base". No other outline paragraph or appendix carries the old sled names (grep 0).

Design read against his text (MEASURED, release/bom.md): six cage brackets on six HGH15CA blocks (rows cage_bracket 6, cage_block 6); six link pipes, 3/4 in Sch 40 PVC, 722.0 mm; drill ring 6061-T6 plate 12; stabilizer ring marine-grade plywood 20, carries both carriages, the three lead nuts and the V-wheels; three V-wheels ride the drill-tube collar. All match his sentences except flag F3.

## (c) Old-to-new id map (r1 outline to r2 outline)

| r1 | r2 | r1 | r2 |
|---|---|---|---|
| P2.1 (frame holds rails) | cut (Quinn, 16:51) | P3.4 (top guide, motor below) | cut, folded into Quinn's P3.3 |
| P2.2 | P2.1 (Quinn's P3.1) | P3.5 (one axis) | cut (Quinn, 16:51) |
| P2.3 (printed joints, undrilled) | replaced by P2.2 (Quinn's P3.3) | P3.6 (power-off hold) | folded into P3.3 |
| P2.4 (Carlos's elbow) | cut (Quinn, 16:51) | P4.1 | P4.1 (Quinn's P5.1) |
| P2.5 | P2.3 (Quinn's P3.5) | P4.2, P4.3 | P4.2 (Quinn's P5.2) |
| P3.1 | P3.1 (Quinn's P4.1) | P4.4 | P4.3 (Quinn's P5.4) |
| P3.2 | P3.2 (Quinn's P4.2) | P4.5 (V-wheels on the collar) | folded into P4.2 and P4.3 |
| P3.3 | P3.3 (Quinn's P4.3) | P5.1 onward, PA, PB | unchanged |

Paragraphs 66 before, 59 after (DERIVED, validator).

## (d) Folds and duplicates

No fold beyond Quinn's own at phase 1. The Editor cut the r1 pinion-shaft paragraph (old P5.5, repeat of Quinn's P4.3 sentence 3) and the outer-barrel link in P5.2 (repeat of P4.3 sentence 2). Phase 2 renumbered section 5 to close the gap.

## (e) Test plan changes

Retired (1): LM-03 (lift motors as one axis): Quinn cut P4.5 in his 16:51 master, 2026-12-20.

Amended to Quinn's content, each with its reason in the row or in the Inputs table row "Step 14.9 r2":
- FR-01 (lengths to the precision stated); FR-02 (material and printed brackets; joint detail if-stated after his cut of P3.2 and P3.4); FR-03 (top triangle off for sled and drill service; reason if-stated).
- LM-01 (rails on the three columns; HGR15 if stated); LM-02 (one jackscrew per column on the geared NEMA 17s; Tr10x8 and top guide if stated).
- DL-01 (sled base, brackets on the bearing blocks, six PVC pipes, drill mounting ring, stabilizer collar provision); DL-03 (runout limit by the stabilizer collar; V-wheel mechanism if stated). DL-02 unchanged: it now fails on P4.3 pending flag F3.
- F-12 (1540 mm, stated 1.5 m; undrilled if stated); F-13 (980 mm, stated 1 m); F-14 Required to If stated (Quinn cut P3.4), severity B to I, baseline R to INV; F-17 (one rail line per column required; HGR15 and lengths if stated); F-19 (three 1000 mm jackscrews required; RZ028 Tr10x8 detail if stated); F-24 to F-27 renamed to drill mounting ring, sled base, stabilizer collar and V-wheels, PVC pipes.
- FAB-02 (drill mounting ring, sled base).
- Cold-read key 4 (rails on the three columns, one jackscrew per column, geared NEMA 17s) and key 7 (extrusion with printed brackets; Carlos's elbows out).
- Term list: drill mounting ring (drill ring, ring plate), sled base (stabilizer ring, ...), stabilizer collar (lower support collar, V-ridge collar), PVC pipe (link pipe, ...).
- QMOD note, Inputs row of 2026-12-18, P-OLDNAME paraphrase control text: new sled names.

Re-pointed covers: CS-04 to P2.2; F-15 to P2.2; F-21, F-22 to P3.3; F-24 to F-27, DL-03 to P4.2; F-32, DL-02 to P4.3.

Validator: P-OLDNAME zero-control string to the new names; P-ABBR zero-control string drops "V-ridge collar" (now a synonym); new control "r2 sled names". Tally and citation watch scripts: no change needed.

Counts: 172 before, 1 retired, 171 after (DERIVED, tally).

## (f) 16 to 1 arithmetic

Tooth counts (MEASURED, params.yaml te_psru lines 910 to 917): input sun 60, planets 20 x 5, ring 100; output sun 20, planets 40 x 3, ring 100. Stage ratio, ring fixed, sun in, carrier out: 1 + Z_ring/Z_sun. Input 1 + 100/60 = 8/3; output 1 + 100/20 = 6; overall 16.0 (DERIVED, Python). Mesh: 60 + 2(20) = 100; 20 + 2(40) = 100. P5.6, P5.8, P5.9 (final ids) match.

## (g) Check output

- `python research/quinn/cr_scratch/step14.9/validate_outline.py report_test_plan.md report_outline.md`: exit 0. Tests 171, paragraphs 59, numbered sections 7, appendices 2, references 4, citations 5. Orphan tests [], orphan paragraphs [], unknown IDs [], external-citation problems [], detector hits [], P-OLDNAME [], P-INTCITE []. Kept with disposition: P-TORQUE on P1.1, PB.1, PB.3, PB.7; P-STALE "10 N m" on PB.7. Controls 16 of 16 PASS. RESULT PASS.
- `python research/quinn/cr_scratch/step14.9/tally_report_tests.py report_test_plan.md` (written with `--write`): Total 171; SEC 99, WD 72; FACT 58; B 99, I 72; INV 52, R 119. Suite checks PASS (0 problems). `--controls` 7 of 7 PASS.
- `python research/quinn/cr_scratch/step14.9/citation_watch.py report_outline.md`: controls 4 of 4 PASS; citations 5 in 5 paragraphs, 1 per sentence; flags 0. No root-cause entry.

## (h) Fact flags for Quinn (final)

| # | Where | Text | Design | Status |
|---|---|---|---|---|
| F1 | P1.1 | "a compound planetary gearbox attached to the inner drill barrel" | the gearbox sits in the back cap on the outer barrel; the output spider joins the inner barrel | open |
| F2 | P1.1 | "built from 30-6060 aluminum extrusion and 3D-printed parts" | also aluminum plate (drill mounting ring), marine-grade plywood (sled base), aluminum barrel tube, PVC pipe | open |
| F3 | P4.3 | "the stabilizer collar carries some" of the drill weight | the drill hangs by its flange bevel ring on the pinion shafts; the V-wheels on the stabilizer collar steady the barrel radially. DL-02 accepts the statement by ruling | open |
| F5 | P2.1 | "three 1.5 m columns", "three 1 m top bars" | 1540 mm and 980 mm; F-12 and F-13 accept the rounding | note |
| F6 | P1.1 | the thesis states no purpose for the jig (cold-read mark 1) | the jig cuts cores to measure per-sample specific energy (Appendix B) | open |

F4 (thesis "1-meter-long leadscrews" with no length in the body) closed: P3.3 states "One 1 m leadscrew" (Editor, ruling 3).

## (i) Phase 2 renumber (final ids)

The Editor's cut left P5.5 vacant. Section 5 renumbered sequentially; all other sections were already sequential. Map: P5.6 to P5.5, P5.7 to P5.6, P5.8 to P5.7, P5.9 to P5.8, P5.10 to P5.9, P5.11 to P5.10, P5.12 to P5.11, P5.13 to P5.12, P5.14 to P5.13, P5.15 to P5.14, P5.16 to P5.15, P5.17 to P5.16, P5.18 to P5.17, P5.19 to P5.18, P5.20 to P5.19, P5.21 to P5.20. References updated: outline comments (old P9.1 fold, old P7.1 fold), test plan RES-03 (P5.12), validator delete control (P5.14, iris throat), `report_outline_validation.md`. Ids in sections (b), (c) and (e) above are phase 1 ids.
