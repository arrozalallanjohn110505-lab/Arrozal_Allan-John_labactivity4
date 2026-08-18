# Lab Activity 4: Design Patterns and Unit Testing
**CPE106L-4 Software Design Laboratory** — Dr. John De Guzman Tarampi

## Design Pattern Used: Strategy Pattern

### Why this pattern fits the problem
A shopping cart needs to support several interchangeable discount rules
(no discount, percentage-off, flat-amount-off) that can change depending
on the current promotion. A naive solution would hard-code the discount
logic inside the cart using an `if/elif` chain, which violates the
**Open/Closed Principle** — every new promotion would require editing the
cart class itself.

The **Strategy Pattern** solves this by:
- Defining a common interface, `DiscountStrategy`, with one method:
  `apply(total)`.
- Implementing each discount rule (`NoDiscount`, `PercentageDiscount`,
  `FlatDiscount`) as its own class that follows that interface.
- Giving the `ShoppingCart` (the "context") a strategy object it can call
  without knowing how the discount math works internally.
- Allowing the strategy to be swapped at runtime via
  `cart.set_strategy(...)`, and allowing new discount types to be added
  later with **zero changes** to `ShoppingCart`.

This keeps each discount rule isolated, independently testable, and easy
to extend — which is exactly what the Strategy pattern is designed for.

## Folder Structure
```
labactivity4/
├── src/
│   └── discount.py        # Strategy pattern implementation + demo run
├── tests/
│   └── test_discount.py   # Unit tests (10 test cases)
├── output_sample.txt       # Captured terminal output (demo + tests)
└── README.md
```

## How to Run

1. (Optional) Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # on Ubuntu/WSL
   ```

2. Run the demo script (sample run of the pattern):
   ```bash
   python3 src/discount.py
   ```

3. Run the unit tests:
   ```bash
   python3 -m unittest discover -s tests -v
   ```

No external dependencies are required — only the Python standard library
(`abc`, `unittest`).

## Sample Output

```
Subtotal: 499.99
Total (No Discount): 499.99
Total (10% Off): 449.99
Total (PHP 50 Off): 449.99
```

## Test Cases (10 total, all passing)
| # | Test | What it verifies |
|---|------|-------------------|
| 1 | `test_no_discount_returns_full_price` | NoDiscount leaves total unchanged |
| 2 | `test_percentage_discount_applies_correct_percent` | 20% off computes correctly |
| 3 | `test_flat_discount_subtracts_fixed_amount` | Flat discount subtracts the right amount |
| 4 | `test_flat_discount_never_goes_below_zero` | Discount can't push total negative |
| 5 | `test_percentage_discount_rejects_invalid_percent` | Invalid percent (>100) raises `ValueError` |
| 6 | `test_subtotal_sums_all_items` | Cart correctly sums item prices |
| 7 | `test_default_strategy_is_no_discount` | Cart defaults to `NoDiscount` |
| 8 | `test_switching_to_percentage_strategy_at_runtime` | Strategy can be swapped at runtime |
| 9 | `test_switching_to_flat_strategy_at_runtime` | Strategy swap works for flat discount too |
| 10 | `test_negative_item_price_is_rejected` | Cart rejects invalid (negative) prices |

All 10 tests pass (`Ran 10 tests ... OK`), satisfying the "at least three
meaningful test cases" requirement with margin.
