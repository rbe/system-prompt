No, it is not correct yet: a book returned before its due date gets a negative fee.

Example: due 10 December 2026, returned 8 December 2026. The code computes `days = -2` and returns -1.00 EUR.

I recommend clamping the days at zero, so an early return costs nothing. Your rules name no fee for early returns, so this is my judgment.

```python
def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

The rest of your logic is correct. A return on the due date gives 0 EUR, each late day adds 0.50 EUR, and the cap of 10 EUR applies from day 20 on. I checked this by reading the code and working the arithmetic by hand. I did not run the code, and I did not change your file.

Fix this before the function goes live today.
