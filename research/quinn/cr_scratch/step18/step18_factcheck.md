# Step 18.2 Fact-Check

## Sources fetched (2026-12-21)

| file | URL | revision / edition | pages |
|---|---|---|---|
| `sources/ina228_slys021.pdf` | https://www.ti.com/lit/ds/symlink/ina228.pdf | SLYS021A, January 2021, revised May 2022 (first page header) | 48 |
| `sources/hx711_avia.pdf` | https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf | no revision or date printed | 9 |
| `sources/dm556_manual_v1.pdf` | https://cdn.shopify.com/s/files/1/0250/8347/8109/files/DM556.pdf (one search, exact title) | Version 1.0, (c)2009 (cover) | 2-up scan, manual pp. 1 to 30 |
| `sources/prusa_xl_product_page.md` | https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/ | page text, fetched 2026-12-21, HTTP 200 | n/a |

Triage: 108 sentences; (a) 97, (b) 11. Table in `step18_factcheck_triage.md`.

## Findings

| # | line | sentence | finding | source | proposed fix | owner |
|---|---|---|---|---|---|---|
| 1 | L169 | The drill group uses the X driver position ... Y position (Figure A1, Table A1). | UNVERIFIED. Figure A1 and Table A1 are placeholders in `report_draft_editor.md` (L221 to L228: caption and an HTML comment, no schematic, no rows). The copy holds no appendix text that assigns X and Y. Needs the drawn Figure A1 or Table A1. | report_draft_editor.md L221-L228 | none until the figure and table exist | Editor |
| 2 | L187 | Each DM556 opto input draws 7 to 16 mA (Leadshine, 2009). | VERIFIED. "Logic signal current 7 / 10 / 16 mA" (min / typ / max). Arithmetic S2: 3 x 16 mA = 48 mA, correct. | DM556 manual p.2, Electrical Specifications | none | Editor |
| 3 | L199 | The DM556 must have a minimum of 20 V (Leadshine, 2009). | VERIFIED. Supply voltage +20 min, +36 typ, +45 max VDC; P2 "+Vdc Power supply, 20~45 VDC". | DM556 manual p.2; p.4 Connector P2 | none | Editor |
| 4 | L259 | The 97 mV is in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). | VERIFIED. "Shunt voltage input range ... ADCRANGE = 0 ... -163.84 to 163.84 mV"; p.1 "±163.84 mV / ±40.96 mV". Arithmetic S1: 9.7 A x 0.010 ohm = 0.097 V = 97 mV, correct; 97 / 163.84 = 59 % of range. | SLYS021A p.5, 6.5 Electrical Characteristics; p.1 Features | none | Editor |
| 5 | L265 | A DM556 keeps the full current in its motor when the motor does not turn (Leadshine, 2009). | WRONG. The manual gives full standstill current only with SW4 ON; SW4 OFF sets half, and the automatic idle-current mode reduces current to 60 % one second after the last pulse. The design sets SW4 ON on all six drivers (`release/electrical.md` line 20). | DM556 manual p.10 Standstill current setting; p.11; p.2 Features | "A DM556 with SW4 set to ON keeps the full current in its motor when the motor does not turn (Leadshine, 2009)." | Editor |
| 6 | L265 | The constant comes from a fit to all samples (Table B1). | UNVERIFIED. Table B1 is a placeholder (L287 to L289: caption and comment, no rows). Needs the Table B1 rows. | report_draft_editor.md L287-L289 | none until the table exists | Editor |
| 7 | L277 | The inner face of each leaf has a radius of 67.5785 mm, and the outer face has a radius of 70.7535 mm (Figure B1). | UNVERIFIED. Figure B1 is a placeholder (L292 to L294). Needs the FreeCAD section with the two radii. Arithmetic S2: 70.7535 - 67.5785 = 3.175 mm, correct. | report_draft_editor.md L292-L294 | none until the figure exists | Editor |
| 8 | L299 | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. | VERIFIED. Header "HX711 / 24-Bit Analog-to-Digital Converter (ADC) for Weigh Scales"; "Avia Semiconductor" in the description; no date printed, n.d. correct. | hx711_avia.pdf p.1 | none | Orchestrator |
| 9 | L303 | Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0). | VERIFIED. Cover: "User's Manual For DM556 Fully Digital Stepping Driver, Version 1.0, (c)2009"; "(c)2009 by Leadshine Technology Company Limited". | DM556 manual cover | none | Orchestrator |
| 10 | L307 | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. URL | WRONG (title). Page H1 and og:title product name: "Prusa XL+ Single-Tool". "Original" is absent from the product name. URL resolves, HTTP 200. | prusa_xl_product_page.md header lines (H1, og:title) | "Prusa Research. (n.d.). *Prusa XL+ single-tool* [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/" | Orchestrator (locked; Step 20 list) |
| 11 | L311 | Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet]. | VERIFIED. Title matches p.1; document number SLYS021A; revised May 2022, year 2022 correct. | SLYS021A p.1 header | none | Orchestrator |

## Citation match

In-text citations in the copy: Leadshine, 2009 (L187, L199, L265) and Texas Instruments, 2022 (L259). Both match their References entries by author and year. The Avia (n.d.) and Prusa Research (n.d.) entries have no in-text citation in the copy; their citations are in locked text (`report_draft_editor.md` L239 and L160), out of scope.

## Status

WITHHELD. Row 5 needs the Editor fix. Row 10 goes to Quinn through the Step 20 list. Rows 1, 6 and 7 are re-checked when Figure A1, Table A1, Table B1 and Figure B1 have content; signature follows those three checks and the row 5 fix.
