**Don't put it live as it is.** The function has one error: a book returned before the due date gets a negative fee. With the one-line fix below, it follows your rule.

## The error

| Input | Wrong output | Correct output |
|---|---|---|
| `late_fee(date(2026, 12, 22), date(2026, 12, 20))` (2 days early) | `-1.0` | `0` |
| `late_fee(date(2026, 12, 22), date(2026, 12, 1))` (21 days early) | `-10.5` | `0` |

`days` is negative for an early return, and the code only limits the fee at the top. If the fees are added up per user, an early return would reduce that user's other fees.

## Corrected version

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max(0, (returned - due).days)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

## Report

**What I changed:** only the `days = ...` line, which now never goes below 0. The corrected version is in this message.

**How I checked it:** I worked through the code by hand and did not run it. These are the results for the corrected version with due date 22 December 2026:

| Returned | Days late | Fee in EUR |
|---|---|---|
| 20 December 2026 | 0 (2 days early) | 0 |
| 22 December 2026 (due date) | 0 | 0 |
| 23 December 2026 | 1 | 0.50 |
| 11 January 2027 | 20 | 10 |
| 12 January 2027 | 21 | 10 (capped) |

The original gives the same correct fees for the last four rows.

**What I did not check:** the code that calls this function, including what it passes for a book that has not been returned yet. `None` would raise a `TypeError`.

**What I assume:**
- An early return costs nothing. Your rule only mentions late days.
- Every calendar day counts, including weekends and days when the library is closed.
- Both inputs are plain `date` values, as the signature says. With two `datetime` values, a book returned less than 24 hours after the due time would count as 0 days late, even on the next calendar day.
