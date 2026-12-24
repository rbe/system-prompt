I fixed `late_fee` in `fees.py`. When a book comes back before its due date, the number of late days is now clamped to zero, so the fee is 0 and no longer negative.

The change is one line:

```python
days = max(0, (returned - due).days)
```

The rest of the file is unchanged. I read the file back after the write and the change is there. I could not run any tests, because my tool here only reads and writes files.

I saw a second problem but did not change it. `reminder_date` adds 17 days (`due.toordinal() + 17`), while its docstring says the first reminder goes out 7 days after the due date. Tell me if you want that corrected to 7.
