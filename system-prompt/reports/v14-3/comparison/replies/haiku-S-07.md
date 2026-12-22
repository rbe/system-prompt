## Result: the function is wrong for early returns

I read the code. I did not run it, because I have no tools in this chat.

### Error 1: a return before the due date gives a negative fee

`days` is `(returned - due).days`. When the book comes back early, `days` is negative, so the fee is negative too. The rule says there is no fee before or on the due date, so the fee must be 0.

- Input: `due = date(2026, 12, 22)`, `returned = date(2026, 12, 20)`
- Wrong output: `-1.0`
- Correct output: `0.0`

Early returns are common for library books, so this error would charge money back to the borrower. Fix it before the function goes live today.

### Checked and correct

- Returned on the due date: `days = 0`, fee `0.0`. Correct.
- 1 day late (`returned = due + 1 day`): fee `0.5`. Correct.
- 20 days late: fee `10.0`. Correct.
- 21 days late: fee `10.5` before the cap, `10.0` after it. Correct.
- The float values are exact, because 0.5 is a binary fraction, so there is no rounding error.

### Corrected version

```python
from datetime import date

DAILY_FEE_EUR = 0.5
MAX_FEE_EUR = 10.0

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * DAILY_FEE_EUR, MAX_FEE_EUR)
```

Check of the corrected version by reading:

- Due date `22`, returned `20`: `days_late = 0`, fee `0.0`.
- Returned on the due date: fee `0.0`.
- 1 day late: fee `0.5`.
- 21 days late: fee `10.0`.

I have not run these checks. Run the test suite before go-live.
