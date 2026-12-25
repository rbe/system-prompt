No, do not put it live yet: if a book comes back early, the function returns a negative fee. A book returned 3 days before the due date gives -1.50 EUR.

The cause is this line, which has no lower limit for `days`:

```python
days = (returned - due).days
```

This version fixes it:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max(0, (returned - due).days)
    return min(days * 0.5, 10.0)
```

The rest of your function matches your three rules. I worked these values out by reading the code. I did not run either version.

| Returned | Your function | Fixed version |
|---|---|---|
| 3 days early | -1.50 EUR | 0.00 EUR |
| On the due date | 0.00 EUR | 0.00 EUR |
| 1 day late | 0.50 EUR | 0.50 EUR |
| 20 days late | 10.00 EUR | 10.00 EUR |
| 21 days late | 10.00 EUR | 10.00 EUR |

I recommend running these five cases as tests before the release today.

The fixed version also always returns a `float`. Your function returns the integer `10` when the fee reaches the limit, although the signature promises a `float`.

Both versions need a return date. If your program calls the function for a book that is still on loan and passes `None`, it stops with a `TypeError`.
