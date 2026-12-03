# Question batch 4 to Quinn (cut jig sketch phase, Step 1.5)

Date: 2026-12-02. Source: research/sean/gameplan.md Design Notes 37 (A9, A11, A16, C1), 40 R2 and 43, Open Questions N13 to N16; research/sean/cr_scratch/step1.5_manager_close.md (decision D5). Sean sent it at the Step 1.5 gate, after STOP M2 accepted S1 r14, S2 r14, S3 r12, S4 r6 and S6 r5. Batches 2 and 3 are still open. Quinn answers in the Answer column or a reply file; until answered, the sketches use the ASSUMED value.

| ID | Question | Feeds | Owner | Value used until answered (ASSUMED) | Answer | Date |
|---|---|---|---|---|---|---|
| B4-1 | Core face sphere against the drill head: with `drill.head_length` 70 the core face radius 71.44 puts the sphere pole 1.44 below the cutter tip, so the dome the iris leaves would be inverted. What are the head length and the face radius of the cut, and does the iris cut a sphere at all? | N13, S4 kerf and slice arithmetic, Step 4c | Quinn | figure: kerf line at the head top (`drill.kerf_standoff_jig` 70); slice arithmetic on the params 106.369 basis until Step 4c | | |
| B4-2 | Cutter-to-outer-barrel joint: what is its form (thread, flange, press fit, bolted ring), and who owns it, you or Sean? | N14, S6 joint callout, Step 4 | Quinn and Sean | S6 r5 draws the joint as declared in 12.1 | | |
| B4-3 | Iris and cutter envelope below the 70 head: what are the outer diameter and the axial length of the iris leaves and cutter, open and closed? | N15, S6, S4 core exposure, `core.min_exposed` | Quinn | `drill.head_length` 70; envelope inside the head | | |
| B4-4 | Lift stall: your 933 N (eta 0.33) lies 11.76 N above our Tr14x3 stall-up band of 749.99 to 921.24 N (stall-down band 999.98 to 1228.32 N). We size the lift from our band, using the S3 load table. Do you agree, or is there a load we have missed? | N16, S3 load table, Design Note 37 A9 and 1A | Quinn | S3 load table governs; no check reads 933 N | | |
