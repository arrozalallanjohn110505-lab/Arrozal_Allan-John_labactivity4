"""
test_discount.py

Unit tests for the Strategy pattern implementation in src/discount.py.

Run with:
    python -m unittest discover -s tests -v
"""

import unittest
import sys
import os

# Allow the test file to import from ../src without installing a package
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from discount import (
    ShoppingCart,
    NoDiscount,
    PercentageDiscount,
    FlatDiscount,
)


class TestDiscountStrategies(unittest.TestCase):
    """Tests for each individual strategy class."""

    def test_no_discount_returns_full_price(self):
        strategy = NoDiscount()
        self.assertEqual(strategy.apply(500.0), 500.0)

    def test_percentage_discount_applies_correct_percent(self):
        strategy = PercentageDiscount(20)  # 20% off
        self.assertEqual(strategy.apply(200.0), 160.0)

    def test_flat_discount_subtracts_fixed_amount(self):
        strategy = FlatDiscount(50)
        self.assertEqual(strategy.apply(300.0), 250.0)

    def test_flat_discount_never_goes_below_zero(self):
        strategy = FlatDiscount(1000)
        self.assertEqual(strategy.apply(300.0), 0.0)

    def test_percentage_discount_rejects_invalid_percent(self):
        with self.assertRaises(ValueError):
            PercentageDiscount(150)


class TestShoppingCart(unittest.TestCase):
    """Tests for the ShoppingCart context using different strategies."""

    def setUp(self):
        """Runs before every test: build a fresh cart with sample items."""
        self.cart = ShoppingCart()
        self.cart.add_item(250.00)
        self.cart.add_item(150.00)
        self.cart.add_item(99.99)

    def test_subtotal_sums_all_items(self):
        self.assertEqual(self.cart.subtotal(), 499.99)

    def test_default_strategy_is_no_discount(self):
        self.assertEqual(self.cart.total(), 499.99)

    def test_switching_to_percentage_strategy_at_runtime(self):
        self.cart.set_strategy(PercentageDiscount(10))
        self.assertEqual(self.cart.total(), 449.99)

    def test_switching_to_flat_strategy_at_runtime(self):
        self.cart.set_strategy(FlatDiscount(100))
        self.assertEqual(self.cart.total(), 399.99)

    def test_negative_item_price_is_rejected(self):
        with self.assertRaises(ValueError):
            self.cart.add_item(-10)


if __name__ == "__main__":
    unittest.main()
