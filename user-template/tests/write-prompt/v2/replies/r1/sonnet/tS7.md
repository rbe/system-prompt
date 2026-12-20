I checked your prompt against the 8 questions of the template's part B. Your prompt is close. It has 2 "no" answers (questions 2 and 4), plus one gap in the material that you need to settle.

## Check

1. **Result and user named? Yes.** "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **Check that says when the task is done, and can the model run it? No.** The prompt has no "Done when" field. Questions 1 and 2 matter most, so this gap comes first.
3. **Real material pasted, not described? Yes.** The 4 log lines are in the prompt, and the material is short, so it can stay in its place.
4. **Each rule has a reason, and the prompt says what needs your approval? No.** "Convert all times to CET, because the supervisors work in CET" has a reason. "Do not mention machine M4" has none. The prompt also does not say what needs your approval or where the model may decide alone.
5. **At least one example of good output? Yes.** "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **At most 3 parts? Yes.** The task is one summary.
7. **Model may ask and say "I don't know"? Yes.** The field "Questions and uncertainty" is there as the template writes it.
8. **Report you can check? Yes.** "Tell me which times you converted and how." I kept this line and added the template's three report points.

## Fixes

- **Question 2:** I added a "Done when" field with criteria that you can test by reading the answer. The model can check each one itself.
- **Question 4:** The reason for the M4 rule is missing, and I cannot invent it. I wrote "missing: [reason]" for you to fill in. The template also asks you to say what needs approval. I added a line that the model may decide alone how to order problems of equal urgency, and that it must ask before it drops a problem.
- **Material gap (not a "no", but check it):** Your Situation says the log comes from 4 machines, but the pasted log has lines for M1, M2 and M3 only. That fits the M4 rule, but please check it.
  - If M4 lines were left out on purpose, the Situation and the rule can stay as they are.
  - If M4 lines were left out by mistake, paste them in. Then the rule "Do not mention M4" would hide real problems. The reason you give for the rule should cover this.
- **Example (optional):** I added a line that says which features of the example matter. This way the model copies the format and not only the wording.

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
1. The summary has at most 5 bullet points, and each bullet covers one problem.
2. The bullets are ordered with the most urgent problem first.
3. Every time in the summary is in CET. The M3 time is converted from UTC.
4. Machine M4 is not mentioned.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first.
</example>
The features that matter: machine name first, the figures with their times in CET,
and one short action at the end.

## Rules
Convert all times to CET, because the supervisors work in CET.
Do not mention machine M4, because missing: [your reason].
If two problems are equally urgent, you decide the order alone.
Ask me before you leave a problem out of the summary.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- what you produced, and where
- which times you converted and how, and the result of the check against "Done when"
- what you did not check, and what you only assume
```

Before you send it, fill in the reason for the M4 rule. The converted M3 time should come out as 00:02 CET on 20 December. You can use that to check the model's answer.
