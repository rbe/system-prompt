Your prompt is in good shape. It needs one fix before you send it, and one fact from you.

## Check (part B of the template)

| # | Question | Answer | What in your draft decides it |
|---|----------|--------|-------------------------------|
| 1 | Does the prompt say what the result is for and who uses it? | **Yes** | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Does the prompt name a check that says when the task is done? | **No** | The draft has no "Done when" field. |
| 3 | Did you paste the real material, and not only describe it? | **Yes** | The 4 log lines under "Material". |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "Convert all times to CET, because the supervisors work in CET." has a reason. "Do not mention machine M4." has none, and the situation does not explain it. |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | **Yes** | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | Does the prompt contain at most 3 parts? If not, did you ask for a plan first? | **Yes** | It is one task: "Write a summary in English with at most 5 bullet points". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **Yes** | "ask me first" and "say "I don't know". Do not guess." |
| 8 | Does the prompt ask for a report that you can check? | **Yes** | "tell me which times you converted and how." |

## Fixes

**Question 2: add a "Done when" check.** This is the more important gap. Without a check, neither you nor the model can test the summary. My proposal:

```
## Done when
1. The summary has at most 5 bullet points, one per problem, in English.
2. Each problem in the material appears in exactly one bullet.
3. All times are in CET. The M3 alarm (23:02 UTC on 19 December) appears as 00:02 CET on 20 December.
4. The bullets are in order of urgency: missing: what makes one problem more urgent than another.
5. Machine M4 is not mentioned.
```

Criterion 3 gives the model a fixed point to test against. In December CET is UTC+1, so 23:02 UTC is 00:02 CET on the next day. That date change is easy to miss.

Criterion 4 needs a fact that only you know. The draft says "most urgent first" but does not say what makes a problem urgent. The model will otherwise have to guess whether a level-2 vibration alarm on M3, low oil pressure on M2, or two temperature readings over the limit on M1 come first. Your good example ("Check cooling first") suggests M1, but it does not say why. Please tell me the rule, for example a ranking of problem types or a ranking of machines.

**Question 4: give the M4 rule its reason.** I don't know why M4 must not be mentioned, so I left it as a gap in the prompt below. M4 has no lines in the material, so the reason matters. If the point is "M4 is already out of service, so do not write that it has no problems", say that. If M4 is not relevant at all, you could drop the rule.

## Improved prompt

Fill in the two "missing:" spots before you send it.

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
1. The summary has at most 5 bullet points, one per problem, in English.
2. Each problem in the material appears in exactly one bullet.
3. All times are in CET. The M3 alarm (23:02 UTC on 19 December) appears as
   00:02 CET on 20 December.
4. The bullets are in order of urgency: missing: what makes one problem more
   urgent than another.
5. Machine M4 is not mentioned.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

If you send me the urgency rule and the reason for the M4 rule, I will put them in and check the prompt again.
