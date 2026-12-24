I fixed `late_fee` in `fees.py`: a book that comes back early now costs 0 instead of a negative amount. The one changed line is:

```python
days = max((returned - due).days, 0)
```

Late returns are still 0.50 EUR per day, at most 10 EUR. I read the file back after saving, but I haven't run the code.

I also noticed something in `reminder_date`, which I left unchanged. Its description says the first reminder goes out 7 days after the due date, but the code adds 17. If 7 is the right number, I can change it.
