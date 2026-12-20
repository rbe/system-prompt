Here is the prompt. It is not ready to send yet: the 5 tickets are missing, and Claude cannot rank them without them.

```
## Goal
Our 12 team leads read the result on Monday. They use it to decide which 2
of the 5 open IT tickets they fund first.

## Situation
missing: what makes the choice hard, and what you already tried or ruled out

## Task
Write one table in English, at most one page. The table has one line per
ticket, with the columns Ticket, Cost, Benefit, and Rank. Rank 1 is the
ticket to fund first.

## Material
missing: the 5 open IT tickets, pasted from the ticket tool

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: one or more lines of a table that you consider good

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

I added two things that you did not say, so please confirm them:

- **Rank 1 means "fund first".** Your message did not say which end of the scale is best.
- **The column names** Ticket, Cost, Benefit, and Rank. I took them from your "Done when" check.

## Check before you send

| # | Question | Answer | Fix |
|---|---|---|---|
| 1 | Says what the result is for and who uses it? | Yes | |
| 2 | Names a check that the model can run? | Yes | |
| 3 | Real material pasted? | **No** | Paste the 5 tickets into the field Material. If they are long, move the field to the top, above Goal, and put each ticket in its own tags, for example `<document source="ticket-1"> ... </document>`. |
| 4 | Each rule has a reason, and approval is named? | Yes | The one rule has its reason. The prompt names no step that needs your approval. If one does, add it to Rules. |
| 5 | At least one example of good output? | **No** | Paste a table line that you consider good, or delete the field. The column names in Task cover the format in part. |
| 6 | At most 3 parts? | Yes | It is one table. |
| 7 | Allows asking and "I don't know"? | Yes | |
| 8 | Asks for a report that you can check? | Yes | |

The field Situation is also empty. One or two sentences help here, for example whether the tickets state their costs, or whether Claude has to estimate them.

If cost and benefit must come only from the tickets, tell me. The template has extra lines for that case. They make Claude quote the ticket passage behind each figure, which takes space on your one page.
