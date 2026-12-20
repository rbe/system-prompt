Here is the prompt. Your answers filled most fields. Two fields hold a "missing:" line, because you did not give that input.

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first.

## Situation
missing: anything about the situation that you want Claude to know, such as what was tried or ruled out, or why the 5 tickets are open. Delete this field if there is nothing to add.

## Task
Produce one table in English, at most one page. It has one row for each of the 5 open IT tickets. Each row has one line with the cost, the benefit, and a rank from 1 to 5.

## Material
missing: the 5 tickets from our ticket tool (I will paste them later).
Put each ticket in its own tags with its source, for example <document source="ticket-123"> ... </document>.

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: an example row of the kind you want, if the format matters. Put it in <example> tags. Delete this field if you do not have one.

## Rules
Do not recommend external vendors, because the budget is internal only.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. Take cost and benefit from the tickets. If a ticket does not state a cost or a benefit, write "missing in ticket" in that cell. Do not estimate it.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check with the 8 questions of part B**

1. Result and user named? Yes. "Our 12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first."
2. Check the model can run? Yes. "the 5 ranks are all different" and "each of the 5 tickets has one line" can both be tested on the table.
3. Real material pasted? **No.** The field says "missing: the 5 tickets".
   Fix: paste the 5 tickets into the Material field before you send the prompt. Without them Claude cannot give cost, benefit, or ranks.
4. Rules with reasons, and approval named? **No**, in part. The vendor rule has its reason ("because the budget is internal only"), but the prompt does not say what needs your approval.
   Fix: if some steps need your approval first, add a line such as "Ask me before you change the ranking criteria, because the team leads expect the same criteria as last time." If no step needs approval, you can leave it out.
5. Example of good output, if the format matters? **No.** The field says "missing: an example row".
   Fix: paste one example row, for instance one finished line with cost, benefit, and rank. Claude copies the format of an example more closely than it follows a description.
6. At most 3 parts? Yes. There is one table, so no plan prompt is needed.
7. May ask and say "I don't know"? Yes. The field "Questions and uncertainty" says so.
8. Report you can check? Yes. The field "Report" asks what was produced, how it was checked, and what was only assumed.

Questions 1 and 2, the two the template names as most important, are both "yes". The "no" answers are the missing tickets (3), the missing example (5), and the unstated approval points (4).

Send the prompt again with the tickets pasted in when you have them. If you paste the tickets here, I can fill the Material field and check the prompt again.
