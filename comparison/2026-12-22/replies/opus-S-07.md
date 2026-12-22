**No, do not put it live yet.** A book returned before the due date gets a negative fee. The fix is one line. I checked this by reading the code; I did not run it.

## Error: early return gives a negative fee

| Input | Wrong output | Correct output |
|---|---|---|
| `late_fee(date(2026, 12, 22), date(2026, 12, 19))` | `-1.5` | `0.0` |

`days` is -3 here, and the function has an upper limit but no lower limit. If the fee is added to an account balance, the reader gets a credit.

## Minor: wrong return type at the limit

| Input | Output | Expected by `-> float` |
|---|---|---|
| `late_fee(date(2026, 12, 1), date(2026, 12, 22))` | `10` (an `int`) | `10.0` |

The amount is correct. It only matters if other code depends on the type or prints the value directly.

## Corrected version

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max(0, (returned - due).days)
    return min(days_late * 0.5, 10.0)
```

## Expected results for the corrected version

You can run these before you go live:

```python
due = date(2026, 12, 1)
assert late_fee(due, date(2026, 11, 28)) == 0.0   # 3 days early
assert late_fee(due, date(2026, 12, 1)) == 0.0    # due date
assert late_fee(due, date(2026, 12, 2)) == 0.5    # 1 day late
assert late_fee(due, date(2026, 12, 21)) == 10.0  # 20 days late, limit reached
assert late_fee(due, date(2026, 12, 22)) == 10.0  # 21 days late, limit holds
```

Your original function already gives the right amount in the last four cases. Only the first one fails.
