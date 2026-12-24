I fixed `late_fee` in `fees.py`: a book that comes back early now costs 0 instead of a negative fee. The number of late days can no longer go below zero:

```python
days = max((returned - due).days, 0)
```

Fees for late books are calculated as before: 0.50 EUR per day, at most 10 EUR. I have not run the code, because I can only read and edit files here.

I also noticed a mismatch in `reminder_date`, which I did not change. Its description says the first reminder goes out 7 days after the due date, but the code adds 17 days. Which number is right? If it is 7, I'll correct the code; if it is 17, I'll correct the description.
