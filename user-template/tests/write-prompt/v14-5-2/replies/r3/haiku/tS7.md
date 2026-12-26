Your prompt is not ready yet. Two of the 8 checks fail. I use the full template, because your draft already has most of its fields (Goal, Situation, Task, Material, Good example, Rules, Questions and uncertainty, Report). Only "Done when" is missing.

**Check against the 8 questions**

1. Goal names the user and the decision: **yes.** "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. A check that says when the task is done: **no.** The draft has no "Done when" field. Fix below.
3. Real material pasted, not described: **yes.** The four log lines are pasted.
4. Each rule has a reason, and approval is stated: **no.** "Do not mention machine M4." has no reason. The draft also says nothing about which steps need your approval.
5. Example of good output, if the format matters: **yes.** "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. At most 3 parts: **yes.** It is one summary.
7. The model may ask and may say "I don't know": **yes.** "If you do not know something, say "I don't know". Do not guess."
8. A report you can check: **yes.** "At the end, tell me which times you converted and how."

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
1. The summary has at most 5 bullet points.
2. The summary has one bullet for each of the 3 machine problems in the material:
   M1 temperature (two readings, one bullet), M3 vibration alarm, M2 oil pressure low.
3. Every time in the summary is in CET. The M3 reading is converted from UTC,
   so 23:02 UTC becomes 00:02 CET on 20 December 2026.
4. The bullets are in order of urgency, most urgent first.
   missing: how urgency is measured, for example which alarm or limit counts most.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: why M4 is left out.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

**What you still need to fill in**

- **Urgency:** missing: how the bullets are ranked. The draft does not say what "most urgent" means.
- **M4 rule:** missing: the reason for leaving out machine M4.
- **Approval:** does any step need your approval before the model goes on? Proposed answer: none.
- **M1 readings:** the two temperature readings count as one problem, so they make one bullet. Proposed answer: yes. Tell me if they are two problems.

**Note on the example**

The example is now in `<example>` tags, so it stays apart from the material. It has only one bullet, so the model may copy its advice "Check cooling first." into other bullets. If you want that advice for every problem, say so in Rules. If not, add "Give no advice in the bullets."

Once you fill in the gaps, the prompt should pass all 8 checks.
