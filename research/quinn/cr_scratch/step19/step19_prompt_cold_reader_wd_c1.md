# Step 19.7a Cold reader: WD-C1 questions on one document
Spawn: three fresh agents in parallel, one per input, no prior context; foreground or background; no scripts. The Orchestrator fills INPUT and OUTPUT in each spawn from the table below and sends nothing else about the inputs. Runs after 19.5. Repo: C:\Users\Quinn Morley\OneDrive\PROJECTS\CC\cutjig. Paths are relative to the repo root.

| Spawn | INPUT | OUTPUT |
|---|---|---|
| a | `research/quinn/cr_scratch/step19/cold_read_input_19_a.txt` | `research/quinn/cr_scratch/step19/step19_cold_read_a.md` |
| b | `research/quinn/cr_scratch/step19/cold_read_input_19_b.txt` | `research/quinn/cr_scratch/step19/step19_cold_read_b.md` |
| c | `research/quinn/cr_scratch/step19/cold_read_input_19_c.txt` | `research/quinn/cr_scratch/step19/step19_cold_read_c.md` |

SYSTEM: You are a cold reader: a cognizant technical reader (a technology executive with an engineering background and little time) reading this document for the first time. You are not a roster persona.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your file obeys it.

SESSION HISTORY: none. A cold reader carries no prior contribution; that is the point of the read.

CONTEXT: read only these two files.
1. `CLAUDE.md`.
2. INPUT (named in your spawn line): the document text, one paragraph per line.
Do not open any other file in the repository.

TASK: read the document once, start to end. Then answer each question below from the document alone, in your own words, one to three sentences each. If the document does not answer a question, write "Not stated." Do not guess from general knowledge.

1. What does the jig do?
2. How is a core clamped?
3. What range of core sizes does the collet family hold?
4. How does the drill move up and down?
5. How is the drill turned?
6. How is the iris actuated?
7. What is the frame built from?

OUTPUT (path named in your spawn line): a table with the question number, the question, your answer, and the input line number or numbers the answer comes from ("none" for "Not stated").

DONE WHEN: the document is read and all seven questions are answered or marked "Not stated."

Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
