# Step 19.5 DOCX and PDF rows: run report

DOCX `CoreCutterTestJig_Report.docx` sha256 bbaf8d4cb1885e7ea21a2b1694b0871cd4c49e3393c90676ae982d2715c27a05; PDF `CoreCutterTestJig_Report.pdf` sha256 3f72a05d0ffc2d58e00b6cde64131af5e75b49e790cd41c5e3a4a05cc1423efc; unchanged after the run: True.
Control fixtures in a temp folder (soffice exit 0). Controls: 65 PASS, 4 FAIL.

## Controls

| Row | Detector | Control | Case | Result | Observed |
|---|---|---|---|---|---|
| FB-01 | outputs and export | zero | zero.docx and its LibreOffice PDF | PASS | 0 hits |
| FB-01 | outputs and export | known-bad | pypdf-written PDF; missing DOCX | PASS | ['PDF not exported by LibreOffice Writer: Creator None, Producer pypdf', 'missing missing.docx'] |
| FB-02 | page setup | zero | Letter, 1440 margins | PASS | 0 hits |
| FB-02 | page setup | known-bad | A4 page fires | PASS | ['section setup (11906, 16838, 1440, 1440, 1440, 1440)'] |
| FB-03 | body text | zero | TNR 12, 0/80/259 | PASS | 0 hits |
| FB-03 | body text | known-bad | after 120 and an Arial run fire | PASS | ["spacing {'before': '0', 'after': '120', 'line': '259', 'lineRule': 'auto'} / The frame consists of a free-standing base, three ", 'font Arial 12.0 /  Bold words.', 'spacing {} / Second Title', 'font Times New Roman 14.0 / Second Title'] |
| FB-04 | tab indent | zero | tabs on body only, no firstLine | PASS | 0 hits |
| FB-04 | tab indent | known-bad | body without tab, caption with tab, firstLine fire | PASS | ['body without tab / The frame consists of a free-standing base, three ', 'body without tab / Second Title', 'caption with tab / \tTable A1. Electrical parts.', 'word/document.xml: 1 firstLine indent'] |
| FB-05 | title | zero | one 14 pt bold title | PASS | 0 hits |
| FB-05 | title | known-bad | second 14 pt bold title fires | PASS | ['14 pt bold paragraphs: 2'] |
| FB-06 | level 1 headings | zero | bold, underline, small caps | PASS | 0 hits |
| FB-06 | level 1 headings | known-bad | heading without bold fires | PASS | ['heading run bold False smallcaps True underline True Times New Roman 12.0 / 2 Frame Joints'] |
| FB-07 | heading levels | zero | '1. Frame' passes | PASS | 0 hits |
| FB-07 | heading levels | known-bad | '2 Frame Joints' (no period) fires | PASS | ['numbered heading without a period after its number / 2 Frame Joints'] |
| FB-08 | bold only in headings | zero | header row bold only | PASS | 0 hits |
| FB-08 | bold only in headings | known-bad | bold run in a body paragraph fires | PASS | ['bold in body /  Bold words.', 'bold in body / Second Title'] |
| FB-09 | italic list | zero | captions and reference titles only: 0 candidates | PASS | 0 candidates |
| FB-09 | italic list | known-bad | italic 'very' in body is a candidate | PASS | [('body', ' very', 'CANDIDATE'), ('body', 'bold', 'CANDIDATE')] |
| FB-10 | tables | zero | clear shading, widths equal, header bold | PASS | 0 hits |
| FB-10 | tables | known-bad | solid shading, width 1000, header not bold fire | PASS | ['table 1 r1 c0 shading solid', 'table 1 r1 c1 width 1000 grid 2704', 'table 1 header not bold / Class'] |
| FB-12 | reference list | zero | hanging 720, line 480, alphabetical | PASS | 0 hits |
| FB-12 | reference list | known-bad | no hanging and reversed order fire | PASS | ['indent {} / Texas Instruments. (2022). INA228 power ', 'entries not alphabetical: texas instruments. (; leadshine. (2009). u'] |
| FB-13 | byline | zero | exact byline | PASS | 0 hits |
| FB-13 | byline | known-bad | byline with an address fires | PASS | ["byline 'Quinn Morley, jig.builder@example.com'", 'P-EMAIL jig.builder@example.com'] |
| FB-14 | PDF integrity | zero | zero.pdf: text, TNR embedded, pages = Word (1) | PASS | 0 hits; fonts [('BAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('CAAAAA+TimesNewRomanPSMT', 'yes'), ('DAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('EAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('FAAAAA+TimesNewRomanPS-ItalicMT', 'yes'), ('GAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('HAAAAA+TimesNewRomanPSMT', 'yes')] |
| FB-14 | PDF integrity | known-bad | bad.pdf: Arial font; page count off by one | PASS | ['non-Times font FAAAAA+Arial-BoldMT', 'PDF pages 2, Word pages 3'] |
| PQ-08 | P-DASH on DOCX text | zero | zero DOCX | PASS | 0 hits |
| PQ-08 | P-DASH on DOCX text | known-bad | bad DOCX fires | PASS | [('—', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** ## '), ('--', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** ## '), ('--', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** # |
| PQ-08 | P-DASH on PDF text | zero | zero PDF | PASS | 0 hits |
| PQ-08 | P-DASH on PDF text | known-bad | bad PDF fires | PASS | [('—', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.'), ('--', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.'), ('--', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.')] |
| CS-09 | P-OLDNAME on DOCX text | zero | zero DOCX | PASS | 0 hits |
| CS-09 | P-OLDNAME on DOCX text | known-bad | bad DOCX fires | PASS | [('PSRU', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** ## ')] |
| CS-09 | P-OLDNAME on PDF text | zero | zero PDF | PASS | 0 hits |
| CS-09 | P-OLDNAME on PDF text | known-bad | bad PDF fires | PASS | [('PSRU', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.')] |
| CS-10 | P-INTCITE on DOCX text | zero | zero DOCX | PASS | 0 hits |
| CS-10 | P-INTCITE on DOCX text | known-bad | bad DOCX fires | PASS | [('params.yaml', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** ## ')] |
| CS-10 | P-INTCITE on PDF text | zero | zero PDF | PASS | 0 hits |
| CS-10 | P-INTCITE on PDF text | known-bad | bad PDF fires | PASS | [('params.yaml', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.')] |
| PQ-14 | leakage on DOCX text | zero | zero DOCX | PASS | 0 hits |
| PQ-14 | leakage on DOCX text | known-bad | bad DOCX: **, TBD, <!--, <p> fire | PASS | [('**', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** ## '), ('##', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold** ## '), ('[cite', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>. **bold |
| PQ-14 | leakage on PDF text | zero | zero PDF | PASS | 0 hits |
| PQ-14 | leakage on PDF text | known-bad | bad PDF: **, TBD, <!--, <p> fire | PASS | [('TBD', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.'), ('<!--', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.'), ('-->', 'The PSRU turns the sun — see params.yaml:21 and TBD *bold* <!-- note --> <p>.'), ('<p>', 'The PSRU turns the  |
| SR-07 | P-EMAIL DOCX and PDF | zero | DOCX built from zero.md, author 'Quinn Morley', and its PDF: all targets 0 | PASS | 0 hits |
| SR-07 | P-EMAIL DOCX properties | known-bad | DOCX whose core properties carry an address fires | PASS | [('jig.builder@example.com', '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-'), ('jig.builder@example.com', '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-')] |
| SR-07 | P-EMAIL PDF | known-bad | bad.pdf: author address in metadata (SR-07), C:\Users in text (SR-08) fire | PASS | [('jig.builder@example.com', '/Author jig.builder@example.com'), ('jig.builder@example.com', '<rdf:li>jig.builder@example.com</rdf:li>')] |
| SR-08 | P-PRIVATE DOCX and PDF | zero | DOCX built from zero.md, author 'Quinn Morley', and its PDF: all targets 0 | PASS | 0 hits |
| SR-08 | P-PRIVATE DOCX properties | known-bad | DOCX whose core properties carry an address fires | PASS | [('C:\\Users', '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-'), ('OneDrive', '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-')] |
| SR-08 | P-PRIVATE PDF | known-bad | bad.pdf: author address in metadata (SR-07), C:\Users in text (SR-08) fire | PASS | [('C:\\Users', 'The file sits in C:\\Users\\qm\\OneDrive. Figure 1, Figure 2 and Table 1 show it.'), ('OneDrive', 'The file sits in C:\\Users\\qm\\OneDrive. Figure 1, Figure 2 and Table 1 show it.')] |
| WD-A3 | call-outs DOCX | zero | Figure 1 and Table A1 called, Table 1 not | PASS | 0 hits |
| WD-A3 | call-outs DOCX | known-bad | Figure 2 missing, Table 1 called, Figure 3 uncalled fire | PASS | ['call-out to missing Figure 2', 'never called out: Figure 3', 'never called out: Table A1', 'Table 1 called out', 'figure captions 2, pictures 1'] |
| WD-A3 | call-outs PDF | zero | zero.pdf | PASS | 0 hits |
| WD-A3 | call-outs PDF | known-bad | bad.pdf fires | PASS | ['call-out to missing Figure 2', 'never called out: Figure 3', 'never called out: Table A1', 'Table 1 called out'] |
| WD-A2 | figure placement and file | zero | Figure 1 picture above caption, file and macro match | PASS | 0 hits |
| WD-A2 | figure placement and file | known-bad | Figure 3 caption with no picture fires | PASS | ['Figure 3: no picture directly above its caption', 'Figure 3: no figure file on record'] |
| WD-A3 | pictures per caption DOCX | zero | Figure A1 as two pictures under one caption; Figure 1 one picture | FAIL | ['figure captions 2, pictures 3'] |
| WD-A3 | pictures per caption DOCX | known-bad | one picture in the body with no caption anywhere fires | PASS | ['figure captions 2, pictures 4'] |
| WD-A2 | figure placement and file | zero | Figure A1 pictures (a), (b) equal the r2 files; build script present | FAIL | ['Figure A1: embedded image differs from wiring_schematic.png'] |
| WD-A2 | figure placement and file | known-bad | Figure A1 picture (b) is the superseded figureA1b_report.png: fires | FAIL | ['Figure A1: embedded image differs from wiring_schematic.png'] |
| WD-A2 | figure placement and file | known-bad | uncaptioned picture directly above Figure 1's picture fires | FAIL | ['Figure A1: embedded image differs from wiring_schematic.png'] |
| FACT | fact check | zero | zero_fact (in memory): F-01, F-23, F-28, F-36, F-42 values: 0 mismatches | PASS | 0 mismatches |
| FACT | fact check | known-bad | bad_fact (in memory): 85 to 105 mm and 90-tooth: 2 mismatches | PASS | {'F-01': ['missing /\\b90 to 105 mm\\b/', "wrong value '85 to 105 mm'"], 'F-28': ['missing /\\b96-tooth\\b/', "wrong value '90-tooth'"]} |
| FACT | fact check | paraphrase | same values worded differently: 0 mismatches | PASS | 0 mismatches |
| AN-03 | derivation | zero | design tooth counts: product 16 | PASS | 0 hits |
| AN-03 | derivation | known-bad | 50-tooth input sun: product 18 fires | PASS | ["stage tooth counts [('50', 'five', '20', '100'), ('20', 'three', '40', '100')], design [('60', 'five', '20', '100'), ('20', 'three', '40', '100')]", '(1 + ring/sun) product 18.0000, stated 16'] |
| AN-04 | stress on prints | paraphrase | MPa unit conversion with no printed part reads 0 | PASS | 0 hits |
| AN-04 | stress on prints | known-bad | stress number on a printed bracket fires | PASS | ['The printed PLA bracket sees 12 MPa of stress, a safety factor of 3.'] |
| AN-04 | stress on prints | zero | plain frame sentence reads 0 | PASS | 0 hits |
| EB-08 | PB.7 verbatim | zero | exact sentence passes | PASS | 0 hits |
| EB-08 | PB.7 verbatim | known-bad | '9 N m' fires | PASS | ['missing /The logger stops all motors when the core holder torque reaches 9\\.0 N m\\./'] |

## Results

| Row | Mode | Result | Hits | Evidence |
|---|---|---|---|---|
| FB-01 | A | NOT COUNTED | 0 | both at the repo root; PDF Creator Writer, Producer LibreOffice; titles equal; PDF newer |
| FB-02 | A | NOT COUNTED | 0 | 1 section(s) |
| FB-03 | A | NOT COUNTED | 0 | 40 body paragraphs |
| FB-04 | A | NOT COUNTED | 0 | 40 body paragraphs open with a tab; roles ['body', 'byline', 'caption', 'empty', 'heading', 'picture', 'ref', 'title'] |
| FB-05 | A | NOT COUNTED | 0 | title: Core Cutter Test Jig Design Report |
| FB-06 | A | NOT COUNTED | 0 | headings: 1. Thesis Statement; 2. Frame; 3. Linear Motion System; 4. Sled; 5. Drill; 6. Core Holder; 7. Bill of Materials; Appendix A. Electronics; Appendix B. Energy Measurement; References |
| FB-07 | A | NOT COUNTED | 0 | numbered heading levels [1]; levels 2 to 4: 0 headings |
| FB-08 | A | NOT COUNTED | 0 | body, byline, captions, references, table rows 1+ |
| FB-09 | X | NOT COUNTED | 0 | 10 italic runs |
| FB-10 | A | NOT COUNTED | 0 | 3 tables |
| FB-12 | X | NOT COUNTED | 0 | 4 entries; entry form is a reader check |
| FB-13 | A | NOT COUNTED | 0 | Quinn Morley, Sean Keppler, Nikki Froyd, Carlos Eytan Gary |
| FB-14 | A | NOT COUNTED | 0 | PDF pages 11, Word pages 11; fonts [('BAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('CAAAAA+TimesNewRomanPSMT', 'yes'), ('DAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('EAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('FAAAAA+TimesNewRomanPS-ItalicMT', 'yes'), ('GAAAAA+TimesNewRomanPS-BoldMT', 'yes'), ('HAAAAA+TimesNewRomanPSMT', 'yes')]; text chars 21330 |
| PQ-08 | A | NOT COUNTED | 0 | P-DASH on DOCX text (426 paragraphs and cells) and PDF text |
| CS-09 | A | NOT COUNTED | 0 | P-OLDNAME on DOCX text (426 paragraphs and cells) and PDF text |
| CS-10 | A | NOT COUNTED | 0 | P-INTCITE on DOCX text (426 paragraphs and cells) and PDF text |
| PQ-14 | A | NOT COUNTED | 0 | DOCX and PDF text |
| SR-07 | A | NOT COUNTED | 0 | targets: DOCX text, DOCX core and app properties, DOCX other XML parts, PDF text, PDF metadata (build source: run_report_tests.py) |
| SR-08 | A | NOT COUNTED | 0 | targets: DOCX text, DOCX core and app properties, DOCX other XML parts, PDF text, PDF metadata (build source: run_report_tests.py) |
| WD-A3 | A | NOT COUNTED | 1 | DOCX captions ['Figure 1', 'Figure A1', 'Figure B1', 'Table 1', 'Table A1', 'Table B1']; call-outs ['Figure 1', 'Figure A1', 'Figure B1', 'Table A1', 'Table B1']; PDF captions ['Figure 1', 'Figure A1', 'Figure B1', 'Table 1', 'Table A1', 'Table B1']; call-outs ['Figure 1', 'Figure A1', 'Figure B1', 'Table A1', 'Table B1'] |
| WD-A2 | X | NOT COUNTED | 1 | script part; reader part in the step record |
| F-01 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-12 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-13 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-17 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-19 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-20 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-23 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-27 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-28 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-30 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-31 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-32 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-36 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-39 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-42 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-45 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-46 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-47 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-48 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-49 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-50 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-51 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-52 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-53 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-54 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-55 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-57 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| F-59 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| EB-08 | A | NOT COUNTED | 0 | report text, 158 lines, each found in the PDF text |
| AN-03 | A | NOT COUNTED | 0 | stages parsed; (1 + 100/60)(1 + 100/20) = 16.0000; 96/16 = 6 |
| AN-04 | A | NOT COUNTED | 0 | stress-term sentences 1, none on a printed part: ['Specific energy has units of J/mm3, and 1 J/mm3 is equal to 1,000 MPa.'] |

## Hits

### WD-A3
- ('DOCX', 'figure captions 3, pictures 4')

### WD-A2
- Figure A1: embedded image differs from wiring_schematic.png

## FB-09 italic runs

| Role | Text | Disposition |
|---|---|---|
| caption | Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled. | KEEP: caption label (the italic rule governs emphasis in running text) |
| caption | Table 1. Bill of materials by class with counts, no fasteners. | KEEP: caption label (the italic rule governs emphasis in running text) |
| caption | Figure A1. Motor wiring schematic. | KEEP: caption label (the italic rule governs emphasis in running text) |
| caption | Table A1. Electrical parts. | KEEP: caption label (the italic rule governs emphasis in running text) |
| caption | Table B1. Core holder reaction torque against 36 V trunk power (signal, baseline, calibration, hardware). | KEEP: caption label (the italic rule governs emphasis in running text) |
| caption | Figure B1. Section through the iris leaves showing the spherical-shell kerf. | KEEP: caption label (the italic rule governs emphasis in running text) |
| ref | HX711 24-bit analog-to-digital converter (ADC) for weigh scales | KEEP: title of a work (APA 7 reference entry) |
| ref | User's manual for DM556 fully digital stepping driver | KEEP: title of a work (APA 7 reference entry) |
| ref | Original Prusa XL+ single-tool | KEEP: title of a work (APA 7 reference entry) |
| ref | INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface | KEEP: title of a work (APA 7 reference entry) |

## FB-12 entries

- Avia Semiconductor. (n.d.). HX711 24-bit analog-to-digital converter (ADC) for weigh scales [Data sheet].
- Leadshine. (2009). User's manual for DM556 fully digital stepping driver (Version 1.0).
- Prusa Research. (n.d.). Original Prusa XL+ single-tool [Product page]. https://www.prusa3d.com/product/original-prusa-xl-semi-assembled-single-toolhead-3d-printer/
- Texas Instruments. (2022). INA228 85-V, 20-bit, ultra-precise power/energy/charge monitor with I2C interface (SLYS021A) [Data sheet].

## WD-A2 figure table (script part)

| Figure | File | sha256 (12) | Embedded equal | Macro | Macro exists | Caption |
|---|---|---|---|---|---|---|
| Figure 1 | research/quinn/cr_scratch/step19/figures/figure1_jig.png | 5ca5cb7b2667 | True | research/quinn/cr_scratch/step19/figures/figure1_jig.FCMacro | True | Figure 1. Schematic of the whole jig with the core holder, frame, linear motion system, sled and drill labelled. |
| Figure A1 | output/electrical/wiring_schematic.png | 8f29ae48f1ca | False | output/electrical/build_wiring_schematic.py | True | Figure A1. Motor wiring schematic. |
| Figure B1 | research/quinn/cr_scratch/step19/figures/figureB1_iris_section.png | fce1542a53f0 | True | research/quinn/cr_scratch/step19/figures/figureB1_iris_section.FCMacro | True | Figure B1. Section through the iris leaves showing the spherical-shell kerf. |
