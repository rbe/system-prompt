I fixed `late_fee` in `fees.py`: an early return now costs 0 instead of giving a negative fee. The changed line is:

```python
fee = max(days, 0) * 0.5
```

I read the file back after saving, but I couldn't run the code here.

I also noticed that `reminder_date` says the first reminder goes out 7 days after the due date, but the code adds 17. I left it as it is. If 7 is correct, I can change it.
