No, not yet: if a book comes back before its due date, the function returns a negative fee. A book returned 3 days early gives -1.50 EUR. If your system adds up fees, this amount would reduce what the reader owes.

The cause is this line, which can produce a negative number of days:

```python
days = (returned - due).days
```

Fix that one line before the function goes live:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max(0, (returned - due).days)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

The rules you named are otherwise correct in the code. I worked these values out by reading the corrected code; I did not run it.

| Case | Fee |
|---|---|
| 3 days early | 0 EUR |
| On the due date | 0 EUR |
| 1 day late | 0.50 EUR |
| 20 days late | 10 EUR |
| 21 days late | 10 EUR |

Run these five cases as a test before the release.
