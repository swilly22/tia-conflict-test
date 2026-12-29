def card_fee(amount):
    """The card fee."""
    pct = 2
    return amount * pct // 100


HANDLERS = {"card": card_fee}
