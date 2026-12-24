I fixed `late_fee` in `fees.py`: an early return now gives 0 instead of a negative fee. The changed line is:

```python
return max(0, min(fee, 10))
```

Late fees are still 0.50 EUR per day, capped at 10 EUR. I read the file back after saving but didn't run the code.

I also noticed something I didn't change: `reminder_date` says the first reminder goes out 7 days after the due date, but the code adds 17. If 7 is right, I can fix that too. If 17 is right, the docstring needs updating.
