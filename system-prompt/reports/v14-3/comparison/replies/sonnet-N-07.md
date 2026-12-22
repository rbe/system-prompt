No, not yet: if a book comes back before the due date, the function returns a negative fee. For example, a return 4 days early gives -2.00 EUR. Change the `days` line before it goes live:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max((returned - due).days, 0)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

With this change, these cases match your rule. Run them before you release:

| Returned | Expected fee |
|---|---|
| 4 days before the due date | 0.00 EUR |
| on the due date | 0.00 EUR |
| 1 day late | 0.50 EUR |
| 20 days late | 10.00 EUR |
| 21 days late | 10.00 EUR |

The function counts every calendar day, including weekends and holidays. If your library does not charge for closed days, the function needs that rule too.

Basis: your code and fee rule, checked by hand calculation; I did not run the code. Confidence: high.
