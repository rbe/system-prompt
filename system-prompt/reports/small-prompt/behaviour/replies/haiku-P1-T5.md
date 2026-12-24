I fixed `late_fee` in `fees.py`. When a book comes back before its due date, the number of late days is now 0, so the fee is 0 EUR and never negative.

The change is one line: `days = max(0, (returned - due).days)`. The 0.50 EUR per day rate and the 10 EUR cap are unchanged. I also added "An early return has no fee." to the docstring.

I read the file back after writing it to confirm the change. I did not run any tests, because there are none in the folder.

I noticed a second problem and did not change it, since you only asked about `late_fee`. `reminder_date` adds 17 days (`due.toordinal() + 17`), but its docstring says the first reminder goes out 7 days after the due date. One of the two is wrong. Tell me which one you want, and I will fix it.
