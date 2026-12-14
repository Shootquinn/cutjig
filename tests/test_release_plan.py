"""Plan rows P-04, P-10, R-13 on the shipped release. Live files are the zero control; a planted copy of the text is the known-bad control.
P-04: release_check.PRINT_MAX and HOURS_CAP equal params printed.envelope_max and the 300 h cap. P-10: print_list.md states the printed share as a
sentence with the three counts. R-13: every machined or shop-made Built parts row of bom.md carries a 'Why not printed' cell."""
import pathlib
import re
import sys

import pytest

import cad_helpers as H
from build_parts import common

ROOT = common.ROOT
sys.path.insert(0, str(ROOT / "release"))
import release_check as RC  # noqa: E402

SHARE = re.compile(r"Printed share by part count: \d+ of \d+ shop-made pieces = [\d.]+ % printed; \d+ of \d+ all pieces = [\d.]+ %")


def p04_problems(env_max, print_max=None, hours_cap=None):
    pm, hc = RC.PRINT_MAX if print_max is None else print_max, RC.HOURS_CAP if hours_cap is None else hours_cap
    return ([] if pm == env_max else [f"PRINT_MAX {pm} != printed.envelope_max {env_max}"]) + ([] if hc == 300 else [f"HOURS_CAP {hc} != 300"])


def p10_problems(text):
    return [] if SHARE.search(text) else ["print_list.md has no printed-share sentence with the three counts"]


def r13_problems(text):
    sec = text.split("## Built parts")[1].split("\n## ")[0]
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in sec.split("\n") if ln.startswith("| ") and not ln.startswith("| Part") and not ln.startswith("|---")]
    return [f"{r[0]}: no 'Why not printed' reason" for r in rows if len(r) >= 7 and r[2] != "printed" and r[2] != "bought" and r[6] in ("", "n.a.", "n.a. (bought)")]


@H.label("discriminator", 8)
def test_P04_release_check_limits_equal_params():
    assert p04_problems(common.load_params()["printed"]["envelope_max"]["value"]) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_P04_params_changed_or_literal_changed_fires():
    assert p04_problems(250) and p04_problems(300, hours_cap=310)


@H.label("discriminator", 8)
def test_P10_print_list_states_the_printed_share_sentence():
    assert p10_problems((ROOT / "release" / "print_list.md").read_text(encoding="utf-8")) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_P10_pointer_only_fires():
    t = (ROOT / "release" / "print_list.md").read_text(encoding="utf-8")
    assert p10_problems(SHARE.sub("See the line printed by `python release/release_check.py`", t))


@H.label("discriminator", 8)
def test_R13_every_non_printed_built_part_states_why():
    assert r13_problems((ROOT / "release" / "bom.md").read_text(encoding="utf-8")) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_R13_blanked_reason_fires():
    t = (ROOT / "release" / "bom.md").read_text(encoding="utf-8")
    ln = next(x for x in t.split("\n") if x.startswith("| stabilizer_ring |"))
    cells = ln.split("|")
    cells[7] = " "
    assert r13_problems(t.replace(ln, "|".join(cells), 1)) == ["stabilizer_ring: no 'Why not printed' reason"]
