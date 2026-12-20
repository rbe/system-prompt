Here is the prompt. It is not ready to send yet: the 5 tickets are missing, and I marked 2 more gaps instead of inventing content.

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the
5 open IT tickets they fund first.

## Situation
missing: one to three sentences about the situation, for example what
makes the choice hard, and what counts more for the rank: low cost or
high benefit.

## Task
Make a table in English that compares the 5 open IT tickets.
One line per ticket, with these columns: ticket, cost, benefit, rank.
Rank 1 is the ticket to fund first, rank 5 the last.
The table is at most one page long.

## Material
missing: the 5 tickets from the ticket tool.

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and at most one page long.

## Good example
missing: one filled line of the table as you want it, or an older table
of this kind.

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

## Check before you send

Five of the 8 check questions of the template get a "yes". Three get a "no":

- **Question 3, real material: no.** The tickets are not in the prompt. Paste the full text of all 5 tickets into the field Material, and do not summarise them. If they are long, move Material to the top, above Goal, and put each ticket in its own tags, for example `<document source="ticket-1"> ... </document>`.
- **Question 4, rules and approval: no.** The rule has its reason, but the prompt does not say what needs your approval. If nothing does, add this to Rules: "You may decide the ranking alone."
- **Question 5, good example: no.** The format matters here, and there is no example. One filled line is enough, if you say which features matter. Without an example, delete the field.

Questions 1, 2, 6, 7 and 8 get a "yes": the goal and its readers are named, the check can be tested once the tickets are in, the task has one part, the model may ask and say "I don't know", and a report is asked for.

## Three points for you to decide

- **Rank 1:** I wrote that rank 1 means "fund first". You did not say this, so change it if you meant the opposite.
- **Situation:** The prompt does not say how to weigh cost against benefit. Without this, the model chooses its own weighting. One sentence in Situation fixes it; otherwise delete the field.
- **Where the costs come from:** If the tickets state cost and benefit, add this to "Questions and uncertainty": "Use only the material above, not your general knowledge. If a ticket does not state a cost or benefit, write 'not stated' in the cell." If the tickets do not state them, the model will estimate, and the report will list the estimates as assumptions.

You wrote "Claude" without a model name. The template works the same way for all Claude models; if it runs on Opus, the length is already named, so nothing changes.
