Here is the prompt. The five tickets are not in it yet, so the Material field is a placeholder. Paste the tickets and I will fill it in.

```
## Goal
The 12 team leads read the result on Monday and decide which 2 of the 5 open IT tickets they fund first.

## Situation
missing: what has been tried or ruled out so far, and what makes the choice hard (one to three sentences)

## Task
Produce one table in English, at most one page. Give one line per ticket, with the columns: cost, benefit, and rank (1 to 5).

## Material
missing: the 5 open IT tickets from the ticket tool, pasted in full (title, description, cost and benefit as written there)

Use only the material above, not your general knowledge. For each claim, quote the passage that supports it. If no passage supports a claim, leave the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter, then answer only from these quotes.

## Done when
1. The table has exactly 5 rows, one per ticket.
2. Each row has a cost, a benefit, and a rank from 1 to 5.
3. The 5 ranks are all different.
4. The table fits on one page.

## Good example
missing: one row from an earlier ranking table, if you have one. If not, the column list above sets the format.

## Rules
Recommend only internal options, not external vendors, because the budget is internal only.
If a ticket gives no cost or no benefit, write "missing: cost" or "missing: benefit" in that cell and do not estimate it.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**Check against the 8 questions**

1. Goal and who uses it: yes.
2. A check that says when the task is done, which the model can run: yes. The model can check the table against the four criteria.
3. Real material pasted: **no**. The tickets are not pasted yet. Fix: paste the 5 tickets. If they are long, move the Material field above Goal.
4. Reasons for rules, and what needs approval: **no**. The vendor rule has its reason, but the prompt does not say what needs your approval. Fix: add to Rules: "Nothing needs my approval first. The task ranks the tickets and changes none of them."
5. Example of good output: **no**. The table format matters here. Fix: paste one row from an earlier ranking table, or accept the column list as the format.
6. At most 3 parts: yes.
7. Allows the model to ask and to say "I don't know": yes.
8. A report you can check: yes.

**Notes**

- I added the two "Answers only from the material" lines. Cost and benefit must come from the tickets, not be invented.
- You did not name the model that will run this. If you tell me which one, I will apply the model differences in the template.
