from calc.pay import pay


def test_pay():
    assert pay(100, "card") == 102
