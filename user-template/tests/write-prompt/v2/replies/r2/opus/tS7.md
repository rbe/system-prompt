Your prompt has a clear goal and the real log. Three things are missing, though. There is no "Done when" check. The prompt doesn't say what makes one problem more urgent than another. And the M4 rule has no reason. Here is the check against the 8 questions of the template:

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | Yes | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does the prompt name a check that says when the task is done, and can the model run it? | **No** | There is no "Done when" field. |
| 3 | Did you paste the real material, and not only describe it? If it is long, does it stand at the top? | Yes | The 4 log lines are pasted. They are short, so they can stay where they are. |
| 4 | Does each rule have a reason, and does the prompt say what needs your approval? | **No** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none. Nothing says where the model may decide alone. |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | Yes | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | Does the prompt contain at most 3 parts? If not, did you ask for a plan first? | Yes | It is one task: the summary. |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | Yes | "ask me first" and "say "I don't know". Do not guess." |
| 8 | Does the prompt ask for a report that you can check? | Yes | "tell me which times you converted and how" |

## Fixes for each "no"

**2. Done when (most important).** Add a check that the model can run against the log:

```
## Done when
1. Each of the 4 log lines is covered by exactly one bullet point.
2. All times are in CET. The M3 entry reads 2026-12-20 00:02 CET.
3. There are at most 5 bullet points, in English, ordered by the urgency rule in Situation.
4. Machine M4 is not mentioned.
```

Criterion 2 catches the easiest mistake. 23:02 UTC on 19 December is 00:02 CET on **20** December, because CET is UTC+1 in winter. So the date changes as well as the hour.

"Most urgent first" can't be checked yet. The log doesn't say whether a level-2 vibration alarm on M3 is worse than low oil pressure on M2 or a temperature 4 C over the limit on M1. Without a rule, the model guesses, and the order of the bullets is exactly what your supervisors decide on. I can't fill this in for you, so the improved prompt has a placeholder in Situation.

**4. Rules.** Give the M4 rule its reason. For example, "because M4 is out of service this week", but only if that is true. Also say what the model may decide alone. For example, it may word the actions itself, but the order of the bullets must follow your urgency rule.

## Two smaller points (the answers are already "yes")

- **Example (question 5):** The model copies a single example closely. The template suggests 3 to 5 examples, or naming which features of the example matter. Naming the features is the quick option. I've added it below. Please check that it matches what you mean.
- **Report (question 8):** Your report line works. The template's standard report also asks for "what you did not check, and what you only assume". This would show you any guess about urgency, so I've added it.

## Improved prompt

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.
Urgency order: missing: which problem is more urgent than which (for example
vibration alarm level 2, oil pressure low, temperature above limit), and how
a repeated problem counts.

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first.

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. Each of the 4 log lines is covered by exactly one bullet point.
2. All times are in CET. The M3 entry reads 2026-12-20 00:02 CET.
3. There are at most 5 bullet points, in English, ordered by the urgency
   order in Situation.
4. Machine M4 is not mentioned.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The features that matter: machine first, then the problem, every time in CET,
repeated entries for the same problem in one bullet, and one short action at the end.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.
You may word the actions yourself. Order the bullets only by the urgency
order in Situation, because the supervisors plan maintenance from that order.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- which times you converted and how
- what you did not check, and what you only assume
```

Before you send the prompt, fill in the two "missing:" placeholders: the urgency order and the reason for M4. Everything else is ready.
