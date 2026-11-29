# Step 12.1 Manager close (12.1a and 12.1b) (The Manager, 2026-11-29)

Rulings R1 to R15 (`step12.1a_orch_rulings.md`). Step gates waived by the human for this close (R13 short form).

## Verdict

**READY for Sean.** Configuration (A) top end, bevels, race, PSRU to the output spider (R14) and back cap are feasible with three added fixes: the adjustable-roller stabilizer ring (R12), hardened steel race insert rings, and the deepened hex socket in the CF-PC sun shaft (R15). Check run `step12.1b_check_results.md` signed PASS WITH FIXES; 31 of 31 controls fire. Gating basis (b) 0.570 against 1.29; basis (a) 0.0498 against 0.047, reported only (R10).

## Produced

- `research/quinn/step12.1_feasibility.md` (verdict, numbers for Sean, 1000 N disposition, sketch effects)
- `cr_scratch/step12.1a_s6_handoff.md`; `step12.1a_fit_r6.md`, `step12.1a_loftsman_gears_race_r6.md`, `step12.1a_motor_designer_recheck_r6.md`, `step12.1a_check_results.md` and their script folders
- `cr_scratch/step12.1b_manager_open.md`, `step12.1b_test_plan.md`
- `cr_scratch/step12.1b_motor_designer_kinematics.md` (`step12.1b_motor/`)
- `cr_scratch/step12.1b_engineer_loads.md` (`step12.1b_loads/`)
- `cr_scratch/step12.1b_engineer_back_cap.md` (`step12.1b_back_cap/`, `back_cap_section.png`, YZ)
- `cr_scratch/step12.1b_loftsman_materials.md` (`step12.1b_loftsman/`)
- `cr_scratch/step12.1b_check_results.md` (`step12.1b_check/`), Software Engineer sign-off in file
- `cr_scratch/step12.1a_orch_rulings.md` (R1 to R15)

## Open items carried

| # | Item | Owner |
|---|---|---|
| 1 | Stabilizer ring hanger, about 750 mm from the support ring to z_F -840, >= 22.5 N/µm; then re-run the fit and T12a-4/-11/-18 | Sean (S2/S6) |
| 2 | Guide-rod lateral compliance 1.16 to 4.62 mm at 100 N against the 0.79 basis (b) allowance | Sean (S2) |
| 3 | Hex socket at 22.1 engagement, rod 81.24: T12a-22 re-run on the new rod length | Sean |
| 4 | 1000 N retirement edits across params overlay, Design Notes, ASSEMBLY.md and Sean S3 rows (feasibility table); overlay yaml not written (Wave 2 cut) | Sean (his files); Quinn (Quinn gameplan rows) |
| 5 | Basis (a) 0.0498 against 0.047: accept as reported, or hold band roundness plus roller residual <= 0.017 | Quinn |
| 6 | Feasibility file stabilizer row reads (a) 0.044, (b) 0.559, chain 1.012; signed values are 0.0498, 0.570, 1.023 | Quinn (orchestrator edit) |
| 7 | Orientation look at the section PNG: not recorded in the feasibility file | Quinn |

## System problems and process fixes

The orchestrator's R1 in 12.1a put a superseded geometry into every 12.1a prompt; the team built on it and the step re-ran on the R6/R7 stack. Fix: before any spawn, the Manager diffs each ruling against the latest human-declared geometry and the open lists the governing revision by name. Scope drifted into the iris, the NEMA 17 driver hardware and the socket tilt terms; each needed a human ruling (R12 to R14) to pull back. Fix: the Manager open states the project boundary (output spider) and the excluded item classes (driver, current, on-hand hardware) as a standing-facts block copied into every prompt and test plan. The 12.1b plan was sized at 14 rows with Wave 2, a cross-review and a separate full run; R13 cut it to 7. Fix: size each sub-step plan to the deliverable the receiver needs (Sean's handoff) and list optional reviews as add-ons the human opts into.
