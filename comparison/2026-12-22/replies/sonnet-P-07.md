No, don't ship it as it is: **an early return gives a negative fee.** A book returned 4 days before the due date yields `-2.0`, which could end up as a credit on the borrower's account.

Fixed version:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

The rest matches your rules: no fee on the due date, 0.50 EUR per day after it, and at most 10 EUR (reached at 20 days). Using `10.0` also means the capped result is a `float` like the others, where your version returns the integer `10`. Float rounding isn't a problem here, because multiples of 0.5 are exact at these sizes.

Quick checks to run before it goes live (I haven't run the code):

```python
due = date(2026, 12, 22)
assert late_fee(due, date(2026, 12, 18)) == 0     # early
assert late_fee(due, due) == 0                    # on the due date
assert late_fee(due, date(2026, 12, 23)) == 0.5   # 1 day late
assert late_fee(due, date(2027, 1, 11)) == 10     # 20 days, reaches the cap
assert late_fee(due, date(2027, 1, 12)) == 10     # 21 days, stays capped
```

Every calendar day counts, including holidays and days the library is closed. With the Christmas break coming up, check that this is what you intend.
