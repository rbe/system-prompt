I'm using the full template, because your draft already has its fields.

| # | Question | Answer | What decides it |
|---|----------|--------|-----------------|
| 1 | Says what the result is for and who uses it? | Yes | "Our 3 shift supervisors … decide which machine gets maintained first today." |
| 2 | Names a check for when the task is done? | **No** | There is no "Done when" field. |
| 3 | Real material pasted? | Yes | The four log lines, such as "2026-12-19 23:02 UTC M3 vibration alarm level 2". |
| 4 | Each rule has a reason, and approval is stated? | **No** | "Do not mention machine M4." has no reason, and nothing says whether any step needs your approval. |
| 5 | Example of good output? | Yes | "M1: temperature above limit twice …" |
| 6 | At most 3 parts? | Yes | One task: "Write a summary …" |
| 7 | Allows asking and "I don't know"? | Yes | "ask me first", "say 'I don't know'" |
| 8 | Asks for a report you can check? | Yes | "tell me which times you converted and how" |

**Fixes**
- **Question 2:** add a "Done when" field with checks you can make against the log.
- **Question 4:** give the reason for the M4 rule, and state that no step needs your approval.

**Improved prompt**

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
1. There are at most 5 bullet points, one per problem, most urgent first.
2. Every log entry is covered by one of the bullet points.
3. All times are in CET. The M3 alarm shows as 00:02 CET on 2026-12-20.
4. M4 is not mentioned.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: [your reason].
No step needs my approval. Write the summary directly.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

**Before you send it**
- Fill in the reason for the M4 rule.
- Consider saying how to rank urgency. The prompt asks for "most urgent first" but gives no basis for comparing a vibration alarm, low oil pressure and high temperature. Your example also says "Check cooling first", so the model may put M1 at the top just by copying it. If you have a rule, add it under Rules, for example "Rank by missing: [your order of urgency], because missing: [reason]."
