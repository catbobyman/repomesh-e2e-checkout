"""Currency-aware rendering of the amounts shown at checkout."""

# Currencies whose smallest unit is the whole unit: they have no minor unit, so
# an amount is displayed as an integer rather than with two decimal places.
ZERO_DECIMAL_CURRENCIES = frozenset({"JPY", "KRW", "VND"})


def decimal_places(currency: str) -> int:
    """Return how many decimal places `currency` is displayed with."""

    return 0 if currency.upper() in ZERO_DECIMAL_CURRENCIES else 2


def format_amount(amount: float, currency: str) -> str:
    """Render `amount` the way `currency` is written."""

    return f"{amount:.{decimal_places(currency)}f}"
