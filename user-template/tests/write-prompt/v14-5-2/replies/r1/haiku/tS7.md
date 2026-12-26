I use the full template, because your draft already has its fields (Goal, Situation, Task, Material, Good example, Rules, Questions and uncertainty, Report).

**Check against the 8 questions**

1. **Yes.** Goal: "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **No.** The draft has no "Done when" field, so no check says when the summary is finished. Fix: add the field below.
3. **Yes.** The four log lines are pasted in Material, not described.
4. **No.** The rule "Do not mention machine M4." gives no reason, and no line says what needs your approval. Fix: add a reason to the rule and a line on approval.
5. **Yes.** Good example: "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." The template asks that examples sit in `<example>` tags, so I added them.
6. **Yes.** The task is one summary. Converting the times is a step inside it, not a separate part.
7. **Yes.** "If you do not know something, say "I don't know". Do not guess."
8. **Yes.** Report asks "which times you converted and how", which you can check. I kept the template's Report text and added that line.

**Gap found in the material:** Situation says the log comes from 4 machines, but Material has lines from only M1, M2 and M3.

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
missing: [log lines of M4, or confirmation that M4 had no problem]

## Done when
1. The summary has at most 5 bullet points.
2. Each of the 4 log lines above is covered by a bullet. The two M1
   temperature lines form one bullet.
3. Every time in the summary is in CET.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The features that matter: one bullet per problem, the machine first, the time in CET, and the limit.

## Rules
Convert all times to CET, because the supervisors work in CET.
Leave machine M4 out of the summary, because [missing: reason].
Nothing needs your approval before the summary is written. The summary ranks
problems and does not order maintenance, because the supervisors decide the order.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
- which times you converted and how
```

**Before you send, answer these**

1. missing: reason for leaving out M4. I have no proposed answer, so please give the reason.
2. missing: M4 log lines. Did M4 log no problem in this period, or are its lines missing from the paste? If the lines are missing, paste them.
3. Does anything need your approval before the summary goes out? Proposed answer: no. The summary only ranks problems. Accept it with "yes", or tell me what needs approval.
