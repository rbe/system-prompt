## Result

The function has one error. A book returned before its due date gets a negative fee. The rule does not allow that.

### Error 1: early return gives a negative fee

- Input: `late_fee(date(2026, 12, 22), date(2026, 12, 20))`
- Wrong output: `-1.0`
- Correct output: `0.0`. A book returned early is not late, so there is no fee and no refund.

Why: `(returned - due).days` is `-2`, and `-2 * 0.5` is `-1.0`. The cap only limits values above 10, so nothing stops a negative value.

### Checked and correct

- Returned on the due date: `late_fee(date(2026, 12, 22), date(2026, 12, 22))` gives `0.0`. Correct.
- 1 day late: `0.5`. Correct.
- 20 days late: `10.0`. Correct.
- 21 days late: `10.5` is capped to `10.0`. Correct.
- Float precision: `0.5` is exact in binary floating point, so the results have no rounding error.

I checked these by hand. I had no tools to run the code, so no test was run.

### Corrected version

```python
from datetime import date

def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    fee = days_late * 0.5
    return min(fee, 10.0)
```

Checks on the corrected version, by hand:

- Returned 2 days early (2026-12-20 vs. due 2026-12-22): `0.0` (was `-1.0`).
- Returned on the due date: `0.0`.
- 1 day late: `0.5`.
- 20 days late: `10.0`.
- 21 days late: `10.0`.

Not checked: callers that pass `datetime` objects instead of `date` objects. The type hints say `date`, so I did not test that case.
