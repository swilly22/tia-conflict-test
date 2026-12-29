from calc.till import checkout


def test_checkout():
    assert checkout(100) == 102
