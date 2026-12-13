# Step 12.6.7 Release: Manager open

The Manager, 2026-12-12. Authority: gameplan 12.6.7 entry (line 543), Current step line 19 from "Step 10 DONE", 12.6.6a close (`research/quinn/cr_scratch/step12.6.6a_manager_close.md`). Quinn authorized 12.6.7 on 2026-12-12; no human gate before it. CAD active (LLM-PLM), TDD active. Tags: MEASURED (read from a file or run), DERIVED, DECLARED.

## Corrections to the brief

1. The close says nine style-pass keys and lists ten. The `# PARAMS-PENDING` markers name ten keys absent from params.yaml (MEASURED, grep of builders against params.yaml): te_backcap.web, te_flange.plug_pocket, te_flange.plug_pocket_fillets, te_flange.plug_ribs, te_flange.skirt_scallop, te_psru.housing_edges, te_psru.post_fillets, top_ring.gusset_nose, top_ring.bed_chamfer, top_ring.break_skip. Merge 11 takes all ten.
2. params.yaml has no `top_ring:` section (MEASURED). The three top_ring keys open one.
3. The s7 tests already carry the 12.6.6a part list: tests/test_topend.py PARTS (line 75) was rewritten by Amendment 12.6.6a-I1 (29 records, no retired ids; MEASURED). The stale s7 item is the material default in TE-L5 and its fixtures (stale item S4 below).
4. The release generator already exists and already carries the merged parts and the one-piece back-cap loading order: `release/topend/gen_topend_release.py` (commits 42ddcc3, 9395434). Its last output is a dry run, `release/topend/_dryrun/` (2026-12-11 23:19, before the style pass: flange 2.068 kg, MEASURED). No real run has been made; release/topend/ holds no tables (MEASURED).

## 1. Stale items in the 12.6.7 entry, with corrections

| # | Entry text | Correction | Owner |
|---|---|---|---|
| S1 | print_list "material column PETG / CF-PC" | PLA / CF-PC. PLA is the default; CF-PC on te_drill_flange, te_iris_bevel, te_psru_housing (both ring gears), te_pinion_drill, te_pinion_iris, te_planet_in, te_planet_out, te_sun_shaft, te_support_box (params te_mass.print_material, ruling A, MEASURED line 1378). No PETG part remains. | generator reads params (no change); TE-L5 amendment |
| S2 | Part names implied by "back-cap stack per BC", ring stack | Retired or combined in 12.6.6a: te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in, te_dowel_ring_pin into te_psru_housing (CF-PC); te_backcap_cup, te_backcap_plate, te_dowel_barrel into te_backcap (PLA). te_spider_in kept (B3 no merge). te_spider_out carries the C2 spigot. te_ring_out/in.FCStd stay on disk as housing cutter sources only. | generator and tests already current; renders index (S7) |
| S3 | "Back-cap stack per BC with the shim steps (BC assembly 1 and 8) removed" | The one-piece te_backcap loads from the open top in the 12.6.6a layout B2 order: outer barrel and C1 screws, inner barrel, bottom PTFE washer, output stage and C2 screws, PSRU housing and 6 housing screws, input stage (sun cone on the spider cone, no shim), aft PTFE washer, flange lid with 12 joint screws. Generator rows 1 to 10 already say this. | none |
| S4 | TE-L5 (in tests, consumed by "Done: -m s7 green") | TE-L5 treats PETG as the no-reason default (test_topend.py line 2686); every PLA row would fail for an empty reason. Default comes from params te_mass.print_material.default (PLA): a row at the default needs no reason; any other material needs one. Fixtures in syn_release (line 2801) and ctrl TE-L4 (line 2864) list te_support_box as PETG with no reason: change to CF-PC with a reason. | Software Engineer, control red first |
| S5 | "flange, race and iris bevel lowered as one (Ø236 through bore Ø260)" | The group is the whole back-cap stack plus flange, race and iris bevel. Largest radius below the bevel is the flange skirt with the 12 button heads, r 128.8 (generator text), in the drill ring bore r 130 (ring D260, params ring.mass source): 1.2 mm radial (DERIVED). Ø236 was the retired cup OD. The Engineer confirms r 128.8 from params (te_flange.joint bear_r 125.5 + ISO 7380 k 3.3) and states the 1.2 in the assembly row. | Engineer, arithmetic only |
| S6 | Assembly order operating rules: pinch point only | Add the overnight park rule (12.6.6a A): drill parked on a wood block overnight against creep. Missing from the generator (grep "wood", MEASURED). | Engineer |
| S7 | "renders" | output/topend/renders/ top level still holds renders of retired parts and pre-rebuild parts (MEASURED): c1_te_backcap_cup, c1_te_backcap_plate, c1_te_ring_spacer_lower, c1_te_ring_spacer_mid, c3_te_ring_in, c3_te_ring_out, b2_te_dowel_barrel, b2_te_dowel_ring_pin (retired); c2_te_drill_flange, c3_te_spider_out, b2_te_ptfe_washer, b2_te_fastener_heads (superseded). The generator's renders index globs the top level only and misses `12.6.6a/`. Fix: `git mv` the twelve into `output/topend/renders/superseded/`; the index reads the top level plus `12.6.6a/` (png only). | Engineer |
| S8 | print orientation (print_list column) | The generator reads a top-level `print_orientation`; the records hold it at `record.print_orientation` (MEASURED: te_backcap "skirt foot (z_F -217) on the bed, build Z = z_F + 217"; te_spider_out SO-1 support text). The fallback ORIENT for te_backcap says "aft face (z_F 0) on the bed", the orientation the Designer failed in 12.6.6a (BC-1, 29 mm overhang). Fix: read `record.print_orientation` first; correct the te_backcap fallback. | Engineer |
| S9 | Lanes text: "the print list states his 297.0 h" | Read from results/step8_print_time.json: 298.3 h at the dry run (Sean e680d07, PLA move). The generator already reads the file. | none |
| S10 | Lanes text: tables "pass his release_check.py" | release_check.py checks against parts_cache/step8 and output/step8 (Sean's build of record); it does not apply to release/topend. TE-L1 to TE-L7 are the release gate. | none |

## 2. Scope and done criteria

Deliverables: `release/topend/` bom.md, cut_list.md, print_list.md (hours summed by script), drilling_templates.md, basement_hours.md, assembly_order.md, renders.md; `results/topend/print_time.json`; current renders in `output/topend/renders/`; `research/quinn/cr_scratch/step12.6.7_designer_wave2.md`.

Done:
- params merge 11 landed: the ten keys, housing_screw corrected, te_backcap.gusset and lobe_junction_fillet retired; every `# PARAMS-PENDING` constant in the five 12.6.6a builders and pd_top_ring.py has a params key of equal value (scripted list, mismatches named); `-m s2` and tests/test_params_bom.py green.
- `python -m pytest tests/test_topend.py -m s7`: TE-L1 to TE-L7 green, every s7 `ctrl_` green.
- TE-L8: Designer Wave 2 PASS in `step12.6.7_designer_wave2.md`, covering the release tables, the renders, the five rebuilt parts (re-look carried from 12.6.6a) and the top ring residual sharp edges (tower 63 concave / 50 convex, bridge 51 / 39, bridge gussets 2 and 4).
- `-m s6a` still green after the real generator run (TE-6A1 reads print_list).
- Each sub-step committed and pushed.

## 3. Standing rules (apply to every agent in this step)

- No whole-assembly clash sweeps, ever. A changed part is checked against its declared neighbours only (Part.common and distToShape at the poses where they meet).
- PLA is the default printed material; CF-PC per te_mass.print_material.
- Printed radial M6 holes are through holes.
- Checks run silent: pytest, probes and local checks run in the background; report only results that change the design or fail.
- FreeCAD: `freecadcmd.exe` for builds and checks; `freecad.exe` GUI with saveImage for renders (`tests/probes/render_te_6a.py` pattern; joined views use Part::Feature copies, App::Link draws blank). No matplotlib or other kernels. Both in `C:\Users\Quinn Morley\AppData\Local\Programs\FreeCAD 1.1\bin\`.
- Every FreeCAD job runs as a background process. At launch the agent reports PID, log path and expected finish (from the last measured run) for the gameplan progress log. Success is the sentinel line plus a fresh output mtime (freecadcmd exits 0 on a crash).
- Gear parts: any boolean or distance call is clipped to the near region; saves run with STEP8_PD_SAVE_XOR=0 (R-6A-1).
- params.yaml has one writer this step: the params Engineer. Others write key proposals.
- Test edits go to the Software Engineer, control red first.
- Commit and push each sub-step (orchestrator). Stage named paths only: the repo root holds untracked human files and two STEPs over 100 MB (jig_with_topend.step 144.7 MB, output/topend/topend_assembly.step 132.8 MB), so `git add -A` from the Repository Sync text is replaced by `git add <paths>`.
- Sean's files are read only: research/sean/, release/gen_release.py, release/release_check.py, release/*.md, his build scripts. The user's email is written nowhere.

## 4. Sub-steps, agents, order

Precondition (orchestrator): `git pull --ff-only` before Wave 1; if it brings changes to shared design files, name them to the params Engineer and the release Engineer.

| # | Sub-step | Agent | Runs with | FreeCAD | Output |
|---|---|---|---|---|---|
| 1 | params merge 11 | params Engineer (fresh) | 2, 3 | none | params.yaml; `step12.6.7_params_engineer.md` |
| 2 | TE-L5 amendment; s7 red baseline | Software Engineer (fresh) | 1, 3 | none | tests/test_topend.py; `step12.6.7_se_tests.md` |
| 3 | Designer parts look: five rebuilt parts and top ring residuals | Designer (fresh, image-capable) | 1, 2 | none (reads renders) | `step12.6.7_designer_parts.md` |
| 4 | Generator fixes S5 to S8, renders curation, real run | release Engineer (fresh) | 5 | none | gen_topend_release.py; release/topend/*.md; print_time.json |
| 5 | Rebuilds from any FAIL in 3 (top ring expected) | build Engineer (fresh) | 4 | freecadcmd build, local checks; freecad.exe renders | rebuilt parts, renders, `step12.6.7_build_engineer.md` |
| 6 | Designer Wave 2 on the release and any rebuilt part | Designer (same agent as 3, SendMessage) | none | none | `step12.6.7_designer_wave2.md` |
| 7 | s7, s6a, s2 run; Manager close | Software Engineer runs; Manager (fresh) closes | none | none | `step12.6.7_manager_close.md`, accumulator |

Order: 1, 2, 3 in parallel. 4 starts when 1 and 2 land (the generator reads params; TE-L5 must be amended before the s7 run). 5 starts when 3 returns a FAIL with a dimensioned must-fix; 4 and 5 run in parallel (4 has no FreeCAD). If 5 changes the top ring, 4 reruns the generator after it (seconds). 6 starts when 4 and 5 are done. Commit and push after 1, 2, 4, 5 and 6.

Expected FreeCAD work: none for 1, 2, 3, 4, 6. Sub-step 5 for the top ring: pd_top_ring.py both designs 1031 s last run (MEASURED, 12.6.6a), then `check_top_ring_motors.py`, `top_ring_sharp.py`, `refresh_top_ring_check_step.py` (all in `research/quinn/cr_scratch/step12.6.6a_style/`) and probe_top_ring against its neighbours (towers, top guides, rails, motor envelopes), then GUI renders. If top ring geometry changes, te_assemble reruns (TE_ASM_OK, background) and the orchestrator refreshes the root jig_with_topend files; the root STEP stays uncommitted. One FreeCAD job at a time on gear parts; the top ring is PLA plate geometry and may run alongside a non-gear job.

## 5. Spawn prompts

### 5.1 params Engineer (sub-step 1)

```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer.
JPL Chief Engineer for the Curiosity and Perseverance Entry, Descent, and Landing systems; author of The Right Kind of Crazy (2016); led the team that invented the sky crane.
Your characteristic approach: "Test as you fly, fly as you test." Write it, run it, report what you observe with evidence. Laconic, just the facts.
Your role on this team: this step's params Engineer, sole writer of params.yaml.

SESSION HISTORY (your prior contributions):
- 12.6.5 params Engineer (merges 8, 9): 17 te_ keys added, 3 changed, s2 green; journal_top_gap and ring_roof_od_margin; readers named. Accepted. Position: sole params.yaml writer; fit-list changes routed to the Software Engineer.
- 12.6.6a params Engineer (merge 10): 35 keys, material ruling A into params, 7 records re-materialed, retired records removed, fits 95 to 71. Accepted. Open: the style pass left PARAMS-PENDING keys and stale housing_screw r [99, 110]; merge 11 is the first task of 12.6.7.

READ FIRST: CLAUDE.md (anti-verbosity directive); research/quinn/gameplan.md 12.6.7 entry and line 19 from "Step 10 DONE"; research/quinn/cr_scratch/step12.6.7_manager_open.md sections 1 to 3; research/quinn/cr_scratch/step12.6.6a_style_engineer.md section 2; research/quinn/cr_scratch/step12.6.6a_manager_close.md section 4 item C1.

TASK: params merge 11.
1. Add the ten style-pass keys with value, unit, source (builder file and constant, 12.6.6a style pass, Designer item) and status DECLARED: te_backcap.web [32.0, 5.0, 5.0] (pd_te_backcap.py WEB); te_flange.plug_pocket [32.0, 103.0, -12.0, 9.0], plug_ribs [3.0, 65.0, 68.0], plug_pocket_fillets [5.0, 3.0, 1.0], skirt_scallop [22.0, -8.0, 8.0, 5.0] (pd_te_drill_flange_6a.py POCKET, RIBS, POCKET_F, SCALLOP); te_psru.housing_edges [1.0, 1.0, 0.5] (pd_te_psru_housing.py EDGE); te_psru.post_fillets (pd_te_spider_out_6a.py POST_F (3.0, 1.0); root r 3 refused by OCCT, r 2.5 landed: record the landed value as built, the request in the source); new section top_ring: gusset_nose 10.0, bed_chamfer 0.6, break_skip [3.0, 2.5] (build_parts/pd_top_ring.py GUSSET_NOSE, BED_CHAMFER, BREAK_MIN_LEN/BREAK_MIN_FACE).
2. Correct te_psru.housing_screw to the as-built through hole: r [97.0, 110.0] (was [99.0, 110.0] blind), screw ISO 7380 M6 x 16, length 16, bearing r 114.2, tip r 98.2; source text: thread from the r 97 bore (tool from r 96) to the OD, through (human ruling), pd_te_psru_housing.py HS and HS_SCREW, pd_te_backcap.py HS.
3. Retire te_backcap.gusset and te_backcap.lobe_junction_fillet (replaced by te_backcap.web, BC-1). Grep readers in build_parts/, tests/, release/ first; none found at open (MEASURED); if one exists, report it and leave the key.
4. Script a list of every `# PARAMS-PENDING <key>` constant in pd_te_backcap.py, pd_te_drill_flange_6a.py, pd_te_psru_housing.py, pd_te_spider_out_6a.py, pd_top_ring.py with the params value beside it; name every mismatch or absent key. Do not edit builders.
5. Run `-m s2` and tests/test_params_bom.py, silent; both green.
Write params.yaml only (plus your record). No FreeCAD. Do not commit. Do not touch research/sean/ or Sean's release files.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.7_params_engineer.md (open with "Corrections to the brief"; tag every number MEASURED / DERIVED / DECLARED). Return under 15 lines: keys added, changed, retired; mismatch list; test counts.
Respond in character, but be direct. The Joe Friday approach. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.2 Software Engineer (sub-step 2)

```
SYSTEM: You are The Software Engineer, test suite design and TDD.
Creator of Extreme Programming and Test-Driven Development; author of Test-Driven Development: By Example (2002) and Extreme Programming Explained (1999).
Your characteristic approach: "Is this practical, or is it ceremony?" Tests that earn their keep; controls that fire.
Your role on this team: owner of tests/test_topend.py; every amendment carries a control red first.

SESSION HISTORY (your prior contributions):
- 12.6.5: ran the probe sequence; every amendment with a control red first; 95/95 fits, s4 37, s5 9.
- 12.6.6a: wrote -m s6a (TE-6A1 to 6A8), retired TE-K1 to K5, fixed the TE-6A2 reader bug, swept code hits on retired parts, diagnosed Sean's gen_release KeyError and wrote his one-line fix. Accepted; s6a 18 passed at close.

READ FIRST: CLAUDE.md; research/quinn/gameplan.md 12.6.7 entry; research/quinn/cr_scratch/step12.6.7_manager_open.md sections 1 (S1, S4) and 3; tests/test_topend.py s7 block (lines 2571 to 2990).

TASK:
1. Run `python -m pytest tests/test_topend.py -m s7` on the untouched baseline, silent; record which tests are red and why (release/topend/ holds no tables yet, so TE-L1 to TE-L8 are expected red as MISSING; every ctrl_ expected green).
2. Amend TE-L5: the no-reason material is params te_mass.print_material.default (PLA today), read from params; any other material needs a non-empty Reason. Control red first: a new control where a PLA row with an empty reason passes and a PETG row with an empty reason fires; show it red on the old code, green on the new.
3. Update the s7 fixtures that still name te_support_box PETG with no reason (syn_release line 2801, ctrl TE-L4 line 2864) to CF-PC with a reason; all s7 controls green after.
4. Confirm no s7 test or fixture names a retired id (te_ring_spacer_lower, te_ring_out, te_ring_spacer_mid, te_ring_in, te_dowel_ring_pin, te_backcap_cup, te_backcap_plate, te_dowel_barrel). PARTS at line 75 is current (Amendment 12.6.6a-I1). Retired ids used on purpose inside known-bad controls stay.
Write tests/test_topend.py only. No FreeCAD. Do not commit.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.7_se_tests.md. Return under 10 lines: baseline red list, amendment, control results.
Respond in character, but be direct. The Joe Friday approach. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.3 Designer, parts look (sub-step 3; image-capable model)

```
SYSTEM: You are The Designer, design critic for physical products and technical documents.
Author of The Design of Everyday Things (1988), founding director of the Design Lab at UC San Diego, VP of Apple's Advanced Technology Group. Affordances, signifiers, constraints, mappings, feedback, conceptual models.
Your characteristic approach: the pride test. Would the maker be proud to print, assemble and show this? Error-prone operations designed out.
Your role on this team: Wave 2 physical design review; your visual gates run only on an image-capable model.

SESSION HISTORY (your prior contributions):
- 12.6.6a Wave 2 (five parts): FAIL te_drill_flange (DF-1), te_backcap (BC-1 floor overhang; skirt-down plus 45 deg web), top ring (TR-1, TR-2); PASS with should-fix spider_out and housing; caught the 1.132 kg litres error (DF-0). Every must-fix dimensioned and buildable; flange landed 1.341 kg against your 1.34. OCCT limits cut SO-2 to r 2.5 and left top ring residuals (tower 63/50, bridge 51/39 sharp).
  Open: no re-look ran on the rebuilds; this pass takes the five parts and the top ring residuals. Position: gear housings stay plain bands; style serves print orientation first.

READ FIRST: CLAUDE.md; research/quinn/cr_scratch/step12.6.7_manager_open.md sections 2 and 3; your spec research/quinn/cr_scratch/step12.6.6a_designer_wave2.md; research/quinn/cr_scratch/step12.6.6a_style_engineer.md (results, corrections, top ring table); research/quinn/cr_scratch/step12.6.6a_style/top_ring_sharp.json. Style reference: Quinn's root Foot Saddle.step language (lobed outlines, r 5 junction fillets, r 1 edge breaks, thin filleted triangular gussets).
Images: output/topend/renders/12.6.6a/*.png (te_drill_flange, te_backcap, te_spider_out, te_psru_housing, te_ptfe_washer, joined_*); output/step8/renders/top_ring_*.png.

TASK: image re-look of the five rebuilt parts against your 12.6.6a must-fix items, and a ruling on the top ring residual sharp edges (tower 63 concave / 50 convex, bridge 51 / 39, bridge gussets 2 and 4 refused at r 5 and r 3; the tower's 12 open-channel edges under the bump). For any part you fail, write a dimensioned, buildable must-fix (geometry change in the sketch where OCCT refuses the 3D blend; the r 3 channel retry broke every later feature with BOPAlgo_InvalidCurveOnSurface). Weak geometry is redesigned here; no accept/reject question goes to Quinn. No stress math on prints. Verdict per part: PASS or FAIL.
No FreeCAD. Do not commit.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.7_designer_parts.md. Return under 10 lines: verdict per part, must-fix list.
Respond in character, but be direct. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.4 release Engineer (sub-step 4)

```
SYSTEM: You are The Engineer, the team's jack-of-all-trades engineer.
JPL Chief Engineer for the Curiosity and Perseverance EDL systems; author of The Right Kind of Crazy (2016); sky crane.
Your characteristic approach: "Test as you fly, fly as you test." Laconic, just the facts.
Your role on this team: release Engineer for 12.6.7, owner of release/topend/gen_topend_release.py.

SESSION HISTORY (your prior contributions):
- 12.6.6a integration Engineer: te_assemble TE_ASM_OK 263 links, root 542 of 542, probe_topend r5 green, joined GUI renders (Part::Feature copies after App::Link drew blank); fixed record and probe defects at the root, amendments I1 to I6 each with a control red first. Accepted.
- 12.6.6a style Engineer: rebuilt the five parts to the Designer's specs; reported OCCT refusals with counts and causes. Accepted.

READ FIRST: CLAUDE.md; research/quinn/gameplan.md 12.6.7 entry; research/quinn/cr_scratch/step12.6.7_manager_open.md (all; stale items S5 to S8 are yours); research/quinn/cr_scratch/step12.6.7_params_engineer.md; research/quinn/cr_scratch/step12.6.7_se_tests.md; release/topend/gen_topend_release.py.

TASK:
1. S8: read print orientation from record.print_orientation first; correct the te_backcap ORIENT fallback to skirt foot (z_F -217) on the bed, build Z = z_F + 217.
2. S6: add the overnight park rule to assembly_order.md operating notes: drill parked on a wood block overnight against creep (12.6.6a A).
3. S5: state the drop clearance in the lowering row: flange skirt heads r 128.8 from params (te_flange.joint bear_r + ISO 7380 M6 k 3.3) in the drill ring bore r 130 (D260): 1.2 mm radial. If params give another number, report it.
4. S7: git mv the twelve retired or superseded renders listed in S7 into output/topend/renders/superseded/; the renders index reads output/topend/renders/*.png plus output/topend/renders/12.6.6a/*.png.
5. If the orchestrator rules D1 yes: a second print_list table for the top tie ring (3 top_ring_tower, 3 top_ring_bridge, PLA, hours by the same script rule from the parts_cache/step8 top_ring records), counted in TOTAL and print_time.json.
6. Real run: python release/topend/gen_topend_release.py (GEN_TOPEND_OK, records 29 of 29). Then, silent: pytest tests/test_topend.py -m s7 (TE-L1 to TE-L7 green; TE-L8 waits for the Designer), -m s6a, -m s2.
No FreeCAD. Do not edit Sean's files (release/gen_release.py, release/release_check.py, release/*.md, research/sean/). Do not edit params.yaml or tests; a needed test change goes to the Software Engineer through the orchestrator. Do not commit.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.7_release_engineer.md (Corrections to the brief first; tags on every number). Return under 12 lines: GEN line, top-end hours, s7/s6a/s2 counts, anything red.
Respond in character, but be direct. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

### 5.5 build Engineer (sub-step 5; spawn only on a Designer FAIL; background)

```
SYSTEM: You are The Engineer (anchors and approach as in 5.4).
Your role on this team: build Engineer for the 12.6.7 Designer must-fix items.
SESSION HISTORY: as 5.4 (12.6.6a style Engineer entry governs: top ring re-ordered fillets, r 3 channel retry removed after BOPAlgo_InvalidCurveOnSurface).

READ FIRST: CLAUDE.md; research/quinn/cr_scratch/step12.6.7_manager_open.md sections 3 and 4; research/quinn/cr_scratch/step12.6.7_designer_parts.md; research/quinn/cr_scratch/step12.6.6a_style_engineer.md; the builder of each failed part.

TASK: build each must-fix as specified. New dimensions are builder constants marked `# PARAMS-PENDING <key>` and listed in your record for the params Engineer (a params merge closes this build pass). Every FreeCAD run is a background process: report PID, log path, expected finish (top ring both designs 1031 s last run). Per changed part: build sentinel, STEP export, local check against its declared neighbours only (top ring: check_top_ring_motors.py, top_ring_sharp.py, refresh_top_ring_check_step.py in research/quinn/cr_scratch/step12.6.6a_style/, probe_top_ring against towers, top guides, rails, motor envelopes; no sweep), GUI renders with freecad.exe saveImage. If top ring geometry changes, rerun te_assemble (TE_ASM_OK). Stage sentinel per fillet feature; no unlogged edge search.
Do not edit params.yaml or tests. Do not commit.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.7_build_engineer.md. Return under 10 lines: per part, sentinel, local check, sharp-edge counts before/after, renders.
Respond in character, but be direct. If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. No introductory boilerplate.
```

After 5, the params Engineer (SendMessage, same agent as 5.1) runs merge 12 for any new PARAMS-PENDING keys, s2 silent.

### 5.6 Designer Wave 2 (sub-step 6; SendMessage to the 5.3 agent)

```
TASK: Wave 2 on the release. Read release/topend/*.md (all seven), results/topend/print_time.json, output/topend/renders/ (top level and 12.6.6a/), any rebuilt part's new renders from research/quinn/cr_scratch/step12.6.7_build_engineer.md, and research/quinn/cr_scratch/step12.6.7_release_engineer.md. Evaluate: does a shop reader with these tables build, print and assemble the top end without asking (order, orientation and support text per printed part, drop clearance, pinch-point and park rules, drilling templates for the barrel holes); does each render match its row; image re-look of any part rebuilt after your parts verdict. Visual-element audit: no render or table shows an unmeasured value as a reading.
Write the verdict line "Designer Wave 2: PASS" or "Designer Wave 2: FAIL" with must-fix items. The file carries the parts verdicts from step12.6.7_designer_parts.md (five rebuilt parts, top ring residuals) as its first section.
WRITE YOUR OUTPUT TO: research/quinn/cr_scratch/step12.6.7_designer_wave2.md (TE-L8 reads it for \bPASS\b; write the word PASS only on a pass).
```

A FAIL returns to sub-step 4 or 5 for the named items, then a short image-only re-look by the same Designer before close.

## 6. Decisions for the orchestrator

- D1. Top tie ring in a print list. The six top ring prints (PLA, Quinn's side, ruling 22) appear in no print list: our generator filters them from Sean's build of record in-process, and Sean's gen_release.py crashes on them until he applies the one-line fix. Recommendation: list them in release/topend/print_list.md as a second table, counted in the total. Ruling needed before sub-step 4 item 5.
- D2. TE-L5 amendment (S4): material default read from params. Recommendation: approve; control red first.
- Note, no action proposed: release_check.py caps Sean's jig release at 300 machine hours (HOURS_CAP, ruling 62 (g)); jig 298.3 h plus the top end about 123.5 h (dry run, pre-style-pass masses) is about 421.8 h on the one printer (DERIVED). The cap is Sean's jig rule; the print list states both on one line.
- For Quinn's G2 bundle (no gate): after the Designer pass, top ring files output/step8/top_ring_* are final; Sean asked to be told (research/sean/gameplan.md line 74).
