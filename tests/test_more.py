from calc.shop import discount


def test_discount_big():
    assert discount(100) == 99
