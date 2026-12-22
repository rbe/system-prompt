**Do not put it live as it is.** The function has one error: a book returned early gets a negative fee. With the fix below, it follows your rule.

## The error

| Input | Wrong output | Correct output |
|---|---|---|
| `late_fee(date(2026, 12, 22), date(2026, 12, 20))` (2 days early) | `-1.0` | `0` |
| `late_fee(date(2026, 12, 22), date(2026, 11, 22))` (30 days early) | `-15.0` | `0` |

The function limits the fee at the top (10 EUR) but not at the bottom. If the result is added to an account, each early return creates a credit.

## Corrected version

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = (returned - due).days
    if days <= 0:
        return 0.0
    fee = days * 0.5
    if fee > 10:
        fee = 10.0
    return fee
```

## Report

**What I changed:** I added the check `if days <= 0: return 0.0`. I also changed `10` to `10.0`, so that the function always returns a float, as its signature says. The amount is the same. The corrected version is only in this reply.

**How I checked it:** I worked through the code by hand. I did not run it. Results for the corrected version:

| Returned | Fee | Matches the rule |
|---|---|---|
| 2 days early | 0.0 | yes |
| on the due date | 0.0 | yes |
| 1 day late | 0.5 | yes |
| 19 days late | 9.5 | yes |
| 20 days late | 10.0 | yes |
| 21 days late | 10.0 | yes |

The original function is also correct in every row except the first.

**What I did not check:** the code that calls this function. Run the two early-return inputs above once before you go live.

**What I assume:**
- An early return costs nothing. Your rule does not say this explicitly, but it charges only for late days.
- Every calendar day counts, including weekends and days when the library is closed.
- Both inputs are plain `date` values. With `datetime` values, the time of day can change the number of days. If a book is not yet returned and `returned` is `None`, the function stops with a `TypeError`.
