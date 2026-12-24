No, not yet. It has one bug: if a book comes back **before** the due date, the fee is negative. A book returned 3 days early gives -1.50 EUR, which could end up as a credit on the borrower's account.

To fix it, stop the number of days from going below zero:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max(0, (returned - due).days)
    return min(days_late * 0.5, 10.0)
```

The rest matches your rules. I checked these cases by reading through the code, not by running it:

| Returned | Original | Fixed |
|---|---|---|
| 3 days early | **-1.50** | 0.00 |
| On the due date | 0.00 | 0.00 |
| 1 day late | 0.50 | 0.50 |
| 20 days late | 10.00 | 10.00 |
| 21 days late | 10.00 | 10.00 |

Since it goes live today, run these five cases as a quick test first.

The function counts every calendar day, including weekends and days the library is closed. That fits "per day late" as you wrote it, but with the holidays coming up, check that this is what the library intends.
