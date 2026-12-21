# Report test plan: core cutter test jig design report

Step 13 (gameplan Detail 13). Author: The Software Engineer, 2026-12-18. Amended Step 14.9.1 by The Engineer, 2026-12-20 (architecture migration to Quinn's DOCX, tdd_method Principle 6; record in `research/quinn/cr_scratch/step14.9/step14.9_engineer_comment_disposition.md`), and again at the r2 rerun on Quinn's 16:51 master (his rewrite of the frame, linear motion system and sled sections; record in `research/quinn/cr_scratch/step14.9/step14.9_r2_comment_disposition.md`). Amended Step 15.2 by The Software Engineer, 2026-12-21, to the outline rebuilt from Quinn's final DOCX at f9b7200 (record in `research/quinn/cr_scratch/step15/step15_software_engineer_signoff.md`). Method: `method/tdd_method.md` Prompt 1. Contract: every test below runs against the report build source and the built DOCX and PDF at Step 19. This plan is the team's check list only; reviewers and the Step 18 Fact-Checker never get it.

## Thesis statement

The core cutter test jig is built from 30-6060 aluminum extrusion and 3D-printed parts. The team developed a collet holder and a family of collets to hold cores from 90 to 105 mm in diameter. The drill attaches to a sled. The sled consists of custom fixturing to hold and actuate the drill and its core-severing iris mechanism. The sled attaches to a linear motion system. The linear motion system consists of three linear rails and three geared NEMA 17 motors attached to 1-meter-long leadscrews. Three NEMA 23 motors turn the drill through pinions on a 96-tooth bevel ring. The bevel ring is part of the drill flange. Three smaller NEMA 17 motors close the iris through a second bevel ring. The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel. See Figure 1.

The thesis is Quinn's final text, word for word from his DOCX at f9b7200 (locked span L2 of the outline; Step 15 R1). TH tests check against his claims. Its claims are our own design and carry no source (R5).

## Inputs and rulings encoded

| Ruling | Source | Tests |
|---|---|---|
| Reader: technically cognizant technology executive with little time; clipped engineer register | gameplan.md:1274 (Q-R1); gameplan.md:53 | AU-01 to AU-04, WD-C1, WD-C2 |
| Breadth: the whole jig: frame, linear motion system, sled, drill (top end, compound planetary gearbox, iris drive, drill barrels), core holder with collets and wing nut, fabrication; Appendices A and B | gameplan.md:1275 (Q-R2); Step 14.9 R1 | TH-04, section groups |
| Design authority: Fusion `CUT JIG - QMOD.step`; repo model, params.yaml, release/ and step 12.x records support | gameplan.md:1276 (Q-R3) | CS-04, WD-A4, FACT group |
| Design report, brass tacks, no test data claims | gameplan.md:1277 (Q-R4) | SR-06 |
| Report does not mention the gearbox investigation; states the one-piece input spider pins and M6 planet attachments | gameplan.md:1278 (Q-R5) | SR-04, PS-02, F-38 |
| Byline: Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary | gameplan.md:1279 (Q-R6); Quinn 2026-12-18 (surname Keppler) | FB-13 |
| Public repo; no email address | gameplan.md:1280 (Q-R7) | SR-07, SR-08 |
| Wing nut threaded for compressive load, no torque figure; iris throat 101.5 for the 100 mm core; collet range only, nothing on the cores; 6 in drill; no enumeration of what the report does not cover or what was not done | gameplan.md:1281 (Q-R8) | F-08, F-11, SR-01, SR-02, SR-03, SR-05, CS-02 |
| No word or page count; length is never a test. DOCX plus PDF, Unleashed Robotics house style | gameplan.md:1282 (Q-R9); claude-docx-bundle/docx_style.md | SR-11, FB group |
| Quinn rulings 2026-12-18 (Step 14): byline Sean Keppler; collet capability across the core sizes and the 101.5 iris for the 100 mm core; inner barrel length from the QMOD; stabilizer ring is the lower sled plate, marine-grade plywood, 20 mm, described in the sled section (named sled base from r2) | Quinn 2026-12-18 | FB-13, ST-03, F-11, F-43, DL-01, F-25 |
| Trick-sentence ban; negative parallelism and procedural statements banned | CLAUDE.md "Writing roles and trick sentences"; supplements/signs_of_ai_writing.md 1.7, 2 | PQ-02 to PQ-04 |
| Step 14.9 R1: section order 1 Thesis Statement, 2 Frame, 3 Linear Motion System, 4 Sled, 5 Drill, 6 Core Holder, 7 Fabrication and Bill of Materials, Appendix A Electronics, Appendix B Energy Measurement, References | step14.9_manager_open.md R1 | section codes, CA-01 |
| Step 14.9 R2 (comments C0 to C3): one Drill section; the mechanism is a compound planetary gearbox, gear reduction ratio 16 (in) to 1 (out); the old name leaves the report | step14.9_manager_open.md R2 | PS-01, AN-03, F-36, CS-09 |
| Step 14.9 R3 (comment C4): core holder; its collet seat is the collet holder; the part the wing nut drives is the clamp sleeve | step14.9_manager_open.md R3 | ST-01 to ST-04, F-09, F-10, WD-A4, CS-09 |
| Step 14.9 R4: Quinn's thesis | step14.9_manager_open.md R4 | TH-01, TH-04, TH-05, WD-C2, CS-08 |
| Step 14.9 R5, R5a, R5b: no internal citations; References in APA 7, one test per external claim naming the same entry; citation explosion watch | step14.9_manager_open.md R5 to R5b | CS-10, FB-11, FB-12, F-45, F-49, F-54 to F-56, F-58, F-59, CW-01 to CW-03 |
| Step 14.9 R7: Summary, Analysis and Resolution stay cut | step14.9_manager_open.md R7, R8 | Retired tests |
| Step 14.9 r2: Quinn's rewrite of the frame, linear motion system and sled sections is his content, cuts and order; his sled terms (sled base, drill mounting ring, stabilizer collar) run through the report | step14.9_r2_delta.md rules 1 and 2 | FR-01 to FR-03, LM-01, LM-02, DL-01 to DL-03, F-12 to F-14, F-17, F-19, F-24 to F-27, WD-A4, WD-C1 key 4 and 7 |
| Step 14.9 r2 Orchestrator rulings: Quinn's term "leadscrew" throughout; DL-02 accepts his stabilizer collar support statement (flag F3 stays open); "1 m" carried into the leadscrew sentence | Orchestrator, Engineer r2 flags F3 and F4 | WD-A4, TH-01, TH-05, LM-02, FAB-01, F-19, DL-02, CS-08, WD-C1 key 4 |
| Step 15 R1, R2: Quinn's DOCX at f9b7200 is the master, every body paragraph locked; 17 ids cut (P5.7 to P5.12, P5.14 to P5.17, P5.19, P5.20, P6.1, P6.4, P6.5, P7.1, PB.9); section 7 renamed Bill of Materials; no sentence calls out Table 1 | step15_manager_open.md R1, R2; Quinn's direction paragraph in the DOCX | Retired tests (Step 15), PQ-12, PQ-13, CS-02, TH-01 |
| Step 15 R4: STE pilot; the reader-facing copy is written in STE approved words plus squawked project words | step15_manager_open.md R4; tdd_method.md STE test-group bullet | STE-01 to STE-04 |

Superseded template items. Q-R4 and Q-R8 retire three items of the pre-Q-R Document Structure template (gameplan.md:53-56): page 1 "the verification result" and "what is deferred", and the resolution's "open items". The cold-read question set drops "what was verified", "what is not verified" and "what is deferred" for the same reason. WD-A2's "results JSON field" becomes a design value or a References entry, since the report carries no test data.

QMOD note. The QMOD assembly tree (STEP product structure, read 2026-12-18) has five top-level groups; the group that holds the collets, holder, washer and wing nut is the core holder of the report, the object `holder` is the clamp sleeve, and the collet seat (release BOM `stand_receiver`) is the collet holder. SLED holds drill_ring, six link_pipe and six link_socket objects, three vwheel objects, the twelve cage_block and cage_bracket objects, and one unnamed plate body (SOLID001), the sled base (release BOM `stabilizer_ring`): 20.0 mm thick, envelope 598.66 x 587.12 mm, carrying both rail-block brackets, the three lead nuts and the three V-wheels, with the link pipes on it and the drill ring on the pipe tops. The report uses Quinn's names: sled base, PVC pipe, drill mounting ring (BOM `drill_ring`) and stabilizer collar (the collar on the outer barrel that the V-wheels bear on); the term list carries them.

## Test record format

Each test is one table row with eleven cells: ID, Scope, Group, What is tested, Pass/fail criterion, Evidence required, Mode, Severity, Primary source, Verification status, Baseline.

- Scope: WD (whole document, run once on the finished draft) or SEC:<section>. Section codes (Step 14.9): FR 2 Frame; LM 3 Linear Motion System; DL 4 Sled; DR 5 Drill (top end, compound planetary gearbox, iris drive, drill barrels); CH 6 Core Holder (collet holder, collets, wing nut, clamp sleeve, saddle halves); FAB 7 Bill of Materials (Fabrication and Bill of Materials until Step 15); APXA Appendix A Electronics; APXB Appendix B Energy Measurement. Quinn's thesis (section 1) is checked by the WD tests TH-01, TH-02, TH-05, WD-C2 and CS-08. Test IDs keep their Step 13 prefixes (TE, PS, IR and DB tests sit in SEC:DR; ST tests sit in SEC:CH).
- Group: STE Simplified Technical English (Step 15), TH thesis and lead-first, AU audience comprehension, CA communication architecture, CS consistency and echo sites, CW citation explosion watch, PQ prose-quality detectors, SR scope rulings, FB format and build, SEC section content, FACT claims of fact.
- Mode: A automated (script or grep), M manual (reader judgement with recorded evidence), X mixed (script finds candidates, reader disposes).
- Severity: B blocking (Step 19 cannot ship with a failure), I important (fixed before Step 19 unless the Manager records a reason).
- Primary source: on a FACT row about our own design, empty. We are the authority on our own design (Quinn 2026-12-20); the test checks the text against the design for consistency and names no source. On a FACT row whose claim rests on an external document, the References entry the report cites for that claim, with the page, table or equation. On a non-FACT row, the ruling or method that sets the requirement (gameplan rows cite the gameplan line and its Q-R label or anchor); it is never a fact source for the report.
- Verification status: on an external FACT row, the state of the check of that reference: VERIFIED (a Fact-Checker read the cited page and it says what the test says) or READ (an agent read the source and summarized it; the Step 18 Fact-Checker verifies it). Empty on own-design FACT rows. n/a on non-FACT rows.
- Baseline (Principle 10): R means the test fails on the untouched baseline (no report exists); INV means the test passes on the baseline and is an invariant whose known-bad control carries its weight.
- FACT rows: "Required" means the report must state the claim; "If stated" means any statement of it must match.

## Detector patterns

Case-insensitive, except P-ABBR and P-CITE, which run case-sensitive. Each pattern runs on the build source with locked spans, headings and the reference list excluded unless the test says otherwise. APA citations are removed from a sentence before the other patterns run on it. A hit is a candidate for X-mode tests and a failure for A-mode tests.

```
P-BANNED   Privately|Honest answer|Let me be clear|I want to be upfront|Two things I'm not doing|To be fair|It's important to flag|I hope this helps
P-NEGPAR   \bnot only\b|\bnot just\b|\brather than\b|\binstead of\b|\bnot\b[^.]{0,60}\bbut\b|\bno \w+, no \w+
P-PROC     \bpreserv|\bretain|\bavoid|\bensur|\baim(ed|ing)? to\b|\bindependently\b|\bgenuinely\b|\bactually\b|\bverified\b|\bconfirmed\b|\bchecked\b
P-PUFF     \bstands as\b|\btestament\b|\bcrucial\b|\bpivotal\b|\bunderscore|\blandscape\b|\bboasts?\b|\bshowcas|\bexemplif|\bgroundbreaking\b|\bseamless|\bmeticulous|\brobust\b|\bcutting-edge\b|\bdelve|\btapestry\b|\bAdditionally\b
P-ING      ,\s(ensuring|highlighting|underscoring|reflecting|contributing to|showcasing|emphasizing|demonstrating|enabling)\b
P-COPULA   \bserves as\b|\bstands as\b|\brepresents\b|\bfunctions as\b|\bacts as\b
P-DASH     \u2014|\u2013|(?<![-\w])--(?![-\w])|---
P-HEDGE    not (covered|addressed|verified|tested|included|modell?ed|in scope)|out of scope|beyond the scope|limitation|assumption|assumed|future work|deferred|open item|\bTBD\b|remains to be|has not been|have not been|was not|were not|next phase|will be (tested|verified|built|validated)|caveat
P-SOFT     \bmay\b|\bmight\b|\bcould\b|\bapproximately\b|\bappears? to\b|\blikely\b|\bpotentially\b|\bexpected to\b|\bshould\b|\bbelieve
P-CORE     Mines|Colorado School|subcontract|precast cores? (are|were) (supplied|made|cast)|core (count|length|mass|weight|density|tolerance)|\d+\s*cores\b|\b(500|750|1000) mm (long )?cores?\b|kg/m|2400|concrete|basalt|rock type|±|\+/-
P-GEARBOX  investigat|planet retention|retention (study|review)|gearbox (review|study|issue|problem|concern)|Sean's (gearbox|PSRU)
P-TORQUE   N\s?m\b|N·m|newton.?met|ft.?lb|in.?lb|\btorque\b
P-TEST     \btested\b|test (result|data|run)|\bmeasured\b|\bpassed\b|\bpytest\b|neighbou?r check|clash|overlap|verified by|qualification|load test|hold test|safety factor|\bSF \d|probe
P-EMAIL    [\w.+-]+@[\w-]+(\.[\w-]+)+
P-PRIVATE  C:\\Users|OneDrive|shootquinn|AppData|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b
P-PROCESS  \bagent|\bpersona|orchestrator|gameplan|\bStep 1[2-9]|cr_scratch|\bClaude\b|CR-Agents|\bTDD\b|test plan|patterned cop|not modell?ed|model of record|reconcil|FreeCAD|Fusion
P-KEY      \b[a-z][a-z0-9]*_[a-z0-9_]+\b|\b[a-z][a-z0-9_]*\.[a-z_]+\b
P-STALE    108\.585|106\.585|10 N m|337\.15|\b7 in\b|177\.8|Sch(edule)? 40 pipe|6 in pipe|Tr14|1000 N|650 mm|top gusset|ratchet hoist|weight on bit|WOB
P-HISTORY  \bretired\b|\bsuperseded\b|\bstale\b|was changed|previous (design|version)|earlier (design|version)|originally|no longer|last draft|now (uses|replaced)
P-OLDNAME  PSRU|propeller speed|Christmas|xmas|\bthe stand\b|\ba stand\b|\bstand receiver\b
P-INTCITE  params\.yaml|release/|gameplan|\bQMOD\b|cr_scratch|research/|output/|scripts/|\b[\w-]+\.(md|py|step|stl|json|yaml|FCStd|pdf|png)\b|\b[\w./-]+\.\w+:\d+|\blines? \d+
P-ABBR     \b[A-Z](?:[A-Z0-9]|-(?=[A-Z0-9]))+\b
P-CITE     \(([A-Z][A-Za-z-]+( [A-Z][A-Za-z-]+)*( et al\.| & [A-Z][A-Za-z-]+)?, (\d{4}[a-z]?|n\.d\.)(, p\. \d+)?)(; [A-Z][A-Za-z-]+( [A-Z][A-Za-z-]+)*( et al\.| & [A-Z][A-Za-z-]+)?, (\d{4}[a-z]?|n\.d\.)(, p\. \d+)?)*\)
```

P-STALE drops "load cell" at Step 14.9: the beam load cell is the Appendix B primary measurement (Step 21). Its "10 N m" stays. Quinn's PB.7 at f9b7200 no longer states it; a "10 N m" collet hold stated in a PB.7 support sentence (F-56, EB-04) is dispositioned under CS-02.

P-ABBR allowed list (defined or exempt): PLA, CF-PC, PETG, PTFE, PVC, NEMA, HGR15, HGH15CA, Tr10x8, DOCX, PDF, ID, OD, M5, M6, CAD, STEP, ISO, DIN, XL, RAMPS, DM556, ULN2803A, LRS-350-36, HX711, INA228, S1, DB1, PSU1, U1. XL is the Prusa XL product name; RAMPS, DM556, ULN2803A, LRS-350-36, HX711 and INA228 are product designations; S1, DB1, PSU1 and U1 are reference designators on Figure A1. A hyphen joins a token only when a capital or digit follows it, so the V of V-wheel and V-ridge is not a token. Every other all-caps token is expanded at its first use in each section.

## Controls (Principle 9)

Each detector runs its controls before its output counts. The Software Engineer writes the fixtures at Step 16 under `research/quinn/cr_scratch/step13_controls/` and records results next to each gate's output at Steps 16, 17 and 19. The Step 14.9 validator (`research/quinn/cr_scratch/step14.9/validate_outline.py`) carries inline controls for P-OLDNAME, P-INTCITE, the external-citation check and the outline detectors.

| Detector | Zero control (must read 0) | Known-bad control (must fire) | Paraphrase control (must pass) |
|---|---|---|---|
| P-BANNED, P-PUFF, P-ING, P-COPULA, P-DASH (PQ-01, PQ-05 to PQ-08) | `zero.md`: four plain paragraphs on the jig frame and core holder, written to the house style | `bad_tells.md`: one planted hit per pattern alternative | n/a (fixed-string bans) |
| P-NEGPAR (PQ-02) | `zero.md` | `bad_negpar.md`: "The wing nut clamps the collet rather than the clamp sleeve." and "It is not just a holder, it is a fixture." | `para_negpar.md`: a contrast whose Y is a live option named in the disposition is dispositioned KEEP |
| P-PROC (PQ-03) | `zero.md` | `bad_proc.md`: "We ensured the thread engages.", "The collet range was preserved." | n/a |
| Trick sentences (PQ-04) | the eight "Should be" sentences of CLAUDE.md rewritten to jig content: 0 marks | the eight "Bad" forms of CLAUDE.md rewritten to jig content: 8 marks | a plain declarative sentence ending in a noun list after a colon: 0 marks |
| P-HEDGE, P-SOFT (SR-01, SR-02) | `zero.md` | `bad_hedge.md`: a "Limitations" heading, "Core retention was not tested.", "The iris may need a larger throat." | `para_hedge.md`: "The top bars bolt on and come off for service." passes |
| P-CORE (SR-03) | `zero.md` holding "The seven collets hold cores from 90 to 105 mm." | `bad_core.md`: "Mines supplies 12 cores 750 mm long, ±1 mm." | `para_core.md`: "Collets in 2.5 mm steps cover 90 to 105 mm." passes |
| P-GEARBOX (SR-04) | `zero.md` | `bad_gearbox.md`: "Sean's planet retention investigation is open." | `para_gearbox.md`: "The input spider prints with its pins as one piece; M6 screws hold the planet attachments." passes |
| P-TORQUE (SR-05) | `zero.md` | `bad_torque.md`: "The wing nut holds 10 N m." | `para_torque.md`: "The threaded wing nut drives the clamp sleeve down the collet cone and compresses the collet on the core." passes |
| P-TEST (SR-06) | `zero.md` | `bad_test.md`: "The clamp passed a hold test; the suite ran 1944 passed." | n/a |
| P-EMAIL, P-PRIVATE (SR-07, SR-08) | `zero.md` and a DOCX built from it with author "Quinn Morley" | `bad_email.md` plus a DOCX whose core properties carry an address | n/a |
| P-PROCESS, P-KEY (SR-09, SR-10) | `zero.md` | `bad_process.md`: "The te_spider_in key and jig2.drive were checked by an agent at Step 16." | `para_key.md`: "The input spider" passes |
| P-STALE (CS-02) | `zero.md` | `bad_stale.md`: "The iris opens to 108.585 mm." | n/a |
| P-OLDNAME (CS-09) | "The compound planetary gearbox sits in the back cap; the collet holder sits in its saddle." reads 0 | "The PSRU turns the sun.", "The Christmas tree stand holds the collet.", "propeller speed reduction", "xmas tree", "the stand lifts out" each fire | "Six PVC pipes stand on the sled base." reads 0 (verb, not the part name) |
| P-INTCITE (CS-10) | a clean sentence and a clean comment (`covers: F-01 | facts: F-01`) read 0 | "The collet range is 90 to 105 mm (params.yaml:21)." and a comment carrying "release/bom.md" each fire | n/a |
| External citation check (FB-11, FACT external rows) | each external FACT row's sentence carries its APA citation and the reference entry exists: 0 problems | a sentence on F-54 with its citation removed fires; a citation with no References entry fires | n/a |
| P-ABBR (WD-A1) | `zero_abbr.md`: every token defined, plus "Prusa XL", "V-wheel" and "V-ridge" | `bad_abbr.md`: planted undefined "ICD" | n/a |
| P-CITE (FB-11) | `zero_cite.md`: three APA citations with matching references, one group author and one n.d. | `bad_cite.md`: one citation with no reference entry, one "(Morley 2026)" missing its comma | n/a |
| check_plain_order.py (PQ-11) | `python -X utf8 scripts/check_plain_order.py --controls` exit 0 (2026-12-18 baseline: exit 0) | the same run: plain_* fixtures fire per plain_expected.json | plain_*_paraphrase fixtures |
| check_outline_openers.py (PQ-12) | `python -X utf8 scripts/check_outline_openers.py --controls` exit 0 (2026-12-18 baseline: exit 0) | openers_bad, openers_missing, openers_extra fire | openers_paraphrase passes |
| lockspans.py (PQ-13) | `python -X utf8 scripts/lockspans.py --controls` exit 0 (2026-12-18 baseline: exit 0); validator marker check on a paired span: 0 problems | lockspans_unclosed, lockspans_nested exit 2; validator marker check fires on an unpaired open marker, a close ID that differs and a marker with no ID | n/a |
| check_ste.py (STE-01 to STE-04) | `python -X utf8 scripts/check_ste.py --controls`: ste_zero and paraphrase fixtures read 0 (2026-12-21 open: 25 PASS, 0 FAIL) | the same run: each ste_bad_* fixture fires its rule (NOTAPPROVED, UNLISTED, POS, ING, CONTRACTION, CLUSTER, SEMICOLON, LENGTH, PARAGRAPH); ste_locked reads 0 outside the span | ste_paraphrase reads 0 |
| citation_watch.py (CW-01) | built-in clean paragraph: 0 flags | built-in paragraph with one source twice in a sentence and on consecutive sentences: both flags fire | n/a |
| Echo-site audit (CS-01) | the audit on `zero.md` with its value table: 0 mismatches | `bad_echo.md`: collet range 90 to 105 in one place, 85 to 105 in another | n/a |
| Fact check (FACT group) | `zero_fact.md`: five sentences carrying the F-01, F-11, F-23, F-34 and F-42 values: 0 mismatches | `bad_fact.md`: the same sentences with the iris throat at 108.585 and five input planets changed to three: 2 mismatches | the same values worded differently: 0 mismatches |
| Cold read (WD-C1) | an unrelated technical document scores 0 of 8 | the report with the core holder, collet and wing nut material deleted fails questions 2 and 3 | answers in the reader's own words score against the concept in the key |
| Coverage matrix (CA-01) | the full matrix shows no orphans (Step 15 validator: delete P5.13 orphans F-11) | delete one paragraph: its tests show orphaned; plant a paragraph with no test: it shows orphaned | n/a |

## Cold-read question set and answer key (WD-C1)

| # | Question | Answer key (concept, any wording) |
|---|---|---|
| 1 | What does the jig do? | Holds a core upright while the spinning drill descends over it, closes the iris to cut and retain the core, and lifts it out |
| 2 | How is a core clamped? | A collet sits in the collet holder of the core holder; a threaded wing nut drives the clamp sleeve down the collet cone and compresses the collet on the core |
| 3 | What range of core sizes does the collet family hold? | 90 to 105 mm, seven collets in 2.5 mm steps |
| 4 | How does the drill move up and down? | The sled rides on linear rails on the three columns, driven by one leadscrew per column on geared NEMA 17 motors |
| 5 | How is the drill turned? | Three NEMA 23 motors drive pinions on a 96-tooth bevel ring integral with the drill flange |
| 6 | How is the iris actuated? | Three NEMA 17 motors turn the iris bevel, the rod and the gearbox input sun; the compound planetary gearbox (16 to 1) turns the inner barrel against the outer barrel |
| 7 | What is the frame built from? | 30-6060 aluminum extrusion with 3D-printed brackets: a free-standing base, three columns and three top bars forming the top triangle |
| 8 | What is the iris throat for the 100 mm core? | 101.5 mm |

## Tests

| ID | Scope | Group | What is tested | Pass/fail criterion | Evidence required | Mode | Sev | Primary source | Status | Base |
|---|---|---|---|---|---|---|---|---|---|---|
| TH-01 | WD | TH | Thesis on page 1 | Page 1 carries Quinn's thesis claims: 30-6060 aluminum extrusion and printed parts; a collet holder and a family of collets for cores from 90 to 105 mm; the drill on a sled that holds and actuates the drill and its core-severing iris, on a linear motion system of three rails and three geared NEMA 17 motors on 1 m leadscrews; three NEMA 23 motors turning the drill through pinions on a 96-tooth bevel ring that is part of the drill flange; three NEMA 17 motors closing the iris through a second bevel ring and a compound planetary gearbox on the inner barrel | Page 1 text against the thesis claim list | M | B | report_test_plan.md, Thesis statement | n/a | R |
| TH-02 | WD | TH | Lead-first order | The opening paragraph states what the jig is and does before any background; no paragraph of program history precedes it | First two paragraphs quoted | M | B | gameplan.md:53 (LDR) | VERIFIED | R |
| TH-04 | WD | TH | Every section supports the thesis | Each section's first topic sentence maps to a claim or a subsystem Quinn's thesis names (Frame, Linear Motion System, Sled, Drill, Core Holder, Bill of Materials); each appendix opener maps to the drill and iris motors the thesis names | Section-to-claim table | M | I | tdd_method.md Prompt 2 | VERIFIED | R |
| TH-05 | WD | TH | Thesis is a contention | Quinn's thesis states what the design does, with numbers (90 to 105 mm, three rails, 1 m leadscrews, 96 teeth), in a form a cognizant reader could dispute; a topic with no claim fails | Thesis quoted with its claims marked | M | I | style.md "The thesis test" | VERIFIED | R |
| WD-C1 | WD | AU | Cold read | Fresh-context reader given only the PDF text scores at least 7 of 8 against the answer key; runs twice only, on the concatenated topic sentences (Step 14) and on the final PDF (Step 19) | Reader transcript, scored key, zero and known-bad control scores | M | B | gameplan.md:581 | VERIFIED | R |
| WD-C2 | WD | AU | Page 1 alone | Page 1 alone answers cold-read questions 3, 5 and 6 and names the subsystems Quinn's thesis names: collet holder and collets, sled, linear motion system, drill, iris, compound planetary gearbox | Page 1 text with answers marked | M | B | gameplan.md:582 (adapted, Q-R1); Step 14.9 R4 (Quinn's thesis is page 1) | VERIFIED | R |
| AU-01 | WD | AU | Executive reader served | Each section opens with what the part does in the cut test before any dimension; a reader who stops after the first paragraph of each section knows the design | Section openers listed | M | B | gameplan.md:1274 (Q-R1) | VERIFIED | R |
| AU-02 | WD | AU | Clipped engineer register | Zero conversational warmth, rhetorical questions, analogies that need decoding or second-person address; sentences declarative | Reader marks per section | M | I | gameplan.md:1274 (Q-R1); CLAUDE.md "Writing roles" | VERIFIED | R |
| AU-03 | WD | AU | Jargon anchored | Each mechanism term outside general engineering use (collet, collet holder, clamp sleeve, compound planetary gearbox, sun gear, spider, iris, back cap, V-groove race) is explained in plain words at first use | First-use list with explanation quoted | M | I | structure.md "What survives retelling" | VERIFIED | R |
| AU-04 | WD | AU | One-read sentences | Cold reader marks every sentence that needed a second read or told a cognizant reader nothing new; the last writing persona fixes each mark | Mark list with disposition | M | I | operational_guide.md A.4 step 4 | VERIFIED | R |
| WD-A1 | WD | CA | Abbreviations | Every P-ABBR token outside the allowed list is expanded at first use in each section; zero undefined tokens | Script output, controls | A | B | gameplan.md:583 | VERIFIED | R |
| WD-A2 | WD | CA | Figures | Each figure maps to a body claim, is a FreeCAD schematic with its macro named (no screen grabs), and carries a caption matching what it shows; every labelled value matches the design or a References entry | Figure table: figure, body claim, file, macro, caption | X | B | gameplan.md:584 (adapted); Progress Log "14 rulings" (no screen grabs, FreeCAD schematics) | VERIFIED | R |
| WD-A4 | WD | CA | One term per part | Each part uses one name throughout, from the term list below; synonym grep counts read zero | Grep counts per synonym | A | I | gameplan.md:585; QMOD assembly tree | QMOD-OBJ | R |
| CA-01 | WD | CA | Coverage matrix | Every section test is covered by an outline paragraph; every paragraph covers a test or is marked connective with a reason | report_outline_validation.md matrix, controls | A | B | gameplan.md:591-592 | VERIFIED | R |
| CA-02 | WD | CA | Whole-jig figure | One FreeCAD schematic shows the whole jig with the core holder, frame, linear motion system, sled and drill identifiable | Figure and caption | M | B | QMOD top-level groups; Progress Log "14 rulings" (FreeCAD schematics) | QMOD-OBJ | R |
| CA-03 | WD | CA | Data before inference | In each section the reader can tell data (dimensions, counts) from inference (ratios, load paths) and interpretation; a claim does not precede its number | Reader marks per section | M | I | reporting-copy.md "Data, Inference, and Interpretation" | VERIFIED | R |
| CA-04 | WD | CA | Sections resolve | Each section opens, develops and resolves; no section ends on a caveat or a forward pointer | Last sentence of each section quoted | M | I | structure.md "Internal structure" | VERIFIED | R |
| CS-01 | WD | CS | Echo-site audit | Every value stated in more than one place (collet range, iris throat, stroke, barrel sizes, gearbox tooth counts and the 16 to 1 reduction, 50 mm arm, drill current) matches the design value (own-design rows) or the References entry (external rows) at every location: text, captions, tables, figures | Echo table: value, design value or reference, locations, match; controls | X | B | operational_guide.md A.16 | VERIFIED | R |
| CS-02 | WD | CS | No stale values | P-STALE reads zero; a "10 N m" collet hold stated in the PB.7 support sentences (F-56, EB-04: the collet hold that sets the drill current, Step 21 plan) is dispositioned KEEP | Grep output, controls | X | B | params.yaml:12; gameplan.md:1246; params.yaml:1074 | VERIFIED | INV |
| CS-04 | WD | CS | QMOD governs divergences | Where the repo model and the QMOD differ (top-corner joints, collet holder, part names), the report follows the QMOD | Divergence list with report wording | M | B | gameplan.md:1276 (Q-R3) | VERIFIED | R |
| CS-05 | WD | CS | Motor counts consistent | Three NEMA 23 drill motors, three NEMA 17 iris motors and three NEMA 17 lift motors agree at every mention, Appendix A included (nine motors, six DM556 drivers) | Grep of NEMA mentions | A | B | release/topend/bom.md:48; release/bom.md:22 | VERIFIED | R |
| CS-06 | WD | CS | No contradictory claims | No two sentences assign different numbers, materials or counts to one part | Reader cross-check list | M | B | tdd_method.md Prompt 1 | n/a | R |
| CS-07 | WD | CS | Collet holder saddle material | If the collet holder saddle material is stated, it is PLA, the release value; CF-PC from the 2026-12-11 ruling does not appear | Sentence quoted | A | I | release/bom.md:32; research/sean/gameplan.md:85 | VERIFIED | INV |
| CS-08 | WD | CS | Thesis matches body | Every number in Quinn's thesis appears with the same value in the body section that develops it | Number table: page 1, body | A | B | tdd_method.md Prompt 1 | n/a | R |
| CS-09 | WD | CS | Retired names read zero | P-OLDNAME reads zero in the reader text of the outline, the DOCX and the PDF (PSRU, propeller speed, Christmas, xmas, stand as a part name) | Script output, controls | A | B | Comments C0, C4 (Quinn's DOCX 2026-12-20); Step 14.9 R2, R3 | n/a | R |
| CS-10 | WD | CS | No internal citations | P-INTCITE reads zero in topic sentences, captions, headings and outline comments, and in the DOCX and PDF text; own-design claims carry no source | Script output, controls | A | B | Step 14.9 R5 (Quinn 2026-12-20) | n/a | R |
| PQ-01 | WD | PQ | Banned phrases | P-BANNED reads zero | Grep output, controls | A | B | CLAUDE.md anti-verbosity directive | VERIFIED | INV |
| PQ-02 | WD | PQ | Negative parallelism | Every P-NEGPAR hit is dispositioned; a hit stays only when Y is a live option someone raised, named in the disposition | Hit list with disposition, controls | X | B | CLAUDE.md; signs_of_ai_writing.md 2 | VERIFIED | INV |
| PQ-03 | WD | PQ | Procedural statements | Zero statements of what was preserved, retained, avoided, ensured, verified or checked; P-PROC hits dispositioned | Hit list with disposition, controls | X | B | CLAUDE.md; signs_of_ai_writing.md 1.7 | VERIFIED | INV |
| PQ-04 | WD | PQ | Trick sentences | Reader marks zero sentences of the eight CLAUDE.md forms: headline epigram or withheld subject, slogan, invented contrast, imperative hook or maxim, dash reveal, report-card antithesis, closing epigram, rhythm-gimmick heading | Mark list, controls | M | B | CLAUDE.md "Writing roles and trick sentences" | VERIFIED | INV |
| PQ-05 | WD | PQ | Puffery vocabulary | P-PUFF reads zero | Grep output, controls | A | B | signs_of_ai_writing.md 3, 6.1 | VERIFIED | INV |
| PQ-06 | WD | PQ | Superficial -ing clauses | P-ING reads zero | Grep output, controls | A | B | signs_of_ai_writing.md 3.3 | VERIFIED | INV |
| PQ-07 | WD | PQ | Copula avoidance | P-COPULA reads zero | Grep output, controls | A | I | signs_of_ai_writing.md 6.2 | VERIFIED | INV |
| PQ-08 | WD | PQ | Dashes | P-DASH reads zero in the build source and in DOCX text | Grep output, controls | A | B | docx_style.md "Dashes"; operational_guide.md A.12.10 rule 12 | VERIFIED | INV |
| PQ-09 | WD | PQ | Performative epistemics | Zero sentences whose job is to assert the document's rigor, honesty or completeness | Reader marks | M | B | signs_of_ai_writing.md 1.1 to 1.4 | VERIFIED | INV |
| PQ-10 | WD | PQ | Restated conclusions and changelog leakage | Zero sentences that repeat a number just given; each P-HISTORY hit dispositioned, design history kept only where the reader needs the replaced part to follow the design | Hit list with disposition | X | I | signs_of_ai_writing.md 1.2, 1.6 | VERIFIED | INV |
| PQ-11 | WD | PQ | Plain-order report and disposition | A check_plain_order.py report exists for the final build source; the last writing persona fixed every FLAG row or wrote a kept-with-reason note agreed by the other writing persona; COLON, SEMI, PUNCT and PERSON rows are fixed; a FLAG count above zero passes | Report file under research/quinn/cr_scratch/, disposition notes, controls exit 0 | X | B | tdd_method.md Prompt 1 REQUIRED; operational_guide.md A.4 step 4; scripts/check_plain_order.py | VERIFIED | R |
| PQ-12 | WD | PQ | Outline openers | `check_outline_openers.py` on the `lockspans.py --strip` copies of `report_outline.md` and the build source, with `--identical`, reports zero DIFFERS, EXTRA, MISSING, NOTSAME and PUNCT rows | Script output, controls exit 0 | A | B | operational_guide.md A.12.11 rule 6; scripts/check_outline_openers.py | VERIFIED | R |
| PQ-13 | WD | PQ | Locked spans | `lockspans.py` exits 0 on `report_outline.md` and on each report text (reporting copy, Writer and Editor drafts, build source); the outline's locked text equals Quinn's DOCX paragraph text at f9b7200 (the 15.1 rebuild verify pass: 0 mismatches of 51 spans); each report text's spans are byte-identical to the outline's | Script output per file, rebuild verify line, openers `--identical` on the `--strip` copies, controls | A | B | scripts/lockspans.py; operational_guide.md A.12.3 | VERIFIED | INV |
| PQ-14 | WD | PQ | Markdown and placeholder leakage | DOCX and PDF text hold zero "**", "##", "[cite", "TBD", "xx-xx", "[Describe", HTML comments or paragraph tags | Text extraction grep | A | B | signs_of_ai_writing.md 9.2 to 9.4 | VERIFIED | INV |
| PQ-15 | WD | PQ | Topic sentences carry one claim | Every topic sentence carries one claim and no colon or semicolon outside an APA citation | Outline-opener PUNCT rows, reader marks | X | I | reporting-copy.md "Build each paragraph" | VERIFIED | R |
| SR-01 | WD | SR | No hedging enumerations | Zero P-HEDGE hits; zero headings or blocks titled limitations, assumptions, stated assumptions, not verified, open items, exclusions, future work or scope | Grep output, heading list, controls | A | B | gameplan.md:1281 (Q-R8); gameplan.md:60 | VERIFIED | INV |
| SR-02 | WD | SR | Soft qualifiers | Every P-SOFT hit dispositioned; a hit stays only for a stated capability or a quoted requirement, never on a design fact | Hit list with disposition, controls | X | B | gameplan.md:1281 (Q-R8); CLAUDE.md | VERIFIED | INV |
| SR-03 | WD | SR | Nothing on the cores themselves | Zero P-CORE hits; zero sentences on core count, length, mass, density, tolerance, material, supply or Mines data; core diameters appear only as the collet range, the 100 mm core at the iris throat and the core hold in Appendix B | Grep output, reader sentence list, controls | X | B | gameplan.md:1281 (Q-R8 c) | VERIFIED | INV |
| SR-04 | WD | SR | No gearbox investigation | Zero P-GEARBOX hits; no mention of any review, study or investigation of the compound planetary gearbox or its planet retention | Grep output, controls | A | B | gameplan.md:1278 (Q-R5) | VERIFIED | INV |
| SR-05 | WD | SR | No wing nut torque figure | Zero P-TORQUE hits carrying a number on the wing nut; the wing nut is described by its threaded compressive clamp; Appendix B torque hits (holder reaction torque, drill pull-out against the collet hold) are dispositioned KEEP as the energy measurement | Grep output, controls | X | B | gameplan.md:1281 (Q-R8 a) | VERIFIED | INV |
| SR-06 | WD | SR | No test data claims | Zero P-TEST hits that claim a physical test, software check, clash result, safety factor or pass count | Grep output with disposition, controls | X | B | gameplan.md:1277 (Q-R4) | VERIFIED | INV |
| SR-07 | WD | SR | No email address | Zero P-EMAIL hits in the build source, DOCX text, DOCX core and app properties, PDF text and PDF metadata | Script output on all five, controls | A | B | gameplan.md:1280 (Q-R7) | VERIFIED | INV |
| SR-08 | WD | SR | No private data | Zero P-PRIVATE hits (local paths, user names in paths, phone numbers) in the five targets of SR-07 | Script output, controls | A | B | gameplan.md:1280 (Q-R7) | VERIFIED | INV |
| SR-09 | WD | SR | No process or modelling-convention talk | Zero P-PROCESS hits; the report does not discuss agents, the method, the gameplan, CAD tools, omitted bolts or patterned copies | Grep output, controls | A | B | gameplan.md:1276 (Q-R3); gameplan.md:1274 | VERIFIED | INV |
| SR-10 | WD | SR | No internal key names | Zero P-KEY hits in body text and captions; file names in the reference list are exempt | Grep output, controls | A | B | gameplan.md:1278 (te_spider_in named in the ruling; the report says input spider) | VERIFIED | INV |
| SR-11 | WD | SR | Length is never a test | No test in this plan sets a word, page or section length limit; the tally script reports zero length criteria | tally_report_tests.py suite checks | A | B | gameplan.md:1282 (Q-R9); tdd_method.md Prompt 1 | VERIFIED | INV |
| FB-01 | WD | FB | Outputs exist | `CoreCutterTestJig_Report.docx` and `CoreCutterTestJig_Report.pdf` exist at the repo root and the PDF is exported from the DOCX | File listing, export log | A | B | gameplan.md:605 (Step 19 outputs); gameplan.md:1282 | VERIFIED | R |
| FB-02 | WD | FB | Page setup | US Letter 12240 x 15840 twips, all margins 1440 | python-docx section read | A | B | docx_style.md "Page Setup" | VERIFIED | R |
| FB-03 | WD | FB | Body text | Body paragraphs Times New Roman 12 pt, spacing before 0, after 80 twips, line 259 | python-docx paragraph read | A | B | docx_style.md "Body Text" | VERIFIED | R |
| FB-04 | WD | FB | Body tab indent | Every body paragraph begins with a literal tab; no heading, caption, table cell or byline does; no paragraph carries a firstLine indent | python-docx run read | A | B | docx_style.md "Paragraph indent" | VERIFIED | R |
| FB-05 | WD | FB | Title | Title 14 pt bold Times New Roman, used once | python-docx read | A | I | docx_style.md "Heading Hierarchy" | VERIFIED | R |
| FB-06 | WD | FB | Level 1 headings | 12 pt bold, underline, small caps | python-docx read | A | I | docx_style.md "Heading Hierarchy" | VERIFIED | R |
| FB-07 | WD | FB | Levels 2 to 4 | L2 12 pt bold title case; L3 12 pt underline; L4 12 pt italic; no level below 4; numbered headings end in a period | python-docx read | A | I | docx_style.md "Heading Hierarchy" | VERIFIED | R |
| FB-08 | WD | FB | Bold only in headings | Zero bold runs in body paragraphs and list items; table header rows exempt | python-docx run read | A | B | docx_style.md "Bold Text" | VERIFIED | R |
| FB-09 | WD | FB | Italic sparing | Each italic run is a title of a work or a single stressed word, listed with its reason | Italic run list | X | I | docx_style.md "Italic Text" | VERIFIED | R |
| FB-10 | WD | FB | Tables | Cell shading clear (no solid fill), column widths equal cell widths, header row bold | python-docx table read | A | I | docx_style.md "Our Style" | VERIFIED | R |
| FB-11 | WD | FB | APA in-text citations | Every citation matches P-CITE (group authors and n.d. included); every citation has a References entry and every entry is cited; when a sentence's clauses all rest on one source, the sentence cites it once | Script cross-list, controls | A | B | docx_style.md "Citations" | VERIFIED | R |
| FB-12 | WD | FB | Reference list | APA 7 entries, alphabetical by first author, hanging indent 0.5 in, double spaced | python-docx read, reader check of entry form | X | I | docx_style.md "Reference Page" | VERIFIED | R |
| FB-13 | WD | FB | Byline | The byline reads exactly "Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary" with no contact data | Byline text | A | B | gameplan.md:1279 (Q-R6); Quinn 2026-12-18 (Keppler) | VERIFIED | R |
| FB-14 | WD | FB | PDF integrity | PDF text extracts, Times New Roman is embedded, page count equals the DOCX page count in Word | pypdf or pdffonts output | A | I | docx_style.md | VERIFIED | R |
| CW-01 | WD | CW | Citation watch controls | citation_watch.py --controls exits 0: the zero control reads 0 flags and the known-bad control fires both flag types | Script output | A | I | Step 14.9 R5b (Quinn 2026-12-20) | n/a | R |
| CW-02 | WD | CW | Citation watch recorded | Each step that writes prose runs citation_watch.py on its output and records citations per sentence and per paragraph and every flag in its step record; the watch records and does not gate | Step record lines | M | I | Step 14.9 R5b | n/a | R |
| CW-03 | WD | CW | Root cause on firing | Each firing of the watch has a Manager root-cause entry naming the persona, the brief line and the check that drove it | Manager close entry | M | I | Step 14.9 R5b | n/a | R |
| STE-01 | WD | STE | STE dictionary words | `python -X utf8 scripts/check_ste.py FILE --project ste_project.json` on the reader-facing report text reads FLAG 0 for NOTAPPROVED, UNLISTED and POS outside locked spans; each word not in the dictionary that the text keeps carries a Manager-concurred row in the step's squawk file and an entry in `ste_project.json` | Report file per run, header "Project words: N", squawk file, controls | A | B | tdd_method.md STE test-group bullet; ste.md; step15_manager_open.md R4 | n/a | R |
| STE-02 | WD | STE | STE sentence and paragraph length | The same run reads FLAG 0 for LENGTH (over 25 words; over 20 in a numbered list item) and PARAGRAPH (over 6 sentences) outside locked spans | Report file, controls | A | B | tdd_method.md STE test-group bullet; ste.md | n/a | R |
| STE-03 | WD | STE | STE noun clusters | The same run reads FLAG 0 for CLUSTER (4 or more words in a row with no article, preposition, conjunction, pronoun, verb form or punctuation) outside locked spans | Report file, controls | A | B | tdd_method.md STE test-group bullet; ste.md | n/a | R |
| STE-04 | WD | STE | STE semicolons, contractions, -ing forms | The same run reads FLAG 0 for SEMICOLON, CONTRACTION and ING outside locked spans | Report file, controls | A | B | tdd_method.md STE test-group bullet; ste.md | n/a | R |
| FR-01 | SEC:FR | SEC | Frame architecture | States the base, three columns and three top bars forming the top triangle, from the QMOD FRAME group; lengths, if stated, match the design to the precision stated | Paragraph quoted against QMOD FRAME children | M | B | QMOD FRAME (column_a to c, top_bar_a to c, t_stem, t_joint_0 and 1, foot_saddle_a to c, foot_saddle_top_a to c, Carlos) | QMOD-OBJ | R |
| FR-02 | SEC:FR | SEC | Frame material and joints | States that the frame is 30-6060 extrusion with 3D-printed brackets at the joints; any joint named matches the QMOD FRAME group (foot saddles at the column feet and inverted as column-top caps, two T-joints at the base, a Carlos's elbow at each top-triangle corner); columns, if described, carry no drilled holes. Joint detail is if-stated: Quinn cut P3.2 and P3.4 in his 16:51 master, 2026-12-20 | Sentence quoted | M | B | gameplan.md:542, 547, 1276; params.yaml:1066; QMOD FRAME (foot_saddle_a to c, foot_saddle_top_a to c, t_joint_0 and 1, Carlos) | VERIFIED | R |
| FR-03 | SEC:FR | SEC | Service access | States that the top triangle comes off for service of the sled and drill; if a reason is given, the sled base is wider than the top-triangle opening and the top end and drill lift out through the top triangle | Sentence quoted | M | I | gameplan.md:547 | VERIFIED | R |
| LM-01 | SEC:LM | SEC | Guidance | States the linear rails on the three columns, one rail line per column, with the sled on their bearing blocks; rail model and face, if stated, HGR15 on the inboard face | Paragraph quoted | M | B | params.yaml:1067; QMOD LINEAR MOTION SYSTEM rail_up_a to c | VERIFIED | R |
| LM-02 | SEC:LM | SEC | Drive | States one leadscrew per column, powered by the geared NEMA 17 lift motors, with its lead nut in the sled base; screw form and suspension, if stated, Tr10x8 hung from a top guide with the motor below | Paragraph quoted | M | B | params.yaml:1080, 1088; QMOD jackscrew_a to c, top_guide_a to c, liftmotor_a to c | VERIFIED | R |
| ST-01 | SEC:CH | SEC | Load path of the core | States that the core weight bears on the collet and the core holder, and the collet holder is open at the bottom and sits in its saddle on the base | Sentence quoted | M | B | research/sean/gameplan.md:73, 85 (ruling 21 replaces the bolted stand) | VERIFIED | R |
| ST-02 | SEC:CH | SEC | Clamp action | States the sequence: collet in the collet holder, clamp sleeve over it, threaded wing nut drives the clamp sleeve down the 10 degree cone and compresses the collet on the core | Paragraph quoted | M | B | params.yaml:129; gameplan.md:1281; QMOD core holder group (holder, washer, wingnut) | VERIFIED | R |
| ST-03 | SEC:CH | SEC | Collet capability | States the collet family's range and step as the core holder's capability to hold a range of core sizes | Sentence quoted | M | B | params.yaml:21; gameplan.md:1281 (Q-R8 c) | VERIFIED | R |
| ST-04 | SEC:CH | SEC | Collet holder removal | States that the collet holder sits in a printed saddle on the base and comes off without tools | Sentence quoted | M | I | research/sean/gameplan.md:85; QMOD stand_saddle_plus, stand_saddle_minus | VERIFIED | R |
| DL-01 | SEC:DL | SEC | Sled composition | States what moves: the sled base, the brackets on the rail bearing blocks, the six PVC pipes and the drill mounting ring at the top of the sled, as the QMOD SLED group holds them; the sled base carries the brackets, the lead nuts and the stabilizer collar provision, and the PVC pipes connect it to the drill mounting ring | Paragraph quoted against QMOD SLED children | M | B | QMOD SLED (drill_ring, cage_block, cage_bracket, link_pipe, link_socket, vwheel, unnamed sled base plate SOLID001); params.yaml:1098, 1101, 1109; release/bom.md:30 | QMOD-OBJ | R |
| DL-02 | SEC:DL | SEC | Drill hung by its ring gear | States that the drill hangs from the sled by its flange bevel ring on the pinion stub shafts; some support from the stabilizer collar, if stated, passes (Quinn's text, P4.3, DOCX f9b7200); no other drill support is described | Sentence quoted | M | B | gameplan.md:1222, 1247 | VERIFIED | R |
| DL-03 | SEC:DL | SEC | Runout limit | States the sled base provision for the stabilizer collar that limits drill runout during core capture; the mechanism, if stated, is the V-wheels on the sled base bearing on the collar on the outer barrel | Sentence quoted | M | I | gameplan.md:541 | VERIFIED | R |
| TE-01 | SEC:DR | SEC | Top-end stack | States the stack from the tip: outer barrel, the compound planetary gearbox contained within the back cap, flange bolted to the back cap's aft face with the drill bevel ring integral and teeth down | Paragraph quoted | M | B | gameplan.md:1240 | VERIFIED | R |
| TE-02 | SEC:DR | SEC | Drill drive | States three NEMA 23 pinions at 120 degrees meshing from below | Sentence quoted | M | B | gameplan.md:1214, 1240 | VERIFIED | R |
| TE-03 | SEC:DR | SEC | Iris bevel and race | States the up-facing iris bevel ring turning about the flange on a V-groove ball race between the two bevels | Sentence quoted | M | B | gameplan.md:1223; params.yaml:750-751 | VERIFIED | R |
| PS-01 | SEC:DR | SEC | Gearbox role and ratio | States that the compound planetary gearbox is two helical planetary stages in the back cap, that both ring gears turn with the outer barrel and back cap, and that its gear reduction ratio is 16 (in) to 1 (out) (comment C1) | Sentence quoted | M | B | gameplan.md:1231-1235, 1241 | VERIFIED | R |
| PS-02 | SEC:DR | SEC | Input-stage build | States that the input spider pins print as one piece with the input spider and M6 screws hold the planet attachments | Sentence quoted | M | B | gameplan.md:1278 (Q-R5) | VERIFIED | R |
| PS-03 | SEC:DR | SEC | Gearbox parts | States the sun shaft, five input planets, three output planets, input and output spiders and PTFE thrust washers, against the QMOD gearbox group | Part list against QMOD | M | I | QMOD gearbox group | QMOD-OBJ | R |
| IR-01 | SEC:DR | SEC | Differential actuation | States that the iris sits at the tip ends of the outer and inner barrels and their relative rotation opens and closes it | Sentence quoted | M | B | gameplan.md:1241 | VERIFIED | R |
| IR-02 | SEC:DR | SEC | Idle and actuate | States idle (NEMA 17s synchronous with the drill, the assembly turns as one) and actuate (NEMA 17s slow, the sun turns against the cap, the output spider turns the inner barrel) | Paragraph quoted | M | B | gameplan.md:1241 | VERIFIED | R |
| IR-03 | SEC:DR | SEC | Drive path | States the path: NEMA 17 motors, pinions, iris bevel, iris flange, steel rod, gearbox input sun | Sentence quoted | M | B | gameplan.md:1224; QMOD IRIS BEVEL GEAR (te_iris_flange), gearbox group (te_rod, te_sun_shaft) | VERIFIED | R |
| DB-01 | SEC:DR | SEC | Barrel pair | States outer and inner aluminium barrels with a PTFE sleeve in the gap, the inner barrel fixed to the output spider and the outer barrel to the back cap | Paragraph quoted | M | B | gameplan.md:1241-1242; QMOD OUTER BARREL, INNER BARREL, TEFLON BARREL SLEEVE | VERIFIED | R |
| DB-02 | SEC:DR | SEC | Barrel joints | States the radial M6 screw joints at the back cap and the output spider | Sentence quoted | M | I | release/topend/bom.md:57, 59 | VERIFIED | R |
| AN-03 | SEC:DR | SEC | Gear reduction derived | The gearbox paragraphs give the stage tooth counts and the reduction (1 + 100/60)(1 + 100/20) = 16 (in) to 1 (out); the drill bevel ratio 96/16 = 6 part is retired (Quinn cut section 10, 2026-12-20) | Derivation lines | A | I | Comments C1, C2 (Quinn's DOCX 2026-12-20); Step 14.9 R2 | VERIFIED | R |
| AN-04 | WD | SEC | No stress math on prints | Zero stress, safety-factor or deflection numbers for printed parts anywhere in the report | Grep of MPa, SF, stress, deflection | A | I | gameplan.md:547 ("no stress math on prints") | VERIFIED | INV |
| FAB-01 | SEC:FAB | SEC | Bill of materials summary | Summarizes parts by class (extrusion, plate, rails and blocks, leadscrews, motors, tubes, PVC, printed) in Table 1 with design counts that match the release tables; no fastener purchase list; no sentence calls out Table 1 (Quinn's direction 2026-12-21) | Table 1 against the release tables | X | B | release/bom.md:13-41; release/topend/bom.md:11-64 | VERIFIED | R |
| FAB-02 | SEC:FAB | SEC | Materials | States PLA default, CF-PC for gears and shaft supports, PTFE washers cut from sheet, aluminum plate for the drill mounting ring, marine-grade plywood for the sled base | Sentence quoted | M | I | gameplan.md:547; release/bom.md:17, 30; Quinn 2026-12-18 | VERIFIED | R |
| FAB-03 | SEC:FAB | SEC | Printer envelope | If the print envelope is stated, it is the Prusa XL 360 mm cube, cited to its References entry (F-45) | Sentence quoted | M | I | gameplan.md:88 (Step 12.4 row) | VERIFIED | INV |
| EA-01 | SEC:APXA | SEC | Controller | States nine stepper motors on one RAMPS 1.4 board on an Arduino Mega | Sentence quoted | M | B | release/electrical.md | n/a | R |
| EA-02 | SEC:APXA | SEC | Driver groups | States six DM556 drivers for the drill and iris motors, three per group, each group on one shared step, direction and enable line | Sentences quoted | M | B | release/electrical.md | n/a | R |
| EA-03 | SEC:APXA | SEC | Signal drive | States the ULN2803A common-anode drive of the 18 opto inputs and the series resistor per input | Sentences quoted | M | I | release/electrical.md | n/a | R |
| EA-04 | SEC:APXA | SEC | Power feeds | States the 36 V motor supply path (shunt, distribution block, fuse per driver) and the 12 V logic supply | Sentences quoted | M | B | release/electrical.md | n/a | R |
| EA-05 | SEC:APXA | SEC | Homing and ground | States per-column homing of the lift motors and the single star-point ground | Sentences quoted | M | I | release/electrical.md | n/a | R |
| EA-06 | SEC:APXA | SEC | Figure A1 and Table A1 | Figure A1 is the FreeCAD wiring schematic and carries every designator the text names (U1, S1, DB1, PSU1); Table A1 lists the electrical parts with counts that match the release bill of materials; both are called out in Appendix A | Figure and table against the text | X | I | release/electrical.md; release/bom.md | n/a | R |
| EB-01 | SEC:APXB | SEC | Primary route | States the beam load cell on the 50 mm arm under the core holder as the primary measurement, its zero reading in an air close and its dead-weight calibration | Sentences quoted | M | B | release/instrumentation_plan.md | n/a | R |
| EB-02 | SEC:APXB | SEC | Logging | States the HX711 reading the load cell into the Raspberry Pi logger | Sentence quoted | M | I | release/instrumentation_plan.md | n/a | R |
| EB-03 | SEC:APXB | SEC | Cross-check | States the INA228 trunk-energy cross-check and the air-close bracket that gives the electrical cut energy | Sentences quoted | M | B | release/instrumentation_plan.md | n/a | R |
| EB-04 | SEC:APXB | SEC | Drill current | States the drill pull-out torque at the lowest DM556 current step against the collet hold | Sentence quoted | M | I | release/instrumentation_plan.md | n/a | R |
| EB-05 | SEC:APXB | SEC | Kerf and close time | States the spherical-shell kerf and the minimum close time with its depth-of-cut basis | Sentences quoted | M | B | release/instrumentation_plan.md | n/a | R |
| EB-06 | SEC:APXB | SEC | Specific energy | States specific energy as cut energy over the cut volume | Sentence quoted | M | B | release/instrumentation_plan.md | n/a | R |
| EB-07 | SEC:APXB | SEC | Table B1 and Figure B1 | Table B1 compares the two routes by signal, baseline, calibration and hardware; Figure B1 is a FreeCAD section through the iris leaves showing the kerf; both are called out in Appendix B | Table and figure against the text | X | I | release/instrumentation_plan.md | n/a | R |
| F-01 | SEC:CH | FACT | Collet family | Required: seven collets, 90.0 to 105.0 mm in 2.5 mm steps | Sentence against the design | A | B |  |  | R |
| F-02 | SEC:CH | FACT | Collet length | If stated: 112 mm | Sentence against the design | A | I |  |  | INV |
| F-03 | SEC:CH | FACT | Collet cone | Required: 10 degree half-angle taper | Sentence against the design | A | B |  |  | R |
| F-05 | SEC:CH | FACT | Collet slits | If stated: 12 slits | Sentence against the design | A | I |  |  | INV |
| F-06 | SEC:CH | FACT | Wing nut thread | If stated: single-start, right-hand, 8 mm pitch, 45 degree flanks | Sentence against the design | A | I |  |  | INV |
| F-07 | SEC:CH | FACT | Wing nut size | If stated: two wings, 230 mm span | Sentence against the design | A | I |  |  | INV |
| F-08 | SEC:CH | FACT | Wing nut function | Required: the wing nut must transfer enough compressive load to the collet for core retention, so the design is threaded | Sentence against the design | M | B |  |  | R |
| F-09 | SEC:CH | FACT | Collet holder carries the core | Required: core weight bears on the collet and the core holder; the collet holder is open at the bottom and sits in its saddle on the base | Sentence against the design | M | B |  |  | R |
| F-10 | SEC:CH | FACT | Collet holder saddle | If stated: two printed saddle halves on the base take the collet holder without tools or loose fasteners | Sentence against the design | M | I |  |  | INV |
| F-11 | SEC:DR | FACT | Iris throat | Required: 101.5 mm for the 100 mm core | Sentence against the design | A | B |  |  | R |
| F-12 | SEC:FR | FACT | Columns | Required: three 30-6060 columns, 1540 mm (1.5 m to the two figures Quinn states); whole and undrilled, if stated | Sentence against the design | A | B |  |  | R |
| F-13 | SEC:FR | FACT | Top bars | If stated: three 30-6060 bars, 980 mm whole (1 m to the one figure Quinn states) | Sentence against the design | A | I |  |  | INV |
| F-14 | SEC:FR | FACT | Carlos's elbow | If stated: three Carlos's elbows, one at each top-triangle corner (Required until Quinn cut P3.4 in his 16:51 master, 2026-12-20) | Sentence against the design | M | I |  |  | INV |
| F-15 | SEC:FR | FACT | Foot saddles | If stated: printed foot saddles at the three column feet and three inverted as column-top caps | Sentence against the design | A | I |  |  | INV |
| F-16 | SEC:FR | FACT | Base mounting | If stated: free-standing on a 3/4 in plywood sheet, 3 ft x 3 ft, no floor anchors | Sentence against the design | A | I |  |  | INV |
| F-17 | SEC:LM | FACT | Rails | Required: one linear rail line on each of the three columns; if stated: HIWIN HGR15, a 200 mm lower piece and a 1200 mm upper piece | Sentence against the design | A | B |  |  | R |
| F-18 | SEC:LM | FACT | Rail blocks | If stated: two HGH15CA blocks per column, six in all | Sentence against the design | A | I |  |  | INV |
| F-19 | SEC:LM | FACT | Leadscrews | Required: three leadscrews, one per column, 1000 mm (thesis: 1-meter-long leadscrews; body: 1 m); if stated: ReliaBot RZ028 Tr10x8 leadscrews (10 mm major, 8 mm lead, four starts), stainless, with brass flange nuts | Sentence against the design | A | B |  |  | R |
| F-20 | SEC:LM | FACT | Lift motors | Required: three NEMA 17 motors (StepperOnline 17HS19-2004S1) on steel L-brackets | Sentence against the design | A | B |  |  | R |
| F-21 | SEC:LM | FACT | Screw suspension | If stated: each screw hangs from its top guide on a 6000-2RS bearing with a 20 mm set collar | Sentence against the design | A | I |  |  | INV |
| F-22 | SEC:LM | FACT | Power-off behaviour | If stated: the 100-to-1 geared NEMA 17 lift motors hold the sled with the power off | Sentence against the design | M | I |  |  | INV |
| F-23 | SEC:DL | FACT | Capture stroke | Required: 500 mm | Sentence against the design | A | B |  |  | R |
| F-24 | SEC:DL | FACT | Drill mounting ring | If stated: aluminum plate, 6061-T6, 12 mm, trefoil, at the top of the sled; mass, if stated, 2.39 kg from the QMOD body (2.386 kg at 2.70 g/cm3) | Sentence against the design | A | I |  |  | INV |
| F-25 | SEC:DL | FACT | Sled base | If stated: the sled base is the lower plate of the sled, structural marine-grade plywood, 20 mm, envelope 598.7 x 587.1 mm; it carries the six rail-block brackets, the three lead nuts and the V-wheels for the stabilizer collar; no mass is stated | Sentence against the design | M | I |  |  | INV |
| F-26 | SEC:DL | FACT | Stabilizer collar and V-wheels | If stated: three Delrin V-wheels with eccentric adjustment on the sled base bear on the stabilizer collar, a V-ridge collar on the outer barrel | Sentence against the design | A | I |  |  | INV |
| F-27 | SEC:DL | FACT | PVC pipes | If stated: six 3/4 in Schedule 40 PVC pipes, 722.0 mm, in printed sockets, two at each of three azimuths, connecting the sled base to the drill mounting ring | Sentence against the design | A | I |  |  | INV |
| F-28 | SEC:DR | FACT | Drill bevel | Required: 96-tooth bevel ring integral with the drill flange, teeth down, module 3.5, three 16-tooth pinions, ratio 6 | Sentence against the design | A | B |  |  | R |
| F-29 | SEC:DR | FACT | Bevel OD | If stated: 336.5 mm (QMOD body OD 336.54 on both bevels; params value 336.64), inside the 340 mm limit | Sentence against the design | A | I |  |  | INV |
| F-30 | SEC:DR | FACT | Top-end motors | Required: three NEMA 23 drill motors and three NEMA 17 iris motors | Sentence against the design | A | B |  |  | R |
| F-31 | SEC:DR | FACT | Ball race | If stated: 96-tooth iris bevel, teeth up; 74 steel balls of 12.7 mm on a 302 mm pitch circle in 90 degree V grooves | Sentence against the design | A | I |  |  | INV |
| F-32 | SEC:DR | FACT | Pinion stub shafts | If stated: 12 mm drill pinion stub shafts in bronze bushings carry the drill weight | Sentence against the design | A | I |  |  | INV |
| F-33 | SEC:DR | FACT | Back cap | If stated: 236 mm OD, 128.5 mm cup length containing the compound planetary gearbox; one-piece part 222.0 mm overall with the barrel skirt | Sentence against the design | A | I |  |  | INV |
| F-34 | SEC:DR | FACT | Gearbox input stage | Required: sun 60 teeth, five planets of 20, ring 100 | Sentence against the design | A | B |  |  | R |
| F-35 | SEC:DR | FACT | Gearbox output stage | Required: sun 20 teeth, three planets of 40, ring 100 | Sentence against the design | A | B |  |  | R |
| F-36 | SEC:DR | FACT | Gear reduction ratio | Required: gear reduction ratio 16 (in) to 1 (out) = (1 + 100/60)(1 + 100/20) = (8/3)(6); stage ratios, if stated, 2.667 and 6 | Sentence against the design | A | I |  |  | R |
| F-37 | SEC:DR | FACT | Gear form | If stated: helical, transverse module 2, 21.5 degree helix | Sentence against the design | A | I |  |  | INV |
| F-38 | SEC:DR | FACT | Input-stage changes | Required: input spider pins print as one piece with the input spider; planet attachments use M6 screws | Sentence against the design | M | B |  |  | R |
| F-39 | SEC:DR | FACT | Gearbox and bevel materials | If stated: bevels and gears CF-PC; PTFE thrust washers cut from sheet | Sentence against the design | A | I |  |  | INV |
| F-40 | SEC:DR | FACT | Iris mechanism | Required: barrel differential rotation actuates the iris; the inner barrel is fixed to the output spider; the NEMA 17s drive the input sun through the iris bevel and rod | Sentence against the design | M | B |  |  | R |
| F-41 | SEC:DR | FACT | Rod-to-sun joint | If stated: axially free hex slip joint | Sentence against the design | A | I |  |  | INV |
| F-42 | SEC:DR | FACT | Barrel sizes | Required: outer 6.00 in OD x 1/8 in wall (152.40 / 146.05 mm); inner 5.5 in OD, same wall (139.70 / 133.35 mm); PTFE sleeve in the gap | Sentence against the design | A | B |  |  | R |
| F-43 | SEC:DR | FACT | Inner barrel length | If stated: 732.41 mm | Sentence against the design | A | I |  |  | INV |
| F-45 | SEC:FAB | FACT | Printer envelope | If stated: the Prusa XL build volume is a 360 mm cube; the sentence cites (Prusa Research, n.d.) | Sentence, citation and reference entry | A | I | References: Prusa Research (n.d.), build volume 360 x 360 x 360 mm | READ 2026-12-20 (Engineer, product page) | R |
| F-46 | SEC:APXA | FACT | Controller | Required: nine stepper motors on one RAMPS 1.4 board on an Arduino Mega | Sentence against the design | A | B |  |  | R |
| F-47 | SEC:APXA | FACT | Drivers | Required: six DM556 drivers, three for the NEMA 23 drill motors and three for the NEMA 17 iris motors; each group of three shares one step, direction and enable line | Sentence against the design | A | B |  |  | R |
| F-48 | SEC:APXA | FACT | Signal drive | If stated: one ULN2803A, common-anode, 18 DM556 opto inputs | Sentence against the design | A | I |  |  | R |
| F-49 | SEC:APXA | FACT | Opto input resistor | If stated: 680 ohm series resistor per input from +12 V, 9.0 mA; the series resistor for 12 V signals cites (Leadshine, 2009) | Sentence, citation and reference entry | A | I | References: Leadshine (2009), p. 4 | VERIFIED (Step 21.4 Fact-Checker) | R |
| F-50 | SEC:APXA | FACT | Motor supply | Required: Mean Well LRS-350-36 at 36 V through shunt S1, distribution block DB1 and one fuse per driver | Sentence against the design | A | B |  |  | R |
| F-51 | SEC:APXA | FACT | Logic supply | If stated: 12 V 30 A supply from the old Creality printer feeds the RAMPS board and the three lift stepstick drivers | Sentence against the design | A | I |  |  | R |
| F-52 | SEC:APXA | FACT | Lift homing | If stated: each 100-to-1 geared lift motor homes to its own column endstop | Sentence against the design | A | I |  |  | R |
| F-53 | SEC:APXB | FACT | Load cell arm | Required: beam load cell on a 50 mm arm under the core holder; dead weights on the arm calibrate it | Sentence against the design | A | B |  |  | R |
| F-54 | SEC:APXB | FACT | HX711 rate | If stated: HX711 at 80 samples/s (RATE high); the sentence cites (Avia Semiconductor, n.d.) | Sentence, citation and reference entry | A | I | References: Avia Semiconductor (n.d.), pin 15, p. 2 | VERIFIED (Step 21.4 Fact-Checker) | R |
| F-55 | SEC:APXB | FACT | Trunk energy cross-check | Required: INA228 on a 10 mOhm high-side shunt ahead of the six fuses measures 36 V trunk energy; the energy accumulation cites (Texas Instruments, 2022) | Sentence, citation and reference entry | A | B | References: Texas Instruments (2022), SLYS021A p. 13 (energy accumulation), Tables 7-13 and 7-14 | VERIFIED (Step 21.4 Fact-Checker) | R |
| F-56 | SEC:APXB | FACT | Drill current against the hold | Required: lowest DM556 current step 2.1 A peak (cites Leadshine, 2009); pull-out 10.1 N m against the 10 N m collet hold (own design) | Sentence, citation and reference entry | A | B | References: Leadshine (2009), p. 10 (current table) | VERIFIED (Step 21.4 Fact-Checker) | R |
| F-57 | SEC:APXB | FACT | Kerf | Required: spherical shell 29,500 mm3 between leaf faces at radii 67.58 and 70.75 mm | Sentence against the design | A | B |  |  | R |
| F-58 | SEC:APXB | FACT | Close time and depth of cut | Required: close time at least 94 s for a depth of cut at most 0.3 mm per leaf pass (own design) | Sentence | A | B |  |  | R |
| F-59 | SEC:APXB | FACT | Specific energy definition | Required: specific energy is cut energy over kerf volume (own definition) | Sentence | A | B |  |  | R |

## Retired tests (Step 14.9)

Retired with Quinn's cuts of 2026-12-20. They are not counted in the tally.

- TH-03 (WD, Opening breadth equals resolution breadth): Quinn cut section 12, 2026-12-20. Opening-to-resolution breadth has no resolution to compare against.
- SUM-01 (SEC:SUM, What the jig does): Quinn cut section 1, 2026-12-20. Quinn's thesis (P1.1) replaced the summary; TH-02 holds lead-first order on it.
- SUM-02 (SEC:SUM, Whole-jig breadth): Quinn cut section 1, 2026-12-20. Page-1 subsystem list moves to WD-C2, checked against the subsystems Quinn's thesis names.
- SUM-03 (SEC:SUM, Build basis): Quinn cut section 1, 2026-12-20. The thesis states extrusion and printed parts; FAB-02 holds the materials; on-hand hardware has no sentence left.
- AN-01 (SEC:AN, Requirements): Quinn cut section 10, 2026-12-20. Table 1 (requirements) cut; each requirement value keeps its own FACT row (F-01, F-11, F-23, F-29).
- AN-02 (SEC:AN, Clamp free-body diagram): Quinn cut section 10, 2026-12-20. Figure 2 (clamp free-body diagram) cut.
- F-04 (SEC:AN, Cone self-lock): Quinn cut section 10, 2026-12-20. No paragraph states the cone self-lock.
- RES-01 (SEC:RES, Resolution returns to the opening): Quinn cut section 12, 2026-12-20.
- RES-02 (SEC:RES, Ends on the design): Quinn cut section 12, 2026-12-20. CA-04 still bars a closing epigram or caveat at every section end.
- RES-03 (SEC:RES, Synthesis): Quinn cut section 12, 2026-12-20. The cut cycle reads across P3.1, P5.12 and P6.3.
- LM-03 (SEC:LM, Synchrony): Quinn cut P4.5 in his 16:51 master, 2026-12-20. No paragraph states that the lift motors run as one axis; PA.8 states the per-column homing that levels the sled.

## Retired tests (Step 15)

Retired at 15.2 (Quinn's DOCX f9b7200). They are not counted in the tally.

- WD-A3 (WD, No orphan callouts): Quinn's direction 2026-12-21: no Table 1 call-out. Callouts of Figure 1 (P1.1), Figure A1 and Table A1 (EA-06), Table B1 and Figure B1 (EB-07) stay under those tests.
- CA-05 (WD, Tables earn their place): Quinn's direction 2026-12-21: no Table 1 call-out.
- DB-03 (SEC:DR, Barrel preparation tooling): Quinn cut P5.20, DOCX f9b7200, 2026-12-21 (section 7 renamed Bill of Materials).
- F-44 (SEC:DR, Barrel tooling): Quinn cut P5.20, DOCX f9b7200, 2026-12-21.

## Term list (WD-A4)

One name per part, from the QMOD where it names the part. Synonyms on the right read zero. A parenthesis records an exception.

| Term | Synonyms that fail |
|---|---|
| core holder | Christmas tree stand, xmas tree, the stand, base boss, threaded boss |
| collet holder | stand receiver, receiver stand, receiver |
| clamp sleeve | the holder, core holder cup, collet cap |
| collet | chuck |
| wing nut | clamp nut, wingnut |
| column | post, upright, tower |
| top bar | top rail, crossbar |
| Carlos's elbow | gusset, corner plate, elbow bracket |
| foot saddle | foot plate |
| leadscrew | jackscrew, jack screw, lead screw |
| sled | carriage, moving group, lift ring |
| drill mounting ring | drill ring, ring plate |
| sled base | stabilizer ring, lower ring, bottom ring, V-wheel ring |
| stabilizer collar | lower support collar, V-ridge collar |
| PVC pipe | link pipe, link rod, strut |
| back cap | gearbox housing, hat |
| compound planetary gearbox (gearbox) | PSRU, propeller speed reduction unit, reducer |
| outer barrel | drill tube, outer tube |
| inner barrel | inner tube |
| iris bevel | iris ring gear |
| drill bevel | drill ring gear |

Name basis (Step 14.9 R3). The QMOD and the release BOM name the cone part `holder`; the report calls it the clamp sleeve, the sleeve the wing nut drives down the collet cone, so it reads apart from the core holder (the assembly) and the collet holder (BOM `stand_receiver`, the collet seat). Synonym matching takes the plural. Sled names (r2 rule 2): Quinn's sled base, drill mounting ring, stabilizer collar and PVC pipe from his 16:51 section 5; "lower support collar" in his P5.4 is the stabilizer collar.

## Citation explosion watch

Quinn 2026-12-20 (Step 14.9 R5b). Script: `research/quinn/cr_scratch/step14.9/citation_watch.py FILE [FILE ...]`, with `--controls`. It counts APA in-text citations (parenthetical and narrative) per sentence and per paragraph in the reader text, the References section excluded, and flags (a) any sentence that cites the same source more than once and (b) any paragraph whose citations repeat one source on consecutive sentences.

Each step that writes prose runs it on its output and records the counts and every flag in its step record (CW-02). When it fires, the Manager records a root-cause entry naming the persona, the brief line and the check that drove it, for a possible CR-Agents process update (CW-03). It is a watch: it records and does not gate, and no brief carries an instruction beyond the APA density rule (when a sentence's clauses all rest on one source, the sentence cites it once). Tests CW-01 to CW-03 sit in the Tests table.

## Baseline run (Principle 10, 2026-12-18)

No report, outline or DOCX exists. Every R test fails (target absent). Every INV test passes on the empty baseline; each carries a known-bad control in the Controls table, which must fire before its green result counts. Script controls run 2026-12-18: check_plain_order.py, check_outline_openers.py and lockspans.py `--controls` each exit 0. Step 14.9 r2 amendments (FR, LM, DL, F-12 to F-14, F-17, F-19, F-24 to F-27) follow Quinn's 16:51 rewrite; each keeps its baseline. Step 14.9 additions (CS-09, CS-10, CW-01 to CW-03, EA-01 to EA-06, EB-01 to EB-07, F-45 to F-59) are R: they fail on the Step 14 outline, which carries the old names, file:line facts entries and no appendix paragraphs. Step 15 additions STE-01 to STE-04 are R: no reporting copy exists at 15.2; `check_ste.py --controls` reads 25 PASS. PQ-13 stays INV: the rebuilt outline passes and lockspans_unclosed and lockspans_nested carry its weight.

## Tally

Generated by `python -X utf8 research/quinn/cr_scratch/step14.9/tally_report_tests.py report_test_plan.md --write` (Step 14.9 copy of `scripts/tally_report_tests.py`). This block is the authority for counts. Tally controls: `--controls` runs the planted rows listed in the script; results in the Step 14.9 disposition file.

<!-- TALLY START -->
Total tests: 171

| Scope | Count |
|---|---|
| SEC | 97 |
| WD | 74 |

| Section | Count |
|---|---|
| SEC:APXA | 13 |
| SEC:APXB | 14 |
| SEC:CH | 13 |
| SEC:DL | 8 |
| SEC:DR | 29 |
| SEC:FAB | 4 |
| SEC:FR | 8 |
| SEC:LM | 8 |
| WD | 74 |

| Group | Count |
|---|---|
| AU | 6 |
| CA | 7 |
| CS | 9 |
| CW | 3 |
| FACT | 57 |
| FB | 14 |
| PQ | 15 |
| SEC | 41 |
| SR | 11 |
| STE | 4 |
| TH | 4 |

| Mode | Count |
|---|---|
| A | 91 |
| M | 63 |
| X | 17 |

| Severity | Count |
|---|---|
| B | 103 |
| I | 68 |

| Baseline | Count |
|---|---|
| INV | 51 |
| R | 120 |

Suite checks: PASS (0 problems)
<!-- TALLY END -->
