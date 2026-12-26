I use the full template (9 fields), because the script sends this prompt every Friday, so it is a prompt that you use again and again.

I checked your draft against the 8 checks of the template:

1. **Goal (who uses the result, and what they decide): no.** The draft says only "tell us the most important problems of the week". It names no reader and no decision.
2. **Done when (a check you can run): no.** The draft names no check.
3. **Material (the real input): no.** The draft has no tickets. Your script must insert them. Put them at the top of the prompt, because the list is long.
4. **Rules with reasons, and what needs your approval: no.** The draft states no rules.
5. **Example of good output: no.** A weekly report is a format that matters, and the draft gives no example.
6. **At most 3 parts: yes.** The task has one part.
7. **Model may ask or say "I don't know": no.**
8. **Report you can check: no.**

The improved prompt follows. The fields are in the template's order, with the material at the top. The rules marked "proposed" are my suggestions. Confirm or delete them.

```
## Material
<document source="support-tickets-week.csv">
[The script inserts all of this week's support tickets here.
missing: the export format and the fields of each ticket, such as ticket ID, date, product area, and text.]
</document>

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Goal
[missing: who reads the report, for example the support lead or the product team.]
The reader uses the report every Friday to decide which problems the product team
fixes first in the coming week.

## Situation
[missing: what was tried or ruled out before, for example whether last week's report was useful, and which problems are already being fixed.]

## Task
Read the support tickets in the material. Write the most important problems of the
week as a numbered list, ordered by how many tickets each problem affects, most first.
Name at most 5 problems. Write in [missing: language, for example English]. Maximum 400 words.

## Done when
1. Every problem names the ticket IDs it rests on, and the number of tickets.
2. Every problem has at least one quote from a ticket.
3. The list has at most 5 problems and at most 400 words.
4. Every ticket is in one problem, or in a line "not grouped:" with its ID.

## Good example
<example>
[missing: 2 or 3 past weekly reports that the reader accepted, pasted here.]
</example>
Not like this: [missing: a report that the reader rejected, if you have one.]

## Rules
- Do not name customers or give personal data, such as names or email addresses, in the report.
  Reason (proposed): the report goes to the product team. Confirm or delete.
- Do not propose product fixes. Reason (proposed): the product team decides the fixes. Confirm or delete.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

Before the script runs, I need these facts from you. The proposed answer is under each question, so you can reply "yes" to accept it.

1. **Who reads the report, and what do they decide?** Proposed: the support lead decides which problems the product team fixes first next week.
2. **Which language, and how long?** Proposed: English, at most 400 words, at most 5 problems.
3. **Which personal data must stay out?** Proposed: no customer names and no email addresses.
4. **Can you paste 2 or 3 past reports that the reader accepted?** They serve as the good examples.
5. **What does the script do when the model asks a question?** The script runs unattended, so a question in "Questions and uncertainty" gets no answer. Proposed: the script writes the question to a file and the report is not sent. Tell me if you want another rule.
6. **Which model runs the script?** You did not name it. If it is Haiku 5.5 and the agent runs long, I will add the line the template gives for that case.

I did not invent any tickets, figures, names, or links. Every gap is marked "missing:".
