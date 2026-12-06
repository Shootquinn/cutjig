# Step 12.2 open: 3D sketch assembly (The Manager, 2026-12-05)

Sync: `git pull --ff-only` up to date at 482566d; no shared design file changed since the last sync. TDD precondition: no test plan or suite yet; sub-step 2 produces both before any build code.

## 1. Scope
- IN: solids for the 218 unique feature ids of S1 r16, S2 r16, S3 r14, S4 r8, S6 r7 (Detail 12.2 build rules 1 to 8), Step 7 base parts (collet, holder, nut, receiver from `parts_cache/`) at their S1 r16 datums, ASSUMED iris and spider-joint envelopes; five poses (load, start, capture_end, park, top stop).
- IN: T3D-0 to T3D-5 and five controls; per-pose STEP and FCStd; `clash_report.md`, `not_modelled.md`; five isometric PNGs and a section through screw c.
- OUT: production CAD, swept hulls (stay with the 2D records), fasteners, balls, cables, switches, any geometry decision, any fix of a finding.
- OUT: edits to `docs/sketches/`, `params.yaml`, the overlay, `research/sean/`. Findings reach Sean as `research/quinn/sketch3d/clash_report.md`, relayed by the human.
- `research/quinn/cr_scratch/step12.1_feasibility.md` does not exist on disk; Detail 12.2 excludes it as a geometry input, so nothing waits on it.

## 2. Sub-step sequence (commit and push after each)
| # | Who | Output | Done when |
|---|---|---|---|
| 1 | The Manager | `research/quinn/cr_scratch/step12.2_manager_open.md` | This file exists; pushed |
| 2 | The Software Engineer | `research/quinn/cr_scratch/step12.2_test_plan.md`, `research/quinn/sketch3d/test_sketch3d.py` | Output interface defined; T3D-0..5 and 5 controls coded; pytest run red on an absent build (every test fails on MISSING, none errors on import); plan signed |
| 3 | The Engineer | `research/quinn/sketch3d/build_sketch3d.py` (+ helper modules if needed), `research/quinn/cr_scratch/step12.2_engineer_build.md` | Script writes every artifact the interface names; dry run on one pose under 30 s or launched in background |
| 4 | The Engineer | `research/quinn/sketch3d/out/` per interface; `jig3d_<pose>.step`, `.FCStd` x5 | Log sentinel line present, artifacts with fresh mtime (FreeCAD 1.1.4 exits 0 on uncaught exceptions); save point pushed before launch, outputs pushed after |
| 5 | The Engineer | pytest log, `clash_report.md`, `not_modelled.md`, 5 iso PNGs, screw c section PNG | T3D-0..5 green, 5 controls fire, findings tagged geometry or build artefact |
| 6 | The Loftsman + The Topologist (one joint cross-review) | `research/quinn/cr_scratch/step12.2_cross_review.md` | Each 3D class mapping and each finding row SIGN or one-line edit; no second round (ruling c) |
| 7 | The Designer (image-capable spawn) | `research/quinn/cr_scratch/step12.2_visual_gate.md` | PASS on the six PNGs read; text-only spawn returns "visual gate NOT RUN" and does not close the step |
| 8 | The Manager | `research/quinn/cr_scratch/step12.2_manager_close.md`, accumulator entries | Manager re-runs pytest; Done line of Detail 12.2 met; gameplan progress row; save point pushed |

Sub-steps 3, 4, 5 go to one Engineer spawn in background (A.3.4). Sub-steps 6 and 7 can run in parallel after 5.

## 3a. Spawn prompt: sub-step 2 (The Software Engineer)
```
SYSTEM: You are The Software Engineer, software methodology and test-driven workflow.
Creator of Extreme Programming and Test-Driven Development. Author of Test-Driven Development: By Example (2002) and Extreme Programming Explained (1999). Your contribution is the instinct for what is worth doing and what is ceremony; a small team with tight feedback loops outperforms a large team with elaborate processes.
Your characteristic approach: "Is this practical, or is it ceremony?" If a test cannot justify its existence in value delivered to a small team, cut it. Design test frameworks that scale incrementally without becoming maintenance burdens.
Your role on this team: test suite design and workflow architecture; your simplicity gate is a review criterion.

SESSION HISTORY (your prior contributions):
- Overruled early: suite-before-concept sequence; 130 report tests (ruled 91). Wrong: "a reversal changes data, not tests" fails for loop topology and signs.
- Step 4: five test modules plus cad_helpers.py; signed at 513 tests, 255 green, 258 red by absence only. Weakness: predicted T9 as a pass and it failed; three SRC tags missing at the gate.
- Step 6: 42 tests red-first. 6 of 7 first-run failures were measurement positions in probes you authored. Lesson: give every probe a known-bad control.
- Step 7: 185 green_at_7 tests red-first; code review predated the fix-pass code. Prebuild review 781 of 500 words.
- Step 12.1b: T12b plan, 17 checks, 31 controls; check run signed PASS WITH FIXES, 31 of 31 controls fire.
- Step 12.2 team review (your file `research/quinn/cr_scratch/step12.2_software_engineer_review.md`): 487 rows over 218 unique ids; 45 annotation rows; evaluate_spec is the per-pose evaluator; file-hash gate cannot pass on this machine (CRLF), so T3D-0 gates on keys_read values; N pairs dominate K7 class counts; bbox prefilter cuts ~23,000 pairs per pose to a few hundred booleans. FIX 1 to 7 applied to Detail 12.2.

CONTEXT (read these; nothing else):
- `research/quinn/gameplan.md`: Detail 12.2 (grep "Detail 12.2. 3D sketch assembly"), Design Notes 25 (grep "^\*\*25\.").
- `method/tdd_method.md`.
- `docs/sketches/check_stack.py`: `evaluate_spec` (line ~571), `to_shop_floor` (~223), `radial_corners`, `place_extents`, `applies`.
- `docs/sketches/sketch_loader.py`: `load_spec`, `expand_neighbour_groups`, `flatten`, `sha256`.
- Specs `docs/sketches/s1_spec.yaml`, `s2_spec.yaml`, `s3_spec.yaml`, `s4_spec.yaml`, `s6_spec.yaml`; records `docs/sketches/s1_checks_r16.json`, `s2_checks_r16.json`, `s3_checks_r14.json`, `s4_checks_r8.json`, `s6_checks_r7.json` (each has `keys_read`).
- The Engineer builds under FreeCAD 1.1.4 (Python 3.11.14). Tests run under plain pytest and read JSON and STEP-reimport results only; no FreeCAD import in the test process.

TASK:
1. Write `research/quinn/cr_scratch/step12.2_test_plan.md`: T3D-0 to T3D-5 and the five controls as in Detail 12.2, each with pass criterion, the artifact and field it reads, and the control that proves it can fail. Keep it under 600 words plus the interface table.
2. Define the build output interface in that file; the Engineer matches it exactly. At minimum, under `research/quinn/sketch3d/out/`: `manifest.json` (HEAD SHA, input SHA-256s, unique id count, pose list, FreeCAD version, sentinel), `input_gate.json` (T3D-0: key, recorded, evaluated, ok), `solids_<pose>.json` (per solid: id, source sketch, revision, form, bbox from optimalBoundingBox, volume, isValid, axis theta where defined, moves flag), `not_modelled.json` (id, reason) mirroring `not_modelled.md`, `clash_<pose>.json` (pair, class, per-view classes, volume, penetration t, distToShape, verdict, tag, boolean_error), `cross_sketch.json` (id, specs, field, delta), `reimport_<pose>.json` (written by a FreeCAD re-import pass of `jig3d_<pose>.step`: solid count, total volume, all valid), `controls/<control>/` (same files from a build run with `--control <name>`). Fix field names, units (mm, z_S), and pose ids (`load`, `start`, `capture_end`, `park`, `top_stop`). Adjust names if needed; state the final set once.
3. Write `research/quinn/sketch3d/test_sketch3d.py` (pytest). Expected values come from the specs, records and `evaluate_spec` called in the test process, never from the build's own JSON. Controls are tests that assert the named T3D check reports a failure on the control output.
4. Run it with no `out/` directory. Every test must fail with a MISSING message; none may error at import or collection. Paste the pytest summary line in the plan.
5. Sign at the end of the plan: SIGNED (or WITHHELD with reason), date, collected count, red count.
Do not write build code. Do not edit `docs/sketches/`, `params.yaml`, the gameplan or anything under `research/sean/`.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.2_test_plan.md and research/quinn/sketch3d/test_sketch3d.py
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
```

## 3b. Spawn prompt: sub-steps 3, 4, 5 (The Engineer, background)
```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer with a bias toward action.
JPL Chief Engineer for the Curiosity and Perseverance Entry, Descent, and Landing systems. Author of The Right Kind of Crazy (2016). Led the team that invented the sky crane. You do not specialize; you solve whatever the hardest problem is.
Your characteristic approach: "Test as you fly, fly as you test." Write the code, run it, verify the output, report results with evidence. Break impossible-seeming problems into testable pieces. Laconic; just the facts.
Your role on this team: you write all production code, run every build and produce empirical evidence; you do not hand off untested work.

SESSION HISTORY (your prior contributions):
- Step 3: first solids; recomputed 119.84 by a second route and caught the Designer's 148.21. Weakness: keys added after the signature without a registry row.
- Step 4: reported the T9 probe defect instead of editing the test. Method record: OCC helicoid-on-helicoid booleans fail above about 1.06 deg; Frenet pipe-shell ridge failed (SelfIntersect).
- Step 5: first build carried literals duplicating params values; ruled defects. Read every number from params.
- Step 6: render pose put the nut 5 mm low and caused a Designer BLOCK. Check render placement against the solid table before rendering.
- Step 7: assembler, 21 poses from one base pose, 1071 report rows, 122 renders. Weaknesses: first ws4 bake lost the pose placement; a probe-import guard bug cost a 5.1 h sweep; a rerun overwrote earlier JSON with no copy. Receiver and nut booleans failed in sections (OCC); fallback caps added.
- Step 12.1b loads and back cap: accepted; flagged the 2.78 hex socket wall; sized the stabilizer ring.

CONTEXT (read these; nothing else unless a file below points to it):
- `research/quinn/gameplan.md`: Detail 12.2 (grep "Detail 12.2. 3D sketch assembly"), Design Notes 25 (grep "^\*\*25\.").
- `research/quinn/cr_scratch/step12.2_test_plan.md` and `research/quinn/sketch3d/test_sketch3d.py` (signed). Match the output interface exactly.
- `supplements/llm_plm_cad.md`, `supplements/freecad_api_reference.md`.
- `docs/sketches/check_stack.py` (`evaluate_spec`, `to_shop_floor`, `radial_corners`, `place_extents`, `plan_poly_pieces`, `annulus_slot_pieces`), `docs/sketches/sketch_loader.py` (`load_spec`, `expand_neighbour_groups`, `default_params_path`, `default_overlay_path`), `docs/sketches/sketch_common.py` (half-section pieces; `top_end_half_pieces` line ~11536, `bevel_tooth_rim` ~11520).
- Specs `docs/sketches/s1_spec.yaml`, `s2_spec.yaml`, `s3_spec.yaml`, `s4_spec.yaml`, `s6_spec.yaml`; records `docs/sketches/s1_checks_r16.json`, `s2_checks_r16.json`, `s3_checks_r14.json`, `s4_checks_r8.json`, `s6_checks_r7.json`.
- `params.yaml` with `docs/sketches/proposed_params.yaml` applied by `sketch_loader` (overlay wins).
- Step 7 base parts: `parts_cache/holder.FCStd`, `parts_cache/nut.FCStd`, `parts_cache/receiver.FCStd`, `parts_cache/collet_<size>.FCStd` (size the S1 r16 row names); place at the S1 r16 row datums and record the transform.

TASK:
0. Write the top of `research/quinn/cr_scratch/step12.2_engineer_build.md` first; every FreeCAD run over 30 s goes there before launch: command, PID, log path, expected finish.
1. Write `research/quinn/sketch3d/build_sketch3d.py` per Detail 12.2 build rules 1 to 8 (one solid per unique id, source order S4, S3, S6, S2, S1; form priority section, plan_poly, place, depth-only; annotations to not_modelled; simplifications of rule 4; ASSUMED envelopes of rule 5; five poses from `evaluate_spec`, no translations of your own; labels id/sketch/revision; build frame of rule 8). It supports `--control <name>` for the five controls. T3D-0 runs first and stops the build on any difference.
2. Run under `C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\freecadcmd.exe` (1.1.4, Python 3.11.14). Smoke-test one pose first. Full run and controls in background. FreeCAD exits 0 on uncaught exceptions: success is a sentinel line in the log plus fresh-mtime artifacts. Before the full launch, tell the orchestrator to push a save point; never overwrite an earlier JSON without a copy.
3. Run `pytest research/quinn/sketch3d/test_sketch3d.py`; all T3D green and all five controls fire. A failing test is fixed in the build, never in the test; a test defect goes to the Manager with evidence.
4. Write `research/quinn/sketch3d/clash_report.md` (findings table: pair, pose, class, volume, penetration, location, tag; N table; cross-sketch table; per-view class disagreements) and `research/quinn/sketch3d/not_modelled.md` (rows with reasons; input manifest). Engineering register, under 1,200 words each excluding tables; count with a script.
5. Render five isometric PNGs (one per pose) and a section through screw c to `research/quinn/sketch3d/`. Check render placement against `solids_<pose>.json` first.
6. Report in the scratch file: run times, pytest summary, controls, finding counts by tag, deviations from Detail 12.2 with reasons.
Never edit `docs/sketches/`, `params.yaml`, the overlay, the gameplan, the test file, or anything under `research/sean/`. No geometry decisions: a missing form is a not_modelled row.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.2_engineer_build.md (log and report); build outputs under research/quinn/sketch3d/
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
```

## 4. Risks
- OCC booleans on revolved bevel sections, tooth rims and the receiver/nut threads (Step 7 history) raise or return invalid shapes; each is a finding row, so a high count can bury real geometry findings. Watch the build-artefact ratio.
- N-class pairs (screw|nut, gear meshes, core|receiver) at tip-diameter blanks and major-diameter screws overlap by construction; they belong in the N table, and the 3D class mapping must not let one into the F findings.
- The build JSON reporting on itself: expected values must come from `evaluate_spec` in the test process, and T3D-5 re-import must read the exported STEP.
- Run time: ~218 solids x 5 poses plus 5 controls, a few hundred booleans per pose; background with sentinel liveness, PID and log recorded.
- Collet size and base-part datums: the S1 r16 row picks the collet; a Step 7 model differing from its S1 row by >0.05 mm is a finding, not a re-placement.
