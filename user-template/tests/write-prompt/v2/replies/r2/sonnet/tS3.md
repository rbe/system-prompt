Here is the prompt. I filled part A of the template with your facts. Where you gave me nothing, I did not invent anything.

```
## Goal
12 team leads read the result on Monday. They decide which 2 of the 5 open
IT tickets they fund first.

## Situation
The 5 tickets are in our ticket tool. The budget is internal only.

## Task
Produce a table in English, at most one page. One row per ticket (5 rows).
Each row has: the ticket, its cost, its benefit, and a rank from 1 to 5.

## Material
missing: the 5 tickets (I will paste them from the ticket tool)

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: one example row (optional; see the note below the prompt)

## Rules
Do not recommend external vendors, because the budget is internal only.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
If a ticket gives no cost or no benefit, write "missing" in that cell. Do not estimate it.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Before you send it, two things are open. These are the "no" answers from the 8 questions of part B.

- **Question 3 (real material): no.** The field Material says "missing: the 5 tickets". Fix: paste the 5 tickets there before you send. If they are long, move the field Material to the top of the prompt, above Goal, and put each ticket in its own tags, for example `<document source="ticket-123"> ... </document>`.
- **Question 5 (example of good output): no.** The format matters here, and the prompt has no example. Fix: write one example row, for instance `| Ticket | Cost | Benefit | Rank |` with one filled line, and put it under Good example in `<example>` tags. If you have no example, delete the field. Without it, Claude chooses the columns on its own.

I answered the other six questions with yes:

1. Goal and users: yes ("12 team leads … decide which 2 of the 5 open IT tickets they fund first").
2. Check: yes ("Each of the 5 tickets has one line … the 5 ranks are all different"). Claude can run it on its own table.
3. (see above)
4. Rules with reasons: yes ("because the budget is internal only"). The prompt names no step that needs approval, because the task is one table.
5. (see above)
6. At most 3 parts: yes, it is one table.
7. Ask and say "I don't know": yes, in the field Questions and uncertainty.
8. Report: yes.

Two choices of mine, which you can reverse:

- I added the optional lines to "Questions and uncertainty", because the ranking must rest on your tickets alone. The line about a missing cost or benefit is my addition. If you do not want it, delete it, and Claude may then estimate the figures.
- I did not apply the section "Differences between models", because you did not say which model will run the prompt. Tell me the model and I will check the prompt against that section.

Send me the tickets, and I will put them into the prompt for you.
