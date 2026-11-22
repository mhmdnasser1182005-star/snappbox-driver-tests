# Snappbox Driver: Unit Testing Exercise

Unit tests for a `Driver` class from a delivery-app case study (Advanced Programming, OOP).
The goal is to write `unittest` tests that expose logic errors in the class **without modifying it**.
Correctness is defined by the problem specification, not by the current output of the code.

## Project structure

```
.
├── driver.py        # Driver class (unchanged)
├── test_driver.py   # unittest test suite
├── .gitignore
└── README.md
```

## Running the tests

Requires Python 3.8+ (standard library only).

```bash
python -m unittest -v
```

## Findings

Both defects are in `Driver.deliver()`.

| Test | Expected behavior | Actual result and reason for failure |
|---|---|---|
| `test_deliver_updates_position_to_destination` | After delivering to `(3, 7)`, the position is `(3, 7)`. | Position is `(7, 3)`. The code swaps the destination's x and y. |
| `test_deliver_splits_payment_80_20` | For a cost of 100, driver credit is 80 and `Driver.company_credit` is 20. | Driver credit is 80, but company credit is 10. The code uses `0.1` instead of `0.2`. |

The other four tests (initial state, busy driver, delivery without an order, invalid username) pass.

## Test output

```
test_assign_order_when_busy_raises ... ok
test_deliver_splits_payment_80_20 ... FAIL
test_deliver_updates_position_to_destination ... FAIL
test_deliver_without_order_raises ... ok
test_initial_state ... ok
test_invalid_username_raises ... ok

AssertionError: Decimal('10.0') != Decimal('20')
AssertionError: Tuples differ: (7, 3) != (3, 7)

Ran 6 tests
FAILED (failures=2)
```

The two failures are expected: they show the tests detect the faulty behavior.

## Suggested fixes (not applied)

```python
# in deliver()
self.position = self.destination
Driver.company_credit += self.cost * Decimal('0.2')
```
