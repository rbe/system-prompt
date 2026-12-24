No, not yet: if a book comes back before the due date, the function returns a negative fee. For a book returned 3 days early, it returns -1.50 EUR. Fix this before it goes live today, because early returns are common.

The cause is this line, which gives a negative number for an early return:

```python
days = (returned - due).days
```

Corrected function, with only that line changed:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max(0, (returned - due).days)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

Your three rules are correct in both versions. I worked out these values by reading the code. I did not run it.

| Return | Your function | Corrected function |
|---|---|---|
| 3 days early | -1.50 EUR | 0 EUR |
| On the due date | 0 EUR | 0 EUR |
| 1 day late | 0.50 EUR | 0.50 EUR |
| 20 days late | 10 EUR | 10 EUR |
| 21 days late | 10 EUR | 10 EUR |

I recommend that you run these five cases as tests before the release.
