"""
discount.py

Demonstrates the STRATEGY DESIGN PATTERN.

Problem it solves:
    A shopping cart needs to apply different discount rules (no discount,
    percentage discount, flat discount) depending on the promotion running
    at checkout time. Without the Strategy pattern, this usually turns into
    a big if/elif chain inside the cart class, which is hard to extend and
    hard to test in isolation.

How Strategy fixes it:
    - We define a common interface (DiscountStrategy) for "how to compute
      a discount".
    - Each concrete discount rule is its own class that implements that
      interface.
    - The ShoppingCart is only given a strategy object and simply calls
      strategy.apply(total). It doesn't know or care HOW the discount is
      calculated.
    - New discount rules can be added later as new classes, with ZERO
      changes to ShoppingCart. This satisfies the Open/Closed Principle.

Author: Arrozal, Allan John N.
Course: CPE106L-4 Software Design Laboratory
"""

from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    """Common interface every concrete discount strategy must implement."""

    @abstractmethod
    def apply(self, total: float) -> float:
        """Return the total price after the discount has been applied."""
        raise NotImplementedError


class NoDiscount(DiscountStrategy):
    """Strategy: no discount at all."""

    def apply(self, total: float) -> float:
        return round(total, 2)


class PercentageDiscount(DiscountStrategy):
    """Strategy: percentage-off discount (e.g. 10% off)."""

    def __init__(self, percent: float):
        if not 0 <= percent <= 100:
            raise ValueError("percent must be between 0 and 100")
        self.percent = percent

    def apply(self, total: float) -> float:
        discounted = total - (total * self.percent / 100)
        return round(discounted, 2)


class FlatDiscount(DiscountStrategy):
    """Strategy: flat amount off (e.g. PHP 50 off), never goes below 0."""

    def __init__(self, amount: float):
        if amount < 0:
            raise ValueError("amount must not be negative")
        self.amount = amount

    def apply(self, total: float) -> float:
        discounted = max(total - self.amount, 0)
        return round(discounted, 2)


class ShoppingCart:
    """
    The 'Context' in the Strategy pattern.

    Holds a list of item prices and delegates discount computation to
    whatever DiscountStrategy object it is given. It never implements
    discount math itself.
    """

    def __init__(self, discount_strategy: DiscountStrategy = None):
        self._items = []
        # Default to no discount if none is provided.
        self._strategy = discount_strategy or NoDiscount()

    def add_item(self, price: float) -> None:
        if price < 0:
            raise ValueError("price must not be negative")
        self._items.append(price)

    def set_strategy(self, discount_strategy: DiscountStrategy) -> None:
        """Swap the discount strategy at runtime (the key Strategy benefit)."""
        self._strategy = discount_strategy

    def subtotal(self) -> float:
        return round(sum(self._items), 2)

    def total(self) -> float:
        """Apply the current strategy to the subtotal."""
        return self._strategy.apply(self.subtotal())


if __name__ == "__main__":
    # Simple demo / sample run
    cart = ShoppingCart()
    cart.add_item(250.00)
    cart.add_item(150.00)
    cart.add_item(99.99)

    print("Subtotal:", cart.subtotal())

    cart.set_strategy(NoDiscount())
    print("Total (No Discount):", cart.total())

    cart.set_strategy(PercentageDiscount(10))
    print("Total (10% Off):", cart.total())

    cart.set_strategy(FlatDiscount(50))
    print("Total (PHP 50 Off):", cart.total())
