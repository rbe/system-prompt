I fixed `late_fee` in `fees.py`: a book that comes back early now gives a fee of 0. Late returns are calculated as before, at 0.50 EUR per day and at most 10 EUR. I haven't run the code, as I can only read and edit files here.

The change is one line, which stops the number of late days from going below zero:

```python
days = max((returned - due).days, 0)
```

I also noticed a mismatch in `reminder_date`, which I left alone. Its description says the first reminder goes out 7 days after the due date, but the code adds 17. Which is right? If it's 7, I'll change the code.
