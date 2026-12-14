"""Release check rows (controls re-pointed to the 12.7 lane 9 tables, 2026-12-13) for release/release_check.py: the real release is clean in every family (discriminators, red until the 8.7.2 tables exist),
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


def _over_cap_rep(s):
    """Set the rail_stop row hours total to 300.0 (hours each 100 x qty 3 would match; only the cap fires)."""
    return _cell("| rail_stop |", 8, "100.00")(_cell("| rail_stop |", 9, "300.00")(s))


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
# (name, file, edit, family, text the FAIL line must contain); rows of the 12.7 lane 9 tables
CONTROLS = [
    ("bom_row_dropped", "bom.md", _drop("| top_guide |"), "C1_bom", "built part top_guide has no BOM row"),
    ("bom_qty_wrong", "bom.md", _cell("| top_guide |", 3, "2"), "C1_bom", "built part top_guide counted 2, the build has 3 instances"),
    ("rails_used_wrong", "bom.md", _cell("| Linear rail |", 2, "6"), "C1_bom", "HGR15 rails used must be 4"),
    ("bom_share_wrong", "bom.md", _rep("of 52 shop-made pieces", "of 77 shop-made pieces"), "C1_bom", "printed share"),
    ("fastener_bought", "bom.md", _rep("| Lead screw |", "| M6 x 16 socket head cap screw | ISO 4762 | 3 | 0 | buy | buy | 3 | x | x |\n| Lead screw |"), "C1_bom", "is marked as a purchase"),
    ("on_hand_bought", "bom.md", _cell("| Lead screw |", 6, "3"), "C1_bom", "on-hand item 'Lead screw' is marked as a purchase"),
    ("retired_in_bom", "bom.md", _rep("## Stock", "Tr14x3 bar\n\n## Stock"), "C1_bom", "retired item 'tr14x3'"),
    ("rail_cut_wrong", "cut_list.md", _cell("| HGR15 rail | 1200 bar | 1200 | 200 |", 3, "300"), "C2_cut_list", "the only rail cut is 200"),
    ("cut_8020_shortened", "cut_list.md", _rep("| 1540 | 1540 | 3 |", "| 1540 | 1500 | 3 |"), "C2_cut_list", "whole members only"),
    ("cut_8020_over_stock", "cut_list.md", _rep("| 1540 | 1540 | 3 |", "| 1540 | 1540 | 5 |"), "C2_cut_list", "8020 length 1540 used 5, on hand 4"),
    ("cut_8020_no_such_length", "cut_list.md", _rep("| 952 | 952 | 1 | t_crossbar", "| 1200 | 1200 | 1 | t_crossbar"), "C2_cut_list", "is not an 8020 length on hand"),
    ("bbox_over_300", "print_list.md", _cell("| rail_stop |", 6, "301.0"), "C3_print_list", "rail_stop bbox [109.0, 80.0, 301.0] exceeds 300"),
    ("bbox_x_over_300", "print_list.md", _cell("| collet |", 4, "301.0"), "C3_print_list", "collet bbox [301.0"),
    ("print_row_dropped", "print_list.md", _drop("| wingnut |"), "C3_print_list", "printed part wingnut is not on the print list"),
    ("orientation_blank", "print_list.md", _cell("| holder |", 3, ""), "C3_print_list", "holder has no orientation"),
    ("mass_blank", "print_list.md", _cell("| holder |", 7, ""), "C3_print_list", "holder has no mass"),
    ("mass_tiny", "print_list.md", _cell("| rail_stop |", 7, "0.001"), "C3_print_list", "rail_stop mass 0.001 kg differs from the record mass"),
    ("hours_each_times_qty", "print_list.md", _cell("| rail_stop |", 8, "5.00"), "C3_print_list", "rail_stop hours total 10.35 differs from hours each 5 x qty 3"),
    ("hours_over_cap", "print_list.md", _over_cap_rep, "C3_print_list", "exceeds the 300 h cap"),
    ("drill_member_dropped", "drilling_templates.md", _drop("| drill_ring | 1 |"), "C4_drilling", "drilled member drill_ring has no template row"),
    ("plywood_hole_dropped", "drilling_templates.md", _drop("| plywood | P42 |"), "C4_drilling", "plywood hole rows 41, base.plywood_bolts has 42"),
    ("ring_holes_dropped", "drilling_templates.md", _drop("| stabilizer_ring | "), "C4_drilling", "stabilizer_ring has no"),
    ("weld_without_reason", "weld_list.md", _rep("|---|---|---|\n", W_ROW), "C5_welds", "weld 'W1' has no reason"),
    ("step_missing_part", "assembly_order.md", _rep("| foot_saddle |", "| none |"), "C6_assembly", "part foot_saddle has no assembly-order step"),
    ("phrase_missing", "assembly_order.md", lambda s: s.replace("power loss", "outage").replace("Power loss", "Outage"), "C6_assembly", "required text 'power loss' is absent"),
    ("zero_minutes", "basement_hours.md", _cell("| saw | rail |", 4, "0"), "C7_hours", "(rail) has no minutes or count"),
    ("blank_minutes", "basement_hours.md", _cell("| saw | rail |", 4, ""), "C7_hours", "(rail) has no minutes or count"),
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
