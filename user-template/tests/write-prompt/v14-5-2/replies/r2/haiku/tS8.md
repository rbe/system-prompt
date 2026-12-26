I use the full template, because a script sends this prompt every Friday, so you reuse it.

**Check of your draft**

| # | Question | Answer | Draft text that decides it, and the fix |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | No | "tell us" does not say who "us" is or what they decide. Fix: Goal. |
| 2 | Does it name a check that says when the task is done, and can the model run it? | No | Nothing in the draft says when the task is done. Fix: Done when. |
| 3 | Is the real material pasted, and does it stand at the top if it is long? | No | "that week's support tickets" describes the input and does not contain it. Fix: Material at the top, in document tags, filled by the script. |
| 4 | Does each rule have a reason, and does the prompt say what needs your approval? | No | The draft has no rules and no approval step. Fix: Rules. |
| 5 | Does it contain at least one example of good output, if the format matters? | No | The team reads the list each week, so the format matters. Fix: Good example. |
| 6 | Does it contain at most 3 parts? | Yes | "Read the support tickets and tell us the most important problems": one task. |
| 7 | Does it allow the model to ask and to say "I don't know"? | No | Nothing allows it. Fix: Questions and uncertainty. |
| 8 | Does it ask for a report that you can check? | No | Nothing asks for a report. Fix: Report. |

**Improved prompt**

```
## Material
<document source="support-tickets-week.csv">
[The script inserts this week's support tickets here, unchanged.]
</document>
missing: the file name and the export format of the tickets.

Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].
For a long document, first quote word for word the passages that matter,
then answer only from these quotes.

## Goal
The support lead reads this list on Friday and decides which problem the team fixes first in the next week.

## Situation
Support tickets come in every week. A script sends them with this prompt every Friday, so each list covers one week.
missing: where the tickets come from, and what "important" means for you.

## Task
Name the 3 most important problems in this week's tickets, most important first. For each problem, give a title, the number of tickets that name it, and two ticket IDs from the material. Write in English. Use at most 300 words in total.

## Done when
1. The list has at most 3 problems, ordered by importance.
2. Each problem has a title, a ticket count, and two ticket IDs that appear in the material.
3. The reply has at most 300 words.

## Good example
<example>
missing: a past weekly report that the team found useful.
</example>

## Rules
Do not name a cause that the tickets do not state. Reason: the team acts on this list without reading the tickets again.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

A script has no one who answers a question, so a question from the model would only land in the report. The line "say I don't know" is the part that matters for a script. Your script can check the three "Done when" points itself, because the ticket IDs can be looked up in the export.

**Facts only you know.** Each has my proposed answer. Reply "yes" to accept it, or correct it.

1. **Goal:** Proposed: the support lead decides which problem the team fixes first in the next week. Who reads the list, and what do they decide?
2. **Situation:** missing: where the tickets come from and their format. What does "important" mean for you? Proposed: the problem that affects the most customers or blocks them.
3. **Task:** Proposed: 3 problems, in English, at most 300 words. Confirm the language and the length.
4. **Material:** missing: the file name and the export format. The script inserts the tickets at the placeholder.
5. **Good example:** missing: one past weekly report that the team found useful. Paste it, or delete the Good example field.
6. **Rules:** The one rule above is proposed. Approval: missing: may the model only list problems, or may it also propose actions? Proposed: it only lists problems.
7. **Model:** missing: the model that the script calls. If you name it, I apply the template's notes for that model.
