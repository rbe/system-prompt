Here is the prompt. Your answers cover goal, done when, task and one rule, so I filled those in directly. The tickets are not there yet, so the Material field marks that gap. I did not make up any ticket data. Paste the 5 tickets there before you send the prompt.

```
## Goal
Our 12 team leads read the result on Monday. They use it to decide which
2 of the 5 open IT tickets they fund first.

## Situation
missing: one to three sentences on what makes this decision hard, for example
how much budget there is, or what the team leads already disagree about.

## Task
Write a table in English that compares the 5 open IT tickets. It must fit on
one page at most. Each ticket gets one row with these columns: ticket, cost,
benefit, rank (1 = fund first, 5 = fund last).

## Material
missing: the 5 tickets from our ticket tool. Paste each ticket in its own tags,
for example:
<document source="ticket tool, ticket [number]">
[ticket text]
</document>

## Done when
1. Each of the 5 tickets has exactly one row with cost, benefit, and a rank
   from 1 to 5.
2. The 5 ranks are all different.
3. The table fits on one page.

## Good example
<example>
| Ticket | Cost | Benefit | Rank |
|---|---|---|---|
| [ticket number and title] | [cost from the ticket] | [benefit in one short sentence] | [1–5] |
</example>
The features that matter: one row per ticket, one short sentence for the benefit,
and ranks 1 to 5 with no rank used twice.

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

**Check before you send (part B of the template)**

1. Does the prompt say what the result is for and who uses it? **Yes.** "Our 12 team leads … decide which 2 of the 5 open IT tickets they fund first."
2. Does it name a check that says when the task is done, and can the model run it? **Yes.** "Each of the 5 tickets has exactly one row … The 5 ranks are all different." Claude can check this on its own table.
3. Did you paste the real material? **No.** "missing: the 5 tickets from our ticket tool." Fix: paste the 5 tickets into the Material field, each in its own `<document>` tags. Do not send the prompt before you do this. Without the tickets, Claude can only make up costs and benefits.
4. Does each rule have a reason, and does the prompt say what needs your approval? **Yes.** "because the budget is internal only." Nothing needs approval, because Claude only writes a table and changes nothing.
5. Is there an example of good output, if the format matters? **Yes, but only for the format.** The `<example>` gives the columns but no real row. If your team leads have seen an earlier decision table, paste it there, because Claude follows a real example more closely than a description.
6. Does the prompt have at most 3 parts? **Yes.** It has one part: one table.
7. Does it let the model ask and say "I don't know"? **Yes.** "ask me first … say 'I don't know'."
8. Does it ask for a report that you can check? **Yes.** "how you checked it, and the result of the check."

**Three open points, each with my proposed answer (reply "yes" to accept it):**

1. **Situation:** What makes the decision hard? If you have nothing to add, I will delete the field.
   *Proposal:* "The tickets compete for one internal budget. The team leads need to see the trade-off quickly, because they decide in one meeting."
2. **Cost and benefit:** In what units? Does a ticket always give its cost?
   *Proposal:* Cost in euros, or in person-days if a ticket gives no amount. If a ticket has no cost at all, Claude writes "missing" in that cell and does not estimate it.
3. **Rely on the tickets only?** If costs and benefits must come only from the tickets, I would add the template's optional lines to "Questions and uncertainty": use only the material, quote the passage behind each claim, and mark unsupported claims with []. Those quotes would make the table longer than one page, though.
   *Proposal:* Instead, add this rule: "Take cost and benefit only from the tickets, because the team leads must be able to check each figure. Write 'missing' where a ticket does not say."

If you will run the prompt with a particular model (Opus, Sonnet or Haiku), tell me and I will adjust it. The prompt already asks for an explicit length, which Opus needs.
