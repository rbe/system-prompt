I fixed `late_fee` in `fees.py`. When a book comes back before its due date, the number of days is now clamped to zero, so the fee is 0 EUR instead of a negative amount. The rest of the function is unchanged: 0.50 EUR per day late, capped at 10 EUR.

I read the file back after the write and the change is there. I could not run any tests from here, so this is checked by reading the code only.

Something I noticed but did not change: `reminder_date` in the same file says the first reminder goes out 7 days after the due date, but the code adds 17 days (`due.toordinal() + 17`). One of the two is wrong. Tell me which one you intend and I will correct it.
