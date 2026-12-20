Your prompt is in good shape. It has a clear goal, the real log and a format. Three things are missing: a "Done when" check, a reason for the M4 rule, and a way to decide what counts as most urgent.

## Check (part B of the template)

| # | Question | Answer | What in your draft decides it |
|---|---|---|---|
| 1 | Does it say what the result is for and who uses it? | **yes** | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does it name a check for when the task is done, one the model can run? | **no** | There is no "Done when" field. |
| 3 | Is the real material pasted? Is it at the top if it is long? | **yes** | The 4 log lines are pasted. They are short, so Material can stay where it is. |
| 4 | Does each rule have a reason? Does it say what needs your approval? | **no** | "Convert all times to CET, because the supervisors work in CET" has a reason. "Do not mention machine M4." has none, and the prompt doesn't say what the model may decide alone. |
| 5 | Is there at least one example of good output? | **yes** | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | At most 3 parts? | **yes** | One part: the summary. |
| 7 | May the model ask and say "I don't know"? | **yes** | "If something is unclear … ask me first. If you do not know something, say "I don't know"." |
| 8 | Does it ask for a report you can check? | **yes** | "tell me which times you converted and how." |

## Fixes

**Question 2 (Done when).** Add a check the model can run on its own output. For example:

1. Each of the 4 log lines is covered by a bullet. One problem gets one bullet, so M1's two temperature lines share a bullet.
2. Every time is in CET. M3's "2026-12-19 23:02 UTC" becomes **2026-12-20 00:02 CET**. The date changes, so the bullet must show it.
3. There are at most 5 bullets, ordered by the urgency rule (see the next point).
4. M4 is not mentioned.

**Related gap: "most urgent first" has no rule.** The model has to choose between a temperature twice over its limit and rising (M1), a vibration alarm at level 2 (M3) and low oil pressure (M2). Your prompt doesn't say how to rank these, so the model will guess. That guess decides which machine gets maintained first, which is the whole point of the summary. Two facts only you know:
- missing: how to rank urgency (for example, by safety risk, by risk of machine damage, or by how far a value is over its limit)
- missing: what "vibration alarm level 2" means: how many levels there are, and from which level action is needed

**Question 4 (rules).** Give the M4 rule its reason. Also check: your Situation says the log comes from 4 machines, but the material has no M4 lines. If M4 had entries, they are missing from the pasted log. If M4 had none, the rule may not be needed. Also say what the model may decide alone, for example the wording and the recommended first check in each bullet.

**Question 5 (optional improvement).** You have one example, and the model will copy it closely. Put it in `<example>` tags and name the features that matter. Note that the example already uses the real M1 data, so the model will probably take that bullet almost word for word. That's fine if it is what you want.

## Improved prompt

The `missing:` lines are yours to fill in. I didn't invent any answers for them.

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.
Ranking by urgency is the hard part, because the problems are of different kinds
(temperature, vibration, oil pressure).

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first. End each bullet with the recommended first check.

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

missing: what "vibration alarm level 2" means (number of levels, and from which level action is needed)

## Done when
1. Each of the 4 log lines is covered by a bullet. One problem gets one bullet,
   so repeated lines for the same problem share a bullet.
2. Every time is in CET, with the date where the conversion changes the date.
3. There are at most 5 bullets, ordered by the urgency rule under Rules.
4. Machine M4 is not mentioned.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The features that matter: machine first, then what happened with value and limit,
then the times in CET, then one recommended check.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.
Rank urgency this way: missing: urgency rule.
You may decide the wording and the recommended check in each bullet alone.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- which times you converted and how
- what the urgency order rests on
- what you did not check, and what you only assume
```

## Check of the improved prompt

After you fill in the three `missing:` lines, all 8 questions are answered "yes". Until then, question 4 stays "no", because the M4 rule has no reason and the urgency rule is empty.

If you tell me which model will run the prompt, I'll check it against the template's notes on model differences.
