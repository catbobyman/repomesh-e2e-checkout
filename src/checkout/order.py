"""Order summaries shown to the customer at checkout."""

from pricing_core import quote

from .money import format_amount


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
        currency=currency,
    )
    return {
        "total": priced.amount,
        "formatted_total": format_amount(priced.amount, priced.currency),
        "currency": priced.currency,
        "line_count": len(items),
    }
