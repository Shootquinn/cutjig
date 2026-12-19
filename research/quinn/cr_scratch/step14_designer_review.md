# Step 14 Designer structure review: report_outline.md

Date 2026-12-18. Reader: technically cognizant technology executive, little time (Q-R1). Register: clipped engineer. Sources: gameplan.md Document Structure and Detail 14, Q-R1 to Q-R9, structure.md, style.md, report_test_plan.md.

## Verdict: PASS (after the fixes below, applied to report_outline.md)

## Structure

- Lead first. P1.1 states what the jig does; P1.2 names the eight subsystems; P1.3 to P1.8 give the stand, lift, drill drive, iris drive and build basis on page 1 (TH-01, TH-02, SUM-01 to SUM-03, WD-C2).
- Section order follows the cut cycle: stand (clamp), frame, linear motion system, sled (descend), top end (rotate), PSRU and iris drive (close the iris), drill barrels, then analysis, fabrication and resolution. Each section opens on what the subsystem does before any dimension (AU-01).
- Hourglass and spiral. P12.2 names the same eight subsystems as P1.2 and returns to P1.1's claim; the last sentence is a design fact (TH-03, RES-01, RES-02).
- Q-R8 rule. Zero hedges, out-of-scope lists or statements of work not done. P3.3 "undrilled" stays: FR-02 requires "columns carry no drilled holes" as a design property.

## Fixes

| ID | Defect | Fix |
|---|---|---|
| P1.2 | Subsystem list order differed from section order | Reordered to section order |
| P12.2 | Same | Reordered to match P1.2 |
| P1.5 | Two claims; sled "carries the drill on rails" misreads | Jackscrews raise and lower the sled and drill on three HGR15 rails |
| P1.7 | "which" bound to the back cap; reader read it twice | Motors close the iris by turning the inner barrel against the outer barrel through the bevel ring and PSRU |
| P2.5 | Two claims | Stand lifts out of two printed saddle halves without tools |
| P3.2 | Read twice; list of parts as subject | The frame is a base, three columns and three top bars |
| P4.6 | Two claims joined by "and" | One event: jackscrews back-drive at power off and lower the sled onto the stops |
| P5.2 | "rides the guide rails on the rail-block brackets" misreads | Ring carries the rail-block brackets, three lead nuts and three V-wheels (DL-01 wording) |
| P6.5 | Two claims | Stub shafts carry the drill's weight in bronze bushings |
| P7.5 | Reads as if the M6 screws print with the spider | Spider prints with its pins and takes M6 screws at the planet attachments |
| P7.6 | Two claims | Gears print in CF-PC and run on PTFE thrust washers |
| P8.2 | Two claims | Turning the inner barrel against the outer opens and closes the iris at their tip ends (IR-01) |
| P8.5 | Cause and effect joined by "and" | "so" |
| P9.2 | "6.00 in OD outside and 5.5 in OD inside" | Outer and inner barrels, 6.00 in and 5.5 in OD, 1/8 in wall, PTFE sleeve between |
| P9.4 | Two claims | Printed tooling prepares both barrels, drill guides for holes, two saw cut jigs for length |
| P10.2 | Opened on the figure, claim buried | Claim first: the cone converts axial force to radial grip, as the free-body diagram shows |
| P10.3 | Self-lock condition implied | States tan 10 degrees, 0.176, is below 0.25 |
| P10.5 | Stage order unstated | Input and output stages named |
| P11.2 | Five clauses | One materials sentence by part |
| P12.1 | "from X to Y, Z and W" broke the sequence | Stand clamps, sled lowers the spinning drill, iris closes, sled lifts the core out |

## Checks after the fixes

- `validate_outline.py report_test_plan.md report_outline.md`: 149 tests, 62 paragraphs, 12 sections; orphan tests 0, orphan paragraphs 0, number-to-fact problems 0, detector hits 0; 9 controls PASS; exit 0.
- `check_plain_order.py`: FLAG total 0.
- `check_outline_openers.py` (PQ-15 PUNCT): FLAG total 0.
- Every `covers:` and `facts:` comment is unchanged.

`step14/cold_read_input.txt` holds the pre-fix sentences. The fixes change wording only, and every cold-read answer keeps its sentence.
