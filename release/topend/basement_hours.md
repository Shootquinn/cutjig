# Basement hours, top end (Step 12.6.7)

Every top-end operation with minutes. Rates are Sean's (release/basement_hours.md, ASSUMED); counts are DERIVED from the cut list, the drilling templates and the assembly order. Printer machine hours are in print_list.md, not here.

## Rates

| Id | Cache part | Operation | Rate (ASSUMED) |
|---|---|---|---|
| RT-01 |  | hacksaw cut, small section (<= 40 x 12, rod, pipe, strip) | 4 min per cut |
| RT-02 |  | drill press hole up to D9 | 2 min each including mark, clamp and chamfer |
| RT-03 |  | hand tap M2.5 to M6 / M8 | 3 / 4 min each |
| RT-04 |  | deburr and file per part | 3 min |
| RT-05 |  | print set-up and removal | 20 min per print job |
| RT-06 |  | assembly | per step, minutes in the Operations table |

## Operations

| Id | Cache part | Process | Operation | Qty | Min each | Total min | Phase |
|---|---|---|---|---|---|---|---|
| TO-01 | te_stub_shaft | saw | cut 93.11 from ground D12 rod, file ends | 6 | 7 | 42 | parts |
| TO-02 | te_rod | saw | cut 81.24 from 16 A/F hex, file ends | 1 | 7 | 7 | parts |
| TO-03 | te_ptfe_washer | knife | cut discs from PTFE sheet, 3 washers plus the tie washer (5 min each, ASSUMED) | 4 | 5 | 20 | parts |
| TO-04 | te_retainer_in | saw | cut D22 disc from 2 mm steel plate, file round (ASSUMED 10 min) | 5 | 10 | 50 | parts |
| TO-05 | te_retainer_in | drill | D4.5 centre hole | 5 | 2 | 10 | parts |
| TO-06 | te_rod | drill | D3 cross hole | 1 | 2 | 2 | parts |
| TO-07 | te_planet_pin_in | drill | tap drill 3.3, 10 deep | 5 | 2 | 10 | parts |
| TO-08 | te_planet_pin_in | tap | hand tap M4 x 10 | 5 | 3 | 15 | parts |
| TO-09 | te_stub_shaft | drill | D3 cross hole through the pinion hub at assembly | 6 | 2 | 12 | parts |
| TO-10 | outer_barrel | drill | C1 hole: D4.2 pilot through the outer barrel drill guide r2 (print of the repo-root file `DRILL GUIDE r2.step`, PLA, lip down on the bed, no supports): bore D153.0 slid over the outer barrel until the tube end touches the 2.0 lip (stop face, ID D140), 12 x D4.2 guide holes at 30 deg on the row 69.93 below the tube end, opened to D6.4 | 12 | 4 | 48 | parts |
| TO-11 | inner_barrel | drill | C2 hole: D4.2 pilot through the inner barrel drill guide (`INNER DRILL GUIDE.step`), opened to D6.4 | 6 | 4 | 24 | parts |
| TO-12 | print_list.md | print | print set-up and removal, one job per printed instance (top end and top tie ring) | 26 | 20 | 520 | parts |
| TO-13 | te_backcap outer_barrel te_fast | assembly | step 1 | 1 | 20 | 20 | assembly |
| TO-14 | inner_barrel | assembly | step 2 | 1 | 5 | 5 | assembly |
| TO-15 | te_ptfe_washer | assembly | step 3 | 1 | 3 | 3 | assembly |
| TO-16 | te_spider_out te_planet_pin_out te_thrust_washer te_planet_out te_carrier_out_top te_sun_shaft te_fast | assembly | step 4 | 1 | 30 | 30 | assembly |
| TO-17 | te_spider_out inner_barrel te_fast | assembly | step 5 | 1 | 20 | 20 | assembly |
| TO-18 | te_psru_housing te_fast | assembly | step 6 | 1 | 20 | 20 | assembly |
| TO-19 | te_spider_in te_sun_bushing_upper te_planet_pin_in te_thrust_washer te_planet_in te_retainer_in te_fast | assembly | step 7 | 1 | 30 | 30 | assembly |
| TO-20 | te_spider_in te_ptfe_washer | assembly | step 8 | 1 | 15 | 15 | assembly |
| TO-21 | te_ptfe_washer | assembly | step 9 | 1 | 3 | 3 | assembly |
| TO-22 | te_drill_flange te_fast | assembly | step 10 | 1 | 20 | 20 | assembly |
| TO-23 | te_bushing te_support_box | assembly | step 11 | 1 | 15 | 15 | assembly |
| TO-24 | te_support_box te_fastener_heads te_fast | assembly | step 12 | 1 | 30 | 30 | assembly |
| TO-25 | te_pinion_drill te_stub_shaft te_pinion.cross_pin | assembly | step 13 | 1 | 40 | 40 | assembly |
| TO-26 | te_race_ball te_iris_bevel | assembly | step 14 | 1 | 20 | 20 | assembly |
| TO-27 | te_drill_flange te_iris_bevel te_backcap | assembly | step 15 | 1 | 20 | 20 | assembly |
| TO-28 | te_pinion_iris te_stub_shaft | assembly | step 16 | 1 | 40 | 40 | assembly |
| TO-29 | te_rod te_cross_pin te_dowel_iris_flange te_iris_flange | assembly | step 17 | 1 | 20 | 20 | assembly |
| TO-30 | te_jaw_coupling | assembly | step 18 | 1 | 15 | 15 | assembly |
| TO-31 | te_motor_envelope te_jaw_coupling te_fast | assembly | step 19 | 1 | 40 | 40 | assembly |

Top-end basement total 1166 min (19.4 h).
