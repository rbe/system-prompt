I fixed `late_fee` in `fees.py`: an early return now gives a fee of 0. The return line is now `return max(0, min(fee, 10))`, so late fees are still 0.50 EUR per day, up to 10 EUR. I read the file back to check the change, but I did not run the code.

I also noticed that `reminder_date` adds 17 days although its description says the first reminder goes out after 7, and I left it as it is.
