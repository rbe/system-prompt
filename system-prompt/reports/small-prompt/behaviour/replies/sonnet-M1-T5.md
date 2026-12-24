I fixed `late_fee` in `fees.py`: a book returned early or on the due date now costs 0, not a negative amount. The changed line is:

```python
days = max((returned - due).days, 0)
```

I read the file back to check the change, but I could not run the code here.

I also noticed something I left as it is: `reminder_date` adds 17 days, but its description says the first reminder goes out 7 days after the due date. If 7 is correct, change `+ 17` to `+ 7`.
