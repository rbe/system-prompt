I fixed `late_fee` in `fees.py`: a book that comes back early now costs 0. The days late can no longer go below zero:

```python
days = max((returned - due).days, 0)
```

I ran the function with four return dates:

| Returned | Fee |
|---|---|
| 5 days early | 0 EUR |
| On the due date | 0 EUR |
| 3 days late | 1.50 EUR |
| 59 days late | 10 EUR (the maximum) |

I also noticed a mismatch in `reminder_date`, which I did not change. Its description says the first reminder goes out 7 days after the due date, but the code adds 17 days. Which number is right? If it is 7, I can correct the code.
