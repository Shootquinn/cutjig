# PF2b: Design Note 46 addendum 2 (e) to (h) in the Step 2 record (The Engineer, 2026-12-03)

Tags: MEASURED (file, record field or run), DERIVED (arithmetic, premise stated), DECLARED (Sean or a file's own tag), ASSUMED (working value). Source of the rulings: gameplan Design Note 46 addendum 2 (l.1036). Edit script `D:\Unleashed Robotics\_scratch\cutjig\open2\pf2b\edit_pf2b.py` (one match asserted per edit); originals `lift_decision.orig.md`, `engineer_record.orig.md` in the same folder.

## 1 Changes

| Ruling | Row | Change |
|---|---|---|
| (e) keep 300 N, to mu 0.193 | R2-9 | Choice: 300 N kept; powered retract frees 300 N up to mu 0.193 at W 74.22 kg (271.92 N at mu 0.20); limit set and checked at mu 0.15 inside 0.502 to 0.6 N m (R2-16i). Reason: "to Sean" sentence replaced by the ruling text; Design Note 45 item 6 unchanged; R2-7a model read against 0.617 N m at 2.R. Check ID adds the R2-16i limit check. Owner Sean (R2-7a model read against 0.617 N m), due 2.R (was STOP S2-B) |
| (e) | R2-16i | Choice: limit set and checked at mu 0.15 inside 0.502 to 0.6 N m per screw, W 74.22 kg, no core; 300 N freed up to mu 0.193. Reason: "no working band ... to Sean" replaced by the ruled band (DV-14) and the 0.617 N m model read. Check ID adds the limit check at mu 0.15 (2.R). Owner The Engineer (limit check at mu 0.15, 2.R); Sean (R2-7a model read, 2.R). Due 2.R; Step 4a; 4c |
| (f) never with the core | R2-9, R2-16i; S3 case | R2-9 choice: a retract never carries the core; the S3 retract_bind case as filed (no core) stands; with-core values (110.2 / 113.0 percent, 169.90 N, mu 0.169, 0.552 / 0.678 N m) reported only. 3.1: no S3 key or case moves |
| (g) 4 x M8 through-bolted | R2-10 | Choice: foot plates of members a, b through-bolted, 4 x M8 through the 12 mm base plate into the end members, S6 `fastened` with a moment branch as member c. Reason: about 82.3 N m per member (DV-10), about 514 N per bolt at 80 mm rows (spacing ASSUMED, DV-16); nut pull-out not on file; S6 r5 face_record changed at the 2.R S6 revision. Check ID adds the S6 a, b `fastened` record (2.R). Owner The Designer (end-member nut pull-out rating), The Engineer (S6 records); due 2.R. Sean removed as owner |
| (g) | R2-16o | Choice names the through-bolted 4 x M8 joint; the "follows the joint picked ... to Sean" sentence removed. Reason cites addendum 2 (g) and the 2.R S6 `fastened` record. Owner adds The Designer (nut pull-out rating); due 2.R (rating); Step 4a; 4c |
| (h) pad faces shimmed | R2-10 | Choice: pad faces shimmed coplanar at assembly to a tolerance the Designer states at 2.R against the HGH15CA moment rating, catalogue value to file. Reason: HGH15CA rating not on file; 0.321 mrad per 0.1 mm (DV-16). Owner The Designer |
| (h) coaxiality entries kept | R2-16h | Choice: entries [2] 0.283 and [3] 0.15 kept as allocations for the replacing members, sum 0.953 (DV-17); ICD row, P10 pin (0.953) and `base.spigot_hole_dia` 160.4 unchanged. Reason cites addendum 2 (h) and params `icd.coaxiality_chain`, `base.spigot_hole_dia`. Owner The Engineer (Step 4 list); Sean removed |
| all | Header | Names addendum 2 (e) to (h) and this file; DV-17 by hand |
| all | Section 2 Cited values | Added: base plate thickness 12 mm and spigot hole diameter 160.4 mm, both s3_checks_r12.json keys_read (MEASURED; X2-6 63 lines, 127 numbers) |
| all | Section 3.1 | Row "R2-9, R2-10 items to Sean" replaced by the addendum 2 row: no key moves for (e), (f), (h); (g) foot keys and (h) tolerance key if placed; member a, b foot plates and shims; W 0; opens S6 (foot records, landing chains), S1, S2 if the bolts are drawn, S3 limit check (all already open) |
| (e), (f) | DV-14 | Ruling appended: F_bind 300 N kept, limit at mu 0.15 inside 0.502 to 0.6 N m, no core on retract |
| (g), (h) | DV-16 | Arithmetic added: tension per bolt M / s / 2 = 82.31 x 1000 / 80 / 2 = 514.4 N (685.9 at 60, 411.5 at 100); ruling appended |
| (h) | DV-17 (new) | Coaxiality chain sum 0.32 + 0.20 + 0.283 + 0.15 = 0.953 mm (DERIVED; entries DECLARED params, ASSUMED); 160.4 = 160 + 2 x 0.20 reads entry [1] only |
| (g), (h) | Section 4, R2-10 | ASSUMED value adds the 4 x M8 feet and shimmed pad faces; a change of pad layout carries the foot joint and tolerance |
| (h) | Section 4, R2-16 | ASSUMED value adds R2-16h entries 0.283 and 0.15 kept (`icd.coaxiality_chain` in ICD_FROZEN, N9) |
| (e), (f) | step2_engineer_record.md Correction 4; section 4 R2-16i; section 5 item 3 | Band ruled: mu 0.15 inside 0.502 to 0.6 N m, 300 N to mu 0.193, no core on retract |
| (g) | step2_engineer_record.md section 4 R2-16o | a, b foot plates through-bolted 4 x M8 through the 12 mm base plate into the end members |
| (h) | step2_engineer_record.md section 4 R2-16h | entries 0.283 and 0.15 kept, sum 0.953 |
| all | step2_engineer_record.md section 2 (R2-9, R2-10, R2-16 rows); section 5 item 6 | Sources and owners follow the rows; item 6 marked ruled |
| none | step1_quinn_batch5.md | No change: no ruling changes a value batch 5 states (B5-1 names the retract limit without a band; B5-2 82.3 N m unchanged; B5-7 states no chain entries) |

step2_lift_decision.md keeps CRLF line endings (220 to 223 lines, MEASURED). Every R2 row has 10 cells (MEASURED). Diff against the original: 11 lines changed, 3 added (DV-17, two Cited values rows).

## 2 Runs

| Run | Result | Seconds |
|---|---|---|
| step2_check.py --record step2_lift_decision.md (live docs/sketches) | X2-1 pass, X2-2 pass, X2-3 deferred ("S5 branch deferred to 1.6 close"), X2-4 pass, X2-5 pass, X2-6 pass (63 lines, 127 numbers); exit 0 | 18.7 (MEASURED) |
| step2_check.py --controls | Z 8/8 clean, B 25/25 fired; exit 0 | 112.4 (MEASURED) |
| check_sketch.py --stale | 5 records, 0 differences; deps 5 records, 0 exempt, 0 differences; X1 pass, 95 shared rows; exit 0 | 14.8 (MEASURED) |

step2_check.py SHA-256 fe3cfc79bbf33e0d608117955753f8ad806d8607365a795c8600487e4e2fe688 before and after (MEASURED). No harness, spec, overlay, params or script file touched; nothing written under docs/sketches/ or research/quinn/. TMP `D:\Unleashed Robotics\_scratch\cutjig\tmp` held `mpl` only, before and after. No new `__pycache__`. Logs: `D:\Unleashed Robotics\_scratch\cutjig\open2\pf2b\` (run_live.json/.log, run_controls.json/.log, stale.log).

## 3 Gameplan lines to change

1. Detail 1.3, load-case line "Retract with bind" (l.319).
Old:
```
- Retract with bind: W + F_bind (ASSUMED; Sean owns the value at Step 2); compression per screw is capped at F_stall / 3, since the motors cannot push harder.
```
New:
```
- Retract with bind: W + F_bind, 300 N (ASSUMED, owned by Sean; Design Note 45 item 6, kept by Design Note 46 addendum 2 (e)); no core aboard on retract (addendum 2 (f)); compression per screw is capped at F_stall / 3, since the motors cannot push harder. At W 74.22 kg full current frees 300 N up to mu 0.193; the retract current limit is set and checked at mu 0.15 inside 0.502 to 0.6 N m (DERIVED; Step 2 R2-9, R2-16i, DV-14).
```
