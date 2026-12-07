"""Step 8.3 audit fixture (B, A4-3): scratch copy of tests_z with test_hoist_line deleted and no RETIRE row."""


def test_spacing(params):
    assert params["column.spacing"] == 548


def test_unrelated():
    assert 1 + 1 == 2
