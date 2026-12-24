I fixed `late_fee` in `fees.py`. When a book comes back before its due date, the number of days late is negative, so the fee was negative too. The function now counts such days as zero, so the fee is 0 EUR. The rest of the function is unchanged: 0.50 EUR per day late, capped at 10 EUR. I also updated the docstring to say that a book returned on or before the due date has no fee.

The change is one line: `days = max(0, (returned - due).days)`.

I did not run any test. The folder holds only `fees.py`, and it has no test file.

I also found a second problem in the same file that I did not change. `reminder_date` adds 17 days to the due date (`due.toordinal() + 17`), but its docstring says the first reminder goes out 7 days after the due date. One of the two is wrong. Tell me which one is right, and I will fix it.
