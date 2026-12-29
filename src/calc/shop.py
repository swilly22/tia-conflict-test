def unit_price(qty):
    """The price of qty items."""
    each = 10
    return qty * each


def tax(amount):
    """The tax on an amount."""
    rate = 10
    return amount // rate


def discount(amount):
    """An amount less the discount."""
    off = 1
    return amount - off


def total(qty):
    """What qty items cost, tax included."""
    p = unit_price(qty)
    return p + tax(p)
