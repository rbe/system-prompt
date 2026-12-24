I found the cause, but I have not changed fees.py yet. Please reply yes if you want me to make this change.

The bug: `late_fee` computes `days = (returned - due).days`. When a book comes back early, that number is negative, so the fee is negative too. The fix is to treat an early return as zero days late.

The change I would make to `late_fee` in fees.py:

```python
def late_fee(due: date, returned: date) -> float:
    """0.50 EUR per day late, at most 10 EUR. An early return has no fee."""
    days = max((returned - due).days, 0)
    fee = days * 0.5
    return min(fee, 10)
```

Nothing else in the file changes. The folder has no backup, so I will only write the file after your yes.

I did not run any tests. The folder holds only fees.py and there is no test file, so I could not check the fix by running code.

Something else I noticed and did not touch: `reminder_date` adds 17 days (`due.toordinal() + 17`), but its docstring says the first reminder goes out 7 days after the due date. One of the two is wrong. Tell me which one is right, and I can fix it in the same change.
