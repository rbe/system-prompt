No, do not ship `late_fee` as it is: it returns a negative fee when a book comes back before the due date. For example, a return 3 days early gives -1.50 EUR.

Use this version:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

The change does two things:

- `max(..., 0)` sets the fee for early returns to 0 EUR.
- `10.0` makes the capped fee a `float`, as the signature promises. Your version returns the integer `10` when the cap applies.

I checked both versions by reading the code; I did not run them. Before going live today, run these cases against the new version:

| Return date compared with due date | Expected fee |
|---|---|
| 3 days early | 0.00 EUR |
| on the due date | 0.00 EUR |
| 1 day late | 0.50 EUR |
| 20 days late | 10.00 EUR |
| 21 days late | 10.00 EUR |

Both versions count every calendar day, including weekends and days when the library is closed. If your fee rules exclude such days, the function needs a further change.
