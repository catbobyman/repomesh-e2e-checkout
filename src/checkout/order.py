"""Order summaries shown to the customer at checkout."""

from pricing_core import quote


def order_summary(
    items,
    shipping: float = 0.0,
    discount_rate: float = 0.0,
    tax_rate: float = 0.0,
    currency: str = "USD",
) -> dict:
    """Return what the customer sees before paying."""

    priced = quote(
        items,
        shipping=shipping,
        discount_rate=discount_rate,
        tax_rate=tax_rate,
    )
    return {
        "total": priced.amount,
        "currency": "USD",
        "line_count": len(items),
    }
