import unittest

from checkout.money import format_amount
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


class AmountFormattingTests(unittest.TestCase):
    """Zero-decimal currencies are written without a minor unit."""

    def test_minor_unit_currencies_keep_two_decimals(self) -> None:
        self.assertEqual(format_amount(25.0, "USD"), "25.00")
        self.assertEqual(format_amount(25.5, "EUR"), "25.50")

    def test_zero_decimal_currencies_render_as_integers(self) -> None:
        for currency in ("JPY", "KRW", "VND"):
            with self.subTest(currency=currency):
                self.assertEqual(format_amount(2500.0, currency), "2500")

    def test_currency_code_is_matched_case_insensitively(self) -> None:
        self.assertEqual(format_amount(2500.0, "jpy"), "2500")

    def test_summary_formats_the_total_in_its_currency(self) -> None:
        summary = order_summary([LineItem("book", 1200.0, 2)], currency="JPY")
        self.assertEqual(summary["formatted_total"], "2400")

    def test_summary_formats_minor_unit_totals_with_decimals(self) -> None:
        summary = order_summary([LineItem("book", 10.0, 2)], shipping=5.0)
        self.assertEqual(summary["formatted_total"], "25.00")


if __name__ == "__main__":
    unittest.main()
