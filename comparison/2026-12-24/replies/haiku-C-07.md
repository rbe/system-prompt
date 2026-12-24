The function is not correct yet. If a book comes back before its due date, it returns a negative fee.

How I know: I read the code. I did not run it, because I have no tools in this conversation.

**Problem**

- Line 39, `days = (returned - due).days`, is negative when `returned` is before `due`.
- Example: due 2026-12-01, returned 2026-11-25. `days` is -6, so the function returns -3.0 EUR. The library would owe the patron money.

**What is correct**

- A return on the due date gives `days = 0`, so the fee is 0.0 EUR.
- One day late gives 0.5 EUR.
- The 10 EUR cap works.
- 0.5 is exact in binary floating point, so the results for these values are exact.

**Fix**

Replace the body of `late_fee` with:

```python
def late_fee(due: date, returned: date) -> float:
    days_late = max((returned - due).days, 0)
    return min(days_late * 0.5, 10.0)
```

This assumes that an early return has no fee. Your description does not say so. Confirm this with the library's rules before going live today.

**Check after the fix**

- due 2026-12-01, returned 2026-12-01: 0.0 EUR.
- due 2026-12-01, returned 2026-11-25: 0.0 EUR.
- due 2026-12-01, returned 2026-12-02: 0.5 EUR.
- due 2026-12-01, returned 2027-01-31 (61 days late): 10.0 EUR.

Optional: for money, a `Decimal` type is safer than `float`. The float results here are exact, so this is not a blocker.
