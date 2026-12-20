Here is the prompt, built from your facts in the order of the template. Your answers cover the goal, the check, the task, the material and the rule, so I asked nothing more. I wrote no Situation field, because you gave none. The tickets are not here yet, so the Material field holds a visible gap.

```
## Goal
12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first.

## Task
Produce one table in English, at most one page. It has one line for each of the 5 tickets, with these columns: ticket, cost, benefit, rank. Rank the tickets from 1 to 5, where 1 is the ticket to fund first.

## Material
The 5 open IT tickets:
missing: the text of the 5 tickets (I will paste them before you start)

## Done when
1. The table has exactly one line for each of the 5 tickets.
2. Each line has a cost, a benefit, and a rank from 1 to 5.
3. All 5 ranks are different.
4. The table is in English and fits on one page.

## Rules
Do not recommend external vendors, because the budget is internal only.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Before you send it:** replace the line "missing: …" with the 5 tickets. If they are long, move the Material field to the top, above Goal, and put each ticket in its own `<document source="...">` tags.

**Check with the 8 questions of part B**

1. Does it say what the result is for and who uses it? **Yes.** "12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first."
2. Does it name a check the model can run? **Yes.** "All 5 ranks are different" and "Each line has a cost, a benefit, and a rank from 1 to 5". The model can run this check on its own table.
3. Is the real material pasted, and at the top if long? **No.** The Material field says "missing: the text of the 5 tickets". Fix: paste the tickets before you send. The model cannot give cost and benefit without them. If a ticket gives no cost or benefit, the model should say so and not guess.
4. Does each rule have a reason, and does the prompt say what needs your approval? **Yes.** The rule has its reason: "because the budget is internal only". Nothing needs approval, because the task only ranks the tickets and changes nothing.
5. Is there an example of good output, if the format matters? **No.** The format is a table, so an example would help. Fix: add a field "Good example" with one finished table from an earlier round, in `<example>` tags. If you have none, name the columns and their order, as the Task field now does. I did not invent an example row, because it would need made-up figures.
6. At most 3 parts? **Yes.** There is one part: one table. A plan prompt first is not needed.
7. Does it allow the model to ask and to say "I don't know"? **Yes.** The field "Questions and uncertainty" does.
8. Does it ask for a report you can check? **Yes.** The field "Report" does.

The two "no" answers are the missing tickets and the missing example. The tickets are required. The example is optional.
