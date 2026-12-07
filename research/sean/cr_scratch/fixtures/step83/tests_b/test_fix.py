"""Step 8.3 audit fixture (Z): every function naming a voided key or a term has a row in a4_1_list_z.md."""


def test_spacing(params):
    assert params["column.spacing"] == 548


def test_hoist_line():
    assert "hoist" in "hoist line"


def test_unrelated():
    assert 1 + 1 == 2
