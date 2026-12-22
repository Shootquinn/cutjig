# Step 22.5 common brief: production build of concept R (proposal, not approved)

Status (Quinn 2026-12-21): "we aren't approving this change yet but i want to see the production ready build before i review it." Every output is a proposal. Do not edit `CUT JIG - QMOD.step`, `params.yaml`, `release/`, `build_parts/`, `ASSEMBLY.md` or any report file. Write only in `research/quinn/cr_scratch/step22/production/` and the record file your brief names. Do not commit.

Method: `supplements/llm_plm_cad.md` section 7.6, Pass 2 production build (Pass 1 was 22.1 to 22.3), and section 7.4 for the overlap check; `method/tdd_method.md` (tests before build).

Goal: iris gearbox 16 to 1 by the series path. The 16 mm hex rod drives the 60T input sun alone; input stage 60/20/100, ring fixed; the input carrier drives the 20T output sun; output stage 20/40/100, ring fixed; the output spider turns the inner barrel.

Sources: intake `step22_engineer_intake.md`; recommendation `step22_systems_recommendations.md`; concept model `models/concept_R.FCStd` and its record `step22_engineer_models.md`; top-end extract of Quinn's 2026-12-21 QMOD at `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.FCStd` (33 MB; the authority for every existing part).

Quinn's rulings (binding):
1. Fixed, printed, never changed: back cap, drill flange and bevel, iris flange and iris bevel. Also unchanged: ring housing, rod section (16 mm A/F hex; rod length is free), tooth counts, module, helix, both planets sets, the whole output stage (`te_spider_out`, `te_carrier_out_top`), inner barrel.
2. No dowel pins. Quinn removed the pins from his model by hand and uses M6 threads and bolts everywhere. Concept R's five D16 x 45 pins and their plate pockets are dropped. Build the input carrier in the pattern of his output carrier: planets on printed posts integral with a plate, M6 tapped in the posts, the opposite plate with shallow post recesses and M6 screws (read `te_spider_out` posts and `te_carrier_out_top` recesses in the extract for the pattern and its numbers).
3. Backlash is wanted. The 40 A/F hex between the lower plate and the output sun keeps 0.30 mm clearance per flat.
4. The sun nose rides on the output spider cone as a conical bushing (0.17 mm gap by design). The M6 tie screw is snugged and backed off to spin free. Do not report these, or any bench item (hole sizes for a screw, screw head choice, how tight to set a screw).
5. Materials: CF-PC for gears and the carrier parts in the torque path; PTFE washers from the 1.0 sheet. Prusa XL bed, 360 mm; round parts may use the full bed. No metal inserts. No stress math on prints: a free-body check only where a print gains a moment arm.
6. FreeCAD only (geometry and images; GUI macro saveImage). Check budget: minutes. Overlap check of each new part against its neighbours only.

Parts of the proposal (names fixed):
- `te_sun_in`: `te_sun_shaft` geometry above z 1776.19 (60T, hub, journal, 16 A/F socket).
- `te_sun_out`: `te_sun_shaft` geometry below the split (nose, cone, 20T, M6 tie bore) plus the 40 A/F hex boss up into the plate.
- `te_carrier_in_low`: lower plate in the band z 1767.29 to 1774.99, on the `te_sun_out` shoulder, 40 A/F hex bore, five integral D16 planet posts at r 80 on the planet angles with M6 tapped bores, underside groove r 53.5 to 66.5 x 3.6 deep for the screw heads at r 60.
- `te_spider_in`: the QMOD input spider with the dowel holes replaced by post recesses and M6 clearance holes with countersinks or counterbores on the post angles.
- PTFE D60 x 1.0 under the input sun. `te_planet_pin_in` x5, `te_retainer_in` x5 and their M4 screws removed.
The planet posts are the cage posts. Add separate spacer posts between the planets only if the free-body check of the D16 posts calls for it; say why.
