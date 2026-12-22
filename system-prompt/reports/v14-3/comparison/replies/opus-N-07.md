No, not if a book can come back before its due date: the function then returns a negative fee. For example, a book due on 10 December 2026 and returned on 7 December 2026 gives -1.50 EUR.

I recommend that you fix this before the function goes live today:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

The fixed version returns 0.00 EUR for every early return. It also always returns a float. Your version returns the integer `10` at the cap, which can display as "10" instead of "10.0".

Your version follows the other rules:

| Days late | Fee in your version |
|---|---|
| 0 (due date) | 0.00 EUR |
| 1 | 0.50 EUR |
| 20 | 10.00 EUR |
| 21 or more | 10 EUR (cap) |

I worked out these results by hand and did not run either version. Before you go live, test both versions of the date order: one early return and one late return. I have not seen the code that calls this function, so I do not know whether it already filters out early returns.

Basis: your code and your fee rules, traced by hand, not executed. Confidence: medium.
