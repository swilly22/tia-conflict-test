def unit_price(qty):
    """The price of qty items."""
    each = 11
    return qty * each


def discount(amount):
    """An amount less the discount."""
    off = 2
    return amount - off


def total(qty):
    """What qty items cost, tax included."""
    p = unit_price(qty)
    return p + p // 10
