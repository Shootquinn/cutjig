"""Step 8.7.1 rows for release/release_check.py: the real release is clean in every family (discriminators, red until the 8.7.2 tables exist),
and the check is red on an empty release and on one broken table at a time (invariant controls built from a copy of the real tables)."""
import pathlib
import shutil
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "release"))
import release_check as RC  # noqa: E402

REL = ROOT / "release"
TABLES = ["bom.md", "cut_list.md", "print_list.md", "drilling_templates.md", "weld_list.md", "assembly_order.md", "basement_hours.md"]


@pytest.fixture(scope="module")
def real():
    return RC.run_all(REL)


@pytest.mark.discriminator
@pytest.mark.green_at_8
@pytest.mark.parametrize("fam", RC.FAMILIES)
def test_real_release_clean(real, fam):
    assert real[fam] == []


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("fam", RC.FAMILIES)
def test_empty_release_red(tmp_path, fam):
    res = RC.run_all(tmp_path)
    assert res[fam], f"{fam} passes on an empty release"


def _copy(tmp_path):
    d = tmp_path / "rel"
    d.mkdir()
    for t in TABLES:
        shutil.copy(REL / t, d / t)
    return d


def _edit(d, name, old, new, count=1):
    p = d / name
    s = p.read_text(encoding="utf-8")
    assert old in s, f"control text '{old}' absent from {name}"
    p.write_text(s.replace(old, new, count), encoding="utf-8")


CONTROLS = [
    ("rail_row_in_cut_list", "cut_list.md", "| 3 | column a, b, c |", "| 3 | column a, b, c rail HGR15 |", "C2_cut_list"),
    ("cut_8020", "cut_list.md", "| 1540 | 1540 | 3 |", "| 1540 | 1500 | 3 |", "C2_cut_list"),
    ("rails_spares", "bom.md", "| 6 | 0 | 6 owned", "| 6 | 1 | 6 owned", "C1_bom"),
    ("bbox_over_300", "print_list.md", "| tower | 3 |", "| tower | 3 |", "C3_print_list"),
    ("weld_without_reason", "weld_list.md", "|---|---|---|\n", "|---|---|---|\n| W1 | column to foot |  |\n", "C5_welds"),
    ("step_missing_part", "assembly_order.md", "foot_saddle", "foot saddle part", "C6_assembly"),
    ("zero_minutes", "basement_hours.md", "| saw | cleat_block | cut 42 from 110 x 35 bar | 3 | 10 |", "| saw | cleat_block | cut 42 from 110 x 35 bar | 3 | 0 |", "C7_hours"),
    ("plywood_hole_dropped", "drilling_templates.md", "| plywood | P42 |", "| plywood | PX |", "C4_drilling"),
]


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("name,fname,old,new,fam", CONTROLS, ids=[c[0] for c in CONTROLS])
def test_broken_table_is_red(tmp_path, name, fname, old, new, fam):
    d = _copy(tmp_path)
    if name == "bbox_over_300":
        p = d / fname
        lines = p.read_text(encoding="utf-8").splitlines()
        out = []
        for ln in lines:
            if ln.startswith("| tower |"):
                c = [x.strip() for x in ln.strip("|").split("|")]
                c[5] = "301.0"
                ln = "| " + " | ".join(c) + " |"
            out.append(ln)
        p.write_text("\n".join(out) + "\n", encoding="utf-8")
    elif name == "plywood_hole_dropped":
        p = d / fname
        s = p.read_text(encoding="utf-8").splitlines()
        s = [x for x in s if not x.startswith("| plywood | P42 |")]
        p.write_text("\n".join(s) + "\n", encoding="utf-8")
    elif name == "step_missing_part":
        p = d / fname
        s = p.read_text(encoding="utf-8")
        s = s.replace("| foot_saddle |", "| none |")
        p.write_text(s, encoding="utf-8")
    elif name == "weld_without_reason":
        p = d / fname
        s = p.read_text(encoding="utf-8").replace("| Weld | Parts | Reason |\n|---|---|---|\n", "| Weld | Parts | Reason |\n|---|---|---|\n| W1 | column to foot |  |\n")
        p.write_text(s, encoding="utf-8")
    else:
        _edit(d, fname, old, new)
    res = RC.run_all(d)
    assert res[fam], f"{name}: {fam} stayed clean"
