from calc.fees import HANDLERS


def pay(amount, kind):
    """What the customer pays with kind."""
    extra = amount // 50
    return amount + extra
