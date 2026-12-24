I fixed `late_fee` in `fees.py`. When a book came back before its due date, the number of days was negative, so the fee was negative too. Now the number of late days is never below zero, so an early or on-time return has a fee of 0 EUR. The rest of the rate is unchanged: 0.50 EUR per late day, capped at 10 EUR.

I could not run any tests here. The folder has no test file and I have no way to run one. I checked the change by reading the file again.

I also saw a second problem, which I did not change because you did not ask for it. `reminder_date` says in its docstring that the first reminder goes out 7 days after the due date, but the code adds 17 days (`due.toordinal() + 17`). Should I change it to 7?
