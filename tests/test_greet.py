from calc import greet


def test_greet():
    assert greet("x").endswith("x")
