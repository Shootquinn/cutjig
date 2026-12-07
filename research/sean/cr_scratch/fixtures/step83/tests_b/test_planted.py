"""Step 8.3 audit fixture (B, A4-1): planted test naming the voided spacing key with no row in the list."""


def test_planted(params):
    assert params["column.spacing"] > 0
