Here is the prompt. Your message gives the goal, the check, the task, and the rule, so I used them as you wrote them. I did not make up any ticket, cost, or benefit. Each gap is marked "missing: …" so you can fill it in when you paste the tickets.

```
## Goal
Our 12 team leads read this table on Monday. They use it to decide which 2
of the 5 open IT tickets they fund first.

## Situation
missing: what makes the choice hard, and what has already been tried or ruled out.
missing: how to weigh cost against benefit when you rank the tickets.

## Task
Make a table in English, no longer than one page. Use one row per ticket,
with these columns: Ticket | Cost | Benefit | Rank (1 to 5).

## Material
missing: the 5 tickets from our ticket tool. I will paste each one here, like this:
<document source="ticket tool, ticket [number]"> ... </document>

## Done when
1. The table has exactly 5 rows, one for each ticket.
2. Each row has a cost, a benefit, and a rank from 1 to 5.
3. Each rank from 1 to 5 is used exactly once.
4. The table fits on one page.

## Good example
missing: an example of a table you liked, for example from an earlier decision.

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

**Check with the 8 questions (part B)**

1. Does it say what the result is for and who uses it? **Yes.** "used to decide which 2 of the 5 open IT tickets they fund first."
2. Does it name a check, and can the model run it? **Yes.** "Each rank from 1 to 5 is used exactly once." The model can count the rows and ranks itself.
3. Is the real material pasted? **No.** "missing: the 5 tickets." Fix: paste the 5 tickets before you send. If they are long, move the Material field to the top, above Goal.
4. Does each rule have a reason, and does the prompt say what needs your approval? **Partly.** The vendor rule has its reason ("because the budget is internal only"). The prompt does not say where the model may decide alone. Fix: add to Rules: "You decide the ranks yourself. Name your reason for each rank in one short phrase in the Benefit column." Leave this out if you want only the bare table.
5. Is there an example of good output? **No.** The format matters here, because it is a table for 12 people. The column list in Task covers part of it. Fix: paste a table you liked into Good example, inside `<example>` tags.
6. At most 3 parts? **Yes.** It is one table, so it does not need a plan first.
7. Can the model ask and say "I don't know"? **Yes.** The field "Questions and uncertainty" is kept as the template writes it.
8. Does it ask for a report you can check? **Yes.** The field "Report" is kept as the template writes it.

**Questions only you can answer.** Each one has my proposal, so you can reply "yes" to accept it:

1. How should the model weigh cost against benefit? This sets the rank, so it matters most.
   *Proposal:* "Rank by benefit per cost. If two tickets are close, rank the one with the lower cost higher."
2. Should cost and benefit come only from the tickets? The leads decide on money, so an invented figure would do harm.
   *Proposal:* yes. Add the template's lines at the end of Material: "Use only the material above, not your general knowledge. For each claim, quote the passage that supports it. If no passage supports a claim, leave the claim out and mark the place with []." With this, a ticket without a cost shows "[]" instead of a guess.
3. What makes the choice hard (Situation)?
   *Proposal:* leave it out if nothing special applies. Then delete the Situation field.
4. What does "one page" mean for you?
   *Proposal:* "at most 5 rows and about 300 words in total." That is a limit the model can check.

You said "Claude" without naming a model. If you tell me which one (Opus, Sonnet, Haiku, or Fable), I will check the template's notes on model differences. For this short task they would change little.
