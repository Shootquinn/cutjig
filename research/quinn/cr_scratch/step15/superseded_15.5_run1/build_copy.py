"""Step 15.5: build report_reporting_copy.md from report_outline.md.

Copies every line of the outline byte for byte. Changes the header comment
(line 3) to name the copy. Puts each approved 15.4 sentence on the line
directly after the close marker of its paragraph's span, before the id comment.

Usage: python -X utf8 build_copy.py  (run from anywhere; paths are repo-relative)
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUTLINE = ROOT / "report_outline.md"
COPY = ROOT / "report_reporting_copy.md"

HEADER_OLD_PREFIX = "<!-- Step 15 rebuild from Quinn's final DOCX"
HEADER_NEW = ("<!-- Step 15.5 engineering reporting copy: Quinn's outline (report_outline.md) "
              "copied byte for byte, LOCKED spans with markers, plus the support sentences "
              "Quinn approved at 15.4 (2026-12-21). -->")

# Approved 15.4 items: close marker of the paragraph's span -> sentence.
APPROVED = {
    "<!-- /LOCKED L19 -->": "The output spider is the planet carrier of the output stage in the gearbox.",
}


def main():
    data = OUTLINE.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in data else "\n"
    lines = data.split(nl)
    out, header_done, placed = [], False, 0
    for line in lines:
        if not header_done and line.startswith(HEADER_OLD_PREFIX):
            out.append(HEADER_NEW)
            header_done = True
            continue
        out.append(line)
        if line.strip() in APPROVED:
            out.append(APPROVED[line.strip()])
            placed += 1
    if not header_done:
        raise SystemExit("header comment not found")
    if placed != len(APPROVED):
        raise SystemExit(f"placed {placed} of {len(APPROVED)} approved sentences")
    COPY.write_bytes(nl.join(out).encode("utf-8"))
    print(f"wrote {COPY.name}: {placed} approved sentence(s) placed, header changed")


if __name__ == "__main__":
    main()
