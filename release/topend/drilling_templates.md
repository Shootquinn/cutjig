# Drilling templates, top end (Step 12.6.7)

Ring holes are in the lobe frame: R from the jig axis, T tangential from the lobe radial, the same pattern at each lobe. The 12.6.2 box bolt choice (F2 option (ii), te_box.pad_r_out 262) uses Sean's four existing holes per lobe. No new hole goes in Sean's drill_ring and his drill_ring is not edited. Printed parts carry their holes as printed (net shape). Hand-drilled holes in top-end parts are listed below; D is the probed hole diameter (results/probes/topend.json) when present.

## Ring holes

| Id | Cache part | R | T | D | For | Lobes | Note |
|---|---|---|---|---|---|---|---|
| TD-01 | drill_ring | 238 | -25 | 6.6 | existing | 90, 210, 330 | Sean's drill_ring hole, drilled by Sean (ring.support_box_holes); the box pad lands on it |
| TD-02 | drill_ring | 238 | 25 | 6.6 | existing | 90, 210, 330 | Sean's drill_ring hole, drilled by Sean (ring.support_box_holes); the box pad lands on it |
| TD-03 | drill_ring | 252 | -25 | 6.6 | existing | 90, 210, 330 | Sean's drill_ring hole, drilled by Sean (ring.support_box_holes); the box pad lands on it |
| TD-04 | drill_ring | 252 | 25 | 6.6 | existing | 90, 210, 330 | Sean's drill_ring hole, drilled by Sean (ring.support_box_holes); the box pad lands on it |

## Hand-drilled holes

| Id | Cache part | Feature | D | Qty | Position | Method | Source |
|---|---|---|---|---|---|---|---|
| TD-05 | te_rod | cross hole | 3 | 1 | 12.00 from the top end, across two flats | drill press, V block | te_rod.cross_pin_z; MEASURED |
| TD-06 | te_stub_shaft | cross hole (drill set D12 only) | 3 | 3 | 35.36 from the inner (toe) end; through the printed pinion hub hole as the guide | hand drill through the pinion hub, shaft in the hub | te_pinion.cross_pin_r; MEASURED |
| TD-07 | te_planet_pin_in | tap drill, tap M4 x 10 | 3.3 | 5 | lower end, on the axis | drill press, pin in a V block; hand tap | te_psru.pin_in_tap; MEASURED |
| TD-08 | outer_barrel | C1 screw clearance hole, radial through the wall | 6.4 | 12 | z_F -207.93 (69.93 below the tube end), theta 0 + 30n | D4.2 pilot through the outer barrel drill guide r2 (print of the repo-root file `DRILL GUIDE r2.step`, PLA, lip down on the bed, no supports): bore D153.0 slid over the outer barrel until the tube end touches the 2.0 lip (stop face, ID D140), 12 x D4.2 guide holes at 30 deg on the row 69.93 below the tube end, opened to D6.4 | te_backcap.c1, te_backcap.tube_end_z; barrel is an R14 part |
| TD-09 | inner_barrel | C2 screw clearance hole, radial through the wall | 6.4 | 6 | z_F -124 (9.0 below the barrel top z_F -115; end ligament 5.8), theta 30 + 60n | D4.2 pilot through the inner barrel drill guide (print of the repo-root file `INNER DRILL GUIDE.step`, PLA, lip down on the bed, no supports): bore D140.2 slid over the inner barrel top end until the end touches the 2.0 lip (stop face), 6 x D4.2 guide holes at theta 30 + 60n on the row 9 below the barrel top end, opened to D6.4 | te_psru.spigot_screw, te_barrel.in, te_barrel.in_holes; barrel is an R14 part |
