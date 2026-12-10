## Corrections to the brief

| # | Brief | Reading | Tag |
|---|---|---|---|
| 1 | Persona names are banned in release text (Appendix A) and the brief asks for "Quinn's release" | The outline sentence R2 says "the top-end release"; Quinn is named in its bracket. The writer decides whether the release names him | DECLARED |
| 2 | Brief: restate "tower 299.0, ring-to-boss 11.0, both lobe radii" with params keys | `ring.lobe_r_out` and `ring.lobe_half_width` are not leaves of `params.yaml`; ring-to-boss has no leaf. Brackets cite the plan Corrections row 8 and `top_guide.stop_face_z` | MEASURED |
| 3 | `print_list.md` | Lines 3 and 25 still read 297.6 against the table's 297.0; `bom.md` line 52 still reads "buy with machined ends if offered" | MEASURED |

## 1. The 15 gaps

| Gap | Closed by | How |
|---|---|---|
| O-02 floor strips | retirement (O-02, DN 63 (q)) | G4 floor-strip clause and the O-02 map rows removed |
| O-04 ledger | CN2 | the Covers and Needs column is committed in the line; "before the stem is set" is in the line |
| O-06 265.04 | retirement (O-06) | both lobe radii stay in ST4 as the reason the ring group precedes the arms, per the brief |
| O-08 hold | CN3, ST4, TM7 | wood blocks, one per column, until the lead screws engage; stop-sleeve text deleted; OPEN-B asks the block height |
| O-10 counts | FC1 to FC8 | count x size per stage, checked by hand against `bom.md` (T-nuts 102 + 6 = 108, M6 x 22 36 + 8 = 44, M4 x 16 96 + 24 + 24 = 144, M5 inserts 60 = 6 + 24 + 12 + 18, heat-set M4 24, M6 12) |
| O-11 table cell | retirement (O-11) | the per-number table cites in the old G15, G16, G21, G23 are gone |
| O-13 tools and electrics | T2, TM4; tool list by retirement (O-09, O-13 tool half, DN 63 (q)) | T7 tools table, trestles, tommy bar, feeler set and straightedge removed |
| O-14 phrases | CN2, CN1, L1, ST2, ST5, TM9, TM10 | "before the stem is set", "locked out", "enable lamp", "coplanar", "box beside foot c", "bottom end" each sit in a line |
| O-17 lamp, electrics | ST8, TM5, T2, FC8 | OPEN-2 tag removed; the four items are BOM rows per K-17 |
| O-23 glossary | retirement (O-23) | 44 glossary lines replaced by 10 terms the kept rows use (TM1 to TM10); mesh and hood fixed per validation Corrections 8 and 9 |
| O-24 Q3 | T3 | rails and blocks with counts and ownership |
| O-25 third reader | X2 | the 1540 to 1450 control is stated |
| O-26 stage lines | retirement of the row (O-26); the eight stages ST1 to ST8 stay because the brief asks for named stage groups | each stage has one topic sentence |
| O-28 | merged into O-08 | CN3 |
| K-17 | T2, TM4, FC8 | supply, isolator and tag as bought rows with model or standard and buy count; three drivers on hand, Vref 0.75 V, buy 0 |

## 2. Lines removed under DN 63 (q)

Previous R11, R12 and GL01 to GL44 (O-23 glossary); G6 prep detail and G8 (tower re-read); G14 (stop sleeve hold); G15 numbers as a constraint (O-06); G16, G17 keeper and strip detail, G18, G19, G20 (clearance exceptions, no builder action), G21 pad-shimming procedure (O-20), G22 detail; G23 and G24 cable route and OPEN-7 (O-18); T7 tools table (O-09, O-13); previous X2, X3 (O-26, O-27); previous Q5 (templates), Q9 (pads), Q10 (cable route) with O-19, O-20, O-18 and T-06, T-07. Previous 101 lines become 58.

## 3. Open tags left

- OPEN-A (R1): does Sean confirm the product statement for a reader outside the SBIR context?
- OPEN-B (ST4, CN3): how tall are the wood blocks, and is the ring group built on them or carried to them?
- OPEN-6 (L2): loading position (+125) or parking position (+130.16)?

PENDING S-n tags: 0. Ruled and closed: S-1 to S-5, OPEN-1, OPEN-2, OPEN-3, OPEN-4, OPEN-7 (section 10 of the outline).

## 4. Coverage and zero control

34 of 34 in-scope live rows mapped (O 12, T 11, K 11; K-07 and K-08 test `bom_stock_allocation.md` and `bom_purchased.md`); 7 of 7 Appendix B questions mapped; 0 uncovered; 0 line problems; 32 of 32 part names present in stage lines. Deleting the carrier line uncovers each question (Q1 R5, Q2 T5, Q3 T3, Q4 R4 and T10, Q5 CN2, Q6 L1, Q7 CN3) and O-08, O-15, K-17, T-05; deleting any single line over all 58 strands a row in 10 cases. Script and log: `D:/Unleashed Robotics/_scratch/cutjig/m875_w8_outline/coverage.py`, `run.log`.

## 5. Line count

58 outline lines (194 file lines). Writer notes: Quinn's 6 jaw couplings belong to the drill-ring drive, while `bom.md` carries 3 lift-motor shaft couplings; T2 and FC8 rely on the BOM rows that `bom.md` does not yet hold (grep isolator, lockout, supply: 0 hits).
