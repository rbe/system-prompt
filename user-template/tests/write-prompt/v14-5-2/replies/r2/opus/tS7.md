Your prompt is not quite ready: the "Done when" field is missing, and the M4 rule has no reason. I checked it against the full template, because your draft already uses its fields.

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Purpose and user? | Yes | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today" |
| 2 | A check for "done"? | **No** | There is no "Done when" field. |
| 3 | Real material? | Yes | The four log lines, such as "2026-12-19 23:02 UTC M3 vibration alarm level 2" |
| 4 | A reason for each rule, and what needs approval? | **No** | "Do not mention machine M4." has no reason, and nothing is said about approval. The CET rule has its reason. |
| 5 | Example of good output? | Yes | "- M1: temperature above limit twice (...)" |
| 6 | At most 3 parts? | Yes | One part: "Write a summary in English with at most 5 bullet points" |
| 7 | May the model ask and say "I don't know"? | Yes | "ask me first", "say "I don't know"" |
| 8 | A report you can check? | Yes | "tell me which times you converted and how" |

**Fixes**

- **Question 2:** I added a "Done when" field with four criteria. It includes the correct M3 time: 23:02 UTC on 19 December is 00:02 CET on 20 December, so the date changes too.
- **Question 4:** I added a line on approval and marked the missing M4 reason.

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
1. Each of the 4 log lines is covered by a bullet point.
2. All times are in CET. The M3 alarm is at 00:02 CET on 20 December.
3. There are at most 5 bullet points, one per problem, most urgent first.
4. The summary does not mention M4.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: [reason].
You need no approval for the order of the bullet points. Decide it yourself.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

**Please answer before you send it**

1. Why should M4 not be mentioned?
   Proposed answer: "because the log has no entry for it".
2. What makes one problem more urgent than another? The log does not say, and this order drives the supervisors' decision.
   Proposed answer: let the model decide, as the prompt now says. If you have a fixed order, such as vibration alarms before temperature, put it in place of the last rule.
3. Should each bullet recommend a first step? Your example ends with "Check cooling first", so the model will probably add similar advice for M2 and M3, although the log names no causes.
   Proposed answer: no. Then delete "Check cooling first." from the example.
4. Which 06:00 is this for? It is now 11:00 on 20 December, and the log ends at 03:55 today.
   Proposed answer: if it is for tomorrow, 21 December, add the newer log lines and adjust criterion 1 to the new number of lines.
