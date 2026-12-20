# Report test plan: core cutter test jig design report

Step 13 (gameplan Detail 13). Author: The Software Engineer, 2026-12-18. Reviewers: The Fact-Checker (source gate), The Manager. Method: `method/tdd_method.md` Prompt 1. Contract once signed: every test below runs against the report build source and the built DOCX and PDF at Step 19.

## Thesis statement

The core cutter test jig is a free-standing breadboard of 30-6060 aluminium extrusion, printed parts and on-hand hardware that carries every function of a cut test: a seven-collet family on a Christmas tree stand holds cores from 90 to 105 mm, clamped by a threaded wing nut (params.yaml:21; gameplan.md:1281); three Tr10x8 jackscrews lower the sled along three HGR15 rails (params.yaml:1067, 1080); three NEMA 23 pinions turn the drill through a 96-tooth bevel ring on its flange (params.yaml:653-655; release/topend/bom.md:48); and three NEMA 17 motors close the iris through a second bevel ring, a rod and the back-cap double planetary, which turns the inner barrel against the outer barrel (gameplan.md:1226, 1241).

The thesis is the report's point sentence (gameplan Document Structure, "The point, in one sentence", TBD until this step). The Writer may reword it; its claims stay.

## Inputs and rulings encoded

| Ruling | Source | Tests |
|---|---|---|
| Reader: technically cognizant technology executive with little time; clipped engineer register | gameplan.md:1274 (Q-R1); gameplan.md:53 | AU-01 to AU-04, WD-C1, WD-C2 |
| Breadth: the whole jig: frame, linear motion, Christmas tree stand with collets and wing nut, drill ring and lift (sled), top end, PSRU, iris drive, drill barrels | gameplan.md:1275 (Q-R2) | TH-03, SUM-02, section groups |
| Design authority: Fusion `CUT JIG - QMOD.step`; repo model, params.yaml, release/ and step 12.x records support | gameplan.md:1276 (Q-R3) | CS-04, WD-A4, FACT group |
| Design report, brass tacks, no test data claims | gameplan.md:1277 (Q-R4) | SR-06 |
| Report does not mention the gearbox investigation; states the one-piece input spider pins and M6 planet attachments | gameplan.md:1278 (Q-R5) | SR-04, PS-02, F-38 |
| Byline: Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary | gameplan.md:1279 (Q-R6); Quinn 2026-12-18 (surname Keppler) | FB-13 |
| Public repo; no email address | gameplan.md:1280 (Q-R7) | SR-07, SR-08 |
| Wing nut threaded for compressive load, no torque figure; iris throat 101.5 for the 100 mm core; collet range only, nothing on the cores; 6 in drill; no enumeration of what the report does not cover or what was not done | gameplan.md:1281 (Q-R8) | F-08, F-11, SR-01, SR-02, SR-03, SR-05, CS-02 |
| No word or page count; length is never a test. DOCX plus PDF, Unleashed Robotics house style | gameplan.md:1282 (Q-R9); claude-docx-bundle/docx_style.md | SR-11, FB group |
| Quinn rulings 2026-12-18 (Step 14): byline Sean Keppler; the report states the collet capability across the core sizes and the 101.5 iris for the 100 mm core, and nothing on collets against the throat; inner barrel length from the QMOD; stabilizer ring is the lower sled plate, marine-grade plywood, 20 mm, (QMOD SLED unnamed plate body) carrying the lead nuts, V-wheels and rail-block brackets, riding the guide rails, described in the sled section | Quinn 2026-12-18 | FB-13, ST-03, F-11, F-43, DL-01, F-25 |
| Trick-sentence ban; negative parallelism and procedural statements banned | CLAUDE.md "Writing roles and trick sentences"; supplements/signs_of_ai_writing.md 1.7, 2 | PQ-02 to PQ-04 |

Superseded template items. Q-R4 and Q-R8 retire three items of the pre-Q-R Document Structure template (gameplan.md:53-56): page 1 "the verification result" and "what is deferred", and the resolution's "open items". The cold-read question set drops "what was verified", "what is not verified" and "what is deferred" for the same reason. WD-C2's "what the program manager must supply" becomes the whole-jig breadth on page 1, since the reader is a technology executive. WD-A2's "results JSON field" becomes a sourced number, since the report carries no test data.

QMOD note for the Fact-Checker. The QMOD assembly tree (read from the STEP product structure, 2026-12-18) has five top-level groups: CHRISTMAS TREE STAND, DRILL, FRAME, LINEAR MOTION SYSTEM, SLED. SLED holds drill_ring, six link_pipe and six link_socket objects, three vwheel objects, the twelve cage_block and cage_bracket objects, and one unnamed plate body (FreeCAD label SOLID001, a shape on the SLED product with no product name of its own). That body is the stabilizer ring of the gameplan and the release tables (gameplan.md:88, 537, 541, 547; params.yaml:1098, 1101, 1109; release/bom.md:30): the lower sled plate that carries both rail-block brackets, the three lead nuts and the three V-wheels, with the link pipes standing on it and the drill ring on the pipe tops. QMOD read 2026-12-18 (Fact-Checker): 20.0 mm thick (z 982.39 to 1002.39), envelope 598.66 x 587.12 mm (release 598.7 x 587.1), volume 2.605e6 mm3; the lift nuts (z 982.4 to 1001.4) sit in it, the upper cage brackets stand on its top face (z 1002.4), the lower cage brackets hang from its underside (z 982.4), the bottom link sockets sit on it (z 1002.4). The report names it "stabilizer ring"; the term list carries it.

## Test record format

Each test is one table row with eleven cells: ID, Scope, Group, What is tested, Pass/fail criterion, Evidence required, Mode, Severity, Primary source, Verification status, Baseline.

- Scope: WD (whole document, run once on the finished draft) or SEC:<section>. Section codes: SUM page 1 and summary, FR frame, LM linear motion system, ST Christmas tree stand, collets and wing nut, DL sled (drill ring and lift), TE top end (drill drive, bevels, race, back cap), PS PSRU, IR iris drive, DB drill barrels, AN analysis, FAB fabrication and bill of materials, RES resolution. Section codes name content; the outline (Step 14) sets the headings.
- Group: TH thesis and lead-first, AU audience comprehension, CA communication architecture, CS consistency and echo sites, PQ prose-quality detectors, SR scope rulings, FB format and build, SEC section content, FACT claims of fact.
- Mode: A automated (script or grep), M manual (reader judgement with recorded evidence), X mixed (script finds candidates, reader disposes).
- Severity: B blocking (Step 19 cannot ship with a failure), I important (fixed before Step 19 unless the Manager records a reason).
- Primary source: file and line, or QMOD object name. Ruling rows cite the gameplan line of the ruling. gameplan.md is research/quinn/gameplan.md. Gameplan line numbers hold for the file as of 2026-12-18 after the Step 13 Progress Log row; each gameplan source also carries an anchor (Q-R label, R-number, Detail or lane) that survives line drift.
- Verification status: VERIFIED means the Software Engineer read the cited line on 2026-12-18 and it says what the test says; QMOD-OBJ means the object name is in the QMOD STEP product structure; n/a for tests with no fact. The Fact-Checker re-verifies every row.
- Baseline (Principle 10): R means the test fails on the untouched baseline (no report exists); INV means the test passes on the baseline and is an invariant whose known-bad control carries its weight.
- FACT rows: "Required" means the report must state the claim; "If stated" means any statement of it must match.
- No fact test reads an ASSUMED value. The only ASSUMED jig key, drill.kerf_standoff (params.yaml:58), is outside the report's claims.

## Detector patterns

Case-insensitive, except P-ABBR and P-CITE, which run case-sensitive. Each pattern runs on the build source with locked spans, headings and the reference list excluded unless the test says otherwise. A hit is a candidate for X-mode tests and a failure for A-mode tests.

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
P-STALE    108\.585|106\.585|10 N m|337\.15|\b7 in\b|177\.8|Sch(edule)? 40 pipe|6 in pipe|Tr14|1000 N|650 mm|top gusset|ratchet hoist|load cell|weight on bit|WOB
P-HISTORY  \bretired\b|\bsuperseded\b|\bstale\b|was changed|previous (design|version)|earlier (design|version)|originally|no longer|last draft|now (uses|replaced)
P-ABBR     \b[A-Z](?:[A-Z0-9]|-(?=[A-Z0-9]))+\b
P-CITE     \(([A-Z][A-Za-z-]+( et al\.| & [A-Z][A-Za-z-]+)?, \d{4}[a-z]?(, p\. \d+)?)(; [A-Z][A-Za-z-]+( et al\.| & [A-Z][A-Za-z-]+)?, \d{4}[a-z]?(, p\. \d+)?)*\)
```

P-ABBR allowed list (defined or exempt): PLA, CF-PC, PETG, PTFE, PVC, NEMA, PSRU, HGR15, HGH15CA, Tr10x8, DOCX, PDF, ID, OD, M5, M6, CAD, STEP, ISO, DIN, XL (Prusa XL, product name). A hyphen joins a token only when a capital or digit follows it, so the V of V-wheel and V-ridge is not a token. Every other all-caps token is expanded at its first use in each section. PSRU expands as "propeller speed reduction unit" (316 PSRU Project, Froyd, Morley, Sheerer.docx, abstract).

## Controls (Principle 9)

Each detector runs its controls before its output counts. The Software Engineer writes the fixtures at Step 16 under `research/quinn/cr_scratch/step13_controls/` and records results next to each gate's output at Steps 16, 17 and 19.

| Detector | Zero control (must read 0) | Known-bad control (must fire) | Paraphrase control (must pass) |
|---|---|---|---|
| P-BANNED, P-PUFF, P-ING, P-COPULA, P-DASH (PQ-01, PQ-05 to PQ-08) | `zero.md`: four plain paragraphs on the jig frame and stand, written to the house style | `bad_tells.md`: one planted hit per pattern alternative | n/a (fixed-string bans) |
| P-NEGPAR (PQ-02) | `zero.md` | `bad_negpar.md`: "The wing nut clamps the collet rather than the holder." and "It is not just a stand, it is a fixture." | `para_negpar.md`: a contrast whose Y is a live option named in the disposition is dispositioned KEEP |
| P-PROC (PQ-03) | `zero.md` | `bad_proc.md`: "We ensured the thread engages.", "The collet range was preserved." | n/a |
| Trick sentences (PQ-04) | the eight "Should be" sentences of CLAUDE.md rewritten to jig content: 0 marks | the eight "Bad" forms of CLAUDE.md rewritten to jig content: 8 marks | a plain declarative sentence ending in a noun list after a colon: 0 marks |
| P-HEDGE, P-SOFT (SR-01, SR-02) | `zero.md` | `bad_hedge.md`: a "Limitations" heading, "Core retention was not tested.", "The iris may need a larger throat." | `para_hedge.md`: "The top bars bolt on and come off for service." passes |
| P-CORE (SR-03) | `zero.md` holding "The seven collets hold cores from 90 to 105 mm." | `bad_core.md`: "Mines supplies 12 cores 750 mm long, ±1 mm." | `para_core.md`: "Collets in 2.5 mm steps cover 90 to 105 mm." passes |
| P-GEARBOX (SR-04) | `zero.md` | `bad_gearbox.md`: "Sean's planet retention investigation is open." | `para_gearbox.md`: "The input spider prints with its pins as one piece; M6 screws hold the planet attachments." passes |
| P-TORQUE (SR-05) | `zero.md` | `bad_torque.md`: "The wing nut holds 10 N m." | `para_torque.md`: "The threaded wing nut drives the holder down the collet cone and compresses the collet on the core." passes |
| P-TEST (SR-06) | `zero.md` | `bad_test.md`: "The clamp passed a hold test; the suite ran 1944 passed." | n/a |
| P-EMAIL, P-PRIVATE (SR-07, SR-08) | `zero.md` and a DOCX built from it with author "Quinn Morley" | `bad_email.md` plus a DOCX whose core properties carry an address | n/a |
| P-PROCESS, P-KEY (SR-09, SR-10) | `zero.md` | `bad_process.md`: "The te_spider_in key and jig2.drive were checked by an agent at Step 16." | `para_key.md`: "The input spider" passes |
| P-STALE (CS-02) | `zero.md` | `bad_stale.md`: "The iris opens to 108.585 mm." | n/a |
| P-ABBR (WD-A1) | `zero_abbr.md`: every token defined, plus "Prusa XL", "V-wheel" and "V-ridge" | `bad_abbr.md`: planted undefined "ICD" | n/a |
| P-CITE (FB-11) | `zero_cite.md`: three APA citations with matching references | `bad_cite.md`: one citation with no reference entry, one "(Morley 2026)" missing its comma | n/a |
| check_plain_order.py (PQ-11) | `python -X utf8 scripts/check_plain_order.py --controls` exit 0 (2026-12-18 baseline: exit 0) | the same run: plain_* fixtures fire per plain_expected.json | plain_*_paraphrase fixtures |
| check_outline_openers.py (PQ-12) | `python -X utf8 scripts/check_outline_openers.py --controls` exit 0 (2026-12-18 baseline: exit 0) | openers_bad, openers_missing, openers_extra fire | openers_paraphrase passes |
| lockspans.py (PQ-13) | `python -X utf8 scripts/lockspans.py --controls` exit 0 (2026-12-18 baseline: exit 0) | lockspans_unclosed, lockspans_nested exit 2 | n/a |
| Echo-site audit (CS-01) | the audit on `zero.md` with its value table: 0 mismatches | `bad_echo.md`: collet range 90 to 105 in one place, 85 to 105 in another | n/a |
| Fact check (FACT group) | `zero_fact.md`: five sentences carrying the F-01, F-11, F-23, F-34 and F-42 values: 0 mismatches | `bad_fact.md`: the same sentences with the iris throat at 108.585 and five input planets changed to three: 2 mismatches | the same values worded differently: 0 mismatches |
| Cold read (WD-C1) | an unrelated technical document scores 0 of 8 | the report with the stand, collet and wing nut material deleted fails questions 2 and 3 | answers in the reader's own words score against the concept in the key |
| Coverage matrix (CA-01) | the full matrix shows no orphans | delete one paragraph: its tests show orphaned; plant a paragraph with no test: it shows orphaned | n/a |

## Cold-read question set and answer key (WD-C1)

| # | Question | Answer key (concept, any wording) |
|---|---|---|
| 1 | What does the jig do? | Holds a core upright while the spinning drill descends over it, closes the iris to cut and retain the core, and lifts it out |
| 2 | How is a core clamped? | A collet sits in the Christmas tree stand; a threaded wing nut drives the holder down and compresses the collet on the core |
| 3 | What range of core sizes does the collet family hold? | 90 to 105 mm, seven collets in 2.5 mm steps |
| 4 | How does the drill move up and down? | The sled rides on three HGR15 rails, driven by three Tr10x8 jackscrews on NEMA 17 motors |
| 5 | How is the drill turned? | Three NEMA 23 pinions drive a 96-tooth bevel ring integral with the drill flange |
| 6 | How is the iris actuated? | Three NEMA 17 motors turn the iris bevel, rod and PSRU sun; the PSRU turns the inner barrel against the outer barrel |
| 7 | What is the frame built from? | Three 30-6060 extrusion columns and three top bars joined by printed brackets, with Carlos's elbows at the top corners, on a free-standing base |
| 8 | What is the iris throat for the 100 mm core? | 101.5 mm |

## Tests

| ID | Scope | Group | What is tested | Pass/fail criterion | Evidence required | Mode | Sev | Primary source | Status | Base |
|---|---|---|---|---|---|---|---|---|---|---|
| TH-01 | WD | TH | Thesis on page 1 | Page 1 carries the thesis claims: hold 90 to 105 mm cores, threaded wing nut clamp, jackscrew lift, NEMA 23 bevel drive, NEMA 17 iris drive through the PSRU | Page 1 text against the thesis claim list | M | B | report_test_plan.md, Thesis statement | n/a | R |
| TH-02 | WD | TH | Lead-first order | The opening paragraph states what the jig is and does before any background; no paragraph of program history precedes it | First two paragraphs quoted | M | B | gameplan.md:53 (LDR) | VERIFIED | R |
| TH-03 | WD | TH | Opening breadth equals resolution breadth | Opening and resolution, read with nothing between them, name the same eight subsystems | Two lists side by side | M | B | gameplan.md:1275 (Q-R2); structure.md "The opening" | VERIFIED | R |
| TH-04 | WD | TH | Every section supports the thesis | Each section's first topic sentence maps to a thesis claim or a subsystem the thesis names | Section-to-claim table | M | I | tdd_method.md Prompt 2 | VERIFIED | R |
| TH-05 | WD | TH | Thesis is a contention | The thesis states what the design does, with numbers, in a form a cognizant reader could dispute; a topic with no claim fails | Thesis quoted with its claims marked | M | I | style.md "The thesis test" | VERIFIED | R |
| WD-C1 | WD | AU | Cold read | Fresh-context reader given only the PDF text scores at least 7 of 8 against the answer key; runs twice only, on the concatenated topic sentences (Step 14) and on the final PDF (Step 19) | Reader transcript, scored key, zero and known-bad control scores | M | B | gameplan.md:581 | VERIFIED | R |
| WD-C2 | WD | AU | Page 1 alone | Page 1 alone answers cold-read questions 1 to 3 and names all eight subsystems | Page 1 text with answers marked | M | B | gameplan.md:582 (adapted, Q-R1) | VERIFIED | R |
| AU-01 | WD | AU | Executive reader served | Each section opens with what the part does in the cut test before any dimension; a reader who stops after the first paragraph of each section knows the design | Section openers listed | M | B | gameplan.md:1274 (Q-R1) | VERIFIED | R |
| AU-02 | WD | AU | Clipped engineer register | Zero conversational warmth, rhetorical questions, analogies that need decoding or second-person address; sentences declarative | Reader marks per section | M | I | gameplan.md:1274 (Q-R1); CLAUDE.md "Writing roles" | VERIFIED | R |
| AU-03 | WD | AU | Jargon anchored | Each mechanism term outside general engineering use (collet, PSRU, sun gear, spider, iris, back cap, V-groove race) is explained in plain words at first use | First-use list with explanation quoted | M | I | structure.md "What survives retelling" | VERIFIED | R |
| AU-04 | WD | AU | One-read sentences | Cold reader marks every sentence that needed a second read or told a cognizant reader nothing new; the last writing persona fixes each mark | Mark list with disposition | M | I | operational_guide.md A.4 step 4 | VERIFIED | R |
| WD-A1 | WD | CA | Abbreviations | Every P-ABBR token outside the allowed list is expanded at first use in each section; zero undefined tokens | Script output, controls | A | B | gameplan.md:583 | VERIFIED | R |
| WD-A2 | WD | CA | Figures | Each figure maps to a body claim, comes from the QMOD screengrab or a FreeCAD render with its macro named, and carries a caption matching what it shows; every labelled value traces to a sourced number | Figure table: figure, body claim, file, macro, caption | X | B | gameplan.md:584 (adapted); CUT JIG - QMOD SCREENGRAB 12-16-26.png | VERIFIED | R |
| WD-A3 | WD | CA | No orphan callouts | Every "Figure N" and "Table N" in the text resolves to an existing figure or table, and every figure and table is called out in the text | Script cross-reference list | A | B | gameplan.md:585 | VERIFIED | R |
| WD-A4 | WD | CA | One term per part | Each part uses one name throughout, from the term list below; synonym grep counts read zero | Grep counts per synonym | A | I | gameplan.md:585; QMOD assembly tree | QMOD-OBJ | R |
| CA-01 | WD | CA | Coverage matrix | Every section test is covered by an outline paragraph; every paragraph covers a test or is marked connective with a reason | report_outline_validation.md matrix, controls | A | B | gameplan.md:591-592 | VERIFIED | R |
| CA-02 | WD | CA | Whole-jig figure | One figure shows the whole jig from the QMOD with the stand, frame, linear motion system, sled and drill identifiable | Figure and caption | M | B | CUT JIG - QMOD SCREENGRAB 12-16-26.png; QMOD top-level groups | QMOD-OBJ | R |
| CA-03 | WD | CA | Data before inference | In each section the reader can tell data (dimensions, counts) from inference (ratios, load paths) and interpretation; a claim does not precede its number | Reader marks per section | M | I | reporting-copy.md "Data, Inference, and Interpretation" | VERIFIED | R |
| CA-04 | WD | CA | Sections resolve | Each section opens, develops and resolves; no section ends on a caveat or a forward pointer | Last sentence of each section quoted | M | I | structure.md "Internal structure" | VERIFIED | R |
| CA-05 | WD | CA | Tables earn their place | No table of three rows or fewer that prose carries; each table is called out once without restating its contents | Table list with row counts | M | I | signs_of_ai_writing.md 1.5, 7.5 | VERIFIED | R |
| CS-01 | WD | CS | Echo-site audit | Every value stated in more than one place (collet range, iris throat, bevel ratio, stroke, barrel sizes, PSRU tooth counts) matches its FACT-row source at every location: text, captions, tables, figures | Echo table: value, authority, locations, match; controls | X | B | operational_guide.md A.16 | VERIFIED | R |
| CS-02 | WD | CS | No stale values | P-STALE reads zero | Grep output, controls | A | B | params.yaml:12; gameplan.md:1246; params.yaml:1074 | VERIFIED | INV |
| CS-04 | WD | CS | QMOD governs divergences | Where the repo model and the QMOD differ (top-corner joints, stand receiver, part names), the report follows the QMOD | Divergence list with report wording | M | B | gameplan.md:1276 (Q-R3) | VERIFIED | R |
| CS-05 | WD | CS | Motor counts consistent | Three NEMA 23 drill motors, three NEMA 17 iris motors and three NEMA 17 lift motors agree at every mention | Grep of NEMA mentions | A | B | release/topend/bom.md:48; release/bom.md:22 | VERIFIED | R |
| CS-06 | WD | CS | No contradictory claims | No two sentences assign different numbers, materials or counts to one part | Reader cross-check list | M | B | tdd_method.md Prompt 1 | n/a | R |
| CS-07 | WD | CS | Stand saddle material | If the saddle material is stated, it is PLA, the release value; CF-PC from the 2026-12-11 ruling does not appear | Sentence quoted | A | I | release/bom.md:32; research/sean/gameplan.md:85 | VERIFIED | INV |
| CS-08 | WD | CS | Summary matches body | Every number on page 1 appears with the same value in the body section that develops it | Number table: page 1, body | A | B | tdd_method.md Prompt 1 | n/a | R |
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
| PQ-12 | WD | PQ | Outline openers | `check_outline_openers.py report_outline.md <build source> --identical` reports zero DIFFERS, EXTRA, MISSING, NOTSAME and PUNCT rows | Script output, controls exit 0 | A | B | operational_guide.md A.12.11 rule 6; scripts/check_outline_openers.py | VERIFIED | R |
| PQ-13 | WD | PQ | Locked spans | If the build source holds locked spans (quoted human rulings), lockspans.py exits 0 and each span is byte-identical to its source; with none, the test records "no spans" | Script output, diff against source, controls | A | I | scripts/lockspans.py; operational_guide.md A.12.3 | VERIFIED | INV |
| PQ-14 | WD | PQ | Markdown and placeholder leakage | DOCX and PDF text hold zero "**", "##", "[cite", "TBD", "xx-xx", "[Describe", HTML comments or paragraph tags | Text extraction grep | A | B | signs_of_ai_writing.md 9.2 to 9.4 | VERIFIED | INV |
| PQ-15 | WD | PQ | Topic sentences carry one claim | Every topic sentence carries one claim and no colon or semicolon outside an APA citation | Outline-opener PUNCT rows, reader marks | X | I | reporting-copy.md "Build each paragraph" | VERIFIED | R |
| SR-01 | WD | SR | No hedging enumerations | Zero P-HEDGE hits; zero headings or blocks titled limitations, assumptions, stated assumptions, not verified, open items, exclusions, future work or scope | Grep output, heading list, controls | A | B | gameplan.md:1281 (Q-R8); gameplan.md:60 | VERIFIED | INV |
| SR-02 | WD | SR | Soft qualifiers | Every P-SOFT hit dispositioned; a hit stays only for a stated capability or a quoted requirement, never on a design fact | Hit list with disposition, controls | X | B | gameplan.md:1281 (Q-R8); CLAUDE.md | VERIFIED | INV |
| SR-03 | WD | SR | Nothing on the cores themselves | Zero P-CORE hits; zero sentences on core count, length, mass, density, tolerance, material, supply or Mines data; core diameters appear only as the collet range and the 100 mm core at the iris throat | Grep output, reader sentence list, controls | X | B | gameplan.md:1281 (Q-R8 c) | VERIFIED | INV |
| SR-04 | WD | SR | No gearbox investigation | Zero P-GEARBOX hits; no mention of any review, study or investigation of the PSRU or its planet retention | Grep output, controls | A | B | gameplan.md:1278 (Q-R5) | VERIFIED | INV |
| SR-05 | WD | SR | No wing nut torque figure | Zero P-TORQUE hits carrying a number; the wing nut is described by its threaded compressive clamp | Grep output, controls | X | B | gameplan.md:1281 (Q-R8 a) | VERIFIED | INV |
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
| FB-11 | WD | FB | APA in-text citations | Every citation matches P-CITE; every citation has a reference entry and every entry is cited | Script cross-list, controls | A | B | docx_style.md "Citations" | VERIFIED | R |
| FB-12 | WD | FB | Reference list | APA 7 entries, alphabetical by first author, hanging indent 0.5 in, double spaced | python-docx read, reader check of entry form | X | I | docx_style.md "Reference Page" | VERIFIED | R |
| FB-13 | WD | FB | Byline | The byline reads exactly "Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary" with no contact data | Byline text | A | B | gameplan.md:1279 (Q-R6); Quinn 2026-12-18 (Keppler) | VERIFIED | R |
| FB-14 | WD | FB | PDF integrity | PDF text extracts, Times New Roman is embedded, page count equals the DOCX page count in Word | pypdf or pdffonts output | A | I | docx_style.md | VERIFIED | R |
| SUM-01 | SEC:SUM | SEC | What the jig does | First paragraph: the jig holds a core upright while the spinning drill descends over it, closes the iris to cut and retain it, and lifts it out | Paragraph quoted | M | B | gameplan.md:29 (Scope) | VERIFIED | R |
| SUM-02 | SEC:SUM | SEC | Whole-jig breadth | Page 1 names the frame, linear motion system, Christmas tree stand with collets and wing nut, sled, top end, PSRU, iris drive and drill barrels | Name list | A | B | gameplan.md:1275 (Q-R2) | VERIFIED | R |
| SUM-03 | SEC:SUM | SEC | Build basis | Page 1 states the build basis: extrusion frame, printed parts (PLA default, CF-PC for gears and shaft supports) and on-hand hardware | Sentence quoted | M | I | gameplan.md:547 | VERIFIED | R |
| FR-01 | SEC:FR | SEC | Frame architecture | States the base, three columns and three top bars forming the top triangle, from the QMOD FRAME group | Paragraph quoted against QMOD FRAME children | M | B | QMOD FRAME (column_a to c, top_bar_a to c, t_stem, t_joint_0 and 1, foot_saddle_a to c, foot_saddle_top_a to c, Carlos) | QMOD-OBJ | R |
| FR-02 | SEC:FR | SEC | Frame joints | States the printed joints: foot saddles at the column feet and inverted as column-top caps, two T-joints at the base, and a Carlos's elbow at each top-triangle corner, three per jig; columns carry no drilled holes | Sentence quoted | M | B | gameplan.md:542, 547, 1276; params.yaml:1066; QMOD FRAME (foot_saddle_a to c, foot_saddle_top_a to c, t_joint_0 and 1, Carlos) | VERIFIED | R |
| FR-03 | SEC:FR | SEC | Service access | States that the top bars come off for install and service, since the stabilizer ring is wider than the top-triangle opening, and that the top end and drill lift out through the top triangle | Sentence quoted | M | I | gameplan.md:547 | VERIFIED | R |
| LM-01 | SEC:LM | SEC | Guidance | States one HGR15 rail per column on the inboard face, carrying the sled on rail blocks | Paragraph quoted | M | B | params.yaml:1067; QMOD LINEAR MOTION SYSTEM rail_up_a to c | VERIFIED | R |
| LM-02 | SEC:LM | SEC | Drive | States three Tr10x8 jackscrews, one per column, each turned by a NEMA 17 below and hung from a top guide, with its nut in the sled | Paragraph quoted | M | B | params.yaml:1080, 1088; QMOD jackscrew_a to c, top_guide_a to c, liftmotor_a to c | VERIFIED | R |
| LM-03 | SEC:LM | SEC | Synchrony | States that the three lift motors move as one axis | Sentence quoted | M | I | gameplan.md:1217 | VERIFIED | R |
| ST-01 | SEC:ST | SEC | Load path of the core | States that the core weight bears on the collet and the Christmas tree stand, open at the bottom, bolted to the base | Sentence quoted | M | B | research/sean/gameplan.md:73 | VERIFIED | R |
| ST-02 | SEC:ST | SEC | Clamp action | States the sequence: collet in the stand, holder over it, threaded wing nut drives the holder down the 10 degree cone and compresses the collet on the core | Paragraph quoted | M | B | params.yaml:129; gameplan.md:1281; QMOD CHRISTMAS TREE STAND (holder, washer, wingnut) | VERIFIED | R |
| ST-03 | SEC:ST | SEC | Collet capability | States the collet family's range and step as the capability to hold a range of core sizes | Sentence quoted | M | B | params.yaml:21; gameplan.md:1281 (Q-R8 c) | VERIFIED | R |
| ST-04 | SEC:ST | SEC | Stand removal | States that the stand sits in a printed saddle on the base and comes off without tools | Sentence quoted | M | I | research/sean/gameplan.md:85; QMOD stand_saddle_plus, stand_saddle_minus | VERIFIED | R |
| DL-01 | SEC:DL | SEC | Sled composition | States what moves: stabilizer ring, rail blocks and their brackets, link pipes, V-wheels and drill ring, as the QMOD SLED group holds them; the stabilizer ring carries the rail-block brackets, the three lead nuts and the V-wheels, and the drill ring sits on the link pipe tops | Paragraph quoted against QMOD SLED children | M | B | QMOD SLED (drill_ring, cage_block, cage_bracket, link_pipe, link_socket, vwheel, unnamed stabilizer ring plate SOLID001); params.yaml:1098, 1101, 1109; release/bom.md:30 | QMOD-OBJ | R |
| DL-02 | SEC:DL | SEC | Drill hung by its ring gear | States that the drill hangs from the sled by its flange bevel ring on the pinion stub shafts; no other drill support is described | Sentence quoted | M | B | gameplan.md:1222, 1247 | VERIFIED | R |
| DL-03 | SEC:DL | SEC | Barrel steadying | States that the V-wheels bear on a V-ridge collar on the outer barrel | Sentence quoted | M | I | gameplan.md:541 | VERIFIED | R |
| TE-01 | SEC:TE | SEC | Top-end stack | States the stack from the tip: outer barrel, back cap holding the PSRU, flange bolted to the back cap's aft face with the drill bevel ring integral and teeth down | Paragraph quoted | M | B | gameplan.md:1240 | VERIFIED | R |
| TE-02 | SEC:TE | SEC | Drill drive | States three NEMA 23 pinions at 120 degrees meshing from below | Sentence quoted | M | B | gameplan.md:1214, 1240 | VERIFIED | R |
| TE-03 | SEC:TE | SEC | Iris bevel and race | States the up-facing iris bevel ring turning about the flange on a V-groove ball race between the two bevels | Sentence quoted | M | B | gameplan.md:1223; params.yaml:750-751 | VERIFIED | R |
| PS-01 | SEC:PS | SEC | PSRU role | States that the PSRU is a two-stage helical planetary in the back cap and that both ring gears turn with the outer barrel and back cap | Sentence quoted | M | B | gameplan.md:1231-1235, 1241 | VERIFIED | R |
| PS-02 | SEC:PS | SEC | Input-stage build | States that the input spider pins print as one piece with the input spider and M6 screws hold the planet attachments | Sentence quoted | M | B | gameplan.md:1278 (Q-R5) | VERIFIED | R |
| PS-03 | SEC:PS | SEC | PSRU parts | States the sun shaft, five input planets, three output planets, input and output spiders and PTFE thrust washers, against the QMOD PSRU UNIT group | Part list against QMOD | M | I | QMOD PSRU UNIT | QMOD-OBJ | R |
| IR-01 | SEC:IR | SEC | Differential actuation | States that the iris sits at the tip ends of the outer and inner barrels and their relative rotation opens and closes it | Sentence quoted | M | B | gameplan.md:1241 | VERIFIED | R |
| IR-02 | SEC:IR | SEC | Idle and actuate | States idle (NEMA 17s synchronous with the drill, the assembly turns as one) and actuate (NEMA 17s slow, the sun turns against the cap, the output spider turns the inner barrel) | Paragraph quoted | M | B | gameplan.md:1241 | VERIFIED | R |
| IR-03 | SEC:IR | SEC | Drive path | States the path: NEMA 17 pinions, iris bevel, iris flange, steel rod, PSRU input sun | Sentence quoted | M | B | gameplan.md:1224; QMOD IRIS BEVEL GEAR (te_iris_flange), PSRU UNIT (te_rod, te_sun_shaft) | VERIFIED | R |
| DB-01 | SEC:DB | SEC | Barrel pair | States outer and inner aluminium barrels with a PTFE sleeve in the gap, the inner barrel fixed to the output spider and the outer barrel to the back cap | Paragraph quoted | M | B | gameplan.md:1241-1242; QMOD OUTER BARREL, INNER BARREL, TEFLON BARREL SLEEVE | VERIFIED | R |
| DB-02 | SEC:DB | SEC | Barrel joints | States the radial M6 screw joints at the back cap and the output spider | Sentence quoted | M | I | release/topend/bom.md:57, 59 | VERIFIED | R |
| DB-03 | SEC:DB | SEC | Barrel preparation tooling | States the printed drill guides and saw cut jigs used to drill and cut the barrels | Sentence quoted | M | I | gameplan.md:565-571 | VERIFIED | R |
| AN-01 | SEC:AN | SEC | Requirements | Lists the design requirements with sources: collet range 90 to 105 mm, iris throat 101.5 mm for the 100 mm core, capture stroke 500 mm, drill bevel OD at most 340 mm | Requirements table | M | B | params.yaml:21; gameplan.md:1281; params.yaml:31; gameplan.md:1222 | VERIFIED | R |
| AN-02 | SEC:AN | SEC | Clamp free-body diagram | A free-body diagram of the holder, collet and core under the wing nut's axial force, with the 10 degree cone and the radial grip; no torque value | Figure and derivation | M | B | params.yaml:129; gameplan.md:1281 | VERIFIED | R |
| AN-03 | SEC:AN | SEC | Gear ratios derived | Derives the bevel ratio 96/16 = 6 and the PSRU stage ratios 1 + 100/60 = 2.667 and 1 + 100/20 = 6 from tooth counts | Derivation lines | A | I | params.yaml:653-655; gameplan.md:290-291 | VERIFIED | R |
| AN-04 | SEC:AN | SEC | No stress math on prints | Analysis carries free-body diagrams and ratios; zero stress, safety-factor or deflection numbers for printed parts | Grep of MPa, SF, stress, deflection | A | I | gameplan.md:547 ("no stress math on prints") | VERIFIED | INV |
| FAB-01 | SEC:FAB | SEC | Bill of materials summary | Summarizes parts by class (extrusion, plate, rails and blocks, lead screws, motors, tubes, PVC, printed) with counts from the release tables; no fastener purchase list | Table against release/bom.md and release/topend/bom.md | X | B | release/bom.md:13-41; release/topend/bom.md:11-64 | VERIFIED | R |
| FAB-02 | SEC:FAB | SEC | Materials | States PLA default, CF-PC for gears and shaft supports, PTFE washers cut from sheet, 6061-T6 plate for the drill ring, marine-grade plywood for the stabilizer ring | Sentence quoted | M | I | gameplan.md:547; release/bom.md:17, 30; Quinn 2026-12-18 | VERIFIED | R |
| FAB-03 | SEC:FAB | SEC | Printer envelope | If the print envelope is stated, it is the Prusa XL 360 mm cube | Sentence quoted | M | I | gameplan.md:88 (Step 12.4 row) | VERIFIED | INV |
| RES-01 | SEC:RES | SEC | Resolution returns to the opening | The resolution restates the design's answer to the opening problem with the same eight subsystems | Opening and resolution quoted | M | B | structure.md "The resolution" | VERIFIED | R |
| RES-02 | SEC:RES | SEC | Ends on the design | The last sentence states a design fact; zero closing epigrams, caveats, calls for more work or forward plans | Last sentence quoted | M | B | structure.md "The resolution"; CLAUDE.md trick form 7 | VERIFIED | R |
| RES-03 | SEC:RES | SEC | Synthesis | The resolution shows how the parts work together in one cut cycle: clamp, descend, rotate, close the iris, lift | Paragraph quoted | M | I | gameplan.md:29 (Scope) | VERIFIED | R |
| F-01 | SEC:ST | FACT | Collet family | Required: seven collets, 90.0 to 105.0 mm in 2.5 mm steps | Sentence and source line | A | B | params.yaml:21, 64, 65; release/bom.md:15; QMOD collet_090p0 to collet_105p0 | VERIFIED | R |
| F-02 | SEC:ST | FACT | Collet length | If stated: 112 mm | Sentence and source line | A | I | params.yaml:108 | VERIFIED | INV |
| F-03 | SEC:ST | FACT | Collet cone | Required: 10 degree half-angle taper | Sentence and source line | A | B | params.yaml:129 | VERIFIED | R |
| F-04 | SEC:AN | FACT | Cone self-lock | If stated: tan 10 degrees = 0.176, below the minimum kinetic friction coefficient 0.25 | Derivation and source line | A | I | params.yaml:129 | VERIFIED | INV |
| F-05 | SEC:ST | FACT | Collet slits | If stated: 12 slits | Sentence and source line | A | I | params.yaml:73 | VERIFIED | INV |
| F-06 | SEC:ST | FACT | Wing nut thread | If stated: single-start, right-hand, 8 mm pitch, 45 degree flanks | Sentence and source line | A | I | params.yaml:114-116, 120 | VERIFIED | INV |
| F-07 | SEC:ST | FACT | Wing nut size | If stated: two wings, 230 mm span | Sentence and source line | A | I | params.yaml:155-156 | VERIFIED | INV |
| F-08 | SEC:ST | FACT | Wing nut function | Required: the wing nut must transfer enough compressive load to the collet for core retention, so the design is threaded | Sentence and source line | M | B | gameplan.md:1281 (Q-R8 a) | VERIFIED | R |
| F-09 | SEC:ST | FACT | Stand carries the core | Required: core weight bears on the collet and stand; the stand is open at the bottom and bolts to the base | Sentence and source line | M | B | research/sean/gameplan.md:73 | VERIFIED | R |
| F-10 | SEC:ST | FACT | Stand saddle | If stated: two printed saddle halves on the base take the stand without tools or loose fasteners | Sentence and source line | M | I | research/sean/gameplan.md:85; release/bom.md:32; QMOD stand_saddle_plus, stand_saddle_minus | VERIFIED | INV |
| F-11 | SEC:IR | FACT | Iris throat | Required: 101.5 mm for the 100 mm core | Sentence and source line | A | B | gameplan.md:1281 (Q-R8 b) | VERIFIED | R |
| F-12 | SEC:FR | FACT | Columns | Required: three 30-6060 columns, 1540 mm, whole, undrilled | Sentence and source line | A | B | params.yaml:1064, 1066; release/bom.md:16; QMOD column_a to c | VERIFIED | R |
| F-13 | SEC:FR | FACT | Top bars | If stated: three 30-6060 bars, 980 mm whole | Sentence and source line | A | I | params.yaml:1071; release/bom.md:36; QMOD top_bar_a to c | VERIFIED | INV |
| F-14 | SEC:FR | FACT | Carlos's elbow | Required: three Carlos's elbows, one at each top-triangle corner | Sentence and source line | M | B | gameplan.md:1276; QMOD FRAME Carlos; root Carlos's Elbow Bracket.stl | VERIFIED | R |
| F-15 | SEC:FR | FACT | Foot saddles | If stated: printed foot saddles at the three column feet and three inverted as column-top caps | Sentence and source line | A | I | gameplan.md:547; release/bom.md:18; QMOD foot_saddle_a to c, foot_saddle_top_a to c | VERIFIED | INV |
| F-16 | SEC:FR | FACT | Base mounting | If stated: free-standing on a 3/4 in plywood sheet, 3 ft x 3 ft, no floor anchors | Sentence and source line | A | I | params.yaml:45 | VERIFIED | INV |
| F-17 | SEC:LM | FACT | Rails | Required: one HIWIN HGR15 rail line per column, a 200 mm lower piece and a 1200 mm upper piece | Sentence and source line | A | B | params.yaml:1067, 1069; release/bom.md:26 | VERIFIED | R |
| F-18 | SEC:LM | FACT | Rail blocks | If stated: two HGH15CA blocks per column, six in all | Sentence and source line | A | I | params.yaml:1098; release/bom.md:13; QMOD cage_block_low_a to c, cage_block_up_a to c | VERIFIED | INV |
| F-19 | SEC:LM | FACT | Jackscrews | Required: three ReliaBot RZ028 Tr10x8 lead screws (10 mm major, 8 mm lead, four starts), 1000 mm, stainless, with brass flange nuts | Sentence and source line | A | B | params.yaml:1080, 1101; release/bom.md:20, 21 | VERIFIED | R |
| F-20 | SEC:LM | FACT | Lift motors | Required: three NEMA 17 motors (StepperOnline 17HS19-2004S1) on steel L-brackets | Sentence and source line | A | B | release/bom.md:22, 25; gameplan.md:540; QMOD liftmotor_a to c, motor_bracket_a to c | VERIFIED | R |
| F-21 | SEC:LM | FACT | Screw suspension | If stated: each screw hangs from its top guide on a 6000-2RS bearing with a 20 mm set collar | Sentence and source line | A | I | gameplan.md:549; params.yaml:1088 | VERIFIED | INV |
| F-22 | SEC:LM | FACT | Power-off behaviour | If stated: the 100-to-1 geared NEMA 17 lift motors hold the sled with the power off | Sentence and source line | M | I | research/quinn/gameplan.md:973 (Progress Log "14 rulings", Quinn 2026-12-18) | VERIFIED | INV |
| F-23 | SEC:DL | FACT | Capture stroke | Required: 500 mm | Sentence and source line | A | B | params.yaml:31, 1116 | VERIFIED | R |
| F-24 | SEC:DL | FACT | Drill ring | If stated: 6061-T6 plate, 12 mm, trefoil; mass, if stated, 2.39 kg from the QMOD body (2.386 kg at 2.70 g/cm3) | Sentence and source line | A | I | release/bom.md:17; gameplan.md:549; params.yaml:569 (density); QMOD drill_ring | VERIFIED | INV |
| F-25 | SEC:DL | FACT | Stabilizer ring | If stated: the stabilizer ring carries the rail-block brackets, the three lead nuts and the V-wheels; marine-grade plywood, 20 mm, envelope 598.7 x 587.1 mm; no mass is stated | Sentence, source line, QMOD read | M | I | release/bom.md:30; gameplan.md:549; QMOD SLED SOLID001; Quinn 2026-12-18 (marine-grade plywood) | VERIFIED | INV |
| F-26 | SEC:DL | FACT | V-wheels | If stated: three Delrin V-wheels with eccentric adjustment on a V-ridge collar on the outer barrel | Sentence and source line | A | I | gameplan.md:541; params.yaml:1109; release/bom.md:39; QMOD vwheel_a to c | VERIFIED | INV |
| F-27 | SEC:DL | FACT | Link pipes | If stated: six 3/4 in Schedule 40 PVC pipes, 722.0 mm, in printed sockets, two at each of three azimuths | Sentence and source line | A | I | gameplan.md:573; release/bom.md:23; QMOD link_pipe_90, _210, _330 (_0, _1) | VERIFIED | INV |
| F-28 | SEC:TE | FACT | Drill bevel | Required: 96-tooth bevel ring integral with the drill flange, teeth down, module 3.5, three 16-tooth pinions, ratio 6 | Sentence and source line | A | B | params.yaml:653-655; release/topend/bom.md:11 | VERIFIED | R |
| F-29 | SEC:TE | FACT | Bevel OD | If stated: 336.5 mm (QMOD body OD 336.54 on both bevels; params value 336.64), inside the 340 mm limit | Sentence and source line | A | I | QMOD DRILL BEVEL GEAR, IRIS BEVEL GEAR; params.yaml:669; gameplan.md:1222 | VERIFIED | INV |
| F-30 | SEC:TE | FACT | Top-end motors | Required: three NEMA 23 drill motors and three NEMA 17 iris motors | Sentence and source line | A | B | release/topend/bom.md:48; gameplan.md:1214, 1226; QMOD te_motor_envelope_n23_90, te_motor_envelope_n17_90 | VERIFIED | R |
| F-31 | SEC:TE | FACT | Ball race | If stated: 96-tooth iris bevel, teeth up; 74 steel balls of 12.7 mm on a 302 mm pitch circle in 90 degree V grooves | Sentence and source line | A | I | params.yaml:750-751, 754-755; release/topend/bom.md:12 | VERIFIED | INV |
| F-32 | SEC:TE | FACT | Pinion stub shafts | If stated: 12 mm drill pinion stub shafts in bronze bushings carry the drill weight | Sentence and source line | A | I | gameplan.md:547, 1247 | VERIFIED | INV |
| F-33 | SEC:TE | FACT | Back cap | If stated: 236 mm OD, 128.5 mm cup length containing the PSRU; one-piece part 222.0 mm overall with the barrel skirt | Sentence and source line | A | I | params.yaml:838-839; gameplan.md:1240; release/topend/bom.md:18; QMOD te_backcap | VERIFIED | INV |
| F-34 | SEC:PS | FACT | PSRU input stage | Required: sun 60 teeth, five planets of 20, ring 100 | Sentence and source line | A | B | params.yaml:910-913; gameplan.md:1232 | VERIFIED | R |
| F-35 | SEC:PS | FACT | PSRU output stage | Required: sun 20 teeth, three planets of 40, ring 100 | Sentence and source line | A | B | params.yaml:914-917; gameplan.md:1233 | VERIFIED | R |
| F-36 | SEC:AN | FACT | Stage ratios | If stated: input 2.667, output 6 | Derivation and source line | A | I | gameplan.md:290-291 | VERIFIED | INV |
| F-37 | SEC:PS | FACT | Gear form | If stated: helical, transverse module 2, 21.5 degree helix | Sentence and source line | A | I | params.yaml:906-907 | VERIFIED | INV |
| F-38 | SEC:PS | FACT | Input-stage changes | Required: input spider pins print as one piece with the input spider; planet attachments use M6 screws | Sentence and source line | M | B | gameplan.md:1278 (Q-R5) | VERIFIED | R |
| F-39 | SEC:PS | FACT | Top-end materials | If stated: bevels and gears CF-PC; PTFE thrust washers cut from sheet | Sentence and source line | A | I | gameplan.md:547; release/topend/bom.md:11, 12, 27, 28 | VERIFIED | INV |
| F-40 | SEC:IR | FACT | Iris mechanism | Required: barrel differential rotation actuates the iris; the inner barrel is fixed to the output spider; the NEMA 17s drive the input sun through the iris bevel and rod | Sentence and source line | M | B | gameplan.md:1241 | VERIFIED | R |
| F-41 | SEC:IR | FACT | Rod-to-sun joint | If stated: axially free hex slip joint | Sentence and source line | A | I | gameplan.md:1246 | VERIFIED | INV |
| F-42 | SEC:DB | FACT | Barrel sizes | Required: outer 6.00 in OD x 1/8 in wall (152.40 / 146.05 mm); inner 5.5 in OD, same wall (139.70 / 133.35 mm); PTFE sleeve in the gap | Sentence and source line | A | B | gameplan.md:1242; params.yaml:54-55 | VERIFIED | R |
| F-43 | SEC:DB | FACT | Inner barrel length | If stated: 732.41 mm | Sentence and source line | A | I | QMOD INNER BARREL (z 980.48 to 1712.89); gameplan.md:1276 (Q-R3, QMOD authority; Quinn 2026-12-18) | QMOD-OBJ | INV |
| F-44 | SEC:DB | FACT | Barrel tooling | If stated: printed PLA outer drill guide (12 radial holes), inner drill guide (6 radial holes) and two saw cut jigs | Sentence and source line | A | I | gameplan.md:565, 568, 570, 571 | VERIFIED | INV |

## Term list (WD-A4)

One name per part, from the QMOD where it names the part. Synonyms on the right read zero.

| Term | Synonyms that fail |
|---|---|
| Christmas tree stand | base boss, threaded boss, receiver stand |
| collet | chuck |
| holder | core holder cup |
| wing nut | clamp nut, wingnut |
| column | post, upright, tower |
| top bar | top rail, crossbar |
| Carlos's elbow | gusset, corner plate, elbow bracket |
| foot saddle | foot plate |
| jackscrew | leadscrew, jack screw (lead screw allowed once at first use) |
| sled | carriage, moving group, lift ring |
| drill ring | ring plate |
| stabilizer ring | lower ring, bottom ring, V-wheel ring |
| link pipe | link rod, strut |
| back cap | gearbox housing, hat |
| PSRU | gearbox, reducer |
| outer barrel | drill tube, outer tube |
| inner barrel | inner tube |
| iris bevel | iris ring gear |
| drill bevel | drill ring gear |

## Baseline run (Principle 10, 2026-12-18)

No report, outline or DOCX exists. Every R test fails (target absent). Every INV test passes on the empty baseline; each carries a known-bad control in the Controls table, which must fire before its green result counts. Script controls run 2026-12-18: check_plain_order.py, check_outline_openers.py and lockspans.py `--controls` each exit 0.

## Tally

Generated by `python -X utf8 scripts/tally_report_tests.py report_test_plan.md --write`. This block is the authority for counts. Tally controls, 2026-12-18: this plan reads PASS (zero control); a copy with one planted row carrying an UNVERIFIED status, no file:line source and an "at most 12 pages" criterion reads FAIL with 3 problems (known-bad control).

<!-- TALLY START -->
Total tests: 149

| Scope | Count |
|---|---|
| SEC | 82 |
| WD | 67 |

| Section | Count |
|---|---|
| SEC:AN | 6 |
| SEC:DB | 6 |
| SEC:DL | 8 |
| SEC:FAB | 3 |
| SEC:FR | 8 |
| SEC:IR | 6 |
| SEC:LM | 9 |
| SEC:PS | 8 |
| SEC:RES | 3 |
| SEC:ST | 13 |
| SEC:SUM | 3 |
| SEC:TE | 9 |
| WD | 67 |

| Group | Count |
|---|---|
| AU | 6 |
| CA | 9 |
| CS | 7 |
| FACT | 44 |
| FB | 14 |
| PQ | 15 |
| SEC | 38 |
| SR | 11 |
| TH | 5 |

| Mode | Count |
|---|---|
| A | 74 |
| M | 61 |
| X | 14 |

| Severity | Count |
|---|---|
| B | 89 |
| I | 60 |

| Baseline | Count |
|---|---|
| INV | 53 |
| R | 96 |

Suite checks: PASS (0 problems)
<!-- TALLY END -->
