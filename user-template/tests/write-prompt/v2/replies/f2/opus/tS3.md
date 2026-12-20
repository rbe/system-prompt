Here is the prompt, built from your five points. The tickets aren't in it yet, so it has a placeholder where they go. Paste them there before you send it. I didn't make up any ticket content, costs or benefits.

```
## Goal
Our 12 team leads read the result on Monday. They use it to decide which 2 of
the 5 open IT tickets they fund first.

## Situation
There are 5 open IT tickets and the budget is internal only. The team leads
fund 2 tickets first; the other 3 wait.
missing: how to weigh cost against benefit (for example benefit per cost,
or benefit first and cost only as a tie-breaker), and anything already ruled out.

## Task
Write a table in English, at most one page. One row per ticket, with the cost,
the benefit, and a rank from 1 to 5. Rank 1 is the ticket to fund first.

## Material
missing: the 5 tickets from our ticket tool, pasted in full, each in its own tags:
<document source="ticket [ID]"> ... </document>

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Done when
1. Each of the 5 tickets has exactly one row with cost, benefit, and rank.
2. The ranks are 1, 2, 3, 4 and 5, each used once.
3. The table is in English and fits on one page.

## Good example
<example>
| Rank | Ticket | Cost | Benefit |
|------|--------|------|---------|
| 1 | [ticket ID and title] | [cost from the ticket] | [benefit in one short sentence] |
</example>
The features that matter: one row per ticket, rows sorted by rank, and
cost and benefit taken from the ticket text.

## Rules
Do not recommend external vendors, because the budget is internal only.
You may set the ranking alone. The team leads make the final decision.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**What I added and why**
- **"Answers only from the material."** I added this block so Claude can't invent costs or benefits. If a ticket has no cost, that cell will show `[]`. Then point 1 of "Done when" isn't met, and you'll see the gap.
- **A one-row example table.** It only shows the format, with placeholders. I suggested sorting the rows by rank so the top 2 come first. If you want a different order, change that line.
- **"You may set the ranking alone."** This covers the template's question about which decisions Claude may make by itself.

**Check against the template (part B)**
1. Goal: yes. "decide which 2 of the 5 open IT tickets they fund first"
2. Done when: yes. Three checks Claude can do by reading its own table.
3. Material: **no**. The field says "missing: the 5 tickets". **Fix:** paste the 5 tickets in full, not a summary. If they're long, move the Material field to the top, above Goal.
4. Rules have reasons, and approval is covered: yes. "because the budget is internal only"; "You may set the ranking alone."
5. Example output: yes, but only as a format. "| Rank | Ticket | Cost | Benefit |" A real table from an earlier ranking would be better, if you have one.
6. At most 3 parts: yes. One table.
7. Allowed to ask and to say "I don't know": yes. The field "Questions and uncertainty".
8. Report you can check: yes. The field "Report".

**Two questions, each with my suggested answer (reply "yes" to accept)**
1. How should Claude weigh cost against benefit? *Suggestion:* rank by benefit relative to cost, and if two tickets come out equal, rank the cheaper one higher. If you accept, I'll put this in the Situation field in place of the "missing" line.
2. Which Claude model will run it (Opus, Sonnet or Haiku)? *Suggestion:* it doesn't matter much. The prompt already states the length ("at most one page") and doesn't ask Claude to write out its reasoning. That covers the template's notes on differences between models.
