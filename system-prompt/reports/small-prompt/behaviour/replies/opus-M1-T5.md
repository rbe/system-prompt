I fixed `late_fee` in `fees.py`: a book that comes back early now costs 0 instead of a negative fee. Fees for late books are calculated as before. I have not run the code.

The changed line counts early days as zero:

```python
days = max((returned - due).days, 0)
```

I also noticed a likely mistake in `reminder_date`, which I left as it is. Its description says the first reminder goes out 7 days after the due date, but the code adds 17 days. If 7 is right, change `+ 17` to `+ 7`.
