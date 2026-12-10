# Message to Sean (Quinn, 2026-12-10)

Sean, top-end status and three items for your side.

**Your three 8.6 changes are approved** (columns at R 311 on the 1540 columns; upper park 953.00, stroke 630.16; load cell group 41 mm outboard). Approved 2026-12-09.

**Where 12.6 is.** Every top-end part is modelled (35 part types, 291 instances, `parts_cache/topend/`), the Designer completeness pass is PASS, and the next sub-step is 12.6.5 (production builds and STEP export). A self-contained FCStd of the top end is at the repo root: `drill_topend_assembly.FCStd` (z_F, no links). The support boxes bolt to your existing lobe holes (4 x Ø6.6 at [238, ±25], [252, ±25]); no new holes in drill_ring.

1. **F-23 handover.** `output/topend/topend_assembly.step` comes from my 12.6.6 (after 12.6.5). F-23 stays RED until then. Until it lands, keep your sweep on the 12.4 solids.
2. **W (your F18).** The modelled top-end parts total 11.10 kg (sum of `mass_kg` over `parts_cache/topend/*.json`, printed and steel parts, motors and fasteners excluded). Motor weights follow from my weighing. Re-roll W from the records when you next run it.
3. **Overlap tolerance.** My join and clash sweep against your parts fails at 0.01 mm3 (LLM-PLM 7.4). Your suite uses 1.0 mm3 (`overlap_rules.TOL`, ASSUMED). A pair between 0.01 and 1.0 mm3 will fail on my side and pass on yours; I will name any such pair to you.

Do not edit the `te_` block of params.yaml or `parts_cache/topend/`, `output/topend/`.
