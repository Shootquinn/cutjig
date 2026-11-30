# Step 1.5 (d) Systems Engineer inputs to the S6 r1 iteration (P6i-sys)

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p6isys\ (stall.py, stall_dry.log, chains.py, chains_live.txt, chains_dry.txt).

## Corrections to the brief

1. The six link counts are S6-3, S6-4, S6-5, S6-6, S6-7 and S6-9. S6-8 is the column-sway gate and has no chain (MEASURED, dry_s6.log line 17).
2. The stale band text sits in two places in Design Note 37: the A9 item and the 1A addendum. The 2E addendum's capture-lift torque (0.384 / 0.472 N m at W 69.81) is stale for the same reason (P2f2 W 71.32). s3_spec.yaml (wob_max, cap_key) and the S3 r10 and S6 r1 reported items already print the Tr14x3 values (MEASURED). Only the gameplan text is stale.

## 1. Stall and lift table on Tr14x3

Inputs from the live overlay (MEASURED): lead 3, d2 12.5, half angle 15, thread_mu [0.15, 0.20], holding_torque 0.6, stall_torque_up 0.45, count 3, W 71.325 kg (699.70 N), core 10.4 kg. Lead angle 4.3686 deg. F = 2 pi T eta / lead, with eta = tan(lambda) / tan(lambda + atan(mu / cos 15)).

| mu | eta | F at T 0.6 per screw / 3F | 3F + W | F at T 0.45 per screw / 3F | stop load 3F_up - W | static / capture torque |
|---|---|---|---|---|---|---|
| 0.15 | 0.3258 | 409.44 / 1228.32 | 1928.02 | 307.08 / 921.24 | 221.54 | 0.342 / 0.392 N m |
| 0.20 | 0.2653 | 333.33 / 999.98 | 1699.68 | 250.00 / 749.99 | 50.29 | 0.420 / 0.481 N m |

All values DERIVED. Forces in N.

Corrected band (DERIVED):
- stall_up at T 0.45: 749.99 to 921.24 N.
- stall_down at T 0.6: 999.98 to 1228.32 N.
- Quinn's 933 N is 11.76 N above the stall_up top and below the stall_down bottom. It is 3 x 311.33 at mu 0.147, eta 0.3303, T 0.45 on Tr14x3. Mu 0.147 lies below the thread_mu range. 933 N is reached at mu 0.1472.

No check reads 933 N, and no margin moves. The race, the kept parts and S6-5 read 3 F_stall + W (or + ring-side weight) at T 0.6. S3-2 stall_up reads F_up 307.08 (margin 10.34, MEASURED in s3_summary_r10).

Dry run under rule (h):
- **Premise:** stall_up runs at the homing cap, and stall_down runs at the holding torque. The cap_key check and the p5f-B stall-literal clause enforce it. Both are signed at (c).
- **Z:** hand arithmetic equals checks_s3.loads on the live tree to 0.01 N in every cell (stall_dry.log).
- **B:** the same code with d2 10.5 (Tr12x3) gives 846.64 to 1029.54 N and 1128.86 to 1372.72 N, the current A9 text digit for digit. The stale text is the Tr12x3 table.
- **Views:** S3 r10 wob_max and S6 r1 s6_race_fault print the corrected band (wip summaries, MEASURED).

Design Note text for Sean: gameplan items 1 to 3 below. The text records the change and keeps the ruling.

## 2. S6-3 to S6-9 link counts

Counts from the scratch acceptance dry run, recounted from s6_spec.yaml (chains.py; MEASURED):

| Check | Chain | Links | Structure |
|---|---|---|---|
| S6-3 | torque | 27 | main path, long_core / short_core routes |
| S6-4 | weight | 43 | open chain, iris_weight and stabilizer_weight branches, screw_a / screw_b parallels |
| S6-5 | stall_down | 42 | screw_a / screw_b parallels, two core routes |
| S6-6 | stall_up | 10 | single per-screw loop at stop_sleeve_c |
| S6-7 | lateral | 28 | force and moment branches with closes_on |
| S6-9 | iris | 18 | with the spider interface branch |

- All six counts match dry_s6.log and s6_checks_r1.json in the copy.
- The live spec and the dry-copy spec give identical chain lists.
- chain_spec_issues and chain_continuity_issues return no issue on either spec (MEASURED).

Two notes, with no count change:
- (N1) stall_up names stop_sleeve_c only. The key source (jackscrew.stop_sleeve_od: "coaxial with the screw") makes it one sleeve per screw. The 10-link loop is per screw at F_up - W/3 (73.85 / 16.76 N). The a and b sleeves are not named in the spec: no row, no not_drawn entry.
- (N2) In torque and lateral, base_plate|base_frame is face_record (z contact). Shear across it (reaction torque, 100 N lateral) needs the plate-to-frame fastening named. No row or declared text names it. The receiver|base_plate link has its "4 x M5" text; this link has none.

## 3. What the Engineer applies

1. Stall band: no code, spec or record edit. The orchestrator applies items 1 to 3 after Sean.
2. Link counts: none. The counts stand for S6 r1.
3. N1, N2: one declared certifier text each at the next spec edit, which opens no revision:
   - stop sleeves a, b: "one stop_sleeve per screw, a, b by symmetry".
   - base_plate|base_frame: the plate-to-frame fastener, or "declared: shear by <fastener>" once the Designer names it.
   Both texts need a --stale and s6 re-run (rule (i)).

## Gameplan lines to change

1. Design Notes 37, line 909, item A9 (for Sean).
Old:
```
(A9) the S3 load table governs F_stall (1029.54 N at mu 0.15), Quinn's 933 N recorded inside the band;
```
New:
```
(A9) the S3 load table governs F_stall (1029.54 N at mu 0.15 as ruled on Tr12x3; 921.24 N at mu 0.15, T 0.45 on Tr14x3 after 2E), Quinn's 933 N recorded against the band (inside on Tr12x3; 11.76 N above the Tr14x3 stall-up band, Systems Engineer P6i-sys);
```
2. Design Notes 37, line 909, 1A addendum (for Sean).
Old:
```
A9 records the stall band with its T (846.64 to 1029.54 N at T 0.45 for stall_up, Quinn's 933 N inside; 1128.86 to 1372.72 N at T 0.6 for stall_down).
```
New:
```
A9 records the stall band with its T (as ruled on Tr12x3: 846.64 to 1029.54 N at T 0.45 for stall_up, Quinn's 933 N inside; 1128.86 to 1372.72 N at T 0.6 for stall_down; on Tr14x3 after 2E, d2 12.5, lead 3, W 71.32 kg: 749.99 to 921.24 N at T 0.45 for stall_up, Quinn's 933 N 11.76 above its top (his mu 0.147 lies below thread_mu 0.15 to 0.20; 933 N at mu 0.1472); 999.98 to 1228.32 N at T 0.6 for stall_down, 3 F_stall + W 1699.68 to 1928.02 N; no check reads 933 N, no margin moves; Systems Engineer P6i-sys).
```
3. Design Notes 37, line 909, 2E addendum.
Old:
```
capture-lift torque rises (0.384 / 0.472 N m at W 69.81)
```
New:
```
capture-lift torque rises (0.384 / 0.472 N m at W 69.81; 0.392 / 0.481 N m at W 71.32 after P2f2)
```
