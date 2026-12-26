Your prompt is not quite ready to send: it has no "Done when" check, and one rule has no reason. I checked it with the full template, because your draft already uses its fields.

## Check

1. **Goal and user: yes.** "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Check for "done": no.** The field "Done when" is missing. Fix: the 4 criteria in the prompt below.
3. **Real material: yes.** You pasted the 4 log lines. They are short, so they can stay where they are.
4. **Reasons and approval: no.** "Convert all times to CET" has a reason, but "Do not mention machine M4" has none. Nothing says what needs your approval. Fix: add the reason, and say that nothing needs approval.
5. **Good example: yes.** "- M1: temperature above limit twice …" shows the format. Because it uses your real data, the model may also put M1 first. I added a line that prevents this.
6. **At most 3 parts: yes.** It is one task: "Write a summary in English with at most 5 bullet points".
7. **May ask and say "I don't know": yes.** "ask me first" and "say "I don't know"".
8. **Report you can check: yes.** "tell me which times you converted and how."

The task also says "most urgent first", but not what makes a problem urgent. The supervisors' decision depends on that order, so I added a line for it.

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
Order of urgency: missing: what counts as most urgent.

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. The summary has at most 5 bullet points, one per problem, and covers all 4 log lines.
2. Every time is in CET. The M3 alarm appears as 00:02 CET on 20 December.
3. The bullet points follow the order of urgency given under Task.
4. Every value and time matches the log.

## Good example
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
The features that matter: the format and the level of detail. The example does
not show which problem comes first.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: the reason.
Nothing needs my approval. You decide the wording.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

## Questions for you

1. What counts as most urgent?
   Proposed answer: "Alarms first, then values that are over the limit and rising, then other warnings." That would give M3, M1, M2. Please have someone who knows the machines confirm it.
2. Why should M4 not be mentioned?
   Proposed answer: "because it has no entry in this log". If M4 is left out for another reason, such as a missing log, the supervisors may need to know that.
3. Is the log still current? It is now 11:00 on 20 December, so 06:00 today has passed, and the last entry is from 03:55.
   Proposed answer: the summary is for 06:00 tomorrow, 21 December. In that case, paste the newer log lines too and adjust criterion 1.
