I'm using the full template (9 fields), because your draft already has its fields.

Your draft is close, but fix two things before you send it: there is no "Done when" check, and one rule has no reason.

| # | Question | Answer | What decides it |
|---|---|---|---|
| 1 | Purpose and reader? | Yes | "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first" |
| 2 | A check for "done"? | **No** | There is no "Done when" field. |
| 3 | Real material? | Yes | The four log lines are pasted. They are short, so their position is fine. |
| 4 | Reasons for rules, and approvals? | **No** | "Do not mention machine M4" has no reason. "Convert all times to CET" has one. A summary like this needs no approval step. |
| 5 | An example? | Yes | "M1: temperature above limit twice …" |
| 6 | At most 3 parts? | Yes | One task: "Write a summary" |
| 7 | May ask and say "I don't know"? | Yes | "ask me first", "say 'I don't know'" |
| 8 | A report you can check? | Yes | "which times you converted and how" |

Two more points affect the result:
- **Urgency:** "most urgent first" doesn't say what makes one problem more urgent than another, so the model has to guess the order your supervisors will act on.
- **Example:** it puts M1 first and says "Check cooling first". The model may copy that ranking, even if M2's oil pressure or M3's vibration matters more. I added a line saying the example only shows the format.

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
1. There are at most 5 bullet points, one per problem, and each problem in
   the log appears.
2. All times are in CET.
3. Every time and value matches the log after conversion.
4. The order follows the urgency rule below.
5. M4 is not mentioned.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The example shows the format and level of detail only. It does not set the order.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because [missing: reason].
Rank urgency like this: [missing: your rule for which problem comes first].

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me which times you converted and how.
```

Fill in these two before sending:
1. **Why should M4 be left out?** For example, is it shut down, or handled by another team?
2. **How should problems be ranked?** For example, which of low oil pressure, a level 2 vibration alarm and over-temperature comes first?

To check the reply you get back: M3's 23:02 UTC should appear as **00:02 CET on 20 December**.
