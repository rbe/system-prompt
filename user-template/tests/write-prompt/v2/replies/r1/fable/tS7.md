Your prompt passes 6 of the 8 check questions. Two gaps need a fix before you send it: there is no "Done when" field, and the rule about M4 has no reason.

## The check

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Says what the result is for and who uses it? | Yes | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today." |
| 2 | Names a check for "done" that the model can run? | **No** | The field "Done when" is missing. "at most 5 bullet points, one per problem, most urgent first" describes the task, but nothing checks it. |
| 3 | Real material pasted? | Yes | The 4 log lines, from "2026-12-19 22:14 CET M1 temperature 81 C" on. The material is short, so it can stay where it is. |
| 4 | Each rule has a reason, and approval is covered? | **No** | "Convert all times to CET, because the supervisors work in CET" has a reason. "Do not mention machine M4." has none, and nothing says what needs your approval. |
| 5 | At least one example of good output? | Yes | "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first." |
| 6 | At most 3 parts? | Yes | One task: "Write a summary in English". |
| 7 | Allows the model to ask and to say "I don't know"? | Yes | "ask me first" and "say 'I don't know'. Do not guess." |
| 8 | Asks for a report that you can check? | Yes | "tell me which times you converted and how." |

## The fixes

**Question 2: add "Done when".** I propose 4 criteria that the model can check against the log in the prompt:

1. The summary has at most 5 bullet points, one per problem, most urgent first.
2. Every time is in CET. The M3 alarm at 23:02 UTC appears as 00:02 CET on 20 December.
3. Each value and each time matches a line of the log.
4. M4 does not appear.

Criterion 2 names the one conversion in your log, and the date changes with it, so it is a good test.

**Question 4: give the M4 rule its reason, and add a line on approval.** Only you know the reason, so I marked it as missing. For approval I propose "You need no approval for this task", because the model only writes a text. Change this if it is wrong.

## Three smaller points

These did not fail a question, but they can change the result.

- **Urgency:** The prompt asks for "most urgent first" and does not say what makes a problem urgent. Either give your ranking, or let the model decide and ask for its reason in the report. I marked this as missing.
- **Example:** You give one example, and it is the real M1 case. A model copies a single example closely. I added a line that says which features matter. Check that these are the right ones.
- **M4:** The situation says that the log comes from 4 machines, but the material has no line from M4. If lines are missing, add them. If M4 never appears in the log, you can delete the rule.

I also added one line to the report, so that you see what the model only assumed.

## The improved prompt

Replace the 2 lines that start with "missing:" before you send it.

```
## Goal
Our 3 shift supervisors read this summary at 06:00 and decide which machine
gets maintained first today.

## Situation
The log comes from 4 machines. Machine M3 writes its times in UTC, the others in CET.

## Task
Write a summary in English with at most 5 bullet points, one per problem,
most urgent first.
missing: what makes a problem more urgent than another

## Material
2026-12-19 22:14 CET M1 temperature 81 C (limit 80 C)
2026-12-19 23:02 UTC M3 vibration alarm level 2
2026-12-20 01:40 CET M2 oil pressure low
2026-12-20 03:55 CET M1 temperature 84 C (limit 80 C)

## Done when
1. The summary has at most 5 bullet points, one per problem, most urgent first.
2. Every time is in CET. The M3 alarm at 23:02 UTC appears as 00:02 CET
   on 20 December.
3. Each value and each time matches a line of the log.
4. M4 does not appear.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The features that matter: the machine name first, then the values with their
times, then one action for the supervisors.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: reason.
You need no approval for this task.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- which times you converted and how
- how you checked the 4 criteria, and the result
- what you only assume, for example the order of urgency
```
