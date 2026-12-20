I checked your prompt against the 8 questions in part B of the template. It is in good shape. It has two gaps: there is no "Done when" check, and one rule gives no reason.

## Check against part B

| # | Question | Answer | Part of your draft that decides it |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **yes** | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does the prompt name a check that says when the task is done? | **no** | The prompt has no "Done when" field. |
| 3 | Did you paste the real material, and not only describe it? | **yes** | The 4 log lines under "Material", starting with "2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)" |
| 4 | Does each rule have a reason, or does the situation explain it? | **no** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none, and the situation does not explain it. |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | **yes** | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | Does the prompt contain at most 3 parts? If not, did you ask for a plan first? | **yes** | The prompt asks for one summary: "Write a summary in English with at most 5 bullet points". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **yes** | "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess." |
| 8 | Does the prompt ask for a report that you can check? | **yes** | "At the end, tell me which times you converted and how." You can check this, but it covers only the times. See the note under the fixes. |

## Fixes for each "no"

**Question 2: no check.** I propose this field. Change anything that does not match what you need:

```
## Done when
1. Each of the 4 log lines appears in exactly one bullet point.
2. There are at most 5 bullet points, each in the format of the good example.
3. All times are in CET. The M3 alarm shows as 00:02 CET on 20 December.
4. Machine M4 is not mentioned.
```

About criterion 3: in December, CET is UTC+1. So "2026-12-19 23:02 UTC" becomes 00:02 CET on 20 December, and the date changes too. Naming the expected result lets you check the conversion right away.

**Question 4: "Do not mention machine M4" has no reason.** Only you know the reason, so I have not made one up. Write it in after "because". For example, if M4 is out of service, then say so in the situation. Without a reason, the model cannot tell what to do in a related case. For example, it cannot tell whether to write "M4 sent no log lines".

**Note on question 8, not a "no":** your report asks only about the times. Your prompt does not say what makes a problem "most urgent", so the model has to choose the order itself. That order is exactly what the supervisors act on. I suggest that the report also asks for the reason behind the order, plus the template's two other report lines. Then you can see what the model only assumed. If you already have a rule for urgency, such as "a temperature above the limit comes before an alarm of level 2", put it under "Rules". That is better than asking for the reason afterwards.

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
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. Each of the 4 log lines appears in exactly one bullet point.
2. There are at most 5 bullet points, each in the format of the good example.
3. All times are in CET. The M3 alarm shows as 00:02 CET on 20 December.
4. Machine M4 is not mentioned.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because [missing: your reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- which times you converted and how
- why you put the problems in this order
- what you did not check, and what you only assume
```

Before you send it, replace "[missing: your reason]" with your reason for leaving out M4. If you have no reason to give, delete the placeholder and leave just the rule.
