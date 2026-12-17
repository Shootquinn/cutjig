# Cut list, top end (Step 12.6.7)

Every saw or knife cut on top-end parts. Kerf 3 mm (ASSUMED, Sean's value). Printed parts are net shape (Detail 12.6); no top-end part is machined.

## Cuts

| Id | Cache part | Stock | Cut mm | Qty | Material | Reason | Tool | Stock row | Note |
|---|---|---|---|---|---|---|---|---|---|
| TC-01 | te_stub_shaft | drill: ground steel rod D12 (2 x 300 bought); iris: D8 case-hardened chrome rod (on hand) | 93.11 | 6 | steel | ground D12 journal in bronze bushings (Detail 12.6 make route) | hacksaw (D12) / abrasive disc (hardened D8), file the ends square | TB-44 | drill D12: D3 cross hole through the pinion hub at assembly (drilling_templates.md); iris D8: flat 0.67 ground over r 137.72 to 168.83, no hole |
| TC-02 | te_rod | aluminium hex bar 16 A/F | 81.24 | 1 | aluminium | 16 A/F hex bar from stock (DN 32 (e)) | hacksaw, file the ends square | TB-45 | D3 cross hole at 12.00 from the top end (drilling_templates.md) |
| TC-03 | te_thrust_washer | PTFE sheet on hand | disc D22 | 16 | PTFE | thrust washer cut from PTFE sheet on hand (DN 32 (f)) | hacksaw and file round, or hole saw; drill press |  | centre hole D4.5 drilled after cutting (te_psru.retainer_in) |
| TC-04 | te_ptfe_washer | PTFE sheet 2.0 and 1.0 | discs | 3 | PTFE | thrust washer cut from PTFE sheet on hand (DN 32 (f)) | knife or circle cutter | TB-46 | aft D60 x D20.5 x 2; bottom D184 x D162 x 2; sun upper D40 x D25.5 x 1; tie screw D12 x D5.5 x 1 (te_sun.tie_ptfe) |
| TC-05 | te_retainer_in | steel plate 2.0 | disc D22 | 5 | steel | flat steel disc under the M4 retainer screw, cut and drilled from 2 mm plate (te_retainer_in record make_detail) | hacksaw and file round, or hole saw; drill press | TB-47 | centre hole D4.5 drilled after cutting (te_psru.retainer_in) |

## Saw cut jigs

Printed PLA squaring collars (build_parts/pd_cut_jig.py, Step 12.8): perpendicularity only, no stops; the cut length is marked by layout. Print reference face down, no supports.

| Id | Part | Jig | Use |
|---|---|---|---|
| TJ-01 | outer_barrel | OUTER CUT JIG (repo-root `OUTER CUT JIG.step`): bore D152.7 on the 6.000 in tube, 2 x ISO 4762 M5 x 35 + ISO 4032 nuts | Mark the cut line with the 1 m scale. Slide the jig over the tube end, lead-in (chamfered) end first, screws loose. Set the flat reference face (the bed-down face) on the line, tighten both M5. Saw along the reference face, blade flat on it. File the end square to the face. |
| TJ-02 | inner_barrel | INNER CUT JIG (repo-root `INNER CUT JIG.step`): bore D140.0 on the 5.500 in tube, 2 x ISO 4762 M5 x 35 + ISO 4032 nuts | Same, on the 5.500 in tube. |
