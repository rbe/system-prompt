Your prompt is in good shape. It has a clear goal, real log lines, an example, and the uncertainty field. It has two gaps: it has no "Done when" check, and the rule about M4 has no reason. Here are the 8 check questions from the template.

## Check

1. **Does the prompt say what the result is for and who uses it?** Yes. "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Does the prompt name a check that says when the task is done?** No. The prompt has no "Done when" field. The template says this and question 1 matter most.
3. **Did you paste the real material, and not only describe it?** Yes. The 4 log lines are pasted.
4. **Does each rule have a reason, or does the situation explain it?** No.
   - "Convert all times to CET, because the supervisors work in CET." This one has a reason.
   - "Do not mention machine M4." This one has no reason, and the situation does not explain it.
5. **Does the prompt contain at least one example of good output, if the format matters?** Yes. "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **Does the prompt contain at most 3 parts?** Yes. It has one task: one summary.
7. **Does the prompt allow the model to ask and to say "I don't know"?** Yes. "If something is unclear and a wrong guess would waste the work, ask me first. If you do not know something, say "I don't know". Do not guess."
8. **Does the prompt ask for a report that you can check?** Yes. "At the end, tell me which times you converted and how." You can check each conversion against the log.

## Fixes

**Question 2 (Done when).** Add a "Done when" field. Here is my proposal. Criterion 3 is a check you can test directly. M3 logs in UTC, and CET is UTC+1 in December, so 2026-12-19 23:02 UTC becomes 2026-12-20 00:02 CET. Note that the date changes too.

```
## Done when
1. The summary is in English and has at most 5 bullet points, one per problem.
2. Each bullet names the machine, the problem, and each time in CET.
3. The M3 vibration alarm shows 2026-12-20 00:02 CET (23:02 UTC + 1 hour).
4. Each of the 4 log lines appears in exactly one bullet.
5. The bullets are ordered most urgent first.
6. Machine M4 is not mentioned.
```

**Question 4 (rule without a reason).** Only you know why M4 should not be mentioned, so I left a placeholder: "because missing: reason". The reason helps the model with edge cases, for example if an M4 line turns up in a later log.

## Two questions only you can answer

1. **Why leave out M4?** Your situation says the log comes from 4 machines, but the material has no M4 line. Are the 4 lines the complete log? Or did you remove the M4 lines already? If the log has no M4 lines at all, you may not need the rule.
2. **What makes a problem more urgent?** The task says "most urgent first", but the prompt does not say how to rank. For example, is a level 2 vibration alarm on M3 more urgent than M1 being 4 C over its limit, which it has now been twice? If you have an order, add it as a rule with its reason. If not, the uncertainty field lets the model ask you. But at 06:00 a question may come too late. My proposal leaves this open as "missing: how to rank urgency".

## Improved prompt

The fields are in the template's order. The changes are the new "Done when" field and the placeholders in "Rules". Replace both "missing:" entries before you send it.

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
1. The summary is in English and has at most 5 bullet points, one per problem.
2. Each bullet names the machine, the problem, and each time in CET.
3. The M3 vibration alarm shows 2026-12-20 00:02 CET (23:02 UTC + 1 hour).
4. Each of the 4 log lines appears in exactly one bullet.
5. The bullets are ordered most urgent first.
6. Machine M4 is not mentioned.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.
Rank urgency like this: missing: how to rank urgency.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

If you fill in both placeholders, all 8 questions are answered with yes.
