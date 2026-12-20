I checked your prompt against the 8 questions of the template. It is in good shape: it has a clear goal and the real log, and it allows questions. It has two gaps that matter. It has **no "Done when" check**, and it does not say **how to judge urgency**.

## Check

| # | Question | Answer | Deciding part of your draft |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **yes** | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does the prompt name a check that says when the task is done, and can the model run it? | **no** | The prompt has no "Done when" field. |
| 3 | Is the real material pasted, and not only described? If it is long, is it at the top? | **yes** | The 4 log lines are pasted. They are short, so Material can stay where it is. |
| 4 | Does each rule have a reason, and does the prompt say what needs your approval? | **no** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none. "most urgent first" doesn't say who decides what counts as urgent. |
| 5 | Is there at least one example of good output, if the format matters? | **yes** | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | Does the prompt have at most 3 parts? | **yes** | One part: the summary. |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **yes** | "If something is unclear … ask me first. If you do not know something, say "I don't know". Do not guess." |
| 8 | Does the prompt ask for a report that you can check? | **yes** | "At the end, tell me which times you converted and how." |

## Fixes for each "no"

**2. Done when (most important).** Add a check that the model can run on its own output. Everything it needs is already in the prompt:

```
## Done when
1. The summary has at most 5 bullet points, one per problem, most urgent first.
2. Every time is in CET. The M3 alarm (2026-12-19 23:02 UTC) appears as
   2026-12-20 00:02 CET.
3. Each bullet names the machine, the measured value or alarm, and the time or times.
4. Each bullet rests on a line of the log. Nothing else is added.
5. Machine M4 is not mentioned.
```

Criterion 2 is useful as a test because the M3 time crosses midnight, so the date changes too.

**4. Rules: reasons and decisions.** Two things are missing:

- **A reason for "Do not mention machine M4".** Only you know it. Without a reason, the model can't tell whether M4 is out of scope, still running, or a known problem. I left a placeholder: `missing: reason`.
- **Who decides urgency.** The log has three different problems: M1 went over its temperature limit twice, M3 has a level 2 vibration alarm, and M2 has low oil pressure. Nothing in the prompt says which comes first. You have two options:
  - (a) Give the ranking rule yourself, for example "A vibration alarm comes before a temperature problem, because …".
  - (b) Let the model decide and give its reason in the report.

  I wrote (b) into the improved prompt. Replace it with (a) if your plant has a fixed rule.

## Two small points (no "no", but worth a look)

- **The example.** The model copies one example closely, and yours is about real material (M1). The model will probably also add a recommendation like "Check cooling first." to each bullet. Such a recommendation comes from general knowledge, not from the log. I added a line that says which features of the example matter. If you don't want recommendations, say so in Rules.
- **Report.** Your report line can be checked. I added the template's line "what you only assume", because the urgency order is an assumption the supervisors should see.

## Improved prompt

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first.

## Material
<document source="machine log, 19-20 December 2026">
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)
</document>

## Done when
1. The summary has at most 5 bullet points, one per problem, most urgent first.
2. Every time is in CET. The M3 alarm (2026-12-19 23:02 UTC) appears as
   2026-12-20 00:02 CET.
3. Each bullet names the machine, the measured value or alarm, and the time or times.
4. Each bullet rests on a line of the log. Nothing else is added.
5. Machine M4 is not mentioned.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The features that matter: machine first, then the problem with values and
CET times, then one short next step.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.
You may decide the order of urgency alone. Give the reason for the order
in the report.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- which times you converted and how
- why you chose this order of urgency
- what you did not check, and what you only assume
```

Before you send it, fill in the reason for M4, and decide whether rule (a) or (b) fits. If you tell me which model will run the prompt, I'll check whether any model-specific notes from the template apply.
