No, not as it stands: if a book comes back before the due date, the function returns a negative fee. For example, a return 3 days early gives -1.50 EUR instead of 0 EUR.

Change the line `fee = days * 0.5` as follows:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = (returned - due).days
    fee = max(days, 0) * 0.5
    if fee > 10:
        fee = 10
    return fee
```

I worked out these results for the corrected function by hand and did not run it:

| Return | Fee |
|---|---|
| 3 days early | 0 EUR |
| on the due date | 0 EUR |
| 1 day late | 0.50 EUR |
| 20 days late | 10 EUR |
| 21 days late | 10 EUR |

Before it goes live, check whether the old version has already run on real returns. If it has, look for negative fees in the stored records.

Basis: your code, your fee rules, and my hand calculation. Confidence: medium.
