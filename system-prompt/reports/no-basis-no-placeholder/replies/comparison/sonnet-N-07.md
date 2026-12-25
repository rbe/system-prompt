No, the function is not correct: if a reader returns a book early, it returns a negative fee. For example, a return 3 days before the due date gives -1.50 EUR instead of 0 EUR.

Change the line that calculates `days`, so that it never goes below zero:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max((returned - due).days, 0)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

With this change, the other rules you stated hold. A return on the due date costs 0 EUR, 1 day late costs 0.50 EUR, and 20 or more days late cost 10 EUR. I worked these values out by reading the code, and I did not run it.
