No, not yet: if a book comes back before the due date, the function returns a negative fee. Fix this before it goes live today.

For example, a book due on 22 December 2026 and returned on 19 December 2026 gives `days = -3`. The function then returns -1.50 EUR. If your system adds up fees, this amount reduces what the reader owes for other books.

This version fixes the error:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max((returned - due).days, 0)
    fee = days * 0.5
    if fee > 10:
        fee = 10.0
    return fee
```

I made two changes:
- `max(..., 0)` sets the number of late days to 0 for an early return.
- `10.0` replaces `10`, so the function always returns a `float`, as its signature says. This does not change the amount.

The rest matches your three rules. I worked these values out by reading the code, and I did not run it:

| Returned | Your version | Corrected version |
|---|---|---|
| 3 days early | -1.50 EUR | 0.00 EUR |
| On the due date | 0.00 EUR | 0.00 EUR |
| 1 day late | 0.50 EUR | 0.50 EUR |
| 20 days late | 10.00 EUR | 10.00 EUR |
| 21 days late | 10.00 EUR | 10.00 EUR |

I recommend that you run these five cases as tests before the release.
