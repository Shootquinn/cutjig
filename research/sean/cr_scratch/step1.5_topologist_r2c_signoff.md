## Corrections to the brief

1. The fix pass says the predicate is `MPath(block shrunk by TOL_Z, closed)` and calls it an exact path test. The code builds the block path from four vertices with `closed=True` (sketch_common.py l.5965). Matplotlib turns the fourth vertex into CLOSEPOLY (codes [1, 2, 2, 79], MEASURED), and a CLOSEPOLY vertex's coordinates are dropped. Two things follow (MEASURED, probes below):
   - The edge-crossing test loses the block's u0 edge, so a piece that crosses only the left side is not seen.
   - The filled-containment test reads the triangle (u0, z0), (u1, z0), (u1, z1). A piece wholly inside the upper-left half is not seen.

   The parent pieces (`Q`) are closed correctly, because their first vertex is repeated before `closed=True`. Only the block path is wrong.

Scratch: D:\Unleashed Robotics\_scratch\cutjig\open15\p9gt\. dry\docs\sketches is a copy of the live tree of 2026-12-02, with params.yaml beside it. Probes are in py\, logs in logs\ (only_block.log, probe_tri.log, probe_lug.log). TMP and TEMP were D:/Unleashed Robotics/_scratch/cutjig/tmp, PYTHONDONTWRITEBYTECODE=1. No live file was edited.

## 1 Per finding

| Item | State | Evidence (MEASURED) |
|---|---|---|
| TP1.5r2-1 block premise by exact overlap | OPEN, class repeat (the premise check misses a block that overlaps its parent; second instance) | The live controls match: `--only "BLOCK-*"` gives Z 1/1, B 3/3 (B, B2, B3 each 2 of 2), sibling_lint 0 over 6 pairs, 89.5 s at 4 jobs (only_block.log). Symmetric widenings fire on both codes: u -105..100, -100..105 and +-125 each give 2 (probe_tri.log). The live code misses four plants on S6 capture_end (a drawn back_cap piece added to the parent, probe_lug.log), shown in the table below. |

The four plants. Firings are per S6 section Axes, block u -100 to 100, z 1061.84 to 1146.11:

| Planted back_cap piece | Live code | Block path with first vertex repeated |
|---|---|---|
| lug u -112 to -95, z 1120 to 1130 (crosses only the u0 edge) | 0 | 2 |
| lug u 95 to 112, z 1120 to 1130 (mirror) | 2 | 2 |
| piece u -98 to -90, z 1120 to 1130 (inside, upper-left half) | 0 | 2 |
| piece u 90 to 98, z 1070 to 1080 (inside, lower-right half) | 2 | 2 |

The test is not symmetric under u to -u, so it is not the exact test the fix specified. No live drawing is affected, because BLOCK-Z is clean on both forms of the path.

**Fix (one line, for the orchestrator's ruling):** close the block path the way `Q` is already closed. Repeat the first vertex before `closed=True`: `MPath([p0, p1, p2, p3, p0], closed=True)`.

**Controls:** BLOCK-B4, the left lug above, planted 2. It is red on the live code (0 of 2). BLOCK-B5, the upper-left interior piece, planted 2, is also red on the live code (0 of 2). Both fire 2 with the fix (probe_lug.log). Both are planted in the same way as `_block_wide`: add a Polygon tagged `back_cap` to the S6 section Axes.

Class repeats: TP1.5r2-1 (block-premise class).

## 2 Signatures

| Rule | Signature |
|---|---|
| BLOCK (R4) admission, premise by exact overlap | NOT SIGNED: the block path drops its fourth vertex (Correction 1). It signs when the fix above and BLOCK-B4 and BLOCK-B5 land, with BLOCK-Z clean. |

## 3 Selection

- `--controls --only "BLOCK-*"` on the copy: Z 1/1, B 3/3, 4 controls, 89.5 s at 4 jobs.
- Probes: 8 S6 builds in probe_tri.py and 8 in probe_lug.py.
- No fast or full tier was run.

## Gameplan lines to change

1. Progress Log, insert after line 702.
Insert after:
```
| 1.5 | 2026-12-02 | P9d (Engineer) (`step1.5_engineer_revision_r2c.md`): TP1.5r2-1 exact block test, BLOCK-B3 (0/2 on the old grid, 2/2 live); D1 key-mark note entry; RST-B2 count dropped; dead VEC/LEAST branches deleted (PNGs byte-identical); S2 ring dashed outline not drawn and the note claim removed (finding P9d-1 to the Designer: one body needs lobe r_in <= 226.50). Redrawn to wip 10:47 to 10:56: S1 r12 19/19, S2 r13 18/18, S3 r11 16/16, S4 r4 14/14, S6 r2 19/24 (stale certifiers). `--only` touched families 0 mismatches; `--fast` 178.0 s, 1368.8 control-seconds. Scratch acceptance: S6 r2 24/24, S3-3 39. Next: sign-offs (Topologist, Designer, Software Engineer) and P8r M1 round s15r2. |
```
New:
```
| 1.5 | 2026-12-02 | P9d re-check, Topologist (`step1.5_topologist_r2c_signoff.md`): BLOCK-* match on a copy (Z 1/1, B 3/3). TP1.5r2-1 OPEN, class repeat: the block MPath has 4 vertices with closed=True, so the 4th becomes CLOSEPOLY and is dropped; the u0 edge is missing from the crossing test and containment reads a triangle. A back_cap lug at u -112 to -95 and an interior piece at u -98 to -90, z 1120 to 1130 fire 0 (their mirror images fire 2). Proposed fix: repeat the first vertex; BLOCK-B4 and BLOCK-B5 planted 2 each, 0/2 on live code. No drawing fires. BLOCK (R4) not signed. To the orchestrator for a ruling. |
```
