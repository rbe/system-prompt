Here is the prompt. It is not ready to send yet: the 5 tickets are missing, and without them Claude would have to invent the costs and benefits.

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the
5 open IT tickets they fund first.

## Situation
missing: one to three sentences on what makes the choice hard, and what
you already tried or ruled out

## Task
Write one table in English that compares the 5 tickets. One line per ticket,
with the columns ticket, cost, benefit, and rank (1 to 5). At most one page.

## Material
missing: the 5 tickets from the ticket tool

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: one line of a table that your team leads found useful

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

I ran the template's 8 check questions on it. Five are met: goal, check, at most 3 parts, permission to ask, and report. Three are not:

1. **Material (question 3): no.** Paste the full text of the 5 tickets in place of the "missing" line. If they are long, move the field Material to the top, above Goal, and put each ticket in its own tags, for example `<document source="ticket-1"> ... </document>`.
2. **Approval (question 4): no.** The rule has its reason, but the prompt does not say what needs your approval. If nothing does, add to Rules: "You may decide the ranking alone."
3. **Example (question 5): no.** The format matters here, so paste one good table line, or delete the field if you have none.

The field Situation is also empty. Fill it or delete it.

One decision for you: should cost and benefit come only from the ticket texts? If yes, add these lines at the end of Material, after the tickets:

```
Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
```

I recommend adding them if the tickets state their costs. If they do not, Claude can only estimate, and the prompt should say whether estimates are allowed.
