# Step 15.2 retire log (The Software Engineer, 2026-12-21)

Contract: gameplan Detail 15 ruling 1. Plan before: 171 tests (`report_test_plan_pre15.md`). Retired 38, amended 47, added 1 (EB-08, PB.7 verbatim), kept 134. Remaps 0: no test gained a kept id; every kept id's covers list equals its `febed71` list minus retired tests. Covering ids at `febed71` from `git show febed71:report_outline.md` (paragraph and caption comments).

## Retired tests

| ID | Scope | Group | Covering ids at febed71 | Reason |
|---|---|---|---|---|
| CA-05 | WD | CA | P7.1 | covering id P7.1 cut; its call-out clause conflicts with Quinn's note (no Table 1 call-out) |
| CS-07 | WD | CS | P6.5 | covering id P6.5 cut; the collet holder saddle is not in Quinn's text |
| ST-01 | SEC:CH | SEC | P6.1 | covering id P6.1 cut |
| ST-04 | SEC:CH | SEC | P6.5 | covering id P6.5 cut |
| PS-02 | SEC:DR | SEC | P5.10 | covering id P5.10 cut |
| PS-03 | SEC:DR | SEC | P5.8, P5.9, P5.11 | covering ids P5.8, P5.9, P5.11 cut; the tooth counts Quinn kept in P5.6 are checked by AN-03 |
| IR-02 | SEC:DR | SEC | P5.16, P5.17 | covering ids P5.16, P5.17 cut |
| IR-03 | SEC:DR | SEC | P5.15 | covering id P5.15 cut |
| DB-02 | SEC:DR | SEC | P5.19 | covering id P5.19 cut |
| DB-03 | SEC:DR | SEC | P5.20 | covering id P5.20 cut |
| EB-04 | SEC:APXB | SEC | PB.7 | drill pull-out at the lowest DM556 current step not in Quinn's text (his PB.7 states the 9.0 N m logger stop); EB-08 checks his PB.7 verbatim |
| F-02 | SEC:CH | FACT | P6.2 | number 112 mm not in Quinn's text |
| F-03 | SEC:CH | FACT | P6.3 | number 10 degree not in Quinn's text |
| F-05 | SEC:CH | FACT | P6.2 | number 12 slits not in Quinn's text |
| F-06 | SEC:CH | FACT | P6.4 | covering id P6.4 cut; 8 mm pitch and 45 degree not in Quinn's text |
| F-07 | SEC:CH | FACT | P6.3 | number 230 mm not in Quinn's text |
| F-08 | SEC:CH | FACT | P6.4 | covering id P6.4 cut |
| F-09 | SEC:CH | FACT | P6.1 | covering id P6.1 cut |
| F-10 | SEC:CH | FACT | P6.5 | covering id P6.5 cut |
| F-11 | SEC:DR | FACT | P5.14 | covering id P5.14 cut; number 101.5 not in Quinn's text |
| F-14 | SEC:FR | FACT | P2.2 | three Carlos's elbows not in Quinn's text |
| F-15 | SEC:FR | FACT | P2.2 | three foot saddles and three column-top caps not in Quinn's text |
| F-16 | SEC:FR | FACT | P2.1 | numbers 3/4 in and 3 ft x 3 ft not in Quinn's text |
| F-18 | SEC:LM | FACT | P3.2 | numbers two HGH15CA blocks per column, six in all, not in Quinn's text |
| F-21 | SEC:LM | FACT | P3.3 | numbers 6000-2RS and 20 mm not in Quinn's text |
| F-24 | SEC:DL | FACT | P4.2 | numbers 6061-T6, 12 mm and 2.39 kg not in Quinn's text; the aluminum plate at the top of the sled stays under DL-01 and FAB-02 |
| F-26 | SEC:DL | FACT | P4.2 | three Delrin V-wheels not in Quinn's text |
| F-29 | SEC:DR | FACT | P5.3, P5.5 | numbers 336.5 mm and 340 mm not in Quinn's text |
| F-33 | SEC:DR | FACT | P5.2 | numbers 236 mm, 128.5 mm and 222.0 mm not in Quinn's text; the gearbox in the back cap stays under TE-01 |
| F-34 | SEC:DR | FACT | P5.8 | covering id P5.8 cut; the input-stage tooth counts Quinn kept in P5.6 are checked by AN-03 |
| F-35 | SEC:DR | FACT | P5.9 | covering id P5.9 cut; the output-stage tooth counts Quinn kept in P5.6 are checked by AN-03 |
| F-37 | SEC:DR | FACT | P5.7 | covering id P5.7 cut; module 2 and 21.5 degree not in Quinn's text |
| F-38 | SEC:DR | FACT | P5.10 | covering id P5.10 cut |
| F-41 | SEC:DR | FACT | P5.15 | covering id P5.15 cut |
| F-43 | SEC:DR | FACT | P5.20 | covering id P5.20 cut; number 732.41 mm not in Quinn's text |
| F-44 | SEC:DR | FACT | P5.20 | covering id P5.20 cut; 12 and 6 radial holes not in Quinn's text |
| F-56 | SEC:APXB | FACT | PB.7 | numbers 2.1 A, 10.1 N m and 10 N m not in Quinn's text; his PB.7 carries no citation |
| F-58 | SEC:APXB | FACT | PB.9 | covering id PB.9 cut; numbers 94 s and 0.3 mm not in Quinn's text |

Manager C4 candidates: 25; retired 23 of them. FAB-01 stays on Quinn's Table 1 caption (comment `Table 1 (FAB-01)` at `febed71`); SR-05 stays as a whole-document detector, post-draft. Retired beyond C4: 15 (EB-04 and 14 FACT rows with values absent from Quinn's text).

## Amended tests

| ID | Change (new criterion) | Reason |
|---|---|---|
| TH-01 | Page 1 carries Quinn's thesis claims (locked span L2): the jig is built from 30-6060 aluminum extrusion and 3D-printed parts; a collet holder and a family of collets hold cores from 90 to 105 mm in diameter; the drill attaches to a sled of custom fixturing that holds and actuates the drill and its core-severing iris mechanism; the sled attaches to a linear motion system of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews; three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring that is part of the drill flange; three smaller NEMA 17 motors close the iris through a second bevel ring that transmits torque to a compound planetary gearbox attached to the inner drill barrel; Figure 1 is called out | word-for-word copy updated to the current locked thesis (L2); the seven-collet count is not in the thesis |
| TH-04 | Each section's first topic sentence maps to a claim or a subsystem Quinn's thesis names (Frame, Linear Motion System, Sled, Drill, Core Holder, Bill of Materials); each appendix opener maps to the drill and iris motors the thesis names | section 7 heading is Quinn's 'Bill of Materials' |
| WD-C1 | Fresh-context reader given only the PDF text scores at least 6 of 7 against the answer key; runs twice only, on the concatenated topic sentences (Step 14) and on the final PDF (Step 19) | key pruned to 7 questions (question 8, iris throat, cut); threshold keeps one miss |
| WD-C2 | Page 1 alone answers cold-read questions 3, 5 and 6 to the depth Quinn's thesis states and names the subsystems Quinn's thesis names: collet holder and collets, sled, linear motion system, drill, iris, compound planetary gearbox | answers held to what the thesis states (locked span L2) |
| AU-03 | Each mechanism term outside general engineering use (collet, collet holder, clamp sleeve, compound planetary gearbox, sun gear, spider, iris, back cap) is explained in plain words at first use | V-groove race not in Quinn's text |
| WD-A3 | Every "Figure N" and "Table N" in the text resolves to an existing figure or table; every figure and table except Table 1 is called out in the text; no sentence calls out Table 1 (Quinn's note) | Quinn's note: no Table 1 call-out (gameplan Detail 15 ruling 2) |
| CS-01 | Every value stated in more than one place (collet range, stroke, barrel sizes, gearbox tooth counts and the 16 to 1 reduction, 50 mm arm) matches the design value (own-design rows) or the References entry (external rows) at every location: text, captions, tables, figures | iris throat and drill current not in Quinn's text |
| CS-02 | P-STALE reads zero | Quinn's PB.7 states 9.0 N m; the 10 N m collet-hold clause is not in his text |
| PQ-12 | `check_outline_openers.py --identical` on the `lockspans.py --strip` copies of `report_outline.md` and the build source reports zero DIFFERS, EXTRA, MISSING, NOTSAME and PUNCT rows | gameplan Detail 15 ruling 7 (strip copies) |
| SR-03 | Zero P-CORE hits; zero sentences on core count, length, mass, density, tolerance, material, supply or Mines data; core diameters appear only as the collet range | iris throat for the 100 mm core and the Appendix B core hold not in Quinn's text |
| SR-05 | Zero P-TORQUE hits carrying a number on the wing nut; the wing nut is described by its threaded compressive clamp; P-TORQUE hits in Quinn's locked text (P1.1 and P5.13 gearbox torque, PB.1 and PB.3 core holder torque, PB.7 9.0 N m logger stop) are dispositioned KEEP | drill pull-out clause not in Quinn's text; KEEP list matches his locked text |
| FR-02 | States that 3D-printed brackets join the 30-6060 aluminum extrusion at the frame joints | joint detail (foot saddles, T-joints, Carlos's elbows, undrilled columns) not in Quinn's text |
| FR-03 | States that the top triangle comes off for servicing the sled and drill | reason clause (sled base wider than the opening) not in Quinn's text |
| LM-01 | States a linear rail on each of the three vertical columns, with the sled base brackets attached to the rail bearing blocks | HGR15 and inboard face not in Quinn's text |
| LM-02 | States one leadscrew per column, turned by the geared NEMA 17 lift motors, with the lead nuts attached to the sled base | Tr10x8 and top-guide suspension not in Quinn's text |
| ST-02 | States that a threaded wing nut drives the clamp sleeve down to compress the collet and apply an even clamping pressure to the core | 10 degree cone and collet-holder sequence not in Quinn's text |
| DL-02 | States that the drill hangs from the sled by the bevel ring gear on its flange, the 12 mm pinion shafts carry most of the drill weight and the stabilizer collar carries some (Quinn's locked text, P4.3); no other drill support is described | word-for-word update to locked span L12 |
| DL-03 | States that the sled base supports the stabilizer collar that limits drill runout during core capture | V-wheel mechanism not in Quinn's text |
| TE-01 | States that the top end is the drive assembly at the head of the drill with one drive for the drill and a separate drive for the iris; the gearbox is contained within the back cap; the bevel-gear flange bolts to the back cap; the drill bevel ring gear is integral with the flange, teeth facing down | outer barrel link and aft face not in Quinn's text; criterion cut to P5.1 to P5.3 |
| TE-02 | States that three NEMA 23 motors drive the drill bevel gear with 16-tooth pinions | 120 degree spacing and mesh from below not in Quinn's text |
| TE-03 | States the iris bevel as a second 96-tooth ring gear facing up, with an integral ball bearing connecting the drill bevel gear and iris bevel gear that carries the vertical reaction forces | V-groove race about the flange not in Quinn's text; his ball bearing statement |
| PS-01 | States that the compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out) (comment C1) | helical stages and ring-gear rotation (cut P5.7) not in Quinn's text |
| IR-01 | States that the inner barrel turns against the outer barrel to open and close the iris | tip ends not in Quinn's text |
| DB-01 | States outer and inner aluminum barrels with a PTFE sleeve in the interstitial space | barrel fixings (cut P5.19) not in Quinn's text |
| AN-03 | P5.6 gives the stage tooth counts (input: 60-tooth sun, five 20-tooth planets, 100-tooth ring; output: 20-tooth sun, three 40-tooth planets, 100-tooth ring) and the reduction (1 + 100/60)(1 + 100/20) = 16 (in) to 1 (out); the 6-to-1 ring-and-pinion gearing it states equals 96/16 | Quinn's P5.6 carries the tooth counts and the 6-to-1 gearing; the 'retired' clause is void |
| FAB-01 | Table 1 lists the bill of materials by class with counts and no fasteners (Quinn's caption); counts match the design; no sentence calls out Table 1 (Quinn's note) | class list (cut P7.1) not in Quinn's text; covered by the Table 1 caption comment |
| EA-06 | Figure A1 is the FreeCAD wiring schematic and carries every designator the text names (S1, DB1, PSU1); Table A1 lists the electrical parts with counts that match the release bill of materials; both are called out in Appendix A | U1 not in Quinn's text |
| EB-05 | States the spherical-shell kerf that the leaves sweep through | close time and depth of cut (cut PB.9) not in Quinn's text |
| F-01 | Required: seven collets for cores from 90 to 105 mm in 2.5 mm increments | 90.0 and 105.0 cut to Quinn's 90 and 105 |
| F-12 | Required: three columns, 1.5 m | 1540 mm and undrilled not in Quinn's text |
| F-13 | If stated: three top bars, 1 m | 980 mm not in Quinn's text |
| F-17 | Required: one linear rail on each of the three columns | HGR15, 200 mm and 1200 mm not in Quinn's text |
| F-19 | Required: three leadscrews, one per column, 1 m (thesis: 1-meter-long leadscrews) | 1000 mm and RZ028 Tr10x8 detail not in Quinn's text |
| F-20 | Required: three geared NEMA 17 lift motors | 17HS19-2004S1 and steel L-brackets not in Quinn's text |
| F-22 | If stated: the three 100-to-1 geared NEMA 17 lift motors hold the sled when the power is off | word-for-word update (P3.3 grammar fix) |
| F-25 | If stated: the sled base is 20 mm marine-grade plywood at the bottom of the sled, on six brackets attached to the bearing blocks of the linear rails, with attachment locations for the lead nuts; no mass is stated | 598.7 x 587.1 mm envelope, three lead nuts and V-wheels not in Quinn's text |
| F-27 | If stated: six lengths of 3/4 in Schedule 40 PVC pipe connect the sled base to the drill mounting ring | 722.0 mm, printed sockets and azimuths not in Quinn's text |
| F-28 | Required: 96-tooth bevel ring integral with the drill flange, teeth down, three 16-tooth pinions, ratio 6 to 1 | module 3.5 not in Quinn's text |
| F-31 | If stated: 96-tooth iris bevel, teeth up; an integral ball bearing connecting the drill bevel and the iris bevel carries the vertical reaction forces | 74 balls, 12.7 mm, 302 mm and 90 degree not in Quinn's text |
| F-32 | If stated: 12 mm pinion shafts carry most of the drill weight; the stabilizer collar carries some | bronze bushings not in Quinn's text |
| F-36 | Required: gear reduction ratio 16 (in) to 1 (out) = (1 + 100/60)(1 + 100/20) | stage ratios 2.667 and 8/3 not in Quinn's text |
| F-39 | If stated: CF-PC for gears and shaft supports; PTFE sheet for washers | word-for-word update to P7.2; bevel and thrust-washer detail (cut P5.11) dropped |
| F-40 | Required: the inner barrel turns against the outer barrel to open and close the iris; the iris motors rotate the inner barrel at a different rate than the outer barrel; the input sun turns relative to the back cap and the output spider turns the inner barrel against the outer barrel | fixing to the output spider and rod drive path (cut P5.15) not in Quinn's text |
| F-42 | Required: outer 6.0 in OD, inner 5.5 in OD, 1/8 in walls; PTFE sleeve in the interstitial space | 152.40, 146.05, 139.70 and 133.35 mm not in Quinn's text |
| F-54 | If stated: HX711 at 80 samples/s; the sentence cites (Avia Semiconductor, n.d.) | RATE pin setting not in Quinn's text |
| F-57 | Required: the kerf is a spherical shell of 29,500 mm3 that the leaves sweep through | radii 67.58 and 70.75 mm not in Quinn's text |
| F-59 | Required: specific energy is the load-cell cut energy divided by the kerf volume (own definition) | word-for-word update to PB.10 |

## Added test

| ID | Change | Reason |
|---|---|---|
| EB-08 | New: Quinn's PB.7 text appears verbatim ("The logger stops all motors when the core holder torque reaches 9.0 N m.") | PB.7 left with no test after EB-04 and F-56 retired (ruling 1: one verbatim test, nothing more) |

## Other plan edits

- Thesis statement section: locked span L2, word for word.
- Cold-read key: 7 questions; question 8 (iris throat) out; answers 1, 2 and 6 cut to Quinn's text.
- Controls: fact-check fixture moved from F-11 and F-34 to F-01, F-23, F-28, F-36, F-42; paraphrase fixtures for P-HEDGE, P-GEARBOX and P-TORQUE use Quinn's sentences; cold-read zero control 0 of 7; coverage control on P5.18 and the Table 1 caption.
- Inputs and rulings: Step 15 row added; retired ids left the Tests column of the older rows.
- Record format: section 7 is Bill of Materials; saddle halves left the CH scope.
- Detector note: Quinn's PB.7 states 9.0 N m and reads 0 on P-STALE.
- Tally section points at the Step 15 tally copy.
