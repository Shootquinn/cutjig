# S3 r12 visual gate (M1, Step 1.5 (f), s15r3)

## Corrections to the brief

None. Pixel observations MEASURED on the saved PNG; spec values DECLARED. Controls: see s6_visual_gate_r4.md section 1.

## 1. Rubric (V1, V5 to V10)

| Item | Verdict | What I see |
|---|---|---|
| V1 | PASS | Floor at z_S 0 at the bottom; NEMA 17 c (grey) hangs under the anchor block on standoffs at z_S about 950 to 1000; gold nut in the ring housing. |
| V5 | PASS | Screw c vertical; fixed anchor (two ball pairs) at the bottom, z_S about 1045 to 1060; radial top guide at z_S 1920 at the top; nut on the ring at z_S about 1085. |
| V6 | PASS | Rectangles in the section; circles only in the inset and as bearing balls. |
| V7 | PASS | Screw with fixed anchor and locknut, floating nut in its boss, radial guide; motor as body, shaft and standoffs; steel-tube column c as two thin hatched walls; ring with the drive stack at u > 0. |
| V8 | PASS with NOTE | Labels legible, none overlapping; closed class NOTE N1. |
| V9 | PASS | See section 3. |
| V10 | PASS | Couplings and lift motor at z_S 950 to 1035 under the anchor, well above the kneeling hand zone at r <= 115; ring held at park on the self-locking lead (label). |

Rubric additions: section handedness PASS (screw c and member c left, pinion c and NEMA 23 c right); inset handedness PASS (+X right, +Y up, theta counter-clockwise, screws at 30 / 150 / 270 on r 205, A-A on x 0 with arrows toward -X).

## 2. Change against r9

- Lift moved up with configuration (A): anchor at z_S about 1045, top guide at 1920, nut stations at 1866.34 (park) and 1741.34 (start). Reads correctly.
- Tr14x3 screw label, lambda 4.37 deg; S3-2 span K 0.7, L_t 870 as a red dimension from guide to anchor. Reads.
- Column c steel tube 60 x 60 x 4, length 1936 (was 30-6060 star hatch). Reads.
- Cut 1000 N replaced by the stall-down reaction 1928.02 N at the tip; opposed red arrows under the nut for tension. Reads.
- TOP-END BLOCK and gear removed; back cap, bevels, support box and motors drawn at u > 0; stabilizer ring at tip + 88.5. Reads.

## 3. V9

From the figure: screw c is anchored at the bottom in a fixed two-bearing block on its bracket arm, guided radially at the top guide (z_S 1920), driven by the NEMA 17 hanging under the anchor, and synced with the other two by one controller with three drivers and home switches; the stall-down fault puts the screw in tension (opposed arrows under the nut, 409 N); the self-locking Tr14x3 lead holds the ring with power off; the screw segment of the stall-down loop closes from head through core, collet, receiver, base, member c, anchor arm and block to the nut and ring (note).

Spec question answered in each part.

## 4. Findings

None.

## 5. NOTEs (closed, Design Note 38 R1)

- N1 (leader inside a part): the "floating nut, radial float 0.5" leader runs inside the screw outline for a stretch above the nut before it reaches the nut.

## 6. Verdict

S3 r12: PASS, 0 findings.

## Gameplan lines to change

none


Orchestrator: score the controls against the key (orchestrator only); 5/5 matched; round s15r3; key file outside the tree.
