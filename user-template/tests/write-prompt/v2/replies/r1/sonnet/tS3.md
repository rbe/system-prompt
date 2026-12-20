Your message already answers the goal, the check, the task, the material and the rule, so I have no questions. Here is the prompt. The tickets are not pasted yet, so the Material field says "missing".

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the 5
open IT tickets they fund first.

## Situation
There are 5 open IT tickets and funding for only 2 of them. The budget is
internal only.

## Task
Produce one table in English that fits on one page. Make one row per ticket,
5 rows in all. Each row has the ticket, one line with cost and benefit, and a
rank from 1 to 5. Rank 1 is the ticket to fund first.

## Material
missing: the 5 tickets from our ticket tool. I will paste them in my next
message. Do not start before I have pasted them.

## Done when
1. The table has exactly 5 rows, one per ticket.
2. Each row has one line with cost, benefit, and a rank from 1 to 5.
3. All 5 ranks are different.
4. The table fits on one page.

## Good example
Use this format. The values are placeholders, not real data:
<example>
| Rank | Ticket | Cost | Benefit |
|------|--------|------|---------|
| 1 | [ticket title] | [cost] | [benefit in one line] |
</example>

## Rules
Do not recommend external vendors, because the budget is internal only.
Take cost and benefit from the tickets. If a ticket gives no cost or no
benefit, write "not stated in ticket" in that cell. Do not estimate it.
Nothing needs my approval first. You decide the wording of the lines alone.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. If no ticket
supports a claim, leave the claim out and mark the place with [].

## Report
At the end, tell me:
- what you produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

I ran the 8 questions of part B on the prompt.

1. Goal and user: yes. "Our 12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets they fund first."
2. A check the model can run: yes. "The table has exactly 5 rows" and "All 5 ranks are different."
3. Real material: **no.** The Material field reads "missing: the 5 tickets…".
   - Fix: paste the 5 tickets in your next message, or put them in the prompt before you send it. If they are long, put the field Material at the top.
4. Reasons and approval: yes. "…because the budget is internal only." and "Nothing needs my approval first."
5. Example of good output: **partly.** The example is a format skeleton with placeholders, not a real row.
   - Fix: if you have a table from an earlier round, paste one real row in its place.
6. At most 3 parts: yes. It is one table, so no plan prompt is needed.
7. Permission to ask and to say "I don't know": yes. "…ask me first." and "say 'I don't know'."
8. A report you can check: yes. "how you checked it, and the result of the check"

I added two things you did not ask for. Both come from your own facts:
- The rule to write "not stated in ticket" when a ticket has no cost or benefit. Without it, the model may invent figures.
- The "use only the material" lines, because the cost and benefit must come from the tickets.

If you want a different rule, say so and I will change it.

I did not know which model will run the prompt, so I added no model-specific lines. Tell me the model, and I will apply the template's section on differences between models.
