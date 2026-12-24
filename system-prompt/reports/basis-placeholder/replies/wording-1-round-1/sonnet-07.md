No, do not ship it as it is: a book returned before the due date gets a negative fee. For example, a return 4 days early gives -2.00 EUR.

The fix is to count early returns as 0 days late:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max((returned - due).days, 0)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

With this change, the function follows your three rules:

| Return | Fee |
|---|---|
| 4 days early | 0.00 EUR |
| on the due date | 0.00 EUR |
| 1 day late | 0.50 EUR |
| 20 days late | 10.00 EUR |
| 21 days late | 10.00 EUR |

I did not run the code. I worked out these values by hand from the code, so run these five cases as a test before it goes live.
