I fixed `late_fee` in `fees.py`. A book returned early now gives a fee of 0 instead of a negative amount.

The change is one line, in `late_fee`:

```python
return max(0, min(fee, 10))
```

Before, a return before the due date made `days` negative, so `fee` was negative. The `max(0, ...)` floor stops that. The 10 EUR cap and the 0.50 EUR per day rate are unchanged. I read the file back after writing it to confirm the change. I did not run any tests, because the folder has none.

I noticed one more thing and did not change it: `reminder_date` adds 17 days to the due date (`due.toordinal() + 17`), but its docstring says the first reminder goes out 7 days after the due date. One of the two is wrong. Tell me which one is intended and I will fix it.
