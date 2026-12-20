Here is the prompt. Four things are still missing, and I have marked each one in the prompt. The most important is the 5 tickets: the prompt can run without them, but the table cannot be filled.

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the 5 open IT tickets we fund first.

## Situation
The 5 open IT tickets compete for one internal budget. The team leads need the tickets side by side, so that the ranks can be compared. [proposed by me, from your goal; correct it if it is wrong]

## Task
Make one table in English, at most one page, with one line per ticket. Columns: ticket, cost, benefit, rank (1 to 5). Rank 1 is the ticket to fund first.

## Material
missing: the 5 open IT tickets from our ticket tool. Paste the full text of each ticket here.

## Done when
1. Each of the 5 tickets has exactly one line in the table, with its cost, its benefit, and a rank from 1 to 5.
2. The 5 ranks are all different: each of 1, 2, 3, 4, 5 appears once.
3. The table fits on one page.
4. No external vendor is named or recommended.

## Good example
<example>
missing: one example row from an earlier table that the team leads liked
</example>

## Rules
- Do not recommend external vendors, because the budget is internal only.
- If a ticket gives no cost or no benefit, write "missing: cost" or "missing: benefit" in that cell, and do not estimate it, because the team leads decide on figures they can trace to the ticket. [proposed by me, not from your notes]

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check before sending (8 questions)**

1. Goal and who uses it: yes.
2. A check that says when the task is done, and that the model can run: yes. The model can check the ranks and the line count in its own table.
3. Real material pasted: **no**. The tickets are missing. Fix: paste the 5 tickets in place of the placeholder.
4. Rules with reasons, and what needs your approval: **no**. The vendor rule has its reason, but the prompt names no step that needs your approval. This is a read-only table, so you may not need one. If you want one, add: "Do not change any ticket in the tool."
5. Example of good output, since the format matters: **no**. Fix: paste one row from an earlier table you liked, or tell me there is none.
6. At most 3 parts: yes. It is one table.
7. Allows the model to ask and to say "I don't know": yes.
8. Report that you can check: yes.

**Questions for you**

1. Paste the 5 tickets. Without them, the table cannot be filled.
2. Situation: is my proposed sentence right? Answer "yes", or correct it.
3. Example: one row from an earlier table you liked, or "no example"?
4. Rules: do you want my added rule about missing cost or benefit? Answer "yes" or "no".
5. Which model will run this prompt: Opus 5.5, Sonnet 5.5, or Haiku 5.5? The template has a few points for each, and I will apply them.
