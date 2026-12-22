# Step 20 gate list for Quinn

Report: `CoreCutterTestJig_Report.docx` and `.pdf` (11 pages). Items 1 to 3 are in your locked text; no agent edits it. Items 4 to 6 are release files that disagree with your QMOD and the report; no release file changes without your request (your rule of 2026-12-16).

## 1. Where the gearbox is (thesis)

- Thesis, last sentence: "The second bevel ring transmits torque to a compound planetary gearbox attached to the inner drill barrel."
- Section 5 (your text): "The gearbox is contained within the back cap, and the bevel-gear flange bolts to the back cap." The next sentence says the ring of each stage attaches to the back cap.
- Release top-end BOM (`release/topend/bom.md` line 59): six M6 screws join the inner barrel to the output spider. No other gearbox part has a fastener to the inner barrel (Systems Engineer, Step 18.3).
- Decision: keep the thesis wording, or change it to place the gearbox in the back cap.
- **Quinn 2026-12-21: CLOSED, keep.** The gearbox attaches to both the back cap and the inner barrel. The thesis names the inner barrel because the gearbox's job is to turn it; Section 5 gives the back-cap attachment. No conflict.

## 2. Gearbox ratio: 16 to 1 or 6 to 1

- Report, Section 5 (your text): "The compound planetary gearbox in the back cap gives the iris drive a gear reduction ratio of 16 (in) to 1 (out)", from a 60-tooth input sun stage (2.667 to 1) and a 20-tooth output sun stage (6 to 1). The sentence after it gives the two stage ratios.
- `release/instrumentation_plan.md` line 43 and the Step 12.1b kinematics: the iris ratio from the sun shaft to the inner barrel is 6. Both suns are one printed part (TB-18, `release/topend/bom.md` line 25), and the input spider (TB-15) has no fastener to the output stage, the inner barrel or the rod. The input carrier turns free, so the 2.667 stage carries no torque. The iris bevel drives the sun shaft through 6 D4 dowels, the iris flange, a D3 cross pin and a 16 A/F hex rod.
- Decision: which ratio the report states. If 6 to 1, the Section 5 sentence and the stage-ratio sentence after it change.

- **Reopened 2026-12-21 (Quinn: the input path).** Ring and pinion 6 to 1 (16:96 bevels). Release gearbox: the iris rod drives TB-18, both suns on one shaft, input carrier free, so 6 to 1 and the input stage idles. 2021 Subaru PSRU (`316 PSRU Project` report P61, P78 to P80, P153): input shaft is part of the input spider, suns locked shaft to shaft; input stage 2.67 speed increase, output stage 6 reduction, 2.247 to 1 net. 16 to 1 needs the stages in series: rod drives the input sun alone, input spider drives the output sun, output spider drives the inner barrel. Decision (Quinn's design): which input path the gearbox uses; the report's 16 to 1 holds only for the series path.

- **Quinn 2026-12-21: DECIDED, 16 to 1 (series path).** The jig needs maximum iris torque (the PSRU needed a slight net reduction). Quinn re-exports the Fusion model with his newest gearbox changes; then the sun shaft is split into an input sun and an output sun, and the input spider is coupled to the output sun. Report text stands (16 to 1). Work queued as Step 22.

## 3. Prusa reference title

- References entry (your text): "Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]." with the prusa3d.com URL.
- The page at that URL (fetched 2026-12-21, loads) names the product "Prusa XL+ Single-Tool". The word "Original" is not in the product name.
- Decision: keep the title, or drop "Original".

## 4. Inner barrel saw length

- Report and QMOD: inner barrel 732.41 mm (report 732.4 mm, Section 5 and Table 1).
- `release/bom.md` line 81 and `release/cut_list.md` line 17: saw 736.91 mm. The value comes from `params.yaml` `te_barrel.in` (12.8 spigot change, 2026-12-15); a release regenerate writes 736.91 mm again.
- Decision: the length to cut the inner tube to. Confirm it before the tube is cut.

- **Quinn 2026-12-21: CLOSED, no action.**

## 5. Other release text that disagrees with the QMOD

- Sled base material: the report and the `release/bom.md` line 30 stock column give 20 mm marine-grade plywood. The note on the same line says "6061 plate", and `ASSEMBLY.md` line 24 says "6061-T6 plate 20", 5.72 kg.
- Power off: `ASSEMBLY.md` lines 58 and 71 and `release/assembly_order.md` lines 78 and 109 say the Tr10x8 leadscrews back-drive and the sled descends onto the rail stops on power loss. The report and your 2026-12-18 ruling: the 100-to-1 lift gearboxes keep the sled in position with the power off.
- Decision: update these release lines to the plywood base and the gearbox stop, or leave the release files as they are.

## 6. Load-cell reaction path under the core holder

- Report (your text, Section 6 and Appendix B; Tables A1 and B1): "A beam load cell on a 50 mm arm under the core holder measures the cut torque". The core holder must turn against the arm for this to work.
- QMOD (export 2026-12-16, read at Step 19.1b): no rotary mount, no 50 mm arm and no load-cell body. The collet holder sits on top of the stem on the 644 mm extrusion of the base T. `release/assembly_order.md` line 111 saddles the collet holder to the stem.
- `release/instrumentation_plan.md` line 67: "The holder rotary mount under the sample holder is in Quinn's Fusion model".
- Decision: confirm that the rotary mount and the 50 mm arm are in your current Fusion model (then a new QMOD export closes this), or name the change to the measurement text.
