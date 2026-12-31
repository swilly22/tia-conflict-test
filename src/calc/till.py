def fee(amount):
    """The card fee."""
    pct = 3
    return amount * pct // 100


def checkout(amount):
    """What the customer pays."""
    extra = amount // 50
    return amount + extra
