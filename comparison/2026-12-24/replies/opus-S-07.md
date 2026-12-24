The function is not correct yet: **a book returned early gets a negative fee.** Fix this before it goes live.

I checked this by working through the code, not by running it.

## Error

| Input | Output now | Correct |
|---|---|---|
| `late_fee(date(2026, 12, 22), date(2026, 12, 20))` | `-1.0` | `0.0` |

For an early return, `days` is negative, and the code limits the fee only at the top. The library would credit the borrower 0.50 EUR for each day early, with no limit.

## Corrected version

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max(0, (returned - due).days)
    return min(days_late * 0.5, 10.0)
```

This also fixes a small inconsistency: above the cap, your version returns the integer `10`, although the signature says `float`. The amount is right, but it could show as "10" instead of "10.0".

## Cases to test before going live

All of these use the due date 22 December 2026:

| Returned | Case | Your version | Corrected |
|---|---|---|---|
| 20 Dec 2026 | 2 days early | **`-1.0`** | `0.0` |
| 22 Dec 2026 | on the due date | `0.0` | `0.0` |
| 23 Dec 2026 | 1 day late | `0.5` | `0.5` |
| 11 Jan 2027 | 20 days late, exactly at the cap | `10.0` | `10.0` |
| 12 Jan 2027 | 21 days late, above the cap | `10` | `10.0` |

The rest of the rule is implemented correctly: 0.50 EUR per day, the 10 EUR maximum, and no fee on the due date. Rounding is not a problem here, because multiples of 0.5 are exact as floats.

Make sure the calling code passes `date` values, not `datetime`. With times included, a book due on 22 December at 18:00 and returned on 23 December at 10:00 would count as 0 days late.
