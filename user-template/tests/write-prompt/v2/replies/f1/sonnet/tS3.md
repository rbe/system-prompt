Here is the prompt. Your answers already covered goal, done-when, task, material and rule, so I did not ask again. The tickets are not pasted yet, so the Material field says "missing".

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first.

## Task
Write a table in English, at most one page. It has one row for each of the 5 open IT tickets. Each row has the ticket, its cost, its benefit, and a rank from 1 to 5.

## Material
The 5 open IT tickets.
missing: the text of the 5 tickets (I will paste them from our ticket tool)

## Done when
1. The table has exactly 5 rows, one per ticket, and each row is one line with cost, benefit, and rank.
2. The ranks are 1 to 5, and all of them are different.
3. The table is in English and fits on one page.

## Rules
Do not recommend external vendors, because the budget is internal only.
Take cost and benefit from the tickets. If a ticket does not give one of them, write "unknown" in that cell and do not estimate it, because the team leads decide with this table.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Check with the 8 questions of part B:

1. Result for, and who uses it: **yes.** "Our 12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first."
2. Check that the model can run: **yes.** Done when: 5 rows, ranks 1 to 5 all different, English, one page. The model can check all of these in its own output.
3. Real material pasted: **no.** The field says "missing: the text of the 5 tickets". Fix: paste the 5 tickets into the Material field before you send the prompt, each one in its own `<document source="...">` tags. They are short, so the field stays below Goal.
4. Each rule has a reason, and approval is stated: **no** for approval. The vendor rule has its reason ("because the budget is internal only"). Nothing in the prompt says what needs your approval. Fix, if it matters to you: add the line "Nothing needs my approval. Decide alone, but ask me first if a ticket is unreadable." If you want no such line, leave it out. This task only produces a table.
5. At least one example of good output, because the format matters: **no.** The Good example field is left out, because I had no real example and must not invent one. Fix: paste one row you would like, for example a line of an earlier ranking table, or tell me the columns and the unit of cost (money, hours, or both) and I add it. Without it, "cost" and "benefit" can come out in different forms.
6. At most 3 parts: **yes.** One table, no plan needed.
7. Allows the model to ask and to say "I don't know": **yes.** The field "Questions and uncertainty" is in the prompt, and the rule for missing cost or benefit says "unknown".
8. Report you can check: **yes.** The field "Report" is in the prompt.

Before you send: fill the "missing" in Material (question 3), and add an example row if you have one (question 5).
