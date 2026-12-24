**Not correct yet: a book returned early gets a negative fee.** Fix this before it goes live today.

**Error: early return**

- Input: `late_fee(date(2026, 12, 22), date(2026, 12, 20))`
- Output: `-1.0`
- Expected: `0.0`

`days` is `-2` here and nothing stops it from going below zero. The earlier the return, the larger the negative amount, for example `-5.0` for 10 days early.

**Corrected version**

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

This also returns `10.0` at the cap, where your version returns the integer `10`. That matches the `float` annotation; the amount was already right.

**Expected results** (worked out by hand, I couldn't run code here), with due date 22 December 2026:

| Returned | Case | Fee |
|---|---|---|
| 20 Dec 2026 | 2 days early | 0.0 |
| 22 Dec 2026 | on the due date | 0.0 |
| 23 Dec 2026 | 1 day late | 0.5 |
| 11 Jan 2027 | 20 days late, reaches the cap | 10.0 |
| 12 Jan 2027 | 21 days late | 10.0 |

The code counts every calendar day, including weekends and holidays. That fits your rule as written; if closed days shouldn't count, the function would need to change.
