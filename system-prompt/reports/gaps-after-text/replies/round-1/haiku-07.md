No, not as written: it gives a negative fee when a book comes back before its due date. Change the day count to `max(0, ...)`, as shown below. I read your function. I did not run it or any test.

Change this line in `late_fee`:

```python
days = max(0, (returned - due).days)
```

Why: for an early return, `(returned - due).days` is negative. A book returned 2 days early gives `days = -2` and `fee = -1.0`, which credits the borrower 1.00 EUR. Your rules do not cover early returns, so I assume a fee of 0.00 EUR for them. Please confirm this.

What I checked by reading the code:
- Returned on the due date: `days = 0`, so the fee is 0.00 EUR. This matches your rule.
- 20 days late gives 10.00 EUR, and 21 days late also gives 10.00 EUR. This matches your cap.
- 0.5 is exact in binary floating point, so the sums do not drift at these amounts.

What I did not check: I did not run the function or any test.

Test cases I suggest: due date (0.00 EUR), 1 day late (0.50 EUR), 20 days late (10.00 EUR), 25 days late (10.00 EUR), 2 days early (0.00 EUR).

My judgment: for money, I would use `Decimal` or whole cents instead of `float`. The current values are exact, so this is not a bug today.

Questions:
1. Should a book returned early have no fee, as a book returned on the due date has? I recommend yes, and the changed line does that.
2. Does the library allow a grace period before the fee starts? Your rules do not mention one, so I assume there is none. If there is one, the function needs a change.
