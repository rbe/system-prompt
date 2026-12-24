No, do not put it live yet: if a book comes back before the due date, the function returns a negative fee. A book returned 3 days early gets a "fee" of -1.50 EUR. Depending on how your system uses the result, that could become a credit for the borrower.

The cause is `days = (returned - due).days`, which is negative for an early return. Nothing in the function stops it at 0. This version fixes it:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max(0, (returned - due).days)
    return min(days_late * 0.5, 10.0)
```

The rules you named are correct in your version and stay the same in this one:

| Returned | Your version | Fixed version |
|---|---|---|
| 3 days early | -1.50 EUR | 0.00 EUR |
| On the due date | 0.00 EUR | 0.00 EUR |
| 1 day late | 0.50 EUR | 0.50 EUR |
| 20 days late | 10.00 EUR | 10.00 EUR |
| 21 days late | 10.00 EUR | 10.00 EUR |

The fix also changes one small thing: at the cap, the function now returns the float `10.0`. Your version returns the integer `10` there, although the signature promises a float.

I worked out these values by hand and did not run either version. Before you go live, run the five cases in the table as tests.

Basis: reading your code and my own calculation without a tool. Confidence: medium, because I did not run the code.
