# S3 r13 M1 visual gate, R4 pass (Step 1.5 (f))

Reviewer: The Designer (M1, LLM-PLM 8.4c). Pixels read: `docs/sketches/wip/s3_jackscrew_section_r13.png` (4064 x 5693, R4 render). Controls: see s1_visual_gate_r15.md section 1. No spec row changed since R2; the figure reads as R2.

## 1. Rubric (V1, V5 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V1 | PASS | The floor is at z_S 0 at the bottom. NEMA 17 c (grey hatch) hangs under the anchor block at z_S about 950 to 1000. The gold nut is in the ring housing |
| V5 | PASS | Screw c is vertical. The fixed anchor is at the bottom (z_S about 1040 to 1060), the radial top guide at z_S 1920, the nut on the ring at about 1085 |
| V6 | PASS | Rectangles in the section. Circles only in the inset and as bearing balls |
| V7 | PASS | Screw with anchor, locknut, floating nut and radial guide; motor as body, shaft and standoffs; column c as two hatched walls; ring carrying the drive stack at u > 0 |
| V8 | PASS with NOTE | Text is legible and no two texts overlap. "fixed anchor, block 42" ends on the block. Closed class N1 |
| V9 | PASS | See below |
| V10 | PASS | Couplings and lift motor sit at z_S 950 to 1035 under the anchor, above the kneeling hand zone at r <= 115. The ring is held at park on the self-locking lead (power-off hold label) |

Handedness: section PASS (screw c left, theta 90 drive stack right); inset PASS (+X right, +Y up, theta counter-clockwise, A-A on x 0).

**V9.** Screw c is anchored at the bottom in a fixed two-bearing block, guided radially at z_S 1920 and driven by the NEMA 17 under the anchor; the three screws are synced by one controller with three drivers and home switches; stall-down puts the screw in tension (409 N, opposed arrows); the self-locking lead holds the ring with the power off. Matches the spec question.

## 2. Findings

None.

## 3. NOTEs (closed, Design Note 38 R1; not counted)

- N1: the "floating nut" and "screw c per screw" leaders run inside the screw outline. As R2.

## 4. Verdict

S3 r13: **PASS**. 0 findings.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 6/6 matched; round s2r2; key file outside the tree.
