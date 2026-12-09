# Step 8.75.7b Fact-Checker: jig_test_plan.md source gate

## Corrections to the brief

- The brief says the plan has no stale baselines; Waves 1 and 2 (3538030) changed params.yaml, step8_ratings.json and step8_sweep.json after parts of the plan were written. Baselines on N5, ratings and the sweep are stale.
- DN 63 (n) answers S-1 to S-5. The plan has no [PENDING S-n] markers; P-12 and the pinned tower margin 0.0 are superseded by S-3; S-11 OPEN stays (S-4 gives Sean options).
- One read-only `git log` was run against the brief's no-git instruction.

## Verdict

SOURCE GATE FAILED (32 defects)

## Non-VERIFIED rows (defects)

| Row | Grade | Note |
|---|---|---|
| Y-01 | WRONG LOCATION | LLM-PLM 2.8 does not state the four-field leaf rule; params.yaml header lines 1-2 do. |
| Y-02 | WRONG LOCATION | DN 58 K-2 is the material_grade rename; no status-count text. |
| Y-03 | DIFFERS | LLM-PLM 2.8 has no expr rule; leaves with expr now 43, plan says 42. |
| Y-04 | DIFFERS | LLM-PLM 2.8 does not say a DERIVED leaf carries its expression; ratchet now 163 (stop.rated_load gained an expr), plan says 164. |
| Y-11 | INFERENCE | Detail 8.75 P-1 0.1 % rule compares FCStd to the JSON records; a rebuild-against-records reading is the plan's inference. |
| Y-13 | DIFFERS | Evidence says 14 pytest ids; 10 named tests found, 12 collected. |
| G-01 | WRONG LOCATION | "33 parts" is Detail 8.75 P-1; "34 designs" is Manager open P-1b. Counts 34 JSON, 34 STEP, 266 instances agree. |
| G-16 | WRONG LOCATION | Nine arcs and half-laps are in params frame_upper.tie_form, tie_segments, tie_lap; not DN 63 (a) or (i). |
| G-22 | DIFFERS | Tower exactly 300.0 holds today; DN 63 (n) S-3 rebuild moves it to 299.0. |
| G-26 | DIFFERS | Pin collar.od 181.3176 (DN 63 (m)); params collar.od 152.4, ASSUMED. Pin tag DERIVED against leaf status ASSUMED. |
| C-02 | DIFFERS | Baseline "every pair at least 10" is false: jackscrew/drill_ring 7.5 at all five poses; DN 63 (n) S-1, S-2 grant named exceptions. |
| C-03 | DIFFERS | Evidence 165 pairs / least 10.0 now 574 pairs / least 6.00; Designer quote is in section 3.1 not FIX 4; steps 10 and 1 differ from Designer 5. |
| C-05 | DIFFERS | Baseline "sweep omits anchor_block, liftmotor" stale; sweep regenerated 17:13 includes them. |
| C-06 | NO SUCH SOURCE | descent.pad_coplanar_tol is not a params leaf; appears only in shim_set source text and work order row 27. |
| C-07 | MISQUOTED | Row says ring gap 11.0; cited Detail 8.6.2 quote says 10.00. 11.0 is in top_guide.stop_face_z source text. |
| C-08 | NO SUCH SOURCE | drill.bore_ceiling_above_tip is not a leaf; text inside other leaves only. |
| R-02 | DIFFERS | Quote "8.6 close: lowest SF 2.049 (column foot)" not verbatim; value now 2.043. |
| R-03 | MISQUOTED | Quoted params text "N5 = 3 F_stall + W at mu 0.15" no longer present (rewritten); baseline live 1852.90 stale, stop.rated_load now 1832.41 with expr. |
| R-05 | WRONG LOCATION | Detail 8.6.3 table has no tower row; SF 3.07 is in DN 63 (f) not (d). |
| R-06 | DIFFERS | SF 2.049 now 2.043; SF 2.286 now 2.312. |
| R-07 | DIFFERS | SF 4.637 now 4.689. |
| R-08 | DIFFERS | Credit 55.6 N m now 55.0 N m. |
| R-09 | DIFFERS | Entry key is capture_lift_motor, status NAMED_EXCEPTION, meets_sf_min false (not exception:true); baseline "RED, entry absent" stale. Numbers 0.355, 0.42, 0.065, 1.18, 84.5 %, 0.375/0.39/0.436 agree. |
| R-10 | DIFFERS | Required sigma 4.41 now 4.36 MPa. |
| R-11 | DIFFERS | SF 3.778 now 3.82; 6.51 agrees. |
| R-14 | DIFFERS | List omits icd.stop_rating, descent.post_tip_moment and the upper.metal_stop text named in DN 63 (n) S-5. |
| P-12 | DIFFERS | OPEN flag superseded: DN 63 (n) S-3 sets tower print 299.0 (margin 1.0, not 0.0). |
| K-12 | DIFFERS | Baseline lists the load cell untagged; row accepts "user's"; count is 9 not 10. |
| O-11 | DIFFERS | Baseline "only step 5 names a table" false; steps 1 and 5 do. |
| O-26 | DIFFERS | Baseline "outline absent" false (step8.75_engineer_outline.md exists); quote "Order: plan O rows, then the topic-sentence outline" not verbatim. |
| F-15 | DIFFERS | Baseline "step8_gate_evidence.json absent" false; file exists. |
| F-17 | WRONG LOCATION | "each persona section" is Manager open P-3, not Detail 8.75 P-3. |

## Pinned-table status mismatches against params

- cone.alpha: params ASSUMED, pin DECLARED.
- collar.od: params ASSUMED (152.4), pin DERIVED (181.3176).
- icd.coaxiality_chain: params ASSUMED, pin DERIVED.
- printed.density: params ASSUMED, pin DECLARED.
- descent.shim_set: params ASSUMED, pin DECLARED.

## Registry coverage beyond the plan's 17 rows

- Row 9 link.cut_length 791.5 is VOID; replaced by link.pipe_cut_length 812.
- Row 15 thread major 172.86 reads 178.4976 in params.
- Face z_S 1087.99 has no authority key.
- Correction #11 says stop.rated_load carries 1852.90; it carries 1832.41 now, and four descendants still carry 1852.90-based values.

## Grade counts

- DIFFERS: 21
- INFERENCE: 1
- MISQUOTED: 2
- NO SUCH SOURCE: 2
- UNVERIFIED: 3
- VERIFIED: 136
- WRONG LOCATION: 6

All 17 stale-registry Old texts are verbatim from the Echo Site Registry; New values agree with params except #11.

## Zero control

Planted S-02 (630.16 changed to 630.61): grader returned MISQUOTED/NOT FOUND and DIFFERS (guide.stroke 630.61 vs params 630.16). Unplanted S-02: VERIFIED. Scratch: D:/Unleashed Robotics/_scratch/cutjig/m875_w3_factcheck/control.py, planted/S-02_planted.txt.

## UNVERIFIED standards and sheets (none on disk)

ISO 4762, 4032, 7089, 7093-1, 7379, 10511, 273, 10642; DIN 7984, 975, 103, 51502, 6319; ASME B18.6.1; ASTM D1785; EN 60423; NEMA ICS 16; vendor sheets 8020-14089, PZRT 3030, Dold EBFM14x3, Schaeffler KRE32, HIWIN HGR15/HGH15CA, StepperOnline 17HS19-2004S1; template PNGs (U-5); Quinn files cited via params text (U-8); test bodies (U-1). Each verifies with the standard text or datasheet on disk.
