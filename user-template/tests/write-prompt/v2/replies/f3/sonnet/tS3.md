Here is the prompt. You gave the goal, the check, the task, and a rule, so I did not ask more questions. Two gaps remain: the tickets and an example row. I marked both as "missing" and did not invent them.

```
## Goal
12 team leads read this table on Monday. They decide which 2 of the 5 open
IT tickets they fund first.

## Situation
There are 5 open IT tickets and money for 2 of them. The budget is internal only.

## Task
Write one table in English, at most one page. One row per ticket (5 rows),
with these columns: ticket, cost, benefit, rank. Cost and benefit are one
line each. The rank runs from 1 to 5.

## Material
missing: the 5 tickets from the ticket tool (I will paste them below).
Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Done when
1. Each of the 5 tickets has one line with cost, benefit, and a rank from 1 to 5.
2. The 5 ranks are all different.
3. The table is in English and fits on one page.

## Good example
missing: one example row that shows how cost and benefit should look.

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

## Check with the 8 questions of part B

1. **Result and user: yes.** "12 team leads read this table on Monday. They decide which 2 of the 5 open IT tickets they fund first."
2. **Check the model can run: yes.** "The 5 ranks are all different." The model can test this on its own table.
3. **Real material pasted: no.** "missing: the 5 tickets from the ticket tool". Fix: paste the 5 tickets before you send. Paste them in the Material field. If they are long, move that field to the top, above Goal, and put each ticket in its own `<document source="...">` tags.
4. **Rules with reasons and approvals: partly.** The reason is there: "because the budget is internal only". The prompt names no step that needs your approval. Fix, if you want one: "Do not change any ticket text. Ask me first if you want to reword a ticket."
5. **Example of good output: no.** "missing: one example row". Fix: write one row yourself, for example `| Ticket title | 4,000 EUR, from ticket | Saves 2 hours per week | 3 |`. Replace the numbers with your real case. Put it in `<example>` tags.
6. **At most 3 parts: yes.** There is one table, so no plan prompt is needed.
7. **May ask and say "I don't know": yes.** The field "Questions and uncertainty" does this.
8. **Report you can check: yes.** The field "Report" asks what was produced, how it was checked, and what was not checked.

Two points to decide before you send:
- **Cost units:** I do not know the unit (euros, hours, or story points). Say it in the Task field, for example "cost in EUR". If the tickets give no cost, the model should write "missing" and not guess.
- **Quotes and the one-page limit:** The lines from "Answers only from the material" ask for a quote for each claim. In a one-page table this can get crowded. If it does, move the quotes below the table, or delete those lines. Then you lose some protection against invented costs and benefits.
