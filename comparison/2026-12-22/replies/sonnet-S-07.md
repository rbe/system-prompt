The function has **one error: a book returned early gets a negative fee.** Fix it before it goes live.

| Input | Function returns | Should return |
|---|---|---|
| `late_fee(date(2026, 12, 22), date(2026, 12, 20))` | `-1.0` | `0.0` |

The fee also has no lower limit: returning 30 days early gives `-15.0`.

**Corrected version:**

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

**The rest matches your rule.** I checked these by reading the code; I couldn't run it here.

| Days after the due date | Fee in EUR |
|---|---|
| 0 (due date itself) | 0.0 |
| 1 | 0.5 |
| 20 | 10.0 (the maximum is reached) |
| 21 | 10.0 (capped) |

The new version also always returns a `float`. The old one returned the integer `10` when the cap applied, which is the same amount but could display differently.
