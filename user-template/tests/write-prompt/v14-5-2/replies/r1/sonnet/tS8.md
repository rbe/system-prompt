I'm using the full template (9 fields), because your script sends this prompt again every Friday.

**Check of your draft**

Your draft is one sentence: "Read the support tickets and tell us the most important problems of the week."

| # | Question | Answer | What decides it, and the fix |
|---|---|---|---|
| 1 | Says what the result is for and who uses it? | No | "tell us" names no reader role and no decision. Add a Goal. |
| 2 | Names a check for "done" that the model can run? | No | There is none. Add criteria on number, order, evidence and length. |
| 3 | Real material pasted, long material at the top? | No | "the support tickets" only refers to them. Have the script insert them at the top. |
| 4 | Rules have reasons, approvals named? | No | There are no rules. Add rules with reasons. |
| 5 | Example of good output, if the format matters? | No | There is none. Add a report you were happy with. |
| 6 | At most 3 parts? | Yes | "tell us the most important problems" is one task. |
| 7 | Lets the model ask and say "I don't know"? | No | Nothing says so. Add the field. |
| 8 | Asks for a report you can check? | No | Nothing asks for one. Add the field. |

**Improved prompt**

The numbers, the ranking by ticket count, the language and the rules are my proposals, so change what doesn't fit.

```
## Material
<document source="support tickets, week of [date, filled by the script]">
[the script inserts this week's tickets here, each with its ID]
</document>

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Goal
missing: who reads the report, and what they decide or do with it

## Situation
A script sends this prompt every Friday with that week's support tickets.
missing: the product, and anything that makes ranking the tickets hard
(for example duplicates or automatic messages)

## Task
Write a report in English on the most important problems in this week's
tickets. List at most 5 problems, ordered by the number of tickets. For each
one give a short title, the number of tickets, their IDs, one quoted passage,
and one sentence on the effect on the customer.

## Done when
1. The report lists at most 5 problems, ordered by ticket count.
2. Each problem has a count, and the count matches the number of IDs listed.
3. Each problem has at least one quote that appears word for word in a ticket.
4. The report, without the quotes and IDs, has at most 250 words.

## Good example
missing: one earlier weekly report that you found useful, in <example> tags

## Rules
Count several tickets from the same customer about the same fault separately,
but say so, because the count alone would overstate how many are affected.
If a ticket reports data loss or a security problem, list it even if it is the
only one, because a low count does not make it less urgent. Such a ticket
counts as one of the 5 and goes first.
Do not put customer names or contact details in the report, also not in
quotes, because the report may be passed on.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

The data loss rule is an exception to the ordering in "Done when" point 1.

**One thing to watch in a script:** nobody is there to answer, so a question from the model (the "ask me first" line) would arrive in place of the report. Check for that before the script forwards the output.

**What I need from you**

1. Who reads the report, and what do they do with it?
   *Proposed: "The support lead and the product team read it on Friday to decide which problems to fix next week."*
2. Which product is it, and what makes the tickets hard to rank?
   *Proposed: none for the product. For the difficulty: "Some problems appear in several tickets with different wording."*
3. Can you paste an earlier report you liked, and one typical ticket so I can check that the format fits?

Since you'll reuse it, try it on the tickets from a few past weeks before you rely on it, and compare the results with what you know happened in those weeks.
