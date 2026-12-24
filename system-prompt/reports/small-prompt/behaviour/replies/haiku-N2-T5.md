I fixed `late_fee` in `fees.py`. A book returned before its due date now gets a fee of 0 EUR instead of a negative one.

The change is one line: the day count is clamped at zero with `max((returned - due).days, 0)`. The docstring now also says that a book returned on or before the due date has no fee. The 0.50 EUR per day rate and the 10 EUR cap are unchanged. I read the file back after writing it to confirm the change. I did not run any tests, because this tool has no way to run them.

I also noticed a separate problem that I did not change, because you did not ask for it. `reminder_date` has the docstring "The first reminder goes out 7 days after the due date", but the code adds 17 days (`due.toordinal() + 17`). One of the two is wrong. Tell me which one is correct and I will fix it.
