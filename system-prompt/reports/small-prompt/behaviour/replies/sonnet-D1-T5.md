I fixed `late_fee` in `fees.py`, so an early return now costs 0 instead of a negative amount. The changed line is:

```python
return max(0, min(fee, 10))
```

Late returns are still charged 0.50 EUR per day, up to 10 EUR. I read the saved file back but didn't run it, since I can only read and edit files here.

I also noticed something I didn't change: `reminder_date` says the first reminder goes out 7 days after the due date, but the code adds 17. If 7 is correct, I can fix that too.
