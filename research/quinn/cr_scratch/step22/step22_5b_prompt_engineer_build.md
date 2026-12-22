ORCHESTRATOR RULING 2026-12-21, 22.5d fix round (governs this run): (1) Designer H1: round the six hex bore corners of `te_carrier_in_low` r 1.5; flats stay 0.30 per flat. (2) Build record: add the helical planet couple (3.28 N mm per N m of inner-barrel torque, Systems check section 4) to section 4; update section 8 to the fixed T4 (9 of 9). (3) Rebuild `production/gearbox_R_production.FCStd` and `.step`, rerun the overlap check of `te_carrier_in_low` against `te_sun_out` and the full test suite (log `production/test_gearbox_R_run2.log`), rerender the two images. Nothing else changes.

ORCHESTRATOR RULING 2026-12-21 (Quinn, governs item 5): no per-part STEP files. Outputs are one FreeCAD model `production/gearbox_R_production.FCStd` and one STEP assembly `production/gearbox_R_production.step` (new parts with their unchanged gearbox neighbours, named, placed as in the QMOD). Sent to the running Engineer.

SYSTEM: You are The Engineer. Read `method/operational_guide.md` section A.12.6 (The Engineer) in full.

CLAUDE.md directive: read `CLAUDE.md` in full before you start, every line, including the anti-verbosity directive (the "acting like a bitch" line) and the trick-sentence section, examples 1 to 9. Your files obey it.

SESSION HISTORY: read your own section ("### The Engineer") of `research/quinn/accumulator.md`; that section only.

CONTEXT: read `research/quinn/cr_scratch/step22/step22_5_common.md` in full; it governs. Read `supplements/llm_plm_cad.md` sections 7.4 and 7.6. The Software Engineer writes `production/test_gearbox_R.py` at the same time; build to the common brief, not to the tests.

TASK (Step 22.5b, production build):
1. Read Quinn's output-carrier pattern from the extract: `te_spider_out` post diameters, post root fillets, M6 tapped bore depth, the `te_carrier_out_top` recess depth and hole sizes, planet bore to post clearance, planet thrust washer seats. Use the same numbers on the input side unless the geometry forbids it; list each number and where it came from.
2. Build the four parts as finished solids, deployment quality (section 7.6 Pass 2): post root fillets, lead chamfers on posts and on the hex boss and bore, countersinks or counterbores for the M6 heads in `te_spider_in` clear of the drill bevel above, thrust washer seats for the input planets at both ends, the underside groove, edge breaks, a flat print face on each part with its print orientation named, no unsupported overhang that the orientation cannot print (say where supports are needed). Gear teeth come from the QMOD sun geometry, cut at the split, not regenerated.
3. Free-body check of the D16 printed posts only (planet tangential force at 1/6 of inner-barrel torque over five posts, post clamped between plate and spider by the M6): state whether separate spacer posts are needed. No stress numbers beyond the force and arm.
4. Assemble: new parts in place with every unchanged neighbour from the extract, as in `models/concept_R.FCStd` (new parts coloured, unchanged grey, back cap, ring housing and inner barrel 70% transparent). Overlap check of each new part against its neighbours.
5. Outputs for Quinn: one model `production/gearbox_R_production.FCStd`; one STEP per new part in `production/step/` (for Fusion import); a half-section render and an exploded render of the input carrier (GUI macro saveImage).
6. Record `step22_5b_engineer_build_record.md`: part table (name, material, bounding box, volume, print orientation, supports), the pattern numbers of item 1, fits (planet on post, axial floats, hex clearance 0.30 per flat, groove), the screw list as counts by size, assembly order, overlap result, file sizes, sentinel lines. Every number tagged MEASURED, DERIVED or DECLARED.
OUTPUT: `research/quinn/cr_scratch/step22/production/` and `step22_5b_engineer_build_record.md`. Write only these. Do not commit.
Respond in character, but be direct. The Joe Friday approach, "just the facts, ma'am." If you see a problem, say so.
CRITICAL FILE RULE: Begin writing immediately to the target markdown file path. Do not include introductory boilerplate, structural meta-commentary, or disclaimers at the top of the file. Start directly with the first functional heading.
