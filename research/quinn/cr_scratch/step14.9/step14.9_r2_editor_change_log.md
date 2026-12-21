# Step 14.9 r2 Editor change log

The Editor, 2026-12-20. Input: `report_outline.md` (Engineer r2). Backup: `step14.9/report_outline_pre_editor_r2.md`. Governing files: `step14.9_prompt_editor.md`, `step14.9_r2_delta.md`, `step14.9_r2_comment_disposition.md`, Orchestrator rulings 1 to 4.

## Sentence changes (report_outline.md)

| Id | Before | After | Rule or sign |
|---|---|---|---|
| P3.2 | Linear rails are attached to the three vertical columns. | Linear rails attach to the three vertical columns. | plain order (PASSIVE flag) |
| P3.3 s1 | Attached to the side of each column is one jackscrew. | One 1 m leadscrew attaches to the side of each column. | ruling 1 (leadscrew); ruling 3 (1 m, CS-08); Yoda order, PASSIVE flag |
| P3.3 s2 | The jackscrews are powered by three NEMA 17 gearmotors with 100-to-1 gearing. | Three NEMA 17 gearmotors with 100-to-1 gearing turn the leadscrews. | ruling 1; passive to active |
| P3.3 s3 | The NEMA 17 lift motors hold the sled with the power off. | The lift motors hold the sled with the power off. | repeat of "NEMA 17" in the previous sentence cut |
| P4.1 | The sled carries the drill assemblage on the linear motion system through a 500 mm capture stroke. | The sled carries the drill on the linear motion system through a 500 mm capture stroke. | common word; "assemblage" cut |
| P4.2 s1 | The sled structure consists of a lower structural plywood sled base attached to six brackets that attach to the bearing blocks of the linear rails. | The sled structure consists of a lower plywood sled base on six brackets attached to the bearing blocks of the linear rails. | redundancy ("structure ... structural", "attached ... attach") |
| P4.3 s3 | Most of the drill weight is carried by the 12 mm shafts of the pinion gears, with some support from the stabilizer collar. | The 12 mm shafts of the pinion gears carry most of the drill weight, and the stabilizer collar carries some. | passive to active; trailing with-phrase to a clause; ruling 2 (collar statement stands) |
| P5.2 | The top-end stack runs up from the drill tip through the outer barrel, the back cap that holds the gearbox and the flange bolted to the back cap's top face. | The back cap holds the gearbox, and the flange bolts to the back cap's top face. | ruling 4: outer barrel to back cap link repeats Quinn's P4.3 s2; cut from the drill section |
| P5.5 | The pinion stub shafts carry the weight of the drill in bronze bushings. | cut | ruling 4: repeats Quinn's P4.3 s3; covers F-32, DL-02 already on P4.3. "bronze bushings" leaves the outline (F-32 detail is if-stated) |
| P7.1 | ...rails and blocks, jackscrews, motors... | ...rails and blocks, leadscrews, motors... | ruling 1 |

Comments: P3.2, P3.3, P4.3, P5.2 notes updated; P3.3 covers add CS-08, facts add F-19; P4.3 covers add TE-01 (outer barrel, back cap and ring gear now carry part of the TE-01 stack). P5.5 id left vacant; no renumbering (validator control and RES-03 cite P5.13 and P5.15).

Paragraphs 59 before, 58 after.

## Test plan and validator (rulings 1 and 2)

- Term list row: `leadscrew | jackscrew, jack screw, lead screw`; the P1.1 exception removed.
- Word-for-word "jackscrew" text to "leadscrew": cold-read key 4, TH-01, TH-05, WD-A4 (exception clause cut), LM-02, FAB-01, F-19 (title, required text; "lead screws" to "leadscrews"; "body: 1 m" added). QMOD object names `jackscrew_a to c` in LM-02 are identifiers and stand.
- DL-02: collar support, if stated, passes as Quinn's design statement; F3 stays open.
- Inputs table: row "Step 14.9 r2 Orchestrator rulings" added.
- `validate_outline.py`: P1.1 leadscrew exception removed; control rewritten (leadscrew reads 0 in P1.1 and P3.3, jackscrew in P3.3 fires); docstring line.

## Tells found, by category

| Category | Count | Where |
|---|---|---|
| 6.5 plain order (passive, Yoda) | 4 | P3.2, P3.3 s1, P3.3 s2, P4.3 s3 |
| 1.2 restated content (merge repeat) | 2 | P5.2, P5.5 |
| redundancy / elegant variation | 3 | P3.3 s3, P4.1, P4.2 s1 |
| dashes as punctuation | 0 | |
| negative parallelism, procedural words, puffery, copula avoidance | 0 | |

## Fact flags for Quinn (not changed)

- F1 (P1.1): gearbox "attached to the inner drill barrel"; the gearbox sits in the back cap on the outer barrel. Open.
- F2 (P1.1): materials list omits aluminum plate, plywood, barrel tube, PVC pipe. Open.
- F3 (P4.3): "the stabilizer collar carries some" of the drill weight; the V-wheels on the collar steady the barrel radially. DL-02 accepts it by ruling; flag stays open for Quinn.

## Checks (repo root)

- `validate_outline.py report_test_plan.md report_outline.md`: exit 0, RESULT PASS; tests 171, paragraphs 58; detector hits []; controls 16 of 16 PASS. Output in `validate_outline_out.txt`.
- `tally_report_tests.py report_test_plan.md`: exit 0, suite checks PASS (0 problems), total 171.
- `citation_watch.py report_outline.md`: exit 0; citations 5 in 5 paragraphs; flags 0.
- `scripts/check_plain_order.py report_outline.md`: exit 0; FLAG total 0 after the P3.2 and P3.3 fixes. Report: `step14.9_editor_r2_check_plain_order.md`.
