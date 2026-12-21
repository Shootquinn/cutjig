"""Step 19.8c: build_source_stripped_r2.md (lockspans --strip of report_draft_final.md) to build_source_r2.md.

Removes every HTML comment (inline and whole-line), the trailing spaces a removed inline comment leaves, the lines a
removed comment leaves empty, and the extra blank lines that result (one blank line between blocks). No other change.
Usage (repo root): python -X utf8 research/quinn/cr_scratch/step19/make_build_source_r2.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "build_source_stripped_r2.md"
OUT = HERE / "build_source_r2.md"


def main():
    text = SRC.read_text(encoding="utf-8")
    out, blank = [], True
    for line in re.sub(r"<!--.*?-->", "\x00", text, flags=re.S).split("\n"):
        had = "\x00" in line
        line = line.replace("\x00", "").rstrip()
        if not line:
            if had or blank:
                continue
            blank = True
            out.append("")
            continue
        blank = False
        out.append(line)
    while out and not out[-1]:
        out.pop()
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: {len(out)} lines")


if __name__ == "__main__":
    main()
