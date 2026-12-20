# Step 21 open: motor electrics and instrumentation (Manager, 2026-12-19)

## Scope

Opened by Quinn 2026-12-19. Runs beside the report path (Steps 13 to 20); Step 15 stays on hold for Quinn's outline review. Authority: gameplan Detail 21.

- (a) Motor wiring schematic: FreeCAD drawing of `release/electrical.md` at `output/electrical/wiring_schematic.{pdf,png}`, built by the schematic agent now. Step 21 gives it Wave 2 review (The Designer) against the SC checks. The schematic agent owns `release/electrical.md` and `output/electrical/` until it lands.
- (b) Quinn: "explore the idea of using a DAQ card or something similar to record the increase in power consumption when the iris begins engaging with material so we can calculate the specific energy used for a cut, and have different specific energies for different compressive strength cores." Deliverable: `release/instrumentation_plan.md`.
- Seed for (b): `research/quinn/daq_specific_energy.md`, orchestrator draft written outside the process. It is the red baseline for the test plan and an input to Wave 1. Nothing in it is accepted.
- Cores are precast and belong to another team's report. The plan defines the measurement; core UCS values in it are placeholders for signal sizing, tagged ASSUMED.

## Open questions the seed leaves for Wave 1

1. Whether 36 V supply power of a DM556 group tracks shaft load, and by how much against its copper and driver loss (Motor Designer).
2. The power split and sign between the drill and iris groups through the PSRU; a back-driven group returns or dissipates energy, which changes how two shunts on one supply sum (Motor Designer).
3. Direct reaction-torque measurement at the core holder with a beam load cell on hand, as an alternative or cross-check to the electrical route (Motor Designer rules).
4. Cut area when the core fractures before the blades meet (Space Resources Engineer).
5. Teale (1965) was found in drilling; what transfers to iris severing, with primary sources (Space Resources Engineer).

## TDD precondition

- Test plan: The Software Engineer writes and signs `step21_software_engineer_test_plan.md` before Wave 1 opens. 25 to 40 tests, red-first on the seed note, controls on scripted checks only. It carries the SC group for the schematic.
- Outline: at integration, The Engineer writes one topic sentence per paragraph of the plan; The Software Engineer checks it against the suite in one pass before the plan is written. Minutes, no validation script.
- Writing wave: skipped. The plan is an engineering document for Quinn in reporting-copy register. `scripts/check_plain_order.py` runs on the final text; every FLAG is fixed or kept with a reason.

## Wave order

| Sub-step | Who | Runs with | Prompt | Output |
|---|---|---|---|---|
| 21.1 | The Software Engineer | alone | `step21_prompt_software_engineer.md` | `step21_software_engineer_test_plan.md` |
| 21.2 | The Motor Designer | parallel with SRE | `step21_prompt_motor_designer.md` | `step21_motor_designer_measurement.md` |
| 21.2 | The Space Resources Engineer | parallel with MD | `step21_prompt_space_resources_engineer.md` | `step21_space_resources_engineer_method.md` |
| 21.2a | Summary agents (Sonnet), one per READ source | parallel | md-summary-chat-prompt.md | `context/literature/` |
| 21.3 | The Engineer | after 21.2 | written at 21.3 from Wave 1 outputs | outline, then `release/instrumentation_plan.md`, plain-order report; electrical.md and schematic change if the plan changes the 36 V feeds |
| 21.4 | The Systems Engineer | parallel | `step21_prompt_systems_engineer.md` | `step21_systems_engineer_review.md` |
| 21.4 | The Fact-Checker | parallel | `step21_prompt_fact_checker.md` | `step21_fact_checker_review.md` |
| 21.4 | The Designer (image-capable) | parallel, once the schematic exists | `step21_prompt_designer.md` | `step21_designer_schematic_review.md` |
| 21.5 | The Engineer, then The Manager | after 21.4 | at close | revisions, `step21_manager_close.md` |

The Designer's schematic review depends only on the schematic and the SC checks, so it can run as soon as 21.1 is signed and the schematic files exist. The Engineer's 21.3 prompt is written after Wave 1 returns because its content depends on the Motor Designer's ruling.

## Done criteria

1. `release/instrumentation_plan.md` exists; every IP test in the signed plan passes, manual tests with evidence recorded.
2. The plan states, each with tagged inputs and sources: cut power and energy against group baseline power; the drill and iris power split and signs; sensor resolution margin over the smallest cut signal as a number; the sensing route ruled (electrical, reaction torque or both) with the reason; reduction equations with units and the cut-area measurement; the specific energy to UCS relation with primary sources and its transfer limits; the per-core run sequence; the parts list.
3. Each primary source the plan uses has a summary in `context/literature/`.
4. Feed topology change, if any, is in `release/electrical.md` and drawn on the schematic; otherwise the plan states "none".
5. Schematic: The Designer PASS with the image gate run; every SC test passes.
6. The Fact-Checker SIGNED; The Systems Engineer SIGN; every finding closed in its owner file.
7. `check_plain_order.py` report exists for the plan, every FLAG fixed or kept with a reason.
8. Accumulator entries written at close. Check budget: minutes per check, no probes, no stress math.

## Decisions only Quinn can make

None.
