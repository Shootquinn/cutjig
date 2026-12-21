# Step 16.1 Writer log: report_draft_writer.md

Counts: support sentences 94 in, 103 out. Sentences changed 35 of 94 (31 reworded, split or joined; 4 moved with no word change). Cut 1. Split 12. Joined 2 (2 sentences into 1, twice). Moved 4. Squawk rows 0 (no `step16_ste_squawks.md`). Paragraphs added or deleted 0. Sentences moved to another paragraph 0. Line numbers are the same in the copy and the draft.

## Changed sentences

| Line | Id | Before | After | Rule |
|---|---|---|---|---|
| 3 | header | Step 15 engineering reporting copy: | Step 16 Writer draft: | TASK 2 |
| 34 | P2.2 | A second printed bracket attaches the top of the column to its top bar. | A second printed bracket attaches the top of each column to its top bar. | STE 9.4, parallel with sentence 1 |
| 53 | P3.2 | M4 screws in drop-in T-nuts attach each rail to the inboard face of its column. (third) | Same text, second | Rule 11: rail, then its attachment, then the blocks on the rail |
| 59 | P3.3 | A brass lead nut on each leadscrew attaches to the sled base with four M3 screws. (third) | Same text, first | Rule 11: names the lead nut before the sentence that moves it |
| 59 | P3.3 | Each leadscrew is a Tr10x8 leadscrew, and one turn moves its lead nut 8 mm. | Each leadscrew is a Tr10x8 leadscrew. One turn of the leadscrew moves the lead nut 8 mm. | Rule 1 split; rule 2 |
| 59 | P3.3 | With the 100-to-1 gearbox, one motor turn moves the sled 0.08 mm. | Thus, one motor turn moves the sled 0.08 mm through the 100-to-1 gearbox. | FRONTED fixed (Step 15 kept row); rule 3 transition |
| 73 | P4.2 | The sled base is 599 mm by 587 mm. The six PVC pipes are 722 mm long. | The sled base is 599 mm by 587 mm, and the six PVC pipes are 722 mm long. | Join for rule 19 (paragraph was 8 sentences) |
| 73 | P4.2 | Printed sockets with M5 screws attach each pipe end to the sled base or to the drill mounting ring. | (cut) | Rule 19 and TASK 5: L11 states the pipe connection; the M5 fastener size gives the reader nothing; number 5 removed for that reason |
| 73 | P4.2 | ...attach to the outer barrel near its bottom end. | ...attach near the bottom end of the outer barrel. | Rule 2 |
| 79 | P4.3 | The three support boxes are printed parts. / Each pinion shaft turns in two bronze bushings with flanges in a support box. | Each of the three pinion shafts turns in two bronze bushings with flanges in a printed support box. | Join; opens on L12's pinion shafts (structure.md, linking); PASSIVE kept row of Step 15 gone |
| 79 | P4.3 | The drill weight goes from the bevel ring gear... | Thus, the drill weight goes from the bevel ring gear... | Rule 3 transition |
| 105 | P5.4 | The 16-tooth pinions on the 96-tooth ring give the 6-to-1 reduction ratio. (third) | Same text, second | Rule 11: the pinions and ring stay the topic; the coupling closes the paragraph |
| 111 | P5.5 | The ball bearing is a full ring of 74 steel balls, 12.7 mm in diameter, on a pitch diameter of 302 mm. | The ball bearing is a full ring of 74 steel balls on a pitch diameter of 302 mm. Each ball is 12.7 mm in diameter. | Rule 1 split |
| 129 | P5.18 | The PTFE sleeve is 3.0 mm sheet, bonded with epoxy to the inner surface of the outer barrel. | The PTFE sleeve is 3.0 mm sheet. Epoxy bonds the sleeve to the inner surface of the outer barrel. | Rule 1 split; STE 3.6 active |
| 137 | P6.2 | Each collet is a printed PLA part with slots, 112 mm long. | Each collet is a printed PLA part with slots and a length of 112 mm. | Rule 26: dangling appositive |
| 170 | PA.1 | The motors that lift the sled use the Z, E0 and E1 positions. | The three lift motors use the Z, E0 and E1 positions. | STE 9.4: L9 and L33 name them lift motors |
| 176 | PA.2 | All six drivers use 1/8 microsteps, 1,600 steps for each motor turn. | All six drivers use 1/8 microsteps. Thus, each motor turn is 1,600 steps. | Rule 1 split; rule 3 |
| 188 | PA.4 | Each DM556 opto input draws 7 to 16 mA, and thus three inputs on one line draw a maximum of 48 mA (Leadshine, 2009). | Each DM556 opto input draws 7 to 16 mA (Leadshine, 2009). Thus, three inputs on one line draw a maximum of 48 mA. | Rule 1 split; citation on the clause the source states |
| 194 | PA.5 | ...= 9.0 mA, in the 7 to 16 mA input range. | ...= 9.0 mA. The 9.0 mA is in the 7 to 16 mA input range. | Rule 1 split |
| 200 | PA.6 | The DM556 must have a minimum of 20 V, and thus the 12 V supply cannot operate the drivers (Leadshine, 2009). | The DM556 must have a minimum of 20 V (Leadshine, 2009). Thus, the 12 V supply cannot operate the drivers. | Rule 1 split; citation on the clause the source states |
| 200 | PA.6 | The supply gives 9.7 A and 349 W, ... | The 36 V supply gives 9.7 A and 349 W, ... | Rule 2: "the supply" followed the 12 V supply |
| 206 | PA.7 | ...draws approximately 1 A, in the limit of the 5 A motor input of the RAMPS board. | ...draws approximately 1 A, less than the 5 A limit of the motor input on the RAMPS board. | Rule 26 |
| 212 | PA.8 | Each lift motor stops at its own endstop, and thus the three lead nuts stop at the same height. | Each lift motor stops at its own endstop. Thus, the three lead nuts stop at the same height. | Rule 1 split |
| 236 | PB.1 | ...when the iris starts to close and when it stops. | ...when the iris starts to close and when the iris stops. | Rule 2 |
| 236 | PB.1 | Marlin does not send the drill position, and thus the logger calculates the rotation angle of the drill from the G-code that it sends. | Marlin does not send the drill position. Thus, the logger calculates the rotation angle of the drill from the G-code that the logger sends. | Rule 1 split; rule 2 ("it" read as Marlin) |
| 248 | PB.3 | The air close before the core cut and the air close after it show changes in the zero of the load cell. | The two air close operations show changes in the zero of the load cell. | Rule 2; word economy |
| 248 | PB.3 | The data of a sample is correct only when the load-cell energies of the air close operations are not more than 2.2 J different. | The data of a sample is not correct when the load-cell energies of the two air close operations are more than 2.2 J different. | RIDDLE fixed (Step 15 kept row); same condition |
| 254 | PB.4 | Before each set of core cuts, the calibration uses masses of 0.2, 1, 2, 4 and 8 kg. | The calibration before each set of core cuts uses masses of 0.2, 1, 2, 4 and 8 kg. | LEFT fixed (Step 15 kept row) |
| 260 | PB.5 | At the 9.7 A supply limit, the shunt gives 97 mV, in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). | The shunt gives 97 mV at the 9.7 A supply limit. The 97 mV is in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). | LEFT fixed (Step 15 kept row); rule 1 split |
| 260 | PB.5 | The INA228 connects to the logger on I2C at address 0x40. (last) | Same text, third | Rule 24: the paragraph ends on the energy the load cell does not see, which PB.6 picks up |
| 260 | PB.5 | The trunk energy includes the work that closes the iris, and the load cell does not measure this work. | The trunk energy includes the work that closes the iris. But the load cell does not measure this work. | Rule 1 split; rules 3 and 13 |
| 266 | PB.6 | When a motor does not turn, its DM556 keeps the full current in the motor (Leadshine, 2009). | A DM556 keeps the full current in its motor when the motor does not turn (Leadshine, 2009). | LEFT fixed (Step 15 kept row) |
| 266 | PB.6 | The electrical cut energy, multiplied by one constant calculated from all samples, gives the load-cell cut energy. | The load-cell cut energy is the electrical cut energy multiplied by one constant, calculated from all samples. | Structure.md: verb next to subject |
| 284 | PB.10 | Each sample comes with a UCS value from a laboratory, and the result table shows this value adjacent to the specific energy. | Each sample comes with a UCS value from a laboratory. The result table shows the UCS value adjacent to the specific energy. | Rule 1 split; rule 2 |

## Check runs (final text)

| Command | Exit | Counts |
|---|---|---|
| `compare_locked.py report_outline.md report_draft_writer.md` > `step16_writer_locked_compare.txt` | 0 | 51 of 51 identical, differ 0 |
| `lockspans.py report_draft_writer.md --step 16 --report step16_writer_lockspans_report_draft_writer.md` | 0 | PASS 51 |
| `check_copy_numbers.py report_draft_writer.md report_outline.md step15_engineer_support_sentences.md --out step16_writer_copy_numbers.txt` | 0 | tokens 134, FAIL 0 |
| `check_ste.py report_draft_writer.md --step 16 --project ste_project.json --report step16_writer_check_ste_report_draft_writer.md` | 0 | FLAG 0 outside locked text; locked-span flags 27; project words 228 |
| `check_plain_order.py report_draft_writer.md --step 16 --report step16_writer_check_plain_order_report_draft_writer.md` | 0 | FLAG 0 outside locked text (COLON, SEMI, PUNCT, PERSON 0); locked-span flags 6 |
| `lockspans.py --strip report_draft_writer.md draft_writer_stripped.md` | 0 | written |
| `check_outline_openers.py --identical outline_stripped_16.md draft_writer_stripped.md` > `step16_writer_check_outline_openers.md` | 1 | 51 of 51 matched; NOTSAME 0, MISSING 0, EXTRA 0, DIFFERS 0; PUNCT 1 (Prusa References URL, standing ruling) |
| `citation_watch.py report_draft_writer.md` > `step16_writer_citation_watch.txt` | 0 | citations 9 in 9 paragraphs; flags 0; controls PASS |

## Kept plain-order rows

None. The 6 Step 15 kept rows (lines 59, 79, 248, 254, 260, 266) are fixed in text.

## Rule 19 paragraphs

- P4.2 (line 73) was 3 locked + 5 support = 8 sentences; now 3 + 3 = 6 (one cut, one join).
- P1.1 (line 13): Quinn's L2 alone is 11 sentences; not split.

## Items for Quinn (locked text)

- Arc, L2: the thesis names the jig's parts but not its purpose. The report resolves (Appendix B, L45) on specific energy, and the only sentence in section 1 that names specific energy is the support sentence after L2.
- Fact, L2 against L14: L2 says the planetary gearbox is "attached to the inner drill barrel"; L14 says "the gearbox is contained within the back cap" (thesis flag F1, Step 14.9; routed R10).
