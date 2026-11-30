# Corrections to the brief

1. **K4-B97 is red on the value tree, not on the pre-change code.** I accept that. P0R-2 adds a value-edge pair and no branch. NP_VERTEX_MM 1.0 landed at P0F, so the 0.95 mm corner fires on the P0F2 pre-change tree (DECLARED by the Engineer and MEASURED, `p0f2\prered.txt`). On `n2val` (0.5 mm) it is clean: "K4-B97 observed clean NO" (MEASURED, `p0f2\del_summary.txt`).
2. The scratch for this sign-off is `D:\Unleashed Robotics\_scratch\cutjig\open15\p0ds\`. The runner wrote its partial results file to docs/sketches/wip/fixtures/, which is the harness default. No harness file was edited. TMP and TEMP were on D:.

## 1 Findings

| Finding | Status | Evidence |
|---|---|---|
| P0R-1 (o2) stroke premise per real figure | CLOSED | `leader_premise_issues` (sketch_common l.3209 to 3223) collects strokes over `real_figure(fig).axes`. It reports once, from the context whose Axes is the first that holds a label leader. K4-B98 fires with 1 issue, planted 1 (MEASURED, `p0ds\sel.txt`). It is clean on the `o2fig` deletion tree, where `[ax]` replaces the figure's Axes, so the control is red there (MEASURED, `p0f2\del\o2fig.txt`). K4-B86 (one Axes) still fires. Live premise firings 0 before and 0 after (Engineer dry run). Reporting from the first leader Axes leaves no silent case: an unsplit context has only one Axes, because an undeclared Axes fails K3 (sketch_common l.8188). |
| P0R-2 n2 value edge | CLOSED | K4-Z34 (1.05 mm) is clean and K4-B97 (0.95 mm) fires "passes 0.95 mm (5.6 px) ... (K4 n2, least 1.0 mm, 5.9 px)" (MEASURED, `p0ds\sel.txt`). In-process probe (`p0ds\edge.py`, `edge.txt`, MEASURED): Z34 is clean at NP_VERTEX_MM 1.04 and fires at 1.06 ("passes 1.05 mm (6.2 px)"). B97 fires at every value from 1.0 to 1.1. The pair holds the value within 0.05 mm on both sides. |

Selected run: `--controls --only "K4-B98,K4-Z34,K4-B97,K4-B86"`: Z 1/1, B 3/3, 7.0 s at 12 jobs (MEASURED). Class repeats: none.

## 2 Signatures

| Rule | Verdict |
|---|---|
| (n2) 1.0 mm (NP_VERTEX_MM), corner 30 deg, own end NP_OTHER_MM 0.75 mm | SIGNED. The Z condition from P0r is met by K4-Z34 and K4-B97. |
| (o2) premise: one leader stroke per real figure over every Axes; hatch characters from the (o2) table | SIGNED |

## Gameplan lines to change

none
