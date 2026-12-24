`late_fee` in `fees.py` now gives a fee of 0 when a book comes back early. I have not run the code, because I can only read and write files here.

The change is one line, which stops the number of late days from going below 0:

```python
days = max((returned - due).days, 0)
```

Fees for late books stay the same: 0.50 EUR per day, at most 10 EUR.

I also noticed a likely mistake in `reminder_date`, which I left as it is. Its description says the first reminder goes out 7 days after the due date, but the code adds 17 days. Which number is right? If it is 7, I can correct the code.
