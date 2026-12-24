No, not as written: if a book comes back before its due date, the function returns a negative fee.

Example: due 10 March 2026, returned 8 March 2026. Then `days` is -2 and the function returns -1.0 EUR. I checked this by reading the code. I did not run it.

Python returns a negative `.days` for an earlier date (unverified; check in the Python `datetime` documentation).

Fix: count the days from zero at the lowest, then apply the cap.

```python
def late_fee(due: date, returned: date) -> float:
    days = max((returned - due).days, 0)
    return min(days * 0.5, 10.0)
```

The fix keeps the three rules: no fee on the due date (0 days gives 0.0), 0.50 EUR per late day, and a maximum of 10.0 EUR.

Before go-live, test these cases: returned 1 day early gives 0.0; returned on the due date gives 0.0; 1 day late gives 0.5; 20 days late gives 10.0; 21 days late gives 10.0.

I did not run any test or the code itself. This reply rests on reading your code only.
