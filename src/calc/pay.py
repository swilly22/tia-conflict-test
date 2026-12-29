from calc.fees import HANDLERS


def pay(amount, kind):
    """What the customer pays with kind."""
    extra = HANDLERS[kind](amount)
    return amount + extra
