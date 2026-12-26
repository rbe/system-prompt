I used the short template, because this is a single task with one result. If you want to use the prompt again and again, there is also a full template with 9 fields.

```
Write a table in English, at most one page, that compares our 5 open IT tickets and ranks them from 1 (fund first) to 5 (fund last). Do not recommend external vendors, because the budget is internal only.

Goal: Our 12 team leads read the table on Monday and decide which 2 of the 5 tickets they fund first.

Material:
missing: the full text of the 5 tickets, with the cost and benefit of each

Done when: Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5. The ranks are all different. The table fits on one page.
```

Before you send it, replace this line:

- **missing: the full text of the 5 tickets.** Paste the real text from your ticket tool, not a summary. Check that each ticket states a cost and a benefit. If one does not, add the figure or write "missing: cost of ticket [number]", so that Claude does not have to guess it.

You did not say which end of the ranking is best, so I assumed that 1 means "fund first". Change that in the first sentence if you rank the other way.
