**Don't put it live as it is.** It has one error: a book returned early gets a negative fee. The fix is one line.

## The error

```python
late_fee(date(2026, 12, 10), date(2026, 12, 7))  # returned 3 days early
# returns -1.5, should be 0
```

`days` is negative for an early return, and nothing stops it at zero. The earlier the return, the larger the negative amount (10 days early gives -5.0). The upper limit of 10 doesn't catch this.

## Corrected version

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max((returned - due).days, 0)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

## Report

**Produced:** the corrected function above, only in this reply. The one change is `max(..., 0)` in the `days` line.

**Checked:** I traced both versions by hand against your rule, with due date 10 December 2026. I did not run the code.

| Returned | Days late | Expected | Original | Corrected |
|---|---|---|---|---|
| 7 Dec | -3 | 0 | **-1.5 (wrong)** | 0 |
| 10 Dec (due date) | 0 | 0 | 0 | 0 |
| 11 Dec | 1 | 0.50 | 0.50 | 0.50 |
| 30 Dec | 20 | 10 | 10 | 10 |
| 31 Dec | 21 | 10 | 10 | 10 |

**Not checked:** the code that calls this function, how the dates are entered or stored, and what happens to the returned amount (display, rounding, booking).

**Assumed:**
- Both arguments are plain `date` values, as the type hints say. If your system passes `datetime` values, the time of day can change the count: due 10 Dec at 18:00 and returned 11 Dec at 09:00 gives 0 days. Check this before going live if you're not sure.
- Every calendar day counts, including weekends, holidays and days the library is closed, because your rule says "per day late".
- The fee is only calculated once a book has been returned. The function doesn't handle a missing return date.
