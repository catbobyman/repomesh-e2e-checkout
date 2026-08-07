import unittest

from checkout.order import order_summary
from pricing_core import LineItem


class OrderTotalTests(unittest.TestCase):
    def test_summary_reports_the_payable_amount(self) -> None:
        summary = order_summary([LineItem("book", 10.0, 2)], shipping=5.0)
        self.assertEqual(summary["total"], 25.0)

    def test_summary_counts_lines(self) -> None:
        summary = order_summary([LineItem("book", 10.0, 2), LineItem("pen", 2.0, 1)])
        self.assertEqual(summary["line_count"], 2)


class OrderCurrencyTests(unittest.TestCase):
    """Multi-currency support, verified against the frozen contract."""

    def test_summary_reports_the_requested_currency(self) -> None:
        summary = order_summary([LineItem("book", 10.0, 1)], currency="EUR")
        self.assertEqual(summary["currency"], "EUR")

    def test_summary_defaults_to_usd(self) -> None:
        summary = order_summary([LineItem("book", 10.0, 1)])
        self.assertEqual(summary["currency"], "USD")


if __name__ == "__main__":
    unittest.main()
