# Step 12.6.5 lane B1 key proposals (The Engineer, 2026-12-10)

These are for params merge 8. After the merge, `pd_te_support_box.py` reads the te_box keys through `te_b1_common.dims` and stops with a KeyError if one is absent. `te_pinion.cross_pin_route` is a record key; no script reads it.

| Proposed key | Value | Unit | Status | Source / basis |
|---|---|---|---|---|
| te_box.lead_in | [0.5, 90.0] | mm, deg | DECLARED | lead-in countersink on the tube bores (both ends) and the motor pilot bores (motor face): 0.5 radial, 90 deg included (manager open 12.6.5 section 3, B1) |
| te_box.bushing_fit | 0.0 | mm | DECLARED | tube bore = bushing OD 16, line to line, net shape (Detail 12.6 make routes: printed parts net shape); the bushing is pressed in, and the printed bore's undersize gives the interference. Any other value needs a bore term in the script (assert) |
| te_box.print_bed_face | t = -36 side wall | — | DECLARED | the box prints on its -t side wall (te_box.print_orientation); build Z = +t; bore and pilot roofs point +t |
| te_box.roof_form | [45.0, 1.0] | deg, R | DECLARED | print roof on horizontal bores Ø16 and pilots Ø38.1 / Ø22: 45 deg flanks from the tangent points to a flat bridge at the bore top (t = R); bridge width 0.828 R (6.63 / 15.78 / 9.11) DERIVED. The script fixes the form at 45 deg; this key records it |
| te_pinion.cross_pin_route | bench, through hub and stub | — | DECLARED | Ø3 cross hole drilled through pinion hub and stub together at subassembly (drill press, D flat down on parallels, toes flush, printed hub hole as guide), before the stub goes into the box; agreed with lane C2. Stub stock must be unhardened ground Ø12 bar (buy-list note) |

## Fit list (`tests/probes/topend_fits.json`)

No declared gap moves.
- The six te_stub_shaft / pinion cyl fits stay at want 0.0.
- Optional additions for the Software Engineer, all at want 0.0 (line to line as built):
  - te_bushing OD / te_support_box tube bore, kind cyl, 12 pairs.
  - te_bushing ID / te_stub_shaft, kind cyl, 12 pairs.

  The roof form leaves the Ø16 cylinder face in place over the lower part of the bore, so the cyl check still finds it.
