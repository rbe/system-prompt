I'm using the full template (9 fields), because your draft already has its fields.

Your draft is nearly ready. The main gap is that it has no "Done when" check.

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | What is the result for, and who uses it? | Yes | "Our 3 shift supervisors … decide which machine gets maintained first today." |
| 2 | Is there a check for "done"? | **No** | There is no "Done when" field. |
| 3 | Is the real material pasted? | Yes | The four log lines. They are short, so their position is fine. |
| 4 | Does each rule have a reason, and is it clear what needs approval? | **No** | "Do not mention machine M4." has no reason. Nothing needs approval, since the task is only a summary. |
| 5 | Is there an example of good output? | Yes | "M1: temperature above limit twice …" |
| 6 | At most 3 parts? | Yes | One task: the summary. |
| 7 | May the model ask and say "I don't know"? | Yes | "ask me first", "say 'I don't know'" |
| 8 | Is there a report you can check? | Yes | "tell me which times you converted and how" |

**Fixes**
- **Question 2:** add the "Done when" field shown below.
- **Question 4:** add the reason for the M4 rule. Only you know it.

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
1. There are at most 5 bullet points, in English.
2. M1, M2 and M3 each have one bullet, and both M1 readings are in the M1 bullet.
3. All times are in CET, and every time and value matches the log.
4. M4 is not mentioned.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: [reason].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

**Please fill in:** why should M4 be left out? If it's only because M4 has no entries in this log, you could write "because it has no entries in this log".

**Also worth a look before you send**
- **Urgency:** the prompt doesn't say what makes one problem more urgent than another. If you have a rule for ranking oil pressure, vibration and temperature, add it under Rules with its reason.
- **Example:** it uses your real M1 data and ends with "Check cooling first", so the model may simply put M1 at the top. If only the format should be copied, add below it: "Copy the format of this example, not its ranking."
- **Timing:** it's 11:00 now, so if this is for tomorrow's 06:00 reading, paste in the newer log entries first.
