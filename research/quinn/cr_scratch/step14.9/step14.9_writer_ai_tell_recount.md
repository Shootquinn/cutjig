# Step 14.9.3a Writer: light AI-tell recount

Text: `report_outline.md` after the Writer's phase A edits, reader text only (HTML comments excluded). Method: grep of the report_test_plan.md detector patterns, then a read of every topic sentence, the thesis and the captions against signs_of_ai_writing.md and the eight CLAUDE.md trick-sentence forms.

| Category | Pattern or form | Hits | Fix |
|---|---|---|---|
| Banned phrases | P-BANNED | 0 | |
| 1 Performative epistemics, 1.7 procedural words | P-PROC, read | 0 | |
| 2 Negative parallelism, all forms | P-NEGPAR, read | 0 | |
| 3 Puffery, dangling -ing | P-PUFF, P-ING | 0 | |
| 4 Weasel attribution | read | 0 | |
| 6.1 AI vocabulary | word list (additionally, key, enhance, robust ...) | 0 | |
| 6.2 Copula avoidance | P-COPULA | 0 | |
| 6.4 Elegant variation | read | 0 | P4.4 keeps "flange bevel ring" (DL-02 wording, ties to the thesis "bevel ring ... part of the drill flange"); the term list's "drill bevel" starts at P5.3 |
| 6.5 Plain order | check_plain_order.py | 0 | three PASSIVE rows in P1.1 fixed (writer log) |
| 8.1 Dashes | P-DASH | 0 | |
| Hedging | P-HEDGE, P-SOFT | 0 | |
| Trick sentences, CLAUDE.md forms 1 to 8 (epigram, slogan, invented contrast, imperative hook, dash reveal, report-card antithesis, closing epigram, rhythm heading) | read | 0 | |

Total hits 0. Detector hits kept with their existing disposition (validator): P-TORQUE on P1.1, PB.1, PB.3, PB.7; P-STALE "10 N m" on PB.7.
