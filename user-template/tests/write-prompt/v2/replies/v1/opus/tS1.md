Yes. I checked your prompt against the 8 questions in the prompt template. The biggest gaps are the first two: the prompt does not say what the summary is for, and it has no check for when the summary is done.

## Check of your draft

| # | Question | Answer | What in your draft decides it |
|---|---|---|---|
| 1 | Does the prompt say what the result is for and who uses it? | **No** | "Summarize the attached sales data" says what to do, but not who reads the summary or what they decide with it. |
| 2 | Does the prompt name a check that says when the task is done? | **No** | "Don't be too long" cannot be tested. Claude cannot tell whether 5 bullets or 25 is right. |
| 3 | Did you paste the real material, and not only describe it? | **No** | "the attached sales data" refers to the data but does not contain it. Make sure you really attach or paste it tomorrow. |
| 4 | Does each rule have a reason, or does the situation explain it? | **No** | "make it look nice", "Use bullet points" and "Don't be too long" have no reasons. "Look nice" also means different things to different readers. |
| 5 | Does the prompt contain at least one example of good output, if the format matters? | **No** | The format matters to you ("make it look nice", bullet points), but there is no example. |
| 6 | Does the prompt contain at most 3 parts? | **Yes** | It is one task: "Summarize the attached sales data". |
| 7 | Does the prompt allow the model to ask and to say "I don't know"? | **No** | Nothing in the draft allows this. |
| 8 | Does the prompt ask for a report that you can check? | **No** | Nothing in the draft asks for a report. |

## Fixes for each "no"

1. **Goal:** Say who reads the summary and what they decide or do with it. I can't know this, so the prompt below marks it as missing. For example: "The sales manager reads this before the Monday meeting to decide which region needs attention."
2. **Done when:** Replace "Don't be too long" with limits Claude can test. I suggest at most 8 bullet points and at most 150 words, but those numbers are only my suggestion, so change them to fit your needs. Also name what each summary must contain, for example total sales and the biggest change since the last period.
3. **Material:** Put the data itself in the prompt, either pasted as text or attached as a file. Also give the time period it covers.
4. **Rules:** Say what "nice" means to you, for example a heading and bold key figures. Give each rule a reason.
5. **Good example:** Paste one earlier summary that you liked, if you have one. Claude copies the format of an example more closely than it follows a description.
7. **Questions and uncertainty:** Add the standard text from the template.
8. **Report:** Ask Claude to say which figures it calculated itself and what it could not check.

## Improved prompt

Replace each "missing:" line with your own information before you send the prompt. If you have no earlier summary, delete the "Good example" section.

```
## Goal
missing: who reads this summary, and what they decide or do with it.
Example: "The sales manager reads this before the Monday meeting to
decide which region needs attention."

## Situation
missing: anything about the data that the rules below do not cover,
for example "The December figures are not complete yet."

## Task
Summarize the sales data below in English, as bullet points.
Start with one short heading. Put the most important figures in bold.

## Material
missing: the sales data, pasted here or attached as a file.
Period covered: missing: from [date] to [date].

## Done when
1. The summary has at most 8 bullet points and at most 150 words.
2. It states the total sales for the period.
3. It names the biggest increase and the biggest decrease, with figures.
4. Every figure in the summary comes from the data or is marked
   as calculated.

## Good example
missing: an earlier summary you liked, pasted here.

## Rules
Use bullet points, because the readers skim the summary in a few
seconds. Do not add figures that are not in the data, because the
readers make decisions with them.

## Questions and uncertainty
If something is unclear and a wrong guess would waste the work, ask me first.
If you do not know something, say "I don't know". Do not guess.

## Report
At the end, tell me:
- the word count and the number of bullet points
- which figures you calculated yourself, and how
- what you could not check in the data, and what you only assume
```

## Check of the improved prompt

After you fill in the missing parts, all 8 questions are answered "yes". Until then, these are still "no":

- **Question 1 (goal):** still "no" until you add who reads the summary and what they decide with it.
- **Question 3 (material):** still "no" until you paste or attach the data.
- **Question 5 (example):** still "no" if you have no earlier summary. In that case, delete the "Good example" section. The format rules in "Task" and "Done when" then do the job.

If you tell me who reads the summary and what they do with it, I'll fill in the Goal and adjust the limits to fit.
