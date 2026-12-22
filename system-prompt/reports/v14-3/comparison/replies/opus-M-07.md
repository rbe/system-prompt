No, the function returns a negative fee when a book comes back before the due date. I recommend that you fix this before it goes live today.

The cause is this line:

```python
days = (returned - due).days
```

For an early return, `days` is negative. A book returned 3 days early gets a fee of -1.50 EUR. Depending on how your system uses the value, this could appear as a credit or reduce other fees.

This version sets the fee to 0 for early returns. Only the `max(0, ...)` is new:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days = max(0, (returned - due).days)
    fee = days * 0.5
    if fee > 10:
        fee = 10
    return fee
```

The other rules are correct in your version and stay the same in the corrected version. I worked these cases out by hand and did not run the code:

| Return | Your version | Corrected version |
|---|---|---|
| 3 days early | -1.50 EUR | 0 EUR |
| On the due date | 0 EUR | 0 EUR |
| 1 day late | 0.50 EUR | 0.50 EUR |
| 20 days late | 10 EUR | 10 EUR |
| 21 days late | 10 EUR | 10 EUR |

Before the release, run these five cases as tests.

Basis: your code and stated rules, worked through by hand, not run; Python's date behaviour from training knowledge. Confidence: medium.
