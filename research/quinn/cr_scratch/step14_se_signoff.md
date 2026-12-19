# Step 14 Software Engineer sign-off

Date 2026-12-18. Verdict: PASS.

## P-ABBR detector fix (WD-A1)

- Pattern `\b[A-Z][A-Z0-9-]{1,}\b` matched "V-" in V-wheel and V-ridge and "XL" in Prusa XL.
- New pattern in `report_test_plan.md`: `\b[A-Z](?:[A-Z0-9]|-(?=[A-Z0-9]))+\b`. A hyphen joins a token only before a capital or digit. XL added to the allowed list as a product name. P-ABBR zero control fixture now includes "Prusa XL", "V-wheel" and "V-ridge".
- Results: "V-wheel", "V-ridge" 0 matches; "XL" matched and allowed; "CF-PC", "HGR15", "M6", "T6" (6061-T6) match as before; planted "ICD" fires.
- `validate_outline.py`: ABBR_ROUTED exemption removed; XL in ALLOWED; two controls added (zero: XL, V-wheel, V-ridge, CF-PC read 0, PASS; known-bad: ICD fires, PASS).
- `scripts/tally_report_tests.py`: 149 tests (82 section, 67 whole-document), suite checks PASS, exit 0. Tally block unchanged.
- `check_plain_order.py`, `check_outline_openers.py`, `lockspans.py --controls`: exit 0 each.

## Validation record review

- `validate_outline.py` rerun: 149 tests, 62 paragraphs, 12 sections; orphan tests 0, orphan paragraphs 0, unknown IDs 0, number-to-fact problems 0, detector hits 0; 9 of 9 controls PASS; exit 0.
- Record matrix against script matrix: 149 of 149 rows agree.
- Pass counts: 101 covered (82 section, 19 whole-document) + 3 run at Step 14 (CA-01, WD-C1, PQ-15) + 45 post-draft = 149. Every section test maps to a paragraph.
- Post-draft list in the record (AU-02, AU-04, WD-A1, WD-A4, CA-03, CS-01, CS-02, CS-06, PQ-01 to PQ-14, SR-01 to SR-04, SR-06 to SR-11, FB-01 to FB-12, FB-14) counts 45 and matches the script set less the three Step 14 runs.
- Mapping read paragraph by paragraph: each topic sentence carries the claim of every test tagged to it.

## Defects fixed

1. Record section 4 routed XL and V- to the suite owner; replaced with the fix and its control results.
2. Script matrix printed "post-draft" for CA-01, WD-C1 and PQ-15, which the record lists as run at Step 14; the script now prints them as Step 14 runs. Output file regenerated.
