`late_fee` in `fees.py` now returns 0 when a book comes back early. I changed one line, so that the number of late days can no longer go below zero:

```python
days = max((returned - due).days, 0)
```

The fee for late books is unchanged: 0.50 EUR per day, at most 10 EUR. I have not run the code, because I can only read and write files here.

I also noticed that `reminder_date` adds 17 days although its description says 7; I left it as it is.
