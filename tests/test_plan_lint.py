"""Plan row F-19 and the Id map reconcile (tests/plan_lint.py, tests/reconcile_idmap.py).
Zero control: the live plan reads 0 problems and the live id map reconciles. Known-bad controls: a duplicate ID, a row with no Source,
PASS-invariant on a NEW row (with and without the word "predicted"), a Baseline outside the allowed set, a reference to a missing row,
an id deleted from the map, a retired id with no reason, a plan_row that is not in the plan, a duplicate id in the map."""
import copy
import json
import pathlib
import re
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cad_helpers as H
import plan_lint as PL
import reconcile_idmap as RC

PLAN = PL.PLAN
TEXT = PLAN.read_text(encoding="utf-8")


def first_row(prefix):
    return next(ln for ln in TEXT.split("\n") if ln.startswith("| %s |" % prefix))


def lint_text(tmp_path, text):
    f = tmp_path / "plan.md"
    f.write_text(text, encoding="utf-8")
    return PL.lint(f, PL.ROOT)[0]


@H.label("discriminator", 8)
def test_F19_live_plan_is_clean():
    probs, n = PL.lint(PLAN, PL.ROOT)
    assert n <= 190, f"{n} rows exceed the 190-row limit"
    assert probs == [], probs[:10]


@H.label("discriminator", 8)
def test_F19_control_duplicate_id_fires(tmp_path):
    row = first_row("Y-01")
    assert any("duplicate" in p for p in lint_text(tmp_path, TEXT + "\n" + row + "\n"))


@H.label("discriminator", 8)
def test_F19_control_row_without_source_fires(tmp_path):
    row = first_row("Y-02")
    c = PL.cells(row)
    c[2] = "nothing"
    bad = "| " + " | ".join(c) + " |"
    assert any("Y-02 source has no location" in p for p in lint_text(tmp_path, TEXT.replace(row, bad)))


@H.label("discriminator", 8)
@pytest.mark.parametrize("word", ["predicted", "the existing tests pass"])
def test_F19_control_pass_on_new_method_fires(tmp_path, word):
    row = next(ln for ln in TEXT.split("\n") if ln.startswith("| ") and PL.ROW.match(ln) and len(PL.cells(ln)) == 6 and "RED-expected" in PL.cells(ln)[5] and PL.cells(ln)[3].startswith("NEW"))
    c = PL.cells(row)
    c[5] = "PASS-invariant (%s)" % word
    bad = "| " + " | ".join(c) + " |"
    assert any("PASS-invariant on a NEW test" in p for p in lint_text(tmp_path, TEXT.replace(row, bad)))


@H.label("discriminator", 8)
def test_F19_control_dangling_test_id_on_pass_row_fires(tmp_path):
    row = next(ln for ln in TEXT.split("\n") if PL.ROW.match(ln) and len(PL.cells(ln)) == 6 and PL.cells(ln)[5].startswith("PASS") and "`test_" in PL.cells(ln)[3])
    c = PL.cells(row)
    name = re.search(r"`(test_\w+)", c[3]).group(1)
    c[3] = c[3].replace(name, "test_ZZ_dangling_id", 1)
    bad = "| " + " | ".join(c) + " |"
    assert any("test_ZZ_dangling_id" in p and "does not exist" in p for p in lint_text(tmp_path, TEXT.replace(row, bad)))


@H.label("discriminator", 8)
def test_F19_control_baseline_outside_set_fires(tmp_path):
    row = first_row("Y-02")
    c = PL.cells(row)
    c[5] = "GREEN"
    assert any("baseline not in allowed set" in p for p in lint_text(tmp_path, TEXT.replace(row, "| " + " | ".join(c) + " |")))


@H.label("discriminator", 8)
def test_F19_control_reference_to_missing_row_fires(tmp_path):
    assert any("reference to G-99" in p for p in lint_text(tmp_path, TEXT + "\nSee G-99.\n"))


@H.label("discriminator", 8)
def test_F19_zero_control_known_bad_plan_original_is_not_clean_when_present():
    orig = PL.ROOT / "research" / "sean" / "cr_scratch" / "step8.75_se_plan_orig.md"
    if not orig.exists():
        pytest.skip("no stored copy of the reviewed plan")
    assert PL.lint(orig, PL.ROOT)[0]


MAP = json.loads(pathlib.Path(RC.MAP).read_text(encoding="utf-8"))
INV = json.loads(pathlib.Path(RC.INV).read_text(encoding="utf-8"))


@H.label("discriminator", 8)
def test_reconcile_live_map_is_clean():
    rows = RC.plan_rows(PLAN)
    assert len(MAP) == len(INV) == 1260
    assert RC.check(INV, copy.deepcopy(MAP), rows) == []


@H.label("discriminator", 8)
def test_reconcile_control_deleted_id_fires():
    m = copy.deepcopy(MAP)
    del m[500]
    assert any("missing id" in e for e in RC.check(INV, m, RC.plan_rows(PLAN)))


@H.label("discriminator", 8)
def test_reconcile_control_retired_without_reason_fires():
    m = copy.deepcopy(MAP)
    k = next(i for i, e in enumerate(m) if e["disposition"] == "retire")
    m[k]["reason"] = ""
    assert any("without a reason" in e for e in RC.check(INV, m, RC.plan_rows(PLAN)))


@H.label("discriminator", 8)
def test_reconcile_control_invented_plan_row_fires():
    m = copy.deepcopy(MAP)
    m[10]["plan_row"] = "G-99"
    assert any("not in the plan" in e for e in RC.check(INV, m, RC.plan_rows(PLAN)))


@H.label("discriminator", 8)
def test_reconcile_control_duplicate_id_fires():
    m = copy.deepcopy(MAP)
    m.append(copy.deepcopy(m[3]))
    assert any("duplicate id" in e for e in RC.check(INV, m, RC.plan_rows(PLAN)))
