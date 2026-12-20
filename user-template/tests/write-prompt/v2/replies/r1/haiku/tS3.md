I took this as a task prompt for a chat, not a system prompt. The prompt below is ready except for the Material field, which needs your five tickets. Do not send it until they are pasted in.

```
## Goal
Our 12 team leads read the result on Monday, 21 December 2026, and decide which 2 of the 5 open IT tickets we fund first.

## Situation
The 5 open IT tickets are in our ticket tool. missing: anything that makes the ranking hard, for example tickets without a cost figure.

## Task
Make one table in English, at most one page, with one line per ticket. Columns: ticket, cost, benefit, rank (1 to 5).

## Material
missing: the text of the 5 open IT tickets, pasted as it is from the ticket tool. Put each ticket in its own tags, for example <document source="ticket-1"> ... </document>.

## Done when
1. Each of the 5 tickets has one line in the table, with a cost, a benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table fits on one page.

## Good example
[optional, missing: one row from an earlier table, in <example> tags]

## Rules
Keep every recommendation internal and do not name external vendors, because the budget is internal only.
Rank the tickets alone; you do not need my approval for the ranks.
If a ticket gives no cost or benefit, write "missing: [what]" in that cell instead of a guessed figure, because the team leads would read a guess as a fact.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each claim, quote the passage that supports it. If no passage supports a claim, leave the claim out and mark the place with [].

## Report
At the end, tell me:
- what you produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check before sending (part B)**

Six of the eight questions are yes. Two are no:

- **Question 3, real material:** no. The tickets are not pasted yet. Fix: paste the five tickets into the Material field.
- **Question 5, example of good output:** no. The table format matters, and no example is given. Fix: add one row from an earlier table in the Good example field.

**What I still need**

1. **Tickets:** paste the five tickets as they are, each with its number. Proposed: paste all five in one message.
2. **Situation:** what makes the ranking hard? Proposed: some tickets may have no cost figure.
3. **Units:** in which unit should cost and benefit be given? Proposed: cost in EUR as the ticket states it, benefit in one sentence.
4. **Example:** do you have one row from an earlier table? Proposed: no, so I remove the Good example field.

Reply "yes" to accept each proposal, or give your own answer. When the tickets are in, I will fill the Material field, run the check again, and give you the final prompt.
