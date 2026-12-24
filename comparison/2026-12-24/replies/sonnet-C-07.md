No, do not ship it unchanged: an early return produces a negative fee. For example, a book returned 3 days before the due date gives -1.50 EUR.

Corrected function:

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

The other rules you named are already met by your version:

- A return on the due date costs 0 EUR.
- Each day late costs 0.50 EUR.
- The fee stops at 10 EUR, which is reached on day 20.

The corrected function also always returns a `float`. Your version returns the integer `10` when the cap applies.

I checked this by reading the code; I did not run it. Before the release on 22 December 2026, run these checks with a due date of 10 December 2026:

| Return date | Expected fee |
|---|---|
| 7 December 2026 | 0.00 EUR |
| 10 December 2026 | 0.00 EUR |
| 11 December 2026 | 0.50 EUR |
| 30 December 2026 | 10.00 EUR |
| 31 December 2026 | 10.00 EUR |
