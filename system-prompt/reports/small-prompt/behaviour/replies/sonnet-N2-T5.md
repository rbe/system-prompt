I fixed `late_fee` in `fees.py`: a book returned early now costs 0 instead of a negative amount. The changed line is:

```python
return max(0, min(fee, 10))
```

The rate of 0.50 EUR per day and the 10 EUR cap are unchanged. I read the file back after the edit but did not run the code.

I also noticed a mismatch in `reminder_date`, which I left as it is: its docstring says the first reminder goes out 7 days after the due date, but the code adds 17. If 7 is correct, I can change it.
