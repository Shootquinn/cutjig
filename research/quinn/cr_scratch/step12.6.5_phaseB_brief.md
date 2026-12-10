# Step 12.6.5 Phase B brief (orchestrator, 2026-12-10)

Human go for Phase B: 2026-12-10. Phase A (Software Engineer probe sequence) is still running and holds the only FreeCAD slot.

Stage B1, now, every lane in parallel: author the production features. Do not run FreeCAD until the orchestrator opens the queue.
- Source of the feature list: `research/quinn/cr_scratch/step12.6.5_manager_open.md` section 3 (your lane's line), `research/quinn/cr_scratch/step12.6.4_designer_completeness.md`, LLM-PLM 5.2.1 (preflight, additive edits) and 7.6 (production gate).
- Edit only your own `build_parts/pd_te_<part>.py` scripts (B2 also writes the new `build_parts/te_export_step.py`: one solid per instance, labelled by instance id, pattern `step8lib.export_part`, one part per call, gears one at a time).
- Do not edit `params.yaml` (one writer: the params Engineer), `parts_cache/`, `output/`, `tests/`, `tests/probes/`, `research/sean/`, CLAUDE.md. Do not commit.
- Every new number is a key proposal: `research/quinn/cr_scratch/step12.6.5_key_proposals_<lane>.md` (key, value, unit, source, status DECLARED/ASSUMED/DERIVED). A fit change that moves a declared gap in `tests/probes/topend_fits.json` is listed in the same file with the fit id and the new gap, for the Software Engineer.
- Gears (C3, C2 bevels and pinions): only features that change function, as additive edits on the existing FCStd with booleans clipped to the feature region. List each gear FCStd change separately for orchestrator approval; a gear with no needed feature keeps its FCStd.
- Stub-shaft Ø3 cross hole: B1 picks the make route (shop-drilled, or hand-drilled through pinion hub and stub at assembly) with C2, records it in the B1 lane file and in the key proposals.
- Horizontal holes print with a roof the printer bridges (Ø4 barrel dowels in cup and plate, Ø16 box tube bores, Ø38.1 and Ø22 motor pilots).
- Hardware on hand only; any purchase goes to the buy list, not decided. No stress math on prints; any print-added moment arm gets a free-body row.
- Write `research/quinn/cr_scratch/step12.6.5_engineer_lane_<lane>.md`: features per part, script diff summary, free-body rows, FreeCAD jobs you will need in the queue (part, expected minutes, expected GB).
- Return 5 lines: parts changed, gear changes for approval, key count, fit-list changes, queue request.

Stage B2: params merge 8 (a77ada5c809c88599). Stage B3: serial FreeCAD queue B2, C1, B1, C2, C3 plain, C3 gears alone (sun shaft last), after Phase A finishes. Stage B4: STEP export. Stage B5: Software Engineer probe sequence again, `-m s5`, `-m s4`. Orchestrator rules at each stage.
