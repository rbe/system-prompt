I checked your draft against the 8 questions of the template. Three answers are no. The fixes are in the improved prompt below.

## The 8 questions

1. **Goal and who uses it: yes.** "Our 3 shift supervisors read this summary at 06:00 and decide which machine gets maintained first today."
2. **A check that says when the task is done: no.** The draft has no "Done when" field. I added one (see below).
3. **Real material, not a description: yes.** The four log lines are pasted. The material is short, so it can stay in its place.
4. **Each rule has a reason, and approval is named: no.** "Do not mention machine M4." gives no reason, and nothing says what needs your approval. The rule "Convert all times to CET, because the supervisors work in CET." has its reason.
5. **At least one example of good output: yes.** "- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET). Check cooling first."
6. **At most 3 parts: yes.** It is one summary.
7. **Allows the model to ask and to say "I don't know": yes.** The "Questions and uncertainty" field has the template text.
8. **A report you can check: no.** "At the end, tell me which times you converted and how." asks only about the time conversion. It does not ask how the summary was checked or what was not checked.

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
2. Each bullet names the machine, the problem, and the time in CET.
3. The bullets are in order of urgency, the most urgent first.
4. The summary mentions no machine other than M1, M2 and M3.

## Good example
<example>
- M1: temperature above limit twice (81 C at 22:14, 84 C at 03:55 CET).
</example>
<example>
- M3: vibration alarm level 2 at 00:02 CET on 20 December.
</example>

## Rules
Convert all times to CET, because the supervisors work in CET.
Mention only machines M1, M2 and M3, because [missing: reason for leaving out M4].
Ask me before you leave out any log line, because each line may be an alarm the supervisors need to see.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.
Use only the material above, not your general knowledge. For each claim,
quote the passage that supports it. If no passage supports a claim, leave
the claim out and mark the place with [].

## Report
At the end, tell me:
- what you changed or produced, and where
- how you checked it, and the result of the check
- what you did not check, and what you only assume
```

## Notes

- **Please confirm two things I wrote.** The reason for leaving out M4 is a placeholder, because the material does not say why. The reason for asking before you leave out a log line is my proposal.
- **"Most urgent first" is not defined.** The model would decide the order alone, and the supervisors act on that order. If you have a rule, for example that an alarm level counts above a temperature over its limit, add it to "Rules" with its reason.
- **I removed "Check cooling first." from the example.** It is advice that is not in the material. The optional "Questions and uncertainty" lines ask the model to rest on the material alone, so the example should not teach it to add advice.
- **I added a second example** from your own material, to show the UTC to CET conversion. Its time is 2026-12-19 23:02 UTC, which is 2026-12-20 00:02 CET. The other three lines are already CET. Use this to check the model's answer.
- **The "Report" field** is the template text, so the time conversion you asked for falls under "how you checked it". The quote requirement in the optional lines makes the output longer. If you do not want quotes in the summary, you can drop that sentence.
