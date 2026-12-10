# Step 12.6.4 key proposals, lane C1 (back cap build; The Engineer, 2026-12-10)

Owner: the params merger. None of these changes geometry already signed; the build runs on the present keys with no FALLBACK.

| Proposed key | Value | Unit | Status | Source | Read by |
|---|---|---|---|---|---|
| te_backcap.seam_deg | 15.0 | deg | DECLARED | Topologist 12.6.3 back-cap SIGN: revolve seam at theta 15, 12.5 deg or more from every hole edge | pd_te_backcap_cup, _plate, pd_te_ring_spacer_lower, _mid (`SEAM_DEG`) |
| te_backcap.tool_overrun | 1.0 | mm | DECLARED | 12.6.4: radial hole and nut-pocket cut tools start 1.0 outside the OD (r 119 cup, r 119 plate tool); removes no material outside the part | pd_te_backcap_cup, _plate (`OVERRUN`) |
| te_mass.petg | 1.27 | g/cm3 | ASSUMED | catalogue PETG; same value as `te_b2_common.DENSITY` (lane B2 proposal te_mass.*) | te_b2_common.write_record |
