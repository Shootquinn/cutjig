# Step 18.2 Triage

Copy: `step18_factcheck_input.md`. 108 sentences: 104 body sentences (headings excluded) and 4 References entries.

- (a) own design claims: 97. No row.
- (b) cited claims: 11 (7 body sentences, 4 References entries).

Arithmetic attached to a (b) row: L187 S2 (three inputs at 16 mA) and L259 S1 (97 mV at 9.7 A through 10 mOhm) are recomputed under the row of the cited sentence they feed.

| # | line | sentence | cited clause | citation |
|---|---|---|---|---|
| 1 | L169 | The drill group uses the X driver position on the RAMPS board, and the iris group uses the Y position (Figure A1, Table A1). | drill group on X, iris group on Y | Figure A1, Table A1 |
| 2 | L187 | Each DM556 opto input draws 7 to 16 mA (Leadshine, 2009). | opto input current 7 to 16 mA | Leadshine, 2009 |
| 3 | L199 | The DM556 must have a minimum of 20 V (Leadshine, 2009). | minimum supply 20 V | Leadshine, 2009 |
| 4 | L259 | The 97 mV is in the 163.84 mV input range of the INA228 (Texas Instruments, 2022). | INA228 input range 163.84 mV | Texas Instruments, 2022 |
| 5 | L265 | A DM556 keeps the full current in its motor when the motor does not turn (Leadshine, 2009). | full current at standstill | Leadshine, 2009 |
| 6 | L265 | The constant comes from a fit to all samples (Table B1). | constant from a fit to all samples | Table B1 |
| 7 | L277 | The inner face of each leaf has a radius of 67.5785 mm, and the outer face has a radius of 70.7535 mm (Figure B1). | inner radius 67.5785 mm, outer radius 70.7535 mm | Figure B1 |
| 8 | L299 | Avia Semiconductor. (n.d.). *HX711 24-bit analog-to-digital converter (ADC) for weigh scales* [Data sheet]. | title, author, year | HX711 data sheet |
| 9 | L303 | Leadshine. (2009). *User's manual for DM556 fully digital stepping driver* (Version 1.0). | title, year, edition | DM556 manual |
| 10 | L307 | Prusa Research. (n.d.). *Original Prusa XL+ single-tool* [Product page]. URL | title, URL | Prusa product page |
| 11 | L311 | Texas Instruments. (2022). *INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface* (SLYS021A) [Data sheet]. | title, year, document number | INA228 data sheet |
