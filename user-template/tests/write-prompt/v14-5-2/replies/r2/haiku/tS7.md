I checked your draft with the full template, because it already has its fields (Goal, Situation, Task, Material, Good example, Rules, Questions and uncertainty, Report).

## Check against the 8 questions

1. **Goal: yes.** "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Done when: no.** The draft has no "Done when" field, so no check says when the summary is finished.
3. **Material: yes.** The four log lines are pasted as they are. The prompt is short, so Material does not need to move to the top.
4. **Rules: no.** "Convert all times to CET, because the supervisors work in CET." has its reason. "Do not mention machine M4." has no reason. No line says which steps need your approval first.
5. **Good example: yes.** "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **At most 3 parts: yes.** The task is one summary.
7. **Questions and uncertainty: yes.** The field lets the model ask, and lets it say "I don't know".
8. **Report: yes.** "At the end, tell me which times you converted and how." You can check this.

## Fixes

- **Done when (question 2):** I propose three checks, which the model can run against the material. The third one needs a fact from you (see below).
- **Rules (question 4):** I add a placeholder for the reason behind the M4 rule, and one for the approval rule.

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
1. The summary has at most 5 bullet points, one for each problem in the material.
2. Every time in the summary is in CET, and each time matches a line of the material.
3. The bullets run from most to least urgent, and the first bullet is the most urgent problem.
   missing: how to rank urgency (for example by how far a value is above its limit, or by alarm level)

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: the reason for leaving out M4.
missing: which steps need my approval first (proposed answer: none; you decide the wording alone)

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

## Facts I need from you before you send

1. **Urgency:** how should the summary rank the problems? For example, by how far a value is above its limit, or by alarm level. Proposed answer: by how far a value is above its limit, with the alarm level second.
2. **M4:** why must the summary not mention M4? Proposed answer: none; I will remove the rule if it does not apply.
3. **Approval:** which steps need your approval first? Proposed answer: none; the model decides the wording alone.

Once you answer these, the prompt is ready to send. If you tell me the reason for M4 and the approval rule, I will put them in the Rules field.
