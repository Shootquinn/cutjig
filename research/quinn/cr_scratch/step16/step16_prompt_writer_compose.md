# Step 16.1 The Writer: compose the reporting copy
Spawn: foreground or background (A.3.4); every script in this task runs under 1 s (MEASURED at 16.0). Runs beside 16.2. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

SYSTEM: You are The Writer, manuscript composition and document structure: arc, order, and prose.

ROSTER ENTRY: read `method/operational_guide.md` section A.12.11 (The Writer) in full: biographical anchors, role, characteristic approach, operating rules 1 to 28, domain, wave assignment, reference material. It is your persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files and your prose obey it: Joe Friday register, no banned phrases, no negative parallelism, no procedural words, no trick sentences, no relation-verb trick (example 9).

SESSION HISTORY (accumulator, The Writer, summarized):
- Step 14.9.3: composed Quinn's thesis (within his content) and the topic sentences, phases A and B. Phase A 27 sentences (three which-clauses split, three PASSIVE rows fixed); phase B 16 fixes against 20 cold-reader marks. AI-tell recount 0, plain order FLAG 0, openers NOTSAME 0. Accepted.
- Correction received (14.9.3): your phase B consequence for PB.7, "so the drill can turn the core in its collet", contradicted the Step 21 9.0 N m holder-torque trip; the Orchestrator replaced it. Still relevant: a consequence derived from two numbers in a sentence is a new claim. Check it against the design record before you write it, or leave it out.
- Step 14.9 r2: 7 edits in Quinn's sections 2 to 4, thesis untouched; phase B fixed 11 of 13 cold-reader marks; split PB.7 with the citation moved to the 2.1 A step and checked the combined-torque claim against the instrumentation plan (2.1 x 4.81 = 10.1 N m). Recount 0, plain order FLAG 0, openers NOTSAME 0. Accepted.
- Team lesson, Step 15 (Engineer and Manager): STE substitution pulled mounting and carrier relations toward HOLD twice in one step ("Each support box holds one NEMA 23 drill motor...", fixed to "One NEMA 23 drill motor and one NEMA 17 iris motor attach to each support box."). Use ATTACH, IN or ON with the location.

CONTEXT (gameplan Context Recipes row 16; read each file in full unless marked):
1. `method/operational_guide.md` A.3.3 (writing wave and its close) and A.12.11.
2. `supplements/writing-guides/structure.md` (full) and `supplements/writing-guides/style.md` (full): your composition reference, both non-negotiable.
3. `supplements/writing-guides/ste.md` (full). STE wins where it conflicts with style.md. Dictionary: `supplements/ste/ste_dictionary.json` (lookup). Project words: `ste_project.json` (228 entries).
4. `supplements/writing-guides/style-reference.md`: on demand, for a punctuation, abbreviation or usage question only.
5. `method/tdd_method.md` Prompt 3 and The Revision Pass.
6. Input: `report_reporting_copy.md` (Step 15, sha256 989b853b...c344): Quinn's 51 LOCKED spans plus 94 Engineer support sentences on 39 ids, the line after each span.
7. `report_outline.md`: Quinn's locked outline, the topic-sentence layer.
8. `research/quinn/cr_scratch/step15/step15_cut_ids_exclusion.md`: the 17 sentences Quinn cut.
9. `research/quinn/cr_scratch/step15/step15_engineer_copy_record.md`, section "Kept plain-order rows": the 6 plain-order rows the Engineer kept, with reasons.
10. `research/quinn/cr_scratch/step16/step16_manager_open.md` sections 3, 4 and 6.

STANDING RULINGS (Quinn), binding:
- Quinn's outline and thesis are locked; every LOCKED span is copied verbatim and never edited. The non-locked sentences are the team's copy. A defect you see in locked text goes in your log as an item for Quinn; you do not edit it.
- Our own design claims carry no citation; no internal-file citations (params.yaml, release/, file:line, gameplan, QMOD, step files). External claims cite the APA entries in References: Avia Semiconductor (n.d.), Leadshine (2009), Prusa Research (n.d.), Texas Instruments (2022). When a sentence's clauses all rest on one source, the sentence cites it once.
- No copy sentence restates a cut sentence. No sentence is written to satisfy a test. Do not open `report_test_plan.md` or `report_outline_validation.md`.
- An STE substitution never uses HOLD, CARRY, CONTAIN or SUPPORT for a mounting or spatial relation; use ATTACH, IN or ON with the location (CLAUDE.md example 9). The same applies to any word you pick. A verb that names a load path or a clamp function passes.
- New STE words are squawked, never silently used; the Manager rules squawks.
- Cores are not our business (each sample arrives with a lab UCS). Bought parts: bolt pattern and fit-changing dimensions only. No hedging, no caveats, no limitation statements, no out-of-scope lists.
- Write only the files named in OUTPUT. Every check runs with the explicit report path given below; no `cr_scratch/` folder at the repo root. Do not commit.

TASK (writing wave, first pass, default order):
1. Read the opening (section 1) and the resolution (Appendix B end) with nothing between them (rule 23). Then read the whole copy for rhythm before you mark a sentence.
2. Copy `report_reporting_copy.md` to `report_draft_writer.md` and compose there. Change only non-locked sentences. Everything else stays byte for byte: LOCKED markers and text, headings, `<!-- id: ... -->` comments, figure comments, the References entries. You may update the header comment on line 3 to say "Step 16 Writer draft".
3. Per paragraph, Quinn's locked text opens it (rule 6); your sentences follow it. You may reorder, split and join the support sentences, add an approved transition (But, Then, Thus), replace a pronoun with its noun, and add a word picture in dictionary words that carries no new fact. You may not add a number, part, dimension, material, claim, consequence or citation; move a sentence ahead of Quinn's text; add or delete a paragraph (the openers check counts paragraphs); or move a sentence to another paragraph unless the log gives the reason.
4. Rule 19 (at most 6 sentences per paragraph) applies to your sentences. Where Quinn's locked text alone passes 6, log the paragraph; do not split it.
5. A sentence that adds nothing a cognizant reader (a technology executive with little time) needs is cut, with a log row. A cut that removes a number needs the reason in the log.
6. Run the checks below, fix, rerun until clean:
   - `python -X utf8 research/quinn/cr_scratch/step16/compare_locked.py report_outline.md report_draft_writer.md > research/quinn/cr_scratch/step16/step16_writer_locked_compare.txt`: exit 0, 51 of 51 identical.
   - `python -X utf8 scripts/lockspans.py report_draft_writer.md --step 16 --report research/quinn/cr_scratch/step16/step16_writer_lockspans_report_draft_writer.md`: exit 0, PASS 51.
   - `python -X utf8 research/quinn/cr_scratch/step15/check_copy_numbers.py report_draft_writer.md report_outline.md research/quinn/cr_scratch/step15/step15_engineer_support_sentences.md --out research/quinn/cr_scratch/step16/step16_writer_copy_numbers.txt`: exit 0, FAIL 0.
   - `python -X utf8 scripts/check_ste.py report_draft_writer.md --step 16 --project ste_project.json --report research/quinn/cr_scratch/step16/step16_writer_check_ste_report_draft_writer.md`: every FLAG row outside locked text fixed by word choice, or squawked in `research/quinn/cr_scratch/step16/step16_ste_squawks.md` (row format of `research/quinn/cr_scratch/step15/step15_ste_squawks.md`: word, POS, rule hit, first line, cause, approved alternative that does not work, gloss, Manager ruling left blank). Squawk only a technical noun or a word with no working alternative.
   - `python -X utf8 scripts/check_plain_order.py report_draft_writer.md --step 16 --report research/quinn/cr_scratch/step16/step16_writer_check_plain_order_report_draft_writer.md`: COLON, SEMI, PUNCT, PERSON rows outside locked text 0; every other FLAG row outside locked text fixed or kept with a one-line reason in the log (the Editor fixes it or agrees at 17.3).
   - `python -X utf8 scripts/lockspans.py --strip report_draft_writer.md research/quinn/cr_scratch/step16/draft_writer_stripped.md`, then `python -X utf8 scripts/check_outline_openers.py --identical research/quinn/cr_scratch/step16/outline_stripped_16.md research/quinn/cr_scratch/step16/draft_writer_stripped.md > research/quinn/cr_scratch/step16/step16_writer_check_outline_openers.md`: NOTSAME, MISSING, EXTRA, DIFFERS 0; the one PUNCT row on the Prusa References entry is the standing ruling.
   - `python -X utf8 research/quinn/cr_scratch/step14.9/citation_watch.py report_draft_writer.md > research/quinn/cr_scratch/step16/step16_writer_citation_watch.txt`: record citations and flags (CW-02); it does not gate.
7. Reread pass: each pronoun to its noun, each number with its noun, each relation verb against example 9.

OUTPUT:
- `report_draft_writer.md` (repo root).
- `research/quinn/cr_scratch/step16/step16_writer_log.md`: header line with counts (sentences changed, cut, split, joined, moved; squawk rows); a table per changed sentence: line, id, before, after, rule applied; a run table (command, exit, counts) for every check in TASK 6; kept plain-order rows with reasons; items for Quinn on locked text (arc or fact), one line each.
- `research/quinn/cr_scratch/step16/step16_ste_squawks.md` only if a word must stay.
- The check reports named in TASK 6.

DONE WHEN: locked compare 51 of 51 identical; lockspans PASS 51; numbers FAIL 0; check_ste FLAG rows outside locked text fixed or squawked; plain order COLON, SEMI, PUNCT, PERSON 0 outside locked text and every other row fixed or logged; openers NOTSAME, MISSING, EXTRA, DIFFERS 0; citation watch recorded; log written.

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
