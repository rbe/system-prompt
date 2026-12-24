I fixed `late_fee` in `fees.py`, so an early return now costs 0 instead of a negative amount. The changed line:

```python
return max(0, min(fee, 10))
```

The 0.50 EUR per day rate and the 10 EUR cap are unchanged. I read the file back after saving it, but I couldn't run the code here, so the fix is untested.

I also noticed a likely bug in `reminder_date`, which I left as it is. Its docstring says the first reminder goes out 7 days after the due date, but the code adds 17. If 7 is right, I can change it.
