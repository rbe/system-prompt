Here is the prompt. The 5 tickets are not in it yet, so paste them into the Material field before you send it.

```
## Goal
The 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets they fund first.

## Situation
missing: any earlier attempt, or a point that makes the ranking hard. Write "none" if there is none.

## Task
Make a table in English with one line per ticket, at most one page. Rank the 5 tickets from 1 to 5 by how the team leads should fund them, so that the top 2 are the ones to fund first.

## Material
missing: the 5 open IT tickets from the ticket tool. Paste each ticket with its ID, title and description, in full.

## Done when
1. Each of the 5 tickets has one line in the table with its cost, its benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table fits on at most one page.

## Good example
missing: one example line from an earlier review, or write "none".

## Rules
Do not recommend external vendors, because the budget is internal only.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess. If a ticket has no cost or no benefit, write "missing" in that cell and do not invent a figure.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check against the 8 questions**

1. Goal and reader: yes. "The 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets they fund first."
2. Done when, and can the model run it: yes. The model can check its own table against the 3 criteria.
3. Real material pasted: **no**. The tickets are missing. Fix: paste the 5 tickets into the Material field before you send the prompt.
4. Rules with reasons, and what needs approval: yes for the rule. The vendor rule has its reason ("the budget is internal only"). Approval is covered by the "ask me first" line in Questions and uncertainty.
5. Example of good output: **no**. The format is a table and no example is given. Fix: paste one line from an earlier review into the Good example field, or write "none" there.
6. At most 3 parts: yes. The task is one table.
7. Asking and "I don't know" allowed: yes, in Questions and uncertainty.
8. A report you can check: yes, in Report.

Two things to do before you send it: paste the 5 tickets, and tell me whether there is an earlier example line or a situation that makes the ranking hard. If you say "none", I will fill those fields with "none".
