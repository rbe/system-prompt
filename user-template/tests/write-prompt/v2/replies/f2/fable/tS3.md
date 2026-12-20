The prompt is written, but it is not ready to send: the 5 tickets are missing, and without them Claude would have to invent costs and benefits. Paste them where the prompt says "missing", then send it.

```
## Goal
Our 12 team leads read this table on Monday. They use it to decide which 2
of the 5 open IT tickets they fund first.

## Situation
missing: one to three sentences on what makes the choice hard, or delete this field

## Task
Produce one table in English, at most one page. One line per ticket, with
these columns: Ticket, Cost, Benefit, Rank. Rank 1 is the ticket to fund first.

## Material
missing: the 5 open IT tickets, pasted from the ticket tool

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.

## Good example
missing: a table of this kind that your team leads found useful, or delete this field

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

I added three things that you did not say, so please check them:

- **Rank direction:** I wrote that rank 1 is the ticket to fund first. Reverse it if your team reads ranks the other way.
- **Columns:** I named the four columns from your "Done when" line.
- **Only from the tickets:** The four lines under Material tell Claude to take cost and benefit only from the tickets and to mark a gap with []. Delete them if Claude should estimate costs itself.

## Check before you send

| # | Question | Answer |
|---|---|---|
| 1 | Says what the result is for and who uses it? | Yes |
| 2 | Names a check for "done" that the model can run? | Yes |
| 3 | Real material pasted? | **No** |
| 4 | Each rule has a reason, and approvals are named? | **No** |
| 5 | At least one example of good output, if the format matters? | **No** |
| 6 | At most 3 parts? | Yes |
| 7 | Allows the model to ask and to say "I don't know"? | Yes |
| 8 | Asks for a report that you can check? | Yes |

Fixes for each "no":

- **Question 3:** Paste the 5 tickets in full under Material. If they are long, move the field Material to the top of the prompt, above Goal, and put each ticket in its own tags, for example `<document source="ticket-1"> ... </document>`.
- **Question 4:** Your rule has its reason, but the prompt does not say what needs your approval. If nothing does, add this line to Rules: "No step needs my approval."
- **Question 5:** The format matters here, so paste an earlier table under Good example and say which features matter. If you have none, delete the field; the column names in Task then carry the format.
