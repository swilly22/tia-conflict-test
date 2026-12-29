from calc.shop import unit_price, total


def test_price():
    assert unit_price(2) == 20


def test_total():
    assert total(1) == 11
