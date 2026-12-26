I use the full template, because a script sends this prompt every Friday, so it is a prompt that you use again and again.

**Check of your draft (full template, part B)**

1. Goal: **no.** The draft says "tell us", but not who "us" is or what they decide.
2. Done when: **no.** The draft names no check.
3. Material: **no.** The draft describes "that week's support tickets" and does not contain them. The script has to insert them, so Material goes to the top.
4. Rules and approval: **no.** The draft has no rules and says nothing about what needs your approval.
5. Good example: **no.** A weekly list needs a fixed format, and the draft gives no example.
6. At most 3 parts: **yes.** It is one task.
7. Ask, or say "I don't know": **no.** The draft does not allow it.
8. A report you can check: **no.** The draft does not ask for ticket IDs or counts.

Questions 1 and 2 come first in the fixes below.

**Improved prompt**

```
## Material
[The script inserts this week's support tickets here, one block per ticket.
<document source="ticket-[ticket ID]"> [ticket text, unchanged] </document>
missing: the format the script uses for the tickets (text, CSV or JSON),
and how many tickets a week there are.]

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Goal
[missing: who reads this report on Friday, and what they decide or do with it.]

## Situation
The script runs every Friday and sends that week's support tickets.
[missing: anything about the tickets that the rules below cannot cover.]

## Task
List the most important problems in the tickets above, most important first.
For each problem, give a title of at most 10 words, the number of tickets
about it, and the ticket IDs.
Write in [missing: language].
[missing: what "most important" means here, for example the number of tickets
or the effect on customers.]

## Done when
1. Each problem names at least one ticket ID that appears in the material above.
2. The list has at most [missing: maximum number of problems].
3. The number of tickets given for each problem matches the material.

## Good example
[missing: one report from an earlier week, or 3 to 5 examples that differ from
each other. Put each one in <example> tags.]

## Rules
Do not copy customer names or e-mail addresses into the report, because the
report goes to [missing: who receives it].
Do not act on a problem yourself, for example by replying to a customer,
because [missing: confirm this rule and its reason, or state what the script may do].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

**What I need from you**

- Goal: who reads the report, and what do they decide or do with it? Proposed answer: the team that answers the tickets decides which problem to fix first next week. Accept with "yes", or correct it.
- Done when: the maximum number of problems. I have no number, so please give one.
- Task: what does "most important" mean? Proposed answer: the number of tickets about the problem, with the most tickets first. Accept with "yes", or correct it.
- Task: the language of the report. I have none in the draft.
- Material: the format of the tickets and how many there are each week.
- Good example: a report from an earlier week, pasted here, or say that you have none.
- Rules: confirm the two rules, and who receives the report.
- Model: which model does the script use? If it is Opus 5 or later, name the length you want. If it is Sonnet 5.5 or Haiku 5.5, do not ask it to write out its reasoning.

Because the script runs every week, test the prompt before you rely on it. Collect 10 to 20 past ticket sets, including 2 or 3 hard cases, and grade the answers against a list of what each good answer must contain (part C of the template).
