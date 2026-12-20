Here is the prompt, built from your facts. The tickets aren't available yet, so the Material field has a "missing:" placeholder. Paste the 5 tickets there before you send it. I didn't make up any ticket content, costs or names.

```
## Goal
Our 12 team leads read the result on Monday. They decide which 2 of the
5 open IT tickets they fund first.

## Situation
missing: one to three sentences about what makes the ranking hard, and
what was already tried or ruled out.

## Task
Write a table in English that ranks the 5 open IT tickets. It must fit on
one page. Make one row per ticket, with these columns:
Ticket | Cost | Benefit | Rank (1 = fund first)

## Material
missing: the 5 tickets from our ticket tool, pasted in full. Put each
ticket in its own tags, for example <document source="ticket 123"> ... </document>.

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The ranks are all different.
3. The table fits on one page.

## Good example
missing: an earlier ranking table or one-page summary that the team
leads found useful, if there is one.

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

I added the "Answers only from the material" lines because the costs and benefits must come from the tickets, not from Claude's guesses. If a ticket gives no cost, that cell shows [] and the report will say so. Criterion 1 then can't fully pass until you add the missing cost.

**Check before sending (part B)**

1. Does it say what the result is for and who uses it? **Yes:** "Our 12 team leads … decide which 2 of the 5 open IT tickets they fund first."
2. Does it name a check that the model can run? **Yes:** "Each of the 5 tickets has one line… The ranks are all different." Claude can check its own table against this once the tickets are in.
3. Is the real material pasted? **No:** "missing: the 5 tickets…". *Fix:* paste the 5 tickets in full. If they are long, move the Material field to the top, above Goal.
4. Does each rule have a reason, and does the prompt say what needs approval? **No:** the rule has its reason ("because the budget is internal only"), but the prompt doesn't say where Claude may decide alone. *Fix:* add under Rules: "If two tickets seem equal, decide their order yourself, because the ranks must all differ, and give your reason in the report."
5. Is there an example of good output when the format matters? **No:** "missing: an earlier ranking table…". *Fix:* paste a past one-pager if you have one. If you don't, delete the field. The column line in Task then sets the format.
6. Does it have at most 3 parts? **Yes:** it asks for one table.
7. May the model ask and say "I don't know"? **Yes:** "If you do not know something, say 'I don't know'."
8. Does it ask for a report you can check? **Yes:** "how you checked it, and the result of the check".

**Two questions that would make the ranking better** (put your answers in Situation or Rules):

1. What counts as "benefit": users affected, time saved, risk reduced, or something else? *My proposal:* "Benefit = what the ticket says it improves, in its own words."
2. What unit should Cost use: hours, euros, or whatever each ticket gives? *My proposal:* "Use the unit the ticket gives, and name it in the cell."

If you tell me which Claude model will run the prompt (Opus, Sonnet or Haiku), I'll adjust it for that model.
