# Step 22.1 Engineer C: iris gearbox series path, 16 to 1

Frame and source: global z, mm, drill axis = global Z (intake section 1). Geometry from `C:\Users\Quinn Morley\AppData\Local\Temp\qmod22\qmod_topend.FCStd` (QMOD 2026-12-21 17:24 extract). Probe: `step22/concept_C/probeC.py`, log `probeC_log.txt` (PROBE_OK 3.3 s). Section and overlap check: `step22/concept_C/concept_C_section.FCMacro`, log `concept_C_log.txt`. MEASURED = from the model; DERIVED = arithmetic on measured values; DECLARED = proposed by this concept.

## 1. Coupling problem

- The input spider `te_spider_in` is above the input stage (z 1806.19 to 1818.19). The output sun is below the input stage (teeth z 1744.09 to 1760.09). The input sun teeth (z 1776.19 to 1792.19) are between them. MEASURED.
- Series path needs: rod to input sun only; input carrier to output sun. The input carrier torque must pass the input stage axially. The only paths past the input stage are the five planet pins and the five gaps between the input planets.
- Gap between input planets at the pin circle: planets at r 80, 72 deg pitch (pins at 18, 90, 162, 234, 306 deg, MEASURED). Centre distance from a planet to the mid angle 36 deg away: 2 x 80 x sin 18 = 49.44 (DERIVED). Planet tip r 21.336 (MEASURED tip D 42.672).
- Free axial band under the input planets: retainer bottom z 1772.99 to output carrier plate top z 1766.29 = 6.70; plus the retainer band z 1772.99 to 1774.99 = 8.70 from the carrier plate top to the in_lo thrust washers (MEASURED).
- The output carrier plate `te_carrier_out_top` has countersunk screw seats (cones z 1763.84 to 1766.29, MEASURED): its top face at z 1766.29 is flush. A part can run 1.0 above it.
- The rod ends in the hex socket at z 1783.06, inside the input sun (intake 2). The rod does not reach the output sun. Rod length is not part of the coupling problem; no rod change is needed.

## 2. Concepts

### C1: lower plate on longer pins (straddle pins)

- Members: input spider (unchanged), pins ISO 2338 D16 x 45 (one length step up from x 40), new lower plate z 1767.29 to 1774.99 with five blind pin seats, output sun hub joined to the plate. Input sun is a separate part.
- Torque path: planet to pin to lower plate. Pin seat depth in the plate: 1774.99 - 1769.99 = 5.00 (DERIVED, pin bottom 1814.99 - 45). The plate cannot be thicker: 1.00 above the carrier plate.
- Problem: 5.00 of pin seat in a printed plate carries the full input-carrier torque. Pin D16 x 50 reaches z 1764.99, 1.30 into the output carrier plate (DERIVED). Not picked.

### C2: post cage (picked)

- Members: input spider (reprint, CF-PC) + five pins (unchanged) + five integral posts on a new lower carrier plate = one input carrier. The output sun is a new part, joined to the plate by a hex. The input sun is a new part, on the rod hex. Detail in section 3.
- Torque path: planets to pins to spider, spider to five posts (M6 countersunk screws, as on the output carrier), posts to plate, plate to output sun by hex 40 A/F.

### C3: inverted input carrier (no top spider)

- Members: lower plate z 1767.29 to 1774.99 with the pins pressed upward into it, output sun on its hub; the top spider and the sun bushing are deleted; pin tops capped by the existing retainers and M4 screws above the planets (free to the drill bevel underside z 1824.39 at r 40 to 96, MEASURED).
- Pin seat in the plate 7.70 against 8.30 in the present spider (blind hole z 1806.69 to 1814.99, MEASURED). The input sun journal loses its bushing and floats on the five planets.
- Fewer parts than C2. Not picked: the input carrier has no radial location except the output sun mesh, and the pins cantilever 30 from a 7.70 printed seat.

## 3. Pick: C2 post cage

### 3.1 Members and axial location (DECLARED unless tagged)

| Member | z | Size | Turns at (rod = 1) | Make |
|---|---|---|---|---|
| `te_sun_in` (new; `te_sun_shaft` above z 1776.19, unchanged geometry) | 1776.19 to 1817.69 | 60T, hub D65, journal D25.25, hex socket 16 A/F z 1781.06 to 1805.19 | 1 | CF-PC print |
| `te_ptfe_sun_mid` (new) | 1774.99 to 1775.99 | D60 x 1.0, solid | | PTFE sheet 1.0 on hand |
| `te_carrier_in_low` plate (new) | 1767.29 to 1774.99 | D188 (r 94), hex bore 40.2 A/F; 5 x D8 x 4.0 counterbore + D4.5 at the pins | 0.375 | CF-PC print |
| `te_carrier_in_low` posts (integral) | 1774.99 to 1806.19 | 5 x D20 at r 80, angles 54, 126, 198, 270, 342; M6 tapped 16 deep from the top | 0.375 | same print |
| `te_spider_in` (reprint) | 1806.19 to 1818.19 | exported part + 5 x D6.6 through holes with countersinks at the post angles | 0.375 | CF-PC print (was PLA; now carries T/6) |
| `te_sun_out` (new; `te_sun_shaft` below z 1767.29, unchanged geometry, + hex boss) | 1727.26 to 1774.99 | 20T, nose on the spider cone, M6 tie bore as exported; waist D52 to z 1767.29; hex boss 40 A/F z 1767.29 to 1774.99 | 0.375 | CF-PC print |
| Input pins `te_planet_pin_in` x5 | 1774.99 to 1814.99 | ISO 2338 D16 x 40, unchanged | 0.375 | buy (unchanged line) |
| M4 x 10 ISO 4762 x5 (TB-38, on hand) | 1767.29 to 1781.29 | head in the plate counterbore, into the tapped pin end | 0.375 | on hand |
| M6 countersunk x5 | 1793.19 to 1818.19 | through the spider into the posts | 0.375 | |

Removed: `te_sun_shaft` (split into `te_sun_in` and `te_sun_out`), `te_retainer_in` x5 (the plate top face does their job), stock line TB-47 steel plate 2.0.

Unchanged: rod and its length, iris flange, iris bevel, drill bevel, back cap, ring housing `SOLID010`, output spider, output planets, output carrier plate, input planets, input pins, all planet thrust washers, `te_sun_bushing_upper`, `te_ptfe_washer_sun_upper`, `te_ptfe_washer_aft`, `te_ptfe_sun_tie`, the M6 sun tie (nose on the spider cone, tie snugged and backed off, per Quinn 2026-12-21), `te_ptfe_washer_bottom`.

Reprints of printed parts: `te_spider_in` (holes added; material PLA to CF-PC). `te_sun_shaft` is replaced by two prints cut from its own geometry.

### 3.2 Relative motions and their joints

| Joint | Speeds (rod = 1) | Slip | Joint |
|---|---|---|---|
| `te_sun_in` journal in the spider | 1 / 0.375 | 0.625 | `te_sun_bushing_upper`, as exported |
| `te_sun_in` top of hub to spider | 1 / 0.375 | 0.625 | `te_ptfe_washer_sun_upper`, as exported |
| `te_sun_in` bottom to plate and hex boss | 1 / 0.375 | 0.625 | `te_ptfe_sun_mid`, 0.20 float (1775.99 to 1776.19) |
| `te_sun_out` nose to output spider cone | 0.375 / 0.0625 | 0.3125 | cone bushing and backed-off M6 tie, as exported (slip was 0.9375, now lower) |
| `te_sun_out` waist D52 in carrier plate bore D60 | 0.375 / 0.0625 | 0.3125 | no contact, 4.00 radial |
| Plate underside to output carrier plate top | 0.375 / 0.0625 | 0.3125 | no contact, 1.00 axial (heads countersunk, flush) |
| Plate OD to housing lip r 97.0 | 0.375 / 0 | 0.375 | no contact, 3.00 radial |
| Input spider top to drill bevel | 0.375 / bevel | | `te_ptfe_washer_aft`, as exported |

Axial stack: `te_sun_out` is held by the cone and the tie (as exported). The plate sits on the `te_sun_out` shoulder (waist top, r 23.09 to 26.0, z 1767.29). Upward thrust of the input carrier goes through the aft washer to the drill bevel (as exported). `te_sun_in` is captured between the spider (upper washer) and the plate (mid washer).

### 3.3 Fit numbers (DERIVED from MEASURED radii and z)

| Fit | Value |
|---|---|
| `te_sun_in` bottom to `te_ptfe_sun_mid` top (axial float) | 0.20 |
| Plate underside to output carrier plate top | 1.00 |
| Plate OD r 94 to housing lip r 97.0 | 3.00 |
| Post to input planet tip (49.44 - 21.336 - 10) | 18.10 |
| Post inner face r 70 to input sun tip r 61.997 | 8.00 |
| Post outer face r 90 to input ring tip r 97.497 | 7.50 |
| Hex boss corners r 23.09 to waist r 26.0 (shoulder width) | 2.91 |
| `te_sun_out` waist r 26.0 to carrier plate bore r 30.0 | 4.00 |
| M4 x 10 thread in the pin (10 - 3.70 floor) | 6.30 of 10 tapped |
| Spider top z 1818.19 to drill bevel underside at r 80 (z 1824.39) | 6.20 |
| Plate pass-through: D188 through input ring tip D194.994 during assembly | 3.50 radial |

Tightest fit: 0.20 axial float under the input sun, the same value as the exported aft-washer gap.

Overlap check (new parts against neighbours, boolean common, mm³): see 3.7.

### 3.4 Torque path (DERIVED; T = inner-barrel torque)

| Member | Torque / T |
|---|---|
| Rod, `te_sun_in` | 1/16 = 0.0625 |
| Input ring reaction | 5/48 = 0.1042 |
| Input carrier: pins, spider, posts, plate | 1/6 = 0.1667 |
| Hex 40 A/F, `te_sun_out` | 1/6 = 0.1667 |
| Output ring reaction | 5/6 = 0.8333 |
| Output spider, inner barrel | 1 |

Check: 0.0625 + 0.1042 = 0.1667; 0.1667 x 6 = 1.000; ratio 2.667 x 6 = 16.00.

Free-body, posts (new moment arm on a print): five posts at r 0.080 m share T/6. Tangential force per post F = T / (6 x 5 x 0.080) = 0.417 T (N, T in N m). Post height 31.2, both ends held (integral at the plate, screwed and seated at the spider): end moment F x L/2 = 0.417 T x 0.0156 = 0.0065 T N m per post. The spider now carries T/6 from each pin to the next post (36 deg of arc, 50 chord); in the exported design it carried no output torque.

### 3.5 Assembly order (changes only)

1. Output stage as now: output spider, output planets, output carrier plate (countersunk screws), ring housing in the cap.
2. `te_sun_out` down through the carrier plate bore D60 into mesh with the output planets; nose on the spider cone; M6 tie from below, snugged and backed off (as exported).
3. Off the machine: pins in the spider, input planets and thrust washers on the pins, `te_sun_in` into mesh, `te_ptfe_sun_mid` under the sun, plate onto the posts and pin ends, 5 x M6 countersunk down through the spider into the posts, 5 x M4 x 10 up through the plate into the pins.
4. Lower the cage into the input ring (helical: turn as it drops) and onto the `te_sun_out` hex boss. Turn the inner barrel by hand to index the hex (six positions).
5. Rod through the iris flange and drill bevel into the `te_sun_in` socket, as now.

Change from the exported order: the input carrier and input sun go in as one pre-assembled cage, because the M4 heads are under the plate and are not reachable after step 4.

### 3.6 Risks

1. Hex index at step 4: the cage meshes the input ring and the output sun hex at the same time. If the inner barrel cannot be turned by hand at assembly, the hex will not index. Fallback: a 12-point bore in the plate halves the index step.
2. The spider changes from idler to torque member (T/6 through PLA in the export). The concept calls for CF-PC; if the spider is already printed in PLA it needs a reprint.
3. Printed M6 threads in the posts carry the cage clamp and part of the post end moment; the output spider posts use the same detail in the QMOD.
4. If Quinn wants the rod to stop at the socket floor or run lower, the socket floor in `te_sun_in` is at z 1781.06; the rod length stays free and does not affect this concept.

### 3.7 Image and check

- `step22/concept_C/concept_C_section.png`: half section, scene turned -54 deg about Z so the cut plane goes through one post (right) and the opposite input planet and pin (left). `te_sun_in` is the exported sun shaft above z 1776.19. `te_sun_out` is drawn as simple cylinders (tip r 21.996, hub, nose, waist, M6 bore): OCCT returns an empty common for the rotated sun shaft cut in the waist band. Plate, posts, hex boss, washer and screws are simple solids.
- Overlap check (`concept_C_check_log.txt`, 164.7 s, boolean common against the input planets, pins, thrust washers, ring housing, output carrier plate, output spider, output planets, drill bevel, rod, bushing, sun washers): new parts against gears, housing and carriers 0.000 mm³. Only overlaps: M6 screw in the post tap drill (561.6 mm³, 5 posts) and M4 screw in the pin tapped bore (25.3 mm³ each); both are thread engagement by intent.
- Section run: `concept_C_log.txt`, SECTION_OK 55.5 s (check skipped on the re-render, SKIPCHECK=1).

SIGNED, The Engineer (C), 2026-12-21.
