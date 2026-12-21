# Step 15.4 rerun: Engineer support sentences (Orchestrator brief, spawned 2026-12-21)

You are The Engineer (CR method), cutjig project, Step 15.4 (rerun). Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig.

READ FIRST:
1. CLAUDE.md in full, including the "acting like a bitch" line and trick-sentence examples 1 to 9 (example 9: write where a part is, never "X holds Y" for a location; load-path verbs are fine).
2. research/quinn/cr_scratch/step15/step15_prompt_engineer_support_facts.md: your persona block, anchors and session history. Its TASK section is SUPERSEDED by this brief.
3. supplements/writing-guides/reporting-copy.md and supplements/writing-guides/ste.md, in full.
4. research/quinn/cr_scratch/step15/step15_manager_ste_ruling.md (approved alternatives: drive(v) to TURN/OPERATE, support(v) to HOLD, bolt(v) to ATTACH, feed(v) to SUPPLY) and ste_project.json.
5. report_outline.md: Quinn's outline. Each paragraph's text sits in a LOCKED span ABOVE its `<!-- id: ... -->` comment.
6. research/quinn/cr_scratch/step15/step15_cut_ids_exclusion.md: the 17 sentences Quinn cut.

METHOD: method/tdd_method.md Prompt 3. Each paragraph starts with Quinn's topic sentence(s) from the outline, copied verbatim; develop each into a complete paragraph that supports the thesis. Quinn: "my outline and thesis are locked, not the copy."

TASK: For each of the 41 kept ids in outline order, write the support sentences the paragraph needs: the facts (parts, dimensions, materials, how it works, sequence, limits) that back and explain Quinn's sentence for a cognizant reader (a technology executive with little time). Reporting-copy register: stoic, concise, declarative, STE words plus approved project terms, one fact per sentence where you can. Typically 1 to 4 sentences per paragraph; a paragraph complete as Quinn wrote it gets "none". Each sentence carries its source in brackets as a trace tag (file and section, or external reference); own design claims carry no citation in the final report, and the trace tags are stripped downstream. Sources: release/ (bom.md, electrical.md, instrumentation_plan.md and others), params.yaml, ASSEMBLY.md, report_assumptions.md, bom_purchased.md, bom_stock_allocation.md, the QMOD model notes. Quinn's Fusion model CUT JIG - QMOD.step is the design authority; where a file disagrees with the QMOD-derived files, use the QMOD value and note it.

HARD LIMITS:
- No fact, number or part detail that only the 17 cut sentences state. If a support sentence would restate a cut sentence, leave it out.
- Kept from the first 15.4 run: after the P5.13 output spider sentence, "The output spider is the planet carrier of the output stage in the gearbox."
- Do not open report_test_plan.md or report_outline_validation.md. No sentence exists to satisfy a test.
- Cores are not our business (only that each sample arrives with a lab UCS). Bought parts: bolt pattern and fit-changing dimensions only. No hedging, no caveats, no out-of-scope lists, no trick sentences, no relation-verb trick, no negative parallelism.
- Do not edit report_outline.md or any file outside research/quinn/cr_scratch/step15/.

OUTPUT: research/quinn/cr_scratch/step15/step15_engineer_support_sentences.md. For each id: the id, Quinn's locked text shortened to its first 12 words in quotes, then the numbered sentences each with [source]. No test ids. Header line: total sentences, ids with none.

(The spawned copy of this brief said "Quinn strikes or approves each numbered sentence". Quinn ruled 2026-12-21 there is no sentence gate; the list feeds 15.5 directly.)
