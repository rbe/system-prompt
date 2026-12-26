Your prompt is not quite ready to send: it has no "Done when" check, the M4 rule has no reason, and "most urgent" is not defined. I checked it against the full template, because your draft already uses its fields.

## Check

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Goal and user named? | Yes | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Check that says when it is done? | **No** | The field "Done when" is missing. |
| 3 | Real material pasted? | Yes | The 4 log lines, from "2026-12-19 22:14 CET M1" on. |
| 4 | Reason for each rule, and approval named? | **No** | "Do not mention machine M4." has no reason, and nothing says what needs your approval. |
| 5 | Example of good output? | Yes | "- M1: temperature above limit twice …" |
| 6 | At most 3 parts? | Yes | One part: "Write a summary in English" |
| 7 | May the model ask and say "I don't know"? | Yes | "ask me first" and "say "I don't know"" |
| 8 | Report you can check? | Yes | "tell me which times you converted and how" |

## Fixes

- **Done when (question 2):** I added 5 criteria. One is the converted M3 time: 23:02 UTC on 19 December is 00:02 CET on 20 December, so the date changes too.
- **Rules (question 4):** I added a line on approval and marked the missing reason for M4.
- **Urgency:** "most urgent first" decides which machine the supervisors pick, but the prompt does not say how to rank the problems. I marked this gap under Rules.
- **Example:** "Check cooling first" is not in the log. The model will probably copy that pattern and suggest a first step for M2 and M3 too, so I added a line that labels these steps as suggestions.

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
1. The summary has at most 5 bullet points, one per problem.
2. Each of the 4 log entries is covered by a bullet point.
3. All times are in CET. The M3 alarm appears as 00:02 CET on 20 December.
4. The bullet points follow the urgency order under Rules.
5. The summary does not mention M4.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
The features that matter: machine first, then the problem with values and times,
then one short first step. The first step is your suggestion, not a fact from the log.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: [reason].
Rank the problems by urgency in this order, because the supervisors choose
the first machine from it: missing: [urgency order].
You may decide the wording alone. No step needs my approval.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

## Questions for you

1. How should the problems be ranked?
   Proposed answer: "Alarms first, then low oil pressure, then temperature above the limit." This is my guess and gives M3, M2, M1. Someone who knows the machines should confirm it.
2. Why should M4 stay out?
   Proposed answer: "because the log has no entry for M4." If M4 has a known problem or sent no data, tell the supervisors, because they may otherwise assume that it is fine.

If you accept both, reply "yes" and I will fill in the two gaps.
