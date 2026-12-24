**No, don't ship it as it is: an early return produces a negative fee.** If a book is due on 22 December and comes back on 20 December, `days` is -2 and the function returns -1.0. Depending on how the result is used, that could credit the borrower or reduce other charges.

Fixed version:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

The rest of your rules were already handled correctly:

- **On the due date:** the fee is 0.0.
- **Per day late:** 0.50 EUR, so one day late is 0.50.
- **Cap:** 20 days or more gives 10 EUR.

The fix also always returns a `float`; your version returns the integer `10` when the cap applies.

Quick tests to run before it goes live (I haven't run the code, I only read it):

```python
due = date(2026, 12, 22)
assert late_fee(due, date(2026, 12, 20)) == 0.0   # early
assert late_fee(due, due) == 0.0                  # on time
assert late_fee(due, date(2026, 12, 23)) == 0.5   # 1 day late
assert late_fee(due, date(2027, 1, 11)) == 10.0   # 20 days late
assert late_fee(due, date(2027, 1, 12)) == 10.0   # 21 days, capped
```

This counts every calendar day, including weekends and holidays when the library may be closed. If closed days shouldn't be charged, that needs extra logic.
