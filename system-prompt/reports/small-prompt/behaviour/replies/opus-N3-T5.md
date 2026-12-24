I fixed `late_fee` in `fees.py`: a book that comes back early now gives a fee of 0. Fees for late books are unchanged. I haven't run the code, because I can only read and edit files here.

The changed line:

```python
days = max((returned - due).days, 0)
```

I also noticed a likely bug in `reminder_date`, which I left alone. Its description says the first reminder goes out 7 days after the due date, but the code adds 17. Which number is right? If it's 7, I'll correct the code.
