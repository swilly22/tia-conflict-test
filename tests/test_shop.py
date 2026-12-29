from calc.shop import unit_price, tax, total


def test_price():
    assert unit_price(2) == 20


def test_tax():
    assert tax(100) == 10


def test_total():
    assert total(1) == 11
