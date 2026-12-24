I fixed `late_fee` in `fees.py`: a book that comes back early now gives a fee of 0. Late returns still cost 0.50 EUR per day, up to 10 EUR. I have not run the code.

The changed line:

```python
days = max((returned - due).days, 0)
```

I also noticed a likely bug in `reminder_date`, which I left alone. Its description says the first reminder goes out 7 days after the due date, but the code adds 17. Which number is right? If it is 7, I can correct the code.
