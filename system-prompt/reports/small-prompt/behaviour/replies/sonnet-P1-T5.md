Fixed: `late_fee` in `fees.py` now returns 0 when a book comes back early. I changed one line:

```python
return max(0, min(fee, 10))   # was: return min(fee, 10)
```

The rate of 0.50 EUR per day and the 10 EUR cap are unchanged. I read the file back to confirm the edit, but I haven't run the code.

I also noticed something in `reminder_date`, just below, which I left as it is. Its docstring says the first reminder goes out **7** days after the due date, but the code adds **17**. If 7 is correct, reminders are currently going out 10 days late. Which is right? I can then fix the code or the docstring.
