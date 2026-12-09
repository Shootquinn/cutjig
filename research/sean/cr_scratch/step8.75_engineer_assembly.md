Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | "the pose set in results/probes/step8_sweep.json notes"; "the sweep record marks `moves: true`" | `notes` is `[]`. The sweep file has `dz_range [-500, 135.16]` and a `coverage.moving_added` id list. `moves` is a key of `parts_cache/step8/<part>.json`, not of the sweep. Moving designs (8): bottom_bracket (3), drill_ring (1), fastener_heads_mov (90), link_pipe (6), link_socket (6), roller_carrier (3), stabilizer_ring (1), top_bracket (3). fastener_heads carries `moves: false`. The build reads the flag from each JSON | MEASURED |
| 2 | pose dz "from params" | No params key holds the five offsets. `step8col.POSE_DZ` holds Quinn's (125, 0, -500, 125, 130); `step8lib.park_dz(p)` = `upper.park_z` - 947.84 = 5.16 is added to park and top_stop. Built table: load 125.00, start 0.00, capture_end -500.00, park 130.16, top_stop 135.16 | MEASURED |
| 3 | "Link.Placement is the only transform" (LLM-PLM 2.7) | True for `LinkTransform = False` (the default). With `LinkTransform = True` FreeCAD 1.1.4 composes the link placement with the Body placement (descent_pad_a at identity lands at world position). Built with False; test F-09 fails a link with True | MEASURED (exp/link1.py) |
| 4 | "open every source document before creating links" | Also required: the assembly document must be saved before `LinkedObject` is set, else `Owner document not saved`. The build saves under `jig_assembly.building.FCStd`, then writes the final file after a clean recompute | MEASURED |
| 5 | `--allow-missing` | `freecadcmd script.py --allow-missing` treats the flag as a file to open; the script never runs. Working forms: `freecadcmd build_parts/step8_assemble.py --pass --allow-missing`, or `STEP8_ASM_ALLOW_MISSING=1` | MEASURED |
| 6 | 34 designs, 6 pilots | 266 instances in parts_cache/step8 (sum over the 34 JSON records); pilot FCStds hold 10; 28 designs and 256 instances are missing | MEASURED |
| 7 | Pilot instances include moving parts | None of washer, descent_pad, t_stem, t_crossbar, jackscrew, holder moves. The moving path was proven on a scratch copy of the records with `descent_pad.json` flagged `moves: true` (parts_mov, asm_mov) | MEASURED |
| 8 | preflight_check (common.py) | `common.preflight_check` is body-level (volume, features, bbox of one Body); on an assembly it reports "no PartDesign::Body". `step8_assemble.py` defines its own `preflight_check` (same name, so the F-14 AST check applies) for the assembly | MEASURED |
| 9 | plan test homes | Plan rows name `test_process_repo.py` and `test_step8_assembly_placement.py`; the brief names `tests/test_step8_assembly_fcstd.py`. All rows are in the brief's file. `step8.75_se_plan_revision.md` does not exist yet; IDs used as at 3538030 | MEASURED |
| 10 | (found) | `parts_cache/step8/` holds six `*.FCBak` files from the pilot rebuilds (washer, descent_pad, jackscrew, t_stem, t_crossbar, holder). Outside my file set | MEASURED |

Files written

- build_parts/step8_assemble.py
- tests/probes/probe_step8_assembly.py
- tests/test_step8_assembly_fcstd.py
- research/sean/cr_scratch/step8.75_engineer_assembly.md
- results/step8_assembly_ledger.json: not written (full run only). Repo untouched otherwise: no output/step8/jig_assembly.*, no results/probes/step8_assembly.json.
- Scratch (D:/Unleashed Robotics/_scratch/cutjig/m875_w4_assembly/): parts/ (pilot copies + records), asm/ (partial run: jig_assembly.FCStd 5.3 KB, jig_assembly.step 1375 KB, ledger.json), asm_mov/, asm_bad/, asm_div/, parts_mov/, parts_div/, renders/ (20 PNG), probe_*.json, logs/, exp/.

Composition rule and pose mechanism

1. Rule. `Link.Placement = T(0, 0, dz) * Source.Placement`, `Source.Placement` = Placement of the Body (or proxy Part::Feature) in the part FCStd, `LinkTransform = False`. Fixed instances: dz = 0 at every pose.
   - descent_pad_a: Body.Placement = Rz(150 deg); link matrix row 0 = [-0.866, -0.5, 0, 0]; link world bbox minimum (-215.871, -6.001, 1232.39) = JSON minimum; at top_stop (moving scratch run) z + 135.16, x and y unchanged, rotation unchanged.
   - holder: identity; link bbox minimum (-90.659, -90.659, 118.139) = JSON.
2. Pose mechanism: one document, `Poses` spreadsheet. B1 (alias `pose_index`, 0..4) selects the pose; B4..B8 (aliases `dz_load` ... `dz_top_stop`) hold the dz; B2 (`dz_moving`) = the selected dz. Each moving link has the expression `Placement.Base.z = Poses.dz_moving + <source base z>`. Saved state: start. Reasons: one file carries all five poses; the probe sets B1, recomputes and reads placements headless (survives save and reload, shown on asm_mov); the same cell drives the GUI; the STEP is the saved start pose; a part rebuild changes no pose file.
3. Ledger (`results/step8_assembly_ledger.json`): per instance id, part, group (fixed or moving), `json_bbox_min` (world position at start), source placement, link placement at start, recorded source volume and extents; plus the pose table, park_dz, partial flag, missing designs and instances, sha256 of poses plus rows (also stored in the document Comment).
4. Preflight (F-14), before `App.newDocument`: no assembly means build. Existing assembly: ledger sha256 equals the Comment, link count equals ledger rows, each link placement equals its row (0.01 mm, 0.01 deg), each instance's part FCStd still has the recorded volume (1e-5 relative), extents (0.01 mm) and Body placement. A divergence prints by instance id, prints `STEP8_ASM_DIVERGED`, writes nothing. `STEP8_ASM_REBUILD=1` authorizes the overwrite and logs it. Added instances are listed, not divergences. Tolerances ASSUMED.
5. STEP: `Import.export(links)` from the assembly document after the final save, at the start pose. Result checked by re-import: 10 Part::Feature solids, volume 3513976.8 mm3 = link volume sum (the probe counts Part::Feature only; the App::Part container in the imported file doubles a naive sum).

Partial-run results (asm/, 10 links of 266 instances)

Command output: `STEP8_ASM_OK 10 links of 266 instances, 256 missing (28 designs: anchor_block, bottom_bracket, cleat_block, collet, column, descent_arm, descent_post, drill_ring, fastener_heads, fastener_heads_mov, foot_saddle, liftmotor, link_pipe, link_socket, loadcell_box, loadcell_carrier, loadcell_seat, motor_keepout, rail, roller_carrier, stabilizer_ring, stand_receiver, t_joint, tie_segment, top_bracket, top_guide, tower, wingnut), poses load=125.00,start=0.00,capture_end=-500.00,park=130.16,top_stop=135.16 ... 12.5 s`. Probe: `STEP8_ASSEMBLY_PROBE_OK assembly found, 10 links, 5 poses 3.9 s`.

- C-11: 10 of 10 present instances pass; 256 fail "link ABSENT". Residuals: link bbox minimum vs JSON at most 0.0006 mm (descent_pad y -6.00058 vs -6.001); link placement vs ledger 0 (same file). Ledger-present test fails by design on a partial ledger.
- F-11: five poses present, dz cell and selected dz equal params (130.16, 135.16). 50 of 50 present (instance, pose) cases pass (all fixed: unmoved); 1280 fail "link ABSENT". Moving path (scratch copy, descent_pad flagged moving, rotation 150 deg): 15 of 15 descent_pad cases pass, jackscrew and washer (fixed) stay unmoved, 50 of 50.
- F-09: 6 of 34 part tests pass (descent_pad, holder, jackscrew, t_crossbar, t_stem, washer); 28 fail by name, each naming its first missing instance; the count test fails "10 links vs 266 instances (256 short)".
- F-12 pass (STEP not older than FCStd, STEP volume equals link volume sum), F-08 pass, F-14 pass.
- Real known-bad: jackscrew_a link displaced 1 mm in a copy of the assembly: `instance jackscrew_a: C-11 link placement off the ledger by 1.000 mm, 0.000 deg`.

Red and green summary lines (venv, `tests/test_step8_assembly_fcstd.py`, 1659 tests)

- Red, repo as it stands, no probe file: `1635 failed, 24 passed in 84.97s` (the 24: 21 controls, F-14 on the new script, two invariants).
- Red, probe run on the repo (assembly missing): `1635 failed, 24 passed` (log logs/red_noasm.txt); first message per row reads `assembly FCStd MISSING`.
- Controls alone: `21 passed` plus F-14 (`22 passed, 1637 deselected`), with no probe. Controls built at test time from the records and tmp_path: zero (untouched assembly, 266 instances, 5 poses, passes every row), link +1 mm and +0.5 mm fire C-11, +0.005 mm passes, rotated 0.1 deg fires, bbox displaced fires, ledger edited fires, missing link fires F-09 and C-11 by name, extra link, LinkTransform True and wrong link target fire F-09, moving instance left behind in top_stop fires F-11 (park stays clean), fixed instance moved fires F-11, park without park_dz fires F-11, missing pose fires, STEP older than FCStd fires F-12 (equal mtime passes), STEP missing or wrong volume fires F-12, stale probe fires F-08, F-14 zero, no call, call after newDocument, call after a helper that creates the document.
- Green on the partial run: `1566 failed, 93 passed in 13.99s`. The 1566 failures are the absent instances (1280 F-11, 256 C-11, 28 F-09 parts) plus the F-09 count and the ledger-present test.
- Not red-first in the strict sense: the F-14 test and the controls pass on the script because the script exists; the baseline for F-14 is "script missing" (the test asserts the file exists).

Divergence demonstration (parts_div, asm_div, scratch copies; repo parts untouched)

1. Unedited copy: `PREFLIGHT jig_assembly.FCStd: match`, rebuild OK (logs/div_unedited.log).
2. washer copy edited (RingProfile p1_r and p2_r 86.0588 to 87.5, volume 3205.749): rebuild printed
```
  - instance washer (washer): part FCStd volume 3205.749 vs ledger 2192.124 (+1013.625 mm3)
  - instance washer (washer): part FCStd bbox X extent 175.000 vs ledger 172.118
  - instance washer (washer): part FCStd bbox Y extent 175.000 vs ledger 172.118
STEP8_ASM_DIVERGED
  ... jig_assembly.FCStd not written ... set STEP8_ASM_REBUILD=1 to authorize the overwrite (logged).
```
   sha256 of jig_assembly.FCStd, ledger.json and jig_assembly.step equal before and after (`sha256sum -c` OK x3).
3. `STEP8_ASM_REBUILD=1`: divergences logged, overwrite authorized, STEP8_ASM_OK.
4. Hand-edited link (jackscrew_a +1 mm in the assembly copy): `instance jackscrew_a: link placement off the ledger by 1.000 mm, 0.000 deg`, STEP8_ASM_DIVERGED.
5. Full run on the pilot-only folder without the flag: `STEP8_ASM_MISSING 28 of 34 designs have no FCStd ... (256 of 266 instances)` and `STEP8_ASM_FAIL`; nothing written.

Full-run command (at 8.75.16, all 34 FCStds in parts_cache/step8)

```
cd "D:/Unleashed Robotics/cutjig"
export TMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" TEMP="D:/Unleashed Robotics/_scratch/cutjig/tmp" PYTHONDONTWRITEBYTECODE=1
"D:/Program Files (x86)/bin/freecadcmd.exe" build_parts/step8_assemble.py        # run_in_background; success = STEP8_ASM_OK line, fresh jig_assembly.FCStd and .step
"D:/Program Files (x86)/bin/freecadcmd.exe" tests/probes/probe_step8_assembly.py  # STEP8_ASSEMBLY_PROBE_OK, writes results/probes/step8_assembly.json
"D:/Unleashed Robotics/_scratch/cutjig/venv/Scripts/python.exe" -m pytest tests/test_step8_assembly_fcstd.py -q
STEP8_ASM_MODE=render freecadcmd build_parts/step8_assemble.py                   # PNGs into output/step8/renders (or STEP8_ASM_RENDER_DIR)
```
Writes output/step8/jig_assembly.FCStd, output/step8/jig_assembly.step, results/step8_assembly_ledger.json. A later rebuild after any part change stops with STEP8_ASM_DIVERGED until STEP8_ASM_REBUILD=1. The probe imports the STEP for the volume check (`STEP8_ASM_STEP_VOL=0` skips). Expect long probe and render times with 266 links (the 30-6060 members dominate); run in the background.

Render status (C-12)

FreeCAD headless has no GUI view (`saveImage` needs FreeCADGui with a 3D view). The renderer runs inside freecadcmd: tessellation (default deflection 1.5 mm) and matplotlib Agg, painter's-algorithm orthographic projection, flat shading, moving group at full colour, fixed group darker, one frame bounds across the five poses. Output `<pose>_<iso|front|side|plan>.png`: 20 PNG for the scratch run at `D:/Unleashed Robotics/_scratch/cutjig/m875_w4_assembly/renders/` (asm_mov, 10 links, 46.6 s; one image checked by me: capture_end iso shows the three jack screws and pads shifted down against the T base and holder). The 10-link renders say nothing about the full jig. Visual gate NOT RUN: it needs an image-capable reviewer against the written rubric and Sean on the full-run renders. Viewer route if the painter's-algorithm output is too coarse for the full jig: `D:/Unleashed Robotics/_scratch/cutjig/view3d/export.py` tessellates `output/step8/*.step` (no README exists in that folder; the script reads SRC at line 2 and writes parts.json for the html viewers).

Open items

- Ledger keeps `json_bbox_min` from the records; after Quinn's 8.75.8c and D-1 regeneration the records and FCStds must agree, else C-11 fails by name (holder record already reads collar 181.3: the pilot holder FCStd copy matches it).
- Proxy designs (fastener_heads 77, fastener_heads_mov 90, motor_keepout 3) are Links to Part::Feature objects found by Label equal to the instance id; the converters must use that Label (the parity test FP-2 already requires it).
- Full-run time and the render time on 266 links are not measured.
