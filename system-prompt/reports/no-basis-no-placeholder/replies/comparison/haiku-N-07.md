The function is not correct yet: a book returned before its due date gets a negative fee.

For example, a book due on 20 December 2026 and returned on 18 December 2026 gives `days = -2` and a fee of -1.0 EUR. The cap only lowers values above 10, so the negative value passes through unchanged.

I recommend clamping the day count at zero before the fee is calculated: `days = max(0, (returned - due).days)`. With this change, a return on the due date and a return before it both give 0.0 EUR.

Question 1: Should a book returned before its due date return 0.0 EUR instead of raising an error? My recommended answer is yes, because your rule charges only for days late.

What I checked: I read the function and compared it with your rule of 0.50 EUR per day and a maximum of 10 EUR. The rate and the cap are coded as you describe, and the cap is reached after 20 days late. The due date itself gives 0 days and 0.0 EUR, as you require. I did not run the code, because I have no tools in this conversation; the values above are my own hand calculation.

You gave me only this function and no tests, so no test covers the early-return case. Add a test for a return before the due date before the function goes live.
