# Step 2 lift decision record (fixture: Z, consistent with S1 r14, S2 r14, S3 r12, S4 r6, S6 r5)

Fixture for step2_check.py controls. Rows other than R2-1, R2-4, R2-6, R2-7 carry placeholder owners; values quoted from the accepted records named in section 2.

## 1 Decision table

| ID | Item | Options | Choice | Reason | Sketch revision | Check ID or source | Owner | Due | Quinn |
|---|---|---|---|---|---|---|---|---|---|
| R2-1 | Sync and step-loss handling | belt link; single controller | one controller, three drivers, home switch per screw at park; no belt | Design Notes 31 | S3 r12 | S3 sync_callout | | | no |
| R2-2 | Anchoring and top guide | fixed pair; floating | fixed anchor pair, radial top guide | Design Notes 31 | S3 r12 | S3-2 | | | no |
| R2-3 | Nut mounting | rigid; floating | floating nut, K 0.7 | Design Notes 31 | S3 r12 | S3-2 | | | no |
| R2-4 | Ring guidance | rails; rods | HGR15 rail rail_c, HGH15CA carriage carriage_c on ring ear ring_ear_c | Design Note 37 B2 | S6 r5 | S6-3, S6-7 | | | no |
| R2-5 | Drill weight and stall-fault path | | | fixture | S6 r5 | S6-4, S6-5 | fixture owner | 2.R | yes |
| R2-6 | Screw size and vendor length | Tr12x3; Tr14x3 | Tr14x3, single start | Design Note 37 addendum 2E | S3 r12 | S3-2 | | | no |
| R2-7 | Motors | | on hand: NEMA 17 x 6, NEMA 23 x 3 | Design Note 45 item 6 | S3 r12, S6 r5 | specs | | | yes |
| R2-8 | Lift speed, feed and pull-out | | | fixture | S3 r12 | RPT lift_pullout | fixture owner | STOP S2-A | yes |
| R2-9 | F_bind | | 300 N | Design Note 45 item 6 | S3 r12 | S3-2 | | | no |
| R2-10 | Descent end | | | fixture | S1 r14 | fixture | fixture owner | STOP S2-A | yes |
| R2-11 | Power-off hold | | | fixture | S3 r12 | RPT backdrive | fixture owner | STOP S2-A | yes |
| R2-12 | Bolt-down or footprint | | | fixture | S1 r14, S2 r14 | fixture | fixture owner | STOP S2-A | no |
| R2-13 | Base carries the stall-down reaction | | | fixture | S4 r6 | fixture | Quinn | Step 3 | yes |
| R2-14 | Stabilizer hanger | | | fixture | S6 r5 | S6-8 | fixture owner | 2.R | no |
| R2-15 | Guards and operator | | | fixture | | fixture | fixture owner | Step 4 | no |
| R2-16 | Statuses set at Step 2 | | | fixture | | fixture | fixture owner | Step 4 | yes |
| R2-17 | Carried small items | | | fixture | | fixture | fixture owner | Step 4 | no |

## 2 Cited values

| Quantity | Value | Record | Field |
|---|---|---|---|
| S3-2 least buckling margin | 6.245 | s3_checks_r12.json | checks[S3-2].measured |
| P_cr, floating | 3175.6 N | s3_checks_r12.json | pcr_margin:P_cr |
| Required pull-out | 0.481 N m | s3_checks_r12.json | lift_pullout:required pull-out |
| S6-8 lateral term | 0.2632 | s6_checks_r5.json | checks[S6-8].measured |
| Tip force at the COM, park to capture_end | 364 to 582 N | s1_mass_report_r14.json | *.tip_force_at_com_N |
| Lift stroke | 775 mm | s1_checks_r14.json | reported.lift_stroke_mm |
| Collar top | 159.84 | s1_checks_r14.json | keys_read.stop.collar_top_z.value |

## 3 Step (i) consequences

none (fixture)

## 4 Quinn-dependent rows

none (fixture)

## 5 Gameplan lines to change

none
