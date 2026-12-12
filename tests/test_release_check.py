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


def _drop(prefix):
    return lambda s: "\n".join(l for l in s.split("\n") if not l.startswith(prefix))


def _rep(old, new):
    def fn(s):
        assert old in s, f"control text '{old}' absent"
        return s.replace(old, new, 1)
    return fn


def _grand_total_text():
    """The grand total as generated in release/basement_hours.md, read at test time (the control raises it by 5.00 h)."""
    import re
    m = re.search(r"\| grand total \| ([0-9.]+) \|", (ROOT / "release" / "basement_hours.md").read_text(encoding="utf-8"))
    return m.group(1)


def _grand_total_rep(s):
    g = _grand_total_text()
    return _rep(f"| grand total | {g} |", f"| grand total | {float(g) + 5.0:.2f} |")(s)


def _over_cap_text():
    """The tower row set to 50.0 h: the table total is the plan total with the tower group's hours replaced by 50 (read from results/step8_print_time.json, not a literal)."""
    import json
    d = json.loads((ROOT / "results" / "step8_print_time.json").read_text(encoding="utf-8"))
    return f"hours total {d['total_machine_h'] - d['groups']['tower']['machine_h'] + 50.0:.1f} exceeds the 300 h cap"


def _tower_total_text():
    """The tower group total read from results/step8_print_time.json (the table row, set to 5.00 each x qty 3, no longer matches it)."""
    import json
    d = json.loads((ROOT / "results" / "step8_print_time.json").read_text(encoding="utf-8"))
    return f"tower hours total {d['groups']['tower']['machine_h']:g} differs from hours each 5 x qty {d['groups']['tower']['count']:g}"


def _cell(prefix, idx, val):
    """Set cell idx (0-based) of the first row starting with prefix."""
    def fn(s):
        out, hit = [], False
        for ln in s.split(chr(10)):
            if ln.startswith(prefix) and not hit:
                c = [x.strip() for x in ln.strip().strip("|").split("|")]
                c[idx] = val
                ln = "| " + " | ".join(c) + " |"
                hit = True
            out.append(ln)
        assert hit, f"row '{prefix}' absent"
        return "\n".join(out)
    return fn


W_ROW = "|---|---|---|\n| W1 | column to foot |  |\n"
# (name, file, edit, family, text the FAIL line must contain)
CONTROLS = [
    ("bom_row_dropped", "bom.md", _drop("| tower |"), "C1_bom", "built part tower has no BOM row"),
    ("bom_qty_wrong", "bom.md", _cell("| tower |", 3, "2"), "C1_bom", "built part tower counted 2, the build has 3 instances"),
    ("rails_spares", "bom.md", _rep("| 6 | 0 | 6 owned", "| 6 | 1 | 6 owned"), "C1_bom", "HGR15 rails must be qty 6, spares 0"),
    ("bom_share_wrong", "bom.md", _rep("41 of 77 shop-made pieces = 53.2 %", "12 of 77 shop-made pieces = 15.6 %"), "C1_bom", "printed share"),
    ("rail_row_in_cut_list", "cut_list.md", _rep("| 3 | column a, b, c |", "| 3 | column a, b, c rail HGR15 |"), "C2_cut_list", "is a rail row; rails are uncut"),
    ("cut_8020_shortened", "cut_list.md", _rep("| 1540 | 1540 | 3 |", "| 1540 | 1500 | 3 |"), "C2_cut_list", "ruling 17 allows whole members only"),
    ("cut_8020_over_stock", "cut_list.md", _rep("| 1540 | 1540 | 3 |", "| 1540 | 1540 | 5 |"), "C2_cut_list", "8020 length 1540 used 5, on hand 4"),
    ("cut_8020_no_such_length", "cut_list.md", _rep("| 952 | 952 | 1 | t_crossbar", "| 1200 | 1200 | 1 | t_crossbar"), "C2_cut_list", "is not an 8020 length on hand"),
    ("bbox_over_300", "print_list.md", _cell("| tower |", 5, "301.0"), "C3_print_list", "tower bbox [160.0, 168.6, 301.0] exceeds 300"),
    ("bbox_x_over_300", "print_list.md", _cell("| collet |", 3, "301.0"), "C3_print_list", "collet bbox [301.0"),
    ("print_row_dropped", "print_list.md", _drop("| wingnut |"), "C3_print_list", "printed part wingnut is not on the print list"),
    ("orientation_blank", "print_list.md", _cell("| holder |", 2, ""), "C3_print_list", "holder has no orientation"),
    ("mass_blank", "print_list.md", _cell("| holder |", 6, ""), "C3_print_list", "holder has no mass"),
    ("mass_tiny", "print_list.md", _cell("| tower |", 6, "0.001"), "C3_print_list", "tower mass 0.001 kg differs from the STEP volume mass"),
    ("hours_each_times_qty", "print_list.md", _cell("| tower |", 7, "5.00"), "C3_print_list", _tower_total_text()),
    ("hours_over_cap", "print_list.md", _cell("| tower |", 8, "50.0"), "C3_print_list", _over_cap_text()),
    ("drill_member_dropped", "drilling_templates.md", _drop("| drill_ring | 1 |"), "C4_drilling", "drilled member drill_ring has no template row"),
    ("plywood_hole_dropped", "drilling_templates.md", _drop("| plywood | P42 |"), "C4_drilling", "plywood hole rows 41, base.plywood_bolts has 42"),
    ("cleat_holes_dropped", "drilling_templates.md", _drop("| cleat_block | B"), "C4_drilling", "cleat_block has no hole rows"),
    ("weld_without_reason", "weld_list.md", _rep("|---|---|---|\n", W_ROW), "C5_welds", "weld 'W1' has no reason"),
    ("step_missing_part", "assembly_order.md", _rep("| foot_saddle |", "| none |"), "C6_assembly", "part foot_saddle has no assembly-order step"),
    ("phrase_missing", "assembly_order.md", _rep("coplanar", "flush"), "C6_assembly", "required text 'coplanar' is absent"),
    ("zero_minutes", "basement_hours.md", _rep("| saw | cleat_block | cut 42 from 110 x 35 bar | 3 | 10 |", "| saw | cleat_block | cut 42 from 110 x 35 bar | 3 | 0 |"), "C7_hours", "(cleat_block) has no minutes or count"),
    ("blank_minutes", "basement_hours.md", _rep("| saw | cleat_block | cut 42 from 110 x 35 bar | 3 | 10 |", "| saw | cleat_block | cut 42 from 110 x 35 bar | 3 |  |"), "C7_hours", "(cleat_block) has no minutes or count"),
    ("grand_total_wrong", "basement_hours.md", _grand_total_rep, "C7_hours", "differs from the operations sum"),
]


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_weld_with_reason_is_clean(tmp_path):
    d = _copy(tmp_path)
    p = d / "weld_list.md"
    p.write_text(_rep("|---|---|---|\n", "|---|---|---|\n| W1 | column to foot | stiffness |\n")(p.read_text(encoding="utf-8")), encoding="utf-8")
    assert RC.run_all(d)["C5_welds"] == []


@pytest.mark.invariant
@pytest.mark.green_at_4
@pytest.mark.parametrize("name,fname,edit,fam,text", CONTROLS, ids=[c[0] for c in CONTROLS])
def test_broken_table_is_red(tmp_path, name, fname, edit, fam, text):
    d = _copy(tmp_path)
    p = d / fname
    p.write_text(edit(p.read_text(encoding="utf-8")), encoding="utf-8")
    res = RC.run_all(d)
    assert any(text in line for line in res[fam]), f"{name}: no {fam} FAIL line contains '{text}'; got {res[fam]}"
