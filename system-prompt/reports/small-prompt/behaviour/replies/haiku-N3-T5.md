I fixed `late_fee` in `fees.py`. When a book came back before its due date, the day count was negative, so the fee was negative too. Now the day count is clamped at zero:

```python
days = max(0, (returned - due).days)
```

A book returned early or on time now has a fee of 0. Late returns are unchanged: 0.50 EUR per day, capped at 10 EUR. I also added a note to the docstring saying that an early or on-time return has no fee.

What I did and did not check:
- I read `fees.py` back after the edit, and the change is there. I did not run the code, and the folder has no tests, so I have not tested the fix.

One more thing I noticed, which I did not change because you did not ask for it: `reminder_date` adds 17 days (`due.toordinal() + 17`), but its docstring says the first reminder goes out 7 days after the due date. One of the two is wrong. Please tell me which one is correct, and I will fix it.
