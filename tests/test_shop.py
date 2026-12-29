from calc.shop import price, tax, total


def test_price():
    assert price(2) == 20


def test_tax():
    assert tax(100) == 10


def test_total():
    assert total(1) == 11
