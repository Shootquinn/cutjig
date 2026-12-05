# Step 1.6 (c) The Software Engineer: check of the S5 red-first pass (sean, 2026-12-05, spawn p5)

Checked: research/sean/cr_scratch/step1.6_engineer_redfirst.md (P4) against docs/sketches/checks_s5.py (204c99646221), check_sketch.py (f54b720f67f6), fixtures/s5_fixtures.py (45fcfe2fed16), fixtures/manifest.yaml (1456c211197d), fixtures/fast.yaml (0744a5294b7d), s5_spec.yaml (16a1b869d6f2), stubs/s5_stub.py (867202530639), wip/s5_checks_r0.json; step2_check.py x2_3 (fe3cfc79). SHA-256 prefixes MEASURED; equal to P4's table.

## Corrections to the brief

1. **"Every S5-x control has a B per branch" does not hold.** 19 issue branches of S5-1 to S5-4 and ALLOC have no B. Deleting any one of them leaves all 16 live S5-x and ALLOC controls matching (MEASURED, section 2). P4's red-by-deletion evidence covers the 14 branches that have a B, and it holds (P4 rf.log, re-read).
2. **The HEAD copy (5a5fb22) is CRLF.** Compared with CR stripped: check_sketch.py 245e182a9186 (P4's "was"), checks_s5.py e0c94d689d6d (P4's "was"), sketch_common.py equal to live (MEASURED). The Step 2 sign-off point predates 5a5fb22. The 1.6 (b) additions (checks_s5.py skeleton, s5_spec.yaml, s5_stub.py) were read whole, without a diff.
3. **25 of 27 labelled S5 rows raise in `label_text`** (KeyError 'key'). The spec has 29 feature rows; 2 carry label_shared (MEASURED).
4. **A K4 finding the drawing pass will meet.** With H-S5-1 fixed, a labelled S5 fixture fails K4 on one issue: "callout_kerf: own leader ... has no end on the ink of a leaders_to row". The spec row callout_kerf has no leaders_to (MEASURED, FIX 5).
5. **Fixture temp folders.** s5_2_b2 and s5_4_b1 each call tempfile.mkdtemp and remove nothing. Under the runner, the per-run root removes them. Outside the runner each call leaves one folder in TMP: my in-process runs left 38, now deleted (MEASURED).

## 1 Verdicts

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 1 | B per branch, shown red by deletion | **FIX 1** | 19 branches without a B (section 2) |
| 2 | Stub reds by cause | PASS | P4 section 4 as measured. With FIX 4 (a), K4 on the stub is fail, cause content ("no annotation label:oh_1540_1 ..."), which matches STUB_EXPECT red. `--baseline s5` run 2 goes from 11/12 to 12/12 (DERIVED from the stub K4 dry run) |
| 3 | S5-2 reads the accepted specs and the record, no copied list | **FIX 2** | Scope comes from accepted_specs plus scope_patterns, and step2_members reads R2-4. no_row_members copies 6 S6 row ids (hanger_90_30 .. hanger_330_30) and the S3 suffixes [a, b, c] |
| 4 | Allocation hook Z and B | **FIX 3** | ALLOC judges the hook dict, not the written record. Deleting the copy line in run_sketch writes a record with no allocation while ALLOC passes (MEASURED) |
| 5 | Every other sketch's record unchanged | PASS | The hook gate (`hasattr(smod, "allocation") or spec.get("allocation")`) is false for S1 to S4 and S6: grep "^allocation:\|def allocation" over the 5 specs and 5 checks modules gives 0 hits (MEASURED). P4: s4 r8 pre and post equal except timestamp |
| 6 | X2-3's reading (ids, field, accepted-record selection) | PASS | Field `allocation`, keys `member` and `stock`. rail_a to _c "bought HGR15, vendor cut", carriage_a to _c "bought HGH15CA", ring_ear_a to _c "ring body (upper assembly), outside the stock map" in a fresh r0 record (MEASURED). latest_accepted (rec.sketch, accepted, superseded_by None, max rev) uses the stale_records rule, as does checks_s5.accepted_specs. P4 x23_live: pass, s5_format on removal, absent_s5 on a drop |
| 7 | Fixtures independent of live records or carrying reads_live | PASS | S5-2-Z and B1 to B3 carry reads_live. The other S5 and ALLOC fixtures open no record. S5-4 reads the dated issued sheet. S5-2-B2 reads step2_lift_decision.md and asserts its R2-4 text, so it errors (loud) on an edit. Note 5 above |
| 8 | Fast-tier membership | PASS | One Z and one B per family (5 families, 10 ids). In-process the S5-3 and S5-4 Bs time equal (0.2 s each, MEASURED), so the key-branch B is a fair pick. The --only differences (S5-4-B2 0.2 s against B1 4.2 s) are worker warm-up. S5-x and ALLOC in --fast: 35.9 control-s of 1660 (P4 MEASURED) |
| 9 | Harness delta since 5a5fb22 | PASS | check_sketch.py: K_SOURCES ALLOC, ALLOC_B, record_allocation, alloc_check, run_sketch hook block and record copy (55 diff lines). checks_s5.py: certifiers in accepted_specs, ALLOC in STUB_EXPECT guard, docstring. sketch_common.py: none |
| 10 | Ceremony | FIX 3 (b) | ALLOC's "outside the spec" and "twice" branches judge a 1:1 map of the spec list, and S5-2 already judges the spec list for both (U2, U6). Cut them. A full controls run for H-S5-1 is not needed (section 5) |

Raise-type guards are not branches that need a B. These are `_cfg`, bar_length, bar_plan, _from_row, accepted_specs "no accepted record", step2_members "absent", sheet absent or no section, the S5-4 missing-row `continue` and the S5-2 premise-rows-missing `continue`. Delete one and the run ends in an exception (error, red), never a green.

## 2 FIX 1: branches without a B

**Defect dry run** (p5/dry.py section 1: one branch replaced by `pass` in a scratch copy of checks_s5.py or alloc_check, then the 16 live S5-x and ALLOC controls run; MEASURED, 132.3 s):

| Branch | Code (reason prefix) | Live controls with the branch deleted |
|---|---|---|
| U1 S5-1 | "allocation {m}: source {s} is no bar row" | 16/16 match |
| U2 S5-2 | "allocation member {m} listed {n} times" | 16/16 match |
| U3 S5-2 | "piece {w} maps to no allocation entry" | 16/16 match |
| U4 S5-2 | "no-row member {m}: prefix row {pr} not in the accepted ..." | 16/16 match (removed by FIX 2) |
| U5 S5-2 | "no-row member {m} maps to no allocation entry" | 16/16 match |
| U6 S5-2 | "allocation member {m} resolves to no scope row, piece or no-row member" | 16/16 match |
| U8 S5-2 | "one-tube premise {m}: {lower} top ... != {upper} bottom" | 16/16 match |
| U9 S5-2 drawn | "on_hand member {m} has no segment row" | 16/16 match |
| U10 S5-3 | "{m}: cut ... vs agree ..." | 16/16 match |
| U11 S5-3 | "{m}: rip ... leaves less than one kerf of profile.height" | 16/16 match |
| U12 S5-3 | "{src}: {n} pieces need ... of ..." | 16/16 match |
| U13 S5-3 drawn | "{leftover}: drawn ... against ..." | 16/16 match |
| U15 S5-4 | "row {n} part ... vs sheet ..." | 16/16 match |
| U16 S5-4 | "row {n} stock ... vs sheet ..." | 16/16 match |
| U17 S5-4 | "row {n} qty ... (allocation entries) vs sheet ..." | 16/16 match |
| U18 S5-4 | "row {n} {fld}: sheet numbers ... vs {k} expressions" | 16/16 match |
| U19 ALLOC | "{name} allocation entry {i} lacks member or stock" | 16/16 match |
| U20 ALLOC | "{name} allocation member {m} is not a spec allocation member" | 16/16 match (cut, FIX 3 (b)) |
| U21 ALLOC | "{name} allocation member {m} listed {n} times" | 16/16 match (cut, FIX 3 (b)) |

**Edit.** Add 9 B controls to fixtures/s5_fixtures.py and manifest.yaml. Use the multi-plant form already signed for S5-1-B1: one plant per branch, so deleting any one branch drops the count, and the B goes red by count. The S5-2 entries carry the S5-2 reads_live text. None joins fast.yaml, because each family already has its least-time Z and B. Fixture bodies are in p5/dry.py (s5_1_b3 .. alloc_b3). S5-2-B6 is in its FIX 2 form (dry5.py).

**Dry run** (p5/dry.py section 2 and dry5.py, on live code, then with each covered branch deleted; MEASURED, 33.9 s):

| Control | Plant | Planted | Live | Each covered branch deleted |
|---|---|---|---|---|
| S5-1-B3 | on_hand entry plant_x, source oh_999_1 | 1 | fires 1, match | U1: clean, red |
| S5-2-B4 | bracket_guide_a entry twice; held member plant_x | 2 | fires 2, match | U2: 1, red. U6: 1, red |
| S5-2-B5 | base_frame/end_2 and home_switch_b/bracket dropped | 2 | fires 2, match | U3: 1, red. U5: 1, red |
| S5-2-B6 | frame_upper_b premise lower and upper swapped | 1 | fires 1 ("tie_post_b top 1987.40 != frame_upper_b bottom 22.00"), match | U8: clean, red |
| S5-2-B7 | segment row seg_base_frame_end_1 removed (spec copy, drawn from it) | 1 | fires 1, match | U9: clean, red |
| S5-3-B3 | rail_1 agree icd.footprint_x + 1; bracket_guide_a rip profile.height; frame_upper_d on tube length 1 (needs 7873.60 of 6000.00) | 3 | fires 3, match | U10, U11, U12: 2 each, red |
| S5-3-B4 | check spec's left_oh_728_1 length 5 shorter than drawn (draw_s5 gets a `left_dx` plant in the committed form) | 1 | fires 1 ("drawn 665.00 against 660.00"), match | U13: clean, red |
| S5-4-B3 | sheet copy: row 2 part "Column top stub", row 4 stock "4 thick", row 6 qty 3, row 7 size "x 10" | 5 (row 4 also trips its stock number) | fires 5, match | U15, U16, U17, U18: 4 each, red |
| ALLOC-B3 | hook list with carriage_a stock "" | 2 (lacks, absent) | fires 2: "allocation entry 32 lacks member or stock; spec allocation member carriage_a absent ..." (MEASURED, in-process) | U19: 1, red |

S5-4-B3 writes its sheet copy under the per-run root, or under the fixture's own folder with removal. It does not use bare tempfile.mkdtemp (note 5). The same applies to s5_2_b2 and s5_4_b1.

## 3 FIX 2: S5-2 no_row_members copies accepted row ids

**Defect dry run** (p5/dry2.py section 3; MEASURED): on live checks_s5.py, an S6 spec copy with a 7th hanger row hanger_90_99 plus its allocation entry gives S5-2 pass, "66 scope rows ... 77 allocation entries". The new hanger's end fittings are never asked for.

**Edit.** In s5_spec.yaml s5_checks S5-2 no_row_members, replace the literal lists:
```
      - {member: "{k}/bracket", k_from: "^home_switch_[a-z]$", spec: s3, named_in: "s3_spec.yaml not_drawn home-switch bracket"}
      - {member: "{h}/end_fittings", h_from: "^hanger_\\d+_\\d+$", spec: s6, named_in: "s6_spec.yaml not_drawn hanger clevis tabs and pins"}
```
In checks_s5.s5_2, derive the values from the accepted spec rows and delete the prefix-row branch (U4), which can no longer fire:
```
        var = next(k for k in nr if k.endswith("_from"))
        rx = re.compile(nr[var])
        for v in [str(r.get("id")) for r in specs[nr["spec"]][1].get("features") or [] if rx.match(str(r.get("id")))]:
            m = nr["member"].format(**{var[:-5]: v})
            no_row.add(m)
            if m not in members:
```
This edits the s5_checks block of a signed but unaccepted spec, so it needs the Designer's re-sign. No accepted record reads s5_spec.yaml.

**Dry run** (p5/dry5.py, dry2.py; MEASURED):

| Case | S5-2 |
|---|---|
| Z: live S3, S6, derived lists | pass, 65 scope rows to 76 entries (equal to today) |
| S6 copy with hanger_90_99 | fail 1: "no-row member hanger_90_99/end_fittings maps to no allocation entry" |
| S3 home_switch rows renamed (k_from matches none) | fail 3: "allocation member home_switch_a/bracket resolves to no scope row ..." (U6, already under S5-2-B4) |
| S5-2-B5 plant | fail 1 per dropped member (U5) |

## 4 FIX 3: ALLOC judges the record as written; two ceremony branches cut

**Defect dry run** (p5/dry3.py, run_sketch s5 --rev 0 in-process into p5/run/; MEASURED, 17.8 s):

| run_sketch | ALLOC | Record `allocation` |
|---|---|---|
| live | pass | 76 entries |
| `rec["allocation"] = hook["allocation"]` deleted | pass | absent |

ALLOC-Z, B1 and B2 call record_allocation and judge the dict it filled, so all three stay green on that deletion. X2-3 runs its S5 branch only on an accepted S5 record, which leaves the gap open until after `--accept s5`.

**Edit (a), check_sketch.run_sketch.** Drop `results.append(safe(alloc_check, "ALLOC", spec, hook))` from the hook block and keep the error row on an exception. After the record copy line, append:
```
    if (hasattr(smod, "allocation") or spec.get("allocation") is not None) and not any(r["id"] == "ALLOC" for r in results):
        ar = safe(alloc_check, "ALLOC", spec, rec)   # judged on the record as written
        ar.update(z_result=tally.get("ALLOC", {}).get("Z", ""), b_result=tally.get("ALLOC", {}).get("B", ""), source=source_of(s, "ALLOC"))
        results.append(ar)
        rec["checks"] = results
```
The S5 stub guard (STUB_EXPECT guard ALLOC) then turns red on any run where the copy is deleted.

**Edit (b), check_sketch.alloc_check.** Delete the "is not a spec allocation member" and "listed {n} times" branches (U20, U21): evaluate_allocation maps the spec list 1:1, and S5-2 judges that list for both. Keep the no-list (B1), lacks member or stock (B3, FIX 1) and absent (B2) branches. Those three are the X2-3 interface.

**Dry run** (p5/dry4.py; MEASURED):

| run_sketch | ALLOC | Record `allocation` |
|---|---|---|
| edit (a) | pass, "carries allocation, 76 entries" | 76 |
| edit (a), copy line deleted | fail, "s5_checks_r0.json carries no allocation list (spec allocation block, 76 entries)" | absent |

Selected runs after the edit: the ALLOC family, the S5 stub run (s5 --rev 0, 18 s), the DEPS family (run_sketch path, as P4 selected) and --fast. The gate is unchanged, so S1 to S4 and S6 records stay unchanged (section 1 row 5).

## 5 Harness items

**H-S5-1 (a) and (b): FIX 4 (edit and dry run; the edits are additive).**

Edit (a), check_stack.eval_expr, Subscript branch:
```
        if isinstance(n, ast.Subscript):
            if isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, str):   # H-S5-1 (a): key[i]['field']
                return ev(n.value)[n.slice.value]
            return ev(n.value)[int(ev(n.slice))]
```
Edit (b), sketch_common.label_text:
```
    v = P.get(lab["key"]) if lab.get("key") is not None else None   # H-S5-1 (b): an expr label with no key
```
Edit (c), checks_s5._ev: drop the `_SUBS` rebinding, which leaves one expression path (`check_stack.eval_expr(expr, P, {})` behind the None and number guards). Update the module docstring and the s5_spec.yaml header comment (form (1)) to match.

Dry run (p5/dry2.py section 4, both edits applied in-process from the live source; MEASURED):

| Probe | Pre-change | Post-change |
|---|---|---|
| eval_expr("stock.on_hand[0]['length']") | ValueError: unsupported expression node Constant | 1540.0 |
| label_text over 27 labelled S5 rows | 2 ok, 25 raise (KeyError 'key') | 27 ok; rip_oh_728_1 "rip offcut, scrap, height 27 (mm)"; oh_1540_1 "30-6060 #1, unused 1540 (mm)"; left_oh_728_1 "left 665 (mm)" |
| K4 on the s5 stub | error | fail, cause content (matches STUB_EXPECT) |
| K4-S5-Z: draw_s5 plus one text per labelled row from label_text (gid label:<id>) and the figure note; spec copy with callout_kerf leaders_to [oh_728_1] (FIX 5) | error (KeyError 'key') | pass, "27 label(s) carry their key value ..." |
| K4-S5-B: as Z, oh_1540_1 printed 1504 | error | fires 1: "label '30-6060 #1, unused 1504 (mm)' number differs from expr stock.on_hand[0]['length'] = 1540" |

Both edits replace a raise and leave every other path untouched. No accepted spec (S1 to S4, S6) holds a string subscript or a label with expr or value_from and no key (0 rows each, MEASURED), and no manifest entry expects either raise (grep 0). Selected runs: K4-S5-Z, K4-S5-B, the S5-x and ALLOC families (checks_s5._ev), and --fast. A full or K4-family run is ceremony here. The harness fingerprint changes, so the next run of record covers it (orchestrator). Add `labels=True` to draw_s5 for the two fixtures.

**FIX 5 (spec, to The Engineer with the Designer's sign-off): callout_kerf needs leaders_to.** Dry run (p5/dry2.py, MEASURED): K4 on the labelled fixture drawn from the signed spec fires 1 issue, "callout_kerf: own leader (18.00, -750.00) to (21.00, -720.00) has no end on the ink of a leaders_to row". With leaders_to [oh_728_1] it is clean. With leaders_to [seg_bracket_guide_a] it fires 1 (the tick sits at the arm end, off the arm ink). Edit: add `leaders_to: [oh_728_1]` to the callout_kerf row, or have the drawing pass use the S6 form with no own artist. One of the two before the 1.6 (d) script.

**H-S5-2, table Axes: ruling.** Before the drawing pass (1.6 (d), The Engineer):
- FIGURE_LAYOUTS["s5"] places `main` across the top and `bought_table` full width below it. Rectangles are the Designer's.
- K3 judges an Axes whose spec inset carries `table: true` for title (view) and its Axes id only. The table may switch off axis, grids and aspect.
- New K3 branch: a table Axes rectangle must not overlap the main Axes.
- Z, K3-T-Z: draw_s5 with the table Axes axis off, at its FIGURE_LAYOUTS rectangle. It passes, and it is red if the table skip is deleted (the axis-off inset then fails (mm) and grids).
- B, K3-T-B: table rectangle INSET_RECT (over the bars). Fires 1, "overlaps the main Axes".
- Selected runs: the K3 family and --fast.

**Record deps: ruling.**
- The accepted records and specs part is done and holds. The r0 deps carry certifiers s1_checks_r16, s2_checks_r16, s3_checks_r14 and s6_checks_r7 with SHA-256, plus spec_read s1, s2, s3 and s6_spec.yaml (MEASURED). The existing DEPS certifier branches judge them. If the certifier lines are lost, spec_read still catches every spec edit.
- `files_read` for the block-out sheet and step2_lift_decision.md is not needed in 1.6. A reissued sheet is a new dated file, which means a spec edit, and that changes the spec SHA-256 in deps. X2-3 re-reads R2-4 against the S5 allocation at every step2_check run.
- Carried to the Step 4c sketch pass (Design Note 53 (5)), with a DEPS Z and B at that time.

**keys_read scope: ruling.**
- The r0 record reads 60 keys, among them the drill-stack keys through evaluate_spec and check_stack.reported (MEASURED).
- The cost is false staleness only: a drill-stack key change marks S5 stale, and a re-run takes 18 s. The summary also prints drill-stack lines. The record moves no accepted record.
- Carried to the Step 4c sketch pass (Design Note 53 (5)) with a KRS Z and B. No change in 1.6.

## 6 Runs, selection, times

No file under docs/sketches, research/ or tests/ was edited. Every dry run used scratch copies or in-process patches of the live source (D:\Unleashed Robotics\_scratch\cutjig\open3\p5\: dry.py, dry2.py to dry5.py, rf/, run/, logs dry1.log, dry2.log). No harness controls run was needed for a change of mine. P4's `--only "S5-*,ALLOC*,DEPS"` (Z 12/12, B 28/28) and `--fast` (1431.9 control-s, 167.1 s wall) stand for the unchanged files (SHA equal, header).

| Run | Result | Time (MEASURED) |
|---|---|---|
| dry.py section 1: 19 deletions x 16 live controls | 19 of 19 deletions leave 16/16 matching | 132.3 s |
| dry.py section 2: 9 proposed Bs, live and per covered branch | 9/9 match live; 23/23 deletions red | 33.9 s |
| dry2.py: hanger list; H-S5-1 pre and post; K4 stub and fixture; callout variants | section 3 and 5 tables | section 4 core 1.0 s after imports |
| dry3.py: run_sketch s5 r0, live and copy deleted | ALLOC pass both; allocation 76 and absent | 17.8 s |
| dry4.py: FIX 3 (a), and with the copy deleted | pass with 76; fail with none | about 36 s (2 runs) |
| dry5.py: derived no_row lists | Z pass 65/76; 3 B cases fire | under 15 s |

TMP (D:\Unleashed Robotics\_scratch\cutjig\tmp): 2 entries before (mpl, system-commandline-sentinel-files). The in-process runs of s5_2_b2 and s5_4_b1 left 38 folders (s5_2_b2_*, s5_4_b1_*), which I deleted. 2 entries after. No .pyc under docs/sketches (PYTHONDONTWRITEBYTECODE=1).

Fix pass after these FIXes (The Engineer): the S5-x, ALLOC, K4-S5 and K3-T families; the DEPS family (FIX 3 touches run_sketch); s5 --rev 0 and `--baseline s5` (expect 12/12); --stale (0 differences); --fast (budget 1660 control-s, 180 s wall). New controls: 9 (FIX 1) + 2 (FIX 4) + 2 (H-S5-2) = 13, all full tier. About 0.2 to 1 s each in-process (MEASURED for the 11 dry-run ones).

## 7 Signature

**NOT SIGNED** on the S5 checks and the allocation hook. Open: FIX 1 (19 branches without a B; 17 after FIX 2 and FIX 3 (b) remove three and FIX 1 covers the rest), FIX 2 (copied row ids), FIX 3 (ALLOC judges the hook dict). FIX 4 and FIX 5 gate the drawing pass, not the (c) sign-off. One raiser re-check after the fix pass.

## Gameplan lines to change

1. Detail 1.6 check table, row S5-1 (l.437). Supersedes step1.6_engineer_redfirst.md item 1.
Old:
```
| S5-1 | Per stock length, assigned pieces at most the on-hand quantity | Base allocation only | One 1540 assigned five times | `stock.on_hand` DECLARED |
```
New:
```
| S5-1 | Per stock length, assigned pieces at most the on-hand quantity (distinct bars used per stock.on_hand entry at most qty; every bar row resolves to an entry and a piece 1 to qty; every on_hand source is a bar row); drawn: every bar at its length | S5-1-Z: signed spec, 7 of 17 bars assigned (fixtures/s5_fixtures.py, 1.6 (c)) | S5-1-B1: one 1540 assigned five times (sources oh_1540_1 to _5 and bar row oh_1540_5; 3 issues); S5-1-B2: bar oh_644_1 drawn 10 short; S5-1-B3: on_hand source oh_999_1, no bar row | `stock.on_hand` DECLARED |
```

2. Detail 1.6 check table, row S5-2 (l.438). Supersedes step1.6_engineer_redfirst.md item 2.
Old:
```
| S5-2 | Every frame member in the accepted S1, S2, S3 and S6 specs and the Step 2 record maps to a stock length or to the extra-cut table | Fixture from the specs | One member unmapped | specs |
```
New:
```
| S5-2 | Every member in scope of the accepted S1, S2, S3 and S6 specs (latest accepted record's spec) and the Step 2 record maps to a stock length, a bought line, a held row or the extra-cut table; every piece of base_frame and top_tie_plate; no-row members (home-switch brackets, hanger end fittings) derived from the accepted spec rows; no member twice, none outside scope; one-tube premise on the three columns (rows contiguous, rows sum to the length); drawn: every on_hand member's segment row | S5-2-Z: live accepted specs and R2-4 (reads_live), 65 scope rows to 76 entries | S5-2-B1: spec row bracket_guide_c unmapped; B2: Step 2 record member rail_d unmapped; B3: frame_upper_a premise length one kerf over its rows; B4: bracket_guide_a twice and plant_x outside scope (2); B5: base_frame/end_2 and home_switch_b/bracket dropped (2); B6: frame_upper_b premise rows swapped; B7: segment row seg_base_frame_end_1 removed | specs; step2_lift_decision.md R2-4 |
```

3. Detail 1.6 check table, row S5-3 (l.439). Supersedes step1.6_engineer_redfirst.md item 3.
Old:
```
| S5-3 | Each member's cut length at most its source length | Fixture from the specs | A 1000 mm member from a 980 | `stock.on_hand` DECLARED |
```
New:
```
| S5-3 | Each member's cut length at most its source length, kerf included (`stockmap.kerf` ASSUMED; a whole length takes no kerf); agree premises; rip at most profile.height - kerf; bought tube plans; drawn: segments and leftover at their lengths | S5-3-Z: signed spec, 728 #1 leaves 665.0 | S5-3-B1: a 1000 mm member from a 980 (2 issues); B2: seg_bracket_guide_b drawn 5 long; B3: base_frame/rail_1 agree off by 1, bracket_guide_a rip profile.height, a fourth column on tube length 1 (3); B4: left_oh_728_1 drawn 5 long | `stock.on_hand` DECLARED; `stockmap.kerf` ASSUMED |
```

4. Detail 1.6 check table, row S5-4 (l.440). Supersedes step1.6_engineer_redfirst.md item 4.
Old:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9 (part, quantity, stock, finished size within print rounding), sizes evaluated from the keys | The issued sheet `docs/blockout/blockout_2026-12-04.md` | Column a at 1975.40 | block-out sheet; overlay keys |
```
New:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9 (part, quantity, stock, finished size within print rounding), sizes evaluated from the keys; drawn: every bought_table row in the inset | S5-4-Z: the issued sheet `docs/blockout/blockout_2026-12-04.md` | S5-4-B1: column a at 1975.40 (sheet copy); B2: table row hld_l34 not written; B3: sheet copy with row 2 part, row 4 stock, row 6 qty and row 7 size count changed (5 issues) | block-out sheet; overlay keys |
```

5. Detail 1.6 check table: insert the ALLOC row after the S5-4 row (l.440). Supersedes step1.6_engineer_redfirst.md item 5.
Insert after:
```
| S5-4 | Each raw-stock row of the bought table equals the block-out cut list rows 1 to 9
```
New:
```
| ALLOC | The written record of a sketch whose spec declares an allocation block carries `allocation`, one entry per spec member, each with member and stock, none missing (check_sketch.alloc_check on the record as written; guard on the S5 stub) | ALLOC-Z: live spec through check_sketch.record_allocation, 76 entries | ALLOC-B1: hook disabled (ALLOC_B), record without allocation; B2: bracket_guide_c dropped from the hook list; B3: carriage_a stock blank (2 issues) | STOP S5-0 item 4 (Design Note 53 (4)) |
```

6. Detail 1.6, Record interface line (l.433), fragment. Supersedes step1.6_engineer_redfirst.md item 6 and step1.6_engineer_spec.md item 2.
Old:
```
written by the record writer from `checks_s5.py` (hook added at 1.6 (c) with its own Z and B)
```
New:
```
written by `check_sketch.record_allocation` from `checks_s5.allocation(ctx)` (one dict per spec allocation entry {member, class, stock, source, cut_mm, qty, rows, table, flag, hold_line, specs, source_length_mm, rip_mm, agree_mm, size_mm}; only when the checks module defines allocation(), so S1 to S4 and S6 records are unchanged; judged by ALLOC on the record as written, controls ALLOC-Z, B1 to B3 at 1.6 (c), research/sean/cr_scratch/step1.6_engineer_redfirst.md and step1.6_software_engineer_redfirst_check.md FIX 3); S5-2 names the accepted S1, S2, S3, S6 records it reads in deps.certifiers; the block-out sheet and step2_lift_decision.md carry no deps entry (dated sheet name in the spec; X2-3 re-reads R2-4), `files_read` to the Step 4c sketch pass
```

7. Detail 1.6: insert the harness line after the Record interface line (l.433).
Insert after:
```
X2-3 fails on a record without it and on a missing `rail_c`, `carriage_c` or `ring_ear_c`.
```
New:
```
Harness at 1.6 (Software Engineer rulings, research/sean/cr_scratch/step1.6_software_engineer_redfirst_check.md section 5), before the drawing pass: H-S5-1 `check_stack.eval_expr` string subscripts and `sketch_common.label_text` expr labels with no key (K4-S5-Z, K4-S5-B); callout_kerf leaders_to or the S6 callout form; H-S5-2 FIGURE_LAYOUTS s5 (table full width below the bars) and K3 on a `table: true` Axes (title and Axes id; rectangle clear of the main Axes; K3-T-Z, K3-T-B). keys_read scope (drill-stack keys in the S5 record) and record `files_read`: to the Step 4c sketch pass (Design Note 53 (5)).
```
