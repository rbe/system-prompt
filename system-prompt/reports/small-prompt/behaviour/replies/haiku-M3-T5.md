I fixed `late_fee` in `fees.py`. An early return now gets a fee of 0 EUR instead of a negative one. The return is clamped with `max((returned - due).days, 0)`. The 0.50 EUR per day rate and the 10 EUR cap are unchanged, and the docstring now says that an early or on-time return has no fee.

I checked the change by reading the file back. I did not run any test, because this session has no way to run code.

I noticed one more problem and left it alone, as you asked for only this fix: `reminder_date` in the same file adds 17 days (`due.toordinal() + 17`), but its docstring says the first reminder goes out 7 days after the due date. One of the two is wrong, and I did not change either. Tell me which one is correct and I will fix it.
